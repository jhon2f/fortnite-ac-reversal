# Devirtualized pseudocode — chain driver_1404279a4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404279a4` |
| seed | `0xf4ae11ef636cbb9c` |
| insns_emulated | `4000` |
| expected_insns | `1316` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25402` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2027 |
| raw mem_writes | 5316 |
| stmts after lifting | 3855 |
| constant-only writes before fold | 1747 |
| constant-only writes after fold  | 1747 |
| byte-stores coalesced | 174 |
| stmts killed by DCE | 1261 |
| CSE duplicate RHS avoided | 99 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.40 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25404
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2997)
    t2 = (v4408 + v3037)
    t3 = (v4424 + v3663)
    t4 = zext<?>(v4590)
    t5 = zext<?>(v4599)
    t6 = zext<?>(v4607)
    t7 = concat(0x0, (((~(v4624) & ~(v4628)) == 1) ? 0x1 : 0x0))
    t8 = zext<?>(v4632)
    t9 = (v4641 << 0x17)
   t10 = (v4600 | v4651)
   t11 = zext<?>(v4665)
   t12 = concat(0x0, (((~(v4682) & ~(v4686)) == 1) ? 0x1 : 0x0))
   t13 = concat(0x0, ((v4702 == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v4706)
   t15 = zext<?>(v4714)
   t16 = (v4722 << 0x2e)
   t17 = (v4658 & v4737)
   t18 = (v4739 | v4730)
   t19 = (v4755 - v4746)
   t20 = (v4746 - v4460)
   t21 = (v4773 + v4765)
   t22 = concat(v4439, v4440, v4441, v4442, v4790, v4791, v4792, v4793)
   t23 = (v5565 & v5561)
   t24 = (v5574 >> 0x1b)
   t25 = (v5576 & v5561)
   t26 = (v5583 * 0x3a8b54f)
   t27 = (v5609 << 0x1b)
   t28 = (v5567 * 0x3a8b54f)
   t29 = (v5611 + v5618)
   t30 = (v5567 * 0x4177712)
   t31 = (v5634 << 0x1b)
   t32 = (v5636 + v5622)
   t33 = (v5622 & v5651)
   t34 = (v5651 & v5643)
   t35 = zext<?>(v5667)
   t36 = zext<?>(v5672)
   t37 = zext<?>(v5680)
   t38 = zext<?>(v5689)
   t39 = (v5697 >> 0x17)
   t40 = zext<?>(v5706)
   t41 = zext<?>(v5709)
   t42 = zext<?>(v5725)
   t43 = zext<?>(v5734)
   t44 = (v5726 << 0x17)
   t45 = (v5690 | v5742)
   t46 = zext<?>(v5756)
   t47 = zext<?>(v5772)
   t48 = zext<?>(v5777)
   t49 = (v5605 >> 0x1b)
   t50 = zext<?>(v5793)
   t51 = (v5630 >> 0x1b)
   t52 = (v5563 >> 0x36)
   t53 = zext<?>(v5816)
   t54 = zext<?>(v5821)
   t55 = zext<?>(v5830)
   t56 = (v5839 >> 0x2e)
   t57 = concat(0x0, (((~(v5857) & ~(v5861)) == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v5873)
   t59 = zext<?>(v5882)
   t60 = zext<?>(v5890)
   t61 = zext<?>(v5906)
   t62 = (v5749 & v5915)
   t63 = (v5907 << 0x2e)
   t64 = (v5917 | v5924)
   t65 = (v5953 ^ v5949)
   t66 = (v5955 * v5949)
   t67 = (v5966 >> 0x3c)
   t68 = (v5975 >> 0x20)
   t69 = (v5977 >> (zext<64>(extract<7:0>(v5968)) & 0x3f))
   t70 = (v5993 ^ v5991)
   t71 = (v5997 * v5991)
   t72 = (v6008 >> 0x3c)
   t73 = (v6017 >> 0x20)
   t74 = (v6019 >> (zext<64>(extract<7:0>(v6010)) & 0x3f))
   t75 = (v5984 ^ v5962)
   t76 = (v6033 * v5949)
   t77 = (v6026 ^ v6004)
   t78 = (v6044 * v5991)
   t79 = (v6040 ^ v6051)
   t80 = (v6062 + v6055)
   t81 = (v6074 ^ v6072)
   t82 = (v6076 * v6072)
   t83 = (v6087 >> 0x3c)
   t84 = (v6096 >> 0x20)
   t85 = (v6098 >> (zext<64>(extract<7:0>(v6089)) & 0x3f))
   t86 = (v6105 ^ v6083)
   t87 = (v6112 * v6072)
   t88 = (v6119 ^ v6051)
   t89 = (v6130 ^ v6123)
   t90 = (v6141 ^ v6139)
   t91 = (v6143 * v6139)
   t92 = (v6154 >> 0x3c)
   t93 = (v6163 >> 0x20)
   t94 = (v6165 >> (zext<64>(extract<7:0>(v6156)) & 0x3f))
   t95 = (v6172 ^ v6150)
   t96 = (v6179 * v6139)
   t97 = (v6186 ^ v6051)
   t98 = (v6197 ^ v6190)
   t99 = (v6199 | v6132)
  t100 = concat(0x0, ((v6218 == 1) ? 0x1 : 0x0))
  t101 = (v6224 ^ v6222)
  t102 = (v6226 * v6222)
  t103 = (v6237 >> 0x3c)
  t104 = (v6246 >> 0x20)
  t105 = (v6248 >> (zext<64>(extract<7:0>(v6239)) & 0x3f))
  t106 = (v6255 ^ v6233)
  t107 = (v6262 * v6222)
  t108 = (v6269 ^ v6051)
  t109 = concat(0x0, ((v6288 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v6298)
  t111 = (v6064 * v6306)
  t112 = (v6688 - v6504)
  t113 = (v6698 + v6690)
  t114 = (v6789 - v6752)
  t115 = (v6841 + v6791)
  t116 = (v6910 - v6908)
  t117 = (v6869 - v6752)
  t118 = (v6943 - v6920)
  t119 = (v6999 + v6951)
  t120 = (v7368 - v6752)
  t121 = (v7383 - v7391)
  t122 = (v7393 - v7091)
  t123 = (v7409 + v7401)
  t124 = (v6908 + v2792)
  t125 = (v7419 + v7391)
  t126 = (v7427 + v7091)
  t127 = (v7443 + v7435)
  t128 = (v7758 - v7762)
  t129 = -(v7762)
  t130 = (v7762 + v7802)
  t131 = -(v7802)
  t132 = (v7835 + v7819)
  t133 = (v7904 - v7906)
  t134 = (v7916 + v7906)
  t135 = (v7941 - v7939)
  t136 = (v7959 - v7939)
  t137 = (v7982 + v7974)
  t138 = (v8000 + v8008)
  t139 = (v7992 - v8008)
  t140 = (v8028 + v8012)
  t141 = (v8066 * v8068)
  t142 = (v8080 * v8068)
  t143 = (v8093 * v8091)
  t144 = (v8095 + v8070)
  t145 = (v8087 * v8064)
  t146 = (v8117 * v8068)
  t147 = (v8113 + v8119)
  t148 = (v8131 + v8123)
  t149 = (v8068 * v8091)
  t150 = (v8133 + v8107)
  t151 = (v8141 + v8107)
  t152 = (v8192 + v8167)
  t153 = (v8215 - v8217)
  t154 = (v8245 + v8217)
  t155 = (v8288 * v8280)
  t156 = (v8296 - v8290)
  t157 = (v8308 + v8300)
  t158 = (v8358 - v8290)
  t159 = (v8414 + v8430)
  t160 = (v8280 - v8290)
  t161 = (v8290 + v8350)
  t162 = (v8502 + v8494)
  t163 = (v8504 + v8474)
  t164 = (v8541 * v8543)
  t165 = (v8551 * v8545)
  t166 = (v8553 + v8537)
  t167 = (v8545 * v8533)
  t168 = (v8571 + v8565)
  t169 = (v8579 + v8565)
  t170 = (v8625 + v8607)
  t171 = (v8648 - v8650)
  t172 = (v8660 + v8650)
  t173 = (v8272 - v3063)
  t174 = (v8702 + v8689)
  t175 = (v8718 + v8710)
  t176 = (v8730 * v8732)
  t177 = (v8720 * v8543)
  t178 = (v8742 * v8543)
  t179 = (v8748 * v8543)
  t180 = (v8543 * v8732)
  t181 = (v8760 * v8754)
  t182 = (v8762 + v8734)
  t183 = (v8754 * v8728)
  t184 = (v8778 * v8732)
  t185 = (v8732 * v8758)
  t186 = (v8784 + v3037)
  t187 = (v8780 + v8774)
  t188 = (v8788 + v8774)
  t189 = (v8834 + v8818)
  t190 = (v8857 * v8859)
  t191 = (v8859 - v8865)
  t192 = (v8861 - v8865)
  t193 = (v8865 + v8888)
  t194 = (v8892 - v8888)
  t195 = (v8867 - v8888)
  t196 = (v8900 + v8926)
  t197 = (v8916 - v8926)
  t198 = (v8698 - v8969)
  t199 = (v8971 - v8738)
  t200 = (v8987 + v8979)
  t201 = (v8969 + v9003)
  t202 = -(v9003)
  t203 = (v9027 + v9011)
  t204 = (v9088 + v8750)
  t205 = (v9116 + v9108)
  t206 = (v9156 & 0xffffffffffffff00)
  t207 = (v9158 - v9130)
  t208 = (v9165 + v9190)
  t209 = (v9148 + v9208)
  t210 = -(v9208)
  t211 = (v9228 + v9212)
  t212 = (v9330 + v9338)
  t213 = (v9330 - v9342)
  t214 = (v9354 + v9346)
  t215 = (v9346 - v9364)
  t216 = (v9368 + v9338)
  t217 = (v8744 + v2984)
  t218 = (v9404 + v9342)
  t219 = (v9412 + v9364)
  t220 = (v9436 + v9428)
  t221 = (v9438 + v7512)
  t222 = (v9821 - v9546)
  t223 = (v9823 + v9814)
  t224 = (v9831 - v9602)
  t225 = (v9855 + v9847)
  t226 = (v10064 - v9704)
  t227 = (v10080 + v10072)
  t228 = (v10017 + v9704)
  t229 = (v10248 ^ v10246)
  t230 = (v10250 * v10246)
  t231 = (v10261 >> 0x3c)
  t232 = (v10270 >> 0x20)
  t233 = (v10272 >> (zext<64>(extract<7:0>(v10263)) & 0x3f))
  t234 = (v10279 ^ v10257)
  t235 = (v10295 ^ v10293)
  t236 = (v10297 * v10293)
  t237 = (v10308 >> 0x3c)
  t238 = (v10317 >> 0x20)
  t239 = (v10319 >> (zext<64>(extract<7:0>(v10310)) & 0x3f))
  t240 = (v10286 * v10246)
  t241 = (v10326 ^ v10304)
  t242 = (v10337 * v10293)
  t243 = (v10333 ^ v10344)
  t244 = (v10357 ^ v10355)
  t245 = (v10359 * v10355)
  t246 = (v10370 >> 0x3c)
  t247 = (v10379 >> 0x20)
  t248 = (v10381 >> (zext<64>(extract<7:0>(v10372)) & 0x3f))
  t249 = (v10395 + v10348)
  t250 = (v10388 ^ v10366)
  t251 = (v10405 * v10355)
  t252 = (v10412 ^ v10344)
  t253 = (v10423 ^ v10416)
  t254 = (v10434 ^ v10432)
  t255 = (v10436 * v10432)
  t256 = (v10447 >> 0x3c)
  t257 = (v10456 >> 0x20)
  t258 = (v10458 >> (zext<64>(extract<7:0>(v10449)) & 0x3f))
  t259 = (v10465 ^ v10443)
  t260 = (v10472 * v10432)
  t261 = (v10479 ^ v10344)
  t262 = (v10490 ^ v10483)
  t263 = (v10492 | v10425)
  t264 = concat(0x0, ((v10511 == 1) ? 0x1 : 0x0))
  t265 = (v10517 ^ v10515)
  t266 = (v10519 * v10515)
  t267 = (v10530 >> 0x3c)
  t268 = (v10539 >> 0x20)
  t269 = (v10541 >> (zext<64>(extract<7:0>(v10532)) & 0x3f))
  t270 = (v10548 ^ v10526)
  t271 = (v10555 * v10515)
  t272 = (v10562 ^ v10344)
  t273 = concat(0x0, ((v10581 == 1) ? 0x1 : 0x0))
  t274 = zext<?>(v10587)
  t275 = (v10610 ^ v10606)
  t276 = (v10612 * v10606)
  t277 = (v10623 >> 0x3c)
  t278 = (v10632 >> 0x20)
  t279 = (v10634 >> (zext<64>(extract<7:0>(v10625)) & 0x3f))
  t280 = (v10641 ^ v10619)
  t281 = (v10657 ^ v10655)
  t282 = (v10659 * v10655)
  t283 = (v10670 >> 0x3c)
  t284 = (v10679 >> 0x20)
  t285 = (v10681 >> (zext<64>(extract<7:0>(v10672)) & 0x3f))
  t286 = (v10648 * v10606)
  t287 = (v10688 ^ v10666)
  t288 = (v10699 * v10655)
  t289 = (v10706 ^ v10695)
  t290 = (v10719 ^ v10717)
  t291 = (v10723 * v10717)
  t292 = (v10734 >> 0x3c)
  t293 = (v10743 >> 0x20)
  t294 = (v10745 >> (zext<64>(extract<7:0>(v10736)) & 0x3f))
  t295 = (v10759 ^ v10710)
  t296 = (v10752 ^ v10730)
  t297 = (v10781 * v10717)
  t298 = (v10788 ^ v10695)
  t299 = (v10799 ^ v10792)
  t300 = (v10397 * v10588)
  t301 = (v10854 - v10819)
  t302 = (v10868 | v10801)
  t303 = concat(extract<63:8>(v10608), ((v10875 == 1) ? 0x1 : 0x0))
  t304 = (v10881 ^ v10879)
  t305 = (v10883 * v10879)
  t306 = (v10894 >> 0x3c)
  t307 = (v10903 >> 0x20)
  t308 = (v10905 >> (zext<64>(extract<7:0>(v10896)) & 0x3f))
  t309 = (v10912 ^ v10890)
  t310 = (v10919 * v10879)
  t311 = (v10926 ^ v10695)
  t312 = (v10944 ^ v10937)
  t313 = concat(0x0, ((v10958 == 1) ? 0x1 : 0x0))
  t314 = (v10977 ^ v10975)
  t315 = (v10979 * v10975)
  t316 = (v10990 >> 0x3c)
  t317 = (v10999 >> 0x20)
  t318 = (v11001 >> (zext<64>(extract<7:0>(v10992)) & 0x3f))
  t319 = (v11008 ^ v10986)
  t320 = (v11035 * v10975)
  t321 = (v11042 ^ v10695)
  t322 = (v11072 - v11064)
  t323 = (v11082 + v11074)
  t324 = (v11108 ^ v11104)
  t325 = (v11110 * v11104)
  t326 = (v11121 >> 0x3c)
  t327 = (v11130 >> 0x20)
  t328 = (v11132 >> (zext<64>(extract<7:0>(v11123)) & 0x3f))
  t329 = (v11146 ^ v11150)
  t330 = (v11152 * v11150)
  t331 = (v11163 >> 0x3c)
  t332 = (v11172 >> 0x20)
  t333 = (v11174 >> (zext<64>(extract<7:0>(v11165)) & 0x3f))
  t334 = (v11139 ^ v11117)
  t335 = (v11188 * v11104)
  t336 = (v11181 ^ v11159)
  t337 = (v11199 * v11150)
  t338 = (v11195 ^ v11206)
  t339 = (v11217 ^ v11210)
  t340 = (v11226 ^ v11228)
  t341 = (v11230 * v11228)
  t342 = (v11241 >> 0x3c)
  t343 = (v11250 >> 0x20)
  t344 = (v11252 >> (zext<64>(extract<7:0>(v11243)) & 0x3f))
  t345 = (v11259 ^ v11237)
  t346 = (v11266 * v11228)
  t347 = (v11273 ^ v11206)
  t348 = (v11284 ^ v11277)
  t349 = (v11304 - v11096)
  t350 = (v11286 | v11219)
  t351 = concat(extract<63:8>(v11219), ((v11336 == 1) ? 0x1 : 0x0))
  t352 = (v11340 ^ v11344)
  t353 = (v11346 * v11344)
  t354 = (v11357 >> 0x3c)
  t355 = (v11366 >> 0x20)
  t356 = (v11368 >> (zext<64>(extract<7:0>(v11359)) & 0x3f))
  t357 = concat(extract<63:8>(v11219), 0x0)
  t358 = (v11375 ^ v11353)
  t359 = (v11389 * v11344)
  t360 = (v11396 ^ v11206)
  t361 = concat(0x0, ((v11422 == 1) ? 0x1 : 0x0))
  t362 = (v11428 ^ v11430)
  t363 = (v11432 * v11430)
  t364 = (v11443 >> 0x3c)
  t365 = (v11452 >> 0x20)
  t366 = (v11454 >> (zext<64>(extract<7:0>(v11445)) & 0x3f))
  t367 = (v11461 ^ v11439)
  t368 = (v11490 * v11430)
  t369 = (v11497 ^ v11206)
  t370 = (v11519 - v11096)
  t371 = (v11539 ^ v11537)
  t372 = (v11541 * v11537)
  t373 = (v11552 >> 0x3c)
  t374 = (v11561 >> 0x20)
  t375 = (v11563 >> (zext<64>(extract<7:0>(v11554)) & 0x3f))
  t376 = (v11577 + v11529)
  t377 = (v11570 ^ v11548)
  t378 = (v11587 * v11537)
  t379 = (v11600 ^ v11598)
  t380 = (v11602 * v11598)
  t381 = (v11613 >> 0x3c)
  t382 = (v11622 >> 0x20)
  t383 = (v11624 >> (zext<64>(extract<7:0>(v11615)) & 0x3f))
  t384 = (v11631 ^ v11609)
  t385 = (v11638 * v11598)
  t386 = (v11645 ^ v11594)
  t387 = (v11658 ^ v11656)
  t388 = (v11660 * v11656)
  t389 = (v11671 >> 0x3c)
  t390 = (v11680 >> 0x20)
  t391 = (v11682 >> (zext<64>(extract<7:0>(v11673)) & 0x3f))
  t392 = (v11696 ^ v11649)
  t393 = (v11689 ^ v11667)
  t394 = (v11705 * v11656)
  t395 = (v11712 ^ v11594)
  t396 = (v11723 ^ v11716)
  t397 = (v11725 | v11698)
  t398 = (v11741 ^ v11739)
  t399 = (v11743 * v11739)
  t400 = (v11754 >> 0x3c)
  t401 = (v11763 >> 0x20)
  t402 = (v11765 >> (zext<64>(extract<7:0>(v11756)) & 0x3f))
  t403 = (v11772 ^ v11750)
  t404 = (v11779 * v11739)
  t405 = (v11786 ^ v11594)
  t406 = (v11797 ^ v11790)
  t407 = (v11833 - v11825)
  t408 = (v11799 | v11732)
  t409 = concat(0x0, ((v11872 == 1) ? 0x1 : 0x0))
  t410 = (v11880 ^ v11878)
  t411 = (v11882 * v11878)
  t412 = (v11893 >> 0x3c)
  t413 = (v11902 >> 0x20)
  t414 = (v11904 >> (zext<64>(extract<7:0>(v11895)) & 0x3f))
  t415 = (v11911 ^ v11889)
  t416 = (v11936 * v11878)
  t417 = (v11943 ^ v11594)
  t418 = (v11947 - v11096)
  t419 = (v11997 + v11989)
  t420 = (v11825 + v9489)
  t421 = (v12023 + v12015)
  t422 = (v12056 & v9702)
  t423 = (v12058 + v12058)
  t424 = (v12073 + v9702)
  t425 = (v12075 - v12065)
  t426 = (v12129 * v12131)
  t427 = (v12173 & v12171)
  t428 = (v12083 & v12171)
  t429 = (v12189 >> 0x26)
  t430 = (v12198 >> 0x25)
  t431 = zext<?>(v12207)
  t432 = zext<?>(v12223)
  t433 = (v12085 & v12171)
  t434 = zext<?>(v12247)
  t435 = zext<?>(v12256)
  t436 = (v12257 << 0x26)
  t437 = (v12265 | v12232)
  t438 = (v12279 - v12137)
  t439 = (v12293 - v12137)
  t440 = (v12121 - v12319)
  t441 = (v12454 - v12456)
  t442 = (v12458 * v12447)
  t443 = (v12466 + v12456)
  t444 = (v12489 | v10801)
  t445 = (v9702 - v12272)
  t446 = (v12491 | v10761)
  t447 = concat(extract<63:8>(v12519), ((v12524 == 0) ? 0x1 : 0x0))
  t448 = concat(extract<63:8>(v12519), (((v12524 == 0) ? 0x1 : 0x0) | 0x1))
  t449 = concat(extract<63:8>(v12519), ((((v12524 == 0) ? 0x1 : 0x0) | 0x1) & 0xb))
  t450 = zext<?>(v12543)
  t451 = (v12502 * v12553)
  t452 = (v12560 + v12272)
  t453 = zext<?>(v12589)
  t454 = zext<?>(v12597)
  t455 = zext<?>(v12612)
  t456 = zext<?>(v12615)
  t457 = zext<?>(v12623)
  t458 = (v12638 >> 0x18)
  t459 = zext<?>(v12647)
  t460 = zext<?>(v12650)
  t461 = zext<?>(v12667)
  t462 = zext<?>(v12670)
  t463 = concat(0x0, (((~(v12704) & ~(v12708)) == 1) ? 0x1 : 0x0))
  t464 = zext<?>(v12722)
  t465 = zext<?>(v12738)
  t466 = zext<?>(v12747)
  t467 = (v12739 << 0x18)
  t468 = (v12587 >> 0x30)
  t469 = zext<?>(v12785)
  t470 = concat(0x0, (((~(v12857) & ~(v12861)) == 1) ? 0x1 : 0x0))
  t471 = zext<?>(v12919)
  t472 = zext<?>(v12928)
  t473 = concat(0x0, ((v12949 == 1) ? 0x1 : 0x0))
  t474 = zext<?>(v12953)
  t475 = zext<?>(v12961)
  t476 = zext<?>(v12969)
  t477 = zext<?>(v12978)
  t478 = zext<?>(v12995)
  t479 = (v13004 & v12762)
  t480 = (v12996 << 0x30)
  t481 = (v13006 | v13013)
  t482 = (v13027 - v13020)
  t483 = (v13029 * v12447)
  t484 = (v13037 + v13020)
  t485 = (v13071 - v13062)
  t486 = (v13081 + v13073)
  t487 = (v13083 * v12553)
  t488 = (v13097 + v13091)
  t489 = (v13128 * v13130)
  t490 = (v13148 * v13150)
  t491 = (v13158 - v13152)
  t492 = zext<?>(v13200)
  t493 = (v13203 * v13130)
  t494 = (v13201 + v13205)
  t495 = (v13221 * v13184)
  t496 = (v13308 - v13292)
  t497 = -(v13292)
  t498 = (v13373 - v13371)
  t499 = (v13383 + v13375)
  t500 = (v13407 - v13399)
  t501 = (v13423 - v13399)
  t502 = (v13443 + v13441)
  t503 = (v13399 + v9489)
  t504 = (v13469 + v13461)
  t505 = (v13504 * v13150)
  t506 = (v13510 * v13150)
  t507 = (v13516 + v13512)
  t508 = (v13538 + v13530)
  t509 = (v13560 + v13552)
  t510 = (v13582 + v13574)
  t511 = (v13604 + v13596)
  t512 = (v13626 + v13618)
  t513 = (v13506 + v9546)
  t514 = (v13696 + v13688)
  t515 = (v13698 + v12037)
  t516 = (v13880 * v13878)
  t517 = (v13886 >> 0x20)
  t518 = (v13895 >> 0x3c)
  t519 = (v13888 >> (zext<64>(extract<7:0>(v13897)) & 0x3f))
  t520 = (v13904 ^ v13882)
  t521 = (v13913 * v13878)
  t522 = (v13920 ^ v13874)
  t523 = (v13876 << 0x30)
  t524 = (v13931 | v13770)
  t525 = (v13945 * v13924)
  t526 = -(v13947)
  t527 = (v13963 * v13924)
  t528 = (v13969 ^ v13874)
  t529 = (v13971 ^ v13965)
  t530 = (v13985 * v13924)
  t531 = (v13991 - v13987)
  t532 = extract<63:56>(v2048)
  t533 = extract<55:48>(v2048)
  t534 = extract<47:40>(v2048)
  t535 = extract<39:32>(v2048)
  t536 = extract<31:24>(v2048)
  t537 = extract<23:16>(v2048)
  t538 = extract<15:8>(v2048)
  t539 = extract<63:56>(v2050)
  t540 = extract<55:48>(v2050)
  t541 = extract<47:40>(v2050)
  t542 = extract<39:32>(v2050)
  t543 = extract<31:24>(v2050)
  t544 = extract<23:16>(v2050)
  t545 = extract<15:8>(v2050)
  t546 = extract<63:56>(v2054)
  t547 = extract<55:48>(v2054)
  t548 = extract<47:40>(v2054)
  t549 = extract<39:32>(v2054)
  t550 = extract<31:24>(v2054)
  t551 = extract<23:16>(v2054)
  t552 = extract<15:8>(v2054)
  t553 = extract<63:56>(v2058)
  t554 = extract<55:48>(v2058)
  t555 = extract<47:40>(v2058)
  t556 = extract<39:32>(v2058)
  t557 = extract<31:24>(v2058)
  t558 = extract<23:16>(v2058)
  t559 = extract<15:8>(v2058)
  t560 = extract<63:56>(v2056)
  t561 = extract<55:48>(v2056)
  t562 = extract<47:40>(v2056)
  t563 = extract<39:32>(v2056)
  t564 = extract<31:24>(v2056)
  t565 = extract<23:16>(v2056)
  t566 = extract<15:8>(v2056)
  t567 = extract<63:56>(v2051)
  t568 = extract<55:48>(v2051)
  t569 = extract<47:40>(v2051)
  t570 = extract<39:32>(v2051)
  t571 = extract<31:24>(v2051)
  t572 = extract<23:16>(v2051)
  t573 = extract<15:8>(v2051)
  t574 = extract<63:56>(v2053)
  t575 = extract<55:48>(v2053)
  t576 = extract<47:40>(v2053)
  t577 = extract<39:32>(v2053)
  t578 = extract<31:24>(v2053)
  t579 = extract<23:16>(v2053)
  t580 = extract<15:8>(v2053)
  t581 = extract<63:56>(v2055)
  t582 = extract<55:48>(v2055)
  t583 = extract<47:40>(v2055)
  t584 = extract<39:32>(v2055)
  t585 = extract<31:24>(v2055)
  t586 = extract<23:16>(v2055)
  t587 = extract<15:8>(v2055)
  t588 = extract<63:56>(v2057)
  t589 = extract<55:48>(v2057)
  t590 = extract<47:40>(v2057)
  t591 = extract<39:32>(v2057)
  t592 = extract<31:24>(v2057)
  t593 = extract<23:16>(v2057)
  t594 = extract<15:8>(v2057)
  t595 = extract<63:56>(v2403)
  t596 = extract<55:48>(v2403)
  t597 = extract<47:40>(v2403)
  t598 = extract<39:32>(v2403)
  t599 = extract<31:24>(v2403)
  t600 = extract<23:16>(v2403)
  t601 = extract<15:8>(v2403)
  t602 = extract<63:56>(v2059)
  t603 = extract<55:48>(v2059)
  t604 = extract<47:40>(v2059)
  t605 = extract<39:32>(v2059)
  t606 = extract<31:24>(v2059)
  t607 = extract<23:16>(v2059)
  t608 = extract<15:8>(v2059)
  t609 = extract<63:56>(v2049)
  t610 = extract<55:48>(v2049)
  t611 = extract<47:40>(v2049)
  t612 = extract<39:32>(v2049)
  t613 = extract<31:24>(v2049)
  t614 = extract<23:16>(v2049)
  t615 = extract<15:8>(v2049)
  t616 = extract<63:56>(v2805)
  t617 = extract<55:48>(v2805)
  t618 = extract<47:40>(v2805)
  t619 = extract<39:32>(v2805)
  t620 = extract<31:24>(v2805)
  t621 = extract<23:16>(v2805)
  t622 = extract<15:8>(v2805)
  t623 = extract<63:56>(v2818)
  t624 = extract<55:48>(v2818)
  t625 = extract<47:40>(v2818)
  t626 = extract<39:32>(v2818)
  t627 = extract<31:24>(v2818)
  t628 = extract<23:16>(v2818)
  t629 = extract<15:8>(v2818)
  t630 = extract<63:56>(v2956)
  t631 = extract<55:48>(v2956)
  t632 = extract<47:40>(v2956)
  t633 = extract<39:32>(v2956)
  t634 = extract<31:24>(v2956)
  t635 = extract<23:16>(v2956)
  t636 = extract<15:8>(v2956)
  t637 = extract<63:56>(v2971)
  t638 = extract<55:48>(v2971)
  t639 = extract<47:40>(v2971)
  t640 = extract<39:32>(v2971)
  t641 = extract<31:24>(v2971)
  t642 = extract<23:16>(v2971)
  t643 = extract<15:8>(v2971)
  t644 = extract<31:0>(v2051)
  t645 = extract<63:56>(v2998)
  t646 = extract<55:48>(v2998)
  t647 = extract<47:40>(v2998)
  t648 = extract<39:32>(v2998)
  t649 = extract<63:56>(v3024)
  t650 = extract<55:48>(v3024)
  t651 = extract<47:40>(v3024)
  t652 = extract<39:32>(v3024)
  t653 = extract<31:24>(v3024)
  t654 = extract<23:16>(v3024)
  t655 = extract<15:8>(v3024)
  t656 = extract<63:56>(v3037)
  t657 = extract<55:48>(v3037)
  t658 = extract<47:40>(v3037)
  t659 = extract<39:32>(v3037)
  t660 = extract<31:24>(v3037)
  t661 = extract<23:16>(v3037)
  t662 = extract<15:8>(v3037)
  t663 = extract<63:56>(v3050)
  t664 = extract<55:48>(v3050)
  t665 = extract<47:40>(v3050)
  t666 = extract<39:32>(v3050)
  t667 = extract<31:24>(v3050)
  t668 = extract<23:16>(v3050)
  t669 = extract<15:8>(v3050)
  t670 = extract<63:56>(v3063)
  t671 = extract<55:48>(v3063)
  t672 = extract<47:40>(v3063)
  t673 = extract<39:32>(v3063)
  t674 = extract<31:24>(v3063)
  t675 = extract<23:16>(v3063)
  t676 = extract<15:8>(v3063)
  t677 = extract<63:56>(v3078)
  t678 = extract<55:48>(v3078)
  t679 = extract<47:40>(v3078)
  t680 = extract<39:32>(v3078)
  t681 = extract<31:24>(v3078)
  t682 = extract<23:16>(v3078)
  t683 = extract<15:8>(v3078)
  t684 = extract<63:56>(v3076)
  t685 = extract<55:48>(v3076)
  t686 = extract<47:40>(v3076)
  t687 = extract<39:32>(v3076)
  t688 = extract<31:24>(v3076)
  t689 = extract<23:16>(v3076)
  t690 = extract<15:8>(v3076)
  t691 = extract<63:56>(v3527)
  t692 = extract<55:48>(v3527)
  t693 = extract<47:40>(v3527)
  t694 = extract<39:32>(v3527)
  t695 = extract<31:24>(v3527)
  t696 = extract<23:16>(v3527)
  t697 = extract<15:8>(v3527)
  t698 = extract<63:56>(v4428)
  t699 = extract<55:48>(v4428)
  t700 = extract<47:40>(v4428)
  t701 = extract<39:32>(v4428)
  t702 = extract<31:24>(v4428)
  t703 = extract<23:16>(v4428)
  t704 = extract<15:8>(v4428)
  t705 = extract<31:0>(v4428)
  t706 = (v4590 & 0x7fffff)
  t707 = (v4590 >> 0x17)
  t708 = -(v4599)
  t709 = (v4607 + extract<31:0>(v4630))
  t710 = (v4632 & 0x7fffff)
  t711 = -(v4665)
  t712 = (extract<31:0>(v4704) & extract<31:0>(v4630))
  t713 = (v4706 | extract<31:0>(v4688))
  t714 = extract<31:24>((extract<31:0>(v4428) | 0x4000000))
  t715 = extract<23:16>((extract<31:0>(v4428) | 0x4000000))
  t716 = extract<15:8>((extract<31:0>(v4428) | 0x4000000))
  t717 = (extract<31:0>(v4428) | 0x4000000)
  t718 = extract<31:0>(v5643)
  t719 = (v5667 & 0x7fffff)
  t720 = (extract<31:0>(v5643) + 0x7b1f91)
  t721 = (v5680 & 0x7fffff)
  t722 = extract<31:0>(v5699)
  t723 = (v5706 & 0x7fffff)
  t724 = (v5689 - v5672)
  t725 = ((extract<31:0>(v5699) + 0x14aada) + zext<?>(v5719))
  t726 = (0x7fffff & v5725)
  t727 = (extract<31:0>(v5583) * 0x4177712)
  t728 = (extract<31:0>(v5563) * 0x7ffff40)
  t729 = (v5772 + v5756)
  t730 = (extract<31:0>(v5786) + v5777)
  t731 = (extract<31:0>(v5809) * 0x3a8b54f)
  t732 = (v5816 + extract<31:0>(v5802))
  t733 = (v5821 + v5793)
  t734 = (v5618 - v5653)
  t735 = (v5660 - v5653)
  t736 = ((extract<31:0>(v5863) + v5830) + zext<?>(v5867))
  t737 = (v5873 << 0x8)
  t738 = (extract<31:0>(v5841) | v5882)
  t739 = (v5734 - v5709)
  t740 = ((v5890 + 0x28c21) + zext<?>(v5900))
  t741 = extract<63:56>(v5931)
  t742 = extract<55:48>(v5931)
  t743 = extract<47:40>(v5931)
  t744 = extract<39:32>(v5931)
  t745 = extract<31:24>(v5931)
  t746 = extract<23:16>(v5931)
  t747 = extract<15:8>(v5931)
  t748 = (v6273 - v6280)
  t749 = (extract<31:0>(v6296) & extract<31:0>(v6220))
  t750 = extract<63:56>(v6299)
  t751 = extract<55:48>(v6299)
  t752 = extract<47:40>(v6299)
  t753 = extract<39:32>(v6299)
  t754 = extract<31:24>(v6298)
  t755 = extract<23:16>(v6298)
  t756 = extract<15:8>(v6298)
  t757 = extract<63:56>(v6920)
  t758 = extract<55:48>(v6920)
  t759 = extract<47:40>(v6920)
  t760 = extract<39:32>(v6920)
  t761 = extract<31:24>(v6920)
  t762 = extract<23:16>(v6920)
  t763 = extract<15:8>(v6920)
  t764 = extract<63:56>(v7251)
  t765 = extract<55:48>(v7251)
  t766 = extract<47:40>(v7251)
  t767 = extract<39:32>(v7251)
  t768 = extract<31:24>(v7251)
  t769 = extract<23:16>(v7251)
  t770 = extract<15:8>(v7251)
  t771 = extract<63:56>(v7512)
  t772 = extract<55:48>(v7512)
  t773 = extract<47:40>(v7512)
  t774 = extract<39:32>(v7512)
  t775 = extract<31:24>(v7512)
  t776 = extract<23:16>(v7512)
  t777 = extract<15:8>(v7512)
  t778 = extract<63:56>(v7520)
  t779 = extract<55:48>(v7520)
  t780 = extract<47:40>(v7520)
  t781 = extract<39:32>(v7520)
  t782 = extract<31:24>(v7520)
  t783 = extract<23:16>(v7520)
  t784 = extract<15:8>(v7520)
  t785 = extract<63:56>(v7841)
  t786 = extract<55:48>(v7841)
  t787 = extract<47:40>(v7841)
  t788 = extract<39:32>(v7841)
  t789 = extract<31:24>(v7841)
  t790 = extract<23:16>(v7841)
  t791 = extract<15:8>(v7841)
  t792 = extract<63:56>(v7920)
  t793 = extract<55:48>(v7920)
  t794 = extract<47:40>(v7920)
  t795 = extract<39:32>(v7920)
  t796 = extract<31:24>(v7920)
  t797 = extract<23:16>(v7920)
  t798 = extract<15:8>(v7920)
  t799 = extract<63:56>(v8045)
  t800 = extract<55:48>(v8045)
  t801 = extract<47:40>(v8045)
  t802 = extract<39:32>(v8045)
  t803 = extract<31:24>(v8045)
  t804 = extract<23:16>(v8045)
  t805 = extract<15:8>(v8045)
  t806 = extract<63:56>(v8196)
  t807 = extract<55:48>(v8196)
  t808 = extract<47:40>(v8196)
  t809 = extract<39:32>(v8196)
  t810 = extract<31:24>(v8196)
  t811 = extract<23:16>(v8196)
  t812 = extract<15:8>(v8196)
  t813 = extract<63:56>(v8249)
  t814 = extract<55:48>(v8249)
  t815 = extract<47:40>(v8249)
  t816 = extract<39:32>(v8249)
  t817 = extract<31:24>(v8249)
  t818 = extract<23:16>(v8249)
  t819 = extract<15:8>(v8249)
  t820 = extract<63:56>(v8512)
  t821 = extract<55:48>(v8512)
  t822 = extract<47:40>(v8512)
  t823 = extract<39:32>(v8512)
  t824 = extract<31:24>(v8512)
  t825 = extract<23:16>(v8512)
  t826 = extract<15:8>(v8512)
  t827 = extract<63:56>(v8629)
  t828 = extract<55:48>(v8629)
  t829 = extract<47:40>(v8629)
  t830 = extract<39:32>(v8629)
  t831 = extract<31:24>(v8629)
  t832 = extract<23:16>(v8629)
  t833 = extract<15:8>(v8629)
  t834 = extract<63:56>(v8666)
  t835 = extract<55:48>(v8666)
  t836 = extract<47:40>(v8666)
  t837 = extract<39:32>(v8666)
  t838 = extract<31:24>(v8666)
  t839 = extract<23:16>(v8666)
  t840 = extract<15:8>(v8666)
  t841 = extract<63:56>(v8838)
  t842 = extract<55:48>(v8838)
  t843 = extract<47:40>(v8838)
  t844 = extract<39:32>(v8838)
  t845 = extract<31:24>(v8838)
  t846 = extract<23:16>(v8838)
  t847 = extract<15:8>(v8838)
  t848 = extract<63:56>(v8950)
  t849 = extract<55:48>(v8950)
  t850 = extract<47:40>(v8950)
  t851 = extract<39:32>(v8950)
  t852 = extract<31:24>(v8950)
  t853 = extract<23:16>(v8950)
  t854 = extract<15:8>(v8950)
  t855 = extract<63:56>(v9031)
  t856 = extract<55:48>(v9031)
  t857 = extract<47:40>(v9031)
  t858 = extract<39:32>(v9031)
  t859 = extract<31:24>(v9031)
  t860 = extract<23:16>(v9031)
  t861 = extract<15:8>(v9031)
  t862 = extract<63:56>(v9232)
  t863 = extract<55:48>(v9232)
  t864 = extract<47:40>(v9232)
  t865 = extract<39:32>(v9232)
  t866 = extract<31:24>(v9232)
  t867 = extract<23:16>(v9232)
  t868 = extract<15:8>(v9232)
  t869 = extract<63:56>(v9462)
  t870 = extract<55:48>(v9462)
  t871 = extract<47:40>(v9462)
  t872 = extract<39:32>(v9462)
  t873 = extract<31:24>(v9462)
  t874 = extract<23:16>(v9462)
  t875 = extract<15:8>(v9462)
  t876 = extract<63:56>(v9489)
  t877 = extract<55:48>(v9489)
  t878 = extract<47:40>(v9489)
  t879 = extract<39:32>(v9489)
  t880 = extract<31:24>(v9489)
  t881 = extract<23:16>(v9489)
  t882 = extract<15:8>(v9489)
  t883 = extract<63:56>(v9650)
  t884 = extract<55:48>(v9650)
  t885 = extract<47:40>(v9650)
  t886 = extract<39:32>(v9650)
  t887 = extract<31:24>(v9650)
  t888 = extract<23:16>(v9650)
  t889 = extract<15:8>(v9650)
  t890 = extract<63:56>(v9676)
  t891 = extract<55:48>(v9676)
  t892 = extract<47:40>(v9676)
  t893 = extract<39:32>(v9676)
  t894 = extract<31:24>(v9676)
  t895 = extract<23:16>(v9676)
  t896 = extract<15:8>(v9676)
  t897 = extract<63:56>(v9689)
  t898 = extract<55:48>(v9689)
  t899 = extract<47:40>(v9689)
  t900 = extract<39:32>(v9689)
  t901 = extract<31:24>(v9689)
  t902 = extract<23:16>(v9689)
  t903 = extract<15:8>(v9689)
  t904 = extract<63:56>(v9706)
  t905 = extract<55:48>(v9706)
  t906 = extract<47:40>(v9706)
  t907 = extract<39:32>(v9706)
  t908 = extract<31:24>(v9706)
  t909 = extract<23:16>(v9706)
  t910 = extract<15:8>(v9706)
  t911 = extract<63:56>(v9719)
  t912 = extract<55:48>(v9719)
  t913 = extract<47:40>(v9719)
  t914 = extract<39:32>(v9719)
  t915 = extract<31:24>(v9719)
  t916 = extract<23:16>(v9719)
  t917 = extract<15:8>(v9719)
  t918 = extract<63:56>(v9732)
  t919 = extract<55:48>(v9732)
  t920 = extract<47:40>(v9732)
  t921 = extract<39:32>(v9732)
  t922 = extract<31:24>(v9732)
  t923 = extract<23:16>(v9732)
  t924 = extract<15:8>(v9732)
  t925 = extract<63:56>(v9745)
  t926 = extract<55:48>(v9745)
  t927 = extract<47:40>(v9745)
  t928 = extract<39:32>(v9745)
  t929 = extract<31:24>(v9745)
  t930 = extract<23:16>(v9745)
  t931 = extract<15:8>(v9745)
  t932 = extract<63:56>(v9758)
  t933 = extract<55:48>(v9758)
  t934 = extract<47:40>(v9758)
  t935 = extract<39:32>(v9758)
  t936 = extract<31:24>(v9758)
  t937 = extract<23:16>(v9758)
  t938 = extract<15:8>(v9758)
  t939 = extract<63:56>(v9771)
  t940 = extract<55:48>(v9771)
  t941 = extract<47:40>(v9771)
  t942 = extract<39:32>(v9771)
  t943 = extract<31:24>(v9771)
  t944 = extract<23:16>(v9771)
  t945 = extract<15:8>(v9771)
  t946 = extract<63:56>(v9784)
  t947 = extract<55:48>(v9784)
  t948 = extract<47:40>(v9784)
  t949 = extract<39:32>(v9784)
  t950 = extract<31:24>(v9784)
  t951 = extract<23:16>(v9784)
  t952 = extract<15:8>(v9784)
  t953 = (v10566 - v10573)
  t954 = (extract<31:0>(v10585) & extract<31:0>(v10513))
  t955 = extract<63:56>(v10588)
  t956 = extract<55:48>(v10588)
  t957 = extract<47:40>(v10588)
  t958 = extract<39:32>(v10588)
  t959 = extract<31:24>(v10587)
  t960 = extract<23:16>(v10587)
  t961 = extract<15:8>(v10587)
  t962 = extract<63:56>(v10761)
  t963 = extract<55:48>(v10761)
  t964 = extract<47:40>(v10761)
  t965 = extract<39:32>(v10761)
  t966 = extract<31:24>(v10761)
  t967 = extract<23:16>(v10761)
  t968 = extract<15:8>(v10761)
  t969 = extract<63:56>(v10801)
  t970 = extract<55:48>(v10801)
  t971 = extract<47:40>(v10801)
  t972 = extract<39:32>(v10801)
  t973 = extract<31:24>(v10801)
  t974 = extract<23:16>(v10801)
  t975 = extract<15:8>(v10801)
  t976 = extract<63:56>(v10953)
  t977 = extract<55:48>(v10953)
  t978 = extract<47:40>(v10953)
  t979 = extract<39:32>(v10953)
  t980 = extract<31:24>(v10953)
  t981 = extract<23:16>(v10953)
  t982 = extract<15:8>(v10953)
  t983 = extract<63:56>(v11046)
  t984 = extract<55:48>(v11046)
  t985 = extract<47:40>(v11046)
  t986 = extract<39:32>(v11046)
  t987 = extract<31:24>(v11046)
  t988 = extract<23:16>(v11046)
  t989 = extract<15:8>(v11046)
  t990 = (v11400 - v11407)
  t991 = extract<63:56>(v11501)
  t992 = extract<55:48>(v11501)
  t993 = extract<47:40>(v11501)
  t994 = extract<39:32>(v11501)
  t995 = extract<31:24>(v11501)
  t996 = extract<23:16>(v11501)
  t997 = extract<15:8>(v11501)
  t998 = extract<63:56>(v11947)
  t999 = extract<55:48>(v11947)
  t1000 = extract<47:40>(v11947)
  t1001 = extract<39:32>(v11947)
  t1002 = extract<31:24>(v11947)
  t1003 = extract<23:16>(v11947)
  t1004 = extract<15:8>(v11947)
  t1005 = extract<63:56>(v12037)
  t1006 = extract<55:48>(v12037)
  t1007 = extract<47:40>(v12037)
  t1008 = extract<39:32>(v12037)
  t1009 = extract<31:24>(v12037)
  t1010 = extract<23:16>(v12037)
  t1011 = extract<15:8>(v12037)
  t1012 = (extract<31:0>(v12200) & 0xf5d8f7)
  t1013 = (v12182 - v12175)
  t1014 = (extract<31:0>(v12191) + zext<?>(v12217))
  t1015 = (v12182 - v12232)
  t1016 = (v12223 - (v12207 + zext<?>(v12241)))
  t1017 = (v12247 + 0x27aec7b)
  t1018 = extract<63:56>(v12421)
  t1019 = extract<55:48>(v12421)
  t1020 = extract<47:40>(v12421)
  t1021 = extract<39:32>(v12421)
  t1022 = extract<31:24>(v12421)
  t1023 = extract<23:16>(v12421)
  t1024 = extract<15:8>(v12421)
  t1025 = extract<63:56>(v12470)
  t1026 = extract<55:48>(v12470)
  t1027 = extract<47:40>(v12470)
  t1028 = extract<39:32>(v12470)
  t1029 = extract<31:24>(v12470)
  t1030 = extract<23:16>(v12470)
  t1031 = extract<15:8>(v12470)
  t1032 = ((((v12524 == 0) ? 0x1 : 0x0) | 0x1) & 0xb)
  t1033 = zext<?>(v12542)
  t1034 = extract<63:56>(v12564)
  t1035 = extract<55:48>(v12564)
  t1036 = extract<47:40>(v12564)
  t1037 = extract<39:32>(v12564)
  t1038 = extract<31:24>(v12564)
  t1039 = extract<23:16>(v12564)
  t1040 = extract<15:8>(v12564)
  t1041 = extract<31:0>(v12587)
  t1042 = (v12612 & 0xffffff)
  t1043 = (v12597 & 0xffffff)
  t1044 = extract<31:0>(v12640)
  t1045 = (v12647 & 0xffffff)
  t1046 = -(v12623)
  t1047 = (v12667 & 0xffffff)
  t1048 = -(extract<31:0>(v12710))
  t1049 = (0xffffff & v12738)
  t1050 = extract<31:0>(v12769)
  t1051 = (v12747 - v12722)
  t1052 = extract<63:56>(v12863)
  t1053 = extract<55:48>(v12863)
  t1054 = extract<47:40>(v12863)
  t1055 = extract<39:32>(v12863)
  t1056 = extract<31:24>(v12863)
  t1057 = extract<23:16>(v12863)
  t1058 = extract<15:8>(v12863)
  t1059 = extract<63:56>(v12878)
  t1060 = extract<55:48>(v12878)
  t1061 = extract<47:40>(v12878)
  t1062 = extract<39:32>(v12878)
  t1063 = extract<31:24>(v12878)
  t1064 = extract<23:16>(v12878)
  t1065 = extract<15:8>(v12878)
  t1066 = extract<63:56>(v12891)
  t1067 = extract<55:48>(v12891)
  t1068 = extract<47:40>(v12891)
  t1069 = extract<39:32>(v12891)
  t1070 = extract<31:24>(v12891)
  t1071 = extract<23:16>(v12891)
  t1072 = extract<15:8>(v12891)
  t1073 = extract<63:56>(v12904)
  t1074 = extract<55:48>(v12904)
  t1075 = extract<47:40>(v12904)
  t1076 = extract<39:32>(v12904)
  t1077 = extract<31:24>(v12904)
  t1078 = extract<23:16>(v12904)
  t1079 = extract<15:8>(v12904)
  t1080 = (v12670 + extract<31:0>(v12710))
  t1081 = -(v12919)
  t1082 = (v12928 & 0xffffff)
  t1083 = (extract<31:0>(v12951) & extract<31:0>(v12710))
  t1084 = (v12953 | extract<31:0>(v12917))
  t1085 = (v12961 + v12785)
  t1086 = (v12978 - v12969)
  t1087 = extract<63:56>(v13041)
  t1088 = extract<55:48>(v13041)
  t1089 = extract<47:40>(v13041)
  t1090 = extract<39:32>(v13041)
  t1091 = extract<31:24>(v13041)
  t1092 = extract<23:16>(v13041)
  t1093 = extract<15:8>(v13041)
  t1094 = extract<63:56>(v13105)
  t1095 = extract<55:48>(v13105)
  t1096 = extract<47:40>(v13105)
  t1097 = extract<39:32>(v13105)
  t1098 = extract<31:24>(v13105)
  t1099 = extract<23:16>(v13105)
  t1100 = extract<15:8>(v13105)
  t1101 = extract<31:0>(v13069)
  t1102 = extract<63:56>(v13271)
  t1103 = extract<55:48>(v13271)
  t1104 = extract<47:40>(v13271)
  t1105 = extract<39:32>(v13271)
  t1106 = extract<31:24>(v13271)
  t1107 = extract<23:16>(v13271)
  t1108 = extract<15:8>(v13271)
  t1109 = extract<63:56>(v13352)
  t1110 = extract<55:48>(v13352)
  t1111 = extract<47:40>(v13352)
  t1112 = extract<39:32>(v13352)
  t1113 = extract<31:24>(v13352)
  t1114 = extract<23:16>(v13352)
  t1115 = extract<15:8>(v13352)
  t1116 = extract<63:56>(v13485)
  t1117 = extract<55:48>(v13485)
  t1118 = extract<47:40>(v13485)
  t1119 = extract<39:32>(v13485)
  t1120 = extract<31:24>(v13485)
  t1121 = extract<23:16>(v13485)
  t1122 = extract<15:8>(v13485)
  t1123 = extract<63:56>(v13752)
  t1124 = extract<55:48>(v13752)
  t1125 = extract<47:40>(v13752)
  t1126 = extract<39:32>(v13752)
  t1127 = extract<31:24>(v13752)
  t1128 = extract<23:16>(v13752)
  t1129 = extract<15:8>(v13752)
  t1130 = extract<63:56>(v13760)
  t1131 = extract<55:48>(v13760)
  t1132 = extract<47:40>(v13760)
  t1133 = extract<39:32>(v13760)
  t1134 = extract<31:24>(v13760)
  t1135 = extract<23:16>(v13760)
  t1136 = extract<15:8>(v13760)
  t1137 = extract<63:56>(v13792)
  t1138 = extract<55:48>(v13792)
  t1139 = extract<47:40>(v13792)
  t1140 = extract<39:32>(v13792)
  t1141 = extract<31:24>(v13792)
  t1142 = extract<23:16>(v13792)
  t1143 = extract<15:8>(v13792)
  t1144 = extract<63:56>(v13790)
  t1145 = extract<55:48>(v13790)
  t1146 = extract<47:40>(v13790)
  t1147 = extract<39:32>(v13790)
  t1148 = extract<31:24>(v13790)
  t1149 = extract<23:16>(v13790)
  t1150 = extract<15:8>(v13790)
  t1151 = extract<7:0>(v13938)
  t1152 = (0x2 * extract<7:0>(v13938))
  t1153 = (0x3 * extract<7:0>(v13938))
  t1154 = (0x4 * extract<7:0>(v13938))
  t1155 = (0x5 * extract<7:0>(v13938))
  t1156 = (0x6 * extract<7:0>(v13938))
  t1157 = (0x7 * extract<7:0>(v13938))
  t1158 = (0x8 * extract<7:0>(v13938))
  t1159 = (0x9 * extract<7:0>(v13938))
  t1160 = (0xa * extract<7:0>(v13938))
  t1161 = (0xb * extract<7:0>(v13938))
  t1162 = (0xc * extract<7:0>(v13938))
  t1163 = (0xd * extract<7:0>(v13938))
  t1164 = (0xe * extract<7:0>(v13938))
  t1165 = (0xf * extract<7:0>(v13938))
  t1166 = (0x10 * extract<7:0>(v13938))
  t1167 = (0x11 * extract<7:0>(v13938))
  t1168 = (0x12 * extract<7:0>(v13938))
  t1169 = (0x13 * extract<7:0>(v13938))
  t1170 = (0x14 * extract<7:0>(v13938))
  t1171 = (0x15 * extract<7:0>(v13938))
  t1172 = (0x16 * extract<7:0>(v13938))
  t1173 = (0x17 * extract<7:0>(v13938))
  t1174 = (0x18 * extract<7:0>(v13938))
  t1175 = (0x19 * extract<7:0>(v13938))
  t1176 = (0x1a * extract<7:0>(v13938))
  t1177 = (0x1b * extract<7:0>(v13938))
  t1178 = (0x1c * extract<7:0>(v13938))
  t1179 = (0x1d * extract<7:0>(v13938))
  t1180 = (0x1e * extract<7:0>(v13938))
  t1181 = (0x1f * extract<7:0>(v13938))
  t1182 = (0x20 * extract<7:0>(v13938))
  t1183 = (0x21 * extract<7:0>(v13938))
  t1184 = (0x22 * extract<7:0>(v13938))
  t1185 = (0x23 * extract<7:0>(v13938))
  t1186 = (0x24 * extract<7:0>(v13938))
  t1187 = (0x25 * extract<7:0>(v13938))
  t1188 = (0x26 * extract<7:0>(v13938))
  t1189 = (0x27 * extract<7:0>(v13938))
  t1190 = (0x28 * extract<7:0>(v13938))
  t1191 = (0x29 * extract<7:0>(v13938))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428fada6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14118755d: mov rbp, rsp
    rbp = v2770;

    // 0x141187567: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141187572: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14118757e: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141187587: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1411875ca: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x1411875dc: mov rcx, rax
    rcx = v2895;

    // 0x1411875fb: imul rsi, r14
    rsi = v2915;

    // 0x141187605: mov r13, qword ptr [r12 + 0x50]
    r13 = v2054;

    // 0x14118761a: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x141187629: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141187635: mov ecx, dword ptr [r12 + 0xe8]
    rcx = t1;

    // 0x141187644: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141187650: mov r11, qword ptr [r12 + 0xf8]
    r11 = v2053;

    // 0x14118765f: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x14118766e: mov r15, qword ptr [r12 + 0x120]
    r15 = v2057;

    // 0x14118767d: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141187689: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141187691: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1411876b8: mov rsi, rax
    rsi = v2895;

    // 0x1411876cb: imul rdi, r14
    rdi = v3125;

    // 0x1411876f0: mov rsi, rax
    rsi = v2895;

    // 0x141187703: imul rdi, r14
    rdi = v3187;

    // 0x141187728: mov rsi, rax
    rsi = v2895;

    // 0x14118773b: imul rdi, r14
    rdi = v3249;

    // 0x141187760: mov rsi, rax
    rsi = v2895;

    // 0x141187773: imul rdi, r14
    rdi = v3311;

    // 0x141187798: mov rsi, rax
    rsi = v2895;

    // 0x1411877ab: imul rdi, r14
    rdi = v3373;

    // 0x1411877d0: mov rdx, rax
    rdx = v2895;

    // 0x1411877e3: imul rsi, r14
    rsi = v3435;

    // 0x141187808: mov rdx, rax
    rdx = v2895;

    // 0x14118781b: imul rsi, r14
    rsi = v3497;

    // 0x14118782f: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3063;

    // 0x141187844: mov rdx, rax
    rdx = v2895;

    // 0x141187857: imul rsi, r14
    rsi = v3561;

    // 0x14118787d: mov rsi, r8
    rsi = v2831;

    // 0x1411878c1: imul rax, r14
    rax = v3690;

    // 0x1411878dd: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2984;

    // 0x1411878f5: mov r13, qword ptr [rbp - 0x50]
    r13 = v3011;

    // 0x1411878f9: mov rbx, r13
    rbx = v3755;

    // 0x1411878fc: xor rbx, r11
    rbx = v3753;

    // 0x141187903: mov rcx, rbx
    rcx = v3766;

    // 0x14118790a: mov rax, rbx
    rax = v3766;

    // 0x141187932: mov r11, r13
    r11 = v3755;

    // 0x141187935: xor r11, r10
    r11 = v3816;

    // 0x14118793c: mov rcx, r11
    rcx = v3827;

    // 0x141187943: mov rsi, r11
    rsi = v3827;

    // 0x14118796e: mov r11, r13
    r11 = v3755;

    // 0x141187971: xor r11, rax
    r11 = v3883;

    // 0x141187978: mov rcx, r11
    rcx = v3894;

    // 0x14118797f: mov rbx, r11
    rbx = v3894;

    // 0x1411879a6: or rcx, r10
    rcx = v3876;

    // 0x1411879b6: mov r11, r13
    r11 = v3755;

    // 0x1411879b9: xor r11, r10
    r11 = v3977;

    // 0x1411879c0: mov rcx, r11
    rcx = v3988;

    // 0x1411879c7: mov rbx, r11
    rbx = v3988;

    // 0x1411879f6: mov r11, rdi
    r11 = v3724;

    // 0x141187a13: imul r9, rcx
    r9 = v3797;

    // 0x141187a1a: imul rax, r14
    rax = v4101;

    // 0x141187a3c: mov rax, r13
    rax = v3755;

    // 0x141187a53: mov r10, rax
    r10 = v4137;

    // 0x141187a56: mov rcx, rax
    rcx = v4137;

    // 0x141187a85: or r9, r13
    r9 = v4232;

    // 0x141187a8a: mov r13, rcx
    r13 = v4175;

    // 0x141187abc: or r9, rax
    r9 = v4317;

    // 0x141187ac6: sub rax, r9
    rax = v4340;

    // 0x141187ac9: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2984;

    // 0x141187ae0: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4049;

    // 0x141187ae4: imul rax, rbx
    rax = v4342;

    // 0x141187aeb: mov rdx, r14
    rdx = v2889;

    // 0x141187aee: imul rcx, r14
    rcx = v4384;

    // 0x141187af5: mov r12, qword ptr [rbp - 0x68]
    r12 = v2891;

    // 0x141187afc: add r8, qword ptr [rbp - 0x90]
    r8 = t2;

    // 0x141187b03: imul r8, r14
    r8 = v4416;

    // 0x141187b07: add r8, r15
    r8 = t3;

    // 0x141187b22: mov r15, qword ptr [rbp - 0x18]
    r15 = v2831;

    // 0x141187b30: mov rcx, r14
    rcx = v4460;

    // 0x141187b33: mov rdi, rsi
    rdi = v4350;

    // 0x141187b4d: imul rsi, rdx
    rsi = v4495;

    // 0x141187b73: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3726;

    // 0x141187b97: imul rsi, rbx
    rsi = v4548;

    // 0x141187b9e: imul rcx, rdx
    rcx = v4578;

    // 0x141187ba2: mov eax, dword ptr [rcx + r14]
    rax = t4;

    // 0x141187ba6: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3011;

    // 0x141187baa: lea esi, [rax + rcx]
    rsi = t4;

    // 0x141187bb3: and esi, r8d
    rsi = t5;

    // 0x141187bb6: shr eax, 0x17
    rax = t6;

    // 0x141187bbe: seta dil
    rdi = t7;

    // 0x141187bc2: add eax, edi
    rax = t8;

    // 0x141187bc4: add r10d, eax
    r10 = t8;

    // 0x141187bc7: mov ecx, r10d
    rcx = t8;

    // 0x141187bca: shl r10, 0x17
    r10 = t9;

    // 0x141187bce: or rsi, r10
    rsi = t10;

    // 0x141187bd1: and ecx, r8d
    rcx = t11;

    // 0x141187bda: seta r8b
    r8 = t12;

    // 0x141187be2: sete cl
    rcx = t13;

    // 0x141187be5: and ecx, edi
    rcx = t14;

    // 0x141187be7: or ecx, r8d
    rcx = t15;

    // 0x141187bea: add ecx, r13d
    rcx = t15;

    // 0x141187bed: shl rcx, 0x2e
    rcx = t16;

    // 0x141187bfb: and rsi, rax
    rsi = t17;

    // 0x141187bfe: or rsi, rcx
    rsi = t18;

    // 0x141187c08: mov rax, rdi
    rax = v4753;

    // 0x141187c0b: sub rax, rsi
    rax = t19;

    // 0x141187c0e: sub rsi, r14
    rsi = t20;

    // 0x141187c11: imul rax, rbx
    rax = v4757;

    // 0x141187c15: add rax, rsi
    rax = t21;

    // 0x141187c18: imul rax, rdx
    rax = v4777;

    // 0x141187c34: mov rax, rdi
    rax = v4810;

    // 0x141187c37: mov r12, rdi
    r12 = v4810;

    // 0x141187c4a: mov rcx, r9
    rcx = v4525;

    // 0x141187c6a: mov r8, rax
    r8 = v4878;

    // 0x141187c83: add rax, rdi
    rax = v4905;

    // 0x141187ca1: lea rax, [rcx + rax*8]
    rax = v4937;

    // 0x141187cb9: mov r10, rax
    r10 = v4965;

    // 0x141187cbc: mov rdi, rax
    rdi = v4965;

    // 0x141187cc6: mov rcx, r10
    rcx = v4980;

    // 0x141187ccd: mov rax, r10
    rax = v4980;

    // 0x141187ce1: mov r14, rdi
    r14 = v4971;

    // 0x141187ceb: mov rcx, r14
    rcx = v5020;

    // 0x141187cf2: mov r13, r14
    r13 = v5020;

    // 0x141187cf9: shr r13, cl
    r13 = v5035;

    // 0x141187d28: mov r9, rdi
    r9 = v4971;

    // 0x141187d32: mov rcx, r9
    rcx = v5109;

    // 0x141187d39: mov r10, r9
    r10 = v5109;

    // 0x141187d6c: mov r9, rdi
    r9 = v4971;

    // 0x141187d76: mov rcx, r9
    rcx = v5192;

    // 0x141187d7d: mov r10, r9
    r10 = v5192;

    // 0x141187da8: mov r10, rcx
    r10 = v5253;

    // 0x141187db8: mov r14, qword ptr [rbp - 0x20]
    r14 = v3726;

    // 0x141187dbc: mov rcx, r14
    rcx = v5271;

    // 0x141187dcf: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2984;

    // 0x141187dd3: mov rcx, rdi
    rcx = v5293;

    // 0x141187dd6: mov r9, qword ptr [rbp - 0x68]
    r9 = v2891;

    // 0x141187de0: imul r8, rbx
    r8 = v5285;

    // 0x141187df2: sub rcx, r11
    rcx = v5327;

    // 0x141187e05: add rsi, r11
    rsi = v5368;

    // 0x141187e08: imul rax, rdx
    rax = v5360;

    // 0x141187e19: mov rsi, qword ptr [rax + rsi]
    rsi = t22;

    // 0x141187e37: mov rcx, r14
    rcx = v5271;

    // 0x141187e45: sub rax, rcx
    rax = v5429;

    // 0x141187e4b: add r11, rcx
    r11 = v5449;

    // 0x141187e4e: imul rax, rdx
    rax = v5441;

    // 0x141187e52: mov r8, rdx
    r8 = v4392;

    // 0x141187e79: mov rdx, r9
    rdx = v5297;

    // 0x141187e96: imul rcx, rbx
    rcx = v5509;

    // 0x141187e9d: mov rdi, rax
    rdi = v5551;

    // 0x141187ea5: mov rbx, rsi
    rbx = v5398;

    // 0x141187ea8: mov rdx, rsi
    rdx = v5398;

    // 0x141187eab: and rdx, rax
    rdx = t23;

    // 0x141187eae: mov r10, rsi
    r10 = v5398;

    // 0x141187eb1: shr r10, 0x1b
    r10 = t24;

    // 0x141187eb5: and r10, rax
    r10 = t25;

    // 0x141187eb8: imul rdi, r8
    rdi = v5559;

    // 0x141187ec0: imul rcx, r10, 0x3a8b54f
    rcx = t26;

    // 0x141187ec7: mov rdi, rcx
    rdi = v5605;

    // 0x141187eca: shl rdi, 0x1b
    rdi = t27;

    // 0x141187ece: imul r12, rdx, 0x3a8b54f
    r12 = t28;

    // 0x141187ed5: add rdi, r12
    rdi = t29;

    // 0x141187ed8: imul r8, rdx, 0x4177712
    r8 = t30;

    // 0x141187edf: mov r14, r8
    r14 = v5630;

    // 0x141187ee2: shl r14, 0x1b
    r14 = t31;

    // 0x141187ee6: add r14, rdi
    r14 = t32;

    // 0x141187ef3: and rdi, rdx
    rdi = t33;

    // 0x141187ef6: and rdx, r14
    rdx = t34;

    // 0x141187ef9: mov eax, r14d
    rax = t35;

    // 0x141187f02: and eax, r15d
    rax = t36;

    // 0x141187f05: add r14d, 0x7b1f91
    r14 = t37;

    // 0x141187f0c: and r14d, r15d
    r14 = t38;

    // 0x141187f0f: mov rsi, rdx
    rsi = v5660;

    // 0x141187f12: shr rsi, 0x17
    rsi = t39;

    // 0x141187f16: mov r9d, esi
    r9 = t40;

    // 0x141187f19: and r9d, r15d
    r9 = t41;

    // 0x141187f1f: adc esi, 0x14aada
    rsi = t42;

    // 0x141187f25: and r15d, esi
    r15 = t43;

    // 0x141187f28: shl rsi, 0x17
    rsi = t44;

    // 0x141187f2c: or r14, rsi
    r14 = t45;

    // 0x141187f2f: imul esi, r10d, 0x4177712
    rsi = t46;

    // 0x141187f3d: imul r10d, ebx, 0x7ffff40
    r10 = t47;

    // 0x141187f44: add r10d, esi
    r10 = t48;

    // 0x141187f47: shr rcx, 0x1b
    rcx = t49;

    // 0x141187f4b: add ecx, r10d
    rcx = t50;

    // 0x141187f4e: shr r8, 0x1b
    r8 = t51;

    // 0x141187f52: shr rbx, 0x36
    rbx = t52;

    // 0x141187f56: imul esi, ebx, 0x3a8b54f
    rsi = t53;

    // 0x141187f5c: add esi, r8d
    rsi = t54;

    // 0x141187f5f: add esi, ecx
    rsi = t55;

    // 0x141187f61: mov rcx, rdx
    rcx = v5660;

    // 0x141187f64: shr rcx, 0x2e
    rcx = t56;

    // 0x141187f6e: seta r8b
    r8 = t57;

    // 0x141187f75: adc r8d, esi
    r8 = t58;

    // 0x141187f78: shl r8d, 8
    r8 = t59;

    // 0x141187f7c: or ecx, r8d
    rcx = t60;

    // 0x141187f82: adc ecx, 0x28c21
    rcx = t61;

    // 0x141187f92: and r14, rax
    r14 = t62;

    // 0x141187f95: shl rcx, 0x2e
    rcx = t63;

    // 0x141187f99: or r14, rcx
    r14 = t64;

    // 0x141187faa: mov rax, qword ptr [rbp - 0x70]
    rax = v2818;

    // 0x141187fae: mov r8, rax
    r8 = v5951;

    // 0x141187fb1: xor r8, rsi
    r8 = t65;

    // 0x141187fb4: imul r8, rsi
    r8 = t66;

    // 0x141187fb8: mov rcx, r8
    rcx = v5962;

    // 0x141187fbb: shr rcx, 0x3c
    rcx = t67;

    // 0x141187fbf: mov rdx, r8
    rdx = v5962;

    // 0x141187fc2: shr rdx, 0x20
    rdx = t68;

    // 0x141187fc6: shr rdx, cl
    rdx = t69;

    // 0x141187fd3: mov r9, rax
    r9 = v5951;

    // 0x141187fd6: mov r10, rax
    r10 = v5951;

    // 0x141187fd9: xor r9, rdi
    r9 = t70;

    // 0x141187fdc: imul r9, rdi
    r9 = t71;

    // 0x141187fe0: mov rcx, r9
    rcx = v6004;

    // 0x141187fe3: shr rcx, 0x3c
    rcx = t72;

    // 0x141187fe7: mov rax, r9
    rax = v6004;

    // 0x141187fea: shr rax, 0x20
    rax = t73;

    // 0x141187fee: shr rax, cl
    rax = t74;

    // 0x141187ff1: xor rdx, r8
    rdx = t75;

    // 0x141187ff4: imul rdx, rsi
    rdx = t76;

    // 0x141187ff8: xor rax, r9
    rax = t77;

    // 0x141187ffb: imul rax, rdi
    rax = t78;

    // 0x141187fff: xor rdx, rax
    rdx = t79;

    // 0x14118800c: add r15, rdx
    r15 = t80;

    // 0x141188019: mov rsi, r10
    rsi = v5995;

    // 0x14118801c: xor rsi, rdx
    rsi = t81;

    // 0x14118801f: imul rsi, rdx
    rsi = t82;

    // 0x141188023: mov rcx, rsi
    rcx = v6083;

    // 0x141188026: shr rcx, 0x3c
    rcx = t83;

    // 0x14118802a: mov rdi, rsi
    rdi = v6083;

    // 0x14118802d: shr rdi, 0x20
    rdi = t84;

    // 0x141188031: shr rdi, cl
    rdi = t85;

    // 0x141188034: xor rdi, rsi
    rdi = t86;

    // 0x141188037: imul rdi, rdx
    rdi = t87;

    // 0x14118803b: xor rdi, rax
    rdi = t88;

    // 0x141188048: xor rsi, rdi
    rsi = t89;

    // 0x141188055: mov rdi, r10
    rdi = v5995;

    // 0x141188058: xor rdi, rdx
    rdi = t90;

    // 0x14118805b: imul rdi, rdx
    rdi = t91;

    // 0x14118805f: mov rcx, rdi
    rcx = v6150;

    // 0x141188062: shr rcx, 0x3c
    rcx = t92;

    // 0x141188066: mov r9, rdi
    r9 = v6150;

    // 0x141188069: shr r9, 0x20
    r9 = t93;

    // 0x14118806d: shr r9, cl
    r9 = t94;

    // 0x141188070: xor r9, rdi
    r9 = t95;

    // 0x141188073: imul r9, rdx
    r9 = t96;

    // 0x141188077: xor r9, rax
    r9 = t97;

    // 0x141188084: xor rcx, r9
    rcx = t98;

    // 0x141188089: or rcx, rsi
    rcx = t99;

    // 0x14118808c: sete dl
    rdx = t100;

    // 0x141188099: mov rdi, r10
    rdi = v5995;

    // 0x14118809c: xor rdi, rsi
    rdi = t101;

    // 0x14118809f: imul rdi, rsi
    rdi = t102;

    // 0x1411880a3: mov rcx, rdi
    rcx = v6233;

    // 0x1411880a6: shr rcx, 0x3c
    rcx = t103;

    // 0x1411880aa: mov r9, rdi
    r9 = v6233;

    // 0x1411880ad: shr r9, 0x20
    r9 = t104;

    // 0x1411880b1: shr r9, cl
    r9 = t105;

    // 0x1411880b4: xor r9, rdi
    r9 = t106;

    // 0x1411880b7: imul r9, rsi
    r9 = t107;

    // 0x1411880bb: xor r9, rax
    r9 = t108;

    // 0x1411880df: sete cl
    rcx = t109;

    // 0x1411880e2: and ecx, edx
    rcx = t110;

    // 0x1411880e4: mov r8, rcx
    r8 = v6299;

    // 0x1411880f5: mov r10, rax
    r10 = v6292;

    // 0x1411880ff: mov rcx, r10
    rcx = v6330;

    // 0x141188106: mov rsi, r10
    rsi = v6330;

    // 0x14118811a: mov r11, rax
    r11 = v6292;

    // 0x141188124: mov rcx, r11
    rcx = v6370;

    // 0x14118812b: mov rdx, r11
    rdx = v6370;

    // 0x14118815d: mov r9, rax
    r9 = v6292;

    // 0x141188167: mov rcx, r9
    rcx = v6448;

    // 0x14118816e: mov r10, r9
    r10 = v6448;

    // 0x14118818f: imul r15, r8
    r15 = t111;

    // 0x1411881a6: mov r9, rax
    r9 = v6292;

    // 0x1411881b0: mov rcx, r9
    rcx = v6535;

    // 0x1411881b7: mov r10, r9
    r10 = v6535;

    // 0x1411881de: mov r8, rdi
    r8 = v6599;

    // 0x1411881f2: mov rcx, rax
    rcx = v6612;

    // 0x1411881f9: mov r9, rax
    r9 = v6612;

    // 0x14118821b: mov rax, r9
    rax = v6670;

    // 0x14118821e: sub rax, r15
    rax = t112;

    // 0x14118822b: add r10, rax
    r10 = t113;

    // 0x141188238: mov rdx, qword ptr [rbp - 8]
    rdx = v4971;

    // 0x141188243: mov rcx, rdx
    rcx = v6719;

    // 0x14118824a: mov rsi, rdx
    rsi = v6719;

    // 0x141188258: add r10, r15
    r10 = v6504;

    // 0x14118826c: mov rax, rsi
    rax = v6771;

    // 0x14118826f: sub rax, r10
    rax = t114;

    // 0x14118827c: mov r8, qword ptr [rbp - 0x50]
    r8 = v3011;

    // 0x141188280: mov rdi, r8
    rdi = v6801;

    // 0x141188283: xor rdi, rdx
    rdi = v6799;

    // 0x14118828a: mov rcx, rdi
    rcx = v6812;

    // 0x141188291: mov rsi, rdi
    rsi = v6812;

    // 0x1411882a5: add rbx, rax
    rbx = t115;

    // 0x1411882b3: mov rdx, rsi
    rdx = v6862;

    // 0x1411882c2: mov rax, qword ptr [rbp - 0x18]
    rax = v2831;

    // 0x1411882c6: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4392;

    // 0x1411882d0: lea r9, [r10 + rbx]
    r9 = v6752;

    // 0x1411882de: sub rcx, r9
    rcx = t116;

    // 0x1411882e1: imul rcx, rax
    rcx = v6912;

    // 0x1411882ec: sub rdx, r10
    rdx = t117;

    // 0x1411882ef: sub rdx, rbx
    rdx = v6935;

    // 0x1411882f2: sub rdx, rcx
    rdx = t118;

    // 0x1411882ff: mov r12, r8
    r12 = v6801;

    // 0x141188302: xor r12, r15
    r12 = v6959;

    // 0x141188309: mov rcx, r12
    rcx = v6970;

    // 0x141188310: mov rsi, r12
    rsi = v6970;

    // 0x141188324: add r11, rdx
    r11 = t119;

    // 0x141188338: mov r15, r8
    r15 = v6801;

    // 0x14118833b: xor r15, rdx
    r15 = v7020;

    // 0x141188342: mov rcx, r15
    rcx = v7031;

    // 0x141188349: mov r12, r15
    r12 = v7031;

    // 0x14118835a: mov rax, qword ptr [rbp - 0x28]
    rax = v4049;

    // 0x141188364: imul r11, rax
    r11 = v7001;

    // 0x141188387: mov rax, r8
    rax = v6801;

    // 0x14118838a: xor rax, r15
    rax = v7121;

    // 0x141188391: mov rcx, rax
    rcx = v7132;

    // 0x141188398: mov r12, rax
    r12 = v7132;

    // 0x1411883cc: mov rax, r8
    rax = v6801;

    // 0x1411883cf: mov rdi, r8
    rdi = v6801;

    // 0x1411883d2: xor rax, r13
    rax = v7205;

    // 0x1411883d9: mov rcx, rax
    rcx = v7218;

    // 0x1411883e0: mov r12, rax
    r12 = v7218;

    // 0x1411883f1: mov r8, qword ptr [rbp - 0x30]
    r8 = v5590;

    // 0x1411883f5: mov r14, qword ptr [rbp - 0x40]
    r14 = v5931;

    // 0x141188425: mov r8, rdi
    r8 = v7209;

    // 0x141188428: mov r14, rdi
    r14 = v7209;

    // 0x14118842b: xor r8, rax
    r8 = v7301;

    // 0x141188432: mov rcx, r8
    rcx = v7314;

    // 0x141188439: mov r12, r8
    r12 = v7314;

    // 0x141188453: sub r12, r10
    r12 = t120;

    // 0x141188456: sub r12, rbx
    r12 = v7375;

    // 0x141188459: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6920;

    // 0x141188460: sub r12, rcx
    r12 = t121;

    // 0x141188463: sub r12, r11
    r12 = t122;

    // 0x141188470: add rax, r12
    rax = t123;

    // 0x141188473: add r9, qword ptr [rbp - 0x98]
    r9 = t124;

    // 0x14118847a: add r9, rcx
    r9 = t125;

    // 0x14118847d: add r9, r11
    r9 = t126;

    // 0x14118848a: add rcx, r9
    rcx = t127;

    // 0x14118848d: mov r8, rcx
    r8 = v7445;

    // 0x14118849a: mov r10, qword ptr [rbp - 8]
    r10 = v4971;

    // 0x14118849e: mov rdi, r10
    rdi = v7457;

    // 0x1411884a8: mov rcx, rdi
    rcx = v7468;

    // 0x1411884af: mov rdx, rdi
    rdx = v7468;

    // 0x1411884c1: add r8, rax
    r8 = v7453;

    // 0x1411884c4: mov r9, r8
    r9 = v7512;

    // 0x1411884dc: mov rdi, r10
    rdi = v7457;

    // 0x1411884e6: mov rcx, rdi
    rcx = v7555;

    // 0x1411884ed: mov rax, rdi
    rax = v7555;

    // 0x141188509: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4525;

    // 0x14118857a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2805;

    // 0x141188581: sub rcx, rdi
    rcx = t128;

    // 0x141188584: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5260;

    // 0x14118858c: mov rax, r14
    rax = v7305;

    // 0x14118858f: sub rax, rdi
    rax = t129;

    // 0x141188592: sub rax, rcx
    rax = v7780;

    // 0x141188595: mov r12, qword ptr [rbp - 0x38]
    r12 = v6890;

    // 0x141188599: imul rax, r12
    rax = v7788;

    // 0x14118859d: add rax, rcx
    rax = v7798;

    // 0x1411885a0: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7073;

    // 0x1411885a4: or rcx, r13
    rcx = v7810;

    // 0x1411885a7: add rdi, rax
    rdi = t130;

    // 0x1411885aa: neg rax
    rax = t131;

    // 0x1411885ad: imul rax, rcx
    rax = v7827;

    // 0x1411885b1: mov r8, rcx
    r8 = v7812;

    // 0x1411885b4: add rax, rdi
    rax = t132;

    // 0x1411885b7: mov r13, qword ptr [rbp - 0xf0]
    r13 = v2673;

    // 0x1411885c6: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2831;

    // 0x1411885d4: or rax, qword ptr [rbp - 0x110]
    rax = v2859;

    // 0x1411885db: or rax, r8
    rax = v7839;

    // 0x1411885de: mov r14, r8
    r14 = v7839;

    // 0x1411885e1: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2818;

    // 0x1411885e5: mov r8, qword ptr [rbp - 0x40]
    r8 = v5931;

    // 0x1411885e9: sub rdi, r8
    rdi = t133;

    // 0x1411885ec: imul rdi, rax
    rdi = v7908;

    // 0x1411885f0: add rdi, r8
    rdi = t134;

    // 0x1411885f7: mov r9, qword ptr [rbp - 0x80]
    r9 = v3078;

    // 0x1411885fb: mov r10, qword ptr [rbp - 0xf8]
    r10 = v2923;

    // 0x141188602: sub r10, r9
    r10 = t135;

    // 0x141188605: mov rax, rbx
    rax = v7772;

    // 0x141188619: sub rdi, r9
    rdi = t136;

    // 0x14118861c: sub rdi, rax
    rdi = v7966;

    // 0x141188629: add r8, rdi
    r8 = t137;

    // 0x14118862c: sub r10, rax
    r10 = v7943;

    // 0x14118862f: add rax, r9
    rax = v7939;

    // 0x141188632: imul r8, r12
    r8 = v7984;

    // 0x141188636: add rax, r8
    rax = t138;

    // 0x141188639: sub r10, r8
    r10 = t139;

    // 0x14118863c: imul r10, r14
    r10 = v8020;

    // 0x141188640: mov r15, r14
    r15 = v7902;

    // 0x141188647: add r10, rax
    r10 = t140;

    // 0x14118865c: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2956;

    // 0x141188663: imul rdi, rcx
    rdi = t141;

    // 0x141188667: mov r14, qword ptr [rbp - 0x48]
    r14 = v6641;

    // 0x14118866b: mov r8, r14
    r8 = v8074;

    // 0x14118866e: mov r11, qword ptr [rbp - 0x20]
    r11 = v6299;

    // 0x141188672: or r8, r11
    r8 = v8078;

    // 0x141188675: imul r8, rcx
    r8 = t142;

    // 0x141188683: mov r10, r8
    r10 = v8087;

    // 0x141188686: imul r10, r9
    r10 = t143;

    // 0x14118868a: add r10, rdi
    r10 = t144;

    // 0x14118868d: imul r8, rax
    r8 = t145;

    // 0x1411886a3: imul rdx, rcx
    rdx = t146;

    // 0x1411886a7: add rax, rdx
    rax = t147;

    // 0x1411886b4: add rdx, rax
    rdx = t148;

    // 0x1411886b7: imul rcx, r9
    rcx = t149;

    // 0x1411886bb: add rdx, r8
    rdx = t150;

    // 0x1411886be: add rcx, r8
    rcx = t151;

    // 0x1411886c1: mov rdi, rbx
    rdi = v7772;

    // 0x1411886c8: add r10, rdx
    r10 = v8099;

    // 0x1411886cb: sub rcx, rdx
    rcx = v8153;

    // 0x1411886ce: mov rdx, r15
    rdx = v8032;

    // 0x1411886d4: imul rcx, rdx
    rcx = v8175;

    // 0x1411886d8: add rcx, r10
    rcx = t152;

    // 0x1411886df: mov rax, qword ptr [rbp - 0x100]
    rax = v2971;

    // 0x1411886e6: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5563;

    // 0x1411886ed: sub rax, rcx
    rax = t153;

    // 0x1411886f0: or rdi, rdx
    rdi = v8185;

    // 0x1411886f7: imul rax, rdi
    rax = v8219;

    // 0x1411886fb: add rax, rcx
    rax = t154;

    // 0x141188713: mov r12, qword ptr [rbp - 0x68]
    r12 = v2891;

    // 0x141188728: mov r8, r11
    r8 = v8078;

    // 0x14118872b: imul r8, rdi
    r8 = t155;

    // 0x14118873d: sub r11, r8
    r11 = t156;

    // 0x14118874a: add r9, r11
    r9 = t157;

    // 0x141188764: mov r11, r15
    r11 = v8320;

    // 0x141188787: mov rax, r12
    rax = v8272;

    // 0x1411887b0: sub r10, r8
    r10 = t158;

    // 0x1411887b3: sub r10, r9
    r10 = v8422;

    // 0x1411887b6: add r11, r10
    r11 = t159;

    // 0x1411887be: sub rdi, r8
    rdi = t160;

    // 0x1411887c1: sub rdi, r9
    rdi = v8450;

    // 0x1411887c4: sub rdi, r11
    rdi = v8458;

    // 0x1411887c7: imul rdi, rdx
    rdi = v8466;

    // 0x1411887cb: add r8, rsi
    r8 = t161;

    // 0x1411887ce: add r8, r9
    r8 = v8478;

    // 0x1411887d1: add r8, r11
    r8 = v8486;

    // 0x1411887de: add rdx, r8
    rdx = t162;

    // 0x1411887e1: add rdx, rdi
    rdx = t163;

    // 0x141188803: mov r9, rdx
    r9 = v8531;

    // 0x141188806: mov r11, qword ptr [rbp - 0x20]
    r11 = v6299;

    // 0x14118880a: imul r9, r11
    r9 = t164;

    // 0x14118881c: imul rsi, r9
    rsi = t165;

    // 0x141188820: add rsi, r8
    rsi = t166;

    // 0x141188823: imul r9, rdi
    r9 = t167;

    // 0x141188839: add rdx, qword ptr [rbp - 0x50]
    rdx = v8575;

    // 0x14118883d: add rdi, r9
    rdi = t168;

    // 0x141188840: add rdx, r9
    rdx = t169;

    // 0x141188847: add rsi, rdi
    rsi = v8557;

    // 0x14118884a: sub rdx, rdi
    rdx = v8595;

    // 0x14118884d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8227;

    // 0x141188851: imul rdx, rcx
    rdx = v8615;

    // 0x141188855: add rdx, rsi
    rdx = t170;

    // 0x14118885f: mov rax, qword ptr [rbp - 0x118]
    rax = v3024;

    // 0x141188866: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2805;

    // 0x14118886d: sub rax, rsi
    rax = t171;

    // 0x141188870: imul rax, rcx
    rax = v8652;

    // 0x141188874: mov rdx, rcx
    rdx = v8623;

    // 0x141188877: add rax, rsi
    rax = t172;

    // 0x141188881: mov rcx, r13
    rcx = v7849;

    // 0x1411888a0: sub r12, qword ptr [rbp - 0x78]
    r12 = t173;

    // 0x1411888a4: add r12, rsi
    r12 = t174;

    // 0x1411888b1: add rsi, r12
    rsi = t175;

    // 0x1411888c2: mov r15, qword ptr [rbp - 0x120]
    r15 = v2998;

    // 0x1411888c9: imul r10, r15
    r10 = t176;

    // 0x1411888cd: imul rsi, r11
    rsi = t177;

    // 0x1411888db: imul rdi, r11
    rdi = t178;

    // 0x1411888e9: imul r8, r11
    r8 = t179;

    // 0x1411888ed: imul r11, r15
    r11 = t180;

    // 0x1411888ff: imul r14, r11
    r14 = t181;

    // 0x141188903: add r14, r10
    r14 = t182;

    // 0x141188906: imul r11, r9
    r11 = t183;

    // 0x141188914: imul r9, r15
    r9 = t184;

    // 0x141188918: imul r15, rbx
    r15 = t185;

    // 0x14118891c: add r15, qword ptr [rbp - 0x90]
    r15 = t186;

    // 0x141188923: add r9, r11
    r9 = t187;

    // 0x141188926: add r15, r11
    r15 = t188;

    // 0x141188929: mov r12, qword ptr [rbp - 0x48]
    r12 = v6641;

    // 0x141188931: add r14, r9
    r14 = v8766;

    // 0x141188934: sub r15, r9
    r15 = v8804;

    // 0x141188937: imul r15, rdx
    r15 = v8826;

    // 0x14118893b: add r15, r14
    r15 = t189;

    // 0x14118894f: mov r10, qword ptr [rbp - 0x128]
    r10 = v3050;

    // 0x141188956: imul r9, r10
    r9 = t190;

    // 0x14118895a: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2818;

    // 0x14118895e: sub r10, rbx
    r10 = t191;

    // 0x141188961: mov r14, qword ptr [rbp - 0x10]
    r14 = v5260;

    // 0x141188965: mov r11, r14
    r11 = v8875;

    // 0x141188968: mov r15, qword ptr [rbp - 0x38]
    r15 = v6890;

    // 0x14118896c: or r11, r15
    r11 = v8879;

    // 0x14118896f: imul r11, r10
    r11 = v8867;

    // 0x141188973: sub r9, rbx
    r9 = t192;

    // 0x141188976: add rbx, r11
    rbx = t193;

    // 0x141188979: sub r9, r11
    r9 = t194;

    // 0x14118897c: sub r10, r11
    r10 = t195;

    // 0x14118897f: mov r13, qword ptr [rbp - 0x28]
    r13 = v7073;

    // 0x141188983: imul r9, r13
    r9 = v8908;

    // 0x141188987: add rbx, r9
    rbx = t196;

    // 0x14118898a: sub r10, r9
    r10 = t197;

    // 0x141188992: add r10, rbx
    r10 = v8930;

    // 0x14118899c: mov r10, qword ptr [rbp - 0x78]
    r10 = v3063;

    // 0x1411889a0: sub rax, r10
    rax = t198;

    // 0x1411889a3: sub rax, rsi
    rax = t199;

    // 0x1411889b0: add r9, rax
    r9 = t200;

    // 0x1411889b3: mov rax, r12
    rax = v8812;

    // 0x1411889ba: add r9, rsi
    r9 = v8738;

    // 0x1411889bd: add r10, r9
    r10 = t201;

    // 0x1411889c0: neg r9
    r9 = t202;

    // 0x1411889c3: imul r9, rdx
    r9 = v9019;

    // 0x1411889c7: add r9, r10
    r9 = t203;

    // 0x1411889d1: mov r12, rcx
    r12 = v8685;

    // 0x1411889e9: mov rcx, rax
    rcx = v8997;

    // 0x1411889ec: mov rax, qword ptr [rbp - 0xd8]
    rax = v6771;

    // 0x1411889f3: sub rax, rsi
    rax = v9068;

    // 0x141188a0d: add rax, r8
    rax = t204;

    // 0x141188a14: mov r10, r14
    r10 = v8875;

    // 0x141188a1b: sub r8, rax
    r8 = v8750;

    // 0x141188a28: add rdx, r8
    rdx = t205;

    // 0x141188a2f: mov r14, qword ptr [rbp - 0x80]
    r14 = v3078;

    // 0x141188a53: add r11, r14
    r11 = v9130;

    // 0x141188a56: mov r10, r14
    r10 = v9130;

    // 0x141188a59: and r10, 0xffffffffffffff00
    r10 = t206;

    // 0x141188a60: sub r10, r14
    r10 = t207;

    // 0x141188a63: mov r14, qword ptr [rbp - 0x18]
    r14 = v2831;

    // 0x141188a73: add r10, r14
    r10 = t208;

    // 0x141188a76: add r10, rbx
    r10 = v9192;

    // 0x141188a79: imul r10, r15
    r10 = v9200;

    // 0x141188a7d: add r11, r10
    r11 = t209;

    // 0x141188a80: sub rbx, r10
    rbx = t210;

    // 0x141188a83: imul rbx, qword ptr [rbp - 8]
    rbx = v9220;

    // 0x141188a88: add rbx, r11
    rbx = t211;

    // 0x141188a93: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6862;

    // 0x141188a9a: sub rcx, rsi
    rcx = v9251;

    // 0x141188a9d: sub rcx, r9
    rcx = v9253;

    // 0x141188aa0: mov r10, rcx
    r10 = v9261;

    // 0x141188ab0: add rsi, qword ptr [rbp - 0x98]
    rsi = v2792;

    // 0x141188ab7: add rsi, r9
    rsi = v9281;

    // 0x141188ac7: imul rcx, r13
    rcx = v9273;

    // 0x141188ad6: sub r8, rdx
    r8 = v9108;

    // 0x141188ae3: lea rsi, [r8 + rcx]
    rsi = t212;

    // 0x141188ae7: imul rsi, r15
    rsi = v9340;

    // 0x141188aeb: sub r8, rsi
    r8 = t213;

    // 0x141188af8: add r9, r8
    r9 = t214;

    // 0x141188afb: imul r9, r13
    r9 = v9356;

    // 0x141188aff: sub r8, r9
    r8 = t215;

    // 0x141188b02: add r8, rcx
    r8 = t216;

    // 0x141188b0a: add rdi, qword ptr [rbp - 0x58]
    rdi = t217;

    // 0x141188b0e: add rdi, rax
    rdi = v9388;

    // 0x141188b11: add rdi, rdx
    rdi = v9396;

    // 0x141188b14: add rdi, rsi
    rdi = t218;

    // 0x141188b17: add rdi, r9
    rdi = t219;

    // 0x141188b1a: add rdi, r8
    rdi = v9420;

    // 0x141188b27: add rax, rdi
    rax = t220;

    // 0x141188b2a: add rax, qword ptr [rbp - 0x60]
    rax = t221;

    // 0x141188b35: pop rbp
    rbp = v2057;

    // 0x142315df1: mov rbp, rsp
    rbp = v9467;

    // 0x142315dfb: mov rax, qword ptr [r12]
    rax = v7520;

    // 0x142315e06: mov r15, qword ptr [r12 + 0x198]
    r15 = v9311;

    // 0x142315e40: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x142315e4f: mov rax, rcx
    rax = v9548;

    // 0x142315e55: mov rsi, rax
    rsi = v9552;

    // 0x142315e6f: add r9, rdi
    r9 = v9584;

    // 0x142315e8f: mov r10, r8
    r10 = v9619;

    // 0x142315ea5: mov rax, qword ptr [r12 + 8]
    rax = v7841;

    // 0x142315eb8: mov rsi, qword ptr [r12 + 0x30]
    rsi = v7920;

    // 0x142315ec1: mov rsi, qword ptr [r12 + 0x50]
    rsi = v8196;

    // 0x142315ecd: mov r13, qword ptr [r12 + 0x88]
    r13 = v8249;

    // 0x142315ed5: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v8512;

    // 0x142315edd: mov r11, qword ptr [r12 + 0xe8]
    r11 = v2051;

    // 0x142315eec: mov rax, qword ptr [r12 + 0xf0]
    rax = v8629;

    // 0x142315ef8: mov r11, qword ptr [r12 + 0x100]
    r11 = v8838;

    // 0x142315f04: mov r11, qword ptr [r12 + 0x120]
    r11 = v8950;

    // 0x142315f13: mov r11, qword ptr [r12 + 0x150]
    r11 = v9031;

    // 0x142315f22: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x142315f2e: mov r11, qword ptr [r12 + 0x170]
    r11 = v9232;

    // 0x142315f5c: mov r11, rsi
    r11 = v9704;

    // 0x142315f5f: sub r11, rbx
    r11 = t222;

    // 0x142315f62: add r11, r9
    r11 = t223;

    // 0x142315f65: sub r11, rdi
    r11 = t224;

    // 0x142315f68: sub r11, r10
    r11 = v9839;

    // 0x142315f75: add r9, r11
    r9 = t225;

    // 0x142315f8e: sub r8, r10
    r8 = v9619;

    // 0x142315f9b: add rdi, r10
    rdi = v9896;

    // 0x142315f9e: sub r8, r9
    r8 = v9888;

    // 0x142315fa1: add rdi, r9
    rdi = v9915;

    // 0x142315fac: add rdi, r8
    rdi = v9931;

    // 0x142315ff2: add rdi, r8
    rdi = v9979;

    // 0x142316019: sub rcx, r9
    rcx = v10056;

    // 0x14231601c: sub rcx, rsi
    rcx = t226;

    // 0x142316029: add r8, rcx
    r8 = t227;

    // 0x14231602c: add rdi, rsi
    rdi = t228;

    // 0x14231602f: add rdi, r9
    rdi = v10090;

    // 0x142316036: add rdi, r8
    rdi = v10098;

    // 0x142316077: sub rsi, r8
    rsi = v10167;

    // 0x14231608a: add rcx, r8
    rcx = v10193;

    // 0x14231609e: mov r12, rdx
    r12 = v9663;

    // 0x1423160a1: add rsi, r9
    rsi = v10211;

    // 0x1423160bc: mov rsi, r13
    rsi = v9702;

    // 0x1423160bf: xor rsi, r8
    rsi = t229;

    // 0x1423160c2: imul rsi, r8
    rsi = t230;

    // 0x1423160c6: mov rcx, rsi
    rcx = v10257;

    // 0x1423160c9: shr rcx, 0x3c
    rcx = t231;

    // 0x1423160cd: mov rdi, rsi
    rdi = v10257;

    // 0x1423160d0: shr rdi, 0x20
    rdi = t232;

    // 0x1423160d4: shr rdi, cl
    rdi = t233;

    // 0x1423160d7: xor rdi, rsi
    rdi = t234;

    // 0x1423160e4: mov r10, r13
    r10 = v9702;

    // 0x1423160e7: xor r10, r9
    r10 = t235;

    // 0x1423160ea: imul r10, r9
    r10 = t236;

    // 0x1423160ee: mov rcx, r10
    rcx = v10304;

    // 0x1423160f1: shr rcx, 0x3c
    rcx = t237;

    // 0x1423160f5: mov rsi, r10
    rsi = v10304;

    // 0x1423160f8: shr rsi, 0x20
    rsi = t238;

    // 0x1423160fc: shr rsi, cl
    rsi = t239;

    // 0x1423160ff: imul rdi, r8
    rdi = t240;

    // 0x142316103: xor rsi, r10
    rsi = t241;

    // 0x142316106: imul rsi, r9
    rsi = t242;

    // 0x14231610a: xor rdi, rsi
    rdi = t243;

    // 0x142316117: mov r10, r13
    r10 = v9702;

    // 0x14231611a: xor r10, r9
    r10 = t244;

    // 0x14231611d: imul r10, r9
    r10 = t245;

    // 0x142316121: mov rcx, r10
    rcx = v10366;

    // 0x142316124: shr rcx, 0x3c
    rcx = t246;

    // 0x142316128: mov r11, r10
    r11 = v10366;

    // 0x14231612b: shr r11, 0x20
    r11 = t247;

    // 0x14231612f: shr r11, cl
    r11 = t248;

    // 0x14231613c: add r8, rdi
    r8 = t249;

    // 0x14231613f: xor r11, r10
    r11 = t250;

    // 0x142316142: imul r11, r9
    r11 = t251;

    // 0x142316146: xor r11, rsi
    r11 = t252;

    // 0x142316153: xor r9, r11
    r9 = t253;

    // 0x142316160: mov r10, r13
    r10 = v9702;

    // 0x142316163: xor r10, rdi
    r10 = t254;

    // 0x142316166: imul r10, rdi
    r10 = t255;

    // 0x14231616a: mov rcx, r10
    rcx = v10443;

    // 0x14231616d: shr rcx, 0x3c
    rcx = t256;

    // 0x142316171: mov r11, r10
    r11 = v10443;

    // 0x142316174: shr r11, 0x20
    r11 = t257;

    // 0x142316178: shr r11, cl
    r11 = t258;

    // 0x14231617b: xor r11, r10
    r11 = t259;

    // 0x14231617e: imul r11, rdi
    r11 = t260;

    // 0x142316182: xor r11, rsi
    r11 = t261;

    // 0x14231618f: xor rcx, r11
    rcx = t262;

    // 0x142316194: or rcx, r9
    rcx = t263;

    // 0x142316197: sete dil
    rdi = t264;

    // 0x1423161a5: mov r10, r13
    r10 = v9702;

    // 0x1423161a8: xor r10, r9
    r10 = t265;

    // 0x1423161ab: imul r10, r9
    r10 = t266;

    // 0x1423161af: mov rcx, r10
    rcx = v10526;

    // 0x1423161b2: shr rcx, 0x3c
    rcx = t267;

    // 0x1423161b6: mov r11, r10
    r11 = v10526;

    // 0x1423161b9: shr r11, 0x20
    r11 = t268;

    // 0x1423161bd: shr r11, cl
    r11 = t269;

    // 0x1423161c0: xor r11, r10
    r11 = t270;

    // 0x1423161c3: imul r11, r9
    r11 = t271;

    // 0x1423161c7: xor r11, rsi
    r11 = t272;

    // 0x1423161dc: sete dl
    rdx = t273;

    // 0x1423161df: and edx, edi
    rdx = t274;

    // 0x1423161ef: mov rbx, qword ptr [rbp - 0x78]
    rbx = v9771;

    // 0x1423161f3: mov r9, rbx
    r9 = v10608;

    // 0x1423161f6: xor r9, rdi
    r9 = t275;

    // 0x1423161f9: imul r9, rdi
    r9 = t276;

    // 0x1423161fd: mov rcx, r9
    rcx = v10619;

    // 0x142316200: shr rcx, 0x3c
    rcx = t277;

    // 0x142316204: mov rsi, r9
    rsi = v10619;

    // 0x142316207: shr rsi, 0x20
    rsi = t278;

    // 0x14231620b: shr rsi, cl
    rsi = t279;

    // 0x14231620e: xor rsi, r9
    rsi = t280;

    // 0x14231621b: mov r11, rbx
    r11 = v10608;

    // 0x14231621e: xor r11, r10
    r11 = t281;

    // 0x142316221: imul r11, r10
    r11 = t282;

    // 0x142316225: mov rcx, r11
    rcx = v10666;

    // 0x142316228: shr rcx, 0x3c
    rcx = t283;

    // 0x14231622c: mov r9, r11
    r9 = v10666;

    // 0x14231622f: shr r9, 0x20
    r9 = t284;

    // 0x142316233: shr r9, cl
    r9 = t285;

    // 0x142316236: imul rsi, rdi
    rsi = t286;

    // 0x14231623a: xor r9, r11
    r9 = t287;

    // 0x14231623d: imul r9, r10
    r9 = t288;

    // 0x142316241: xor r9, rsi
    r9 = t289;

    // 0x14231624e: mov r10, rbx
    r10 = v10608;

    // 0x142316251: mov rax, rbx
    rax = v10608;

    // 0x142316254: xor r10, rdi
    r10 = t290;

    // 0x142316257: imul r10, rdi
    r10 = t291;

    // 0x14231625b: mov rcx, r10
    rcx = v10730;

    // 0x14231625e: shr rcx, 0x3c
    rcx = t292;

    // 0x142316262: mov r11, r10
    r11 = v10730;

    // 0x142316265: shr r11, 0x20
    r11 = t293;

    // 0x142316269: shr r11, cl
    r11 = t294;

    // 0x142316276: xor rcx, r9
    rcx = t295;

    // 0x142316279: mov r9, rcx
    r9 = v10761;

    // 0x142316283: xor r11, r10
    r11 = t296;

    // 0x142316286: imul r11, rdi
    r11 = t297;

    // 0x14231628a: xor r11, rsi
    r11 = t298;

    // 0x142316297: xor r10, r11
    r10 = t299;

    // 0x1423162a1: imul r8, rdx
    r8 = t300;

    // 0x1423162bd: sub rdi, r8
    rdi = t301;

    // 0x1423162c4: mov rcx, r9
    rcx = v10768;

    // 0x1423162c7: or rcx, r10
    rcx = t302;

    // 0x1423162ca: sete bl
    rbx = t303;

    // 0x1423162d7: mov r10, rax
    r10 = v10721;

    // 0x1423162da: xor r10, r9
    r10 = t304;

    // 0x1423162dd: imul r10, r9
    r10 = t305;

    // 0x1423162e1: mov rcx, r10
    rcx = v10890;

    // 0x1423162e4: shr rcx, 0x3c
    rcx = t306;

    // 0x1423162e8: mov r11, r10
    r11 = v10890;

    // 0x1423162eb: shr r11, 0x20
    r11 = t307;

    // 0x1423162ef: shr r11, cl
    r11 = t308;

    // 0x1423162f2: xor r11, r10
    r11 = t309;

    // 0x1423162f5: imul r11, r9
    r11 = t310;

    // 0x1423162fc: xor r11, rsi
    r11 = t311;

    // 0x14231630b: xor rdx, r11
    rdx = t312;

    // 0x142316315: sete cl
    rcx = t313;

    // 0x142316318: mov rdx, rcx
    rdx = v10971;

    // 0x142316325: mov r10, rax
    r10 = v10721;

    // 0x142316328: xor r10, r9
    r10 = t314;

    // 0x14231632b: imul r10, r9
    r10 = t315;

    // 0x14231632f: mov rcx, r10
    rcx = v10986;

    // 0x142316332: shr rcx, 0x3c
    rcx = t316;

    // 0x142316336: mov rbx, r10
    rbx = v10986;

    // 0x142316339: shr rbx, 0x20
    rbx = t317;

    // 0x14231633d: shr rbx, cl
    rbx = t318;

    // 0x14231634a: xor rbx, r10
    rbx = t319;

    // 0x14231634d: imul rbx, r9
    rbx = t320;

    // 0x142316351: xor rbx, rsi
    rbx = t321;

    // 0x14231635b: add rdi, r8
    rdi = v10819;

    // 0x14231635e: mov rcx, rbx
    rcx = v11046;

    // 0x142316361: sub rcx, rdi
    rcx = t322;

    // 0x14231636e: add rbx, rcx
    rbx = t323;

    // 0x142316375: add rbx, rdi
    rbx = v11064;

    // 0x142316382: mov rdx, qword ptr [rbp - 0x70]
    rdx = v9719;

    // 0x142316386: mov r8, rdx
    r8 = v11106;

    // 0x142316389: xor r8, rdi
    r8 = t324;

    // 0x14231638c: imul r8, rdi
    r8 = t325;

    // 0x142316390: mov rcx, r8
    rcx = v11117;

    // 0x142316393: shr rcx, 0x3c
    rcx = t326;

    // 0x142316397: mov rsi, r8
    rsi = v11117;

    // 0x14231639a: shr rsi, 0x20
    rsi = t327;

    // 0x14231639e: shr rsi, cl
    rsi = t328;

    // 0x1423163a1: mov r9, rdx
    r9 = v11106;

    // 0x1423163a4: mov rax, rdx
    rax = v11106;

    // 0x1423163b1: xor r9, r10
    r9 = t329;

    // 0x1423163b4: imul r9, r10
    r9 = t330;

    // 0x1423163b8: mov rcx, r9
    rcx = v11159;

    // 0x1423163bb: shr rcx, 0x3c
    rcx = t331;

    // 0x1423163bf: mov rdx, r9
    rdx = v11159;

    // 0x1423163c2: shr rdx, 0x20
    rdx = t332;

    // 0x1423163c6: shr rdx, cl
    rdx = t333;

    // 0x1423163c9: xor rsi, r8
    rsi = t334;

    // 0x1423163cc: imul rsi, rdi
    rsi = t335;

    // 0x1423163d0: xor rdx, r9
    rdx = t336;

    // 0x1423163d3: imul rdx, r10
    rdx = t337;

    // 0x1423163d7: xor rsi, rdx
    rsi = t338;

    // 0x1423163e4: xor rdi, rsi
    rdi = t339;

    // 0x1423163e7: mov rsi, rax
    rsi = v11148;

    // 0x1423163f4: xor rsi, r8
    rsi = t340;

    // 0x1423163f7: imul rsi, r8
    rsi = t341;

    // 0x1423163fb: mov rcx, rsi
    rcx = v11237;

    // 0x1423163fe: shr rcx, 0x3c
    rcx = t342;

    // 0x142316402: mov r9, rsi
    r9 = v11237;

    // 0x142316405: shr r9, 0x20
    r9 = t343;

    // 0x142316409: shr r9, cl
    r9 = t344;

    // 0x14231640c: xor r9, rsi
    r9 = t345;

    // 0x14231640f: imul r9, r8
    r9 = t346;

    // 0x142316413: xor r9, rdx
    r9 = t347;

    // 0x142316420: xor rcx, r9
    rcx = t348;

    // 0x142316426: mov r14, r12
    r14 = v10223;

    // 0x142316436: sub r12, rbx
    r12 = t349;

    // 0x142316445: or rcx, rdi
    rcx = t350;

    // 0x142316448: sete dil
    rdi = t351;

    // 0x14231644c: mov r8, rax
    r8 = v11148;

    // 0x14231644f: mov r11, rax
    r11 = v11148;

    // 0x14231645c: xor r8, r9
    r8 = t352;

    // 0x14231645f: imul r8, r9
    r8 = t353;

    // 0x142316463: mov rcx, r8
    rcx = v11353;

    // 0x142316466: shr rcx, 0x3c
    rcx = t354;

    // 0x14231646a: mov r10, r8
    r10 = v11353;

    // 0x14231646d: shr r10, 0x20
    r10 = t355;

    // 0x142316471: shr r10, cl
    r10 = t356;

    // 0x142316474: and dil, r14b
    rdi = t357;

    // 0x142316477: xor r10, r8
    r10 = t358;

    // 0x14231647a: imul r10, r9
    r10 = t359;

    // 0x14231647e: xor r10, rdx
    r10 = t360;

    // 0x142316490: sete cl
    rcx = t361;

    // 0x142316493: mov rsi, rcx
    rsi = v11424;

    // 0x142316496: mov rax, r11
    rax = v11342;

    // 0x1423164a3: xor rax, r8
    rax = t362;

    // 0x1423164a6: imul rax, r8
    rax = t363;

    // 0x1423164aa: mov rcx, rax
    rcx = v11439;

    // 0x1423164ad: shr rcx, 0x3c
    rcx = t364;

    // 0x1423164b1: mov r9, rax
    r9 = v11439;

    // 0x1423164b4: shr r9, 0x20
    r9 = t365;

    // 0x1423164b8: shr r9, cl
    r9 = t366;

    // 0x1423164c1: mov r10, rsi
    r10 = v11470;

    // 0x1423164c8: xor r9, rax
    r9 = t367;

    // 0x1423164cb: imul r9, r8
    r9 = t368;

    // 0x1423164cf: xor r9, rdx
    r9 = t369;

    // 0x1423164d9: mov rdx, r9
    rdx = v11501;

    // 0x1423164dc: sub rdx, rbx
    rdx = t370;

    // 0x1423164df: sub rdx, r12
    rdx = v11521;

    // 0x1423164ec: mov r8, r13
    r8 = v9702;

    // 0x1423164ef: xor r8, rdi
    r8 = t371;

    // 0x1423164f2: imul r8, rdi
    r8 = t372;

    // 0x1423164f6: mov rcx, r8
    rcx = v11548;

    // 0x1423164f9: shr rcx, 0x3c
    rcx = t373;

    // 0x1423164fd: mov r15, r8
    r15 = v11548;

    // 0x142316500: shr r15, 0x20
    r15 = t374;

    // 0x142316504: shr r15, cl
    r15 = t375;

    // 0x142316511: add rsi, rdx
    rsi = t376;

    // 0x142316514: xor r15, r8
    r15 = t377;

    // 0x142316517: imul r15, rdi
    r15 = t378;

    // 0x142316525: mov r8, r13
    r8 = v9702;

    // 0x142316528: xor r8, rdi
    r8 = t379;

    // 0x14231652b: imul r8, rdi
    r8 = t380;

    // 0x14231652f: mov rcx, r8
    rcx = v11609;

    // 0x142316532: shr rcx, 0x3c
    rcx = t381;

    // 0x142316536: mov rdx, r8
    rdx = v11609;

    // 0x142316539: shr rdx, 0x20
    rdx = t382;

    // 0x14231653d: shr rdx, cl
    rdx = t383;

    // 0x142316540: xor rdx, r8
    rdx = t384;

    // 0x142316543: imul rdx, rdi
    rdx = t385;

    // 0x142316547: xor rdx, r15
    rdx = t386;

    // 0x142316554: mov r8, r13
    r8 = v9702;

    // 0x142316557: xor r8, rdi
    r8 = t387;

    // 0x14231655a: imul r8, rdi
    r8 = t388;

    // 0x14231655e: mov rcx, r8
    rcx = v11667;

    // 0x142316561: shr rcx, 0x3c
    rcx = t389;

    // 0x142316565: mov r9, r8
    r9 = v11667;

    // 0x142316568: shr r9, 0x20
    r9 = t390;

    // 0x14231656c: shr r9, cl
    r9 = t391;

    // 0x142316579: xor rcx, rdx
    rcx = t392;

    // 0x14231657c: xor r9, r8
    r9 = t393;

    // 0x14231657f: imul r9, rdi
    r9 = t394;

    // 0x142316583: xor r9, r15
    r9 = t395;

    // 0x142316590: xor r8, r9
    r8 = t396;

    // 0x142316593: or r8, rcx
    r8 = t397;

    // 0x1423165a0: mov rdi, r13
    rdi = v9702;

    // 0x1423165a3: xor rdi, rdx
    rdi = t398;

    // 0x1423165a6: imul rdi, rdx
    rdi = t399;

    // 0x1423165aa: mov rcx, rdi
    rcx = v11750;

    // 0x1423165ad: shr rcx, 0x3c
    rcx = t400;

    // 0x1423165b1: mov r9, rdi
    r9 = v11750;

    // 0x1423165b4: shr r9, 0x20
    r9 = t401;

    // 0x1423165b8: shr r9, cl
    r9 = t402;

    // 0x1423165bb: xor r9, rdi
    r9 = t403;

    // 0x1423165be: imul r9, rdx
    r9 = t404;

    // 0x1423165c2: xor r9, r15
    r9 = t405;

    // 0x1423165cf: xor rcx, r9
    rcx = t406;

    // 0x1423165d6: mov r11, qword ptr [rbp - 8]
    r11 = v9886;

    // 0x1423165dd: mov r10, qword ptr [rbp - 0x20]
    r10 = v9502;

    // 0x1423165e8: add rdx, rbx
    rdx = v11096;

    // 0x1423165f5: sub rdi, rdx
    rdi = t407;

    // 0x142316607: or rcx, r8
    rcx = t408;

    // 0x14231660a: sete r9b
    r9 = t409;

    // 0x14231660e: mov r14, r9
    r14 = v11874;

    // 0x14231661b: mov rax, r13
    rax = v9702;

    // 0x14231661e: xor rax, r8
    rax = t410;

    // 0x142316621: imul rax, r8
    rax = t411;

    // 0x142316625: mov rcx, rax
    rcx = v11889;

    // 0x142316628: shr rcx, 0x3c
    rcx = t412;

    // 0x14231662c: mov r9, rax
    r9 = v11889;

    // 0x14231662f: shr r9, 0x20
    r9 = t413;

    // 0x142316633: shr r9, cl
    r9 = t414;

    // 0x14231663d: xor r9, rax
    r9 = t415;

    // 0x142316640: imul r9, r8
    r9 = t416;

    // 0x142316644: xor r9, r15
    r9 = t417;

    // 0x14231664e: sub r9, rbx
    r9 = t418;

    // 0x142316651: sub r9, r12
    r9 = v11965;

    // 0x142316654: sub r9, rsi
    r9 = v11973;

    // 0x142316657: sub r9, rdi
    r9 = v11981;

    // 0x142316664: add rax, r9
    rax = t419;

    // 0x142316667: add rdx, qword ptr [rbp - 0x88]
    rdx = t420;

    // 0x14231666e: add rdx, rdi
    rdx = v12007;

    // 0x14231667b: add rcx, rdx
    rcx = t421;

    // 0x142316682: add rcx, rax
    rcx = v12025;

    // 0x142316693: and rax, r13
    rax = t422;

    // 0x142316696: add rax, rax
    rax = t423;

    // 0x1423166a3: add rdx, r13
    rdx = t424;

    // 0x1423166a6: mov rsi, rdx
    rsi = v12075;

    // 0x1423166a9: sub rdx, rax
    rdx = t425;

    // 0x1423166b5: mov r15, qword ptr [rbp - 0x80]
    r15 = v9799;

    // 0x1423166bc: mov r14, qword ptr [rbp - 0x28]
    r14 = v9650;

    // 0x1423166c0: sub r14, r15
    r14 = v12119;

    // 0x1423166c3: mov rcx, r14
    rcx = v12121;

    // 0x1423166c6: mov r10, qword ptr [rbp - 0x60]
    r10 = v10588;

    // 0x1423166ca: imul rcx, r10
    rcx = t426;

    // 0x1423166ce: add r15, rcx
    r15 = v12133;

    // 0x1423166d1: mov r11, qword ptr [rbp - 0x48]
    r11 = v11017;

    // 0x1423166d5: mov rax, r11
    rax = v12145;

    // 0x1423166d8: mov rbx, qword ptr [rbp - 0x58]
    rbx = v10836;

    // 0x1423166dc: or rax, rbx
    rax = v12149;

    // 0x1423166df: mov r12, rax
    r12 = v12151;

    // 0x1423166f3: mov r8, r13
    r8 = v9702;

    // 0x1423166f6: and r8, rdi
    r8 = t427;

    // 0x1423166f9: and rsi, rdi
    rsi = t428;

    // 0x1423166fc: mov rax, r13
    rax = v9702;

    // 0x1423166ff: shr rax, 0x26
    rax = t429;

    // 0x142316703: mov r9, r13
    r9 = v9702;

    // 0x142316706: shr r9, 0x25
    r9 = t430;

    // 0x14231670a: and r9d, 0xf5d8f7
    r9 = t431;

    // 0x142316714: adc eax, 0
    rax = t432;

    // 0x142316717: and rdx, rdi
    rdx = t433;

    // 0x14231671d: sbb eax, r9d
    rax = t434;

    // 0x142316720: add eax, 0x27aec7b
    rax = t435;

    // 0x142316725: shl rax, 0x26
    rax = t436;

    // 0x142316729: or rax, rdx
    rax = t437;

    // 0x14231672c: mov rdx, rax
    rdx = v12272;

    // 0x14231672f: sub rdx, r15
    rdx = t438;

    // 0x142316736: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9732;

    // 0x14231673a: sub rsi, r15
    rsi = t439;

    // 0x14231673d: add r15, rdx
    r15 = v12137;

    // 0x142316740: sub rsi, rdx
    rsi = v12295;

    // 0x142316743: add rdx, rcx
    rdx = v12133;

    // 0x142316746: sub r14, rdx
    r14 = t440;

    // 0x142316749: mov rcx, rsi
    rcx = v12311;

    // 0x14231674c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v11314;

    // 0x142316754: add r15, rcx
    r15 = v12303;

    // 0x142316757: sub r14, rcx
    r14 = v12327;

    // 0x14231675a: mov r12, qword ptr [rbp - 0x50]
    r12 = v11918;

    // 0x14231675e: or r12, qword ptr [rbp - 0x68]
    r12 = v11843;

    // 0x142316762: mov rcx, r10
    rcx = v12131;

    // 0x142316765: or rcx, rbx
    rcx = v12368;

    // 0x142316768: or rcx, rsi
    rcx = v12370;

    // 0x14231676b: or rcx, r12
    rcx = v12377;

    // 0x14231676e: mov rdx, r12
    rdx = v12361;

    // 0x142316771: mov r12, qword ptr [rbp - 0x38]
    r12 = v11470;

    // 0x142316775: or rdx, r12
    rdx = v12393;

    // 0x142316778: mov r8, r14
    r8 = v12351;

    // 0x14231677f: mov rdi, rdx
    rdi = v12395;

    // 0x142316786: add r8, r15
    r8 = v12343;

    // 0x14231678d: or r12, r11
    r12 = v12145;

    // 0x142316790: or r12, rcx
    r12 = v12384;

    // 0x142316793: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9676;

    // 0x142316797: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v9758;

    // 0x14231679e: sub rcx, rdx
    rcx = t441;

    // 0x1423167a1: imul rcx, r12
    rcx = t442;

    // 0x1423167a5: add rcx, rdx
    rcx = t443;

    // 0x1423167ac: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v10953;

    // 0x1423167b3: or rdx, qword ptr [rbp - 0xb0]
    rdx = t444;

    // 0x1423167ba: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9502;

    // 0x1423167c0: sub r13, rax
    r13 = t445;

    // 0x1423167c8: or rdx, qword ptr [rbp - 0xb8]
    rdx = t446;

    // 0x1423167cf: setne dl
    rdx = t447;

    // 0x1423167d2: or dl, bl
    rdx = t448;

    // 0x1423167d4: and dl, cl
    rdx = t449;

    // 0x1423167d6: movzx r15d, dl
    r15 = t450;

    // 0x1423167da: or r15, rsi
    r15 = v12544;

    // 0x1423167dd: or r15, rdi
    r15 = v12546;

    // 0x1423167e0: imul r13, r15
    r13 = t451;

    // 0x1423167e4: add r13, rax
    r13 = t452;

    // 0x1423167eb: mov r11, qword ptr [rbp - 0x80]
    r11 = v9799;

    // 0x1423167f2: mov r14, qword ptr [rbp - 0x78]
    r14 = v9771;

    // 0x1423167f6: or eax, r14d
    rax = t453;

    // 0x1423167f9: lea r10d, [r11 + r14]
    r10 = t454;

    // 0x1423167fd: mov edi, r10d
    rdi = t454;

    // 0x142316808: mov ebx, r14d
    rbx = t455;

    // 0x14231680b: and ebx, esi
    rbx = t456;

    // 0x14231680d: and edi, esi
    rdi = t457;

    // 0x142316812: mov rax, r14
    rax = v12587;

    // 0x142316815: shr rax, 0x18
    rax = t458;

    // 0x142316819: mov r9d, eax
    r9 = t459;

    // 0x14231681c: and r9d, esi
    r9 = t460;

    // 0x14231681f: mov rcx, r11
    rcx = v12583;

    // 0x142316826: lea r13d, [rcx + rax]
    r13 = t461;

    // 0x14231682a: or eax, ecx
    rax = t462;

    // 0x14231683a: seta bl
    rbx = t463;

    // 0x14231683d: add r13d, r8d
    r13 = t461;

    // 0x142316840: mov edi, r13d
    rdi = t461;

    // 0x142316843: and edi, esi
    rdi = t464;

    // 0x142316848: sub r13d, ebx
    r13 = t465;

    // 0x14231684b: and esi, r13d
    rsi = t466;

    // 0x14231684e: shl r13, 0x18
    r13 = t467;

    // 0x142316852: or r10, r13
    r10 = v12755;

    // 0x142316855: shr r14, 0x30
    r14 = t468;

    // 0x142316860: or r13d, r14d
    r13 = t469;

    // 0x142316885: mov rdx, qword ptr [rbp - 8]
    rdx = v12037;

    // 0x142316889: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v9050;

    // 0x142316893: mov rdx, qword ptr [rbp - 0x28]
    rdx = v12421;

    // 0x14231689b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v12470;

    // 0x1423168a3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v12564;

    // 0x1423168ae: seta cl
    rcx = t470;

    // 0x1423168b1: add eax, ebx
    rax = t471;

    // 0x1423168b3: neg eax
    rax = t472;

    // 0x1423168bc: sete dl
    rdx = t473;

    // 0x1423168bf: and edx, ebx
    rdx = t474;

    // 0x1423168c1: or edx, ecx
    rdx = t475;

    // 0x1423168c3: add edx, r13d
    rdx = t476;

    // 0x1423168c6: add r11d, r14d
    r11 = t477;

    // 0x1423168c9: add r11d, r9d
    r11 = t477;

    // 0x1423168cc: sub r11d, edx
    r11 = t478;

    // 0x1423168d9: and rax, r10
    rax = t479;

    // 0x1423168dc: shl r11, 0x30
    r11 = t480;

    // 0x1423168e0: or rax, r11
    rax = t481;

    // 0x1423168e3: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v9706;

    // 0x1423168ea: sub rcx, rax
    rcx = t482;

    // 0x1423168ed: imul rcx, r12
    rcx = t483;

    // 0x1423168f1: add rcx, rax
    rcx = t484;

    // 0x142316909: mov r9, qword ptr [rbp - 0x70]
    r9 = v9719;

    // 0x14231690d: mov rcx, r9
    rcx = v13069;

    // 0x142316910: sub rcx, rax
    rcx = t485;

    // 0x14231691d: add rdx, rcx
    rdx = t486;

    // 0x142316920: imul rdx, r15
    rdx = t487;

    // 0x142316931: add rcx, rdx
    rcx = t488;

    // 0x14231693b: mov r12, rsi
    r12 = v12865;

    // 0x14231694c: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v9745;

    // 0x142316953: imul rcx, rbx
    rcx = t489;

    // 0x142316957: mov r11, qword ptr [rbp - 0xf0]
    r11 = v9784;

    // 0x14231695e: mov r15, qword ptr [rbp - 0xe0]
    r15 = v9964;

    // 0x142316965: sub r11, r15
    r11 = v13136;

    // 0x142316968: mov rdx, r11
    rdx = v13140;

    // 0x14231696b: mov r14, qword ptr [rbp - 0x60]
    r14 = v10588;

    // 0x14231696f: imul rdx, r14
    rdx = t490;

    // 0x142316973: mov r10, qword ptr [rbp - 0x100]
    r10 = v9689;

    // 0x14231697a: sub r10, r15
    r10 = v13156;

    // 0x14231697d: sub r10, rdx
    r10 = t491;

    // 0x142316980: mov rsi, qword ptr [rbp - 0x90]
    rsi = v12151;

    // 0x142316999: mov r8, rsi
    r8 = v13180;

    // 0x1423169a0: add r8, rcx
    r8 = v13132;

    // 0x1423169a3: mov ecx, r9d
    rcx = t492;

    // 0x1423169aa: imul r9, rbx
    r9 = t493;

    // 0x1423169ae: add rcx, r9
    rcx = t494;

    // 0x1423169b5: mov rax, rbx
    rax = v13130;

    // 0x1423169b8: imul rax, rdi
    rax = t495;

    // 0x1423169bc: add rcx, rsi
    rcx = v13209;

    // 0x1423169bf: add rax, rsi
    rax = v13223;

    // 0x1423169c2: mov rsi, qword ptr [rbp - 0x40]
    rsi = v11314;

    // 0x1423169ca: add r8, rcx
    r8 = v13192;

    // 0x1423169cd: sub rax, rcx
    rax = v13235;

    // 0x1423169d0: mov rdi, qword ptr [rbp - 0x10]
    rdi = v12395;

    // 0x1423169d8: add rax, r8
    rax = v13249;

    // 0x1423169e3: mov rax, r10
    rax = v13176;

    // 0x1423169e6: add rax, rdx
    rax = v13152;

    // 0x1423169e9: add r15, rax
    r15 = v13292;

    // 0x1423169ec: mov rcx, r11
    rcx = v13140;

    // 0x1423169ef: sub rcx, rax
    rcx = t496;

    // 0x1423169f2: neg rax
    rax = t497;

    // 0x1423169f9: mov r8, rsi
    r8 = v13243;

    // 0x1423169fc: add r15, rax
    r15 = v13300;

    // 0x1423169ff: sub rcx, rax
    rcx = v13310;

    // 0x142316a06: add rcx, r15
    rcx = v13332;

    // 0x142316a11: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v11046;

    // 0x142316a18: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v11501;

    // 0x142316a1f: sub rdx, rcx
    rdx = t498;

    // 0x142316a2c: add rax, rdx
    rax = t499;

    // 0x142316a2f: mov r9, qword ptr [rbp - 0x38]
    r9 = v11470;

    // 0x142316a37: add rax, rcx
    rax = v13371;

    // 0x142316a44: sub rcx, rax
    rcx = t500;

    // 0x142316a47: mov r10, qword ptr [rbp - 0x68]
    r10 = v11843;

    // 0x142316a4f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v11947;

    // 0x142316a56: sub rdx, rax
    rdx = t501;

    // 0x142316a59: sub rdx, rcx
    rdx = v13425;

    // 0x142316a5c: mov rsi, rdx
    rsi = v13433;

    // 0x142316a69: add rdx, rsi
    rdx = t502;

    // 0x142316a6c: add rax, qword ptr [rbp - 0x88]
    rax = t503;

    // 0x142316a73: add rax, rcx
    rax = v13453;

    // 0x142316a80: add rcx, rax
    rcx = t504;

    // 0x142316a83: mov r11, qword ptr [rbp - 0x50]
    r11 = v11918;

    // 0x142316a8b: add rcx, rdx
    rcx = v13471;

    // 0x142316aa0: imul rax, r14
    rax = t505;

    // 0x142316aae: imul rdx, r14
    rdx = t506;

    // 0x142316abc: add rcx, rdx
    rcx = t507;

    // 0x142316ac4: sub rdx, rcx
    rdx = v13512;

    // 0x142316ad1: add rsi, rdx
    rsi = t508;

    // 0x142316ad9: sub rdx, rsi
    rdx = v13530;

    // 0x142316ae6: add rdi, rdx
    rdi = t509;

    // 0x142316aed: sub rdx, rdi
    rdx = v13552;

    // 0x142316afa: add r8, rdx
    r8 = t510;

    // 0x142316b01: sub rdx, r8
    rdx = v13574;

    // 0x142316b0e: add r9, rdx
    r9 = t511;

    // 0x142316b15: sub rdx, r9
    rdx = v13596;

    // 0x142316b22: add r10, rdx
    r10 = t512;

    // 0x142316b29: add rax, qword ptr [rbp - 0xf8]
    rax = t513;

    // 0x142316b30: add rax, rcx
    rax = v13640;

    // 0x142316b33: add rax, rsi
    rax = v13648;

    // 0x142316b36: add rax, rdi
    rax = v13656;

    // 0x142316b39: add rax, r8
    rax = v13664;

    // 0x142316b3c: add rax, r9
    rax = v13672;

    // 0x142316b3f: add rax, r10
    rax = v13680;

    // 0x142316b4c: add rcx, rax
    rcx = t514;

    // 0x142316b4f: add rcx, qword ptr [rbp - 8]
    rcx = t515;

    // 0x142316b5a: pop rbp
    rbp = v9462;

    // 0x14045c8c6: mov rsp, r12
    rsp = v13124;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12878;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12891;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8045;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8196;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12904;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13041;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13105;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8666;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8838;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v13271;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9031;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13352;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13746;

    // 0x14014ff7b: mov rax, rcx
    rax = v13740;

    // 0x14014ff88: mov r10, rsi
    r10 = v13874;

    // 0x14014ff8b: imul r10, r8
    r10 = t516;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13882;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t517;

    // 0x14014ff96: mov rcx, r10
    rcx = v13882;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t518;

    // 0x14014ff9d: shr rbx, cl
    rbx = t519;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13796;

    // 0x14014ffa3: xor rbx, r10
    rbx = t520;

    // 0x14014ffa6: imul rbx, r8
    rbx = t521;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t522;

    // 0x14014ffad: shl rax, 0x30
    rax = t523;

    // 0x14014ffb1: or rax, r9
    rax = t524;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t525;

    // 0x14014ffc9: neg rcx
    rcx = t526;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t527;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t528;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t529;

    // 0x14014fff8: imul rdx, rbx
    rdx = t530;

    // 0x140150003: sub r9, rdx
    r9 = t531;

    // 0x140150006: mov rdx, rax
    rdx = v13938;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t532;
    *(uint8_t*)0x7fff001fee4e = t533;
    *(uint8_t*)0x7fff001fee4d = t534;
    *(uint8_t*)0x7fff001fee4c = t535;
    *(uint8_t*)0x7fff001fee4b = t536;
    *(uint8_t*)0x7fff001fee4a = t537;
    *(uint8_t*)0x7fff001fee49 = t538;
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
    *(uint8_t*)0x7fff001fee77 = t539;
    *(uint8_t*)0x7fff001fee76 = t540;
    *(uint8_t*)0x7fff001fee75 = t541;
    *(uint8_t*)0x7fff001fee74 = t542;
    *(uint8_t*)0x7fff001fee73 = t543;
    *(uint8_t*)0x7fff001fee72 = t544;
    *(uint8_t*)0x7fff001fee71 = t545;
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
    *(uint8_t*)0x7fff001fee97 = t546;
    *(uint8_t*)0x7fff001fee96 = t547;
    *(uint8_t*)0x7fff001fee95 = t548;
    *(uint8_t*)0x7fff001fee94 = t549;
    *(uint8_t*)0x7fff001fee93 = t550;
    *(uint8_t*)0x7fff001fee92 = t551;
    *(uint8_t*)0x7fff001fee91 = t552;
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
    *(uint8_t*)0x7fff001feecf = t553;
    *(uint8_t*)0x7fff001feece = t554;
    *(uint8_t*)0x7fff001feecd = t555;
    *(uint8_t*)0x7fff001feecc = t556;
    *(uint8_t*)0x7fff001feecb = t557;
    *(uint8_t*)0x7fff001feeca = t558;
    *(uint8_t*)0x7fff001feec9 = t559;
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
    *(uint8_t*)0x7fff001fee27 = t560;
    *(uint8_t*)0x7fff001fee26 = t561;
    *(uint8_t*)0x7fff001fee25 = t562;
    *(uint8_t*)0x7fff001fee24 = t563;
    *(uint8_t*)0x7fff001fee23 = t564;
    *(uint8_t*)0x7fff001fee22 = t565;
    *(uint8_t*)0x7fff001fee21 = t566;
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
    *(uint8_t*)0x7fff001fef2f = t567;
    *(uint8_t*)0x7fff001fef2e = t568;
    *(uint8_t*)0x7fff001fef2d = t569;
    *(uint8_t*)0x7fff001fef2c = t570;
    *(uint8_t*)0x7fff001fef2b = t571;
    *(uint8_t*)0x7fff001fef2a = t572;
    *(uint8_t*)0x7fff001fef29 = t573;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t574;
    *(uint8_t*)0x7fff001fef3e = t575;
    *(uint8_t*)0x7fff001fef3d = t576;
    *(uint8_t*)0x7fff001fef3c = t577;
    *(uint8_t*)0x7fff001fef3b = t578;
    *(uint8_t*)0x7fff001fef3a = t579;
    *(uint8_t*)0x7fff001fef39 = t580;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t581;
    *(uint8_t*)0x7fff001fef46 = t582;
    *(uint8_t*)0x7fff001fef45 = t583;
    *(uint8_t*)0x7fff001fef44 = t584;
    *(uint8_t*)0x7fff001fef43 = t585;
    *(uint8_t*)0x7fff001fef42 = t586;
    *(uint8_t*)0x7fff001fef41 = t587;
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
    *(uint8_t*)0x7fff001fef67 = t588;
    *(uint8_t*)0x7fff001fef66 = t589;
    *(uint8_t*)0x7fff001fef65 = t590;
    *(uint8_t*)0x7fff001fef64 = t591;
    *(uint8_t*)0x7fff001fef63 = t592;
    *(uint8_t*)0x7fff001fef62 = t593;
    *(uint8_t*)0x7fff001fef61 = t594;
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
    *(uint8_t*)0x7fff001fef97 = t595;
    *(uint8_t*)0x7fff001fef96 = t596;
    *(uint8_t*)0x7fff001fef95 = t597;
    *(uint8_t*)0x7fff001fef94 = t598;
    *(uint8_t*)0x7fff001fef93 = t599;
    *(uint8_t*)0x7fff001fef92 = t600;
    *(uint8_t*)0x7fff001fef91 = t601;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t602;
    *(uint8_t*)0x7fff001fef9e = t603;
    *(uint8_t*)0x7fff001fef9d = t604;
    *(uint8_t*)0x7fff001fef9c = t605;
    *(uint8_t*)0x7fff001fef9b = t606;
    *(uint8_t*)0x7fff001fef9a = t607;
    *(uint8_t*)0x7fff001fef99 = t608;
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
    *(uint8_t*)0x7fff001fefb7 = t609;
    *(uint8_t*)0x7fff001fefb6 = t610;
    *(uint8_t*)0x7fff001fefb5 = t611;
    *(uint8_t*)0x7fff001fefb4 = t612;
    *(uint8_t*)0x7fff001fefb3 = t613;
    *(uint8_t*)0x7fff001fefb2 = t614;
    *(uint8_t*)0x7fff001fefb1 = t615;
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

    // 0x1404279bb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428fadb7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428fadc8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14118755c: push rbp
    *(uint8_t*)0x7fff001fee37 = t588;
    *(uint8_t*)0x7fff001fee36 = t589;
    *(uint8_t*)0x7fff001fee35 = t590;
    *(uint8_t*)0x7fff001fee34 = t591;
    *(uint8_t*)0x7fff001fee33 = t592;
    *(uint8_t*)0x7fff001fee32 = t593;
    *(uint8_t*)0x7fff001fee31 = t594;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14118756b: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x141187577: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t616;
    *(uint8_t*)0x7fff001fedae = t617;
    *(uint8_t*)0x7fff001fedad = t618;
    *(uint8_t*)0x7fff001fedac = t619;
    *(uint8_t*)0x7fff001fedab = t620;
    *(uint8_t*)0x7fff001fedaa = t621;
    *(uint8_t*)0x7fff001feda9 = t622;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x141187583: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t623;
    *(uint8_t*)0x7fff001fedc6 = t624;
    *(uint8_t*)0x7fff001fedc5 = t625;
    *(uint8_t*)0x7fff001fedc4 = t626;
    *(uint8_t*)0x7fff001fedc3 = t627;
    *(uint8_t*)0x7fff001fedc2 = t628;
    *(uint8_t*)0x7fff001fedc1 = t629;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x1411875a8: cmp r8, rax
    *(bytes<0>*)<sym> = 0x3aa245e8b026c4b5;

    // 0x1411875af: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2859;

    // 0x1411875c3: cmp r8, rax
    *(bytes<0>*)<sym> = 0x3aa245e8b026c4b6;

    // 0x1411875f4: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed38 = v2923;

    // 0x14118760a: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = t630;
    *(uint8_t*)0x7fff001fed2e = t631;
    *(uint8_t*)0x7fff001fed2d = t632;
    *(uint8_t*)0x7fff001fed2c = t633;
    *(uint8_t*)0x7fff001fed2b = t634;
    *(uint8_t*)0x7fff001fed2a = t635;
    *(uint8_t*)0x7fff001fed29 = t636;
    *(uint64_t*)0x7fff001fed28 = v2956;

    // 0x141187622: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t637;
    *(uint8_t*)0x7fff001fed36 = t638;
    *(uint8_t*)0x7fff001fed35 = t639;
    *(uint8_t*)0x7fff001fed34 = t640;
    *(uint8_t*)0x7fff001fed33 = t641;
    *(uint8_t*)0x7fff001fed32 = t642;
    *(uint8_t*)0x7fff001fed31 = t643;
    *(uint64_t*)0x7fff001fed30 = v2971;

    // 0x141187631: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2984;

    // 0x141187635: mov ecx, dword ptr [r12 + 0xe8]
    *(bytes<0>*)<sym> = t644;

    // 0x14118763d: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t645;
    *(uint8_t*)0x7fff001fed16 = t646;
    *(uint8_t*)0x7fff001fed15 = t647;
    *(uint8_t*)0x7fff001fed14 = t648;
    *(uint8_t*)0x7fff001fed13 = t571;
    *(uint8_t*)0x7fff001fed12 = t572;
    *(uint8_t*)0x7fff001fed11 = t573;
    *(uint64_t*)0x7fff001fed10 = v2998;

    // 0x14118764c: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3011;

    // 0x141187658: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t649;
    *(uint8_t*)0x7fff001fed1e = t650;
    *(uint8_t*)0x7fff001fed1d = t651;
    *(uint8_t*)0x7fff001fed1c = t652;
    *(uint8_t*)0x7fff001fed1b = t653;
    *(uint8_t*)0x7fff001fed1a = t654;
    *(uint8_t*)0x7fff001fed19 = t655;
    *(uint64_t*)0x7fff001fed18 = v3024;

    // 0x141187667: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t656;
    *(uint8_t*)0x7fff001feda6 = t657;
    *(uint8_t*)0x7fff001feda5 = t658;
    *(uint8_t*)0x7fff001feda4 = t659;
    *(uint8_t*)0x7fff001feda3 = t660;
    *(uint8_t*)0x7fff001feda2 = t661;
    *(uint8_t*)0x7fff001feda1 = t662;
    *(uint64_t*)0x7fff001feda0 = v3037;

    // 0x141187676: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = t663;
    *(uint8_t*)0x7fff001fed0e = t664;
    *(uint8_t*)0x7fff001fed0d = t665;
    *(uint8_t*)0x7fff001fed0c = t666;
    *(uint8_t*)0x7fff001fed0b = t667;
    *(uint8_t*)0x7fff001fed0a = t668;
    *(uint8_t*)0x7fff001fed09 = t669;
    *(uint64_t*)0x7fff001fed08 = v3050;

    // 0x141187685: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t670;
    *(uint8_t*)0x7fff001fedbe = t671;
    *(uint8_t*)0x7fff001fedbd = t672;
    *(uint8_t*)0x7fff001fedbc = t673;
    *(uint8_t*)0x7fff001fedbb = t674;
    *(uint8_t*)0x7fff001fedba = t675;
    *(uint8_t*)0x7fff001fedb9 = t676;
    *(uint64_t*)0x7fff001fedb8 = v3063;

    // 0x141187699: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t677;
    *(uint8_t*)0x7fff001fedb6 = t678;
    *(uint8_t*)0x7fff001fedb5 = t679;
    *(uint8_t*)0x7fff001fedb4 = t680;
    *(uint8_t*)0x7fff001fedb3 = t681;
    *(uint8_t*)0x7fff001fedb2 = t682;
    *(uint8_t*)0x7fff001fedb1 = t683;
    *(uint64_t*)0x7fff001fedb0 = v3078;

    // 0x1411876a7: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001fed87 = t656;
    *(uint8_t*)0x7fff001fed86 = t657;
    *(uint8_t*)0x7fff001fed85 = t658;
    *(uint8_t*)0x7fff001fed84 = t659;
    *(uint8_t*)0x7fff001fed83 = t660;
    *(uint8_t*)0x7fff001fed82 = t661;
    *(uint8_t*)0x7fff001fed81 = t662;
    *(uint64_t*)0x7fff001fed80 = v3037;

    // 0x1411876df: mov qword ptr [rsi + rdx], r13
    *(uint8_t*)0x7fff001fed87 = t630;
    *(uint8_t*)0x7fff001fed86 = t631;
    *(uint8_t*)0x7fff001fed85 = t632;
    *(uint8_t*)0x7fff001fed84 = t633;
    *(uint8_t*)0x7fff001fed83 = t634;
    *(uint8_t*)0x7fff001fed82 = t635;
    *(uint8_t*)0x7fff001fed81 = t636;
    *(uint64_t*)0x7fff001fed80 = v2956;

    // 0x141187717: mov qword ptr [rsi + rdx], r11
    *(uint8_t*)0x7fff001fed87 = t649;
    *(uint8_t*)0x7fff001fed86 = t650;
    *(uint8_t*)0x7fff001fed85 = t651;
    *(uint8_t*)0x7fff001fed84 = t652;
    *(uint8_t*)0x7fff001fed83 = t653;
    *(uint8_t*)0x7fff001fed82 = t654;
    *(uint8_t*)0x7fff001fed81 = t655;
    *(uint64_t*)0x7fff001fed80 = v3024;

    // 0x14118774f: mov qword ptr [rsi + rdx], r9
    *(uint64_t*)0x7fff001fed80 = v2923;

    // 0x141187787: mov qword ptr [rsi + rdx], r10
    *(uint8_t*)0x7fff001fed87 = t637;
    *(uint8_t*)0x7fff001fed86 = t638;
    *(uint8_t*)0x7fff001fed85 = t639;
    *(uint8_t*)0x7fff001fed84 = t640;
    *(uint8_t*)0x7fff001fed83 = t641;
    *(uint8_t*)0x7fff001fed82 = t642;
    *(uint8_t*)0x7fff001fed81 = t643;
    *(uint64_t*)0x7fff001fed80 = v2971;

    // 0x1411877bf: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001fed87 = t684;
    *(uint8_t*)0x7fff001fed86 = t685;
    *(uint8_t*)0x7fff001fed85 = t686;
    *(uint8_t*)0x7fff001fed84 = t687;
    *(uint8_t*)0x7fff001fed83 = t688;
    *(uint8_t*)0x7fff001fed82 = t689;
    *(uint8_t*)0x7fff001fed81 = t690;
    *(uint64_t*)0x7fff001fed80 = v3076;

    // 0x1411877f7: mov qword ptr [rdx + rcx], r15
    *(uint8_t*)0x7fff001fed87 = t663;
    *(uint8_t*)0x7fff001fed86 = t664;
    *(uint8_t*)0x7fff001fed85 = t665;
    *(uint8_t*)0x7fff001fed84 = t666;
    *(uint8_t*)0x7fff001fed83 = t667;
    *(uint8_t*)0x7fff001fed82 = t668;
    *(uint8_t*)0x7fff001fed81 = t669;
    *(uint64_t*)0x7fff001fed80 = v3050;

    // 0x141187833: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fed87 = t691;
    *(uint8_t*)0x7fff001fed86 = t692;
    *(uint8_t*)0x7fff001fed85 = t693;
    *(uint8_t*)0x7fff001fed84 = t694;
    *(uint8_t*)0x7fff001fed83 = t695;
    *(uint8_t*)0x7fff001fed82 = t696;
    *(uint8_t*)0x7fff001fed81 = t697;
    *(uint64_t*)0x7fff001fed80 = v3527;

    // 0x14118785e: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v2891;

    // 0x14118786f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x141187880: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2831;

    // 0x1411878c5: mov qword ptr [rax + r15], rdx
    *(uint64_t*)0x7fff001fed80 = v3682;

    // 0x1411878e4: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3726;

    // 0x141187993: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3863;

    // 0x1411879e5: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411879f2: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4049;

    // 0x141187a1e: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x141187a43: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x141187a62: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141187a70: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141187a93: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141187a9b: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141187b14: mov qword ptr [rax + rcx], r8
    *(uint8_t*)0x7fff001fed97 = t698;
    *(uint8_t*)0x7fff001fed96 = t699;
    *(uint8_t*)0x7fff001fed95 = t700;
    *(uint8_t*)0x7fff001fed94 = t701;
    *(uint8_t*)0x7fff001fed93 = t702;
    *(uint8_t*)0x7fff001fed92 = t703;
    *(uint8_t*)0x7fff001fed91 = t704;
    *(uint64_t*)0x7fff001fed90 = v4428;

    // 0x141187b39: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4466;

    // 0x141187ba2: mov eax, dword ptr [rcx + r14]
    *(bytes<0>*)<sym> = t705;

    // 0x141187bb3: and esi, r8d
    *(bytes<0>*)<sym> = t706;

    // 0x141187bb6: shr eax, 0x17
    *(bytes<0>*)<sym> = t707;

    // 0x141187bbb: cmp dword ptr [rbp - 8], esi
    *(bytes<0>*)<sym> = t708;

    // 0x141187bc2: add eax, edi
    *(bytes<0>*)<sym> = t709;

    // 0x141187bd1: and ecx, r8d
    *(bytes<0>*)<sym> = t710;

    // 0x141187bd7: cmp dword ptr [rbp - 0x10], ecx
    *(bytes<0>*)<sym> = t711;

    // 0x141187be0: test eax, eax
    *(bytes<0>*)<sym> = v4632;

    // 0x141187be5: and ecx, edi
    *(bytes<0>*)<sym> = t712;

    // 0x141187be7: or ecx, r8d
    *(bytes<0>*)<sym> = t713;

    // 0x141187c1c: or dword ptr [rax + r14], 0x4000000
    *(uint8_t*)0x7fff001fed93 = t714;
    *(uint8_t*)0x7fff001fed92 = t715;
    *(uint8_t*)0x7fff001fed91 = t716;
    *(uint32_t*)0x7fff001fed90 = t717;

    // 0x141187c4d: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v4525;

    // 0x141187ca5: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4952;

    // 0x141187d24: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v4971;

    // 0x141187d9b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2926595762d36bdc;

    // 0x141187dea: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v5260;

    // 0x141187e55: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4392;

    // 0x141187ebc: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v5590;

    // 0x141187ef9: mov eax, r14d
    *(bytes<0>*)<sym> = t718;

    // 0x141187f02: and eax, r15d
    *(bytes<0>*)<sym> = t719;

    // 0x141187f05: add r14d, 0x7b1f91
    *(bytes<0>*)<sym> = t720;

    // 0x141187f0c: and r14d, r15d
    *(bytes<0>*)<sym> = t721;

    // 0x141187f16: mov r9d, esi
    *(bytes<0>*)<sym> = t722;

    // 0x141187f19: and r9d, r15d
    *(bytes<0>*)<sym> = t723;

    // 0x141187f1c: cmp r14d, eax
    *(bytes<0>*)<sym> = t724;

    // 0x141187f1f: adc esi, 0x14aada
    *(bytes<0>*)<sym> = t725;

    // 0x141187f25: and r15d, esi
    *(bytes<0>*)<sym> = t726;

    // 0x141187f2f: imul esi, r10d, 0x4177712
    *(bytes<0>*)<sym> = t727;

    // 0x141187f36: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = v4439;
    *(uint8_t*)0x7fff001fed76 = v4440;
    *(uint8_t*)0x7fff001fed75 = v4441;
    *(uint8_t*)0x7fff001fed74 = v4442;
    *(uint8_t*)0x7fff001fed73 = v4790;
    *(uint8_t*)0x7fff001fed72 = v4791;
    *(uint8_t*)0x7fff001fed71 = v4792;
    *(uint64_t*)0x7fff001fed70 = v5563;

    // 0x141187f3d: imul r10d, ebx, 0x7ffff40
    *(bytes<0>*)<sym> = t728;

    // 0x141187f44: add r10d, esi
    *(bytes<0>*)<sym> = t729;

    // 0x141187f4b: add ecx, r10d
    *(bytes<0>*)<sym> = t730;

    // 0x141187f56: imul esi, ebx, 0x3a8b54f
    *(bytes<0>*)<sym> = t731;

    // 0x141187f5c: add esi, r8d
    *(bytes<0>*)<sym> = t732;

    // 0x141187f5f: add esi, ecx
    *(bytes<0>*)<sym> = t733;

    // 0x141187f6b: cmp r12, rdi
    *(bytes<0>*)<sym> = t734;

    // 0x141187f72: cmp rdx, rdi
    *(bytes<0>*)<sym> = t735;

    // 0x141187f75: adc r8d, esi
    *(bytes<0>*)<sym> = t736;

    // 0x141187f78: shl r8d, 8
    *(bytes<0>*)<sym> = t737;

    // 0x141187f7c: or ecx, r8d
    *(bytes<0>*)<sym> = t738;

    // 0x141187f7f: cmp r15d, r9d
    *(bytes<0>*)<sym> = t739;

    // 0x141187f82: adc ecx, 0x28c21
    *(bytes<0>*)<sym> = t740;

    // 0x141187f9c: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t741;
    *(uint8_t*)0x7fff001fedf6 = t742;
    *(uint8_t*)0x7fff001fedf5 = t743;
    *(uint8_t*)0x7fff001fedf4 = t744;
    *(uint8_t*)0x7fff001fedf3 = t745;
    *(uint8_t*)0x7fff001fedf2 = t746;
    *(uint8_t*)0x7fff001fedf1 = t747;
    *(uint64_t*)0x7fff001fedf0 = v5931;

    // 0x1411880c8: cmp r9, rax
    *(bytes<0>*)<sym> = t748;

    // 0x1411880e2: and ecx, edx
    *(bytes<0>*)<sym> = t749;

    // 0x1411880e7: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t750;
    *(uint8_t*)0x7fff001fee16 = t751;
    *(uint8_t*)0x7fff001fee15 = t752;
    *(uint8_t*)0x7fff001fee14 = t753;
    *(uint8_t*)0x7fff001fee13 = t754;
    *(uint8_t*)0x7fff001fee12 = t755;
    *(uint8_t*)0x7fff001fee11 = t756;
    *(uint64_t*)0x7fff001fee10 = v6299;

    // 0x1411881d7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbd83b06b18e29a42;

    // 0x141188206: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v6641;

    // 0x141188214: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v6670;

    // 0x141188265: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v6771;

    // 0x1411882b6: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v6862;

    // 0x1411882cc: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6890;

    // 0x1411882e5: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t757;
    *(uint8_t*)0x7fff001fed7e = t758;
    *(uint8_t*)0x7fff001fed7d = t759;
    *(uint8_t*)0x7fff001fed7c = t760;
    *(uint8_t*)0x7fff001fed7b = t761;
    *(uint8_t*)0x7fff001fed7a = t762;
    *(uint8_t*)0x7fff001fed79 = t763;
    *(uint64_t*)0x7fff001fed78 = v6920;

    // 0x141188360: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7073;

    // 0x141188377: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7c9b7b82e39027a4;

    // 0x1411883bb: cmp r12, rax
    *(bytes<0>*)<sym> = 0x92a642c22002c8ce;

    // 0x1411883f9: mov qword ptr [r8 + rcx], r14
    *(uint8_t*)0x7fff001fed97 = t764;
    *(uint8_t*)0x7fff001fed96 = t765;
    *(uint8_t*)0x7fff001fed95 = t766;
    *(uint8_t*)0x7fff001fed94 = t767;
    *(uint8_t*)0x7fff001fed93 = t768;
    *(uint8_t*)0x7fff001fed92 = t769;
    *(uint8_t*)0x7fff001fed91 = t770;
    *(uint64_t*)0x7fff001fed90 = v7251;

    // 0x141188414: cmp r12, rax
    *(bytes<0>*)<sym> = 0xdb66181ae3ed617d;

    // 0x1411884bd: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v7350;

    // 0x1411884c7: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t771;
    *(uint8_t*)0x7fff001fedd6 = t772;
    *(uint8_t*)0x7fff001fedd5 = t773;
    *(uint8_t*)0x7fff001fedd4 = t774;
    *(uint8_t*)0x7fff001fedd3 = t775;
    *(uint8_t*)0x7fff001fedd2 = t776;
    *(uint8_t*)0x7fff001fedd1 = t777;
    *(uint64_t*)0x7fff001fedd0 = v7512;

    // 0x1411885be: mov qword ptr [r13], r9
    *(uint8_t*)0x7fff001fee47 = t778;
    *(uint8_t*)0x7fff001fee46 = t779;
    *(uint8_t*)0x7fff001fee45 = t780;
    *(uint8_t*)0x7fff001fee44 = t781;
    *(uint8_t*)0x7fff001fee43 = t782;
    *(uint8_t*)0x7fff001fee42 = t783;
    *(uint8_t*)0x7fff001fee41 = t784;
    *(uint64_t*)0x7fff001fee40 = v7520;

    // 0x1411885c2: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t785;
    *(uint8_t*)0x7fff001fee4e = t786;
    *(uint8_t*)0x7fff001fee4d = t787;
    *(uint8_t*)0x7fff001fee4c = t788;
    *(uint8_t*)0x7fff001fee4b = t789;
    *(uint8_t*)0x7fff001fee4a = t790;
    *(uint8_t*)0x7fff001fee49 = t791;
    *(uint64_t*)0x7fff001fee48 = v7841;

    // 0x1411885f3: mov qword ptr [r13 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t792;
    *(uint8_t*)0x7fff001fee76 = t793;
    *(uint8_t*)0x7fff001fee75 = t794;
    *(uint8_t*)0x7fff001fee74 = t795;
    *(uint8_t*)0x7fff001fee73 = t796;
    *(uint8_t*)0x7fff001fee72 = t797;
    *(uint8_t*)0x7fff001fee71 = t798;
    *(uint64_t*)0x7fff001fee70 = v7920;

    // 0x141188643: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v7902;

    // 0x14118864a: mov qword ptr [r13 + 0x48], r10
    *(uint8_t*)0x7fff001fee8f = t799;
    *(uint8_t*)0x7fff001fee8e = t800;
    *(uint8_t*)0x7fff001fee8d = t801;
    *(uint8_t*)0x7fff001fee8c = t802;
    *(uint8_t*)0x7fff001fee8b = t803;
    *(uint8_t*)0x7fff001fee8a = t804;
    *(uint8_t*)0x7fff001fee89 = t805;
    *(uint64_t*)0x7fff001fee88 = v8045;

    // 0x1411886db: mov qword ptr [r13 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t806;
    *(uint8_t*)0x7fff001fee96 = t807;
    *(uint8_t*)0x7fff001fee95 = t808;
    *(uint8_t*)0x7fff001fee94 = t809;
    *(uint8_t*)0x7fff001fee93 = t810;
    *(uint8_t*)0x7fff001fee92 = t811;
    *(uint8_t*)0x7fff001fee91 = t812;
    *(uint64_t*)0x7fff001fee90 = v8196;

    // 0x1411886f3: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v8227;

    // 0x1411886fe: mov qword ptr [r13 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t813;
    *(uint8_t*)0x7fff001feece = t814;
    *(uint8_t*)0x7fff001feecd = t815;
    *(uint8_t*)0x7fff001feecc = t816;
    *(uint8_t*)0x7fff001feecb = t817;
    *(uint8_t*)0x7fff001feeca = t818;
    *(uint8_t*)0x7fff001feec9 = t819;
    *(uint64_t*)0x7fff001feec8 = v8249;

    // 0x141188792: cmp rbx, r11
    *(bytes<0>*)<sym> = 0xffffffff001ff000;

    // 0x1411887e4: mov qword ptr [r13 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t820;
    *(uint8_t*)0x7fff001feeee = t821;
    *(uint8_t*)0x7fff001feeed = t822;
    *(uint8_t*)0x7fff001feeec = t823;
    *(uint8_t*)0x7fff001feeeb = t824;
    *(uint8_t*)0x7fff001feeea = t825;
    *(uint8_t*)0x7fff001feee9 = t826;
    *(uint64_t*)0x7fff001feee8 = v8512;

    // 0x141188858: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t827;
    *(uint8_t*)0x7fff001fef36 = t828;
    *(uint8_t*)0x7fff001fef35 = t829;
    *(uint8_t*)0x7fff001fef34 = t830;
    *(uint8_t*)0x7fff001fef33 = t831;
    *(uint8_t*)0x7fff001fef32 = t832;
    *(uint8_t*)0x7fff001fef31 = t833;
    *(uint64_t*)0x7fff001fef30 = v8629;

    // 0x14118887a: mov qword ptr [r13 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t834;
    *(uint8_t*)0x7fff001fef3e = t835;
    *(uint8_t*)0x7fff001fef3d = t836;
    *(uint8_t*)0x7fff001fef3c = t837;
    *(uint8_t*)0x7fff001fef3b = t838;
    *(uint8_t*)0x7fff001fef3a = t839;
    *(uint8_t*)0x7fff001fef39 = t840;
    *(uint64_t*)0x7fff001fef38 = v8666;

    // 0x14118893e: mov qword ptr [r13 + 0x100], r15
    *(uint8_t*)0x7fff001fef47 = t841;
    *(uint8_t*)0x7fff001fef46 = t842;
    *(uint8_t*)0x7fff001fef45 = t843;
    *(uint8_t*)0x7fff001fef44 = t844;
    *(uint8_t*)0x7fff001fef43 = t845;
    *(uint8_t*)0x7fff001fef42 = t846;
    *(uint8_t*)0x7fff001fef41 = t847;
    *(uint64_t*)0x7fff001fef40 = v8838;

    // 0x141188995: mov qword ptr [rcx + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t848;
    *(uint8_t*)0x7fff001fef66 = t849;
    *(uint8_t*)0x7fff001fef65 = t850;
    *(uint8_t*)0x7fff001fef64 = t851;
    *(uint8_t*)0x7fff001fef63 = t852;
    *(uint8_t*)0x7fff001fef62 = t853;
    *(uint8_t*)0x7fff001fef61 = t854;
    *(uint64_t*)0x7fff001fef60 = v8950;

    // 0x1411889ca: mov qword ptr [rcx + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t855;
    *(uint8_t*)0x7fff001fef96 = t856;
    *(uint8_t*)0x7fff001fef95 = t857;
    *(uint8_t*)0x7fff001fef94 = t858;
    *(uint8_t*)0x7fff001fef93 = t859;
    *(uint8_t*)0x7fff001fef92 = t860;
    *(uint8_t*)0x7fff001fef91 = t861;
    *(uint64_t*)0x7fff001fef90 = v9031;

    // 0x141188a8b: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t862;
    *(uint8_t*)0x7fff001fefb6 = t863;
    *(uint8_t*)0x7fff001fefb5 = t864;
    *(uint8_t*)0x7fff001fefb4 = t865;
    *(uint8_t*)0x7fff001fefb3 = t866;
    *(uint8_t*)0x7fff001fefb2 = t867;
    *(uint8_t*)0x7fff001fefb1 = t868;
    *(uint64_t*)0x7fff001fefb0 = v9232;

    // 0x141188ace: mov qword ptr [r12 + 0x198], r9
    *(uint64_t*)0x7fff001fefd8 = v9311;

    // 0x142315df0: push rbp
    *(uint8_t*)0x7fff001fee37 = t869;
    *(uint8_t*)0x7fff001fee36 = t870;
    *(uint8_t*)0x7fff001fee35 = t871;
    *(uint8_t*)0x7fff001fee34 = t872;
    *(uint8_t*)0x7fff001fee33 = t873;
    *(uint8_t*)0x7fff001fee32 = t874;
    *(uint8_t*)0x7fff001fee31 = t875;
    *(uint64_t*)0x7fff001fee30 = v9462;

    // 0x142315dff: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t876;
    *(uint8_t*)0x7fff001fedae = t877;
    *(uint8_t*)0x7fff001fedad = t878;
    *(uint8_t*)0x7fff001fedac = t879;
    *(uint8_t*)0x7fff001fedab = t880;
    *(uint8_t*)0x7fff001fedaa = t881;
    *(uint8_t*)0x7fff001feda9 = t882;
    *(uint64_t*)0x7fff001feda8 = v9489;

    // 0x142315e25: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdcc137095707704b;

    // 0x142315e39: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdcc137095707704c;

    // 0x142315ea2: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xbe61f36bbef4f07e;

    // 0x142315eaa: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t883;
    *(uint8_t*)0x7fff001fee0e = t884;
    *(uint8_t*)0x7fff001fee0d = t885;
    *(uint8_t*)0x7fff001fee0c = t886;
    *(uint8_t*)0x7fff001fee0b = t887;
    *(uint8_t*)0x7fff001fee0a = t888;
    *(uint8_t*)0x7fff001fee09 = t889;
    *(uint64_t*)0x7fff001fee08 = v9650;

    // 0x142315eb1: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v9050;

    // 0x142315ebd: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t890;
    *(uint8_t*)0x7fff001fee06 = t891;
    *(uint8_t*)0x7fff001fee05 = t892;
    *(uint8_t*)0x7fff001fee04 = t893;
    *(uint8_t*)0x7fff001fee03 = t894;
    *(uint8_t*)0x7fff001fee02 = t895;
    *(uint8_t*)0x7fff001fee01 = t896;
    *(uint64_t*)0x7fff001fee00 = v9676;

    // 0x142315ec6: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t897;
    *(uint8_t*)0x7fff001fed36 = t898;
    *(uint8_t*)0x7fff001fed35 = t899;
    *(uint8_t*)0x7fff001fed34 = t900;
    *(uint8_t*)0x7fff001fed33 = t901;
    *(uint8_t*)0x7fff001fed32 = t902;
    *(uint8_t*)0x7fff001fed31 = t903;
    *(uint64_t*)0x7fff001fed30 = v9689;

    // 0x142315ee5: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t904;
    *(uint8_t*)0x7fff001fed5e = t905;
    *(uint8_t*)0x7fff001fed5d = t906;
    *(uint8_t*)0x7fff001fed5c = t907;
    *(uint8_t*)0x7fff001fed5b = t908;
    *(uint8_t*)0x7fff001fed5a = t909;
    *(uint8_t*)0x7fff001fed59 = t910;
    *(uint64_t*)0x7fff001fed58 = v9706;

    // 0x142315ef4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t911;
    *(uint8_t*)0x7fff001fedc6 = t912;
    *(uint8_t*)0x7fff001fedc5 = t913;
    *(uint8_t*)0x7fff001fedc4 = t914;
    *(uint8_t*)0x7fff001fedc3 = t915;
    *(uint8_t*)0x7fff001fedc2 = t916;
    *(uint8_t*)0x7fff001fedc1 = t917;
    *(uint64_t*)0x7fff001fedc0 = v9719;

    // 0x142315f00: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t918;
    *(uint8_t*)0x7fff001fee26 = t919;
    *(uint8_t*)0x7fff001fee25 = t920;
    *(uint8_t*)0x7fff001fee24 = t921;
    *(uint8_t*)0x7fff001fee23 = t922;
    *(uint8_t*)0x7fff001fee22 = t923;
    *(uint8_t*)0x7fff001fee21 = t924;
    *(uint64_t*)0x7fff001fee20 = v9732;

    // 0x142315f0c: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t925;
    *(uint8_t*)0x7fff001fed4e = t926;
    *(uint8_t*)0x7fff001fed4d = t927;
    *(uint8_t*)0x7fff001fed4c = t928;
    *(uint8_t*)0x7fff001fed4b = t929;
    *(uint8_t*)0x7fff001fed4a = t930;
    *(uint8_t*)0x7fff001fed49 = t931;
    *(uint64_t*)0x7fff001fed48 = v9745;

    // 0x142315f1b: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t932;
    *(uint8_t*)0x7fff001fed66 = t933;
    *(uint8_t*)0x7fff001fed65 = t934;
    *(uint8_t*)0x7fff001fed64 = t935;
    *(uint8_t*)0x7fff001fed63 = t936;
    *(uint8_t*)0x7fff001fed62 = t937;
    *(uint8_t*)0x7fff001fed61 = t938;
    *(uint64_t*)0x7fff001fed60 = v9758;

    // 0x142315f2a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t939;
    *(uint8_t*)0x7fff001fedbe = t940;
    *(uint8_t*)0x7fff001fedbd = t941;
    *(uint8_t*)0x7fff001fedbc = t942;
    *(uint8_t*)0x7fff001fedbb = t943;
    *(uint8_t*)0x7fff001fedba = t944;
    *(uint8_t*)0x7fff001fedb9 = t945;
    *(uint64_t*)0x7fff001fedb8 = v9771;

    // 0x142315f36: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t946;
    *(uint8_t*)0x7fff001fed46 = t947;
    *(uint8_t*)0x7fff001fed45 = t948;
    *(uint8_t*)0x7fff001fed44 = t949;
    *(uint8_t*)0x7fff001fed43 = t950;
    *(uint8_t*)0x7fff001fed42 = t951;
    *(uint8_t*)0x7fff001fed41 = t952;
    *(uint64_t*)0x7fff001fed40 = v9784;

    // 0x142315f4b: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9799;

    // 0x142315f88: cmp r15, r11
    *(bytes<0>*)<sym> = 0x6f2ba955a9f4884a;

    // 0x142315f94: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v9546;

    // 0x142315fa8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v9886;

    // 0x142315fbd: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9964;

    // 0x1423160ae: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10225;

    // 0x1423161d4: cmp r11, rcx
    *(bytes<0>*)<sym> = t953;

    // 0x1423161df: and edx, edi
    *(bytes<0>*)<sym> = t954;

    // 0x1423161e1: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t955;
    *(uint8_t*)0x7fff001fedd6 = t956;
    *(uint8_t*)0x7fff001fedd5 = t957;
    *(uint8_t*)0x7fff001fedd4 = t958;
    *(uint8_t*)0x7fff001fedd3 = t959;
    *(uint8_t*)0x7fff001fedd2 = t960;
    *(uint8_t*)0x7fff001fedd1 = t961;
    *(uint64_t*)0x7fff001fedd0 = v10588;

    // 0x14231627c: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t962;
    *(uint8_t*)0x7fff001fed7e = t963;
    *(uint8_t*)0x7fff001fed7d = t964;
    *(uint8_t*)0x7fff001fed7c = t965;
    *(uint8_t*)0x7fff001fed7b = t966;
    *(uint8_t*)0x7fff001fed7a = t967;
    *(uint8_t*)0x7fff001fed79 = t968;
    *(uint64_t*)0x7fff001fed78 = v10761;

    // 0x14231629a: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t969;
    *(uint8_t*)0x7fff001fed86 = t970;
    *(uint8_t*)0x7fff001fed85 = t971;
    *(uint8_t*)0x7fff001fed84 = t972;
    *(uint8_t*)0x7fff001fed83 = t973;
    *(uint8_t*)0x7fff001fed82 = t974;
    *(uint8_t*)0x7fff001fed81 = t975;
    *(uint64_t*)0x7fff001fed80 = v10801;

    // 0x1423162a8: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x4a;
    *(uint8_t*)0x7fff001fee16 = 0xf7;
    *(uint8_t*)0x7fff001fee15 = 0x12;
    *(uint8_t*)0x7fff001fee14 = 0xaa;
    *(uint8_t*)0x7fff001fee13 = 0x2d;
    *(uint8_t*)0x7fff001fee12 = 0x7b;
    *(uint8_t*)0x7fff001fee11 = 0x4d;
    *(uint64_t*)0x7fff001fee10 = v9502;

    // 0x1423162af: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10836;

    // 0x14231630e: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t976;
    *(uint8_t*)0x7fff001fed8e = t977;
    *(uint8_t*)0x7fff001fed8d = t978;
    *(uint8_t*)0x7fff001fed8c = t979;
    *(uint8_t*)0x7fff001fed8b = t980;
    *(uint8_t*)0x7fff001fed8a = t981;
    *(uint8_t*)0x7fff001fed89 = t982;
    *(uint64_t*)0x7fff001fed88 = v10953;

    // 0x142316346: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11017;

    // 0x142316354: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t983;
    *(uint8_t*)0x7fff001fed6e = t984;
    *(uint8_t*)0x7fff001fed6d = t985;
    *(uint8_t*)0x7fff001fed6c = t986;
    *(uint8_t*)0x7fff001fed6b = t987;
    *(uint8_t*)0x7fff001fed6a = t988;
    *(uint8_t*)0x7fff001fed69 = t989;
    *(uint64_t*)0x7fff001fed68 = v11046;

    // 0x14231643d: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11314;

    // 0x14231648d: cmp r10, rax
    *(bytes<0>*)<sym> = t990;

    // 0x1423164c4: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11470;

    // 0x1423164d2: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t991;
    *(uint8_t*)0x7fff001fed76 = t992;
    *(uint8_t*)0x7fff001fed75 = t993;
    *(uint8_t*)0x7fff001fed74 = t994;
    *(uint8_t*)0x7fff001fed73 = t995;
    *(uint8_t*)0x7fff001fed72 = t996;
    *(uint8_t*)0x7fff001fed71 = t997;
    *(uint64_t*)0x7fff001fed70 = v11501;

    // 0x1423165fc: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11843;

    // 0x142316639: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11918;

    // 0x142316647: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t998;
    *(uint8_t*)0x7fff001fed9e = t999;
    *(uint8_t*)0x7fff001fed9d = t1000;
    *(uint8_t*)0x7fff001fed9c = t1001;
    *(uint8_t*)0x7fff001fed9b = t1002;
    *(uint8_t*)0x7fff001fed9a = t1003;
    *(uint8_t*)0x7fff001fed99 = t1004;
    *(uint64_t*)0x7fff001fed98 = v11947;

    // 0x142316685: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t1005;
    *(uint8_t*)0x7fff001fee2e = t1006;
    *(uint8_t*)0x7fff001fee2d = t1007;
    *(uint8_t*)0x7fff001fee2c = t1008;
    *(uint8_t*)0x7fff001fee2b = t1009;
    *(uint8_t*)0x7fff001fee2a = t1010;
    *(uint8_t*)0x7fff001fee29 = t1011;
    *(uint64_t*)0x7fff001fee28 = v12037;

    // 0x1423166e2: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v12151;

    // 0x14231670a: and r9d, 0xf5d8f7
    *(bytes<0>*)<sym> = t1012;

    // 0x142316711: cmp rsi, r8
    *(bytes<0>*)<sym> = t1013;

    // 0x142316714: adc eax, 0
    *(bytes<0>*)<sym> = t1014;

    // 0x14231671a: cmp rsi, rdx
    *(bytes<0>*)<sym> = t1015;

    // 0x14231671d: sbb eax, r9d
    *(bytes<0>*)<sym> = t1016;

    // 0x142316720: add eax, 0x27aec7b
    *(bytes<0>*)<sym> = t1017;

    // 0x142316782: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12395;

    // 0x142316789: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t1018;
    *(uint8_t*)0x7fff001fee0e = t1019;
    *(uint8_t*)0x7fff001fee0d = t1020;
    *(uint8_t*)0x7fff001fee0c = t1021;
    *(uint8_t*)0x7fff001fee0b = t1022;
    *(uint8_t*)0x7fff001fee0a = t1023;
    *(uint8_t*)0x7fff001fee09 = t1024;
    *(uint64_t*)0x7fff001fee08 = v12421;

    // 0x1423167a8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t1025;
    *(uint8_t*)0x7fff001fee06 = t1026;
    *(uint8_t*)0x7fff001fee05 = t1027;
    *(uint8_t*)0x7fff001fee04 = t1028;
    *(uint8_t*)0x7fff001fee03 = t1029;
    *(uint8_t*)0x7fff001fee02 = t1030;
    *(uint8_t*)0x7fff001fee01 = t1031;
    *(uint64_t*)0x7fff001fee00 = v12470;

    // 0x1423167d6: movzx r15d, dl
    *(bytes<0>*)<sym> = t1032;
    *(bytes<0>*)<sym> = t1033;

    // 0x1423167e7: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t1034;
    *(uint8_t*)0x7fff001fee1e = t1035;
    *(uint8_t*)0x7fff001fee1d = t1036;
    *(uint8_t*)0x7fff001fee1c = t1037;
    *(uint8_t*)0x7fff001fee1b = t1038;
    *(uint8_t*)0x7fff001fee1a = t1039;
    *(uint8_t*)0x7fff001fee19 = t1040;
    *(uint64_t*)0x7fff001fee18 = v12564;

    // 0x1423167f6: or eax, r14d
    *(bytes<0>*)<sym> = t1041;

    // 0x1423167f9: lea r10d, [r11 + r14]
    *(bytes<0>*)<sym> = t1041;

    // 0x142316808: mov ebx, r14d
    *(bytes<0>*)<sym> = t1041;

    // 0x14231680b: and ebx, esi
    *(bytes<0>*)<sym> = t1042;

    // 0x14231680d: and edi, esi
    *(bytes<0>*)<sym> = t1043;

    // 0x142316819: mov r9d, eax
    *(bytes<0>*)<sym> = t1044;

    // 0x14231681c: and r9d, esi
    *(bytes<0>*)<sym> = t1045;

    // 0x142316826: lea r13d, [rcx + rax]
    *(bytes<0>*)<sym> = t1044;

    // 0x14231682a: or eax, ecx
    *(bytes<0>*)<sym> = t1044;

    // 0x14231682f: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142316837: cmp r10d, edi
    *(bytes<0>*)<sym> = t1046;

    // 0x142316843: and edi, esi
    *(bytes<0>*)<sym> = t1047;

    // 0x142316848: sub r13d, ebx
    *(bytes<0>*)<sym> = t1048;

    // 0x14231684b: and esi, r13d
    *(bytes<0>*)<sym> = t1049;

    // 0x142316860: or r13d, r14d
    *(bytes<0>*)<sym> = t1050;

    // 0x142316865: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142316871: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142316883: cmp esi, edi
    *(bytes<0>*)<sym> = t1051;

    // 0x142316890: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001fee47 = t1052;
    *(uint8_t*)0x7fff001fee46 = t1053;
    *(uint8_t*)0x7fff001fee45 = t1054;
    *(uint8_t*)0x7fff001fee44 = t1055;
    *(uint8_t*)0x7fff001fee43 = t1056;
    *(uint8_t*)0x7fff001fee42 = t1057;
    *(uint8_t*)0x7fff001fee41 = t1058;
    *(uint64_t*)0x7fff001fee40 = v12863;

    // 0x142316897: mov qword ptr [rsi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t1059;
    *(uint8_t*)0x7fff001fee4e = t1060;
    *(uint8_t*)0x7fff001fee4d = t1061;
    *(uint8_t*)0x7fff001fee4c = t1062;
    *(uint8_t*)0x7fff001fee4b = t1063;
    *(uint8_t*)0x7fff001fee4a = t1064;
    *(uint8_t*)0x7fff001fee49 = t1065;
    *(uint64_t*)0x7fff001fee48 = v12878;

    // 0x14231689f: mov qword ptr [rsi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t1066;
    *(uint8_t*)0x7fff001fee76 = t1067;
    *(uint8_t*)0x7fff001fee75 = t1068;
    *(uint8_t*)0x7fff001fee74 = t1069;
    *(uint8_t*)0x7fff001fee73 = t1070;
    *(uint8_t*)0x7fff001fee72 = t1071;
    *(uint8_t*)0x7fff001fee71 = t1072;
    *(uint64_t*)0x7fff001fee70 = v12891;

    // 0x1423168a7: mov qword ptr [rsi + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t1073;
    *(uint8_t*)0x7fff001feece = t1074;
    *(uint8_t*)0x7fff001feecd = t1075;
    *(uint8_t*)0x7fff001feecc = t1076;
    *(uint8_t*)0x7fff001feecb = t1077;
    *(uint8_t*)0x7fff001feeca = t1078;
    *(uint8_t*)0x7fff001feec9 = t1079;
    *(uint64_t*)0x7fff001feec8 = v12904;

    // 0x1423168b1: add eax, ebx
    *(bytes<0>*)<sym> = t1080;

    // 0x1423168b3: neg eax
    *(bytes<0>*)<sym> = t1081;

    // 0x1423168b7: test eax, 0xffffff
    *(bytes<0>*)<sym> = t1082;

    // 0x1423168bf: and edx, ebx
    *(bytes<0>*)<sym> = t1083;

    // 0x1423168c1: or edx, ecx
    *(bytes<0>*)<sym> = t1084;

    // 0x1423168c3: add edx, r13d
    *(bytes<0>*)<sym> = t1085;

    // 0x1423168c6: add r11d, r14d
    *(bytes<0>*)<sym> = t1050;

    // 0x1423168cc: sub r11d, edx
    *(bytes<0>*)<sym> = t1086;

    // 0x1423168f4: mov qword ptr [rsi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t1087;
    *(uint8_t*)0x7fff001fef2e = t1088;
    *(uint8_t*)0x7fff001fef2d = t1089;
    *(uint8_t*)0x7fff001fef2c = t1090;
    *(uint8_t*)0x7fff001fef2b = t1091;
    *(uint8_t*)0x7fff001fef2a = t1092;
    *(uint8_t*)0x7fff001fef29 = t1093;
    *(uint64_t*)0x7fff001fef28 = v13041;

    // 0x142316934: mov qword ptr [rsi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t1094;
    *(uint8_t*)0x7fff001fef36 = t1095;
    *(uint8_t*)0x7fff001fef35 = t1096;
    *(uint8_t*)0x7fff001fef34 = t1097;
    *(uint8_t*)0x7fff001fef33 = t1098;
    *(uint8_t*)0x7fff001fef32 = t1099;
    *(uint8_t*)0x7fff001fef31 = t1100;
    *(uint64_t*)0x7fff001fef30 = v13105;

    // 0x1423169a3: mov ecx, r9d
    *(bytes<0>*)<sym> = t1101;

    // 0x1423169db: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t1102;
    *(uint8_t*)0x7fff001fef66 = t1103;
    *(uint8_t*)0x7fff001fef65 = t1104;
    *(uint8_t*)0x7fff001fef64 = t1105;
    *(uint8_t*)0x7fff001fef63 = t1106;
    *(uint8_t*)0x7fff001fef62 = t1107;
    *(uint8_t*)0x7fff001fef61 = t1108;
    *(uint64_t*)0x7fff001fef60 = v13271;

    // 0x142316a09: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1109;
    *(uint8_t*)0x7fff001fefb6 = t1110;
    *(uint8_t*)0x7fff001fefb5 = t1111;
    *(uint8_t*)0x7fff001fefb4 = t1112;
    *(uint8_t*)0x7fff001fefb3 = t1113;
    *(uint8_t*)0x7fff001fefb2 = t1114;
    *(uint8_t*)0x7fff001fefb1 = t1115;
    *(uint64_t*)0x7fff001fefb0 = v13352;

    // 0x142316a8e: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1116;
    *(uint8_t*)0x7fff001fefde = t1117;
    *(uint8_t*)0x7fff001fefdd = t1118;
    *(uint8_t*)0x7fff001fefdc = t1119;
    *(uint8_t*)0x7fff001fefdb = t1120;
    *(uint8_t*)0x7fff001fefda = t1121;
    *(uint8_t*)0x7fff001fefd9 = t1122;
    *(uint64_t*)0x7fff001fefd8 = v13485;

    // 0x14045c8c9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xc8;
    *(uint64_t*)0x7fff001fee38 = 0x14045c8ce;

    // 0x14045c8d6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xc8;
    *(uint64_t*)0x7fff001feff8 = 0x14045c8da;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1123;
    *(uint8_t*)0x7fff001feff6 = t1124;
    *(uint8_t*)0x7fff001feff5 = t1125;
    *(uint8_t*)0x7fff001feff4 = t1126;
    *(uint8_t*)0x7fff001feff3 = t1127;
    *(uint8_t*)0x7fff001feff2 = t1128;
    *(uint8_t*)0x7fff001feff1 = t1129;
    *(uint64_t*)0x7fff001feff0 = v13752;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1130;
    *(uint8_t*)0x7fff001fefee = t1131;
    *(uint8_t*)0x7fff001fefed = t1132;
    *(uint8_t*)0x7fff001fefec = t1133;
    *(uint8_t*)0x7fff001fefeb = t1134;
    *(uint8_t*)0x7fff001fefea = t1135;
    *(uint8_t*)0x7fff001fefe9 = t1136;
    *(uint64_t*)0x7fff001fefe8 = v13760;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1137;
    *(uint8_t*)0x7fff001fefe6 = t1138;
    *(uint8_t*)0x7fff001fefe5 = t1139;
    *(uint8_t*)0x7fff001fefe4 = t1140;
    *(uint8_t*)0x7fff001fefe3 = t1141;
    *(uint8_t*)0x7fff001fefe2 = t1142;
    *(uint8_t*)0x7fff001fefe1 = t1143;
    *(uint64_t*)0x7fff001fefe0 = v13792;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1144;
    *(uint8_t*)0x7fff001fefde = t1145;
    *(uint8_t*)0x7fff001fefdd = t1146;
    *(uint8_t*)0x7fff001fefdc = t1147;
    *(uint8_t*)0x7fff001fefdb = t1148;
    *(uint8_t*)0x7fff001fefda = t1149;
    *(uint8_t*)0x7fff001fefd9 = t1150;
    *(uint64_t*)0x7fff001fefd8 = v13790;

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
    *(uint8_t*)0x0 = t1151;
    *(uint8_t*)0x0 = t1151;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1152;
    *(uint8_t*)0x0 = t1152;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1153;
    *(uint8_t*)0x0 = t1153;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1154;
    *(uint8_t*)0x0 = t1154;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1155;
    *(uint8_t*)0x0 = t1155;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1156;
    *(uint8_t*)0x0 = t1156;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1157;
    *(uint8_t*)0x0 = t1157;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1158;
    *(uint8_t*)0x0 = t1158;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1159;
    *(uint8_t*)0x0 = t1159;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1160;
    *(uint8_t*)0x0 = t1160;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1161;
    *(uint8_t*)0x0 = t1161;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1162;
    *(uint8_t*)0x0 = t1162;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1163;
    *(uint8_t*)0x0 = t1163;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1164;
    *(uint8_t*)0x0 = t1164;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1165;
    *(uint8_t*)0x0 = t1165;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1166;
    *(uint8_t*)0x0 = t1166;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1167;
    *(uint8_t*)0x0 = t1167;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1168;
    *(uint8_t*)0x0 = t1168;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1169;
    *(uint8_t*)0x0 = t1169;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1170;
    *(uint8_t*)0x0 = t1170;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1171;
    *(uint8_t*)0x0 = t1171;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1172;
    *(uint8_t*)0x0 = t1172;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1173;
    *(uint8_t*)0x0 = t1173;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1174;
    *(uint8_t*)0x0 = t1174;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1175;
    *(uint8_t*)0x0 = t1175;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1176;
    *(uint8_t*)0x0 = t1176;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1177;
    *(uint8_t*)0x0 = t1177;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1178;
    *(uint8_t*)0x0 = t1178;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1179;
    *(uint8_t*)0x0 = t1179;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1180;
    *(uint8_t*)0x0 = t1180;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1181;
    *(uint8_t*)0x0 = t1181;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1182;
    *(uint8_t*)0x0 = t1182;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1183;
    *(uint8_t*)0x0 = t1183;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1184;
    *(uint8_t*)0x0 = t1184;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1185;
    *(uint8_t*)0x0 = t1185;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1186;
    *(uint8_t*)0x0 = t1186;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1187;
    *(uint8_t*)0x0 = t1187;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1188;
    *(uint8_t*)0x0 = t1188;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1189;
    *(uint8_t*)0x0 = t1189;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1190;
    *(uint8_t*)0x0 = t1190;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1191;
    *(uint8_t*)0x0 = t1191;
```
