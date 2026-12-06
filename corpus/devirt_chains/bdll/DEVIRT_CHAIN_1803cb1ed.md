# Devirtualized pseudocode — chain bdll_1803cb1ed

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cb1ed` |
| seed | `0x8a71d4b778c6696d` |
| insns_emulated | `3550` |
| expected_insns | `832` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x824bc9984b3e4199` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 859 |
| raw mem_writes | 6265 |
| stmts after lifting | 2026 |
| constant-only writes before fold | 985 |
| constant-only writes after fold  | 985 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 514 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0x824bc9984b3e2d5b
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0xefb047a74b25f59
   rsp = 0x7fff001fef68
   rip = 0x824bc9984b3e419b
```

## CSE common sub-expressions

```
    t1 = (v3436 ^ v3434)
    t2 = (v3440 * v3434)
    t3 = (v3451 >> 0x3c)
    t4 = (v3460 >> 0x20)
    t5 = (v3462 >> (zext<64>(extract<7:0>(v3453)) & 0x3f))
    t6 = (v3478 ^ v3476)
    t7 = (v3480 * v3476)
    t8 = (v3491 >> 0x3c)
    t9 = (v3502 >> 0x20)
   t10 = (v3504 >> (zext<64>(extract<7:0>(v3493)) & 0x3f))
   t11 = (v3469 ^ v3447)
   t12 = (v3518 * v3434)
   t13 = (v3511 ^ v3487)
   t14 = (v3529 * v3476)
   t15 = (v3536 ^ v3525)
   t16 = (v3547 ^ v3540)
   t17 = (v3558 ^ v3556)
   t18 = (v3560 * v3556)
   t19 = (v3571 >> 0x3c)
   t20 = (v3580 >> 0x20)
   t21 = (v3582 >> (zext<64>(extract<7:0>(v3573)) & 0x3f))
   t22 = (v3589 ^ v3567)
   t23 = (v3596 * v3556)
   t24 = (v3603 ^ v3525)
   t25 = (v3614 ^ v3607)
   t26 = (v3616 | v3549)
   t27 = concat(0x0, ((v3635 == 1) ? 0x1 : 0x0))
   t28 = (v3641 ^ v3639)
   t29 = (v3645 * v3639)
   t30 = (v3656 >> 0x3c)
   t31 = (v3665 >> 0x20)
   t32 = (v3667 >> (zext<64>(extract<7:0>(v3658)) & 0x3f))
   t33 = (v3674 ^ v3652)
   t34 = (v3681 * v3639)
   t35 = (v3688 ^ v3525)
   t36 = concat(0x0, ((v3707 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3713)
   t38 = (v3721 * v3714)
   t39 = (v3723 + v2234)
   t40 = (v3938 ^ v3936)
   t41 = (v3942 * v3936)
   t42 = (v3953 >> 0x3c)
   t43 = (v3962 >> 0x20)
   t44 = (v3964 >> (zext<64>(extract<7:0>(v3955)) & 0x3f))
   t45 = (v3971 ^ v3949)
   t46 = (v3978 * v3936)
   t47 = (v3985 ^ v3525)
   t48 = (v3996 + v3989)
   t49 = (v3998 * v3727)
   t50 = (v4325 - v4297)
   t51 = (v4335 + v4297)
   t52 = (v4466 - v4458)
   t53 = (v4476 + v4468)
   t54 = (v4486 + v4458)
   t55 = (v4500 ^ v4498)
   t56 = (v4502 * v4498)
   t57 = (v4513 >> 0x3c)
   t58 = (v4522 >> 0x20)
   t59 = (v4524 >> (zext<64>(extract<7:0>(v4515)) & 0x3f))
   t60 = (v4540 ^ v4538)
   t61 = (v4542 * v4538)
   t62 = (v4553 >> 0x3c)
   t63 = (v4562 >> 0x20)
   t64 = (v4564 >> (zext<64>(extract<7:0>(v4555)) & 0x3f))
   t65 = (v4531 ^ v4509)
   t66 = (v4578 * v4498)
   t67 = (v4571 ^ v4549)
   t68 = (v4589 * v4538)
   t69 = (v4596 ^ v4585)
   t70 = (v4607 ^ v4600)
   t71 = (v4618 ^ v4616)
   t72 = (v4620 * v4616)
   t73 = (v4631 >> 0x3c)
   t74 = (v4640 >> 0x20)
   t75 = (v4642 >> (zext<64>(extract<7:0>(v4633)) & 0x3f))
   t76 = (v4649 ^ v4627)
   t77 = (v4656 * v4616)
   t78 = (v4663 ^ v4585)
   t79 = (v4674 ^ v4667)
   t80 = (v4685 ^ v4683)
   t81 = (v4687 * v4683)
   t82 = (v4698 >> 0x3c)
   t83 = (v4707 >> 0x20)
   t84 = (v4709 >> (zext<64>(extract<7:0>(v4700)) & 0x3f))
   t85 = (v4676 | v4609)
   t86 = (v4716 ^ v4694)
   t87 = (v4730 * v4683)
   t88 = (v4737 ^ v4585)
   t89 = (v4748 ^ v4741)
   t90 = (v4768 - v4490)
   t91 = (v4750 | v4723)
   t92 = concat(0x0, ((v4807 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v4811)
   t94 = (v4834 ^ v4832)
   t95 = (v4836 * v4832)
   t96 = (v4847 >> 0x3c)
   t97 = (v4856 >> 0x20)
   t98 = (v4858 >> (zext<64>(extract<7:0>(v4849)) & 0x3f))
   t99 = (v4865 ^ v4843)
  t100 = (v4872 * v4832)
  t101 = (v4879 ^ v4585)
  t102 = (v4883 - v4490)
  t103 = (v4890 - v4791)
  t104 = (v4906 + v4898)
  t105 = (v4918 ^ v4916)
  t106 = (v4920 * v4916)
  t107 = (v4931 >> 0x3c)
  t108 = (v4940 >> 0x20)
  t109 = (v4942 >> (zext<64>(extract<7:0>(v4933)) & 0x3f))
  t110 = (v4949 ^ v4927)
  t111 = (v4965 ^ v4963)
  t112 = (v4967 * v4963)
  t113 = (v4978 >> 0x3c)
  t114 = (v4987 >> 0x20)
  t115 = (v4989 >> (zext<64>(extract<7:0>(v4980)) & 0x3f))
  t116 = (v4956 * v4916)
  t117 = (v4996 ^ v4974)
  t118 = (v5007 * v4963)
  t119 = (v5003 ^ v5014)
  t120 = (v5027 ^ v5025)
  t121 = (v5029 * v5025)
  t122 = (v5040 >> 0x3c)
  t123 = (v5049 >> 0x20)
  t124 = (v5051 >> (zext<64>(extract<7:0>(v5042)) & 0x3f))
  t125 = (v5065 ^ v5018)
  t126 = (v5058 ^ v5036)
  t127 = (v5074 * v5025)
  t128 = (v5081 ^ v5014)
  t129 = (v5092 ^ v5085)
  t130 = (v5094 | v5067)
  t131 = (v5110 ^ v5108)
  t132 = (v5112 * v5108)
  t133 = (v5123 >> 0x3c)
  t134 = (v5132 >> 0x20)
  t135 = (v5134 >> (zext<64>(extract<7:0>(v5125)) & 0x3f))
  t136 = (v5141 ^ v5119)
  t137 = (v5148 * v5108)
  t138 = (v5155 ^ v5014)
  t139 = (v5166 ^ v5159)
  t140 = (v4908 * v4819)
  t141 = (v4791 + v5175)
  t142 = (v5190 + v4490)
  t143 = (v5200 - v5192)
  t144 = (v5168 | v5101)
  t145 = concat(0x0, ((v5239 == 1) ? 0x1 : 0x0))
  t146 = (v3940 ^ v5243)
  t147 = (v5245 * v5243)
  t148 = (v5256 >> 0x3c)
  t149 = (v5265 >> 0x20)
  t150 = (v5269 >> (zext<64>(extract<7:0>(v5258)) & 0x3f))
  t151 = (v5276 ^ v5267)
  t152 = (v5296 * v5243)
  t153 = (v5303 ^ v5014)
  t154 = (v5325 - v4490)
  t155 = (v5327 - v4791)
  t156 = (v5335 - v5175)
  t157 = (v5359 + v5351)
  t158 = (v5192 + v3770)
  t159 = (v5385 + v5377)
  t160 = (v5496 - v5483)
  t161 = (v5566 | v5573)
  t162 = (v5582 | v5589)
  t163 = (v5609 * v5591)
  t164 = (v5611 + v5483)
  t165 = (v5649 - v5647)
  t166 = (v5661 * v5651)
  t167 = (v5647 + v5663)
  t168 = (v5748 - v5667)
  t169 = (v5663 + v5765)
  t170 = (v5651 - v5769)
  t171 = (v5787 - v5667)
  t172 = (v5667 + v5765)
  t173 = (v5789 - v5765)
  t174 = (v5797 + v5809)
  t175 = (v5799 - v5809)
  t176 = (v5777 - v5809)
  t177 = (v5813 + v5839)
  t178 = (v5829 - v5839)
  t179 = (v5821 - v5839)
  t180 = (v5853 * v5573)
  t181 = (v5845 + v5869)
  t182 = (v5861 - v5869)
  t183 = (v5935 ^ v5937)
  t184 = (v5946 - v5939)
  t185 = (v5956 * v5659)
  t186 = (v5939 + v5958)
  t187 = (v5972 - v5962)
  t188 = (v5927 + v5974)
  t189 = (v5958 + v5990)
  t190 = (v5948 - v5994)
  t191 = (v6035 ^ v5937)
  t192 = (v6037 - v5962)
  t193 = (v6044 - v5990)
  t194 = (v6052 - v6021)
  t195 = (v5962 + v5990)
  t196 = (v6021 + v6068)
  t197 = (v6072 + v6074)
  t198 = (v6002 - v6074)
  t199 = (v6092 ^ v5937)
  t200 = (v6094 - v5962)
  t201 = (v6101 - v5990)
  t202 = (v6109 - v6021)
  t203 = (v6117 - v6068)
  t204 = (v6133 * v6135)
  t205 = (v6076 + v6137)
  t206 = (v6125 - v6137)
  t207 = (v6084 - v6137)
  t208 = (v6208 & v5937)
  t209 = (v6210 + v6210)
  t210 = (v6225 + v5937)
  t211 = (v6227 - v6217)
  t212 = (v6245 & v6247)
  t213 = (v6235 & v6247)
  t214 = (v6263 >> 0x23)
  t215 = (v5937 >> 0x22)
  t216 = zext<?>(v6279)
  t217 = zext<?>(v6295)
  t218 = (v6237 & v6247)
  t219 = zext<?>(v6319)
  t220 = zext<?>(v6328)
  t221 = (v6329 << 0x23)
  t222 = (v6337 | v6304)
  t223 = (v6351 - v6344)
  t224 = (v6353 * v5591)
  t225 = (v6361 + v6344)
  t226 = (v6384 - v6386)
  t227 = (v5575 | v6396)
  t228 = (v6398 * v6388)
  t229 = -(v6386)
  t230 = (v6413 - v6405)
  t231 = (v6405 + v6386)
  t232 = (v6498 * v6474)
  t233 = (v6505 + v6027)
  t234 = (v6549 - v6545)
  t235 = (v6545 + v6569)
  t236 = (v6528 - v6573)
  t237 = (v5970 - v6557)
  t238 = (v6557 + v6569)
  t239 = (v6589 - v6569)
  t240 = (v6581 * v6135)
  t241 = (v6597 + v6613)
  t242 = (v6605 - v6613)
  t243 = (v6671 - v6669)
  t244 = (v6681 + v6673)
  t245 = (v6736 * v3714)
  t246 = (v6742 + v6738)
  t247 = (v6738 - v6752)
  t248 = (v6756 + v6764)
  t249 = (v6756 - v6768)
  t250 = (v6780 + v6772)
  t251 = (v6772 - v6790)
  t252 = (v6802 + v6794)
  t253 = (v6804 * v6135)
  t254 = (v6794 - v6812)
  t255 = (v6824 + v6816)
  t256 = (v6838 + v6764)
  t257 = (v6752 + v3751)
  t258 = (v6858 + v6768)
  t259 = (v6866 + v6790)
  t260 = (v6874 + v6812)
  t261 = (v6906 + v6898)
  t262 = (v6908 + v5410)
  t263 = (v7152 * v7150)
  t264 = (v7158 >> 0x20)
  t265 = (v7167 >> 0x3c)
  t266 = (v7160 >> (zext<64>(extract<7:0>(v7169)) & 0x3f))
  t267 = (v7176 ^ v7154)
  t268 = (v7187 * v7150)
  t269 = (v7196 ^ v7134)
  t270 = (v7194 * v7200)
  t271 = (v7185 ^ v7134)
  t272 = (v7230 ^ v7226)
  t273 = (v7183 * v7200)
  t274 = (v7142 ^ v7134)
  t275 = (v7248 ^ v7244)
  t276 = (v7140 * v7200)
  t277 = (v7262 ^ v7138)
  t278 = (v7148 * v7200)
  t279 = -(v7273)
  t280 = (v7289 * v7200)
  t281 = -(v7291)
  t282 = (v7307 * v7200)
  t283 = -(v7309)
  t284 = (v7146 * v7200)
  t285 = -(v7325)
  t286 = (v7144 * v7200)
  t287 = (v7345 - v7341)
  t288 = extract<63:56>(v2059)
  t289 = extract<55:48>(v2059)
  t290 = extract<47:40>(v2059)
  t291 = extract<39:32>(v2059)
  t292 = extract<31:24>(v2059)
  t293 = extract<23:16>(v2059)
  t294 = extract<15:8>(v2059)
  t295 = extract<63:56>(v2050)
  t296 = extract<55:48>(v2050)
  t297 = extract<47:40>(v2050)
  t298 = extract<39:32>(v2050)
  t299 = extract<31:24>(v2050)
  t300 = extract<23:16>(v2050)
  t301 = extract<15:8>(v2050)
  t302 = extract<63:56>(v2056)
  t303 = extract<55:48>(v2056)
  t304 = extract<47:40>(v2056)
  t305 = extract<39:32>(v2056)
  t306 = extract<31:24>(v2056)
  t307 = extract<23:16>(v2056)
  t308 = extract<15:8>(v2056)
  t309 = extract<63:56>(v2048)
  t310 = extract<55:48>(v2048)
  t311 = extract<47:40>(v2048)
  t312 = extract<39:32>(v2048)
  t313 = extract<31:24>(v2048)
  t314 = extract<23:16>(v2048)
  t315 = extract<15:8>(v2048)
  t316 = extract<63:56>(v2049)
  t317 = extract<55:48>(v2049)
  t318 = extract<47:40>(v2049)
  t319 = extract<39:32>(v2049)
  t320 = extract<31:24>(v2049)
  t321 = extract<23:16>(v2049)
  t322 = extract<15:8>(v2049)
  t323 = extract<63:56>(v2055)
  t324 = extract<55:48>(v2055)
  t325 = extract<47:40>(v2055)
  t326 = extract<39:32>(v2055)
  t327 = extract<31:24>(v2055)
  t328 = extract<23:16>(v2055)
  t329 = extract<15:8>(v2055)
  t330 = extract<63:56>(v2054)
  t331 = extract<55:48>(v2054)
  t332 = extract<47:40>(v2054)
  t333 = extract<39:32>(v2054)
  t334 = extract<31:24>(v2054)
  t335 = extract<23:16>(v2054)
  t336 = extract<15:8>(v2054)
  t337 = extract<63:56>(v2051)
  t338 = extract<55:48>(v2051)
  t339 = extract<47:40>(v2051)
  t340 = extract<39:32>(v2051)
  t341 = extract<31:24>(v2051)
  t342 = extract<23:16>(v2051)
  t343 = extract<15:8>(v2051)
  t344 = extract<63:56>(v2247)
  t345 = extract<55:48>(v2247)
  t346 = extract<47:40>(v2247)
  t347 = extract<39:32>(v2247)
  t348 = extract<31:24>(v2247)
  t349 = extract<23:16>(v2247)
  t350 = extract<15:8>(v2247)
  t351 = extract<63:56>(v2058)
  t352 = extract<55:48>(v2058)
  t353 = extract<47:40>(v2058)
  t354 = extract<39:32>(v2058)
  t355 = extract<31:24>(v2058)
  t356 = extract<23:16>(v2058)
  t357 = extract<15:8>(v2058)
  t358 = extract<63:56>(v2053)
  t359 = extract<55:48>(v2053)
  t360 = extract<47:40>(v2053)
  t361 = extract<39:32>(v2053)
  t362 = extract<31:24>(v2053)
  t363 = extract<23:16>(v2053)
  t364 = extract<15:8>(v2053)
  t365 = extract<63:56>(v2057)
  t366 = extract<55:48>(v2057)
  t367 = extract<47:40>(v2057)
  t368 = extract<39:32>(v2057)
  t369 = extract<31:24>(v2057)
  t370 = extract<23:16>(v2057)
  t371 = extract<15:8>(v2057)
  t372 = (v3692 - v3699)
  t373 = (extract<31:0>(v3711) & extract<31:0>(v3637))
  t374 = extract<63:56>(v3714)
  t375 = extract<55:48>(v3714)
  t376 = extract<47:40>(v3714)
  t377 = extract<39:32>(v3714)
  t378 = extract<31:24>(v3713)
  t379 = extract<23:16>(v3713)
  t380 = extract<15:8>(v3713)
  t381 = extract<63:56>(v3751)
  t382 = extract<55:48>(v3751)
  t383 = extract<47:40>(v3751)
  t384 = extract<39:32>(v3751)
  t385 = extract<31:24>(v3751)
  t386 = extract<23:16>(v3751)
  t387 = extract<15:8>(v3751)
  t388 = extract<63:56>(v3783)
  t389 = extract<55:48>(v3783)
  t390 = extract<47:40>(v3783)
  t391 = extract<39:32>(v3783)
  t392 = extract<31:24>(v3783)
  t393 = extract<23:16>(v3783)
  t394 = extract<15:8>(v3783)
  t395 = extract<63:56>(v3796)
  t396 = extract<55:48>(v3796)
  t397 = extract<47:40>(v3796)
  t398 = extract<39:32>(v3796)
  t399 = extract<31:24>(v3796)
  t400 = extract<23:16>(v3796)
  t401 = extract<15:8>(v3796)
  t402 = extract<63:56>(v3809)
  t403 = extract<55:48>(v3809)
  t404 = extract<47:40>(v3809)
  t405 = extract<39:32>(v3809)
  t406 = extract<31:24>(v3809)
  t407 = extract<23:16>(v3809)
  t408 = extract<15:8>(v3809)
  t409 = extract<63:56>(v3822)
  t410 = extract<55:48>(v3822)
  t411 = extract<47:40>(v3822)
  t412 = extract<39:32>(v3822)
  t413 = extract<31:24>(v3822)
  t414 = extract<23:16>(v3822)
  t415 = extract<15:8>(v3822)
  t416 = extract<63:56>(v3835)
  t417 = extract<55:48>(v3835)
  t418 = extract<47:40>(v3835)
  t419 = extract<39:32>(v3835)
  t420 = extract<31:24>(v3835)
  t421 = extract<23:16>(v3835)
  t422 = extract<15:8>(v3835)
  t423 = extract<63:56>(v3848)
  t424 = extract<55:48>(v3848)
  t425 = extract<47:40>(v3848)
  t426 = extract<39:32>(v3848)
  t427 = extract<31:24>(v3848)
  t428 = extract<23:16>(v3848)
  t429 = extract<15:8>(v3848)
  t430 = extract<63:56>(v3861)
  t431 = extract<55:48>(v3861)
  t432 = extract<47:40>(v3861)
  t433 = extract<39:32>(v3861)
  t434 = extract<31:24>(v3861)
  t435 = extract<23:16>(v3861)
  t436 = extract<15:8>(v3861)
  t437 = extract<63:56>(v3874)
  t438 = extract<55:48>(v3874)
  t439 = extract<47:40>(v3874)
  t440 = extract<39:32>(v3874)
  t441 = extract<31:24>(v3874)
  t442 = extract<23:16>(v3874)
  t443 = extract<15:8>(v3874)
  t444 = (0x1 & extract<31:0>(v4809))
  t445 = extract<63:56>(v4812)
  t446 = extract<55:48>(v4812)
  t447 = extract<47:40>(v4812)
  t448 = extract<39:32>(v4812)
  t449 = extract<31:24>(v4811)
  t450 = extract<23:16>(v4811)
  t451 = extract<15:8>(v4811)
  t452 = extract<63:56>(v5307)
  t453 = extract<55:48>(v5307)
  t454 = extract<47:40>(v5307)
  t455 = extract<39:32>(v5307)
  t456 = extract<31:24>(v5307)
  t457 = extract<23:16>(v5307)
  t458 = extract<15:8>(v5307)
  t459 = extract<63:56>(v5410)
  t460 = extract<55:48>(v5410)
  t461 = extract<47:40>(v5410)
  t462 = extract<39:32>(v5410)
  t463 = extract<31:24>(v5410)
  t464 = extract<23:16>(v5410)
  t465 = extract<15:8>(v5410)
  t466 = extract<63:56>(v5591)
  t467 = extract<55:48>(v5591)
  t468 = extract<47:40>(v5591)
  t469 = extract<39:32>(v5591)
  t470 = extract<31:24>(v5591)
  t471 = extract<23:16>(v5591)
  t472 = extract<15:8>(v5591)
  t473 = extract<63:56>(v5418)
  t474 = extract<55:48>(v5418)
  t475 = extract<47:40>(v5418)
  t476 = extract<39:32>(v5418)
  t477 = extract<31:24>(v5418)
  t478 = extract<23:16>(v5418)
  t479 = extract<15:8>(v5418)
  t480 = extract<63:56>(v5615)
  t481 = extract<55:48>(v5615)
  t482 = extract<47:40>(v5615)
  t483 = extract<39:32>(v5615)
  t484 = extract<31:24>(v5615)
  t485 = extract<23:16>(v5615)
  t486 = extract<15:8>(v5615)
  t487 = extract<63:56>(v5893)
  t488 = extract<55:48>(v5893)
  t489 = extract<47:40>(v5893)
  t490 = extract<39:32>(v5893)
  t491 = extract<31:24>(v5893)
  t492 = extract<23:16>(v5893)
  t493 = extract<15:8>(v5893)
  t494 = extract<63:56>(v6189)
  t495 = extract<55:48>(v6189)
  t496 = extract<47:40>(v6189)
  t497 = extract<39:32>(v6189)
  t498 = extract<31:24>(v6189)
  t499 = extract<23:16>(v6189)
  t500 = extract<15:8>(v6189)
  t501 = (extract<31:0>(v6272) & 0x1e9be74f)
  t502 = (v6256 - v6249)
  t503 = (extract<31:0>(v6265) + zext<?>(v6289))
  t504 = (v6256 - v6304)
  t505 = (v6295 - (v6279 + zext<?>(v6313)))
  t506 = (v6319 + 0x1f4df3a7)
  t507 = extract<63:56>(v6365)
  t508 = extract<55:48>(v6365)
  t509 = extract<47:40>(v6365)
  t510 = extract<39:32>(v6365)
  t511 = extract<31:24>(v6365)
  t512 = extract<23:16>(v6365)
  t513 = extract<15:8>(v6365)
  t514 = extract<63:56>(v6443)
  t515 = extract<55:48>(v6443)
  t516 = extract<47:40>(v6443)
  t517 = extract<39:32>(v6443)
  t518 = extract<31:24>(v6443)
  t519 = extract<23:16>(v6443)
  t520 = extract<15:8>(v6443)
  t521 = extract<63:56>(v6509)
  t522 = extract<55:48>(v6509)
  t523 = extract<47:40>(v6509)
  t524 = extract<39:32>(v6509)
  t525 = extract<31:24>(v6509)
  t526 = extract<23:16>(v6509)
  t527 = extract<15:8>(v6509)
  t528 = extract<63:56>(v6637)
  t529 = extract<55:48>(v6637)
  t530 = extract<47:40>(v6637)
  t531 = extract<39:32>(v6637)
  t532 = extract<31:24>(v6637)
  t533 = extract<23:16>(v6637)
  t534 = extract<15:8>(v6637)
  t535 = extract<63:56>(v6974)
  t536 = extract<55:48>(v6974)
  t537 = extract<47:40>(v6974)
  t538 = extract<39:32>(v6974)
  t539 = extract<31:24>(v6974)
  t540 = extract<23:16>(v6974)
  t541 = extract<15:8>(v6974)
  t542 = extract<63:56>(v6978)
  t543 = extract<55:48>(v6978)
  t544 = extract<47:40>(v6978)
  t545 = extract<39:32>(v6978)
  t546 = extract<31:24>(v6978)
  t547 = extract<23:16>(v6978)
  t548 = extract<15:8>(v6978)
  t549 = extract<63:56>(v6998)
  t550 = extract<55:48>(v6998)
  t551 = extract<47:40>(v6998)
  t552 = extract<39:32>(v6998)
  t553 = extract<31:24>(v6998)
  t554 = extract<23:16>(v6998)
  t555 = extract<15:8>(v6998)
  t556 = extract<63:56>(v6994)
  t557 = extract<55:48>(v6994)
  t558 = extract<47:40>(v6994)
  t559 = extract<39:32>(v6994)
  t560 = extract<31:24>(v6994)
  t561 = extract<23:16>(v6994)
  t562 = extract<15:8>(v6994)
  t563 = extract<63:56>(v6952)
  t564 = extract<55:48>(v6952)
  t565 = extract<47:40>(v6952)
  t566 = extract<39:32>(v6952)
  t567 = extract<31:24>(v6952)
  t568 = extract<23:16>(v6952)
  t569 = extract<15:8>(v6952)
  t570 = extract<63:56>(v7008)
  t571 = extract<55:48>(v7008)
  t572 = extract<47:40>(v7008)
  t573 = extract<39:32>(v7008)
  t574 = extract<31:24>(v7008)
  t575 = extract<23:16>(v7008)
  t576 = extract<15:8>(v7008)
  t577 = extract<63:56>(v6986)
  t578 = extract<55:48>(v6986)
  t579 = extract<47:40>(v6986)
  t580 = extract<39:32>(v6986)
  t581 = extract<31:24>(v6986)
  t582 = extract<23:16>(v6986)
  t583 = extract<15:8>(v6986)
  t584 = extract<63:56>(v7136)
  t585 = extract<55:48>(v7136)
  t586 = extract<47:40>(v7136)
  t587 = extract<39:32>(v7136)
  t588 = extract<31:24>(v7136)
  t589 = extract<23:16>(v7136)
  t590 = extract<15:8>(v7136)
  t591 = extract<7:0>(v7347)
  t592 = (0x2 * extract<7:0>(v7347))
  t593 = (0x3 * extract<7:0>(v7347))
  t594 = (0x4 * extract<7:0>(v7347))
  t595 = (0x5 * extract<7:0>(v7347))
  t596 = (0x6 * extract<7:0>(v7347))
  t597 = (0x7 * extract<7:0>(v7347))
  t598 = (0x8 * extract<7:0>(v7347))
  t599 = (0x9 * extract<7:0>(v7347))
  t600 = (0xa * extract<7:0>(v7347))
  t601 = (0xb * extract<7:0>(v7347))
  t602 = (0xc * extract<7:0>(v7347))
  t603 = (0xd * extract<7:0>(v7347))
  t604 = (0xe * extract<7:0>(v7347))
  t605 = (0xf * extract<7:0>(v7347))
  t606 = (0x10 * extract<7:0>(v7347))
  t607 = (0x11 * extract<7:0>(v7347))
  t608 = (0x12 * extract<7:0>(v7347))
  t609 = (0x13 * extract<7:0>(v7347))
  t610 = (0x14 * extract<7:0>(v7347))
  t611 = (0x15 * extract<7:0>(v7347))
  t612 = (0x16 * extract<7:0>(v7347))
  t613 = (0x17 * extract<7:0>(v7347))
  t614 = (0x18 * extract<7:0>(v7347))
  t615 = (0x19 * extract<7:0>(v7347))
  t616 = (0x1a * extract<7:0>(v7347))
  t617 = (0x1b * extract<7:0>(v7347))
  t618 = (0x1c * extract<7:0>(v7347))
  t619 = (0x1d * extract<7:0>(v7347))
  t620 = (0x1e * extract<7:0>(v7347))
  t621 = (0x1f * extract<7:0>(v7347))
  t622 = (0x20 * extract<7:0>(v7347))
  t623 = (0x21 * extract<7:0>(v7347))
  t624 = (0x22 * extract<7:0>(v7347))
  t625 = (0x23 * extract<7:0>(v7347))
  t626 = (0x24 * extract<7:0>(v7347))
  t627 = (0x25 * extract<7:0>(v7347))
  t628 = (0x26 * extract<7:0>(v7347))
  t629 = (0x27 * extract<7:0>(v7347))
  t630 = (0x28 * extract<7:0>(v7347))
  t631 = (0x29 * extract<7:0>(v7347))
  t632 = (0x2a * extract<7:0>(v7347))
  t633 = (0x2b * extract<7:0>(v7347))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180fc5ec4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180638719: mov rbp, rsp
    rbp = v2770;

    // 0x180638723: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x18063872b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18063873a: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180638771: mov r10, r13
    r10 = v2830;

    // 0x180638774: xor r10, rdx
    r10 = v2832;

    // 0x18063877b: mov rcx, r10
    rcx = v2843;

    // 0x180638782: mov r9, r10
    r9 = v2843;

    // 0x1806387a4: mov r11, r13
    r11 = v2830;

    // 0x1806387a7: xor r11, r10
    r11 = v2893;

    // 0x1806387ae: mov rcx, r11
    rcx = v2904;

    // 0x1806387b5: mov rdx, r11
    rdx = v2904;

    // 0x1806387e5: mov r10, r13
    r10 = v2830;

    // 0x1806387e8: xor r10, r9
    r10 = v2970;

    // 0x1806387ef: mov rcx, r10
    rcx = v2981;

    // 0x1806387f6: mov r11, r10
    r11 = v2981;

    // 0x180638830: mov r10, r13
    r10 = v2830;

    // 0x180638833: xor r10, r9
    r10 = v3058;

    // 0x18063883a: mov rcx, r10
    rcx = v3069;

    // 0x180638841: mov r11, r10
    r11 = v3069;

    // 0x180638873: imul r15, r10
    r15 = v2874;

    // 0x1806388a6: mov rdi, r9
    rdi = v3197;

    // 0x1806388fb: imul rsi, rcx
    rsi = v3306;

    // 0x180638944: add r15, r8
    r15 = v3412;

    // 0x180638947: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180638956: mov r11, rax
    r11 = v3432;

    // 0x180638959: mov rdi, rax
    rdi = v3432;

    // 0x18063895c: xor r11, rsi
    r11 = t1;

    // 0x18063895f: imul r11, rsi
    r11 = t2;

    // 0x180638963: mov rcx, r11
    rcx = v3447;

    // 0x180638966: shr rcx, 0x3c
    rcx = t3;

    // 0x18063896a: mov rax, r11
    rax = v3447;

    // 0x18063896d: shr rax, 0x20
    rax = t4;

    // 0x180638971: shr rax, cl
    rax = t5;

    // 0x18063897e: mov r8, rdi
    r8 = v3438;

    // 0x180638981: xor r8, r14
    r8 = t6;

    // 0x180638984: imul r8, r14
    r8 = t7;

    // 0x180638988: mov rcx, r8
    rcx = v3487;

    // 0x18063898b: shr rcx, 0x3c
    rcx = t8;

    // 0x18063898f: mov r9, r12
    r9 = v2673;

    // 0x180638992: mov r12, r8
    r12 = v3487;

    // 0x180638995: shr r12, 0x20
    r12 = t9;

    // 0x180638999: shr r12, cl
    r12 = t10;

    // 0x18063899c: xor rax, r11
    rax = t11;

    // 0x18063899f: imul rax, rsi
    rax = t12;

    // 0x1806389a3: xor r12, r8
    r12 = t13;

    // 0x1806389a6: imul r12, r14
    r12 = t14;

    // 0x1806389aa: xor r12, rax
    r12 = t15;

    // 0x1806389b7: xor r8, r12
    r8 = t16;

    // 0x1806389c4: mov r11, rdi
    r11 = v3438;

    // 0x1806389c7: xor r11, rsi
    r11 = t17;

    // 0x1806389ca: imul r11, rsi
    r11 = t18;

    // 0x1806389ce: mov rcx, r11
    rcx = v3567;

    // 0x1806389d1: shr rcx, 0x3c
    rcx = t19;

    // 0x1806389d5: mov r14, r11
    r14 = v3567;

    // 0x1806389d8: shr r14, 0x20
    r14 = t20;

    // 0x1806389dc: shr r14, cl
    r14 = t21;

    // 0x1806389df: xor r14, r11
    r14 = t22;

    // 0x1806389e2: imul r14, rsi
    r14 = t23;

    // 0x1806389e6: xor r14, rax
    r14 = t24;

    // 0x1806389f3: xor rcx, r14
    rcx = t25;

    // 0x1806389f8: or rcx, r8
    rcx = t26;

    // 0x1806389fb: sete sil
    rsi = t27;

    // 0x180638a09: mov r11, rdi
    r11 = v3438;

    // 0x180638a0c: mov r12, rdi
    r12 = v3438;

    // 0x180638a0f: xor r11, r8
    r11 = t28;

    // 0x180638a12: imul r11, r8
    r11 = t29;

    // 0x180638a16: mov rcx, r11
    rcx = v3652;

    // 0x180638a19: shr rcx, 0x3c
    rcx = t30;

    // 0x180638a1d: mov r14, r11
    r14 = v3652;

    // 0x180638a20: shr r14, 0x20
    r14 = t31;

    // 0x180638a24: shr r14, cl
    r14 = t32;

    // 0x180638a27: xor r14, r11
    r14 = t33;

    // 0x180638a2a: imul r14, r8
    r14 = t34;

    // 0x180638a2e: xor r14, rax
    r14 = t35;

    // 0x180638a44: sete r8b
    r8 = t36;

    // 0x180638a48: and r8d, esi
    r8 = t37;

    // 0x180638a55: imul rcx, r8
    rcx = t38;

    // 0x180638a59: mov r11, r8
    r11 = v3714;

    // 0x180638a67: add rcx, qword ptr [r9 + 0x50]
    rcx = t39;

    // 0x180638a72: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x180638a79: mov rcx, qword ptr [r9 + 0x38]
    rcx = v2050;

    // 0x180638a81: mov rcx, qword ptr [r9 + 0x78]
    rcx = v2048;

    // 0x180638a8c: mov rcx, qword ptr [r9 + 0x80]
    rcx = v2049;

    // 0x180638a9a: mov rcx, qword ptr [r9 + 0xc8]
    rcx = v2051;

    // 0x180638aa8: mov rcx, qword ptr [r9 + 0xf0]
    rcx = v2247;

    // 0x180638ab6: mov rcx, qword ptr [r9 + 0x120]
    rcx = v2058;

    // 0x180638ac4: mov rcx, qword ptr [r9 + 0x138]
    rcx = v2053;

    // 0x180638ad2: mov rcx, qword ptr [r9 + 0x178]
    rcx = v2057;

    // 0x180638af2: sub rdi, r15
    rdi = v3891;

    // 0x180638af5: imul rdi, r10
    rdi = v3893;

    // 0x180638af9: sub rbx, r15
    rbx = v3288;

    // 0x180638aff: imul rbx, qword ptr [rbp - 0x30]
    rbx = v3913;

    // 0x180638b12: mov r8, r12
    r8 = v3643;

    // 0x180638b15: mov r14, r12
    r14 = v3643;

    // 0x180638b18: xor r8, rsi
    r8 = t40;

    // 0x180638b1b: imul r8, rsi
    r8 = t41;

    // 0x180638b1f: mov rcx, r8
    rcx = v3949;

    // 0x180638b22: shr rcx, 0x3c
    rcx = t42;

    // 0x180638b26: mov r9, r8
    r9 = v3949;

    // 0x180638b29: shr r9, 0x20
    r9 = t43;

    // 0x180638b2d: shr r9, cl
    r9 = t44;

    // 0x180638b30: xor r9, r8
    r9 = t45;

    // 0x180638b33: imul r9, rsi
    r9 = t46;

    // 0x180638b37: xor r9, rax
    r9 = t47;

    // 0x180638b44: add r10, r9
    r10 = t48;

    // 0x180638b51: mov rax, r15
    rax = v3889;

    // 0x180638b54: xor r15, rsi
    r15 = v4006;

    // 0x180638b5b: mov rcx, r15
    rcx = v4017;

    // 0x180638b62: mov r9, r15
    r9 = v4017;

    // 0x180638b76: mov r12, rax
    r12 = v4008;

    // 0x180638b79: mov rbx, rax
    rbx = v4008;

    // 0x180638b7c: xor r12, r8
    r12 = v4046;

    // 0x180638b83: mov rcx, r12
    rcx = v4059;

    // 0x180638b8a: mov rax, r12
    rax = v4059;

    // 0x180638b91: shr rax, cl
    rax = v4074;

    // 0x180638bbc: mov r9, rbx
    r9 = v4050;

    // 0x180638bbf: xor r9, r8
    r9 = v4126;

    // 0x180638bc6: mov rcx, r9
    rcx = v4137;

    // 0x180638bcd: mov r15, r9
    r15 = v4137;

    // 0x180638bf8: mov r15, rbx
    r15 = v4050;

    // 0x180638bff: xor r15, r8
    r15 = v4193;

    // 0x180638c06: mov rcx, r15
    rcx = v4215;

    // 0x180638c0d: mov r12, r15
    r12 = v4215;

    // 0x180638c31: add rdi, rbx
    rdi = v3901;

    // 0x180638c38: imul r10, r11
    r10 = t49;

    // 0x180638c3c: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2807;

    // 0x180638c57: sub rax, r10
    rax = t50;

    // 0x180638c5a: imul rax, rsi
    rax = v4327;

    // 0x180638c67: mov rdi, rsi
    rdi = v4353;

    // 0x180638c7b: xor r13, rsi
    r13 = v4366;

    // 0x180638c82: mov rcx, r13
    rcx = v4375;

    // 0x180638c89: mov r8, r13
    r8 = v4375;

    // 0x180638caf: add rax, r10
    rax = t51;

    // 0x180638cb2: mov rcx, r8
    rcx = v4440;

    // 0x180638cb5: sub rcx, rax
    rcx = t52;

    // 0x180638cc2: add r11, rcx
    r11 = t53;

    // 0x180638cc5: imul r11, rdi
    r11 = v4478;

    // 0x180638cc9: add r11, rax
    r11 = t54;

    // 0x180638cd6: mov rsi, r14
    rsi = v3940;

    // 0x180638cd9: xor rsi, rdx
    rsi = t55;

    // 0x180638cdc: imul rsi, rdx
    rsi = t56;

    // 0x180638ce0: mov rcx, rsi
    rcx = v4509;

    // 0x180638ce3: shr rcx, 0x3c
    rcx = t57;

    // 0x180638ce7: mov rax, rsi
    rax = v4509;

    // 0x180638cea: shr rax, 0x20
    rax = t58;

    // 0x180638cee: shr rax, cl
    rax = t59;

    // 0x180638cfb: mov r9, r14
    r9 = v3940;

    // 0x180638cfe: xor r9, rdi
    r9 = t60;

    // 0x180638d01: imul r9, rdi
    r9 = t61;

    // 0x180638d05: mov rcx, r9
    rcx = v4549;

    // 0x180638d08: shr rcx, 0x3c
    rcx = t62;

    // 0x180638d0c: mov r10, r9
    r10 = v4549;

    // 0x180638d0f: shr r10, 0x20
    r10 = t63;

    // 0x180638d13: shr r10, cl
    r10 = t64;

    // 0x180638d16: xor rax, rsi
    rax = t65;

    // 0x180638d19: imul rax, rdx
    rax = t66;

    // 0x180638d1d: xor r10, r9
    r10 = t67;

    // 0x180638d20: imul r10, rdi
    r10 = t68;

    // 0x180638d24: xor r10, rax
    r10 = t69;

    // 0x180638d31: xor rdx, r10
    rdx = t70;

    // 0x180638d3e: mov rdi, r14
    rdi = v3940;

    // 0x180638d41: xor rdi, rsi
    rdi = t71;

    // 0x180638d44: imul rdi, rsi
    rdi = t72;

    // 0x180638d48: mov rcx, rdi
    rcx = v4627;

    // 0x180638d4b: shr rcx, 0x3c
    rcx = t73;

    // 0x180638d4f: mov r9, rdi
    r9 = v4627;

    // 0x180638d52: shr r9, 0x20
    r9 = t74;

    // 0x180638d56: shr r9, cl
    r9 = t75;

    // 0x180638d59: xor r9, rdi
    r9 = t76;

    // 0x180638d5c: imul r9, rsi
    r9 = t77;

    // 0x180638d60: xor r9, rax
    r9 = t78;

    // 0x180638d6d: xor rsi, r9
    rsi = t79;

    // 0x180638d7a: mov r9, r14
    r9 = v3940;

    // 0x180638d7d: xor r9, rdi
    r9 = t80;

    // 0x180638d80: imul r9, rdi
    r9 = t81;

    // 0x180638d84: mov rcx, r9
    rcx = v4694;

    // 0x180638d87: shr rcx, 0x3c
    rcx = t82;

    // 0x180638d8b: mov r10, r9
    r10 = v4694;

    // 0x180638d8e: shr r10, 0x20
    r10 = t83;

    // 0x180638d92: shr r10, cl
    r10 = t84;

    // 0x180638d95: or rsi, rdx
    rsi = t85;

    // 0x180638d98: xor r10, r9
    r10 = t86;

    // 0x180638d9b: imul r10, rdi
    r10 = t87;

    // 0x180638d9f: xor r10, rax
    r10 = t88;

    // 0x180638dac: xor rcx, r10
    rcx = t89;

    // 0x180638db1: mov r9, qword ptr [rbp - 0x38]
    r9 = v3197;

    // 0x180638dc2: sub r8, r11
    r8 = t90;

    // 0x180638dcc: imul r8, rdx
    r8 = v4770;

    // 0x180638dd2: or rcx, rsi
    rcx = t91;

    // 0x180638dd5: sete dl
    rdx = t92;

    // 0x180638dd8: and r9d, edx
    r9 = t93;

    // 0x180638ddb: mov rdi, r9
    rdi = v4812;

    // 0x180638dec: mov rsi, r14
    rsi = v3940;

    // 0x180638def: xor rsi, rdx
    rsi = t94;

    // 0x180638df2: imul rsi, rdx
    rsi = t95;

    // 0x180638df6: mov rcx, rsi
    rcx = v4843;

    // 0x180638df9: shr rcx, 0x3c
    rcx = t96;

    // 0x180638dfd: mov r9, rsi
    r9 = v4843;

    // 0x180638e00: shr r9, 0x20
    r9 = t97;

    // 0x180638e04: shr r9, cl
    r9 = t98;

    // 0x180638e07: xor r9, rsi
    r9 = t99;

    // 0x180638e0a: imul r9, rdx
    r9 = t100;

    // 0x180638e0e: xor r9, rax
    r9 = t101;

    // 0x180638e11: sub r9, r11
    r9 = t102;

    // 0x180638e14: sub r9, r8
    r9 = t103;

    // 0x180638e21: add r13, r9
    r13 = t104;

    // 0x180638e2e: mov rdx, r14
    rdx = v3940;

    // 0x180638e31: xor rdx, rsi
    rdx = t105;

    // 0x180638e34: imul rdx, rsi
    rdx = t106;

    // 0x180638e38: mov rcx, rdx
    rcx = v4927;

    // 0x180638e3b: shr rcx, 0x3c
    rcx = t107;

    // 0x180638e3f: mov rax, rdx
    rax = v4927;

    // 0x180638e42: shr rax, 0x20
    rax = t108;

    // 0x180638e46: shr rax, cl
    rax = t109;

    // 0x180638e49: xor rax, rdx
    rax = t110;

    // 0x180638e56: mov r10, r14
    r10 = v3940;

    // 0x180638e59: xor r10, r9
    r10 = t111;

    // 0x180638e5c: imul r10, r9
    r10 = t112;

    // 0x180638e60: mov rcx, r10
    rcx = v4974;

    // 0x180638e63: shr rcx, 0x3c
    rcx = t113;

    // 0x180638e67: mov rdx, r10
    rdx = v4974;

    // 0x180638e6a: shr rdx, 0x20
    rdx = t114;

    // 0x180638e6e: shr rdx, cl
    rdx = t115;

    // 0x180638e71: imul rax, rsi
    rax = t116;

    // 0x180638e75: xor rdx, r10
    rdx = t117;

    // 0x180638e78: imul rdx, r9
    rdx = t118;

    // 0x180638e7c: xor rax, rdx
    rax = t119;

    // 0x180638e89: mov r9, r14
    r9 = v3940;

    // 0x180638e8c: xor r9, rsi
    r9 = t120;

    // 0x180638e8f: imul r9, rsi
    r9 = t121;

    // 0x180638e93: mov rcx, r9
    rcx = v5036;

    // 0x180638e96: shr rcx, 0x3c
    rcx = t122;

    // 0x180638e9a: mov r10, r9
    r10 = v5036;

    // 0x180638e9d: shr r10, 0x20
    r10 = t123;

    // 0x180638ea1: shr r10, cl
    r10 = t124;

    // 0x180638eae: xor rcx, rax
    rcx = t125;

    // 0x180638eb1: xor r10, r9
    r10 = t126;

    // 0x180638eb4: imul r10, rsi
    r10 = t127;

    // 0x180638eb8: xor r10, rdx
    r10 = t128;

    // 0x180638ec5: xor r9, r10
    r9 = t129;

    // 0x180638ec8: or r9, rcx
    r9 = t130;

    // 0x180638ed5: mov rsi, r14
    rsi = v3940;

    // 0x180638ed8: xor rsi, rax
    rsi = t131;

    // 0x180638edb: imul rsi, rax
    rsi = t132;

    // 0x180638edf: mov rcx, rsi
    rcx = v5119;

    // 0x180638ee2: shr rcx, 0x3c
    rcx = t133;

    // 0x180638ee6: mov r10, rsi
    r10 = v5119;

    // 0x180638ee9: shr r10, 0x20
    r10 = t134;

    // 0x180638eed: shr r10, cl
    r10 = t135;

    // 0x180638ef0: xor r10, rsi
    r10 = t136;

    // 0x180638ef3: imul r10, rax
    r10 = t137;

    // 0x180638ef7: xor r10, rdx
    r10 = t138;

    // 0x180638f04: xor rcx, r10
    rcx = t139;

    // 0x180638f07: imul r13, rdi
    r13 = t140;

    // 0x180638f0b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3348;

    // 0x180638f15: lea rax, [r8 + r13]
    rax = t141;

    // 0x180638f19: add rax, r11
    rax = t142;

    // 0x180638f26: sub rsi, rax
    rsi = t143;

    // 0x180638f38: or rcx, r9
    rcx = t144;

    // 0x180638f3b: sete r10b
    r10 = t145;

    // 0x180638f49: xor r14, r12
    r14 = t146;

    // 0x180638f4c: imul r14, r12
    r14 = t147;

    // 0x180638f50: mov rcx, r14
    rcx = v5252;

    // 0x180638f53: shr rcx, 0x3c
    rcx = t148;

    // 0x180638f57: mov r15, r14
    r15 = v5252;

    // 0x180638f5a: mov r9, r14
    r9 = v5252;

    // 0x180638f5d: shr r15, 0x20
    r15 = t149;

    // 0x180638f61: shr r15, cl
    r15 = t150;

    // 0x180638f64: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3921;

    // 0x180638f68: mov r14, qword ptr [rbp - 0x40]
    r14 = v4278;

    // 0x180638f74: xor r15, r9
    r15 = t151;

    // 0x180638f77: imul r15, r12
    r15 = t152;

    // 0x180638f7b: xor r15, rdx
    r15 = t153;

    // 0x180638f82: mov rcx, r15
    rcx = v5307;

    // 0x180638f85: sub rcx, r11
    rcx = t154;

    // 0x180638f88: sub rcx, r8
    rcx = t155;

    // 0x180638f8b: sub rcx, r13
    rcx = t156;

    // 0x180638f8e: sub rcx, rsi
    rcx = v5343;

    // 0x180638f9b: add rdx, rcx
    rdx = t157;

    // 0x180638f9e: add rax, qword ptr [rbp - 0x78]
    rax = t158;

    // 0x180638fa2: add rax, rsi
    rax = v5369;

    // 0x180638faf: add rcx, rax
    rcx = t159;

    // 0x180638fba: add rcx, rdx
    rcx = v5387;

    // 0x180638fbd: mov rdi, rcx
    rdi = v5410;

    // 0x180638fce: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4050;

    // 0x180638fd2: mov rax, rcx
    rax = v5433;

    // 0x180638fed: or rcx, rdx
    rcx = v5446;

    // 0x180638ff0: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2807;

    // 0x180638ff8: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3783;

    // 0x180638ffc: sub rdx, rcx
    rdx = t160;

    // 0x18063900c: or r10, rbx
    r10 = v5210;

    // 0x180639013: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3266;

    // 0x180639017: or rbx, rax
    rbx = v5508;

    // 0x18063901e: mov r9, qword ptr [rbp - 0x18]
    r9 = v4778;

    // 0x180639022: or rbx, r9
    rbx = v5564;

    // 0x180639025: mov r15, qword ptr [rbp - 0x38]
    r15 = v4812;

    // 0x180639029: or rbx, r15
    rbx = t161;

    // 0x18063902c: or r10, rbx
    r10 = v5575;

    // 0x18063902f: mov r12, qword ptr [rbp - 8]
    r12 = v4411;

    // 0x180639033: or r10, r12
    r10 = t162;

    // 0x18063903a: mov rax, rdx
    rax = v5498;

    // 0x18063903d: imul rax, r10
    rax = t163;

    // 0x180639041: add rax, rcx
    rax = t164;

    // 0x180639044: mov r13, qword ptr [rbp - 0x98]
    r13 = v3500;

    // 0x180639053: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3835;

    // 0x18063905a: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3796;

    // 0x180639061: sub rdi, r8
    rdi = t165;

    // 0x180639064: mov r11, qword ptr [rbp - 0x68]
    r11 = v3714;

    // 0x180639068: mov rdx, r11
    rdx = v5659;

    // 0x18063906b: imul rdx, rdi
    rdx = t166;

    // 0x18063906f: add r8, rdx
    r8 = t167;

    // 0x180639084: add rax, r14
    rax = v5692;

    // 0x1806390a6: sub rsi, r8
    rsi = t168;

    // 0x1806390a9: mov r14, qword ptr [rbp - 0x30]
    r14 = v4307;

    // 0x1806390ad: imul rsi, r14
    rsi = v5755;

    // 0x1806390b1: add rdx, rsi
    rdx = t169;

    // 0x1806390b4: sub rdi, rdx
    rdi = t170;

    // 0x1806390b7: mov r10, qword ptr [rbp - 0x70]
    r10 = v3874;

    // 0x1806390bb: mov rcx, r10
    rcx = v5785;

    // 0x1806390be: sub rcx, r8
    rcx = t171;

    // 0x1806390c1: lea rdx, [r8 + rsi]
    rdx = t172;

    // 0x1806390c5: sub rcx, rsi
    rcx = t173;

    // 0x1806390c8: mov rax, r12
    rax = v5589;

    // 0x1806390cb: imul rax, rdi
    rax = v5777;

    // 0x1806390cf: add rdx, rax
    rdx = t174;

    // 0x1806390d2: sub rcx, rax
    rcx = t175;

    // 0x1806390d5: sub rdi, rax
    rdi = t176;

    // 0x1806390d8: mov rax, rcx
    rax = v5821;

    // 0x1806390db: imul rax, r9
    rax = v5837;

    // 0x1806390df: mov r12, r9
    r12 = v5564;

    // 0x1806390e2: add rdx, rax
    rdx = t177;

    // 0x1806390e5: sub rdi, rax
    rdi = t178;

    // 0x1806390e8: sub rcx, rax
    rcx = t179;

    // 0x1806390eb: imul rdi, r15
    rdi = t180;

    // 0x1806390ef: add rdx, rdi
    rdx = t181;

    // 0x1806390f2: sub rcx, rdi
    rcx = t182;

    // 0x1806390fa: add rcx, rdx
    rcx = v5873;

    // 0x1806390fd: mov r15, r13
    r15 = v5623;

    // 0x18063910e: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2807;

    // 0x180639122: mov rsi, r10
    rsi = v5785;

    // 0x180639125: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3848;

    // 0x18063912c: xor rsi, r9
    rsi = t183;

    // 0x18063912f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3809;

    // 0x180639136: sub rdx, rsi
    rdx = t184;

    // 0x180639139: mov rax, rdx
    rax = v5948;

    // 0x18063913c: imul rax, r11
    rax = t185;

    // 0x180639140: add rsi, rax
    rsi = t186;

    // 0x180639143: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3861;

    // 0x18063914a: mov rcx, r13
    rcx = v5970;

    // 0x18063914d: sub rcx, rsi
    rcx = t187;

    // 0x180639150: add r8, rcx
    r8 = t188;

    // 0x180639153: imul r8, r14
    r8 = v5982;

    // 0x180639157: add rax, r8
    rax = t189;

    // 0x18063915a: sub rdx, rax
    rdx = t190;

    // 0x18063916a: mov r14, qword ptr [rbp - 8]
    r14 = v4411;

    // 0x18063916e: imul r14, rdx
    r14 = v6002;

    // 0x18063917f: mov rcx, rdi
    rcx = v6027;

    // 0x180639182: xor rcx, r9
    rcx = t191;

    // 0x180639185: sub rcx, rsi
    rcx = t192;

    // 0x180639188: sub rcx, r8
    rcx = t193;

    // 0x18063918b: sub rcx, r14
    rcx = t194;

    // 0x18063918e: imul rcx, r12
    rcx = v6060;

    // 0x180639192: lea r10, [rsi + r8]
    r10 = t195;

    // 0x180639196: lea rax, [r14 + rcx]
    rax = t196;

    // 0x18063919a: add r10, rax
    r10 = t197;

    // 0x18063919d: sub rdx, rax
    rdx = t198;

    // 0x1806391a0: mov rax, r13
    rax = v5970;

    // 0x1806391a3: xor rax, r9
    rax = t199;

    // 0x1806391a6: sub rax, rsi
    rax = t200;

    // 0x1806391a9: sub rax, r8
    rax = t201;

    // 0x1806391ac: sub rax, r14
    rax = t202;

    // 0x1806391af: sub rax, rcx
    rax = t203;

    // 0x1806391b2: mov rcx, rdx
    rcx = v6084;

    // 0x1806391b5: mov r14, qword ptr [rbp - 0x38]
    r14 = v4812;

    // 0x1806391b9: imul rcx, r14
    rcx = t204;

    // 0x1806391bd: add r10, rcx
    r10 = t205;

    // 0x1806391c0: sub rax, rcx
    rax = t206;

    // 0x1806391c3: sub rdx, rcx
    rdx = t207;

    // 0x1806391cb: add r10, rax
    r10 = v6141;

    // 0x1806391ce: sub rdx, rax
    rdx = v6157;

    // 0x1806391d6: add rdx, r10
    rdx = v6169;

    // 0x1806391ea: and rax, r9
    rax = t208;

    // 0x1806391ed: add rax, rax
    rax = t209;

    // 0x1806391fa: add rsi, r9
    rsi = t210;

    // 0x1806391fd: mov rcx, rsi
    rcx = v6227;

    // 0x180639200: sub rsi, rax
    rsi = t211;

    // 0x180639203: mov rax, r9
    rax = v5937;

    // 0x180639210: and rax, rdx
    rax = t212;

    // 0x180639213: and rcx, rdx
    rcx = t213;

    // 0x180639216: mov r8, r9
    r8 = v5937;

    // 0x180639219: shr r8, 0x23
    r8 = t214;

    // 0x18063921d: shr r9, 0x22
    r9 = t215;

    // 0x180639221: and r9d, 0x1e9be74f
    r9 = t216;

    // 0x18063922b: adc r8d, 0
    r8 = t217;

    // 0x18063922f: and rsi, rdx
    rsi = t218;

    // 0x180639235: sbb r8d, r9d
    r8 = t219;

    // 0x180639238: add r8d, 0x1f4df3a7
    r8 = t220;

    // 0x18063923f: shl r8, 0x23
    r8 = t221;

    // 0x180639243: or r8, rsi
    r8 = t222;

    // 0x180639246: mov rax, qword ptr [rbp - 0xc8]
    rax = v3822;

    // 0x18063924d: sub rax, r8
    rax = t223;

    // 0x180639250: imul rax, qword ptr [rbp - 0x80]
    rax = t224;

    // 0x180639255: add rax, r8
    rax = t225;

    // 0x18063925f: mov rax, r13
    rax = v5970;

    // 0x180639262: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3874;

    // 0x180639266: sub rax, rsi
    rax = t226;

    // 0x180639269: mov r8, qword ptr [rbp - 8]
    r8 = v4411;

    // 0x18063926d: or rbx, r8
    rbx = t227;

    // 0x180639270: imul rbx, rax
    rbx = t228;

    // 0x180639274: mov r10, qword ptr [rbp - 0x60]
    r10 = v4050;

    // 0x180639278: mov rax, r10
    rax = v6409;

    // 0x18063927b: sub rax, rsi
    rax = t229;

    // 0x18063927e: sub rax, rbx
    rax = t230;

    // 0x180639281: add rbx, rsi
    rbx = t231;

    // 0x180639284: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5526;

    // 0x18063928c: add rax, rbx
    rax = v6429;

    // 0x180639296: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2794;

    // 0x1806392ad: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3167;

    // 0x1806392b4: or rcx, qword ptr [rbp - 0x88]
    rcx = v5508;

    // 0x1806392bb: or rcx, r14
    rcx = v6135;

    // 0x1806392be: or rcx, rdx
    rcx = v6491;

    // 0x1806392c1: imul rcx, rax
    rcx = t232;

    // 0x1806392c5: add rcx, rdi
    rcx = t233;

    // 0x1806392cf: sub rsi, r10
    rsi = v6386;

    // 0x1806392d2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5546;

    // 0x1806392d6: or rcx, r8
    rcx = v6396;

    // 0x1806392d9: imul rcx, rsi
    rcx = v6528;

    // 0x1806392dd: sub rdi, r10
    rdi = v6027;

    // 0x1806392e0: lea rax, [rcx + r10]
    rax = v6545;

    // 0x1806392e4: sub rdi, rcx
    rdi = t234;

    // 0x1806392e7: mov r11, qword ptr [rbp - 0x18]
    r11 = v4778;

    // 0x1806392eb: imul rdi, r11
    rdi = v6559;

    // 0x1806392ef: add rcx, rdi
    rcx = t235;

    // 0x1806392f2: sub rsi, rcx
    rsi = t236;

    // 0x1806392f5: sub r13, rax
    r13 = t237;

    // 0x1806392f8: add rax, rdi
    rax = t238;

    // 0x1806392fb: sub r13, rdi
    r13 = t239;

    // 0x1806392fe: imul rsi, r14
    rsi = t240;

    // 0x180639302: add rax, rsi
    rax = t241;

    // 0x180639305: sub r13, rsi
    r13 = t242;

    // 0x18063930c: add r13, rax
    r13 = v6617;

    // 0x180639327: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4440;

    // 0x18063932e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5307;

    // 0x180639332: sub rdx, rcx
    rdx = t243;

    // 0x18063933f: add rax, rdx
    rax = t244;

    // 0x180639346: mov rdx, rcx
    rdx = v6691;

    // 0x180639356: mov r10, qword ptr [rbp - 0x20]
    r10 = v5289;

    // 0x18063935e: add rcx, rax
    rcx = v6703;

    // 0x180639372: imul rcx, qword ptr [rbp - 0x68]
    rcx = t245;

    // 0x180639381: add rax, rcx
    rax = t246;

    // 0x180639384: imul rax, qword ptr [rbp - 0x30]
    rax = v6744;

    // 0x180639389: sub rcx, rax
    rcx = t247;

    // 0x180639396: lea rdx, [rcx + rdi]
    rdx = t248;

    // 0x18063939a: imul rdx, r8
    rdx = v6766;

    // 0x18063939e: sub rcx, rdx
    rcx = t249;

    // 0x1806393ab: add rsi, rcx
    rsi = t250;

    // 0x1806393ae: imul rsi, r11
    rsi = v6782;

    // 0x1806393b2: sub rcx, rsi
    rcx = t251;

    // 0x1806393bf: add r8, rcx
    r8 = t252;

    // 0x1806393c2: imul r8, r14
    r8 = t253;

    // 0x1806393c6: sub rcx, r8
    rcx = t254;

    // 0x1806393d3: add r9, rcx
    r9 = t255;

    // 0x1806393db: sub rcx, r9
    rcx = v6816;

    // 0x1806393de: add rcx, rdi
    rcx = t256;

    // 0x1806393e5: add rax, qword ptr [rbp - 0xd0]
    rax = t257;

    // 0x1806393ec: add rax, rdx
    rax = t258;

    // 0x1806393ef: add rax, rsi
    rax = t259;

    // 0x1806393f2: add rax, r8
    rax = t260;

    // 0x1806393f5: add rax, r9
    rax = v6882;

    // 0x1806393f8: add rax, rcx
    rax = v6890;

    // 0x180639405: add rcx, rax
    rcx = t261;

    // 0x180639408: add rcx, qword ptr [rbp - 0x48]
    rcx = t262;

    // 0x18063940c: mov r12, r15
    r12 = v5901;

    // 0x180639416: pop rbp
    rbp = v2057;

    // 0x1803a55d3: mov rsp, r12
    rsp = v6924;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5615;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5893;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6189;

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
    r9 = v6365;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6443;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6509;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6637;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180185c29: mov r15, rdx
    r15 = v6968;

    // 0x180185c2c: mov r8, rcx
    r8 = v6966;

    // 0x180185c2f: movabs r10, 0xf384325fc887ed70
    r10 = 0xf384325fc887ed70;

    // 0x180185c75: mov rax, r15
    rax = v7134;

    // 0x180185c78: imul rax, rdx
    rax = t263;

    // 0x180185c7c: mov rbp, rax
    rbp = v7154;

    // 0x180185c7f: shr rbp, 0x20
    rbp = t264;

    // 0x180185c83: mov rcx, rax
    rcx = v7154;

    // 0x180185c86: shr rcx, 0x3c
    rcx = t265;

    // 0x180185c8a: shr rbp, cl
    rbp = t266;

    // 0x180185ca1: xor rbp, rax
    rbp = t267;

    // 0x180185cae: imul rbp, rdx
    rbp = t268;

    // 0x180185cb2: xor rbp, r15
    rbp = t269;

    // 0x180185e2a: imul rax, rbp
    rax = t270;

    // 0x180185e2e: xor r14, r15
    r14 = t271;

    // 0x180185e31: xor r14, rax
    r14 = t272;

    // 0x180185e34: imul rsi, rbp
    rsi = t273;

    // 0x180185e38: xor rbx, r15
    rbx = t274;

    // 0x180185e3b: xor rbx, rsi
    rbx = t275;

    // 0x180185e3e: imul rdi, rbp
    rdi = t276;

    // 0x180185e42: xor rdi, r10
    rdi = t277;

    // 0x180185e45: imul r12, rbp
    r12 = t278;

    // 0x180185e50: neg r12
    r12 = t279;

    // 0x180185e53: mov r15, qword ptr [rax + r12]
    r15 = 0x0;

    // 0x180185e61: imul rax, rbp
    rax = t280;

    // 0x180185e6c: neg rax
    rax = t281;

    // 0x180185e6f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185e7d: imul rax, rbp
    rax = t282;

    // 0x180185e88: neg rax
    rax = t283;

    // 0x180185e8b: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x180185e8f: imul r13, rbp
    r13 = t284;

    // 0x180185e9a: neg r13
    r13 = t285;

    // 0x180185e9d: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180185ea1: imul r9, rbp
    r9 = t286;

    // 0x180185eac: sub rax, r9
    rax = t287;

    // 0x180185eaf: mov r8, r14
    r8 = v7237;

    // 0x180185eb2: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t288;
    *(uint8_t*)0x7fff001fee4e = t289;
    *(uint8_t*)0x7fff001fee4d = t290;
    *(uint8_t*)0x7fff001fee4c = t291;
    *(uint8_t*)0x7fff001fee4b = t292;
    *(uint8_t*)0x7fff001fee4a = t293;
    *(uint8_t*)0x7fff001fee49 = t294;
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
    *(uint8_t*)0x7fff001fee7f = t295;
    *(uint8_t*)0x7fff001fee7e = t296;
    *(uint8_t*)0x7fff001fee7d = t297;
    *(uint8_t*)0x7fff001fee7c = t298;
    *(uint8_t*)0x7fff001fee7b = t299;
    *(uint8_t*)0x7fff001fee7a = t300;
    *(uint8_t*)0x7fff001fee79 = t301;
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
    *(uint8_t*)0x7fff001fee27 = t302;
    *(uint8_t*)0x7fff001fee26 = t303;
    *(uint8_t*)0x7fff001fee25 = t304;
    *(uint8_t*)0x7fff001fee24 = t305;
    *(uint8_t*)0x7fff001fee23 = t306;
    *(uint8_t*)0x7fff001fee22 = t307;
    *(uint8_t*)0x7fff001fee21 = t308;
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
    *(uint8_t*)0x7fff001feebf = t309;
    *(uint8_t*)0x7fff001feebe = t310;
    *(uint8_t*)0x7fff001feebd = t311;
    *(uint8_t*)0x7fff001feebc = t312;
    *(uint8_t*)0x7fff001feebb = t313;
    *(uint8_t*)0x7fff001feeba = t314;
    *(uint8_t*)0x7fff001feeb9 = t315;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t316;
    *(uint8_t*)0x7fff001feec6 = t317;
    *(uint8_t*)0x7fff001feec5 = t318;
    *(uint8_t*)0x7fff001feec4 = t319;
    *(uint8_t*)0x7fff001feec3 = t320;
    *(uint8_t*)0x7fff001feec2 = t321;
    *(uint8_t*)0x7fff001feec1 = t322;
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
    *(uint8_t*)0x7fff001feee7 = t323;
    *(uint8_t*)0x7fff001feee6 = t324;
    *(uint8_t*)0x7fff001feee5 = t325;
    *(uint8_t*)0x7fff001feee4 = t326;
    *(uint8_t*)0x7fff001feee3 = t327;
    *(uint8_t*)0x7fff001feee2 = t328;
    *(uint8_t*)0x7fff001feee1 = t329;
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
    *(uint8_t*)0x7fff001feeff = t330;
    *(uint8_t*)0x7fff001feefe = t331;
    *(uint8_t*)0x7fff001feefd = t332;
    *(uint8_t*)0x7fff001feefc = t333;
    *(uint8_t*)0x7fff001feefb = t334;
    *(uint8_t*)0x7fff001feefa = t335;
    *(uint8_t*)0x7fff001feef9 = t336;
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
    *(uint8_t*)0x7fff001fef0f = t337;
    *(uint8_t*)0x7fff001fef0e = t338;
    *(uint8_t*)0x7fff001fef0d = t339;
    *(uint8_t*)0x7fff001fef0c = t340;
    *(uint8_t*)0x7fff001fef0b = t341;
    *(uint8_t*)0x7fff001fef0a = t342;
    *(uint8_t*)0x7fff001fef09 = t343;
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
    *(uint8_t*)0x7fff001fef37 = t344;
    *(uint8_t*)0x7fff001fef36 = t345;
    *(uint8_t*)0x7fff001fef35 = t346;
    *(uint8_t*)0x7fff001fef34 = t347;
    *(uint8_t*)0x7fff001fef33 = t348;
    *(uint8_t*)0x7fff001fef32 = t349;
    *(uint8_t*)0x7fff001fef31 = t350;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t351;
    *(uint8_t*)0x7fff001fef66 = t352;
    *(uint8_t*)0x7fff001fef65 = t353;
    *(uint8_t*)0x7fff001fef64 = t354;
    *(uint8_t*)0x7fff001fef63 = t355;
    *(uint8_t*)0x7fff001fef62 = t356;
    *(uint8_t*)0x7fff001fef61 = t357;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t358;
    *(uint8_t*)0x7fff001fef7e = t359;
    *(uint8_t*)0x7fff001fef7d = t360;
    *(uint8_t*)0x7fff001fef7c = t361;
    *(uint8_t*)0x7fff001fef7b = t362;
    *(uint8_t*)0x7fff001fef7a = t363;
    *(uint8_t*)0x7fff001fef79 = t364;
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
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t365;
    *(uint8_t*)0x7fff001fefbe = t366;
    *(uint8_t*)0x7fff001fefbd = t367;
    *(uint8_t*)0x7fff001fefbc = t368;
    *(uint8_t*)0x7fff001fefbb = t369;
    *(uint8_t*)0x7fff001fefba = t370;
    *(uint8_t*)0x7fff001fefb9 = t371;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803cb204: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180fc5ed5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180fc5ee6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180638718: push rbp
    *(uint8_t*)0x7fff001fee37 = t365;
    *(uint8_t*)0x7fff001fee36 = t366;
    *(uint8_t*)0x7fff001fee35 = t367;
    *(uint8_t*)0x7fff001fee34 = t368;
    *(uint8_t*)0x7fff001fee33 = t369;
    *(uint8_t*)0x7fff001fee32 = t370;
    *(uint8_t*)0x7fff001fee31 = t371;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180638733: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2794;

    // 0x1806387d5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180638814: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180638823: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x18063885f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18063886a: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x180638884: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf63c964c732e515;

    // 0x18063888b: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3167;

    // 0x18063889f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf63c964c732e516;

    // 0x1806388a9: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3197;

    // 0x1806388b9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6d44abde0b44f804;

    // 0x1806388bf: mov dword ptr [rbp - 0x18], ebx
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x1806388cf: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6d44abde0b44f803;

    // 0x1806388d2: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x98;
    *(uint8_t*)0x7fff001fede6 = 0x16;
    *(uint8_t*)0x7fff001fede5 = 0xa4;
    *(uint8_t*)0x7fff001fede4 = 0x54;
    *(uint8_t*)0x7fff001fede3 = 0x9f;
    *(uint8_t*)0x7fff001fede2 = 0xe7;
    *(uint8_t*)0x7fff001fede1 = 0xf5;
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x1806388da: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3266;

    // 0x1806388f7: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3314;

    // 0x18063890c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xffe148a5ac101cea;

    // 0x180638913: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3348;

    // 0x180638a3b: cmp r14, rcx
    *(bytes<0>*)<sym> = t372;

    // 0x180638a48: and r8d, esi
    *(bytes<0>*)<sym> = t373;

    // 0x180638a5c: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t374;
    *(uint8_t*)0x7fff001fedce = t375;
    *(uint8_t*)0x7fff001fedcd = t376;
    *(uint8_t*)0x7fff001fedcc = t377;
    *(uint8_t*)0x7fff001fedcb = t378;
    *(uint8_t*)0x7fff001fedca = t379;
    *(uint8_t*)0x7fff001fedc9 = t380;
    *(uint64_t*)0x7fff001fedc8 = v3714;

    // 0x180638a60: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v3500;

    // 0x180638a6b: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t381;
    *(uint8_t*)0x7fff001fed66 = t382;
    *(uint8_t*)0x7fff001fed65 = t383;
    *(uint8_t*)0x7fff001fed64 = t384;
    *(uint8_t*)0x7fff001fed63 = t385;
    *(uint8_t*)0x7fff001fed62 = t386;
    *(uint8_t*)0x7fff001fed61 = t387;
    *(uint64_t*)0x7fff001fed60 = v3751;

    // 0x180638a75: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xf2;
    *(uint8_t*)0x7fff001fedbe = 0x1b;
    *(uint8_t*)0x7fff001fedbd = 0xbc;
    *(uint8_t*)0x7fff001fedbc = 0x8;
    *(uint8_t*)0x7fff001fedbb = 0x7c;
    *(uint8_t*)0x7fff001fedba = 0x93;
    *(uint8_t*)0x7fff001fedb9 = 0x99;
    *(uint64_t*)0x7fff001fedb8 = v3770;

    // 0x180638a7d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t388;
    *(uint8_t*)0x7fff001fee26 = t389;
    *(uint8_t*)0x7fff001fee25 = t390;
    *(uint8_t*)0x7fff001fee24 = t391;
    *(uint8_t*)0x7fff001fee23 = t392;
    *(uint8_t*)0x7fff001fee22 = t393;
    *(uint8_t*)0x7fff001fee21 = t394;
    *(uint64_t*)0x7fff001fee20 = v3783;

    // 0x180638a85: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t395;
    *(uint8_t*)0x7fff001feda6 = t396;
    *(uint8_t*)0x7fff001feda5 = t397;
    *(uint8_t*)0x7fff001feda4 = t398;
    *(uint8_t*)0x7fff001feda3 = t399;
    *(uint8_t*)0x7fff001feda2 = t400;
    *(uint8_t*)0x7fff001feda1 = t401;
    *(uint64_t*)0x7fff001feda0 = v3796;

    // 0x180638a93: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t402;
    *(uint8_t*)0x7fff001fed86 = t403;
    *(uint8_t*)0x7fff001fed85 = t404;
    *(uint8_t*)0x7fff001fed84 = t405;
    *(uint8_t*)0x7fff001fed83 = t406;
    *(uint8_t*)0x7fff001fed82 = t407;
    *(uint8_t*)0x7fff001fed81 = t408;
    *(uint64_t*)0x7fff001fed80 = v3809;

    // 0x180638aa1: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t409;
    *(uint8_t*)0x7fff001fed6e = t410;
    *(uint8_t*)0x7fff001fed6d = t411;
    *(uint8_t*)0x7fff001fed6c = t412;
    *(uint8_t*)0x7fff001fed6b = t413;
    *(uint8_t*)0x7fff001fed6a = t414;
    *(uint8_t*)0x7fff001fed69 = t415;
    *(uint64_t*)0x7fff001fed68 = v3822;

    // 0x180638aaf: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t416;
    *(uint8_t*)0x7fff001fed96 = t417;
    *(uint8_t*)0x7fff001fed95 = t418;
    *(uint8_t*)0x7fff001fed94 = t419;
    *(uint8_t*)0x7fff001fed93 = t420;
    *(uint8_t*)0x7fff001fed92 = t421;
    *(uint8_t*)0x7fff001fed91 = t422;
    *(uint64_t*)0x7fff001fed90 = v3835;

    // 0x180638abd: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t423;
    *(uint8_t*)0x7fff001fed8e = t424;
    *(uint8_t*)0x7fff001fed8d = t425;
    *(uint8_t*)0x7fff001fed8c = t426;
    *(uint8_t*)0x7fff001fed8b = t427;
    *(uint8_t*)0x7fff001fed8a = t428;
    *(uint8_t*)0x7fff001fed89 = t429;
    *(uint64_t*)0x7fff001fed88 = v3848;

    // 0x180638acb: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t430;
    *(uint8_t*)0x7fff001fed7e = t431;
    *(uint8_t*)0x7fff001fed7d = t432;
    *(uint8_t*)0x7fff001fed7c = t433;
    *(uint8_t*)0x7fff001fed7b = t434;
    *(uint8_t*)0x7fff001fed7a = t435;
    *(uint8_t*)0x7fff001fed79 = t436;
    *(uint64_t*)0x7fff001fed78 = v3861;

    // 0x180638ad9: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t437;
    *(uint8_t*)0x7fff001fedc6 = t438;
    *(uint8_t*)0x7fff001fedc5 = t439;
    *(uint8_t*)0x7fff001fedc4 = t440;
    *(uint8_t*)0x7fff001fedc3 = t441;
    *(uint8_t*)0x7fff001fedc2 = t442;
    *(uint8_t*)0x7fff001fedc1 = t443;
    *(uint64_t*)0x7fff001fedc0 = v3874;

    // 0x180638b04: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3921;

    // 0x180638bfb: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4050;

    // 0x180638c34: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4278;

    // 0x180638c49: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4307;

    // 0x180638c9a: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4411;

    // 0x180638ca8: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x58;
    *(uint8_t*)0x7fff001fed76 = 0x4;
    *(uint8_t*)0x7fff001fed75 = 0x49;
    *(uint8_t*)0x7fff001fed74 = 0x87;
    *(uint8_t*)0x7fff001fed73 = 0x13;
    *(uint8_t*)0x7fff001fed72 = 0xe1;
    *(uint8_t*)0x7fff001fed71 = 0xe3;
    *(uint64_t*)0x7fff001fed70 = v4440;

    // 0x180638dc8: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4778;

    // 0x180638dd8: and r9d, edx
    *(bytes<0>*)<sym> = t444;

    // 0x180638dde: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t445;
    *(uint8_t*)0x7fff001fedfe = t446;
    *(uint8_t*)0x7fff001fedfd = t447;
    *(uint8_t*)0x7fff001fedfc = t448;
    *(uint8_t*)0x7fff001fedfb = t449;
    *(uint8_t*)0x7fff001fedfa = t450;
    *(uint8_t*)0x7fff001fedf9 = t451;
    *(uint64_t*)0x7fff001fedf8 = v4812;

    // 0x180638f31: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5210;

    // 0x180638f7e: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t452;
    *(uint8_t*)0x7fff001fedf6 = t453;
    *(uint8_t*)0x7fff001fedf5 = t454;
    *(uint8_t*)0x7fff001fedf4 = t455;
    *(uint8_t*)0x7fff001fedf3 = t456;
    *(uint8_t*)0x7fff001fedf2 = t457;
    *(uint8_t*)0x7fff001fedf1 = t458;
    *(uint64_t*)0x7fff001fedf0 = v5307;

    // 0x180638fb2: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5289;

    // 0x180638fc0: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t459;
    *(uint8_t*)0x7fff001fedee = t460;
    *(uint8_t*)0x7fff001feded = t461;
    *(uint8_t*)0x7fff001fedec = t462;
    *(uint8_t*)0x7fff001fedeb = t463;
    *(uint8_t*)0x7fff001fedea = t464;
    *(uint8_t*)0x7fff001fede9 = t465;
    *(uint64_t*)0x7fff001fede8 = v5410;

    // 0x180638fe3: cmp rdx, rax
    *(bytes<0>*)<sym> = v5446;

    // 0x180639005: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5508;

    // 0x18063900f: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5526;

    // 0x18063901a: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5546;

    // 0x180639036: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t466;
    *(uint8_t*)0x7fff001fedb6 = t467;
    *(uint8_t*)0x7fff001fedb5 = t468;
    *(uint8_t*)0x7fff001fedb4 = t469;
    *(uint8_t*)0x7fff001fedb3 = t470;
    *(uint8_t*)0x7fff001fedb2 = t471;
    *(uint8_t*)0x7fff001fedb1 = t472;
    *(uint64_t*)0x7fff001fedb0 = v5591;

    // 0x18063904b: mov qword ptr [r13], rdi
    *(uint8_t*)0x7fff001fee47 = t473;
    *(uint8_t*)0x7fff001fee46 = t474;
    *(uint8_t*)0x7fff001fee45 = t475;
    *(uint8_t*)0x7fff001fee44 = t476;
    *(uint8_t*)0x7fff001fee43 = t477;
    *(uint8_t*)0x7fff001fee42 = t478;
    *(uint8_t*)0x7fff001fee41 = t479;
    *(uint64_t*)0x7fff001fee40 = v5418;

    // 0x18063904f: mov qword ptr [r13 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t480;
    *(uint8_t*)0x7fff001fee7e = t481;
    *(uint8_t*)0x7fff001fee7d = t482;
    *(uint8_t*)0x7fff001fee7c = t483;
    *(uint8_t*)0x7fff001fee7b = t484;
    *(uint8_t*)0x7fff001fee7a = t485;
    *(uint8_t*)0x7fff001fee79 = t486;
    *(uint64_t*)0x7fff001fee78 = v5615;

    // 0x180639096: cmp rax, r14
    *(bytes<0>*)<sym> = v5704;

    // 0x180639100: mov qword ptr [r13 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t487;
    *(uint8_t*)0x7fff001feebe = t488;
    *(uint8_t*)0x7fff001feebd = t489;
    *(uint8_t*)0x7fff001feebc = t490;
    *(uint8_t*)0x7fff001feebb = t491;
    *(uint8_t*)0x7fff001feeba = t492;
    *(uint8_t*)0x7fff001feeb9 = t493;
    *(uint64_t*)0x7fff001feeb8 = v5893;

    // 0x1806391d9: mov qword ptr [r15 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t494;
    *(uint8_t*)0x7fff001feec6 = t495;
    *(uint8_t*)0x7fff001feec5 = t496;
    *(uint8_t*)0x7fff001feec4 = t497;
    *(uint8_t*)0x7fff001feec3 = t498;
    *(uint8_t*)0x7fff001feec2 = t499;
    *(uint8_t*)0x7fff001feec1 = t500;
    *(uint64_t*)0x7fff001feec0 = v6189;

    // 0x180639221: and r9d, 0x1e9be74f
    *(bytes<0>*)<sym> = t501;

    // 0x180639228: cmp rcx, rax
    *(bytes<0>*)<sym> = t502;

    // 0x18063922b: adc r8d, 0
    *(bytes<0>*)<sym> = t503;

    // 0x180639232: cmp rcx, rsi
    *(bytes<0>*)<sym> = t504;

    // 0x180639235: sbb r8d, r9d
    *(bytes<0>*)<sym> = t505;

    // 0x180639238: add r8d, 0x1f4df3a7
    *(bytes<0>*)<sym> = t506;

    // 0x180639258: mov qword ptr [r15 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t507;
    *(uint8_t*)0x7fff001fef0e = t508;
    *(uint8_t*)0x7fff001fef0d = t509;
    *(uint8_t*)0x7fff001fef0c = t510;
    *(uint8_t*)0x7fff001fef0b = t511;
    *(uint8_t*)0x7fff001fef0a = t512;
    *(uint8_t*)0x7fff001fef09 = t513;
    *(uint64_t*)0x7fff001fef08 = v6365;

    // 0x18063928f: mov qword ptr [r15 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t514;
    *(uint8_t*)0x7fff001fef7e = t515;
    *(uint8_t*)0x7fff001fef7d = t516;
    *(uint8_t*)0x7fff001fef7c = t517;
    *(uint8_t*)0x7fff001fef7b = t518;
    *(uint8_t*)0x7fff001fef7a = t519;
    *(uint8_t*)0x7fff001fef79 = t520;
    *(uint64_t*)0x7fff001fef78 = v6443;

    // 0x1806392c8: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t521;
    *(uint8_t*)0x7fff001fefb6 = t522;
    *(uint8_t*)0x7fff001fefb5 = t523;
    *(uint8_t*)0x7fff001fefb4 = t524;
    *(uint8_t*)0x7fff001fefb3 = t525;
    *(uint8_t*)0x7fff001fefb2 = t526;
    *(uint8_t*)0x7fff001fefb1 = t527;
    *(uint64_t*)0x7fff001fefb0 = v6509;

    // 0x18063930f: mov qword ptr [r15 + 0x178], r13
    *(uint8_t*)0x7fff001fefbf = t528;
    *(uint8_t*)0x7fff001fefbe = t529;
    *(uint8_t*)0x7fff001fefbd = t530;
    *(uint8_t*)0x7fff001fefbc = t531;
    *(uint8_t*)0x7fff001fefbb = t532;
    *(uint8_t*)0x7fff001fefba = t533;
    *(uint8_t*)0x7fff001fefb9 = t534;
    *(uint64_t*)0x7fff001fefb8 = v6637;

    // 0x180639320: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6656;

    // 0x180639361: mov qword ptr [r15 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6717;

    // 0x1803a55d6: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x55;
    *(uint64_t*)0x7fff001fee38 = 0x1803a55db;

    // 0x1803a55e3: call 0x180185c19
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x55;
    *(uint64_t*)0x7fff001feff8 = 0x1803a55e8;

    // 0x180185c19: push r15
    *(uint8_t*)0x7fff001feff7 = t535;
    *(uint8_t*)0x7fff001feff6 = t536;
    *(uint8_t*)0x7fff001feff5 = t537;
    *(uint8_t*)0x7fff001feff4 = t538;
    *(uint8_t*)0x7fff001feff3 = t539;
    *(uint8_t*)0x7fff001feff2 = t540;
    *(uint8_t*)0x7fff001feff1 = t541;
    *(uint64_t*)0x7fff001feff0 = v6974;

    // 0x180185c1b: push r14
    *(uint8_t*)0x7fff001fefef = t542;
    *(uint8_t*)0x7fff001fefee = t543;
    *(uint8_t*)0x7fff001fefed = t544;
    *(uint8_t*)0x7fff001fefec = t545;
    *(uint8_t*)0x7fff001fefeb = t546;
    *(uint8_t*)0x7fff001fefea = t547;
    *(uint8_t*)0x7fff001fefe9 = t548;
    *(uint64_t*)0x7fff001fefe8 = v6978;

    // 0x180185c1d: push r13
    *(uint8_t*)0x7fff001fefe7 = t549;
    *(uint8_t*)0x7fff001fefe6 = t550;
    *(uint8_t*)0x7fff001fefe5 = t551;
    *(uint8_t*)0x7fff001fefe4 = t552;
    *(uint8_t*)0x7fff001fefe3 = t553;
    *(uint8_t*)0x7fff001fefe2 = t554;
    *(uint8_t*)0x7fff001fefe1 = t555;
    *(uint64_t*)0x7fff001fefe0 = v6998;

    // 0x180185c1f: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6988;

    // 0x180185c21: push rsi
    *(uint8_t*)0x7fff001fefd7 = t556;
    *(uint8_t*)0x7fff001fefd6 = t557;
    *(uint8_t*)0x7fff001fefd5 = t558;
    *(uint8_t*)0x7fff001fefd4 = t559;
    *(uint8_t*)0x7fff001fefd3 = t560;
    *(uint8_t*)0x7fff001fefd2 = t561;
    *(uint8_t*)0x7fff001fefd1 = t562;
    *(uint64_t*)0x7fff001fefd0 = v6994;

    // 0x180185c22: push rdi
    *(uint8_t*)0x7fff001fefcf = t563;
    *(uint8_t*)0x7fff001fefce = t564;
    *(uint8_t*)0x7fff001fefcd = t565;
    *(uint8_t*)0x7fff001fefcc = t566;
    *(uint8_t*)0x7fff001fefcb = t567;
    *(uint8_t*)0x7fff001fefca = t568;
    *(uint8_t*)0x7fff001fefc9 = t569;
    *(uint64_t*)0x7fff001fefc8 = v6952;

    // 0x180185c23: push rbp
    *(uint8_t*)0x7fff001fefc7 = t570;
    *(uint8_t*)0x7fff001fefc6 = t571;
    *(uint8_t*)0x7fff001fefc5 = t572;
    *(uint8_t*)0x7fff001fefc4 = t573;
    *(uint8_t*)0x7fff001fefc3 = t574;
    *(uint8_t*)0x7fff001fefc2 = t575;
    *(uint8_t*)0x7fff001fefc1 = t576;
    *(uint64_t*)0x7fff001fefc0 = v7008;

    // 0x180185c24: push rbx
    *(uint8_t*)0x7fff001fefbf = t577;
    *(uint8_t*)0x7fff001fefbe = t578;
    *(uint8_t*)0x7fff001fefbd = t579;
    *(uint8_t*)0x7fff001fefbc = t580;
    *(uint8_t*)0x7fff001fefbb = t581;
    *(uint8_t*)0x7fff001fefba = t582;
    *(uint8_t*)0x7fff001fefb9 = t583;
    *(uint64_t*)0x7fff001fefb8 = v6986;

    // 0x180185cb5: test r8, r8
    *(bytes<0>*)<sym> = v7136;

    // 0x180185cb8: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = t584;
    *(uint8_t*)0x7fff001fef9e = t585;
    *(uint8_t*)0x7fff001fef9d = t586;
    *(uint8_t*)0x7fff001fef9c = t587;
    *(uint8_t*)0x7fff001fef9b = t588;
    *(uint8_t*)0x7fff001fef9a = t589;
    *(uint8_t*)0x7fff001fef99 = t590;
    *(uint64_t*)0x7fff001fef98 = v7136;

    // 0x180185eb2: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x18;
    *(uint8_t*)0x7fff001fef69 = 0x5e;
    *(uint64_t*)0x7fff001fef68 = 0x180185eb4;

    // 0x824bc9984b3e2d5b: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t591;
    *(uint8_t*)0x824bc9984b3e2d5b = t591;

    // 0x824bc9984b3e2d5d: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t592;
    *(uint8_t*)0x824bc9984b3e2d5b = t592;

    // 0x824bc9984b3e2d5f: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t593;
    *(uint8_t*)0x824bc9984b3e2d5b = t593;

    // 0x824bc9984b3e2d61: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t594;
    *(uint8_t*)0x824bc9984b3e2d5b = t594;

    // 0x824bc9984b3e2d63: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t595;
    *(uint8_t*)0x824bc9984b3e2d5b = t595;

    // 0x824bc9984b3e2d65: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t596;
    *(uint8_t*)0x824bc9984b3e2d5b = t596;

    // 0x824bc9984b3e2d67: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t597;
    *(uint8_t*)0x824bc9984b3e2d5b = t597;

    // 0x824bc9984b3e2d69: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t598;
    *(uint8_t*)0x824bc9984b3e2d5b = t598;

    // 0x824bc9984b3e2d6b: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t599;
    *(uint8_t*)0x824bc9984b3e2d5b = t599;

    // 0x824bc9984b3e2d6d: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t600;
    *(uint8_t*)0x824bc9984b3e2d5b = t600;

    // 0x824bc9984b3e2d6f: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t601;
    *(uint8_t*)0x824bc9984b3e2d5b = t601;

    // 0x824bc9984b3e2d71: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t602;
    *(uint8_t*)0x824bc9984b3e2d5b = t602;

    // 0x824bc9984b3e2d73: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t603;
    *(uint8_t*)0x824bc9984b3e2d5b = t603;

    // 0x824bc9984b3e2d75: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t604;
    *(uint8_t*)0x824bc9984b3e2d5b = t604;

    // 0x824bc9984b3e2d77: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t605;
    *(uint8_t*)0x824bc9984b3e2d5b = t605;

    // 0x824bc9984b3e2d79: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t606;
    *(uint8_t*)0x824bc9984b3e2d5b = t606;

    // 0x824bc9984b3e2d7b: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t607;
    *(uint8_t*)0x824bc9984b3e2d5b = t607;

    // 0x824bc9984b3e2d7d: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t608;
    *(uint8_t*)0x824bc9984b3e2d5b = t608;

    // 0x824bc9984b3e2d7f: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t609;
    *(uint8_t*)0x824bc9984b3e2d5b = t609;

    // 0x824bc9984b3e2d81: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t610;
    *(uint8_t*)0x824bc9984b3e2d5b = t610;

    // 0x824bc9984b3e2d83: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t611;
    *(uint8_t*)0x824bc9984b3e2d5b = t611;

    // 0x824bc9984b3e2d85: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t612;
    *(uint8_t*)0x824bc9984b3e2d5b = t612;

    // 0x824bc9984b3e2d87: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t613;
    *(uint8_t*)0x824bc9984b3e2d5b = t613;

    // 0x824bc9984b3e2d89: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t614;
    *(uint8_t*)0x824bc9984b3e2d5b = t614;

    // 0x824bc9984b3e2d8b: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t615;
    *(uint8_t*)0x824bc9984b3e2d5b = t615;

    // 0x824bc9984b3e2d8d: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t616;
    *(uint8_t*)0x824bc9984b3e2d5b = t616;

    // 0x824bc9984b3e2d8f: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t617;
    *(uint8_t*)0x824bc9984b3e2d5b = t617;

    // 0x824bc9984b3e2d91: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t618;
    *(uint8_t*)0x824bc9984b3e2d5b = t618;

    // 0x824bc9984b3e2d93: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t619;
    *(uint8_t*)0x824bc9984b3e2d5b = t619;

    // 0x824bc9984b3e2d95: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t620;
    *(uint8_t*)0x824bc9984b3e2d5b = t620;

    // 0x824bc9984b3e2d97: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t621;
    *(uint8_t*)0x824bc9984b3e2d5b = t621;

    // 0x824bc9984b3e2d99: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t622;
    *(uint8_t*)0x824bc9984b3e2d5b = t622;

    // 0x824bc9984b3e2d9b: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t623;
    *(uint8_t*)0x824bc9984b3e2d5b = t623;

    // 0x824bc9984b3e2d9d: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t624;
    *(uint8_t*)0x824bc9984b3e2d5b = t624;

    // 0x824bc9984b3e2d9f: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t625;
    *(uint8_t*)0x824bc9984b3e2d5b = t625;

    // 0x824bc9984b3e2da1: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t626;
    *(uint8_t*)0x824bc9984b3e2d5b = t626;

    // 0x824bc9984b3e2da3: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t627;
    *(uint8_t*)0x824bc9984b3e2d5b = t627;

    // 0x824bc9984b3e2da5: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t628;
    *(uint8_t*)0x824bc9984b3e2d5b = t628;

    // 0x824bc9984b3e2da7: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t629;
    *(uint8_t*)0x824bc9984b3e2d5b = t629;

    // 0x824bc9984b3e2da9: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t630;
    *(uint8_t*)0x824bc9984b3e2d5b = t630;

    // 0x824bc9984b3e2dab: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t631;
    *(uint8_t*)0x824bc9984b3e2d5b = t631;

    // 0x824bc9984b3e2dad: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t632;
    *(uint8_t*)0x824bc9984b3e2d5b = t632;

    // 0x824bc9984b3e2daf: add byte ptr [rax], al
    *(uint8_t*)0x824bc9984b3e2d5b = t633;
    *(uint8_t*)0x824bc9984b3e2d5b = t633;
```
