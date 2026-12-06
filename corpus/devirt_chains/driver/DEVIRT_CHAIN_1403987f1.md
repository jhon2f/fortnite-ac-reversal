# Devirtualized pseudocode — chain driver_1403987f1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403987f1` |
| seed | `0xc835d38d29748a8d` |
| insns_emulated | `1066` |
| expected_insns | `854` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 945 |
| raw mem_writes | 1431 |
| stmts after lifting | 2376 |
| constant-only writes before fold | 1255 |
| constant-only writes after fold  | 1255 |
| byte-stores coalesced | 152 |
| stmts killed by DCE | 725 |
| CSE duplicate RHS avoided | 25 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feeb0
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v3253 ^ v3251)
    t2 = (v3255 * v3251)
    t3 = (v3266 >> 0x3c)
    t4 = (v3275 >> 0x20)
    t5 = (v3277 >> (zext<64>(extract<7:0>(v3268)) & 0x3f))
    t6 = (v3304 ^ v3291)
    t7 = (v3306 * v3291)
    t8 = (v3317 >> 0x3c)
    t9 = (v3326 >> 0x20)
   t10 = (v3328 >> (zext<64>(extract<7:0>(v3319)) & 0x3f))
   t11 = (v3284 ^ v3262)
   t12 = (v3342 * v3251)
   t13 = (v3335 ^ v3313)
   t14 = (v3353 * v3291)
   t15 = (v3360 ^ v3349)
   t16 = (v3371 ^ v3364)
   t17 = (v3393 ^ v3380)
   t18 = (v3395 * v3380)
   t19 = (v3406 >> 0x3c)
   t20 = (v3415 >> 0x20)
   t21 = (v3417 >> (zext<64>(extract<7:0>(v3408)) & 0x3f))
   t22 = (v3424 ^ v3402)
   t23 = (v3431 * v3380)
   t24 = (v3438 ^ v3349)
   t25 = (v3460 ^ v3442)
   t26 = (v3249 ^ v3469)
   t27 = (v3471 * v3469)
   t28 = (v3482 >> 0x3c)
   t29 = (v3491 >> 0x20)
   t30 = (v3493 >> (zext<64>(extract<7:0>(v3484)) & 0x3f))
   t31 = (v3462 | v3373)
   t32 = (v3500 ^ v3478)
   t33 = (v3514 * v3469)
   t34 = (v3521 ^ v3349)
   t35 = (v3532 ^ v3525)
   t36 = (v3534 | v3507)
   t37 = concat(0x0, ((v3561 == 1) ? 0x1 : 0x0))
   t38 = (v4553 ^ v4549)
   t39 = (v4555 * v4549)
   t40 = (v4566 >> 0x3c)
   t41 = (v4575 >> 0x20)
   t42 = (v4577 >> (zext<64>(extract<7:0>(v4568)) & 0x3f))
   t43 = (v4593 ^ v4591)
   t44 = (v4595 * v4591)
   t45 = (v4606 >> 0x3c)
   t46 = (v4615 >> 0x20)
   t47 = (v4617 >> (zext<64>(extract<7:0>(v4608)) & 0x3f))
   t48 = (v4584 ^ v4562)
   t49 = (v4631 * v4549)
   t50 = (v4624 ^ v4602)
   t51 = (v4642 * v4591)
   t52 = (v4638 ^ v4649)
   t53 = (v4660 ^ v4653)
   t54 = (v4671 ^ v4669)
   t55 = (v4673 * v4669)
   t56 = (v4684 >> 0x3c)
   t57 = (v4693 >> 0x20)
   t58 = (v4695 >> (zext<64>(extract<7:0>(v4686)) & 0x3f))
   t59 = (v4702 ^ v4680)
   t60 = (v4709 * v4669)
   t61 = (v4716 ^ v4649)
   t62 = (v4727 ^ v4720)
   t63 = (v4738 ^ v4736)
   t64 = (v4740 * v4736)
   t65 = (v4751 >> 0x3c)
   t66 = (v4760 >> 0x20)
   t67 = (v4762 >> (zext<64>(extract<7:0>(v4753)) & 0x3f))
   t68 = (v4729 | v4662)
   t69 = (v4769 ^ v4747)
   t70 = (v4783 * v4736)
   t71 = (v4790 ^ v4649)
   t72 = (v4801 ^ v4794)
   t73 = (v4803 | v4776)
   t74 = concat(0x0, ((v4853 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v4859)
   t76 = (v4882 ^ v4880)
   t77 = (v4884 * v4880)
   t78 = (v4895 >> 0x3c)
   t79 = (v4904 >> 0x20)
   t80 = (v4906 >> (zext<64>(extract<7:0>(v4897)) & 0x3f))
   t81 = (v4913 ^ v4891)
   t82 = (v4920 * v4880)
   t83 = (v4927 ^ v4649)
   t84 = (v4957 - v4949)
   t85 = (v4967 + v4959)
   t86 = (v4969 * v4867)
   t87 = (v4977 + v4949)
   t88 = (v5011 - v4981)
   t89 = concat(extract<63:8>(v4747), 0x0)
   t90 = (v5115 - v4981)
   t91 = (v5185 - v5034)
   t92 = (v5201 + v5193)
   t93 = (v5213 * v5220)
   t94 = (v5254 * v5220)
   t95 = (v5220 ^ v5271)
   t96 = (v5273 * v5271)
   t97 = (v5284 >> 0x3c)
   t98 = (v5293 >> 0x20)
   t99 = (v5295 >> (zext<64>(extract<7:0>(v5286)) & 0x3f))
  t100 = (v5302 ^ v5280)
  t101 = (v5309 * v5271)
  t102 = (v5316 ^ v3349)
  t103 = (v5333 + v4981)
  t104 = (v5164 + v5320)
  t105 = (v5320 - v4981)
  t106 = (v5362 - v5034)
  t107 = (v5386 - v5335)
  t108 = (v5423 + v5415)
  t109 = (v5335 + v5142)
  t110 = (v5449 + v5441)
  t111 = (v5484 * v4551)
  t112 = (v5490 - v5492)
  t113 = (v5502 | v4860)
  t114 = (v5494 * v5504)
  t115 = (v5511 + v5492)
  t116 = -(v5578)
  t117 = (v5600 - v5590)
  t118 = (v5669 - v5651)
  t119 = (v5671 + v5690)
  t120 = (v5692 * v5515)
  t121 = (v5725 * v5515)
  t122 = (v5515 | v5588)
  t123 = (v5641 + v5768)
  t124 = (v5781 * v5750)
  t125 = (v5798 * v5768)
  t126 = (v5800 + v5641)
  t127 = (v5804 - v5783)
  t128 = (v5826 * v3733)
  t129 = -(v5620)
  t130 = (v5690 - v5704)
  t131 = (v5900 + v5908)
  t132 = (v5910 - v5912)
  t133 = (v5937 * v5908)
  t134 = (v5939 + v5900)
  t135 = (v5943 - v5912)
  t136 = (v5951 - v5922)
  t137 = -(v5733)
  t138 = (v5996 + v5988)
  t139 = (v5988 - v6006)
  t140 = (v6040 + v6021)
  t141 = (v6076 - v5517)
  t142 = (v6091 + v6083)
  t143 = (v6107 - v5517)
  t144 = (v6114 - v6101)
  t145 = (v6130 + v6122)
  t146 = (v5486 - v5517)
  t147 = (v5517 + v6101)
  t148 = (v6140 - v6101)
  t149 = (v5632 + v6255)
  t150 = (v6240 - v6257)
  t151 = (v6265 + v6222)
  t152 = (v6289 + v6281)
  t153 = (v6299 * v3707)
  t154 = (v6301 + v5641)
  t155 = (v6305 - v6255)
  t156 = (v6357 + v6349)
  t157 = (v6434 * v6436)
  t158 = (v6438 + v5222)
  t159 = (v6436 * v6450)
  t160 = (v6452 + v5256)
  t161 = (v3761 + v5620)
  t162 = (v6603 * v6614)
  t163 = (v6645 - v2893)
  t164 = (v6655 + v6647)
  t165 = (v6701 + v2913)
  t166 = (v6724 + v5651)
  t167 = (v6734 - v6726)
  t168 = (v6736 + v6667)
  t169 = (v6744 - v6752)
  t170 = (v6770 + v6762)
  t171 = (v5900 + v5671)
  t172 = (v6780 - v6752)
  t173 = (v6726 + v6752)
  t174 = (v6840 + v6832)
  t175 = (v6885 + v6877)
  t176 = (v6938 + v4931)
  t177 = (v6940 * v4860)
  t178 = (v6966 + v6948)
  t179 = (v7011 + v7003)
  t180 = (v7035 + v7033)
  t181 = (v7049 + v5733)
  t182 = (v7057 + v6006)
  t183 = (v7097 + v7089)
  t184 = (v7099 + v5465)
  t185 = (v7257 * v7255)
  t186 = (v7263 >> 0x20)
  t187 = (v7272 >> 0x3c)
  t188 = (v7265 >> (zext<64>(extract<7:0>(v7274)) & 0x3f))
  t189 = (v7281 ^ v7259)
  t190 = (v7288 * v7255)
  t191 = (v7295 ^ v7253)
  t192 = concat(extract<63:8>(v7193), 0x0)
  t193 = (v7310 * v7299)
  t194 = (v7316 ^ v7253)
  t195 = (v7318 ^ v7312)
  t196 = (v7332 * v7299)
  t197 = (v7338 - v7334)
  t198 = (v7468 * v7466)
  t199 = (v7474 >> 0x20)
  t200 = (v7483 >> 0x3c)
  t201 = (v7476 >> (zext<64>(extract<7:0>(v7485)) & 0x3f))
  t202 = (v7492 ^ v7470)
  t203 = (v7501 * v7466)
  t204 = (v7508 ^ v7464)
  t205 = (v7499 * v7512)
  t206 = -(v7519)
  t207 = zext<?>(v7535)
  t208 = zext<?>(v7542)
  t209 = (v7559 * v7512)
  t210 = -(v7561)
  t211 = (v7577 * v7512)
  t212 = -(v7579)
  t213 = (v7595 * v7512)
  t214 = (v7601 ^ v7464)
  t215 = (v7603 ^ v7597)
  t216 = (v7633 * v7512)
  t217 = (v7639 - v7635)
  t218 = (v7723 * v7721)
  t219 = (v7729 >> 0x20)
  t220 = (v7738 >> 0x3c)
  t221 = (v7731 >> (zext<64>(extract<7:0>(v7740)) & 0x3f))
  t222 = (v7747 ^ v7725)
  t223 = (v7756 * v7721)
  t224 = (v7763 ^ v7717)
  t225 = (v7788 * v7767)
  t226 = -(v7790)
  t227 = (v7806 * v7767)
  t228 = (v7812 ^ v7717)
  t229 = (v7814 ^ v7808)
  t230 = (v7828 * v7767)
  t231 = (v7834 - v7830)
  t232 = (v7900 * v7898)
  t233 = (v7906 >> 0x20)
  t234 = (v7915 >> 0x3c)
  t235 = (v7908 >> (zext<64>(extract<7:0>(v7917)) & 0x3f))
  t236 = (v7924 ^ v7902)
  t237 = (v7931 * v7898)
  t238 = (v7938 ^ v7896)
  t239 = (v7949 * v7942)
  t240 = (v7955 ^ v7951)
  t241 = (v7964 * v7942)
  t242 = (v7970 ^ v7966)
  t243 = (v7979 * v7942)
  t244 = (v7985 ^ v7981)
  t245 = extract<63:56>(v2048)
  t246 = extract<55:48>(v2048)
  t247 = extract<47:40>(v2048)
  t248 = extract<39:32>(v2048)
  t249 = extract<31:24>(v2048)
  t250 = extract<23:16>(v2048)
  t251 = extract<15:8>(v2048)
  t252 = extract<63:56>(v2050)
  t253 = extract<55:48>(v2050)
  t254 = extract<47:40>(v2050)
  t255 = extract<39:32>(v2050)
  t256 = extract<31:24>(v2050)
  t257 = extract<23:16>(v2050)
  t258 = extract<15:8>(v2050)
  t259 = extract<63:56>(v2054)
  t260 = extract<55:48>(v2054)
  t261 = extract<47:40>(v2054)
  t262 = extract<39:32>(v2054)
  t263 = extract<31:24>(v2054)
  t264 = extract<23:16>(v2054)
  t265 = extract<15:8>(v2054)
  t266 = extract<63:56>(v2058)
  t267 = extract<55:48>(v2058)
  t268 = extract<47:40>(v2058)
  t269 = extract<39:32>(v2058)
  t270 = extract<31:24>(v2058)
  t271 = extract<23:16>(v2058)
  t272 = extract<15:8>(v2058)
  t273 = extract<63:56>(v2056)
  t274 = extract<55:48>(v2056)
  t275 = extract<47:40>(v2056)
  t276 = extract<39:32>(v2056)
  t277 = extract<31:24>(v2056)
  t278 = extract<23:16>(v2056)
  t279 = extract<15:8>(v2056)
  t280 = extract<63:56>(v2051)
  t281 = extract<55:48>(v2051)
  t282 = extract<47:40>(v2051)
  t283 = extract<39:32>(v2051)
  t284 = extract<31:24>(v2051)
  t285 = extract<23:16>(v2051)
  t286 = extract<15:8>(v2051)
  t287 = extract<63:56>(v2053)
  t288 = extract<55:48>(v2053)
  t289 = extract<47:40>(v2053)
  t290 = extract<39:32>(v2053)
  t291 = extract<31:24>(v2053)
  t292 = extract<23:16>(v2053)
  t293 = extract<15:8>(v2053)
  t294 = extract<63:56>(v2055)
  t295 = extract<55:48>(v2055)
  t296 = extract<47:40>(v2055)
  t297 = extract<39:32>(v2055)
  t298 = extract<31:24>(v2055)
  t299 = extract<23:16>(v2055)
  t300 = extract<15:8>(v2055)
  t301 = extract<63:56>(v2057)
  t302 = extract<55:48>(v2057)
  t303 = extract<47:40>(v2057)
  t304 = extract<39:32>(v2057)
  t305 = extract<31:24>(v2057)
  t306 = extract<23:16>(v2057)
  t307 = extract<15:8>(v2057)
  t308 = extract<63:56>(v2403)
  t309 = extract<55:48>(v2403)
  t310 = extract<47:40>(v2403)
  t311 = extract<39:32>(v2403)
  t312 = extract<31:24>(v2403)
  t313 = extract<23:16>(v2403)
  t314 = extract<15:8>(v2403)
  t315 = extract<63:56>(v2059)
  t316 = extract<55:48>(v2059)
  t317 = extract<47:40>(v2059)
  t318 = extract<39:32>(v2059)
  t319 = extract<31:24>(v2059)
  t320 = extract<23:16>(v2059)
  t321 = extract<15:8>(v2059)
  t322 = extract<63:56>(v2049)
  t323 = extract<55:48>(v2049)
  t324 = extract<47:40>(v2049)
  t325 = extract<39:32>(v2049)
  t326 = extract<31:24>(v2049)
  t327 = extract<23:16>(v2049)
  t328 = extract<15:8>(v2049)
  t329 = extract<63:56>(v3249)
  t330 = extract<55:48>(v3249)
  t331 = extract<47:40>(v3249)
  t332 = extract<39:32>(v3249)
  t333 = extract<31:24>(v3249)
  t334 = extract<23:16>(v3249)
  t335 = extract<15:8>(v3249)
  t336 = extract<63:56>(v3349)
  t337 = extract<55:48>(v3349)
  t338 = extract<47:40>(v3349)
  t339 = extract<39:32>(v3349)
  t340 = extract<31:24>(v3349)
  t341 = extract<23:16>(v3349)
  t342 = extract<15:8>(v3349)
  t343 = extract<63:56>(v3694)
  t344 = extract<55:48>(v3694)
  t345 = extract<47:40>(v3694)
  t346 = extract<39:32>(v3694)
  t347 = extract<31:24>(v3694)
  t348 = extract<23:16>(v3694)
  t349 = extract<15:8>(v3694)
  t350 = extract<63:56>(v3707)
  t351 = extract<55:48>(v3707)
  t352 = extract<47:40>(v3707)
  t353 = extract<39:32>(v3707)
  t354 = extract<31:24>(v3707)
  t355 = extract<23:16>(v3707)
  t356 = extract<15:8>(v3707)
  t357 = extract<63:56>(v3733)
  t358 = extract<55:48>(v3733)
  t359 = extract<47:40>(v3733)
  t360 = extract<39:32>(v3733)
  t361 = extract<31:24>(v3733)
  t362 = extract<23:16>(v3733)
  t363 = extract<15:8>(v3733)
  t364 = extract<63:56>(v3761)
  t365 = extract<55:48>(v3761)
  t366 = extract<47:40>(v3761)
  t367 = extract<39:32>(v3761)
  t368 = extract<31:24>(v3761)
  t369 = extract<23:16>(v3761)
  t370 = extract<15:8>(v3761)
  t371 = extract<63:56>(v3787)
  t372 = extract<55:48>(v3787)
  t373 = extract<47:40>(v3787)
  t374 = extract<39:32>(v3787)
  t375 = extract<31:24>(v3787)
  t376 = extract<23:16>(v3787)
  t377 = extract<15:8>(v3787)
  t378 = extract<63:56>(v3800)
  t379 = extract<55:48>(v3800)
  t380 = extract<47:40>(v3800)
  t381 = extract<39:32>(v3800)
  t382 = extract<31:24>(v3800)
  t383 = extract<23:16>(v3800)
  t384 = extract<15:8>(v3800)
  t385 = extract<63:56>(v3813)
  t386 = extract<55:48>(v3813)
  t387 = extract<47:40>(v3813)
  t388 = extract<39:32>(v3813)
  t389 = extract<31:24>(v3813)
  t390 = extract<23:16>(v3813)
  t391 = extract<15:8>(v3813)
  t392 = (extract<31:0>(v4857) & 0x1)
  t393 = extract<63:56>(v4860)
  t394 = extract<55:48>(v4860)
  t395 = extract<47:40>(v4860)
  t396 = extract<39:32>(v4860)
  t397 = extract<31:24>(v4859)
  t398 = extract<23:16>(v4859)
  t399 = extract<15:8>(v4859)
  t400 = extract<63:56>(v4931)
  t401 = extract<55:48>(v4931)
  t402 = extract<47:40>(v4931)
  t403 = extract<39:32>(v4931)
  t404 = extract<31:24>(v4931)
  t405 = extract<23:16>(v4931)
  t406 = extract<15:8>(v4931)
  t407 = extract<63:56>(v5222)
  t408 = extract<55:48>(v5222)
  t409 = extract<47:40>(v5222)
  t410 = extract<39:32>(v5222)
  t411 = extract<31:24>(v5222)
  t412 = extract<23:16>(v5222)
  t413 = extract<15:8>(v5222)
  t414 = extract<63:56>(v5239)
  t415 = extract<55:48>(v5239)
  t416 = extract<47:40>(v5239)
  t417 = extract<39:32>(v5239)
  t418 = extract<31:24>(v5239)
  t419 = extract<23:16>(v5239)
  t420 = extract<15:8>(v5239)
  t421 = extract<63:56>(v5256)
  t422 = extract<55:48>(v5256)
  t423 = extract<47:40>(v5256)
  t424 = extract<39:32>(v5256)
  t425 = extract<31:24>(v5256)
  t426 = extract<23:16>(v5256)
  t427 = extract<15:8>(v5256)
  t428 = extract<63:56>(v5343)
  t429 = extract<55:48>(v5343)
  t430 = extract<47:40>(v5343)
  t431 = extract<39:32>(v5343)
  t432 = extract<31:24>(v5343)
  t433 = extract<23:16>(v5343)
  t434 = extract<15:8>(v5343)
  t435 = extract<63:56>(v5465)
  t436 = extract<55:48>(v5465)
  t437 = extract<47:40>(v5465)
  t438 = extract<39:32>(v5465)
  t439 = extract<31:24>(v5465)
  t440 = extract<23:16>(v5465)
  t441 = extract<15:8>(v5465)
  t442 = extract<63:56>(v5671)
  t443 = extract<55:48>(v5671)
  t444 = extract<47:40>(v5671)
  t445 = extract<39:32>(v5671)
  t446 = extract<31:24>(v5671)
  t447 = extract<23:16>(v5671)
  t448 = extract<15:8>(v5671)
  t449 = extract<63:56>(v5700)
  t450 = extract<55:48>(v5700)
  t451 = extract<47:40>(v5700)
  t452 = extract<39:32>(v5700)
  t453 = extract<31:24>(v5700)
  t454 = extract<23:16>(v5700)
  t455 = extract<15:8>(v5700)
  t456 = extract<63:56>(v5733)
  t457 = extract<55:48>(v5733)
  t458 = extract<47:40>(v5733)
  t459 = extract<39:32>(v5733)
  t460 = extract<31:24>(v5733)
  t461 = extract<23:16>(v5733)
  t462 = extract<15:8>(v5733)
  t463 = extract<63:56>(v5750)
  t464 = extract<55:48>(v5750)
  t465 = extract<47:40>(v5750)
  t466 = extract<39:32>(v5750)
  t467 = extract<31:24>(v5750)
  t468 = extract<23:16>(v5750)
  t469 = extract<15:8>(v5750)
  t470 = extract<63:56>(v5783)
  t471 = extract<55:48>(v5783)
  t472 = extract<47:40>(v5783)
  t473 = extract<39:32>(v5783)
  t474 = extract<31:24>(v5783)
  t475 = extract<23:16>(v5783)
  t476 = extract<15:8>(v5783)
  t477 = extract<63:56>((v3761 + v5620))
  t478 = extract<55:48>((v3761 + v5620))
  t479 = extract<47:40>((v3761 + v5620))
  t480 = extract<39:32>((v3761 + v5620))
  t481 = extract<31:24>((v3761 + v5620))
  t482 = extract<23:16>((v3761 + v5620))
  t483 = extract<15:8>((v3761 + v5620))
  t484 = extract<63:56>(v5922)
  t485 = extract<55:48>(v5922)
  t486 = extract<47:40>(v5922)
  t487 = extract<39:32>(v5922)
  t488 = extract<31:24>(v5922)
  t489 = extract<23:16>(v5922)
  t490 = extract<15:8>(v5922)
  t491 = extract<63:56>(v6006)
  t492 = extract<55:48>(v6006)
  t493 = extract<47:40>(v6006)
  t494 = extract<39:32>(v6006)
  t495 = extract<31:24>(v6006)
  t496 = extract<23:16>(v6006)
  t497 = extract<15:8>(v6006)
  t498 = extract<63:56>(v6021)
  t499 = extract<55:48>(v6021)
  t500 = extract<47:40>(v6021)
  t501 = extract<39:32>(v6021)
  t502 = extract<31:24>(v6021)
  t503 = extract<23:16>(v6021)
  t504 = extract<15:8>(v6021)
  t505 = extract<63:56>(v6194)
  t506 = extract<55:48>(v6194)
  t507 = extract<47:40>(v6194)
  t508 = extract<39:32>(v6194)
  t509 = extract<31:24>(v6194)
  t510 = extract<23:16>(v6194)
  t511 = extract<15:8>(v6194)
  t512 = extract<63:56>(v6184)
  t513 = extract<55:48>(v6184)
  t514 = extract<47:40>(v6184)
  t515 = extract<39:32>(v6184)
  t516 = extract<31:24>(v6184)
  t517 = extract<23:16>(v6184)
  t518 = extract<15:8>(v6184)
  t519 = extract<63:56>(v6373)
  t520 = extract<55:48>(v6373)
  t521 = extract<47:40>(v6373)
  t522 = extract<39:32>(v6373)
  t523 = extract<31:24>(v6373)
  t524 = extract<23:16>(v6373)
  t525 = extract<15:8>(v6373)
  t526 = extract<63:56>(v6394)
  t527 = extract<55:48>(v6394)
  t528 = extract<47:40>(v6394)
  t529 = extract<39:32>(v6394)
  t530 = extract<31:24>(v6394)
  t531 = extract<23:16>(v6394)
  t532 = extract<15:8>(v6394)
  t533 = extract<63:56>(v6468)
  t534 = extract<55:48>(v6468)
  t535 = extract<47:40>(v6468)
  t536 = extract<39:32>(v6468)
  t537 = extract<31:24>(v6468)
  t538 = extract<23:16>(v6468)
  t539 = extract<15:8>(v6468)
  t540 = extract<63:56>(v6513)
  t541 = extract<55:48>(v6513)
  t542 = extract<47:40>(v6513)
  t543 = extract<39:32>(v6513)
  t544 = extract<31:24>(v6513)
  t545 = extract<23:16>(v6513)
  t546 = extract<15:8>(v6513)
  t547 = extract<63:56>(v6626)
  t548 = extract<55:48>(v6626)
  t549 = extract<47:40>(v6626)
  t550 = extract<39:32>(v6626)
  t551 = extract<31:24>(v6626)
  t552 = extract<23:16>(v6626)
  t553 = extract<15:8>(v6626)
  t554 = extract<63:56>(v6705)
  t555 = extract<55:48>(v6705)
  t556 = extract<47:40>(v6705)
  t557 = extract<39:32>(v6705)
  t558 = extract<31:24>(v6705)
  t559 = extract<23:16>(v6705)
  t560 = extract<15:8>(v6705)
  t561 = extract<63:56>(v6854)
  t562 = extract<55:48>(v6854)
  t563 = extract<47:40>(v6854)
  t564 = extract<39:32>(v6854)
  t565 = extract<31:24>(v6854)
  t566 = extract<23:16>(v6854)
  t567 = extract<15:8>(v6854)
  t568 = extract<63:56>(v6974)
  t569 = extract<55:48>(v6974)
  t570 = extract<47:40>(v6974)
  t571 = extract<39:32>(v6974)
  t572 = extract<31:24>(v6974)
  t573 = extract<23:16>(v6974)
  t574 = extract<15:8>(v6974)
  t575 = extract<63:56>(v7163)
  t576 = extract<55:48>(v7163)
  t577 = extract<47:40>(v7163)
  t578 = extract<39:32>(v7163)
  t579 = extract<31:24>(v7163)
  t580 = extract<23:16>(v7163)
  t581 = extract<15:8>(v7163)
  t582 = extract<63:56>(v7193)
  t583 = extract<55:48>(v7193)
  t584 = extract<47:40>(v7193)
  t585 = extract<39:32>(v7193)
  t586 = extract<31:24>(v7193)
  t587 = extract<23:16>(v7193)
  t588 = extract<15:8>(v7193)
  t589 = extract<63:56>(v7179)
  t590 = extract<55:48>(v7179)
  t591 = extract<47:40>(v7179)
  t592 = extract<39:32>(v7179)
  t593 = extract<31:24>(v7179)
  t594 = extract<23:16>(v7179)
  t595 = extract<15:8>(v7179)
  t596 = extract<63:56>(v7155)
  t597 = extract<55:48>(v7155)
  t598 = extract<47:40>(v7155)
  t599 = extract<39:32>(v7155)
  t600 = extract<31:24>(v7155)
  t601 = extract<23:16>(v7155)
  t602 = extract<15:8>(v7155)
  t603 = extract<63:56>(v7177)
  t604 = extract<55:48>(v7177)
  t605 = extract<47:40>(v7177)
  t606 = extract<39:32>(v7177)
  t607 = extract<31:24>(v7177)
  t608 = extract<23:16>(v7177)
  t609 = extract<15:8>(v7177)
  t610 = extract<63:56>(v7195)
  t611 = extract<55:48>(v7195)
  t612 = extract<47:40>(v7195)
  t613 = extract<39:32>(v7195)
  t614 = extract<31:24>(v7195)
  t615 = extract<23:16>(v7195)
  t616 = extract<15:8>(v7195)
  t617 = extract<63:56>(v7185)
  t618 = extract<55:48>(v7185)
  t619 = extract<47:40>(v7185)
  t620 = extract<39:32>(v7185)
  t621 = extract<31:24>(v7185)
  t622 = extract<23:16>(v7185)
  t623 = extract<15:8>(v7185)
  t624 = (extract<31:0>(v7512) * 0xcdddc476)
  t625 = (v7535 ^ 0xffffffff)
  t626 = (v7542 - 0xe2eaae55)
  t627 = extract<63:56>(v7525)
  t628 = extract<55:48>(v7525)
  t629 = extract<47:40>(v7525)
  t630 = extract<39:32>(v7525)
  t631 = extract<31:24>(v7525)
  t632 = extract<23:16>(v7525)
  t633 = extract<15:8>(v7525)
  t634 = extract<63:56>(v7464)
  t635 = extract<55:48>(v7464)
  t636 = extract<47:40>(v7464)
  t637 = extract<39:32>(v7464)
  t638 = extract<31:24>(v7464)
  t639 = extract<23:16>(v7464)
  t640 = extract<15:8>(v7464)
  t641 = extract<63:56>(v7536)
  t642 = extract<55:48>(v7536)
  t643 = extract<47:40>(v7536)
  t644 = extract<39:32>(v7536)
  t645 = extract<31:24>(v7535)
  t646 = extract<23:16>(v7535)
  t647 = extract<15:8>(v7535)
  t648 = extract<63:56>(v7717)
  t649 = extract<55:48>(v7717)
  t650 = extract<47:40>(v7717)
  t651 = extract<39:32>(v7717)
  t652 = extract<31:24>(v7717)
  t653 = extract<23:16>(v7717)
  t654 = extract<15:8>(v7717)
  t655 = extract<63:56>(v7767)
  t656 = extract<55:48>(v7767)
  t657 = extract<47:40>(v7767)
  t658 = extract<39:32>(v7767)
  t659 = extract<31:24>(v7767)
  t660 = extract<23:16>(v7767)
  t661 = extract<15:8>(v7767)
  t662 = (v7972 & v7957)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141aa8192: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142bb70fa: mov rbp, rsp
    rbp = v2770;

    // 0x142bb7104: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x142bb710c: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x142bb7137: mov rdi, rax
    rdi = v2827;

    // 0x142bb71be: mov r9, rdx
    r9 = v2792;

    // 0x142bb71c1: xor r9, rdi
    r9 = v2944;

    // 0x142bb71c8: mov rcx, r9
    rcx = v2955;

    // 0x142bb71cf: mov rax, r9
    rax = v2955;

    // 0x142bb71e3: mov r11, rdx
    r11 = v2792;

    // 0x142bb71e6: xor r11, r10
    r11 = v2984;

    // 0x142bb71ed: mov rcx, r11
    rcx = v2995;

    // 0x142bb71f4: mov r14, r11
    r14 = v2995;

    // 0x142bb722e: mov r10, rdx
    r10 = v2792;

    // 0x142bb7231: xor r10, r9
    r10 = v3073;

    // 0x142bb7238: mov rcx, r10
    rcx = v3095;

    // 0x142bb723f: mov r11, r10
    r11 = v3095;

    // 0x142bb726e: mov r10, rdx
    r10 = v2792;

    // 0x142bb7271: xor r10, r9
    r10 = v3162;

    // 0x142bb7278: mov rcx, r10
    rcx = v3173;

    // 0x142bb727f: mov r11, r10
    r11 = v3173;

    // 0x142bb72a9: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x142bb72bb: mov r11, rdx
    r11 = v3249;

    // 0x142bb72be: xor r11, r10
    r11 = t1;

    // 0x142bb72c1: imul r11, r10
    r11 = t2;

    // 0x142bb72c5: mov rcx, r11
    rcx = v3262;

    // 0x142bb72c8: shr rcx, 0x3c
    rcx = t3;

    // 0x142bb72cc: mov rax, r11
    rax = v3262;

    // 0x142bb72cf: shr rax, 0x20
    rax = t4;

    // 0x142bb72d3: shr rax, cl
    rax = t5;

    // 0x142bb72e7: mov r12, rdx
    r12 = v3249;

    // 0x142bb72ea: xor r12, r14
    r12 = t6;

    // 0x142bb72ed: imul r12, r14
    r12 = t7;

    // 0x142bb72f1: mov rcx, r12
    rcx = v3313;

    // 0x142bb72f4: shr rcx, 0x3c
    rcx = t8;

    // 0x142bb72f8: mov r13, r12
    r13 = v3313;

    // 0x142bb72fb: shr r13, 0x20
    r13 = t9;

    // 0x142bb72ff: shr r13, cl
    r13 = t10;

    // 0x142bb7302: xor rax, r11
    rax = t11;

    // 0x142bb7305: imul rax, r10
    rax = t12;

    // 0x142bb7309: xor r13, r12
    r13 = t13;

    // 0x142bb730c: imul r13, r14
    r13 = t14;

    // 0x142bb7310: xor r13, rax
    r13 = t15;

    // 0x142bb731d: xor r10, r13
    r10 = t16;

    // 0x142bb732e: mov r14, rdx
    r14 = v3249;

    // 0x142bb7331: xor r14, r11
    r14 = t17;

    // 0x142bb7334: imul r14, r11
    r14 = t18;

    // 0x142bb7338: mov rcx, r14
    rcx = v3402;

    // 0x142bb733b: shr rcx, 0x3c
    rcx = t19;

    // 0x142bb733f: mov r12, r14
    r12 = v3402;

    // 0x142bb7342: shr r12, 0x20
    r12 = t20;

    // 0x142bb7346: shr r12, cl
    r12 = t21;

    // 0x142bb7349: xor r12, r14
    r12 = t22;

    // 0x142bb734c: imul r12, r11
    r12 = t23;

    // 0x142bb7350: xor r12, rax
    r12 = t24;

    // 0x142bb7361: xor r11, r12
    r11 = t25;

    // 0x142bb736e: xor rdx, r14
    rdx = t26;

    // 0x142bb7371: imul rdx, r14
    rdx = t27;

    // 0x142bb7375: mov rcx, rdx
    rcx = v3478;

    // 0x142bb7378: shr rcx, 0x3c
    rcx = t28;

    // 0x142bb737c: mov r13, rdx
    r13 = v3478;

    // 0x142bb737f: shr r13, 0x20
    r13 = t29;

    // 0x142bb7383: shr r13, cl
    r13 = t30;

    // 0x142bb7386: or r11, r10
    r11 = t31;

    // 0x142bb7389: xor r13, rdx
    r13 = t32;

    // 0x142bb738c: imul r13, r14
    r13 = t33;

    // 0x142bb7390: xor r13, rax
    r13 = t34;

    // 0x142bb739d: xor rcx, r13
    rcx = t35;

    // 0x142bb73a0: mov r12, qword ptr [rbp - 0x38]
    r12 = v2827;

    // 0x142bb73ac: or rcx, r11
    rcx = t36;

    // 0x142bb73b4: sete cl
    rcx = t37;

    // 0x142bb73c2: mov rdx, rcx
    rdx = v3585;

    // 0x142bb73e0: or rcx, rdx
    rcx = v3628;

    // 0x142bb73ed: imul rdi, rcx
    rdi = v3648;

    // 0x142bb73fe: mov rax, qword ptr [rbp - 0xc0]
    rax = v2673;

    // 0x142bb7414: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x142bb741e: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x142bb7426: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x142bb7439: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x142bb7447: mov r9, qword ptr [rax + 0xa8]
    r9 = v2315;

    // 0x142bb744e: mov r14, qword ptr [rax + 0xc0]
    r14 = v2390;

    // 0x142bb745c: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x142bb7475: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x142bb7483: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x142bb7491: mov rax, qword ptr [rax + 0x170]
    rax = v2049;

    // 0x142bb749f: mov rax, qword ptr [rbp - 0xd0]
    rax = v2913;

    // 0x142bb74c9: mov rax, r9
    rax = v3746;

    // 0x142bb74df: imul rcx, rdx
    rcx = v3887;

    // 0x142bb7521: mov r10, rax
    r10 = v3867;

    // 0x142bb7546: imul r9, r8
    r9 = v3945;

    // 0x142bb7564: add rcx, rdi
    rcx = v4038;

    // 0x142bb7591: imul r10, r8
    r10 = v4086;

    // 0x142bb75a2: mov r15, rbx
    r15 = v2794;

    // 0x142bb75cf: add rax, r11
    rax = v4157;

    // 0x142bb75ea: mov r13, qword ptr [rbp - 0x10]
    r13 = v2792;

    // 0x142bb75ee: mov r9, r13
    r9 = v4188;

    // 0x142bb75f1: xor r9, rax
    r9 = v4186;

    // 0x142bb75f8: mov rcx, r9
    rcx = v4199;

    // 0x142bb75ff: mov rdi, r9
    rdi = v4199;

    // 0x142bb7613: mov r11, r13
    r11 = v4188;

    // 0x142bb7616: xor r11, r10
    r11 = v4228;

    // 0x142bb761d: mov rcx, r11
    rcx = v4239;

    // 0x142bb7624: mov rbx, r11
    rbx = v4239;

    // 0x142bb762b: shr rbx, cl
    rbx = v4254;

    // 0x142bb7656: mov r10, r13
    r10 = v4188;

    // 0x142bb7659: xor r10, r9
    r10 = v4307;

    // 0x142bb7660: mov rcx, r10
    rcx = v4318;

    // 0x142bb7667: mov r11, r10
    r11 = v4318;

    // 0x142bb7692: mov r11, r13
    r11 = v4188;

    // 0x142bb7695: xor r11, r10
    r11 = v4374;

    // 0x142bb769c: mov rcx, r11
    rcx = v4385;

    // 0x142bb76a3: mov rbx, r11
    rbx = v4385;

    // 0x142bb76d6: mov r10, r13
    r10 = v4188;

    // 0x142bb76d9: xor r10, r9
    r10 = v4457;

    // 0x142bb76e0: mov rcx, r10
    rcx = v4468;

    // 0x142bb76e7: mov r11, r10
    r11 = v4468;

    // 0x142bb7712: mov rsi, rcx
    rsi = v4529;

    // 0x142bb7723: mov r12, qword ptr [rbp - 0x40]
    r12 = v3694;

    // 0x142bb7727: mov r11, r12
    r11 = v4551;

    // 0x142bb772a: xor r11, r9
    r11 = t38;

    // 0x142bb772d: imul r11, r9
    r11 = t39;

    // 0x142bb7731: mov rcx, r11
    rcx = v4562;

    // 0x142bb7734: shr rcx, 0x3c
    rcx = t40;

    // 0x142bb7738: mov r10, r11
    r10 = v4562;

    // 0x142bb773b: shr r10, 0x20
    r10 = t41;

    // 0x142bb773f: shr r10, cl
    r10 = t42;

    // 0x142bb774c: mov r14, r12
    r14 = v4551;

    // 0x142bb774f: xor r14, rbx
    r14 = t43;

    // 0x142bb7752: imul r14, rbx
    r14 = t44;

    // 0x142bb7756: mov rcx, r14
    rcx = v4602;

    // 0x142bb7759: shr rcx, 0x3c
    rcx = t45;

    // 0x142bb775d: mov rdi, r14
    rdi = v4602;

    // 0x142bb7760: shr rdi, 0x20
    rdi = t46;

    // 0x142bb7764: shr rdi, cl
    rdi = t47;

    // 0x142bb7767: xor r10, r11
    r10 = t48;

    // 0x142bb776a: imul r10, r9
    r10 = t49;

    // 0x142bb776e: xor rdi, r14
    rdi = t50;

    // 0x142bb7771: imul rdi, rbx
    rdi = t51;

    // 0x142bb7775: xor r10, rdi
    r10 = t52;

    // 0x142bb7782: xor r9, r10
    r9 = t53;

    // 0x142bb778f: mov r11, r12
    r11 = v4551;

    // 0x142bb7792: xor r11, r10
    r11 = t54;

    // 0x142bb7795: imul r11, r10
    r11 = t55;

    // 0x142bb7799: mov rcx, r11
    rcx = v4680;

    // 0x142bb779c: shr rcx, 0x3c
    rcx = t56;

    // 0x142bb77a0: mov rbx, r11
    rbx = v4680;

    // 0x142bb77a3: shr rbx, 0x20
    rbx = t57;

    // 0x142bb77a7: shr rbx, cl
    rbx = t58;

    // 0x142bb77aa: xor rbx, r11
    rbx = t59;

    // 0x142bb77ad: imul rbx, r10
    rbx = t60;

    // 0x142bb77b1: xor rbx, rdi
    rbx = t61;

    // 0x142bb77be: xor r10, rbx
    r10 = t62;

    // 0x142bb77cb: mov rbx, r12
    rbx = v4551;

    // 0x142bb77ce: xor rbx, r11
    rbx = t63;

    // 0x142bb77d1: imul rbx, r11
    rbx = t64;

    // 0x142bb77d5: mov rcx, rbx
    rcx = v4747;

    // 0x142bb77d8: shr rcx, 0x3c
    rcx = t65;

    // 0x142bb77dc: mov r14, rbx
    r14 = v4747;

    // 0x142bb77df: shr r14, 0x20
    r14 = t66;

    // 0x142bb77e3: shr r14, cl
    r14 = t67;

    // 0x142bb77e6: or r10, r9
    r10 = t68;

    // 0x142bb77e9: xor r14, rbx
    r14 = t69;

    // 0x142bb77ec: imul r14, r11
    r14 = t70;

    // 0x142bb77f0: xor r14, rdi
    r14 = t71;

    // 0x142bb77fd: xor rcx, r14
    rcx = t72;

    // 0x142bb7817: sub r9, rax
    r9 = v4834;

    // 0x142bb781a: imul r9, rsi
    r9 = v4836;

    // 0x142bb781e: or rcx, r10
    rcx = t73;

    // 0x142bb7826: sete cl
    rcx = t74;

    // 0x142bb7829: and ecx, edx
    rcx = t75;

    // 0x142bb782b: mov rsi, rcx
    rsi = v4860;

    // 0x142bb783f: mov r10, r12
    r10 = v4551;

    // 0x142bb7842: xor r10, rdx
    r10 = t76;

    // 0x142bb7845: imul r10, rdx
    r10 = t77;

    // 0x142bb7849: mov rcx, r10
    rcx = v4891;

    // 0x142bb784c: shr rcx, 0x3c
    rcx = t78;

    // 0x142bb7850: mov r11, r10
    r11 = v4891;

    // 0x142bb7853: shr r11, 0x20
    r11 = t79;

    // 0x142bb7857: shr r11, cl
    r11 = t80;

    // 0x142bb785a: xor r11, r10
    r11 = t81;

    // 0x142bb785d: imul r11, rdx
    r11 = t82;

    // 0x142bb7861: xor r11, rdi
    r11 = t83;

    // 0x142bb786b: add r9, rax
    r9 = v4844;

    // 0x142bb786e: mov rcx, r11
    rcx = v4931;

    // 0x142bb7871: sub rcx, r9
    rcx = t84;

    // 0x142bb787e: add rax, rcx
    rax = t85;

    // 0x142bb7881: imul rax, rsi
    rax = t86;

    // 0x142bb7885: add rax, r9
    rax = t87;

    // 0x142bb788b: mov rsi, r15
    rsi = v4107;

    // 0x142bb78a2: sub rdx, rax
    rdx = t88;

    // 0x142bb78ac: imul rdx, rcx
    rdx = v5013;

    // 0x142bb78b5: sete bl
    rbx = t89;

    // 0x142bb78b8: and bl, r8b
    rbx = t89;

    // 0x142bb78c5: xor r13, rdi
    r13 = v5055;

    // 0x142bb78cc: mov rcx, r13
    rcx = v5064;

    // 0x142bb78d3: mov r15, r13
    r15 = v5064;

    // 0x142bb78e0: mov r11, qword ptr [rbp - 0x60]
    r11 = v3236;

    // 0x142bb7903: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3681;

    // 0x142bb790a: mov rsi, r10
    rsi = v5142;

    // 0x142bb791d: mov rbx, rsi
    rbx = v5146;

    // 0x142bb7927: sub r15, rax
    r15 = t90;

    // 0x142bb792a: sub r15, rdx
    r15 = t91;

    // 0x142bb7937: add rsi, r15
    rsi = t92;

    // 0x142bb7947: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3249;

    // 0x142bb794b: imul rcx, rdi
    rcx = t93;

    // 0x142bb7956: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3628;

    // 0x142bb795d: imul rcx, rdi
    rcx = v5220;

    // 0x142bb7972: imul rcx, rdi
    rcx = t94;

    // 0x142bb7987: xor rdi, r8
    rdi = t95;

    // 0x142bb798a: imul rdi, r8
    rdi = t96;

    // 0x142bb798e: mov rcx, rdi
    rcx = v5280;

    // 0x142bb7991: shr rcx, 0x3c
    rcx = t97;

    // 0x142bb7995: mov r9, rdi
    r9 = v5280;

    // 0x142bb7998: shr r9, 0x20
    r9 = t98;

    // 0x142bb799c: shr r9, cl
    r9 = t99;

    // 0x142bb799f: xor r9, rdi
    r9 = t100;

    // 0x142bb79a2: imul r9, r8
    r9 = t101;

    // 0x142bb79a6: xor r9, qword ptr [rbp - 0x28]
    r9 = t102;

    // 0x142bb79aa: mov rdi, r11
    rdi = v5097;

    // 0x142bb79b1: lea rcx, [rdx + rsi]
    rcx = v5034;

    // 0x142bb79b5: add rcx, rax
    rcx = t103;

    // 0x142bb79b8: add rbx, r9
    rbx = t104;

    // 0x142bb79bf: sub r9, rax
    r9 = t105;

    // 0x142bb79c2: sub r9, rdx
    r9 = t106;

    // 0x142bb79c5: sub r9, rsi
    r9 = v5370;

    // 0x142bb79d2: sub rax, rcx
    rax = t107;

    // 0x142bb79dd: mov r11, rdx
    r11 = v5396;

    // 0x142bb79e7: sub r9, rax
    r9 = v5378;

    // 0x142bb79f4: add rdx, r9
    rdx = t108;

    // 0x142bb79f7: add rcx, r10
    rcx = t109;

    // 0x142bb79fa: add rcx, rax
    rcx = v5433;

    // 0x142bb7a07: add rax, rcx
    rax = t110;

    // 0x142bb7a0a: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3585;

    // 0x142bb7a12: add rax, rdx
    rax = v5451;

    // 0x142bb7a23: imul r8, r12
    r8 = t111;

    // 0x142bb7a27: mov r14, r12
    r14 = v4551;

    // 0x142bb7a2a: mov rax, qword ptr [rbp - 0x68]
    rax = v3720;

    // 0x142bb7a2e: sub r14, rax
    r14 = t112;

    // 0x142bb7a31: mov r12, qword ptr [rbp - 0x58]
    r12 = v4816;

    // 0x142bb7a35: or r12, qword ptr [rbp - 0x98]
    r12 = t113;

    // 0x142bb7a3c: imul r14, r12
    r14 = t114;

    // 0x142bb7a40: mov rsi, r12
    rsi = v5504;

    // 0x142bb7a43: add r14, rax
    r14 = t115;

    // 0x142bb7a50: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2792;

    // 0x142bb7a58: or rbx, r11
    rbx = v5402;

    // 0x142bb7a5f: add rax, rcx
    rax = v5527;

    // 0x142bb7a6c: mov rax, rdx
    rax = v5563;

    // 0x142bb7a6f: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3761;

    // 0x142bb7a73: sub rax, rcx
    rax = t116;

    // 0x142bb7a76: mov r10, qword ptr [rbp - 0x50]
    r10 = v5021;

    // 0x142bb7a7a: imul rax, r10
    rax = v5580;

    // 0x142bb7a8c: sub r13, rcx
    r13 = t116;

    // 0x142bb7a8f: sub r13, rax
    r13 = t117;

    // 0x142bb7a96: add r13, rax
    r13 = v5590;

    // 0x142bb7aa3: mov rax, qword ptr [rbp - 0x90]
    rax = v4107;

    // 0x142bb7acb: mov rax, qword ptr [rbp - 0x88]
    rax = v3813;

    // 0x142bb7ad2: sub rax, rcx
    rax = t118;

    // 0x142bb7ae6: add rax, r15
    rax = t119;

    // 0x142bb7ae9: imul rax, rsi
    rax = t120;

    // 0x142bb7aed: mov r9, rax
    r9 = v5700;

    // 0x142bb7b10: add rax, r11
    rax = v5723;

    // 0x142bb7b13: imul rax, rsi
    rax = t121;

    // 0x142bb7b1b: mov rcx, r10
    rcx = v5588;

    // 0x142bb7b1e: or rsi, r10
    rsi = t122;

    // 0x142bb7b28: mov rax, qword ptr [rbp - 0xb0]
    rax = v3707;

    // 0x142bb7b36: lea r10, [rdx + rax]
    r10 = t123;

    // 0x142bb7b3a: imul r10, rsi
    r10 = t124;

    // 0x142bb7b4f: imul rsi, rax
    rsi = t125;

    // 0x142bb7b53: add rsi, rdx
    rsi = t126;

    // 0x142bb7b56: sub rsi, r10
    rsi = t127;

    // 0x142bb7b59: mov rdx, rdi
    rdx = v5327;

    // 0x142bb7b6a: imul rax, qword ptr [rbp - 0xc8]
    rax = t128;

    // 0x142bb7b7d: mov rax, qword ptr [rbp - 0x20]
    rax = v3968;

    // 0x142bb7b8d: neg r13
    r13 = t129;

    // 0x142bb7b94: or rbx, rdi
    rbx = v5327;

    // 0x142bb7b97: sub r15, r9
    r15 = t130;

    // 0x142bb7b9a: mov rax, qword ptr [rbp - 0xb8]
    rax = v3800;

    // 0x142bb7ba1: lea r9, [r15 + rax]
    r9 = t131;

    // 0x142bb7ba5: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5651;

    // 0x142bb7ba9: sub r9, rdi
    r9 = t132;

    // 0x142bb7bac: imul r9, rcx
    r9 = v5914;

    // 0x142bb7bc1: imul r10, rax
    r10 = t133;

    // 0x142bb7bc5: add r10, r15
    r10 = t134;

    // 0x142bb7bc8: sub r10, rdi
    r10 = t135;

    // 0x142bb7bcb: sub r10, r9
    r10 = t136;

    // 0x142bb7bd2: mov rax, qword ptr [rbp - 0x18]
    rax = v5166;

    // 0x142bb7bde: sub r11, qword ptr [rbp - 0x10]
    r11 = t137;

    // 0x142bb7bec: add rax, r11
    rax = t138;

    // 0x142bb7bef: imul rax, rcx
    rax = v5998;

    // 0x142bb7bf7: sub r11, rax
    r11 = t139;

    // 0x142bb7c0b: add rax, r11
    rax = t140;

    // 0x142bb7c16: or rdx, rcx
    rdx = v5748;

    // 0x142bb7c23: mov r9, qword ptr [rbp - 0x90]
    r9 = v4107;

    // 0x142bb7c2d: sub rcx, r14
    rcx = t141;

    // 0x142bb7c3a: add rax, rcx
    rax = t142;

    // 0x142bb7c3d: imul rax, rdx
    rax = v6093;

    // 0x142bb7c4e: sub rcx, r14
    rcx = t143;

    // 0x142bb7c51: sub rcx, rax
    rcx = t144;

    // 0x142bb7c5e: add rdx, rcx
    rdx = t145;

    // 0x142bb7c61: sub r8, r14
    r8 = t146;

    // 0x142bb7c64: lea rcx, [r14 + rax]
    rcx = t147;

    // 0x142bb7c68: sub r8, rax
    r8 = t148;

    // 0x142bb7c6b: mov r14, qword ptr [rbp - 0x100]
    r14 = v5396;

    // 0x142bb7c76: add rcx, rdx
    rcx = v6148;

    // 0x142bb7c79: sub r8, rdx
    r8 = v6150;

    // 0x142bb7c81: add r8, rcx
    r8 = v6164;

    // 0x142bb7c84: mov rax, qword ptr [rbp - 0xc0]
    rax = v2673;

    // 0x142bb7c8b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5465;

    // 0x142bb7c96: mov r8, rax
    r8 = v6192;

    // 0x142bb7cb3: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3867;

    // 0x142bb7cc2: mov r11, qword ptr [rbp - 0xd8]
    r11 = v5783;

    // 0x142bb7cc9: add r12, r11
    r12 = t149;

    // 0x142bb7ccc: sub rcx, r12
    rcx = t150;

    // 0x142bb7ccf: add rcx, rax
    rcx = t151;

    // 0x142bb7cd2: sub rcx, rsi
    rcx = v6273;

    // 0x142bb7cdf: add rax, rcx
    rax = t152;

    // 0x142bb7cec: imul rcx, qword ptr [rbp - 0xb0]
    rcx = t153;

    // 0x142bb7cf4: add rcx, qword ptr [rbp - 0xe0]
    rcx = t154;

    // 0x142bb7cfb: sub rcx, r11
    rcx = t155;

    // 0x142bb7cfe: sub rcx, rsi
    rcx = v6313;

    // 0x142bb7d01: add r12, rsi
    r12 = v6257;

    // 0x142bb7d08: sub rcx, rax
    rcx = v6321;

    // 0x142bb7d0b: add r12, rax
    r12 = v6329;

    // 0x142bb7d18: add rax, r12
    rax = t156;

    // 0x142bb7d1b: mov r11, qword ptr [rbp - 0x78]
    r11 = v3585;

    // 0x142bb7d23: add rax, rcx
    rax = v6359;

    // 0x142bb7d2a: mov rax, qword ptr [rbp - 0xe8]
    rax = v5832;

    // 0x142bb7d31: add rax, qword ptr [rbp - 0xc8]
    rax = v3733;

    // 0x142bb7d3f: mov rax, qword ptr [rbp - 0x20]
    rax = v5849;

    // 0x142bb7d43: add rax, rdx
    rax = v6238;

    // 0x142bb7d57: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5239;

    // 0x142bb7d5e: imul rax, rcx
    rax = t157;

    // 0x142bb7d62: add rax, qword ptr [rbp - 0x128]
    rax = t158;

    // 0x142bb7d73: imul rcx, rdx
    rcx = t159;

    // 0x142bb7d77: add rcx, qword ptr [rbp - 0x120]
    rcx = t160;

    // 0x142bb7d82: add rcx, rax
    rcx = v6442;

    // 0x142bb7d8c: mov rax, qword ptr [rbp - 0x68]
    rax = v5544;

    // 0x142bb7d97: mov rax, qword ptr [rbp - 0x150]
    rax = v3666;

    // 0x142bb7da5: add r13, qword ptr [rbp - 0x80]
    r13 = t161;

    // 0x142bb7dbe: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3774;

    // 0x142bb7dc9: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3628;

    // 0x142bb7de2: add rdx, rcx
    rdx = v6538;

    // 0x142bb7df7: add rsi, rcx
    rsi = v6564;

    // 0x142bb7dfe: add rsi, rdx
    rsi = v6554;

    // 0x142bb7e08: or rbx, qword ptr [rbp - 0xf8]
    rbx = v5750;

    // 0x142bb7e0f: mov rax, qword ptr [rbp - 0x158]
    rax = v3787;

    // 0x142bb7e16: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5563;

    // 0x142bb7e1a: sub rax, rcx
    rax = v6610;

    // 0x142bb7e1d: imul rbx, rax
    rbx = t162;

    // 0x142bb7e21: add rbx, rcx
    rbx = v6622;

    // 0x142bb7e2b: mov rax, qword ptr [rbp - 0xb8]
    rax = v3800;

    // 0x142bb7e32: sub rax, qword ptr [rbp - 0x160]
    rax = t163;

    // 0x142bb7e43: add rcx, rax
    rcx = t164;

    // 0x142bb7e61: or rdx, r11
    rdx = v6687;

    // 0x142bb7e64: imul rdx, rcx
    rdx = v6657;

    // 0x142bb7e68: add rdx, qword ptr [rbp - 0xd0]
    rdx = t165;

    // 0x142bb7e76: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5700;

    // 0x142bb7e7d: add rdx, qword ptr [rbp - 0x28]
    rdx = t166;

    // 0x142bb7e81: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6240;

    // 0x142bb7e85: sub rcx, rdx
    rcx = t167;

    // 0x142bb7e88: add rcx, rax
    rcx = t168;

    // 0x142bb7e8b: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5922;

    // 0x142bb7e92: sub rcx, rsi
    rcx = t169;

    // 0x142bb7e95: sub rcx, r10
    rcx = v6754;

    // 0x142bb7ea2: add rax, rcx
    rax = t170;

    // 0x142bb7ea5: add r15, qword ptr [rbp - 0x88]
    r15 = t171;

    // 0x142bb7eac: sub r15, rsi
    r15 = t172;

    // 0x142bb7eaf: add rdx, rsi
    rdx = t173;

    // 0x142bb7eb2: sub r15, r10
    r15 = v6788;

    // 0x142bb7eb5: add rdx, r10
    rdx = v6796;

    // 0x142bb7ebc: sub r15, rax
    r15 = v6804;

    // 0x142bb7ebf: add rdx, rax
    rdx = v6812;

    // 0x142bb7ecc: add rax, rdx
    rax = t174;

    // 0x142bb7ed3: add rax, r15
    rax = v6842;

    // 0x142bb7edd: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5973;

    // 0x142bb7ee1: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5343;

    // 0x142bb7ee5: sub rsi, rcx
    rsi = v6875;

    // 0x142bb7ef2: add rax, rsi
    rax = t175;

    // 0x142bb7ef5: add rcx, qword ptr [rbp - 0x60]
    rcx = v5124;

    // 0x142bb7ef9: mov rsi, rcx
    rsi = v6895;

    // 0x142bb7f0d: add rcx, rax
    rcx = v6907;

    // 0x142bb7f21: add rax, qword ptr [rbp - 0x130]
    rax = t176;

    // 0x142bb7f28: imul rax, qword ptr [rbp - 0x98]
    rax = t177;

    // 0x142bb7f30: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3748;

    // 0x142bb7f37: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3681;

    // 0x142bb7f4e: add rcx, rax
    rcx = t178;

    // 0x142bb7f67: mov r10, qword ptr [rbp - 0x40]
    r10 = v6050;

    // 0x142bb7f6b: mov rdx, qword ptr [rbp - 0x108]
    rdx = v6021;

    // 0x142bb7f72: sub rdx, r10
    rdx = v7001;

    // 0x142bb7f7f: add rcx, rdx
    rcx = t179;

    // 0x142bb7f86: sub rdx, rcx
    rdx = v7003;

    // 0x142bb7f89: mov r9, rdx
    r9 = v7025;

    // 0x142bb7f96: add rdx, r9
    rdx = t180;

    // 0x142bb7f9d: add rax, rdi
    rax = v6952;

    // 0x142bb7fa0: add rax, qword ptr [rbp - 0x10]
    rax = t181;

    // 0x142bb7fa4: add rax, qword ptr [rbp - 0x58]
    rax = t182;

    // 0x142bb7fa8: add rax, r10
    rax = v7065;

    // 0x142bb7fab: add rax, rcx
    rax = v7073;

    // 0x142bb7fae: add rax, rdx
    rax = v7081;

    // 0x142bb7fbb: add rcx, rax
    rcx = t183;

    // 0x142bb7fbe: add rcx, qword ptr [rbp - 0x30]
    rcx = t184;

    // 0x142bb7fc2: mov r12, r8
    r12 = v6218;

    // 0x142bb7fcc: pop rbp
    rbp = v2057;

    // 0x1403f14d7: mov rsp, r12
    rsp = v7115;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6184;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6373;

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
    rsi = v6394;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6468;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6487;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v6500;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6513;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6584;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6626;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6705;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6854;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008fb5e: mov rax, rcx
    rax = v7143;

    // 0x14008fb6b: mov r9, rcx
    r9 = v7143;

    // 0x14008fb6e: imul r9, r8
    r9 = t185;

    // 0x14008fb72: mov r10, r9
    r10 = v7259;

    // 0x14008fb75: shr r10, 0x20
    r10 = t186;

    // 0x14008fb79: mov rcx, r9
    rcx = v7259;

    // 0x14008fb7c: shr rcx, 0x3c
    rcx = t187;

    // 0x14008fb80: shr r10, cl
    r10 = t188;

    // 0x14008fb83: xor r10, r9
    r10 = t189;

    // 0x14008fb86: imul r10, r8
    r10 = t190;

    // 0x14008fb8a: xor r10, rax
    r10 = t191;

    // 0x14008fb8d: mov bl, byte ptr [rdx + 8]
    rbx = t192;

    // 0x14008fba3: imul rdx, r10
    rdx = t193;

    // 0x14008fbb1: xor rcx, rax
    rcx = t194;

    // 0x14008fbb4: xor rcx, rdx
    rcx = t195;

    // 0x14008fbc1: imul rax, r10
    rax = t196;

    // 0x14008fbcc: sub rdx, rax
    rdx = t197;

    // 0x1400bd968: mov rsi, rcx
    rsi = v7325;

    // 0x1400bd975: mov rdx, rcx
    rdx = v7325;

    // 0x1400bd978: imul rdx, rax
    rdx = t198;

    // 0x1400bd97c: mov r15, rdx
    r15 = v7470;

    // 0x1400bd97f: shr r15, 0x20
    r15 = t199;

    // 0x1400bd983: mov rcx, rdx
    rcx = v7470;

    // 0x1400bd986: shr rcx, 0x3c
    rcx = t200;

    // 0x1400bd98a: shr r15, cl
    r15 = t201;

    // 0x1400bd997: xor r15, rdx
    r15 = t202;

    // 0x1400bd99a: imul r15, rax
    r15 = t203;

    // 0x1400bd99e: xor r15, rsi
    r15 = t204;

    // 0x1400bd9a1: imul r14, r15
    r14 = t205;

    // 0x1400bd9ac: neg r14
    r14 = t206;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    rbx = t207;

    // 0x1400bd9ba: mov ecx, ebx
    rcx = t207;

    // 0x1400bd9bc: xor ecx, eax
    rcx = t208;

    // 0x1400bd9d4: imul rax, r15
    rax = t209;

    // 0x1400bd9df: neg rax
    rax = t210;

    // 0x1400bd9f0: imul rax, r15
    rax = t211;

    // 0x1400bd9fb: neg rax
    rax = t212;

    // 0x1400bda0c: imul rax, r15
    rax = t213;

    // 0x1400bda1a: xor r8, rsi
    r8 = t214;

    // 0x1400bda1d: xor r8, rax
    r8 = t215;

    // 0x1400bda3b: imul rax, r15
    rax = t216;

    // 0x1400bda46: sub r10, rax
    r10 = t217;

    // 0x14014ff78: mov rsi, r8
    rsi = v7610;

    // 0x14014ff7b: mov rax, rcx
    rax = v7626;

    // 0x14014ff88: mov r10, rsi
    r10 = v7717;

    // 0x14014ff8b: imul r10, r8
    r10 = t218;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7725;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t219;

    // 0x14014ff96: mov rcx, r10
    rcx = v7725;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t220;

    // 0x14014ff9d: shr rbx, cl
    rbx = t221;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7593;

    // 0x14014ffa3: xor rbx, r10
    rbx = t222;

    // 0x14014ffa6: imul rbx, r8
    rbx = t223;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t224;

    // 0x14014ffb1: or rax, r9
    rax = v7619;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t225;

    // 0x14014ffc9: neg rcx
    rcx = t226;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t227;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t228;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t229;

    // 0x14014fff8: imul rdx, rbx
    rdx = t230;

    // 0x140150003: sub r9, rdx
    r9 = t231;

    // 0x140150006: mov rdx, rax
    rdx = v7781;

    // 0x140097d90: push rbx
    rsp = 0x7fff001feeb0;

    // 0x140097d91: mov r9, rdx
    r9 = v7844;

    // 0x140097d94: mov rax, rcx
    rax = v7821;

    // 0x140097da1: mov r10, rcx
    r10 = v7821;

    // 0x140097da4: imul r10, rdx
    r10 = t232;

    // 0x140097da8: mov rsi, r10
    rsi = v7902;

    // 0x140097dab: shr rsi, 0x20
    rsi = t233;

    // 0x140097daf: mov rcx, r10
    rcx = v7902;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t234;

    // 0x140097db6: shr rsi, cl
    rsi = t235;

    // 0x140097db9: xor rsi, r10
    rsi = t236;

    // 0x140097dbc: imul rsi, rdx
    rsi = t237;

    // 0x140097dc0: xor rsi, rax
    rsi = t238;

    // 0x140097dcd: imul rax, rsi
    rax = t239;

    // 0x140097ddb: xor rcx, rax
    rcx = t240;

    // 0x140097de8: imul rax, rsi
    rax = t241;

    // 0x140097df6: xor r11, rax
    r11 = t242;

    // 0x140097e03: imul rax, rsi
    rax = t243;

    // 0x140097e11: xor rsi, rax
    rsi = t244;

    // 0x140097e14: mov r10, rcx
    r10 = v7957;

    // 0x140097e1c: mov rax, r10
    rax = v7994;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t245;
    *(uint8_t*)0x7fff001fee4e = t246;
    *(uint8_t*)0x7fff001fee4d = t247;
    *(uint8_t*)0x7fff001fee4c = t248;
    *(uint8_t*)0x7fff001fee4b = t249;
    *(uint8_t*)0x7fff001fee4a = t250;
    *(uint8_t*)0x7fff001fee49 = t251;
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
    *(uint8_t*)0x7fff001fee77 = t252;
    *(uint8_t*)0x7fff001fee76 = t253;
    *(uint8_t*)0x7fff001fee75 = t254;
    *(uint8_t*)0x7fff001fee74 = t255;
    *(uint8_t*)0x7fff001fee73 = t256;
    *(uint8_t*)0x7fff001fee72 = t257;
    *(uint8_t*)0x7fff001fee71 = t258;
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
    *(uint8_t*)0x7fff001fee97 = t259;
    *(uint8_t*)0x7fff001fee96 = t260;
    *(uint8_t*)0x7fff001fee95 = t261;
    *(uint8_t*)0x7fff001fee94 = t262;
    *(uint8_t*)0x7fff001fee93 = t263;
    *(uint8_t*)0x7fff001fee92 = t264;
    *(uint8_t*)0x7fff001fee91 = t265;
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
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t266;
    *(uint8_t*)0x7fff001feece = t267;
    *(uint8_t*)0x7fff001feecd = t268;
    *(uint8_t*)0x7fff001feecc = t269;
    *(uint8_t*)0x7fff001feecb = t270;
    *(uint8_t*)0x7fff001feeca = t271;
    *(uint8_t*)0x7fff001feec9 = t272;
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
    *(uint8_t*)0x7fff001fee27 = t273;
    *(uint8_t*)0x7fff001fee26 = t274;
    *(uint8_t*)0x7fff001fee25 = t275;
    *(uint8_t*)0x7fff001fee24 = t276;
    *(uint8_t*)0x7fff001fee23 = t277;
    *(uint8_t*)0x7fff001fee22 = t278;
    *(uint8_t*)0x7fff001fee21 = t279;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t280;
    *(uint8_t*)0x7fff001fef2e = t281;
    *(uint8_t*)0x7fff001fef2d = t282;
    *(uint8_t*)0x7fff001fef2c = t283;
    *(uint8_t*)0x7fff001fef2b = t284;
    *(uint8_t*)0x7fff001fef2a = t285;
    *(uint8_t*)0x7fff001fef29 = t286;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t287;
    *(uint8_t*)0x7fff001fef3e = t288;
    *(uint8_t*)0x7fff001fef3d = t289;
    *(uint8_t*)0x7fff001fef3c = t290;
    *(uint8_t*)0x7fff001fef3b = t291;
    *(uint8_t*)0x7fff001fef3a = t292;
    *(uint8_t*)0x7fff001fef39 = t293;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t294;
    *(uint8_t*)0x7fff001fef46 = t295;
    *(uint8_t*)0x7fff001fef45 = t296;
    *(uint8_t*)0x7fff001fef44 = t297;
    *(uint8_t*)0x7fff001fef43 = t298;
    *(uint8_t*)0x7fff001fef42 = t299;
    *(uint8_t*)0x7fff001fef41 = t300;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t301;
    *(uint8_t*)0x7fff001fef66 = t302;
    *(uint8_t*)0x7fff001fef65 = t303;
    *(uint8_t*)0x7fff001fef64 = t304;
    *(uint8_t*)0x7fff001fef63 = t305;
    *(uint8_t*)0x7fff001fef62 = t306;
    *(uint8_t*)0x7fff001fef61 = t307;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t308;
    *(uint8_t*)0x7fff001fef96 = t309;
    *(uint8_t*)0x7fff001fef95 = t310;
    *(uint8_t*)0x7fff001fef94 = t311;
    *(uint8_t*)0x7fff001fef93 = t312;
    *(uint8_t*)0x7fff001fef92 = t313;
    *(uint8_t*)0x7fff001fef91 = t314;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t315;
    *(uint8_t*)0x7fff001fef9e = t316;
    *(uint8_t*)0x7fff001fef9d = t317;
    *(uint8_t*)0x7fff001fef9c = t318;
    *(uint8_t*)0x7fff001fef9b = t319;
    *(uint8_t*)0x7fff001fef9a = t320;
    *(uint8_t*)0x7fff001fef99 = t321;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t322;
    *(uint8_t*)0x7fff001fefb6 = t323;
    *(uint8_t*)0x7fff001fefb5 = t324;
    *(uint8_t*)0x7fff001fefb4 = t325;
    *(uint8_t*)0x7fff001fefb3 = t326;
    *(uint8_t*)0x7fff001fefb2 = t327;
    *(uint8_t*)0x7fff001fefb1 = t328;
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

    // 0x140398808: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141aa81a3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141aa81b4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142bb70f9: push rbp
    *(uint8_t*)0x7fff001fee37 = t301;
    *(uint8_t*)0x7fff001fee36 = t302;
    *(uint8_t*)0x7fff001fee35 = t303;
    *(uint8_t*)0x7fff001fee34 = t304;
    *(uint8_t*)0x7fff001fee33 = t305;
    *(uint8_t*)0x7fff001fee32 = t306;
    *(uint8_t*)0x7fff001fee31 = t307;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142bb711e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfe2d24227070f24f;

    // 0x142bb7121: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142bb7131: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfe2d24227070f250;

    // 0x142bb713a: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2827;

    // 0x142bb7188: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x8a;
    *(uint8_t*)0x7fff001fecd6 = 0xe8;
    *(uint8_t*)0x7fff001fecd5 = 0x3d;
    *(uint8_t*)0x7fff001fecd4 = 0xfa;
    *(uint8_t*)0x7fff001fecd3 = 0xb0;
    *(uint8_t*)0x7fff001fecd2 = 0xb3;
    *(uint8_t*)0x7fff001fecd1 = 0x72;
    *(uint64_t*)0x7fff001fecd0 = v2893;

    // 0x142bb719c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xee;
    *(uint8_t*)0x7fff001fed66 = 0x54;
    *(uint8_t*)0x7fff001fed65 = 0xe;
    *(uint8_t*)0x7fff001fed64 = 0x99;
    *(uint8_t*)0x7fff001fed63 = 0xc1;
    *(uint8_t*)0x7fff001fed62 = 0x7f;
    *(uint8_t*)0x7fff001fed61 = 0xf2;
    *(uint64_t*)0x7fff001fed60 = v2913;

    // 0x142bb71ad: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x395930b77b3dcbe9;

    // 0x142bb721c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3055;

    // 0x142bb722a: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x142bb7250: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3031;

    // 0x142bb72a5: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3236;

    // 0x142bb72e0: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x142bb732a: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t329;
    *(uint8_t*)0x7fff001fee06 = t330;
    *(uint8_t*)0x7fff001fee05 = t331;
    *(uint8_t*)0x7fff001fee04 = t332;
    *(uint8_t*)0x7fff001fee03 = t333;
    *(uint8_t*)0x7fff001fee02 = t334;
    *(uint8_t*)0x7fff001fee01 = t335;
    *(uint64_t*)0x7fff001fee00 = v3249;

    // 0x142bb7353: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t336;
    *(uint8_t*)0x7fff001fee0e = t337;
    *(uint8_t*)0x7fff001fee0d = t338;
    *(uint8_t*)0x7fff001fee0c = t339;
    *(uint8_t*)0x7fff001fee0b = t340;
    *(uint8_t*)0x7fff001fee0a = t341;
    *(uint8_t*)0x7fff001fee09 = t342;
    *(uint64_t*)0x7fff001fee08 = v3349;

    // 0x142bb73bb: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3567;

    // 0x142bb73c5: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3585;

    // 0x142bb73d9: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3628;

    // 0x142bb740d: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3666;

    // 0x142bb7417: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x1e;
    *(uint8_t*)0x7fff001fed96 = 0x86;
    *(uint8_t*)0x7fff001fed95 = 0x6a;
    *(uint8_t*)0x7fff001fed94 = 0xfb;
    *(uint8_t*)0x7fff001fed93 = 0x65;
    *(uint8_t*)0x7fff001fed92 = 0x4b;
    *(uint8_t*)0x7fff001fed91 = 0x29;
    *(uint64_t*)0x7fff001fed90 = v3681;

    // 0x142bb7422: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t343;
    *(uint8_t*)0x7fff001fedf6 = t344;
    *(uint8_t*)0x7fff001fedf5 = t345;
    *(uint8_t*)0x7fff001fedf4 = t346;
    *(uint8_t*)0x7fff001fedf3 = t347;
    *(uint8_t*)0x7fff001fedf2 = t348;
    *(uint8_t*)0x7fff001fedf1 = t349;
    *(uint64_t*)0x7fff001fedf0 = v3694;

    // 0x142bb742a: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t350;
    *(uint8_t*)0x7fff001fed86 = t351;
    *(uint8_t*)0x7fff001fed85 = t352;
    *(uint8_t*)0x7fff001fed84 = t353;
    *(uint8_t*)0x7fff001fed83 = t354;
    *(uint8_t*)0x7fff001fed82 = t355;
    *(uint8_t*)0x7fff001fed81 = t356;
    *(uint64_t*)0x7fff001fed80 = v3707;

    // 0x142bb7435: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3720;

    // 0x142bb7440: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t357;
    *(uint8_t*)0x7fff001fed6e = t358;
    *(uint8_t*)0x7fff001fed6d = t359;
    *(uint8_t*)0x7fff001fed6c = t360;
    *(uint8_t*)0x7fff001fed6b = t361;
    *(uint8_t*)0x7fff001fed6a = t362;
    *(uint8_t*)0x7fff001fed69 = t363;
    *(uint64_t*)0x7fff001fed68 = v3733;

    // 0x142bb7455: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v3748;

    // 0x142bb7463: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t364;
    *(uint8_t*)0x7fff001fedb6 = t365;
    *(uint8_t*)0x7fff001fedb5 = t366;
    *(uint8_t*)0x7fff001fedb4 = t367;
    *(uint8_t*)0x7fff001fedb3 = t368;
    *(uint8_t*)0x7fff001fedb2 = t369;
    *(uint8_t*)0x7fff001fedb1 = t370;
    *(uint64_t*)0x7fff001fedb0 = v3761;

    // 0x142bb746e: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3774;

    // 0x142bb747c: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t371;
    *(uint8_t*)0x7fff001fecde = t372;
    *(uint8_t*)0x7fff001fecdd = t373;
    *(uint8_t*)0x7fff001fecdc = t374;
    *(uint8_t*)0x7fff001fecdb = t375;
    *(uint8_t*)0x7fff001fecda = t376;
    *(uint8_t*)0x7fff001fecd9 = t377;
    *(uint64_t*)0x7fff001fecd8 = v3787;

    // 0x142bb748a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t378;
    *(uint8_t*)0x7fff001fed7e = t379;
    *(uint8_t*)0x7fff001fed7d = t380;
    *(uint8_t*)0x7fff001fed7c = t381;
    *(uint8_t*)0x7fff001fed7b = t382;
    *(uint8_t*)0x7fff001fed7a = t383;
    *(uint8_t*)0x7fff001fed79 = t384;
    *(uint64_t*)0x7fff001fed78 = v3800;

    // 0x142bb7498: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t385;
    *(uint8_t*)0x7fff001fedae = t386;
    *(uint8_t*)0x7fff001fedad = t387;
    *(uint8_t*)0x7fff001fedac = t388;
    *(uint8_t*)0x7fff001fedab = t389;
    *(uint8_t*)0x7fff001fedaa = t390;
    *(uint8_t*)0x7fff001feda9 = t391;
    *(uint64_t*)0x7fff001feda8 = v3813;

    // 0x142bb74a6: mov qword ptr [r8 + r15], rax
    *(uint8_t*)0x7fff001feccf = 0xee;
    *(uint8_t*)0x7fff001fecce = 0x54;
    *(uint8_t*)0x7fff001feccd = 0xe;
    *(uint8_t*)0x7fff001feccc = 0x99;
    *(uint8_t*)0x7fff001feccb = 0xc1;
    *(uint8_t*)0x7fff001fecca = 0x7f;
    *(uint8_t*)0x7fff001fecc9 = 0xf2;
    *(uint64_t*)0x7fff001fecc8 = v3826;

    // 0x142bb74c3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xcbd85f2da9b6831c;

    // 0x142bb74f0: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x395930b77b3dcbea;

    // 0x142bb7524: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xf0;
    *(uint64_t*)0x7fff001fecf8 = v3867;

    // 0x142bb752f: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3968;

    // 0x142bb75dc: mov qword ptr [rdi + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v4165;

    // 0x142bb7705: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xec038e444d554aeb;

    // 0x142bb7715: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4529;

    // 0x142bb7809: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4816;

    // 0x142bb7829: and ecx, edx
    *(bytes<0>*)<sym> = t392;

    // 0x142bb782e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t393;
    *(uint8_t*)0x7fff001fed9e = t394;
    *(uint8_t*)0x7fff001fed9d = t395;
    *(uint8_t*)0x7fff001fed9c = t396;
    *(uint8_t*)0x7fff001fed9b = t397;
    *(uint8_t*)0x7fff001fed9a = t398;
    *(uint8_t*)0x7fff001fed99 = t399;
    *(uint64_t*)0x7fff001fed98 = v4860;

    // 0x142bb7864: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t400;
    *(uint8_t*)0x7fff001fed06 = t401;
    *(uint8_t*)0x7fff001fed05 = t402;
    *(uint8_t*)0x7fff001fed04 = t403;
    *(uint8_t*)0x7fff001fed03 = t404;
    *(uint8_t*)0x7fff001fed02 = t405;
    *(uint8_t*)0x7fff001fed01 = t406;
    *(uint64_t*)0x7fff001fed00 = v4931;

    // 0x142bb788e: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0xec;
    *(uint8_t*)0x7fff001feda6 = 0x78;
    *(uint8_t*)0x7fff001feda5 = 0xd1;
    *(uint8_t*)0x7fff001feda4 = 0x2f;
    *(uint8_t*)0x7fff001feda3 = 0xef;
    *(uint8_t*)0x7fff001feda2 = 0x6c;
    *(uint8_t*)0x7fff001feda1 = 0xcc;
    *(uint64_t*)0x7fff001feda0 = v4107;

    // 0x142bb78a8: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5021;

    // 0x142bb78b0: cmp qword ptr [rbp - 0x48], 0
    *(bytes<0>*)<sym> = v3567;

    // 0x142bb78ff: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x9b;
    *(uint8_t*)0x7fff001fedd6 = 0xb4;
    *(uint8_t*)0x7fff001fedd5 = 0x3e;
    *(uint8_t*)0x7fff001fedd4 = 0xfb;
    *(uint8_t*)0x7fff001fedd3 = 0xd7;
    *(uint8_t*)0x7fff001fedd2 = 0xe6;
    *(uint8_t*)0x7fff001fedd1 = 0xe9;
    *(uint64_t*)0x7fff001fedd0 = v5124;

    // 0x142bb7923: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5166;

    // 0x142bb794f: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t407;
    *(uint8_t*)0x7fff001fed0e = t408;
    *(uint8_t*)0x7fff001fed0d = t409;
    *(uint8_t*)0x7fff001fed0c = t410;
    *(uint8_t*)0x7fff001fed0b = t411;
    *(uint8_t*)0x7fff001fed0a = t412;
    *(uint8_t*)0x7fff001fed09 = t413;
    *(uint64_t*)0x7fff001fed08 = v5222;

    // 0x142bb7961: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t414;
    *(uint8_t*)0x7fff001fed1e = t415;
    *(uint8_t*)0x7fff001fed1d = t416;
    *(uint8_t*)0x7fff001fed1c = t417;
    *(uint8_t*)0x7fff001fed1b = t418;
    *(uint8_t*)0x7fff001fed1a = t419;
    *(uint8_t*)0x7fff001fed19 = t420;
    *(uint64_t*)0x7fff001fed18 = v5239;

    // 0x142bb7976: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t421;
    *(uint8_t*)0x7fff001fed16 = t422;
    *(uint8_t*)0x7fff001fed15 = t423;
    *(uint8_t*)0x7fff001fed14 = t424;
    *(uint8_t*)0x7fff001fed13 = t425;
    *(uint8_t*)0x7fff001fed12 = t426;
    *(uint8_t*)0x7fff001fed11 = t427;
    *(uint64_t*)0x7fff001fed10 = v5256;

    // 0x142bb79bb: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t428;
    *(uint8_t*)0x7fff001fedee = t429;
    *(uint8_t*)0x7fff001feded = t430;
    *(uint8_t*)0x7fff001fedec = t431;
    *(uint8_t*)0x7fff001fedeb = t432;
    *(uint8_t*)0x7fff001fedea = t433;
    *(uint8_t*)0x7fff001fede9 = t434;
    *(uint64_t*)0x7fff001fede8 = v5343;

    // 0x142bb79e0: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5396;

    // 0x142bb7a15: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t435;
    *(uint8_t*)0x7fff001fee06 = t436;
    *(uint8_t*)0x7fff001fee05 = t437;
    *(uint8_t*)0x7fff001fee04 = t438;
    *(uint8_t*)0x7fff001fee03 = t439;
    *(uint8_t*)0x7fff001fee02 = t440;
    *(uint8_t*)0x7fff001fee01 = t441;
    *(uint64_t*)0x7fff001fee00 = v5465;

    // 0x142bb7a62: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5544;

    // 0x142bb7a68: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5563;

    // 0x142bb7ac7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xba;
    *(uint8_t*)0x7fff001fee0e = 0x2;
    *(uint8_t*)0x7fff001fee0d = 0x1a;
    *(uint8_t*)0x7fff001fee0c = 0xf2;
    *(uint8_t*)0x7fff001fee0b = 0xdd;
    *(uint8_t*)0x7fff001fee0a = 0x4e;
    *(uint8_t*)0x7fff001fee09 = 0xfa;
    *(uint64_t*)0x7fff001fee08 = v5651;

    // 0x142bb7ad5: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t442;
    *(uint8_t*)0x7fff001fedae = t443;
    *(uint8_t*)0x7fff001fedad = t444;
    *(uint8_t*)0x7fff001fedac = t445;
    *(uint8_t*)0x7fff001fedab = t446;
    *(uint8_t*)0x7fff001fedaa = t447;
    *(uint8_t*)0x7fff001feda9 = t448;
    *(uint64_t*)0x7fff001feda8 = v5671;

    // 0x142bb7af0: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t449;
    *(uint8_t*)0x7fff001fed26 = t450;
    *(uint8_t*)0x7fff001fed25 = t451;
    *(uint8_t*)0x7fff001fed24 = t452;
    *(uint8_t*)0x7fff001fed23 = t453;
    *(uint8_t*)0x7fff001fed22 = t454;
    *(uint8_t*)0x7fff001fed21 = t455;
    *(uint64_t*)0x7fff001fed20 = v5700;

    // 0x142bb7b17: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t456;
    *(uint8_t*)0x7fff001fee26 = t457;
    *(uint8_t*)0x7fff001fee25 = t458;
    *(uint8_t*)0x7fff001fee24 = t459;
    *(uint8_t*)0x7fff001fee23 = t460;
    *(uint8_t*)0x7fff001fee22 = t461;
    *(uint8_t*)0x7fff001fee21 = t462;
    *(uint64_t*)0x7fff001fee20 = v5733;

    // 0x142bb7b21: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t463;
    *(uint8_t*)0x7fff001fed3e = t464;
    *(uint8_t*)0x7fff001fed3d = t465;
    *(uint8_t*)0x7fff001fed3c = t466;
    *(uint8_t*)0x7fff001fed3b = t467;
    *(uint8_t*)0x7fff001fed3a = t468;
    *(uint8_t*)0x7fff001fed39 = t469;
    *(uint64_t*)0x7fff001fed38 = v5750;

    // 0x142bb7b2f: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x84;
    *(uint8_t*)0x7fff001fed56 = 0x5d;
    *(uint8_t*)0x7fff001fed55 = 0x78;
    *(uint8_t*)0x7fff001fed54 = 0xe2;
    *(uint8_t*)0x7fff001fed53 = 0x3;
    *(uint8_t*)0x7fff001fed52 = 0xcf;
    *(uint8_t*)0x7fff001fed51 = 0xfe;
    *(uint64_t*)0x7fff001fed50 = v5641;

    // 0x142bb7b3e: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t470;
    *(uint8_t*)0x7fff001fed5e = t471;
    *(uint8_t*)0x7fff001fed5d = t472;
    *(uint8_t*)0x7fff001fed5c = t473;
    *(uint8_t*)0x7fff001fed5b = t474;
    *(uint8_t*)0x7fff001fed5a = t475;
    *(uint8_t*)0x7fff001fed59 = t476;
    *(uint64_t*)0x7fff001fed58 = v5783;

    // 0x142bb7b76: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5832;

    // 0x142bb7b85: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5849;

    // 0x142bb7b89: add qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t477;
    *(uint8_t*)0x7fff001fedb6 = t478;
    *(uint8_t*)0x7fff001fedb5 = t479;
    *(uint8_t*)0x7fff001fedb4 = t480;
    *(uint8_t*)0x7fff001fedb3 = t481;
    *(uint8_t*)0x7fff001fedb2 = t482;
    *(uint8_t*)0x7fff001fedb1 = t483;
    *(uint64_t*)0x7fff001fedb0 = t161;

    // 0x142bb7bb0: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t484;
    *(uint8_t*)0x7fff001fed46 = t485;
    *(uint8_t*)0x7fff001fed45 = t486;
    *(uint8_t*)0x7fff001fed44 = t487;
    *(uint8_t*)0x7fff001fed43 = t488;
    *(uint8_t*)0x7fff001fed42 = t489;
    *(uint8_t*)0x7fff001fed41 = t490;
    *(uint64_t*)0x7fff001fed40 = v5922;

    // 0x142bb7bda: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5973;

    // 0x142bb7bf3: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t491;
    *(uint8_t*)0x7fff001fedde = t492;
    *(uint8_t*)0x7fff001feddd = t493;
    *(uint8_t*)0x7fff001feddc = t494;
    *(uint8_t*)0x7fff001feddb = t495;
    *(uint8_t*)0x7fff001fedda = t496;
    *(uint8_t*)0x7fff001fedd9 = t497;
    *(uint64_t*)0x7fff001fedd8 = v6006;

    // 0x142bb7bfa: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t498;
    *(uint8_t*)0x7fff001fed2e = t499;
    *(uint8_t*)0x7fff001fed2d = t500;
    *(uint8_t*)0x7fff001fed2c = t501;
    *(uint8_t*)0x7fff001fed2b = t502;
    *(uint8_t*)0x7fff001fed2a = t503;
    *(uint8_t*)0x7fff001fed29 = t504;
    *(uint64_t*)0x7fff001fed28 = v6021;

    // 0x142bb7c12: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6050;

    // 0x142bb7c8f: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t505;
    *(uint8_t*)0x7fff001fee46 = t506;
    *(uint8_t*)0x7fff001fee45 = t507;
    *(uint8_t*)0x7fff001fee44 = t508;
    *(uint8_t*)0x7fff001fee43 = t509;
    *(uint8_t*)0x7fff001fee42 = t510;
    *(uint8_t*)0x7fff001fee41 = t511;
    *(uint64_t*)0x7fff001fee40 = v6194;

    // 0x142bb7c92: mov qword ptr [rax + 8], r8
    *(uint8_t*)0x7fff001fee4f = t512;
    *(uint8_t*)0x7fff001fee4e = t513;
    *(uint8_t*)0x7fff001fee4d = t514;
    *(uint8_t*)0x7fff001fee4c = t515;
    *(uint8_t*)0x7fff001fee4b = t516;
    *(uint8_t*)0x7fff001fee4a = t517;
    *(uint8_t*)0x7fff001fee49 = t518;
    *(uint64_t*)0x7fff001fee48 = v6184;

    // 0x142bb7cbe: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x35;
    *(uint8_t*)0x7fff001fede6 = 0x7b;
    *(uint8_t*)0x7fff001fede5 = 0xef;
    *(uint8_t*)0x7fff001fede4 = 0x5e;
    *(uint8_t*)0x7fff001fede3 = 0x8e;
    *(uint8_t*)0x7fff001fede2 = 0x99;
    *(uint8_t*)0x7fff001fede1 = 0x70;
    *(uint64_t*)0x7fff001fede0 = v6240;

    // 0x142bb7d26: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t519;
    *(uint8_t*)0x7fff001fee76 = t520;
    *(uint8_t*)0x7fff001fee75 = t521;
    *(uint8_t*)0x7fff001fee74 = t522;
    *(uint8_t*)0x7fff001fee73 = t523;
    *(uint8_t*)0x7fff001fee72 = t524;
    *(uint8_t*)0x7fff001fee71 = t525;
    *(uint64_t*)0x7fff001fee70 = v6373;

    // 0x142bb7d38: mov qword ptr [r8 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t526;
    *(uint8_t*)0x7fff001feece = t527;
    *(uint8_t*)0x7fff001feecd = t528;
    *(uint8_t*)0x7fff001feecc = t529;
    *(uint8_t*)0x7fff001feecb = t530;
    *(uint8_t*)0x7fff001feeca = t531;
    *(uint8_t*)0x7fff001feec9 = t532;
    *(uint64_t*)0x7fff001feec8 = v6394;

    // 0x142bb7d46: mov qword ptr [r8 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6415;

    // 0x142bb7d85: mov qword ptr [r8 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t533;
    *(uint8_t*)0x7fff001fef2e = t534;
    *(uint8_t*)0x7fff001fef2d = t535;
    *(uint8_t*)0x7fff001fef2c = t536;
    *(uint8_t*)0x7fff001fef2b = t537;
    *(uint8_t*)0x7fff001fef2a = t538;
    *(uint8_t*)0x7fff001fef29 = t539;
    *(uint64_t*)0x7fff001fef28 = v6468;

    // 0x142bb7d90: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6487;

    // 0x142bb7d9e: mov qword ptr [r8 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v6500;

    // 0x142bb7da9: mov qword ptr [r8 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t540;
    *(uint8_t*)0x7fff001fef66 = t541;
    *(uint8_t*)0x7fff001fef65 = t542;
    *(uint8_t*)0x7fff001fef64 = t543;
    *(uint8_t*)0x7fff001fef63 = t544;
    *(uint8_t*)0x7fff001fef62 = t545;
    *(uint8_t*)0x7fff001fef61 = t546;
    *(uint64_t*)0x7fff001fef60 = v6513;

    // 0x142bb7e01: mov qword ptr [r8 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6584;

    // 0x142bb7e24: mov qword ptr [r8 + 0x150], rbx
    *(uint8_t*)0x7fff001fef97 = t547;
    *(uint8_t*)0x7fff001fef96 = t548;
    *(uint8_t*)0x7fff001fef95 = t549;
    *(uint8_t*)0x7fff001fef94 = t550;
    *(uint8_t*)0x7fff001fef93 = t551;
    *(uint8_t*)0x7fff001fef92 = t552;
    *(uint8_t*)0x7fff001fef91 = t553;
    *(uint64_t*)0x7fff001fef90 = v6626;

    // 0x142bb7e6f: mov qword ptr [r8 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t554;
    *(uint8_t*)0x7fff001fef9e = t555;
    *(uint8_t*)0x7fff001fef9d = t556;
    *(uint8_t*)0x7fff001fef9c = t557;
    *(uint8_t*)0x7fff001fef9b = t558;
    *(uint8_t*)0x7fff001fef9a = t559;
    *(uint8_t*)0x7fff001fef99 = t560;
    *(uint64_t*)0x7fff001fef98 = v6705;

    // 0x142bb7ed6: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t561;
    *(uint8_t*)0x7fff001fefb6 = t562;
    *(uint8_t*)0x7fff001fefb5 = t563;
    *(uint8_t*)0x7fff001fefb4 = t564;
    *(uint8_t*)0x7fff001fefb3 = t565;
    *(uint8_t*)0x7fff001fefb2 = t566;
    *(uint8_t*)0x7fff001fefb1 = t567;
    *(uint64_t*)0x7fff001fefb0 = v6854;

    // 0x142bb7f10: mov qword ptr [r8 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xad;
    *(uint8_t*)0x7fff001fefde = 0xa1;
    *(uint8_t*)0x7fff001fefdd = 0x61;
    *(uint8_t*)0x7fff001fefdc = 0x8;
    *(uint8_t*)0x7fff001fefdb = 0x69;
    *(uint8_t*)0x7fff001fefda = 0x11;
    *(uint8_t*)0x7fff001fefd9 = 0xc9;
    *(uint64_t*)0x7fff001fefd8 = v6919;

    // 0x142bb7f51: mov qword ptr [r8 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t568;
    *(uint8_t*)0x7fff001fefe6 = t569;
    *(uint8_t*)0x7fff001fefe5 = t570;
    *(uint8_t*)0x7fff001fefe4 = t571;
    *(uint8_t*)0x7fff001fefe3 = t572;
    *(uint8_t*)0x7fff001fefe2 = t573;
    *(uint8_t*)0x7fff001fefe1 = t574;
    *(uint64_t*)0x7fff001fefe0 = v6974;

    // 0x1403f14da: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x14;
    *(uint64_t*)0x7fff001fee38 = 0x1403f14df;

    // 0x1403f14e7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x14;
    *(uint64_t*)0x7fff001feff8 = 0x1403f14eb;

    // 0x14008fb58: push rsi
    *(uint8_t*)0x7fff001feff7 = t575;
    *(uint8_t*)0x7fff001feff6 = t576;
    *(uint8_t*)0x7fff001feff5 = t577;
    *(uint8_t*)0x7fff001feff4 = t578;
    *(uint8_t*)0x7fff001feff3 = t579;
    *(uint8_t*)0x7fff001feff2 = t580;
    *(uint8_t*)0x7fff001feff1 = t581;
    *(uint64_t*)0x7fff001feff0 = v7163;

    // 0x14008fb59: push rbx
    *(uint8_t*)0x7fff001fefef = t582;
    *(uint8_t*)0x7fff001fefee = t583;
    *(uint8_t*)0x7fff001fefed = t584;
    *(uint8_t*)0x7fff001fefec = t585;
    *(uint8_t*)0x7fff001fefeb = t586;
    *(uint8_t*)0x7fff001fefea = t587;
    *(uint8_t*)0x7fff001fefe9 = t588;
    *(uint64_t*)0x7fff001fefe8 = v7193;

    // 0x14008fbcf: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x8;
    *(uint8_t*)0x7fff001fefb9 = 0xfb;
    *(uint64_t*)0x7fff001fefb8 = 0x14008fbd1;

    // 0x1400bd958: push r15
    *(uint8_t*)0x7fff001fefb7 = t589;
    *(uint8_t*)0x7fff001fefb6 = t590;
    *(uint8_t*)0x7fff001fefb5 = t591;
    *(uint8_t*)0x7fff001fefb4 = t592;
    *(uint8_t*)0x7fff001fefb3 = t593;
    *(uint8_t*)0x7fff001fefb2 = t594;
    *(uint8_t*)0x7fff001fefb1 = t595;
    *(uint64_t*)0x7fff001fefb0 = v7179;

    // 0x1400bd95a: push r14
    *(uint8_t*)0x7fff001fefaf = t596;
    *(uint8_t*)0x7fff001fefae = t597;
    *(uint8_t*)0x7fff001fefad = t598;
    *(uint8_t*)0x7fff001fefac = t599;
    *(uint8_t*)0x7fff001fefab = t600;
    *(uint8_t*)0x7fff001fefaa = t601;
    *(uint8_t*)0x7fff001fefa9 = t602;
    *(uint64_t*)0x7fff001fefa8 = v7155;

    // 0x1400bd95c: push r13
    *(uint8_t*)0x7fff001fefa7 = t603;
    *(uint8_t*)0x7fff001fefa6 = t604;
    *(uint8_t*)0x7fff001fefa5 = t605;
    *(uint8_t*)0x7fff001fefa4 = t606;
    *(uint8_t*)0x7fff001fefa3 = t607;
    *(uint8_t*)0x7fff001fefa2 = t608;
    *(uint8_t*)0x7fff001fefa1 = t609;
    *(uint64_t*)0x7fff001fefa0 = v7177;

    // 0x1400bd95e: push r12
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x60;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x4;
    *(uint64_t*)0x7fff001fef98 = v7153;

    // 0x1400bd960: push rsi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7308;

    // 0x1400bd961: push rdi
    *(uint8_t*)0x7fff001fef8f = t610;
    *(uint8_t*)0x7fff001fef8e = t611;
    *(uint8_t*)0x7fff001fef8d = t612;
    *(uint8_t*)0x7fff001fef8c = t613;
    *(uint8_t*)0x7fff001fef8b = t614;
    *(uint8_t*)0x7fff001fef8a = t615;
    *(uint8_t*)0x7fff001fef89 = t616;
    *(uint64_t*)0x7fff001fef88 = v7195;

    // 0x1400bd962: push rbp
    *(uint8_t*)0x7fff001fef87 = t617;
    *(uint8_t*)0x7fff001fef86 = t618;
    *(uint8_t*)0x7fff001fef85 = t619;
    *(uint8_t*)0x7fff001fef84 = t620;
    *(uint8_t*)0x7fff001fef83 = t621;
    *(uint8_t*)0x7fff001fef82 = t622;
    *(uint8_t*)0x7fff001fef81 = t623;
    *(uint64_t*)0x7fff001fef80 = v7185;

    // 0x1400bd963: push rbx
    *(uint8_t*)0x7fff001fef7f = t582;
    *(uint8_t*)0x7fff001fef7e = t583;
    *(uint8_t*)0x7fff001fef7d = t584;
    *(uint8_t*)0x7fff001fef7c = t585;
    *(uint8_t*)0x7fff001fef7b = t586;
    *(uint8_t*)0x7fff001fef7a = t587;
    *(uint8_t*)0x7fff001fef79 = t588;
    *(uint64_t*)0x7fff001fef78 = v7306;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    *(bytes<0>*)<sym> = t624;

    // 0x1400bd9bc: xor ecx, eax
    *(bytes<0>*)<sym> = t625;

    // 0x1400bd9be: cmp ecx, 0xe2eaae55
    *(bytes<0>*)<sym> = t626;

    // 0x1400bda49: call r10
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0xb;
    *(uint8_t*)0x7fff001fef19 = 0xda;
    *(uint64_t*)0x7fff001fef18 = 0x1400bda4c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef17 = t627;
    *(uint8_t*)0x7fff001fef16 = t628;
    *(uint8_t*)0x7fff001fef15 = t629;
    *(uint8_t*)0x7fff001fef14 = t630;
    *(uint8_t*)0x7fff001fef13 = t631;
    *(uint8_t*)0x7fff001fef12 = t632;
    *(uint8_t*)0x7fff001fef11 = t633;
    *(uint64_t*)0x7fff001fef10 = v7525;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef0f = t634;
    *(uint8_t*)0x7fff001fef0e = t635;
    *(uint8_t*)0x7fff001fef0d = t636;
    *(uint8_t*)0x7fff001fef0c = t637;
    *(uint8_t*)0x7fff001fef0b = t638;
    *(uint8_t*)0x7fff001fef0a = t639;
    *(uint8_t*)0x7fff001fef09 = t640;
    *(uint64_t*)0x7fff001fef08 = v7464;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef07 = t610;
    *(uint8_t*)0x7fff001fef06 = t611;
    *(uint8_t*)0x7fff001fef05 = t612;
    *(uint8_t*)0x7fff001fef04 = t613;
    *(uint8_t*)0x7fff001fef03 = t614;
    *(uint8_t*)0x7fff001fef02 = t615;
    *(uint8_t*)0x7fff001fef01 = t616;
    *(uint64_t*)0x7fff001fef00 = v7195;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feeff = t641;
    *(uint8_t*)0x7fff001feefe = t642;
    *(uint8_t*)0x7fff001feefd = t643;
    *(uint8_t*)0x7fff001feefc = t644;
    *(uint8_t*)0x7fff001feefb = t645;
    *(uint8_t*)0x7fff001feefa = t646;
    *(uint8_t*)0x7fff001feef9 = t647;
    *(uint64_t*)0x7fff001feef8 = v7536;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x40;
    *(uint8_t*)0x7fff001feeca = 0x15;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001feec7 = t648;
    *(uint8_t*)0x7fff001feec6 = t649;
    *(uint8_t*)0x7fff001feec5 = t650;
    *(uint8_t*)0x7fff001feec4 = t651;
    *(uint8_t*)0x7fff001feec3 = t652;
    *(uint8_t*)0x7fff001feec2 = t653;
    *(uint8_t*)0x7fff001feec1 = t654;
    *(uint64_t*)0x7fff001feec0 = v7717;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v7754;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001feeb7 = t655;
    *(uint8_t*)0x7fff001feeb6 = t656;
    *(uint8_t*)0x7fff001feeb5 = t657;
    *(uint8_t*)0x7fff001feeb4 = t658;
    *(uint8_t*)0x7fff001feeb3 = t659;
    *(uint8_t*)0x7fff001feeb2 = t660;
    *(uint8_t*)0x7fff001feeb1 = t661;
    *(uint64_t*)0x7fff001feeb0 = v7767;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t662;
```
