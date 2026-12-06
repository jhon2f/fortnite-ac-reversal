# Devirtualized pseudocode — chain driver_140482ef3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140482ef3` |
| seed | `0x96a8b2a8078ea79` |
| insns_emulated | `3667` |
| expected_insns | `979` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1484` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 935 |
| raw mem_writes | 6309 |
| stmts after lifting | 2076 |
| constant-only writes before fold | 1058 |
| constant-only writes after fold  | 1058 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 540 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1486
```

## CSE common sub-expressions

```
    t1 = (v2796 - v2792)
    t2 = (v2970 - v2792)
    t3 = (v3006 + v2985)
    t4 = (v3013 - v2932)
    t5 = (v3029 + v3021)
    t6 = (v2932 + v2792)
    t7 = (v3555 - v3557)
    t8 = zext<?>(v3582)
    t9 = zext<?>(v3585)
   t10 = concat(0x0, (0x1 | extract<7:0>(v3585)))
   t11 = zext<?>(v3881)
   t12 = (v3317 * v3882)
   t13 = (v3872 + v3884)
   t14 = (v3573 + v3898)
   t15 = (v3906 - v3913)
   t16 = (v3923 + v3915)
   t17 = (v3935 - v3913)
   t18 = (v3942 - v3952)
   t19 = (v3964 + v3956)
   t20 = (v3974 + v3898)
   t21 = (v3982 + v3952)
   t22 = (v3990 + v4000)
   t23 = (v4193 ^ v4189)
   t24 = (v4195 * v4189)
   t25 = (v4206 >> 0x3c)
   t26 = (v4215 >> 0x20)
   t27 = (v4217 >> (zext<64>(extract<7:0>(v4208)) & 0x3f))
   t28 = (v4233 ^ v4231)
   t29 = (v4237 * v4231)
   t30 = (v4248 >> 0x3c)
   t31 = (v4257 >> 0x20)
   t32 = (v4259 >> (zext<64>(extract<7:0>(v4250)) & 0x3f))
   t33 = (v4224 ^ v4202)
   t34 = (v4273 * v4189)
   t35 = (v4266 ^ v4244)
   t36 = (v4284 * v4231)
   t37 = (v4297 ^ v4295)
   t38 = (v4299 * v4295)
   t39 = (v4310 >> 0x3c)
   t40 = (v4319 >> 0x20)
   t41 = (v4321 >> (zext<64>(extract<7:0>(v4312)) & 0x3f))
   t42 = (v4328 ^ v4306)
   t43 = (v4335 * v4295)
   t44 = (v4342 ^ v4291)
   t45 = (v4355 ^ v4353)
   t46 = (v4357 * v4353)
   t47 = (v4368 >> 0x3c)
   t48 = (v4377 >> 0x20)
   t49 = (v4379 >> (zext<64>(extract<7:0>(v4370)) & 0x3f))
   t50 = (v4393 ^ v4346)
   t51 = (v4386 ^ v4364)
   t52 = (v4402 * v4353)
   t53 = (v4409 ^ v4291)
   t54 = (v4420 ^ v4413)
   t55 = (v4280 ^ v4291)
   t56 = (v4447 + v4429)
   t57 = (v4422 | v4395)
   t58 = concat(0x0, ((v4469 == 1) ? 0x1 : 0x0))
   t59 = (v4475 ^ v4473)
   t60 = (v4477 * v4473)
   t61 = (v4488 >> 0x3c)
   t62 = (v4497 >> 0x20)
   t63 = (v4499 >> (zext<64>(extract<7:0>(v4490)) & 0x3f))
   t64 = (v4506 ^ v4484)
   t65 = (v4513 * v4473)
   t66 = (v4520 ^ v4291)
   t67 = concat(0x0, ((v4539 == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v4545)
   t69 = (v4449 * v4546)
   t70 = (v4590 - v4564)
   t71 = (v4600 + v4564)
   t72 = concat(extract<63:8>(v3882), (v3880 & 0x1))
   t73 = (v4880 - v4604)
   t74 = zext<?>(v4891)
   t75 = (v4882 * v4892)
   t76 = (v4604 + v4905)
   t77 = (v4920 - v4918)
   t78 = -(v4918)
   t79 = (v5044 - v4604)
   t80 = (v5051 - v4905)
   t81 = (v5059 - v4951)
   t82 = (v5075 + v5067)
   t83 = (v4930 - v5089)
   t84 = (v5099 + v5091)
   t85 = (v5492 - v4604)
   t86 = (v5499 - v4905)
   t87 = (v5507 - v4951)
   t88 = (v5523 - v5335)
   t89 = (v5539 + v5531)
   t90 = (v4604 + v3051)
   t91 = (v5549 + v4905)
   t92 = (v5557 + v5089)
   t93 = (v5565 + v5335)
   t94 = (v5573 + v5585)
   t95 = zext<?>(v5616)
   t96 = zext<?>(v5619)
   t97 = zext<?>(v5627)
   t98 = (0x1302d010 + v5614)
   t99 = (v5636 - v5628)
  t100 = (v5650 & v5648)
  t101 = (v5638 & v5648)
  t102 = (v5640 & v5648)
  t103 = (v5673 >> 0x23)
  t104 = (v5682 >> 0x22)
  t105 = zext<?>(v5691)
  t106 = concat(0x0, (((~(v5708) & ~(v5712)) == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v5716)
  t108 = zext<?>(v5732)
  t109 = zext<?>(v5741)
  t110 = zext<?>(v5750)
  t111 = (v5751 << 0x23)
  t112 = (v5759 | v5666)
  t113 = (v5773 - v5766)
  t114 = (v5783 * v4546)
  t115 = (v5785 + v5766)
  t116 = (v5791 - v5789)
  t117 = (v5785 + v5801)
  t118 = (v5775 - v5805)
  t119 = (v5821 * v5813)
  t120 = (v5853 - v5789)
  t121 = (v5872 - v5801)
  t122 = (v5880 - v5823)
  t123 = (v5888 + v5896)
  t124 = (v5789 + v5801)
  t125 = (v5823 + v5906)
  t126 = (v5910 + v5912)
  t127 = (v5827 - v5912)
  t128 = (v5939 - v5789)
  t129 = (v5946 - v5801)
  t130 = (v5954 - v5823)
  t131 = (v5962 - v5906)
  t132 = (v6000 + v5992)
  t133 = (v6021 + v5984)
  t134 = (v6044 - v6046)
  t135 = -(v6046)
  t136 = (v6102 + v6094)
  t137 = (v6131 >> 0x22)
  t138 = (v6159 & v6125)
  t139 = (v6125 - v6437)
  t140 = (v6456 - v6437)
  t141 = (v6484 + v6474)
  t142 = (v6507 - v5766)
  t143 = (v6519 | v4938)
  t144 = (v6521 | v6528)
  t145 = (v6530 | v6482)
  t146 = (v6544 | v6551)
  t147 = (v6553 * v6509)
  t148 = (v6560 + v5766)
  t149 = (v6606 - v6614)
  t150 = (v6624 + v6614)
  t151 = (v6676 * v6517)
  t152 = (v6649 + v6680)
  t153 = -(v6684)
  t154 = (v6694 + v6666)
  t155 = (v6680 + v6710)
  t156 = (v6678 - v6714)
  t157 = (v6739 * v6722)
  t158 = (v6732 - v6684)
  t159 = (v6745 - v6710)
  t160 = (v6753 - v6741)
  t161 = (v6769 + v6761)
  t162 = (v6710 + v6684)
  t163 = (v6722 - v6741)
  t164 = (v6779 + v6741)
  t165 = (v6787 - v6805)
  t166 = (v6795 + v6805)
  t167 = (v6825 + v6817)
  t168 = (v6827 + v6848)
  t169 = (v6873 - v2968)
  t170 = (v6875 - v5833)
  t171 = (v6893 + v6891)
  t172 = (v6931 + v6923)
  t173 = (v6596 + v2985)
  t174 = (v6966 + v2792)
  t175 = (v6991 * v6993)
  t176 = (v6999 * v6993)
  t177 = (v7005 * v7001)
  t178 = (v7007 + v6995)
  t179 = (v7019 * v7001)
  t180 = (v7025 * v6993)
  t181 = (v7031 * v6993)
  t182 = (v7027 + v7021)
  t183 = (v7033 + v7021)
  t184 = (v7011 + v7055)
  t185 = (v7045 - v7055)
  t186 = (v7037 - v7055)
  t187 = (v7067 * v6551)
  t188 = (v7059 + v7085)
  t189 = (v7075 - v7085)
  t190 = (v7116 + v7089)
  t191 = (v7297 - v7283)
  t192 = (v7323 | v7083)
  t193 = (v7330 * v7299)
  t194 = (v7337 + v7283)
  t195 = (v7360 - v7362)
  t196 = (v7372 * v7374)
  t197 = (v7380 * v7374)
  t198 = (v7374 * v7364)
  t199 = (v7362 + v7386)
  t200 = (v7283 - v7390)
  t201 = (v7386 + v7408)
  t202 = (v7364 - v7412)
  t203 = (v7428 + v7382)
  t204 = (v7442 - v7444)
  t205 = (v7446 * v7083)
  t206 = (v7382 - v7438)
  t207 = (v7466 + v7458)
  t208 = (v7468 + 0x45740)
  t209 = (v7476 * v7083)
  t210 = (v7083 * v7420)
  t211 = (v6437 - v7390)
  t212 = (v7494 - v7408)
  t213 = (v7502 - v7488)
  t214 = (v7390 + v7408)
  t215 = (v7488 + v7518)
  t216 = (v7522 + v7524)
  t217 = (v7420 - v7524)
  t218 = (v7546 - v7492)
  t219 = (v7548 - v7408)
  t220 = (v7556 - v7488)
  t221 = (v7564 - v7518)
  t222 = (v7596 + v7580)
  t223 = (v7444 + v3051)
  t224 = (v7629 + v7621)
  t225 = (v7631 + v7454)
  t226 = (v7458 - v7484)
  t227 = (v7668 + v7660)
  t228 = (v7660 - v7678)
  t229 = (v7690 + v7682)
  t230 = (v7376 + v3129)
  t231 = (v7704 + v7438)
  t232 = (v7712 + v7484)
  t233 = (v7720 + v7678)
  t234 = (v7728 + v7700)
  t235 = (v7744 + v7736)
  t236 = (v7746 + v5595)
  t237 = extract<63:56>(v2048)
  t238 = extract<55:48>(v2048)
  t239 = extract<47:40>(v2048)
  t240 = extract<39:32>(v2048)
  t241 = extract<31:24>(v2048)
  t242 = extract<23:16>(v2048)
  t243 = extract<15:8>(v2048)
  t244 = extract<63:56>(v2050)
  t245 = extract<55:48>(v2050)
  t246 = extract<47:40>(v2050)
  t247 = extract<39:32>(v2050)
  t248 = extract<31:24>(v2050)
  t249 = extract<23:16>(v2050)
  t250 = extract<15:8>(v2050)
  t251 = extract<63:56>(v2054)
  t252 = extract<55:48>(v2054)
  t253 = extract<47:40>(v2054)
  t254 = extract<39:32>(v2054)
  t255 = extract<31:24>(v2054)
  t256 = extract<23:16>(v2054)
  t257 = extract<15:8>(v2054)
  t258 = extract<63:56>(v2058)
  t259 = extract<55:48>(v2058)
  t260 = extract<47:40>(v2058)
  t261 = extract<39:32>(v2058)
  t262 = extract<31:24>(v2058)
  t263 = extract<23:16>(v2058)
  t264 = extract<15:8>(v2058)
  t265 = extract<63:56>(v2056)
  t266 = extract<55:48>(v2056)
  t267 = extract<47:40>(v2056)
  t268 = extract<39:32>(v2056)
  t269 = extract<31:24>(v2056)
  t270 = extract<23:16>(v2056)
  t271 = extract<15:8>(v2056)
  t272 = extract<63:56>(v2051)
  t273 = extract<55:48>(v2051)
  t274 = extract<47:40>(v2051)
  t275 = extract<39:32>(v2051)
  t276 = extract<31:24>(v2051)
  t277 = extract<23:16>(v2051)
  t278 = extract<15:8>(v2051)
  t279 = extract<63:56>(v2053)
  t280 = extract<55:48>(v2053)
  t281 = extract<47:40>(v2053)
  t282 = extract<39:32>(v2053)
  t283 = extract<31:24>(v2053)
  t284 = extract<23:16>(v2053)
  t285 = extract<15:8>(v2053)
  t286 = extract<63:56>(v2055)
  t287 = extract<55:48>(v2055)
  t288 = extract<47:40>(v2055)
  t289 = extract<39:32>(v2055)
  t290 = extract<31:24>(v2055)
  t291 = extract<23:16>(v2055)
  t292 = extract<15:8>(v2055)
  t293 = extract<63:56>(v2057)
  t294 = extract<55:48>(v2057)
  t295 = extract<47:40>(v2057)
  t296 = extract<39:32>(v2057)
  t297 = extract<31:24>(v2057)
  t298 = extract<23:16>(v2057)
  t299 = extract<15:8>(v2057)
  t300 = extract<63:56>(v2403)
  t301 = extract<55:48>(v2403)
  t302 = extract<47:40>(v2403)
  t303 = extract<39:32>(v2403)
  t304 = extract<31:24>(v2403)
  t305 = extract<23:16>(v2403)
  t306 = extract<15:8>(v2403)
  t307 = extract<63:56>(v2059)
  t308 = extract<55:48>(v2059)
  t309 = extract<47:40>(v2059)
  t310 = extract<39:32>(v2059)
  t311 = extract<31:24>(v2059)
  t312 = extract<23:16>(v2059)
  t313 = extract<15:8>(v2059)
  t314 = extract<63:56>(v2049)
  t315 = extract<55:48>(v2049)
  t316 = extract<47:40>(v2049)
  t317 = extract<39:32>(v2049)
  t318 = extract<31:24>(v2049)
  t319 = extract<23:16>(v2049)
  t320 = extract<15:8>(v2049)
  t321 = extract<63:56>(v2792)
  t322 = extract<55:48>(v2792)
  t323 = extract<47:40>(v2792)
  t324 = extract<39:32>(v2792)
  t325 = extract<31:24>(v2792)
  t326 = extract<23:16>(v2792)
  t327 = extract<15:8>(v2792)
  t328 = extract<63:56>(v2985)
  t329 = extract<55:48>(v2985)
  t330 = extract<47:40>(v2985)
  t331 = extract<39:32>(v2985)
  t332 = extract<31:24>(v2985)
  t333 = extract<23:16>(v2985)
  t334 = extract<15:8>(v2985)
  t335 = extract<63:56>(v3064)
  t336 = extract<55:48>(v3064)
  t337 = extract<47:40>(v3064)
  t338 = extract<39:32>(v3064)
  t339 = extract<31:24>(v3064)
  t340 = extract<23:16>(v3064)
  t341 = extract<15:8>(v3064)
  t342 = extract<63:56>(v3077)
  t343 = extract<55:48>(v3077)
  t344 = extract<47:40>(v3077)
  t345 = extract<39:32>(v3077)
  t346 = extract<31:24>(v3077)
  t347 = extract<23:16>(v3077)
  t348 = extract<15:8>(v3077)
  t349 = extract<63:56>(v3103)
  t350 = extract<55:48>(v3103)
  t351 = extract<47:40>(v3103)
  t352 = extract<39:32>(v3103)
  t353 = extract<31:24>(v3103)
  t354 = extract<23:16>(v3103)
  t355 = extract<15:8>(v3103)
  t356 = extract<63:56>(v3116)
  t357 = extract<55:48>(v3116)
  t358 = extract<47:40>(v3116)
  t359 = extract<39:32>(v3116)
  t360 = extract<31:24>(v3116)
  t361 = extract<23:16>(v3116)
  t362 = extract<15:8>(v3116)
  t363 = extract<63:56>(v3142)
  t364 = extract<55:48>(v3142)
  t365 = extract<47:40>(v3142)
  t366 = extract<39:32>(v3142)
  t367 = extract<31:24>(v3142)
  t368 = extract<23:16>(v3142)
  t369 = extract<15:8>(v3142)
  t370 = extract<63:56>(v3168)
  t371 = extract<55:48>(v3168)
  t372 = extract<47:40>(v3168)
  t373 = extract<39:32>(v3168)
  t374 = extract<31:24>(v3168)
  t375 = extract<23:16>(v3168)
  t376 = extract<15:8>(v3168)
  t377 = extract<63:56>(v3181)
  t378 = extract<55:48>(v3181)
  t379 = extract<47:40>(v3181)
  t380 = extract<39:32>(v3181)
  t381 = extract<31:24>(v3181)
  t382 = extract<23:16>(v3181)
  t383 = extract<15:8>(v3181)
  t384 = extract<63:56>(v3194)
  t385 = extract<55:48>(v3194)
  t386 = extract<47:40>(v3194)
  t387 = extract<39:32>(v3194)
  t388 = extract<31:24>(v3194)
  t389 = extract<23:16>(v3194)
  t390 = extract<15:8>(v3194)
  t391 = extract<63:56>(v3207)
  t392 = extract<55:48>(v3207)
  t393 = extract<47:40>(v3207)
  t394 = extract<39:32>(v3207)
  t395 = extract<31:24>(v3207)
  t396 = extract<23:16>(v3207)
  t397 = extract<15:8>(v3207)
  t398 = extract<63:56>(v3220)
  t399 = extract<55:48>(v3220)
  t400 = extract<47:40>(v3220)
  t401 = extract<39:32>(v3220)
  t402 = extract<31:24>(v3220)
  t403 = extract<23:16>(v3220)
  t404 = extract<15:8>(v3220)
  t405 = extract<31:0>(v3580)
  t406 = (v3582 >> 0x1f)
  t407 = (0x1 | extract<7:0>(v3585))
  t408 = zext<?>(v3880)
  t409 = extract<63:56>(v4004)
  t410 = extract<55:48>(v4004)
  t411 = extract<47:40>(v4004)
  t412 = extract<39:32>(v4004)
  t413 = extract<31:24>(v4004)
  t414 = extract<23:16>(v4004)
  t415 = extract<15:8>(v4004)
  t416 = extract<63:56>(v4429)
  t417 = extract<55:48>(v4429)
  t418 = extract<47:40>(v4429)
  t419 = extract<39:32>(v4429)
  t420 = extract<31:24>(v4429)
  t421 = extract<23:16>(v4429)
  t422 = extract<15:8>(v4429)
  t423 = (v4524 - v4531)
  t424 = (extract<31:0>(v4543) & extract<31:0>(v4471))
  t425 = extract<63:56>(v4546)
  t426 = extract<55:48>(v4546)
  t427 = extract<47:40>(v4546)
  t428 = extract<39:32>(v4546)
  t429 = extract<31:24>(v4545)
  t430 = extract<23:16>(v4545)
  t431 = extract<15:8>(v4545)
  t432 = (v3880 & 0x1)
  t433 = zext<?>(v4890)
  t434 = extract<63:56>(v4892)
  t435 = extract<55:48>(v4892)
  t436 = extract<47:40>(v4892)
  t437 = extract<39:32>(v4892)
  t438 = extract<31:24>(v4891)
  t439 = extract<23:16>(v4891)
  t440 = extract<15:8>(v4891)
  t441 = extract<63:56>(v5595)
  t442 = extract<55:48>(v5595)
  t443 = extract<47:40>(v5595)
  t444 = extract<39:32>(v5595)
  t445 = extract<31:24>(v5595)
  t446 = extract<23:16>(v5595)
  t447 = extract<15:8>(v5595)
  t448 = extract<31:0>(v5614)
  t449 = (v5616 & 0x1302d010)
  t450 = (v5619 + v5619)
  t451 = (extract<31:0>(v5684) & 0x1d270c94)
  t452 = (v5666 - v5659)
  t453 = (extract<31:0>(v5714) | v5691)
  t454 = (v5659 - v5652)
  t455 = (extract<31:0>(v5675) + zext<?>(v5726))
  t456 = (v5732 - v5716)
  t457 = (v5741 + 0xe93864a)
  t458 = extract<63:56>(v6371)
  t459 = extract<55:48>(v6371)
  t460 = extract<47:40>(v6371)
  t461 = extract<39:32>(v6371)
  t462 = extract<31:24>(v6371)
  t463 = extract<23:16>(v6371)
  t464 = extract<15:8>(v6371)
  t465 = extract<63:56>(v6025)
  t466 = extract<55:48>(v6025)
  t467 = extract<47:40>(v6025)
  t468 = extract<39:32>(v6025)
  t469 = extract<31:24>(v6025)
  t470 = extract<23:16>(v6025)
  t471 = extract<15:8>(v6025)
  t472 = extract<63:56>(v6106)
  t473 = extract<55:48>(v6106)
  t474 = extract<47:40>(v6106)
  t475 = extract<39:32>(v6106)
  t476 = extract<31:24>(v6106)
  t477 = extract<23:16>(v6106)
  t478 = extract<15:8>(v6106)
  t479 = extract<63:56>(v6488)
  t480 = extract<55:48>(v6488)
  t481 = extract<47:40>(v6488)
  t482 = extract<39:32>(v6488)
  t483 = extract<31:24>(v6488)
  t484 = extract<23:16>(v6488)
  t485 = extract<15:8>(v6488)
  t486 = extract<63:56>(v6564)
  t487 = extract<55:48>(v6564)
  t488 = extract<47:40>(v6564)
  t489 = extract<39:32>(v6564)
  t490 = extract<31:24>(v6564)
  t491 = extract<23:16>(v6564)
  t492 = extract<15:8>(v6564)
  t493 = extract<63:56>(v6628)
  t494 = extract<55:48>(v6628)
  t495 = extract<47:40>(v6628)
  t496 = extract<39:32>(v6628)
  t497 = extract<31:24>(v6628)
  t498 = extract<23:16>(v6628)
  t499 = extract<15:8>(v6628)
  t500 = extract<63:56>(v6854)
  t501 = extract<55:48>(v6854)
  t502 = extract<47:40>(v6854)
  t503 = extract<39:32>(v6854)
  t504 = extract<31:24>(v6854)
  t505 = extract<23:16>(v6854)
  t506 = extract<15:8>(v6854)
  t507 = extract<63:56>(v6939)
  t508 = extract<55:48>(v6939)
  t509 = extract<47:40>(v6939)
  t510 = extract<39:32>(v6939)
  t511 = extract<31:24>(v6939)
  t512 = extract<23:16>(v6939)
  t513 = extract<15:8>(v6939)
  t514 = extract<63:56>(v6972)
  t515 = extract<55:48>(v6972)
  t516 = extract<47:40>(v6972)
  t517 = extract<39:32>(v6972)
  t518 = extract<31:24>(v6972)
  t519 = extract<23:16>(v6972)
  t520 = extract<15:8>(v6972)
  t521 = extract<63:56>(v7120)
  t522 = extract<55:48>(v7120)
  t523 = extract<47:40>(v7120)
  t524 = extract<39:32>(v7120)
  t525 = extract<31:24>(v7120)
  t526 = extract<23:16>(v7120)
  t527 = extract<15:8>(v7120)
  t528 = extract<63:56>(v7341)
  t529 = extract<55:48>(v7341)
  t530 = extract<47:40>(v7341)
  t531 = extract<39:32>(v7341)
  t532 = extract<31:24>(v7341)
  t533 = extract<23:16>(v7341)
  t534 = extract<15:8>(v7341)
  t535 = extract<63:56>(v7600)
  t536 = extract<55:48>(v7600)
  t537 = extract<47:40>(v7600)
  t538 = extract<39:32>(v7600)
  t539 = extract<31:24>(v7600)
  t540 = extract<23:16>(v7600)
  t541 = extract<15:8>(v7600)
  t542 = extract<63:56>(v7639)
  t543 = extract<55:48>(v7639)
  t544 = extract<47:40>(v7639)
  t545 = extract<39:32>(v7639)
  t546 = extract<31:24>(v7639)
  t547 = extract<23:16>(v7639)
  t548 = extract<15:8>(v7639)
  t549 = extract<7:0>(v7822)
  t550 = (0x2 * extract<7:0>(v7822))
  t551 = (0x3 * extract<7:0>(v7822))
  t552 = (0x4 * extract<7:0>(v7822))
  t553 = (0x5 * extract<7:0>(v7822))
  t554 = (0x6 * extract<7:0>(v7822))
  t555 = (0x7 * extract<7:0>(v7822))
  t556 = (0x8 * extract<7:0>(v7822))
  t557 = (0x9 * extract<7:0>(v7822))
  t558 = (0xa * extract<7:0>(v7822))
  t559 = (0xb * extract<7:0>(v7822))
  t560 = (0xc * extract<7:0>(v7822))
  t561 = (0xd * extract<7:0>(v7822))
  t562 = (0xe * extract<7:0>(v7822))
  t563 = (0xf * extract<7:0>(v7822))
  t564 = (0x10 * extract<7:0>(v7822))
  t565 = (0x11 * extract<7:0>(v7822))
  t566 = (0x12 * extract<7:0>(v7822))
  t567 = (0x13 * extract<7:0>(v7822))
  t568 = (0x14 * extract<7:0>(v7822))
  t569 = (0x15 * extract<7:0>(v7822))
  t570 = (0x16 * extract<7:0>(v7822))
  t571 = (0x17 * extract<7:0>(v7822))
  t572 = (0x18 * extract<7:0>(v7822))
  t573 = (0x19 * extract<7:0>(v7822))
  t574 = (0x1a * extract<7:0>(v7822))
  t575 = (0x1b * extract<7:0>(v7822))
  t576 = (0x1c * extract<7:0>(v7822))
  t577 = (0x1d * extract<7:0>(v7822))
  t578 = (0x1e * extract<7:0>(v7822))
  t579 = (0x1f * extract<7:0>(v7822))
  t580 = (0x20 * extract<7:0>(v7822))
  t581 = (0x21 * extract<7:0>(v7822))
  t582 = (0x22 * extract<7:0>(v7822))
  t583 = (0x23 * extract<7:0>(v7822))
  t584 = (0x24 * extract<7:0>(v7822))
  t585 = (0x25 * extract<7:0>(v7822))
  t586 = (0x26 * extract<7:0>(v7822))
  t587 = (0x27 * extract<7:0>(v7822))
  t588 = (0x28 * extract<7:0>(v7822))
  t589 = (0x29 * extract<7:0>(v7822))
  t590 = (0x2a * extract<7:0>(v7822))
  t591 = (0x2b * extract<7:0>(v7822))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1413347a1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14129a5a7: mov rbp, rsp
    rbp = v2770;

    // 0x14129a5b1: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x14129a5b9: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14129a5c8: sub rax, rsi
    rax = t1;

    // 0x14129a5f2: mov rdi, rdx
    rdi = v2848;

    // 0x14129a628: mov rcx, rdx
    rcx = v2910;

    // 0x14129a62b: or rcx, rdi
    rcx = v2850;

    // 0x14129a62e: imul rcx, rax
    rcx = v2798;

    // 0x14129a644: mov rdi, rdx
    rdi = v2953;

    // 0x14129a64b: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14129a653: mov rdx, rax
    rdx = v2968;

    // 0x14129a656: mov r8, rax
    r8 = v2968;

    // 0x14129a65d: sub rdx, rsi
    rdx = t2;

    // 0x14129a674: add rax, rdx
    rax = t3;

    // 0x14129a677: sub rax, rcx
    rax = t4;

    // 0x14129a684: add rdx, rax
    rdx = t5;

    // 0x14129a687: add rcx, rsi
    rcx = t6;

    // 0x14129a68a: imul rdx, rdi
    rdx = v3031;

    // 0x14129a68e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14129a699: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14129a6a2: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14129a6b7: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14129a6c3: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14129a6cf: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14129a6de: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14129a6ed: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14129a6f9: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x14129a708: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14129a717: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14129a723: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14129a72f: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14129a74e: mov rdi, r10
    rdi = v2794;

    // 0x14129a76c: mov r14, rax
    r14 = v3233;

    // 0x14129a76f: xor r14, rbx
    r14 = v3275;

    // 0x14129a776: mov rcx, r14
    rcx = v3286;

    // 0x14129a77d: mov r10, r14
    r10 = v3286;

    // 0x14129a7a5: mov rbx, rax
    rbx = v3233;

    // 0x14129a7a8: xor rbx, r11
    rbx = v3336;

    // 0x14129a7af: mov rcx, rbx
    rcx = v3347;

    // 0x14129a7b6: mov r14, rbx
    r14 = v3347;

    // 0x14129a7e1: mov r15, rax
    r15 = v3233;

    // 0x14129a7e4: xor r15, r14
    r15 = v3403;

    // 0x14129a7eb: mov rcx, r15
    rcx = v3414;

    // 0x14129a7f2: mov rbx, r15
    rbx = v3414;

    // 0x14129a810: mov r15, rax
    r15 = v3233;

    // 0x14129a813: xor r15, r14
    r15 = v3461;

    // 0x14129a81a: mov rcx, r15
    rcx = v3472;

    // 0x14129a828: mov r12, r15
    r12 = v3472;

    // 0x14129a859: mov rcx, rsi
    rcx = v3168;

    // 0x14129a863: sub rcx, rsi
    rcx = t7;

    // 0x14129a866: imul rcx, qword ptr [rbp - 0x10]
    rcx = v3559;

    // 0x14129a878: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3207;

    // 0x14129a87c: mov ebx, esi
    rbx = t8;

    // 0x14129a87e: shr ebx, 0x1f
    rbx = t9;

    // 0x14129a888: mov r8, rax
    r8 = v3233;

    // 0x14129a898: mov rsi, rax
    rsi = v3233;

    // 0x14129a920: or al, bl
    rax = t10;

    // 0x14129a932: movzx r8d, al
    r8 = t11;

    // 0x14129a936: imul rdx, r8
    rdx = t12;

    // 0x14129a93a: add r10, rdx
    r10 = t13;

    // 0x14129a93d: mov r15, qword ptr [rbp - 0x20]
    r15 = v2880;

    // 0x14129a941: imul r10, r15
    r10 = v3888;

    // 0x14129a94f: mov r12, qword ptr [rbp - 0x60]
    r12 = v2794;

    // 0x14129a956: lea rdx, [r14 + r10]
    rdx = t14;

    // 0x14129a95a: sub rax, rdx
    rax = t15;

    // 0x14129a967: add r9, rax
    r9 = t16;

    // 0x14129a977: sub rax, rdx
    rax = t17;

    // 0x14129a97a: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2848;

    // 0x14129a97e: imul r9, rsi
    r9 = v3925;

    // 0x14129a982: sub rax, r9
    rax = t18;

    // 0x14129a98f: add rdx, rax
    rdx = t19;

    // 0x14129a996: add r14, r10
    r14 = t20;

    // 0x14129a999: add r14, r9
    r14 = t21;

    // 0x14129a99c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2953;

    // 0x14129a9a0: imul rdx, rdi
    rdx = v3966;

    // 0x14129a9a4: add r14, rdx
    r14 = t22;

    // 0x14129a9d8: imul rdx, r15
    rdx = v4051;

    // 0x14129a9fc: imul r9, rsi
    r9 = v4090;

    // 0x14129aa00: mov r14, rsi
    r14 = v3950;

    // 0x14129aa06: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3129;

    // 0x14129aa33: imul rax, rdi
    rax = v4132;

    // 0x14129aa4b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3116;

    // 0x14129aa4f: mov r10, rdx
    r10 = v4191;

    // 0x14129aa52: xor r10, r9
    r10 = t23;

    // 0x14129aa55: imul r10, r9
    r10 = t24;

    // 0x14129aa59: mov rcx, r10
    rcx = v4202;

    // 0x14129aa5c: shr rcx, 0x3c
    rcx = t25;

    // 0x14129aa60: mov rsi, r10
    rsi = v4202;

    // 0x14129aa63: shr rsi, 0x20
    rsi = t26;

    // 0x14129aa67: shr rsi, cl
    rsi = t27;

    // 0x14129aa74: mov r11, rdx
    r11 = v4191;

    // 0x14129aa77: mov rdi, rdx
    rdi = v4191;

    // 0x14129aa7a: xor r11, rax
    r11 = t28;

    // 0x14129aa7d: imul r11, rax
    r11 = t29;

    // 0x14129aa81: mov rcx, r11
    rcx = v4244;

    // 0x14129aa84: shr rcx, 0x3c
    rcx = t30;

    // 0x14129aa88: mov rdx, r11
    rdx = v4244;

    // 0x14129aa8b: shr rdx, 0x20
    rdx = t31;

    // 0x14129aa8f: shr rdx, cl
    rdx = t32;

    // 0x14129aa92: xor rsi, r10
    rsi = t33;

    // 0x14129aa95: imul rsi, r9
    rsi = t34;

    // 0x14129aa99: xor rdx, r11
    rdx = t35;

    // 0x14129aa9c: imul rdx, rax
    rdx = t36;

    // 0x14129aaaa: mov r10, rdi
    r10 = v4235;

    // 0x14129aaad: xor r10, rax
    r10 = t37;

    // 0x14129aab0: imul r10, rax
    r10 = t38;

    // 0x14129aab4: mov rcx, r10
    rcx = v4306;

    // 0x14129aab7: shr rcx, 0x3c
    rcx = t39;

    // 0x14129aabb: mov r9, r10
    r9 = v4306;

    // 0x14129aabe: shr r9, 0x20
    r9 = t40;

    // 0x14129aac2: shr r9, cl
    r9 = t41;

    // 0x14129aac5: xor r9, r10
    r9 = t42;

    // 0x14129aac8: imul r9, rax
    r9 = t43;

    // 0x14129aacc: xor r9, rdx
    r9 = t44;

    // 0x14129aad9: mov r10, rdi
    r10 = v4235;

    // 0x14129aadc: xor r10, rax
    r10 = t45;

    // 0x14129aadf: imul r10, rax
    r10 = t46;

    // 0x14129aae3: mov rcx, r10
    rcx = v4364;

    // 0x14129aae6: shr rcx, 0x3c
    rcx = t47;

    // 0x14129aaea: mov r11, r10
    r11 = v4364;

    // 0x14129aaed: shr r11, 0x20
    r11 = t48;

    // 0x14129aaf1: shr r11, cl
    r11 = t49;

    // 0x14129aafe: xor rcx, r9
    rcx = t50;

    // 0x14129ab01: xor r11, r10
    r11 = t51;

    // 0x14129ab04: imul r11, rax
    r11 = t52;

    // 0x14129ab08: xor r11, rdx
    r11 = t53;

    // 0x14129ab15: xor rax, r11
    rax = t54;

    // 0x14129ab18: xor rsi, rdx
    rsi = t55;

    // 0x14129ab2c: add r9, rsi
    r9 = t56;

    // 0x14129ab31: or rax, rcx
    rax = t57;

    // 0x14129ab34: sete bl
    rbx = t58;

    // 0x14129ab41: mov r10, rdi
    r10 = v4235;

    // 0x14129ab44: xor r10, rax
    r10 = t59;

    // 0x14129ab47: imul r10, rax
    r10 = t60;

    // 0x14129ab4b: mov rcx, r10
    rcx = v4484;

    // 0x14129ab4e: shr rcx, 0x3c
    rcx = t61;

    // 0x14129ab52: mov r11, r10
    r11 = v4484;

    // 0x14129ab55: shr r11, 0x20
    r11 = t62;

    // 0x14129ab59: shr r11, cl
    r11 = t63;

    // 0x14129ab5c: xor r11, r10
    r11 = t64;

    // 0x14129ab5f: imul r11, rax
    r11 = t65;

    // 0x14129ab63: xor r11, rdx
    r11 = t66;

    // 0x14129ab78: sete al
    rax = t67;

    // 0x14129ab7b: and eax, ebx
    rax = t68;

    // 0x14129ab81: imul r9, rax
    r9 = t69;

    // 0x14129ab88: mov rcx, r15
    rcx = v3896;

    // 0x14129ab9b: sub rsi, r9
    rsi = t70;

    // 0x14129ab9e: imul rsi, rax
    rsi = v4592;

    // 0x14129aba2: add rsi, r9
    rsi = t71;

    // 0x14129aba5: and r8b, cl
    r8 = t72;

    // 0x14129abb2: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3090;

    // 0x14129abb6: mov r9, rbx
    r9 = v4621;

    // 0x14129abc0: mov rcx, r9
    rcx = v4632;

    // 0x14129abc7: mov rdx, r9
    rdx = v4632;

    // 0x14129abdb: mov r10, rbx
    r10 = v4621;

    // 0x14129abe5: mov rcx, r10
    rcx = v4672;

    // 0x14129abec: mov r11, r10
    r11 = v4672;

    // 0x14129ac1e: mov r9, rbx
    r9 = v4621;

    // 0x14129ac28: mov rcx, r9
    rcx = v4750;

    // 0x14129ac2f: mov r11, r9
    r11 = v4750;

    // 0x14129ac5a: mov r9, rbx
    r9 = v4621;

    // 0x14129ac64: mov rcx, r9
    rcx = v4817;

    // 0x14129ac6b: mov r11, r9
    r11 = v4817;

    // 0x14129ac99: sub rdi, rsi
    rdi = t73;

    // 0x14129ac9c: movzx ecx, r8b
    rcx = t74;

    // 0x14129aca7: imul rdi, rcx
    rdi = t75;

    // 0x14129acb1: lea r9, [rsi + rdi]
    r9 = t76;

    // 0x14129acbf: sub r8, r9
    r8 = t77;

    // 0x14129acc2: neg r9
    r9 = t78;

    // 0x14129accc: imul r8, rcx
    r8 = v4922;

    // 0x14129acd8: mov r11, rcx
    r11 = v4969;

    // 0x14129ace5: mov r10, rbx
    r10 = v4621;

    // 0x14129acef: mov rcx, r10
    rcx = v4984;

    // 0x14129acf2: mov rbx, r10
    rbx = v4984;

    // 0x14129ad00: mov rcx, r11
    rcx = v4971;

    // 0x14129ad14: sub r10, rsi
    r10 = t79;

    // 0x14129ad17: sub r10, rdi
    r10 = t80;

    // 0x14129ad1a: sub r10, r8
    r10 = t81;

    // 0x14129ad27: add r11, r10
    r11 = t82;

    // 0x14129ad2e: lea r14, [r8 + r11]
    r14 = v4951;

    // 0x14129ad32: sub r9, r14
    r9 = t83;

    // 0x14129ad3f: add r13, r9
    r13 = t84;

    // 0x14129ad4c: mov r15, qword ptr [rbp - 0x28]
    r15 = v3155;

    // 0x14129ad50: mov r9, r15
    r9 = v5111;

    // 0x14129ad53: xor r9, rdx
    r9 = v5109;

    // 0x14129ad5a: mov rcx, r9
    rcx = v5122;

    // 0x14129ad61: mov rax, r9
    rax = v5122;

    // 0x14129ad78: mov rbx, r15
    rbx = v5111;

    // 0x14129ad7b: xor rbx, r10
    rbx = v5158;

    // 0x14129ad82: mov rcx, rbx
    rcx = v5169;

    // 0x14129ad89: mov r9, rbx
    r9 = v5169;

    // 0x14129ad90: shr r9, cl
    r9 = v5184;

    // 0x14129adab: mov r10, r15
    r10 = v5111;

    // 0x14129adae: xor r10, rdx
    r10 = v5220;

    // 0x14129adb5: mov rcx, r10
    rcx = v5231;

    // 0x14129adbc: mov rbx, r10
    rbx = v5231;

    // 0x14129adea: mov rax, r12
    rax = v3904;

    // 0x14129adf7: mov rax, qword ptr [rbp - 0x10]
    rax = v2953;

    // 0x14129ae07: imul r13, rdx
    r13 = v5101;

    // 0x14129ae1d: mov rdx, r15
    rdx = v5111;

    // 0x14129ae20: xor r15, r10
    r15 = v5355;

    // 0x14129ae27: mov rcx, r15
    rcx = v5366;

    // 0x14129ae2e: mov r12, r15
    r12 = v5366;

    // 0x14129ae54: mov r15, rax
    r15 = v5430;

    // 0x14129ae61: xor rdx, r10
    rdx = v5434;

    // 0x14129ae68: mov rcx, rdx
    rcx = v5443;

    // 0x14129ae6f: mov r12, rdx
    r12 = v5443;

    // 0x14129ae89: sub r12, rsi
    r12 = t85;

    // 0x14129ae8c: sub r12, rdi
    r12 = t86;

    // 0x14129ae8f: sub r12, r8
    r12 = t87;

    // 0x14129ae92: sub r12, r11
    r12 = v5515;

    // 0x14129ae95: sub r12, r13
    r12 = t88;

    // 0x14129aea2: add rax, r12
    rax = t89;

    // 0x14129aea5: add rsi, qword ptr [rbp - 0xa8]
    rsi = t90;

    // 0x14129aeac: add rsi, rdi
    rsi = t91;

    // 0x14129aeaf: add rsi, r14
    rsi = t92;

    // 0x14129aeb2: add rsi, r13
    rsi = t93;

    // 0x14129aec3: add rsi, rcx
    rsi = t94;

    // 0x14129aec6: add rsi, rax
    rsi = v5587;

    // 0x14129aecd: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3116;

    // 0x14129aed1: mov eax, edx
    rax = t95;

    // 0x14129aed3: and eax, 0x1302d010
    rax = t96;

    // 0x14129aed8: add eax, eax
    rax = t97;

    // 0x14129aeda: lea rcx, [rdx + 0x1302d010]
    rcx = t98;

    // 0x14129aee1: mov rsi, rcx
    rsi = v5636;

    // 0x14129aee4: sub rcx, rax
    rcx = t99;

    // 0x14129aef1: mov r8, rdx
    r8 = v5614;

    // 0x14129aef4: and r8, rax
    r8 = t100;

    // 0x14129aef7: and rsi, rax
    rsi = t101;

    // 0x14129aefa: and rcx, rax
    rcx = t102;

    // 0x14129aefd: mov rdi, rdx
    rdi = v5614;

    // 0x14129af00: shr rdi, 0x23
    rdi = t103;

    // 0x14129af04: mov rax, rdx
    rax = v5614;

    // 0x14129af07: shr rax, 0x22
    rax = t104;

    // 0x14129af0b: and eax, 0x1d270c94
    rax = t105;

    // 0x14129af15: seta bl
    rbx = t106;

    // 0x14129af18: or ebx, eax
    rbx = t107;

    // 0x14129af1d: adc edi, 0
    rdi = t108;

    // 0x14129af20: sub edi, ebx
    rdi = t109;

    // 0x14129af22: add edi, 0xe93864a
    rdi = t110;

    // 0x14129af28: shl rdi, 0x23
    rdi = t111;

    // 0x14129af2c: or rdi, rcx
    rdi = t112;

    // 0x14129af2f: mov r8, qword ptr [rbp - 0x58]
    r8 = v3064;

    // 0x14129af33: sub r8, rdi
    r8 = t113;

    // 0x14129af36: mov rax, r8
    rax = v5775;

    // 0x14129af39: imul rax, qword ptr [rbp - 0x48]
    rax = t114;

    // 0x14129af3e: lea rcx, [rax + rdi]
    rcx = t115;

    // 0x14129af42: mov r11, qword ptr [rbp - 0x50]
    r11 = v3194;

    // 0x14129af46: sub r11, rcx
    r11 = t116;

    // 0x14129af49: imul r11, qword ptr [rbp - 0x40]
    r11 = v5793;

    // 0x14129af4e: add rax, r11
    rax = t117;

    // 0x14129af51: sub r8, rax
    r8 = t118;

    // 0x14129af54: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4892;

    // 0x14129af5b: imul rsi, r8
    rsi = t119;

    // 0x14129af5f: mov r9, r8
    r9 = v5813;

    // 0x14129af6c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2794;

    // 0x14129af77: mov rax, qword ptr [rbp - 0x38]
    rax = v2968;

    // 0x14129af82: sub r8, rcx
    r8 = t120;

    // 0x14129af85: sub r8, r11
    r8 = t121;

    // 0x14129af88: sub r8, rsi
    r8 = t122;

    // 0x14129af95: add r8, rax
    r8 = t123;

    // 0x14129af98: imul r8, qword ptr [rbp - 0x20]
    r8 = v5898;

    // 0x14129af9d: lea r10, [rcx + r11]
    r10 = t124;

    // 0x14129afa1: lea rax, [rsi + r8]
    rax = t125;

    // 0x14129afa5: add r10, rax
    r10 = t126;

    // 0x14129afa8: sub r9, rax
    r9 = t127;

    // 0x14129afab: or r15, qword ptr [rbp - 0xb8]
    r15 = v5322;

    // 0x14129afbf: sub rax, rcx
    rax = t128;

    // 0x14129afc2: sub rax, r11
    rax = t129;

    // 0x14129afc5: sub rax, rsi
    rax = t130;

    // 0x14129afc8: sub rax, r8
    rax = t131;

    // 0x14129afcb: mov r14, qword ptr [rbp - 0x18]
    r14 = v5015;

    // 0x14129afd3: add r10, r9
    r10 = v5914;

    // 0x14129afd6: sub rax, r9
    rax = v5970;

    // 0x14129afe3: add r11, rax
    r11 = t132;

    // 0x14129afea: imul r11, r15
    r11 = v6002;

    // 0x14129afee: add r11, r10
    r11 = t133;

    // 0x14129affa: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3077;

    // 0x14129b001: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3207;

    // 0x14129b005: sub rcx, rdx
    rcx = t134;

    // 0x14129b010: or r14, r13
    r14 = v6058;

    // 0x14129b017: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3622;

    // 0x14129b01b: sub rsi, rdx
    rsi = t135;

    // 0x14129b01e: sub rsi, rcx
    rsi = v6078;

    // 0x14129b021: add rcx, rdx
    rcx = v6046;

    // 0x14129b024: imul rsi, r15
    rsi = v6086;

    // 0x14129b028: add rsi, rcx
    rsi = t136;

    // 0x14129b02b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3155;

    // 0x14129b02f: mov rax, rdx
    rax = v6114;

    // 0x14129b036: mov r15, qword ptr [rbp - 0x98]
    r15 = v3103;

    // 0x14129b041: mov r9, r15
    r9 = v6125;

    // 0x14129b044: shr r9, 0x22
    r9 = t137;

    // 0x14129b04c: add r9, rax
    r9 = v6127;

    // 0x14129b05c: mov rax, rdx
    rax = v6114;

    // 0x14129b062: and rcx, r15
    rcx = t138;

    // 0x14129b068: mov r8, r9
    r8 = v6144;

    // 0x14129b073: add r8, rax
    r8 = v6177;

    // 0x14129b083: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4004;

    // 0x14129b08a: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4170;

    // 0x14129b09f: mov rcx, r8
    rcx = v6198;

    // 0x14129b0a5: add rcx, rcx
    rcx = v6235;

    // 0x14129b0a8: add rax, r8
    rax = v6231;

    // 0x14129b0ab: mov rdx, rax
    rdx = v6250;

    // 0x14129b0ae: sub rax, rcx
    rax = v6250;

    // 0x14129b0b5: mov rcx, r8
    rcx = v6198;

    // 0x14129b0cd: mov rcx, r8
    rcx = v6198;

    // 0x14129b0f4: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x14129b0fb: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5595;

    // 0x14129b122: sub r15, r9
    r15 = t139;

    // 0x14129b129: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2792;

    // 0x14129b12d: sub rcx, r9
    rcx = t140;

    // 0x14129b130: sub rcx, r15
    rcx = v6458;

    // 0x14129b133: add r15, r9
    r15 = v6437;

    // 0x14129b136: mov r11, qword ptr [rbp - 0x10]
    r11 = v5930;

    // 0x14129b13a: imul rcx, r11
    rcx = v6466;

    // 0x14129b13e: add rcx, r15
    rcx = t141;

    // 0x14129b146: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3116;

    // 0x14129b14a: sub rcx, rdi
    rcx = t142;

    // 0x14129b14d: mov r8, qword ptr [rbp - 0x48]
    r8 = v4546;

    // 0x14129b151: mov rax, r8
    rax = v6517;

    // 0x14129b154: or rax, qword ptr [rbp - 0x20]
    rax = t143;

    // 0x14129b158: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4572;

    // 0x14129b15c: or rax, rsi
    rax = t144;

    // 0x14129b15f: or rax, r11
    rax = t145;

    // 0x14129b162: or rax, qword ptr [rbp - 0x18]
    rax = v6537;

    // 0x14129b166: mov r10, qword ptr [rbp - 0x88]
    r10 = v4892;

    // 0x14129b16d: or rax, r10
    rax = t146;

    // 0x14129b170: imul rax, rcx
    rax = t147;

    // 0x14129b174: add rax, rdi
    rax = t148;

    // 0x14129b189: mov r15, qword ptr [rbp - 0x60]
    r15 = v2794;

    // 0x14129b19d: mov rax, qword ptr [rbp - 0x38]
    rax = v2968;

    // 0x14129b1a4: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3142;

    // 0x14129b1ab: sub rax, rcx
    rax = t149;

    // 0x14129b1ae: imul rax, r11
    rax = v6616;

    // 0x14129b1b2: add rax, rcx
    rax = t150;

    // 0x14129b1ca: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3155;

    // 0x14129b1de: mov rdi, rcx
    rdi = v6668;

    // 0x14129b1e1: mov r11, rcx
    r11 = v6668;

    // 0x14129b1e4: imul rdi, r8
    rdi = t151;

    // 0x14129b1e8: add rax, rdi
    rax = t152;

    // 0x14129b1eb: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3622;

    // 0x14129b1ef: sub rcx, rax
    rcx = t153;

    // 0x14129b1f2: add rcx, r14
    rcx = t154;

    // 0x14129b1f5: imul rcx, rsi
    rcx = v6702;

    // 0x14129b1f9: add rdi, rcx
    rdi = t155;

    // 0x14129b1fc: sub r11, rdi
    r11 = t156;

    // 0x14129b20c: mov rdi, r10
    rdi = v6551;

    // 0x14129b20f: imul rdi, r11
    rdi = t157;

    // 0x14129b213: sub rsi, rax
    rsi = t158;

    // 0x14129b216: sub rsi, rcx
    rsi = t159;

    // 0x14129b219: sub rsi, rdi
    rsi = t160;

    // 0x14129b226: add r8, rsi
    r8 = t161;

    // 0x14129b229: add rcx, rax
    rcx = t162;

    // 0x14129b22c: sub r11, rdi
    r11 = t163;

    // 0x14129b22f: add rcx, rdi
    rcx = t164;

    // 0x14129b232: mov rax, qword ptr [rbp - 0x20]
    rax = v4938;

    // 0x14129b236: imul r8, rax
    r8 = v6771;

    // 0x14129b23a: sub r11, r8
    r11 = t165;

    // 0x14129b23d: add rcx, r8
    rcx = t166;

    // 0x14129b24a: add rsi, rcx
    rsi = t167;

    // 0x14129b24d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5930;

    // 0x14129b251: mov rcx, rdi
    rcx = v6835;

    // 0x14129b254: mov r14, qword ptr [rbp - 0x18]
    r14 = v5015;

    // 0x14129b258: or rcx, r14
    rcx = v6837;

    // 0x14129b25b: imul r11, rcx
    r11 = v6809;

    // 0x14129b25f: mov r8, rcx
    r8 = v6841;

    // 0x14129b262: add rsi, r11
    rsi = t168;

    // 0x14129b26d: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3168;

    // 0x14129b274: sub rcx, qword ptr [rbp - 0x38]
    rcx = t169;

    // 0x14129b278: sub rcx, qword ptr [rbp - 0x50]
    rcx = t170;

    // 0x14129b27c: mov rsi, rcx
    rsi = v6883;

    // 0x14129b289: add rcx, rsi
    rcx = t171;

    // 0x14129b28c: or r13, r8
    r13 = v6852;

    // 0x14129b28f: mov r15, r8
    r15 = v6852;

    // 0x14129b296: imul r13, rcx
    r13 = v6895;

    // 0x14129b29a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5853;

    // 0x14129b2ab: add rcx, r13
    rcx = t172;

    // 0x14129b2b6: add rdx, qword ptr [rbp - 0xf8]
    rdx = t173;

    // 0x14129b2bd: imul rdx, rdi
    rdx = v6958;

    // 0x14129b2c1: mov r13, rdi
    r13 = v6835;

    // 0x14129b2c4: add rdx, qword ptr [rbp - 0x80]
    rdx = t174;

    // 0x14129b2da: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3181;

    // 0x14129b2e1: imul rdx, r8
    rdx = t175;

    // 0x14129b2e5: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4546;

    // 0x14129b2e9: imul rsi, r8
    rsi = t176;

    // 0x14129b2f7: imul rcx, rsi
    rcx = t177;

    // 0x14129b2fb: add rcx, rdx
    rcx = t178;

    // 0x14129b308: imul rdi, rsi
    rdi = t179;

    // 0x14129b316: imul rdx, r8
    rdx = t180;

    // 0x14129b324: imul rsi, r8
    rsi = t181;

    // 0x14129b328: add rdx, rdi
    rdx = t182;

    // 0x14129b32b: add rsi, rdi
    rsi = t183;

    // 0x14129b32e: mov rdi, rdx
    rdi = v7037;

    // 0x14129b331: imul rdi, qword ptr [rbp - 0x40]
    rdi = v7053;

    // 0x14129b336: add rcx, rdi
    rcx = t184;

    // 0x14129b339: sub rsi, rdi
    rsi = t185;

    // 0x14129b33c: sub rdx, rdi
    rdx = t186;

    // 0x14129b33f: mov r11, r10
    r11 = v6551;

    // 0x14129b342: imul rsi, r10
    rsi = t187;

    // 0x14129b346: add rcx, rsi
    rcx = t188;

    // 0x14129b349: sub rdx, rsi
    rdx = t189;

    // 0x14129b34c: mov rsi, r15
    rsi = v6910;

    // 0x14129b34f: mov r15, rax
    r15 = v6803;

    // 0x14129b355: imul rdx, rsi
    rdx = v7097;

    // 0x14129b359: add rdx, rcx
    rdx = t190;

    // 0x14129b364: mov r10, r12
    r10 = v6369;

    // 0x14129b36c: mov r8, qword ptr [rbp - 0x78]
    r8 = v3622;

    // 0x14129b38d: mov rdx, rsi
    rdx = v7188;

    // 0x14129b3c7: or rbx, qword ptr [rbp - 0x108]
    rbx = v2910;

    // 0x14129b3ce: mov rax, qword ptr [rbp - 0x70]
    rax = v3207;

    // 0x14129b3d2: sub rax, rdx
    rax = t191;

    // 0x14129b3d5: or rbx, r15
    rbx = v7107;

    // 0x14129b3d8: mov r12, r15
    r12 = v7107;

    // 0x14129b3db: or rbx, r14
    rbx = v7307;

    // 0x14129b3e1: or rbx, r11
    rbx = t192;

    // 0x14129b3e4: imul rbx, rax
    rbx = t193;

    // 0x14129b3e8: add rbx, rdx
    rbx = t194;

    // 0x14129b3f2: mov r13, qword ptr [rbp - 0x100]
    r13 = v3220;

    // 0x14129b3f9: mov r14, qword ptr [rbp - 0x98]
    r14 = v3103;

    // 0x14129b400: sub r13, r14
    r13 = t195;

    // 0x14129b40d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4546;

    // 0x14129b411: imul rsi, rcx
    rsi = t196;

    // 0x14129b41f: imul rdi, rcx
    rdi = t197;

    // 0x14129b423: imul rcx, r13
    rcx = t198;

    // 0x14129b427: add r14, rcx
    r14 = t199;

    // 0x14129b42a: sub rdx, r14
    rdx = t200;

    // 0x14129b42d: mov rax, qword ptr [rbp - 0x40]
    rax = v4572;

    // 0x14129b431: imul rdx, rax
    rdx = v7398;

    // 0x14129b435: add rcx, rdx
    rcx = t201;

    // 0x14129b438: sub r13, rcx
    r13 = t202;

    // 0x14129b445: add rcx, rdi
    rcx = t203;

    // 0x14129b448: imul rcx, rax
    rcx = v7430;

    // 0x14129b456: mov r15, qword ptr [rbp - 0xd8]
    r15 = v4429;

    // 0x14129b45d: sub r10, r15
    r10 = t204;

    // 0x14129b460: imul r10, r11
    r10 = t205;

    // 0x14129b464: sub rdi, rcx
    rdi = t206;

    // 0x14129b471: add r8, rdi
    r8 = t207;

    // 0x14129b474: add r8, 0x45740
    r8 = t208;

    // 0x14129b47b: imul r8, r11
    r8 = t209;

    // 0x14129b47f: imul r11, r13
    r11 = t210;

    // 0x14129b483: mov rax, r14
    rax = v7390;

    // 0x14129b486: sub r9, r14
    r9 = t211;

    // 0x14129b489: sub r9, rdx
    r9 = t212;

    // 0x14129b48c: sub r9, r11
    r9 = t213;

    // 0x14129b48f: imul r9, r12
    r9 = v7510;

    // 0x14129b493: lea rbx, [r14 + rdx]
    rbx = t214;

    // 0x14129b497: lea r14, [r11 + r9]
    r14 = t215;

    // 0x14129b49b: add rbx, r14
    rbx = t216;

    // 0x14129b49e: sub r13, r14
    r13 = t217;

    // 0x14129b4a6: mov r14, qword ptr [rbp - 0x80]
    r14 = v2792;

    // 0x14129b4aa: sub r14, rax
    r14 = t218;

    // 0x14129b4ad: sub r14, rdx
    r14 = t219;

    // 0x14129b4b0: sub r14, r11
    r14 = t220;

    // 0x14129b4b3: sub r14, r9
    r14 = t221;

    // 0x14129b4b6: add rbx, r13
    rbx = v7526;

    // 0x14129b4b9: sub r14, r13
    r14 = v7572;

    // 0x14129b4bc: imul r14, qword ptr [rbp - 0x10]
    r14 = v7588;

    // 0x14129b4c1: add r14, rbx
    r14 = t222;

    // 0x14129b4c4: mov rax, qword ptr [rbp - 0x90]
    rax = v2673;

    // 0x14129b4d2: add r15, qword ptr [rbp - 0xa8]
    r15 = t223;

    // 0x14129b4e3: add rdx, r15
    rdx = t224;

    // 0x14129b4e6: add rdx, r10
    rdx = t225;

    // 0x14129b4f0: mov r10, rax
    r10 = v7608;

    // 0x14129b4f3: sub rdi, r8
    rdi = t226;

    // 0x14129b500: add rdx, rdi
    rdx = t227;

    // 0x14129b503: imul rdx, r12
    rdx = v7670;

    // 0x14129b507: sub rdi, rdx
    rdi = t228;

    // 0x14129b514: add r9, rdi
    r9 = t229;

    // 0x14129b517: imul r9, qword ptr [rbp - 0x28]
    r9 = v7692;

    // 0x14129b51c: add rsi, qword ptr [rbp - 0xa0]
    rsi = t230;

    // 0x14129b523: add rsi, rcx
    rsi = t231;

    // 0x14129b526: add rsi, r8
    rsi = t232;

    // 0x14129b529: add rsi, rdx
    rsi = t233;

    // 0x14129b52c: add rsi, r9
    rsi = t234;

    // 0x14129b539: add rax, rsi
    rax = t235;

    // 0x14129b53c: add rax, qword ptr [rbp - 0x30]
    rax = t236;

    // 0x14129b540: mov r12, r10
    r12 = v7658;

    // 0x14129b54a: pop rbp
    rbp = v2057;

    // 0x14043665c: mov rsp, r12
    rsp = v7762;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6025;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6106;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6488;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6564;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6628;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6854;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6939;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6972;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7120;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7341;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7600;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043666c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t237;
    *(uint8_t*)0x7fff001fee4e = t238;
    *(uint8_t*)0x7fff001fee4d = t239;
    *(uint8_t*)0x7fff001fee4c = t240;
    *(uint8_t*)0x7fff001fee4b = t241;
    *(uint8_t*)0x7fff001fee4a = t242;
    *(uint8_t*)0x7fff001fee49 = t243;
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
    *(uint8_t*)0x7fff001fee77 = t244;
    *(uint8_t*)0x7fff001fee76 = t245;
    *(uint8_t*)0x7fff001fee75 = t246;
    *(uint8_t*)0x7fff001fee74 = t247;
    *(uint8_t*)0x7fff001fee73 = t248;
    *(uint8_t*)0x7fff001fee72 = t249;
    *(uint8_t*)0x7fff001fee71 = t250;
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
    *(uint8_t*)0x7fff001fee97 = t251;
    *(uint8_t*)0x7fff001fee96 = t252;
    *(uint8_t*)0x7fff001fee95 = t253;
    *(uint8_t*)0x7fff001fee94 = t254;
    *(uint8_t*)0x7fff001fee93 = t255;
    *(uint8_t*)0x7fff001fee92 = t256;
    *(uint8_t*)0x7fff001fee91 = t257;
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
    *(uint8_t*)0x7fff001feecf = t258;
    *(uint8_t*)0x7fff001feece = t259;
    *(uint8_t*)0x7fff001feecd = t260;
    *(uint8_t*)0x7fff001feecc = t261;
    *(uint8_t*)0x7fff001feecb = t262;
    *(uint8_t*)0x7fff001feeca = t263;
    *(uint8_t*)0x7fff001feec9 = t264;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t265;
    *(uint8_t*)0x7fff001fee26 = t266;
    *(uint8_t*)0x7fff001fee25 = t267;
    *(uint8_t*)0x7fff001fee24 = t268;
    *(uint8_t*)0x7fff001fee23 = t269;
    *(uint8_t*)0x7fff001fee22 = t270;
    *(uint8_t*)0x7fff001fee21 = t271;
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
    *(uint8_t*)0x7fff001fef2f = t272;
    *(uint8_t*)0x7fff001fef2e = t273;
    *(uint8_t*)0x7fff001fef2d = t274;
    *(uint8_t*)0x7fff001fef2c = t275;
    *(uint8_t*)0x7fff001fef2b = t276;
    *(uint8_t*)0x7fff001fef2a = t277;
    *(uint8_t*)0x7fff001fef29 = t278;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t279;
    *(uint8_t*)0x7fff001fef3e = t280;
    *(uint8_t*)0x7fff001fef3d = t281;
    *(uint8_t*)0x7fff001fef3c = t282;
    *(uint8_t*)0x7fff001fef3b = t283;
    *(uint8_t*)0x7fff001fef3a = t284;
    *(uint8_t*)0x7fff001fef39 = t285;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t286;
    *(uint8_t*)0x7fff001fef46 = t287;
    *(uint8_t*)0x7fff001fef45 = t288;
    *(uint8_t*)0x7fff001fef44 = t289;
    *(uint8_t*)0x7fff001fef43 = t290;
    *(uint8_t*)0x7fff001fef42 = t291;
    *(uint8_t*)0x7fff001fef41 = t292;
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
    *(uint8_t*)0x7fff001fef67 = t293;
    *(uint8_t*)0x7fff001fef66 = t294;
    *(uint8_t*)0x7fff001fef65 = t295;
    *(uint8_t*)0x7fff001fef64 = t296;
    *(uint8_t*)0x7fff001fef63 = t297;
    *(uint8_t*)0x7fff001fef62 = t298;
    *(uint8_t*)0x7fff001fef61 = t299;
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
    *(uint8_t*)0x7fff001fef97 = t300;
    *(uint8_t*)0x7fff001fef96 = t301;
    *(uint8_t*)0x7fff001fef95 = t302;
    *(uint8_t*)0x7fff001fef94 = t303;
    *(uint8_t*)0x7fff001fef93 = t304;
    *(uint8_t*)0x7fff001fef92 = t305;
    *(uint8_t*)0x7fff001fef91 = t306;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t307;
    *(uint8_t*)0x7fff001fef9e = t308;
    *(uint8_t*)0x7fff001fef9d = t309;
    *(uint8_t*)0x7fff001fef9c = t310;
    *(uint8_t*)0x7fff001fef9b = t311;
    *(uint8_t*)0x7fff001fef9a = t312;
    *(uint8_t*)0x7fff001fef99 = t313;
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
    *(uint8_t*)0x7fff001fefb7 = t314;
    *(uint8_t*)0x7fff001fefb6 = t315;
    *(uint8_t*)0x7fff001fefb5 = t316;
    *(uint8_t*)0x7fff001fefb4 = t317;
    *(uint8_t*)0x7fff001fefb3 = t318;
    *(uint8_t*)0x7fff001fefb2 = t319;
    *(uint8_t*)0x7fff001fefb1 = t320;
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

    // 0x140482f0a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1413347b2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1413347c3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14129a5a6: push rbp
    *(uint8_t*)0x7fff001fee37 = t293;
    *(uint8_t*)0x7fff001fee36 = t294;
    *(uint8_t*)0x7fff001fee35 = t295;
    *(uint8_t*)0x7fff001fee34 = t296;
    *(uint8_t*)0x7fff001fee33 = t297;
    *(uint8_t*)0x7fff001fee32 = t298;
    *(uint8_t*)0x7fff001fee31 = t299;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14129a5cb: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t321;
    *(uint8_t*)0x7fff001fedb6 = t322;
    *(uint8_t*)0x7fff001fedb5 = t323;
    *(uint8_t*)0x7fff001fedb4 = t324;
    *(uint8_t*)0x7fff001fedb3 = t325;
    *(uint8_t*)0x7fff001fedb2 = t326;
    *(uint8_t*)0x7fff001fedb1 = t327;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x14129a5d9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5275d1f94a833957;

    // 0x14129a5dc: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14129a5ec: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5275d1f94a833958;

    // 0x14129a5f5: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2848;

    // 0x14129a605: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xaa04ed67f4f4076a;

    // 0x14129a60b: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2880;

    // 0x14129a61b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xaa04ed67f4f40769;

    // 0x14129a621: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2910;

    // 0x14129a63e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1b3299c9d37b42ac;

    // 0x14129a647: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2953;

    // 0x14129a659: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v2968;

    // 0x14129a660: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t328;
    *(uint8_t*)0x7fff001fed3e = t329;
    *(uint8_t*)0x7fff001fed3d = t330;
    *(uint8_t*)0x7fff001fed3c = t331;
    *(uint8_t*)0x7fff001fed3b = t332;
    *(uint8_t*)0x7fff001fed3a = t333;
    *(uint8_t*)0x7fff001fed39 = t334;
    *(uint64_t*)0x7fff001fed38 = v2985;

    // 0x14129a692: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x87;
    *(uint8_t*)0x7fff001fed8e = 0xe9;
    *(uint8_t*)0x7fff001fed8d = 0xa5;
    *(uint8_t*)0x7fff001fed8c = 0x4d;
    *(uint8_t*)0x7fff001fed8b = 0xc6;
    *(uint8_t*)0x7fff001fed8a = 0x23;
    *(uint8_t*)0x7fff001fed89 = 0xab;
    *(uint64_t*)0x7fff001fed88 = v3051;

    // 0x14129a69e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t335;
    *(uint8_t*)0x7fff001fedde = t336;
    *(uint8_t*)0x7fff001feddd = t337;
    *(uint8_t*)0x7fff001feddc = t338;
    *(uint8_t*)0x7fff001feddb = t339;
    *(uint8_t*)0x7fff001fedda = t340;
    *(uint8_t*)0x7fff001fedd9 = t341;
    *(uint64_t*)0x7fff001fedd8 = v3064;

    // 0x14129a6a7: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t342;
    *(uint8_t*)0x7fff001fed66 = t343;
    *(uint8_t*)0x7fff001fed65 = t344;
    *(uint8_t*)0x7fff001fed64 = t345;
    *(uint8_t*)0x7fff001fed63 = t346;
    *(uint8_t*)0x7fff001fed62 = t347;
    *(uint8_t*)0x7fff001fed61 = t348;
    *(uint64_t*)0x7fff001fed60 = v3077;

    // 0x14129a6b3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3090;

    // 0x14129a6bc: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t349;
    *(uint8_t*)0x7fff001fed9e = t350;
    *(uint8_t*)0x7fff001fed9d = t351;
    *(uint8_t*)0x7fff001fed9c = t352;
    *(uint8_t*)0x7fff001fed9b = t353;
    *(uint8_t*)0x7fff001fed9a = t354;
    *(uint8_t*)0x7fff001fed99 = t355;
    *(uint64_t*)0x7fff001fed98 = v3103;

    // 0x14129a6cb: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t356;
    *(uint8_t*)0x7fff001fedce = t357;
    *(uint8_t*)0x7fff001fedcd = t358;
    *(uint8_t*)0x7fff001fedcc = t359;
    *(uint8_t*)0x7fff001fedcb = t360;
    *(uint8_t*)0x7fff001fedca = t361;
    *(uint8_t*)0x7fff001fedc9 = t362;
    *(uint64_t*)0x7fff001fedc8 = v3116;

    // 0x14129a6d7: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3129;

    // 0x14129a6e6: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t363;
    *(uint8_t*)0x7fff001fed4e = t364;
    *(uint8_t*)0x7fff001fed4d = t365;
    *(uint8_t*)0x7fff001fed4c = t366;
    *(uint8_t*)0x7fff001fed4b = t367;
    *(uint8_t*)0x7fff001fed4a = t368;
    *(uint8_t*)0x7fff001fed49 = t369;
    *(uint64_t*)0x7fff001fed48 = v3142;

    // 0x14129a6f5: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3155;

    // 0x14129a701: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t370;
    *(uint8_t*)0x7fff001fed56 = t371;
    *(uint8_t*)0x7fff001fed55 = t372;
    *(uint8_t*)0x7fff001fed54 = t373;
    *(uint8_t*)0x7fff001fed53 = t374;
    *(uint8_t*)0x7fff001fed52 = t375;
    *(uint8_t*)0x7fff001fed51 = t376;
    *(uint64_t*)0x7fff001fed50 = v3168;

    // 0x14129a710: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t377;
    *(uint8_t*)0x7fff001fed46 = t378;
    *(uint8_t*)0x7fff001fed45 = t379;
    *(uint8_t*)0x7fff001fed44 = t380;
    *(uint8_t*)0x7fff001fed43 = t381;
    *(uint8_t*)0x7fff001fed42 = t382;
    *(uint8_t*)0x7fff001fed41 = t383;
    *(uint64_t*)0x7fff001fed40 = v3181;

    // 0x14129a71f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t384;
    *(uint8_t*)0x7fff001fede6 = t385;
    *(uint8_t*)0x7fff001fede5 = t386;
    *(uint8_t*)0x7fff001fede4 = t387;
    *(uint8_t*)0x7fff001fede3 = t388;
    *(uint8_t*)0x7fff001fede2 = t389;
    *(uint8_t*)0x7fff001fede1 = t390;
    *(uint64_t*)0x7fff001fede0 = v3194;

    // 0x14129a72b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t391;
    *(uint8_t*)0x7fff001fedc6 = t392;
    *(uint8_t*)0x7fff001fedc5 = t393;
    *(uint8_t*)0x7fff001fedc4 = t394;
    *(uint8_t*)0x7fff001fedc3 = t395;
    *(uint8_t*)0x7fff001fedc2 = t396;
    *(uint8_t*)0x7fff001fedc1 = t397;
    *(uint64_t*)0x7fff001fedc0 = v3207;

    // 0x14129a737: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t398;
    *(uint8_t*)0x7fff001fed36 = t399;
    *(uint8_t*)0x7fff001fed35 = t400;
    *(uint8_t*)0x7fff001fed34 = t401;
    *(uint8_t*)0x7fff001fed33 = t402;
    *(uint8_t*)0x7fff001fed32 = t403;
    *(uint8_t*)0x7fff001fed31 = t404;
    *(uint64_t*)0x7fff001fed30 = v3220;

    // 0x14129a751: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0xcf;
    *(uint8_t*)0x7fff001fedd6 = 0x5d;
    *(uint8_t*)0x7fff001fedd5 = 0xaf;
    *(uint8_t*)0x7fff001fedd4 = 0x85;
    *(uint8_t*)0x7fff001fedd3 = 0x3f;
    *(uint8_t*)0x7fff001fedd2 = 0x43;
    *(uint8_t*)0x7fff001fedd1 = 0x11;
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x14129a821: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x14129a87c: mov ebx, esi
    *(bytes<0>*)<sym> = t405;

    // 0x14129a87e: shr ebx, 0x1f
    *(bytes<0>*)<sym> = t406;

    // 0x14129a8c2: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3622;

    // 0x14129a8c9: cmp r8w, ax
    *(bytes<0>*)<sym> = 0x11;

    // 0x14129a8d8: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14129a8eb: cmp r15w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14129a932: movzx r8d, al
    *(bytes<0>*)<sym> = t407;
    *(bytes<0>*)<sym> = t408;

    // 0x14129a9a7: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t409;
    *(uint8_t*)0x7fff001fed6e = t410;
    *(uint8_t*)0x7fff001fed6d = t411;
    *(uint8_t*)0x7fff001fed6c = t412;
    *(uint8_t*)0x7fff001fed6b = t413;
    *(uint8_t*)0x7fff001fed6a = t414;
    *(uint8_t*)0x7fff001fed69 = t415;
    *(uint64_t*)0x7fff001fed68 = v4004;

    // 0x14129aa3a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4170;

    // 0x14129ab1b: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t416;
    *(uint8_t*)0x7fff001fed5e = t417;
    *(uint8_t*)0x7fff001fed5d = t418;
    *(uint8_t*)0x7fff001fed5c = t419;
    *(uint8_t*)0x7fff001fed5b = t420;
    *(uint8_t*)0x7fff001fed5a = t421;
    *(uint8_t*)0x7fff001fed59 = t422;
    *(uint64_t*)0x7fff001fed58 = v4429;

    // 0x14129ab70: cmp r11, rax
    *(bytes<0>*)<sym> = t423;

    // 0x14129ab7b: and eax, ebx
    *(bytes<0>*)<sym> = t424;

    // 0x14129ab7d: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t425;
    *(uint8_t*)0x7fff001fedee = t426;
    *(uint8_t*)0x7fff001feded = t427;
    *(uint8_t*)0x7fff001fedec = t428;
    *(uint8_t*)0x7fff001fedeb = t429;
    *(uint8_t*)0x7fff001fedea = t430;
    *(uint8_t*)0x7fff001fede9 = t431;
    *(uint64_t*)0x7fff001fede8 = v4546;

    // 0x14129ab8d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4572;

    // 0x14129ac9c: movzx ecx, r8b
    *(bytes<0>*)<sym> = t432;
    *(bytes<0>*)<sym> = t433;

    // 0x14129aca0: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t434;
    *(uint8_t*)0x7fff001fedae = t435;
    *(uint8_t*)0x7fff001fedad = t436;
    *(uint8_t*)0x7fff001fedac = t437;
    *(uint8_t*)0x7fff001fedab = t438;
    *(uint8_t*)0x7fff001fedaa = t439;
    *(uint8_t*)0x7fff001feda9 = t440;
    *(uint64_t*)0x7fff001feda8 = v4892;

    // 0x14129acc8: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4938;

    // 0x14129ad06: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5015;

    // 0x14129adf2: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x54;

    // 0x14129ae00: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5322;

    // 0x14129ae4e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf11d2def8d84e656;

    // 0x14129aec9: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t441;
    *(uint8_t*)0x7fff001fee06 = t442;
    *(uint8_t*)0x7fff001fee05 = t443;
    *(uint8_t*)0x7fff001fee04 = t444;
    *(uint8_t*)0x7fff001fee03 = t445;
    *(uint8_t*)0x7fff001fee02 = t446;
    *(uint8_t*)0x7fff001fee01 = t447;
    *(uint64_t*)0x7fff001fee00 = v5595;

    // 0x14129aed1: mov eax, edx
    *(bytes<0>*)<sym> = t448;

    // 0x14129aed3: and eax, 0x1302d010
    *(bytes<0>*)<sym> = t449;

    // 0x14129aed8: add eax, eax
    *(bytes<0>*)<sym> = t450;

    // 0x14129af0b: and eax, 0x1d270c94
    *(bytes<0>*)<sym> = t451;

    // 0x14129af12: cmp rcx, rsi
    *(bytes<0>*)<sym> = t452;

    // 0x14129af18: or ebx, eax
    *(bytes<0>*)<sym> = t453;

    // 0x14129af1a: cmp rsi, r8
    *(bytes<0>*)<sym> = t454;

    // 0x14129af1d: adc edi, 0
    *(bytes<0>*)<sym> = t455;

    // 0x14129af20: sub edi, ebx
    *(bytes<0>*)<sym> = t456;

    // 0x14129af22: add edi, 0xe93864a
    *(bytes<0>*)<sym> = t457;

    // 0x14129af73: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0xa3;
    *(uint8_t*)0x7fff001fede6 = 0xfc;
    *(uint8_t*)0x7fff001fede5 = 0x79;
    *(uint8_t*)0x7fff001fede4 = 0x46;
    *(uint8_t*)0x7fff001fede3 = 0x99;
    *(uint8_t*)0x7fff001fede2 = 0x85;
    *(uint8_t*)0x7fff001fede1 = 0xc1;
    *(uint64_t*)0x7fff001fede0 = v5833;

    // 0x14129af7e: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0xa3;
    *(uint8_t*)0x7fff001fedde = 0xfc;
    *(uint8_t*)0x7fff001feddd = 0xf9;
    *(uint8_t*)0x7fff001feddc = 0x45;
    *(uint8_t*)0x7fff001feddb = 0x99;
    *(uint8_t*)0x7fff001fedda = 0xa5;
    *(uint8_t*)0x7fff001fedd9 = 0xb1;
    *(uint64_t*)0x7fff001fedd8 = v5853;

    // 0x14129afe6: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5930;

    // 0x14129b091: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6218;

    // 0x14129b0e7: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14129b0f1: cmp rdx, rcx
    *(bytes<0>*)<sym> = v6309;

    // 0x14129b0ff: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t458;
    *(uint8_t*)0x7fff001fee46 = t459;
    *(uint8_t*)0x7fff001fee45 = t460;
    *(uint8_t*)0x7fff001fee44 = t461;
    *(uint8_t*)0x7fff001fee43 = t462;
    *(uint8_t*)0x7fff001fee42 = t463;
    *(uint8_t*)0x7fff001fee41 = t464;
    *(uint64_t*)0x7fff001fee40 = v6371;

    // 0x14129b103: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t465;
    *(uint8_t*)0x7fff001fee4e = t466;
    *(uint8_t*)0x7fff001fee4d = t467;
    *(uint8_t*)0x7fff001fee4c = t468;
    *(uint8_t*)0x7fff001fee4b = t469;
    *(uint8_t*)0x7fff001fee4a = t470;
    *(uint8_t*)0x7fff001fee49 = t471;
    *(uint64_t*)0x7fff001fee48 = v6025;

    // 0x14129b108: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t472;
    *(uint8_t*)0x7fff001fee76 = t473;
    *(uint8_t*)0x7fff001fee75 = t474;
    *(uint8_t*)0x7fff001fee74 = t475;
    *(uint8_t*)0x7fff001fee73 = t476;
    *(uint8_t*)0x7fff001fee72 = t477;
    *(uint8_t*)0x7fff001fee71 = t478;
    *(uint64_t*)0x7fff001fee70 = v6106;

    // 0x14129b141: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t479;
    *(uint8_t*)0x7fff001fee96 = t480;
    *(uint8_t*)0x7fff001fee95 = t481;
    *(uint8_t*)0x7fff001fee94 = t482;
    *(uint8_t*)0x7fff001fee93 = t483;
    *(uint8_t*)0x7fff001fee92 = t484;
    *(uint8_t*)0x7fff001fee91 = t485;
    *(uint64_t*)0x7fff001fee90 = v6488;

    // 0x14129b177: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t486;
    *(uint8_t*)0x7fff001feece = t487;
    *(uint8_t*)0x7fff001feecd = t488;
    *(uint8_t*)0x7fff001feecc = t489;
    *(uint8_t*)0x7fff001feecb = t490;
    *(uint8_t*)0x7fff001feeca = t491;
    *(uint8_t*)0x7fff001feec9 = t492;
    *(uint64_t*)0x7fff001feec8 = v6564;

    // 0x14129b1b5: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t493;
    *(uint8_t*)0x7fff001fef2e = t494;
    *(uint8_t*)0x7fff001fef2d = t495;
    *(uint8_t*)0x7fff001fef2c = t496;
    *(uint8_t*)0x7fff001fef2b = t497;
    *(uint8_t*)0x7fff001fef2a = t498;
    *(uint8_t*)0x7fff001fef29 = t499;
    *(uint64_t*)0x7fff001fef28 = v6628;

    // 0x14129b265: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t500;
    *(uint8_t*)0x7fff001fef36 = t501;
    *(uint8_t*)0x7fff001fef35 = t502;
    *(uint8_t*)0x7fff001fef34 = t503;
    *(uint8_t*)0x7fff001fef33 = t504;
    *(uint8_t*)0x7fff001fef32 = t505;
    *(uint8_t*)0x7fff001fef31 = t506;
    *(uint64_t*)0x7fff001fef30 = v6854;

    // 0x14129b292: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6852;

    // 0x14129b2ae: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t507;
    *(uint8_t*)0x7fff001fef3e = t508;
    *(uint8_t*)0x7fff001fef3d = t509;
    *(uint8_t*)0x7fff001fef3c = t510;
    *(uint8_t*)0x7fff001fef3b = t511;
    *(uint8_t*)0x7fff001fef3a = t512;
    *(uint8_t*)0x7fff001fef39 = t513;
    *(uint64_t*)0x7fff001fef38 = v6939;

    // 0x14129b2c8: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t514;
    *(uint8_t*)0x7fff001fef46 = t515;
    *(uint8_t*)0x7fff001fef45 = t516;
    *(uint8_t*)0x7fff001fef44 = t517;
    *(uint8_t*)0x7fff001fef43 = t518;
    *(uint8_t*)0x7fff001fef42 = t519;
    *(uint8_t*)0x7fff001fef41 = t520;
    *(uint64_t*)0x7fff001fef40 = v6972;

    // 0x14129b35c: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t521;
    *(uint8_t*)0x7fff001fef66 = t522;
    *(uint8_t*)0x7fff001fef65 = t523;
    *(uint8_t*)0x7fff001fef64 = t524;
    *(uint8_t*)0x7fff001fef63 = t525;
    *(uint8_t*)0x7fff001fef62 = t526;
    *(uint8_t*)0x7fff001fef61 = t527;
    *(uint64_t*)0x7fff001fef60 = v7120;

    // 0x14129b381: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14129b39b: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14129b3a6: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14129b3eb: mov qword ptr [r10 + 0x158], rbx
    *(uint8_t*)0x7fff001fef9f = t528;
    *(uint8_t*)0x7fff001fef9e = t529;
    *(uint8_t*)0x7fff001fef9d = t530;
    *(uint8_t*)0x7fff001fef9c = t531;
    *(uint8_t*)0x7fff001fef9b = t532;
    *(uint8_t*)0x7fff001fef9a = t533;
    *(uint8_t*)0x7fff001fef99 = t534;
    *(uint64_t*)0x7fff001fef98 = v7341;

    // 0x14129b4cb: mov qword ptr [rax + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t535;
    *(uint8_t*)0x7fff001fefb6 = t536;
    *(uint8_t*)0x7fff001fefb5 = t537;
    *(uint8_t*)0x7fff001fefb4 = t538;
    *(uint8_t*)0x7fff001fefb3 = t539;
    *(uint8_t*)0x7fff001fefb2 = t540;
    *(uint8_t*)0x7fff001fefb1 = t541;
    *(uint64_t*)0x7fff001fefb0 = v7600;

    // 0x14129b4e9: mov qword ptr [rax + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t542;
    *(uint8_t*)0x7fff001fefde = t543;
    *(uint8_t*)0x7fff001fefdd = t544;
    *(uint8_t*)0x7fff001fefdc = t545;
    *(uint8_t*)0x7fff001fefdb = t546;
    *(uint8_t*)0x7fff001fefda = t547;
    *(uint8_t*)0x7fff001fefd9 = t548;
    *(uint64_t*)0x7fff001fefd8 = v7639;

    // 0x14043665f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x66;
    *(uint64_t*)0x7fff001fee38 = 0x140436664;

    // 0x14043666c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x66;
    *(uint64_t*)0x7fff001feff8 = 0x140436670;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;
```
