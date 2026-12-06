# Devirtualized pseudocode — chain driver_140478826

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140478826` |
| seed | `0x4dfeb100ab83c68` |
| insns_emulated | `4000` |
| expected_insns | `3391` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa73e7755008c330f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1745 |
| raw mem_writes | 6757 |
| stmts after lifting | 4588 |
| constant-only writes before fold | 2105 |
| constant-only writes after fold  | 2105 |
| byte-stores coalesced | 260 |
| stmts killed by DCE | 1645 |
| CSE duplicate RHS avoided | 503 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.72 |

## Final register state (meta.final_regs)

```
   rax = 0xa73e7755008c2375
   rcx = 0x14cafff027f6aab2
   rdx = 0x0
   r12 = 0x0
   r13 = 0x7fff001ff43a
   rsp = 0x7fff001fef88
   rip = 0xa73e7755008c3311
```

## CSE common sub-expressions

```
    t1 = (v2798 + v2053)
    t2 = (v2888 - v2878)
    t3 = (v2898 + v2890)
    t4 = (v2908 + v2878)
    t5 = (v4399 ^ v4395)
    t6 = (v4401 * v4395)
    t7 = (v4412 >> 0x3c)
    t8 = (v4421 >> 0x20)
    t9 = (v4423 >> (zext<64>(extract<7:0>(v4414)) & 0x3f))
   t10 = (v4430 ^ v4408)
   t11 = (v4459 * v4395)
   t12 = (v4472 ^ v4470)
   t13 = (v4474 * v4470)
   t14 = (v4485 >> 0x3c)
   t15 = (v4494 >> 0x20)
   t16 = (v4496 >> (zext<64>(extract<7:0>(v4487)) & 0x3f))
   t17 = (v4503 ^ v4481)
   t18 = (v4510 * v4470)
   t19 = (v4466 ^ v4517)
   t20 = (v4530 ^ v4528)
   t21 = (v4532 * v4528)
   t22 = (v4543 >> 0x3c)
   t23 = (v4552 >> 0x20)
   t24 = (v4554 >> (zext<64>(extract<7:0>(v4545)) & 0x3f))
   t25 = (v4568 ^ v4521)
   t26 = (v4561 ^ v4539)
   t27 = (v4577 * v4528)
   t28 = (v4584 ^ v4517)
   t29 = (v4595 ^ v4588)
   t30 = (v4597 | v4570)
   t31 = concat(0x0, ((v4630 == 1) ? 0x1 : 0x0))
   t32 = (v4636 ^ v4634)
   t33 = (v4640 * v4634)
   t34 = (v4651 >> 0x3c)
   t35 = (v4660 >> 0x20)
   t36 = (v4662 >> (zext<64>(extract<7:0>(v4653)) & 0x3f))
   t37 = (v4669 ^ v4647)
   t38 = (v4676 * v4634)
   t39 = (v4683 ^ v4517)
   t40 = concat(0x0, ((v4709 == 1) ? 0x1 : 0x0))
   t41 = (v4717 ^ v4715)
   t42 = (v4719 * v4715)
   t43 = (v4730 >> 0x3c)
   t44 = (v4739 >> 0x20)
   t45 = (v4741 >> (zext<64>(extract<7:0>(v4732)) & 0x3f))
   t46 = zext<?>(v4755)
   t47 = (v4748 ^ v4726)
   t48 = (v4774 * v4715)
   t49 = (v4781 ^ v4517)
   t50 = (v4785 - v4614)
   t51 = (v4800 + v4792)
   t52 = (v4802 * v4756)
   t53 = (v4810 + v4614)
   t54 = (v5033 - v4856)
   t55 = (v5228 - v4856)
   t56 = (v5230 - v5043)
   t57 = (v5246 + v5238)
   t58 = (v5327 - v4856)
   t59 = (v5338 - v5043)
   t60 = (v5373 + v5365)
   t61 = (v5387 + v4856)
   t62 = (v5400 + v5383)
   t63 = (v5452 - v5402)
   t64 = (v5820 - v4856)
   t65 = (v5822 - v5043)
   t66 = (v5838 - v5383)
   t67 = (v5862 + v5854)
   t68 = (v4856 + v3343)
   t69 = (v5872 + v5387)
   t70 = (v5880 + v5383)
   t71 = (v5904 + v5896)
   t72 = (v5978 * v5980)
   t73 = (v5986 * v5980)
   t74 = (v6020 | v3246)
   t75 = (v6022 | v6002)
   t76 = (v5992 * v6029)
   t77 = (v6040 - v6036)
   t78 = (v5982 - v6050)
   t79 = (v5988 - v6050)
   t80 = (v6050 + v6060)
   t81 = (v6064 - v6060)
   t82 = (v6072 - v6060)
   t83 = (v6296 + v6304)
   t84 = (v6312 * v6304)
   t85 = (v6314 + v6296)
   t86 = (v6375 * v6377)
   t87 = (v6393 * v6385)
   t88 = (v5970 - v6395)
   t89 = (v6409 + v6395)
   t90 = (v6385 - v6413)
   t91 = (v6379 - v6413)
   t92 = (v6612 * v6614)
   t93 = (v6614 - v6605)
   t94 = (v6620 + v6628)
   t95 = (v6029 * v6630)
   t96 = (v6605 + v6638)
   t97 = (v6596 - v6642)
   t98 = (v6680 + v6661)
   t99 = (v6630 - v6638)
  t100 = (v6690 - v6700)
  t101 = (v6616 - v6642)
  t102 = (v6718 - v6700)
  t103 = (v6734 + v6628)
  t104 = (v6845 * v4756)
  t105 = (v6839 - v6853)
  t106 = (v6865 + v6857)
  t107 = (v6857 - v6875)
  t108 = (v6887 + v6879)
  t109 = (v6879 - v6897)
  t110 = (v6909 + v6901)
  t111 = (v6931 + v6923)
  t112 = (v6973 * v6975)
  t113 = -(v7037)
  t114 = (v7053 - v7037)
  t115 = (v7055 - v7049)
  t116 = (v7071 + v7063)
  t117 = (v7081 + v7049)
  t118 = (v7037 + v7085)
  t119 = -(v7085)
  t120 = (v6700 + v6642)
  t121 = (v7150 + v7142)
  t122 = (v7232 + v6853)
  t123 = (v7240 + v6875)
  t124 = (v7248 + v6897)
  t125 = (v7264 + v5918)
  t126 = (v7282 + v7272)
  t127 = zext<?>(v7405)
  t128 = (v7406 * v7408)
  t129 = zext<?>(v7414)
  t130 = zext<?>(v7417)
  t131 = (v7330 + v7324)
  t132 = (v7324 + 0x10)
  t133 = (v7473 & 0xfffffffffffffff0)
  t134 = (v7465 - v7481)
  t135 = (0xfffffffffffffff0 + (v7481 + v7488))
  t136 = (0xffffffffffffffd0 + (v7481 + v7488))
  t137 = (v7507 & 0xfffffffffffffff0)
  t138 = (v7488 >> 0x6)
  t139 = (v7481 + 0x40)
  t140 = (v7516 - 0x1)
  t141 = (v7561 + 0x40)
  t142 = (v7569 - 0x1)
  t143 = (v7653 + 0x40)
  t144 = (v7661 - 0x1)
  t145 = (v7745 + 0x40)
  t146 = (v7753 - 0x1)
  t147 = (v7837 + 0x40)
  t148 = (v7845 - 0x1)
  t149 = (v7929 + 0x40)
  t150 = (v7937 - 0x1)
  t151 = zext<?>(v8349)
  t152 = (v8918 - v8912)
  t153 = (v9237 - v9230)
  t154 = (v9247 + v9239)
  t155 = (v9230 + v8912)
  t156 = (v8920 - v9299)
  t157 = (v9314 + v9306)
  t158 = (v9328 + v9299)
  t159 = (v9536 & v9532)
  t160 = (v9545 >> 0x19)
  t161 = (v9547 & v9532)
  t162 = (v9554 * 0x11be25)
  t163 = (v9565 << 0x19)
  t164 = (v9538 * 0x924e12)
  t165 = (v9578 << 0x19)
  t166 = (v9538 * 0x11be25)
  t167 = (v9580 + v9587)
  t168 = (v9591 + v9567)
  t169 = (v9620 & v9601)
  t170 = (v9622 + v9622)
  t171 = (v9637 + v9601)
  t172 = (v9639 - v9629)
  t173 = zext<?>(v9657)
  t174 = (v9662 >> 0x32)
  t175 = zext<?>(v9671)
  t176 = zext<?>(v9676)
  t177 = zext<?>(v9685)
  t178 = zext<?>(v9690)
  t179 = (v9561 >> 0x19)
  t180 = zext<?>(v9706)
  t181 = (v9574 >> 0x19)
  t182 = zext<?>(v9722)
  t183 = (v9599 & v9731)
  t184 = (v9731 & v9601)
  t185 = (v9747 & v9749)
  t186 = (v9647 & v9749)
  t187 = (v9765 >> 0x29)
  t188 = concat(0x0, (((~(v9783) & ~(v9787)) == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v9799)
  t190 = (v9740 >> 0x28)
  t191 = zext<?>(v9817)
  t192 = zext<?>(v9825)
  t193 = zext<?>(v9833)
  t194 = zext<?>(v9841)
  t195 = zext<?>(v9857)
  t196 = (v9649 & v9749)
  t197 = zext<?>(v9881)
  t198 = zext<?>(v9890)
  t199 = (v9891 << 0x29)
  t200 = (v9899 | v9866)
  t201 = (v9932 - v9906)
  t202 = (v9924 + v9934)
  t203 = (v9963 + v9934)
  t204 = (v9970 - v9978)
  t205 = (v9990 + v9982)
  t206 = (v10000 + v9906)
  t207 = (v10004 + v9978)
  t208 = (v10022 ^ v10020)
  t209 = (v10024 * v10020)
  t210 = (v10035 >> 0x3c)
  t211 = (v10044 >> 0x20)
  t212 = (v10046 >> (zext<64>(extract<7:0>(v10037)) & 0x3f))
  t213 = (v10062 ^ v10060)
  t214 = (v10064 * v10060)
  t215 = (v10075 >> 0x3c)
  t216 = (v10084 >> 0x20)
  t217 = (v10086 >> (zext<64>(extract<7:0>(v10077)) & 0x3f))
  t218 = (v10053 ^ v10031)
  t219 = (v10100 * v10020)
  t220 = (v10093 ^ v10071)
  t221 = (v10111 * v10060)
  t222 = (v10124 ^ v10122)
  t223 = (v10126 * v10122)
  t224 = (v10137 >> 0x3c)
  t225 = (v10146 >> 0x20)
  t226 = (v10148 >> (zext<64>(extract<7:0>(v10139)) & 0x3f))
  t227 = (v10155 ^ v10133)
  t228 = (v10162 * v10122)
  t229 = (v10169 ^ v10107)
  t230 = (v10182 ^ v10180)
  t231 = (v10184 * v10180)
  t232 = (v10195 >> 0x3c)
  t233 = (v10204 >> 0x20)
  t234 = (v10206 >> (zext<64>(extract<7:0>(v10197)) & 0x3f))
  t235 = (v10220 ^ v10173)
  t236 = (v10213 ^ v10191)
  t237 = (v10229 * v10180)
  t238 = (v10236 ^ v10107)
  t239 = (v10247 ^ v10240)
  t240 = (v10118 ^ v10107)
  t241 = (v10274 + v10256)
  t242 = (v10249 | v10222)
  t243 = concat(0x0, ((v10296 == 1) ? 0x1 : 0x0))
  t244 = (v10302 ^ v10300)
  t245 = (v10304 * v10300)
  t246 = (v10315 >> 0x3c)
  t247 = (v10324 >> 0x20)
  t248 = (v10326 >> (zext<64>(extract<7:0>(v10317)) & 0x3f))
  t249 = (v10333 ^ v10311)
  t250 = (v10340 * v10300)
  t251 = (v10347 ^ v10107)
  t252 = concat(0x0, ((v10366 == 1) ? 0x1 : 0x0))
  t253 = zext<?>(v10372)
  t254 = (v10395 ^ v10393)
  t255 = (v10397 * v10393)
  t256 = (v10408 >> 0x3c)
  t257 = (v10417 >> 0x20)
  t258 = (v10419 >> (zext<64>(extract<7:0>(v10410)) & 0x3f))
  t259 = (v10435 ^ v10433)
  t260 = (v10437 * v10433)
  t261 = (v10448 >> 0x3c)
  t262 = (v10457 >> 0x20)
  t263 = (v10459 >> (zext<64>(extract<7:0>(v10450)) & 0x3f))
  t264 = (v10426 ^ v10404)
  t265 = (v10473 * v10393)
  t266 = (v10466 ^ v10444)
  t267 = (v10484 * v10433)
  t268 = (v10480 ^ v10491)
  t269 = (v10502 ^ v10495)
  t270 = (v10515 ^ v10511)
  t271 = (v10517 * v10511)
  t272 = (v10528 >> 0x3c)
  t273 = (v10537 >> 0x20)
  t274 = (v10539 >> (zext<64>(extract<7:0>(v10530)) & 0x3f))
  t275 = (v10546 ^ v10524)
  t276 = (v10553 * v10511)
  t277 = (v10560 ^ v10491)
  t278 = (v10571 ^ v10564)
  t279 = (v10276 * v10380)
  t280 = (v10604 - v10580)
  t281 = (v10573 | v10504)
  t282 = concat(extract<63:8>(v10524), ((v10623 == 1) ? 0x1 : 0x0))
  t283 = (v10629 ^ v10627)
  t284 = (v10633 * v10627)
  t285 = (v10644 >> 0x3c)
  t286 = (v10653 >> 0x20)
  t287 = (v10655 >> (zext<64>(extract<7:0>(v10646)) & 0x3f))
  t288 = (v10662 ^ v10640)
  t289 = (v10682 * v10627)
  t290 = concat(0x0, (0x1 & ((v10623 == 1) ? 0x1 : 0x0)))
  t291 = (v10689 ^ v10491)
  t292 = concat(0x0, ((v10715 == 1) ? 0x1 : 0x0))
  t293 = zext<?>(v10722)
  t294 = zext<?>(v10725)
  t295 = (v10748 ^ v10746)
  t296 = (v10752 * v10746)
  t297 = (v10763 >> 0x3c)
  t298 = (v10772 >> 0x20)
  t299 = (v10774 >> (zext<64>(extract<7:0>(v10765)) & 0x3f))
  t300 = (v10781 ^ v10759)
  t301 = (v10788 * v10746)
  t302 = (v10795 ^ v10491)
  t303 = (v10614 + v10580)
  t304 = (v10799 - v10806)
  t305 = (v10822 + v10814)
  t306 = (v10824 * v10733)
  t307 = (v10832 + v10806)
  t308 = (v11059 - v10878)
  t309 = (v11254 - v10878)
  t310 = (v11261 - v11082)
  t311 = (v11277 + v11269)
  t312 = (v11291 ^ v11287)
  t313 = (v11293 * v11287)
  t314 = (v11304 >> 0x3c)
  t315 = (v11313 >> 0x20)
  t316 = (v11315 >> (zext<64>(extract<7:0>(v11306)) & 0x3f))
  t317 = (v11331 ^ v11329)
  t318 = (v11333 * v11329)
  t319 = (v11344 >> 0x3c)
  t320 = (v11353 >> 0x20)
  t321 = (v11355 >> (zext<64>(extract<7:0>(v11346)) & 0x3f))
  t322 = (v11322 ^ v11300)
  t323 = (v11369 * v11287)
  t324 = (v11362 ^ v11340)
  t325 = (v11380 * v11329)
  t326 = (v11376 ^ v11387)
  t327 = (v11398 ^ v11391)
  t328 = (v11409 ^ v11407)
  t329 = (v11411 * v11407)
  t330 = (v11422 >> 0x3c)
  t331 = (v11431 >> 0x20)
  t332 = (v11433 >> (zext<64>(extract<7:0>(v11424)) & 0x3f))
  t333 = (v11440 ^ v11418)
  t334 = (v11447 * v11407)
  t335 = (v11454 ^ v11387)
  t336 = (v11465 ^ v11458)
  t337 = (v11489 + v10878)
  t338 = (v11499 - v11491)
  t339 = (v11467 | v11400)
  t340 = concat(0x0, ((v11531 == 1) ? 0x1 : 0x0))
  t341 = (v11544 ^ v11542)
  t342 = (v11557 * v11542)
  t343 = (v11568 >> 0x3c)
  t344 = (v11577 >> 0x20)
  t345 = (v11579 >> (zext<64>(extract<7:0>(v11570)) & 0x3f))
  t346 = (v11586 ^ v11564)
  t347 = (v11593 * v11542)
  t348 = (v11600 ^ v11387)
  t349 = concat(0x0, ((v11626 == 1) ? 0x1 : 0x0))
  t350 = (v11289 ^ v11630)
  t351 = (v11632 * v11630)
  t352 = (v11643 >> 0x3c)
  t353 = (v11652 >> 0x20)
  t354 = (v11654 >> (zext<64>(extract<7:0>(v11645)) & 0x3f))
  t355 = (v11661 ^ v11639)
  t356 = (v11690 * v11630)
  t357 = (v11697 ^ v11387)
  t358 = (v11708 - v10878)
  t359 = (v11710 - v11082)
  t360 = (v11742 + v11734)
  t361 = (v11752 + v8886)
  t362 = (v11762 + v11774)
  t363 = (v11823 - v11825)
  t364 = (v11827 - v11816)
  t365 = (v11843 + v11835)
  t366 = (v11853 - v11855)
  t367 = (v11867 * v11857)
  t368 = (v11869 + v11855)
  t369 = (v11825 - v11902)
  t370 = (v11906 + v11895)
  t371 = (v11952 * v11845)
  t372 = (v11922 - v11970)
  t373 = (v11845 - v11970)
  t374 = (v11970 + v11885)
  t375 = (v11885 - v11904)
  t376 = (v12020 - v11869)
  t377 = (v11869 + v12038)
  t378 = (v11873 - v12042)
  t379 = (v11902 + v12038)
  t380 = (v11914 - v12038)
  t381 = (v12090 * v11950)
  t382 = (v12082 - v12092)
  t383 = (v12117 + v12109)
  t384 = (v11701 - v12127)
  t385 = (v12127 + v12137)
  t386 = (v12158 - v12139)
  t387 = (v12182 + v12174)
  t388 = (v12194 * v11865)
  t389 = (v12200 + v12196)
  t390 = (v12196 - v12210)
  t391 = (v12233 + v12225)
  t392 = (v12235 * v12107)
  t393 = (v12225 - v12243)
  t394 = (v12266 + v12258)
  t395 = (v12258 - v12278)
  t396 = (v12301 + v12293)
  t397 = (v12325 + v12317)
  t398 = (v12347 + v12339)
  t399 = (v12396 + v12398)
  t400 = (v12408 - v12398)
  t401 = (v12400 + v12418)
  t402 = (v12410 - v12418)
  t403 = (v12517 - v12510)
  t404 = (v12527 + v12519)
  t405 = (v12537 * v12529)
  t406 = (v12552 - v12539)
  t407 = (v12568 + v12560)
  t408 = (v12529 - v12539)
  t409 = (v12539 + v12510)
  t410 = (v12578 - v12594)
  t411 = (v12586 + v12594)
  t412 = (v12616 + v12614)
  t413 = (v12649 + v11974)
  t414 = (v12663 - v12659)
  t415 = (v12012 + v12659)
  t416 = (v12706 | v12708)
  t417 = (v12710 | v12107)
  t418 = (v12724 - v12726)
  t419 = (v12717 * v12728)
  t420 = -(v12726)
  t421 = (v12726 + v12736)
  t422 = (v12742 - v12736)
  t423 = (v12728 - v12736)
  t424 = (v12750 + v12774)
  t425 = (v12766 - v12774)
  t426 = (v12819 & 0xffffffffffff0000)
  t427 = (v12828 | v12821)
  t428 = (v12817 - v12830)
  t429 = (v12886 * v12704)
  t430 = (v12902 - v12900)
  t431 = (v12894 * v12904)
  t432 = (v12900 + v12912)
  t433 = (v12877 - v12916)
  t434 = (v12934 + v12924)
  t435 = (v12912 + v12944)
  t436 = (v12904 - v12948)
  t437 = (v12964 * v10726)
  t438 = (v12970 - v12932)
  t439 = (v12972 - v12944)
  t440 = (v12980 - v12966)
  t441 = (v12956 - v12966)
  t442 = (v13000 - v12996)
  t443 = (v12944 + v12932)
  t444 = (v13020 + v12966)
  t445 = (v13028 + v12996)
  t446 = (v13071 + v13063)
  t447 = (v13121 + v9071)
  t448 = (v13123 + v12210)
  t449 = (v13131 + v12243)
  t450 = (v13139 + v12278)
  t451 = (v13181 + v13179)
  t452 = (v13183 + v11784)
  t453 = (v13415 * v13413)
  t454 = (v13421 >> 0x20)
  t455 = (v13430 >> 0x3c)
  t456 = (v13423 >> (zext<64>(extract<7:0>(v13432)) & 0x3f))
  t457 = concat(extract<63:8>(v13432), ((v13451 == 1) ? 0x1 : 0x0))
  t458 = concat(extract<63:8>(v13233), ((v13460 == 1) ? 0x1 : 0x0))
  t459 = concat(extract<63:8>(v13233), (((v13460 == 1) ? 0x1 : 0x0) | ((v13451 == 1) ? 0x1 : 0x0)))
  t460 = (v13417 ^ v13439)
  t461 = (v13472 * v13413)
  t462 = (v13479 ^ v13283)
  t463 = (v13409 + v13411)
  t464 = (v13498 * v13483)
  t465 = (v13504 ^ v13500)
  t466 = (v13546 * v13483)
  t467 = (v13543 ^ v13552)
  t468 = (v13554 ^ v13548)
  t469 = (v13568 * v13483)
  t470 = (v13574 - v13570)
  t471 = extract<63:56>(v2048)
  t472 = extract<55:48>(v2048)
  t473 = extract<47:40>(v2048)
  t474 = extract<39:32>(v2048)
  t475 = extract<31:24>(v2048)
  t476 = extract<23:16>(v2048)
  t477 = extract<15:8>(v2048)
  t478 = extract<63:56>(v2050)
  t479 = extract<55:48>(v2050)
  t480 = extract<47:40>(v2050)
  t481 = extract<39:32>(v2050)
  t482 = extract<31:24>(v2050)
  t483 = extract<23:16>(v2050)
  t484 = extract<15:8>(v2050)
  t485 = extract<63:56>(v2054)
  t486 = extract<55:48>(v2054)
  t487 = extract<47:40>(v2054)
  t488 = extract<39:32>(v2054)
  t489 = extract<31:24>(v2054)
  t490 = extract<23:16>(v2054)
  t491 = extract<15:8>(v2054)
  t492 = extract<63:56>(v2058)
  t493 = extract<55:48>(v2058)
  t494 = extract<47:40>(v2058)
  t495 = extract<39:32>(v2058)
  t496 = extract<31:24>(v2058)
  t497 = extract<23:16>(v2058)
  t498 = extract<15:8>(v2058)
  t499 = extract<63:56>(v2056)
  t500 = extract<55:48>(v2056)
  t501 = extract<47:40>(v2056)
  t502 = extract<39:32>(v2056)
  t503 = extract<31:24>(v2056)
  t504 = extract<23:16>(v2056)
  t505 = extract<15:8>(v2056)
  t506 = extract<63:56>(v2051)
  t507 = extract<55:48>(v2051)
  t508 = extract<47:40>(v2051)
  t509 = extract<39:32>(v2051)
  t510 = extract<31:24>(v2051)
  t511 = extract<23:16>(v2051)
  t512 = extract<15:8>(v2051)
  t513 = extract<63:56>(v2053)
  t514 = extract<55:48>(v2053)
  t515 = extract<47:40>(v2053)
  t516 = extract<39:32>(v2053)
  t517 = extract<31:24>(v2053)
  t518 = extract<23:16>(v2053)
  t519 = extract<15:8>(v2053)
  t520 = extract<63:56>(v2055)
  t521 = extract<55:48>(v2055)
  t522 = extract<47:40>(v2055)
  t523 = extract<39:32>(v2055)
  t524 = extract<31:24>(v2055)
  t525 = extract<23:16>(v2055)
  t526 = extract<15:8>(v2055)
  t527 = extract<63:56>(v2057)
  t528 = extract<55:48>(v2057)
  t529 = extract<47:40>(v2057)
  t530 = extract<39:32>(v2057)
  t531 = extract<31:24>(v2057)
  t532 = extract<23:16>(v2057)
  t533 = extract<15:8>(v2057)
  t534 = extract<63:56>(v2403)
  t535 = extract<55:48>(v2403)
  t536 = extract<47:40>(v2403)
  t537 = extract<39:32>(v2403)
  t538 = extract<31:24>(v2403)
  t539 = extract<23:16>(v2403)
  t540 = extract<15:8>(v2403)
  t541 = extract<63:56>(v2059)
  t542 = extract<55:48>(v2059)
  t543 = extract<47:40>(v2059)
  t544 = extract<39:32>(v2059)
  t545 = extract<31:24>(v2059)
  t546 = extract<23:16>(v2059)
  t547 = extract<15:8>(v2059)
  t548 = extract<63:56>(v2049)
  t549 = extract<55:48>(v2049)
  t550 = extract<47:40>(v2049)
  t551 = extract<39:32>(v2049)
  t552 = extract<31:24>(v2049)
  t553 = extract<23:16>(v2049)
  t554 = extract<15:8>(v2049)
  t555 = extract<63:56>(v3356)
  t556 = extract<55:48>(v3356)
  t557 = extract<47:40>(v3356)
  t558 = extract<39:32>(v3356)
  t559 = extract<31:24>(v3356)
  t560 = extract<23:16>(v3356)
  t561 = extract<15:8>(v3356)
  t562 = extract<63:56>(v3395)
  t563 = extract<55:48>(v3395)
  t564 = extract<47:40>(v3395)
  t565 = extract<39:32>(v3395)
  t566 = extract<31:24>(v3395)
  t567 = extract<23:16>(v3395)
  t568 = extract<15:8>(v3395)
  t569 = extract<63:56>(v3421)
  t570 = extract<55:48>(v3421)
  t571 = extract<47:40>(v3421)
  t572 = extract<39:32>(v3421)
  t573 = extract<31:24>(v3421)
  t574 = extract<23:16>(v3421)
  t575 = extract<15:8>(v3421)
  t576 = extract<63:56>(v3460)
  t577 = extract<55:48>(v3460)
  t578 = extract<47:40>(v3460)
  t579 = extract<39:32>(v3460)
  t580 = extract<31:24>(v3460)
  t581 = extract<23:16>(v3460)
  t582 = extract<15:8>(v3460)
  t583 = extract<63:56>(v3486)
  t584 = extract<55:48>(v3486)
  t585 = extract<47:40>(v3486)
  t586 = extract<39:32>(v3486)
  t587 = extract<31:24>(v3486)
  t588 = extract<23:16>(v3486)
  t589 = extract<15:8>(v3486)
  t590 = extract<63:56>(v3499)
  t591 = extract<55:48>(v3499)
  t592 = extract<47:40>(v3499)
  t593 = extract<39:32>(v3499)
  t594 = extract<31:24>(v3499)
  t595 = extract<23:16>(v3499)
  t596 = extract<15:8>(v3499)
  t597 = (v4687 - v4694)
  t598 = (extract<31:0>(v4713) & extract<31:0>(v4632))
  t599 = extract<63:56>(v4756)
  t600 = extract<55:48>(v4756)
  t601 = extract<47:40>(v4756)
  t602 = extract<39:32>(v4756)
  t603 = extract<31:24>(v4755)
  t604 = extract<23:16>(v4755)
  t605 = extract<15:8>(v4755)
  t606 = extract<63:56>(v5043)
  t607 = extract<55:48>(v5043)
  t608 = extract<47:40>(v5043)
  t609 = extract<39:32>(v5043)
  t610 = extract<31:24>(v5043)
  t611 = extract<23:16>(v5043)
  t612 = extract<15:8>(v5043)
  t613 = extract<63:56>(v5387)
  t614 = extract<55:48>(v5387)
  t615 = extract<47:40>(v5387)
  t616 = extract<39:32>(v5387)
  t617 = extract<31:24>(v5387)
  t618 = extract<23:16>(v5387)
  t619 = extract<15:8>(v5387)
  t620 = extract<63:56>(v5918)
  t621 = extract<55:48>(v5918)
  t622 = extract<47:40>(v5918)
  t623 = extract<39:32>(v5918)
  t624 = extract<31:24>(v5918)
  t625 = extract<23:16>(v5918)
  t626 = extract<15:8>(v5918)
  t627 = extract<63:56>(v5926)
  t628 = extract<55:48>(v5926)
  t629 = extract<47:40>(v5926)
  t630 = extract<39:32>(v5926)
  t631 = extract<31:24>(v5926)
  t632 = extract<23:16>(v5926)
  t633 = extract<15:8>(v5926)
  t634 = extract<63:56>(v6130)
  t635 = extract<55:48>(v6130)
  t636 = extract<47:40>(v6130)
  t637 = extract<39:32>(v6130)
  t638 = extract<31:24>(v6130)
  t639 = extract<23:16>(v6130)
  t640 = extract<15:8>(v6130)
  t641 = extract<63:56>(v6477)
  t642 = extract<55:48>(v6477)
  t643 = extract<47:40>(v6477)
  t644 = extract<39:32>(v6477)
  t645 = extract<31:24>(v6477)
  t646 = extract<23:16>(v6477)
  t647 = extract<15:8>(v6477)
  t648 = extract<63:56>(v6642)
  t649 = extract<55:48>(v6642)
  t650 = extract<47:40>(v6642)
  t651 = extract<39:32>(v6642)
  t652 = extract<31:24>(v6642)
  t653 = extract<23:16>(v6642)
  t654 = extract<15:8>(v6642)
  t655 = extract<63:56>(v6985)
  t656 = extract<55:48>(v6985)
  t657 = extract<47:40>(v6985)
  t658 = extract<39:32>(v6985)
  t659 = extract<31:24>(v6985)
  t660 = extract<23:16>(v6985)
  t661 = extract<15:8>(v6985)
  t662 = extract<63:56>(v7113)
  t663 = extract<55:48>(v7113)
  t664 = extract<47:40>(v7113)
  t665 = extract<39:32>(v7113)
  t666 = extract<31:24>(v7113)
  t667 = extract<23:16>(v7113)
  t668 = extract<15:8>(v7113)
  t669 = extract<63:56>(v7160)
  t670 = extract<55:48>(v7160)
  t671 = extract<47:40>(v7160)
  t672 = extract<39:32>(v7160)
  t673 = extract<31:24>(v7160)
  t674 = extract<23:16>(v7160)
  t675 = extract<15:8>(v7160)
  t676 = extract<7:0>(v7380)
  t677 = zext<?>(v7404)
  t678 = zext<?>(v7410)
  t679 = concat(v7410, v7410)
  t680 = extract<63:56>(v7410)
  t681 = extract<55:48>(v7410)
  t682 = extract<47:40>(v7410)
  t683 = extract<39:32>(v7410)
  t684 = extract<31:24>(v7410)
  t685 = extract<23:16>(v7410)
  t686 = extract<15:8>(v7410)
  t687 = extract<7:0>(v7410)
  t688 = (v7488 - 0x40)
  t689 = extract<63:56>(v8021)
  t690 = extract<55:48>(v8021)
  t691 = extract<47:40>(v8021)
  t692 = extract<39:32>(v8021)
  t693 = extract<31:24>(v8021)
  t694 = extract<23:16>(v8021)
  t695 = extract<15:8>(v8021)
  t696 = extract<63:56>(v8029)
  t697 = extract<55:48>(v8029)
  t698 = extract<47:40>(v8029)
  t699 = extract<39:32>(v8029)
  t700 = extract<31:24>(v8029)
  t701 = extract<23:16>(v8029)
  t702 = extract<15:8>(v8029)
  t703 = extract<63:56>(v7336)
  t704 = extract<55:48>(v7336)
  t705 = extract<47:40>(v7336)
  t706 = extract<39:32>(v7336)
  t707 = extract<31:24>(v7336)
  t708 = extract<23:16>(v7336)
  t709 = extract<15:8>(v7336)
  t710 = extract<63:56>(v7344)
  t711 = extract<55:48>(v7344)
  t712 = extract<47:40>(v7344)
  t713 = extract<39:32>(v7344)
  t714 = extract<31:24>(v7344)
  t715 = extract<23:16>(v7344)
  t716 = extract<15:8>(v7344)
  t717 = extract<63:56>(v7402)
  t718 = extract<55:48>(v7402)
  t719 = extract<47:40>(v7402)
  t720 = extract<39:32>(v7402)
  t721 = extract<31:24>(v7402)
  t722 = extract<23:16>(v7402)
  t723 = extract<15:8>(v7402)
  t724 = extract<63:56>(zext<?>(v8349))
  t725 = extract<55:48>(zext<?>(v8349))
  t726 = extract<47:40>(zext<?>(v8349))
  t727 = extract<39:32>(zext<?>(v8349))
  t728 = extract<31:24>(zext<?>(v8349))
  t729 = extract<23:16>(zext<?>(v8349))
  t730 = extract<15:8>(v8349)
  t731 = extract<63:56>(v8361)
  t732 = extract<55:48>(v8361)
  t733 = extract<47:40>(v8361)
  t734 = extract<39:32>(v8361)
  t735 = extract<31:24>(v8361)
  t736 = extract<23:16>(v8361)
  t737 = extract<63:56>(v8375)
  t738 = extract<55:48>(v8375)
  t739 = extract<47:40>(v8375)
  t740 = extract<39:32>(v8375)
  t741 = extract<31:24>(v8375)
  t742 = extract<23:16>(v8375)
  t743 = extract<15:8>(v8375)
  t744 = extract<63:56>(v8422)
  t745 = extract<55:48>(v8422)
  t746 = extract<47:40>(v8422)
  t747 = extract<39:32>(v8422)
  t748 = extract<31:24>(v8422)
  t749 = extract<23:16>(v8422)
  t750 = extract<15:8>(v8422)
  t751 = extract<63:56>(v7374)
  t752 = extract<55:48>(v7374)
  t753 = extract<47:40>(v7374)
  t754 = extract<39:32>(v7374)
  t755 = extract<31:24>(v7374)
  t756 = extract<23:16>(v7374)
  t757 = extract<15:8>(v7374)
  t758 = extract<63:56>(v7509)
  t759 = extract<55:48>(v7509)
  t760 = extract<47:40>(v7509)
  t761 = extract<39:32>(v7509)
  t762 = extract<31:24>(v7509)
  t763 = extract<23:16>(v7509)
  t764 = extract<15:8>(v7509)
  t765 = extract<63:56>(v8500)
  t766 = extract<55:48>(v8500)
  t767 = extract<47:40>(v8500)
  t768 = extract<39:32>(v8500)
  t769 = extract<31:24>(v8500)
  t770 = extract<23:16>(v8500)
  t771 = extract<15:8>(v8500)
  t772 = extract<63:56>(v7358)
  t773 = extract<55:48>(v7358)
  t774 = extract<47:40>(v7358)
  t775 = extract<39:32>(v7358)
  t776 = extract<31:24>(v7358)
  t777 = extract<23:16>(v7358)
  t778 = extract<15:8>(v7358)
  t779 = extract<63:56>(v7360)
  t780 = extract<55:48>(v7360)
  t781 = extract<47:40>(v7360)
  t782 = extract<39:32>(v7360)
  t783 = extract<31:24>(v7360)
  t784 = extract<23:16>(v7360)
  t785 = extract<15:8>(v7360)
  t786 = extract<63:56>(v7366)
  t787 = extract<55:48>(v7366)
  t788 = extract<47:40>(v7366)
  t789 = extract<39:32>(v7366)
  t790 = extract<31:24>(v7366)
  t791 = extract<23:16>(v7366)
  t792 = extract<15:8>(v7366)
  t793 = extract<63:56>(v8497)
  t794 = extract<55:48>(v8497)
  t795 = extract<47:40>(v8497)
  t796 = extract<39:32>(v8497)
  t797 = extract<31:24>(v8497)
  t798 = extract<23:16>(v8497)
  t799 = extract<15:8>(v8497)
  t800 = extract<63:56>(v7376)
  t801 = extract<55:48>(v7376)
  t802 = extract<47:40>(v7376)
  t803 = extract<39:32>(v7376)
  t804 = extract<31:24>(v7376)
  t805 = extract<23:16>(v7376)
  t806 = extract<15:8>(v7376)
  t807 = extract<63:56>(v7505)
  t808 = extract<55:48>(v7505)
  t809 = extract<47:40>(v7505)
  t810 = extract<39:32>(v7505)
  t811 = extract<31:24>(v7505)
  t812 = extract<23:16>(v7505)
  t813 = extract<15:8>(v7505)
  t814 = extract<63:56>(v8899)
  t815 = extract<55:48>(v8899)
  t816 = extract<47:40>(v8899)
  t817 = extract<39:32>(v8899)
  t818 = extract<31:24>(v8899)
  t819 = extract<23:16>(v8899)
  t820 = extract<15:8>(v8899)
  t821 = extract<63:56>(v9056)
  t822 = extract<55:48>(v9056)
  t823 = extract<47:40>(v9056)
  t824 = extract<39:32>(v9056)
  t825 = extract<31:24>(v9056)
  t826 = extract<23:16>(v9056)
  t827 = extract<15:8>(v9056)
  t828 = extract<63:56>(v9086)
  t829 = extract<55:48>(v9086)
  t830 = extract<47:40>(v9086)
  t831 = extract<39:32>(v9086)
  t832 = extract<31:24>(v9086)
  t833 = extract<23:16>(v9086)
  t834 = extract<15:8>(v9086)
  t835 = extract<63:56>(v9099)
  t836 = extract<55:48>(v9099)
  t837 = extract<47:40>(v9099)
  t838 = extract<39:32>(v9099)
  t839 = extract<31:24>(v9099)
  t840 = extract<23:16>(v9099)
  t841 = extract<15:8>(v9099)
  t842 = extract<63:56>(v9112)
  t843 = extract<55:48>(v9112)
  t844 = extract<47:40>(v9112)
  t845 = extract<39:32>(v9112)
  t846 = extract<31:24>(v9112)
  t847 = extract<23:16>(v9112)
  t848 = extract<15:8>(v9112)
  t849 = extract<63:56>(v9125)
  t850 = extract<55:48>(v9125)
  t851 = extract<47:40>(v9125)
  t852 = extract<39:32>(v9125)
  t853 = extract<31:24>(v9125)
  t854 = extract<23:16>(v9125)
  t855 = extract<15:8>(v9125)
  t856 = extract<63:56>(v8912)
  t857 = extract<55:48>(v8912)
  t858 = extract<47:40>(v8912)
  t859 = extract<39:32>(v8912)
  t860 = extract<31:24>(v8912)
  t861 = extract<23:16>(v8912)
  t862 = extract<15:8>(v8912)
  t863 = (extract<31:0>(v9538) * 0x16ee)
  t864 = (extract<31:0>(v9664) * 0x11be25)
  t865 = (v9671 + v9657)
  t866 = (extract<31:0>(v9554) * 0x924e12)
  t867 = (v9676 + v9685)
  t868 = (extract<31:0>(v9699) + v9690)
  t869 = (extract<31:0>(v9715) + v9706)
  t870 = (v9587 - v9733)
  t871 = (v9740 - v9733)
  t872 = ((extract<31:0>(v9789) + v9722) + zext<?>(v9793))
  t873 = (v9799 << 0xa)
  t874 = (extract<31:0>(v9808) | v9817)
  t875 = (v9799 << 0x9)
  t876 = (v9825 & 0x40b835)
  t877 = (v9758 - v9751)
  t878 = ((extract<31:0>(v9767) + v9833) + zext<?>(v9851))
  t879 = (v9758 - v9866)
  t880 = (v9857 - (v9841 + zext<?>(v9875)))
  t881 = (v9881 + 0x605c1a)
  t882 = extract<63:56>(v9906)
  t883 = extract<55:48>(v9906)
  t884 = extract<47:40>(v9906)
  t885 = extract<39:32>(v9906)
  t886 = extract<31:24>(v9906)
  t887 = extract<23:16>(v9906)
  t888 = extract<15:8>(v9906)
  t889 = extract<63:56>(v10256)
  t890 = extract<55:48>(v10256)
  t891 = extract<47:40>(v10256)
  t892 = extract<39:32>(v10256)
  t893 = extract<31:24>(v10256)
  t894 = extract<23:16>(v10256)
  t895 = extract<15:8>(v10256)
  t896 = (v10351 - v10358)
  t897 = (extract<31:0>(v10370) & extract<31:0>(v10298))
  t898 = extract<63:56>(v10373)
  t899 = extract<55:48>(v10373)
  t900 = extract<47:40>(v10373)
  t901 = extract<39:32>(v10373)
  t902 = extract<31:24>(v10372)
  t903 = extract<23:16>(v10372)
  t904 = extract<15:8>(v10372)
  t905 = extract<63:56>(v10012)
  t906 = extract<55:48>(v10012)
  t907 = extract<47:40>(v10012)
  t908 = extract<39:32>(v10012)
  t909 = extract<31:24>(v10012)
  t910 = extract<23:16>(v10012)
  t911 = extract<15:8>(v10012)
  t912 = (v10700 - v10707)
  t913 = (0x1 & ((v10623 == 1) ? 0x1 : 0x0))
  t914 = zext<?>(v10721)
  t915 = (extract<31:0>(v10719) & v10722)
  t916 = extract<63:56>(v10726)
  t917 = extract<55:48>(v10726)
  t918 = extract<47:40>(v10726)
  t919 = extract<39:32>(v10726)
  t920 = extract<31:24>(v10725)
  t921 = extract<23:16>(v10725)
  t922 = extract<15:8>(v10725)
  t923 = extract<63:56>(v11289)
  t924 = extract<55:48>(v11289)
  t925 = extract<47:40>(v11289)
  t926 = extract<39:32>(v11289)
  t927 = extract<31:24>(v11289)
  t928 = extract<23:16>(v11289)
  t929 = extract<15:8>(v11289)
  t930 = (v11604 - v11611)
  t931 = extract<63:56>(v11784)
  t932 = extract<55:48>(v11784)
  t933 = extract<47:40>(v11784)
  t934 = extract<39:32>(v11784)
  t935 = extract<31:24>(v11784)
  t936 = extract<23:16>(v11784)
  t937 = extract<15:8>(v11784)
  t938 = extract<63:56>(v11952)
  t939 = extract<55:48>(v11952)
  t940 = extract<47:40>(v11952)
  t941 = extract<39:32>(v11952)
  t942 = extract<63:56>(v11974)
  t943 = extract<55:48>(v11974)
  t944 = extract<47:40>(v11974)
  t945 = extract<39:32>(v11974)
  t946 = extract<31:24>(v11974)
  t947 = extract<23:16>(v11974)
  t948 = extract<15:8>(v11974)
  t949 = extract<63:56>(v11993)
  t950 = extract<55:48>(v11993)
  t951 = extract<47:40>(v11993)
  t952 = extract<39:32>(v11993)
  t953 = extract<31:24>(v11993)
  t954 = extract<23:16>(v11993)
  t955 = extract<15:8>(v11993)
  t956 = extract<63:56>(v12050)
  t957 = extract<55:48>(v12050)
  t958 = extract<47:40>(v12050)
  t959 = extract<39:32>(v12050)
  t960 = extract<31:24>(v12050)
  t961 = extract<23:16>(v12050)
  t962 = extract<15:8>(v12050)
  t963 = extract<63:56>(v12069)
  t964 = extract<55:48>(v12069)
  t965 = extract<47:40>(v12069)
  t966 = extract<39:32>(v12069)
  t967 = extract<31:24>(v12069)
  t968 = extract<23:16>(v12069)
  t969 = extract<15:8>(v12069)
  t970 = extract<63:56>(v12092)
  t971 = extract<55:48>(v12092)
  t972 = extract<47:40>(v12092)
  t973 = extract<39:32>(v12092)
  t974 = extract<31:24>(v12092)
  t975 = extract<23:16>(v12092)
  t976 = extract<15:8>(v12092)
  t977 = extract<63:56>(v12139)
  t978 = extract<55:48>(v12139)
  t979 = extract<47:40>(v12139)
  t980 = extract<39:32>(v12139)
  t981 = extract<31:24>(v12139)
  t982 = extract<23:16>(v12139)
  t983 = extract<15:8>(v12139)
  t984 = extract<63:56>(v12210)
  t985 = extract<55:48>(v12210)
  t986 = extract<47:40>(v12210)
  t987 = extract<39:32>(v12210)
  t988 = extract<31:24>(v12210)
  t989 = extract<23:16>(v12210)
  t990 = extract<15:8>(v12210)
  t991 = extract<63:56>(v12243)
  t992 = extract<55:48>(v12243)
  t993 = extract<47:40>(v12243)
  t994 = extract<39:32>(v12243)
  t995 = extract<31:24>(v12243)
  t996 = extract<23:16>(v12243)
  t997 = extract<15:8>(v12243)
  t998 = extract<63:56>(v12278)
  t999 = extract<55:48>(v12278)
  t1000 = extract<47:40>(v12278)
  t1001 = extract<39:32>(v12278)
  t1002 = extract<31:24>(v12278)
  t1003 = extract<23:16>(v12278)
  t1004 = extract<15:8>(v12278)
  t1005 = extract<63:56>(v12482)
  t1006 = extract<55:48>(v12482)
  t1007 = extract<47:40>(v12482)
  t1008 = extract<39:32>(v12482)
  t1009 = extract<31:24>(v12482)
  t1010 = extract<23:16>(v12482)
  t1011 = extract<15:8>(v12482)
  t1012 = extract<63:56>(v12472)
  t1013 = extract<55:48>(v12472)
  t1014 = extract<47:40>(v12472)
  t1015 = extract<39:32>(v12472)
  t1016 = extract<31:24>(v12472)
  t1017 = extract<23:16>(v12472)
  t1018 = extract<15:8>(v12472)
  t1019 = extract<63:56>(v12630)
  t1020 = extract<55:48>(v12630)
  t1021 = extract<47:40>(v12630)
  t1022 = extract<39:32>(v12630)
  t1023 = extract<31:24>(v12630)
  t1024 = extract<23:16>(v12630)
  t1025 = extract<15:8>(v12630)
  t1026 = extract<63:56>(v12685)
  t1027 = extract<55:48>(v12685)
  t1028 = extract<47:40>(v12685)
  t1029 = extract<39:32>(v12685)
  t1030 = extract<31:24>(v12685)
  t1031 = extract<23:16>(v12685)
  t1032 = extract<15:8>(v12685)
  t1033 = extract<63:56>(v12798)
  t1034 = extract<55:48>(v12798)
  t1035 = extract<47:40>(v12798)
  t1036 = extract<39:32>(v12798)
  t1037 = extract<31:24>(v12798)
  t1038 = extract<23:16>(v12798)
  t1039 = extract<15:8>(v12798)
  t1040 = extract<63:56>(v12856)
  t1041 = extract<55:48>(v12856)
  t1042 = extract<47:40>(v12856)
  t1043 = extract<39:32>(v12856)
  t1044 = extract<31:24>(v12856)
  t1045 = extract<23:16>(v12856)
  t1046 = extract<15:8>(v12856)
  t1047 = extract<63:56>(v13044)
  t1048 = extract<55:48>(v13044)
  t1049 = extract<47:40>(v13044)
  t1050 = extract<39:32>(v13044)
  t1051 = extract<31:24>(v13044)
  t1052 = extract<23:16>(v13044)
  t1053 = extract<15:8>(v13044)
  t1054 = extract<63:56>(v13081)
  t1055 = extract<55:48>(v13081)
  t1056 = extract<47:40>(v13081)
  t1057 = extract<39:32>(v13081)
  t1058 = extract<31:24>(v13081)
  t1059 = extract<23:16>(v13081)
  t1060 = extract<15:8>(v13081)
  t1061 = extract<63:56>(v13263)
  t1062 = extract<55:48>(v13263)
  t1063 = extract<47:40>(v13263)
  t1064 = extract<39:32>(v13263)
  t1065 = extract<31:24>(v13263)
  t1066 = extract<23:16>(v13263)
  t1067 = extract<15:8>(v13263)
  t1068 = extract<63:56>(v13239)
  t1069 = extract<55:48>(v13239)
  t1070 = extract<47:40>(v13239)
  t1071 = extract<39:32>(v13239)
  t1072 = extract<31:24>(v13239)
  t1073 = extract<23:16>(v13239)
  t1074 = extract<15:8>(v13239)
  t1075 = extract<63:56>(v13261)
  t1076 = extract<55:48>(v13261)
  t1077 = extract<47:40>(v13261)
  t1078 = extract<39:32>(v13261)
  t1079 = extract<31:24>(v13261)
  t1080 = extract<23:16>(v13261)
  t1081 = extract<15:8>(v13261)
  t1082 = extract<63:56>(v13247)
  t1083 = extract<55:48>(v13247)
  t1084 = extract<47:40>(v13247)
  t1085 = extract<39:32>(v13247)
  t1086 = extract<31:24>(v13247)
  t1087 = extract<23:16>(v13247)
  t1088 = extract<15:8>(v13247)
  t1089 = extract<63:56>(v13279)
  t1090 = extract<55:48>(v13279)
  t1091 = extract<47:40>(v13279)
  t1092 = extract<39:32>(v13279)
  t1093 = extract<31:24>(v13279)
  t1094 = extract<23:16>(v13279)
  t1095 = extract<15:8>(v13279)
  t1096 = extract<63:56>(v13269)
  t1097 = extract<55:48>(v13269)
  t1098 = extract<47:40>(v13269)
  t1099 = extract<39:32>(v13269)
  t1100 = extract<31:24>(v13269)
  t1101 = extract<23:16>(v13269)
  t1102 = extract<15:8>(v13269)
  t1103 = extract<63:56>(v13277)
  t1104 = extract<55:48>(v13277)
  t1105 = extract<47:40>(v13277)
  t1106 = extract<39:32>(v13277)
  t1107 = extract<31:24>(v13277)
  t1108 = extract<23:16>(v13277)
  t1109 = extract<15:8>(v13277)
  t1110 = (v13409 - v13506)
  t1111 = extract<63:56>(v13283)
  t1112 = extract<55:48>(v13283)
  t1113 = extract<47:40>(v13283)
  t1114 = extract<39:32>(v13283)
  t1115 = extract<31:24>(v13283)
  t1116 = extract<23:16>(v13283)
  t1117 = extract<15:8>(v13283)
  t1118 = (v13411 - v13496)
  t1119 = extract<7:0>(v13576)
  t1120 = (0x2 * extract<7:0>(v13576))
  t1121 = (0x3 * extract<7:0>(v13576))
  t1122 = (0x4 * extract<7:0>(v13576))
  t1123 = (0x5 * extract<7:0>(v13576))
  t1124 = (0x6 * extract<7:0>(v13576))
  t1125 = (0x7 * extract<7:0>(v13576))
  t1126 = (0x8 * extract<7:0>(v13576))
  t1127 = (0x9 * extract<7:0>(v13576))
  t1128 = (0xa * extract<7:0>(v13576))
  t1129 = (0xb * extract<7:0>(v13576))
  t1130 = (0xc * extract<7:0>(v13576))
  t1131 = (0xd * extract<7:0>(v13576))
  t1132 = (0xe * extract<7:0>(v13576))
  t1133 = (0xf * extract<7:0>(v13576))
  t1134 = (0x10 * extract<7:0>(v13576))
  t1135 = (0x11 * extract<7:0>(v13576))
  t1136 = (0x12 * extract<7:0>(v13576))
  t1137 = (0x13 * extract<7:0>(v13576))
  t1138 = (0x14 * extract<7:0>(v13576))
  t1139 = (0x15 * extract<7:0>(v13576))
  t1140 = (0x16 * extract<7:0>(v13576))
  t1141 = (0x17 * extract<7:0>(v13576))
  t1142 = (0x18 * extract<7:0>(v13576))
  t1143 = (0x19 * extract<7:0>(v13576))
  t1144 = (0x1a * extract<7:0>(v13576))
  t1145 = (0x1b * extract<7:0>(v13576))
  t1146 = (0x1c * extract<7:0>(v13576))
  t1147 = (0x1d * extract<7:0>(v13576))
  t1148 = (0x1e * extract<7:0>(v13576))
  t1149 = (0x1f * extract<7:0>(v13576))
  t1150 = (0x20 * extract<7:0>(v13576))
  t1151 = (0x21 * extract<7:0>(v13576))
  t1152 = (0x22 * extract<7:0>(v13576))
  t1153 = (0x23 * extract<7:0>(v13576))
  t1154 = (0x24 * extract<7:0>(v13576))
  t1155 = (0x25 * extract<7:0>(v13576))
  t1156 = (0x26 * extract<7:0>(v13576))
  t1157 = (0x27 * extract<7:0>(v13576))
  t1158 = (0x28 * extract<7:0>(v13576))
  t1159 = (0x29 * extract<7:0>(v13576))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f50b8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ef8d7d: mov rbp, rsp
    rbp = v2770;

    // 0x141ef8d87: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x141ef8d8f: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141ef8dd3: mov rdi, rdx
    rdi = v2863;

    // 0x141ef8dda: add rsi, qword ptr [r12 + 0xf8]
    rsi = t1;

    // 0x141ef8de9: mov rcx, rax
    rcx = v2886;

    // 0x141ef8dec: sub rcx, rsi
    rcx = t2;

    // 0x141ef8df9: add rdx, rcx
    rdx = t3;

    // 0x141ef8dfc: imul rdx, rdi
    rdx = v2900;

    // 0x141ef8e0a: mov r9, r13
    r9 = v2792;

    // 0x141ef8e0d: xor r9, rdi
    r9 = v2912;

    // 0x141ef8e14: mov rcx, r9
    rcx = v2923;

    // 0x141ef8e1b: mov r8, r9
    r8 = v2923;

    // 0x141ef8e25: add rdx, rsi
    rdx = t4;

    // 0x141ef8e39: mov r9, r13
    r9 = v2792;

    // 0x141ef8e3c: xor r9, rsi
    r9 = v2971;

    // 0x141ef8e43: mov rcx, r9
    rcx = v2982;

    // 0x141ef8e4a: mov rdi, r9
    rdi = v2982;

    // 0x141ef8e75: mov r8, r13
    r8 = v2792;

    // 0x141ef8e78: xor r8, rsi
    r8 = v3038;

    // 0x141ef8e7f: mov rcx, r8
    rcx = v3049;

    // 0x141ef8e86: mov r10, r8
    r10 = v3049;

    // 0x141ef8e90: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x141ef8edd: or rcx, r11
    rcx = v3031;

    // 0x141ef8eed: mov r14, r13
    r14 = v2792;

    // 0x141ef8ef0: xor r14, r11
    r14 = v3174;

    // 0x141ef8ef7: mov rcx, r14
    rcx = v3185;

    // 0x141ef8efe: mov r15, r14
    r15 = v3185;

    // 0x141ef8f30: imul rcx, r11
    rcx = v3253;

    // 0x141ef8f34: mov r14, r11
    r14 = v3246;

    // 0x141ef8f45: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2794;

    // 0x141ef8f62: imul r11, qword ptr [rbp - 8]
    r11 = v3301;

    // 0x141ef8f7f: mov rbx, qword ptr [r12]
    rbx = v2710;

    // 0x141ef8f8a: mov rbx, qword ptr [r12 + 8]
    rbx = v2048;

    // 0x141ef8fae: mov rbx, qword ptr [r12 + 0x30]
    rbx = v2050;

    // 0x141ef8fc6: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2054;

    // 0x141ef8fea: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x141ef8ff6: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x141ef9002: mov rbx, qword ptr [r12 + 0x100]
    rbx = v2055;

    // 0x141ef9011: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2049;

    // 0x141ef9031: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3078;

    // 0x141ef904f: add r9, r10
    r9 = v3575;

    // 0x141ef9064: sub rax, rcx
    rax = v2886;

    // 0x141ef9067: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2822;

    // 0x141ef906b: or rcx, r15
    rcx = v3330;

    // 0x141ef9093: mov r8, rbx
    r8 = v3533;

    // 0x141ef90ad: mov r15, rsi
    r15 = v3274;

    // 0x141ef90c4: mov r9, rcx
    r9 = v3711;

    // 0x141ef90c7: mov r10, rcx
    r10 = v3711;

    // 0x141ef90ca: xor r9, rsi
    r9 = v3724;

    // 0x141ef90d1: mov rcx, r9
    rcx = v3737;

    // 0x141ef90d8: mov r12, r9
    r12 = v3737;

    // 0x141ef9100: mov r8, r10
    r8 = v3728;

    // 0x141ef9103: mov r11, r10
    r11 = v3728;

    // 0x141ef9106: xor r8, rsi
    r8 = v3787;

    // 0x141ef910d: mov rcx, r8
    rcx = v3800;

    // 0x141ef9114: mov r10, r8
    r10 = v3800;

    // 0x141ef9125: mov rsi, r14
    rsi = v3259;

    // 0x141ef9128: imul rsi, rax
    rsi = v3672;

    // 0x141ef9152: mov r10, r11
    r10 = v3791;

    // 0x141ef9159: xor r10, r8
    r10 = v3882;

    // 0x141ef9160: mov rcx, r10
    rcx = v3904;

    // 0x141ef9167: mov r14, r10
    r14 = v3904;

    // 0x141ef9199: or rcx, r9
    rcx = v3862;

    // 0x141ef91aa: mov r10, r11
    r10 = v3791;

    // 0x141ef91ad: xor r10, r9
    r10 = v3996;

    // 0x141ef91b4: mov rcx, r10
    rcx = v4007;

    // 0x141ef91bb: mov r14, r10
    r14 = v4007;

    // 0x141ef91f9: imul rdx, rcx
    rdx = v3768;

    // 0x141ef9200: add rax, rdx
    rax = v4106;

    // 0x141ef9203: mov r9, qword ptr [rbp - 8]
    r9 = v2863;

    // 0x141ef9207: imul rax, r9
    rax = v4118;

    // 0x141ef9237: mov r8, qword ptr [rbp - 0x18]
    r8 = v3330;

    // 0x141ef923f: add rdi, rdx
    rdi = v4191;

    // 0x141ef9273: imul rdx, r9
    rdx = v4252;

    // 0x141ef92af: add rcx, rsi
    rcx = v4317;

    // 0x141ef92c3: xor r13, rax
    r13 = v4348;

    // 0x141ef92ca: mov rcx, r13
    rcx = v4357;

    // 0x141ef92d1: mov rsi, r13
    rsi = v4357;

    // 0x141ef92de: mov r10, rsi
    r10 = v4386;

    // 0x141ef92eb: mov r9, qword ptr [rbp - 0x70]
    r9 = v3460;

    // 0x141ef92ef: mov r8, r9
    r8 = v4397;

    // 0x141ef92f2: xor r8, rsi
    r8 = t5;

    // 0x141ef92f5: imul r8, rsi
    r8 = t6;

    // 0x141ef92f9: mov rcx, r8
    rcx = v4408;

    // 0x141ef92fc: shr rcx, 0x3c
    rcx = t7;

    // 0x141ef9300: mov rdx, r8
    rdx = v4408;

    // 0x141ef9303: shr rdx, 0x20
    rdx = t8;

    // 0x141ef9307: shr rdx, cl
    rdx = t9;

    // 0x141ef9319: xor rdx, r8
    rdx = t10;

    // 0x141ef931c: imul rdx, rsi
    rdx = t11;

    // 0x141ef932a: mov rdi, r9
    rdi = v4397;

    // 0x141ef932d: xor rdi, rsi
    rdi = t12;

    // 0x141ef9330: imul rdi, rsi
    rdi = t13;

    // 0x141ef9334: mov rcx, rdi
    rcx = v4481;

    // 0x141ef9337: shr rcx, 0x3c
    rcx = t14;

    // 0x141ef933b: mov rax, rdi
    rax = v4481;

    // 0x141ef933e: shr rax, 0x20
    rax = t15;

    // 0x141ef9342: shr rax, cl
    rax = t16;

    // 0x141ef9345: xor rax, rdi
    rax = t17;

    // 0x141ef9348: imul rax, rsi
    rax = t18;

    // 0x141ef934c: xor rdx, rax
    rdx = t19;

    // 0x141ef9359: mov rdi, r9
    rdi = v4397;

    // 0x141ef935c: xor rdi, rsi
    rdi = t20;

    // 0x141ef935f: imul rdi, rsi
    rdi = t21;

    // 0x141ef9363: mov rcx, rdi
    rcx = v4539;

    // 0x141ef9366: shr rcx, 0x3c
    rcx = t22;

    // 0x141ef936a: mov r8, rdi
    r8 = v4539;

    // 0x141ef936d: shr r8, 0x20
    r8 = t23;

    // 0x141ef9371: shr r8, cl
    r8 = t24;

    // 0x141ef937e: xor rcx, rdx
    rcx = t25;

    // 0x141ef9381: xor r8, rdi
    r8 = t26;

    // 0x141ef9384: imul r8, rsi
    r8 = t27;

    // 0x141ef9388: xor r8, rax
    r8 = t28;

    // 0x141ef9395: xor rdi, r8
    rdi = t29;

    // 0x141ef93a5: imul rsi, qword ptr [rbp - 0x48]
    rsi = v4606;

    // 0x141ef93ac: or rdi, rcx
    rdi = t30;

    // 0x141ef93af: sete dl
    rdx = t31;

    // 0x141ef93bc: mov r8, r9
    r8 = v4397;

    // 0x141ef93bf: mov r10, r9
    r10 = v4397;

    // 0x141ef93c2: xor r8, rdi
    r8 = t32;

    // 0x141ef93c5: imul r8, rdi
    r8 = t33;

    // 0x141ef93c9: mov rcx, r8
    rcx = v4647;

    // 0x141ef93cc: shr rcx, 0x3c
    rcx = t34;

    // 0x141ef93d0: mov r9, r8
    r9 = v4647;

    // 0x141ef93d3: shr r9, 0x20
    r9 = t35;

    // 0x141ef93d7: shr r9, cl
    r9 = t36;

    // 0x141ef93da: xor r9, r8
    r9 = t37;

    // 0x141ef93dd: imul r9, rdi
    r9 = t38;

    // 0x141ef93e1: xor r9, rax
    r9 = t39;

    // 0x141ef93f3: sete dil
    rdi = t40;

    // 0x141ef93f7: mov rbx, rdi
    rbx = v4711;

    // 0x141ef9404: mov r8, r10
    r8 = v4638;

    // 0x141ef9407: xor r8, rdi
    r8 = t41;

    // 0x141ef940a: imul r8, rdi
    r8 = t42;

    // 0x141ef940e: mov rcx, r8
    rcx = v4726;

    // 0x141ef9411: shr rcx, 0x3c
    rcx = t43;

    // 0x141ef9415: mov r9, r8
    r9 = v4726;

    // 0x141ef9418: shr r9, 0x20
    r9 = t44;

    // 0x141ef941c: shr r9, cl
    r9 = t45;

    // 0x141ef941f: and ebx, edx
    rbx = t46;

    // 0x141ef9425: xor r9, r8
    r9 = t47;

    // 0x141ef9428: imul r9, rdi
    r9 = t48;

    // 0x141ef942c: xor r9, rax
    r9 = t49;

    // 0x141ef942f: sub r9, rsi
    r9 = t50;

    // 0x141ef943c: add rdx, r9
    rdx = t51;

    // 0x141ef943f: imul rdx, rbx
    rdx = t52;

    // 0x141ef944d: mov r13, qword ptr [rbp - 0x40]
    r13 = v3608;

    // 0x141ef9451: mov r8, r13
    r8 = v4816;

    // 0x141ef9454: xor r8, rdi
    r8 = v4814;

    // 0x141ef945b: mov rcx, r8
    rcx = v4827;

    // 0x141ef9462: mov rax, r8
    rax = v4827;

    // 0x141ef946c: add rdx, rsi
    rdx = t53;

    // 0x141ef9480: mov rdi, r13
    rdi = v4816;

    // 0x141ef9483: xor rdi, rsi
    rdi = v4875;

    // 0x141ef948a: mov rcx, rdi
    rcx = v4886;

    // 0x141ef9491: mov r8, rdi
    r8 = v4886;

    // 0x141ef94bc: mov r8, r13
    r8 = v4816;

    // 0x141ef94bf: xor r8, rdi
    r8 = v4942;

    // 0x141ef94c6: mov rcx, r8
    rcx = v4953;

    // 0x141ef94cd: mov r9, r8
    r9 = v4953;

    // 0x141ef94ee: mov rbx, r15
    rbx = v3701;

    // 0x141ef94f3: mov r9, qword ptr [rbp - 8]
    r9 = v2863;

    // 0x141ef9508: sub r11, rdx
    r11 = t54;

    // 0x141ef950b: imul r11, rdi
    r11 = v5035;

    // 0x141ef9520: mov r8, r13
    r8 = v4816;

    // 0x141ef9523: xor r8, rdi
    r8 = v5056;

    // 0x141ef952a: mov rcx, r8
    rcx = v5067;

    // 0x141ef9531: mov r10, r8
    r10 = v5067;

    // 0x141ef9566: mov r15, rsi
    r15 = v5139;

    // 0x141ef9577: mov rdi, r13
    rdi = v4816;

    // 0x141ef957a: xor rdi, rsi
    rdi = v5159;

    // 0x141ef9581: mov rcx, rdi
    rcx = v5170;

    // 0x141ef9588: mov r8, rdi
    r8 = v5170;

    // 0x141ef95a3: mov rax, r8
    rax = v5210;

    // 0x141ef95a6: sub rax, rdx
    rax = t55;

    // 0x141ef95a9: sub rax, r11
    rax = t56;

    // 0x141ef95b6: add r14, rax
    r14 = t57;

    // 0x141ef95b9: mov r10, qword ptr [rbp - 0x38]
    r10 = v4088;

    // 0x141ef95ce: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3791;

    // 0x141ef95d2: xor rdi, rax
    rdi = v5276;

    // 0x141ef95d9: mov rcx, rdi
    rcx = v5287;

    // 0x141ef95e0: mov rsi, rdi
    rsi = v5287;

    // 0x141ef95f8: sub rsi, rdx
    rsi = t58;

    // 0x141ef9602: sub rsi, r11
    rsi = t59;

    // 0x141ef9605: sub rsi, r14
    rsi = v5357;

    // 0x141ef9612: add r8, rsi
    r8 = t60;

    // 0x141ef9615: imul r8, r10
    r8 = v5375;

    // 0x141ef9619: lea rax, [r11 + r14]
    rax = v5043;

    // 0x141ef9621: lea r10, [rax + rdx]
    r10 = t61;

    // 0x141ef9625: add r10, r8
    r10 = t62;

    // 0x141ef9632: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3408;

    // 0x141ef9639: mov r15, r9
    r15 = v5412;

    // 0x141ef9643: mov rcx, r15
    rcx = v5423;

    // 0x141ef964a: mov rax, r15
    rax = v5423;

    // 0x141ef965e: sub rdi, r10
    rdi = t63;

    // 0x141ef9672: mov r15, r9
    r15 = v5412;

    // 0x141ef967c: mov rcx, r15
    rcx = v5484;

    // 0x141ef9683: mov r10, r15
    r10 = v5484;

    // 0x141ef96a1: mov r15, r9
    r15 = v5412;

    // 0x141ef96ab: mov rcx, r15
    rcx = v5542;

    // 0x141ef96b2: mov r12, r15
    r12 = v5542;

    // 0x141ef96ed: mov r15, r9
    r15 = v5412;

    // 0x141ef96f7: mov rcx, r15
    rcx = v5625;

    // 0x141ef96fe: mov r12, r15
    r12 = v5625;

    // 0x141ef971f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3330;

    // 0x141ef9726: mov r12, rbx
    r12 = v5009;

    // 0x141ef973d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2792;

    // 0x141ef9741: mov r10, qword ptr [rbp - 0x58]
    r10 = v3638;

    // 0x141ef975d: mov rcx, r9
    rcx = v5747;

    // 0x141ef9764: mov r11, r9
    r11 = v5747;

    // 0x141ef9767: mov r15, r9
    r15 = v5747;

    // 0x141ef977b: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4205;

    // 0x141ef9782: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4329;

    // 0x141ef9799: mov rax, r11
    rax = v5813;

    // 0x141ef979c: sub rax, rdx
    rax = t64;

    // 0x141ef979f: sub rax, qword ptr [rbp - 0x98]
    rax = t65;

    // 0x141ef97a6: sub rax, r14
    rax = v5830;

    // 0x141ef97a9: sub rax, r8
    rax = t66;

    // 0x141ef97ac: sub rax, rdi
    rax = v5846;

    // 0x141ef97b9: add rcx, rax
    rcx = t67;

    // 0x141ef97bc: add rdx, qword ptr [rbp - 0x88]
    rdx = t68;

    // 0x141ef97c3: add rdx, qword ptr [rbp - 8]
    rdx = t69;

    // 0x141ef97c7: add rdx, r8
    rdx = t70;

    // 0x141ef97ca: add rdx, rdi
    rdx = v5888;

    // 0x141ef97d7: add rax, rdx
    rax = t71;

    // 0x141ef97de: add rax, rcx
    rax = v5906;

    // 0x141ef97e1: mov rsi, rax
    rsi = v5918;

    // 0x141ef97f5: mov r13, r12
    r13 = v5685;

    // 0x141ef97fc: mov r9, qword ptr [rbp - 0x40]
    r9 = v3608;

    // 0x141ef9800: sub rax, r9
    rax = v5950;

    // 0x141ef981a: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3356;

    // 0x141ef9821: imul rax, rdi
    rax = t72;

    // 0x141ef982f: imul rdx, rdi
    rdx = t73;

    // 0x141ef9833: sub rdi, r9
    rdi = v5980;

    // 0x141ef9836: mov r8, qword ptr [rbp - 0x20]
    r8 = v5139;

    // 0x141ef983a: or r8, qword ptr [rbp - 0x68]
    r8 = v5015;

    // 0x141ef9842: mov r14, qword ptr [rbp - 0x10]
    r14 = v4756;

    // 0x141ef9846: or r14, qword ptr [rbp - 0x48]
    r14 = t74;

    // 0x141ef984a: or r14, r8
    r14 = t75;

    // 0x141ef984d: imul rdi, r14
    rdi = t76;

    // 0x141ef9851: mov r8, rcx
    r8 = v5970;

    // 0x141ef9854: sub r8, rdi
    r8 = t77;

    // 0x141ef9857: add rdi, r9
    rdi = v6036;

    // 0x141ef985a: mov r10, qword ptr [rbp - 0x38]
    r10 = v5258;

    // 0x141ef985e: imul r8, r10
    r8 = v6042;

    // 0x141ef9862: sub rax, rdi
    rax = t78;

    // 0x141ef9865: sub rdx, rdi
    rdx = t79;

    // 0x141ef9868: add rdi, r8
    rdi = t80;

    // 0x141ef986b: sub rax, r8
    rax = t81;

    // 0x141ef986e: sub rdx, r8
    rdx = t82;

    // 0x141ef9871: mov r12, qword ptr [rbp - 0x50]
    r12 = v5694;

    // 0x141ef9879: add rdi, rax
    rdi = v6080;

    // 0x141ef987c: sub rdx, rax
    rdx = v6096;

    // 0x141ef9883: add rdx, rdi
    rdx = v6110;

    // 0x141ef9886: mov rax, qword ptr [rbp - 0x60]
    rax = v2673;

    // 0x141ef9891: mov rsi, rax
    rsi = v6138;

    // 0x141ef9894: mov r15, qword ptr [rbp - 0xe8]
    r15 = v3369;

    // 0x141ef989b: mov rax, r15
    rax = v6164;

    // 0x141ef98bd: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3382;

    // 0x141ef98cc: add r8, rdx
    r8 = v6181;

    // 0x141ef98cf: add r8, rdi
    r8 = v6174;

    // 0x141ef98d2: add rax, r15
    rax = v6164;

    // 0x141ef98e0: mov rax, qword ptr [rbp - 0x30]
    rax = v2822;

    // 0x141ef98e4: or rax, r12
    rax = v6104;

    // 0x141ef98e7: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3869;

    // 0x141ef98ee: or rdx, rax
    rdx = v6251;

    // 0x141ef98f1: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3967;

    // 0x141ef98f8: or r9, qword ptr [rbp - 0xc0]
    r9 = v4071;

    // 0x141ef98ff: or r9, rdx
    r9 = v6260;

    // 0x141ef990c: mov r15, r13
    r15 = v5948;

    // 0x141ef991f: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3395;

    // 0x141ef9926: lea rdi, [rdx + r8]
    rdi = t83;

    // 0x141ef9938: imul rdi, r8
    rdi = t84;

    // 0x141ef993c: add rdi, rdx
    rdi = t85;

    // 0x141ef993f: sub rdi, r9
    rdi = v6318;

    // 0x141ef9942: add r9, rax
    r9 = v6287;

    // 0x141ef9956: add rax, rdi
    rax = v6344;

    // 0x141ef9967: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3421;

    // 0x141ef996e: imul rax, rdx
    rax = t86;

    // 0x141ef9972: mov r8, qword ptr [rbp - 0x40]
    r8 = v3608;

    // 0x141ef9976: sub rdx, r8
    rdx = v6377;

    // 0x141ef9979: mov rdi, r14
    rdi = v6029;

    // 0x141ef997c: imul rdi, rdx
    rdi = t87;

    // 0x141ef9980: sub rcx, rdi
    rcx = t88;

    // 0x141ef9983: mov r13, r10
    r13 = v6058;

    // 0x141ef9986: imul rcx, r10
    rcx = v6399;

    // 0x141ef998a: add rcx, rdi
    rcx = t89;

    // 0x141ef998d: sub rdx, rcx
    rdx = t90;

    // 0x141ef9990: sub rax, rcx
    rax = t91;

    // 0x141ef9993: add rcx, r8
    rcx = v6413;

    // 0x141ef999a: add rcx, rdx
    rcx = v6437;

    // 0x141ef999d: sub rax, r8
    rax = v6429;

    // 0x141ef99a0: sub rax, rdx
    rax = v6457;

    // 0x141ef99a7: add rax, rcx
    rax = v6449;

    // 0x141ef99ae: mov r9, qword ptr [rbp - 0x108]
    r9 = v3434;

    // 0x141ef99b5: mov rcx, r9
    rcx = v6496;

    // 0x141ef99ca: mov rax, rcx
    rax = v6500;

    // 0x141ef99de: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3447;

    // 0x141ef99ed: add rdi, rdx
    rdi = v6520;

    // 0x141ef99f0: add rdi, r8
    rdi = v6526;

    // 0x141ef99f3: add rax, r9
    rax = v6496;

    // 0x141ef9a25: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3499;

    // 0x141ef9a2c: imul r8, rdi
    r8 = t92;

    // 0x141ef9a30: sub rdi, rsi
    rdi = t93;

    // 0x141ef9a3d: add rdi, rcx
    rdi = t94;

    // 0x141ef9a40: imul r14, rdi
    r14 = t95;

    // 0x141ef9a44: add rsi, r14
    rsi = t96;

    // 0x141ef9a4b: sub rax, rsi
    rax = t97;

    // 0x141ef9a5c: add r10, rax
    r10 = t98;

    // 0x141ef9a5f: sub rdi, r14
    rdi = t99;

    // 0x141ef9a62: mov rdx, r13
    rdx = v6407;

    // 0x141ef9a65: imul r10, r13
    r10 = v6682;

    // 0x141ef9a69: sub rdi, r10
    rdi = t100;

    // 0x141ef9a6c: mov rbx, r12
    rbx = v6104;

    // 0x141ef9a73: sub r8, rsi
    r8 = t101;

    // 0x141ef9a76: sub r8, r10
    r8 = t102;

    // 0x141ef9a79: sub r8, rdi
    r8 = v6726;

    // 0x141ef9a7c: add r8, rcx
    r8 = t103;

    // 0x141ef9a89: mov rax, qword ptr [rbp - 0xd0]
    rax = v4441;

    // 0x141ef9a93: imul rsi, qword ptr [rbp - 0x68]
    rsi = v6754;

    // 0x141ef9a9b: mov rax, qword ptr [rbp - 0xa0]
    rax = v5210;

    // 0x141ef9abe: sub r11, rcx
    r11 = v6809;

    // 0x141ef9ace: mov r12, rax
    r12 = v6827;

    // 0x141ef9adb: imul rax, qword ptr [rbp - 0x48]
    rax = v6837;

    // 0x141ef9aed: imul r15, qword ptr [rbp - 0x10]
    r15 = t104;

    // 0x141ef9af2: sub rax, r15
    rax = t105;

    // 0x141ef9aff: add r13, rax
    r13 = t106;

    // 0x141ef9b02: imul r13, qword ptr [rbp - 8]
    r13 = v6867;

    // 0x141ef9b07: sub rax, r13
    rax = t107;

    // 0x141ef9b14: add r11, rax
    r11 = t108;

    // 0x141ef9b17: imul r11, rdx
    r11 = v6889;

    // 0x141ef9b1b: sub rax, r11
    rax = t109;

    // 0x141ef9b28: add r9, rax
    r9 = t110;

    // 0x141ef9b2f: sub rax, r9
    rax = v6901;

    // 0x141ef9b3c: add r14, rax
    r14 = t111;

    // 0x141ef9b3f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5795;

    // 0x141ef9b53: or rdx, rbx
    rdx = v6712;

    // 0x141ef9b60: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3460;

    // 0x141ef9b64: imul r12, rcx
    r12 = t112;

    // 0x141ef9b6c: add r12, rcx
    r12 = v6975;

    // 0x141ef9b6f: mov rax, qword ptr [rbp - 0x60]
    rax = v2673;

    // 0x141ef9b84: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2792;

    // 0x141ef9b90: add r12, rcx
    r12 = v7008;

    // 0x141ef9b9a: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3486;

    // 0x141ef9ba1: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3608;

    // 0x141ef9ba5: sub rbx, rcx
    rbx = t113;

    // 0x141ef9ba8: imul rbx, qword ptr [rbp - 8]
    rbx = v7041;

    // 0x141ef9bad: mov rax, qword ptr [rbp - 0x28]
    rax = v6596;

    // 0x141ef9bb1: sub rax, rcx
    rax = t114;

    // 0x141ef9bb4: sub rax, rbx
    rax = t115;

    // 0x141ef9bc1: add r12, rax
    r12 = t116;

    // 0x141ef9bc4: imul r12, qword ptr [rbp - 0x38]
    r12 = v7073;

    // 0x141ef9bc9: add r12, rbx
    r12 = t117;

    // 0x141ef9bcc: add rcx, r12
    rcx = t118;

    // 0x141ef9bcf: neg r12
    r12 = t119;

    // 0x141ef9bd6: add r12, rcx
    r12 = v7093;

    // 0x141ef9bd9: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2673;

    // 0x141ef9be4: add r10, qword ptr [rbp - 0x30]
    r10 = t120;

    // 0x141ef9be8: add r10, rdi
    r10 = v7134;

    // 0x141ef9bf5: add rax, r10
    rax = t121;

    // 0x141ef9bf8: add rax, r8
    rax = v7152;

    // 0x141ef9c09: add rsi, qword ptr [rbp - 0x20]
    rsi = v7179;

    // 0x141ef9c1a: add rax, qword ptr [rbp - 0x10]
    rax = v7197;

    // 0x141ef9c25: mov r12, rcx
    r12 = v7121;

    // 0x141ef9c32: imul rax, qword ptr [rbp - 0x48]
    rax = v7226;

    // 0x141ef9c3b: add rax, r15
    rax = t122;

    // 0x141ef9c3e: add rax, r13
    rax = t123;

    // 0x141ef9c41: add rax, r11
    rax = t124;

    // 0x141ef9c44: add rax, r9
    rax = v7256;

    // 0x141ef9c47: add rax, qword ptr [rbp - 0x18]
    rax = t125;

    // 0x141ef9c55: add rcx, r14
    rcx = v7280;

    // 0x141ef9c58: add rcx, rax
    rcx = t126;

    // 0x141ef9c62: pop rbp
    rbp = v2057;

    // 0x1403e1d0c: mov rsp, r12
    rsp = v7224;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6130;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6356;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6477;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6985;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7018;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7113;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7160;

    // 0x14027c200: mov rax, rcx
    rax = v7324;

    // 0x14027c203: movzx edx, dl
    rdx = t127;

    // 0x14027c210: imul rdx, r9
    rdx = t128;

    // 0x14027c214: movq xmm0, rdx
    zmm0 = t129;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = t130;

    // 0x14027c23b: add r8, rcx
    r8 = t131;

    // 0x14027c23e: add rcx, 0x10
    rcx = t132;

    // 0x14027c242: and rcx, 0xfffffffffffffff0
    rcx = t133;

    // 0x14027c246: sub r8, rcx
    r8 = t134;

    // 0x14027c24f: lea rdx, [rcx + r8 - 0x10]
    rdx = t135;

    // 0x14027c254: lea r9, [rcx + r8 - 0x30]
    r9 = t136;

    // 0x14027c259: and r9, 0xfffffffffffffff0
    r9 = t137;

    // 0x14027c25d: shr r8, 6
    r8 = t138;

    // 0x14027c268: add rcx, 0x40
    rcx = t139;

    // 0x14027c26c: dec r8
    r8 = t140;

    // 0x14027c268: add rcx, 0x40
    rcx = t141;

    // 0x14027c26c: dec r8
    r8 = t142;

    // 0x14027c268: add rcx, 0x40
    rcx = t143;

    // 0x14027c26c: dec r8
    r8 = t144;

    // 0x14027c268: add rcx, 0x40
    rcx = t145;

    // 0x14027c26c: dec r8
    r8 = t146;

    // 0x14027c268: add rcx, 0x40
    rcx = t147;

    // 0x14027c26c: dec r8
    r8 = t148;

    // 0x14027c268: add rcx, 0x40
    rcx = t149;

    // 0x14027c26c: dec r8
    r8 = t150;

    // 0x14038d0a5: pop rax
    rax = t151;

    // 0x14038d0ae: pop rax
    rax = v7402;

    // 0x14038d0c9: pop rax
    rax = v8375;

    // 0x14038d18b: pop rbx
    rbx = v7374;

    // 0x14038d18c: pop rax
    rax = v8422;

    // 0x1412eb7d5: mov rax, qword ptr [r12]
    rax = v8771;

    // 0x14291c9c8: mov rbp, rsp
    rbp = v8864;

    // 0x14291c9d2: mov rax, qword ptr [r12]
    rax = v8804;

    // 0x14291c9da: mov rax, qword ptr [r12 + 8]
    rax = v8021;

    // 0x14291c9e3: mov r10, qword ptr [r12 + 0x50]
    r10 = v7336;

    // 0x14291c9e8: mov rsi, qword ptr [r12 + 0x198]
    rsi = v8825;

    // 0x14291c9f7: mov rax, rcx
    rax = v8916;

    // 0x14291c9fa: sub rax, r10
    rax = t152;

    // 0x14291ca10: mov r8, rdi
    r8 = v8945;

    // 0x14291ca26: mov r15, rdi
    r15 = v8966;

    // 0x14291ca47: mov rdx, rdi
    rdx = v8998;

    // 0x14291ca4a: or rdx, r8
    rdx = v8947;

    // 0x14291ca4d: mov r14, r8
    r14 = v8947;

    // 0x14291ca54: mov rdi, rdx
    rdi = v9013;

    // 0x14291ca69: mov r8, qword ptr [r12 + 0x30]
    r8 = v8029;

    // 0x14291ca75: mov r9, qword ptr [r12 + 0xa8]
    r9 = v8409;

    // 0x14291ca7d: mov r8, qword ptr [r12 + 0xc0]
    r8 = v8484;

    // 0x14291ca8c: mov r11, qword ptr [r12 + 0xf0]
    r11 = v8500;

    // 0x14291ca94: mov r8, qword ptr [r12 + 0xf8]
    r8 = v7358;

    // 0x14291caa3: mov r8, qword ptr [r12 + 0x120]
    r8 = v7366;

    // 0x14291caaf: mov r8, qword ptr [r12 + 0x158]
    r8 = v7376;

    // 0x14291cabe: mov r8, qword ptr [r12 + 0x170]
    r8 = v7505;

    // 0x14291cadf: mov rbx, r9
    rbx = v9069;

    // 0x14291cae5: mov r8, rcx
    r8 = v9154;

    // 0x14291cb03: add rdi, r9
    rdi = v9186;

    // 0x14291cb25: mov r8, rax
    r8 = v8920;

    // 0x14291cb28: sub r8, rdi
    r8 = t153;

    // 0x14291cb35: add r9, r8
    r9 = t154;

    // 0x14291cb43: add rdi, r10
    rdi = t155;

    // 0x14291cb46: add rdi, r9
    rdi = v9272;

    // 0x14291cb64: sub rax, rdi
    rax = t156;

    // 0x14291cb71: add r8, rax
    r8 = t157;

    // 0x14291cb78: add r8, r10
    r8 = v8912;

    // 0x14291cb7b: add r8, rdi
    r8 = t158;

    // 0x14291cbed: imul rdx, r13
    rdx = v9436;

    // 0x14291cc04: imul r8, r15
    r8 = v9466;

    // 0x14291cc25: add rdx, rdi
    rdx = v9512;

    // 0x14291cc2d: mov rax, r11
    rax = v9084;

    // 0x14291cc30: mov r15, r11
    r15 = v9084;

    // 0x14291cc33: and r15, rcx
    r15 = t159;

    // 0x14291cc36: mov r14, r11
    r14 = v9084;

    // 0x14291cc39: shr r14, 0x19
    r14 = t160;

    // 0x14291cc3d: and r14, rcx
    r14 = t161;

    // 0x14291cc40: imul rbx, r14, 0x11be25
    rbx = t162;

    // 0x14291cc47: mov rcx, rbx
    rcx = v9561;

    // 0x14291cc4a: shl rcx, 0x19
    rcx = t163;

    // 0x14291cc4e: imul rdi, r15, 0x924e12
    rdi = t164;

    // 0x14291cc55: mov r11, rdi
    r11 = v9574;

    // 0x14291cc58: shl r11, 0x19
    r11 = t165;

    // 0x14291cc5c: imul r9, r15, 0x11be25
    r9 = t166;

    // 0x14291cc63: add r11, r9
    r11 = t167;

    // 0x14291cc66: mov r10, r11
    r10 = v9591;

    // 0x14291cc69: add r11, rcx
    r11 = t168;

    // 0x14291cc7d: and r12, r11
    r12 = t169;

    // 0x14291cc80: add r12, r12
    r12 = t170;

    // 0x14291cc8d: add rcx, r11
    rcx = t171;

    // 0x14291cc90: mov r8, rcx
    r8 = v9639;

    // 0x14291cc93: sub rcx, r12
    rcx = t172;

    // 0x14291cc96: imul r15d, r15d, 0x16ee
    r15 = t173;

    // 0x14291cc9d: mov r12, rax
    r12 = v9534;

    // 0x14291cca0: shr r12, 0x32
    r12 = t174;

    // 0x14291cca4: imul r12d, r12d, 0x11be25
    r12 = t175;

    // 0x14291ccab: add r12d, r15d
    r12 = t176;

    // 0x14291ccae: imul r14d, r14d, 0x924e12
    r14 = t177;

    // 0x14291ccb5: add r12d, r14d
    r12 = t178;

    // 0x14291ccb8: shr rbx, 0x19
    rbx = t179;

    // 0x14291ccbc: add ebx, r12d
    rbx = t180;

    // 0x14291ccbf: shr rdi, 0x19
    rdi = t181;

    // 0x14291ccc3: add edi, ebx
    rdi = t182;

    // 0x14291cccf: and r10, rbx
    r10 = t183;

    // 0x14291ccd2: and rbx, r11
    rbx = t184;

    // 0x14291ccd5: mov r14, r11
    r14 = v9601;

    // 0x14291cce2: and r14, r11
    r14 = t185;

    // 0x14291cce5: and r8, r11
    r8 = t186;

    // 0x14291cce8: mov r12, rbx
    r12 = v9740;

    // 0x14291cceb: shr r12, 0x29
    r12 = t187;

    // 0x14291ccf5: seta r15b
    r15 = t188;

    // 0x14291ccfc: adc r15d, edi
    r15 = t189;

    // 0x14291ccff: shr rbx, 0x28
    rbx = t190;

    // 0x14291cd03: mov edi, r15d
    rdi = t189;

    // 0x14291cd06: shl r15d, 0xa
    r15 = t191;

    // 0x14291cd0a: or ebx, r15d
    rbx = t192;

    // 0x14291cd0d: shl edi, 9
    rdi = t193;

    // 0x14291cd10: and ebx, 0x40b835
    rbx = t194;

    // 0x14291cd19: adc r12d, edi
    r12 = t195;

    // 0x14291cd1c: and rcx, r11
    rcx = t196;

    // 0x14291cd22: sbb r12d, ebx
    r12 = t197;

    // 0x14291cd25: add r12d, 0x605c1a
    r12 = t198;

    // 0x14291cd2c: shl r12, 0x29
    r12 = t199;

    // 0x14291cd30: or r12, rcx
    r12 = t200;

    // 0x14291cd4d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v9071;

    // 0x14291cd54: sub rcx, r12
    rcx = t201;

    // 0x14291cd5e: add r8, rcx
    r8 = t202;

    // 0x14291cd6e: add r9, rcx
    r9 = t203;

    // 0x14291cd71: imul r8, r13
    r8 = v9953;

    // 0x14291cd75: sub r9, r8
    r9 = t204;

    // 0x14291cd82: add rdi, r9
    rdi = t205;

    // 0x14291cd85: imul rdi, qword ptr [rbp - 8]
    rdi = v9992;

    // 0x14291cd8a: add rdi, r12
    rdi = t206;

    // 0x14291cd8d: add rdi, r8
    rdi = t207;

    // 0x14291cd9a: mov r10, rax
    r10 = v9534;

    // 0x14291cd9d: xor r10, r8
    r10 = t208;

    // 0x14291cda0: imul r10, r8
    r10 = t209;

    // 0x14291cda4: mov rcx, r10
    rcx = v10031;

    // 0x14291cda7: shr rcx, 0x3c
    rcx = t210;

    // 0x14291cdab: mov r9, r10
    r9 = v10031;

    // 0x14291cdae: shr r9, 0x20
    r9 = t211;

    // 0x14291cdb2: shr r9, cl
    r9 = t212;

    // 0x14291cdbf: mov rbx, rax
    rbx = v9534;

    // 0x14291cdc2: xor rbx, r11
    rbx = t213;

    // 0x14291cdc5: imul rbx, r11
    rbx = t214;

    // 0x14291cdc9: mov rcx, rbx
    rcx = v10071;

    // 0x14291cdcc: shr rcx, 0x3c
    rcx = t215;

    // 0x14291cdd0: mov r14, rbx
    r14 = v10071;

    // 0x14291cdd3: shr r14, 0x20
    r14 = t216;

    // 0x14291cdd7: shr r14, cl
    r14 = t217;

    // 0x14291cdda: xor r9, r10
    r9 = t218;

    // 0x14291cddd: imul r9, r8
    r9 = t219;

    // 0x14291cde1: xor r14, rbx
    r14 = t220;

    // 0x14291cde4: imul r14, r11
    r14 = t221;

    // 0x14291cdf2: mov r11, rax
    r11 = v9534;

    // 0x14291cdf5: xor r11, r10
    r11 = t222;

    // 0x14291cdf8: imul r11, r10
    r11 = t223;

    // 0x14291cdfc: mov rcx, r11
    rcx = v10133;

    // 0x14291cdff: shr rcx, 0x3c
    rcx = t224;

    // 0x14291ce03: mov r8, r11
    r8 = v10133;

    // 0x14291ce06: shr r8, 0x20
    r8 = t225;

    // 0x14291ce0a: shr r8, cl
    r8 = t226;

    // 0x14291ce0d: xor r8, r11
    r8 = t227;

    // 0x14291ce10: imul r8, r10
    r8 = t228;

    // 0x14291ce14: xor r8, r9
    r8 = t229;

    // 0x14291ce21: mov r11, rax
    r11 = v9534;

    // 0x14291ce24: xor r11, r10
    r11 = t230;

    // 0x14291ce27: imul r11, r10
    r11 = t231;

    // 0x14291ce2b: mov rcx, r11
    rcx = v10191;

    // 0x14291ce2e: shr rcx, 0x3c
    rcx = t232;

    // 0x14291ce32: mov rbx, r11
    rbx = v10191;

    // 0x14291ce35: shr rbx, 0x20
    rbx = t233;

    // 0x14291ce39: shr rbx, cl
    rbx = t234;

    // 0x14291ce46: xor rcx, r8
    rcx = t235;

    // 0x14291ce49: xor rbx, r11
    rbx = t236;

    // 0x14291ce4c: imul rbx, r10
    rbx = t237;

    // 0x14291ce50: xor rbx, r9
    rbx = t238;

    // 0x14291ce5d: xor r10, rbx
    r10 = t239;

    // 0x14291ce60: xor r14, r9
    r14 = t240;

    // 0x14291ce71: add r8, r14
    r8 = t241;

    // 0x14291ce76: or r10, rcx
    r10 = t242;

    // 0x14291ce79: sete bl
    rbx = t243;

    // 0x14291ce86: mov r11, rax
    r11 = v9534;

    // 0x14291ce89: xor r11, r10
    r11 = t244;

    // 0x14291ce8c: imul r11, r10
    r11 = t245;

    // 0x14291ce90: mov rcx, r11
    rcx = v10311;

    // 0x14291ce93: shr rcx, 0x3c
    rcx = t246;

    // 0x14291ce97: mov r14, r11
    r14 = v10311;

    // 0x14291ce9a: shr r14, 0x20
    r14 = t247;

    // 0x14291ce9e: shr r14, cl
    r14 = t248;

    // 0x14291cea1: xor r14, r11
    r14 = t249;

    // 0x14291cea4: imul r14, r10
    r14 = t250;

    // 0x14291cea8: xor r14, r9
    r14 = t251;

    // 0x14291cebd: sete cl
    rcx = t252;

    // 0x14291cec0: and ecx, ebx
    rcx = t253;

    // 0x14291cec2: mov r12, rcx
    r12 = v10373;

    // 0x14291ced3: mov rbx, rax
    rbx = v9534;

    // 0x14291ced6: xor rbx, r11
    rbx = t254;

    // 0x14291ced9: imul rbx, r11
    rbx = t255;

    // 0x14291cedd: mov rcx, rbx
    rcx = v10404;

    // 0x14291cee0: shr rcx, 0x3c
    rcx = t256;

    // 0x14291cee4: mov r10, rbx
    r10 = v10404;

    // 0x14291cee7: shr r10, 0x20
    r10 = t257;

    // 0x14291ceeb: shr r10, cl
    r10 = t258;

    // 0x14291cef8: mov r15, rax
    r15 = v9534;

    // 0x14291cefb: xor r15, r14
    r15 = t259;

    // 0x14291cefe: imul r15, r14
    r15 = t260;

    // 0x14291cf02: mov rcx, r15
    rcx = v10444;

    // 0x14291cf05: shr rcx, 0x3c
    rcx = t261;

    // 0x14291cf09: mov r9, r15
    r9 = v10444;

    // 0x14291cf0c: shr r9, 0x20
    r9 = t262;

    // 0x14291cf10: shr r9, cl
    r9 = t263;

    // 0x14291cf13: xor r10, rbx
    r10 = t264;

    // 0x14291cf16: imul r10, r11
    r10 = t265;

    // 0x14291cf1a: xor r9, r15
    r9 = t266;

    // 0x14291cf1d: imul r9, r14
    r9 = t267;

    // 0x14291cf21: xor r10, r9
    r10 = t268;

    // 0x14291cf2e: xor r11, r10
    r11 = t269;

    // 0x14291cf3b: mov r15, rax
    r15 = v9534;

    // 0x14291cf3e: mov rbx, rax
    rbx = v9534;

    // 0x14291cf41: xor rbx, r10
    rbx = t270;

    // 0x14291cf44: imul rbx, r10
    rbx = t271;

    // 0x14291cf48: mov rcx, rbx
    rcx = v10524;

    // 0x14291cf4b: shr rcx, 0x3c
    rcx = t272;

    // 0x14291cf4f: mov r14, rbx
    r14 = v10524;

    // 0x14291cf52: shr r14, 0x20
    r14 = t273;

    // 0x14291cf56: shr r14, cl
    r14 = t274;

    // 0x14291cf59: xor r14, rbx
    r14 = t275;

    // 0x14291cf5c: imul r14, r10
    r14 = t276;

    // 0x14291cf60: xor r14, r9
    r14 = t277;

    // 0x14291cf6d: xor rcx, r14
    rcx = t278;

    // 0x14291cf70: imul r8, r12
    r8 = t279;

    // 0x14291cf87: sub r10, r8
    r10 = t280;

    // 0x14291cf8a: imul r10, rax
    r10 = v10606;

    // 0x14291cf8e: or rcx, r11
    rcx = t281;

    // 0x14291cf91: sete bl
    rbx = t282;

    // 0x14291cf9e: mov r14, r15
    r14 = v10513;

    // 0x14291cfa1: mov r12, r15
    r12 = v10513;

    // 0x14291cfa4: xor r14, r11
    r14 = t283;

    // 0x14291cfa7: imul r14, r11
    r14 = t284;

    // 0x14291cfab: mov rcx, r14
    rcx = v10640;

    // 0x14291cfae: shr rcx, 0x3c
    rcx = t285;

    // 0x14291cfb2: mov r15, r14
    r15 = v10640;

    // 0x14291cfb5: shr r15, 0x20
    r15 = t286;

    // 0x14291cfb9: shr r15, cl
    r15 = t287;

    // 0x14291cfca: xor r15, r14
    r15 = t288;

    // 0x14291cfcd: imul r15, r11
    r15 = t289;

    // 0x14291cfd1: and r13b, bl
    r13 = t290;

    // 0x14291cfd4: xor r15, r9
    r15 = t291;

    // 0x14291cfe9: sete cl
    rcx = t292;

    // 0x14291cfec: movzx eax, r13b
    rax = t293;

    // 0x14291cff0: and ecx, eax
    rcx = t294;

    // 0x14291cff2: mov r11, rcx
    r11 = v10726;

    // 0x14291d003: mov rdx, r12
    rdx = v10631;

    // 0x14291d006: mov r15, r12
    r15 = v10631;

    // 0x14291d009: xor rdx, rax
    rdx = t295;

    // 0x14291d00c: imul rdx, rax
    rdx = t296;

    // 0x14291d010: mov rcx, rdx
    rcx = v10759;

    // 0x14291d013: shr rcx, 0x3c
    rcx = t297;

    // 0x14291d017: mov rdi, rdx
    rdi = v10759;

    // 0x14291d01a: shr rdi, 0x20
    rdi = t298;

    // 0x14291d01e: shr rdi, cl
    rdi = t299;

    // 0x14291d021: xor rdi, rdx
    rdi = t300;

    // 0x14291d024: imul rdi, rax
    rdi = t301;

    // 0x14291d028: xor rdi, r9
    rdi = t302;

    // 0x14291d02b: add r10, r8
    r10 = t303;

    // 0x14291d02e: sub rdi, r10
    rdi = t304;

    // 0x14291d03b: add r14, rdi
    r14 = t305;

    // 0x14291d03e: imul r14, r11
    r14 = t306;

    // 0x14291d04c: mov r9, qword ptr [rbp - 0x80]
    r9 = v9215;

    // 0x14291d050: mov r8, r9
    r8 = v10838;

    // 0x14291d053: xor r8, rdi
    r8 = v10836;

    // 0x14291d05a: mov rcx, r8
    rcx = v10849;

    // 0x14291d061: mov rdx, r8
    rdx = v10849;

    // 0x14291d06b: add r14, r10
    r14 = t307;

    // 0x14291d07f: mov r8, r9
    r8 = v10838;

    // 0x14291d082: mov r11, r9
    r11 = v10838;

    // 0x14291d085: xor r8, rdi
    r8 = v10897;

    // 0x14291d08c: mov rcx, r8
    rcx = v10910;

    // 0x14291d093: mov r9, r8
    r9 = v10910;

    // 0x14291d0be: mov r9, r11
    r9 = v10901;

    // 0x14291d0c1: xor r9, rdi
    r9 = v10966;

    // 0x14291d0c8: mov rcx, r9
    rcx = v10977;

    // 0x14291d0cf: mov r10, r9
    r10 = v10977;

    // 0x14291d0d6: shr r10, cl
    r10 = v10992;

    // 0x14291d0f0: mov r12, rsi
    r12 = v8914;

    // 0x14291d0fe: mov r9, qword ptr [rbp - 8]
    r9 = v8966;

    // 0x14291d10f: sub rdi, r14
    rdi = t308;

    // 0x14291d11c: imul rdi, rsi
    rdi = v11061;

    // 0x14291d133: mov r8, r11
    r8 = v10901;

    // 0x14291d136: xor r8, rsi
    r8 = v11102;

    // 0x14291d13d: mov rcx, r8
    rcx = v11113;

    // 0x14291d144: mov r9, r8
    r9 = v11113;

    // 0x14291d16b: mov r10, rsi
    r10 = v11177;

    // 0x14291d178: mov r8, r11
    r8 = v10901;

    // 0x14291d17b: xor r8, rsi
    r8 = v11181;

    // 0x14291d182: mov rcx, r8
    rcx = v11192;

    // 0x14291d189: mov r9, r8
    r9 = v11192;

    // 0x14291d199: mov r13, r10
    r13 = v11223;

    // 0x14291d1aa: sub r9, r14
    r9 = t309;

    // 0x14291d1ad: sub r9, rdi
    r9 = t310;

    // 0x14291d1ba: add rsi, r9
    rsi = t311;

    // 0x14291d1c7: mov rax, r15
    rax = v10750;

    // 0x14291d1ca: mov r10, r15
    r10 = v10750;

    // 0x14291d1cd: xor r10, rdx
    r10 = t312;

    // 0x14291d1d0: imul r10, rdx
    r10 = t313;

    // 0x14291d1d4: mov rcx, r10
    rcx = v11300;

    // 0x14291d1d7: shr rcx, 0x3c
    rcx = t314;

    // 0x14291d1db: mov r9, r10
    r9 = v11300;

    // 0x14291d1de: shr r9, 0x20
    r9 = t315;

    // 0x14291d1e2: shr r9, cl
    r9 = t316;

    // 0x14291d1ef: mov rbx, r15
    rbx = v10750;

    // 0x14291d1f2: xor rbx, r11
    rbx = t317;

    // 0x14291d1f5: imul rbx, r11
    rbx = t318;

    // 0x14291d1f9: mov rcx, rbx
    rcx = v11340;

    // 0x14291d1fc: shr rcx, 0x3c
    rcx = t319;

    // 0x14291d200: mov r8, rbx
    r8 = v11340;

    // 0x14291d203: shr r8, 0x20
    r8 = t320;

    // 0x14291d207: shr r8, cl
    r8 = t321;

    // 0x14291d20a: xor r9, r10
    r9 = t322;

    // 0x14291d20d: imul r9, rdx
    r9 = t323;

    // 0x14291d211: xor r8, rbx
    r8 = t324;

    // 0x14291d214: imul r8, r11
    r8 = t325;

    // 0x14291d218: xor r9, r8
    r9 = t326;

    // 0x14291d225: xor rdx, r9
    rdx = t327;

    // 0x14291d232: mov r10, r15
    r10 = v10750;

    // 0x14291d235: xor r10, r9
    r10 = t328;

    // 0x14291d238: imul r10, r9
    r10 = t329;

    // 0x14291d23c: mov rcx, r10
    rcx = v11418;

    // 0x14291d23f: shr rcx, 0x3c
    rcx = t330;

    // 0x14291d243: mov r11, r10
    r11 = v11418;

    // 0x14291d246: shr r11, 0x20
    r11 = t331;

    // 0x14291d24a: shr r11, cl
    r11 = t332;

    // 0x14291d24d: xor r11, r10
    r11 = t333;

    // 0x14291d250: imul r11, r9
    r11 = t334;

    // 0x14291d254: xor r11, r8
    r11 = t335;

    // 0x14291d261: xor rcx, r11
    rcx = t336;

    // 0x14291d268: mov r10, qword ptr [rbp - 0x18]
    r10 = v8947;

    // 0x14291d272: lea r15, [rdi + rsi]
    r15 = v11082;

    // 0x14291d276: add r15, r14
    r15 = t337;

    // 0x14291d283: sub r9, r15
    r9 = t338;

    // 0x14291d295: or rcx, rdx
    rcx = t339;

    // 0x14291d298: sete bl
    rbx = t340;

    // 0x14291d2a8: mov r10, rax
    r10 = v11289;

    // 0x14291d2b2: xor r10, rdx
    r10 = t341;

    // 0x14291d2b5: imul r10, rdx
    r10 = t342;

    // 0x14291d2b9: mov rcx, r10
    rcx = v11564;

    // 0x14291d2bc: shr rcx, 0x3c
    rcx = t343;

    // 0x14291d2c0: mov r11, r10
    r11 = v11564;

    // 0x14291d2c3: shr r11, 0x20
    r11 = t344;

    // 0x14291d2c7: shr r11, cl
    r11 = t345;

    // 0x14291d2ca: xor r11, r10
    r11 = t346;

    // 0x14291d2cd: imul r11, rdx
    r11 = t347;

    // 0x14291d2d1: xor r11, r8
    r11 = t348;

    // 0x14291d2e3: sete dl
    rdx = t349;

    // 0x14291d2f0: xor rax, r10
    rax = t350;

    // 0x14291d2f3: imul rax, r10
    rax = t351;

    // 0x14291d2f7: mov rcx, rax
    rcx = v11639;

    // 0x14291d2fa: shr rcx, 0x3c
    rcx = t352;

    // 0x14291d2fe: mov r13, rax
    r13 = v11639;

    // 0x14291d301: shr r13, 0x20
    r13 = t353;

    // 0x14291d305: shr r13, cl
    r13 = t354;

    // 0x14291d30b: mov rbx, rdx
    rbx = v11628;

    // 0x14291d314: xor r13, rax
    r13 = t355;

    // 0x14291d317: imul r13, r10
    r13 = t356;

    // 0x14291d31b: xor r13, r8
    r13 = t357;

    // 0x14291d31e: mov rcx, r13
    rcx = v11701;

    // 0x14291d321: sub rcx, r14
    rcx = t358;

    // 0x14291d324: sub rcx, rdi
    rcx = t359;

    // 0x14291d327: sub rcx, rsi
    rcx = v11718;

    // 0x14291d32a: sub rcx, r9
    rcx = v11726;

    // 0x14291d337: add rax, rcx
    rax = t360;

    // 0x14291d33a: mov rcx, r15
    rcx = v11491;

    // 0x14291d33d: add rcx, qword ptr [rbp - 0x40]
    rcx = t361;

    // 0x14291d341: add rcx, r9
    rcx = v11754;

    // 0x14291d352: add rcx, rdx
    rcx = t362;

    // 0x14291d355: add rcx, rax
    rcx = v11776;

    // 0x14291d36d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8912;

    // 0x14291d374: mov rdi, qword ptr [rbp - 0x28]
    rdi = v9152;

    // 0x14291d378: sub rcx, rdi
    rcx = t363;

    // 0x14291d37b: sub rcx, rax
    rcx = t364;

    // 0x14291d388: add rdx, rcx
    rdx = t365;

    // 0x14291d38b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8899;

    // 0x14291d38f: mov r11, qword ptr [rbp - 0x38]
    r11 = v9099;

    // 0x14291d393: sub rcx, r11
    rcx = t366;

    // 0x14291d396: mov rbx, qword ptr [rbp - 0x70]
    rbx = v10373;

    // 0x14291d39a: mov rsi, rbx
    rsi = v11865;

    // 0x14291d39d: imul rsi, rcx
    rsi = t367;

    // 0x14291d3a1: mov r15, rcx
    r15 = v11857;

    // 0x14291d3c1: lea r8, [rsi + r11]
    r8 = t368;

    // 0x14291d3c5: mov rcx, r11
    rcx = v11855;

    // 0x14291d3c8: sub rdi, r8
    rdi = t369;

    // 0x14291d3cb: add rdi, r9
    rdi = t370;

    // 0x14291d3e3: mov r12, qword ptr [rbp - 0x68]
    r12 = v10726;

    // 0x14291d3e7: or r14, r12
    r14 = v11950;

    // 0x14291d3ee: imul r14, rdx
    r14 = t371;

    // 0x14291d3f2: sub r9, r14
    r9 = t372;

    // 0x14291d3f9: sub rdx, r14
    rdx = t373;

    // 0x14291d400: add r14, r10
    r14 = t374;

    // 0x14291d403: sub r10, rcx
    r10 = t375;

    // 0x14291d406: sub r10, rsi
    r10 = t376;

    // 0x14291d409: mov rcx, qword ptr [rbp - 0x78]
    rcx = v10586;

    // 0x14291d40d: imul r10, rcx
    r10 = v12028;

    // 0x14291d411: add rsi, r10
    rsi = t377;

    // 0x14291d414: sub r15, rsi
    r15 = t378;

    // 0x14291d41b: lea rax, [r8 + r10]
    rax = t379;

    // 0x14291d423: sub rdi, r10
    rdi = t380;

    // 0x14291d426: mov rax, r15
    rax = v12050;

    // 0x14291d429: imul rax, r12
    rax = t381;

    // 0x14291d434: mov r9, r12
    r9 = v11950;

    // 0x14291d437: sub rdi, rax
    rdi = t382;

    // 0x14291d444: add r12, rdi
    r12 = t383;

    // 0x14291d447: mov rax, qword ptr [rbp - 0x20]
    rax = v10256;

    // 0x14291d44b: sub r13, rax
    r13 = t384;

    // 0x14291d44e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8886;

    // 0x14291d452: add rax, rdx
    rax = t385;

    // 0x14291d463: sub r10, rax
    r10 = t386;

    // 0x14291d466: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v11509;

    // 0x14291d471: sub r13, r10
    r13 = v12129;

    // 0x14291d47e: add rax, r13
    rax = t387;

    // 0x14291d481: mov rdi, rax
    rdi = v12184;

    // 0x14291d48e: imul rax, rbx
    rax = t388;

    // 0x14291d49c: add rdx, rax
    rdx = t389;

    // 0x14291d49f: imul rdx, rcx
    rdx = v12202;

    // 0x14291d4aa: sub rax, rdx
    rax = t390;

    // 0x14291d4b7: add rcx, rax
    rcx = t391;

    // 0x14291d4ba: imul rcx, r9
    rcx = t392;

    // 0x14291d4c5: sub rax, rcx
    rax = t393;

    // 0x14291d4d2: add rcx, rax
    rcx = t394;

    // 0x14291d4d5: mov r13, qword ptr [rbp - 0xd8]
    r13 = v11069;

    // 0x14291d4dc: imul rcx, r13
    rcx = v12268;

    // 0x14291d4e7: sub rax, rcx
    rax = t395;

    // 0x14291d4f4: add r15, rax
    r15 = t396;

    // 0x14291d4f7: mov rdx, qword ptr [rbp - 0x60]
    rdx = v11223;

    // 0x14291d4ff: sub rax, r15
    rax = v12293;

    // 0x14291d50c: add rbx, rax
    rbx = t397;

    // 0x14291d513: sub rax, rbx
    rax = v12317;

    // 0x14291d520: add rcx, rax
    rcx = t398;

    // 0x14291d523: mov rax, qword ptr [rbp - 0x18]
    rax = v11672;

    // 0x14291d53d: or rax, rsi
    rax = v12168;

    // 0x14291d540: mov rsi, qword ptr [rbp - 0x38]
    rsi = v12069;

    // 0x14291d544: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v12092;

    // 0x14291d54b: add rsi, rdi
    rsi = t399;

    // 0x14291d54e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12050;

    // 0x14291d552: sub rcx, rdi
    rcx = t400;

    // 0x14291d555: imul r12, r13
    r12 = v12119;

    // 0x14291d559: add rsi, r12
    rsi = t401;

    // 0x14291d55c: sub rcx, r12
    rcx = t402;

    // 0x14291d563: or r11, qword ptr [rbp - 0xf0]
    r11 = v8998;

    // 0x14291d56a: or r11, rax
    r11 = v12389;

    // 0x14291d56d: mov r12, rax
    r12 = v12389;

    // 0x14291d570: or r12, rdx
    r12 = v12311;

    // 0x14291d577: add rcx, rsi
    rcx = v12422;

    // 0x14291d57a: mov r8, qword ptr [rbp - 0xe8]
    r8 = v8767;

    // 0x14291d581: mov rax, qword ptr [rbp - 8]
    rax = v11784;

    // 0x14291d596: mov rdi, qword ptr [rbp - 0x58]
    rdi = v11033;

    // 0x14291d59d: mov rax, qword ptr [rbp - 0xf8]
    rax = v9056;

    // 0x14291d5a4: sub rax, rsi
    rax = t403;

    // 0x14291d5b1: add rdx, rax
    rdx = t404;

    // 0x14291d5b4: mov rax, qword ptr [rbp - 0x10]
    rax = v11952;

    // 0x14291d5b8: imul rax, rdx
    rax = t405;

    // 0x14291d5cc: sub rcx, rax
    rcx = t406;

    // 0x14291d5d9: add rdi, rcx
    rdi = t407;

    // 0x14291d5dc: sub rdx, rax
    rdx = t408;

    // 0x14291d5df: add rax, rsi
    rax = t409;

    // 0x14291d5e2: imul rdi, r13
    rdi = v12570;

    // 0x14291d5e6: sub rdx, rdi
    rdx = t410;

    // 0x14291d5e9: add rax, rdi
    rax = t411;

    // 0x14291d5ec: mov rcx, rax
    rcx = v12606;

    // 0x14291d5f9: add rax, rcx
    rax = t412;

    // 0x14291d600: add rax, rdx
    rax = v12618;

    // 0x14291d611: add rax, qword ptr [rbp - 0x28]
    rax = t413;

    // 0x14291d615: imul rax, r13
    rax = v12651;

    // 0x14291d619: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11993;

    // 0x14291d61d: sub rcx, rax
    rcx = t414;

    // 0x14291d620: add r14, rax
    r14 = t415;

    // 0x14291d627: add r14, rcx
    r14 = v12673;

    // 0x14291d62e: mov r14, qword ptr [rbp - 0x70]
    r14 = v10373;

    // 0x14291d632: mov rax, r14
    rax = v12704;

    // 0x14291d635: mov rdi, qword ptr [rbp - 0x78]
    rdi = v10586;

    // 0x14291d639: or rax, rdi
    rax = t416;

    // 0x14291d63c: or rax, r9
    rax = t417;

    // 0x14291d63f: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v11289;

    // 0x14291d646: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v9906;

    // 0x14291d64d: sub rdx, rcx
    rdx = t418;

    // 0x14291d650: imul rax, rdx
    rax = t419;

    // 0x14291d654: mov rsi, qword ptr [rbp - 0x80]
    rsi = v9215;

    // 0x14291d658: sub rsi, rcx
    rsi = t420;

    // 0x14291d65b: add rcx, rax
    rcx = t421;

    // 0x14291d65e: sub rsi, rax
    rsi = t422;

    // 0x14291d661: sub rdx, rax
    rdx = t423;

    // 0x14291d664: imul rsi, r13
    rsi = v12758;

    // 0x14291d668: add rcx, rsi
    rcx = t424;

    // 0x14291d66b: sub rdx, rsi
    rdx = t425;

    // 0x14291d672: add rdx, rcx
    rdx = v12778;

    // 0x14291d67c: mov rdx, qword ptr [rbp - 0x100]
    rdx = v9086;

    // 0x14291d683: mov rax, rdx
    rax = v12817;

    // 0x14291d686: and rax, 0xffffffffffff0000
    rax = t426;

    // 0x14291d690: or rcx, rax
    rcx = t427;

    // 0x14291d693: or r11, qword ptr [rbp - 0x60]
    r11 = v11223;

    // 0x14291d697: sub rdx, rcx
    rdx = t428;

    // 0x14291d69e: add r11, rcx
    r11 = v12830;

    // 0x14291d6c7: mov rcx, r14
    rcx = v12704;

    // 0x14291d6ca: imul r11, r14
    r11 = t429;

    // 0x14291d6ce: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8912;

    // 0x14291d6d5: mov r9, qword ptr [rbp - 0x108]
    r9 = v9125;

    // 0x14291d6dc: sub r9, rdx
    r9 = t430;

    // 0x14291d6df: imul rcx, r9
    rcx = t431;

    // 0x14291d6e3: add rdx, rcx
    rdx = t432;

    // 0x14291d6e6: sub rax, rdx
    rax = t433;

    // 0x14291d6e9: mov rsi, rdx
    rsi = v12916;

    // 0x14291d6f6: add rdx, rax
    rdx = t434;

    // 0x14291d6f9: imul rdx, rdi
    rdx = v12936;

    // 0x14291d6fd: add rcx, rdx
    rcx = t435;

    // 0x14291d700: sub r9, rcx
    r9 = t436;

    // 0x14291d703: mov rax, r9
    rax = v12956;

    // 0x14291d706: imul rax, qword ptr [rbp - 0x68]
    rax = t437;

    // 0x14291d70b: mov rcx, qword ptr [rbp - 0x110]
    rcx = v9112;

    // 0x14291d712: sub rcx, rsi
    rcx = t438;

    // 0x14291d715: sub rcx, rdx
    rcx = t439;

    // 0x14291d718: sub rcx, rax
    rcx = t440;

    // 0x14291d71b: imul rcx, r13
    rcx = v12988;

    // 0x14291d71f: sub r9, rax
    r9 = t441;

    // 0x14291d722: sub r9, rcx
    r9 = t442;

    // 0x14291d729: add rdx, rsi
    rdx = t443;

    // 0x14291d72c: add rdx, rax
    rdx = t444;

    // 0x14291d72f: add rdx, rcx
    rdx = t445;

    // 0x14291d732: add rdx, r9
    rdx = v13036;

    // 0x14291d73c: add r10, qword ptr [rbp - 0x20]
    r10 = v12139;

    // 0x14291d74a: add rax, r10
    rax = t446;

    // 0x14291d74d: add rax, qword ptr [rbp - 0x98]
    rax = v13073;

    // 0x14291d770: mov rax, r11
    rax = v12896;

    // 0x14291d773: add rax, qword ptr [rbp - 0x88]
    rax = t447;

    // 0x14291d77a: add rax, qword ptr [rbp - 0xc0]
    rax = t448;

    // 0x14291d781: add rax, qword ptr [rbp - 0xb8]
    rax = t449;

    // 0x14291d788: add rax, qword ptr [rbp - 0xb0]
    rax = t450;

    // 0x14291d78f: add rax, r15
    rax = v13147;

    // 0x14291d792: add rax, rbx
    rax = v13155;

    // 0x14291d795: add rax, qword ptr [rbp - 0xa8]
    rax = v13163;

    // 0x14291d79c: mov rcx, rax
    rcx = v13171;

    // 0x14291d7a9: add rax, rcx
    rax = t451;

    // 0x14291d7ac: add rax, qword ptr [rbp - 8]
    rax = t452;

    // 0x14291d7b0: mov r12, r8
    r12 = v12480;

    // 0x14291d7ba: pop rbp
    rbp = v7366;

    // 0x1404607e0: mov rsp, r12
    rsp = v13199;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12472;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12630;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7334;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12685;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7344;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7509;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12798;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12856;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7360;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7362;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7366;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7368;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8497;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7376;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t130;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13044;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400ccf19: mov rbx, r8
    rbx = v13233;

    // 0x1400ccf1c: mov rsi, rcx
    rsi = v13227;

    // 0x1400ccf29: mov r12, rdx
    r12 = v13283;

    // 0x1400ccf2c: imul r12, rax
    r12 = t453;

    // 0x1400ccf30: mov r9, r12
    r9 = v13417;

    // 0x1400ccf33: shr r9, 0x20
    r9 = t454;

    // 0x1400ccf37: mov rcx, r12
    rcx = v13417;

    // 0x1400ccf3a: shr rcx, 0x3c
    rcx = t455;

    // 0x1400ccf3e: shr r9, cl
    r9 = t456;

    // 0x1400ccf44: sete cl
    rcx = t457;

    // 0x1400ccf4a: sete r8b
    r8 = t458;

    // 0x1400ccf4e: or r8b, cl
    r8 = t459;

    // 0x1400ccf57: xor r12, r9
    r12 = t460;

    // 0x1400ccf5a: imul r12, rax
    r12 = t461;

    // 0x1400ccf5e: xor r12, rdx
    r12 = t462;

    // 0x1400ccf61: movabs r8, 0xcd93eb846cfec514
    r8 = 0xcd93eb846cfec514;

    // 0x1400ccf75: movabs r9, 0x14cafff027f6aab2
    r9 = 0x14cafff027f6aab2;

    // 0x1400ccf7f: lea r15, [rbx + rsi]
    r15 = t463;

    // 0x1400ccf8d: imul rax, r12
    rax = t464;

    // 0x1400ccf9b: xor rbp, rax
    rbp = t465;

    // 0x1400ccfe7: mov r13, rsi
    r13 = v13411;

    // 0x1400ccfed: mov rcx, qword ptr [rsp + 0x20]
    rcx = v13283;

    // 0x1400cd002: imul rax, r12
    rax = t466;

    // 0x1400cd010: xor rcx, rdx
    rcx = t467;

    // 0x1400cd013: xor rcx, rax
    rcx = t468;

    // 0x1400cd020: imul rdx, r12
    rdx = t469;

    // 0x1400cd02b: sub rax, rdx
    rax = t470;

    // 0x1400cd02e: call rax
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t471;
    *(uint8_t*)0x7fff001fee4e = t472;
    *(uint8_t*)0x7fff001fee4d = t473;
    *(uint8_t*)0x7fff001fee4c = t474;
    *(uint8_t*)0x7fff001fee4b = t475;
    *(uint8_t*)0x7fff001fee4a = t476;
    *(uint8_t*)0x7fff001fee49 = t477;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t478;
    *(uint8_t*)0x7fff001fee76 = t479;
    *(uint8_t*)0x7fff001fee75 = t480;
    *(uint8_t*)0x7fff001fee74 = t481;
    *(uint8_t*)0x7fff001fee73 = t482;
    *(uint8_t*)0x7fff001fee72 = t483;
    *(uint8_t*)0x7fff001fee71 = t484;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t485;
    *(uint8_t*)0x7fff001fee96 = t486;
    *(uint8_t*)0x7fff001fee95 = t487;
    *(uint8_t*)0x7fff001fee94 = t488;
    *(uint8_t*)0x7fff001fee93 = t489;
    *(uint8_t*)0x7fff001fee92 = t490;
    *(uint8_t*)0x7fff001fee91 = t491;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t492;
    *(uint8_t*)0x7fff001feece = t493;
    *(uint8_t*)0x7fff001feecd = t494;
    *(uint8_t*)0x7fff001feecc = t495;
    *(uint8_t*)0x7fff001feecb = t496;
    *(uint8_t*)0x7fff001feeca = t497;
    *(uint8_t*)0x7fff001feec9 = t498;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t499;
    *(uint8_t*)0x7fff001fee26 = t500;
    *(uint8_t*)0x7fff001fee25 = t501;
    *(uint8_t*)0x7fff001fee24 = t502;
    *(uint8_t*)0x7fff001fee23 = t503;
    *(uint8_t*)0x7fff001fee22 = t504;
    *(uint8_t*)0x7fff001fee21 = t505;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t506;
    *(uint8_t*)0x7fff001fef2e = t507;
    *(uint8_t*)0x7fff001fef2d = t508;
    *(uint8_t*)0x7fff001fef2c = t509;
    *(uint8_t*)0x7fff001fef2b = t510;
    *(uint8_t*)0x7fff001fef2a = t511;
    *(uint8_t*)0x7fff001fef29 = t512;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t513;
    *(uint8_t*)0x7fff001fef3e = t514;
    *(uint8_t*)0x7fff001fef3d = t515;
    *(uint8_t*)0x7fff001fef3c = t516;
    *(uint8_t*)0x7fff001fef3b = t517;
    *(uint8_t*)0x7fff001fef3a = t518;
    *(uint8_t*)0x7fff001fef39 = t519;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t520;
    *(uint8_t*)0x7fff001fef46 = t521;
    *(uint8_t*)0x7fff001fef45 = t522;
    *(uint8_t*)0x7fff001fef44 = t523;
    *(uint8_t*)0x7fff001fef43 = t524;
    *(uint8_t*)0x7fff001fef42 = t525;
    *(uint8_t*)0x7fff001fef41 = t526;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t527;
    *(uint8_t*)0x7fff001fef66 = t528;
    *(uint8_t*)0x7fff001fef65 = t529;
    *(uint8_t*)0x7fff001fef64 = t530;
    *(uint8_t*)0x7fff001fef63 = t531;
    *(uint8_t*)0x7fff001fef62 = t532;
    *(uint8_t*)0x7fff001fef61 = t533;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t534;
    *(uint8_t*)0x7fff001fef96 = t535;
    *(uint8_t*)0x7fff001fef95 = t536;
    *(uint8_t*)0x7fff001fef94 = t537;
    *(uint8_t*)0x7fff001fef93 = t538;
    *(uint8_t*)0x7fff001fef92 = t539;
    *(uint8_t*)0x7fff001fef91 = t540;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t541;
    *(uint8_t*)0x7fff001fef9e = t542;
    *(uint8_t*)0x7fff001fef9d = t543;
    *(uint8_t*)0x7fff001fef9c = t544;
    *(uint8_t*)0x7fff001fef9b = t545;
    *(uint8_t*)0x7fff001fef9a = t546;
    *(uint8_t*)0x7fff001fef99 = t547;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t548;
    *(uint8_t*)0x7fff001fefb6 = t549;
    *(uint8_t*)0x7fff001fefb5 = t550;
    *(uint8_t*)0x7fff001fefb4 = t551;
    *(uint8_t*)0x7fff001fefb3 = t552;
    *(uint8_t*)0x7fff001fefb2 = t553;
    *(uint8_t*)0x7fff001fefb1 = t554;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14047883d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f50c9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f50da: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ef8d7c: push rbp
    *(uint8_t*)0x7fff001fee37 = t527;
    *(uint8_t*)0x7fff001fee36 = t528;
    *(uint8_t*)0x7fff001fee35 = t529;
    *(uint8_t*)0x7fff001fee34 = t530;
    *(uint8_t*)0x7fff001fee33 = t531;
    *(uint8_t*)0x7fff001fee32 = t532;
    *(uint8_t*)0x7fff001fee31 = t533;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ef8db0: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x79a5025c228e61d;

    // 0x141ef8db6: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2822;

    // 0x141ef8dc6: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x79a5025c228e61e;

    // 0x141ef8dc9: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x141ef8dd6: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2863;

    // 0x141ef8e98: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3078;

    // 0x141ef8eb3: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3018;

    // 0x141ef8f1c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ef8f37: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3246;

    // 0x141ef8f74: cmp rsi, rbx
    *(bytes<0>*)<sym> = 0xdbb2d938e8cf28ac;

    // 0x141ef8f7b: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x141ef8f83: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v3343;

    // 0x141ef8f8f: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t555;
    *(uint8_t*)0x7fff001fed56 = t556;
    *(uint8_t*)0x7fff001fed55 = t557;
    *(uint8_t*)0x7fff001fed54 = t558;
    *(uint8_t*)0x7fff001fed53 = t559;
    *(uint8_t*)0x7fff001fed52 = t560;
    *(uint8_t*)0x7fff001fed51 = t561;
    *(uint64_t*)0x7fff001fed50 = v3356;

    // 0x141ef8f9b: mov qword ptr [rbp - 0xe8], rbx
    *(uint64_t*)0x7fff001fed48 = v3369;

    // 0x141ef8fa7: mov qword ptr [rbp - 0xf0], rbx
    *(uint64_t*)0x7fff001fed40 = v3382;

    // 0x141ef8fb3: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t562;
    *(uint8_t*)0x7fff001fed3e = t563;
    *(uint8_t*)0x7fff001fed3d = t564;
    *(uint8_t*)0x7fff001fed3c = t565;
    *(uint8_t*)0x7fff001fed3b = t566;
    *(uint8_t*)0x7fff001fed3a = t567;
    *(uint8_t*)0x7fff001fed39 = t568;
    *(uint64_t*)0x7fff001fed38 = v3395;

    // 0x141ef8fbf: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v3408;

    // 0x141ef8fcb: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t569;
    *(uint8_t*)0x7fff001fed36 = t570;
    *(uint8_t*)0x7fff001fed35 = t571;
    *(uint8_t*)0x7fff001fed34 = t572;
    *(uint8_t*)0x7fff001fed33 = t573;
    *(uint8_t*)0x7fff001fed32 = t574;
    *(uint8_t*)0x7fff001fed31 = t575;
    *(uint64_t*)0x7fff001fed30 = v3421;

    // 0x141ef8fd7: mov qword ptr [rbp - 0x108], rbx
    *(uint64_t*)0x7fff001fed28 = v3434;

    // 0x141ef8fe3: mov qword ptr [rbp - 0x110], rbx
    *(uint64_t*)0x7fff001fed20 = v3447;

    // 0x141ef8ff2: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t576;
    *(uint8_t*)0x7fff001fedc6 = t577;
    *(uint8_t*)0x7fff001fedc5 = t578;
    *(uint8_t*)0x7fff001fedc4 = t579;
    *(uint8_t*)0x7fff001fedc3 = t580;
    *(uint8_t*)0x7fff001fedc2 = t581;
    *(uint8_t*)0x7fff001fedc1 = t582;
    *(uint64_t*)0x7fff001fedc0 = v3460;

    // 0x141ef8ffe: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v3473;

    // 0x141ef900a: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t583;
    *(uint8_t*)0x7fff001fed16 = t584;
    *(uint8_t*)0x7fff001fed15 = t585;
    *(uint8_t*)0x7fff001fed14 = t586;
    *(uint8_t*)0x7fff001fed13 = t587;
    *(uint8_t*)0x7fff001fed12 = t588;
    *(uint8_t*)0x7fff001fed11 = t589;
    *(uint64_t*)0x7fff001fed10 = v3486;

    // 0x141ef9019: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t590;
    *(uint8_t*)0x7fff001fed1e = t591;
    *(uint8_t*)0x7fff001fed1d = t592;
    *(uint8_t*)0x7fff001fed1c = t593;
    *(uint8_t*)0x7fff001fed1b = t594;
    *(uint8_t*)0x7fff001fed1a = t595;
    *(uint8_t*)0x7fff001fed19 = t596;
    *(uint64_t*)0x7fff001fed18 = v3499;

    // 0x141ef902a: mov qword ptr [rbx + rdx], r13
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v2792;

    // 0x141ef9047: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3330;

    // 0x141ef9060: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3608;

    // 0x141ef9072: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3638;

    // 0x141ef90b6: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x141ef9141: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3869;

    // 0x141ef9155: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3791;

    // 0x141ef918f: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v3967;

    // 0x141ef91dc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ef91e3: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v4071;

    // 0x141ef91f5: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4088;

    // 0x141ef9242: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v4205;

    // 0x141ef92b2: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4329;

    // 0x141ef9312: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v4441;

    // 0x141ef93f0: cmp r9, rcx
    *(bytes<0>*)<sym> = t597;

    // 0x141ef941f: and ebx, edx
    *(bytes<0>*)<sym> = t598;

    // 0x141ef9421: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t599;
    *(uint8_t*)0x7fff001fee26 = t600;
    *(uint8_t*)0x7fff001fee25 = t601;
    *(uint8_t*)0x7fff001fee24 = t602;
    *(uint8_t*)0x7fff001fee23 = t603;
    *(uint8_t*)0x7fff001fee22 = t604;
    *(uint8_t*)0x7fff001fee21 = t605;
    *(uint64_t*)0x7fff001fee20 = v4756;

    // 0x141ef94fa: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v5015;

    // 0x141ef9555: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xf9573850bb628483;

    // 0x141ef9569: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5139;

    // 0x141ef959c: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v5210;

    // 0x141ef95c0: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v5258;

    // 0x141ef95fb: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t606;
    *(uint8_t*)0x7fff001fed9e = t607;
    *(uint8_t*)0x7fff001fed9d = t608;
    *(uint8_t*)0x7fff001fed9c = t609;
    *(uint8_t*)0x7fff001fed9b = t610;
    *(uint8_t*)0x7fff001fed9a = t611;
    *(uint8_t*)0x7fff001fed99 = t612;
    *(uint64_t*)0x7fff001fed98 = v5043;

    // 0x141ef961d: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t613;
    *(uint8_t*)0x7fff001fee2e = t614;
    *(uint8_t*)0x7fff001fee2d = t615;
    *(uint8_t*)0x7fff001fee2c = t616;
    *(uint8_t*)0x7fff001fee2b = t617;
    *(uint8_t*)0x7fff001fee2a = t618;
    *(uint8_t*)0x7fff001fee29 = t619;
    *(uint64_t*)0x7fff001fee28 = v5387;

    // 0x141ef9730: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5694;

    // 0x141ef9745: mov dword ptr [r10 + r13], ecx
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint8_t*)0x0 = 0x0;
    *(uint32_t*)0x0 = 0x0;

    // 0x141ef9789: mov qword ptr [rcx + r9], r13
    *(uint64_t*)0x7fff001ff008 = v5782;

    // 0x141ef97e4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t620;
    *(uint8_t*)0x7fff001fee1e = t621;
    *(uint8_t*)0x7fff001fee1d = t622;
    *(uint8_t*)0x7fff001fee1c = t623;
    *(uint8_t*)0x7fff001fee1b = t624;
    *(uint8_t*)0x7fff001fee1a = t625;
    *(uint8_t*)0x7fff001fee19 = t626;
    *(uint64_t*)0x7fff001fee18 = v5918;

    // 0x141ef983e: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v6002;

    // 0x141ef988a: mov qword ptr [rax], rsi
    *(uint8_t*)0x7fff001fee47 = t627;
    *(uint8_t*)0x7fff001fee46 = t628;
    *(uint8_t*)0x7fff001fee45 = t629;
    *(uint8_t*)0x7fff001fee44 = t630;
    *(uint8_t*)0x7fff001fee43 = t631;
    *(uint8_t*)0x7fff001fee42 = t632;
    *(uint8_t*)0x7fff001fee41 = t633;
    *(uint64_t*)0x7fff001fee40 = v5926;

    // 0x141ef988d: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t634;
    *(uint8_t*)0x7fff001fee4e = t635;
    *(uint8_t*)0x7fff001fee4d = t636;
    *(uint8_t*)0x7fff001fee4c = t637;
    *(uint8_t*)0x7fff001fee4b = t638;
    *(uint8_t*)0x7fff001fee4a = t639;
    *(uint8_t*)0x7fff001fee49 = t640;
    *(uint64_t*)0x7fff001fee48 = v6130;

    // 0x141ef98d8: mov qword ptr [rsi + 0x18], r8
    *(uint64_t*)0x7fff001fee58 = v6219;

    // 0x141ef98dc: mov qword ptr [rsi + 0x10], rax
    *(uint64_t*)0x7fff001fee50 = v6211;

    // 0x141ef9959: mov qword ptr [rsi + 0x30], rax
    *(uint64_t*)0x7fff001fee70 = v6356;

    // 0x141ef99aa: mov qword ptr [rsi + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t641;
    *(uint8_t*)0x7fff001fee96 = t642;
    *(uint8_t*)0x7fff001fee95 = t643;
    *(uint8_t*)0x7fff001fee94 = t644;
    *(uint8_t*)0x7fff001fee93 = t645;
    *(uint8_t*)0x7fff001fee92 = t646;
    *(uint8_t*)0x7fff001fee91 = t647;
    *(uint64_t*)0x7fff001fee90 = v6477;

    // 0x141ef99bc: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v5795;

    // 0x141ef99f9: mov qword ptr [rsi + 0x60], rdi
    *(uint64_t*)0x7fff001feea0 = v6564;

    // 0x141ef99fd: mov qword ptr [rsi + 0x58], rax
    *(uint64_t*)0x7fff001fee98 = v6556;

    // 0x141ef9a47: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6596;

    // 0x141ef9a4e: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t648;
    *(uint8_t*)0x7fff001fee06 = t649;
    *(uint8_t*)0x7fff001fee05 = t650;
    *(uint8_t*)0x7fff001fee04 = t651;
    *(uint8_t*)0x7fff001fee03 = t652;
    *(uint8_t*)0x7fff001fee02 = t653;
    *(uint8_t*)0x7fff001fee01 = t654;
    *(uint64_t*)0x7fff001fee00 = v6642;

    // 0x141ef9ab7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6794;

    // 0x141ef9b4b: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v6947;

    // 0x141ef9b73: mov qword ptr [rax + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t655;
    *(uint8_t*)0x7fff001feece = t656;
    *(uint8_t*)0x7fff001feecd = t657;
    *(uint8_t*)0x7fff001feecc = t658;
    *(uint8_t*)0x7fff001feecb = t659;
    *(uint8_t*)0x7fff001feeca = t660;
    *(uint8_t*)0x7fff001feec9 = t661;
    *(uint64_t*)0x7fff001feec8 = v6985;

    // 0x141ef9b93: mov qword ptr [rax + 0xf0], r12
    *(uint64_t*)0x7fff001fef30 = v7018;

    // 0x141ef9bdd: mov qword ptr [rcx + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t662;
    *(uint8_t*)0x7fff001fef46 = t663;
    *(uint8_t*)0x7fff001fef45 = t664;
    *(uint8_t*)0x7fff001fef44 = t665;
    *(uint8_t*)0x7fff001fef43 = t666;
    *(uint8_t*)0x7fff001fef42 = t667;
    *(uint8_t*)0x7fff001fef41 = t668;
    *(uint64_t*)0x7fff001fef40 = v7113;

    // 0x141ef9bfb: mov qword ptr [rcx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t669;
    *(uint8_t*)0x7fff001fefb6 = t670;
    *(uint8_t*)0x7fff001fefb5 = t671;
    *(uint8_t*)0x7fff001fefb4 = t672;
    *(uint8_t*)0x7fff001fefb3 = t673;
    *(uint8_t*)0x7fff001fefb2 = t674;
    *(uint8_t*)0x7fff001fefb1 = t675;
    *(uint64_t*)0x7fff001fefb0 = v7160;

    // 0x141ef9c1e: mov qword ptr [rcx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7205;

    // 0x14027c203: movzx edx, dl
    *(bytes<0>*)<sym> = t676;
    *(bytes<0>*)<sym> = t677;

    // 0x14027c214: movq xmm0, rdx
    *(bytes<0>*)<sym> = t678;

    // 0x14027c219: movlhps xmm0, xmm0
    *(bytes<0>*)<sym> = t679;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0x168;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = 0xfffffffffffffe88;

    // 0x14027c238: movups xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff43f = t680;
    *(uint8_t*)0x7fff001ff43e = t681;
    *(uint8_t*)0x7fff001ff43d = t682;
    *(uint8_t*)0x7fff001ff43c = t683;
    *(uint8_t*)0x7fff001ff43b = t684;
    *(uint8_t*)0x7fff001ff43a = t685;
    *(uint8_t*)0x7fff001ff439 = t686;
    *(uint8_t*)0x7fff001ff438 = t687;
    *(uint8_t*)0x7fff001ff437 = t680;
    *(uint8_t*)0x7fff001ff436 = t681;
    *(uint8_t*)0x7fff001ff435 = t682;
    *(uint8_t*)0x7fff001ff434 = t683;
    *(uint8_t*)0x7fff001ff433 = t684;
    *(uint8_t*)0x7fff001ff432 = t685;
    *(uint8_t*)0x7fff001ff431 = t686;
    *(uint128_t*)0x7fff001ff430 = v7417;

    // 0x14027c249: cmp r8, 0x40
    *(bytes<0>*)<sym> = t688;

    // 0x14027c261: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff44f = t680;
    *(uint8_t*)0x7fff001ff44e = t681;
    *(uint8_t*)0x7fff001ff44d = t682;
    *(uint8_t*)0x7fff001ff44c = t683;
    *(uint8_t*)0x7fff001ff44b = t684;
    *(uint8_t*)0x7fff001ff44a = t685;
    *(uint8_t*)0x7fff001ff449 = t686;
    *(uint8_t*)0x7fff001ff448 = t687;
    *(uint8_t*)0x7fff001ff447 = t680;
    *(uint8_t*)0x7fff001ff446 = t681;
    *(uint8_t*)0x7fff001ff445 = t682;
    *(uint8_t*)0x7fff001ff444 = t683;
    *(uint8_t*)0x7fff001ff443 = t684;
    *(uint8_t*)0x7fff001ff442 = t685;
    *(uint8_t*)0x7fff001ff441 = t686;
    *(uint128_t*)0x7fff001ff440 = v7417;

    // 0x14027c264: movaps xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff45f = t680;
    *(uint8_t*)0x7fff001ff45e = t681;
    *(uint8_t*)0x7fff001ff45d = t682;
    *(uint8_t*)0x7fff001ff45c = t683;
    *(uint8_t*)0x7fff001ff45b = t684;
    *(uint8_t*)0x7fff001ff45a = t685;
    *(uint8_t*)0x7fff001ff459 = t686;
    *(uint8_t*)0x7fff001ff458 = t687;
    *(uint8_t*)0x7fff001ff457 = t680;
    *(uint8_t*)0x7fff001ff456 = t681;
    *(uint8_t*)0x7fff001ff455 = t682;
    *(uint8_t*)0x7fff001ff454 = t683;
    *(uint8_t*)0x7fff001ff453 = t684;
    *(uint8_t*)0x7fff001ff452 = t685;
    *(uint8_t*)0x7fff001ff451 = t686;
    *(uint128_t*)0x7fff001ff450 = v7417;

    // 0x14027c26f: movaps xmmword ptr [rcx - 0x20], xmm0
    *(uint8_t*)0x7fff001ff46f = t680;
    *(uint8_t*)0x7fff001ff46e = t681;
    *(uint8_t*)0x7fff001ff46d = t682;
    *(uint8_t*)0x7fff001ff46c = t683;
    *(uint8_t*)0x7fff001ff46b = t684;
    *(uint8_t*)0x7fff001ff46a = t685;
    *(uint8_t*)0x7fff001ff469 = t686;
    *(uint8_t*)0x7fff001ff468 = t687;
    *(uint8_t*)0x7fff001ff467 = t680;
    *(uint8_t*)0x7fff001ff466 = t681;
    *(uint8_t*)0x7fff001ff465 = t682;
    *(uint8_t*)0x7fff001ff464 = t683;
    *(uint8_t*)0x7fff001ff463 = t684;
    *(uint8_t*)0x7fff001ff462 = t685;
    *(uint8_t*)0x7fff001ff461 = t686;
    *(uint128_t*)0x7fff001ff460 = v7417;

    // 0x14027c273: movaps xmmword ptr [rcx - 0x10], xmm0
    *(uint8_t*)0x7fff001ff47f = t680;
    *(uint8_t*)0x7fff001ff47e = t681;
    *(uint8_t*)0x7fff001ff47d = t682;
    *(uint8_t*)0x7fff001ff47c = t683;
    *(uint8_t*)0x7fff001ff47b = t684;
    *(uint8_t*)0x7fff001ff47a = t685;
    *(uint8_t*)0x7fff001ff479 = t686;
    *(uint8_t*)0x7fff001ff478 = t687;
    *(uint8_t*)0x7fff001ff477 = t680;
    *(uint8_t*)0x7fff001ff476 = t681;
    *(uint8_t*)0x7fff001ff475 = t682;
    *(uint8_t*)0x7fff001ff474 = t683;
    *(uint8_t*)0x7fff001ff473 = t684;
    *(uint8_t*)0x7fff001ff472 = t685;
    *(uint8_t*)0x7fff001ff471 = t686;
    *(uint128_t*)0x7fff001ff470 = v7417;

    // 0x14027c261: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff48f = t680;
    *(uint8_t*)0x7fff001ff48e = t681;
    *(uint8_t*)0x7fff001ff48d = t682;
    *(uint8_t*)0x7fff001ff48c = t683;
    *(uint8_t*)0x7fff001ff48b = t684;
    *(uint8_t*)0x7fff001ff48a = t685;
    *(uint8_t*)0x7fff001ff489 = t686;
    *(uint8_t*)0x7fff001ff488 = t687;
    *(uint8_t*)0x7fff001ff487 = t680;
    *(uint8_t*)0x7fff001ff486 = t681;
    *(uint8_t*)0x7fff001ff485 = t682;
    *(uint8_t*)0x7fff001ff484 = t683;
    *(uint8_t*)0x7fff001ff483 = t684;
    *(uint8_t*)0x7fff001ff482 = t685;
    *(uint8_t*)0x7fff001ff481 = t686;
    *(uint128_t*)0x7fff001ff480 = v7417;

    // 0x14027c264: movaps xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff49f = t680;
    *(uint8_t*)0x7fff001ff49e = t681;
    *(uint8_t*)0x7fff001ff49d = t682;
    *(uint8_t*)0x7fff001ff49c = t683;
    *(uint8_t*)0x7fff001ff49b = t684;
    *(uint8_t*)0x7fff001ff49a = t685;
    *(uint8_t*)0x7fff001ff499 = t686;
    *(uint8_t*)0x7fff001ff498 = t687;
    *(uint8_t*)0x7fff001ff497 = t680;
    *(uint8_t*)0x7fff001ff496 = t681;
    *(uint8_t*)0x7fff001ff495 = t682;
    *(uint8_t*)0x7fff001ff494 = t683;
    *(uint8_t*)0x7fff001ff493 = t684;
    *(uint8_t*)0x7fff001ff492 = t685;
    *(uint8_t*)0x7fff001ff491 = t686;
    *(uint128_t*)0x7fff001ff490 = v7417;

    // 0x14027c26f: movaps xmmword ptr [rcx - 0x20], xmm0
    *(uint8_t*)0x7fff001ff4af = t680;
    *(uint8_t*)0x7fff001ff4ae = t681;
    *(uint8_t*)0x7fff001ff4ad = t682;
    *(uint8_t*)0x7fff001ff4ac = t683;
    *(uint8_t*)0x7fff001ff4ab = t684;
    *(uint8_t*)0x7fff001ff4aa = t685;
    *(uint8_t*)0x7fff001ff4a9 = t686;
    *(uint8_t*)0x7fff001ff4a8 = t687;
    *(uint8_t*)0x7fff001ff4a7 = t680;
    *(uint8_t*)0x7fff001ff4a6 = t681;
    *(uint8_t*)0x7fff001ff4a5 = t682;
    *(uint8_t*)0x7fff001ff4a4 = t683;
    *(uint8_t*)0x7fff001ff4a3 = t684;
    *(uint8_t*)0x7fff001ff4a2 = t685;
    *(uint8_t*)0x7fff001ff4a1 = t686;
    *(uint128_t*)0x7fff001ff4a0 = v7417;

    // 0x14027c273: movaps xmmword ptr [rcx - 0x10], xmm0
    *(uint8_t*)0x7fff001ff4bf = t680;
    *(uint8_t*)0x7fff001ff4be = t681;
    *(uint8_t*)0x7fff001ff4bd = t682;
    *(uint8_t*)0x7fff001ff4bc = t683;
    *(uint8_t*)0x7fff001ff4bb = t684;
    *(uint8_t*)0x7fff001ff4ba = t685;
    *(uint8_t*)0x7fff001ff4b9 = t686;
    *(uint8_t*)0x7fff001ff4b8 = t687;
    *(uint8_t*)0x7fff001ff4b7 = t680;
    *(uint8_t*)0x7fff001ff4b6 = t681;
    *(uint8_t*)0x7fff001ff4b5 = t682;
    *(uint8_t*)0x7fff001ff4b4 = t683;
    *(uint8_t*)0x7fff001ff4b3 = t684;
    *(uint8_t*)0x7fff001ff4b2 = t685;
    *(uint8_t*)0x7fff001ff4b1 = t686;
    *(uint128_t*)0x7fff001ff4b0 = v7417;

    // 0x14027c261: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff4cf = t680;
    *(uint8_t*)0x7fff001ff4ce = t681;
    *(uint8_t*)0x7fff001ff4cd = t682;
    *(uint8_t*)0x7fff001ff4cc = t683;
    *(uint8_t*)0x7fff001ff4cb = t684;
    *(uint8_t*)0x7fff001ff4ca = t685;
    *(uint8_t*)0x7fff001ff4c9 = t686;
    *(uint8_t*)0x7fff001ff4c8 = t687;
    *(uint8_t*)0x7fff001ff4c7 = t680;
    *(uint8_t*)0x7fff001ff4c6 = t681;
    *(uint8_t*)0x7fff001ff4c5 = t682;
    *(uint8_t*)0x7fff001ff4c4 = t683;
    *(uint8_t*)0x7fff001ff4c3 = t684;
    *(uint8_t*)0x7fff001ff4c2 = t685;
    *(uint8_t*)0x7fff001ff4c1 = t686;
    *(uint128_t*)0x7fff001ff4c0 = v7417;

    // 0x14027c264: movaps xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff4df = t680;
    *(uint8_t*)0x7fff001ff4de = t681;
    *(uint8_t*)0x7fff001ff4dd = t682;
    *(uint8_t*)0x7fff001ff4dc = t683;
    *(uint8_t*)0x7fff001ff4db = t684;
    *(uint8_t*)0x7fff001ff4da = t685;
    *(uint8_t*)0x7fff001ff4d9 = t686;
    *(uint8_t*)0x7fff001ff4d8 = t687;
    *(uint8_t*)0x7fff001ff4d7 = t680;
    *(uint8_t*)0x7fff001ff4d6 = t681;
    *(uint8_t*)0x7fff001ff4d5 = t682;
    *(uint8_t*)0x7fff001ff4d4 = t683;
    *(uint8_t*)0x7fff001ff4d3 = t684;
    *(uint8_t*)0x7fff001ff4d2 = t685;
    *(uint8_t*)0x7fff001ff4d1 = t686;
    *(uint128_t*)0x7fff001ff4d0 = v7417;

    // 0x14027c26f: movaps xmmword ptr [rcx - 0x20], xmm0
    *(uint8_t*)0x7fff001ff4ef = t680;
    *(uint8_t*)0x7fff001ff4ee = t681;
    *(uint8_t*)0x7fff001ff4ed = t682;
    *(uint8_t*)0x7fff001ff4ec = t683;
    *(uint8_t*)0x7fff001ff4eb = t684;
    *(uint8_t*)0x7fff001ff4ea = t685;
    *(uint8_t*)0x7fff001ff4e9 = t686;
    *(uint8_t*)0x7fff001ff4e8 = t687;
    *(uint8_t*)0x7fff001ff4e7 = t680;
    *(uint8_t*)0x7fff001ff4e6 = t681;
    *(uint8_t*)0x7fff001ff4e5 = t682;
    *(uint8_t*)0x7fff001ff4e4 = t683;
    *(uint8_t*)0x7fff001ff4e3 = t684;
    *(uint8_t*)0x7fff001ff4e2 = t685;
    *(uint8_t*)0x7fff001ff4e1 = t686;
    *(uint128_t*)0x7fff001ff4e0 = v7417;

    // 0x14027c273: movaps xmmword ptr [rcx - 0x10], xmm0
    *(uint8_t*)0x7fff001ff4ff = t680;
    *(uint8_t*)0x7fff001ff4fe = t681;
    *(uint8_t*)0x7fff001ff4fd = t682;
    *(uint8_t*)0x7fff001ff4fc = t683;
    *(uint8_t*)0x7fff001ff4fb = t684;
    *(uint8_t*)0x7fff001ff4fa = t685;
    *(uint8_t*)0x7fff001ff4f9 = t686;
    *(uint8_t*)0x7fff001ff4f8 = t687;
    *(uint8_t*)0x7fff001ff4f7 = t680;
    *(uint8_t*)0x7fff001ff4f6 = t681;
    *(uint8_t*)0x7fff001ff4f5 = t682;
    *(uint8_t*)0x7fff001ff4f4 = t683;
    *(uint8_t*)0x7fff001ff4f3 = t684;
    *(uint8_t*)0x7fff001ff4f2 = t685;
    *(uint8_t*)0x7fff001ff4f1 = t686;
    *(uint128_t*)0x7fff001ff4f0 = v7417;

    // 0x14027c261: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff50f = t680;
    *(uint8_t*)0x7fff001ff50e = t681;
    *(uint8_t*)0x7fff001ff50d = t682;
    *(uint8_t*)0x7fff001ff50c = t683;
    *(uint8_t*)0x7fff001ff50b = t684;
    *(uint8_t*)0x7fff001ff50a = t685;
    *(uint8_t*)0x7fff001ff509 = t686;
    *(uint8_t*)0x7fff001ff508 = t687;
    *(uint8_t*)0x7fff001ff507 = t680;
    *(uint8_t*)0x7fff001ff506 = t681;
    *(uint8_t*)0x7fff001ff505 = t682;
    *(uint8_t*)0x7fff001ff504 = t683;
    *(uint8_t*)0x7fff001ff503 = t684;
    *(uint8_t*)0x7fff001ff502 = t685;
    *(uint8_t*)0x7fff001ff501 = t686;
    *(uint128_t*)0x7fff001ff500 = v7417;

    // 0x14027c264: movaps xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff51f = t680;
    *(uint8_t*)0x7fff001ff51e = t681;
    *(uint8_t*)0x7fff001ff51d = t682;
    *(uint8_t*)0x7fff001ff51c = t683;
    *(uint8_t*)0x7fff001ff51b = t684;
    *(uint8_t*)0x7fff001ff51a = t685;
    *(uint8_t*)0x7fff001ff519 = t686;
    *(uint8_t*)0x7fff001ff518 = t687;
    *(uint8_t*)0x7fff001ff517 = t680;
    *(uint8_t*)0x7fff001ff516 = t681;
    *(uint8_t*)0x7fff001ff515 = t682;
    *(uint8_t*)0x7fff001ff514 = t683;
    *(uint8_t*)0x7fff001ff513 = t684;
    *(uint8_t*)0x7fff001ff512 = t685;
    *(uint8_t*)0x7fff001ff511 = t686;
    *(uint128_t*)0x7fff001ff510 = v7417;

    // 0x14027c26f: movaps xmmword ptr [rcx - 0x20], xmm0
    *(uint8_t*)0x7fff001ff52f = t680;
    *(uint8_t*)0x7fff001ff52e = t681;
    *(uint8_t*)0x7fff001ff52d = t682;
    *(uint8_t*)0x7fff001ff52c = t683;
    *(uint8_t*)0x7fff001ff52b = t684;
    *(uint8_t*)0x7fff001ff52a = t685;
    *(uint8_t*)0x7fff001ff529 = t686;
    *(uint8_t*)0x7fff001ff528 = t687;
    *(uint8_t*)0x7fff001ff527 = t680;
    *(uint8_t*)0x7fff001ff526 = t681;
    *(uint8_t*)0x7fff001ff525 = t682;
    *(uint8_t*)0x7fff001ff524 = t683;
    *(uint8_t*)0x7fff001ff523 = t684;
    *(uint8_t*)0x7fff001ff522 = t685;
    *(uint8_t*)0x7fff001ff521 = t686;
    *(uint128_t*)0x7fff001ff520 = v7417;

    // 0x14027c273: movaps xmmword ptr [rcx - 0x10], xmm0
    *(uint8_t*)0x7fff001ff53f = t680;
    *(uint8_t*)0x7fff001ff53e = t681;
    *(uint8_t*)0x7fff001ff53d = t682;
    *(uint8_t*)0x7fff001ff53c = t683;
    *(uint8_t*)0x7fff001ff53b = t684;
    *(uint8_t*)0x7fff001ff53a = t685;
    *(uint8_t*)0x7fff001ff539 = t686;
    *(uint8_t*)0x7fff001ff538 = t687;
    *(uint8_t*)0x7fff001ff537 = t680;
    *(uint8_t*)0x7fff001ff536 = t681;
    *(uint8_t*)0x7fff001ff535 = t682;
    *(uint8_t*)0x7fff001ff534 = t683;
    *(uint8_t*)0x7fff001ff533 = t684;
    *(uint8_t*)0x7fff001ff532 = t685;
    *(uint8_t*)0x7fff001ff531 = t686;
    *(uint128_t*)0x7fff001ff530 = v7417;

    // 0x14027c261: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff54f = t680;
    *(uint8_t*)0x7fff001ff54e = t681;
    *(uint8_t*)0x7fff001ff54d = t682;
    *(uint8_t*)0x7fff001ff54c = t683;
    *(uint8_t*)0x7fff001ff54b = t684;
    *(uint8_t*)0x7fff001ff54a = t685;
    *(uint8_t*)0x7fff001ff549 = t686;
    *(uint8_t*)0x7fff001ff548 = t687;
    *(uint8_t*)0x7fff001ff547 = t680;
    *(uint8_t*)0x7fff001ff546 = t681;
    *(uint8_t*)0x7fff001ff545 = t682;
    *(uint8_t*)0x7fff001ff544 = t683;
    *(uint8_t*)0x7fff001ff543 = t684;
    *(uint8_t*)0x7fff001ff542 = t685;
    *(uint8_t*)0x7fff001ff541 = t686;
    *(uint128_t*)0x7fff001ff540 = v7417;

    // 0x14027c264: movaps xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff55f = t680;
    *(uint8_t*)0x7fff001ff55e = t681;
    *(uint8_t*)0x7fff001ff55d = t682;
    *(uint8_t*)0x7fff001ff55c = t683;
    *(uint8_t*)0x7fff001ff55b = t684;
    *(uint8_t*)0x7fff001ff55a = t685;
    *(uint8_t*)0x7fff001ff559 = t686;
    *(uint8_t*)0x7fff001ff558 = t687;
    *(uint8_t*)0x7fff001ff557 = t680;
    *(uint8_t*)0x7fff001ff556 = t681;
    *(uint8_t*)0x7fff001ff555 = t682;
    *(uint8_t*)0x7fff001ff554 = t683;
    *(uint8_t*)0x7fff001ff553 = t684;
    *(uint8_t*)0x7fff001ff552 = t685;
    *(uint8_t*)0x7fff001ff551 = t686;
    *(uint128_t*)0x7fff001ff550 = v7417;

    // 0x14027c26f: movaps xmmword ptr [rcx - 0x20], xmm0
    *(uint8_t*)0x7fff001ff56f = t680;
    *(uint8_t*)0x7fff001ff56e = t681;
    *(uint8_t*)0x7fff001ff56d = t682;
    *(uint8_t*)0x7fff001ff56c = t683;
    *(uint8_t*)0x7fff001ff56b = t684;
    *(uint8_t*)0x7fff001ff56a = t685;
    *(uint8_t*)0x7fff001ff569 = t686;
    *(uint8_t*)0x7fff001ff568 = t687;
    *(uint8_t*)0x7fff001ff567 = t680;
    *(uint8_t*)0x7fff001ff566 = t681;
    *(uint8_t*)0x7fff001ff565 = t682;
    *(uint8_t*)0x7fff001ff564 = t683;
    *(uint8_t*)0x7fff001ff563 = t684;
    *(uint8_t*)0x7fff001ff562 = t685;
    *(uint8_t*)0x7fff001ff561 = t686;
    *(uint128_t*)0x7fff001ff560 = v7417;

    // 0x14027c273: movaps xmmword ptr [rcx - 0x10], xmm0
    *(uint8_t*)0x7fff001ff57f = t680;
    *(uint8_t*)0x7fff001ff57e = t681;
    *(uint8_t*)0x7fff001ff57d = t682;
    *(uint8_t*)0x7fff001ff57c = t683;
    *(uint8_t*)0x7fff001ff57b = t684;
    *(uint8_t*)0x7fff001ff57a = t685;
    *(uint8_t*)0x7fff001ff579 = t686;
    *(uint8_t*)0x7fff001ff578 = t687;
    *(uint8_t*)0x7fff001ff577 = t680;
    *(uint8_t*)0x7fff001ff576 = t681;
    *(uint8_t*)0x7fff001ff575 = t682;
    *(uint8_t*)0x7fff001ff574 = t683;
    *(uint8_t*)0x7fff001ff573 = t684;
    *(uint8_t*)0x7fff001ff572 = t685;
    *(uint8_t*)0x7fff001ff571 = t686;
    *(uint128_t*)0x7fff001ff570 = v7417;

    // 0x14027c261: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff58f = t680;
    *(uint8_t*)0x7fff001ff58e = t681;
    *(uint8_t*)0x7fff001ff58d = t682;
    *(uint8_t*)0x7fff001ff58c = t683;
    *(uint8_t*)0x7fff001ff58b = t684;
    *(uint8_t*)0x7fff001ff58a = t685;
    *(uint8_t*)0x7fff001ff589 = t686;
    *(uint8_t*)0x7fff001ff588 = t687;
    *(uint8_t*)0x7fff001ff587 = t680;
    *(uint8_t*)0x7fff001ff586 = t681;
    *(uint8_t*)0x7fff001ff585 = t682;
    *(uint8_t*)0x7fff001ff584 = t683;
    *(uint8_t*)0x7fff001ff583 = t684;
    *(uint8_t*)0x7fff001ff582 = t685;
    *(uint8_t*)0x7fff001ff581 = t686;
    *(uint128_t*)0x7fff001ff580 = v7417;

    // 0x14027c264: movaps xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff59f = t680;
    *(uint8_t*)0x7fff001ff59e = t681;
    *(uint8_t*)0x7fff001ff59d = t682;
    *(uint8_t*)0x7fff001ff59c = t683;
    *(uint8_t*)0x7fff001ff59b = t684;
    *(uint8_t*)0x7fff001ff59a = t685;
    *(uint8_t*)0x7fff001ff599 = t686;
    *(uint8_t*)0x7fff001ff598 = t687;
    *(uint8_t*)0x7fff001ff597 = t680;
    *(uint8_t*)0x7fff001ff596 = t681;
    *(uint8_t*)0x7fff001ff595 = t682;
    *(uint8_t*)0x7fff001ff594 = t683;
    *(uint8_t*)0x7fff001ff593 = t684;
    *(uint8_t*)0x7fff001ff592 = t685;
    *(uint8_t*)0x7fff001ff591 = t686;
    *(uint128_t*)0x7fff001ff590 = v7417;

    // 0x14027c26f: movaps xmmword ptr [rcx - 0x20], xmm0
    *(uint8_t*)0x7fff001ff5af = t680;
    *(uint8_t*)0x7fff001ff5ae = t681;
    *(uint8_t*)0x7fff001ff5ad = t682;
    *(uint8_t*)0x7fff001ff5ac = t683;
    *(uint8_t*)0x7fff001ff5ab = t684;
    *(uint8_t*)0x7fff001ff5aa = t685;
    *(uint8_t*)0x7fff001ff5a9 = t686;
    *(uint8_t*)0x7fff001ff5a8 = t687;
    *(uint8_t*)0x7fff001ff5a7 = t680;
    *(uint8_t*)0x7fff001ff5a6 = t681;
    *(uint8_t*)0x7fff001ff5a5 = t682;
    *(uint8_t*)0x7fff001ff5a4 = t683;
    *(uint8_t*)0x7fff001ff5a3 = t684;
    *(uint8_t*)0x7fff001ff5a2 = t685;
    *(uint8_t*)0x7fff001ff5a1 = t686;
    *(uint128_t*)0x7fff001ff5a0 = v7417;

    // 0x14027c273: movaps xmmword ptr [rcx - 0x10], xmm0
    *(uint8_t*)0x7fff001ff5bf = t680;
    *(uint8_t*)0x7fff001ff5be = t681;
    *(uint8_t*)0x7fff001ff5bd = t682;
    *(uint8_t*)0x7fff001ff5bc = t683;
    *(uint8_t*)0x7fff001ff5bb = t684;
    *(uint8_t*)0x7fff001ff5ba = t685;
    *(uint8_t*)0x7fff001ff5b9 = t686;
    *(uint8_t*)0x7fff001ff5b8 = t687;
    *(uint8_t*)0x7fff001ff5b7 = t680;
    *(uint8_t*)0x7fff001ff5b6 = t681;
    *(uint8_t*)0x7fff001ff5b5 = t682;
    *(uint8_t*)0x7fff001ff5b4 = t683;
    *(uint8_t*)0x7fff001ff5b3 = t684;
    *(uint8_t*)0x7fff001ff5b2 = t685;
    *(uint8_t*)0x7fff001ff5b1 = t686;
    *(uint128_t*)0x7fff001ff5b0 = v7417;

    // 0x14027c279: movaps xmmword ptr [r9], xmm0
    *(uint8_t*)0x7fff001ff5af = t680;
    *(uint8_t*)0x7fff001ff5ae = t681;
    *(uint8_t*)0x7fff001ff5ad = t682;
    *(uint8_t*)0x7fff001ff5ac = t683;
    *(uint8_t*)0x7fff001ff5ab = t684;
    *(uint8_t*)0x7fff001ff5aa = t685;
    *(uint8_t*)0x7fff001ff5a9 = t686;
    *(uint8_t*)0x7fff001ff5a8 = t687;
    *(uint8_t*)0x7fff001ff5a7 = t680;
    *(uint8_t*)0x7fff001ff5a6 = t681;
    *(uint8_t*)0x7fff001ff5a5 = t682;
    *(uint8_t*)0x7fff001ff5a4 = t683;
    *(uint8_t*)0x7fff001ff5a3 = t684;
    *(uint8_t*)0x7fff001ff5a2 = t685;
    *(uint8_t*)0x7fff001ff5a1 = t686;
    *(uint128_t*)0x7fff001ff5a0 = v7417;

    // 0x14027c27d: movaps xmmword ptr [r9 + 0x10], xmm0
    *(uint8_t*)0x7fff001ff5bf = t680;
    *(uint8_t*)0x7fff001ff5be = t681;
    *(uint8_t*)0x7fff001ff5bd = t682;
    *(uint8_t*)0x7fff001ff5bc = t683;
    *(uint8_t*)0x7fff001ff5bb = t684;
    *(uint8_t*)0x7fff001ff5ba = t685;
    *(uint8_t*)0x7fff001ff5b9 = t686;
    *(uint8_t*)0x7fff001ff5b8 = t687;
    *(uint8_t*)0x7fff001ff5b7 = t680;
    *(uint8_t*)0x7fff001ff5b6 = t681;
    *(uint8_t*)0x7fff001ff5b5 = t682;
    *(uint8_t*)0x7fff001ff5b4 = t683;
    *(uint8_t*)0x7fff001ff5b3 = t684;
    *(uint8_t*)0x7fff001ff5b2 = t685;
    *(uint8_t*)0x7fff001ff5b1 = t686;
    *(uint128_t*)0x7fff001ff5b0 = v7417;

    // 0x14027c282: movaps xmmword ptr [r9 + 0x20], xmm0
    *(uint8_t*)0x7fff001ff5cf = t680;
    *(uint8_t*)0x7fff001ff5ce = t681;
    *(uint8_t*)0x7fff001ff5cd = t682;
    *(uint8_t*)0x7fff001ff5cc = t683;
    *(uint8_t*)0x7fff001ff5cb = t684;
    *(uint8_t*)0x7fff001ff5ca = t685;
    *(uint8_t*)0x7fff001ff5c9 = t686;
    *(uint8_t*)0x7fff001ff5c7 = t680;
    *(uint8_t*)0x7fff001ff5c6 = t681;
    *(uint8_t*)0x7fff001ff5c5 = t682;
    *(uint8_t*)0x7fff001ff5c4 = t683;
    *(uint8_t*)0x7fff001ff5c3 = t684;
    *(uint8_t*)0x7fff001ff5c2 = t685;
    *(uint8_t*)0x7fff001ff5c1 = t686;
    *(uint128_t*)0x7fff001ff5c0 = v7417;

    // 0x14027c287: movups xmmword ptr [rdx], xmm0
    *(uint8_t*)0x7fff001ff5d7 = t680;
    *(uint8_t*)0x7fff001ff5d6 = t681;
    *(uint8_t*)0x7fff001ff5d5 = t682;
    *(uint8_t*)0x7fff001ff5d4 = t683;
    *(uint8_t*)0x7fff001ff5d3 = t684;
    *(uint8_t*)0x7fff001ff5d2 = t685;
    *(uint8_t*)0x7fff001ff5d1 = t686;
    *(uint8_t*)0x7fff001ff5d0 = t687;
    *(uint8_t*)0x7fff001ff5cf = t680;
    *(uint8_t*)0x7fff001ff5ce = t681;
    *(uint8_t*)0x7fff001ff5cd = t682;
    *(uint8_t*)0x7fff001ff5cc = t683;
    *(uint8_t*)0x7fff001ff5cb = t684;
    *(uint8_t*)0x7fff001ff5ca = t685;
    *(uint8_t*)0x7fff001ff5c9 = t686;
    *(uint128_t*)0x7fff001ff5c8 = v7417;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t689;
    *(uint8_t*)0x7fff001fee4e = t690;
    *(uint8_t*)0x7fff001fee4d = t691;
    *(uint8_t*)0x7fff001fee4c = t692;
    *(uint8_t*)0x7fff001fee4b = t693;
    *(uint8_t*)0x7fff001fee4a = t694;
    *(uint8_t*)0x7fff001fee49 = t695;
    *(uint64_t*)0x7fff001fee48 = v8021;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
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
    *(uint8_t*)0x7fff001fee77 = t696;
    *(uint8_t*)0x7fff001fee76 = t697;
    *(uint8_t*)0x7fff001fee75 = t698;
    *(uint8_t*)0x7fff001fee74 = t699;
    *(uint8_t*)0x7fff001fee73 = t700;
    *(uint8_t*)0x7fff001fee72 = t701;
    *(uint8_t*)0x7fff001fee71 = t702;
    *(uint64_t*)0x7fff001fee70 = v8029;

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
    *(uint64_t*)0x7fff001fee88 = v7334;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t703;
    *(uint8_t*)0x7fff001fee96 = t704;
    *(uint8_t*)0x7fff001fee95 = t705;
    *(uint8_t*)0x7fff001fee94 = t706;
    *(uint8_t*)0x7fff001fee93 = t707;
    *(uint8_t*)0x7fff001fee92 = t708;
    *(uint8_t*)0x7fff001fee91 = t709;
    *(uint64_t*)0x7fff001fee90 = v7336;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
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
    *(uint8_t*)0x7fff001feecf = t710;
    *(uint8_t*)0x7fff001feece = t711;
    *(uint8_t*)0x7fff001feecd = t712;
    *(uint8_t*)0x7fff001feecc = t713;
    *(uint8_t*)0x7fff001feecb = t714;
    *(uint8_t*)0x7fff001feeca = t715;
    *(uint8_t*)0x7fff001feec9 = t716;
    *(uint64_t*)0x7fff001feec8 = v7344;

    // 0x14038d0a3: push rax
    *(uint8_t*)0x7fff001fee37 = t717;
    *(uint8_t*)0x7fff001fee36 = t718;
    *(uint8_t*)0x7fff001fee35 = t719;
    *(uint8_t*)0x7fff001fee34 = t720;
    *(uint8_t*)0x7fff001fee33 = t721;
    *(uint8_t*)0x7fff001fee32 = t722;
    *(uint8_t*)0x7fff001fee31 = t723;
    *(uint64_t*)0x7fff001fee30 = v7402;

    // 0x14038d0a4: pushfq
    *(uint8_t*)0x7fff001fee2f = t724;
    *(uint8_t*)0x7fff001fee2e = t725;
    *(uint8_t*)0x7fff001fee2d = t726;
    *(uint8_t*)0x7fff001fee2c = t727;
    *(uint8_t*)0x7fff001fee2b = t728;
    *(uint8_t*)0x7fff001fee2a = t729;
    *(uint8_t*)0x7fff001fee29 = t730;
    *(uint64_t*)0x7fff001fee28 = t151;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = t731;
    *(uint8_t*)0x7fff001feed6 = t732;
    *(uint8_t*)0x7fff001feed5 = t733;
    *(uint8_t*)0x7fff001feed4 = t734;
    *(uint8_t*)0x7fff001feed3 = t735;
    *(uint8_t*)0x7fff001feed2 = t736;
    *(uint8_t*)0x7fff001feed1 = t730;
    *(uint64_t*)0x7fff001feed0 = v8361;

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
    *(uint8_t*)0x7fff001fee37 = t737;
    *(uint8_t*)0x7fff001fee36 = t738;
    *(uint8_t*)0x7fff001fee35 = t739;
    *(uint8_t*)0x7fff001fee34 = t740;
    *(uint8_t*)0x7fff001fee33 = t741;
    *(uint8_t*)0x7fff001fee32 = t742;
    *(uint8_t*)0x7fff001fee31 = t743;
    *(uint64_t*)0x7fff001fee30 = v8375;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8409;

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
    *(uint8_t*)0x7fff001fee2f = t744;
    *(uint8_t*)0x7fff001fee2e = t745;
    *(uint8_t*)0x7fff001fee2d = t746;
    *(uint8_t*)0x7fff001fee2c = t747;
    *(uint8_t*)0x7fff001fee2b = t748;
    *(uint8_t*)0x7fff001fee2a = t749;
    *(uint8_t*)0x7fff001fee29 = t750;
    *(uint64_t*)0x7fff001fee28 = v8422;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t751;
    *(uint8_t*)0x7fff001fee26 = t752;
    *(uint8_t*)0x7fff001fee25 = t753;
    *(uint8_t*)0x7fff001fee24 = t754;
    *(uint8_t*)0x7fff001fee23 = t755;
    *(uint8_t*)0x7fff001fee22 = t756;
    *(uint8_t*)0x7fff001fee21 = t757;
    *(uint64_t*)0x7fff001fee20 = v7374;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v8484;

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
    *(uint8_t*)0x7fff001fef2f = t758;
    *(uint8_t*)0x7fff001fef2e = t759;
    *(uint8_t*)0x7fff001fef2d = t760;
    *(uint8_t*)0x7fff001fef2c = t761;
    *(uint8_t*)0x7fff001fef2b = t762;
    *(uint8_t*)0x7fff001fef2a = t763;
    *(uint8_t*)0x7fff001fef29 = t764;
    *(uint64_t*)0x7fff001fef28 = v7509;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = t765;
    *(uint8_t*)0x7fff001fef36 = t766;
    *(uint8_t*)0x7fff001fef35 = t767;
    *(uint8_t*)0x7fff001fef34 = t768;
    *(uint8_t*)0x7fff001fef33 = t769;
    *(uint8_t*)0x7fff001fef32 = t770;
    *(uint8_t*)0x7fff001fef31 = t771;
    *(uint64_t*)0x7fff001fef30 = v8500;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t772;
    *(uint8_t*)0x7fff001fef3e = t773;
    *(uint8_t*)0x7fff001fef3d = t774;
    *(uint8_t*)0x7fff001fef3c = t775;
    *(uint8_t*)0x7fff001fef3b = t776;
    *(uint8_t*)0x7fff001fef3a = t777;
    *(uint8_t*)0x7fff001fef39 = t778;
    *(uint64_t*)0x7fff001fef38 = v7358;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t779;
    *(uint8_t*)0x7fff001fef46 = t780;
    *(uint8_t*)0x7fff001fef45 = t781;
    *(uint8_t*)0x7fff001fef44 = t782;
    *(uint8_t*)0x7fff001fef43 = t783;
    *(uint8_t*)0x7fff001fef42 = t784;
    *(uint8_t*)0x7fff001fef41 = t785;
    *(uint64_t*)0x7fff001fef40 = v7360;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7362;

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
    *(uint8_t*)0x7fff001fef67 = t786;
    *(uint8_t*)0x7fff001fef66 = t787;
    *(uint8_t*)0x7fff001fef65 = t788;
    *(uint8_t*)0x7fff001fef64 = t789;
    *(uint8_t*)0x7fff001fef63 = t790;
    *(uint8_t*)0x7fff001fef62 = t791;
    *(uint8_t*)0x7fff001fef61 = t792;
    *(uint64_t*)0x7fff001fef60 = v7366;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7368;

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
    *(uint8_t*)0x7fff001fef97 = t793;
    *(uint8_t*)0x7fff001fef96 = t794;
    *(uint8_t*)0x7fff001fef95 = t795;
    *(uint8_t*)0x7fff001fef94 = t796;
    *(uint8_t*)0x7fff001fef93 = t797;
    *(uint8_t*)0x7fff001fef92 = t798;
    *(uint8_t*)0x7fff001fef91 = t799;
    *(uint64_t*)0x7fff001fef90 = v8497;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t800;
    *(uint8_t*)0x7fff001fef9e = t801;
    *(uint8_t*)0x7fff001fef9d = t802;
    *(uint8_t*)0x7fff001fef9c = t803;
    *(uint8_t*)0x7fff001fef9b = t804;
    *(uint8_t*)0x7fff001fef9a = t805;
    *(uint8_t*)0x7fff001fef99 = t806;
    *(uint64_t*)0x7fff001fef98 = v7376;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = t680;
    *(uint8_t*)0x7fff001fefae = t681;
    *(uint8_t*)0x7fff001fefad = t682;
    *(uint8_t*)0x7fff001fefac = t683;
    *(uint8_t*)0x7fff001fefab = t684;
    *(uint8_t*)0x7fff001fefaa = t685;
    *(uint8_t*)0x7fff001fefa9 = t686;
    *(uint8_t*)0x7fff001fefa8 = t687;
    *(uint8_t*)0x7fff001fefa7 = t680;
    *(uint8_t*)0x7fff001fefa6 = t681;
    *(uint8_t*)0x7fff001fefa5 = t682;
    *(uint8_t*)0x7fff001fefa4 = t683;
    *(uint8_t*)0x7fff001fefa3 = t684;
    *(uint8_t*)0x7fff001fefa2 = t685;
    *(uint8_t*)0x7fff001fefa1 = t686;
    *(uint128_t*)0x7fff001fefa0 = v7417;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t807;
    *(uint8_t*)0x7fff001fefb6 = t808;
    *(uint8_t*)0x7fff001fefb5 = t809;
    *(uint8_t*)0x7fff001fefb4 = t810;
    *(uint8_t*)0x7fff001fefb3 = t811;
    *(uint8_t*)0x7fff001fefb2 = t812;
    *(uint8_t*)0x7fff001fefb1 = t813;
    *(uint64_t*)0x7fff001fefb0 = v7505;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403e1d37: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8771;

    // 0x1412eb7e6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8804;

    // 0x1412eb7f7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8825;

    // 0x14291c9c7: push rbp
    *(uint8_t*)0x7fff001fee37 = t786;
    *(uint8_t*)0x7fff001fee36 = t787;
    *(uint8_t*)0x7fff001fee35 = t788;
    *(uint8_t*)0x7fff001fee34 = t789;
    *(uint8_t*)0x7fff001fee33 = t790;
    *(uint8_t*)0x7fff001fee32 = t791;
    *(uint8_t*)0x7fff001fee31 = t792;
    *(uint64_t*)0x7fff001fee30 = v7366;

    // 0x14291c9d6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xa3;
    *(uint8_t*)0x7fff001fedf6 = 0xf4;
    *(uint8_t*)0x7fff001fedf5 = 0x34;
    *(uint8_t*)0x7fff001fedf4 = 0xf2;
    *(uint8_t*)0x7fff001fedf3 = 0x9c;
    *(uint8_t*)0x7fff001fedf2 = 0x68;
    *(uint8_t*)0x7fff001fedf1 = 0x2d;
    *(uint64_t*)0x7fff001fedf0 = v8886;

    // 0x14291c9df: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t814;
    *(uint8_t*)0x7fff001fedee = t815;
    *(uint8_t*)0x7fff001feded = t816;
    *(uint8_t*)0x7fff001fedec = t817;
    *(uint8_t*)0x7fff001fedeb = t818;
    *(uint8_t*)0x7fff001fedea = t819;
    *(uint8_t*)0x7fff001fede9 = t820;
    *(uint64_t*)0x7fff001fede8 = v8899;

    // 0x14291ca09: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xf434d9bf558bc248;

    // 0x14291ca1f: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x16f6ad7eec785148;

    // 0x14291ca29: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v8966;

    // 0x14291ca39: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x16f6ad7eec785147;

    // 0x14291ca40: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8998;

    // 0x14291ca50: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v8947;

    // 0x14291ca6e: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t821;
    *(uint8_t*)0x7fff001fed3e = t822;
    *(uint8_t*)0x7fff001fed3d = t823;
    *(uint8_t*)0x7fff001fed3c = t824;
    *(uint8_t*)0x7fff001fed3b = t825;
    *(uint8_t*)0x7fff001fed3a = t826;
    *(uint8_t*)0x7fff001fed39 = t827;
    *(uint64_t*)0x7fff001fed38 = v9056;

    // 0x14291ca85: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v9071;

    // 0x14291ca9c: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t828;
    *(uint8_t*)0x7fff001fed36 = t829;
    *(uint8_t*)0x7fff001fed35 = t830;
    *(uint8_t*)0x7fff001fed34 = t831;
    *(uint8_t*)0x7fff001fed33 = t832;
    *(uint8_t*)0x7fff001fed32 = t833;
    *(uint8_t*)0x7fff001fed31 = t834;
    *(uint64_t*)0x7fff001fed30 = v9086;

    // 0x14291caab: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t835;
    *(uint8_t*)0x7fff001fedfe = t836;
    *(uint8_t*)0x7fff001fedfd = t837;
    *(uint8_t*)0x7fff001fedfc = t838;
    *(uint8_t*)0x7fff001fedfb = t839;
    *(uint8_t*)0x7fff001fedfa = t840;
    *(uint8_t*)0x7fff001fedf9 = t841;
    *(uint64_t*)0x7fff001fedf8 = v9099;

    // 0x14291cab7: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t842;
    *(uint8_t*)0x7fff001fed26 = t843;
    *(uint8_t*)0x7fff001fed25 = t844;
    *(uint8_t*)0x7fff001fed24 = t845;
    *(uint8_t*)0x7fff001fed23 = t846;
    *(uint8_t*)0x7fff001fed22 = t847;
    *(uint8_t*)0x7fff001fed21 = t848;
    *(uint64_t*)0x7fff001fed20 = v9112;

    // 0x14291cac6: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t849;
    *(uint8_t*)0x7fff001fed2e = t850;
    *(uint8_t*)0x7fff001fed2d = t851;
    *(uint8_t*)0x7fff001fed2c = t852;
    *(uint8_t*)0x7fff001fed2b = t853;
    *(uint8_t*)0x7fff001fed2a = t854;
    *(uint8_t*)0x7fff001fed29 = t855;
    *(uint64_t*)0x7fff001fed28 = v9125;

    // 0x14291cacd: mov word ptr [rdi + r10], bx
    *(uint8_t*)0x7fff001ff431 = 0x0;
    *(uint16_t*)0x7fff001ff430 = 0x1;

    // 0x14291caff: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v9152;

    // 0x14291cb14: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9215;

    // 0x14291cb3c: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t856;
    *(uint8_t*)0x7fff001feda6 = t857;
    *(uint8_t*)0x7fff001feda5 = t858;
    *(uint8_t*)0x7fff001feda4 = t859;
    *(uint8_t*)0x7fff001feda3 = t860;
    *(uint8_t*)0x7fff001feda2 = t861;
    *(uint8_t*)0x7fff001feda1 = t862;
    *(uint64_t*)0x7fff001feda0 = v8912;

    // 0x14291cb53: mov dword ptr [r8 + rdi], r13d
    *(uint8_t*)0x7fff001ff437 = 0x0;
    *(uint8_t*)0x7fff001ff436 = 0x0;
    *(uint8_t*)0x7fff001ff435 = 0x0;
    *(uint8_t*)0x7fff001ff434 = 0x0;
    *(uint32_t*)0x7fff001ff434 = 0x0;

    // 0x14291cb8c: mov dword ptr [rbp - 0x4c], edx
    *(uint8_t*)0x7fff001fede7 = 0x3a;
    *(uint8_t*)0x7fff001fede6 = 0x95;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x20;
    *(uint32_t*)0x7fff001fede4 = 0x3a950020;

    // 0x14291cb99: mov word ptr [rax + r8], dx
    *(uint8_t*)0x7fff001ff439 = 0x0;
    *(uint8_t*)0x7fff001ff438 = 0x20;
    *(uint16_t*)0x7fff001ff438 = 0x20;

    // 0x14291cbb5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x49041ab2e1a344b9;

    // 0x14291cbc9: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x49041ab2e1a344ba;

    // 0x14291cc6c: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v8767;

    // 0x14291cc96: imul r15d, r15d, 0x16ee
    *(bytes<0>*)<sym> = t863;

    // 0x14291cca4: imul r12d, r12d, 0x11be25
    *(bytes<0>*)<sym> = t864;

    // 0x14291ccab: add r12d, r15d
    *(bytes<0>*)<sym> = t865;

    // 0x14291ccae: imul r14d, r14d, 0x924e12
    *(bytes<0>*)<sym> = t866;

    // 0x14291ccb5: add r12d, r14d
    *(bytes<0>*)<sym> = t867;

    // 0x14291ccbc: add ebx, r12d
    *(bytes<0>*)<sym> = t868;

    // 0x14291ccc3: add edi, ebx
    *(bytes<0>*)<sym> = t869;

    // 0x14291ccf2: cmp r9, r10
    *(bytes<0>*)<sym> = t870;

    // 0x14291ccf9: cmp rbx, r10
    *(bytes<0>*)<sym> = t871;

    // 0x14291ccfc: adc r15d, edi
    *(bytes<0>*)<sym> = t872;

    // 0x14291cd06: shl r15d, 0xa
    *(bytes<0>*)<sym> = t873;

    // 0x14291cd0a: or ebx, r15d
    *(bytes<0>*)<sym> = t874;

    // 0x14291cd0d: shl edi, 9
    *(bytes<0>*)<sym> = t875;

    // 0x14291cd10: and ebx, 0x40b835
    *(bytes<0>*)<sym> = t876;

    // 0x14291cd16: cmp r8, r14
    *(bytes<0>*)<sym> = t877;

    // 0x14291cd19: adc r12d, edi
    *(bytes<0>*)<sym> = t878;

    // 0x14291cd1f: cmp r8, rcx
    *(bytes<0>*)<sym> = t879;

    // 0x14291cd22: sbb r12d, ebx
    *(bytes<0>*)<sym> = t880;

    // 0x14291cd25: add r12d, 0x605c1a
    *(bytes<0>*)<sym> = t881;

    // 0x14291cd57: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = t882;
    *(uint8_t*)0x7fff001fed56 = t883;
    *(uint8_t*)0x7fff001fed55 = t884;
    *(uint8_t*)0x7fff001fed54 = t885;
    *(uint8_t*)0x7fff001fed53 = t886;
    *(uint8_t*)0x7fff001fed52 = t887;
    *(uint8_t*)0x7fff001fed51 = t888;
    *(uint64_t*)0x7fff001fed50 = v9906;

    // 0x14291ce63: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t889;
    *(uint8_t*)0x7fff001fee16 = t890;
    *(uint8_t*)0x7fff001fee15 = t891;
    *(uint8_t*)0x7fff001fee14 = t892;
    *(uint8_t*)0x7fff001fee13 = t893;
    *(uint8_t*)0x7fff001fee12 = t894;
    *(uint8_t*)0x7fff001fee11 = t895;
    *(uint64_t*)0x7fff001fee10 = v10256;

    // 0x14291ceb5: cmp r14, rcx
    *(bytes<0>*)<sym> = t896;

    // 0x14291cec0: and ecx, ebx
    *(bytes<0>*)<sym> = t897;

    // 0x14291cec5: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t898;
    *(uint8_t*)0x7fff001fedc6 = t899;
    *(uint8_t*)0x7fff001fedc5 = t900;
    *(uint8_t*)0x7fff001fedc4 = t901;
    *(uint8_t*)0x7fff001fedc3 = t902;
    *(uint8_t*)0x7fff001fedc2 = t903;
    *(uint8_t*)0x7fff001fedc1 = t904;
    *(uint64_t*)0x7fff001fedc0 = v10373;

    // 0x14291cf79: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10586;

    // 0x14291cfc6: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001ff00f = t905;
    *(uint8_t*)0x7fff001ff00e = t906;
    *(uint8_t*)0x7fff001ff00d = t907;
    *(uint8_t*)0x7fff001ff00c = t908;
    *(uint8_t*)0x7fff001ff00b = t909;
    *(uint8_t*)0x7fff001ff00a = t910;
    *(uint8_t*)0x7fff001ff009 = t911;
    *(uint64_t*)0x7fff001ff008 = v10012;

    // 0x14291cfe1: cmp r15, rcx
    *(bytes<0>*)<sym> = t912;

    // 0x14291cfec: movzx eax, r13b
    *(bytes<0>*)<sym> = t913;
    *(bytes<0>*)<sym> = t914;

    // 0x14291cff0: and ecx, eax
    *(bytes<0>*)<sym> = t915;

    // 0x14291cff5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t916;
    *(uint8_t*)0x7fff001fedce = t917;
    *(uint8_t*)0x7fff001fedcd = t918;
    *(uint8_t*)0x7fff001fedcc = t919;
    *(uint8_t*)0x7fff001fedcb = t920;
    *(uint8_t*)0x7fff001fedca = t921;
    *(uint8_t*)0x7fff001fedc9 = t922;
    *(uint64_t*)0x7fff001fedc8 = v10726;

    // 0x14291d115: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v11069;

    // 0x14291d164: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd5979c4f101eb99a;

    // 0x14291d19c: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11223;

    // 0x14291d28a: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v11509;

    // 0x14291d2ab: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t923;
    *(uint8_t*)0x7fff001fed66 = t924;
    *(uint8_t*)0x7fff001fed65 = t925;
    *(uint8_t*)0x7fff001fed64 = t926;
    *(uint8_t*)0x7fff001fed63 = t927;
    *(uint8_t*)0x7fff001fed62 = t928;
    *(uint8_t*)0x7fff001fed61 = t929;
    *(uint64_t*)0x7fff001fed60 = v11289;

    // 0x14291d2e0: cmp r11, rcx
    *(bytes<0>*)<sym> = t930;

    // 0x14291d310: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11672;

    // 0x14291d358: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t931;
    *(uint8_t*)0x7fff001fee2e = t932;
    *(uint8_t*)0x7fff001fee2d = t933;
    *(uint8_t*)0x7fff001fee2c = t934;
    *(uint8_t*)0x7fff001fee2b = t935;
    *(uint8_t*)0x7fff001fee2a = t936;
    *(uint8_t*)0x7fff001fee29 = t937;
    *(uint64_t*)0x7fff001fee28 = v11784;

    // 0x14291d366: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x9c;
    *(uint8_t*)0x7fff001fedde = 0x75;
    *(uint8_t*)0x7fff001feddd = 0xe;
    *(uint8_t*)0x7fff001feddc = 0xe6;
    *(uint8_t*)0x7fff001feddb = 0xc5;
    *(uint8_t*)0x7fff001fedda = 0x6a;
    *(uint8_t*)0x7fff001fedd9 = 0x8e;
    *(uint64_t*)0x7fff001fedd8 = v11033;

    // 0x14291d3ea: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t938;
    *(uint8_t*)0x7fff001fee26 = t939;
    *(uint8_t*)0x7fff001fee25 = t940;
    *(uint8_t*)0x7fff001fee24 = t941;
    *(uint8_t*)0x7fff001fee23 = t920;
    *(uint8_t*)0x7fff001fee22 = t921;
    *(uint8_t*)0x7fff001fee21 = t922;
    *(uint64_t*)0x7fff001fee20 = v11952;

    // 0x14291d3f5: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t942;
    *(uint8_t*)0x7fff001fee0e = t943;
    *(uint8_t*)0x7fff001fee0d = t944;
    *(uint8_t*)0x7fff001fee0c = t945;
    *(uint8_t*)0x7fff001fee0b = t946;
    *(uint8_t*)0x7fff001fee0a = t947;
    *(uint8_t*)0x7fff001fee09 = t948;
    *(uint64_t*)0x7fff001fee08 = v11974;

    // 0x14291d3fc: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t949;
    *(uint8_t*)0x7fff001fee06 = t950;
    *(uint8_t*)0x7fff001fee05 = t951;
    *(uint8_t*)0x7fff001fee04 = t952;
    *(uint8_t*)0x7fff001fee03 = t953;
    *(uint8_t*)0x7fff001fee02 = t954;
    *(uint8_t*)0x7fff001fee01 = t955;
    *(uint64_t*)0x7fff001fee00 = v11993;

    // 0x14291d417: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t956;
    *(uint8_t*)0x7fff001fedee = t957;
    *(uint8_t*)0x7fff001feded = t958;
    *(uint8_t*)0x7fff001fedec = t959;
    *(uint8_t*)0x7fff001fedeb = t960;
    *(uint8_t*)0x7fff001fedea = t961;
    *(uint8_t*)0x7fff001fede9 = t962;
    *(uint64_t*)0x7fff001fede8 = v12050;

    // 0x14291d41f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t963;
    *(uint8_t*)0x7fff001fedfe = t964;
    *(uint8_t*)0x7fff001fedfd = t965;
    *(uint8_t*)0x7fff001fedfc = t966;
    *(uint8_t*)0x7fff001fedfb = t967;
    *(uint8_t*)0x7fff001fedfa = t968;
    *(uint8_t*)0x7fff001fedf9 = t969;
    *(uint64_t*)0x7fff001fedf8 = v12069;

    // 0x14291d42d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t970;
    *(uint8_t*)0x7fff001fed96 = t971;
    *(uint8_t*)0x7fff001fed95 = t972;
    *(uint8_t*)0x7fff001fed94 = t973;
    *(uint8_t*)0x7fff001fed93 = t974;
    *(uint8_t*)0x7fff001fed92 = t975;
    *(uint8_t*)0x7fff001fed91 = t976;
    *(uint64_t*)0x7fff001fed90 = v12092;

    // 0x14291d455: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t977;
    *(uint8_t*)0x7fff001fee16 = t978;
    *(uint8_t*)0x7fff001fee15 = t979;
    *(uint8_t*)0x7fff001fee14 = t980;
    *(uint8_t*)0x7fff001fee13 = t981;
    *(uint8_t*)0x7fff001fee12 = t982;
    *(uint8_t*)0x7fff001fee11 = t983;
    *(uint64_t*)0x7fff001fee10 = v12139;

    // 0x14291d4a3: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t984;
    *(uint8_t*)0x7fff001fed76 = t985;
    *(uint8_t*)0x7fff001fed75 = t986;
    *(uint8_t*)0x7fff001fed74 = t987;
    *(uint8_t*)0x7fff001fed73 = t988;
    *(uint8_t*)0x7fff001fed72 = t989;
    *(uint8_t*)0x7fff001fed71 = t990;
    *(uint64_t*)0x7fff001fed70 = v12210;

    // 0x14291d4be: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t991;
    *(uint8_t*)0x7fff001fed7e = t992;
    *(uint8_t*)0x7fff001fed7d = t993;
    *(uint8_t*)0x7fff001fed7c = t994;
    *(uint8_t*)0x7fff001fed7b = t995;
    *(uint8_t*)0x7fff001fed7a = t996;
    *(uint8_t*)0x7fff001fed79 = t997;
    *(uint64_t*)0x7fff001fed78 = v12243;

    // 0x14291d4e0: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t998;
    *(uint8_t*)0x7fff001fed86 = t999;
    *(uint8_t*)0x7fff001fed85 = t1000;
    *(uint8_t*)0x7fff001fed84 = t1001;
    *(uint8_t*)0x7fff001fed83 = t1002;
    *(uint8_t*)0x7fff001fed82 = t1003;
    *(uint8_t*)0x7fff001fed81 = t1004;
    *(uint64_t*)0x7fff001fed80 = v12278;

    // 0x14291d52b: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v12359;

    // 0x14291d536: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v12374;

    // 0x14291d585: mov qword ptr [r8], rax
    *(uint8_t*)0x7fff001fee47 = t1005;
    *(uint8_t*)0x7fff001fee46 = t1006;
    *(uint8_t*)0x7fff001fee45 = t1007;
    *(uint8_t*)0x7fff001fee44 = t1008;
    *(uint8_t*)0x7fff001fee43 = t1009;
    *(uint8_t*)0x7fff001fee42 = t1010;
    *(uint8_t*)0x7fff001fee41 = t1011;
    *(uint64_t*)0x7fff001fee40 = v12482;

    // 0x14291d588: mov qword ptr [r8 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t1012;
    *(uint8_t*)0x7fff001fee4e = t1013;
    *(uint8_t*)0x7fff001fee4d = t1014;
    *(uint8_t*)0x7fff001fee4c = t1015;
    *(uint8_t*)0x7fff001fee4b = t1016;
    *(uint8_t*)0x7fff001fee4a = t1017;
    *(uint8_t*)0x7fff001fee49 = t1018;
    *(uint64_t*)0x7fff001fee48 = v12472;

    // 0x14291d603: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t1019;
    *(uint8_t*)0x7fff001fee76 = t1020;
    *(uint8_t*)0x7fff001fee75 = t1021;
    *(uint8_t*)0x7fff001fee74 = t1022;
    *(uint8_t*)0x7fff001fee73 = t1023;
    *(uint8_t*)0x7fff001fee72 = t1024;
    *(uint8_t*)0x7fff001fee71 = t1025;
    *(uint64_t*)0x7fff001fee70 = v12630;

    // 0x14291d62a: mov qword ptr [r8 + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t1026;
    *(uint8_t*)0x7fff001fee96 = t1027;
    *(uint8_t*)0x7fff001fee95 = t1028;
    *(uint8_t*)0x7fff001fee94 = t1029;
    *(uint8_t*)0x7fff001fee93 = t1030;
    *(uint8_t*)0x7fff001fee92 = t1031;
    *(uint8_t*)0x7fff001fee91 = t1032;
    *(uint64_t*)0x7fff001fee90 = v12685;

    // 0x14291d675: mov qword ptr [r8 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t1033;
    *(uint8_t*)0x7fff001fef36 = t1034;
    *(uint8_t*)0x7fff001fef35 = t1035;
    *(uint8_t*)0x7fff001fef34 = t1036;
    *(uint8_t*)0x7fff001fef33 = t1037;
    *(uint8_t*)0x7fff001fef32 = t1038;
    *(uint8_t*)0x7fff001fef31 = t1039;
    *(uint64_t*)0x7fff001fef30 = v12798;

    // 0x14291d6a1: mov qword ptr [r8 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t1040;
    *(uint8_t*)0x7fff001fef3e = t1041;
    *(uint8_t*)0x7fff001fef3d = t1042;
    *(uint8_t*)0x7fff001fef3c = t1043;
    *(uint8_t*)0x7fff001fef3b = t1044;
    *(uint8_t*)0x7fff001fef3a = t1045;
    *(uint8_t*)0x7fff001fef39 = t1046;
    *(uint64_t*)0x7fff001fef38 = v12856;

    // 0x14291d735: mov qword ptr [r8 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t1047;
    *(uint8_t*)0x7fff001fefb6 = t1048;
    *(uint8_t*)0x7fff001fefb5 = t1049;
    *(uint8_t*)0x7fff001fefb4 = t1050;
    *(uint8_t*)0x7fff001fefb3 = t1051;
    *(uint8_t*)0x7fff001fefb2 = t1052;
    *(uint8_t*)0x7fff001fefb1 = t1053;
    *(uint64_t*)0x7fff001fefb0 = v13044;

    // 0x14291d754: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1054;
    *(uint8_t*)0x7fff001fefde = t1055;
    *(uint8_t*)0x7fff001fefdd = t1056;
    *(uint8_t*)0x7fff001fefdc = t1057;
    *(uint8_t*)0x7fff001fefdb = t1058;
    *(uint8_t*)0x7fff001fefda = t1059;
    *(uint8_t*)0x7fff001fefd9 = t1060;
    *(uint64_t*)0x7fff001fefd8 = v13081;

    // 0x14291d769: mov qword ptr [r8 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v13102;

    // 0x1404607e3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x7;
    *(uint64_t*)0x7fff001fee38 = 0x1404607e8;

    // 0x1404607f0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x7;
    *(uint64_t*)0x7fff001feff8 = 0x1404607f4;

    // 0x1400ccf09: push r15
    *(uint8_t*)0x7fff001feff7 = t1061;
    *(uint8_t*)0x7fff001feff6 = t1062;
    *(uint8_t*)0x7fff001feff5 = t1063;
    *(uint8_t*)0x7fff001feff4 = t1064;
    *(uint8_t*)0x7fff001feff3 = t1065;
    *(uint8_t*)0x7fff001feff2 = t1066;
    *(uint8_t*)0x7fff001feff1 = t1067;
    *(uint64_t*)0x7fff001feff0 = v13263;

    // 0x1400ccf0b: push r14
    *(uint8_t*)0x7fff001fefef = t1068;
    *(uint8_t*)0x7fff001fefee = t1069;
    *(uint8_t*)0x7fff001fefed = t1070;
    *(uint8_t*)0x7fff001fefec = t1071;
    *(uint8_t*)0x7fff001fefeb = t1072;
    *(uint8_t*)0x7fff001fefea = t1073;
    *(uint8_t*)0x7fff001fefe9 = t1074;
    *(uint64_t*)0x7fff001fefe8 = v13239;

    // 0x1400ccf0d: push r13
    *(uint8_t*)0x7fff001fefe7 = t1075;
    *(uint8_t*)0x7fff001fefe6 = t1076;
    *(uint8_t*)0x7fff001fefe5 = t1077;
    *(uint8_t*)0x7fff001fefe4 = t1078;
    *(uint8_t*)0x7fff001fefe3 = t1079;
    *(uint8_t*)0x7fff001fefe2 = t1080;
    *(uint8_t*)0x7fff001fefe1 = t1081;
    *(uint64_t*)0x7fff001fefe0 = v13261;

    // 0x1400ccf0f: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v13237;

    // 0x1400ccf11: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1082;
    *(uint8_t*)0x7fff001fefd6 = t1083;
    *(uint8_t*)0x7fff001fefd5 = t1084;
    *(uint8_t*)0x7fff001fefd4 = t1085;
    *(uint8_t*)0x7fff001fefd3 = t1086;
    *(uint8_t*)0x7fff001fefd2 = t1087;
    *(uint8_t*)0x7fff001fefd1 = t1088;
    *(uint64_t*)0x7fff001fefd0 = v13247;

    // 0x1400ccf12: push rdi
    *(uint8_t*)0x7fff001fefcf = t1089;
    *(uint8_t*)0x7fff001fefce = t1090;
    *(uint8_t*)0x7fff001fefcd = t1091;
    *(uint8_t*)0x7fff001fefcc = t1092;
    *(uint8_t*)0x7fff001fefcb = t1093;
    *(uint8_t*)0x7fff001fefca = t1094;
    *(uint8_t*)0x7fff001fefc9 = t1095;
    *(uint64_t*)0x7fff001fefc8 = v13279;

    // 0x1400ccf13: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1096;
    *(uint8_t*)0x7fff001fefc6 = t1097;
    *(uint8_t*)0x7fff001fefc5 = t1098;
    *(uint8_t*)0x7fff001fefc4 = t1099;
    *(uint8_t*)0x7fff001fefc3 = t1100;
    *(uint8_t*)0x7fff001fefc2 = t1101;
    *(uint8_t*)0x7fff001fefc1 = t1102;
    *(uint64_t*)0x7fff001fefc0 = v13269;

    // 0x1400ccf14: push rbx
    *(uint8_t*)0x7fff001fefbf = t1103;
    *(uint8_t*)0x7fff001fefbe = t1104;
    *(uint8_t*)0x7fff001fefbd = t1105;
    *(uint8_t*)0x7fff001fefbc = t1106;
    *(uint8_t*)0x7fff001fefbb = t1107;
    *(uint8_t*)0x7fff001fefba = t1108;
    *(uint8_t*)0x7fff001fefb9 = t1109;
    *(uint64_t*)0x7fff001fefb8 = v13277;

    // 0x1400ccf41: test rsi, rsi
    *(bytes<0>*)<sym> = v13411;

    // 0x1400ccf47: test r8, r8
    *(bytes<0>*)<sym> = v13233;

    // 0x1400ccf9e: cmp rbx, rbp
    *(bytes<0>*)<sym> = t1110;

    // 0x1400ccfa1: mov qword ptr [rsp + 0x20], rdx
    *(uint8_t*)0x7fff001fefb7 = t1111;
    *(uint8_t*)0x7fff001fefb6 = t1112;
    *(uint8_t*)0x7fff001fefb5 = t1113;
    *(uint8_t*)0x7fff001fefb4 = t1114;
    *(uint8_t*)0x7fff001fefb3 = t1115;
    *(uint8_t*)0x7fff001fefb2 = t1116;
    *(uint8_t*)0x7fff001fefb1 = t1117;
    *(uint64_t*)0x7fff001fefb0 = v13283;

    // 0x1400ccfea: cmp rsi, r15
    *(bytes<0>*)<sym> = t1118;

    // 0x1400cd02e: call rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0xc;
    *(uint8_t*)0x7fff001fef89 = 0xd0;
    *(uint64_t*)0x7fff001fef88 = 0x1400cd030;

    // 0xa73e7755008c2375: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1119;
    *(uint8_t*)0xa73e7755008c2375 = t1119;

    // 0xa73e7755008c2377: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1120;
    *(uint8_t*)0xa73e7755008c2375 = t1120;

    // 0xa73e7755008c2379: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1121;
    *(uint8_t*)0xa73e7755008c2375 = t1121;

    // 0xa73e7755008c237b: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1122;
    *(uint8_t*)0xa73e7755008c2375 = t1122;

    // 0xa73e7755008c237d: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1123;
    *(uint8_t*)0xa73e7755008c2375 = t1123;

    // 0xa73e7755008c237f: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1124;
    *(uint8_t*)0xa73e7755008c2375 = t1124;

    // 0xa73e7755008c2381: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1125;
    *(uint8_t*)0xa73e7755008c2375 = t1125;

    // 0xa73e7755008c2383: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1126;
    *(uint8_t*)0xa73e7755008c2375 = t1126;

    // 0xa73e7755008c2385: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1127;
    *(uint8_t*)0xa73e7755008c2375 = t1127;

    // 0xa73e7755008c2387: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1128;
    *(uint8_t*)0xa73e7755008c2375 = t1128;

    // 0xa73e7755008c2389: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1129;
    *(uint8_t*)0xa73e7755008c2375 = t1129;

    // 0xa73e7755008c238b: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1130;
    *(uint8_t*)0xa73e7755008c2375 = t1130;

    // 0xa73e7755008c238d: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1131;
    *(uint8_t*)0xa73e7755008c2375 = t1131;

    // 0xa73e7755008c238f: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1132;
    *(uint8_t*)0xa73e7755008c2375 = t1132;

    // 0xa73e7755008c2391: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1133;
    *(uint8_t*)0xa73e7755008c2375 = t1133;

    // 0xa73e7755008c2393: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1134;
    *(uint8_t*)0xa73e7755008c2375 = t1134;

    // 0xa73e7755008c2395: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1135;
    *(uint8_t*)0xa73e7755008c2375 = t1135;

    // 0xa73e7755008c2397: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1136;
    *(uint8_t*)0xa73e7755008c2375 = t1136;

    // 0xa73e7755008c2399: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1137;
    *(uint8_t*)0xa73e7755008c2375 = t1137;

    // 0xa73e7755008c239b: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1138;
    *(uint8_t*)0xa73e7755008c2375 = t1138;

    // 0xa73e7755008c239d: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1139;
    *(uint8_t*)0xa73e7755008c2375 = t1139;

    // 0xa73e7755008c239f: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1140;
    *(uint8_t*)0xa73e7755008c2375 = t1140;

    // 0xa73e7755008c23a1: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1141;
    *(uint8_t*)0xa73e7755008c2375 = t1141;

    // 0xa73e7755008c23a3: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1142;
    *(uint8_t*)0xa73e7755008c2375 = t1142;

    // 0xa73e7755008c23a5: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1143;
    *(uint8_t*)0xa73e7755008c2375 = t1143;

    // 0xa73e7755008c23a7: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1144;
    *(uint8_t*)0xa73e7755008c2375 = t1144;

    // 0xa73e7755008c23a9: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1145;
    *(uint8_t*)0xa73e7755008c2375 = t1145;

    // 0xa73e7755008c23ab: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1146;
    *(uint8_t*)0xa73e7755008c2375 = t1146;

    // 0xa73e7755008c23ad: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1147;
    *(uint8_t*)0xa73e7755008c2375 = t1147;

    // 0xa73e7755008c23af: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1148;
    *(uint8_t*)0xa73e7755008c2375 = t1148;

    // 0xa73e7755008c23b1: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1149;
    *(uint8_t*)0xa73e7755008c2375 = t1149;

    // 0xa73e7755008c23b3: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1150;
    *(uint8_t*)0xa73e7755008c2375 = t1150;

    // 0xa73e7755008c23b5: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1151;
    *(uint8_t*)0xa73e7755008c2375 = t1151;

    // 0xa73e7755008c23b7: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1152;
    *(uint8_t*)0xa73e7755008c2375 = t1152;

    // 0xa73e7755008c23b9: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1153;
    *(uint8_t*)0xa73e7755008c2375 = t1153;

    // 0xa73e7755008c23bb: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1154;
    *(uint8_t*)0xa73e7755008c2375 = t1154;

    // 0xa73e7755008c23bd: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1155;
    *(uint8_t*)0xa73e7755008c2375 = t1155;

    // 0xa73e7755008c23bf: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1156;
    *(uint8_t*)0xa73e7755008c2375 = t1156;

    // 0xa73e7755008c23c1: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1157;
    *(uint8_t*)0xa73e7755008c2375 = t1157;

    // 0xa73e7755008c23c3: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1158;
    *(uint8_t*)0xa73e7755008c2375 = t1158;

    // 0xa73e7755008c23c5: add byte ptr [rax], al
    *(uint8_t*)0xa73e7755008c2375 = t1159;
    *(uint8_t*)0xa73e7755008c2375 = t1159;
```
