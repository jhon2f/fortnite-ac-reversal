# Devirtualized pseudocode — chain bdll_1803e10ab

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e10ab` |
| seed | `0xf69cc5f700a98fdc` |
| insns_emulated | `788` |
| expected_insns | `696` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 697 |
| raw mem_writes | 1037 |
| stmts after lifting | 1734 |
| constant-only writes before fold | 918 |
| constant-only writes after fold  | 918 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 418 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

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
    t1 = (v3393 + v3385)
    t2 = (v3414 + v3385)
    t3 = (v3497 + v3478)
    t4 = (v3518 + v3478)
    t5 = (v3435 + v2247)
    t6 = (v3718 ^ v3716)
    t7 = (v3720 * v3716)
    t8 = (v3731 >> 0x3c)
    t9 = (v3740 >> 0x20)
   t10 = (v3742 >> (zext<64>(extract<7:0>(v3733)) & 0x3f))
   t11 = (v3749 ^ v3727)
   t12 = (v3878 * v3716)
   t13 = (v3891 ^ v3889)
   t14 = (v3893 * v3889)
   t15 = (v3904 >> 0x3c)
   t16 = (v3913 >> 0x20)
   t17 = (v3915 >> (zext<64>(extract<7:0>(v3906)) & 0x3f))
   t18 = (v3922 ^ v3900)
   t19 = (v3929 * v3889)
   t20 = (v3936 ^ v3885)
   t21 = (v3949 ^ v3947)
   t22 = (v3951 * v3947)
   t23 = (v3962 >> 0x3c)
   t24 = (v3971 >> 0x20)
   t25 = (v3973 >> (zext<64>(extract<7:0>(v3964)) & 0x3f))
   t26 = (v3987 ^ v3940)
   t27 = (v3980 ^ v3958)
   t28 = (v3996 * v3947)
   t29 = (v4003 ^ v3885)
   t30 = (v4014 ^ v4007)
   t31 = (v4016 | v3989)
   t32 = (v4032 ^ v4030)
   t33 = (v4034 * v4030)
   t34 = (v4045 >> 0x3c)
   t35 = (v4054 >> 0x20)
   t36 = (v4056 >> (zext<64>(extract<7:0>(v4047)) & 0x3f))
   t37 = (v4063 ^ v4041)
   t38 = (v4070 * v4030)
   t39 = (v4077 ^ v3885)
   t40 = (v4088 ^ v4081)
   t41 = (v4090 | v4023)
   t42 = concat(0x0, ((v4153 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v4159)
   t44 = (v4182 ^ v4180)
   t45 = (v4184 * v4180)
   t46 = (v4195 >> 0x3c)
   t47 = (v4204 >> 0x20)
   t48 = (v4206 >> (zext<64>(extract<7:0>(v4197)) & 0x3f))
   t49 = (v4213 ^ v4191)
   t50 = (v4220 * v4180)
   t51 = (v4227 ^ v3885)
   t52 = (v4231 - v4238)
   t53 = (v4254 + v4246)
   t54 = (v4256 * v4167)
   t55 = (v4264 + v4238)
   t56 = (v4278 ^ v4276)
   t57 = (v4280 * v4276)
   t58 = (v4291 >> 0x3c)
   t59 = (v4300 >> 0x20)
   t60 = (v4302 >> (zext<64>(extract<7:0>(v4293)) & 0x3f))
   t61 = (v4318 ^ v4316)
   t62 = (v4320 * v4316)
   t63 = (v4331 >> 0x3c)
   t64 = (v4340 >> 0x20)
   t65 = (v4342 >> (zext<64>(extract<7:0>(v4333)) & 0x3f))
   t66 = (v4309 ^ v4287)
   t67 = (v4356 * v4276)
   t68 = (v4349 ^ v4327)
   t69 = (v4367 * v4316)
   t70 = (v4374 ^ v4363)
   t71 = (v4385 ^ v4378)
   t72 = (v4396 ^ v4394)
   t73 = (v4398 * v4394)
   t74 = (v4409 >> 0x3c)
   t75 = (v4418 >> 0x20)
   t76 = (v4420 >> (zext<64>(extract<7:0>(v4411)) & 0x3f))
   t77 = (v4427 ^ v4405)
   t78 = (v4434 * v4394)
   t79 = (v4441 ^ v4363)
   t80 = (v4452 ^ v4445)
   t81 = (v4463 ^ v4461)
   t82 = (v4476 * v4461)
   t83 = (v4487 >> 0x3c)
   t84 = (v4496 >> 0x20)
   t85 = (v4498 >> (zext<64>(extract<7:0>(v4489)) & 0x3f))
   t86 = (v4454 | v4387)
   t87 = (v4505 ^ v4483)
   t88 = (v4519 * v4461)
   t89 = (v4526 ^ v4363)
   t90 = (v4537 ^ v4530)
   t91 = (v4557 - v4268)
   t92 = (v4539 | v4512)
   t93 = concat(0x0, ((v4589 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v4595)
   t95 = (v4616 ^ v4614)
   t96 = (v4618 * v4614)
   t97 = (v4629 >> 0x3c)
   t98 = (v4638 >> 0x20)
   t99 = (v4640 >> (zext<64>(extract<7:0>(v4631)) & 0x3f))
  t100 = (v4647 ^ v4625)
  t101 = (v4654 * v4614)
  t102 = (v4661 ^ v4363)
  t103 = (v4672 - v4268)
  t104 = (v4674 - v4580)
  t105 = (v4690 + v4682)
  t106 = (v4692 * v4596)
  t107 = (v4580 + v4885)
  t108 = (v4902 + v4268)
  t109 = (v4912 - v4904)
  t110 = (v5114 - v4268)
  t111 = (v5116 - v4580)
  t112 = (v5124 - v4885)
  t113 = (v5148 + v5140)
  t114 = (v4904 + v3767)
  t115 = (v5174 + v5166)
  t116 = (v5250 * v5258)
  t117 = (v5240 - v5260)
  t118 = (v5283 + v5275)
  t119 = (v5310 | v5258)
  t120 = (v5326 - v5324)
  t121 = (v5328 * v5317)
  t122 = (v5340 - v5324)
  t123 = (v5342 - v5336)
  t124 = (v5350 * v5358)
  t125 = (v5360 + v5336)
  t126 = (v4665 - v5409)
  t127 = (v5419 + v5411)
  t128 = (v5421 * v5358)
  t129 = (v5433 - v5429)
  t130 = (v5449 + v5441)
  t131 = (v5275 - v5295)
  t132 = (v5478 + v5470)
  t133 = (v5480 * v5358)
  t134 = (v5470 - v5488)
  t135 = (v5511 + v5503)
  t136 = (v5535 + v5527)
  t137 = (v5556 - v5547)
  t138 = (v5558 * v5317)
  t139 = (v5372 * v5317)
  t140 = (v5585 - v3780)
  t141 = (v5587 * v5317)
  t142 = (v5317 | v5358)
  t143 = (v5617 - v5547)
  t144 = (v5619 * v5610)
  t145 = (v5642 * v5644)
  t146 = (v5401 - v5646)
  t147 = (v5644 - v5646)
  t148 = (v5324 + v5364)
  t149 = -(v5364)
  t150 = (v5818 - v5547)
  t151 = (v5820 - v5566)
  t152 = (v5836 * v5844)
  t153 = (v5850 - v5566)
  t154 = (v5852 - v5846)
  t155 = (v5566 + v5828)
  t156 = (v5868 + v5846)
  t157 = (v5917 - v5919)
  t158 = (v5921 * v5844)
  t159 = (v5650 - v5919)
  t160 = (v5933 - v5929)
  t161 = (v5919 + v5909)
  t162 = (v5949 + v5929)
  t163 = (v5646 + v5909)
  t164 = (v6025 - v6023)
  t165 = (v6027 - v6035)
  t166 = (v6037 * v5844)
  t167 = (v6045 + v6035)
  t168 = (v6023 + v6049)
  t169 = -(v6049)
  t170 = (v5800 - v6096)
  t171 = (v6096 + v5828)
  t172 = (v6139 + v5429)
  t173 = (v6157 + v6155)
  t174 = (v6200 + v5260)
  t175 = (v6208 + v5295)
  t176 = (v6216 + v5488)
  t177 = (v6248 + v6240)
  t178 = (v6250 + v5188)
  t179 = (v6412 * v6410)
  t180 = (v6418 >> 0x20)
  t181 = (v6427 >> 0x3c)
  t182 = (v6420 >> (zext<64>(extract<7:0>(v6429)) & 0x3f))
  t183 = (v6436 ^ v6414)
  t184 = (v6443 * v6410)
  t185 = (v6450 ^ v6408)
  t186 = (v6461 * v6454)
  t187 = (v6467 ^ v6463)
  t188 = (v6454 * v6484)
  t189 = (v6490 ^ v6486)
  t190 = (v6509 * v6406)
  t191 = extract<127:64>((zext<?>(v6509) * zext<?>(v6406)))
  t192 = extract<63:0>(bvudiv(concat(v6512, v6511), zext<?>(v6298)))
  t193 = extract<63:0>(bvurem(concat(v6512, v6511), zext<?>(v6298)))
  t194 = extract<63:56>(v2059)
  t195 = extract<55:48>(v2059)
  t196 = extract<47:40>(v2059)
  t197 = extract<39:32>(v2059)
  t198 = extract<31:24>(v2059)
  t199 = extract<23:16>(v2059)
  t200 = extract<15:8>(v2059)
  t201 = extract<63:56>(v2050)
  t202 = extract<55:48>(v2050)
  t203 = extract<47:40>(v2050)
  t204 = extract<39:32>(v2050)
  t205 = extract<31:24>(v2050)
  t206 = extract<23:16>(v2050)
  t207 = extract<15:8>(v2050)
  t208 = extract<63:56>(v2056)
  t209 = extract<55:48>(v2056)
  t210 = extract<47:40>(v2056)
  t211 = extract<39:32>(v2056)
  t212 = extract<31:24>(v2056)
  t213 = extract<23:16>(v2056)
  t214 = extract<15:8>(v2056)
  t215 = extract<63:56>(v2048)
  t216 = extract<55:48>(v2048)
  t217 = extract<47:40>(v2048)
  t218 = extract<39:32>(v2048)
  t219 = extract<31:24>(v2048)
  t220 = extract<23:16>(v2048)
  t221 = extract<15:8>(v2048)
  t222 = extract<63:56>(v2049)
  t223 = extract<55:48>(v2049)
  t224 = extract<47:40>(v2049)
  t225 = extract<39:32>(v2049)
  t226 = extract<31:24>(v2049)
  t227 = extract<23:16>(v2049)
  t228 = extract<15:8>(v2049)
  t229 = extract<63:56>(v2055)
  t230 = extract<55:48>(v2055)
  t231 = extract<47:40>(v2055)
  t232 = extract<39:32>(v2055)
  t233 = extract<31:24>(v2055)
  t234 = extract<23:16>(v2055)
  t235 = extract<15:8>(v2055)
  t236 = extract<63:56>(v2054)
  t237 = extract<55:48>(v2054)
  t238 = extract<47:40>(v2054)
  t239 = extract<39:32>(v2054)
  t240 = extract<31:24>(v2054)
  t241 = extract<23:16>(v2054)
  t242 = extract<15:8>(v2054)
  t243 = extract<63:56>(v2051)
  t244 = extract<55:48>(v2051)
  t245 = extract<47:40>(v2051)
  t246 = extract<39:32>(v2051)
  t247 = extract<31:24>(v2051)
  t248 = extract<23:16>(v2051)
  t249 = extract<15:8>(v2051)
  t250 = extract<63:56>(v2247)
  t251 = extract<55:48>(v2247)
  t252 = extract<47:40>(v2247)
  t253 = extract<39:32>(v2247)
  t254 = extract<31:24>(v2247)
  t255 = extract<23:16>(v2247)
  t256 = extract<15:8>(v2247)
  t257 = extract<63:56>(v2058)
  t258 = extract<55:48>(v2058)
  t259 = extract<47:40>(v2058)
  t260 = extract<39:32>(v2058)
  t261 = extract<31:24>(v2058)
  t262 = extract<23:16>(v2058)
  t263 = extract<15:8>(v2058)
  t264 = extract<63:56>(v2053)
  t265 = extract<55:48>(v2053)
  t266 = extract<47:40>(v2053)
  t267 = extract<39:32>(v2053)
  t268 = extract<31:24>(v2053)
  t269 = extract<23:16>(v2053)
  t270 = extract<15:8>(v2053)
  t271 = extract<63:56>(v2057)
  t272 = extract<55:48>(v2057)
  t273 = extract<47:40>(v2057)
  t274 = extract<39:32>(v2057)
  t275 = extract<31:24>(v2057)
  t276 = extract<23:16>(v2057)
  t277 = extract<15:8>(v2057)
  t278 = extract<63:56>(v3395)
  t279 = extract<55:48>(v3395)
  t280 = extract<47:40>(v3395)
  t281 = extract<39:32>(v3395)
  t282 = extract<31:24>(v3395)
  t283 = extract<23:16>(v3395)
  t284 = extract<15:8>(v3395)
  t285 = extract<63:56>(v3416)
  t286 = extract<55:48>(v3416)
  t287 = extract<47:40>(v3416)
  t288 = extract<39:32>(v3416)
  t289 = extract<31:24>(v3416)
  t290 = extract<23:16>(v3416)
  t291 = extract<15:8>(v3416)
  t292 = extract<63:56>(v3499)
  t293 = extract<55:48>(v3499)
  t294 = extract<47:40>(v3499)
  t295 = extract<39:32>(v3499)
  t296 = extract<31:24>(v3499)
  t297 = extract<23:16>(v3499)
  t298 = extract<15:8>(v3499)
  t299 = extract<63:56>(v3520)
  t300 = extract<55:48>(v3520)
  t301 = extract<47:40>(v3520)
  t302 = extract<39:32>(v3520)
  t303 = extract<31:24>(v3520)
  t304 = extract<23:16>(v3520)
  t305 = extract<15:8>(v3520)
  t306 = extract<63:56>(v3539)
  t307 = extract<55:48>(v3539)
  t308 = extract<47:40>(v3539)
  t309 = extract<39:32>(v3539)
  t310 = extract<31:24>(v3539)
  t311 = extract<23:16>(v3539)
  t312 = extract<15:8>(v3539)
  t313 = extract<63:56>(v3780)
  t314 = extract<55:48>(v3780)
  t315 = extract<47:40>(v3780)
  t316 = extract<39:32>(v3780)
  t317 = extract<31:24>(v3780)
  t318 = extract<23:16>(v3780)
  t319 = extract<15:8>(v3780)
  t320 = extract<63:56>(v3793)
  t321 = extract<55:48>(v3793)
  t322 = extract<47:40>(v3793)
  t323 = extract<39:32>(v3793)
  t324 = extract<31:24>(v3793)
  t325 = extract<23:16>(v3793)
  t326 = extract<15:8>(v3793)
  t327 = extract<63:56>(v3806)
  t328 = extract<55:48>(v3806)
  t329 = extract<47:40>(v3806)
  t330 = extract<39:32>(v3806)
  t331 = extract<31:24>(v3806)
  t332 = extract<23:16>(v3806)
  t333 = extract<15:8>(v3806)
  t334 = extract<63:56>(v3832)
  t335 = extract<55:48>(v3832)
  t336 = extract<47:40>(v3832)
  t337 = extract<39:32>(v3832)
  t338 = extract<31:24>(v3832)
  t339 = extract<23:16>(v3832)
  t340 = extract<15:8>(v3832)
  t341 = (extract<31:0>(v4157) & 0x1)
  t342 = extract<63:56>(v4160)
  t343 = extract<55:48>(v4160)
  t344 = extract<47:40>(v4160)
  t345 = extract<39:32>(v4160)
  t346 = extract<31:24>(v4159)
  t347 = extract<23:16>(v4159)
  t348 = extract<15:8>(v4159)
  t349 = extract<63:56>(v3714)
  t350 = extract<55:48>(v3714)
  t351 = extract<47:40>(v3714)
  t352 = extract<39:32>(v3714)
  t353 = extract<31:24>(v3714)
  t354 = extract<23:16>(v3714)
  t355 = extract<15:8>(v3714)
  t356 = (extract<31:0>(v4593) & 0x1)
  t357 = extract<63:56>(v4596)
  t358 = extract<55:48>(v4596)
  t359 = extract<47:40>(v4596)
  t360 = extract<39:32>(v4596)
  t361 = extract<31:24>(v4595)
  t362 = extract<23:16>(v4595)
  t363 = extract<15:8>(v4595)
  t364 = extract<63:56>(v5188)
  t365 = extract<55:48>(v5188)
  t366 = extract<47:40>(v5188)
  t367 = extract<39:32>(v5188)
  t368 = extract<31:24>(v5188)
  t369 = extract<23:16>(v5188)
  t370 = extract<15:8>(v5188)
  t371 = extract<63:56>(v5260)
  t372 = extract<55:48>(v5260)
  t373 = extract<47:40>(v5260)
  t374 = extract<39:32>(v5260)
  t375 = extract<31:24>(v5260)
  t376 = extract<23:16>(v5260)
  t377 = extract<15:8>(v5260)
  t378 = extract<63:56>(v5295)
  t379 = extract<55:48>(v5295)
  t380 = extract<47:40>(v5295)
  t381 = extract<39:32>(v5295)
  t382 = extract<31:24>(v5295)
  t383 = extract<23:16>(v5295)
  t384 = extract<15:8>(v5295)
  t385 = extract<63:56>(v5451)
  t386 = extract<55:48>(v5451)
  t387 = extract<47:40>(v5451)
  t388 = extract<39:32>(v5451)
  t389 = extract<31:24>(v5451)
  t390 = extract<23:16>(v5451)
  t391 = extract<15:8>(v5451)
  t392 = extract<63:56>(v5488)
  t393 = extract<55:48>(v5488)
  t394 = extract<47:40>(v5488)
  t395 = extract<39:32>(v5488)
  t396 = extract<31:24>(v5488)
  t397 = extract<23:16>(v5488)
  t398 = extract<15:8>(v5488)
  t399 = extract<63:56>(v5570)
  t400 = extract<55:48>(v5570)
  t401 = extract<47:40>(v5570)
  t402 = extract<39:32>(v5570)
  t403 = extract<31:24>(v5570)
  t404 = extract<23:16>(v5570)
  t405 = extract<15:8>(v5570)
  t406 = extract<63:56>(v5595)
  t407 = extract<55:48>(v5595)
  t408 = extract<47:40>(v5595)
  t409 = extract<39:32>(v5595)
  t410 = extract<31:24>(v5595)
  t411 = extract<23:16>(v5595)
  t412 = extract<15:8>(v5595)
  t413 = extract<63:56>(v5627)
  t414 = extract<55:48>(v5627)
  t415 = extract<47:40>(v5627)
  t416 = extract<39:32>(v5627)
  t417 = extract<31:24>(v5627)
  t418 = extract<23:16>(v5627)
  t419 = extract<15:8>(v5627)
  t420 = extract<63:56>(v5757)
  t421 = extract<55:48>(v5757)
  t422 = extract<47:40>(v5757)
  t423 = extract<39:32>(v5757)
  t424 = extract<31:24>(v5757)
  t425 = extract<23:16>(v5757)
  t426 = extract<15:8>(v5757)
  t427 = extract<63:56>(v5747)
  t428 = extract<55:48>(v5747)
  t429 = extract<47:40>(v5747)
  t430 = extract<39:32>(v5747)
  t431 = extract<31:24>(v5747)
  t432 = extract<23:16>(v5747)
  t433 = extract<15:8>(v5747)
  t434 = extract<63:56>(v5888)
  t435 = extract<55:48>(v5888)
  t436 = extract<47:40>(v5888)
  t437 = extract<39:32>(v5888)
  t438 = extract<31:24>(v5888)
  t439 = extract<23:16>(v5888)
  t440 = extract<15:8>(v5888)
  t441 = extract<63:56>(v5969)
  t442 = extract<55:48>(v5969)
  t443 = extract<47:40>(v5969)
  t444 = extract<39:32>(v5969)
  t445 = extract<31:24>(v5969)
  t446 = extract<23:16>(v5969)
  t447 = extract<15:8>(v5969)
  t448 = extract<63:56>(v6004)
  t449 = extract<55:48>(v6004)
  t450 = extract<47:40>(v6004)
  t451 = extract<39:32>(v6004)
  t452 = extract<31:24>(v6004)
  t453 = extract<23:16>(v6004)
  t454 = extract<15:8>(v6004)
  t455 = extract<63:56>(v6077)
  t456 = extract<55:48>(v6077)
  t457 = extract<47:40>(v6077)
  t458 = extract<39:32>(v6077)
  t459 = extract<31:24>(v6077)
  t460 = extract<23:16>(v6077)
  t461 = extract<15:8>(v6077)
  t462 = extract<63:56>(v6118)
  t463 = extract<55:48>(v6118)
  t464 = extract<47:40>(v6118)
  t465 = extract<39:32>(v6118)
  t466 = extract<31:24>(v6118)
  t467 = extract<23:16>(v6118)
  t468 = extract<15:8>(v6118)
  t469 = extract<63:56>(v6167)
  t470 = extract<55:48>(v6167)
  t471 = extract<47:40>(v6167)
  t472 = extract<39:32>(v6167)
  t473 = extract<31:24>(v6167)
  t474 = extract<23:16>(v6167)
  t475 = extract<15:8>(v6167)
  t476 = extract<63:56>(v6334)
  t477 = extract<55:48>(v6334)
  t478 = extract<47:40>(v6334)
  t479 = extract<39:32>(v6334)
  t480 = extract<31:24>(v6334)
  t481 = extract<23:16>(v6334)
  t482 = extract<15:8>(v6334)
  t483 = extract<63:56>(v6292)
  t484 = extract<55:48>(v6292)
  t485 = extract<47:40>(v6292)
  t486 = extract<39:32>(v6292)
  t487 = extract<31:24>(v6292)
  t488 = extract<23:16>(v6292)
  t489 = extract<15:8>(v6292)
  t490 = extract<63:56>(v6326)
  t491 = extract<55:48>(v6326)
  t492 = extract<47:40>(v6326)
  t493 = extract<39:32>(v6326)
  t494 = extract<31:24>(v6326)
  t495 = extract<23:16>(v6326)
  t496 = extract<15:8>(v6326)
  t497 = (v6320 & v6469)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181770732: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1800f3798: mov rbp, rsp
    rbp = v2770;

    // 0x1800f37a2: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x1800f37a7: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1800f37ce: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x1800f37f3: imul rdx, rax
    rdx = v2845;

    // 0x1800f382b: imul rcx, r9
    rcx = v2903;

    // 0x1800f382f: mov rbx, r9
    rbx = v2874;

    // 0x1800f384a: mov r10, r9
    r10 = v2945;

    // 0x1800f385a: mov r9, rdi
    r9 = v2794;

    // 0x1800f3874: mov r13, r10
    r13 = v2947;

    // 0x1800f3888: add rdx, rdi
    rdx = v3022;

    // 0x1800f389c: mov rdi, r8
    rdi = v2792;

    // 0x1800f38b2: imul rsi, rax
    rsi = v3069;

    // 0x1800f38c3: mov r14, r9
    r14 = v2958;

    // 0x1800f38cc: mov r11, r12
    r11 = v2673;

    // 0x1800f38dc: imul r12, rbx
    r12 = v3112;

    // 0x1800f38ed: mov rdi, r15
    rdi = v2824;

    // 0x1800f38f0: xor rdi, rsi
    rdi = v3132;

    // 0x1800f38f7: mov rcx, rdi
    rcx = v3143;

    // 0x1800f38fe: mov r8, rdi
    r8 = v3143;

    // 0x1800f390b: mov rbx, r8
    rbx = v3172;

    // 0x1800f3918: mov r9, r15
    r9 = v2824;

    // 0x1800f391b: xor r9, r8
    r9 = v3181;

    // 0x1800f3922: mov rcx, r9
    rcx = v3192;

    // 0x1800f3929: mov rdi, r9
    rdi = v3192;

    // 0x1800f3948: mov r8, r15
    r8 = v2824;

    // 0x1800f394b: xor r8, rsi
    r8 = v3236;

    // 0x1800f3952: mov rcx, r8
    rcx = v3247;

    // 0x1800f3959: mov r9, r8
    r9 = v3247;

    // 0x1800f3984: mov r9, r15
    r9 = v2824;

    // 0x1800f3987: xor r9, rsi
    r9 = v3303;

    // 0x1800f398e: mov rcx, r9
    rcx = v3314;

    // 0x1800f3995: mov r10, r9
    r10 = v3314;

    // 0x1800f39b6: mov r9, qword ptr [r11 + 0xc0]
    r9 = v2398;

    // 0x1800f39d1: mov r10, qword ptr [r11 + 0x138]
    r10 = v2053;

    // 0x1800f39d8: add r10, rsi
    r10 = t1;

    // 0x1800f39df: mov r10, qword ptr [r11 + 0x78]
    r10 = v2048;

    // 0x1800f39e3: add r10, rsi
    r10 = t2;

    // 0x1800f39ed: mov r10, rsi
    r10 = v3385;

    // 0x1800f3a1c: mov rsi, qword ptr [r11 + 0x80]
    rsi = v2049;

    // 0x1800f3a23: add rsi, r9
    rsi = t3;

    // 0x1800f3a2d: mov rsi, qword ptr [r11 + 0xa0]
    rsi = v2055;

    // 0x1800f3a34: add rsi, r9
    rsi = t4;

    // 0x1800f3a3b: add r10, qword ptr [r11 + 0xf0]
    r10 = t5;

    // 0x1800f3a7f: mov r9, r15
    r9 = v2824;

    // 0x1800f3a82: xor r9, r8
    r9 = v3635;

    // 0x1800f3a89: mov rcx, r9
    rcx = v3646;

    // 0x1800f3a90: mov r10, r9
    r10 = v3646;

    // 0x1800f3ab7: mov r10, rdi
    r10 = v3710;

    // 0x1800f3aba: mov r13, qword ptr [r11 + 0xb8]
    r13 = v2054;

    // 0x1800f3acb: mov r9, r13
    r9 = v3714;

    // 0x1800f3ace: xor r9, r8
    r9 = t6;

    // 0x1800f3ad1: imul r9, r8
    r9 = t7;

    // 0x1800f3ad5: mov rcx, r9
    rcx = v3727;

    // 0x1800f3ad8: shr rcx, 0x3c
    rcx = t8;

    // 0x1800f3adc: mov rdi, r9
    rdi = v3727;

    // 0x1800f3adf: shr rdi, 0x20
    rdi = t9;

    // 0x1800f3ae3: shr rdi, cl
    rdi = t10;

    // 0x1800f3aed: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x1800f3af4: mov rcx, qword ptr [r11 + 8]
    rcx = v2059;

    // 0x1800f3afc: mov rcx, qword ptr [r11 + 0x38]
    rcx = v2050;

    // 0x1800f3b07: mov rcx, qword ptr [r11 + 0xc8]
    rcx = v2051;

    // 0x1800f3b20: mov rcx, qword ptr [r11 + 0x120]
    rcx = v2058;

    // 0x1800f3b3f: mov r11, r10
    r11 = v3858;

    // 0x1800f3b46: xor rdi, r9
    rdi = t11;

    // 0x1800f3b49: imul rdi, r8
    rdi = t12;

    // 0x1800f3b57: mov r9, r13
    r9 = v3714;

    // 0x1800f3b5a: xor r9, r8
    r9 = t13;

    // 0x1800f3b5d: imul r9, r8
    r9 = t14;

    // 0x1800f3b61: mov rcx, r9
    rcx = v3900;

    // 0x1800f3b64: shr rcx, 0x3c
    rcx = t15;

    // 0x1800f3b68: mov rdx, r9
    rdx = v3900;

    // 0x1800f3b6b: shr rdx, 0x20
    rdx = t16;

    // 0x1800f3b6f: shr rdx, cl
    rdx = t17;

    // 0x1800f3b72: xor rdx, r9
    rdx = t18;

    // 0x1800f3b75: imul rdx, r8
    rdx = t19;

    // 0x1800f3b79: xor rdx, rdi
    rdx = t20;

    // 0x1800f3b86: mov r9, r13
    r9 = v3714;

    // 0x1800f3b89: xor r9, r8
    r9 = t21;

    // 0x1800f3b8c: imul r9, r8
    r9 = t22;

    // 0x1800f3b90: mov rcx, r9
    rcx = v3958;

    // 0x1800f3b93: shr rcx, 0x3c
    rcx = t23;

    // 0x1800f3b97: mov r10, r9
    r10 = v3958;

    // 0x1800f3b9a: shr r10, 0x20
    r10 = t24;

    // 0x1800f3b9e: shr r10, cl
    r10 = t25;

    // 0x1800f3bab: xor rcx, rdx
    rcx = t26;

    // 0x1800f3bae: xor r10, r9
    r10 = t27;

    // 0x1800f3bb1: imul r10, r8
    r10 = t28;

    // 0x1800f3bb5: xor r10, rdi
    r10 = t29;

    // 0x1800f3bc2: xor r8, r10
    r8 = t30;

    // 0x1800f3bc5: or r8, rcx
    r8 = t31;

    // 0x1800f3bd2: mov r9, r13
    r9 = v3714;

    // 0x1800f3bd5: xor r9, rdx
    r9 = t32;

    // 0x1800f3bd8: imul r9, rdx
    r9 = t33;

    // 0x1800f3bdc: mov rcx, r9
    rcx = v4041;

    // 0x1800f3bdf: shr rcx, 0x3c
    rcx = t34;

    // 0x1800f3be3: mov r10, r9
    r10 = v4041;

    // 0x1800f3be6: shr r10, 0x20
    r10 = t35;

    // 0x1800f3bea: shr r10, cl
    r10 = t36;

    // 0x1800f3bed: xor r10, r9
    r10 = t37;

    // 0x1800f3bf0: imul r10, rdx
    r10 = t38;

    // 0x1800f3bf4: xor r10, rdi
    r10 = t39;

    // 0x1800f3c01: xor rcx, r10
    rcx = t40;

    // 0x1800f3c1b: sub rdx, rsi
    rdx = v4121;

    // 0x1800f3c29: imul rdx, r9
    rdx = v4123;

    // 0x1800f3c2d: or rcx, r8
    rcx = t41;

    // 0x1800f3c35: sete cl
    rcx = t42;

    // 0x1800f3c38: and ecx, eax
    rcx = t43;

    // 0x1800f3c3a: mov r10, rcx
    r10 = v4160;

    // 0x1800f3c4e: mov r8, r13
    r8 = v3714;

    // 0x1800f3c51: xor r8, rax
    r8 = t44;

    // 0x1800f3c54: imul r8, rax
    r8 = t45;

    // 0x1800f3c58: mov rcx, r8
    rcx = v4191;

    // 0x1800f3c5b: shr rcx, 0x3c
    rcx = t46;

    // 0x1800f3c5f: mov r9, r8
    r9 = v4191;

    // 0x1800f3c62: shr r9, 0x20
    r9 = t47;

    // 0x1800f3c66: shr r9, cl
    r9 = t48;

    // 0x1800f3c69: xor r9, r8
    r9 = t49;

    // 0x1800f3c6c: imul r9, rax
    r9 = t50;

    // 0x1800f3c70: xor r9, rdi
    r9 = t51;

    // 0x1800f3c73: add rdx, rsi
    rdx = v4144;

    // 0x1800f3c76: sub r9, rdx
    r9 = t52;

    // 0x1800f3c83: add r11, r9
    r11 = t53;

    // 0x1800f3c86: imul r11, r10
    r11 = t54;

    // 0x1800f3c8a: add r11, rdx
    r11 = t55;

    // 0x1800f3c97: mov rsi, r13
    rsi = v3714;

    // 0x1800f3c9a: xor rsi, rdx
    rsi = t56;

    // 0x1800f3c9d: imul rsi, rdx
    rsi = t57;

    // 0x1800f3ca1: mov rcx, rsi
    rcx = v4287;

    // 0x1800f3ca4: shr rcx, 0x3c
    rcx = t58;

    // 0x1800f3ca8: mov rax, rsi
    rax = v4287;

    // 0x1800f3cab: shr rax, 0x20
    rax = t59;

    // 0x1800f3caf: shr rax, cl
    rax = t60;

    // 0x1800f3cbc: mov r8, r13
    r8 = v3714;

    // 0x1800f3cbf: xor r8, rdi
    r8 = t61;

    // 0x1800f3cc2: imul r8, rdi
    r8 = t62;

    // 0x1800f3cc6: mov rcx, r8
    rcx = v4327;

    // 0x1800f3cc9: shr rcx, 0x3c
    rcx = t63;

    // 0x1800f3ccd: mov r9, r8
    r9 = v4327;

    // 0x1800f3cd0: shr r9, 0x20
    r9 = t64;

    // 0x1800f3cd4: shr r9, cl
    r9 = t65;

    // 0x1800f3cd7: xor rax, rsi
    rax = t66;

    // 0x1800f3cda: imul rax, rdx
    rax = t67;

    // 0x1800f3cde: xor r9, r8
    r9 = t68;

    // 0x1800f3ce1: imul r9, rdi
    r9 = t69;

    // 0x1800f3ce5: xor r9, rax
    r9 = t70;

    // 0x1800f3cf2: xor rdx, r9
    rdx = t71;

    // 0x1800f3cff: mov rdi, r13
    rdi = v3714;

    // 0x1800f3d02: xor rdi, rsi
    rdi = t72;

    // 0x1800f3d05: imul rdi, rsi
    rdi = t73;

    // 0x1800f3d09: mov rcx, rdi
    rcx = v4405;

    // 0x1800f3d0c: shr rcx, 0x3c
    rcx = t74;

    // 0x1800f3d10: mov r8, rdi
    r8 = v4405;

    // 0x1800f3d13: shr r8, 0x20
    r8 = t75;

    // 0x1800f3d17: shr r8, cl
    r8 = t76;

    // 0x1800f3d1a: xor r8, rdi
    r8 = t77;

    // 0x1800f3d1d: imul r8, rsi
    r8 = t78;

    // 0x1800f3d21: xor r8, rax
    r8 = t79;

    // 0x1800f3d2e: xor rsi, r8
    rsi = t80;

    // 0x1800f3d3b: mov r8, r13
    r8 = v3714;

    // 0x1800f3d45: xor r8, rdi
    r8 = t81;

    // 0x1800f3d48: imul r8, rdi
    r8 = t82;

    // 0x1800f3d4c: mov rcx, r8
    rcx = v4483;

    // 0x1800f3d4f: shr rcx, 0x3c
    rcx = t83;

    // 0x1800f3d53: mov r9, r8
    r9 = v4483;

    // 0x1800f3d56: shr r9, 0x20
    r9 = t84;

    // 0x1800f3d5a: shr r9, cl
    r9 = t85;

    // 0x1800f3d5d: or rsi, rdx
    rsi = t86;

    // 0x1800f3d60: xor r9, r8
    r9 = t87;

    // 0x1800f3d63: imul r9, rdi
    r9 = t88;

    // 0x1800f3d67: xor r9, rax
    r9 = t89;

    // 0x1800f3d74: xor rcx, r9
    rcx = t90;

    // 0x1800f3d77: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2874;

    // 0x1800f3d8a: sub r8, r11
    r8 = t91;

    // 0x1800f3d97: imul r8, rdx
    r8 = v4559;

    // 0x1800f3d9b: or rcx, rsi
    rcx = t92;

    // 0x1800f3da4: sete r14b
    r14 = t93;

    // 0x1800f3da8: and r14d, edi
    r14 = t94;

    // 0x1800f3db9: mov rsi, r13
    rsi = v3714;

    // 0x1800f3dbc: xor rsi, rdx
    rsi = t95;

    // 0x1800f3dbf: imul rsi, rdx
    rsi = t96;

    // 0x1800f3dc3: mov rcx, rsi
    rcx = v4625;

    // 0x1800f3dc6: shr rcx, 0x3c
    rcx = t97;

    // 0x1800f3dca: mov r10, rsi
    r10 = v4625;

    // 0x1800f3dcd: shr r10, 0x20
    r10 = t98;

    // 0x1800f3dd1: shr r10, cl
    r10 = t99;

    // 0x1800f3dd4: xor r10, rsi
    r10 = t100;

    // 0x1800f3dd7: imul r10, rdx
    r10 = t101;

    // 0x1800f3ddb: xor r10, rax
    r10 = t102;

    // 0x1800f3dde: mov rax, r10
    rax = v4665;

    // 0x1800f3de1: sub rax, r11
    rax = t103;

    // 0x1800f3de4: sub rax, r8
    rax = t104;

    // 0x1800f3df1: add rsi, rax
    rsi = t105;

    // 0x1800f3dfe: mov r9, r15
    r9 = v2824;

    // 0x1800f3e01: xor r9, rdi
    r9 = v4700;

    // 0x1800f3e08: mov rcx, r9
    rcx = v4711;

    // 0x1800f3e0f: mov rdx, r9
    rdx = v4711;

    // 0x1800f3e23: mov r13, r15
    r13 = v2824;

    // 0x1800f3e26: xor r13, rbx
    r13 = v4740;

    // 0x1800f3e2d: mov rcx, r13
    rcx = v4751;

    // 0x1800f3e34: mov rax, r13
    rax = v4751;

    // 0x1800f3e66: mov r9, r15
    r9 = v2824;

    // 0x1800f3e69: xor r9, rdx
    r9 = v4818;

    // 0x1800f3e70: mov rcx, r9
    rcx = v4829;

    // 0x1800f3e77: mov rbx, r9
    rbx = v4829;

    // 0x1800f3e98: imul rsi, r14
    rsi = t106;

    // 0x1800f3e9c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3090;

    // 0x1800f3ea2: mov r14, qword ptr [rbp - 0x20]
    r14 = v2947;

    // 0x1800f3ea9: lea rdx, [r8 + rsi]
    rdx = t107;

    // 0x1800f3ead: add rdx, r11
    rdx = t108;

    // 0x1800f3eba: sub r13, rdx
    r13 = t109;

    // 0x1800f3ee0: mov r14, r15
    r14 = v2824;

    // 0x1800f3ee3: xor r14, rdi
    r14 = v4955;

    // 0x1800f3eea: mov rcx, r14
    rcx = v4966;

    // 0x1800f3ef1: mov rbx, r14
    rbx = v4966;

    // 0x1800f3f15: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3560;

    // 0x1800f3f21: mov r12, r14
    r12 = v5034;

    // 0x1800f3f2e: xor r15, rbx
    r15 = v5038;

    // 0x1800f3f35: mov rcx, r15
    rcx = v5047;

    // 0x1800f3f3c: mov r14, r15
    r14 = v5047;

    // 0x1800f3f5b: mov rax, r14
    rax = v5107;

    // 0x1800f3f5e: sub rax, r11
    rax = t110;

    // 0x1800f3f61: sub rax, r8
    rax = t111;

    // 0x1800f3f64: sub rax, rsi
    rax = t112;

    // 0x1800f3f67: sub rax, r13
    rax = v5132;

    // 0x1800f3f74: add rcx, rax
    rcx = t113;

    // 0x1800f3f77: add rdx, qword ptr [rbp - 0x78]
    rdx = t114;

    // 0x1800f3f7b: add rdx, r13
    rdx = v5158;

    // 0x1800f3f88: add rax, rdx
    rax = t115;

    // 0x1800f3f8f: add rax, rcx
    rax = v5176;

    // 0x1800f3faf: add rax, r13
    rax = v5213;

    // 0x1800f3fb2: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4131;

    // 0x1800f3fb9: imul rax, rcx
    rax = v5215;

    // 0x1800f3fd4: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4160;

    // 0x1800f3fdb: imul rax, rdx
    rax = t116;

    // 0x1800f3fe6: sub r13, rax
    r13 = t117;

    // 0x1800f3ff3: add rsi, r13
    rsi = t118;

    // 0x1800f3ff6: mov rax, qword ptr [rbp - 0xa8]
    rax = v4567;

    // 0x1800f3ffd: imul rsi, rax
    rsi = v5285;

    // 0x1800f4005: or rax, rcx
    rax = v5293;

    // 0x1800f4008: or rax, rdx
    rax = t119;

    // 0x1800f400b: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3832;

    // 0x1800f4012: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3714;

    // 0x1800f4019: sub rcx, r12
    rcx = t120;

    // 0x1800f401c: imul rcx, rax
    rcx = t121;

    // 0x1800f4020: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3793;

    // 0x1800f4027: sub r8, r12
    r8 = t122;

    // 0x1800f402a: sub r8, rcx
    r8 = t123;

    // 0x1800f402d: mov r15, qword ptr [rbp - 0x10]
    r15 = v4596;

    // 0x1800f4031: imul r8, r15
    r8 = t124;

    // 0x1800f4035: add r8, rcx
    r8 = t125;

    // 0x1800f4038: add rdi, qword ptr [rbp - 0x28]
    rdi = v3478;

    // 0x1800f4046: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3090;

    // 0x1800f405e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3591;

    // 0x1800f4062: sub r10, rcx
    r10 = t126;

    // 0x1800f406f: add r11, r10
    r11 = t127;

    // 0x1800f4072: imul r11, r15
    r11 = t128;

    // 0x1800f4079: sub r14, r11
    r14 = t129;

    // 0x1800f4086: add rcx, r14
    rcx = t130;

    // 0x1800f408d: sub r13, rsi
    r13 = t131;

    // 0x1800f409a: add rcx, r13
    rcx = t132;

    // 0x1800f409d: imul rcx, r15
    rcx = t133;

    // 0x1800f40a5: sub r13, rcx
    r13 = t134;

    // 0x1800f40b2: add r14, r13
    r14 = t135;

    // 0x1800f40b5: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4922;

    // 0x1800f40c0: sub r13, r14
    r13 = v5503;

    // 0x1800f40cd: add r10, r13
    r10 = t136;

    // 0x1800f40dd: mov r13, rdx
    r13 = v5382;

    // 0x1800f40e0: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3395;

    // 0x1800f40e4: sub rsi, rcx
    rsi = t137;

    // 0x1800f40e7: imul rsi, rax
    rsi = t138;

    // 0x1800f40eb: imul rdi, rax
    rdi = t139;

    // 0x1800f40f3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3819;

    // 0x1800f40f7: sub rdx, qword ptr [rbp - 0x70]
    rdx = t140;

    // 0x1800f40fb: imul rdx, rax
    rdx = t141;

    // 0x1800f4103: or rax, r15
    rax = t142;

    // 0x1800f4106: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3539;

    // 0x1800f410a: sub rdx, rcx
    rdx = t143;

    // 0x1800f410d: imul rdx, rax
    rdx = t144;

    // 0x1800f4115: mov r15, rax
    r15 = v5610;

    // 0x1800f4118: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3520;

    // 0x1800f411c: imul r15, rdx
    r15 = t145;

    // 0x1800f4120: mov rdi, r9
    rdi = v5401;

    // 0x1800f4123: sub r9, r15
    r9 = t146;

    // 0x1800f4126: mov rax, rbx
    rax = v5521;

    // 0x1800f412d: sub rdx, r15
    rdx = t147;

    // 0x1800f4130: sub rdx, r9
    rdx = v5666;

    // 0x1800f4133: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5078;

    // 0x1800f413f: mov rdx, qword ptr [rbp - 8]
    rdx = v5451;

    // 0x1800f414f: or rbx, rax
    rbx = v5660;

    // 0x1800f4152: add r12, r8
    r12 = t148;

    // 0x1800f4155: neg r8
    r8 = t149;

    // 0x1800f415c: add r8, r12
    r8 = v5727;

    // 0x1800f415f: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3108;

    // 0x1800f4166: mov rax, qword ptr [rbp - 0x18]
    rax = v5188;

    // 0x1800f41a1: mov rax, qword ptr [rbp - 0xe8]
    rax = v3416;

    // 0x1800f41a8: sub rax, rcx
    rax = t150;

    // 0x1800f41ae: sub rax, rsi
    rax = t151;

    // 0x1800f41b1: mov r8, qword ptr [rbp - 0x10]
    r8 = v4596;

    // 0x1800f41b5: imul rax, r8
    rax = t152;

    // 0x1800f41b9: mov rcx, r13
    rcx = v5800;

    // 0x1800f41bc: sub rcx, rsi
    rcx = t153;

    // 0x1800f41bf: sub rcx, rax
    rcx = t154;

    // 0x1800f41c2: add rsi, rdx
    rsi = t155;

    // 0x1800f41c5: add rsi, rax
    rsi = t156;

    // 0x1800f41cc: add rsi, rcx
    rsi = v5876;

    // 0x1800f41e5: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3499;

    // 0x1800f41ec: mov rax, qword ptr [rbp - 0x30]
    rax = v5570;

    // 0x1800f41f0: sub rsi, rax
    rsi = t157;

    // 0x1800f41f3: imul rsi, r8
    rsi = t158;

    // 0x1800f41f7: sub rdi, rax
    rdi = t159;

    // 0x1800f41fa: sub rdi, rsi
    rdi = t160;

    // 0x1800f41fd: add rax, rcx
    rax = t161;

    // 0x1800f4200: add rax, rsi
    rax = t162;

    // 0x1800f4207: add rax, rdi
    rax = v5957;

    // 0x1800f4212: add r15, rcx
    r15 = t163;

    // 0x1800f4215: add r15, r9
    r15 = v5988;

    // 0x1800f4218: add r15, qword ptr [rbp - 0x48]
    r15 = v5996;

    // 0x1800f4224: mov rax, qword ptr [rbp - 0x70]
    rax = v3780;

    // 0x1800f4228: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3806;

    // 0x1800f422f: sub rcx, rax
    rcx = t164;

    // 0x1800f4232: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5595;

    // 0x1800f4236: sub rcx, rsi
    rcx = t165;

    // 0x1800f4239: imul rcx, r8
    rcx = t166;

    // 0x1800f423d: add rcx, rsi
    rcx = t167;

    // 0x1800f4240: add rax, rcx
    rax = t168;

    // 0x1800f4243: neg rcx
    rcx = t169;

    // 0x1800f424a: add rcx, rax
    rcx = v6057;

    // 0x1800f4255: mov rax, qword ptr [rbp - 0x40]
    rax = v5627;

    // 0x1800f4259: sub r13, rax
    r13 = t170;

    // 0x1800f4260: add rax, rdx
    rax = t171;

    // 0x1800f4263: add rax, r13
    rax = v6110;

    // 0x1800f426e: mov rax, qword ptr [rbp - 0x68]
    rax = v3591;

    // 0x1800f4276: add rax, r11
    rax = t172;

    // 0x1800f4279: mov rcx, rax
    rcx = v6147;

    // 0x1800f4286: add rax, rcx
    rax = t173;

    // 0x1800f4289: add rax, qword ptr [rbp - 8]
    rax = v6159;

    // 0x1800f42a4: add rax, qword ptr [rbp - 0x100]
    rax = v2792;

    // 0x1800f42b2: add rax, qword ptr [rbp - 0x88]
    rax = t174;

    // 0x1800f42b9: add rax, qword ptr [rbp - 0x80]
    rax = t175;

    // 0x1800f42bd: add rax, qword ptr [rbp - 0x28]
    rax = t176;

    // 0x1800f42c1: add rax, r14
    rax = v6224;

    // 0x1800f42c4: add rax, r10
    rax = v6232;

    // 0x1800f42d1: add rcx, rax
    rcx = t177;

    // 0x1800f42d4: add rcx, qword ptr [rbp - 0x18]
    rcx = t178;

    // 0x1800f42df: pop rbp
    rbp = v2057;

    // 0x1803cdb4c: mov rsp, r12
    rsp = v5755;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5747;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5888;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5969;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6004;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6077;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6118;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6308;

    // 0x18014a178: mov rax, rcx
    rax = v6306;

    // 0x18014a185: mov rsi, rcx
    rsi = v6306;

    // 0x18014a188: imul rsi, r11
    rsi = t179;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6414;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t180;

    // 0x18014a193: mov rcx, rsi
    rcx = v6414;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t181;

    // 0x18014a19a: shr rdx, cl
    rdx = t182;

    // 0x18014a19d: xor rdx, rsi
    rdx = t183;

    // 0x18014a1a0: imul rdx, r11
    rdx = t184;

    // 0x18014a1a4: xor rdx, rax
    rdx = t185;

    // 0x18014a1b1: imul rax, rdx
    rax = t186;

    // 0x18014a1bf: xor rcx, rax
    rcx = t187;

    // 0x18014a1d1: imul rdx, rax
    rdx = t188;

    // 0x18014a1df: xor rsi, rdx
    rsi = t189;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6469;

    // 0x18014a1ea: mov rax, r11
    rax = v6499;

    // 0x18014a1ed: mul r10
    rax = t190;
    rdx = t191;

    // 0x18014a1f0: div r8
    rax = t192;
    rdx = t193;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t194;
    *(uint8_t*)0x7fff001fee4e = t195;
    *(uint8_t*)0x7fff001fee4d = t196;
    *(uint8_t*)0x7fff001fee4c = t197;
    *(uint8_t*)0x7fff001fee4b = t198;
    *(uint8_t*)0x7fff001fee4a = t199;
    *(uint8_t*)0x7fff001fee49 = t200;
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
    *(uint8_t*)0x7fff001fee7f = t201;
    *(uint8_t*)0x7fff001fee7e = t202;
    *(uint8_t*)0x7fff001fee7d = t203;
    *(uint8_t*)0x7fff001fee7c = t204;
    *(uint8_t*)0x7fff001fee7b = t205;
    *(uint8_t*)0x7fff001fee7a = t206;
    *(uint8_t*)0x7fff001fee79 = t207;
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
    *(uint8_t*)0x7fff001fee27 = t208;
    *(uint8_t*)0x7fff001fee26 = t209;
    *(uint8_t*)0x7fff001fee25 = t210;
    *(uint8_t*)0x7fff001fee24 = t211;
    *(uint8_t*)0x7fff001fee23 = t212;
    *(uint8_t*)0x7fff001fee22 = t213;
    *(uint8_t*)0x7fff001fee21 = t214;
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
    *(uint8_t*)0x7fff001feebf = t215;
    *(uint8_t*)0x7fff001feebe = t216;
    *(uint8_t*)0x7fff001feebd = t217;
    *(uint8_t*)0x7fff001feebc = t218;
    *(uint8_t*)0x7fff001feebb = t219;
    *(uint8_t*)0x7fff001feeba = t220;
    *(uint8_t*)0x7fff001feeb9 = t221;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t222;
    *(uint8_t*)0x7fff001feec6 = t223;
    *(uint8_t*)0x7fff001feec5 = t224;
    *(uint8_t*)0x7fff001feec4 = t225;
    *(uint8_t*)0x7fff001feec3 = t226;
    *(uint8_t*)0x7fff001feec2 = t227;
    *(uint8_t*)0x7fff001feec1 = t228;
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
    *(uint8_t*)0x7fff001feee7 = t229;
    *(uint8_t*)0x7fff001feee6 = t230;
    *(uint8_t*)0x7fff001feee5 = t231;
    *(uint8_t*)0x7fff001feee4 = t232;
    *(uint8_t*)0x7fff001feee3 = t233;
    *(uint8_t*)0x7fff001feee2 = t234;
    *(uint8_t*)0x7fff001feee1 = t235;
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
    *(uint8_t*)0x7fff001feeff = t236;
    *(uint8_t*)0x7fff001feefe = t237;
    *(uint8_t*)0x7fff001feefd = t238;
    *(uint8_t*)0x7fff001feefc = t239;
    *(uint8_t*)0x7fff001feefb = t240;
    *(uint8_t*)0x7fff001feefa = t241;
    *(uint8_t*)0x7fff001feef9 = t242;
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
    *(uint8_t*)0x7fff001fef0f = t243;
    *(uint8_t*)0x7fff001fef0e = t244;
    *(uint8_t*)0x7fff001fef0d = t245;
    *(uint8_t*)0x7fff001fef0c = t246;
    *(uint8_t*)0x7fff001fef0b = t247;
    *(uint8_t*)0x7fff001fef0a = t248;
    *(uint8_t*)0x7fff001fef09 = t249;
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
    *(uint8_t*)0x7fff001fef37 = t250;
    *(uint8_t*)0x7fff001fef36 = t251;
    *(uint8_t*)0x7fff001fef35 = t252;
    *(uint8_t*)0x7fff001fef34 = t253;
    *(uint8_t*)0x7fff001fef33 = t254;
    *(uint8_t*)0x7fff001fef32 = t255;
    *(uint8_t*)0x7fff001fef31 = t256;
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
    *(uint8_t*)0x7fff001fef67 = t257;
    *(uint8_t*)0x7fff001fef66 = t258;
    *(uint8_t*)0x7fff001fef65 = t259;
    *(uint8_t*)0x7fff001fef64 = t260;
    *(uint8_t*)0x7fff001fef63 = t261;
    *(uint8_t*)0x7fff001fef62 = t262;
    *(uint8_t*)0x7fff001fef61 = t263;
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
    *(uint8_t*)0x7fff001fef7f = t264;
    *(uint8_t*)0x7fff001fef7e = t265;
    *(uint8_t*)0x7fff001fef7d = t266;
    *(uint8_t*)0x7fff001fef7c = t267;
    *(uint8_t*)0x7fff001fef7b = t268;
    *(uint8_t*)0x7fff001fef7a = t269;
    *(uint8_t*)0x7fff001fef79 = t270;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t271;
    *(uint8_t*)0x7fff001fefbe = t272;
    *(uint8_t*)0x7fff001fefbd = t273;
    *(uint8_t*)0x7fff001fefbc = t274;
    *(uint8_t*)0x7fff001fefbb = t275;
    *(uint8_t*)0x7fff001fefba = t276;
    *(uint8_t*)0x7fff001fefb9 = t277;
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

    // 0x1803e10c2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181770743: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181770754: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1800f3797: push rbp
    *(uint8_t*)0x7fff001fee37 = t271;
    *(uint8_t*)0x7fff001fee36 = t272;
    *(uint8_t*)0x7fff001fee35 = t273;
    *(uint8_t*)0x7fff001fee34 = t274;
    *(uint8_t*)0x7fff001fee33 = t275;
    *(uint8_t*)0x7fff001fee32 = t276;
    *(uint8_t*)0x7fff001fee31 = t277;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1800f37c8: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x7c6f1dcd64473c8c;

    // 0x1800f3804: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x386de183126ca29a;

    // 0x1800f3832: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2874;

    // 0x1800f3843: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xe080f0ce9e137326;

    // 0x1800f3877: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2947;

    // 0x1800f387e: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x7f;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xb6;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x1800f39bd: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v3370;

    // 0x1800f39db: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t278;
    *(uint8_t*)0x7fff001fee06 = t279;
    *(uint8_t*)0x7fff001fee05 = t280;
    *(uint8_t*)0x7fff001fee04 = t281;
    *(uint8_t*)0x7fff001fee03 = t282;
    *(uint8_t*)0x7fff001fee02 = t283;
    *(uint8_t*)0x7fff001fee01 = t284;
    *(uint64_t*)0x7fff001fee00 = v3395;

    // 0x1800f39e6: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t285;
    *(uint8_t*)0x7fff001fed4e = t286;
    *(uint8_t*)0x7fff001fed4d = t287;
    *(uint8_t*)0x7fff001fed4c = t288;
    *(uint8_t*)0x7fff001fed4b = t289;
    *(uint8_t*)0x7fff001fed4a = t290;
    *(uint8_t*)0x7fff001fed49 = t291;
    *(uint64_t*)0x7fff001fed48 = v3416;

    // 0x1800f39fd: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3439;

    // 0x1800f3a04: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x48;
    *(uint8_t*)0x7fff001fed3e = 0xf2;
    *(uint8_t*)0x7fff001fed3d = 0x97;
    *(uint8_t*)0x7fff001fed3c = 0x29;
    *(uint8_t*)0x7fff001fed3b = 0x3d;
    *(uint8_t*)0x7fff001fed3a = 0xf8;
    *(uint8_t*)0x7fff001fed39 = 0x48;
    *(uint64_t*)0x7fff001fed38 = v3457;

    // 0x1800f3a18: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3478;

    // 0x1800f3a26: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t292;
    *(uint8_t*)0x7fff001fed46 = t293;
    *(uint8_t*)0x7fff001fed45 = t294;
    *(uint8_t*)0x7fff001fed44 = t295;
    *(uint8_t*)0x7fff001fed43 = t296;
    *(uint8_t*)0x7fff001fed42 = t297;
    *(uint8_t*)0x7fff001fed41 = t298;
    *(uint64_t*)0x7fff001fed40 = v3499;

    // 0x1800f3a37: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t299;
    *(uint8_t*)0x7fff001fedee = t300;
    *(uint8_t*)0x7fff001feded = t301;
    *(uint8_t*)0x7fff001fedec = t302;
    *(uint8_t*)0x7fff001fedeb = t303;
    *(uint8_t*)0x7fff001fedea = t304;
    *(uint8_t*)0x7fff001fede9 = t305;
    *(uint64_t*)0x7fff001fede8 = v3520;

    // 0x1800f3a42: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t306;
    *(uint8_t*)0x7fff001fedf6 = t307;
    *(uint8_t*)0x7fff001fedf5 = t308;
    *(uint8_t*)0x7fff001fedf4 = t309;
    *(uint8_t*)0x7fff001fedf3 = t310;
    *(uint8_t*)0x7fff001fedf2 = t311;
    *(uint8_t*)0x7fff001fedf1 = t312;
    *(uint64_t*)0x7fff001fedf0 = v3539;

    // 0x1800f3a4e: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3560;

    // 0x1800f3a5c: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0xd5;
    *(uint8_t*)0x7fff001fedce = 0xd2;
    *(uint8_t*)0x7fff001fedcd = 0x59;
    *(uint8_t*)0x7fff001fedcc = 0xcc;
    *(uint8_t*)0x7fff001fedcb = 0xd9;
    *(uint8_t*)0x7fff001fedca = 0x13;
    *(uint8_t*)0x7fff001fedc9 = 0x2f;
    *(uint64_t*)0x7fff001fedc8 = v3591;

    // 0x1800f3ab0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe9aed77fadd459ed;

    // 0x1800f3ae6: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v3108;

    // 0x1800f3af0: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x3e;
    *(uint8_t*)0x7fff001fedbe = 0x9c;
    *(uint8_t*)0x7fff001fedbd = 0x46;
    *(uint8_t*)0x7fff001fedbc = 0x4e;
    *(uint8_t*)0x7fff001fedbb = 0x24;
    *(uint8_t*)0x7fff001fedba = 0x9f;
    *(uint8_t*)0x7fff001fedb9 = 0x9d;
    *(uint64_t*)0x7fff001fedb8 = v3767;

    // 0x1800f3af8: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t313;
    *(uint8_t*)0x7fff001fedc6 = t314;
    *(uint8_t*)0x7fff001fedc5 = t315;
    *(uint8_t*)0x7fff001fedc4 = t316;
    *(uint8_t*)0x7fff001fedc3 = t317;
    *(uint8_t*)0x7fff001fedc2 = t318;
    *(uint8_t*)0x7fff001fedc1 = t319;
    *(uint64_t*)0x7fff001fedc0 = v3780;

    // 0x1800f3b00: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t320;
    *(uint8_t*)0x7fff001fed6e = t321;
    *(uint8_t*)0x7fff001fed6d = t322;
    *(uint8_t*)0x7fff001fed6c = t323;
    *(uint8_t*)0x7fff001fed6b = t324;
    *(uint8_t*)0x7fff001fed6a = t325;
    *(uint8_t*)0x7fff001fed69 = t326;
    *(uint64_t*)0x7fff001fed68 = v3793;

    // 0x1800f3b0e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t327;
    *(uint8_t*)0x7fff001fed5e = t328;
    *(uint8_t*)0x7fff001fed5d = t329;
    *(uint8_t*)0x7fff001fed5c = t330;
    *(uint8_t*)0x7fff001fed5b = t331;
    *(uint8_t*)0x7fff001fed5a = t332;
    *(uint8_t*)0x7fff001fed59 = t333;
    *(uint64_t*)0x7fff001fed58 = v3806;

    // 0x1800f3b1c: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3819;

    // 0x1800f3b27: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t334;
    *(uint8_t*)0x7fff001fed76 = t335;
    *(uint8_t*)0x7fff001fed75 = t336;
    *(uint8_t*)0x7fff001fed74 = t337;
    *(uint8_t*)0x7fff001fed73 = t338;
    *(uint8_t*)0x7fff001fed72 = t339;
    *(uint8_t*)0x7fff001fed71 = t340;
    *(uint64_t*)0x7fff001fed70 = v3832;

    // 0x1800f3b38: mov qword ptr [rcx + rdx], r15
    *(uint8_t*)0x18032087f = 0x0;
    *(uint8_t*)0x18032087e = 0x0;
    *(uint8_t*)0x18032087d = 0x0;
    *(uint8_t*)0x18032087c = 0x0;
    *(uint8_t*)0x18032087b = 0x0;
    *(uint8_t*)0x18032087a = 0x0;
    *(uint8_t*)0x180320879 = 0x0;
    *(uint64_t*)0x180320878 = v2824;

    // 0x1800f3b42: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3858;

    // 0x1800f3c0a: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0xc7;
    *(uint8_t*)0x7fff001fedde = 0x6;
    *(uint8_t*)0x7fff001feddd = 0x7e;
    *(uint8_t*)0x7fff001feddc = 0xdf;
    *(uint8_t*)0x7fff001feddb = 0xb9;
    *(uint8_t*)0x7fff001fedda = 0x52;
    *(uint8_t*)0x7fff001fedd9 = 0x76;
    *(uint64_t*)0x7fff001fedd8 = v3090;

    // 0x1800f3c22: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4131;

    // 0x1800f3c38: and ecx, eax
    *(bytes<0>*)<sym> = t341;

    // 0x1800f3c3d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t342;
    *(uint8_t*)0x7fff001fed86 = t343;
    *(uint8_t*)0x7fff001fed85 = t344;
    *(uint8_t*)0x7fff001fed84 = t345;
    *(uint8_t*)0x7fff001fed83 = t346;
    *(uint8_t*)0x7fff001fed82 = t347;
    *(uint8_t*)0x7fff001fed81 = t348;
    *(uint64_t*)0x7fff001fed80 = v4160;

    // 0x1800f3d3e: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t349;
    *(uint8_t*)0x7fff001fed96 = t350;
    *(uint8_t*)0x7fff001fed95 = t351;
    *(uint8_t*)0x7fff001fed94 = t352;
    *(uint8_t*)0x7fff001fed93 = t353;
    *(uint8_t*)0x7fff001fed92 = t354;
    *(uint8_t*)0x7fff001fed91 = t355;
    *(uint64_t*)0x7fff001fed90 = v3714;

    // 0x1800f3d90: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4567;

    // 0x1800f3da8: and r14d, edi
    *(bytes<0>*)<sym> = t356;

    // 0x1800f3dab: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t357;
    *(uint8_t*)0x7fff001fee26 = t358;
    *(uint8_t*)0x7fff001fee25 = t359;
    *(uint8_t*)0x7fff001fee24 = t360;
    *(uint8_t*)0x7fff001fee23 = t361;
    *(uint8_t*)0x7fff001fee22 = t362;
    *(uint8_t*)0x7fff001fee21 = t363;
    *(uint64_t*)0x7fff001fee20 = v4596;

    // 0x1800f3ec1: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4922;

    // 0x1800f3f12: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb1b03ecc71d7ffa9;

    // 0x1800f3f4d: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5078;

    // 0x1800f3f92: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t364;
    *(uint8_t*)0x7fff001fee1e = t365;
    *(uint8_t*)0x7fff001fee1d = t366;
    *(uint8_t*)0x7fff001fee1c = t367;
    *(uint8_t*)0x7fff001fee1b = t368;
    *(uint8_t*)0x7fff001fee1a = t369;
    *(uint8_t*)0x7fff001fee19 = t370;
    *(uint64_t*)0x7fff001fee18 = v5188;

    // 0x1800f3fbd: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x5;
    *(uint8_t*)0x7fff001feda6 = 0xbd;
    *(uint8_t*)0x7fff001feda5 = 0x89;
    *(uint8_t*)0x7fff001feda4 = 0xc9;
    *(uint8_t*)0x7fff001feda3 = 0x7;
    *(uint8_t*)0x7fff001feda2 = 0xa2;
    *(uint8_t*)0x7fff001feda1 = 0x88;
    *(uint64_t*)0x7fff001feda0 = v5225;

    // 0x1800f3fdf: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t371;
    *(uint8_t*)0x7fff001fedae = t372;
    *(uint8_t*)0x7fff001fedad = t373;
    *(uint8_t*)0x7fff001fedac = t374;
    *(uint8_t*)0x7fff001fedab = t375;
    *(uint8_t*)0x7fff001fedaa = t376;
    *(uint8_t*)0x7fff001feda9 = t377;
    *(uint64_t*)0x7fff001feda8 = v5260;

    // 0x1800f4001: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t378;
    *(uint8_t*)0x7fff001fedb6 = t379;
    *(uint8_t*)0x7fff001fedb5 = t380;
    *(uint8_t*)0x7fff001fedb4 = t381;
    *(uint8_t*)0x7fff001fedb3 = t382;
    *(uint8_t*)0x7fff001fedb2 = t383;
    *(uint8_t*)0x7fff001fedb1 = t384;
    *(uint64_t*)0x7fff001fedb0 = v5295;

    // 0x1800f4089: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t385;
    *(uint8_t*)0x7fff001fee2e = t386;
    *(uint8_t*)0x7fff001fee2d = t387;
    *(uint8_t*)0x7fff001fee2c = t388;
    *(uint8_t*)0x7fff001fee2b = t389;
    *(uint8_t*)0x7fff001fee2a = t390;
    *(uint8_t*)0x7fff001fee29 = t391;
    *(uint64_t*)0x7fff001fee28 = v5451;

    // 0x1800f40a1: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t392;
    *(uint8_t*)0x7fff001fee0e = t393;
    *(uint8_t*)0x7fff001fee0d = t394;
    *(uint8_t*)0x7fff001fee0c = t395;
    *(uint8_t*)0x7fff001fee0b = t396;
    *(uint8_t*)0x7fff001fee0a = t397;
    *(uint8_t*)0x7fff001fee09 = t398;
    *(uint64_t*)0x7fff001fee08 = v5488;

    // 0x1800f40ef: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t399;
    *(uint8_t*)0x7fff001fee06 = t400;
    *(uint8_t*)0x7fff001fee05 = t401;
    *(uint8_t*)0x7fff001fee04 = t402;
    *(uint8_t*)0x7fff001fee03 = t403;
    *(uint8_t*)0x7fff001fee02 = t404;
    *(uint8_t*)0x7fff001fee01 = t405;
    *(uint64_t*)0x7fff001fee00 = v5570;

    // 0x1800f40ff: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t406;
    *(uint8_t*)0x7fff001fedfe = t407;
    *(uint8_t*)0x7fff001fedfd = t408;
    *(uint8_t*)0x7fff001fedfc = t409;
    *(uint8_t*)0x7fff001fedfb = t410;
    *(uint8_t*)0x7fff001fedfa = t411;
    *(uint8_t*)0x7fff001fedf9 = t412;
    *(uint64_t*)0x7fff001fedf8 = v5595;

    // 0x1800f4111: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t413;
    *(uint8_t*)0x7fff001fedf6 = t414;
    *(uint8_t*)0x7fff001fedf5 = t415;
    *(uint8_t*)0x7fff001fedf4 = t416;
    *(uint8_t*)0x7fff001fedf3 = t417;
    *(uint8_t*)0x7fff001fedf2 = t418;
    *(uint8_t*)0x7fff001fedf1 = t419;
    *(uint64_t*)0x7fff001fedf0 = v5627;

    // 0x1800f413b: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5684;

    // 0x1800f4147: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5701;

    // 0x1800f416a: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t420;
    *(uint8_t*)0x7fff001fee46 = t421;
    *(uint8_t*)0x7fff001fee45 = t422;
    *(uint8_t*)0x7fff001fee44 = t423;
    *(uint8_t*)0x7fff001fee43 = t424;
    *(uint8_t*)0x7fff001fee42 = t425;
    *(uint8_t*)0x7fff001fee41 = t426;
    *(uint64_t*)0x7fff001fee40 = v5757;

    // 0x1800f416e: mov qword ptr [r12 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t427;
    *(uint8_t*)0x7fff001fee7e = t428;
    *(uint8_t*)0x7fff001fee7d = t429;
    *(uint8_t*)0x7fff001fee7c = t430;
    *(uint8_t*)0x7fff001fee7b = t431;
    *(uint8_t*)0x7fff001fee7a = t432;
    *(uint8_t*)0x7fff001fee79 = t433;
    *(uint64_t*)0x7fff001fee78 = v5747;

    // 0x1800f41cf: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t434;
    *(uint8_t*)0x7fff001feebe = t435;
    *(uint8_t*)0x7fff001feebd = t436;
    *(uint8_t*)0x7fff001feebc = t437;
    *(uint8_t*)0x7fff001feebb = t438;
    *(uint8_t*)0x7fff001feeba = t439;
    *(uint8_t*)0x7fff001feeb9 = t440;
    *(uint64_t*)0x7fff001feeb8 = v5888;

    // 0x1800f420a: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t441;
    *(uint8_t*)0x7fff001feec6 = t442;
    *(uint8_t*)0x7fff001feec5 = t443;
    *(uint8_t*)0x7fff001feec4 = t444;
    *(uint8_t*)0x7fff001feec3 = t445;
    *(uint8_t*)0x7fff001feec2 = t446;
    *(uint8_t*)0x7fff001feec1 = t447;
    *(uint64_t*)0x7fff001feec0 = v5969;

    // 0x1800f421c: mov qword ptr [r12 + 0xa0], r15
    *(uint8_t*)0x7fff001feee7 = t448;
    *(uint8_t*)0x7fff001feee6 = t449;
    *(uint8_t*)0x7fff001feee5 = t450;
    *(uint8_t*)0x7fff001feee4 = t451;
    *(uint8_t*)0x7fff001feee3 = t452;
    *(uint8_t*)0x7fff001feee2 = t453;
    *(uint8_t*)0x7fff001feee1 = t454;
    *(uint64_t*)0x7fff001feee0 = v6004;

    // 0x1800f424d: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t455;
    *(uint8_t*)0x7fff001fef0e = t456;
    *(uint8_t*)0x7fff001fef0d = t457;
    *(uint8_t*)0x7fff001fef0c = t458;
    *(uint8_t*)0x7fff001fef0b = t459;
    *(uint8_t*)0x7fff001fef0a = t460;
    *(uint8_t*)0x7fff001fef09 = t461;
    *(uint64_t*)0x7fff001fef08 = v6077;

    // 0x1800f4266: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t462;
    *(uint8_t*)0x7fff001fef36 = t463;
    *(uint8_t*)0x7fff001fef35 = t464;
    *(uint8_t*)0x7fff001fef34 = t465;
    *(uint8_t*)0x7fff001fef33 = t466;
    *(uint8_t*)0x7fff001fef32 = t467;
    *(uint8_t*)0x7fff001fef31 = t468;
    *(uint64_t*)0x7fff001fef30 = v6118;

    // 0x1800f428d: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t469;
    *(uint8_t*)0x7fff001fefde = t470;
    *(uint8_t*)0x7fff001fefdd = t471;
    *(uint8_t*)0x7fff001fefdc = t472;
    *(uint8_t*)0x7fff001fefdb = t473;
    *(uint8_t*)0x7fff001fefda = t474;
    *(uint8_t*)0x7fff001fefd9 = t475;
    *(uint64_t*)0x7fff001fefd8 = v6167;

    // 0x1803cdb4f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xdb;
    *(uint64_t*)0x7fff001fee38 = 0x1803cdb54;

    // 0x1803cdb5c: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xdb;
    *(uint64_t*)0x7fff001feff8 = 0x1803cdb61;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t476;
    *(uint8_t*)0x7fff001feff6 = t477;
    *(uint8_t*)0x7fff001feff5 = t478;
    *(uint8_t*)0x7fff001feff4 = t479;
    *(uint8_t*)0x7fff001feff3 = t480;
    *(uint8_t*)0x7fff001feff2 = t481;
    *(uint8_t*)0x7fff001feff1 = t482;
    *(uint64_t*)0x7fff001feff0 = v6334;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t483;
    *(uint8_t*)0x7fff001fefee = t484;
    *(uint8_t*)0x7fff001fefed = t485;
    *(uint8_t*)0x7fff001fefec = t486;
    *(uint8_t*)0x7fff001fefeb = t487;
    *(uint8_t*)0x7fff001fefea = t488;
    *(uint8_t*)0x7fff001fefe9 = t489;
    *(uint64_t*)0x7fff001fefe8 = v6292;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t490;
    *(uint8_t*)0x7fff001fefe6 = t491;
    *(uint8_t*)0x7fff001fefe5 = t492;
    *(uint8_t*)0x7fff001fefe4 = t493;
    *(uint8_t*)0x7fff001fefe3 = t494;
    *(uint8_t*)0x7fff001fefe2 = t495;
    *(uint8_t*)0x7fff001fefe1 = t496;
    *(uint64_t*)0x7fff001fefe0 = v6326;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6320;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t497;
```
