# Devirtualized pseudocode — chain bdll_1803dbbf1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803dbbf1` |
| seed | `0x93852abfd467e9da` |
| insns_emulated | `779` |
| expected_insns | `687` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 685 |
| raw mem_writes | 1034 |
| stmts after lifting | 1719 |
| constant-only writes before fold | 945 |
| constant-only writes after fold  | 945 |
| byte-stores coalesced | 98 |
| stmts killed by DCE | 410 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.03 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v3616 ^ v3614)
    t2 = (v3620 * v3614)
    t3 = (v3631 >> 0x3c)
    t4 = (v3640 >> 0x20)
    t5 = (v3642 >> (zext<64>(extract<7:0>(v3633)) & 0x3f))
    t6 = (v3658 ^ v3656)
    t7 = (v3660 * v3656)
    t8 = (v3671 >> 0x3c)
    t9 = (v3680 >> 0x20)
   t10 = (v3682 >> (zext<64>(extract<7:0>(v3673)) & 0x3f))
   t11 = (v3649 ^ v3627)
   t12 = (v3696 * v3614)
   t13 = (v3689 ^ v3667)
   t14 = (v3707 * v3656)
   t15 = (v3703 ^ v3714)
   t16 = (v3725 ^ v3718)
   t17 = (v3736 ^ v3734)
   t18 = (v3738 * v3734)
   t19 = (v3749 >> 0x3c)
   t20 = (v3758 >> 0x20)
   t21 = (v3760 >> (zext<64>(extract<7:0>(v3751)) & 0x3f))
   t22 = (v3767 ^ v3745)
   t23 = (v3774 * v3734)
   t24 = (v3781 ^ v3714)
   t25 = (v3792 ^ v3785)
   t26 = (v3803 ^ v3801)
   t27 = (v3818 * v3801)
   t28 = (v3829 >> 0x3c)
   t29 = (v3838 >> 0x20)
   t30 = (v3840 >> (zext<64>(extract<7:0>(v3831)) & 0x3f))
   t31 = (v3794 | v3727)
   t32 = (v3847 ^ v3825)
   t33 = (v3861 * v3801)
   t34 = (v3868 ^ v3714)
   t35 = (v3879 ^ v3872)
   t36 = (v3881 | v3854)
   t37 = concat(0x0, ((v3938 == 1) ? 0x1 : 0x0))
   t38 = (v3948 ^ v3946)
   t39 = (v3950 * v3946)
   t40 = (v3961 >> 0x3c)
   t41 = (v3970 >> 0x20)
   t42 = (v3972 >> (zext<64>(extract<7:0>(v3963)) & 0x3f))
   t43 = (v3979 ^ v3957)
   t44 = (v3986 * v3946)
   t45 = (v3993 ^ v3714)
   t46 = (v4017 - v3924)
   t47 = (v4044 + v4036)
   t48 = zext<?>(v4054)
   t49 = (v4046 * v4055)
   t50 = (v3924 + v4073)
   t51 = (v4141 - v4139)
   t52 = (v4139 + v4151)
   t53 = (v4167 ^ v4165)
   t54 = (v4169 * v4165)
   t55 = (v4180 >> 0x3c)
   t56 = (v4189 >> 0x20)
   t57 = (v4191 >> (zext<64>(extract<7:0>(v4182)) & 0x3f))
   t58 = (v4205 - v4155)
   t59 = (v4198 ^ v4176)
   t60 = (v4215 * v4165)
   t61 = (v4228 ^ v4226)
   t62 = (v4230 * v4226)
   t63 = (v4241 >> 0x3c)
   t64 = (v4250 >> 0x20)
   t65 = (v4252 >> (zext<64>(extract<7:0>(v4243)) & 0x3f))
   t66 = (v4259 ^ v4237)
   t67 = (v4266 * v4226)
   t68 = (v4273 ^ v4222)
   t69 = (v4284 ^ v4277)
   t70 = (v4295 ^ v4293)
   t71 = (v4297 * v4293)
   t72 = (v4308 >> 0x3c)
   t73 = (v4317 >> 0x20)
   t74 = (v4319 >> (zext<64>(extract<7:0>(v4310)) & 0x3f))
   t75 = (v4326 ^ v4304)
   t76 = (v4333 * v4293)
   t77 = (v4340 ^ v4222)
   t78 = (v4353 ^ v4351)
   t79 = (v4355 * v4351)
   t80 = (v4366 >> 0x3c)
   t81 = (v4375 >> 0x20)
   t82 = (v4377 >> (zext<64>(extract<7:0>(v4368)) & 0x3f))
   t83 = (v4391 ^ v4344)
   t84 = (v4393 | v4286)
   t85 = (v4384 ^ v4362)
   t86 = (v4407 * v4351)
   t87 = (v4414 ^ v4222)
   t88 = (v4425 ^ v4418)
   t89 = (v4427 | v4400)
   t90 = concat(0x0, ((v4504 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v4632)
   t92 = (v4642 * v4532)
   t93 = (v4644 + v4163)
   t94 = (v4163 ^ v4656)
   t95 = (v4658 * v4656)
   t96 = (v4669 >> 0x3c)
   t97 = (v4678 >> 0x20)
   t98 = (v4680 >> (zext<64>(extract<7:0>(v4671)) & 0x3f))
   t99 = (v4687 ^ v4665)
  t100 = (v4694 * v4656)
  t101 = (v4701 ^ v4222)
  t102 = (v4714 - v3924)
  t103 = (v4722 - v4073)
  t104 = (v4730 - v4151)
  t105 = (v4738 - v4495)
  t106 = (v4754 + v4746)
  t107 = (v4764 + v4126)
  t108 = (v4772 + v4151)
  t109 = (v4780 + v4495)
  t110 = (v4796 + v4788)
  t111 = (v4756 * v4633)
  t112 = (v4798 + v4817)
  t113 = (v4844 * v4532)
  t114 = (v4877 | v4113)
  t115 = (v4886 * v4532)
  t116 = (v4897 * v4899)
  t117 = (v4901 + v4846)
  t118 = (v4893 * v4842)
  t119 = (v4532 * v4899)
  t120 = (v4648 + v4913)
  t121 = (v4917 + v4913)
  t122 = (v4905 + v4939)
  t123 = (v4929 - v4939)
  t124 = (v4951 * v4633)
  t125 = (v4959 + v4943)
  t126 = (v5004 - v4997)
  t127 = (v5006 + v5014)
  t128 = (v5039 | v4879)
  t129 = (v5046 * v5016)
  t130 = (v4562 - v5053)
  t131 = (v5057 - v4997)
  t132 = (v5065 + v5014)
  t133 = (v5016 - v5081)
  t134 = (v5085 - v5053)
  t135 = (v5053 + v4997)
  t136 = (v5103 + v5081)
  t137 = (v5119 + v5111)
  t138 = (v5101 * v5129)
  t139 = (v5121 + v5131)
  t140 = (v5154 - v5156)
  t141 = (v5166 + v5156)
  t142 = (v5178 * v5170)
  t143 = (v5184 * v5170)
  t144 = (v5180 - v4534)
  t145 = (v4534 + v5198)
  t146 = (v5186 - v5202)
  t147 = (v5210 * v4879)
  t148 = -(v5202)
  t149 = (v5202 + v5218)
  t150 = (v5224 - v5218)
  t151 = (v5218 + v5198)
  t152 = (v5232 + v5256)
  t153 = (v5248 + v5256)
  t154 = -(v5268)
  t155 = (v5276 * v5129)
  t156 = (v5284 + v5260)
  t157 = (v5315 & v5311)
  t158 = (v5326 & v5311)
  t159 = (v5344 >> 0x22)
  t160 = zext<?>(v5363)
  t161 = (v5364 << 0x22)
  t162 = (v5372 | v5328)
  t163 = (v5386 * v5379)
  t164 = (v5392 * v5379)
  t165 = (v5394 + v5346)
  t166 = (v5464 | v5288)
  t167 = (v5471 | v5222)
  t168 = (v5398 * v5498)
  t169 = (v5505 + v5388)
  t170 = (v5552 - v5544)
  t171 = (v5562 + v5554)
  t172 = (v5564 * v4055)
  t173 = (v5572 + v5544)
  t174 = (v5584 - v5576)
  t175 = (v4705 - v5576)
  t176 = (v5598 - v5594)
  t177 = (v5614 + v5606)
  t178 = (v5656 * v5478)
  t179 = (v5646 - v5664)
  t180 = (v5676 + v5668)
  t181 = (v5668 - v5688)
  t182 = (v5700 + v5692)
  t183 = (v5616 * v5288)
  t184 = (v5702 * v5288)
  t185 = (v5288 | v5686)
  t186 = concat(extract<63:8>(v5692), ((v3938 == 0) ? 0x1 : 0x0))
  t187 = concat(extract<63:8>(v5692), (((v3938 == 0) ? 0x1 : 0x0) & 0x76))
  t188 = zext<?>(v5780)
  t189 = (v5781 | v5743)
  t190 = (v5790 * v5783)
  t191 = (v5796 + v5792)
  t192 = (v5798 * v2831)
  t193 = (v5832 - v5825)
  t194 = (v5842 + v5834)
  t195 = (v5728 * v5844)
  t196 = (v5858 + v5852)
  t197 = (v5498 * v3012)
  t198 = (v5889 + v5885)
  t199 = (v5576 + v4519)
  t200 = (v6027 + v5594)
  t201 = (v6043 + v6035)
  t202 = (v6045 + v5735)
  t203 = (v6094 + v5664)
  t204 = (v6102 + v5688)
  t205 = (v6110 + v5739)
  t206 = (v6126 + v6118)
  t207 = (v6128 + v4821)
  t208 = (v6292 * v6290)
  t209 = (v6298 >> 0x20)
  t210 = (v6307 >> 0x3c)
  t211 = (v6300 >> (zext<64>(extract<7:0>(v6309)) & 0x3f))
  t212 = (v6316 ^ v6294)
  t213 = (v6323 * v6290)
  t214 = (v6330 ^ v6288)
  t215 = (v6341 * v6334)
  t216 = (v6347 ^ v6343)
  t217 = (v6334 * v6364)
  t218 = (v6370 ^ v6366)
  t219 = (v6389 * v6286)
  t220 = extract<127:64>((zext<?>(v6389) * zext<?>(v6286)))
  t221 = extract<63:0>(bvudiv(concat(v6392, v6391), zext<?>(v6178)))
  t222 = extract<63:0>(bvurem(concat(v6392, v6391), zext<?>(v6178)))
  t223 = extract<63:56>(v2059)
  t224 = extract<55:48>(v2059)
  t225 = extract<47:40>(v2059)
  t226 = extract<39:32>(v2059)
  t227 = extract<31:24>(v2059)
  t228 = extract<23:16>(v2059)
  t229 = extract<15:8>(v2059)
  t230 = extract<63:56>(v2050)
  t231 = extract<55:48>(v2050)
  t232 = extract<47:40>(v2050)
  t233 = extract<39:32>(v2050)
  t234 = extract<31:24>(v2050)
  t235 = extract<23:16>(v2050)
  t236 = extract<15:8>(v2050)
  t237 = extract<63:56>(v2056)
  t238 = extract<55:48>(v2056)
  t239 = extract<47:40>(v2056)
  t240 = extract<39:32>(v2056)
  t241 = extract<31:24>(v2056)
  t242 = extract<23:16>(v2056)
  t243 = extract<15:8>(v2056)
  t244 = extract<63:56>(v2048)
  t245 = extract<55:48>(v2048)
  t246 = extract<47:40>(v2048)
  t247 = extract<39:32>(v2048)
  t248 = extract<31:24>(v2048)
  t249 = extract<23:16>(v2048)
  t250 = extract<15:8>(v2048)
  t251 = extract<63:56>(v2049)
  t252 = extract<55:48>(v2049)
  t253 = extract<47:40>(v2049)
  t254 = extract<39:32>(v2049)
  t255 = extract<31:24>(v2049)
  t256 = extract<23:16>(v2049)
  t257 = extract<15:8>(v2049)
  t258 = extract<63:56>(v2055)
  t259 = extract<55:48>(v2055)
  t260 = extract<47:40>(v2055)
  t261 = extract<39:32>(v2055)
  t262 = extract<31:24>(v2055)
  t263 = extract<23:16>(v2055)
  t264 = extract<15:8>(v2055)
  t265 = extract<63:56>(v2054)
  t266 = extract<55:48>(v2054)
  t267 = extract<47:40>(v2054)
  t268 = extract<39:32>(v2054)
  t269 = extract<31:24>(v2054)
  t270 = extract<23:16>(v2054)
  t271 = extract<15:8>(v2054)
  t272 = extract<63:56>(v2051)
  t273 = extract<55:48>(v2051)
  t274 = extract<47:40>(v2051)
  t275 = extract<39:32>(v2051)
  t276 = extract<31:24>(v2051)
  t277 = extract<23:16>(v2051)
  t278 = extract<15:8>(v2051)
  t279 = extract<63:56>(v2247)
  t280 = extract<55:48>(v2247)
  t281 = extract<47:40>(v2247)
  t282 = extract<39:32>(v2247)
  t283 = extract<31:24>(v2247)
  t284 = extract<23:16>(v2247)
  t285 = extract<15:8>(v2247)
  t286 = extract<63:56>(v2058)
  t287 = extract<55:48>(v2058)
  t288 = extract<47:40>(v2058)
  t289 = extract<39:32>(v2058)
  t290 = extract<31:24>(v2058)
  t291 = extract<23:16>(v2058)
  t292 = extract<15:8>(v2058)
  t293 = extract<63:56>(v2053)
  t294 = extract<55:48>(v2053)
  t295 = extract<47:40>(v2053)
  t296 = extract<39:32>(v2053)
  t297 = extract<31:24>(v2053)
  t298 = extract<23:16>(v2053)
  t299 = extract<15:8>(v2053)
  t300 = extract<63:56>(v2057)
  t301 = extract<55:48>(v2057)
  t302 = extract<47:40>(v2057)
  t303 = extract<39:32>(v2057)
  t304 = extract<31:24>(v2057)
  t305 = extract<23:16>(v2057)
  t306 = extract<15:8>(v2057)
  t307 = extract<63:56>(v3618)
  t308 = extract<55:48>(v3618)
  t309 = extract<47:40>(v3618)
  t310 = extract<39:32>(v3618)
  t311 = extract<31:24>(v3618)
  t312 = extract<23:16>(v3618)
  t313 = extract<15:8>(v3618)
  t314 = ((v3938 == 0) ? 0x1 : 0x0)
  t315 = extract<63:56>(v3997)
  t316 = extract<55:48>(v3997)
  t317 = extract<47:40>(v3997)
  t318 = extract<39:32>(v3997)
  t319 = extract<31:24>(v3997)
  t320 = extract<23:16>(v3997)
  t321 = extract<15:8>(v3997)
  t322 = (extract<31:0>(v3940) & 0x1)
  t323 = extract<63:56>(v4055)
  t324 = extract<55:48>(v4055)
  t325 = extract<47:40>(v4055)
  t326 = extract<39:32>(v4055)
  t327 = extract<31:24>(v4054)
  t328 = extract<23:16>(v4054)
  t329 = extract<15:8>(v4054)
  t330 = extract<63:56>(v4073)
  t331 = extract<55:48>(v4073)
  t332 = extract<47:40>(v4073)
  t333 = extract<39:32>(v4073)
  t334 = extract<31:24>(v4073)
  t335 = extract<23:16>(v4073)
  t336 = extract<15:8>(v4073)
  t337 = extract<63:56>(v4126)
  t338 = extract<55:48>(v4126)
  t339 = extract<47:40>(v4126)
  t340 = extract<39:32>(v4126)
  t341 = extract<31:24>(v4126)
  t342 = extract<23:16>(v4126)
  t343 = extract<15:8>(v4126)
  t344 = extract<63:56>(v4536)
  t345 = extract<55:48>(v4536)
  t346 = extract<47:40>(v4536)
  t347 = extract<39:32>(v4536)
  t348 = extract<31:24>(v4536)
  t349 = extract<23:16>(v4536)
  t350 = extract<15:8>(v4536)
  t351 = extract<63:56>(v4549)
  t352 = extract<55:48>(v4549)
  t353 = extract<47:40>(v4549)
  t354 = extract<39:32>(v4549)
  t355 = extract<31:24>(v4549)
  t356 = extract<23:16>(v4549)
  t357 = extract<15:8>(v4549)
  t358 = (extract<31:0>(v4630) & 0x1)
  t359 = extract<63:56>(v4633)
  t360 = extract<55:48>(v4633)
  t361 = extract<47:40>(v4633)
  t362 = extract<39:32>(v4633)
  t363 = extract<31:24>(v4632)
  t364 = extract<23:16>(v4632)
  t365 = extract<15:8>(v4632)
  t366 = extract<63:56>(v4821)
  t367 = extract<55:48>(v4821)
  t368 = extract<47:40>(v4821)
  t369 = extract<39:32>(v4821)
  t370 = extract<31:24>(v4821)
  t371 = extract<23:16>(v4821)
  t372 = extract<15:8>(v4821)
  t373 = extract<63:56>(v4829)
  t374 = extract<55:48>(v4829)
  t375 = extract<47:40>(v4829)
  t376 = extract<39:32>(v4829)
  t377 = extract<31:24>(v4829)
  t378 = extract<23:16>(v4829)
  t379 = extract<15:8>(v4829)
  t380 = extract<63:56>(v4963)
  t381 = extract<55:48>(v4963)
  t382 = extract<47:40>(v4963)
  t383 = extract<39:32>(v4963)
  t384 = extract<31:24>(v4963)
  t385 = extract<23:16>(v4963)
  t386 = extract<15:8>(v4963)
  t387 = extract<63:56>(v5135)
  t388 = extract<55:48>(v5135)
  t389 = extract<47:40>(v5135)
  t390 = extract<39:32>(v5135)
  t391 = extract<31:24>(v5135)
  t392 = extract<23:16>(v5135)
  t393 = extract<15:8>(v5135)
  t394 = extract<63:56>(v5290)
  t395 = extract<55:48>(v5290)
  t396 = extract<47:40>(v5290)
  t397 = extract<39:32>(v5290)
  t398 = extract<31:24>(v5290)
  t399 = extract<23:16>(v5290)
  t400 = extract<15:8>(v5290)
  t401 = extract<31:0>(v5348)
  t402 = extract<63:56>(v5222)
  t403 = extract<55:48>(v5222)
  t404 = extract<47:40>(v5222)
  t405 = extract<39:32>(v5222)
  t406 = extract<31:24>(v5222)
  t407 = extract<23:16>(v5222)
  t408 = extract<15:8>(v5222)
  t409 = extract<63:56>(v5509)
  t410 = extract<55:48>(v5509)
  t411 = extract<47:40>(v5509)
  t412 = extract<39:32>(v5509)
  t413 = extract<31:24>(v5509)
  t414 = extract<23:16>(v5509)
  t415 = extract<15:8>(v5509)
  t416 = (((v3938 == 0) ? 0x1 : 0x0) & 0x76)
  t417 = zext<?>(v5779)
  t418 = extract<63:56>(v5806)
  t419 = extract<55:48>(v5806)
  t420 = extract<47:40>(v5806)
  t421 = extract<39:32>(v5806)
  t422 = extract<31:24>(v5806)
  t423 = extract<23:16>(v5806)
  t424 = extract<15:8>(v5806)
  t425 = extract<63:56>(v5866)
  t426 = extract<55:48>(v5866)
  t427 = extract<47:40>(v5866)
  t428 = extract<39:32>(v5866)
  t429 = extract<31:24>(v5866)
  t430 = extract<23:16>(v5866)
  t431 = extract<15:8>(v5866)
  t432 = extract<63:56>(v5891)
  t433 = extract<55:48>(v5891)
  t434 = extract<47:40>(v5891)
  t435 = extract<39:32>(v5891)
  t436 = extract<31:24>(v5891)
  t437 = extract<23:16>(v5891)
  t438 = extract<15:8>(v5891)
  t439 = extract<63:56>(v6053)
  t440 = extract<55:48>(v6053)
  t441 = extract<47:40>(v6053)
  t442 = extract<39:32>(v6053)
  t443 = extract<31:24>(v6053)
  t444 = extract<23:16>(v6053)
  t445 = extract<15:8>(v6053)
  t446 = extract<63:56>(v6214)
  t447 = extract<55:48>(v6214)
  t448 = extract<47:40>(v6214)
  t449 = extract<39:32>(v6214)
  t450 = extract<31:24>(v6214)
  t451 = extract<23:16>(v6214)
  t452 = extract<15:8>(v6214)
  t453 = extract<63:56>(v6172)
  t454 = extract<55:48>(v6172)
  t455 = extract<47:40>(v6172)
  t456 = extract<39:32>(v6172)
  t457 = extract<31:24>(v6172)
  t458 = extract<23:16>(v6172)
  t459 = extract<15:8>(v6172)
  t460 = extract<63:56>(v6206)
  t461 = extract<55:48>(v6206)
  t462 = extract<47:40>(v6206)
  t463 = extract<39:32>(v6206)
  t464 = extract<31:24>(v6206)
  t465 = extract<23:16>(v6206)
  t466 = extract<15:8>(v6206)
  t467 = (v6200 & v6349)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18021bc45: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181074b5b: mov rbp, rsp
    rbp = v2809;

    // 0x181074b65: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x181074b6d: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x181074b75: mov r10, qword ptr [r12 + 0x1b0]
    r10 = v2770;

    // 0x181074b8c: mov rdi, rax
    rdi = v2833;

    // 0x181074b92: mov rax, rcx
    rax = v2850;

    // 0x181074bba: mov rbx, rax
    rbx = v2857;

    // 0x181074bfc: sub rcx, rdx
    rcx = v2974;

    // 0x181074bff: imul rcx, r13
    rcx = v2982;

    // 0x181074c06: add r9, rdx
    r9 = v2994;

    // 0x181074c4a: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x181074c7e: mov r15, rsi
    r15 = v3134;

    // 0x181074c9b: mov r9, rdi
    r9 = v2848;

    // 0x181074c9e: mov r8, rdi
    r8 = v2848;

    // 0x181074ca1: xor r8, rsi
    r8 = v3161;

    // 0x181074ca8: mov rcx, r8
    rcx = v3174;

    // 0x181074caf: mov rdi, r8
    rdi = v3174;

    // 0x181074cd7: mov r8, r9
    r8 = v3163;

    // 0x181074cda: mov r11, r9
    r11 = v3163;

    // 0x181074cdd: xor r8, rsi
    r8 = v3224;

    // 0x181074ce4: mov rcx, r8
    rcx = v3237;

    // 0x181074ceb: mov rdx, r8
    rdx = v3237;

    // 0x181074d09: mov r10, r11
    r10 = v3228;

    // 0x181074d0c: xor r10, r9
    r10 = v3284;

    // 0x181074d13: mov rcx, r10
    rcx = v3295;

    // 0x181074d1a: mov r8, r10
    r8 = v3295;

    // 0x181074d45: mov r9, r11
    r9 = v3228;

    // 0x181074d4c: xor r9, rdi
    r9 = v3352;

    // 0x181074d53: mov rcx, r9
    rcx = v3374;

    // 0x181074d5a: mov r10, r9
    r10 = v3374;

    // 0x181074d8c: imul r15, r14
    r15 = v3142;

    // 0x181074d94: imul rax, r14
    rax = v3205;

    // 0x181074daf: mov r9, r11
    r9 = v3228;

    // 0x181074db2: xor r9, r8
    r9 = v3496;

    // 0x181074db9: mov rcx, r9
    rcx = v3507;

    // 0x181074dc0: mov r10, r9
    r10 = v3507;

    // 0x181074dfd: sub r9, rsi
    r9 = v3590;

    // 0x181074e04: add r9, rsi
    r9 = v3586;

    // 0x181074e07: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x181074e16: mov r10, rcx
    r10 = v3612;

    // 0x181074e19: mov rax, rcx
    rax = v3612;

    // 0x181074e1c: xor r10, rsi
    r10 = t1;

    // 0x181074e1f: imul r10, rsi
    r10 = t2;

    // 0x181074e23: mov rcx, r10
    rcx = v3627;

    // 0x181074e26: shr rcx, 0x3c
    rcx = t3;

    // 0x181074e2a: mov r8, r10
    r8 = v3627;

    // 0x181074e2d: shr r8, 0x20
    r8 = t4;

    // 0x181074e31: shr r8, cl
    r8 = t5;

    // 0x181074e3e: mov rbx, rax
    rbx = v3618;

    // 0x181074e41: xor rbx, r11
    rbx = t6;

    // 0x181074e44: imul rbx, r11
    rbx = t7;

    // 0x181074e48: mov rcx, rbx
    rcx = v3667;

    // 0x181074e4b: shr rcx, 0x3c
    rcx = t8;

    // 0x181074e4f: mov rdx, rbx
    rdx = v3667;

    // 0x181074e52: shr rdx, 0x20
    rdx = t9;

    // 0x181074e56: shr rdx, cl
    rdx = t10;

    // 0x181074e59: xor r8, r10
    r8 = t11;

    // 0x181074e5c: imul r8, rsi
    r8 = t12;

    // 0x181074e60: xor rdx, rbx
    rdx = t13;

    // 0x181074e63: imul rdx, r11
    rdx = t14;

    // 0x181074e67: xor r8, rdx
    r8 = t15;

    // 0x181074e74: xor rsi, r8
    rsi = t16;

    // 0x181074e81: mov r10, rax
    r10 = v3618;

    // 0x181074e84: xor r10, r8
    r10 = t17;

    // 0x181074e87: imul r10, r8
    r10 = t18;

    // 0x181074e8b: mov rcx, r10
    rcx = v3745;

    // 0x181074e8e: shr rcx, 0x3c
    rcx = t19;

    // 0x181074e92: mov r11, r10
    r11 = v3745;

    // 0x181074e95: shr r11, 0x20
    r11 = t20;

    // 0x181074e99: shr r11, cl
    r11 = t21;

    // 0x181074e9c: xor r11, r10
    r11 = t22;

    // 0x181074e9f: imul r11, r8
    r11 = t23;

    // 0x181074ea3: xor r11, rdx
    r11 = t24;

    // 0x181074eb0: xor r8, r11
    r8 = t25;

    // 0x181074ebd: mov r11, rax
    r11 = v3618;

    // 0x181074ec0: mov r14, rax
    r14 = v3618;

    // 0x181074eca: xor r11, r10
    r11 = t26;

    // 0x181074ecd: imul r11, r10
    r11 = t27;

    // 0x181074ed1: mov rcx, r11
    rcx = v3825;

    // 0x181074ed4: shr rcx, 0x3c
    rcx = t28;

    // 0x181074ed8: mov rbx, r11
    rbx = v3825;

    // 0x181074edb: shr rbx, 0x20
    rbx = t29;

    // 0x181074edf: shr rbx, cl
    rbx = t30;

    // 0x181074ee2: or r8, rsi
    r8 = t31;

    // 0x181074ee5: xor rbx, r11
    rbx = t32;

    // 0x181074ee8: imul rbx, r10
    rbx = t33;

    // 0x181074eec: xor rbx, rdx
    rbx = t34;

    // 0x181074ef9: xor rcx, rbx
    rcx = t35;

    // 0x181074f0c: sub rsi, r9
    rsi = v3897;

    // 0x181074f16: imul rsi, rax
    rsi = v3899;

    // 0x181074f1a: mov rax, rsi
    rax = v3920;

    // 0x181074f20: or rcx, r8
    rcx = t36;

    // 0x181074f23: sete r10b
    r10 = t37;

    // 0x181074f35: mov r8, r14
    r8 = v3805;

    // 0x181074f38: xor r8, rsi
    r8 = t38;

    // 0x181074f3b: imul r8, rsi
    r8 = t39;

    // 0x181074f3f: mov rcx, r8
    rcx = v3957;

    // 0x181074f42: shr rcx, 0x3c
    rcx = t40;

    // 0x181074f46: mov r11, r8
    r11 = v3957;

    // 0x181074f49: shr r11, 0x20
    r11 = t41;

    // 0x181074f4d: shr r11, cl
    r11 = t42;

    // 0x181074f50: xor r11, r8
    r11 = t43;

    // 0x181074f53: imul r11, rsi
    r11 = t44;

    // 0x181074f57: xor r11, rdx
    r11 = t45;

    // 0x181074f61: mov rcx, r11
    rcx = v3997;

    // 0x181074f64: sub rcx, r9
    rcx = v4015;

    // 0x181074f6e: sub rcx, rax
    rcx = t46;

    // 0x181074f7b: add rdx, rcx
    rdx = t47;

    // 0x181074f7e: and r10d, r13d
    r10 = t48;

    // 0x181074f85: imul rdx, r10
    rdx = t49;

    // 0x181074fac: lea rsi, [rax + rdx]
    rsi = t50;

    // 0x181074fb7: lea rax, [r9 + rsi]
    rax = v4126;

    // 0x181074fc5: sub rbx, rax
    rbx = t51;

    // 0x181074fc8: imul rbx, rcx
    rbx = v4143;

    // 0x181074fcc: add rax, rbx
    rax = t52;

    // 0x181074fcf: mov r10, qword ptr [r12 + 0xb8]
    r10 = v2054;

    // 0x181074fe1: mov r8, r10
    r8 = v4163;

    // 0x181074fe4: xor r8, rsi
    r8 = t53;

    // 0x181074fe7: imul r8, rsi
    r8 = t54;

    // 0x181074feb: mov rcx, r8
    rcx = v4176;

    // 0x181074fee: shr rcx, 0x3c
    rcx = t55;

    // 0x181074ff2: mov rdx, r8
    rdx = v4176;

    // 0x181074ff5: shr rdx, 0x20
    rdx = t56;

    // 0x181074ff9: shr rdx, cl
    rdx = t57;

    // 0x181075006: sub rdi, rax
    rdi = t58;

    // 0x181075009: xor rdx, r8
    rdx = t59;

    // 0x18107500c: imul rdx, rsi
    rdx = t60;

    // 0x18107501a: mov rsi, r10
    rsi = v4163;

    // 0x18107501d: xor rsi, rax
    rsi = t61;

    // 0x181075020: imul rsi, rax
    rsi = t62;

    // 0x181075024: mov rcx, rsi
    rcx = v4237;

    // 0x181075027: shr rcx, 0x3c
    rcx = t63;

    // 0x18107502b: mov r8, rsi
    r8 = v4237;

    // 0x18107502e: shr r8, 0x20
    r8 = t64;

    // 0x181075032: shr r8, cl
    r8 = t65;

    // 0x181075035: xor r8, rsi
    r8 = t66;

    // 0x181075038: imul r8, rax
    r8 = t67;

    // 0x18107503c: xor r8, rdx
    r8 = t68;

    // 0x181075049: xor rax, r8
    rax = t69;

    // 0x181075056: mov r14, r10
    r14 = v4163;

    // 0x181075059: xor r14, r8
    r14 = t70;

    // 0x18107505c: imul r14, r8
    r14 = t71;

    // 0x181075060: mov rcx, r14
    rcx = v4304;

    // 0x181075063: shr rcx, 0x3c
    rcx = t72;

    // 0x181075067: mov rsi, r14
    rsi = v4304;

    // 0x18107506a: shr rsi, 0x20
    rsi = t73;

    // 0x18107506e: shr rsi, cl
    rsi = t74;

    // 0x181075071: xor rsi, r14
    rsi = t75;

    // 0x181075074: imul rsi, r8
    rsi = t76;

    // 0x181075078: xor rsi, rdx
    rsi = t77;

    // 0x181075085: mov r14, r10
    r14 = v4163;

    // 0x181075088: xor r14, r8
    r14 = t78;

    // 0x18107508b: imul r14, r8
    r14 = t79;

    // 0x18107508f: mov rcx, r14
    rcx = v4362;

    // 0x181075092: shr rcx, 0x3c
    rcx = t80;

    // 0x181075096: mov r15, r14
    r15 = v4362;

    // 0x181075099: shr r15, 0x20
    r15 = t81;

    // 0x18107509d: shr r15, cl
    r15 = t82;

    // 0x1810750aa: xor rcx, rsi
    rcx = t83;

    // 0x1810750ad: or rcx, rax
    rcx = t84;

    // 0x1810750b0: xor r15, r14
    r15 = t85;

    // 0x1810750b3: imul r15, r8
    r15 = t86;

    // 0x1810750b7: xor r15, rdx
    r15 = t87;

    // 0x1810750c4: xor rax, r15
    rax = t88;

    // 0x1810750d1: mov r13, qword ptr [rbp - 0x10]
    r13 = v2835;

    // 0x1810750e0: mov r11, qword ptr [rbp - 0x18]
    r11 = v3094;

    // 0x1810750f5: mov r15, rdi
    r15 = v4207;

    // 0x1810750f8: imul r15, rsi
    r15 = v4493;

    // 0x1810750fc: or rax, rcx
    rax = t89;

    // 0x1810750ff: mov rcx, r12
    rcx = v2673;

    // 0x181075106: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18107510e: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181075113: mov r12, qword ptr [r12 + 0x80]
    r12 = v2049;

    // 0x18107511b: mov rsi, qword ptr [rcx + 0xa0]
    rsi = v2055;

    // 0x181075129: mov rsi, qword ptr [rcx + 0xc8]
    rsi = v2051;

    // 0x181075137: mov r8, qword ptr [rcx + 0x138]
    r8 = v2053;

    // 0x18107513e: mov rsi, qword ptr [rcx + 0x198]
    rsi = v2729;

    // 0x18107514c: mov rsi, qword ptr [rcx + 0x1a0]
    rsi = v2742;

    // 0x181075164: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3031;

    // 0x181075173: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3228;

    // 0x18107517e: mov r14, qword ptr [rbp - 0x28]
    r14 = v3450;

    // 0x181075186: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3465;

    // 0x181075193: sete dil
    rdi = t90;

    // 0x181075197: and edi, r11d
    rdi = t91;

    // 0x1810751a8: imul r13, rax
    r13 = t92;

    // 0x1810751ac: add r13, r10
    r13 = t93;

    // 0x1810751b9: xor r10, rsi
    r10 = t94;

    // 0x1810751bc: imul r10, rsi
    r10 = t95;

    // 0x1810751c0: mov rcx, r10
    rcx = v4665;

    // 0x1810751c3: shr rcx, 0x3c
    rcx = t96;

    // 0x1810751c7: mov r11, r10
    r11 = v4665;

    // 0x1810751ca: shr r11, 0x20
    r11 = t97;

    // 0x1810751ce: shr r11, cl
    r11 = t98;

    // 0x1810751d1: xor r11, r10
    r11 = t99;

    // 0x1810751d4: imul r11, rsi
    r11 = t100;

    // 0x1810751d8: xor r11, rdx
    r11 = t101;

    // 0x1810751db: mov rcx, r11
    rcx = v4705;

    // 0x1810751de: sub rcx, r9
    rcx = v4712;

    // 0x1810751e1: sub rcx, qword ptr [rbp - 0xb0]
    rcx = t102;

    // 0x1810751e8: sub rcx, qword ptr [rbp - 0xb8]
    rcx = t103;

    // 0x1810751ef: sub rcx, rbx
    rcx = t104;

    // 0x1810751f2: sub rcx, r15
    rcx = t105;

    // 0x1810751ff: add rdx, rcx
    rdx = t106;

    // 0x181075202: add r9, qword ptr [rbp - 0x58]
    r9 = v4519;

    // 0x181075206: add r9, qword ptr [rbp - 0xc0]
    r9 = t107;

    // 0x18107520d: add r9, rbx
    r9 = t108;

    // 0x181075210: add r9, r15
    r9 = t109;

    // 0x18107521d: add rcx, r9
    rcx = t110;

    // 0x181075227: imul rdx, rdi
    rdx = t111;

    // 0x18107522b: add rcx, rdx
    rcx = t112;

    // 0x18107522e: mov rbx, rcx
    rbx = v4821;

    // 0x181075243: imul rsi, rax
    rsi = t113;

    // 0x181075254: or r9, qword ptr [rbp - 0x80]
    r9 = v2932;

    // 0x181075258: mov r15, qword ptr [rbp - 0x68]
    r15 = v4055;

    // 0x18107525c: or r15, qword ptr [rbp - 0x60]
    r15 = t114;

    // 0x181075260: or r9, r15
    r9 = v4879;

    // 0x181075263: imul r9, rax
    r9 = t115;

    // 0x181075267: mov r10, r9
    r10 = v4893;

    // 0x181075274: imul r10, rcx
    r10 = t116;

    // 0x181075278: add r10, rsi
    r10 = t117;

    // 0x18107527b: imul r9, rdx
    r9 = t118;

    // 0x18107527f: imul rax, rcx
    rax = t119;

    // 0x181075283: add r13, r9
    r13 = t120;

    // 0x181075286: add rax, r9
    rax = t121;

    // 0x181075289: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4480;

    // 0x181075290: imul r13, rcx
    r13 = v4921;

    // 0x181075294: add r10, r13
    r10 = t122;

    // 0x181075297: sub rax, r13
    rax = t123;

    // 0x18107529a: imul rax, rdi
    rax = t124;

    // 0x18107529e: add rax, r10
    rax = t125;

    // 0x1810752a1: mov r13, qword ptr [rbp - 0x40]
    r13 = v2673;

    // 0x1810752bb: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3618;

    // 0x1810752c2: sub rdi, rax
    rdi = t126;

    // 0x1810752cf: add rdi, rdx
    rdi = t127;

    // 0x1810752d2: mov r10, qword ptr [rbp - 0xd8]
    r10 = v2857;

    // 0x1810752e4: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3907;

    // 0x1810752eb: or rsi, r15
    rsi = t128;

    // 0x1810752ee: imul rsi, rdi
    rsi = t129;

    // 0x1810752f2: sub r8, rsi
    r8 = t130;

    // 0x1810752f5: sub r8, rax
    r8 = t131;

    // 0x1810752f8: add r8, rdx
    r8 = t132;

    // 0x1810752fb: imul r8, rcx
    r8 = v5073;

    // 0x1810752ff: sub rdi, r8
    rdi = t133;

    // 0x181075302: sub rdi, rsi
    rdi = t134;

    // 0x181075305: mov rdx, rdi
    rdx = v5093;

    // 0x181075308: add rsi, rax
    rsi = t135;

    // 0x18107530b: add rsi, r8
    rsi = t136;

    // 0x181075318: add rax, rsi
    rax = t137;

    // 0x18107531b: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4633;

    // 0x181075322: imul rdx, rdi
    rdx = t138;

    // 0x181075326: add rax, rdx
    rax = t139;

    // 0x18107532d: mov rsi, r12
    rsi = v4534;

    // 0x181075330: mov rax, qword ptr [rbp - 0xa8]
    rax = v4577;

    // 0x181075337: sub rsi, rax
    rsi = t140;

    // 0x18107533a: imul rsi, qword ptr [rbp - 0x50]
    rsi = v5158;

    // 0x18107533f: add rsi, rax
    rsi = t141;

    // 0x18107534c: imul rdx, rsi
    rdx = t142;

    // 0x18107535a: imul rax, rsi
    rax = t143;

    // 0x18107535e: sub rdx, r12
    rdx = t144;

    // 0x181075361: imul rdx, rbx
    rdx = v5190;

    // 0x181075365: add r12, rdx
    r12 = t145;

    // 0x181075368: sub rax, r12
    rax = t146;

    // 0x18107536b: imul rax, r15
    rax = t147;

    // 0x18107536f: mov r9, r15
    r9 = v4879;

    // 0x181075372: sub r14, r12
    r14 = t148;

    // 0x181075375: add r12, rax
    r12 = t149;

    // 0x181075378: sub r14, rax
    r14 = t150;

    // 0x18107537b: add rax, rdx
    rax = t151;

    // 0x18107537e: imul r14, rcx
    r14 = v5240;

    // 0x181075382: add r12, r14
    r12 = t152;

    // 0x181075385: add rax, r14
    rax = t153;

    // 0x181075388: neg rax
    rax = t154;

    // 0x18107538b: imul rax, rdi
    rax = t155;

    // 0x18107538f: mov r15, rdi
    r15 = v5129;

    // 0x181075392: add rax, r12
    rax = t156;

    // 0x18107539c: mov r12, r13
    r12 = v4971;

    // 0x1810753a9: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4536;

    // 0x1810753b0: mov rdx, rdi
    rdx = v5313;

    // 0x1810753b3: and rdx, rax
    rdx = t157;

    // 0x1810753b6: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4594;

    // 0x1810753bd: lea rsi, [r8 + rdi]
    rsi = v5313;

    // 0x1810753c1: and rsi, rax
    rsi = t158;

    // 0x1810753c8: mov r14, r8
    r14 = v5335;

    // 0x1810753cb: mov rax, rdi
    rax = v5313;

    // 0x1810753ce: mov r8, rdi
    r8 = v5313;

    // 0x1810753d1: shr rax, 0x22
    rax = t159;

    // 0x1810753d8: adc eax, r14d
    rax = t160;

    // 0x1810753db: shl rax, 0x22
    rax = t161;

    // 0x1810753df: or rax, rsi
    rax = t162;

    // 0x1810753ec: imul rdx, rax
    rdx = t163;

    // 0x1810753fa: imul rdi, rax
    rdi = t164;

    // 0x1810753fe: add rdi, r8
    rdi = t165;

    // 0x181075412: mov r14, r10
    r14 = v5024;

    // 0x181075423: mov rax, qword ptr [rbp - 0x70]
    rax = v3568;

    // 0x181075435: add r8, r13
    r8 = v5430;

    // 0x18107543c: mov r10, r8
    r10 = v5440;

    // 0x181075443: or r14, rbx
    r14 = v5037;

    // 0x181075449: or r14, r15
    r14 = t166;

    // 0x18107544c: mov r8, r9
    r8 = v5222;

    // 0x181075453: or r14, r9
    r14 = t167;

    // 0x181075456: or r14, rax
    r14 = v5491;

    // 0x181075459: imul rdi, r14
    rdi = t168;

    // 0x18107545d: add rdi, rdx
    rdi = t169;

    // 0x181075472: sub rdi, rsi
    rdi = v5528;

    // 0x181075475: imul rdi, rbx
    rdi = v5530;

    // 0x181075479: mov r9, rbx
    r9 = v5037;

    // 0x18107547c: add rdi, rsi
    rdi = v5538;

    // 0x18107547f: mov rax, qword ptr [rbp - 0xf0]
    rax = v3997;

    // 0x181075486: sub rax, rdi
    rax = t170;

    // 0x181075493: add rdx, rax
    rdx = t171;

    // 0x181075496: imul rdx, qword ptr [rbp - 0x68]
    rdx = t172;

    // 0x18107549b: add rdx, rdi
    rdx = t173;

    // 0x1810754a8: sub rdi, rdx
    rdi = t174;

    // 0x1810754ab: imul rdi, qword ptr [rbp - 0x60]
    rdi = v5586;

    // 0x1810754b0: sub r11, rdx
    r11 = t175;

    // 0x1810754b3: sub r11, rdi
    r11 = t176;

    // 0x1810754c0: add rbx, r11
    rbx = t177;

    // 0x1810754c3: sub r13, r10
    r13 = v5426;

    // 0x1810754d0: add rsi, r13
    rsi = v5632;

    // 0x1810754d3: imul rsi, r9
    rsi = v5634;

    // 0x1810754e7: imul r9, r8
    r9 = t178;

    // 0x1810754eb: sub r13, r9
    r13 = t179;

    // 0x1810754f8: add r10, r13
    r10 = t180;

    // 0x1810754fb: mov rax, rcx
    rax = v4937;

    // 0x1810754fe: imul r10, rcx
    r10 = v5678;

    // 0x181075502: sub r13, r10
    r13 = t181;

    // 0x18107550f: add r12, r13
    r12 = t182;

    // 0x181075512: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4850;

    // 0x181075521: or r11, r15
    r11 = v5288;

    // 0x181075524: imul rbx, r15
    rbx = t183;

    // 0x181075528: imul r12, r15
    r12 = t184;

    // 0x18107552c: or r15, rax
    r15 = t185;

    // 0x181075534: mov rax, qword ptr [rbp - 0x80]
    rax = v2932;

    // 0x18107553a: mov r13b, byte ptr [rbp - 2]
    r13 = t186;

    // 0x18107553e: or r13b, al
    r13 = t186;

    // 0x181075541: and r13b, cl
    r13 = t187;

    // 0x181075544: movzx r13d, r13b
    r13 = t188;

    // 0x181075548: or r13, r15
    r13 = t189;

    // 0x181075555: imul rax, r13
    rax = t190;

    // 0x181075563: add r13, rax
    r13 = t191;

    // 0x181075566: imul r13, qword ptr [rbp - 0xf8]
    r13 = t192;

    // 0x18107556e: mov r8, qword ptr [rbp - 0x40]
    r8 = v2673;

    // 0x181075587: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4549;

    // 0x18107558e: sub rcx, rax
    rcx = t193;

    // 0x18107559b: add r13, rcx
    r13 = t194;

    // 0x18107559e: imul r11, r13
    r11 = t195;

    // 0x1810755af: add r13, r11
    r13 = t196;

    // 0x1810755b9: imul r14, qword ptr [rbp - 0x100]
    r14 = t197;

    // 0x1810755cb: add rax, r14
    rax = t198;

    // 0x1810755d5: mov r13, qword ptr [rbp - 0x78]
    r13 = v3228;

    // 0x1810755d9: mov rax, r13
    rax = v5910;

    // 0x1810755dc: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4564;

    // 0x1810755e6: imul rax, qword ptr [rbp - 0x50]
    rax = v5916;

    // 0x1810755fc: sub r11, r13
    r11 = v5938;

    // 0x181075612: sub r14, r13
    r14 = v5956;

    // 0x181075615: sub r14, r11
    r14 = v5960;

    // 0x18107561d: add r14, r11
    r14 = v5950;

    // 0x181075620: add r13, r14
    r13 = v5980;

    // 0x18107562a: add r14, r13
    r14 = v5988;

    // 0x181075634: add rdx, qword ptr [rbp - 0x58]
    rdx = t199;

    // 0x181075638: add rdx, rdi
    rdx = t200;

    // 0x181075645: add rax, rdx
    rax = t201;

    // 0x181075648: add rax, rbx
    rax = t202;

    // 0x181075661: add rax, qword ptr [rbp - 0x88]
    rax = v3081;

    // 0x181075668: add rax, qword ptr [rbp - 0x20]
    rax = v6078;

    // 0x18107566f: add rax, r9
    rax = t203;

    // 0x181075672: add rax, r10
    rax = t204;

    // 0x181075675: add rax, r12
    rax = t205;

    // 0x181075682: add rcx, rax
    rcx = t206;

    // 0x181075685: add rcx, qword ptr [rbp - 0x30]
    rcx = t207;

    // 0x181075689: mov r12, r8
    r12 = v5810;

    // 0x181075693: pop rbp
    rbp = v2057;

    // 0x1803b69b0: mov rsp, r12
    rsp = v6144;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v4963;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5135;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5290;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5509;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5866;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v5891;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6008;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6188;

    // 0x18014a178: mov rax, rcx
    rax = v6186;

    // 0x18014a185: mov rsi, rcx
    rsi = v6186;

    // 0x18014a188: imul rsi, r11
    rsi = t208;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6294;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t209;

    // 0x18014a193: mov rcx, rsi
    rcx = v6294;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t210;

    // 0x18014a19a: shr rdx, cl
    rdx = t211;

    // 0x18014a19d: xor rdx, rsi
    rdx = t212;

    // 0x18014a1a0: imul rdx, r11
    rdx = t213;

    // 0x18014a1a4: xor rdx, rax
    rdx = t214;

    // 0x18014a1b1: imul rax, rdx
    rax = t215;

    // 0x18014a1bf: xor rcx, rax
    rcx = t216;

    // 0x18014a1d1: imul rdx, rax
    rdx = t217;

    // 0x18014a1df: xor rsi, rdx
    rsi = t218;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6349;

    // 0x18014a1ea: mov rax, r11
    rax = v6379;

    // 0x18014a1ed: mul r10
    rax = t219;
    rdx = t220;

    // 0x18014a1f0: div r8
    rax = t221;
    rdx = t222;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t223;
    *(uint8_t*)0x7fff001fee4e = t224;
    *(uint8_t*)0x7fff001fee4d = t225;
    *(uint8_t*)0x7fff001fee4c = t226;
    *(uint8_t*)0x7fff001fee4b = t227;
    *(uint8_t*)0x7fff001fee4a = t228;
    *(uint8_t*)0x7fff001fee49 = t229;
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
    *(uint8_t*)0x7fff001fee7f = t230;
    *(uint8_t*)0x7fff001fee7e = t231;
    *(uint8_t*)0x7fff001fee7d = t232;
    *(uint8_t*)0x7fff001fee7c = t233;
    *(uint8_t*)0x7fff001fee7b = t234;
    *(uint8_t*)0x7fff001fee7a = t235;
    *(uint8_t*)0x7fff001fee79 = t236;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t237;
    *(uint8_t*)0x7fff001fee26 = t238;
    *(uint8_t*)0x7fff001fee25 = t239;
    *(uint8_t*)0x7fff001fee24 = t240;
    *(uint8_t*)0x7fff001fee23 = t241;
    *(uint8_t*)0x7fff001fee22 = t242;
    *(uint8_t*)0x7fff001fee21 = t243;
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
    *(uint8_t*)0x7fff001feebf = t244;
    *(uint8_t*)0x7fff001feebe = t245;
    *(uint8_t*)0x7fff001feebd = t246;
    *(uint8_t*)0x7fff001feebc = t247;
    *(uint8_t*)0x7fff001feebb = t248;
    *(uint8_t*)0x7fff001feeba = t249;
    *(uint8_t*)0x7fff001feeb9 = t250;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t251;
    *(uint8_t*)0x7fff001feec6 = t252;
    *(uint8_t*)0x7fff001feec5 = t253;
    *(uint8_t*)0x7fff001feec4 = t254;
    *(uint8_t*)0x7fff001feec3 = t255;
    *(uint8_t*)0x7fff001feec2 = t256;
    *(uint8_t*)0x7fff001feec1 = t257;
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
    *(uint8_t*)0x7fff001feee7 = t258;
    *(uint8_t*)0x7fff001feee6 = t259;
    *(uint8_t*)0x7fff001feee5 = t260;
    *(uint8_t*)0x7fff001feee4 = t261;
    *(uint8_t*)0x7fff001feee3 = t262;
    *(uint8_t*)0x7fff001feee2 = t263;
    *(uint8_t*)0x7fff001feee1 = t264;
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
    *(uint8_t*)0x7fff001feeff = t265;
    *(uint8_t*)0x7fff001feefe = t266;
    *(uint8_t*)0x7fff001feefd = t267;
    *(uint8_t*)0x7fff001feefc = t268;
    *(uint8_t*)0x7fff001feefb = t269;
    *(uint8_t*)0x7fff001feefa = t270;
    *(uint8_t*)0x7fff001feef9 = t271;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t272;
    *(uint8_t*)0x7fff001fef0e = t273;
    *(uint8_t*)0x7fff001fef0d = t274;
    *(uint8_t*)0x7fff001fef0c = t275;
    *(uint8_t*)0x7fff001fef0b = t276;
    *(uint8_t*)0x7fff001fef0a = t277;
    *(uint8_t*)0x7fff001fef09 = t278;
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
    *(uint8_t*)0x7fff001fef37 = t279;
    *(uint8_t*)0x7fff001fef36 = t280;
    *(uint8_t*)0x7fff001fef35 = t281;
    *(uint8_t*)0x7fff001fef34 = t282;
    *(uint8_t*)0x7fff001fef33 = t283;
    *(uint8_t*)0x7fff001fef32 = t284;
    *(uint8_t*)0x7fff001fef31 = t285;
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
    *(uint8_t*)0x7fff001fef67 = t286;
    *(uint8_t*)0x7fff001fef66 = t287;
    *(uint8_t*)0x7fff001fef65 = t288;
    *(uint8_t*)0x7fff001fef64 = t289;
    *(uint8_t*)0x7fff001fef63 = t290;
    *(uint8_t*)0x7fff001fef62 = t291;
    *(uint8_t*)0x7fff001fef61 = t292;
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
    *(uint8_t*)0x7fff001fef7f = t293;
    *(uint8_t*)0x7fff001fef7e = t294;
    *(uint8_t*)0x7fff001fef7d = t295;
    *(uint8_t*)0x7fff001fef7c = t296;
    *(uint8_t*)0x7fff001fef7b = t297;
    *(uint8_t*)0x7fff001fef7a = t298;
    *(uint8_t*)0x7fff001fef79 = t299;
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
    *(uint8_t*)0x7fff001fefbf = t300;
    *(uint8_t*)0x7fff001fefbe = t301;
    *(uint8_t*)0x7fff001fefbd = t302;
    *(uint8_t*)0x7fff001fefbc = t303;
    *(uint8_t*)0x7fff001fefbb = t304;
    *(uint8_t*)0x7fff001fefba = t305;
    *(uint8_t*)0x7fff001fefb9 = t306;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803dbc08: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18021bc56: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18021bc64: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18021bc76: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x18021bc88: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x18021bc9d: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x181074b5a: push rbp
    *(uint8_t*)0x7fff001fee37 = t300;
    *(uint8_t*)0x7fff001fee36 = t301;
    *(uint8_t*)0x7fff001fee35 = t302;
    *(uint8_t*)0x7fff001fee34 = t303;
    *(uint8_t*)0x7fff001fee33 = t304;
    *(uint8_t*)0x7fff001fee32 = t305;
    *(uint8_t*)0x7fff001fee31 = t306;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181074ba2: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v2831;

    // 0x181074bbd: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2857;

    // 0x181074bd0: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7961edf82b2657cb;

    // 0x181074bd7: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2932;

    // 0x181074be8: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x7961edf82b2657cc;

    // 0x181074c1b: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x64;
    *(uint8_t*)0x7fff001fed36 = 0x9c;
    *(uint8_t*)0x7fff001fed35 = 0x2e;
    *(uint8_t*)0x7fff001fed34 = 0xa3;
    *(uint8_t*)0x7fff001fed33 = 0xef;
    *(uint8_t*)0x7fff001fed32 = 0x4c;
    *(uint8_t*)0x7fff001fed31 = 0x12;
    *(uint64_t*)0x7fff001fed30 = v3012;

    // 0x181074c25: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3031;

    // 0x181074c33: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4529df7263238289;

    // 0x181074c36: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x181074c47: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4529df726323828a;

    // 0x181074c4f: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x7f;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xb6;
    *(uint64_t*)0x7fff001feda8 = v3081;

    // 0x181074c6a: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0xfc;
    *(uint8_t*)0x7fff001fee26 = 0x33;
    *(uint8_t*)0x7fff001fee25 = 0xd5;
    *(uint8_t*)0x7fff001fee24 = 0xcb;
    *(uint8_t*)0x7fff001fee23 = 0x6e;
    *(uint8_t*)0x7fff001fee22 = 0x52;
    *(uint8_t*)0x7fff001fee21 = 0x3b;
    *(uint64_t*)0x7fff001fee20 = v2835;

    // 0x181074d48: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3228;

    // 0x181074d88: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3094;

    // 0x181074d90: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3450;

    // 0x181074d98: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3465;

    // 0x181074dde: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x41b9155f7801726f;

    // 0x181074deb: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3568;

    // 0x181074ec3: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t307;
    *(uint8_t*)0x7fff001fed96 = t308;
    *(uint8_t*)0x7fff001fed95 = t309;
    *(uint8_t*)0x7fff001fed94 = t310;
    *(uint8_t*)0x7fff001fed93 = t311;
    *(uint8_t*)0x7fff001fed92 = t312;
    *(uint8_t*)0x7fff001fed91 = t313;
    *(uint64_t*)0x7fff001fed90 = v3618;

    // 0x181074f12: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3907;

    // 0x181074f27: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t314;
    *(uint8_t*)0x7fff001fee2e = t314;

    // 0x181074f5a: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t315;
    *(uint8_t*)0x7fff001fed46 = t316;
    *(uint8_t*)0x7fff001fed45 = t317;
    *(uint8_t*)0x7fff001fed44 = t318;
    *(uint8_t*)0x7fff001fed43 = t319;
    *(uint8_t*)0x7fff001fed42 = t320;
    *(uint8_t*)0x7fff001fed41 = t321;
    *(uint64_t*)0x7fff001fed40 = v3997;

    // 0x181074f67: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x4;
    *(uint8_t*)0x7fff001fed86 = 0x83;
    *(uint8_t*)0x7fff001fed85 = 0xce;
    *(uint8_t*)0x7fff001fed84 = 0xd5;
    *(uint8_t*)0x7fff001fed83 = 0x6c;
    *(uint8_t*)0x7fff001fed82 = 0x5e;
    *(uint8_t*)0x7fff001fed81 = 0x7d;
    *(uint64_t*)0x7fff001fed80 = v3924;

    // 0x181074f7e: and r10d, r13d
    *(bytes<0>*)<sym> = t322;

    // 0x181074f81: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t323;
    *(uint8_t*)0x7fff001fedce = t324;
    *(uint8_t*)0x7fff001fedcd = t325;
    *(uint8_t*)0x7fff001fedcc = t326;
    *(uint8_t*)0x7fff001fedcb = t327;
    *(uint8_t*)0x7fff001fedca = t328;
    *(uint8_t*)0x7fff001fedc9 = t329;
    *(uint64_t*)0x7fff001fedc8 = v4055;

    // 0x181074f89: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t330;
    *(uint8_t*)0x7fff001fed7e = t331;
    *(uint8_t*)0x7fff001fed7d = t332;
    *(uint8_t*)0x7fff001fed7c = t333;
    *(uint8_t*)0x7fff001fed7b = t334;
    *(uint8_t*)0x7fff001fed7a = t335;
    *(uint8_t*)0x7fff001fed79 = t336;
    *(uint64_t*)0x7fff001fed78 = v4073;

    // 0x181074fa1: mov dword ptr [rbp - 0x34], ecx
    *(uint8_t*)0x7fff001fedff = 0x1;
    *(uint8_t*)0x7fff001fedfe = 0xdd;
    *(uint8_t*)0x7fff001fedfd = 0x29;
    *(uint8_t*)0x7fff001fedfc = 0x89;
    *(uint32_t*)0x7fff001fedfc = 0x1dd2989;

    // 0x181074fa8: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4113;

    // 0x181074fb0: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t337;
    *(uint8_t*)0x7fff001fed76 = t338;
    *(uint8_t*)0x7fff001fed75 = t339;
    *(uint8_t*)0x7fff001fed74 = t340;
    *(uint8_t*)0x7fff001fed73 = t341;
    *(uint8_t*)0x7fff001fed72 = t342;
    *(uint8_t*)0x7fff001fed71 = t343;
    *(uint64_t*)0x7fff001fed70 = v4126;

    // 0x1810750cd: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4436;

    // 0x1810750dc: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0xa0;

    // 0x1810750ee: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4480;

    // 0x181075102: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x18107510a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x8a;
    *(uint8_t*)0x7fff001fedde = 0x43;
    *(uint8_t*)0x7fff001feddd = 0x2c;
    *(uint8_t*)0x7fff001feddc = 0x4e;
    *(uint8_t*)0x7fff001feddb = 0xb;
    *(uint8_t*)0x7fff001fedda = 0x25;
    *(uint8_t*)0x7fff001fedd9 = 0x15;
    *(uint64_t*)0x7fff001fedd8 = v4519;

    // 0x181075122: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t344;
    *(uint8_t*)0x7fff001fed66 = t345;
    *(uint8_t*)0x7fff001fed65 = t346;
    *(uint8_t*)0x7fff001fed64 = t347;
    *(uint8_t*)0x7fff001fed63 = t348;
    *(uint8_t*)0x7fff001fed62 = t349;
    *(uint8_t*)0x7fff001fed61 = t350;
    *(uint64_t*)0x7fff001fed60 = v4536;

    // 0x181075130: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t351;
    *(uint8_t*)0x7fff001fed56 = t352;
    *(uint8_t*)0x7fff001fed55 = t353;
    *(uint8_t*)0x7fff001fed54 = t354;
    *(uint8_t*)0x7fff001fed53 = t355;
    *(uint8_t*)0x7fff001fed52 = t356;
    *(uint8_t*)0x7fff001fed51 = t357;
    *(uint64_t*)0x7fff001fed50 = v4549;

    // 0x181075145: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x81;
    *(uint8_t*)0x7fff001fed4e = 0x6d;
    *(uint8_t*)0x7fff001fed4d = 0xf9;
    *(uint8_t*)0x7fff001fed4c = 0x4e;
    *(uint8_t*)0x7fff001fed4b = 0xe6;
    *(uint8_t*)0x7fff001fed4a = 0x7;
    *(uint8_t*)0x7fff001fed49 = 0x4f;
    *(uint64_t*)0x7fff001fed48 = v4564;

    // 0x181075153: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x85;
    *(uint8_t*)0x7fff001fed8e = 0x8b;
    *(uint8_t*)0x7fff001fed8d = 0x2a;
    *(uint8_t*)0x7fff001fed8c = 0x23;
    *(uint8_t*)0x7fff001fed8b = 0x3d;
    *(uint8_t*)0x7fff001fed8a = 0xd2;
    *(uint8_t*)0x7fff001fed89 = 0x4b;
    *(uint64_t*)0x7fff001fed88 = v4577;

    // 0x18107516c: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4594;

    // 0x181075182: mov qword ptr [r14 + rsi], rcx
    *(uint8_t*)0x18031fd0f = 0x0;
    *(uint8_t*)0x18031fd0e = 0x0;
    *(uint8_t*)0x18031fd0d = 0x0;
    *(uint8_t*)0x18031fd0c = 0x0;
    *(uint8_t*)0x18031fd0b = 0x0;
    *(uint8_t*)0x18031fd0a = 0x0;
    *(uint8_t*)0x18031fd09 = 0x0;
    *(uint64_t*)0x18031fd08 = v4607;

    // 0x181075197: and edi, r11d
    *(bytes<0>*)<sym> = t358;

    // 0x181075220: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t359;
    *(uint8_t*)0x7fff001feda6 = t360;
    *(uint8_t*)0x7fff001feda5 = t361;
    *(uint8_t*)0x7fff001feda4 = t362;
    *(uint8_t*)0x7fff001feda3 = t363;
    *(uint8_t*)0x7fff001feda2 = t364;
    *(uint8_t*)0x7fff001feda1 = t365;
    *(uint64_t*)0x7fff001feda0 = v4633;

    // 0x181075231: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t366;
    *(uint8_t*)0x7fff001fee06 = t367;
    *(uint8_t*)0x7fff001fee05 = t368;
    *(uint8_t*)0x7fff001fee04 = t369;
    *(uint8_t*)0x7fff001fee03 = t370;
    *(uint8_t*)0x7fff001fee02 = t371;
    *(uint8_t*)0x7fff001fee01 = t372;
    *(uint64_t*)0x7fff001fee00 = v4821;

    // 0x18107524c: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4850;

    // 0x1810752a5: mov qword ptr [r13], rbx
    *(uint8_t*)0x7fff001fee47 = t373;
    *(uint8_t*)0x7fff001fee46 = t374;
    *(uint8_t*)0x7fff001fee45 = t375;
    *(uint8_t*)0x7fff001fee44 = t376;
    *(uint8_t*)0x7fff001fee43 = t377;
    *(uint8_t*)0x7fff001fee42 = t378;
    *(uint8_t*)0x7fff001fee41 = t379;
    *(uint64_t*)0x7fff001fee40 = v4829;

    // 0x1810752a9: mov qword ptr [r13 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t380;
    *(uint8_t*)0x7fff001fee7e = t381;
    *(uint8_t*)0x7fff001fee7d = t382;
    *(uint8_t*)0x7fff001fee7c = t383;
    *(uint8_t*)0x7fff001fee7b = t384;
    *(uint8_t*)0x7fff001fee7a = t385;
    *(uint8_t*)0x7fff001fee79 = t386;
    *(uint64_t*)0x7fff001fee78 = v4963;

    // 0x181075329: mov qword ptr [r13 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t387;
    *(uint8_t*)0x7fff001feebe = t388;
    *(uint8_t*)0x7fff001feebd = t389;
    *(uint8_t*)0x7fff001feebc = t390;
    *(uint8_t*)0x7fff001feebb = t391;
    *(uint8_t*)0x7fff001feeba = t392;
    *(uint8_t*)0x7fff001feeb9 = t393;
    *(uint64_t*)0x7fff001feeb8 = v5135;

    // 0x181075395: mov qword ptr [r13 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t394;
    *(uint8_t*)0x7fff001feec6 = t395;
    *(uint8_t*)0x7fff001feec5 = t396;
    *(uint8_t*)0x7fff001feec4 = t397;
    *(uint8_t*)0x7fff001feec3 = t398;
    *(uint8_t*)0x7fff001feec2 = t399;
    *(uint8_t*)0x7fff001feec1 = t400;
    *(uint64_t*)0x7fff001feec0 = v5290;

    // 0x1810753d5: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810753d8: adc eax, r14d
    *(bytes<0>*)<sym> = t401;

    // 0x18107543f: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5440;

    // 0x18107544f: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t402;
    *(uint8_t*)0x7fff001fee1e = t403;
    *(uint8_t*)0x7fff001fee1d = t404;
    *(uint8_t*)0x7fff001fee1c = t405;
    *(uint8_t*)0x7fff001fee1b = t406;
    *(uint8_t*)0x7fff001fee1a = t407;
    *(uint8_t*)0x7fff001fee19 = t408;
    *(uint64_t*)0x7fff001fee18 = v5222;

    // 0x181075460: mov qword ptr [r12 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t409;
    *(uint8_t*)0x7fff001feee6 = t410;
    *(uint8_t*)0x7fff001feee5 = t411;
    *(uint8_t*)0x7fff001feee4 = t412;
    *(uint8_t*)0x7fff001feee3 = t413;
    *(uint8_t*)0x7fff001feee2 = t414;
    *(uint8_t*)0x7fff001feee1 = t415;
    *(uint64_t*)0x7fff001feee0 = v5509;

    // 0x181075544: movzx r13d, r13b
    *(bytes<0>*)<sym> = t416;
    *(bytes<0>*)<sym> = t417;

    // 0x181075572: mov qword ptr [r8 + 0xc0], r13
    *(uint8_t*)0x7fff001fef07 = t418;
    *(uint8_t*)0x7fff001fef06 = t419;
    *(uint8_t*)0x7fff001fef05 = t420;
    *(uint8_t*)0x7fff001fef04 = t421;
    *(uint8_t*)0x7fff001fef03 = t422;
    *(uint8_t*)0x7fff001fef02 = t423;
    *(uint8_t*)0x7fff001fef01 = t424;
    *(uint64_t*)0x7fff001fef00 = v5806;

    // 0x1810755b2: mov qword ptr [r8 + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = t425;
    *(uint8_t*)0x7fff001fef0e = t426;
    *(uint8_t*)0x7fff001fef0d = t427;
    *(uint8_t*)0x7fff001fef0c = t428;
    *(uint8_t*)0x7fff001fef0b = t429;
    *(uint8_t*)0x7fff001fef0a = t430;
    *(uint8_t*)0x7fff001fef09 = t431;
    *(uint64_t*)0x7fff001fef08 = v5866;

    // 0x1810755ce: mov qword ptr [r8 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t432;
    *(uint8_t*)0x7fff001fef3e = t433;
    *(uint8_t*)0x7fff001fef3d = t434;
    *(uint8_t*)0x7fff001fef3c = t435;
    *(uint8_t*)0x7fff001fef3b = t436;
    *(uint8_t*)0x7fff001fef3a = t437;
    *(uint8_t*)0x7fff001fef39 = t438;
    *(uint64_t*)0x7fff001fef38 = v5891;

    // 0x18107562d: mov qword ptr [r8 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6008;

    // 0x18107564b: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t439;
    *(uint8_t*)0x7fff001fefde = t440;
    *(uint8_t*)0x7fff001fefdd = t441;
    *(uint8_t*)0x7fff001fefdc = t442;
    *(uint8_t*)0x7fff001fefdb = t443;
    *(uint8_t*)0x7fff001fefda = t444;
    *(uint8_t*)0x7fff001fefd9 = t445;
    *(uint64_t*)0x7fff001fefd8 = v6053;

    // 0x1803b69b3: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x69;
    *(uint64_t*)0x7fff001fee38 = 0x1803b69b8;

    // 0x1803b69c0: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x69;
    *(uint64_t*)0x7fff001feff8 = 0x1803b69c5;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t446;
    *(uint8_t*)0x7fff001feff6 = t447;
    *(uint8_t*)0x7fff001feff5 = t448;
    *(uint8_t*)0x7fff001feff4 = t449;
    *(uint8_t*)0x7fff001feff3 = t450;
    *(uint8_t*)0x7fff001feff2 = t451;
    *(uint8_t*)0x7fff001feff1 = t452;
    *(uint64_t*)0x7fff001feff0 = v6214;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t453;
    *(uint8_t*)0x7fff001fefee = t454;
    *(uint8_t*)0x7fff001fefed = t455;
    *(uint8_t*)0x7fff001fefec = t456;
    *(uint8_t*)0x7fff001fefeb = t457;
    *(uint8_t*)0x7fff001fefea = t458;
    *(uint8_t*)0x7fff001fefe9 = t459;
    *(uint64_t*)0x7fff001fefe8 = v6172;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t460;
    *(uint8_t*)0x7fff001fefe6 = t461;
    *(uint8_t*)0x7fff001fefe5 = t462;
    *(uint8_t*)0x7fff001fefe4 = t463;
    *(uint8_t*)0x7fff001fefe3 = t464;
    *(uint8_t*)0x7fff001fefe2 = t465;
    *(uint8_t*)0x7fff001fefe1 = t466;
    *(uint64_t*)0x7fff001fefe0 = v6206;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6200;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t467;
```
