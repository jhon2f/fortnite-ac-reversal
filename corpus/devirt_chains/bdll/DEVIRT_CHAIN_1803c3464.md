# Devirtualized pseudocode — chain bdll_1803c3464

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c3464` |
| seed | `0x9d29111e9d7d78d7` |
| insns_emulated | `3398` |
| expected_insns | `681` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb2b78af244a90c10` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 689 |
| raw mem_writes | 6315 |
| stmts after lifting | 1866 |
| constant-only writes before fold | 939 |
| constant-only writes after fold  | 939 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 408 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x8cd45d918063b97a
   rcx = 0x0
   rdx = 0x150
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xb2b78af244a90c12
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = (v2933 ^ v2058)
    t3 = (v3063 + v3259)
    t4 = (v3065 + v3259)
    t5 = zext<?>(v3443)
    t6 = concat(extract<63:8>(v3444), 0x0)
    t7 = (v2805 ^ v3478)
    t8 = (v3482 * v3478)
    t9 = (v3493 >> 0x3c)
   t10 = (v3502 >> 0x20)
   t11 = (v3504 >> (zext<64>(extract<7:0>(v3495)) & 0x3f))
   t12 = (v3511 ^ v3489)
   t13 = (v3526 * v3478)
   t14 = (v3539 ^ v3537)
   t15 = (v3541 * v3537)
   t16 = (v3552 >> 0x3c)
   t17 = (v3561 >> 0x20)
   t18 = (v3563 >> (zext<64>(extract<7:0>(v3554)) & 0x3f))
   t19 = (v3570 ^ v3548)
   t20 = (v3588 ^ v3586)
   t21 = (v3590 * v3586)
   t22 = (v3601 >> 0x3c)
   t23 = (v3610 >> 0x20)
   t24 = (v3612 >> (zext<64>(extract<7:0>(v3603)) & 0x3f))
   t25 = (v3584 * v3537)
   t26 = (v3619 ^ v3597)
   t27 = (v3630 * v3586)
   t28 = (v3626 ^ v3533)
   t29 = (v3710 + v3692)
   t30 = (v3637 ^ v3533)
   t31 = concat(0x0, ((v3742 == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v3746)
   t33 = (v3758 ^ v3756)
   t34 = (v3760 * v3756)
   t35 = (v3771 >> 0x3c)
   t36 = (v3780 >> 0x20)
   t37 = (v3782 >> (zext<64>(extract<7:0>(v3773)) & 0x3f))
   t38 = (v3789 ^ v3767)
   t39 = (v3805 * v3756)
   t40 = (v3812 ^ v3533)
   t41 = concat(extract<63:8>(v3816), ((v3831 == 1) ? 0x1 : 0x0))
   t42 = (v3841 ^ v3839)
   t43 = (v3843 * v3839)
   t44 = (v3854 >> 0x3c)
   t45 = (v3863 >> 0x20)
   t46 = (v3865 >> (zext<64>(extract<7:0>(v3856)) & 0x3f))
   t47 = (v3872 ^ v3850)
   t48 = (v3892 * v3839)
   t49 = (v3899 ^ v3533)
   t50 = zext<?>(v3910)
   t51 = concat(extract<63:8>(v3911), (((v3831 == 1) ? 0x1 : 0x0) & ((v3742 == 1) ? 0x1 : 0x0)))
   t52 = concat(0x0, ((v3935 == 1) ? 0x1 : 0x0))
   t53 = (v3948 ^ v3946)
   t54 = (v3950 * v3946)
   t55 = (v3961 >> 0x3c)
   t56 = (v3970 >> 0x20)
   t57 = (v3972 >> (zext<64>(extract<7:0>(v3963)) & 0x3f))
   t58 = (v3979 ^ v3957)
   t59 = (v3995 ^ v3993)
   t60 = (v3997 * v3993)
   t61 = (v4008 >> 0x3c)
   t62 = (v4017 >> 0x20)
   t63 = (v4019 >> (zext<64>(extract<7:0>(v4010)) & 0x3f))
   t64 = (v3986 * v3946)
   t65 = (v4026 ^ v4004)
   t66 = (v4037 * v3993)
   t67 = (v4044 ^ v4033)
   t68 = (v4057 ^ v4055)
   t69 = (v4059 * v4055)
   t70 = (v4070 >> 0x3c)
   t71 = (v4079 >> 0x20)
   t72 = (v4081 >> (zext<64>(extract<7:0>(v4072)) & 0x3f))
   t73 = (v4095 ^ v4048)
   t74 = (v4088 ^ v4066)
   t75 = (v4104 * v4055)
   t76 = (v4111 ^ v4033)
   t77 = (v4122 ^ v4115)
   t78 = (v4124 | v4097)
   t79 = (v4140 ^ v4138)
   t80 = (v4153 * v4138)
   t81 = (v4164 >> 0x3c)
   t82 = (v4173 >> 0x20)
   t83 = (v4175 >> (zext<64>(extract<7:0>(v4166)) & 0x3f))
   t84 = (v4182 ^ v4160)
   t85 = (v4189 * v4138)
   t86 = (v4196 ^ v4033)
   t87 = (v4207 ^ v4200)
   t88 = zext<?>(v4228)
   t89 = zext<?>(v4231)
   t90 = (v3712 * v4232)
   t91 = (v4276 - v4250)
   t92 = (v4209 | v4131)
   t93 = concat(0x0, ((v4302 == 1) ? 0x1 : 0x0))
   t94 = (v4308 ^ v4306)
   t95 = (v4310 * v4306)
   t96 = (v4321 >> 0x3c)
   t97 = (v4330 >> 0x20)
   t98 = (v4332 >> (zext<64>(extract<7:0>(v4323)) & 0x3f))
   t99 = zext<?>(v4346)
  t100 = (v4339 ^ v4317)
  t101 = (v4367 * v4306)
  t102 = (v4374 ^ v4033)
  t103 = (v4286 + v4250)
  t104 = (v4378 - v4396)
  t105 = (v4454 + v4404)
  t106 = (v4456 * v4354)
  t107 = (v4396 + v4609)
  t108 = -(v4626)
  t109 = (v4636 + v4628)
  t110 = (v4638 + 0x56293)
  t111 = (v4841 - v4396)
  t112 = (v4843 - v4609)
  t113 = (v4867 + v4859)
  t114 = (v4396 + v2792)
  t115 = (v4886 + v4609)
  t116 = (v4910 + v4902)
  t117 = (v4969 - v4962)
  t118 = (v4979 + v4971)
  t119 = (v4989 * v4991)
  t120 = (v5006 - v4993)
  t121 = (v5022 + v5014)
  t122 = (v4981 - v4993)
  t123 = (v4993 + v4962)
  t124 = (v5032 - v5050)
  t125 = (v5040 + v5050)
  t126 = (v5070 + v5062)
  t127 = (v5054 * v5091)
  t128 = (v5072 + v5098)
  t129 = (v5134 + v3480)
  t130 = (v5164 * v5168)
  t131 = (v5136 - v5170)
  t132 = (v5168 - v5170)
  t133 = (v5186 - v5182)
  t134 = (v5170 + v5156)
  t135 = (v5202 + v5182)
  t136 = (v5194 * v5091)
  t137 = (v5210 + v5220)
  t138 = (v5254 - v5247)
  t139 = (v5256 + v5264)
  t140 = (v5274 * v5166)
  t141 = (v5289 - v5276)
  t142 = (v5305 + v5297)
  t143 = (v5266 - v5276)
  t144 = (v5319 - v5315)
  t145 = (v5276 + v5337)
  t146 = (v5345 + v5315)
  t147 = (v5327 * v5218)
  t148 = (v5353 + v5361)
  t149 = (v5406 - v5146)
  t150 = (v5408 - v5399)
  t151 = (v5424 + v5416)
  t152 = (v5494 * v5484)
  t153 = (v5514 - v5501)
  t154 = (v5530 + v5522)
  t155 = (v5540 - v5247)
  t156 = (v5542 + v5550)
  t157 = (v5568 | v5570)
  t158 = (v5572 | v5492)
  t159 = (v5552 * v5579)
  t160 = (v5560 - v5588)
  t161 = (v5602 + v5592)
  t162 = (v5426 * v5620)
  t163 = (v5637 + v5645)
  t164 = (v5672 - v5670)
  t165 = (v5477 * v5674)
  t166 = (v5682 + v5670)
  t167 = (v5620 * v3348)
  t168 = (v5705 + v5156)
  t169 = (v5501 + v3671)
  t170 = (v5600 + v5337)
  t171 = zext<?>(v5819)
  t172 = concat(extract<63:8>(v5820), (((v3935 == 1) ? 0x1 : 0x0) & ((v3831 == 1) ? 0x1 : 0x0)))
  t173 = zext<?>(v5830)
  t174 = zext<?>(v5833)
  t175 = zext<?>(v5836)
  t176 = zext<?>(v5853)
  t177 = zext<?>(v5861)
  t178 = (v5937 - v5935)
  t179 = (v5947 + v5939)
  t180 = (v5949 * v5586)
  t181 = (v5957 + v5935)
  t182 = (v5969 - v5961)
  t183 = (v5983 - v5961)
  t184 = (v6003 + v6001)
  t185 = (v5961 + v2792)
  t186 = (v6033 + v6025)
  t187 = (v6062 * v6066)
  t188 = (v6072 + v6068)
  t189 = (v6064 * v6086)
  t190 = (v6068 - v6082)
  t191 = (v6092 + v6086)
  t192 = (v6100 * v5218)
  t193 = (v6088 + v2941)
  t194 = (v6112 + v6082)
  t195 = (v6120 + v6108)
  t196 = (v6136 + v6128)
  t197 = (v6138 + v4937)
  t198 = (v6332 * v6330)
  t199 = (v6338 >> 0x20)
  t200 = (v6347 >> 0x3c)
  t201 = (v6356 >> (zext<64>(extract<7:0>(v6349)) & 0x3f))
  t202 = (v6365 << 0x32)
  t203 = (v6369 | v6188)
  t204 = (v6358 ^ v6334)
  t205 = (v6404 * v6330)
  t206 = (v6411 ^ v6210)
  t207 = (v6340 >> (zext<64>(extract<7:0>(v6349)) & 0x3f))
  t208 = (v6422 ^ v6334)
  t209 = (v6429 * v6330)
  t210 = (v6436 ^ v6210)
  t211 = (v6447 * v6440)
  t212 = (v6453 ^ v6210)
  t213 = (v6455 ^ v6449)
  t214 = (v6469 * v6415)
  t215 = (v6475 - v6471)
  t216 = extract<63:56>(v2059)
  t217 = extract<55:48>(v2059)
  t218 = extract<47:40>(v2059)
  t219 = extract<39:32>(v2059)
  t220 = extract<31:24>(v2059)
  t221 = extract<23:16>(v2059)
  t222 = extract<15:8>(v2059)
  t223 = extract<63:56>(v2050)
  t224 = extract<55:48>(v2050)
  t225 = extract<47:40>(v2050)
  t226 = extract<39:32>(v2050)
  t227 = extract<31:24>(v2050)
  t228 = extract<23:16>(v2050)
  t229 = extract<15:8>(v2050)
  t230 = extract<63:56>(v2056)
  t231 = extract<55:48>(v2056)
  t232 = extract<47:40>(v2056)
  t233 = extract<39:32>(v2056)
  t234 = extract<31:24>(v2056)
  t235 = extract<23:16>(v2056)
  t236 = extract<15:8>(v2056)
  t237 = extract<63:56>(v2048)
  t238 = extract<55:48>(v2048)
  t239 = extract<47:40>(v2048)
  t240 = extract<39:32>(v2048)
  t241 = extract<31:24>(v2048)
  t242 = extract<23:16>(v2048)
  t243 = extract<15:8>(v2048)
  t244 = extract<63:56>(v2049)
  t245 = extract<55:48>(v2049)
  t246 = extract<47:40>(v2049)
  t247 = extract<39:32>(v2049)
  t248 = extract<31:24>(v2049)
  t249 = extract<23:16>(v2049)
  t250 = extract<15:8>(v2049)
  t251 = extract<63:56>(v2055)
  t252 = extract<55:48>(v2055)
  t253 = extract<47:40>(v2055)
  t254 = extract<39:32>(v2055)
  t255 = extract<31:24>(v2055)
  t256 = extract<23:16>(v2055)
  t257 = extract<15:8>(v2055)
  t258 = extract<63:56>(v2054)
  t259 = extract<55:48>(v2054)
  t260 = extract<47:40>(v2054)
  t261 = extract<39:32>(v2054)
  t262 = extract<31:24>(v2054)
  t263 = extract<23:16>(v2054)
  t264 = extract<15:8>(v2054)
  t265 = extract<63:56>(v2051)
  t266 = extract<55:48>(v2051)
  t267 = extract<47:40>(v2051)
  t268 = extract<39:32>(v2051)
  t269 = extract<31:24>(v2051)
  t270 = extract<23:16>(v2051)
  t271 = extract<15:8>(v2051)
  t272 = extract<63:56>(v2247)
  t273 = extract<55:48>(v2247)
  t274 = extract<47:40>(v2247)
  t275 = extract<39:32>(v2247)
  t276 = extract<31:24>(v2247)
  t277 = extract<23:16>(v2247)
  t278 = extract<15:8>(v2247)
  t279 = extract<63:56>(v2058)
  t280 = extract<55:48>(v2058)
  t281 = extract<47:40>(v2058)
  t282 = extract<39:32>(v2058)
  t283 = extract<31:24>(v2058)
  t284 = extract<23:16>(v2058)
  t285 = extract<15:8>(v2058)
  t286 = extract<63:56>(v2053)
  t287 = extract<55:48>(v2053)
  t288 = extract<47:40>(v2053)
  t289 = extract<39:32>(v2053)
  t290 = extract<31:24>(v2053)
  t291 = extract<23:16>(v2053)
  t292 = extract<15:8>(v2053)
  t293 = extract<63:56>(v2057)
  t294 = extract<55:48>(v2057)
  t295 = extract<47:40>(v2057)
  t296 = extract<39:32>(v2057)
  t297 = extract<31:24>(v2057)
  t298 = extract<23:16>(v2057)
  t299 = extract<15:8>(v2057)
  t300 = extract<63:56>(v2807)
  t301 = extract<55:48>(v2807)
  t302 = extract<47:40>(v2807)
  t303 = extract<39:32>(v2807)
  t304 = extract<31:24>(v2807)
  t305 = extract<23:16>(v2807)
  t306 = extract<15:8>(v2807)
  t307 = extract<63:56>(v2954)
  t308 = extract<55:48>(v2954)
  t309 = extract<47:40>(v2954)
  t310 = extract<39:32>(v2954)
  t311 = extract<31:24>(v2954)
  t312 = extract<23:16>(v2954)
  t313 = extract<15:8>(v2954)
  t314 = extract<63:56>(v2972)
  t315 = extract<55:48>(v2972)
  t316 = extract<47:40>(v2972)
  t317 = extract<39:32>(v2972)
  t318 = extract<31:24>(v2972)
  t319 = extract<23:16>(v2972)
  t320 = extract<15:8>(v2972)
  t321 = extract<63:56>(v2985)
  t322 = extract<55:48>(v2985)
  t323 = extract<47:40>(v2985)
  t324 = extract<39:32>(v2985)
  t325 = extract<31:24>(v2985)
  t326 = extract<23:16>(v2985)
  t327 = extract<15:8>(v2985)
  t328 = extract<63:56>(v2998)
  t329 = extract<55:48>(v2998)
  t330 = extract<47:40>(v2998)
  t331 = extract<39:32>(v2998)
  t332 = extract<31:24>(v2998)
  t333 = extract<23:16>(v2998)
  t334 = extract<15:8>(v2998)
  t335 = extract<63:56>(v3024)
  t336 = extract<55:48>(v3024)
  t337 = extract<47:40>(v3024)
  t338 = extract<39:32>(v3024)
  t339 = extract<31:24>(v3024)
  t340 = extract<23:16>(v3024)
  t341 = extract<15:8>(v3024)
  t342 = extract<63:56>(v3329)
  t343 = extract<55:48>(v3329)
  t344 = extract<47:40>(v3329)
  t345 = extract<39:32>(v3329)
  t346 = extract<31:24>(v3329)
  t347 = extract<23:16>(v3329)
  t348 = extract<15:8>(v3329)
  t349 = extract<63:56>(v3348)
  t350 = extract<55:48>(v3348)
  t351 = extract<47:40>(v3348)
  t352 = extract<39:32>(v3348)
  t353 = extract<31:24>(v3348)
  t354 = extract<23:16>(v3348)
  t355 = extract<15:8>(v3348)
  t356 = extract<31:0>(v2843)
  t357 = extract<63:56>(v3692)
  t358 = extract<55:48>(v3692)
  t359 = extract<47:40>(v3692)
  t360 = extract<39:32>(v3692)
  t361 = extract<31:24>(v3692)
  t362 = extract<23:16>(v3692)
  t363 = extract<15:8>(v3692)
  t364 = (v3720 - v3727)
  t365 = extract<31:0>(v3744)
  t366 = ((v3742 == 1) ? 0x1 : 0x0)
  t367 = (v3816 - v3823)
  t368 = ((v3831 == 1) ? 0x1 : 0x0)
  t369 = extract<31:0>(v3833)
  t370 = (v3903 - v3920)
  t371 = ((v3935 == 1) ? 0x1 : 0x0)
  t372 = extract<31:0>(v3937)
  t373 = extract<63:56>(v3480)
  t374 = extract<55:48>(v3480)
  t375 = extract<47:40>(v3480)
  t376 = extract<39:32>(v3480)
  t377 = extract<31:24>(v3480)
  t378 = extract<23:16>(v3480)
  t379 = extract<15:8>(v3480)
  t380 = (((v3831 == 1) ? 0x1 : 0x0) & ((v3742 == 1) ? 0x1 : 0x0))
  t381 = zext<?>(v4227)
  t382 = (v4228 & extract<31:0>(v3937))
  t383 = extract<63:56>(v4232)
  t384 = extract<55:48>(v4232)
  t385 = extract<47:40>(v4232)
  t386 = extract<39:32>(v4232)
  t387 = extract<31:24>(v4231)
  t388 = extract<23:16>(v4231)
  t389 = extract<15:8>(v4231)
  t390 = (extract<31:0>(v4304) & 0x1)
  t391 = extract<63:56>(v4347)
  t392 = extract<55:48>(v4347)
  t393 = extract<47:40>(v4347)
  t394 = extract<39:32>(v4347)
  t395 = extract<31:24>(v4346)
  t396 = extract<23:16>(v4346)
  t397 = extract<15:8>(v4346)
  t398 = extract<63:56>(v4378)
  t399 = extract<55:48>(v4378)
  t400 = extract<47:40>(v4378)
  t401 = extract<39:32>(v4378)
  t402 = extract<31:24>(v4378)
  t403 = extract<23:16>(v4378)
  t404 = extract<15:8>(v4378)
  t405 = extract<63:56>(v4937)
  t406 = extract<55:48>(v4937)
  t407 = extract<47:40>(v4937)
  t408 = extract<39:32>(v4937)
  t409 = extract<31:24>(v4937)
  t410 = extract<23:16>(v4937)
  t411 = extract<15:8>(v4937)
  t412 = extract<63:56>(v4945)
  t413 = extract<55:48>(v4945)
  t414 = extract<47:40>(v4945)
  t415 = extract<39:32>(v4945)
  t416 = extract<31:24>(v4945)
  t417 = extract<23:16>(v4945)
  t418 = extract<15:8>(v4945)
  t419 = extract<63:56>(v5102)
  t420 = extract<55:48>(v5102)
  t421 = extract<47:40>(v5102)
  t422 = extract<39:32>(v5102)
  t423 = extract<31:24>(v5102)
  t424 = extract<23:16>(v5102)
  t425 = extract<15:8>(v5102)
  t426 = extract<63:56>(v5224)
  t427 = extract<55:48>(v5224)
  t428 = extract<47:40>(v5224)
  t429 = extract<39:32>(v5224)
  t430 = extract<31:24>(v5224)
  t431 = extract<23:16>(v5224)
  t432 = extract<15:8>(v5224)
  t433 = extract<63:56>(v5218)
  t434 = extract<55:48>(v5218)
  t435 = extract<47:40>(v5218)
  t436 = extract<39:32>(v5218)
  t437 = extract<63:56>(v5378)
  t438 = extract<55:48>(v5378)
  t439 = extract<47:40>(v5378)
  t440 = extract<39:32>(v5378)
  t441 = extract<31:24>(v5378)
  t442 = extract<23:16>(v5378)
  t443 = extract<15:8>(v5378)
  t444 = extract<63:56>(v5649)
  t445 = extract<55:48>(v5649)
  t446 = extract<47:40>(v5649)
  t447 = extract<39:32>(v5649)
  t448 = extract<31:24>(v5649)
  t449 = extract<23:16>(v5649)
  t450 = extract<15:8>(v5649)
  t451 = extract<63:56>(v5686)
  t452 = extract<55:48>(v5686)
  t453 = extract<47:40>(v5686)
  t454 = extract<39:32>(v5686)
  t455 = extract<31:24>(v5686)
  t456 = extract<23:16>(v5686)
  t457 = extract<15:8>(v5686)
  t458 = extract<63:56>(v5709)
  t459 = extract<55:48>(v5709)
  t460 = extract<47:40>(v5709)
  t461 = extract<39:32>(v5709)
  t462 = extract<31:24>(v5709)
  t463 = extract<23:16>(v5709)
  t464 = extract<15:8>(v5709)
  t465 = extract<63:56>(v5736)
  t466 = extract<55:48>(v5736)
  t467 = extract<47:40>(v5736)
  t468 = extract<39:32>(v5736)
  t469 = extract<31:24>(v5736)
  t470 = extract<23:16>(v5736)
  t471 = extract<15:8>(v5736)
  t472 = extract<63:56>(v5763)
  t473 = extract<55:48>(v5763)
  t474 = extract<47:40>(v5763)
  t475 = extract<39:32>(v5763)
  t476 = extract<31:24>(v5763)
  t477 = extract<23:16>(v5763)
  t478 = extract<15:8>(v5763)
  t479 = (((v3935 == 1) ? 0x1 : 0x0) & ((v3831 == 1) ? 0x1 : 0x0))
  t480 = zext<?>(v5829)
  t481 = (v5833 & v5830)
  t482 = (0x1 | v5836)
  t483 = (v5853 | v4346)
  t484 = extract<63:56>(v6043)
  t485 = extract<55:48>(v6043)
  t486 = extract<47:40>(v6043)
  t487 = extract<39:32>(v6043)
  t488 = extract<31:24>(v6043)
  t489 = extract<23:16>(v6043)
  t490 = extract<15:8>(v6043)
  t491 = extract<63:56>(v6204)
  t492 = extract<55:48>(v6204)
  t493 = extract<47:40>(v6204)
  t494 = extract<39:32>(v6204)
  t495 = extract<31:24>(v6204)
  t496 = extract<23:16>(v6204)
  t497 = extract<15:8>(v6204)
  t498 = extract<63:56>(v6208)
  t499 = extract<55:48>(v6208)
  t500 = extract<47:40>(v6208)
  t501 = extract<39:32>(v6208)
  t502 = extract<31:24>(v6208)
  t503 = extract<23:16>(v6208)
  t504 = extract<15:8>(v6208)
  t505 = extract<63:56>(v6224)
  t506 = extract<55:48>(v6224)
  t507 = extract<47:40>(v6224)
  t508 = extract<39:32>(v6224)
  t509 = extract<31:24>(v6224)
  t510 = extract<23:16>(v6224)
  t511 = extract<15:8>(v6224)
  t512 = extract<63:56>(v6182)
  t513 = extract<55:48>(v6182)
  t514 = extract<47:40>(v6182)
  t515 = extract<39:32>(v6182)
  t516 = extract<31:24>(v6182)
  t517 = extract<23:16>(v6182)
  t518 = extract<15:8>(v6182)
  t519 = extract<63:56>(v6216)
  t520 = extract<55:48>(v6216)
  t521 = extract<47:40>(v6216)
  t522 = extract<39:32>(v6216)
  t523 = extract<31:24>(v6216)
  t524 = extract<23:16>(v6216)
  t525 = extract<15:8>(v6216)
  t526 = extract<7:0>(v6471)
  t527 = (0x2 * extract<7:0>(v6471))
  t528 = (0x3 * extract<7:0>(v6471))
  t529 = (0x4 * extract<7:0>(v6471))
  t530 = (0x5 * extract<7:0>(v6471))
  t531 = (0x6 * extract<7:0>(v6471))
  t532 = (0x7 * extract<7:0>(v6471))
  t533 = (0x8 * extract<7:0>(v6471))
  t534 = (0x9 * extract<7:0>(v6471))
  t535 = (0xa * extract<7:0>(v6471))
  t536 = (0xb * extract<7:0>(v6471))
  t537 = (0xc * extract<7:0>(v6471))
  t538 = (0xd * extract<7:0>(v6471))
  t539 = (0xe * extract<7:0>(v6471))
  t540 = (0xf * extract<7:0>(v6471))
  t541 = (0x10 * extract<7:0>(v6471))
  t542 = (0x11 * extract<7:0>(v6471))
  t543 = (0x12 * extract<7:0>(v6471))
  t544 = (0x13 * extract<7:0>(v6471))
  t545 = (0x14 * extract<7:0>(v6471))
  t546 = (0x15 * extract<7:0>(v6471))
  t547 = (0x16 * extract<7:0>(v6471))
  t548 = (0x17 * extract<7:0>(v6471))
  t549 = (0x18 * extract<7:0>(v6471))
  t550 = (0x19 * extract<7:0>(v6471))
  t551 = (0x1a * extract<7:0>(v6471))
  t552 = (0x1b * extract<7:0>(v6471))
  t553 = (0x1c * extract<7:0>(v6471))
  t554 = (0x1d * extract<7:0>(v6471))
  t555 = (0x1e * extract<7:0>(v6471))
  t556 = (0x1f * extract<7:0>(v6471))
  t557 = (0x20 * extract<7:0>(v6471))
  t558 = (0x21 * extract<7:0>(v6471))
  t559 = (0x22 * extract<7:0>(v6471))
  t560 = (0x23 * extract<7:0>(v6471))
  t561 = (0x24 * extract<7:0>(v6471))
  t562 = (0x25 * extract<7:0>(v6471))
  t563 = (0x26 * extract<7:0>(v6471))
  t564 = (0x27 * extract<7:0>(v6471))
  t565 = (0x28 * extract<7:0>(v6471))
  t566 = (0x29 * extract<7:0>(v6471))
  t567 = (0x2a * extract<7:0>(v6471))
  t568 = (0x2b * extract<7:0>(v6471))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1811c565c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1800f2a46: mov rbp, rsp
    rbp = v2770;

    // 0x1800f2a50: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1800f2a58: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x1800f2a5d: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1800f2a66: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x1800f2a6e: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1800f2a90: setb bl
    rbx = t1;

    // 0x1800f2aa9: mov r14, rdi
    r14 = v2866;

    // 0x1800f2ab3: mov rcx, rdx
    rcx = v2870;

    // 0x1800f2ab9: mov rdi, rcx
    rdi = v2874;

    // 0x1800f2acc: imul r8, r14
    r8 = v2894;

    // 0x1800f2af0: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x1800f2afc: xor r10, qword ptr [r12 + 0x120]
    r10 = t2;

    // 0x1800f2b0b: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x1800f2b1a: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x1800f2b29: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x1800f2b38: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x1800f2b44: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x1800f2b71: mov r15, qword ptr [r12 + 0x78]
    r15 = v2048;

    // 0x1800f2b76: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2247;

    // 0x1800f2bac: imul rdi, r14
    rdi = v3103;

    // 0x1800f2bcf: mov rdx, rcx
    rdx = v2874;

    // 0x1800f2be2: imul rdi, r14
    rdi = v3148;

    // 0x1800f2bff: mov rax, r9
    rax = v2820;

    // 0x1800f2c3d: mov rax, rcx
    rax = v2874;

    // 0x1800f2c50: imul rdx, r14
    rdx = v3288;

    // 0x1800f2c57: mov r14, r9
    r14 = v2820;

    // 0x1800f2c64: add r15, r8
    r15 = t3;

    // 0x1800f2c6e: add r10, r8
    r10 = t4;

    // 0x1800f2c78: mov r15, rsi
    r15 = v2822;

    // 0x1800f2cc1: mov ecx, ebx
    rcx = t5;

    // 0x1800f2cc3: or cl, r9b
    rcx = t6;

    // 0x1800f2cde: mov rsi, r11
    rsi = v2805;

    // 0x1800f2ce1: xor r11, r10
    r11 = t7;

    // 0x1800f2ce4: imul r11, r10
    r11 = t8;

    // 0x1800f2ce8: mov rcx, r11
    rcx = v3489;

    // 0x1800f2ceb: shr rcx, 0x3c
    rcx = t9;

    // 0x1800f2cef: mov r9, r11
    r9 = v3489;

    // 0x1800f2cf2: shr r9, 0x20
    r9 = t10;

    // 0x1800f2cf6: shr r9, cl
    r9 = t11;

    // 0x1800f2cf9: add rax, rdx
    rax = v3459;

    // 0x1800f2cfc: xor r9, r11
    r9 = t12;

    // 0x1800f2cff: imul r9, r10
    r9 = t13;

    // 0x1800f2d0d: mov r10, rsi
    r10 = v3480;

    // 0x1800f2d10: xor r10, rdx
    r10 = t14;

    // 0x1800f2d13: imul r10, rdx
    r10 = t15;

    // 0x1800f2d17: mov rcx, r10
    rcx = v3548;

    // 0x1800f2d1a: shr rcx, 0x3c
    rcx = t16;

    // 0x1800f2d1e: mov r11, r10
    r11 = v3548;

    // 0x1800f2d21: shr r11, 0x20
    r11 = t17;

    // 0x1800f2d25: shr r11, cl
    r11 = t18;

    // 0x1800f2d28: xor r11, r10
    r11 = t19;

    // 0x1800f2d2b: mov r13, r11
    r13 = v3577;

    // 0x1800f2d38: mov r11, rsi
    r11 = v3480;

    // 0x1800f2d3b: xor r11, r10
    r11 = t20;

    // 0x1800f2d3e: imul r11, r10
    r11 = t21;

    // 0x1800f2d42: mov rcx, r11
    rcx = v3597;

    // 0x1800f2d45: shr rcx, 0x3c
    rcx = t22;

    // 0x1800f2d49: mov rbx, r11
    rbx = v3597;

    // 0x1800f2d4c: shr rbx, 0x20
    rbx = t23;

    // 0x1800f2d50: shr rbx, cl
    rbx = t24;

    // 0x1800f2d53: imul r13, rdx
    r13 = t25;

    // 0x1800f2d57: xor rbx, r11
    rbx = t26;

    // 0x1800f2d5a: imul rbx, r10
    rbx = t27;

    // 0x1800f2d82: mov rdx, rcx
    rdx = v3671;

    // 0x1800f2d8c: xor r13, r9
    r13 = t28;

    // 0x1800f2da0: add r14, r13
    r14 = t29;

    // 0x1800f2da3: xor rbx, r9
    rbx = t30;

    // 0x1800f2db6: sete r10b
    r10 = t31;

    // 0x1800f2dba: mov r13d, r10d
    r13 = t32;

    // 0x1800f2dcb: mov r11, rsi
    r11 = v3480;

    // 0x1800f2dce: xor r11, r10
    r11 = t33;

    // 0x1800f2dd1: imul r11, r10
    r11 = t34;

    // 0x1800f2dd5: mov rcx, r11
    rcx = v3767;

    // 0x1800f2dd8: shr rcx, 0x3c
    rcx = t35;

    // 0x1800f2ddc: mov rbx, r11
    rbx = v3767;

    // 0x1800f2ddf: shr rbx, 0x20
    rbx = t36;

    // 0x1800f2de3: shr rbx, cl
    rbx = t37;

    // 0x1800f2df4: xor rbx, r11
    rbx = t38;

    // 0x1800f2df7: imul rbx, r10
    rbx = t39;

    // 0x1800f2dfb: xor rbx, r9
    rbx = t40;

    // 0x1800f2e0b: sete bl
    rbx = t41;

    // 0x1800f2e1b: mov r8, rsi
    r8 = v3480;

    // 0x1800f2e1e: xor r8, rdi
    r8 = t42;

    // 0x1800f2e21: imul r8, rdi
    r8 = t43;

    // 0x1800f2e25: mov rcx, r8
    rcx = v3850;

    // 0x1800f2e28: shr rcx, 0x3c
    rcx = t44;

    // 0x1800f2e2c: mov r10, r8
    r10 = v3850;

    // 0x1800f2e2f: shr r10, 0x20
    r10 = t45;

    // 0x1800f2e33: shr r10, cl
    r10 = t46;

    // 0x1800f2e44: xor r10, r8
    r10 = t47;

    // 0x1800f2e47: imul r10, rdi
    r10 = t48;

    // 0x1800f2e4b: xor r10, r9
    r10 = t49;

    // 0x1800f2e4e: mov eax, ebx
    rax = t50;

    // 0x1800f2e50: and al, r13b
    rax = t51;

    // 0x1800f2e62: sete dl
    rdx = t52;

    // 0x1800f2e72: mov r9, rsi
    r9 = v3480;

    // 0x1800f2e75: xor r9, r8
    r9 = t53;

    // 0x1800f2e78: imul r9, r8
    r9 = t54;

    // 0x1800f2e7c: mov rcx, r9
    rcx = v3957;

    // 0x1800f2e7f: shr rcx, 0x3c
    rcx = t55;

    // 0x1800f2e83: mov rdi, r9
    rdi = v3957;

    // 0x1800f2e86: shr rdi, 0x20
    rdi = t56;

    // 0x1800f2e8a: shr rdi, cl
    rdi = t57;

    // 0x1800f2e8d: xor rdi, r9
    rdi = t58;

    // 0x1800f2e9a: mov r11, rsi
    r11 = v3480;

    // 0x1800f2e9d: xor r11, r10
    r11 = t59;

    // 0x1800f2ea0: imul r11, r10
    r11 = t60;

    // 0x1800f2ea4: mov rcx, r11
    rcx = v4004;

    // 0x1800f2ea7: shr rcx, 0x3c
    rcx = t61;

    // 0x1800f2eab: mov r9, r11
    r9 = v4004;

    // 0x1800f2eae: shr r9, 0x20
    r9 = t62;

    // 0x1800f2eb2: shr r9, cl
    r9 = t63;

    // 0x1800f2eb5: imul rdi, r8
    rdi = t64;

    // 0x1800f2eb9: xor r9, r11
    r9 = t65;

    // 0x1800f2ebc: imul r9, r10
    r9 = t66;

    // 0x1800f2ec0: xor r9, rdi
    r9 = t67;

    // 0x1800f2ecd: mov r10, rsi
    r10 = v3480;

    // 0x1800f2ed0: xor r10, r8
    r10 = t68;

    // 0x1800f2ed3: imul r10, r8
    r10 = t69;

    // 0x1800f2ed7: mov rcx, r10
    rcx = v4066;

    // 0x1800f2eda: shr rcx, 0x3c
    rcx = t70;

    // 0x1800f2ede: mov r11, r10
    r11 = v4066;

    // 0x1800f2ee1: shr r11, 0x20
    r11 = t71;

    // 0x1800f2ee5: shr r11, cl
    r11 = t72;

    // 0x1800f2ef2: xor rcx, r9
    rcx = t73;

    // 0x1800f2ef5: xor r11, r10
    r11 = t74;

    // 0x1800f2ef8: imul r11, r8
    r11 = t75;

    // 0x1800f2efc: xor r11, rdi
    r11 = t76;

    // 0x1800f2f09: xor r8, r11
    r8 = t77;

    // 0x1800f2f0c: or r8, rcx
    r8 = t78;

    // 0x1800f2f19: mov r10, rsi
    r10 = v3480;

    // 0x1800f2f20: xor r10, r9
    r10 = t79;

    // 0x1800f2f23: imul r10, r9
    r10 = t80;

    // 0x1800f2f27: mov rcx, r10
    rcx = v4160;

    // 0x1800f2f2a: shr rcx, 0x3c
    rcx = t81;

    // 0x1800f2f2e: mov r11, r10
    r11 = v4160;

    // 0x1800f2f31: shr r11, 0x20
    r11 = t82;

    // 0x1800f2f35: shr r11, cl
    r11 = t83;

    // 0x1800f2f38: xor r11, r10
    r11 = t84;

    // 0x1800f2f3b: imul r11, r9
    r11 = t85;

    // 0x1800f2f3f: xor r11, rdi
    r11 = t86;

    // 0x1800f2f4c: xor rcx, r11
    rcx = t87;

    // 0x1800f2f53: movzx eax, al
    rax = t88;

    // 0x1800f2f56: and eax, edx
    rax = t89;

    // 0x1800f2f5c: imul r14, rax
    r14 = t90;

    // 0x1800f2f63: mov r10, qword ptr [rbp - 0x10]
    r10 = v2868;

    // 0x1800f2f78: sub rax, r14
    rax = t91;

    // 0x1800f2f7b: imul rax, rdx
    rax = v4278;

    // 0x1800f2f81: or rcx, r8
    rcx = t92;

    // 0x1800f2f84: sete dl
    rdx = t93;

    // 0x1800f2f91: mov r9, rsi
    r9 = v3480;

    // 0x1800f2f94: xor r9, r8
    r9 = t94;

    // 0x1800f2f97: imul r9, r8
    r9 = t95;

    // 0x1800f2f9b: mov rcx, r9
    rcx = v4317;

    // 0x1800f2f9e: shr rcx, 0x3c
    rcx = t96;

    // 0x1800f2fa2: mov rsi, r9
    rsi = v4317;

    // 0x1800f2fa5: shr rsi, 0x20
    rsi = t97;

    // 0x1800f2fa9: shr rsi, cl
    rsi = t98;

    // 0x1800f2fac: and edx, r10d
    rdx = t99;

    // 0x1800f2faf: mov rbx, rdx
    rbx = v4347;

    // 0x1800f2fb6: xor rsi, r9
    rsi = t100;

    // 0x1800f2fb9: imul rsi, r8
    rsi = t101;

    // 0x1800f2fbd: xor rsi, rdi
    rsi = t102;

    // 0x1800f2fc7: add rax, r14
    rax = t103;

    // 0x1800f2fca: sub rsi, rax
    rsi = t104;

    // 0x1800f2fd7: mov r11, qword ptr [rbp - 0x18]
    r11 = v3011;

    // 0x1800f2fdb: mov r8, r11
    r8 = v4414;

    // 0x1800f2fde: xor r8, rdi
    r8 = v4412;

    // 0x1800f2fe5: mov rcx, r8
    rcx = v4425;

    // 0x1800f2fec: mov rdx, r8
    rdx = v4425;

    // 0x1800f3000: add r10, rsi
    r10 = t105;

    // 0x1800f3014: mov rdi, r11
    rdi = v4414;

    // 0x1800f3017: xor rdi, rsi
    rdi = v4475;

    // 0x1800f301e: mov rcx, rdi
    rcx = v4486;

    // 0x1800f3025: mov r8, rdi
    r8 = v4486;

    // 0x1800f3050: mov r8, r11
    r8 = v4414;

    // 0x1800f3053: xor r8, rdi
    r8 = v4542;

    // 0x1800f305a: mov rcx, r8
    rcx = v4553;

    // 0x1800f3061: mov r9, r8
    r9 = v4553;

    // 0x1800f3082: imul r10, rbx
    r10 = t106;

    // 0x1800f3089: mov r14, r15
    r14 = v3367;

    // 0x1800f308c: mov r9, qword ptr [rbp - 0x38]
    r9 = v3412;

    // 0x1800f3093: lea rdi, [rax + r10]
    rdi = t107;

    // 0x1800f3097: neg rdi
    rdi = t108;

    // 0x1800f30a4: lea r13, [r8 + rdi]
    r13 = t109;

    // 0x1800f30a8: add r13, 0x56293
    r13 = t110;

    // 0x1800f30b6: mov rbx, rdi
    rbx = v4648;

    // 0x1800f30ce: mov rdi, r11
    rdi = v4414;

    // 0x1800f30d1: xor rdi, rsi
    rdi = v4676;

    // 0x1800f30d8: mov rcx, rdi
    rcx = v4687;

    // 0x1800f30df: mov r8, rdi
    r8 = v4687;

    // 0x1800f3113: mov rsi, r11
    rsi = v4414;

    // 0x1800f3116: xor rsi, rcx
    rsi = v4760;

    // 0x1800f311d: mov rcx, rsi
    rcx = v4771;

    // 0x1800f3124: mov r8, rsi
    r8 = v4771;

    // 0x1800f3138: add r12, r11
    r12 = v4800;

    // 0x1800f3153: mov rcx, r8
    rcx = v4823;

    // 0x1800f3156: sub rcx, rax
    rcx = t111;

    // 0x1800f3159: sub rcx, r10
    rcx = t112;

    // 0x1800f315c: sub rcx, r13
    rcx = v4851;

    // 0x1800f3169: add rdx, rcx
    rdx = t113;

    // 0x1800f3172: add rax, qword ptr [rbp - 0x58]
    rax = t114;

    // 0x1800f3176: add rax, r10
    rax = t115;

    // 0x1800f3179: add rax, r13
    rax = v4894;

    // 0x1800f3186: add rcx, rax
    rcx = t116;

    // 0x1800f318d: mov r8, rdi
    r8 = v4879;

    // 0x1800f3194: add rcx, rdx
    rcx = v4912;

    // 0x1800f3197: mov r11, rcx
    r11 = v4937;

    // 0x1800f31a8: mov r15, r14
    r15 = v4615;

    // 0x1800f31ae: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2807;

    // 0x1800f31b2: sub rdx, rax
    rdx = t117;

    // 0x1800f31bf: add rcx, rdx
    rcx = t118;

    // 0x1800f31c2: mov rdx, rcx
    rdx = v4981;

    // 0x1800f31c5: mov r10, qword ptr [rbp - 0x28]
    r10 = v4232;

    // 0x1800f31c9: imul rdx, r10
    rdx = t119;

    // 0x1800f31dd: sub rsi, rdx
    rsi = t120;

    // 0x1800f31ea: add rdi, rsi
    rdi = t121;

    // 0x1800f31ed: sub rcx, rdx
    rcx = t122;

    // 0x1800f31f0: add rdx, rax
    rdx = t123;

    // 0x1800f31f3: mov r13, qword ptr [rbp - 0x40]
    r13 = v4258;

    // 0x1800f31f7: imul rdi, r13
    rdi = v5024;

    // 0x1800f31fb: sub rcx, rdi
    rcx = t124;

    // 0x1800f31fe: add rdx, rdi
    rdx = t125;

    // 0x1800f320b: add rax, rdx
    rax = t126;

    // 0x1800f320e: mov r14, r8
    r14 = v4924;

    // 0x1800f3211: or r14, rbx
    r14 = v4654;

    // 0x1800f3214: mov r9, r14
    r9 = v5082;

    // 0x1800f3217: or r9, qword ptr [rbp - 0x10]
    r9 = v4347;

    // 0x1800f321b: imul rcx, r9
    rcx = t127;

    // 0x1800f321f: add rax, rcx
    rax = t128;

    // 0x1800f3222: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2673;

    // 0x1800f322d: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3259;

    // 0x1800f3234: add rdx, qword ptr [rbp - 0x80]
    rdx = t129;

    // 0x1800f3242: mov r11, qword ptr [rbp - 0x50]
    r11 = v3308;

    // 0x1800f3250: mov rax, r10
    rax = v4991;

    // 0x1800f3253: mov r8, r10
    r8 = v4991;

    // 0x1800f3256: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3329;

    // 0x1800f325d: imul rax, rcx
    rax = t130;

    // 0x1800f3261: sub rdx, rax
    rdx = t131;

    // 0x1800f3264: imul rdx, r13
    rdx = v5174;

    // 0x1800f3268: sub rcx, rax
    rcx = t132;

    // 0x1800f326b: sub rcx, rdx
    rcx = t133;

    // 0x1800f326e: add rax, rbx
    rax = t134;

    // 0x1800f3271: add rax, rdx
    rax = t135;

    // 0x1800f3274: mov r10, r9
    r10 = v5091;

    // 0x1800f3277: imul rcx, r9
    rcx = t136;

    // 0x1800f327b: add rax, rcx
    rax = t137;

    // 0x1800f3282: mov r9, rdi
    r9 = v5110;

    // 0x1800f3292: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2972;

    // 0x1800f3299: sub rdi, rdx
    rdi = t138;

    // 0x1800f32a6: add rdi, rax
    rdi = t139;

    // 0x1800f32a9: mov rax, rdi
    rax = v5266;

    // 0x1800f32ac: imul rax, r8
    rax = t140;

    // 0x1800f32c0: sub rcx, rax
    rcx = t141;

    // 0x1800f32cd: add rsi, rcx
    rsi = t142;

    // 0x1800f32d0: imul rsi, r13
    rsi = v5307;

    // 0x1800f32d4: sub rdi, rax
    rdi = t143;

    // 0x1800f32d7: sub rdi, rsi
    rdi = t144;

    // 0x1800f32e7: add rax, r13
    rax = t145;

    // 0x1800f32ea: add rax, rsi
    rax = t146;

    // 0x1800f32ed: imul rdi, r10
    rdi = t147;

    // 0x1800f32f1: mov r8, r10
    r8 = v5218;

    // 0x1800f32f8: add rax, rdi
    rax = t148;

    // 0x1800f330f: mov rax, qword ptr [rbp - 0xd8]
    rax = v2985;

    // 0x1800f3316: sub rax, r11
    rax = t149;

    // 0x1800f3319: sub rax, r10
    rax = t150;

    // 0x1800f3326: add r11, rax
    r11 = t151;

    // 0x1800f3329: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3210;

    // 0x1800f3349: mov r9, r8
    r9 = v5365;

    // 0x1800f334c: or r9, rax
    r9 = v5475;

    // 0x1800f3352: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4347;

    // 0x1800f3356: or rax, rdi
    rax = v5492;

    // 0x1800f3359: imul rax, r12
    rax = t152;

    // 0x1800f336d: sub rsi, rax
    rsi = t153;

    // 0x1800f337a: add r8, rsi
    r8 = t154;

    // 0x1800f337d: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3024;

    // 0x1800f3384: sub rsi, rdx
    rsi = t155;

    // 0x1800f3391: add rsi, r15
    rsi = t156;

    // 0x1800f3397: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4232;

    // 0x1800f339b: mov r15, qword ptr [rbp - 0x40]
    r15 = v4258;

    // 0x1800f339f: or rdx, r15
    rdx = t157;

    // 0x1800f33a2: or rdx, rdi
    rdx = t158;

    // 0x1800f33a5: mov r12, rdi
    r12 = v5492;

    // 0x1800f33a8: imul rsi, rdx
    rsi = t159;

    // 0x1800f33ac: sub rcx, rsi
    rcx = t160;

    // 0x1800f33af: mov rdi, rsi
    rdi = v5588;

    // 0x1800f33bc: add rsi, rcx
    rsi = t161;

    // 0x1800f33c7: or r14, rdx
    r14 = v5579;

    // 0x1800f33db: imul r11, r14
    r11 = t162;

    // 0x1800f33df: add rcx, r11
    rcx = t163;

    // 0x1800f33e2: mov r10, qword ptr [rbp - 0x48]
    r10 = v2673;

    // 0x1800f33ed: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2954;

    // 0x1800f33f4: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2998;

    // 0x1800f33fb: sub rdx, rcx
    rdx = t164;

    // 0x1800f33fe: imul r9, rdx
    r9 = t165;

    // 0x1800f3402: add r9, rcx
    r9 = t166;

    // 0x1800f340c: imul r14, qword ptr [rbp - 0xd0]
    r14 = t167;

    // 0x1800f3414: add r14, rbx
    r14 = t168;

    // 0x1800f341e: add rax, qword ptr [rbp - 0x98]
    rax = t169;

    // 0x1800f3425: add rax, r8
    rax = v5728;

    // 0x1800f342f: add rdi, r13
    rdi = t170;

    // 0x1800f3432: add rdi, rsi
    rdi = v5755;

    // 0x1800f343c: mov r9, r10
    r9 = v5657;

    // 0x1800f3449: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3050;

    // 0x1800f3450: sub r8, rcx
    r8 = v5788;

    // 0x1800f3458: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3037;

    // 0x1800f345f: sbb rdx, rsi
    rdx = v5800;

    // 0x1800f3462: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3412;

    // 0x1800f3469: mov eax, dword ptr [rbp - 0x2c]
    rax = t171;

    // 0x1800f346c: and al, byte ptr [rbp - 1]
    rax = t172;

    // 0x1800f346f: movzx eax, al
    rax = t173;

    // 0x1800f3472: mov ebx, dword ptr [rbp - 0x30]
    rbx = t174;

    // 0x1800f3475: and ebx, eax
    rbx = t175;

    // 0x1800f3477: mov rax, rdi
    rax = v5812;

    // 0x1800f347d: or eax, ebx
    rax = t176;

    // 0x1800f347f: or eax, r12d
    rax = t177;

    // 0x1800f3482: mov r10, qword ptr [rbp - 0x70]
    r10 = v4879;

    // 0x1800f3486: or eax, r10d
    rax = t177;

    // 0x1800f348d: mov rdi, rdx
    rdi = v5878;

    // 0x1800f3493: add rdx, rdi
    rdx = v5882;

    // 0x1800f3496: add rax, rcx
    rax = v5786;

    // 0x1800f34aa: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3692;

    // 0x1800f34b1: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4378;

    // 0x1800f34b8: sub rdx, rcx
    rdx = t178;

    // 0x1800f34c5: add rax, rdx
    rax = t179;

    // 0x1800f34c8: imul rax, r12
    rax = t180;

    // 0x1800f34cc: add rax, rcx
    rax = t181;

    // 0x1800f34d9: sub rcx, rax
    rcx = t182;

    // 0x1800f34e1: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4823;

    // 0x1800f34e5: sub rdx, rax
    rdx = t183;

    // 0x1800f34e8: sub rdx, rcx
    rdx = v5985;

    // 0x1800f34eb: mov rsi, rdx
    rsi = v5993;

    // 0x1800f34f8: add rdx, rsi
    rdx = t184;

    // 0x1800f34ff: add rax, qword ptr [rbp - 0x58]
    rax = t185;

    // 0x1800f3503: add rax, rcx
    rax = v6017;

    // 0x1800f3510: add rcx, rax
    rcx = t186;

    // 0x1800f3513: add rcx, rdx
    rcx = v6035;

    // 0x1800f351d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4232;

    // 0x1800f3521: mov rax, rsi
    rax = v6062;

    // 0x1800f352e: imul rsi, rcx
    rsi = t187;

    // 0x1800f353c: add rcx, rsi
    rcx = t188;

    // 0x1800f353f: imul rcx, r15
    rcx = v6074;

    // 0x1800f354d: imul rax, rdx
    rax = t189;

    // 0x1800f3551: sub rsi, rcx
    rsi = t190;

    // 0x1800f3554: add rsi, rdx
    rsi = t191;

    // 0x1800f3557: imul rsi, qword ptr [rbp - 0x20]
    rsi = t192;

    // 0x1800f355c: add rax, qword ptr [rbp - 0x108]
    rax = t193;

    // 0x1800f3563: add rax, rcx
    rax = t194;

    // 0x1800f3566: add rax, rsi
    rax = t195;

    // 0x1800f3573: add rcx, rax
    rcx = t196;

    // 0x1800f3576: add rcx, qword ptr [rbp - 0x18]
    rcx = t197;

    // 0x1800f357a: mov r12, r9
    r12 = v5782;

    // 0x1800f3584: pop rbp
    rbp = v2057;

    // 0x1803e1543: mov rsp, r12
    rsp = v6154;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5102;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5224;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5378;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v5649;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5686;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5709;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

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
    rax = v5736;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v5763;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18004ef91: mov rsi, rcx
    rsi = v6196;

    // 0x18004ef94: movabs r14, 0x94d049bb133111eb
    r14 = 0x94d049bb133111eb;

    // 0x18004ef9e: mov r15, r9
    r15 = v6210;

    // 0x18004efa1: imul r15, r14
    r15 = t198;

    // 0x18004efa5: mov r11, r15
    r11 = v6334;

    // 0x18004efa8: shr r11, 0x20
    r11 = t199;

    // 0x18004efac: mov rcx, r15
    rcx = v6334;

    // 0x18004efaf: shr rcx, 0x3c
    rcx = t200;

    // 0x18004efb3: mov r10, r11
    r10 = v6340;

    // 0x18004efb6: shr r10, cl
    r10 = t201;

    // 0x18004efb9: mov rbx, rdx
    rbx = v6198;

    // 0x18004efbc: mov rdi, qword ptr [rsp + 0x70]
    rdi = v3679;

    // 0x18004efc1: shl rbx, 0x32
    rbx = t202;

    // 0x18004efc5: or rbx, r8
    rbx = t203;

    // 0x18004efcf: sub rdx, rax
    rdx = v6385;

    // 0x18004efd7: xor r10, r15
    r10 = t204;

    // 0x18004efda: imul r10, r14
    r10 = t205;

    // 0x18004efde: xor r10, r9
    r10 = t206;

    // 0x18004efe1: shr r11, cl
    r11 = t207;

    // 0x18004efe4: xor r11, r15
    r11 = t208;

    // 0x18004efe7: imul r11, r14
    r11 = t209;

    // 0x18004efeb: xor r11, r9
    r11 = t210;

    // 0x18004eff8: imul rax, r11
    rax = t211;

    // 0x18004f006: xor r8, r9
    r8 = t212;

    // 0x18004f009: xor r8, rax
    r8 = t213;

    // 0x18004f016: imul rax, r10
    rax = t214;

    // 0x18004f021: sub r9, rax
    r9 = t215;

    // 0x18004f024: mov rcx, rsi
    rcx = v6328;

    // 0x18004f027: mov rdx, rbx
    rdx = v6376;

    // 0x18004f02a: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t216;
    *(uint8_t*)0x7fff001fee4e = t217;
    *(uint8_t*)0x7fff001fee4d = t218;
    *(uint8_t*)0x7fff001fee4c = t219;
    *(uint8_t*)0x7fff001fee4b = t220;
    *(uint8_t*)0x7fff001fee4a = t221;
    *(uint8_t*)0x7fff001fee49 = t222;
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
    *(uint8_t*)0x7fff001fee7f = t223;
    *(uint8_t*)0x7fff001fee7e = t224;
    *(uint8_t*)0x7fff001fee7d = t225;
    *(uint8_t*)0x7fff001fee7c = t226;
    *(uint8_t*)0x7fff001fee7b = t227;
    *(uint8_t*)0x7fff001fee7a = t228;
    *(uint8_t*)0x7fff001fee79 = t229;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t230;
    *(uint8_t*)0x7fff001fee26 = t231;
    *(uint8_t*)0x7fff001fee25 = t232;
    *(uint8_t*)0x7fff001fee24 = t233;
    *(uint8_t*)0x7fff001fee23 = t234;
    *(uint8_t*)0x7fff001fee22 = t235;
    *(uint8_t*)0x7fff001fee21 = t236;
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
    *(uint8_t*)0x7fff001feebf = t237;
    *(uint8_t*)0x7fff001feebe = t238;
    *(uint8_t*)0x7fff001feebd = t239;
    *(uint8_t*)0x7fff001feebc = t240;
    *(uint8_t*)0x7fff001feebb = t241;
    *(uint8_t*)0x7fff001feeba = t242;
    *(uint8_t*)0x7fff001feeb9 = t243;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t244;
    *(uint8_t*)0x7fff001feec6 = t245;
    *(uint8_t*)0x7fff001feec5 = t246;
    *(uint8_t*)0x7fff001feec4 = t247;
    *(uint8_t*)0x7fff001feec3 = t248;
    *(uint8_t*)0x7fff001feec2 = t249;
    *(uint8_t*)0x7fff001feec1 = t250;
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
    *(uint8_t*)0x7fff001feee7 = t251;
    *(uint8_t*)0x7fff001feee6 = t252;
    *(uint8_t*)0x7fff001feee5 = t253;
    *(uint8_t*)0x7fff001feee4 = t254;
    *(uint8_t*)0x7fff001feee3 = t255;
    *(uint8_t*)0x7fff001feee2 = t256;
    *(uint8_t*)0x7fff001feee1 = t257;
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
    *(uint8_t*)0x7fff001feeff = t258;
    *(uint8_t*)0x7fff001feefe = t259;
    *(uint8_t*)0x7fff001feefd = t260;
    *(uint8_t*)0x7fff001feefc = t261;
    *(uint8_t*)0x7fff001feefb = t262;
    *(uint8_t*)0x7fff001feefa = t263;
    *(uint8_t*)0x7fff001feef9 = t264;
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
    *(uint8_t*)0x7fff001fef0f = t265;
    *(uint8_t*)0x7fff001fef0e = t266;
    *(uint8_t*)0x7fff001fef0d = t267;
    *(uint8_t*)0x7fff001fef0c = t268;
    *(uint8_t*)0x7fff001fef0b = t269;
    *(uint8_t*)0x7fff001fef0a = t270;
    *(uint8_t*)0x7fff001fef09 = t271;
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
    *(uint8_t*)0x7fff001fef37 = t272;
    *(uint8_t*)0x7fff001fef36 = t273;
    *(uint8_t*)0x7fff001fef35 = t274;
    *(uint8_t*)0x7fff001fef34 = t275;
    *(uint8_t*)0x7fff001fef33 = t276;
    *(uint8_t*)0x7fff001fef32 = t277;
    *(uint8_t*)0x7fff001fef31 = t278;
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
    *(uint8_t*)0x7fff001fef67 = t279;
    *(uint8_t*)0x7fff001fef66 = t280;
    *(uint8_t*)0x7fff001fef65 = t281;
    *(uint8_t*)0x7fff001fef64 = t282;
    *(uint8_t*)0x7fff001fef63 = t283;
    *(uint8_t*)0x7fff001fef62 = t284;
    *(uint8_t*)0x7fff001fef61 = t285;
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
    *(uint8_t*)0x7fff001fef7f = t286;
    *(uint8_t*)0x7fff001fef7e = t287;
    *(uint8_t*)0x7fff001fef7d = t288;
    *(uint8_t*)0x7fff001fef7c = t289;
    *(uint8_t*)0x7fff001fef7b = t290;
    *(uint8_t*)0x7fff001fef7a = t291;
    *(uint8_t*)0x7fff001fef79 = t292;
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
    *(uint8_t*)0x7fff001fefbf = t293;
    *(uint8_t*)0x7fff001fefbe = t294;
    *(uint8_t*)0x7fff001fefbd = t295;
    *(uint8_t*)0x7fff001fefbc = t296;
    *(uint8_t*)0x7fff001fefbb = t297;
    *(uint8_t*)0x7fff001fefba = t298;
    *(uint8_t*)0x7fff001fefb9 = t299;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c347b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1811c566d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1811c567e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1800f2a45: push rbp
    *(uint8_t*)0x7fff001fee37 = t293;
    *(uint8_t*)0x7fff001fee36 = t294;
    *(uint8_t*)0x7fff001fee35 = t295;
    *(uint8_t*)0x7fff001fee34 = t296;
    *(uint8_t*)0x7fff001fee33 = t297;
    *(uint8_t*)0x7fff001fee32 = t298;
    *(uint8_t*)0x7fff001fee31 = t299;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1800f2a54: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x14;
    *(uint8_t*)0x7fff001fedde = 0xfd;
    *(uint8_t*)0x7fff001feddd = 0x21;
    *(uint8_t*)0x7fff001feddc = 0xd3;
    *(uint8_t*)0x7fff001feddb = 0x5a;
    *(uint8_t*)0x7fff001fedda = 0x2f;
    *(uint8_t*)0x7fff001fedd9 = 0xf7;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x1800f2a62: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t300;
    *(uint8_t*)0x7fff001fee16 = t301;
    *(uint8_t*)0x7fff001fee15 = t302;
    *(uint8_t*)0x7fff001fee14 = t303;
    *(uint8_t*)0x7fff001fee13 = t304;
    *(uint8_t*)0x7fff001fee12 = t305;
    *(uint8_t*)0x7fff001fee11 = t306;
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x1800f2a8d: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x40ad261723ca23db;

    // 0x1800f2a93: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1800f2aa2: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x40ad261723ca23dc;

    // 0x1800f2af5: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v2941;

    // 0x1800f2b04: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t307;
    *(uint8_t*)0x7fff001fed46 = t308;
    *(uint8_t*)0x7fff001fed45 = t309;
    *(uint8_t*)0x7fff001fed44 = t310;
    *(uint8_t*)0x7fff001fed43 = t311;
    *(uint8_t*)0x7fff001fed42 = t312;
    *(uint8_t*)0x7fff001fed41 = t313;
    *(uint64_t*)0x7fff001fed40 = v2954;

    // 0x1800f2b13: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t314;
    *(uint8_t*)0x7fff001fed6e = t315;
    *(uint8_t*)0x7fff001fed6d = t316;
    *(uint8_t*)0x7fff001fed6c = t317;
    *(uint8_t*)0x7fff001fed6b = t318;
    *(uint8_t*)0x7fff001fed6a = t319;
    *(uint8_t*)0x7fff001fed69 = t320;
    *(uint64_t*)0x7fff001fed68 = v2972;

    // 0x1800f2b22: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t321;
    *(uint8_t*)0x7fff001fed5e = t322;
    *(uint8_t*)0x7fff001fed5d = t323;
    *(uint8_t*)0x7fff001fed5c = t324;
    *(uint8_t*)0x7fff001fed5b = t325;
    *(uint8_t*)0x7fff001fed5a = t326;
    *(uint8_t*)0x7fff001fed59 = t327;
    *(uint64_t*)0x7fff001fed58 = v2985;

    // 0x1800f2b31: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t328;
    *(uint8_t*)0x7fff001fed4e = t329;
    *(uint8_t*)0x7fff001fed4d = t330;
    *(uint8_t*)0x7fff001fed4c = t331;
    *(uint8_t*)0x7fff001fed4b = t332;
    *(uint8_t*)0x7fff001fed4a = t333;
    *(uint8_t*)0x7fff001fed49 = t334;
    *(uint64_t*)0x7fff001fed48 = v2998;

    // 0x1800f2b40: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3011;

    // 0x1800f2b4c: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t335;
    *(uint8_t*)0x7fff001fed56 = t336;
    *(uint8_t*)0x7fff001fed55 = t337;
    *(uint8_t*)0x7fff001fed54 = t338;
    *(uint8_t*)0x7fff001fed53 = t339;
    *(uint8_t*)0x7fff001fed52 = t340;
    *(uint8_t*)0x7fff001fed51 = t341;
    *(uint64_t*)0x7fff001fed50 = v3024;

    // 0x1800f2b5b: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3037;

    // 0x1800f2b6a: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3050;

    // 0x1800f2be6: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2868;

    // 0x1800f2bfa: movdqu xmmword ptr [rdx + rax], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x1800f2c05: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xff;
    *(uint8_t*)0x7fff001fed76 = 0xff;
    *(uint8_t*)0x7fff001fed75 = 0x80;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0xff;
    *(uint8_t*)0x7fff001fed72 = 0xe0;
    *(uint8_t*)0x7fff001fed71 = 0x10;
    *(uint64_t*)0x7fff001fed70 = v3210;

    // 0x1800f2c19: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x3d;
    *(uint8_t*)0x7fff001fed86 = 0xbc;
    *(uint8_t*)0x7fff001fed85 = 0x8a;
    *(uint8_t*)0x7fff001fed84 = 0x6b;
    *(uint8_t*)0x7fff001fed83 = 0x5d;
    *(uint8_t*)0x7fff001fed82 = 0x7b;
    *(uint8_t*)0x7fff001fed81 = 0x87;
    *(uint64_t*)0x7fff001fed80 = v3231;

    // 0x1800f2c5d: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x69;
    *(uint8_t*)0x7fff001fed96 = 0xf8;
    *(uint8_t*)0x7fff001fed95 = 0xa9;
    *(uint8_t*)0x7fff001fed94 = 0x29;
    *(uint8_t*)0x7fff001fed93 = 0x9a;
    *(uint8_t*)0x7fff001fed92 = 0x74;
    *(uint8_t*)0x7fff001fed91 = 0x5a;
    *(uint64_t*)0x7fff001fed90 = v3259;

    // 0x1800f2c67: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t342;
    *(uint8_t*)0x7fff001fed8e = t343;
    *(uint8_t*)0x7fff001fed8d = t344;
    *(uint8_t*)0x7fff001fed8c = t345;
    *(uint8_t*)0x7fff001fed8b = t346;
    *(uint8_t*)0x7fff001fed8a = t347;
    *(uint8_t*)0x7fff001fed89 = t348;
    *(uint64_t*)0x7fff001fed88 = v3329;

    // 0x1800f2c71: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t349;
    *(uint8_t*)0x7fff001fed66 = t350;
    *(uint8_t*)0x7fff001fed65 = t351;
    *(uint8_t*)0x7fff001fed64 = t352;
    *(uint8_t*)0x7fff001fed63 = t353;
    *(uint8_t*)0x7fff001fed62 = t354;
    *(uint8_t*)0x7fff001fed61 = t355;
    *(uint64_t*)0x7fff001fed60 = v3348;

    // 0x1800f2ca6: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xe0f40edbb7ccf066;

    // 0x1800f2cad: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3412;

    // 0x1800f2cc1: mov ecx, ebx
    *(bytes<0>*)<sym> = t356;

    // 0x1800f2cd0: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v3308;

    // 0x1800f2d6b: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x59;
    *(uint8_t*)0x7fff001feda6 = 0xa4;
    *(uint8_t*)0x7fff001feda5 = 0x10;
    *(uint8_t*)0x7fff001feda4 = 0xe6;
    *(uint8_t*)0x7fff001feda3 = 0x89;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x9b;
    *(uint64_t*)0x7fff001feda0 = v3643;

    // 0x1800f2d85: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v3671;

    // 0x1800f2d8f: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t357;
    *(uint8_t*)0x7fff001fed7e = t358;
    *(uint8_t*)0x7fff001fed7d = t359;
    *(uint8_t*)0x7fff001fed7c = t360;
    *(uint8_t*)0x7fff001fed7b = t361;
    *(uint8_t*)0x7fff001fed7a = t362;
    *(uint8_t*)0x7fff001fed79 = t363;
    *(uint64_t*)0x7fff001fed78 = v3692;

    // 0x1800f2db3: cmp rbx, rcx
    *(bytes<0>*)<sym> = t364;

    // 0x1800f2dba: mov r13d, r10d
    *(bytes<0>*)<sym> = t365;

    // 0x1800f2dbd: mov dword ptr [rbp - 0x30], r10d
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fee00 = t366;
    *(uint32_t*)0x7fff001fee00 = t365;

    // 0x1800f2df0: mov dword ptr [rcx + rdi], r8d
    *(uint8_t*)0x7fff001fed13 = 0x9a;
    *(uint8_t*)0x7fff001fed12 = 0xac;
    *(uint8_t*)0x7fff001fed11 = 0x65;
    *(uint32_t*)0x7fff001fed10 = 0x9aac6526;

    // 0x1800f2e08: cmp rbx, rcx
    *(bytes<0>*)<sym> = t367;

    // 0x1800f2e0e: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t368;
    *(uint8_t*)0x7fff001fee2f = t368;

    // 0x1800f2e40: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v3679;

    // 0x1800f2e4e: mov eax, ebx
    *(bytes<0>*)<sym> = t369;

    // 0x1800f2e5f: cmp r10, rcx
    *(bytes<0>*)<sym> = t370;

    // 0x1800f2e65: mov dword ptr [rbp - 0x2c], edx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = t371;
    *(uint32_t*)0x7fff001fee04 = t372;

    // 0x1800f2f1c: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t373;
    *(uint8_t*)0x7fff001fedb6 = t374;
    *(uint8_t*)0x7fff001fedb5 = t375;
    *(uint8_t*)0x7fff001fedb4 = t376;
    *(uint8_t*)0x7fff001fedb3 = t377;
    *(uint8_t*)0x7fff001fedb2 = t378;
    *(uint8_t*)0x7fff001fedb1 = t379;
    *(uint64_t*)0x7fff001fedb0 = v3480;

    // 0x1800f2f4f: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x1800f2f53: movzx eax, al
    *(bytes<0>*)<sym> = t380;
    *(bytes<0>*)<sym> = t381;

    // 0x1800f2f56: and eax, edx
    *(bytes<0>*)<sym> = t382;

    // 0x1800f2f58: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t383;
    *(uint8_t*)0x7fff001fee0e = t384;
    *(uint8_t*)0x7fff001fee0d = t385;
    *(uint8_t*)0x7fff001fee0c = t386;
    *(uint8_t*)0x7fff001fee0b = t387;
    *(uint8_t*)0x7fff001fee0a = t388;
    *(uint8_t*)0x7fff001fee09 = t389;
    *(uint64_t*)0x7fff001fee08 = v4232;

    // 0x1800f2f6a: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4258;

    // 0x1800f2fac: and edx, r10d
    *(bytes<0>*)<sym> = t390;

    // 0x1800f2fb2: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t391;
    *(uint8_t*)0x7fff001fee26 = t392;
    *(uint8_t*)0x7fff001fee25 = t393;
    *(uint8_t*)0x7fff001fee24 = t394;
    *(uint8_t*)0x7fff001fee23 = t395;
    *(uint8_t*)0x7fff001fee22 = t396;
    *(uint8_t*)0x7fff001fee21 = t397;
    *(uint64_t*)0x7fff001fee20 = v4347;

    // 0x1800f2fc0: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t398;
    *(uint8_t*)0x7fff001fedae = t399;
    *(uint8_t*)0x7fff001fedad = t400;
    *(uint8_t*)0x7fff001fedac = t401;
    *(uint8_t*)0x7fff001fedab = t402;
    *(uint8_t*)0x7fff001fedaa = t403;
    *(uint8_t*)0x7fff001feda9 = t404;
    *(uint64_t*)0x7fff001feda8 = v4378;

    // 0x1800f30b9: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4648;

    // 0x1800f3102: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x55a22ad3db92f00;

    // 0x1800f314f: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x27;
    *(uint8_t*)0x7fff001fedce = 0x62;
    *(uint8_t*)0x7fff001fedcd = 0x76;
    *(uint8_t*)0x7fff001fedcc = 0x48;
    *(uint8_t*)0x7fff001fedcb = 0x65;
    *(uint8_t*)0x7fff001fedca = 0x9d;
    *(uint8_t*)0x7fff001fedc9 = 0xa7;
    *(uint64_t*)0x7fff001fedc8 = v4823;

    // 0x1800f3190: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4879;

    // 0x1800f319a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t405;
    *(uint8_t*)0x7fff001fee1e = t406;
    *(uint8_t*)0x7fff001fee1d = t407;
    *(uint8_t*)0x7fff001fee1c = t408;
    *(uint8_t*)0x7fff001fee1b = t409;
    *(uint8_t*)0x7fff001fee1a = t410;
    *(uint8_t*)0x7fff001fee19 = t411;
    *(uint64_t*)0x7fff001fee18 = v4937;

    // 0x1800f3226: mov qword ptr [rdi], r11
    *(uint8_t*)0x7fff001fee47 = t412;
    *(uint8_t*)0x7fff001fee46 = t413;
    *(uint8_t*)0x7fff001fee45 = t414;
    *(uint8_t*)0x7fff001fee44 = t415;
    *(uint8_t*)0x7fff001fee43 = t416;
    *(uint8_t*)0x7fff001fee42 = t417;
    *(uint8_t*)0x7fff001fee41 = t418;
    *(uint64_t*)0x7fff001fee40 = v4945;

    // 0x1800f3229: mov qword ptr [rdi + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t419;
    *(uint8_t*)0x7fff001fee7e = t420;
    *(uint8_t*)0x7fff001fee7d = t421;
    *(uint8_t*)0x7fff001fee7c = t422;
    *(uint8_t*)0x7fff001fee7b = t423;
    *(uint8_t*)0x7fff001fee7a = t424;
    *(uint8_t*)0x7fff001fee79 = t425;
    *(uint64_t*)0x7fff001fee78 = v5102;

    // 0x1800f327e: mov qword ptr [rdi + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t426;
    *(uint8_t*)0x7fff001feebe = t427;
    *(uint8_t*)0x7fff001feebd = t428;
    *(uint8_t*)0x7fff001feebc = t429;
    *(uint8_t*)0x7fff001feebb = t430;
    *(uint8_t*)0x7fff001feeba = t431;
    *(uint8_t*)0x7fff001feeb9 = t432;
    *(uint64_t*)0x7fff001feeb8 = v5224;

    // 0x1800f32f4: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t433;
    *(uint8_t*)0x7fff001fee16 = t434;
    *(uint8_t*)0x7fff001fee15 = t435;
    *(uint8_t*)0x7fff001fee14 = t436;
    *(uint8_t*)0x7fff001fee13 = t395;
    *(uint8_t*)0x7fff001fee12 = t396;
    *(uint8_t*)0x7fff001fee11 = t397;
    *(uint64_t*)0x7fff001fee10 = v5218;

    // 0x1800f32fb: mov qword ptr [r9 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t437;
    *(uint8_t*)0x7fff001feec6 = t438;
    *(uint8_t*)0x7fff001feec5 = t439;
    *(uint8_t*)0x7fff001feec4 = t440;
    *(uint8_t*)0x7fff001feec3 = t441;
    *(uint8_t*)0x7fff001feec2 = t442;
    *(uint8_t*)0x7fff001feec1 = t443;
    *(uint64_t*)0x7fff001feec0 = v5378;

    // 0x1800f333a: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0xb6;
    *(uint8_t*)0x7fff001fedd6 = 0x38;
    *(uint8_t*)0x7fff001fedd5 = 0x3e;
    *(uint8_t*)0x7fff001fedd4 = 0xba;
    *(uint8_t*)0x7fff001fedd3 = 0x26;
    *(uint8_t*)0x7fff001fedd2 = 0x2f;
    *(uint8_t*)0x7fff001fedd1 = 0xfa;
    *(uint64_t*)0x7fff001fedd0 = v4960;

    // 0x1800f33e6: mov qword ptr [r10 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t444;
    *(uint8_t*)0x7fff001feefe = t445;
    *(uint8_t*)0x7fff001feefd = t446;
    *(uint8_t*)0x7fff001feefc = t447;
    *(uint8_t*)0x7fff001feefb = t448;
    *(uint8_t*)0x7fff001feefa = t449;
    *(uint8_t*)0x7fff001feef9 = t450;
    *(uint64_t*)0x7fff001feef8 = v5649;

    // 0x1800f3405: mov qword ptr [r10 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t451;
    *(uint8_t*)0x7fff001fef0e = t452;
    *(uint8_t*)0x7fff001fef0d = t453;
    *(uint8_t*)0x7fff001fef0c = t454;
    *(uint8_t*)0x7fff001fef0b = t455;
    *(uint8_t*)0x7fff001fef0a = t456;
    *(uint8_t*)0x7fff001fef09 = t457;
    *(uint64_t*)0x7fff001fef08 = v5686;

    // 0x1800f3417: mov qword ptr [r10 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t458;
    *(uint8_t*)0x7fff001fef36 = t459;
    *(uint8_t*)0x7fff001fef35 = t460;
    *(uint8_t*)0x7fff001fef34 = t461;
    *(uint8_t*)0x7fff001fef33 = t462;
    *(uint8_t*)0x7fff001fef32 = t463;
    *(uint8_t*)0x7fff001fef31 = t464;
    *(uint64_t*)0x7fff001fef30 = v5709;

    // 0x1800f3428: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t465;
    *(uint8_t*)0x7fff001fefb6 = t466;
    *(uint8_t*)0x7fff001fefb5 = t467;
    *(uint8_t*)0x7fff001fefb4 = t468;
    *(uint8_t*)0x7fff001fefb3 = t469;
    *(uint8_t*)0x7fff001fefb2 = t470;
    *(uint8_t*)0x7fff001fefb1 = t471;
    *(uint64_t*)0x7fff001fefb0 = v5736;

    // 0x1800f3435: mov qword ptr [r10 + 0x178], rdi
    *(uint8_t*)0x7fff001fefbf = t472;
    *(uint8_t*)0x7fff001fefbe = t473;
    *(uint8_t*)0x7fff001fefbd = t474;
    *(uint8_t*)0x7fff001fefbc = t475;
    *(uint8_t*)0x7fff001fefbb = t476;
    *(uint8_t*)0x7fff001fefba = t477;
    *(uint8_t*)0x7fff001fefb9 = t478;
    *(uint64_t*)0x7fff001fefb8 = v5763;

    // 0x1800f3469: mov eax, dword ptr [rbp - 0x2c]
    *(bytes<0>*)<sym> = t372;

    // 0x1800f346f: movzx eax, al
    *(bytes<0>*)<sym> = t479;
    *(bytes<0>*)<sym> = t480;

    // 0x1800f3472: mov ebx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t365;

    // 0x1800f3475: and ebx, eax
    *(bytes<0>*)<sym> = t481;

    // 0x1800f347d: or eax, ebx
    *(bytes<0>*)<sym> = t482;

    // 0x1800f347f: or eax, r12d
    *(bytes<0>*)<sym> = t483;

    // 0x1800f349c: mov qword ptr [r9 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v5897;

    // 0x1800f34a3: mov qword ptr [r9 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v5905;

    // 0x1800f3516: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t484;
    *(uint8_t*)0x7fff001fefde = t485;
    *(uint8_t*)0x7fff001fefdd = t486;
    *(uint8_t*)0x7fff001fefdc = t487;
    *(uint8_t*)0x7fff001fefdb = t488;
    *(uint8_t*)0x7fff001fefda = t489;
    *(uint8_t*)0x7fff001fefd9 = t490;
    *(uint64_t*)0x7fff001fefd8 = v6043;

    // 0x1803e1546: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x15;
    *(uint64_t*)0x7fff001fee38 = 0x1803e154b;

    // 0x1803e1553: call 0x18004ef86
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x15;
    *(uint64_t*)0x7fff001feff8 = 0x1803e1558;

    // 0x18004ef86: push r15
    *(uint8_t*)0x7fff001feff7 = t491;
    *(uint8_t*)0x7fff001feff6 = t492;
    *(uint8_t*)0x7fff001feff5 = t493;
    *(uint8_t*)0x7fff001feff4 = t494;
    *(uint8_t*)0x7fff001feff3 = t495;
    *(uint8_t*)0x7fff001feff2 = t496;
    *(uint8_t*)0x7fff001feff1 = t497;
    *(uint64_t*)0x7fff001feff0 = v6204;

    // 0x18004ef88: push r14
    *(uint8_t*)0x7fff001fefef = t498;
    *(uint8_t*)0x7fff001fefee = t499;
    *(uint8_t*)0x7fff001fefed = t500;
    *(uint8_t*)0x7fff001fefec = t501;
    *(uint8_t*)0x7fff001fefeb = t502;
    *(uint8_t*)0x7fff001fefea = t503;
    *(uint8_t*)0x7fff001fefe9 = t504;
    *(uint64_t*)0x7fff001fefe8 = v6208;

    // 0x18004ef8a: push rsi
    *(uint8_t*)0x7fff001fefe7 = t505;
    *(uint8_t*)0x7fff001fefe6 = t506;
    *(uint8_t*)0x7fff001fefe5 = t507;
    *(uint8_t*)0x7fff001fefe4 = t508;
    *(uint8_t*)0x7fff001fefe3 = t509;
    *(uint8_t*)0x7fff001fefe2 = t510;
    *(uint8_t*)0x7fff001fefe1 = t511;
    *(uint64_t*)0x7fff001fefe0 = v6224;

    // 0x18004ef8b: push rdi
    *(uint8_t*)0x7fff001fefdf = t512;
    *(uint8_t*)0x7fff001fefde = t513;
    *(uint8_t*)0x7fff001fefdd = t514;
    *(uint8_t*)0x7fff001fefdc = t515;
    *(uint8_t*)0x7fff001fefdb = t516;
    *(uint8_t*)0x7fff001fefda = t517;
    *(uint8_t*)0x7fff001fefd9 = t518;
    *(uint64_t*)0x7fff001fefd8 = v6182;

    // 0x18004ef8c: push rbx
    *(uint8_t*)0x7fff001fefd7 = t519;
    *(uint8_t*)0x7fff001fefd6 = t520;
    *(uint8_t*)0x7fff001fefd5 = t521;
    *(uint8_t*)0x7fff001fefd4 = t522;
    *(uint8_t*)0x7fff001fefd3 = t523;
    *(uint8_t*)0x7fff001fefd2 = t524;
    *(uint8_t*)0x7fff001fefd1 = t525;
    *(uint64_t*)0x7fff001fefd0 = v6216;

    // 0x18004efd2: cmp rbx, rdx
    *(bytes<0>*)<sym> = v6376;

    // 0x18004f02a: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x4;
    *(uint8_t*)0x7fff001fefa9 = 0xf0;
    *(uint64_t*)0x7fff001fefa8 = 0x18004f02d;

    // 0xb2b78af244a8f7aa: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t526;
    *(uint8_t*)0x8cd45d918063b97a = t526;

    // 0xb2b78af244a8f7ac: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t527;
    *(uint8_t*)0x8cd45d918063b97a = t527;

    // 0xb2b78af244a8f7ae: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t528;
    *(uint8_t*)0x8cd45d918063b97a = t528;

    // 0xb2b78af244a8f7b0: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t529;
    *(uint8_t*)0x8cd45d918063b97a = t529;

    // 0xb2b78af244a8f7b2: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t530;
    *(uint8_t*)0x8cd45d918063b97a = t530;

    // 0xb2b78af244a8f7b4: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t531;
    *(uint8_t*)0x8cd45d918063b97a = t531;

    // 0xb2b78af244a8f7b6: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t532;
    *(uint8_t*)0x8cd45d918063b97a = t532;

    // 0xb2b78af244a8f7b8: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t533;
    *(uint8_t*)0x8cd45d918063b97a = t533;

    // 0xb2b78af244a8f7ba: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t534;
    *(uint8_t*)0x8cd45d918063b97a = t534;

    // 0xb2b78af244a8f7bc: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t535;
    *(uint8_t*)0x8cd45d918063b97a = t535;

    // 0xb2b78af244a8f7be: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t536;
    *(uint8_t*)0x8cd45d918063b97a = t536;

    // 0xb2b78af244a8f7c0: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t537;
    *(uint8_t*)0x8cd45d918063b97a = t537;

    // 0xb2b78af244a8f7c2: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t538;
    *(uint8_t*)0x8cd45d918063b97a = t538;

    // 0xb2b78af244a8f7c4: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t539;
    *(uint8_t*)0x8cd45d918063b97a = t539;

    // 0xb2b78af244a8f7c6: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t540;
    *(uint8_t*)0x8cd45d918063b97a = t540;

    // 0xb2b78af244a8f7c8: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t541;
    *(uint8_t*)0x8cd45d918063b97a = t541;

    // 0xb2b78af244a8f7ca: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t542;
    *(uint8_t*)0x8cd45d918063b97a = t542;

    // 0xb2b78af244a8f7cc: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t543;
    *(uint8_t*)0x8cd45d918063b97a = t543;

    // 0xb2b78af244a8f7ce: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t544;
    *(uint8_t*)0x8cd45d918063b97a = t544;

    // 0xb2b78af244a8f7d0: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t545;
    *(uint8_t*)0x8cd45d918063b97a = t545;

    // 0xb2b78af244a8f7d2: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t546;
    *(uint8_t*)0x8cd45d918063b97a = t546;

    // 0xb2b78af244a8f7d4: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t547;
    *(uint8_t*)0x8cd45d918063b97a = t547;

    // 0xb2b78af244a8f7d6: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t548;
    *(uint8_t*)0x8cd45d918063b97a = t548;

    // 0xb2b78af244a8f7d8: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t549;
    *(uint8_t*)0x8cd45d918063b97a = t549;

    // 0xb2b78af244a8f7da: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t550;
    *(uint8_t*)0x8cd45d918063b97a = t550;

    // 0xb2b78af244a8f7dc: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t551;
    *(uint8_t*)0x8cd45d918063b97a = t551;

    // 0xb2b78af244a8f7de: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t552;
    *(uint8_t*)0x8cd45d918063b97a = t552;

    // 0xb2b78af244a8f7e0: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t553;
    *(uint8_t*)0x8cd45d918063b97a = t553;

    // 0xb2b78af244a8f7e2: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t554;
    *(uint8_t*)0x8cd45d918063b97a = t554;

    // 0xb2b78af244a8f7e4: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t555;
    *(uint8_t*)0x8cd45d918063b97a = t555;

    // 0xb2b78af244a8f7e6: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t556;
    *(uint8_t*)0x8cd45d918063b97a = t556;

    // 0xb2b78af244a8f7e8: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t557;
    *(uint8_t*)0x8cd45d918063b97a = t557;

    // 0xb2b78af244a8f7ea: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t558;
    *(uint8_t*)0x8cd45d918063b97a = t558;

    // 0xb2b78af244a8f7ec: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t559;
    *(uint8_t*)0x8cd45d918063b97a = t559;

    // 0xb2b78af244a8f7ee: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t560;
    *(uint8_t*)0x8cd45d918063b97a = t560;

    // 0xb2b78af244a8f7f0: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t561;
    *(uint8_t*)0x8cd45d918063b97a = t561;

    // 0xb2b78af244a8f7f2: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t562;
    *(uint8_t*)0x8cd45d918063b97a = t562;

    // 0xb2b78af244a8f7f4: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t563;
    *(uint8_t*)0x8cd45d918063b97a = t563;

    // 0xb2b78af244a8f7f6: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t564;
    *(uint8_t*)0x8cd45d918063b97a = t564;

    // 0xb2b78af244a8f7f8: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t565;
    *(uint8_t*)0x8cd45d918063b97a = t565;

    // 0xb2b78af244a8f7fa: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t566;
    *(uint8_t*)0x8cd45d918063b97a = t566;

    // 0xb2b78af244a8f7fc: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t567;
    *(uint8_t*)0x8cd45d918063b97a = t567;

    // 0xb2b78af244a8f7fe: add byte ptr [rax], al
    *(uint8_t*)0x8cd45d918063b97a = t568;
    *(uint8_t*)0x8cd45d918063b97a = t568;
```
