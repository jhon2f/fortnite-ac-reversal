# Devirtualized pseudocode — chain bdll_1803edd0a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803edd0a` |
| seed | `0x32145ea5b45bf636` |
| insns_emulated | `3390` |
| expected_insns | `672` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x35a130e6374624fe` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 680 |
| raw mem_writes | 6336 |
| stmts after lifting | 1876 |
| constant-only writes before fold | 985 |
| constant-only writes after fold  | 985 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 473 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x1e03bf0c9614fd90
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x35a130e637462500
```

## CSE common sub-expressions

```
    t1 = (v2860 & v2858)
    t2 = (0x2348 + v2831)
    t3 = (v2869 & v2858)
    t4 = (v2831 >> 0x23)
    t5 = zext<?>(v2893)
    t6 = (v2894 << 0x23)
    t7 = (v2871 - v2909)
    t8 = (v2911 + v2902)
    t9 = (v3510 ^ v3508)
   t10 = (v3512 * v3508)
   t11 = (v3523 >> 0x3c)
   t12 = (v3532 >> 0x20)
   t13 = (v3534 >> (zext<64>(extract<7:0>(v3525)) & 0x3f))
   t14 = (v3541 ^ v3519)
   t15 = (v3548 * v3508)
   t16 = (v3561 ^ v3559)
   t17 = (v3563 * v3559)
   t18 = (v3574 >> 0x3c)
   t19 = (v3583 >> 0x20)
   t20 = (v3585 >> (zext<64>(extract<7:0>(v3576)) & 0x3f))
   t21 = (v3592 ^ v3570)
   t22 = (v3599 * v3559)
   t23 = (v3555 ^ v3606)
   t24 = (v3619 ^ v3617)
   t25 = (v3621 * v3617)
   t26 = (v3632 >> 0x3c)
   t27 = (v3641 >> 0x20)
   t28 = (v3643 >> (zext<64>(extract<7:0>(v3634)) & 0x3f))
   t29 = (v3657 ^ v3610)
   t30 = (v3650 ^ v3628)
   t31 = (v3666 * v3617)
   t32 = (v3673 ^ v3606)
   t33 = (v3684 ^ v3677)
   t34 = (v3686 | v3659)
   t35 = (v3702 ^ v3700)
   t36 = (v3715 * v3700)
   t37 = (v3726 >> 0x3c)
   t38 = (v3735 >> 0x20)
   t39 = (v3737 >> (zext<64>(extract<7:0>(v3728)) & 0x3f))
   t40 = (v3744 ^ v3722)
   t41 = (v3751 * v3700)
   t42 = (v3758 ^ v3606)
   t43 = (v3769 ^ v3762)
   t44 = (v3771 | v3693)
   t45 = concat(0x0, ((v3824 == 1) ? 0x1 : 0x0))
   t46 = (v4029 ^ v4027)
   t47 = (v4031 * v4027)
   t48 = (v4042 >> 0x3c)
   t49 = (v4051 >> 0x20)
   t50 = (v4053 >> (zext<64>(extract<7:0>(v4044)) & 0x3f))
   t51 = zext<?>(v4082)
   t52 = (v4060 ^ v4038)
   t53 = (v4101 * v4027)
   t54 = (v4108 ^ v3606)
   t55 = (v4138 - v4130)
   t56 = (v4148 + v4140)
   t57 = (v4150 * v4083)
   t58 = (v4164 - v4158)
   t59 = (v4575 - v4158)
   t60 = (v4599 + v4591)
   t61 = (v4609 + v4158)
   t62 = (v4633 + v4625)
   t63 = (v4670 * v3904)
   t64 = (v4672 - v4676)
   t65 = (v4794 ^ v3930)
   t66 = (v4796 - v4814)
   t67 = (v4824 | v3780)
   t68 = (v4816 * v4826)
   t69 = -(v4814)
   t70 = (v4837 - v4833)
   t71 = (v4814 + v4857)
   t72 = -(v4857)
   t73 = (v4924 - v4926)
   t74 = (v4940 * v4936)
   t75 = (v4948 + v4944)
   t76 = (v4960 * v3969)
   t77 = (v4966 & v4968)
   t78 = (v4979 & v4968)
   t79 = (v4922 + v4952)
   t80 = (v5011 + v4952)
   t81 = (v5021 * v4826)
   t82 = (v4962 >> 0x23)
   t83 = zext<?>(v5055)
   t84 = (v4992 + v4952)
   t85 = (v5056 << 0x23)
   t86 = (v5064 + v5072)
   t87 = (v4936 + v4926)
   t88 = (v5095 * v5087)
   t89 = (v5101 - v5029)
   t90 = (v5109 + v5029)
   t91 = (v5164 - v5205)
   t92 = (v4668 * v5238)
   t93 = (v5331 * v4826)
   t94 = (v5350 * v5343)
   t95 = (v5197 - v5352)
   t96 = (v5352 + v5170)
   t97 = (v5374 + v5372)
   t98 = (v5429 - v5431)
   t99 = (v5450 * v5433)
  t100 = (v5457 + v5431)
  t101 = (v5480 * v5482)
  t102 = -(v5339)
  t103 = (v5606 + v5598)
  t104 = (v5608 * v5343)
  t105 = (v5598 + v4962)
  t106 = (v5620 - v5616)
  t107 = (v5616 + v5642)
  t108 = (v5654 + v5646)
  t109 = (v5733 * v5441)
  t110 = (v5715 - v5743)
  t111 = (v5755 + v5747)
  t112 = (v5743 + v5723)
  t113 = (v5773 + v5765)
  t114 = (v5812 * v5741)
  t115 = (v5820 + v5810)
  t116 = (v5847 * v5741)
  t117 = (v5855 + v5845)
  t118 = (v5880 - v5878)
  t119 = (v5890 + v5882)
  t120 = (v5892 * v5741)
  t121 = (v5912 + v5920)
  t122 = (v5979 * v5741)
  t123 = (v5969 - v5987)
  t124 = (v5999 + v5991)
  t125 = (v6021 + v6013)
  t126 = (v6043 + v5987)
  t127 = (v6075 + v6067)
  t128 = (v6077 + v4647)
  t129 = (v6271 * v6269)
  t130 = (v6277 >> 0x20)
  t131 = (v6286 >> 0x3c)
  t132 = (v6279 >> (zext<64>(extract<7:0>(v6288)) & 0x3f))
  t133 = (v6295 ^ v6273)
  t134 = (v6304 * v6269)
  t135 = (v6311 ^ v6267)
  t136 = (v6322 * v6315)
  t137 = -(v6324)
  t138 = (v6340 * v6315)
  t139 = -(v6342)
  t140 = (v6358 * v6315)
  t141 = -(v6360)
  t142 = (v6376 * v6315)
  t143 = (v6382 ^ v6267)
  t144 = (v6384 ^ v6378)
  t145 = (v6398 * v6315)
  t146 = (v6404 - v6400)
  t147 = extract<63:56>(v2059)
  t148 = extract<55:48>(v2059)
  t149 = extract<47:40>(v2059)
  t150 = extract<39:32>(v2059)
  t151 = extract<31:24>(v2059)
  t152 = extract<23:16>(v2059)
  t153 = extract<15:8>(v2059)
  t154 = extract<63:56>(v2050)
  t155 = extract<55:48>(v2050)
  t156 = extract<47:40>(v2050)
  t157 = extract<39:32>(v2050)
  t158 = extract<31:24>(v2050)
  t159 = extract<23:16>(v2050)
  t160 = extract<15:8>(v2050)
  t161 = extract<63:56>(v2056)
  t162 = extract<55:48>(v2056)
  t163 = extract<47:40>(v2056)
  t164 = extract<39:32>(v2056)
  t165 = extract<31:24>(v2056)
  t166 = extract<23:16>(v2056)
  t167 = extract<15:8>(v2056)
  t168 = extract<63:56>(v2048)
  t169 = extract<55:48>(v2048)
  t170 = extract<47:40>(v2048)
  t171 = extract<39:32>(v2048)
  t172 = extract<31:24>(v2048)
  t173 = extract<23:16>(v2048)
  t174 = extract<15:8>(v2048)
  t175 = extract<63:56>(v2049)
  t176 = extract<55:48>(v2049)
  t177 = extract<47:40>(v2049)
  t178 = extract<39:32>(v2049)
  t179 = extract<31:24>(v2049)
  t180 = extract<23:16>(v2049)
  t181 = extract<15:8>(v2049)
  t182 = extract<63:56>(v2055)
  t183 = extract<55:48>(v2055)
  t184 = extract<47:40>(v2055)
  t185 = extract<39:32>(v2055)
  t186 = extract<31:24>(v2055)
  t187 = extract<23:16>(v2055)
  t188 = extract<15:8>(v2055)
  t189 = extract<63:56>(v2054)
  t190 = extract<55:48>(v2054)
  t191 = extract<47:40>(v2054)
  t192 = extract<39:32>(v2054)
  t193 = extract<31:24>(v2054)
  t194 = extract<23:16>(v2054)
  t195 = extract<15:8>(v2054)
  t196 = extract<63:56>(v2051)
  t197 = extract<55:48>(v2051)
  t198 = extract<47:40>(v2051)
  t199 = extract<39:32>(v2051)
  t200 = extract<31:24>(v2051)
  t201 = extract<23:16>(v2051)
  t202 = extract<15:8>(v2051)
  t203 = extract<63:56>(v2247)
  t204 = extract<55:48>(v2247)
  t205 = extract<47:40>(v2247)
  t206 = extract<39:32>(v2247)
  t207 = extract<31:24>(v2247)
  t208 = extract<23:16>(v2247)
  t209 = extract<15:8>(v2247)
  t210 = extract<63:56>(v2058)
  t211 = extract<55:48>(v2058)
  t212 = extract<47:40>(v2058)
  t213 = extract<39:32>(v2058)
  t214 = extract<31:24>(v2058)
  t215 = extract<23:16>(v2058)
  t216 = extract<15:8>(v2058)
  t217 = extract<63:56>(v2053)
  t218 = extract<55:48>(v2053)
  t219 = extract<47:40>(v2053)
  t220 = extract<39:32>(v2053)
  t221 = extract<31:24>(v2053)
  t222 = extract<23:16>(v2053)
  t223 = extract<15:8>(v2053)
  t224 = extract<63:56>(v2057)
  t225 = extract<55:48>(v2057)
  t226 = extract<47:40>(v2057)
  t227 = extract<39:32>(v2057)
  t228 = extract<31:24>(v2057)
  t229 = extract<23:16>(v2057)
  t230 = extract<15:8>(v2057)
  t231 = (v2871 - v2862)
  t232 = (extract<31:0>(v2878) + zext<?>(v2887))
  t233 = extract<63:56>(v3506)
  t234 = extract<55:48>(v3506)
  t235 = extract<47:40>(v3506)
  t236 = extract<39:32>(v3506)
  t237 = extract<31:24>(v3506)
  t238 = extract<23:16>(v3506)
  t239 = extract<15:8>(v3506)
  t240 = extract<63:56>(v3839)
  t241 = extract<55:48>(v3839)
  t242 = extract<47:40>(v3839)
  t243 = extract<39:32>(v3839)
  t244 = extract<31:24>(v3839)
  t245 = extract<23:16>(v3839)
  t246 = extract<15:8>(v3839)
  t247 = extract<63:56>(v3865)
  t248 = extract<55:48>(v3865)
  t249 = extract<47:40>(v3865)
  t250 = extract<39:32>(v3865)
  t251 = extract<31:24>(v3865)
  t252 = extract<23:16>(v3865)
  t253 = extract<15:8>(v3865)
  t254 = extract<63:56>(v3878)
  t255 = extract<55:48>(v3878)
  t256 = extract<47:40>(v3878)
  t257 = extract<39:32>(v3878)
  t258 = extract<31:24>(v3878)
  t259 = extract<23:16>(v3878)
  t260 = extract<15:8>(v3878)
  t261 = extract<63:56>(v3891)
  t262 = extract<55:48>(v3891)
  t263 = extract<47:40>(v3891)
  t264 = extract<39:32>(v3891)
  t265 = extract<31:24>(v3891)
  t266 = extract<23:16>(v3891)
  t267 = extract<15:8>(v3891)
  t268 = extract<63:56>(v3904)
  t269 = extract<55:48>(v3904)
  t270 = extract<47:40>(v3904)
  t271 = extract<39:32>(v3904)
  t272 = extract<31:24>(v3904)
  t273 = extract<23:16>(v3904)
  t274 = extract<15:8>(v3904)
  t275 = extract<63:56>(v3930)
  t276 = extract<55:48>(v3930)
  t277 = extract<47:40>(v3930)
  t278 = extract<39:32>(v3930)
  t279 = extract<31:24>(v3930)
  t280 = extract<23:16>(v3930)
  t281 = extract<15:8>(v3930)
  t282 = extract<63:56>(v3943)
  t283 = extract<55:48>(v3943)
  t284 = extract<47:40>(v3943)
  t285 = extract<39:32>(v3943)
  t286 = extract<31:24>(v3943)
  t287 = extract<23:16>(v3943)
  t288 = extract<15:8>(v3943)
  t289 = extract<63:56>(v3969)
  t290 = extract<55:48>(v3969)
  t291 = extract<47:40>(v3969)
  t292 = extract<39:32>(v3969)
  t293 = extract<31:24>(v3969)
  t294 = extract<23:16>(v3969)
  t295 = extract<15:8>(v3969)
  t296 = (extract<31:0>(v4025) & 0x1)
  t297 = extract<63:56>(v4083)
  t298 = extract<55:48>(v4083)
  t299 = extract<47:40>(v4083)
  t300 = extract<39:32>(v4083)
  t301 = extract<31:24>(v4082)
  t302 = extract<23:16>(v4082)
  t303 = extract<15:8>(v4082)
  t304 = extract<63:56>(v4112)
  t305 = extract<55:48>(v4112)
  t306 = extract<47:40>(v4112)
  t307 = extract<39:32>(v4112)
  t308 = extract<31:24>(v4112)
  t309 = extract<23:16>(v4112)
  t310 = extract<15:8>(v4112)
  t311 = extract<63:56>(v4647)
  t312 = extract<55:48>(v4647)
  t313 = extract<47:40>(v4647)
  t314 = extract<39:32>(v4647)
  t315 = extract<31:24>(v4647)
  t316 = extract<23:16>(v4647)
  t317 = extract<15:8>(v4647)
  t318 = extract<63:56>(v4655)
  t319 = extract<55:48>(v4655)
  t320 = extract<47:40>(v4655)
  t321 = extract<39:32>(v4655)
  t322 = extract<31:24>(v4655)
  t323 = extract<23:16>(v4655)
  t324 = extract<15:8>(v4655)
  t325 = extract<63:56>(v4723)
  t326 = extract<55:48>(v4723)
  t327 = extract<47:40>(v4723)
  t328 = extract<39:32>(v4723)
  t329 = extract<31:24>(v4723)
  t330 = extract<23:16>(v4723)
  t331 = extract<15:8>(v4723)
  t332 = extract<63:56>(v4796)
  t333 = extract<55:48>(v4796)
  t334 = extract<47:40>(v4796)
  t335 = extract<39:32>(v4796)
  t336 = extract<31:24>(v4796)
  t337 = extract<23:16>(v4796)
  t338 = extract<15:8>(v4796)
  t339 = extract<63:56>(v4885)
  t340 = extract<55:48>(v4885)
  t341 = extract<47:40>(v4885)
  t342 = extract<39:32>(v4885)
  t343 = extract<31:24>(v4885)
  t344 = extract<23:16>(v4885)
  t345 = extract<15:8>(v4885)
  t346 = extract<63:56>(v4962)
  t347 = extract<55:48>(v4962)
  t348 = extract<47:40>(v4962)
  t349 = extract<39:32>(v4962)
  t350 = extract<31:24>(v4962)
  t351 = extract<23:16>(v4962)
  t352 = extract<15:8>(v4962)
  t353 = extract<31:0>(v5040)
  t354 = extract<63:56>(v5139)
  t355 = extract<55:48>(v5139)
  t356 = extract<47:40>(v5139)
  t357 = extract<39:32>(v5139)
  t358 = extract<31:24>(v5139)
  t359 = extract<23:16>(v5139)
  t360 = extract<15:8>(v5139)
  t361 = extract<63:56>(v5219)
  t362 = extract<55:48>(v5219)
  t363 = extract<47:40>(v5219)
  t364 = extract<39:32>(v5219)
  t365 = extract<31:24>(v5219)
  t366 = extract<23:16>(v5219)
  t367 = extract<15:8>(v5219)
  t368 = extract<63:56>(v5248)
  t369 = extract<55:48>(v5248)
  t370 = extract<47:40>(v5248)
  t371 = extract<39:32>(v5248)
  t372 = extract<31:24>(v5248)
  t373 = extract<23:16>(v5248)
  t374 = extract<15:8>(v5248)
  t375 = extract<63:56>(v5390)
  t376 = extract<55:48>(v5390)
  t377 = extract<47:40>(v5390)
  t378 = extract<39:32>(v5390)
  t379 = extract<31:24>(v5390)
  t380 = extract<23:16>(v5390)
  t381 = extract<15:8>(v5390)
  t382 = extract<63:56>(v5461)
  t383 = extract<55:48>(v5461)
  t384 = extract<47:40>(v5461)
  t385 = extract<39:32>(v5461)
  t386 = extract<31:24>(v5461)
  t387 = extract<23:16>(v5461)
  t388 = extract<15:8>(v5461)
  t389 = extract<63:56>(v5492)
  t390 = extract<55:48>(v5492)
  t391 = extract<47:40>(v5492)
  t392 = extract<39:32>(v5492)
  t393 = extract<31:24>(v5492)
  t394 = extract<23:16>(v5492)
  t395 = extract<15:8>(v5492)
  t396 = extract<63:56>(v5569)
  t397 = extract<55:48>(v5569)
  t398 = extract<47:40>(v5569)
  t399 = extract<39:32>(v5569)
  t400 = extract<31:24>(v5569)
  t401 = extract<23:16>(v5569)
  t402 = extract<15:8>(v5569)
  t403 = extract<63:56>(v5664)
  t404 = extract<55:48>(v5664)
  t405 = extract<47:40>(v5664)
  t406 = extract<39:32>(v5664)
  t407 = extract<31:24>(v5664)
  t408 = extract<23:16>(v5664)
  t409 = extract<15:8>(v5664)
  t410 = extract<63:56>(v5789)
  t411 = extract<55:48>(v5789)
  t412 = extract<47:40>(v5789)
  t413 = extract<39:32>(v5789)
  t414 = extract<31:24>(v5789)
  t415 = extract<23:16>(v5789)
  t416 = extract<15:8>(v5789)
  t417 = extract<63:56>(v5824)
  t418 = extract<55:48>(v5824)
  t419 = extract<47:40>(v5824)
  t420 = extract<39:32>(v5824)
  t421 = extract<31:24>(v5824)
  t422 = extract<23:16>(v5824)
  t423 = extract<15:8>(v5824)
  t424 = extract<63:56>(v5859)
  t425 = extract<55:48>(v5859)
  t426 = extract<47:40>(v5859)
  t427 = extract<39:32>(v5859)
  t428 = extract<31:24>(v5859)
  t429 = extract<23:16>(v5859)
  t430 = extract<15:8>(v5859)
  t431 = extract<63:56>(v5924)
  t432 = extract<55:48>(v5924)
  t433 = extract<47:40>(v5924)
  t434 = extract<39:32>(v5924)
  t435 = extract<31:24>(v5924)
  t436 = extract<23:16>(v5924)
  t437 = extract<15:8>(v5924)
  t438 = extract<63:56>(v6143)
  t439 = extract<55:48>(v6143)
  t440 = extract<47:40>(v6143)
  t441 = extract<39:32>(v6143)
  t442 = extract<31:24>(v6143)
  t443 = extract<23:16>(v6143)
  t444 = extract<15:8>(v6143)
  t445 = extract<63:56>(v6147)
  t446 = extract<55:48>(v6147)
  t447 = extract<47:40>(v6147)
  t448 = extract<39:32>(v6147)
  t449 = extract<31:24>(v6147)
  t450 = extract<23:16>(v6147)
  t451 = extract<15:8>(v6147)
  t452 = extract<63:56>(v6163)
  t453 = extract<55:48>(v6163)
  t454 = extract<47:40>(v6163)
  t455 = extract<39:32>(v6163)
  t456 = extract<31:24>(v6163)
  t457 = extract<23:16>(v6163)
  t458 = extract<15:8>(v6163)
  t459 = extract<63:56>(v6121)
  t460 = extract<55:48>(v6121)
  t461 = extract<47:40>(v6121)
  t462 = extract<39:32>(v6121)
  t463 = extract<31:24>(v6121)
  t464 = extract<23:16>(v6121)
  t465 = extract<15:8>(v6121)
  t466 = extract<63:56>(v6155)
  t467 = extract<55:48>(v6155)
  t468 = extract<47:40>(v6155)
  t469 = extract<39:32>(v6155)
  t470 = extract<31:24>(v6155)
  t471 = extract<23:16>(v6155)
  t472 = extract<15:8>(v6155)
  t473 = extract<7:0>(v6400)
  t474 = (0x2 * extract<7:0>(v6400))
  t475 = (0x3 * extract<7:0>(v6400))
  t476 = (0x4 * extract<7:0>(v6400))
  t477 = (0x5 * extract<7:0>(v6400))
  t478 = (0x6 * extract<7:0>(v6400))
  t479 = (0x7 * extract<7:0>(v6400))
  t480 = (0x8 * extract<7:0>(v6400))
  t481 = (0x9 * extract<7:0>(v6400))
  t482 = (0xa * extract<7:0>(v6400))
  t483 = (0xb * extract<7:0>(v6400))
  t484 = (0xc * extract<7:0>(v6400))
  t485 = (0xd * extract<7:0>(v6400))
  t486 = (0xe * extract<7:0>(v6400))
  t487 = (0xf * extract<7:0>(v6400))
  t488 = (0x10 * extract<7:0>(v6400))
  t489 = (0x11 * extract<7:0>(v6400))
  t490 = (0x12 * extract<7:0>(v6400))
  t491 = (0x13 * extract<7:0>(v6400))
  t492 = (0x14 * extract<7:0>(v6400))
  t493 = (0x15 * extract<7:0>(v6400))
  t494 = (0x16 * extract<7:0>(v6400))
  t495 = (0x17 * extract<7:0>(v6400))
  t496 = (0x18 * extract<7:0>(v6400))
  t497 = (0x19 * extract<7:0>(v6400))
  t498 = (0x1a * extract<7:0>(v6400))
  t499 = (0x1b * extract<7:0>(v6400))
  t500 = (0x1c * extract<7:0>(v6400))
  t501 = (0x1d * extract<7:0>(v6400))
  t502 = (0x1e * extract<7:0>(v6400))
  t503 = (0x1f * extract<7:0>(v6400))
  t504 = (0x20 * extract<7:0>(v6400))
  t505 = (0x21 * extract<7:0>(v6400))
  t506 = (0x22 * extract<7:0>(v6400))
  t507 = (0x23 * extract<7:0>(v6400))
  t508 = (0x24 * extract<7:0>(v6400))
  t509 = (0x25 * extract<7:0>(v6400))
  t510 = (0x26 * extract<7:0>(v6400))
  t511 = (0x27 * extract<7:0>(v6400))
  t512 = (0x28 * extract<7:0>(v6400))
  t513 = (0x29 * extract<7:0>(v6400))
  t514 = (0x2a * extract<7:0>(v6400))
  t515 = (0x2b * extract<7:0>(v6400))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181786f05: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f0dbc5: mov rbp, rsp
    rbp = v2809;

    // 0x180f0dbcf: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180f0dbd7: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180f0dbdf: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v2770;

    // 0x180f0dbfb: mov r11, qword ptr [r12 + 0x198]
    r11 = v2729;

    // 0x180f0dc0d: mov rdx, rcx
    rdx = v2831;

    // 0x180f0dc10: and rdx, rdi
    rdx = t1;

    // 0x180f0dc13: lea rsi, [rcx + 0x2348]
    rsi = t2;

    // 0x180f0dc1a: and rsi, rdi
    rsi = t3;

    // 0x180f0dc1d: shr rcx, 0x23
    rcx = t4;

    // 0x180f0dc24: adc ecx, 0
    rcx = t5;

    // 0x180f0dc27: shl rcx, 0x23
    rcx = t6;

    // 0x180f0dc32: sub rsi, rdx
    rsi = t7;

    // 0x180f0dc35: add rsi, rcx
    rsi = t8;

    // 0x180f0dc75: mov rdx, rax
    rdx = v2981;

    // 0x180f0dc8f: mov r8, r11
    r8 = v2856;

    // 0x180f0dc99: mov rcx, r8
    rcx = v3011;

    // 0x180f0dca0: mov r9, r8
    r9 = v3011;

    // 0x180f0dcc2: mov r14, r9
    r14 = v3068;

    // 0x180f0dccf: mov r8, r11
    r8 = v2856;

    // 0x180f0dcd2: mov r13, r11
    r13 = v2856;

    // 0x180f0dcdc: mov rcx, r8
    rcx = v3087;

    // 0x180f0dce3: mov rax, r8
    rax = v3087;

    // 0x180f0dd01: mov rcx, r11
    rcx = v3132;

    // 0x180f0dd08: mov r8, r11
    r8 = v3132;

    // 0x180f0dd2a: mov r9, r13
    r9 = v3078;

    // 0x180f0dd3b: mov rcx, r9
    rcx = v3205;

    // 0x180f0dd42: mov r11, r9
    r11 = v3205;

    // 0x180f0dd84: mov rdi, r14
    rdi = v3072;

    // 0x180f0ddb1: mov r9, r13
    r9 = v3078;

    // 0x180f0ddbb: mov rcx, r9
    rcx = v3361;

    // 0x180f0ddc2: mov r11, r9
    r11 = v3361;

    // 0x180f0de1e: mov r10, r15
    r10 = v2835;

    // 0x180f0de29: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x180f0de38: mov r9, rdx
    r9 = v3506;

    // 0x180f0de3b: xor r9, rax
    r9 = t9;

    // 0x180f0de3e: imul r9, rax
    r9 = t10;

    // 0x180f0de42: mov rcx, r9
    rcx = v3519;

    // 0x180f0de45: shr rcx, 0x3c
    rcx = t11;

    // 0x180f0de49: mov r8, r9
    r8 = v3519;

    // 0x180f0de4c: shr r8, 0x20
    r8 = t12;

    // 0x180f0de50: shr r8, cl
    r8 = t13;

    // 0x180f0de53: xor r8, r9
    r8 = t14;

    // 0x180f0de56: imul r8, rax
    r8 = t15;

    // 0x180f0de64: mov r11, rdx
    r11 = v3506;

    // 0x180f0de67: xor r11, r9
    r11 = t16;

    // 0x180f0de6a: imul r11, r9
    r11 = t17;

    // 0x180f0de6e: mov rcx, r11
    rcx = v3570;

    // 0x180f0de71: shr rcx, 0x3c
    rcx = t18;

    // 0x180f0de75: mov rax, r11
    rax = v3570;

    // 0x180f0de78: shr rax, 0x20
    rax = t19;

    // 0x180f0de7c: shr rax, cl
    rax = t20;

    // 0x180f0de7f: xor rax, r11
    rax = t21;

    // 0x180f0de82: imul rax, r9
    rax = t22;

    // 0x180f0de86: xor r8, rax
    r8 = t23;

    // 0x180f0de93: mov r11, rdx
    r11 = v3506;

    // 0x180f0de96: xor r11, r9
    r11 = t24;

    // 0x180f0de99: imul r11, r9
    r11 = t25;

    // 0x180f0de9d: mov rcx, r11
    rcx = v3628;

    // 0x180f0dea0: shr rcx, 0x3c
    rcx = t26;

    // 0x180f0dea4: mov r15, r11
    r15 = v3628;

    // 0x180f0dea7: shr r15, 0x20
    r15 = t27;

    // 0x180f0deab: shr r15, cl
    r15 = t28;

    // 0x180f0deb8: xor rcx, r8
    rcx = t29;

    // 0x180f0debb: xor r15, r11
    r15 = t30;

    // 0x180f0debe: imul r15, r9
    r15 = t31;

    // 0x180f0dec2: xor r15, rax
    r15 = t32;

    // 0x180f0decf: xor r8, r15
    r8 = t33;

    // 0x180f0ded2: or r8, rcx
    r8 = t34;

    // 0x180f0dedf: mov r11, rdx
    r11 = v3506;

    // 0x180f0dee9: xor r11, r9
    r11 = t35;

    // 0x180f0deec: imul r11, r9
    r11 = t36;

    // 0x180f0def0: mov rcx, r11
    rcx = v3722;

    // 0x180f0def3: shr rcx, 0x3c
    rcx = t37;

    // 0x180f0def7: mov r15, r11
    r15 = v3722;

    // 0x180f0defa: shr r15, 0x20
    r15 = t38;

    // 0x180f0defe: shr r15, cl
    r15 = t39;

    // 0x180f0df01: xor r15, r11
    r15 = t40;

    // 0x180f0df04: imul r15, r9
    r15 = t41;

    // 0x180f0df08: xor r15, rax
    r15 = t42;

    // 0x180f0df15: xor rcx, r15
    rcx = t43;

    // 0x180f0df2c: sub r9, r14
    r9 = v3798;

    // 0x180f0df2f: imul r9, rdi
    r9 = v3800;

    // 0x180f0df36: or rcx, r8
    rcx = t44;

    // 0x180f0df39: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180f0df41: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180f0df4a: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180f0df56: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180f0df5f: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180f0df6e: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180f0df7d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180f0df98: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180f0dfa4: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180f0dfb3: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x180f0dfc2: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180f0dfce: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v2742;

    // 0x180f0dfda: mov rcx, qword ptr [r12 + 0x1a8]
    rcx = v2755;

    // 0x180f0dffc: sete r11b
    r11 = t45;

    // 0x180f0e00a: mov r8, rdx
    r8 = v3506;

    // 0x180f0e00d: xor r8, rsi
    r8 = t46;

    // 0x180f0e010: imul r8, rsi
    r8 = t47;

    // 0x180f0e014: mov rcx, r8
    rcx = v4038;

    // 0x180f0e017: shr rcx, 0x3c
    rcx = t48;

    // 0x180f0e01b: mov rdx, r8
    rdx = v4038;

    // 0x180f0e01e: shr rdx, 0x20
    rdx = t49;

    // 0x180f0e022: shr rdx, cl
    rdx = t50;

    // 0x180f0e025: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3042;

    // 0x180f0e029: mov rbx, qword ptr [rbp - 8]
    rbx = v3289;

    // 0x180f0e031: and r11d, r13d
    r11 = t51;

    // 0x180f0e038: xor rdx, r8
    rdx = t52;

    // 0x180f0e03b: imul rdx, rsi
    rdx = t53;

    // 0x180f0e03f: xor rdx, rax
    rdx = t54;

    // 0x180f0e049: add r9, r14
    r9 = v3808;

    // 0x180f0e04c: mov rax, rdx
    rax = v4112;

    // 0x180f0e04f: sub rax, r9
    rax = t55;

    // 0x180f0e05c: add r10, rax
    r10 = t56;

    // 0x180f0e05f: imul r10, r11
    r10 = t57;

    // 0x180f0e070: sub r13, r10
    r13 = t58;

    // 0x180f0e08b: mov r8, rax
    r8 = v4182;

    // 0x180f0e08e: xor r8, r11
    r8 = v4186;

    // 0x180f0e095: mov rcx, r8
    rcx = v4197;

    // 0x180f0e09c: mov rsi, r8
    rsi = v4197;

    // 0x180f0e0b0: mov rdx, rax
    rdx = v4182;

    // 0x180f0e0b3: mov r15, rax
    r15 = v4182;

    // 0x180f0e0b6: xor rdx, r14
    rdx = v4226;

    // 0x180f0e0bd: mov rcx, rdx
    rcx = v4239;

    // 0x180f0e0c4: mov rax, rdx
    rax = v4239;

    // 0x180f0e0f6: mov r8, r15
    r8 = v4230;

    // 0x180f0e0f9: mov r14, r15
    r14 = v4230;

    // 0x180f0e0fc: xor r8, rax
    r8 = v4306;

    // 0x180f0e103: mov rcx, r8
    rcx = v4319;

    // 0x180f0e10a: mov r11, r8
    r11 = v4319;

    // 0x180f0e12b: mov r15, qword ptr [rbp - 0x30]
    r15 = v2835;

    // 0x180f0e132: mov r8, qword ptr [rbp - 0x28]
    r8 = v2854;

    // 0x180f0e157: mov r8, r14
    r8 = v4310;

    // 0x180f0e161: xor r8, rdx
    r8 = v4421;

    // 0x180f0e168: mov rcx, r8
    rcx = v4443;

    // 0x180f0e16f: mov r11, r8
    r11 = v4443;

    // 0x180f0e19d: mov r8, rcx
    r8 = v4506;

    // 0x180f0e1aa: mov rdx, r14
    rdx = v4310;

    // 0x180f0e1ad: xor rdx, rax
    rdx = v4515;

    // 0x180f0e1b4: mov rcx, rdx
    rcx = v4526;

    // 0x180f0e1bb: mov rbx, rdx
    rbx = v4526;

    // 0x180f0e1cf: mov rax, rbx
    rax = v4566;

    // 0x180f0e1d5: sub rax, r10
    rax = t59;

    // 0x180f0e1d8: sub rax, r13
    rax = v4583;

    // 0x180f0e1e5: add rcx, rax
    rcx = t60;

    // 0x180f0e1ec: add r9, r10
    r9 = t61;

    // 0x180f0e1ef: add r9, r13
    r9 = v4617;

    // 0x180f0e1fc: add rax, r9
    rax = t62;

    // 0x180f0e203: add rax, rcx
    rax = v4635;

    // 0x180f0e206: mov rdx, rax
    rdx = v4647;

    // 0x180f0e21b: imul rax, qword ptr [rbp - 0x40]
    rax = t63;

    // 0x180f0e220: mov r10, qword ptr [rbp - 0x18]
    r10 = v3839;

    // 0x180f0e224: sub rax, r10
    rax = t64;

    // 0x180f0e227: mov rsi, r8
    rsi = v4513;

    // 0x180f0e231: mov rcx, qword ptr [rbp - 8]
    rcx = v4388;

    // 0x180f0e235: or rsi, rcx
    rsi = v4699;

    // 0x180f0e240: add rax, r10
    rax = v4676;

    // 0x180f0e271: mov rax, rdx
    rax = v4775;

    // 0x180f0e274: xor rax, qword ptr [rbp - 0x48]
    rax = t65;

    // 0x180f0e27c: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3865;

    // 0x180f0e280: sub rax, rdx
    rax = t66;

    // 0x180f0e283: mov r13, qword ptr [rbp - 0x10]
    r13 = v4083;

    // 0x180f0e287: or r13, qword ptr [rbp - 0x70]
    r13 = t67;

    // 0x180f0e28b: imul rax, r13
    rax = t68;

    // 0x180f0e28f: sub rdi, rdx
    rdi = t69;

    // 0x180f0e292: sub rdi, rax
    rdi = t70;

    // 0x180f0e299: add rdi, rax
    rdi = v4833;

    // 0x180f0e29c: add rdx, rdi
    rdx = t71;

    // 0x180f0e29f: neg rdi
    rdi = t72;

    // 0x180f0e2a6: add rdi, rdx
    rdi = v4865;

    // 0x180f0e2ae: mov r11, qword ptr [rbp - 0x68]
    r11 = v3995;

    // 0x180f0e2bd: mov r15, qword ptr [rbp - 0x90]
    r15 = v3878;

    // 0x180f0e2c4: mov r8, r15
    r8 = v4922;

    // 0x180f0e2c7: mov r11, qword ptr [rbp - 0x38]
    r11 = v3982;

    // 0x180f0e2cb: sub r8, r11
    r8 = t73;

    // 0x180f0e2ce: imul r8, r12
    r8 = v4928;

    // 0x180f0e2dc: mov rax, r11
    rax = v4926;

    // 0x180f0e2e3: imul rcx, r8
    rcx = t74;

    // 0x180f0e2e7: add rcx, rax
    rcx = t75;

    // 0x180f0e2f4: imul rsi, qword ptr [rbp - 0x50]
    rsi = t76;

    // 0x180f0e2f9: mov rdi, rsi
    rdi = v4962;

    // 0x180f0e306: and rdi, r10
    rdi = t77;

    // 0x180f0e309: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4010;

    // 0x180f0e310: lea rax, [r9 + rsi]
    rax = v4962;

    // 0x180f0e318: and rax, r10
    rax = t78;

    // 0x180f0e31b: add r15, rcx
    r15 = t79;

    // 0x180f0e323: mov r10, qword ptr [rbp - 0x98]
    r10 = v3506;

    // 0x180f0e32a: add r10, rcx
    r10 = t80;

    // 0x180f0e32d: sub r10, r15
    r10 = v5013;

    // 0x180f0e330: imul r10, r13
    r10 = t81;

    // 0x180f0e338: shr rsi, 0x23
    rsi = t82;

    // 0x180f0e33f: adc esi, r9d
    rsi = t83;

    // 0x180f0e342: add rax, rcx
    rax = t84;

    // 0x180f0e345: shl rsi, 0x23
    rsi = t85;

    // 0x180f0e349: add rax, rsi
    rax = t86;

    // 0x180f0e34c: add r8, r11
    r8 = t87;

    // 0x180f0e359: imul rcx, r8
    rcx = t88;

    // 0x180f0e35d: sub rax, r15
    rax = v5079;

    // 0x180f0e360: add rcx, r15
    rcx = v5097;

    // 0x180f0e363: sub rax, r10
    rax = t89;

    // 0x180f0e366: add rcx, r10
    rcx = t90;

    // 0x180f0e369: mov r11, qword ptr [rbp - 0x80]
    r11 = v4701;

    // 0x180f0e371: add rcx, rax
    rcx = v5125;

    // 0x180f0e374: mov r10, qword ptr [rbp - 0x78]
    r10 = v2673;

    // 0x180f0e389: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3917;

    // 0x180f0e3b2: mov r9, rcx
    r9 = v5187;

    // 0x180f0e3b8: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3891;

    // 0x180f0e3bf: sub rax, rcx
    rax = t91;

    // 0x180f0e3c6: add rax, rcx
    rax = v5205;

    // 0x180f0e3d0: mov rax, qword ptr [rbp - 0x40]
    rax = v3904;

    // 0x180f0e3d4: imul r14, rax
    r14 = t92;

    // 0x180f0e3dc: add r14, rax
    r14 = v5238;

    // 0x180f0e3e6: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3956;

    // 0x180f0e3ed: mov r15, rsi
    r15 = v5267;

    // 0x180f0e3f0: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3078;

    // 0x180f0e3fa: imul r15, r12
    r15 = v5273;

    // 0x180f0e408: mov rax, rdx
    rax = v5271;

    // 0x180f0e416: mov r12, rsi
    r12 = v5267;

    // 0x180f0e419: add r12, rcx
    r12 = v5297;

    // 0x180f0e41c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3422;

    // 0x180f0e424: mov r14, qword ptr [rbp - 0x88]
    r14 = v4775;

    // 0x180f0e42b: add r14, rcx
    r14 = v5321;

    // 0x180f0e42e: sub r14, r12
    r14 = v5323;

    // 0x180f0e431: imul r14, r13
    r14 = t93;

    // 0x180f0e435: or r13, rsi
    r13 = v4826;

    // 0x180f0e438: mov rax, r9
    rax = v5195;

    // 0x180f0e43b: imul rax, r13
    rax = t94;

    // 0x180f0e43f: sub rdi, rax
    rdi = t95;

    // 0x180f0e442: add rax, r8
    rax = t96;

    // 0x180f0e445: mov r8, rax
    r8 = v5364;

    // 0x180f0e452: add rax, r8
    rax = t97;

    // 0x180f0e455: mov r8, r11
    r8 = v5133;

    // 0x180f0e45c: add rax, rdi
    rax = v5376;

    // 0x180f0e466: mov rax, qword ptr [rbp - 0x30]
    rax = v2835;

    // 0x180f0e472: or rax, qword ptr [rbp - 0xf0]
    rax = v3461;

    // 0x180f0e479: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3930;

    // 0x180f0e47d: mov r9, qword ptr [rbp - 0x18]
    r9 = v4796;

    // 0x180f0e481: sub rdi, r9
    rdi = t98;

    // 0x180f0e484: mov r11, qword ptr [rbp - 0x10]
    r11 = v4083;

    // 0x180f0e488: or rax, r11
    rax = v5441;

    // 0x180f0e48b: or rax, r8
    rax = v5443;

    // 0x180f0e48e: imul rax, rdi
    rax = t99;

    // 0x180f0e492: add rax, r9
    rax = t100;

    // 0x180f0e4a6: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3943;

    // 0x180f0e4ad: imul rax, rdi
    rax = t101;

    // 0x180f0e4b5: add rax, rdi
    rax = v5482;

    // 0x180f0e4bf: add rcx, qword ptr [rbp - 0xa8]
    rcx = v4310;

    // 0x180f0e4d7: sub rcx, r12
    rcx = v5511;

    // 0x180f0e4da: add rax, r12
    rax = v5317;

    // 0x180f0e4dd: sub rcx, r14
    rcx = t102;

    // 0x180f0e4e0: add rax, r14
    rax = v5339;

    // 0x180f0e4e7: add rax, rcx
    rax = v5557;

    // 0x180f0e4fb: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3852;

    // 0x180f0e513: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3969;

    // 0x180f0e517: add rdi, rcx
    rdi = t103;

    // 0x180f0e51a: imul rdi, r13
    rdi = t104;

    // 0x180f0e51e: add rcx, qword ptr [rbp - 0x20]
    rcx = t105;

    // 0x180f0e522: sub rcx, rdi
    rcx = t106;

    // 0x180f0e537: add rdi, rax
    rdi = t107;

    // 0x180f0e544: add rax, rdi
    rax = t108;

    // 0x180f0e547: add rax, rcx
    rax = v5656;

    // 0x180f0e551: mov r8, qword ptr [rbp - 0x58]
    r8 = v3826;

    // 0x180f0e56c: sub rbx, rax
    rbx = v5707;

    // 0x180f0e56f: add rax, r8
    rax = v5683;

    // 0x180f0e57f: mov rdi, r11
    rdi = v5441;

    // 0x180f0e582: imul rcx, r11
    rcx = t109;

    // 0x180f0e586: sub rbx, rcx
    rbx = t110;

    // 0x180f0e593: add rdx, rbx
    rdx = t111;

    // 0x180f0e596: add rcx, rax
    rcx = t112;

    // 0x180f0e5a3: add rax, rcx
    rax = t113;

    // 0x180f0e5a6: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4513;

    // 0x180f0e5b1: add rax, rdx
    rax = v5775;

    // 0x180f0e5c5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3982;

    // 0x180f0e5cc: imul rax, rdi
    rax = t114;

    // 0x180f0e5d0: add rax, rcx
    rax = t115;

    // 0x180f0e5e4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3995;

    // 0x180f0e5eb: imul rax, rdi
    rax = t116;

    // 0x180f0e5ef: add rax, rcx
    rax = t117;

    // 0x180f0e5f9: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3306;

    // 0x180f0e600: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4112;

    // 0x180f0e607: sub rdx, rcx
    rdx = t118;

    // 0x180f0e614: add rax, rdx
    rax = t119;

    // 0x180f0e61a: mov rdx, rcx
    rdx = v5900;

    // 0x180f0e62a: imul rax, rdi
    rax = t120;

    // 0x180f0e62e: add rcx, rax
    rcx = t121;

    // 0x180f0e65e: add rcx, rdx
    rcx = v5955;

    // 0x180f0e661: imul rcx, qword ptr [rbp - 0x70]
    rcx = v5957;

    // 0x180f0e676: imul rsi, rdi
    rsi = t122;

    // 0x180f0e67a: sub rdx, rsi
    rdx = t123;

    // 0x180f0e687: add rdi, rdx
    rdi = t124;

    // 0x180f0e68f: sub rdx, rdi
    rdx = v5991;

    // 0x180f0e69c: add r8, rdx
    r8 = t125;

    // 0x180f0e6a3: add rax, r9
    rax = v5590;

    // 0x180f0e6a9: add rax, rsi
    rax = t126;

    // 0x180f0e6ac: add rax, rdi
    rax = v6051;

    // 0x180f0e6af: add rax, r8
    rax = v6059;

    // 0x180f0e6bc: add rcx, rax
    rcx = t127;

    // 0x180f0e6bf: add rcx, qword ptr [rbp - 0x28]
    rcx = t128;

    // 0x180f0e6c3: mov r12, r10
    r12 = v5147;

    // 0x180f0e6cd: pop rbp
    rbp = v2057;

    // 0x1803ddf41: mov rsp, r12
    rsp = v6093;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v4723;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v4885;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5139;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5219;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5248;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v5390;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v5461;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v5492;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v5569;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v5664;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v6135;

    // 0x180198970: mov r8, rcx
    r8 = v6135;

    // 0x180198973: imul r8, rax
    r8 = t129;

    // 0x180198977: mov r14, r8
    r14 = v6273;

    // 0x18019897a: shr r14, 0x20
    r14 = t130;

    // 0x18019897e: mov rcx, r8
    rcx = v6273;

    // 0x180198981: shr rcx, 0x3c
    rcx = t131;

    // 0x180198985: shr r14, cl
    r14 = t132;

    // 0x180198988: mov rsi, rdx
    rsi = v6137;

    // 0x18019898b: xor r14, r8
    r14 = t133;

    // 0x18019898e: imul r14, rax
    r14 = t134;

    // 0x180198992: xor r14, rdi
    r14 = t135;

    // 0x18019899f: imul rax, r14
    rax = t136;

    // 0x1801989aa: neg rax
    rax = t137;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t138;

    // 0x1801989c6: neg rax
    rax = t139;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t140;

    // 0x1801989e2: neg rax
    rax = t141;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t142;

    // 0x180198a01: xor r8, rdi
    r8 = t143;

    // 0x180198a04: xor r8, rax
    r8 = t144;

    // 0x180198a11: imul rax, r14
    rax = t145;

    // 0x180198a1c: sub r9, rax
    r9 = t146;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t147;
    *(uint8_t*)0x7fff001fee4e = t148;
    *(uint8_t*)0x7fff001fee4d = t149;
    *(uint8_t*)0x7fff001fee4c = t150;
    *(uint8_t*)0x7fff001fee4b = t151;
    *(uint8_t*)0x7fff001fee4a = t152;
    *(uint8_t*)0x7fff001fee49 = t153;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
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

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t154;
    *(uint8_t*)0x7fff001fee7e = t155;
    *(uint8_t*)0x7fff001fee7d = t156;
    *(uint8_t*)0x7fff001fee7c = t157;
    *(uint8_t*)0x7fff001fee7b = t158;
    *(uint8_t*)0x7fff001fee7a = t159;
    *(uint8_t*)0x7fff001fee79 = t160;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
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

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t161;
    *(uint8_t*)0x7fff001fee26 = t162;
    *(uint8_t*)0x7fff001fee25 = t163;
    *(uint8_t*)0x7fff001fee24 = t164;
    *(uint8_t*)0x7fff001fee23 = t165;
    *(uint8_t*)0x7fff001fee22 = t166;
    *(uint8_t*)0x7fff001fee21 = t167;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t168;
    *(uint8_t*)0x7fff001feebe = t169;
    *(uint8_t*)0x7fff001feebd = t170;
    *(uint8_t*)0x7fff001feebc = t171;
    *(uint8_t*)0x7fff001feebb = t172;
    *(uint8_t*)0x7fff001feeba = t173;
    *(uint8_t*)0x7fff001feeb9 = t174;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t175;
    *(uint8_t*)0x7fff001feec6 = t176;
    *(uint8_t*)0x7fff001feec5 = t177;
    *(uint8_t*)0x7fff001feec4 = t178;
    *(uint8_t*)0x7fff001feec3 = t179;
    *(uint8_t*)0x7fff001feec2 = t180;
    *(uint8_t*)0x7fff001feec1 = t181;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t182;
    *(uint8_t*)0x7fff001feee6 = t183;
    *(uint8_t*)0x7fff001feee5 = t184;
    *(uint8_t*)0x7fff001feee4 = t185;
    *(uint8_t*)0x7fff001feee3 = t186;
    *(uint8_t*)0x7fff001feee2 = t187;
    *(uint8_t*)0x7fff001feee1 = t188;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t189;
    *(uint8_t*)0x7fff001feefe = t190;
    *(uint8_t*)0x7fff001feefd = t191;
    *(uint8_t*)0x7fff001feefc = t192;
    *(uint8_t*)0x7fff001feefb = t193;
    *(uint8_t*)0x7fff001feefa = t194;
    *(uint8_t*)0x7fff001feef9 = t195;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t196;
    *(uint8_t*)0x7fff001fef0e = t197;
    *(uint8_t*)0x7fff001fef0d = t198;
    *(uint8_t*)0x7fff001fef0c = t199;
    *(uint8_t*)0x7fff001fef0b = t200;
    *(uint8_t*)0x7fff001fef0a = t201;
    *(uint8_t*)0x7fff001fef09 = t202;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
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

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t203;
    *(uint8_t*)0x7fff001fef36 = t204;
    *(uint8_t*)0x7fff001fef35 = t205;
    *(uint8_t*)0x7fff001fef34 = t206;
    *(uint8_t*)0x7fff001fef33 = t207;
    *(uint8_t*)0x7fff001fef32 = t208;
    *(uint8_t*)0x7fff001fef31 = t209;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t210;
    *(uint8_t*)0x7fff001fef66 = t211;
    *(uint8_t*)0x7fff001fef65 = t212;
    *(uint8_t*)0x7fff001fef64 = t213;
    *(uint8_t*)0x7fff001fef63 = t214;
    *(uint8_t*)0x7fff001fef62 = t215;
    *(uint8_t*)0x7fff001fef61 = t216;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t217;
    *(uint8_t*)0x7fff001fef7e = t218;
    *(uint8_t*)0x7fff001fef7d = t219;
    *(uint8_t*)0x7fff001fef7c = t220;
    *(uint8_t*)0x7fff001fef7b = t221;
    *(uint8_t*)0x7fff001fef7a = t222;
    *(uint8_t*)0x7fff001fef79 = t223;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t224;
    *(uint8_t*)0x7fff001fefbe = t225;
    *(uint8_t*)0x7fff001fefbd = t226;
    *(uint8_t*)0x7fff001fefbc = t227;
    *(uint8_t*)0x7fff001fefbb = t228;
    *(uint8_t*)0x7fff001fefba = t229;
    *(uint8_t*)0x7fff001fefb9 = t230;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803edd21: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181786f16: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181786f24: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x181786f36: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x181786f48: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x181786f5d: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x180f0dbc4: push rbp
    *(uint8_t*)0x7fff001fee37 = t224;
    *(uint8_t*)0x7fff001fee36 = t225;
    *(uint8_t*)0x7fff001fee35 = t226;
    *(uint8_t*)0x7fff001fee34 = t227;
    *(uint8_t*)0x7fff001fee33 = t228;
    *(uint8_t*)0x7fff001fee32 = t229;
    *(uint8_t*)0x7fff001fee31 = t230;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f0dbf4: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xdf761aaa9d27110c;

    // 0x180f0dc21: cmp rsi, rdx
    *(bytes<0>*)<sym> = t231;

    // 0x180f0dc24: adc ecx, 0
    *(bytes<0>*)<sym> = t232;

    // 0x180f0dcb7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3042;

    // 0x180f0dd2d: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x1;
    *(uint8_t*)0x7fff001fed4e = 0xa0;
    *(uint8_t*)0x7fff001fed4d = 0x35;
    *(uint8_t*)0x7fff001fed4c = 0x20;
    *(uint8_t*)0x7fff001fed4b = 0x57;
    *(uint8_t*)0x7fff001fed4a = 0xa6;
    *(uint8_t*)0x7fff001fed49 = 0x34;
    *(uint64_t*)0x7fff001fed48 = v3078;

    // 0x180f0dd70: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2854;

    // 0x180f0dd80: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3289;

    // 0x180f0dd8a: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x66;
    *(uint8_t*)0x7fff001fed3e = 0x12;
    *(uint8_t*)0x7fff001fed3d = 0x52;
    *(uint8_t*)0x7fff001fed3c = 0x72;
    *(uint8_t*)0x7fff001fed3b = 0xe4;
    *(uint8_t*)0x7fff001fed3a = 0x85;
    *(uint8_t*)0x7fff001fed39 = 0xfb;
    *(uint64_t*)0x7fff001fed38 = v3306;

    // 0x180f0dde0: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1acee17a0b52dd56;

    // 0x180f0dded: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3422;

    // 0x180f0de01: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1ed2cf4cacebcdd7;

    // 0x180f0de07: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3461;

    // 0x180f0de1b: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1ed2cf4cacebcdd8;

    // 0x180f0de21: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0xb0;
    *(uint8_t*)0x7fff001fee06 = 0x93;
    *(uint8_t*)0x7fff001fee05 = 0xfb;
    *(uint8_t*)0x7fff001fee04 = 0x86;
    *(uint8_t*)0x7fff001fee03 = 0xb2;
    *(uint8_t*)0x7fff001fee02 = 0xc7;
    *(uint8_t*)0x7fff001fee01 = 0xb6;
    *(uint64_t*)0x7fff001fee00 = v2835;

    // 0x180f0dee2: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t233;
    *(uint8_t*)0x7fff001fed9e = t234;
    *(uint8_t*)0x7fff001fed9d = t235;
    *(uint8_t*)0x7fff001fed9c = t236;
    *(uint8_t*)0x7fff001fed9b = t237;
    *(uint8_t*)0x7fff001fed9a = t238;
    *(uint8_t*)0x7fff001fed99 = t239;
    *(uint64_t*)0x7fff001fed98 = v3506;

    // 0x180f0df1e: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3780;

    // 0x180f0df3d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x4;
    *(uint8_t*)0x7fff001fedde = 0x82;
    *(uint8_t*)0x7fff001feddd = 0x1c;
    *(uint8_t*)0x7fff001feddc = 0xbf;
    *(uint8_t*)0x7fff001feddb = 0xf2;
    *(uint8_t*)0x7fff001fedda = 0xa6;
    *(uint8_t*)0x7fff001fedd9 = 0xd5;
    *(uint64_t*)0x7fff001fedd8 = v3826;

    // 0x180f0df46: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t240;
    *(uint8_t*)0x7fff001fee1e = t241;
    *(uint8_t*)0x7fff001fee1d = t242;
    *(uint8_t*)0x7fff001fee1c = t243;
    *(uint8_t*)0x7fff001fee1b = t244;
    *(uint8_t*)0x7fff001fee1a = t245;
    *(uint8_t*)0x7fff001fee19 = t246;
    *(uint64_t*)0x7fff001fee18 = v3839;

    // 0x180f0df4f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v3852;

    // 0x180f0df5b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t247;
    *(uint8_t*)0x7fff001fee16 = t248;
    *(uint8_t*)0x7fff001fee15 = t249;
    *(uint8_t*)0x7fff001fee14 = t250;
    *(uint8_t*)0x7fff001fee13 = t251;
    *(uint8_t*)0x7fff001fee12 = t252;
    *(uint8_t*)0x7fff001fee11 = t253;
    *(uint64_t*)0x7fff001fee10 = v3865;

    // 0x180f0df67: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t254;
    *(uint8_t*)0x7fff001feda6 = t255;
    *(uint8_t*)0x7fff001feda5 = t256;
    *(uint8_t*)0x7fff001feda4 = t257;
    *(uint8_t*)0x7fff001feda3 = t258;
    *(uint8_t*)0x7fff001feda2 = t259;
    *(uint8_t*)0x7fff001feda1 = t260;
    *(uint64_t*)0x7fff001feda0 = v3878;

    // 0x180f0df76: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t261;
    *(uint8_t*)0x7fff001fed6e = t262;
    *(uint8_t*)0x7fff001fed6d = t263;
    *(uint8_t*)0x7fff001fed6c = t264;
    *(uint8_t*)0x7fff001fed6b = t265;
    *(uint8_t*)0x7fff001fed6a = t266;
    *(uint8_t*)0x7fff001fed69 = t267;
    *(uint64_t*)0x7fff001fed68 = v3891;

    // 0x180f0df85: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t268;
    *(uint8_t*)0x7fff001fedf6 = t269;
    *(uint8_t*)0x7fff001fedf5 = t270;
    *(uint8_t*)0x7fff001fedf4 = t271;
    *(uint8_t*)0x7fff001fedf3 = t272;
    *(uint8_t*)0x7fff001fedf2 = t273;
    *(uint8_t*)0x7fff001fedf1 = t274;
    *(uint64_t*)0x7fff001fedf0 = v3904;

    // 0x180f0df91: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v3917;

    // 0x180f0dfa0: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t275;
    *(uint8_t*)0x7fff001fedee = t276;
    *(uint8_t*)0x7fff001feded = t277;
    *(uint8_t*)0x7fff001fedec = t278;
    *(uint8_t*)0x7fff001fedeb = t279;
    *(uint8_t*)0x7fff001fedea = t280;
    *(uint8_t*)0x7fff001fede9 = t281;
    *(uint64_t*)0x7fff001fede8 = v3930;

    // 0x180f0dfac: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t282;
    *(uint8_t*)0x7fff001fed66 = t283;
    *(uint8_t*)0x7fff001fed65 = t284;
    *(uint8_t*)0x7fff001fed64 = t285;
    *(uint8_t*)0x7fff001fed63 = t286;
    *(uint8_t*)0x7fff001fed62 = t287;
    *(uint8_t*)0x7fff001fed61 = t288;
    *(uint64_t*)0x7fff001fed60 = v3943;

    // 0x180f0dfbb: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3956;

    // 0x180f0dfca: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t289;
    *(uint8_t*)0x7fff001fede6 = t290;
    *(uint8_t*)0x7fff001fede5 = t291;
    *(uint8_t*)0x7fff001fede4 = t292;
    *(uint8_t*)0x7fff001fede3 = t293;
    *(uint8_t*)0x7fff001fede2 = t294;
    *(uint8_t*)0x7fff001fede1 = t295;
    *(uint64_t*)0x7fff001fede0 = v3969;

    // 0x180f0dfd6: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xf8;
    *(uint8_t*)0x7fff001fedfe = 0x76;
    *(uint8_t*)0x7fff001fedfd = 0xba;
    *(uint8_t*)0x7fff001fedfc = 0x82;
    *(uint8_t*)0x7fff001fedfb = 0xdf;
    *(uint8_t*)0x7fff001fedfa = 0x7a;
    *(uint8_t*)0x7fff001fedf9 = 0x93;
    *(uint64_t*)0x7fff001fedf8 = v3982;

    // 0x180f0dfe2: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xa3;
    *(uint8_t*)0x7fff001fedce = 0xfa;
    *(uint8_t*)0x7fff001fedcd = 0x30;
    *(uint8_t*)0x7fff001fedcc = 0xec;
    *(uint8_t*)0x7fff001fedcb = 0x64;
    *(uint8_t*)0x7fff001fedca = 0xec;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v3995;

    // 0x180f0dff1: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4010;

    // 0x180f0e02d: mov qword ptr [rbx + r10], rcx
    *(uint8_t*)0x7fff001fed37 = 0xe1;
    *(uint8_t*)0x7fff001fed36 = 0x1c;
    *(uint8_t*)0x7fff001fed35 = 0x4c;
    *(uint8_t*)0x7fff001fed34 = 0x73;
    *(uint8_t*)0x7fff001fed33 = 0xb2;
    *(uint8_t*)0x7fff001fed32 = 0xf8;
    *(uint8_t*)0x7fff001fed31 = 0x61;
    *(uint64_t*)0x7fff001fed30 = v4067;

    // 0x180f0e031: and r11d, r13d
    *(bytes<0>*)<sym> = t296;

    // 0x180f0e034: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t297;
    *(uint8_t*)0x7fff001fee26 = t298;
    *(uint8_t*)0x7fff001fee25 = t299;
    *(uint8_t*)0x7fff001fee24 = t300;
    *(uint8_t*)0x7fff001fee23 = t301;
    *(uint8_t*)0x7fff001fee22 = t302;
    *(uint8_t*)0x7fff001fee21 = t303;
    *(uint64_t*)0x7fff001fee20 = v4083;

    // 0x180f0e042: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t304;
    *(uint8_t*)0x7fff001fed56 = t305;
    *(uint8_t*)0x7fff001fed55 = t306;
    *(uint8_t*)0x7fff001fed54 = t307;
    *(uint8_t*)0x7fff001fed53 = t308;
    *(uint8_t*)0x7fff001fed52 = t309;
    *(uint8_t*)0x7fff001fed51 = t310;
    *(uint64_t*)0x7fff001fed50 = v4112;

    // 0x180f0e13c: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4388;

    // 0x180f0e15a: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4310;

    // 0x180f0e18d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xddb1d16339773333;

    // 0x180f0e209: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t311;
    *(uint8_t*)0x7fff001fee0e = t312;
    *(uint8_t*)0x7fff001fee0d = t313;
    *(uint8_t*)0x7fff001fee0c = t314;
    *(uint8_t*)0x7fff001fee0b = t315;
    *(uint8_t*)0x7fff001fee0a = t316;
    *(uint8_t*)0x7fff001fee09 = t317;
    *(uint64_t*)0x7fff001fee08 = v4647;

    // 0x180f0e22a: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4513;

    // 0x180f0e238: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4701;

    // 0x180f0e243: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t318;
    *(uint8_t*)0x7fff001fee46 = t319;
    *(uint8_t*)0x7fff001fee45 = t320;
    *(uint8_t*)0x7fff001fee44 = t321;
    *(uint8_t*)0x7fff001fee43 = t322;
    *(uint8_t*)0x7fff001fee42 = t323;
    *(uint8_t*)0x7fff001fee41 = t324;
    *(uint64_t*)0x7fff001fee40 = v4655;

    // 0x180f0e247: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t325;
    *(uint8_t*)0x7fff001fee7e = t326;
    *(uint8_t*)0x7fff001fee7d = t327;
    *(uint8_t*)0x7fff001fee7c = t328;
    *(uint8_t*)0x7fff001fee7b = t329;
    *(uint8_t*)0x7fff001fee7a = t330;
    *(uint8_t*)0x7fff001fee79 = t331;
    *(uint64_t*)0x7fff001fee78 = v4723;

    // 0x180f0e24c: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x180f0e26a: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x1a;
    *(uint8_t*)0x7fff001fedae = 0x81;
    *(uint8_t*)0x7fff001fedad = 0x16;
    *(uint8_t*)0x7fff001fedac = 0x46;
    *(uint8_t*)0x7fff001fedab = 0xea;
    *(uint8_t*)0x7fff001fedaa = 0x53;
    *(uint8_t*)0x7fff001feda9 = 0x39;
    *(uint64_t*)0x7fff001feda8 = v4775;

    // 0x180f0e278: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t332;
    *(uint8_t*)0x7fff001fee1e = t333;
    *(uint8_t*)0x7fff001fee1d = t334;
    *(uint8_t*)0x7fff001fee1c = t335;
    *(uint8_t*)0x7fff001fee1b = t336;
    *(uint8_t*)0x7fff001fee1a = t337;
    *(uint8_t*)0x7fff001fee19 = t338;
    *(uint64_t*)0x7fff001fee18 = v4796;

    // 0x180f0e2a9: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t339;
    *(uint8_t*)0x7fff001feebe = t340;
    *(uint8_t*)0x7fff001feebd = t341;
    *(uint8_t*)0x7fff001feebc = t342;
    *(uint8_t*)0x7fff001feebb = t343;
    *(uint8_t*)0x7fff001feeba = t344;
    *(uint8_t*)0x7fff001feeb9 = t345;
    *(uint64_t*)0x7fff001feeb8 = v4885;

    // 0x180f0e314: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t346;
    *(uint8_t*)0x7fff001fee16 = t347;
    *(uint8_t*)0x7fff001fee15 = t348;
    *(uint8_t*)0x7fff001fee14 = t349;
    *(uint8_t*)0x7fff001fee13 = t350;
    *(uint8_t*)0x7fff001fee12 = t351;
    *(uint8_t*)0x7fff001fee11 = t352;
    *(uint64_t*)0x7fff001fee10 = v4962;

    // 0x180f0e33c: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f0e33f: adc esi, r9d
    *(bytes<0>*)<sym> = t353;

    // 0x180f0e378: mov qword ptr [r10 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t354;
    *(uint8_t*)0x7fff001feec6 = t355;
    *(uint8_t*)0x7fff001feec5 = t356;
    *(uint8_t*)0x7fff001feec4 = t357;
    *(uint8_t*)0x7fff001feec3 = t358;
    *(uint8_t*)0x7fff001feec2 = t359;
    *(uint8_t*)0x7fff001feec1 = t360;
    *(uint64_t*)0x7fff001feec0 = v5139;

    // 0x180f0e3c9: mov qword ptr [r10 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t361;
    *(uint8_t*)0x7fff001fef0e = t362;
    *(uint8_t*)0x7fff001fef0d = t363;
    *(uint8_t*)0x7fff001fef0c = t364;
    *(uint8_t*)0x7fff001fef0b = t365;
    *(uint8_t*)0x7fff001fef0a = t366;
    *(uint8_t*)0x7fff001fef09 = t367;
    *(uint64_t*)0x7fff001fef08 = v5219;

    // 0x180f0e3df: mov qword ptr [r10 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t368;
    *(uint8_t*)0x7fff001fef36 = t369;
    *(uint8_t*)0x7fff001fef35 = t370;
    *(uint8_t*)0x7fff001fef34 = t371;
    *(uint8_t*)0x7fff001fef33 = t372;
    *(uint8_t*)0x7fff001fef32 = t373;
    *(uint8_t*)0x7fff001fef31 = t374;
    *(uint64_t*)0x7fff001fef30 = v5248;

    // 0x180f0e45f: mov qword ptr [r10 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t375;
    *(uint8_t*)0x7fff001fef3e = t376;
    *(uint8_t*)0x7fff001fef3d = t377;
    *(uint8_t*)0x7fff001fef3c = t378;
    *(uint8_t*)0x7fff001fef3b = t379;
    *(uint8_t*)0x7fff001fef3a = t380;
    *(uint8_t*)0x7fff001fef39 = t381;
    *(uint64_t*)0x7fff001fef38 = v5390;

    // 0x180f0e495: mov qword ptr [r10 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t382;
    *(uint8_t*)0x7fff001fef66 = t383;
    *(uint8_t*)0x7fff001fef65 = t384;
    *(uint8_t*)0x7fff001fef64 = t385;
    *(uint8_t*)0x7fff001fef63 = t386;
    *(uint8_t*)0x7fff001fef62 = t387;
    *(uint8_t*)0x7fff001fef61 = t388;
    *(uint64_t*)0x7fff001fef60 = v5461;

    // 0x180f0e4b8: mov qword ptr [r10 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t389;
    *(uint8_t*)0x7fff001fef7e = t390;
    *(uint8_t*)0x7fff001fef7d = t391;
    *(uint8_t*)0x7fff001fef7c = t392;
    *(uint8_t*)0x7fff001fef7b = t393;
    *(uint8_t*)0x7fff001fef7a = t394;
    *(uint8_t*)0x7fff001fef79 = t395;
    *(uint64_t*)0x7fff001fef78 = v5492;

    // 0x180f0e4ea: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t396;
    *(uint8_t*)0x7fff001fefb6 = t397;
    *(uint8_t*)0x7fff001fefb5 = t398;
    *(uint8_t*)0x7fff001fefb4 = t399;
    *(uint8_t*)0x7fff001fefb3 = t400;
    *(uint8_t*)0x7fff001fefb2 = t401;
    *(uint8_t*)0x7fff001fefb1 = t402;
    *(uint64_t*)0x7fff001fefb0 = v5569;

    // 0x180f0e54a: mov qword ptr [r10 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t403;
    *(uint8_t*)0x7fff001fefbe = t404;
    *(uint8_t*)0x7fff001fefbd = t405;
    *(uint8_t*)0x7fff001fefbc = t406;
    *(uint8_t*)0x7fff001fefbb = t407;
    *(uint8_t*)0x7fff001fefba = t408;
    *(uint8_t*)0x7fff001fefb9 = t409;
    *(uint64_t*)0x7fff001fefb8 = v5664;

    // 0x180f0e5b4: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t410;
    *(uint8_t*)0x7fff001fefde = t411;
    *(uint8_t*)0x7fff001fefdd = t412;
    *(uint8_t*)0x7fff001fefdc = t413;
    *(uint8_t*)0x7fff001fefdb = t414;
    *(uint8_t*)0x7fff001fefda = t415;
    *(uint8_t*)0x7fff001fefd9 = t416;
    *(uint64_t*)0x7fff001fefd8 = v5789;

    // 0x180f0e5d3: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t417;
    *(uint8_t*)0x7fff001fefe6 = t418;
    *(uint8_t*)0x7fff001fefe5 = t419;
    *(uint8_t*)0x7fff001fefe4 = t420;
    *(uint8_t*)0x7fff001fefe3 = t421;
    *(uint8_t*)0x7fff001fefe2 = t422;
    *(uint8_t*)0x7fff001fefe1 = t423;
    *(uint64_t*)0x7fff001fefe0 = v5824;

    // 0x180f0e5f2: mov qword ptr [r10 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t424;
    *(uint8_t*)0x7fff001fefee = t425;
    *(uint8_t*)0x7fff001fefed = t426;
    *(uint8_t*)0x7fff001fefec = t427;
    *(uint8_t*)0x7fff001fefeb = t428;
    *(uint8_t*)0x7fff001fefea = t429;
    *(uint8_t*)0x7fff001fefe9 = t430;
    *(uint64_t*)0x7fff001fefe8 = v5859;

    // 0x180f0e631: mov qword ptr [r10 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t431;
    *(uint8_t*)0x7fff001feff6 = t432;
    *(uint8_t*)0x7fff001feff5 = t433;
    *(uint8_t*)0x7fff001feff4 = t434;
    *(uint8_t*)0x7fff001feff3 = t435;
    *(uint8_t*)0x7fff001feff2 = t436;
    *(uint8_t*)0x7fff001feff1 = t437;
    *(uint64_t*)0x7fff001feff0 = v5924;

    // 0x1803ddf44: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xdf;
    *(uint64_t*)0x7fff001fee38 = 0x1803ddf49;

    // 0x1803ddf51: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xdf;
    *(uint64_t*)0x7fff001feff8 = 0x1803ddf56;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t438;
    *(uint8_t*)0x7fff001feff6 = t439;
    *(uint8_t*)0x7fff001feff5 = t440;
    *(uint8_t*)0x7fff001feff4 = t441;
    *(uint8_t*)0x7fff001feff3 = t442;
    *(uint8_t*)0x7fff001feff2 = t443;
    *(uint8_t*)0x7fff001feff1 = t444;
    *(uint64_t*)0x7fff001feff0 = v6143;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t445;
    *(uint8_t*)0x7fff001fefee = t446;
    *(uint8_t*)0x7fff001fefed = t447;
    *(uint8_t*)0x7fff001fefec = t448;
    *(uint8_t*)0x7fff001fefeb = t449;
    *(uint8_t*)0x7fff001fefea = t450;
    *(uint8_t*)0x7fff001fefe9 = t451;
    *(uint64_t*)0x7fff001fefe8 = v6147;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t452;
    *(uint8_t*)0x7fff001fefe6 = t453;
    *(uint8_t*)0x7fff001fefe5 = t454;
    *(uint8_t*)0x7fff001fefe4 = t455;
    *(uint8_t*)0x7fff001fefe3 = t456;
    *(uint8_t*)0x7fff001fefe2 = t457;
    *(uint8_t*)0x7fff001fefe1 = t458;
    *(uint64_t*)0x7fff001fefe0 = v6163;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t459;
    *(uint8_t*)0x7fff001fefde = t460;
    *(uint8_t*)0x7fff001fefdd = t461;
    *(uint8_t*)0x7fff001fefdc = t462;
    *(uint8_t*)0x7fff001fefdb = t463;
    *(uint8_t*)0x7fff001fefda = t464;
    *(uint8_t*)0x7fff001fefd9 = t465;
    *(uint64_t*)0x7fff001fefd8 = v6121;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t466;
    *(uint8_t*)0x7fff001fefd6 = t467;
    *(uint8_t*)0x7fff001fefd5 = t468;
    *(uint8_t*)0x7fff001fefd4 = t469;
    *(uint8_t*)0x7fff001fefd3 = t470;
    *(uint8_t*)0x7fff001fefd2 = t471;
    *(uint8_t*)0x7fff001fefd1 = t472;
    *(uint64_t*)0x7fff001fefd0 = v6155;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x35a130e637461096: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t473;
    *(uint8_t*)0x1e03bf0c9614fd90 = t473;

    // 0x35a130e637461098: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t474;
    *(uint8_t*)0x1e03bf0c9614fd90 = t474;

    // 0x35a130e63746109a: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t475;
    *(uint8_t*)0x1e03bf0c9614fd90 = t475;

    // 0x35a130e63746109c: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t476;
    *(uint8_t*)0x1e03bf0c9614fd90 = t476;

    // 0x35a130e63746109e: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t477;
    *(uint8_t*)0x1e03bf0c9614fd90 = t477;

    // 0x35a130e6374610a0: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t478;
    *(uint8_t*)0x1e03bf0c9614fd90 = t478;

    // 0x35a130e6374610a2: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t479;
    *(uint8_t*)0x1e03bf0c9614fd90 = t479;

    // 0x35a130e6374610a4: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t480;
    *(uint8_t*)0x1e03bf0c9614fd90 = t480;

    // 0x35a130e6374610a6: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t481;
    *(uint8_t*)0x1e03bf0c9614fd90 = t481;

    // 0x35a130e6374610a8: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t482;
    *(uint8_t*)0x1e03bf0c9614fd90 = t482;

    // 0x35a130e6374610aa: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t483;
    *(uint8_t*)0x1e03bf0c9614fd90 = t483;

    // 0x35a130e6374610ac: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t484;
    *(uint8_t*)0x1e03bf0c9614fd90 = t484;

    // 0x35a130e6374610ae: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t485;
    *(uint8_t*)0x1e03bf0c9614fd90 = t485;

    // 0x35a130e6374610b0: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t486;
    *(uint8_t*)0x1e03bf0c9614fd90 = t486;

    // 0x35a130e6374610b2: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t487;
    *(uint8_t*)0x1e03bf0c9614fd90 = t487;

    // 0x35a130e6374610b4: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t488;
    *(uint8_t*)0x1e03bf0c9614fd90 = t488;

    // 0x35a130e6374610b6: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t489;
    *(uint8_t*)0x1e03bf0c9614fd90 = t489;

    // 0x35a130e6374610b8: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t490;
    *(uint8_t*)0x1e03bf0c9614fd90 = t490;

    // 0x35a130e6374610ba: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t491;
    *(uint8_t*)0x1e03bf0c9614fd90 = t491;

    // 0x35a130e6374610bc: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t492;
    *(uint8_t*)0x1e03bf0c9614fd90 = t492;

    // 0x35a130e6374610be: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t493;
    *(uint8_t*)0x1e03bf0c9614fd90 = t493;

    // 0x35a130e6374610c0: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t494;
    *(uint8_t*)0x1e03bf0c9614fd90 = t494;

    // 0x35a130e6374610c2: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t495;
    *(uint8_t*)0x1e03bf0c9614fd90 = t495;

    // 0x35a130e6374610c4: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t496;
    *(uint8_t*)0x1e03bf0c9614fd90 = t496;

    // 0x35a130e6374610c6: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t497;
    *(uint8_t*)0x1e03bf0c9614fd90 = t497;

    // 0x35a130e6374610c8: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t498;
    *(uint8_t*)0x1e03bf0c9614fd90 = t498;

    // 0x35a130e6374610ca: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t499;
    *(uint8_t*)0x1e03bf0c9614fd90 = t499;

    // 0x35a130e6374610cc: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t500;
    *(uint8_t*)0x1e03bf0c9614fd90 = t500;

    // 0x35a130e6374610ce: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t501;
    *(uint8_t*)0x1e03bf0c9614fd90 = t501;

    // 0x35a130e6374610d0: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t502;
    *(uint8_t*)0x1e03bf0c9614fd90 = t502;

    // 0x35a130e6374610d2: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t503;
    *(uint8_t*)0x1e03bf0c9614fd90 = t503;

    // 0x35a130e6374610d4: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t504;
    *(uint8_t*)0x1e03bf0c9614fd90 = t504;

    // 0x35a130e6374610d6: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t505;
    *(uint8_t*)0x1e03bf0c9614fd90 = t505;

    // 0x35a130e6374610d8: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t506;
    *(uint8_t*)0x1e03bf0c9614fd90 = t506;

    // 0x35a130e6374610da: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t507;
    *(uint8_t*)0x1e03bf0c9614fd90 = t507;

    // 0x35a130e6374610dc: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t508;
    *(uint8_t*)0x1e03bf0c9614fd90 = t508;

    // 0x35a130e6374610de: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t509;
    *(uint8_t*)0x1e03bf0c9614fd90 = t509;

    // 0x35a130e6374610e0: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t510;
    *(uint8_t*)0x1e03bf0c9614fd90 = t510;

    // 0x35a130e6374610e2: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t511;
    *(uint8_t*)0x1e03bf0c9614fd90 = t511;

    // 0x35a130e6374610e4: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t512;
    *(uint8_t*)0x1e03bf0c9614fd90 = t512;

    // 0x35a130e6374610e6: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t513;
    *(uint8_t*)0x1e03bf0c9614fd90 = t513;

    // 0x35a130e6374610e8: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t514;
    *(uint8_t*)0x1e03bf0c9614fd90 = t514;

    // 0x35a130e6374610ea: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t515;
    *(uint8_t*)0x1e03bf0c9614fd90 = t515;
```
