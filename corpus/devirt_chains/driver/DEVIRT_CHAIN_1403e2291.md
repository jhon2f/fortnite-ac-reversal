# Devirtualized pseudocode — chain driver_1403e2291

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e2291` |
| seed | `0x2c3477cdac3bf0e8` |
| insns_emulated | `3267` |
| expected_insns | `725` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1360` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 693 |
| raw mem_writes | 5984 |
| stmts after lifting | 1801 |
| constant-only writes before fold | 909 |
| constant-only writes after fold  | 909 |
| byte-stores coalesced | 98 |
| stmts killed by DCE | 465 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x140016c5f
   rdx = 0x1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1362
```

## CSE common sub-expressions

```
    t1 = (v3040 >> 0x22)
    t2 = (v3007 & v3065)
    t3 = (v2967 >> 0x23)
    t4 = zext<?>(v3096)
    t5 = (v3009 & v3065)
    t6 = (v3120 << 0x23)
    t7 = (v3128 | v3105)
    t8 = (v3520 ^ v3518)
    t9 = (v3522 * v3518)
   t10 = (v3533 >> 0x3c)
   t11 = (v3542 >> 0x20)
   t12 = (v3544 >> (zext<64>(extract<7:0>(v3535)) & 0x3f))
   t13 = (v3551 ^ v3529)
   t14 = (v3567 ^ v3565)
   t15 = (v3569 * v3565)
   t16 = (v3580 >> 0x3c)
   t17 = (v3589 >> 0x20)
   t18 = (v3591 >> (zext<64>(extract<7:0>(v3582)) & 0x3f))
   t19 = (v3558 * v3518)
   t20 = (v3598 ^ v3576)
   t21 = (v3609 * v3565)
   t22 = (v3605 ^ v3616)
   t23 = (v3629 ^ v3627)
   t24 = (v3642 * v3627)
   t25 = (v3653 >> 0x3c)
   t26 = (v3662 >> 0x20)
   t27 = (v3664 >> (zext<64>(extract<7:0>(v3655)) & 0x3f))
   t28 = (v3678 ^ v3620)
   t29 = (v3671 ^ v3649)
   t30 = (v3687 * v3627)
   t31 = (v3694 ^ v3616)
   t32 = (v3705 ^ v3698)
   t33 = (v3707 | v3680)
   t34 = concat(extract<63:8>(v3723), ((v3728 == 1) ? 0x1 : 0x0))
   t35 = (v3516 ^ v3732)
   t36 = (v3734 * v3732)
   t37 = (v3745 >> 0x3c)
   t38 = (v3765 >> 0x20)
   t39 = (v3767 >> (zext<64>(extract<7:0>(v3747)) & 0x3f))
   t40 = (v3774 ^ v3741)
   t41 = (v3781 * v3732)
   t42 = concat(extract<63:8>(v3723), (((v3728 == 1) ? 0x1 : 0x0) & 0x1))
   t43 = (v3788 ^ v3616)
   t44 = concat(0x0, ((v3821 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v3866)
   t46 = zext<?>(v3869)
   t47 = (v3870 | v4171)
   t48 = (v4270 | v4184)
   t49 = (v4291 * v4284)
   t50 = (v4308 + v4293)
   t51 = (v4318 * v4284)
   t52 = (v4324 + v4320)
   t53 = (v4310 * v2053)
   t54 = (v4326 * v2059)
   t55 = (v4426 ^ v4424)
   t56 = (v4430 * v4424)
   t57 = (v4441 >> 0x3c)
   t58 = (v4450 >> 0x20)
   t59 = (v4452 >> (zext<64>(extract<7:0>(v4443)) & 0x3f))
   t60 = (v4459 ^ v4437)
   t61 = (v4475 ^ v4473)
   t62 = (v4477 * v4473)
   t63 = (v4488 >> 0x3c)
   t64 = (v4497 >> 0x20)
   t65 = (v4499 >> (zext<64>(extract<7:0>(v4490)) & 0x3f))
   t66 = (v4466 * v4424)
   t67 = (v4506 ^ v4484)
   t68 = (v4517 * v4473)
   t69 = (v4524 ^ v4513)
   t70 = (v4535 - v4528)
   t71 = (v4568 ^ v4566)
   t72 = (v4570 * v4566)
   t73 = (v4581 >> 0x3c)
   t74 = (v4590 >> 0x20)
   t75 = (v4592 >> (zext<64>(extract<7:0>(v4583)) & 0x3f))
   t76 = (v4599 ^ v4577)
   t77 = (v4606 * v4566)
   t78 = (v4613 ^ v4513)
   t79 = (v4624 ^ v4617)
   t80 = (v4635 ^ v4633)
   t81 = (v4648 * v4633)
   t82 = (v4659 >> 0x3c)
   t83 = (v4668 >> 0x20)
   t84 = (v4670 >> (zext<64>(extract<7:0>(v4661)) & 0x3f))
   t85 = (v4677 ^ v4655)
   t86 = (v4684 * v4633)
   t87 = (v4691 ^ v4513)
   t88 = (v4704 ^ v4702)
   t89 = (v4706 * v4702)
   t90 = (v4717 >> 0x3c)
   t91 = (v4726 >> 0x20)
   t92 = (v4728 >> (zext<64>(extract<7:0>(v4719)) & 0x3f))
   t93 = (v4742 ^ v4695)
   t94 = (v4744 | v4626)
   t95 = (v4735 ^ v4713)
   t96 = (v4758 * v4702)
   t97 = (v4765 ^ v4513)
   t98 = (v4776 ^ v4769)
   t99 = (v4778 | v4751)
  t100 = concat(0x0, ((v4806 == 0) ? 0x1 : 0x0))
  t101 = (v4808 | v4787)
  t102 = (v4810 * v4537)
  t103 = (v4817 + v4528)
  t104 = (v4867 ^ v4865)
  t105 = (v4869 * v4865)
  t106 = (v4880 >> 0x3c)
  t107 = (v4889 >> 0x20)
  t108 = (v4891 >> (zext<64>(extract<7:0>(v4882)) & 0x3f))
  t109 = (v4898 ^ v4876)
  t110 = (v4905 * v4865)
  t111 = (v4912 ^ v3616)
  t112 = (v4923 - v4821)
  t113 = -(v4933)
  t114 = (v4979 + v4971)
  t115 = (v4379 * v5024)
  t116 = (v5136 + v4916)
  t117 = (v4916 - v4821)
  t118 = (v5171 - v4991)
  t119 = (v5187 + v5179)
  t120 = (v5189 * v3870)
  t121 = (v4991 + v5197)
  t122 = (v4971 - v5201)
  t123 = (v5211 + v5203)
  t124 = (v5221 * v4284)
  t125 = (v5227 + v5223)
  t126 = (v5229 * v5237)
  t127 = (v5292 - v4821)
  t128 = (v5307 + v5299)
  t129 = (v5319 - v4991)
  t130 = (v5327 - v5197)
  t131 = (v4821 + v5343)
  t132 = (v5364 + v5201)
  t133 = (v5335 - v5382)
  t134 = (v5372 + v5382)
  t135 = (v5402 + v5394)
  t136 = (v5435 - v5343)
  t137 = (v5445 + v5437)
  t138 = (v5459 + v5455)
  t139 = (v5488 + v5480)
  t140 = (v5490 * v5533)
  t141 = (v5562 * v5533)
  t142 = (v5592 * v5594)
  t143 = (v5602 * v5596)
  t144 = (v5604 + v5026)
  t145 = (v5594 * v5600)
  t146 = (v5622 * v5596)
  t147 = (v5624 + v5620)
  t148 = (v5638 + v5628)
  t149 = (v5095 + v5628)
  t150 = (v5654 - v5662)
  t151 = (v5674 + v5666)
  t152 = (v5662 + v5608)
  t153 = (v5741 * v5743)
  t154 = (v5749 + v5745)
  t155 = (v5751 * v4428)
  t156 = (v5774 * v5743)
  t157 = (v5780 + v5776)
  t158 = (v5782 * v2794)
  t159 = (v5859 * v5811)
  t160 = (v5867 - v5877)
  t161 = (v5935 * v5743)
  t162 = (v5941 + v5937)
  t163 = (v5943 * v2967)
  t164 = (v5983 * v5979)
  t165 = (v5585 * v5981)
  t166 = (v5995 * v5989)
  t167 = (v5997 + v5985)
  t168 = (v5993 * v5981)
  t169 = (v5981 & 0xffffffffffffff00)
  t170 = (v6037 | v6030)
  t171 = (v6046 * v5989)
  t172 = (v6048 + v6011)
  t173 = (v6052 + v6039)
  t174 = (v6039 * v5979)
  t175 = (v6062 + v6052)
  t176 = (v6066 - v6074)
  t177 = (v6074 + v6001)
  t178 = (v6117 - v6133)
  t179 = (v6125 + v6133)
  t180 = (v6151 + v6143)
  t181 = (v6184 * v3870)
  t182 = (v6202 + v6186)
  t183 = -(v6229)
  t184 = (v6239 + v6231)
  t185 = (v6231 - v6249)
  t186 = (v6265 + v6229)
  t187 = (v6267 + v6249)
  t188 = (v6291 + v6283)
  t189 = (v6293 + v5416)
  t190 = extract<63:56>(v2048)
  t191 = extract<55:48>(v2048)
  t192 = extract<47:40>(v2048)
  t193 = extract<39:32>(v2048)
  t194 = extract<31:24>(v2048)
  t195 = extract<23:16>(v2048)
  t196 = extract<15:8>(v2048)
  t197 = extract<63:56>(v2050)
  t198 = extract<55:48>(v2050)
  t199 = extract<47:40>(v2050)
  t200 = extract<39:32>(v2050)
  t201 = extract<31:24>(v2050)
  t202 = extract<23:16>(v2050)
  t203 = extract<15:8>(v2050)
  t204 = extract<63:56>(v2054)
  t205 = extract<55:48>(v2054)
  t206 = extract<47:40>(v2054)
  t207 = extract<39:32>(v2054)
  t208 = extract<31:24>(v2054)
  t209 = extract<23:16>(v2054)
  t210 = extract<15:8>(v2054)
  t211 = extract<63:56>(v2058)
  t212 = extract<55:48>(v2058)
  t213 = extract<47:40>(v2058)
  t214 = extract<39:32>(v2058)
  t215 = extract<31:24>(v2058)
  t216 = extract<23:16>(v2058)
  t217 = extract<15:8>(v2058)
  t218 = extract<63:56>(v2056)
  t219 = extract<55:48>(v2056)
  t220 = extract<47:40>(v2056)
  t221 = extract<39:32>(v2056)
  t222 = extract<31:24>(v2056)
  t223 = extract<23:16>(v2056)
  t224 = extract<15:8>(v2056)
  t225 = extract<63:56>(v2051)
  t226 = extract<55:48>(v2051)
  t227 = extract<47:40>(v2051)
  t228 = extract<39:32>(v2051)
  t229 = extract<31:24>(v2051)
  t230 = extract<23:16>(v2051)
  t231 = extract<15:8>(v2051)
  t232 = extract<63:56>(v2053)
  t233 = extract<55:48>(v2053)
  t234 = extract<47:40>(v2053)
  t235 = extract<39:32>(v2053)
  t236 = extract<31:24>(v2053)
  t237 = extract<23:16>(v2053)
  t238 = extract<15:8>(v2053)
  t239 = extract<63:56>(v2055)
  t240 = extract<55:48>(v2055)
  t241 = extract<47:40>(v2055)
  t242 = extract<39:32>(v2055)
  t243 = extract<31:24>(v2055)
  t244 = extract<23:16>(v2055)
  t245 = extract<15:8>(v2055)
  t246 = extract<63:56>(v2057)
  t247 = extract<55:48>(v2057)
  t248 = extract<47:40>(v2057)
  t249 = extract<39:32>(v2057)
  t250 = extract<31:24>(v2057)
  t251 = extract<23:16>(v2057)
  t252 = extract<15:8>(v2057)
  t253 = extract<63:56>(v2403)
  t254 = extract<55:48>(v2403)
  t255 = extract<47:40>(v2403)
  t256 = extract<39:32>(v2403)
  t257 = extract<31:24>(v2403)
  t258 = extract<23:16>(v2403)
  t259 = extract<15:8>(v2403)
  t260 = extract<63:56>(v2059)
  t261 = extract<55:48>(v2059)
  t262 = extract<47:40>(v2059)
  t263 = extract<39:32>(v2059)
  t264 = extract<31:24>(v2059)
  t265 = extract<23:16>(v2059)
  t266 = extract<15:8>(v2059)
  t267 = extract<63:56>(v2049)
  t268 = extract<55:48>(v2049)
  t269 = extract<47:40>(v2049)
  t270 = extract<39:32>(v2049)
  t271 = extract<31:24>(v2049)
  t272 = extract<23:16>(v2049)
  t273 = extract<15:8>(v2049)
  t274 = extract<63:56>(v2967)
  t275 = extract<55:48>(v2967)
  t276 = extract<47:40>(v2967)
  t277 = extract<39:32>(v2967)
  t278 = extract<31:24>(v2967)
  t279 = extract<23:16>(v2967)
  t280 = extract<15:8>(v2967)
  t281 = (extract<31:0>(v3081) + zext<?>(v3090))
  t282 = extract<63:56>(v3135)
  t283 = extract<55:48>(v3135)
  t284 = extract<47:40>(v3135)
  t285 = extract<39:32>(v3135)
  t286 = extract<31:24>(v3135)
  t287 = extract<23:16>(v3135)
  t288 = extract<15:8>(v3135)
  t289 = extract<63:56>(v3516)
  t290 = extract<55:48>(v3516)
  t291 = extract<47:40>(v3516)
  t292 = extract<39:32>(v3516)
  t293 = extract<31:24>(v3516)
  t294 = extract<23:16>(v3516)
  t295 = extract<15:8>(v3516)
  t296 = (v3799 - v3806)
  t297 = (((v3728 == 1) ? 0x1 : 0x0) & 0x1)
  t298 = zext<?>(v3865)
  t299 = (extract<31:0>(v3823) & v3866)
  t300 = extract<63:56>(v3870)
  t301 = extract<55:48>(v3870)
  t302 = extract<47:40>(v3870)
  t303 = extract<39:32>(v3870)
  t304 = extract<31:24>(v3869)
  t305 = extract<23:16>(v3869)
  t306 = extract<15:8>(v3869)
  t307 = extract<63:56>(v4184)
  t308 = extract<55:48>(v4184)
  t309 = extract<47:40>(v4184)
  t310 = extract<39:32>(v4184)
  t311 = extract<31:24>(v4184)
  t312 = extract<23:16>(v4184)
  t313 = extract<15:8>(v4184)
  t314 = extract<63:56>(v4284)
  t315 = extract<55:48>(v4284)
  t316 = extract<47:40>(v4284)
  t317 = extract<39:32>(v4284)
  t318 = extract<31:24>(v4284)
  t319 = extract<23:16>(v4284)
  t320 = extract<15:8>(v4284)
  t321 = extract<63:56>(v4336)
  t322 = extract<55:48>(v4336)
  t323 = extract<47:40>(v4336)
  t324 = extract<39:32>(v4336)
  t325 = extract<31:24>(v4336)
  t326 = extract<23:16>(v4336)
  t327 = extract<15:8>(v4336)
  t328 = extract<63:56>(v4351)
  t329 = extract<55:48>(v4351)
  t330 = extract<47:40>(v4351)
  t331 = extract<39:32>(v4351)
  t332 = extract<31:24>(v4351)
  t333 = extract<23:16>(v4351)
  t334 = extract<15:8>(v4351)
  t335 = extract<63:56>(v4379)
  t336 = extract<55:48>(v4379)
  t337 = extract<47:40>(v4379)
  t338 = extract<39:32>(v4379)
  t339 = extract<31:24>(v4379)
  t340 = extract<23:16>(v4379)
  t341 = extract<15:8>(v4379)
  t342 = extract<63:56>(v4407)
  t343 = extract<55:48>(v4407)
  t344 = extract<47:40>(v4407)
  t345 = extract<39:32>(v4407)
  t346 = extract<31:24>(v4407)
  t347 = extract<23:16>(v4407)
  t348 = extract<15:8>(v4407)
  t349 = extract<63:56>(v4428)
  t350 = extract<55:48>(v4428)
  t351 = extract<47:40>(v4428)
  t352 = extract<39:32>(v4428)
  t353 = extract<31:24>(v4428)
  t354 = extract<23:16>(v4428)
  t355 = extract<15:8>(v4428)
  t356 = extract<63:56>(v4935)
  t357 = extract<55:48>(v4935)
  t358 = extract<47:40>(v4935)
  t359 = extract<39:32>(v4935)
  t360 = extract<31:24>(v4935)
  t361 = extract<23:16>(v4935)
  t362 = extract<15:8>(v4935)
  t363 = extract<63:56>(v5026)
  t364 = extract<55:48>(v5026)
  t365 = extract<47:40>(v5026)
  t366 = extract<39:32>(v5026)
  t367 = extract<31:24>(v5026)
  t368 = extract<23:16>(v5026)
  t369 = extract<15:8>(v5026)
  t370 = extract<63:56>(v5144)
  t371 = extract<55:48>(v5144)
  t372 = extract<47:40>(v5144)
  t373 = extract<39:32>(v5144)
  t374 = extract<31:24>(v5144)
  t375 = extract<23:16>(v5144)
  t376 = extract<15:8>(v5144)
  t377 = extract<63:56>(v5345)
  t378 = extract<55:48>(v5345)
  t379 = extract<47:40>(v5345)
  t380 = extract<39:32>(v5345)
  t381 = extract<31:24>(v5345)
  t382 = extract<23:16>(v5345)
  t383 = extract<15:8>(v5345)
  t384 = extract<63:56>(v5416)
  t385 = extract<55:48>(v5416)
  t386 = extract<47:40>(v5416)
  t387 = extract<39:32>(v5416)
  t388 = extract<31:24>(v5416)
  t389 = extract<23:16>(v5416)
  t390 = extract<15:8>(v5416)
  t391 = extract<63:56>(v5539)
  t392 = extract<55:48>(v5539)
  t393 = extract<47:40>(v5539)
  t394 = extract<39:32>(v5539)
  t395 = extract<31:24>(v5539)
  t396 = extract<23:16>(v5539)
  t397 = extract<15:8>(v5539)
  t398 = extract<63:56>(v5570)
  t399 = extract<55:48>(v5570)
  t400 = extract<47:40>(v5570)
  t401 = extract<39:32>(v5570)
  t402 = extract<31:24>(v5570)
  t403 = extract<23:16>(v5570)
  t404 = extract<15:8>(v5570)
  t405 = extract<63:56>(v5706)
  t406 = extract<55:48>(v5706)
  t407 = extract<47:40>(v5706)
  t408 = extract<39:32>(v5706)
  t409 = extract<31:24>(v5706)
  t410 = extract<23:16>(v5706)
  t411 = extract<15:8>(v5706)
  t412 = extract<63:56>(v5696)
  t413 = extract<55:48>(v5696)
  t414 = extract<47:40>(v5696)
  t415 = extract<39:32>(v5696)
  t416 = extract<31:24>(v5696)
  t417 = extract<23:16>(v5696)
  t418 = extract<15:8>(v5696)
  t419 = extract<63:56>(v5239)
  t420 = extract<55:48>(v5239)
  t421 = extract<47:40>(v5239)
  t422 = extract<39:32>(v5239)
  t423 = extract<31:24>(v5239)
  t424 = extract<23:16>(v5239)
  t425 = extract<15:8>(v5239)
  t426 = extract<63:56>(v5759)
  t427 = extract<55:48>(v5759)
  t428 = extract<47:40>(v5759)
  t429 = extract<39:32>(v5759)
  t430 = extract<31:24>(v5759)
  t431 = extract<23:16>(v5759)
  t432 = extract<15:8>(v5759)
  t433 = extract<63:56>(v5790)
  t434 = extract<55:48>(v5790)
  t435 = extract<47:40>(v5790)
  t436 = extract<39:32>(v5790)
  t437 = extract<31:24>(v5790)
  t438 = extract<23:16>(v5790)
  t439 = extract<15:8>(v5790)
  t440 = extract<63:56>(v5903)
  t441 = extract<55:48>(v5903)
  t442 = extract<47:40>(v5903)
  t443 = extract<39:32>(v5903)
  t444 = extract<31:24>(v5903)
  t445 = extract<23:16>(v5903)
  t446 = extract<15:8>(v5903)
  t447 = extract<63:56>(v5922)
  t448 = extract<55:48>(v5922)
  t449 = extract<47:40>(v5922)
  t450 = extract<39:32>(v5922)
  t451 = extract<31:24>(v5922)
  t452 = extract<23:16>(v5922)
  t453 = extract<15:8>(v5922)
  t454 = extract<63:56>(v5951)
  t455 = extract<55:48>(v5951)
  t456 = extract<47:40>(v5951)
  t457 = extract<39:32>(v5951)
  t458 = extract<31:24>(v5951)
  t459 = extract<23:16>(v5951)
  t460 = extract<15:8>(v5951)
  t461 = extract<63:56>(v5966)
  t462 = extract<55:48>(v5966)
  t463 = extract<47:40>(v5966)
  t464 = extract<39:32>(v5966)
  t465 = extract<31:24>(v5966)
  t466 = extract<23:16>(v5966)
  t467 = extract<15:8>(v5966)
  t468 = extract<63:56>(v6098)
  t469 = extract<55:48>(v6098)
  t470 = extract<47:40>(v6098)
  t471 = extract<39:32>(v6098)
  t472 = extract<31:24>(v6098)
  t473 = extract<23:16>(v6098)
  t474 = extract<15:8>(v6098)
  t475 = extract<63:56>(v6165)
  t476 = extract<55:48>(v6165)
  t477 = extract<47:40>(v6165)
  t478 = extract<39:32>(v6165)
  t479 = extract<31:24>(v6165)
  t480 = extract<23:16>(v6165)
  t481 = extract<15:8>(v6165)
  t482 = extract<63:56>(v6210)
  t483 = extract<55:48>(v6210)
  t484 = extract<47:40>(v6210)
  t485 = extract<39:32>(v6210)
  t486 = extract<31:24>(v6210)
  t487 = extract<23:16>(v6210)
  t488 = extract<15:8>(v6210)
  t489 = extract<7:0>(v6369)
  t490 = (0x2 * extract<7:0>(v6369))
  t491 = (0x3 * extract<7:0>(v6369))
  t492 = (0x4 * extract<7:0>(v6369))
  t493 = (0x5 * extract<7:0>(v6369))
  t494 = (0x6 * extract<7:0>(v6369))
  t495 = (0x7 * extract<7:0>(v6369))
  t496 = (0x8 * extract<7:0>(v6369))
  t497 = (0x9 * extract<7:0>(v6369))
  t498 = (0xa * extract<7:0>(v6369))
  t499 = (0xb * extract<7:0>(v6369))
  t500 = (0xc * extract<7:0>(v6369))
  t501 = (0xd * extract<7:0>(v6369))
  t502 = (0xe * extract<7:0>(v6369))
  t503 = (0xf * extract<7:0>(v6369))
  t504 = (0x10 * extract<7:0>(v6369))
  t505 = (0x11 * extract<7:0>(v6369))
  t506 = (0x12 * extract<7:0>(v6369))
  t507 = (0x13 * extract<7:0>(v6369))
  t508 = (0x14 * extract<7:0>(v6369))
  t509 = (0x15 * extract<7:0>(v6369))
  t510 = (0x16 * extract<7:0>(v6369))
  t511 = (0x17 * extract<7:0>(v6369))
  t512 = (0x18 * extract<7:0>(v6369))
  t513 = (0x19 * extract<7:0>(v6369))
  t514 = (0x1a * extract<7:0>(v6369))
  t515 = (0x1b * extract<7:0>(v6369))
  t516 = (0x1c * extract<7:0>(v6369))
  t517 = (0x1d * extract<7:0>(v6369))
  t518 = (0x1e * extract<7:0>(v6369))
  t519 = (0x1f * extract<7:0>(v6369))
  t520 = (0x20 * extract<7:0>(v6369))
  t521 = (0x21 * extract<7:0>(v6369))
  t522 = (0x22 * extract<7:0>(v6369))
  t523 = (0x23 * extract<7:0>(v6369))
  t524 = (0x24 * extract<7:0>(v6369))
  t525 = (0x25 * extract<7:0>(v6369))
  t526 = (0x26 * extract<7:0>(v6369))
  t527 = (0x27 * extract<7:0>(v6369))
  t528 = (0x28 * extract<7:0>(v6369))
  t529 = (0x29 * extract<7:0>(v6369))
  t530 = (0x2a * extract<7:0>(v6369))
  t531 = (0x2b * extract<7:0>(v6369))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417feeec: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a5375d: mov rbp, rsp
    rbp = v2770;

    // 0x142a5376c: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142a5377b: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x142a53783: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x142a5378b: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x142a537cd: imul rax, rdi
    rax = v2861;

    // 0x142a537df: mov rax, r9
    rax = v2807;

    // 0x142a537eb: mov rsi, r13
    rsi = v2792;

    // 0x142a537f6: mov rcx, r9
    rcx = v2807;

    // 0x142a537f9: mov r11, r9
    r11 = v2807;

    // 0x142a53804: add rcx, rsi
    rcx = v2916;

    // 0x142a53807: mov rsi, rcx
    rsi = v2935;

    // 0x142a53812: add rcx, rax
    rcx = v2902;

    // 0x142a53815: mov r9, r8
    r9 = v2809;

    // 0x142a53818: lea rax, [rcx + r8]
    rax = v2809;

    // 0x142a5381e: mov r8, rcx
    r8 = v2959;

    // 0x142a5382b: add r8, r8
    r8 = v2981;

    // 0x142a5382e: mov rdx, rax
    rdx = v2969;

    // 0x142a53831: sub rax, r8
    rax = v2969;

    // 0x142a53837: mov rbx, rcx
    rbx = v2959;

    // 0x142a53840: mov rsi, r9
    rsi = v2967;

    // 0x142a53843: shr rsi, 0x22
    rsi = t1;

    // 0x142a53847: mov r8, rcx
    r8 = v2959;

    // 0x142a5385d: and rdx, rsi
    rdx = t2;

    // 0x142a53860: shr r9, 0x23
    r9 = t3;

    // 0x142a53867: adc ebx, r9d
    rbx = t4;

    // 0x142a5386a: and rax, rsi
    rax = t5;

    // 0x142a53870: sbb ebx, ecx
    rbx = t4;

    // 0x142a53872: shl rbx, 0x23
    rbx = t6;

    // 0x142a53876: or rbx, rax
    rbx = t7;

    // 0x142a538a0: mov r8, r11
    r8 = v2922;

    // 0x142a538a3: xor r8, rsi
    r8 = v3183;

    // 0x142a538aa: mov rcx, r8
    rcx = v3194;

    // 0x142a538b1: mov rdx, r8
    rdx = v3194;

    // 0x142a538c5: mov rbx, r11
    rbx = v2922;

    // 0x142a538c8: xor r11, r9
    r11 = v3223;

    // 0x142a538cf: mov rcx, r11
    rcx = v3234;

    // 0x142a538d6: mov rax, r11
    rax = v3234;

    // 0x142a53908: mov r8, rbx
    r8 = v3225;

    // 0x142a5390b: xor r8, rdx
    r8 = v3301;

    // 0x142a53912: mov rcx, r8
    rcx = v3312;

    // 0x142a53919: mov r9, r8
    r9 = v3312;

    // 0x142a5393a: mov rdx, rcx
    rdx = v3361;

    // 0x142a53947: mov r9, rbx
    r9 = v3225;

    // 0x142a5394e: xor r9, r8
    r9 = v3370;

    // 0x142a53955: mov rcx, r9
    rcx = v3392;

    // 0x142a5395c: mov r11, r9
    r11 = v3392;

    // 0x142a539a7: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x142a539b9: mov rsi, rax
    rsi = v3516;

    // 0x142a539bc: xor rsi, r11
    rsi = t8;

    // 0x142a539bf: imul rsi, r11
    rsi = t9;

    // 0x142a539c3: mov rcx, rsi
    rcx = v3529;

    // 0x142a539c6: shr rcx, 0x3c
    rcx = t10;

    // 0x142a539ca: mov r8, rsi
    r8 = v3529;

    // 0x142a539cd: shr r8, 0x20
    r8 = t11;

    // 0x142a539d1: shr r8, cl
    r8 = t12;

    // 0x142a539d4: xor r8, rsi
    r8 = t13;

    // 0x142a539e1: mov r15, rax
    r15 = v3516;

    // 0x142a539e4: xor r15, r14
    r15 = t14;

    // 0x142a539e7: imul r15, r14
    r15 = t15;

    // 0x142a539eb: mov rcx, r15
    rcx = v3576;

    // 0x142a539ee: shr rcx, 0x3c
    rcx = t16;

    // 0x142a539f2: mov rsi, r15
    rsi = v3576;

    // 0x142a539f5: shr rsi, 0x20
    rsi = t17;

    // 0x142a539f9: shr rsi, cl
    rsi = t18;

    // 0x142a539fc: imul r8, r11
    r8 = t19;

    // 0x142a53a00: xor rsi, r15
    rsi = t20;

    // 0x142a53a03: imul rsi, r14
    rsi = t21;

    // 0x142a53a07: xor r8, rsi
    r8 = t22;

    // 0x142a53a14: mov r14, rax
    r14 = v3516;

    // 0x142a53a1b: xor r14, r11
    r14 = t23;

    // 0x142a53a1e: imul r14, r11
    r14 = t24;

    // 0x142a53a22: mov rcx, r14
    rcx = v3649;

    // 0x142a53a25: shr rcx, 0x3c
    rcx = t25;

    // 0x142a53a29: mov r15, r14
    r15 = v3649;

    // 0x142a53a2c: shr r15, 0x20
    r15 = t26;

    // 0x142a53a30: shr r15, cl
    r15 = t27;

    // 0x142a53a3d: xor rcx, r8
    rcx = t28;

    // 0x142a53a40: xor r15, r14
    r15 = t29;

    // 0x142a53a43: imul r15, r11
    r15 = t30;

    // 0x142a53a47: xor r15, rsi
    r15 = t31;

    // 0x142a53a54: xor r11, r15
    r11 = t32;

    // 0x142a53a5d: or r11, rcx
    r11 = t33;

    // 0x142a53a60: sete r11b
    r11 = t34;

    // 0x142a53a6e: xor rax, r14
    rax = t35;

    // 0x142a53a71: imul rax, r14
    rax = t36;

    // 0x142a53a75: mov rcx, rax
    rcx = v3741;

    // 0x142a53a78: shr rcx, 0x3c
    rcx = t37;

    // 0x142a53a80: mov r12, rax
    r12 = v3741;

    // 0x142a53a83: shr r12, 0x20
    r12 = t38;

    // 0x142a53a87: shr r12, cl
    r12 = t39;

    // 0x142a53a8a: xor r12, rax
    r12 = t40;

    // 0x142a53a8d: imul r12, r14
    r12 = t41;

    // 0x142a53a91: and r11b, bl
    r11 = t42;

    // 0x142a53a94: xor r12, rsi
    r12 = t43;

    // 0x142a53aa6: sete dl
    rdx = t44;

    // 0x142a53ab3: mov r14, r13
    r14 = v2792;

    // 0x142a53abd: mov rcx, r14
    rcx = v3836;

    // 0x142a53ac4: mov r15, r14
    r15 = v3836;

    // 0x142a53ace: movzx ecx, r11b
    rcx = t45;

    // 0x142a53ad2: and edx, ecx
    rdx = t46;

    // 0x142a53adf: mov rax, r15
    rax = v3895;

    // 0x142a53aec: mov rbx, r13
    rbx = v2792;

    // 0x142a53af6: mov rcx, rbx
    rcx = v3912;

    // 0x142a53afd: mov r14, rbx
    r14 = v3912;

    // 0x142a53b28: mov r15, r13
    r15 = v2792;

    // 0x142a53b36: mov rcx, r15
    rcx = v3990;

    // 0x142a53b3d: mov rbx, r15
    rbx = v3990;

    // 0x142a53b5f: mov r15, r13
    r15 = v2792;

    // 0x142a53b69: mov rcx, r15
    rcx = v4059;

    // 0x142a53b70: mov r12, r15
    r12 = v4059;

    // 0x142a53ba3: mov r14, r10
    r14 = v2811;

    // 0x142a53bc5: or rdx, rax
    rdx = t47;

    // 0x142a53bcf: mov rax, qword ptr [rbp - 8]
    rax = v3457;

    // 0x142a53bea: mov r8, qword ptr [rbp - 0x18]
    r8 = v3170;

    // 0x142a53bee: or r8, rdi
    r8 = v4210;

    // 0x142a53bfb: or r8, r11
    r8 = v4263;

    // 0x142a53bfe: or r8, rdx
    r8 = t48;

    // 0x142a53c01: or r8, r9
    r8 = v4277;

    // 0x142a53c0e: imul rax, r8
    rax = t49;

    // 0x142a53c20: add rcx, rax
    rcx = t50;

    // 0x142a53c2d: imul rax, r8
    rax = t51;

    // 0x142a53c3b: add rdx, rax
    rdx = t52;

    // 0x142a53c3e: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x142a53c42: imul rcx, qword ptr [rax + 0xf8]
    rcx = t53;

    // 0x142a53c51: imul rdx, qword ptr [rax + 0x158]
    rdx = t54;

    // 0x142a53c60: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x142a53c67: mov r9, qword ptr [rax + 8]
    r9 = v2048;

    // 0x142a53c72: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x142a53c79: mov rax, qword ptr [rax + 0xc0]
    rax = v2390;

    // 0x142a53c84: mov rax, qword ptr [rbp - 0x88]
    rax = v3135;

    // 0x142a53c92: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2869;

    // 0x142a53ca4: mov rax, rcx
    rax = v4392;

    // 0x142a53ca7: mov rdx, rcx
    rdx = v4392;

    // 0x142a53caa: xor rax, r8
    rax = t55;

    // 0x142a53cad: imul rax, r8
    rax = t56;

    // 0x142a53cb1: mov rcx, rax
    rcx = v4437;

    // 0x142a53cb4: shr rcx, 0x3c
    rcx = t57;

    // 0x142a53cb8: mov rdi, rax
    rdi = v4437;

    // 0x142a53cbb: shr rdi, 0x20
    rdi = t58;

    // 0x142a53cbf: shr rdi, cl
    rdi = t59;

    // 0x142a53cc2: xor rdi, rax
    rdi = t60;

    // 0x142a53ccf: mov r11, rdx
    r11 = v4428;

    // 0x142a53cd2: xor r11, r10
    r11 = t61;

    // 0x142a53cd5: imul r11, r10
    r11 = t62;

    // 0x142a53cd9: mov rcx, r11
    rcx = v4484;

    // 0x142a53cdc: shr rcx, 0x3c
    rcx = t63;

    // 0x142a53ce0: mov rax, r11
    rax = v4484;

    // 0x142a53ce3: shr rax, 0x20
    rax = t64;

    // 0x142a53ce7: shr rax, cl
    rax = t65;

    // 0x142a53cea: imul rdi, r8
    rdi = t66;

    // 0x142a53cee: xor rax, r11
    rax = t67;

    // 0x142a53cf1: imul rax, r10
    rax = t68;

    // 0x142a53cf5: xor rax, rdi
    rax = t69;

    // 0x142a53d02: sub r8, rax
    r8 = t70;

    // 0x142a53d11: mov r13, r14
    r13 = v4133;

    // 0x142a53d24: mov r11, rdx
    r11 = v4428;

    // 0x142a53d27: xor r11, r10
    r11 = t71;

    // 0x142a53d2a: imul r11, r10
    r11 = t72;

    // 0x142a53d2e: mov rcx, r11
    rcx = v4577;

    // 0x142a53d31: shr rcx, 0x3c
    rcx = t73;

    // 0x142a53d35: mov r14, r11
    r14 = v4577;

    // 0x142a53d38: shr r14, 0x20
    r14 = t74;

    // 0x142a53d3c: shr r14, cl
    r14 = t75;

    // 0x142a53d3f: xor r14, r11
    r14 = t76;

    // 0x142a53d42: imul r14, r10
    r14 = t77;

    // 0x142a53d46: xor r14, rdi
    r14 = t78;

    // 0x142a53d53: xor r10, r14
    r10 = t79;

    // 0x142a53d60: mov r15, rdx
    r15 = v4428;

    // 0x142a53d6a: xor r15, r14
    r15 = t80;

    // 0x142a53d6d: imul r15, r14
    r15 = t81;

    // 0x142a53d71: mov rcx, r15
    rcx = v4655;

    // 0x142a53d74: shr rcx, 0x3c
    rcx = t82;

    // 0x142a53d78: mov r11, r15
    r11 = v4655;

    // 0x142a53d7b: shr r11, 0x20
    r11 = t83;

    // 0x142a53d7f: shr r11, cl
    r11 = t84;

    // 0x142a53d82: xor r11, r15
    r11 = t85;

    // 0x142a53d85: imul r11, r14
    r11 = t86;

    // 0x142a53d89: xor r11, rdi
    r11 = t87;

    // 0x142a53d96: mov r15, rdx
    r15 = v4428;

    // 0x142a53d99: xor r15, r14
    r15 = t88;

    // 0x142a53d9c: imul r15, r14
    r15 = t89;

    // 0x142a53da0: mov rcx, r15
    rcx = v4713;

    // 0x142a53da3: shr rcx, 0x3c
    rcx = t90;

    // 0x142a53da7: mov r12, r15
    r12 = v4713;

    // 0x142a53daa: shr r12, 0x20
    r12 = t91;

    // 0x142a53dae: shr r12, cl
    r12 = t92;

    // 0x142a53dbb: xor rcx, r11
    rcx = t93;

    // 0x142a53dbe: or rcx, r10
    rcx = t94;

    // 0x142a53dc1: xor r12, r15
    r12 = t95;

    // 0x142a53dc4: imul r12, r14
    r12 = t96;

    // 0x142a53dc8: xor r12, rdi
    r12 = t97;

    // 0x142a53dd5: xor r10, r12
    r10 = t98;

    // 0x142a53de0: or r10, rcx
    r10 = t99;

    // 0x142a53de3: setne dil
    rdi = t100;

    // 0x142a53de7: or rdi, r11
    rdi = t101;

    // 0x142a53dea: imul rdi, r8
    rdi = t102;

    // 0x142a53dee: add rdi, rax
    rdi = t103;

    // 0x142a53df1: mov rcx, qword ptr [rbp - 8]
    rcx = v3457;

    // 0x142a53df9: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3484;

    // 0x142a53e06: mov r11, rax
    r11 = v4856;

    // 0x142a53e13: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3516;

    // 0x142a53e17: xor rdx, rax
    rdx = t104;

    // 0x142a53e1a: imul rdx, rax
    rdx = t105;

    // 0x142a53e1e: mov rcx, rdx
    rcx = v4876;

    // 0x142a53e21: shr rcx, 0x3c
    rcx = t106;

    // 0x142a53e25: mov r8, rdx
    r8 = v4876;

    // 0x142a53e28: shr r8, 0x20
    r8 = t107;

    // 0x142a53e2c: shr r8, cl
    r8 = t108;

    // 0x142a53e2f: xor r8, rdx
    r8 = t109;

    // 0x142a53e32: imul r8, rax
    r8 = t110;

    // 0x142a53e36: xor r8, rsi
    r8 = t111;

    // 0x142a53e43: sub r10, rdi
    r10 = t112;

    // 0x142a53e46: mov rcx, rdi
    rcx = v4821;

    // 0x142a53e49: neg rcx
    rcx = t113;

    // 0x142a53e54: mov rsi, r11
    rsi = v4863;

    // 0x142a53e5e: sub rcx, r10
    rcx = v4935;

    // 0x142a53e6b: add r12, rcx
    r12 = t114;

    // 0x142a53e6e: mov rax, qword ptr [rbp - 0x28]
    rax = v4171;

    // 0x142a53e72: imul r12, rax
    r12 = v4981;

    // 0x142a53e80: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4394;

    // 0x142a53e87: imul r11, rax
    r11 = v4999;

    // 0x142a53e8b: mov r15, r11
    r15 = v5007;

    // 0x142a53e9c: imul r9, rbx
    r9 = t115;

    // 0x142a53eb1: mov r11, r13
    r11 = v4554;

    // 0x142a53ed4: mov rax, rdx
    rax = v4997;

    // 0x142a53ee5: add rdx, rax
    rdx = v5099;

    // 0x142a53efc: add rdx, r8
    rdx = t116;

    // 0x142a53f03: sub r8, rdi
    r8 = t117;

    // 0x142a53f06: sub r8, r10
    r8 = v5163;

    // 0x142a53f09: sub r8, r12
    r8 = t118;

    // 0x142a53f16: add rdx, r8
    rdx = t119;

    // 0x142a53f19: imul rdx, qword ptr [rbp - 0x70]
    rdx = t120;

    // 0x142a53f1e: lea rsi, [r12 + rdx]
    rsi = t121;

    // 0x142a53f22: sub rcx, rsi
    rcx = t122;

    // 0x142a53f2f: add rax, rcx
    rax = t123;

    // 0x142a53f3c: imul rcx, qword ptr [rbp - 0x18]
    rcx = t124;

    // 0x142a53f4b: add r13, rcx
    r13 = t125;

    // 0x142a53f4e: mov r8, qword ptr [rbp - 0x48]
    r8 = v2792;

    // 0x142a53f52: imul r13, r8
    r13 = t126;

    // 0x142a53f67: mov rcx, r8
    rcx = v5252;

    // 0x142a53f6e: mov r14, r8
    r14 = v5252;

    // 0x142a53f83: sub r14, rdi
    r14 = t127;

    // 0x142a53f90: add r15, r14
    r15 = t128;

    // 0x142a53f93: mov rcx, r15
    rcx = v5309;

    // 0x142a53f96: sub rcx, r10
    rcx = v5317;

    // 0x142a53f99: sub rcx, r12
    rcx = t129;

    // 0x142a53f9c: sub rcx, rdx
    rcx = t130;

    // 0x142a53f9f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4366;

    // 0x142a53fa3: add rdi, rdx
    rdi = t131;

    // 0x142a53faa: add r10, rdi
    r10 = v5345;

    // 0x142a53fad: add r10, rsi
    r10 = t132;

    // 0x142a53fb0: mov r14, qword ptr [rbp - 0x60]
    r14 = v4250;

    // 0x142a53fb4: imul rax, r14
    rax = v5213;

    // 0x142a53fb8: sub rcx, rax
    rcx = t133;

    // 0x142a53fbb: add r10, rax
    r10 = t134;

    // 0x142a53fc8: add rax, r10
    rax = t135;

    // 0x142a53fd0: add rax, rcx
    rax = v5404;

    // 0x142a53fd7: mov rax, qword ptr [rbp - 8]
    rax = v4935;

    // 0x142a53fdb: sub rax, rdx
    rax = t136;

    // 0x142a53fe8: add r8, rax
    r8 = t137;

    // 0x142a53feb: mov rcx, rax
    rcx = v5437;

    // 0x142a53ffb: add rax, rcx
    rax = t138;

    // 0x142a53ffe: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4863;

    // 0x142a54009: sub rax, r8
    rax = v5466;

    // 0x142a54016: add rdx, rax
    rdx = t139;

    // 0x142a54019: mov r11, rcx
    r11 = v5474;

    // 0x142a5401c: mov rax, qword ptr [rbp - 0x80]
    rax = v3225;

    // 0x142a54043: add rsi, r12
    rsi = v5521;

    // 0x142a54046: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4184;

    // 0x142a54051: imul rdx, rdi
    rdx = t140;

    // 0x142a54071: add rax, r10
    rax = v5560;

    // 0x142a54074: imul rax, rdi
    rax = t141;

    // 0x142a5407c: or rdi, rcx
    rdi = v5533;

    // 0x142a5407f: mov rdx, rdi
    rdx = v5585;

    // 0x142a54082: mov rax, qword ptr [rbp - 0xa0]
    rax = v4379;

    // 0x142a54089: imul rdx, rax
    rdx = t142;

    // 0x142a5409b: imul rcx, rdx
    rcx = t143;

    // 0x142a5409f: add rcx, qword ptr [rbp - 0xb0]
    rcx = t144;

    // 0x142a540a6: imul rax, r9
    rax = t145;

    // 0x142a540aa: mov r9, rax
    r9 = v5616;

    // 0x142a540ad: mov rax, qword ptr [rbp - 0xa8]
    rax = v5082;

    // 0x142a540b4: imul rax, rdx
    rax = t146;

    // 0x142a540b8: add rax, r9
    rax = t147;

    // 0x142a540c9: add rdx, rax
    rdx = t148;

    // 0x142a540cc: add rbx, rax
    rbx = t149;

    // 0x142a540cf: imul rdx, r14
    rdx = v5646;

    // 0x142a540d3: sub rbx, rdx
    rbx = t150;

    // 0x142a540e0: add r14, rbx
    r14 = t151;

    // 0x142a540e3: add rdx, rcx
    rdx = t152;

    // 0x142a540eb: add rdx, r14
    rdx = v5684;

    // 0x142a540ee: mov r14, qword ptr [rbp - 0x68]
    r14 = v2673;

    // 0x142a540f2: mov rax, qword ptr [rbp - 0x10]
    rax = v5416;

    // 0x142a5410b: mov r13, qword ptr [rbp - 0x18]
    r13 = v4284;

    // 0x142a5410f: imul rax, r13
    rax = t153;

    // 0x142a5411d: add rdx, rax
    rdx = t154;

    // 0x142a54120: imul rdx, qword ptr [rbp - 0xb8]
    rdx = t155;

    // 0x142a54139: imul rax, r13
    rax = t156;

    // 0x142a54147: add rdx, rax
    rdx = t157;

    // 0x142a5414a: imul rdx, qword ptr [rbp - 0xe0]
    rdx = t158;

    // 0x142a54171: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3225;

    // 0x142a54175: mov r9, rbx
    r9 = v5813;

    // 0x142a5417c: add rax, r9
    rax = v5817;

    // 0x142a5418d: add rbx, r12
    rbx = v5521;

    // 0x142a54190: add rax, rsi
    rax = v5535;

    // 0x142a54193: sub rbx, rsi
    rbx = v5835;

    // 0x142a54196: mov r9, qword ptr [rbp - 0x88]
    r9 = v3135;

    // 0x142a5419d: lea rcx, [rbx + r9]
    rcx = v5859;

    // 0x142a541a1: imul r9, rdx
    r9 = t159;

    // 0x142a541a5: add r9, rbx
    r9 = v5863;

    // 0x142a541a8: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4250;

    // 0x142a541ac: imul rcx, rbx
    rcx = v5861;

    // 0x142a541b0: add rax, rcx
    rax = v5877;

    // 0x142a541b3: sub r9, rcx
    r9 = t160;

    // 0x142a541b6: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4153;

    // 0x142a541be: add r9, rax
    r9 = v5881;

    // 0x142a541c8: mov rax, qword ptr [rbp - 0xc8]
    rax = v4336;

    // 0x142a541e0: imul rax, r13
    rax = t161;

    // 0x142a541ee: add rcx, rax
    rcx = t162;

    // 0x142a541f1: imul rcx, qword ptr [rbp - 0xd8]
    rcx = t163;

    // 0x142a54200: mov rax, qword ptr [rbp - 0xd0]
    rax = v4351;

    // 0x142a54218: mov r11, qword ptr [rbp - 0x78]
    r11 = v3516;

    // 0x142a5421c: mov rcx, r11
    rcx = v5981;

    // 0x142a5421f: imul rcx, rax
    rcx = t164;

    // 0x142a54223: imul rdi, r11
    rdi = t165;

    // 0x142a54235: imul r9, rdi
    r9 = t166;

    // 0x142a54239: add r9, rcx
    r9 = t167;

    // 0x142a5423c: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4554;

    // 0x142a54243: imul rdx, r11
    rdx = t168;

    // 0x142a5424d: and r11, 0xffffffffffffff00
    r11 = t169;

    // 0x142a54257: or rcx, r11
    rcx = t170;

    // 0x142a5425e: imul r11, rdi
    r11 = t171;

    // 0x142a54262: add r11, rdx
    r11 = t172;

    // 0x142a54265: lea rdx, [r11 + rcx]
    rdx = t173;

    // 0x142a54269: imul rcx, rax
    rcx = t174;

    // 0x142a5426d: add rcx, r11
    rcx = t175;

    // 0x142a54270: imul rdx, rbx
    rdx = v6060;

    // 0x142a54274: sub rcx, rdx
    rcx = t176;

    // 0x142a54277: add rdx, r9
    rdx = t177;

    // 0x142a5427e: add rdx, rcx
    rdx = v6086;

    // 0x142a54288: sub r15, r8
    r15 = v5309;

    // 0x142a5428b: add r8, qword ptr [rbp - 0x48]
    r8 = v5345;

    // 0x142a5428f: mov rax, qword ptr [rbp - 0x40]
    rax = v5539;

    // 0x142a54293: sub r15, rax
    r15 = t178;

    // 0x142a54296: add r8, rax
    r8 = t179;

    // 0x142a542a3: add rax, r8
    rax = t180;

    // 0x142a542aa: add rax, r15
    rax = v6153;

    // 0x142a542b4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5144;

    // 0x142a542b8: imul rdx, qword ptr [rbp - 0x70]
    rdx = t181;

    // 0x142a542bd: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5007;

    // 0x142a542d2: add rax, rdx
    rax = t182;

    // 0x142a542dc: mov rdx, qword ptr [rbp - 8]
    rdx = v5570;

    // 0x142a542e0: sub r10, rdx
    r10 = t183;

    // 0x142a542ed: add rax, r10
    rax = t184;

    // 0x142a542f0: imul rax, rbx
    rax = v6241;

    // 0x142a542f4: sub r10, rax
    r10 = t185;

    // 0x142a542fb: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5107;

    // 0x142a542ff: add rcx, rdx
    rcx = t186;

    // 0x142a54302: add rcx, rax
    rcx = t187;

    // 0x142a54305: add rcx, r10
    rcx = v6275;

    // 0x142a54312: add rax, rcx
    rax = t188;

    // 0x142a54315: add rax, qword ptr [rbp - 0x10]
    rax = t189;

    // 0x142a54319: mov r12, r14
    r12 = v5704;

    // 0x142a54323: pop rbp
    rbp = v2057;

    // 0x14047f8f7: mov rsp, r12
    rsp = v6309;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5696;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5239;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5759;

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
    rax = v5903;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v5922;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5951;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v5966;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6098;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14047f907: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t190;
    *(uint8_t*)0x7fff001fee4e = t191;
    *(uint8_t*)0x7fff001fee4d = t192;
    *(uint8_t*)0x7fff001fee4c = t193;
    *(uint8_t*)0x7fff001fee4b = t194;
    *(uint8_t*)0x7fff001fee4a = t195;
    *(uint8_t*)0x7fff001fee49 = t196;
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
    *(uint8_t*)0x7fff001fee77 = t197;
    *(uint8_t*)0x7fff001fee76 = t198;
    *(uint8_t*)0x7fff001fee75 = t199;
    *(uint8_t*)0x7fff001fee74 = t200;
    *(uint8_t*)0x7fff001fee73 = t201;
    *(uint8_t*)0x7fff001fee72 = t202;
    *(uint8_t*)0x7fff001fee71 = t203;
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
    *(uint8_t*)0x7fff001fee97 = t204;
    *(uint8_t*)0x7fff001fee96 = t205;
    *(uint8_t*)0x7fff001fee95 = t206;
    *(uint8_t*)0x7fff001fee94 = t207;
    *(uint8_t*)0x7fff001fee93 = t208;
    *(uint8_t*)0x7fff001fee92 = t209;
    *(uint8_t*)0x7fff001fee91 = t210;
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
    *(uint8_t*)0x7fff001feecf = t211;
    *(uint8_t*)0x7fff001feece = t212;
    *(uint8_t*)0x7fff001feecd = t213;
    *(uint8_t*)0x7fff001feecc = t214;
    *(uint8_t*)0x7fff001feecb = t215;
    *(uint8_t*)0x7fff001feeca = t216;
    *(uint8_t*)0x7fff001feec9 = t217;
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
    *(uint8_t*)0x7fff001fee27 = t218;
    *(uint8_t*)0x7fff001fee26 = t219;
    *(uint8_t*)0x7fff001fee25 = t220;
    *(uint8_t*)0x7fff001fee24 = t221;
    *(uint8_t*)0x7fff001fee23 = t222;
    *(uint8_t*)0x7fff001fee22 = t223;
    *(uint8_t*)0x7fff001fee21 = t224;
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
    *(uint8_t*)0x7fff001fef2f = t225;
    *(uint8_t*)0x7fff001fef2e = t226;
    *(uint8_t*)0x7fff001fef2d = t227;
    *(uint8_t*)0x7fff001fef2c = t228;
    *(uint8_t*)0x7fff001fef2b = t229;
    *(uint8_t*)0x7fff001fef2a = t230;
    *(uint8_t*)0x7fff001fef29 = t231;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t232;
    *(uint8_t*)0x7fff001fef3e = t233;
    *(uint8_t*)0x7fff001fef3d = t234;
    *(uint8_t*)0x7fff001fef3c = t235;
    *(uint8_t*)0x7fff001fef3b = t236;
    *(uint8_t*)0x7fff001fef3a = t237;
    *(uint8_t*)0x7fff001fef39 = t238;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t239;
    *(uint8_t*)0x7fff001fef46 = t240;
    *(uint8_t*)0x7fff001fef45 = t241;
    *(uint8_t*)0x7fff001fef44 = t242;
    *(uint8_t*)0x7fff001fef43 = t243;
    *(uint8_t*)0x7fff001fef42 = t244;
    *(uint8_t*)0x7fff001fef41 = t245;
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
    *(uint8_t*)0x7fff001fef67 = t246;
    *(uint8_t*)0x7fff001fef66 = t247;
    *(uint8_t*)0x7fff001fef65 = t248;
    *(uint8_t*)0x7fff001fef64 = t249;
    *(uint8_t*)0x7fff001fef63 = t250;
    *(uint8_t*)0x7fff001fef62 = t251;
    *(uint8_t*)0x7fff001fef61 = t252;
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
    *(uint8_t*)0x7fff001fef97 = t253;
    *(uint8_t*)0x7fff001fef96 = t254;
    *(uint8_t*)0x7fff001fef95 = t255;
    *(uint8_t*)0x7fff001fef94 = t256;
    *(uint8_t*)0x7fff001fef93 = t257;
    *(uint8_t*)0x7fff001fef92 = t258;
    *(uint8_t*)0x7fff001fef91 = t259;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t260;
    *(uint8_t*)0x7fff001fef9e = t261;
    *(uint8_t*)0x7fff001fef9d = t262;
    *(uint8_t*)0x7fff001fef9c = t263;
    *(uint8_t*)0x7fff001fef9b = t264;
    *(uint8_t*)0x7fff001fef9a = t265;
    *(uint8_t*)0x7fff001fef99 = t266;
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
    *(uint8_t*)0x7fff001fefb7 = t267;
    *(uint8_t*)0x7fff001fefb6 = t268;
    *(uint8_t*)0x7fff001fefb5 = t269;
    *(uint8_t*)0x7fff001fefb4 = t270;
    *(uint8_t*)0x7fff001fefb3 = t271;
    *(uint8_t*)0x7fff001fefb2 = t272;
    *(uint8_t*)0x7fff001fefb1 = t273;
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

    // 0x1403e22a8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417feefd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417fef0e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a5375c: push rbp
    *(uint8_t*)0x7fff001fee37 = t246;
    *(uint8_t*)0x7fff001fee36 = t247;
    *(uint8_t*)0x7fff001fee35 = t248;
    *(uint8_t*)0x7fff001fee34 = t249;
    *(uint8_t*)0x7fff001fee33 = t250;
    *(uint8_t*)0x7fff001fee32 = t251;
    *(uint8_t*)0x7fff001fee31 = t252;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a53774: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v2794;

    // 0x142a5379f: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1d06b535073923c0;

    // 0x142a537d1: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2869;

    // 0x142a53824: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t274;
    *(uint8_t*)0x7fff001fed5e = t275;
    *(uint8_t*)0x7fff001fed5d = t276;
    *(uint8_t*)0x7fff001fed5c = t277;
    *(uint8_t*)0x7fff001fed5b = t278;
    *(uint8_t*)0x7fff001fed5a = t279;
    *(uint8_t*)0x7fff001fed59 = t280;
    *(uint64_t*)0x7fff001fed58 = v2967;

    // 0x142a53864: cmp rdx, r8
    *(bytes<0>*)<sym> = v3074;

    // 0x142a53867: adc ebx, r9d
    *(bytes<0>*)<sym> = t281;

    // 0x142a5386d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a53879: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t282;
    *(uint8_t*)0x7fff001fedae = t283;
    *(uint8_t*)0x7fff001fedad = t284;
    *(uint8_t*)0x7fff001fedac = t285;
    *(uint8_t*)0x7fff001fedab = t286;
    *(uint8_t*)0x7fff001fedaa = t287;
    *(uint8_t*)0x7fff001feda9 = t288;
    *(uint64_t*)0x7fff001feda8 = v3135;

    // 0x142a5388c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x700bfddf1645b36d;

    // 0x142a53892: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3170;

    // 0x142a5394a: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3225;

    // 0x142a53969: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3421;

    // 0x142a5397b: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v3457;

    // 0x142a5398f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3484;

    // 0x142a539a1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5562a671364b6c86;

    // 0x142a53a17: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t289;
    *(uint8_t*)0x7fff001fedbe = t290;
    *(uint8_t*)0x7fff001fedbd = t291;
    *(uint8_t*)0x7fff001fedbc = t292;
    *(uint8_t*)0x7fff001fedbb = t293;
    *(uint8_t*)0x7fff001fedba = t294;
    *(uint8_t*)0x7fff001fedb9 = t295;
    *(uint64_t*)0x7fff001fedb8 = v3516;

    // 0x142a53a7c: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x142a53aa3: cmp r12, rcx
    *(bytes<0>*)<sym> = t296;

    // 0x142a53ace: movzx ecx, r11b
    *(bytes<0>*)<sym> = t297;
    *(bytes<0>*)<sym> = t298;

    // 0x142a53ad2: and edx, ecx
    *(bytes<0>*)<sym> = t299;

    // 0x142a53ad4: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t300;
    *(uint8_t*)0x7fff001fedc6 = t301;
    *(uint8_t*)0x7fff001fedc5 = t302;
    *(uint8_t*)0x7fff001fedc4 = t303;
    *(uint8_t*)0x7fff001fedc3 = t304;
    *(uint8_t*)0x7fff001fedc2 = t305;
    *(uint8_t*)0x7fff001fedc1 = t306;
    *(uint64_t*)0x7fff001fedc0 = v3870;

    // 0x142a53b2b: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x142a53b51: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3899;

    // 0x142a53bb9: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4153;

    // 0x142a53bc1: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4171;

    // 0x142a53bc8: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t307;
    *(uint8_t*)0x7fff001fed76 = t308;
    *(uint8_t*)0x7fff001fed75 = t309;
    *(uint8_t*)0x7fff001fed74 = t310;
    *(uint8_t*)0x7fff001fed73 = t311;
    *(uint8_t*)0x7fff001fed72 = t312;
    *(uint8_t*)0x7fff001fed71 = t313;
    *(uint64_t*)0x7fff001fed70 = v4184;

    // 0x142a53bdf: cmp qword ptr [rbp - 0x10], 0
    *(bytes<0>*)<sym> = v3421;

    // 0x142a53bf4: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4250;

    // 0x142a53c12: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t314;
    *(uint8_t*)0x7fff001fee1e = t315;
    *(uint8_t*)0x7fff001fee1d = t316;
    *(uint8_t*)0x7fff001fee1c = t317;
    *(uint8_t*)0x7fff001fee1b = t318;
    *(uint8_t*)0x7fff001fee1a = t319;
    *(uint8_t*)0x7fff001fee19 = t320;
    *(uint64_t*)0x7fff001fee18 = v4284;

    // 0x142a53c4a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t321;
    *(uint8_t*)0x7fff001fed6e = t322;
    *(uint8_t*)0x7fff001fed6d = t323;
    *(uint8_t*)0x7fff001fed6c = t324;
    *(uint8_t*)0x7fff001fed6b = t325;
    *(uint8_t*)0x7fff001fed6a = t326;
    *(uint8_t*)0x7fff001fed69 = t327;
    *(uint64_t*)0x7fff001fed68 = v4336;

    // 0x142a53c59: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t328;
    *(uint8_t*)0x7fff001fed66 = t329;
    *(uint8_t*)0x7fff001fed65 = t330;
    *(uint8_t*)0x7fff001fed64 = t331;
    *(uint8_t*)0x7fff001fed63 = t332;
    *(uint8_t*)0x7fff001fed62 = t333;
    *(uint8_t*)0x7fff001fed61 = t334;
    *(uint64_t*)0x7fff001fed60 = v4351;

    // 0x142a53c63: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x31;
    *(uint8_t*)0x7fff001fedde = 0xd1;
    *(uint8_t*)0x7fff001feddd = 0x24;
    *(uint8_t*)0x7fff001feddc = 0xa9;
    *(uint8_t*)0x7fff001feddb = 0x85;
    *(uint8_t*)0x7fff001fedda = 0x2f;
    *(uint8_t*)0x7fff001fedd9 = 0xad;
    *(uint64_t*)0x7fff001fedd8 = v4366;

    // 0x142a53c6b: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t335;
    *(uint8_t*)0x7fff001fed96 = t336;
    *(uint8_t*)0x7fff001fed95 = t337;
    *(uint8_t*)0x7fff001fed94 = t338;
    *(uint8_t*)0x7fff001fed93 = t339;
    *(uint8_t*)0x7fff001fed92 = t340;
    *(uint8_t*)0x7fff001fed91 = t341;
    *(uint64_t*)0x7fff001fed90 = v4379;

    // 0x142a53c80: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4394;

    // 0x142a53c96: mov qword ptr [rdi + rdx], rax
    *(uint8_t*)0x7fff001ff00f = t342;
    *(uint8_t*)0x7fff001ff00e = t343;
    *(uint8_t*)0x7fff001ff00d = t344;
    *(uint8_t*)0x7fff001ff00c = t345;
    *(uint8_t*)0x7fff001ff00b = t346;
    *(uint8_t*)0x7fff001ff00a = t347;
    *(uint8_t*)0x7fff001ff009 = t348;
    *(uint64_t*)0x7fff001ff008 = v4407;

    // 0x142a53d14: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x700bfddf1645b36e;

    // 0x142a53d63: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t349;
    *(uint8_t*)0x7fff001fed7e = t350;
    *(uint8_t*)0x7fff001fed7d = t351;
    *(uint8_t*)0x7fff001fed7c = t352;
    *(uint8_t*)0x7fff001fed7b = t353;
    *(uint8_t*)0x7fff001fed7a = t354;
    *(uint8_t*)0x7fff001fed79 = t355;
    *(uint64_t*)0x7fff001fed78 = v4428;

    // 0x142a53e4c: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t356;
    *(uint8_t*)0x7fff001fee2e = t357;
    *(uint8_t*)0x7fff001fee2d = t358;
    *(uint8_t*)0x7fff001fee2c = t359;
    *(uint8_t*)0x7fff001fee2b = t360;
    *(uint8_t*)0x7fff001fee2a = t361;
    *(uint8_t*)0x7fff001fee29 = t362;
    *(uint64_t*)0x7fff001fee28 = v4935;

    // 0x142a53e57: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4863;

    // 0x142a53e8e: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x86;
    *(uint8_t*)0x7fff001fee0e = 0xff;
    *(uint8_t*)0x7fff001fee0d = 0xb;
    *(uint8_t*)0x7fff001fee0c = 0x34;
    *(uint8_t*)0x7fff001fee0b = 0xae;
    *(uint8_t*)0x7fff001fee0a = 0x8d;
    *(uint8_t*)0x7fff001fee09 = 0x68;
    *(uint64_t*)0x7fff001fee08 = v5007;

    // 0x142a53ea0: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t363;
    *(uint8_t*)0x7fff001fed86 = t364;
    *(uint8_t*)0x7fff001fed85 = t365;
    *(uint8_t*)0x7fff001fed84 = t366;
    *(uint8_t*)0x7fff001fed83 = t367;
    *(uint8_t*)0x7fff001fed82 = t368;
    *(uint8_t*)0x7fff001fed81 = t369;
    *(uint64_t*)0x7fff001fed80 = v5026;

    // 0x142a53eb4: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0xe5;
    *(uint8_t*)0x7fff001fed9e = 0x11;
    *(uint8_t*)0x7fff001fed9d = 0x7d;
    *(uint8_t*)0x7fff001fed9c = 0x7e;
    *(uint8_t*)0x7fff001fed9b = 0xe5;
    *(uint8_t*)0x7fff001fed9a = 0xa2;
    *(uint8_t*)0x7fff001fed99 = 0xe9;
    *(uint64_t*)0x7fff001fed98 = v4554;

    // 0x142a53ec1: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xa4;
    *(uint8_t*)0x7fff001fee16 = 0x42;
    *(uint8_t*)0x7fff001fee15 = 0xcf;
    *(uint8_t*)0x7fff001fee14 = 0xde;
    *(uint8_t*)0x7fff001fee13 = 0x5c;
    *(uint8_t*)0x7fff001fee12 = 0xa9;
    *(uint8_t*)0x7fff001fee11 = 0x54;
    *(uint64_t*)0x7fff001fee10 = v5063;

    // 0x142a53ec9: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x91;
    *(uint8_t*)0x7fff001fed8e = 0xb9;
    *(uint8_t*)0x7fff001fed8d = 0x1f;
    *(uint8_t*)0x7fff001fed8c = 0x7e;
    *(uint8_t*)0x7fff001fed8b = 0xd9;
    *(uint8_t*)0x7fff001fed8a = 0x69;
    *(uint8_t*)0x7fff001fed89 = 0xdc;
    *(uint64_t*)0x7fff001fed88 = v5082;

    // 0x142a53ee8: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0x40;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x3d;
    *(uint64_t*)0x7fff001fee00 = v5107;

    // 0x142a53eff: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t370;
    *(uint8_t*)0x7fff001fedfe = t371;
    *(uint8_t*)0x7fff001fedfd = t372;
    *(uint8_t*)0x7fff001fedfc = t373;
    *(uint8_t*)0x7fff001fedfb = t374;
    *(uint8_t*)0x7fff001fedfa = t375;
    *(uint8_t*)0x7fff001fedf9 = t376;
    *(uint64_t*)0x7fff001fedf8 = v5144;

    // 0x142a53fa6: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t377;
    *(uint8_t*)0x7fff001fedee = t378;
    *(uint8_t*)0x7fff001feded = t379;
    *(uint8_t*)0x7fff001fedec = t380;
    *(uint8_t*)0x7fff001fedeb = t381;
    *(uint8_t*)0x7fff001fedea = t382;
    *(uint8_t*)0x7fff001fede9 = t383;
    *(uint64_t*)0x7fff001fede8 = v5345;

    // 0x142a53fd3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t384;
    *(uint8_t*)0x7fff001fee26 = t385;
    *(uint8_t*)0x7fff001fee25 = t386;
    *(uint8_t*)0x7fff001fee24 = t387;
    *(uint8_t*)0x7fff001fee23 = t388;
    *(uint8_t*)0x7fff001fee22 = t389;
    *(uint8_t*)0x7fff001fee21 = t390;
    *(uint64_t*)0x7fff001fee20 = v5416;

    // 0x142a54055: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t391;
    *(uint8_t*)0x7fff001fedf6 = t392;
    *(uint8_t*)0x7fff001fedf5 = t393;
    *(uint8_t*)0x7fff001fedf4 = t394;
    *(uint8_t*)0x7fff001fedf3 = t395;
    *(uint8_t*)0x7fff001fedf2 = t396;
    *(uint8_t*)0x7fff001fedf1 = t397;
    *(uint64_t*)0x7fff001fedf0 = v5539;

    // 0x142a54078: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t398;
    *(uint8_t*)0x7fff001fee2e = t399;
    *(uint8_t*)0x7fff001fee2d = t400;
    *(uint8_t*)0x7fff001fee2c = t401;
    *(uint8_t*)0x7fff001fee2b = t402;
    *(uint8_t*)0x7fff001fee2a = t403;
    *(uint8_t*)0x7fff001fee29 = t404;
    *(uint64_t*)0x7fff001fee28 = v5570;

    // 0x142a540f6: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = t405;
    *(uint8_t*)0x7fff001fee46 = t406;
    *(uint8_t*)0x7fff001fee45 = t407;
    *(uint8_t*)0x7fff001fee44 = t408;
    *(uint8_t*)0x7fff001fee43 = t409;
    *(uint8_t*)0x7fff001fee42 = t410;
    *(uint8_t*)0x7fff001fee41 = t411;
    *(uint64_t*)0x7fff001fee40 = v5706;

    // 0x142a540f9: mov qword ptr [r14 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t412;
    *(uint8_t*)0x7fff001fee4e = t413;
    *(uint8_t*)0x7fff001fee4d = t414;
    *(uint8_t*)0x7fff001fee4c = t415;
    *(uint8_t*)0x7fff001fee4b = t416;
    *(uint8_t*)0x7fff001fee4a = t417;
    *(uint8_t*)0x7fff001fee49 = t418;
    *(uint64_t*)0x7fff001fee48 = v5696;

    // 0x142a540fd: mov qword ptr [r14 + 0x48], r13
    *(uint8_t*)0x7fff001fee8f = t419;
    *(uint8_t*)0x7fff001fee8e = t420;
    *(uint8_t*)0x7fff001fee8d = t421;
    *(uint8_t*)0x7fff001fee8c = t422;
    *(uint8_t*)0x7fff001fee8b = t423;
    *(uint8_t*)0x7fff001fee8a = t424;
    *(uint8_t*)0x7fff001fee89 = t425;
    *(uint64_t*)0x7fff001fee88 = v5239;

    // 0x142a54128: mov qword ptr [r14 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t426;
    *(uint8_t*)0x7fff001feece = t427;
    *(uint8_t*)0x7fff001feecd = t428;
    *(uint8_t*)0x7fff001feecc = t429;
    *(uint8_t*)0x7fff001feecb = t430;
    *(uint8_t*)0x7fff001feeca = t431;
    *(uint8_t*)0x7fff001feec9 = t432;
    *(uint64_t*)0x7fff001feec8 = v5759;

    // 0x142a54152: mov qword ptr [r14 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t433;
    *(uint8_t*)0x7fff001feeee = t434;
    *(uint8_t*)0x7fff001feeed = t435;
    *(uint8_t*)0x7fff001feeec = t436;
    *(uint8_t*)0x7fff001feeeb = t437;
    *(uint8_t*)0x7fff001feeea = t438;
    *(uint8_t*)0x7fff001feee9 = t439;
    *(uint64_t*)0x7fff001feee8 = v5790;

    // 0x142a541c1: mov qword ptr [r14 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t440;
    *(uint8_t*)0x7fff001fef36 = t441;
    *(uint8_t*)0x7fff001fef35 = t442;
    *(uint8_t*)0x7fff001fef34 = t443;
    *(uint8_t*)0x7fff001fef33 = t444;
    *(uint8_t*)0x7fff001fef32 = t445;
    *(uint8_t*)0x7fff001fef31 = t446;
    *(uint64_t*)0x7fff001fef30 = v5903;

    // 0x142a541cf: mov qword ptr [r14 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t447;
    *(uint8_t*)0x7fff001fef3e = t448;
    *(uint8_t*)0x7fff001fef3d = t449;
    *(uint8_t*)0x7fff001fef3c = t450;
    *(uint8_t*)0x7fff001fef3b = t451;
    *(uint8_t*)0x7fff001fef3a = t452;
    *(uint8_t*)0x7fff001fef39 = t453;
    *(uint64_t*)0x7fff001fef38 = v5922;

    // 0x142a541f9: mov qword ptr [r14 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t454;
    *(uint8_t*)0x7fff001fef46 = t455;
    *(uint8_t*)0x7fff001fef45 = t456;
    *(uint8_t*)0x7fff001fef44 = t457;
    *(uint8_t*)0x7fff001fef43 = t458;
    *(uint8_t*)0x7fff001fef42 = t459;
    *(uint8_t*)0x7fff001fef41 = t460;
    *(uint64_t*)0x7fff001fef40 = v5951;

    // 0x142a54207: mov qword ptr [r14 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t461;
    *(uint8_t*)0x7fff001fef9e = t462;
    *(uint8_t*)0x7fff001fef9d = t463;
    *(uint8_t*)0x7fff001fef9c = t464;
    *(uint8_t*)0x7fff001fef9b = t465;
    *(uint8_t*)0x7fff001fef9a = t466;
    *(uint8_t*)0x7fff001fef99 = t467;
    *(uint64_t*)0x7fff001fef98 = v5966;

    // 0x142a54281: mov qword ptr [r14 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t468;
    *(uint8_t*)0x7fff001fefb6 = t469;
    *(uint8_t*)0x7fff001fefb5 = t470;
    *(uint8_t*)0x7fff001fefb4 = t471;
    *(uint8_t*)0x7fff001fefb3 = t472;
    *(uint8_t*)0x7fff001fefb2 = t473;
    *(uint8_t*)0x7fff001fefb1 = t474;
    *(uint64_t*)0x7fff001fefb0 = v6098;

    // 0x142a542ad: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t475;
    *(uint8_t*)0x7fff001fefde = t476;
    *(uint8_t*)0x7fff001fefdd = t477;
    *(uint8_t*)0x7fff001fefdc = t478;
    *(uint8_t*)0x7fff001fefdb = t479;
    *(uint8_t*)0x7fff001fefda = t480;
    *(uint8_t*)0x7fff001fefd9 = t481;
    *(uint64_t*)0x7fff001fefd8 = v6165;

    // 0x142a542d5: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t482;
    *(uint8_t*)0x7fff001fefe6 = t483;
    *(uint8_t*)0x7fff001fefe5 = t484;
    *(uint8_t*)0x7fff001fefe4 = t485;
    *(uint8_t*)0x7fff001fefe3 = t486;
    *(uint8_t*)0x7fff001fefe2 = t487;
    *(uint8_t*)0x7fff001fefe1 = t488;
    *(uint64_t*)0x7fff001fefe0 = v6210;

    // 0x14047f8fa: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xf8;
    *(uint64_t*)0x7fff001fee38 = 0x14047f8ff;

    // 0x14047f907: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xf9;
    *(uint64_t*)0x7fff001feff8 = 0x14047f90b;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;
```
