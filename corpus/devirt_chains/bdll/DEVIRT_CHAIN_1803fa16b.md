# Devirtualized pseudocode — chain bdll_1803fa16b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fa16b` |
| seed | `0x5d5894efe0017221` |
| insns_emulated | `3641` |
| expected_insns | `911` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x86977af0cae48a9e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 891 |
| raw mem_writes | 6674 |
| stmts after lifting | 2415 |
| constant-only writes before fold | 1225 |
| constant-only writes after fold  | 1225 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 711 |
| CSE duplicate RHS avoided | 86 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x86977af0cae4762c
   rcx = 0x0
   rdx = 0x0
   r12 = 0xb24ed861324edbb3
   r13 = 0x87de9c4ba2f00b13
   rsp = 0x7fff001fef68
   rip = 0x86977af0cae48aa0
```

## CSE common sub-expressions

```
    t1 = (v3522 ^ v3520)
    t2 = (v3526 * v3520)
    t3 = (v3537 >> 0x3c)
    t4 = (v3546 >> 0x20)
    t5 = (v3548 >> (zext<64>(extract<7:0>(v3539)) & 0x3f))
    t6 = (v3555 ^ v3533)
    t7 = (v3583 * v3520)
    t8 = (v3598 ^ v3596)
    t9 = (v3602 * v3596)
   t10 = (v3613 >> 0x3c)
   t11 = (v3622 >> 0x20)
   t12 = (v3624 >> (zext<64>(extract<7:0>(v3615)) & 0x3f))
   t13 = (v3640 ^ v3638)
   t14 = (v3653 * v3638)
   t15 = (v3664 >> 0x3c)
   t16 = (v3673 >> 0x20)
   t17 = (v3675 >> (zext<64>(extract<7:0>(v3666)) & 0x3f))
   t18 = (v3631 ^ v3609)
   t19 = (v3689 * v3596)
   t20 = (v3682 ^ v3660)
   t21 = (v3700 * v3638)
   t22 = (v3707 ^ v3696)
   t23 = (v3718 ^ v3711)
   t24 = (v3729 ^ v3727)
   t25 = (v3731 * v3727)
   t26 = (v3742 >> 0x3c)
   t27 = (v3751 >> 0x20)
   t28 = (v3753 >> (zext<64>(extract<7:0>(v3744)) & 0x3f))
   t29 = (v3760 ^ v3738)
   t30 = (v3767 * v3727)
   t31 = (v3774 ^ v3696)
   t32 = (v3785 ^ v3778)
   t33 = (v3594 ^ v3696)
   t34 = (v4046 + v4028)
   t35 = (v3787 | v3720)
   t36 = concat(0x0, ((v4079 == 1) ? 0x1 : 0x0))
   t37 = (v4310 ^ v4306)
   t38 = (v4312 * v4306)
   t39 = (v4323 >> 0x3c)
   t40 = (v4332 >> 0x20)
   t41 = (v4334 >> (zext<64>(extract<7:0>(v4325)) & 0x3f))
   t42 = (v4341 ^ v4319)
   t43 = (v4378 * v4306)
   t44 = (v4385 ^ v3696)
   t45 = concat(0x0, ((v4404 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4485)
   t47 = (v4717 * v4493)
   t48 = (v4747 - v4719)
   t49 = (v4757 + v4719)
   t50 = (v4949 - v4956)
   t51 = (v4972 + v4964)
   t52 = (v4982 * v4137)
   t53 = (v4990 ^ v4988)
   t54 = (v4994 * v4988)
   t55 = (v5005 >> 0x3c)
   t56 = (v5014 >> 0x20)
   t57 = (v5016 >> (zext<64>(extract<7:0>(v5007)) & 0x3f))
   t58 = (v5023 ^ v5001)
   t59 = (v5042 * v4988)
   t60 = (v4992 ^ v5053)
   t61 = (v5057 * v5053)
   t62 = (v5068 >> 0x3c)
   t63 = (v5077 >> 0x20)
   t64 = (v5079 >> (zext<64>(extract<7:0>(v5070)) & 0x3f))
   t65 = (v5086 ^ v5064)
   t66 = (v5093 * v5053)
   t67 = (v5100 ^ v5049)
   t68 = (v5113 ^ v5111)
   t69 = (v5115 * v5111)
   t70 = (v5126 >> 0x3c)
   t71 = (v5135 >> 0x20)
   t72 = (v5137 >> (zext<64>(extract<7:0>(v5128)) & 0x3f))
   t73 = (v5151 ^ v5104)
   t74 = (v5144 ^ v5122)
   t75 = (v5173 * v5111)
   t76 = (v5180 ^ v5049)
   t77 = (v5193 ^ v5191)
   t78 = (v5206 * v5191)
   t79 = (v5217 >> 0x3c)
   t80 = (v5226 >> 0x20)
   t81 = (v5228 >> (zext<64>(extract<7:0>(v5219)) & 0x3f))
   t82 = (v5242 ^ v5184)
   t83 = (v5235 ^ v5213)
   t84 = (v5264 * v5191)
   t85 = (v5271 ^ v5049)
   t86 = (v5282 ^ v5275)
   t87 = (v5313 - v5034)
   t88 = (v5340 | v5160)
   t89 = (v5342 | v5284)
   t90 = concat(0x0, ((v5361 == 1) ? 0x1 : 0x0))
   t91 = (v5369 ^ v5367)
   t92 = (v5371 * v5367)
   t93 = (v5382 >> 0x3c)
   t94 = (v5391 >> 0x20)
   t95 = (v5393 >> (zext<64>(extract<7:0>(v5384)) & 0x3f))
   t96 = (v5400 ^ v5378)
   t97 = (v5442 * v5367)
   t98 = (v5449 ^ v5049)
   t99 = (v5471 - v5034)
  t100 = (v5493 ^ v5489)
  t101 = (v5495 * v5489)
  t102 = (v5506 >> 0x3c)
  t103 = (v5515 >> 0x20)
  t104 = (v5517 >> (zext<64>(extract<7:0>(v5508)) & 0x3f))
  t105 = (v5531 + v5481)
  t106 = (v5524 ^ v5502)
  t107 = (v5541 * v5489)
  t108 = (v5554 ^ v5552)
  t109 = (v5556 * v5552)
  t110 = (v5567 >> 0x3c)
  t111 = (v5576 >> 0x20)
  t112 = (v5578 >> (zext<64>(extract<7:0>(v5569)) & 0x3f))
  t113 = (v5585 ^ v5563)
  t114 = (v5592 * v5552)
  t115 = (v5548 ^ v5599)
  t116 = (v5612 ^ v5610)
  t117 = (v5614 * v5610)
  t118 = (v5625 >> 0x3c)
  t119 = (v5634 >> 0x20)
  t120 = (v5636 >> (zext<64>(extract<7:0>(v5627)) & 0x3f))
  t121 = (v5650 ^ v5603)
  t122 = (v5643 ^ v5621)
  t123 = (v5659 * v5610)
  t124 = (v5666 ^ v5599)
  t125 = (v5677 ^ v5670)
  t126 = (v5679 | v5652)
  t127 = (v5695 ^ v5693)
  t128 = (v5697 * v5693)
  t129 = (v5708 >> 0x3c)
  t130 = (v5717 >> 0x20)
  t131 = (v5719 >> (zext<64>(extract<7:0>(v5710)) & 0x3f))
  t132 = (v5726 ^ v5704)
  t133 = (v5733 * v5693)
  t134 = (v5740 ^ v5599)
  t135 = (v5751 ^ v5744)
  t136 = (v5785 - v5777)
  t137 = (v5753 | v5686)
  t138 = concat(0x0, ((v5817 == 1) ? 0x1 : 0x0))
  t139 = (v5834 ^ v5832)
  t140 = (v5836 * v5832)
  t141 = (v5847 >> 0x3c)
  t142 = (v5856 >> 0x20)
  t143 = (v5858 >> (zext<64>(extract<7:0>(v5849)) & 0x3f))
  t144 = (v5865 ^ v5843)
  t145 = (v5872 * v5832)
  t146 = (v5879 ^ v5599)
  t147 = (v5890 - v5034)
  t148 = (v5924 + v5916)
  t149 = (v5777 + v4085)
  t150 = (v5950 + v5942)
  t151 = (v5284 | v5244)
  t152 = (v5998 | v5153)
  t153 = concat(extract<63:8>(v5843), ((v6039 == 0) ? 0x1 : 0x0))
  t154 = concat(extract<63:8>(v5843), (((v6039 == 0) ? 0x1 : 0x0) | 0x1))
  t155 = concat(0x0, (0x65 & (((v6039 == 0) ? 0x1 : 0x0) | 0x1)))
  t156 = zext<?>(v6058)
  t157 = (v6079 * v6061)
  t158 = (v6085 + v6081)
  t159 = (v6087 * v3600)
  t160 = (v6108 - v6110)
  t161 = concat(extract<63:8>(v6081), 0x0)
  t162 = concat(extract<63:8>(v5843), 0x1)
  t163 = concat(extract<63:8>(v5843), 0x0)
  t164 = (v6204 - v6110)
  t165 = (v6229 + v6221)
  t166 = (v6281 ^ v4215)
  t167 = (v6421 - v6356)
  t168 = (v6459 + v6452)
  t169 = (v6481 - v6356)
  t170 = (v6493 - v6356)
  t171 = (v6495 + v6515)
  t172 = (v6552 + v6560)
  t173 = (v6597 - v6604)
  t174 = (v6614 + v6606)
  t175 = (v6624 + v6604)
  t176 = (v6655 - v6647)
  t177 = (v6639 + v6659)
  t178 = (v6681 - v6647)
  t179 = (v6705 - v6647)
  t180 = (v6736 + v6728)
  t181 = (v6785 * v4137)
  t182 = (v6787 * v6061)
  t183 = (v6791 + v5055)
  t184 = (v6657 - v6814)
  t185 = (v6816 + v6515)
  t186 = (v6824 + v6832)
  t187 = (v6865 - v6867)
  t188 = (v7011 * v7013)
  t189 = (v7019 + v7015)
  t190 = (v7053 - v7051)
  t191 = (v7079 + v7051)
  t192 = (v5883 - v7102)
  t193 = (v7102 + v7112)
  t194 = (v7122 - v7114)
  t195 = (v7144 + v7136)
  t196 = (v7162 + v7154)
  t197 = (v7199 + v5453)
  t198 = (v7015 - v7031)
  t199 = (v7234 + v7226)
  t200 = (v7256 + v7248)
  t201 = (v7278 + v7270)
  t202 = (v7300 + v7292)
  t203 = (v7013 * v7314)
  t204 = (v7320 + v7314)
  t205 = (v7316 + v3489)
  t206 = (v7340 + v7031)
  t207 = (v7396 + v7388)
  t208 = (v7398 + v5977)
  t209 = (v7654 * v7652)
  t210 = (v7660 >> 0x20)
  t211 = (v7669 >> 0x3c)
  t212 = (v7662 >> (zext<64>(extract<7:0>(v7671)) & 0x3f))
  t213 = (v7678 ^ v7656)
  t214 = (v7685 * v7652)
  t215 = (v7692 ^ v7644)
  t216 = (v7703 * v7696)
  t217 = -(v7705)
  t218 = (v7721 * v7696)
  t219 = -(v7723)
  t220 = (v7650 * v7696)
  t221 = -(v7750)
  t222 = (v7766 * v7696)
  t223 = (v7772 ^ v7644)
  t224 = (v7774 ^ v7768)
  t225 = (v7646 * v7696)
  t226 = (v7792 - v7788)
  t227 = extract<63:56>(v2059)
  t228 = extract<55:48>(v2059)
  t229 = extract<47:40>(v2059)
  t230 = extract<39:32>(v2059)
  t231 = extract<31:24>(v2059)
  t232 = extract<23:16>(v2059)
  t233 = extract<15:8>(v2059)
  t234 = extract<63:56>(v2050)
  t235 = extract<55:48>(v2050)
  t236 = extract<47:40>(v2050)
  t237 = extract<39:32>(v2050)
  t238 = extract<31:24>(v2050)
  t239 = extract<23:16>(v2050)
  t240 = extract<15:8>(v2050)
  t241 = extract<63:56>(v2056)
  t242 = extract<55:48>(v2056)
  t243 = extract<47:40>(v2056)
  t244 = extract<39:32>(v2056)
  t245 = extract<31:24>(v2056)
  t246 = extract<23:16>(v2056)
  t247 = extract<15:8>(v2056)
  t248 = extract<63:56>(v2048)
  t249 = extract<55:48>(v2048)
  t250 = extract<47:40>(v2048)
  t251 = extract<39:32>(v2048)
  t252 = extract<31:24>(v2048)
  t253 = extract<23:16>(v2048)
  t254 = extract<15:8>(v2048)
  t255 = extract<63:56>(v2049)
  t256 = extract<55:48>(v2049)
  t257 = extract<47:40>(v2049)
  t258 = extract<39:32>(v2049)
  t259 = extract<31:24>(v2049)
  t260 = extract<23:16>(v2049)
  t261 = extract<15:8>(v2049)
  t262 = extract<63:56>(v2055)
  t263 = extract<55:48>(v2055)
  t264 = extract<47:40>(v2055)
  t265 = extract<39:32>(v2055)
  t266 = extract<31:24>(v2055)
  t267 = extract<23:16>(v2055)
  t268 = extract<15:8>(v2055)
  t269 = extract<63:56>(v2054)
  t270 = extract<55:48>(v2054)
  t271 = extract<47:40>(v2054)
  t272 = extract<39:32>(v2054)
  t273 = extract<31:24>(v2054)
  t274 = extract<23:16>(v2054)
  t275 = extract<15:8>(v2054)
  t276 = extract<63:56>(v2051)
  t277 = extract<55:48>(v2051)
  t278 = extract<47:40>(v2051)
  t279 = extract<39:32>(v2051)
  t280 = extract<31:24>(v2051)
  t281 = extract<23:16>(v2051)
  t282 = extract<15:8>(v2051)
  t283 = extract<63:56>(v2247)
  t284 = extract<55:48>(v2247)
  t285 = extract<47:40>(v2247)
  t286 = extract<39:32>(v2247)
  t287 = extract<31:24>(v2247)
  t288 = extract<23:16>(v2247)
  t289 = extract<15:8>(v2247)
  t290 = extract<63:56>(v2058)
  t291 = extract<55:48>(v2058)
  t292 = extract<47:40>(v2058)
  t293 = extract<39:32>(v2058)
  t294 = extract<31:24>(v2058)
  t295 = extract<23:16>(v2058)
  t296 = extract<15:8>(v2058)
  t297 = extract<63:56>(v2053)
  t298 = extract<55:48>(v2053)
  t299 = extract<47:40>(v2053)
  t300 = extract<39:32>(v2053)
  t301 = extract<31:24>(v2053)
  t302 = extract<23:16>(v2053)
  t303 = extract<15:8>(v2053)
  t304 = extract<63:56>(v2057)
  t305 = extract<55:48>(v2057)
  t306 = extract<47:40>(v2057)
  t307 = extract<39:32>(v2057)
  t308 = extract<31:24>(v2057)
  t309 = extract<23:16>(v2057)
  t310 = extract<15:8>(v2057)
  t311 = extract<63:56>(v3600)
  t312 = extract<55:48>(v3600)
  t313 = extract<47:40>(v3600)
  t314 = extract<39:32>(v3600)
  t315 = extract<31:24>(v3600)
  t316 = extract<23:16>(v3600)
  t317 = extract<15:8>(v3600)
  t318 = extract<63:56>(v4028)
  t319 = extract<55:48>(v4028)
  t320 = extract<47:40>(v4028)
  t321 = extract<39:32>(v4028)
  t322 = extract<31:24>(v4028)
  t323 = extract<23:16>(v4028)
  t324 = extract<15:8>(v4028)
  t325 = extract<63:56>(v4048)
  t326 = extract<55:48>(v4048)
  t327 = extract<47:40>(v4048)
  t328 = extract<39:32>(v4048)
  t329 = extract<31:24>(v4048)
  t330 = extract<23:16>(v4048)
  t331 = extract<15:8>(v4048)
  t332 = extract<63:56>(v4098)
  t333 = extract<55:48>(v4098)
  t334 = extract<47:40>(v4098)
  t335 = extract<39:32>(v4098)
  t336 = extract<31:24>(v4098)
  t337 = extract<23:16>(v4098)
  t338 = extract<15:8>(v4098)
  t339 = extract<63:56>(v4111)
  t340 = extract<55:48>(v4111)
  t341 = extract<47:40>(v4111)
  t342 = extract<39:32>(v4111)
  t343 = extract<31:24>(v4111)
  t344 = extract<23:16>(v4111)
  t345 = extract<15:8>(v4111)
  t346 = extract<63:56>(v4124)
  t347 = extract<55:48>(v4124)
  t348 = extract<47:40>(v4124)
  t349 = extract<39:32>(v4124)
  t350 = extract<31:24>(v4124)
  t351 = extract<23:16>(v4124)
  t352 = extract<15:8>(v4124)
  t353 = extract<63:56>(v4137)
  t354 = extract<55:48>(v4137)
  t355 = extract<47:40>(v4137)
  t356 = extract<39:32>(v4137)
  t357 = extract<31:24>(v4137)
  t358 = extract<23:16>(v4137)
  t359 = extract<15:8>(v4137)
  t360 = extract<63:56>(v4150)
  t361 = extract<55:48>(v4150)
  t362 = extract<47:40>(v4150)
  t363 = extract<39:32>(v4150)
  t364 = extract<31:24>(v4150)
  t365 = extract<23:16>(v4150)
  t366 = extract<15:8>(v4150)
  t367 = extract<63:56>(v4163)
  t368 = extract<55:48>(v4163)
  t369 = extract<47:40>(v4163)
  t370 = extract<39:32>(v4163)
  t371 = extract<31:24>(v4163)
  t372 = extract<23:16>(v4163)
  t373 = extract<15:8>(v4163)
  t374 = extract<63:56>(v4176)
  t375 = extract<55:48>(v4176)
  t376 = extract<47:40>(v4176)
  t377 = extract<39:32>(v4176)
  t378 = extract<31:24>(v4176)
  t379 = extract<23:16>(v4176)
  t380 = extract<15:8>(v4176)
  t381 = extract<63:56>(v4202)
  t382 = extract<55:48>(v4202)
  t383 = extract<47:40>(v4202)
  t384 = extract<39:32>(v4202)
  t385 = extract<31:24>(v4202)
  t386 = extract<23:16>(v4202)
  t387 = extract<15:8>(v4202)
  t388 = extract<63:56>(v4215)
  t389 = extract<55:48>(v4215)
  t390 = extract<47:40>(v4215)
  t391 = extract<39:32>(v4215)
  t392 = extract<31:24>(v4215)
  t393 = extract<23:16>(v4215)
  t394 = extract<15:8>(v4215)
  t395 = extract<63:56>(v4241)
  t396 = extract<55:48>(v4241)
  t397 = extract<47:40>(v4241)
  t398 = extract<39:32>(v4241)
  t399 = extract<31:24>(v4241)
  t400 = extract<23:16>(v4241)
  t401 = extract<15:8>(v4241)
  t402 = extract<63:56>(v4365)
  t403 = extract<55:48>(v4365)
  t404 = extract<47:40>(v4365)
  t405 = extract<39:32>(v4365)
  t406 = extract<31:24>(v4365)
  t407 = extract<23:16>(v4365)
  t408 = extract<15:8>(v4365)
  t409 = (v4389 - v4396)
  t410 = extract<63:56>(v4308)
  t411 = extract<55:48>(v4308)
  t412 = extract<47:40>(v4308)
  t413 = extract<39:32>(v4308)
  t414 = extract<31:24>(v4308)
  t415 = extract<23:16>(v4308)
  t416 = extract<15:8>(v4308)
  t417 = extract<63:56>(v4466)
  t418 = extract<55:48>(v4466)
  t419 = extract<47:40>(v4466)
  t420 = extract<39:32>(v4466)
  t421 = extract<31:24>(v4466)
  t422 = extract<23:16>(v4466)
  t423 = extract<15:8>(v4466)
  t424 = (extract<31:0>(v4483) & extract<31:0>(v4304))
  t425 = extract<63:56>(v4486)
  t426 = extract<55:48>(v4486)
  t427 = extract<47:40>(v4486)
  t428 = extract<39:32>(v4486)
  t429 = extract<31:24>(v4485)
  t430 = extract<23:16>(v4485)
  t431 = extract<15:8>(v4485)
  t432 = extract<63:56>(v5153)
  t433 = extract<55:48>(v5153)
  t434 = extract<47:40>(v5153)
  t435 = extract<39:32>(v5153)
  t436 = extract<31:24>(v5153)
  t437 = extract<23:16>(v5153)
  t438 = extract<15:8>(v5153)
  t439 = extract<63:56>(v5055)
  t440 = extract<55:48>(v5055)
  t441 = extract<47:40>(v5055)
  t442 = extract<39:32>(v5055)
  t443 = extract<31:24>(v5055)
  t444 = extract<23:16>(v5055)
  t445 = extract<15:8>(v5055)
  t446 = extract<63:56>(v5244)
  t447 = extract<55:48>(v5244)
  t448 = extract<47:40>(v5244)
  t449 = extract<39:32>(v5244)
  t450 = extract<31:24>(v5244)
  t451 = extract<23:16>(v5244)
  t452 = extract<15:8>(v5244)
  t453 = extract<63:56>(v5453)
  t454 = extract<55:48>(v5453)
  t455 = extract<47:40>(v5453)
  t456 = extract<39:32>(v5453)
  t457 = extract<31:24>(v5453)
  t458 = extract<23:16>(v5453)
  t459 = extract<15:8>(v5453)
  t460 = extract<63:56>(v5977)
  t461 = extract<55:48>(v5977)
  t462 = extract<47:40>(v5977)
  t463 = extract<39:32>(v5977)
  t464 = extract<31:24>(v5977)
  t465 = extract<23:16>(v5977)
  t466 = extract<15:8>(v5977)
  t467 = (0x65 & (((v6039 == 0) ? 0x1 : 0x0) | 0x1))
  t468 = zext<?>(v6057)
  t469 = extract<63:56>(v6061)
  t470 = extract<55:48>(v6061)
  t471 = extract<47:40>(v6061)
  t472 = extract<39:32>(v6061)
  t473 = extract<31:24>(v6058)
  t474 = extract<23:16>(v6058)
  t475 = extract<15:8>(v6058)
  t476 = extract<63:56>(v5985)
  t477 = extract<55:48>(v5985)
  t478 = extract<47:40>(v5985)
  t479 = extract<39:32>(v5985)
  t480 = extract<31:24>(v5985)
  t481 = extract<23:16>(v5985)
  t482 = extract<15:8>(v5985)
  t483 = extract<63:56>(v6095)
  t484 = extract<55:48>(v6095)
  t485 = extract<47:40>(v6095)
  t486 = extract<39:32>(v6095)
  t487 = extract<31:24>(v6095)
  t488 = extract<23:16>(v6095)
  t489 = extract<15:8>(v6095)
  t490 = extract<63:56>(v6251)
  t491 = extract<55:48>(v6251)
  t492 = extract<47:40>(v6251)
  t493 = extract<39:32>(v6251)
  t494 = extract<31:24>(v6251)
  t495 = extract<23:16>(v6251)
  t496 = extract<15:8>(v6251)
  t497 = extract<63:56>(v6574)
  t498 = extract<55:48>(v6574)
  t499 = extract<47:40>(v6574)
  t500 = extract<39:32>(v6574)
  t501 = extract<31:24>(v6574)
  t502 = extract<23:16>(v6574)
  t503 = extract<15:8>(v6574)
  t504 = extract<63:56>(v6766)
  t505 = extract<55:48>(v6766)
  t506 = extract<47:40>(v6766)
  t507 = extract<39:32>(v6766)
  t508 = extract<31:24>(v6766)
  t509 = extract<23:16>(v6766)
  t510 = extract<15:8>(v6766)
  t511 = extract<63:56>(v6795)
  t512 = extract<55:48>(v6795)
  t513 = extract<47:40>(v6795)
  t514 = extract<39:32>(v6795)
  t515 = extract<31:24>(v6795)
  t516 = extract<23:16>(v6795)
  t517 = extract<15:8>(v6795)
  t518 = extract<63:56>(v6846)
  t519 = extract<55:48>(v6846)
  t520 = extract<47:40>(v6846)
  t521 = extract<39:32>(v6846)
  t522 = extract<31:24>(v6846)
  t523 = extract<23:16>(v6846)
  t524 = extract<15:8>(v6846)
  t525 = extract<63:56>(v6881)
  t526 = extract<55:48>(v6881)
  t527 = extract<47:40>(v6881)
  t528 = extract<39:32>(v6881)
  t529 = extract<31:24>(v6881)
  t530 = extract<23:16>(v6881)
  t531 = extract<15:8>(v6881)
  t532 = extract<63:56>(v7083)
  t533 = extract<55:48>(v7083)
  t534 = extract<47:40>(v7083)
  t535 = extract<39:32>(v7083)
  t536 = extract<31:24>(v7083)
  t537 = extract<23:16>(v7083)
  t538 = extract<15:8>(v7083)
  t539 = extract<63:56>(v7178)
  t540 = extract<55:48>(v7178)
  t541 = extract<47:40>(v7178)
  t542 = extract<39:32>(v7178)
  t543 = extract<31:24>(v7178)
  t544 = extract<23:16>(v7178)
  t545 = extract<15:8>(v7178)
  t546 = extract<63:56>(v7207)
  t547 = extract<55:48>(v7207)
  t548 = extract<47:40>(v7207)
  t549 = extract<39:32>(v7207)
  t550 = extract<31:24>(v7207)
  t551 = extract<23:16>(v7207)
  t552 = extract<15:8>(v7207)
  t553 = extract<63:56>(v7462)
  t554 = extract<55:48>(v7462)
  t555 = extract<47:40>(v7462)
  t556 = extract<39:32>(v7462)
  t557 = extract<31:24>(v7462)
  t558 = extract<23:16>(v7462)
  t559 = extract<15:8>(v7462)
  t560 = extract<63:56>(v7466)
  t561 = extract<55:48>(v7466)
  t562 = extract<47:40>(v7466)
  t563 = extract<39:32>(v7466)
  t564 = extract<31:24>(v7466)
  t565 = extract<23:16>(v7466)
  t566 = extract<15:8>(v7466)
  t567 = extract<63:56>(v7486)
  t568 = extract<55:48>(v7486)
  t569 = extract<47:40>(v7486)
  t570 = extract<39:32>(v7486)
  t571 = extract<31:24>(v7486)
  t572 = extract<23:16>(v7486)
  t573 = extract<15:8>(v7486)
  t574 = extract<63:56>(v7482)
  t575 = extract<55:48>(v7482)
  t576 = extract<47:40>(v7482)
  t577 = extract<39:32>(v7482)
  t578 = extract<31:24>(v7482)
  t579 = extract<23:16>(v7482)
  t580 = extract<15:8>(v7482)
  t581 = extract<63:56>(v7440)
  t582 = extract<55:48>(v7440)
  t583 = extract<47:40>(v7440)
  t584 = extract<39:32>(v7440)
  t585 = extract<31:24>(v7440)
  t586 = extract<23:16>(v7440)
  t587 = extract<15:8>(v7440)
  t588 = extract<63:56>(v7496)
  t589 = extract<55:48>(v7496)
  t590 = extract<47:40>(v7496)
  t591 = extract<39:32>(v7496)
  t592 = extract<31:24>(v7496)
  t593 = extract<23:16>(v7496)
  t594 = extract<15:8>(v7496)
  t595 = extract<63:56>(v7474)
  t596 = extract<55:48>(v7474)
  t597 = extract<47:40>(v7474)
  t598 = extract<39:32>(v7474)
  t599 = extract<31:24>(v7474)
  t600 = extract<23:16>(v7474)
  t601 = extract<15:8>(v7474)
  t602 = extract<63:56>(v7446)
  t603 = extract<55:48>(v7446)
  t604 = extract<47:40>(v7446)
  t605 = extract<39:32>(v7446)
  t606 = extract<31:24>(v7446)
  t607 = extract<23:16>(v7446)
  t608 = extract<15:8>(v7446)
  t609 = extract<63:56>(v7456)
  t610 = extract<55:48>(v7456)
  t611 = extract<47:40>(v7456)
  t612 = extract<39:32>(v7456)
  t613 = extract<31:24>(v7456)
  t614 = extract<23:16>(v7456)
  t615 = extract<15:8>(v7456)
  t616 = extract<7:0>(v7794)
  t617 = (0x2 * extract<7:0>(v7794))
  t618 = (0x3 * extract<7:0>(v7794))
  t619 = (0x4 * extract<7:0>(v7794))
  t620 = (0x5 * extract<7:0>(v7794))
  t621 = (0x6 * extract<7:0>(v7794))
  t622 = (0x7 * extract<7:0>(v7794))
  t623 = (0x8 * extract<7:0>(v7794))
  t624 = (0x9 * extract<7:0>(v7794))
  t625 = (0xa * extract<7:0>(v7794))
  t626 = (0xb * extract<7:0>(v7794))
  t627 = (0xc * extract<7:0>(v7794))
  t628 = (0xd * extract<7:0>(v7794))
  t629 = (0xe * extract<7:0>(v7794))
  t630 = (0xf * extract<7:0>(v7794))
  t631 = (0x10 * extract<7:0>(v7794))
  t632 = (0x11 * extract<7:0>(v7794))
  t633 = (0x12 * extract<7:0>(v7794))
  t634 = (0x13 * extract<7:0>(v7794))
  t635 = (0x14 * extract<7:0>(v7794))
  t636 = (0x15 * extract<7:0>(v7794))
  t637 = (0x16 * extract<7:0>(v7794))
  t638 = (0x17 * extract<7:0>(v7794))
  t639 = (0x18 * extract<7:0>(v7794))
  t640 = (0x19 * extract<7:0>(v7794))
  t641 = (0x1a * extract<7:0>(v7794))
  t642 = (0x1b * extract<7:0>(v7794))
  t643 = (0x1c * extract<7:0>(v7794))
  t644 = (0x1d * extract<7:0>(v7794))
  t645 = (0x1e * extract<7:0>(v7794))
  t646 = (0x1f * extract<7:0>(v7794))
  t647 = (0x20 * extract<7:0>(v7794))
  t648 = (0x21 * extract<7:0>(v7794))
  t649 = (0x22 * extract<7:0>(v7794))
  t650 = (0x23 * extract<7:0>(v7794))
  t651 = (0x24 * extract<7:0>(v7794))
  t652 = (0x25 * extract<7:0>(v7794))
  t653 = (0x26 * extract<7:0>(v7794))
  t654 = (0x27 * extract<7:0>(v7794))
  t655 = (0x28 * extract<7:0>(v7794))
  t656 = (0x29 * extract<7:0>(v7794))
  t657 = (0x2a * extract<7:0>(v7794))
  t658 = (0x2b * extract<7:0>(v7794))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801c8e27: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d3d902: mov rbp, rsp
    rbp = v2770;

    // 0x180d3d90c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x180d3d914: mov r15, r12
    r15 = v2673;

    // 0x180d3d917: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180d3d95a: mov rcx, rax
    rcx = v2851;

    // 0x180d3d95d: mov r10, rax
    r10 = v2851;

    // 0x180d3d973: mov rcx, rax
    rcx = v2875;

    // 0x180d3d976: imul rcx, rdx
    rcx = v2883;

    // 0x180d3d9a1: mov r8, rsi
    r8 = v2920;

    // 0x180d3d9e6: sub rax, rsi
    rax = v2993;

    // 0x180d3d9ed: mov r12, rdi
    r12 = v2792;

    // 0x180d3d9fd: add r13, rsi
    r13 = v3034;

    // 0x180d3da00: add r13, rax
    r13 = v3042;

    // 0x180d3da23: mov r11, rcx
    r11 = v3085;

    // 0x180d3da43: mov rbx, rcx
    rbx = v3114;

    // 0x180d3db84: mov rax, qword ptr [r15 + 0x50]
    rax = v2234;

    // 0x180d3db95: mov rcx, qword ptr [r15 + 8]
    rcx = v2059;

    // 0x180d3dba3: mov rsi, rcx
    rsi = v3518;

    // 0x180d3dba6: mov r8, rcx
    r8 = v3518;

    // 0x180d3dba9: xor rsi, rdx
    rsi = t1;

    // 0x180d3dbac: imul rsi, rdx
    rsi = t2;

    // 0x180d3dbb0: mov rcx, rsi
    rcx = v3533;

    // 0x180d3dbb3: shr rcx, 0x3c
    rcx = t3;

    // 0x180d3dbb7: mov rdi, rsi
    rdi = v3533;

    // 0x180d3dbba: shr rdi, 0x20
    rdi = t4;

    // 0x180d3dbbe: shr rdi, cl
    rdi = t5;

    // 0x180d3dbd2: xor rdi, rsi
    rdi = t6;

    // 0x180d3dbd5: imul rdi, rdx
    rdi = t7;

    // 0x180d3dbd9: mov rdx, rdi
    rdx = v3590;

    // 0x180d3dbe6: mov rsi, r8
    rsi = v3524;

    // 0x180d3dbe9: mov r10, r8
    r10 = v3524;

    // 0x180d3dbec: xor rsi, rdi
    rsi = t8;

    // 0x180d3dbef: imul rsi, rdi
    rsi = t9;

    // 0x180d3dbf3: mov rcx, rsi
    rcx = v3609;

    // 0x180d3dbf6: shr rcx, 0x3c
    rcx = t10;

    // 0x180d3dbfa: mov r8, rsi
    r8 = v3609;

    // 0x180d3dbfd: shr r8, 0x20
    r8 = t11;

    // 0x180d3dc01: shr r8, cl
    r8 = t12;

    // 0x180d3dc0e: mov rax, r10
    rax = v3600;

    // 0x180d3dc18: xor rax, r14
    rax = t13;

    // 0x180d3dc1b: imul rax, r14
    rax = t14;

    // 0x180d3dc1f: mov rcx, rax
    rcx = v3660;

    // 0x180d3dc22: shr rcx, 0x3c
    rcx = t15;

    // 0x180d3dc26: mov r15, rax
    r15 = v3660;

    // 0x180d3dc29: shr r15, 0x20
    r15 = t16;

    // 0x180d3dc2d: shr r15, cl
    r15 = t17;

    // 0x180d3dc30: xor r8, rsi
    r8 = t18;

    // 0x180d3dc33: imul r8, rdi
    r8 = t19;

    // 0x180d3dc37: xor r15, rax
    r15 = t20;

    // 0x180d3dc3a: imul r15, r14
    r15 = t21;

    // 0x180d3dc3e: xor r15, r8
    r15 = t22;

    // 0x180d3dc4b: xor r14, r15
    r14 = t23;

    // 0x180d3dc58: mov rsi, r10
    rsi = v3600;

    // 0x180d3dc5b: xor rsi, rax
    rsi = t24;

    // 0x180d3dc5e: imul rsi, rax
    rsi = t25;

    // 0x180d3dc62: mov rcx, rsi
    rcx = v3738;

    // 0x180d3dc65: shr rcx, 0x3c
    rcx = t26;

    // 0x180d3dc69: mov rdi, rsi
    rdi = v3738;

    // 0x180d3dc6c: shr rdi, 0x20
    rdi = t27;

    // 0x180d3dc70: shr rdi, cl
    rdi = t28;

    // 0x180d3dc73: xor rdi, rsi
    rdi = t29;

    // 0x180d3dc76: imul rdi, rax
    rdi = t30;

    // 0x180d3dc7a: xor rdi, r8
    rdi = t31;

    // 0x180d3dc87: xor rcx, rdi
    rcx = t32;

    // 0x180d3dc8a: mov r10, r11
    r10 = v3093;

    // 0x180d3dc91: mov r11, rbx
    r11 = v3122;

    // 0x180d3dc98: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3143;

    // 0x180d3dca0: mov rax, qword ptr [rbp - 0x20]
    rax = v3181;

    // 0x180d3dcac: mov rax, qword ptr [rbp - 0x18]
    rax = v3219;

    // 0x180d3dcb8: mov rax, qword ptr [rbp - 0x10]
    rax = v3257;

    // 0x180d3dcc4: mov rax, qword ptr [rbp - 0x40]
    rax = v3295;

    // 0x180d3dcd0: mov rax, qword ptr [rbp - 0x38]
    rax = v3333;

    // 0x180d3dcdc: mov rax, qword ptr [rbp - 0x30]
    rax = v3371;

    // 0x180d3dce8: mov rax, qword ptr [rbp - 0x28]
    rax = v3420;

    // 0x180d3dd1d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3564;

    // 0x180d3dd3e: xor rdx, r8
    rdx = t33;

    // 0x180d3dd52: add rax, rdx
    rax = t34;

    // 0x180d3dd5c: or rcx, r14
    rcx = t35;

    // 0x180d3dd5f: mov rax, qword ptr [rbp - 0xa0]
    rax = v2794;

    // 0x180d3dd6d: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x180d3dd74: mov rcx, qword ptr [rax + 0x38]
    rcx = v2050;

    // 0x180d3dd7f: mov rcx, qword ptr [rax + 0x78]
    rcx = v2048;

    // 0x180d3dd8a: mov rcx, qword ptr [rax + 0x80]
    rcx = v2049;

    // 0x180d3dd98: mov rsi, qword ptr [rax + 0xa0]
    rsi = v2055;

    // 0x180d3dda6: mov rdi, qword ptr [rax + 0xb8]
    rdi = v2054;

    // 0x180d3ddb4: mov rcx, qword ptr [rax + 0xc8]
    rcx = v2051;

    // 0x180d3ddc2: mov r14, qword ptr [rax + 0xf0]
    r14 = v2247;

    // 0x180d3ddde: mov rcx, qword ptr [rax + 0x120]
    rcx = v2058;

    // 0x180d3dde9: mov rdx, qword ptr [rax + 0x138]
    rdx = v2053;

    // 0x180d3ddf7: mov rcx, qword ptr [rax + 0x170]
    rcx = v2411;

    // 0x180d3de05: mov r9, qword ptr [rax + 0x178]
    r9 = v2057;

    // 0x180d3de3b: sete r15b
    r15 = t36;

    // 0x180d3de49: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3600;

    // 0x180d3de50: mov rdx, rdi
    rdx = v4308;

    // 0x180d3de53: xor rdx, rsi
    rdx = t37;

    // 0x180d3de56: imul rdx, rsi
    rdx = t38;

    // 0x180d3de5a: mov rcx, rdx
    rcx = v4319;

    // 0x180d3de5d: shr rcx, 0x3c
    rcx = t39;

    // 0x180d3de61: mov rax, rdx
    rax = v4319;

    // 0x180d3de64: shr rax, 0x20
    rax = t40;

    // 0x180d3de68: shr rax, cl
    rax = t41;

    // 0x180d3de6b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3814;

    // 0x180d3de6f: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4189;

    // 0x180d3de7a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3831;

    // 0x180d3de7e: mov r10, qword ptr [rbp - 0x60]
    r10 = v4202;

    // 0x180d3de86: xor rax, rdx
    rax = t42;

    // 0x180d3de89: imul rax, rsi
    rax = t43;

    // 0x180d3de8d: xor rax, r8
    rax = t44;

    // 0x180d3de9d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3848;

    // 0x180d3dea5: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3865;

    // 0x180d3dead: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3882;

    // 0x180d3deb5: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3899;

    // 0x180d3debe: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4111;

    // 0x180d3dec5: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3916;

    // 0x180d3ded2: sete al
    rax = t45;

    // 0x180d3ded5: and eax, r15d
    rax = t46;

    // 0x180d3ded8: mov r9, rax
    r9 = v4486;

    // 0x180d3dee9: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4228;

    // 0x180d3def0: mov rax, r10
    rax = v4508;

    // 0x180d3def3: xor rax, rdi
    rax = v4506;

    // 0x180d3defa: mov rcx, rax
    rcx = v4519;

    // 0x180d3df01: mov rdx, rax
    rdx = v4519;

    // 0x180d3df18: mov r8, r10
    r8 = v4508;

    // 0x180d3df1b: xor r8, rsi
    r8 = v4555;

    // 0x180d3df22: mov rcx, r8
    rcx = v4566;

    // 0x180d3df29: mov rax, r8
    rax = v4566;

    // 0x180d3df4b: mov rdi, r10
    rdi = v4508;

    // 0x180d3df4e: xor rdi, rsi
    rdi = v4617;

    // 0x180d3df55: mov rcx, rdi
    rcx = v4628;

    // 0x180d3df5c: mov r8, rdi
    r8 = v4628;

    // 0x180d3df73: mov rdx, rcx
    rdx = v4659;

    // 0x180d3df95: mov r14, qword ptr [rbp - 0x68]
    r14 = v4048;

    // 0x180d3df99: imul r14, r9
    r14 = t47;

    // 0x180d3df9d: mov r11, qword ptr [rbp - 0x58]
    r11 = v2796;

    // 0x180d3dfa4: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2838;

    // 0x180d3dfb8: sub r9, r14
    r9 = t48;

    // 0x180d3dfbb: imul r9, rcx
    r9 = v4749;

    // 0x180d3dfbf: mov rcx, rdx
    rcx = v4666;

    // 0x180d3dfd2: mov rdi, r10
    rdi = v4508;

    // 0x180d3dfd5: xor rdi, rsi
    rdi = v4772;

    // 0x180d3dfdc: mov rcx, rdi
    rcx = v4783;

    // 0x180d3dfe3: mov r8, rdi
    r8 = v4783;

    // 0x180d3dfed: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3450;

    // 0x180d3dffc: mov rcx, rbx
    rcx = v4727;

    // 0x180d3e022: mov r8, rdx
    r8 = v4878;

    // 0x180d3e033: mov rsi, r10
    rsi = v4508;

    // 0x180d3e036: xor rsi, rdx
    rsi = v4898;

    // 0x180d3e03d: mov rcx, rsi
    rcx = v4909;

    // 0x180d3e044: mov rdi, rsi
    rdi = v4909;

    // 0x180d3e058: add r9, r14
    r9 = t49;

    // 0x180d3e05b: sub rdi, r9
    rdi = t50;

    // 0x180d3e068: add r10, rdi
    r10 = t51;

    // 0x180d3e075: imul rcx, qword ptr [rbp - 0xd8]
    rcx = t52;

    // 0x180d3e087: mov rdx, rcx
    rdx = v4984;

    // 0x180d3e08a: mov rdi, rcx
    rdi = v4984;

    // 0x180d3e08d: xor rdx, rax
    rdx = t53;

    // 0x180d3e090: imul rdx, rax
    rdx = t54;

    // 0x180d3e094: mov rcx, rdx
    rcx = v5001;

    // 0x180d3e097: shr rcx, 0x3c
    rcx = t55;

    // 0x180d3e09b: mov rsi, rdx
    rsi = v5001;

    // 0x180d3e09e: shr rsi, 0x20
    rsi = t56;

    // 0x180d3e0a2: shr rsi, cl
    rsi = t57;

    // 0x180d3e0a9: add r10, r9
    r10 = v4956;

    // 0x180d3e0ac: xor rsi, rdx
    rsi = t58;

    // 0x180d3e0af: imul rsi, rax
    rsi = t59;

    // 0x180d3e0bd: mov r9, rdi
    r9 = v4992;

    // 0x180d3e0c0: xor rdi, rax
    rdi = t60;

    // 0x180d3e0c3: imul rdi, rax
    rdi = t61;

    // 0x180d3e0c7: mov rcx, rdi
    rcx = v5064;

    // 0x180d3e0ca: shr rcx, 0x3c
    rcx = t62;

    // 0x180d3e0ce: mov rdx, rdi
    rdx = v5064;

    // 0x180d3e0d1: shr rdx, 0x20
    rdx = t63;

    // 0x180d3e0d5: shr rdx, cl
    rdx = t64;

    // 0x180d3e0d8: xor rdx, rdi
    rdx = t65;

    // 0x180d3e0db: imul rdx, rax
    rdx = t66;

    // 0x180d3e0df: xor rdx, rsi
    rdx = t67;

    // 0x180d3e0ec: mov r8, r9
    r8 = v5055;

    // 0x180d3e0ef: xor r8, rdi
    r8 = t68;

    // 0x180d3e0f2: imul r8, rdi
    r8 = t69;

    // 0x180d3e0f6: mov rcx, r8
    rcx = v5122;

    // 0x180d3e0f9: shr rcx, 0x3c
    rcx = t70;

    // 0x180d3e0fd: mov rax, r8
    rax = v5122;

    // 0x180d3e100: shr rax, 0x20
    rax = t71;

    // 0x180d3e104: shr rax, cl
    rax = t72;

    // 0x180d3e111: xor rcx, rdx
    rcx = t73;

    // 0x180d3e114: mov rbx, rcx
    rbx = v5153;

    // 0x180d3e11b: xor rax, r8
    rax = t74;

    // 0x180d3e11e: imul rax, rdi
    rax = t75;

    // 0x180d3e122: xor rax, rsi
    rax = t76;

    // 0x180d3e12f: mov rdi, r9
    rdi = v5055;

    // 0x180d3e136: xor rdi, rdx
    rdi = t77;

    // 0x180d3e139: imul rdi, rdx
    rdi = t78;

    // 0x180d3e13d: mov rcx, rdi
    rcx = v5213;

    // 0x180d3e140: shr rcx, 0x3c
    rcx = t79;

    // 0x180d3e144: mov r8, rdi
    r8 = v5213;

    // 0x180d3e147: shr r8, 0x20
    r8 = t80;

    // 0x180d3e14b: shr r8, cl
    r8 = t81;

    // 0x180d3e158: xor rcx, rax
    rcx = t82;

    // 0x180d3e15b: mov r12, rcx
    r12 = v5244;

    // 0x180d3e162: xor r8, rdi
    r8 = t83;

    // 0x180d3e165: imul r8, rdx
    r8 = t84;

    // 0x180d3e169: xor r8, rsi
    r8 = t85;

    // 0x180d3e176: xor r14, r8
    r14 = t86;

    // 0x180d3e179: mov rcx, r11
    rcx = v4723;

    // 0x180d3e183: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2920;

    // 0x180d3e198: sub r8, r10
    r8 = t87;

    // 0x180d3e1a6: mov rax, r12
    rax = v5251;

    // 0x180d3e1a9: or rax, rbx
    rax = t88;

    // 0x180d3e1ae: or rax, r14
    rax = t89;

    // 0x180d3e1b1: sete cl
    rcx = t90;

    // 0x180d3e1b4: mov rbx, rcx
    rbx = v5363;

    // 0x180d3e1c1: mov rdx, r9
    rdx = v5055;

    // 0x180d3e1c4: xor rdx, rax
    rdx = t91;

    // 0x180d3e1c7: imul rdx, rax
    rdx = t92;

    // 0x180d3e1cb: mov rcx, rdx
    rcx = v5378;

    // 0x180d3e1ce: shr rcx, 0x3c
    rcx = t93;

    // 0x180d3e1d2: mov r9, rdx
    r9 = v5378;

    // 0x180d3e1d5: shr r9, 0x20
    r9 = t94;

    // 0x180d3e1d9: shr r9, cl
    r9 = t95;

    // 0x180d3e1dc: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3975;

    // 0x180d3e1e0: mov r11, qword ptr [rbp - 0x78]
    r11 = v4009;

    // 0x180d3e1ea: mov r11, rbx
    r11 = v5422;

    // 0x180d3e1f1: xor r9, rdx
    r9 = t96;

    // 0x180d3e1f4: imul r9, rax
    r9 = t97;

    // 0x180d3e1f8: xor r9, rsi
    r9 = t98;

    // 0x180d3e1ff: mov rax, r9
    rax = v5453;

    // 0x180d3e202: sub rax, r10
    rax = t99;

    // 0x180d3e205: sub rax, r8
    rax = v5473;

    // 0x180d3e212: mov r13, qword ptr [rbp - 0xf0]
    r13 = v4163;

    // 0x180d3e219: mov rdi, r13
    rdi = v5491;

    // 0x180d3e21c: xor rdi, rsi
    rdi = t100;

    // 0x180d3e21f: imul rdi, rsi
    rdi = t101;

    // 0x180d3e223: mov rcx, rdi
    rcx = v5502;

    // 0x180d3e226: shr rcx, 0x3c
    rcx = t102;

    // 0x180d3e22a: mov rdx, rdi
    rdx = v5502;

    // 0x180d3e22d: shr rdx, 0x20
    rdx = t103;

    // 0x180d3e231: shr rdx, cl
    rdx = t104;

    // 0x180d3e23e: add r9, rax
    r9 = t105;

    // 0x180d3e241: xor rdx, rdi
    rdx = t106;

    // 0x180d3e244: imul rdx, rsi
    rdx = t107;

    // 0x180d3e252: mov rdi, r13
    rdi = v5491;

    // 0x180d3e255: xor rdi, rsi
    rdi = t108;

    // 0x180d3e258: imul rdi, rsi
    rdi = t109;

    // 0x180d3e25c: mov rcx, rdi
    rcx = v5563;

    // 0x180d3e25f: shr rcx, 0x3c
    rcx = t110;

    // 0x180d3e263: mov rax, rdi
    rax = v5563;

    // 0x180d3e266: shr rax, 0x20
    rax = t111;

    // 0x180d3e26a: shr rax, cl
    rax = t112;

    // 0x180d3e26d: xor rax, rdi
    rax = t113;

    // 0x180d3e270: imul rax, rsi
    rax = t114;

    // 0x180d3e274: xor rdx, rax
    rdx = t115;

    // 0x180d3e281: mov rdi, r13
    rdi = v5491;

    // 0x180d3e284: xor rdi, rsi
    rdi = t116;

    // 0x180d3e287: imul rdi, rsi
    rdi = t117;

    // 0x180d3e28b: mov rcx, rdi
    rcx = v5621;

    // 0x180d3e28e: shr rcx, 0x3c
    rcx = t118;

    // 0x180d3e292: mov rbx, rdi
    rbx = v5621;

    // 0x180d3e295: shr rbx, 0x20
    rbx = t119;

    // 0x180d3e299: shr rbx, cl
    rbx = t120;

    // 0x180d3e2a6: xor rcx, rdx
    rcx = t121;

    // 0x180d3e2a9: xor rbx, rdi
    rbx = t122;

    // 0x180d3e2ac: imul rbx, rsi
    rbx = t123;

    // 0x180d3e2b0: xor rbx, rax
    rbx = t124;

    // 0x180d3e2bd: xor rdi, rbx
    rdi = t125;

    // 0x180d3e2c0: or rdi, rcx
    rdi = t126;

    // 0x180d3e2cd: mov rsi, r13
    rsi = v5491;

    // 0x180d3e2d0: xor rsi, rdx
    rsi = t127;

    // 0x180d3e2d3: imul rsi, rdx
    rsi = t128;

    // 0x180d3e2d7: mov rcx, rsi
    rcx = v5704;

    // 0x180d3e2da: shr rcx, 0x3c
    rcx = t129;

    // 0x180d3e2de: mov rbx, rsi
    rbx = v5704;

    // 0x180d3e2e1: shr rbx, 0x20
    rbx = t130;

    // 0x180d3e2e5: shr rbx, cl
    rbx = t131;

    // 0x180d3e2e8: xor rbx, rsi
    rbx = t132;

    // 0x180d3e2eb: imul rbx, rdx
    rbx = t133;

    // 0x180d3e2ef: xor rbx, rax
    rbx = t134;

    // 0x180d3e2fc: xor rcx, rbx
    rcx = t135;

    // 0x180d3e303: mov r12, qword ptr [rbp - 0x88]
    r12 = v2991;

    // 0x180d3e314: add rsi, r10
    rsi = v5034;

    // 0x180d3e321: sub rdx, rsi
    rdx = t136;

    // 0x180d3e333: or rcx, rdi
    rcx = t137;

    // 0x180d3e33b: sete cl
    rcx = t138;

    // 0x180d3e341: mov r12, rcx
    r12 = v5823;

    // 0x180d3e34e: mov rbx, r13
    rbx = v5491;

    // 0x180d3e351: xor rbx, rdi
    rbx = t139;

    // 0x180d3e354: imul rbx, rdi
    rbx = t140;

    // 0x180d3e358: mov rcx, rbx
    rcx = v5843;

    // 0x180d3e35b: shr rcx, 0x3c
    rcx = t141;

    // 0x180d3e35f: mov r13, rbx
    r13 = v5843;

    // 0x180d3e362: shr r13, 0x20
    r13 = t142;

    // 0x180d3e366: shr r13, cl
    r13 = t143;

    // 0x180d3e369: xor r13, rbx
    r13 = t144;

    // 0x180d3e36c: imul r13, rdi
    r13 = t145;

    // 0x180d3e370: xor r13, rax
    r13 = t146;

    // 0x180d3e373: mov rax, r13
    rax = v5883;

    // 0x180d3e376: sub rax, r10
    rax = t147;

    // 0x180d3e379: sub rax, r8
    rax = v5892;

    // 0x180d3e37c: sub rax, r9
    rax = v5900;

    // 0x180d3e37f: sub rax, rdx
    rax = v5908;

    // 0x180d3e38c: add rdi, rax
    rdi = t148;

    // 0x180d3e38f: add rsi, qword ptr [rbp - 0x50]
    rsi = t149;

    // 0x180d3e393: add rsi, rdx
    rsi = v5934;

    // 0x180d3e3a0: add rax, rsi
    rax = t150;

    // 0x180d3e3a3: mov r9, r12
    r9 = v5830;

    // 0x180d3e3ae: add rax, rdi
    rax = v5952;

    // 0x180d3e3b1: mov rdx, rax
    rdx = v5977;

    // 0x180d3e3bb: or r14, qword ptr [rbp - 0x68]
    r14 = t151;

    // 0x180d3e3bf: or r9, r11
    r9 = v5795;

    // 0x180d3e3d7: or r14, qword ptr [rbp - 0x70]
    r14 = t152;

    // 0x180d3e3db: setne bl
    rbx = t153;

    // 0x180d3e3de: or bl, dil
    rbx = t154;

    // 0x180d3e3e1: and sil, bl
    rsi = t155;

    // 0x180d3e3e4: movzx eax, sil
    rax = t156;

    // 0x180d3e3e8: or rax, r9
    rax = v6059;

    // 0x180d3e3fc: imul rsi, rax
    rsi = t157;

    // 0x180d3e40a: add rdi, rsi
    rdi = t158;

    // 0x180d3e40d: imul rdi, qword ptr [rbp - 0xa8]
    rdi = t159;

    // 0x180d3e415: mov r10, qword ptr [rbp - 0x80]
    r10 = v4854;

    // 0x180d3e41d: mov rax, qword ptr [rbp - 0xf8]
    rax = v4098;

    // 0x180d3e424: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4176;

    // 0x180d3e42b: sub rax, r8
    rax = t160;

    // 0x180d3e42e: mov sil, byte ptr [rbp - 1]
    rsi = t161;

    // 0x180d3e439: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2794;

    // 0x180d3e447: setne bl
    rbx = t162;

    // 0x180d3e44a: or bl, sil
    rbx = t162;

    // 0x180d3e44d: and bl, r15b
    rbx = t163;

    // 0x180d3e453: mov r15, qword ptr [rbp - 0x10]
    r15 = v5323;

    // 0x180d3e457: or rsi, r15
    rsi = v6178;

    // 0x180d3e45a: mov r12, qword ptr [rbp - 0x60]
    r12 = v5422;

    // 0x180d3e45e: or rsi, r12
    rsi = v6187;

    // 0x180d3e46f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2796;

    // 0x180d3e476: mov rax, r8
    rax = v6110;

    // 0x180d3e479: sub rdi, r8
    rdi = t164;

    // 0x180d3e47c: sub rdi, rsi
    rdi = v6213;

    // 0x180d3e489: add r8, rdi
    r8 = t165;

    // 0x180d3e48c: add rsi, rax
    rsi = v6211;

    // 0x180d3e493: add r8, rsi
    r8 = v6239;

    // 0x180d3e4b4: mov rax, qword ptr [rbp - 0x100]
    rax = v4256;

    // 0x180d3e4c3: add rsi, rsi
    rsi = v6293;

    // 0x180d3e4d0: add r11, rax
    r11 = v6308;

    // 0x180d3e4d3: mov r10, r11
    r10 = v6310;

    // 0x180d3e4d6: sub r11, rsi
    r11 = v6310;

    // 0x180d3e4d9: xor rdi, qword ptr [rbp - 0xe0]
    rdi = t166;

    // 0x180d3e4e0: sub rdi, rax
    rdi = v6328;

    // 0x180d3e4e3: mov r8, qword ptr [rbp - 0x18]
    r8 = v4878;

    // 0x180d3e4e7: or r8, qword ptr [rbp - 0x20]
    r8 = v4729;

    // 0x180d3e4eb: imul rdi, r8
    rdi = v6335;

    // 0x180d3e4ef: add rdi, rax
    rdi = v6352;

    // 0x180d3e4fc: mov rbx, rax
    rbx = v6289;

    // 0x180d3e505: mov r14, rax
    r14 = v6289;

    // 0x180d3e530: sub r11, rdi
    r11 = t167;

    // 0x180d3e533: add r11, r14
    r11 = t168;

    // 0x180d3e536: mov r14, r15
    r14 = v6178;

    // 0x180d3e53d: mov rax, qword ptr [rbp - 0xc0]
    rax = v4111;

    // 0x180d3e544: sub rax, rdi
    rax = t169;

    // 0x180d3e547: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v2792;

    // 0x180d3e54e: mov rsi, rbx
    rsi = v6491;

    // 0x180d3e551: sub rsi, rdi
    rsi = t170;

    // 0x180d3e554: lea r10, [rdi + r11]
    r10 = v6356;

    // 0x180d3e558: sub rax, r11
    rax = v6483;

    // 0x180d3e568: add rsi, rdi
    rsi = t171;

    // 0x180d3e56b: sub rsi, r11
    rsi = v6522;

    // 0x180d3e572: mov r15, r12
    r15 = v6187;

    // 0x180d3e575: add r10, rax
    r10 = v6503;

    // 0x180d3e578: sub rsi, rax
    rsi = v6530;

    // 0x180d3e585: add rsi, rax
    rsi = t172;

    // 0x180d3e58c: add rsi, r10
    rsi = v6544;

    // 0x180d3e58f: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2794;

    // 0x180d3e5a8: mov rax, qword ptr [rbp - 0xd0]
    rax = v4150;

    // 0x180d3e5af: sub r10, rax
    r10 = t173;

    // 0x180d3e5bc: add rsi, r10
    rsi = t174;

    // 0x180d3e5bf: imul rsi, r8
    rsi = v6616;

    // 0x180d3e5dd: add rsi, rax
    rsi = t175;

    // 0x180d3e5e0: mov r10, rbx
    r10 = v6491;

    // 0x180d3e5e3: mov r11, rbx
    r11 = v6491;

    // 0x180d3e5e6: sub r10, rsi
    r10 = t176;

    // 0x180d3e5e9: add r8, r10
    r8 = t177;

    // 0x180d3e5f0: mov rax, qword ptr [rbp - 0x108]
    rax = v4124;

    // 0x180d3e5f7: mov r10, rax
    r10 = v6679;

    // 0x180d3e5fa: sub r10, rsi
    r10 = t178;

    // 0x180d3e5fd: sub r10, r8
    r10 = v6683;

    // 0x180d3e611: sub rbx, rsi
    rbx = t179;

    // 0x180d3e614: sub rbx, r8
    rbx = v6712;

    // 0x180d3e617: sub rbx, r10
    rbx = v6720;

    // 0x180d3e624: add r14, rbx
    r14 = t180;

    // 0x180d3e627: add r8, rsi
    r8 = v6647;

    // 0x180d3e62a: add r8, r10
    r8 = v6746;

    // 0x180d3e631: add r8, r14
    r8 = v6754;

    // 0x180d3e646: imul rsi, qword ptr [rbp - 0xd8]
    rsi = t181;

    // 0x180d3e64e: imul rsi, qword ptr [rbp - 0x98]
    rsi = t182;

    // 0x180d3e656: add rsi, qword ptr [rbp - 0x38]
    rsi = t183;

    // 0x180d3e662: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4176;

    // 0x180d3e669: sub r11, r8
    r11 = t184;

    // 0x180d3e66c: add r11, rdi
    r11 = t185;

    // 0x180d3e679: add r11, rdi
    r11 = t186;

    // 0x180d3e680: add r11, r8
    r11 = v6814;

    // 0x180d3e68b: mov rsi, rax
    rsi = v6679;

    // 0x180d3e68e: mov rax, qword ptr [rbp - 0xe0]
    rax = v4215;

    // 0x180d3e695: sub rsi, rax
    rsi = t187;

    // 0x180d3e69c: add rsi, rax
    rsi = v6867;

    // 0x180d3e6b4: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4228;

    // 0x180d3e6cb: or rcx, r15
    rcx = v6027;

    // 0x180d3e6ce: imul rcx, rdi
    rcx = v6921;

    // 0x180d3e6d2: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3990;

    // 0x180d3e6df: mov r8, rdi
    r8 = v6950;

    // 0x180d3e703: add rsi, rdi
    rsi = v6988;

    // 0x180d3e718: mov r11, qword ptr [rbp - 0x40]
    r11 = v4486;

    // 0x180d3e71c: imul rax, r11
    rax = t188;

    // 0x180d3e72a: add rdi, rax
    rdi = t189;

    // 0x180d3e72d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4729;

    // 0x180d3e731: imul rdi, rsi
    rdi = v7021;

    // 0x180d3e735: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5323;

    // 0x180d3e739: or rsi, rbx
    rsi = v7029;

    // 0x180d3e73c: or rsi, r9
    rsi = v7037;

    // 0x180d3e73f: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4150;

    // 0x180d3e746: mov r8, qword ptr [rbp - 0x118]
    r8 = v4241;

    // 0x180d3e74d: sub r8, rdx
    r8 = t190;

    // 0x180d3e750: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4878;

    // 0x180d3e754: or rsi, rcx
    rsi = v7044;

    // 0x180d3e757: or rsi, r15
    rsi = v7065;

    // 0x180d3e75a: imul rsi, r8
    rsi = v7055;

    // 0x180d3e75e: add rsi, rdx
    rsi = t191;

    // 0x180d3e769: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4028;

    // 0x180d3e770: sub r13, rdx
    r13 = t192;

    // 0x180d3e773: mov r9, qword ptr [rbp - 0x50]
    r9 = v4085;

    // 0x180d3e777: add rdx, r9
    rdx = t193;

    // 0x180d3e784: sub rsi, rdx
    rsi = t194;

    // 0x180d3e78b: sub r13, rsi
    r13 = v7104;

    // 0x180d3e798: add r8, r13
    r8 = t195;

    // 0x180d3e79b: add rsi, rdx
    rsi = v7114;

    // 0x180d3e7a8: add rdx, rsi
    rdx = t196;

    // 0x180d3e7ab: mov r14, qword ptr [rbp - 0x78]
    r14 = v5830;

    // 0x180d3e7b3: add rdx, r8
    rdx = v7164;

    // 0x180d3e7cb: add rdx, qword ptr [rbp - 0x48]
    rdx = t197;

    // 0x180d3e7d7: sub rax, rdi
    rax = t198;

    // 0x180d3e7e4: add rdx, rax
    rdx = t199;

    // 0x180d3e7eb: sub rax, rdx
    rax = v7226;

    // 0x180d3e7f8: add rsi, rax
    rsi = t200;

    // 0x180d3e7ff: sub rax, rsi
    rax = v7248;

    // 0x180d3e80c: add r8, rax
    r8 = t201;

    // 0x180d3e813: sub rax, r8
    rax = v7270;

    // 0x180d3e820: add r9, rax
    r9 = t202;

    // 0x180d3e835: imul r11, r10
    r11 = t203;

    // 0x180d3e839: sub rax, r9
    rax = v7292;

    // 0x180d3e83c: add rax, r10
    rax = t204;

    // 0x180d3e843: add r11, qword ptr [rbp - 0x128]
    r11 = t205;

    // 0x180d3e84a: add r11, rdi
    r11 = t206;

    // 0x180d3e84d: add r11, rdx
    r11 = v7348;

    // 0x180d3e850: add r11, rsi
    r11 = v7356;

    // 0x180d3e853: add r11, r8
    r11 = v7364;

    // 0x180d3e856: add r11, r9
    r11 = v7372;

    // 0x180d3e859: add r11, rax
    r11 = v7380;

    // 0x180d3e866: add rax, r11
    rax = t207;

    // 0x180d3e869: add rax, qword ptr [rbp - 0x88]
    rax = t208;

    // 0x180d3e877: pop rbp
    rbp = v2057;

    // 0x18040122f: mov rsp, r12
    rsp = v6582;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6095;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6251;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6574;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6766;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6795;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6846;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6881;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6992;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7083;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801975d8: mov r15, rcx
    r15 = v7454;

    // 0x1801975e5: movabs r12, 0xb24ed861324edbb3
    r12 = 0xb24ed861324edbb3;

    // 0x180197603: mov rdx, rcx
    rdx = v7454;

    // 0x180197606: imul rdx, rax
    rdx = t209;

    // 0x18019760a: mov r13, rdx
    r13 = v7656;

    // 0x18019760d: shr r13, 0x20
    r13 = t210;

    // 0x180197611: mov rcx, rdx
    rcx = v7656;

    // 0x180197614: shr rcx, 0x3c
    rcx = t211;

    // 0x180197618: shr r13, cl
    r13 = t212;

    // 0x18019761b: xor r13, rdx
    r13 = t213;

    // 0x18019761e: imul r13, rax
    r13 = t214;

    // 0x180197622: xor r13, r15
    r13 = t215;

    // 0x18019762f: imul rax, r13
    rax = t216;

    // 0x18019763a: neg rax
    rax = t217;

    // 0x18019763d: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019764b: imul rax, r13
    rax = t218;

    // 0x180197656: neg rax
    rax = t219;

    // 0x180197662: imul rdi, r13
    rdi = t220;

    // 0x18019766d: neg rdi
    rdi = t221;

    // 0x180197670: mov rdx, qword ptr [rax + rdi]
    rdx = 0x0;

    // 0x18019767e: imul rax, r13
    rax = t222;

    // 0x18019768c: xor rbx, r15
    rbx = t223;

    // 0x18019768f: xor rbx, rax
    rbx = t224;

    // 0x180197692: imul rsi, r13
    rsi = t225;

    // 0x18019769d: sub rax, rsi
    rax = t226;

    // 0x1801976a0: mov r8, rbx
    r8 = v7781;

    // 0x1801976a3: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t227;
    *(uint8_t*)0x7fff001fee4e = t228;
    *(uint8_t*)0x7fff001fee4d = t229;
    *(uint8_t*)0x7fff001fee4c = t230;
    *(uint8_t*)0x7fff001fee4b = t231;
    *(uint8_t*)0x7fff001fee4a = t232;
    *(uint8_t*)0x7fff001fee49 = t233;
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
    *(uint8_t*)0x7fff001fee7f = t234;
    *(uint8_t*)0x7fff001fee7e = t235;
    *(uint8_t*)0x7fff001fee7d = t236;
    *(uint8_t*)0x7fff001fee7c = t237;
    *(uint8_t*)0x7fff001fee7b = t238;
    *(uint8_t*)0x7fff001fee7a = t239;
    *(uint8_t*)0x7fff001fee79 = t240;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t241;
    *(uint8_t*)0x7fff001fee26 = t242;
    *(uint8_t*)0x7fff001fee25 = t243;
    *(uint8_t*)0x7fff001fee24 = t244;
    *(uint8_t*)0x7fff001fee23 = t245;
    *(uint8_t*)0x7fff001fee22 = t246;
    *(uint8_t*)0x7fff001fee21 = t247;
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
    *(uint8_t*)0x7fff001feebf = t248;
    *(uint8_t*)0x7fff001feebe = t249;
    *(uint8_t*)0x7fff001feebd = t250;
    *(uint8_t*)0x7fff001feebc = t251;
    *(uint8_t*)0x7fff001feebb = t252;
    *(uint8_t*)0x7fff001feeba = t253;
    *(uint8_t*)0x7fff001feeb9 = t254;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t255;
    *(uint8_t*)0x7fff001feec6 = t256;
    *(uint8_t*)0x7fff001feec5 = t257;
    *(uint8_t*)0x7fff001feec4 = t258;
    *(uint8_t*)0x7fff001feec3 = t259;
    *(uint8_t*)0x7fff001feec2 = t260;
    *(uint8_t*)0x7fff001feec1 = t261;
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
    *(uint8_t*)0x7fff001feee7 = t262;
    *(uint8_t*)0x7fff001feee6 = t263;
    *(uint8_t*)0x7fff001feee5 = t264;
    *(uint8_t*)0x7fff001feee4 = t265;
    *(uint8_t*)0x7fff001feee3 = t266;
    *(uint8_t*)0x7fff001feee2 = t267;
    *(uint8_t*)0x7fff001feee1 = t268;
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
    *(uint8_t*)0x7fff001feeff = t269;
    *(uint8_t*)0x7fff001feefe = t270;
    *(uint8_t*)0x7fff001feefd = t271;
    *(uint8_t*)0x7fff001feefc = t272;
    *(uint8_t*)0x7fff001feefb = t273;
    *(uint8_t*)0x7fff001feefa = t274;
    *(uint8_t*)0x7fff001feef9 = t275;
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
    *(uint8_t*)0x7fff001fef0f = t276;
    *(uint8_t*)0x7fff001fef0e = t277;
    *(uint8_t*)0x7fff001fef0d = t278;
    *(uint8_t*)0x7fff001fef0c = t279;
    *(uint8_t*)0x7fff001fef0b = t280;
    *(uint8_t*)0x7fff001fef0a = t281;
    *(uint8_t*)0x7fff001fef09 = t282;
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
    *(uint8_t*)0x7fff001fef37 = t283;
    *(uint8_t*)0x7fff001fef36 = t284;
    *(uint8_t*)0x7fff001fef35 = t285;
    *(uint8_t*)0x7fff001fef34 = t286;
    *(uint8_t*)0x7fff001fef33 = t287;
    *(uint8_t*)0x7fff001fef32 = t288;
    *(uint8_t*)0x7fff001fef31 = t289;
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
    *(uint8_t*)0x7fff001fef67 = t290;
    *(uint8_t*)0x7fff001fef66 = t291;
    *(uint8_t*)0x7fff001fef65 = t292;
    *(uint8_t*)0x7fff001fef64 = t293;
    *(uint8_t*)0x7fff001fef63 = t294;
    *(uint8_t*)0x7fff001fef62 = t295;
    *(uint8_t*)0x7fff001fef61 = t296;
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
    *(uint8_t*)0x7fff001fef7f = t297;
    *(uint8_t*)0x7fff001fef7e = t298;
    *(uint8_t*)0x7fff001fef7d = t299;
    *(uint8_t*)0x7fff001fef7c = t300;
    *(uint8_t*)0x7fff001fef7b = t301;
    *(uint8_t*)0x7fff001fef7a = t302;
    *(uint8_t*)0x7fff001fef79 = t303;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t304;
    *(uint8_t*)0x7fff001fefbe = t305;
    *(uint8_t*)0x7fff001fefbd = t306;
    *(uint8_t*)0x7fff001fefbc = t307;
    *(uint8_t*)0x7fff001fefbb = t308;
    *(uint8_t*)0x7fff001fefba = t309;
    *(uint8_t*)0x7fff001fefb9 = t310;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803fa182: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801c8e38: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801c8e49: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d3d901: push rbp
    *(uint8_t*)0x7fff001fee37 = t304;
    *(uint8_t*)0x7fff001fee36 = t305;
    *(uint8_t*)0x7fff001fee35 = t306;
    *(uint8_t*)0x7fff001fee34 = t307;
    *(uint8_t*)0x7fff001fee33 = t308;
    *(uint8_t*)0x7fff001fee32 = t309;
    *(uint8_t*)0x7fff001fee31 = t310;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d3d936: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe5c6d3890ce5683;

    // 0x180d3d939: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180d3d949: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe5c6d3890ce5684;

    // 0x180d3d94f: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v2838;

    // 0x180d3d984: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xe437f8e432f25891;

    // 0x180d3d99a: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xe437f8e432f25892;

    // 0x180d3d9a4: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v2920;

    // 0x180d3d9dc: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xd8f029bc2c529636;

    // 0x180d3d9f0: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x180d3da63: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3143;

    // 0x180d3da84: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3181;

    // 0x180d3daa5: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3219;

    // 0x180d3dac6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3257;

    // 0x180d3dae7: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3295;

    // 0x180d3db08: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3333;

    // 0x180d3db29: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3371;

    // 0x180d3db3a: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x69;
    *(uint8_t*)0x7fff001fedde = 0xfd;
    *(uint8_t*)0x7fff001feddd = 0x64;
    *(uint8_t*)0x7fff001feddc = 0x13;
    *(uint8_t*)0x7fff001feddb = 0xa6;
    *(uint8_t*)0x7fff001fedda = 0x46;
    *(uint8_t*)0x7fff001fedd9 = 0x1c;
    *(uint64_t*)0x7fff001fedd8 = v2796;

    // 0x180d3db4e: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3420;

    // 0x180d3db6c: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3450;

    // 0x180d3db7d: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x180d3db88: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v3489;

    // 0x180d3dbce: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3564;

    // 0x180d3dc11: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t311;
    *(uint8_t*)0x7fff001fed8e = t312;
    *(uint8_t*)0x7fff001fed8d = t313;
    *(uint8_t*)0x7fff001fed8c = t314;
    *(uint8_t*)0x7fff001fed8b = t315;
    *(uint8_t*)0x7fff001fed8a = t316;
    *(uint8_t*)0x7fff001fed89 = t317;
    *(uint64_t*)0x7fff001fed88 = v3600;

    // 0x180d3dca8: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3814;

    // 0x180d3dcb4: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3831;

    // 0x180d3dcc0: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3848;

    // 0x180d3dccc: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3865;

    // 0x180d3dcd8: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3882;

    // 0x180d3dce4: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3899;

    // 0x180d3dcf0: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3916;

    // 0x180d3dcf4: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v2991;

    // 0x180d3dd25: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3975;

    // 0x180d3dd30: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xe0;
    *(uint8_t*)0x7fff001fed26 = 0x89;
    *(uint8_t*)0x7fff001fed25 = 0x13;
    *(uint8_t*)0x7fff001fed24 = 0x18;
    *(uint8_t*)0x7fff001fed23 = 0xe1;
    *(uint8_t*)0x7fff001fed22 = 0xa5;
    *(uint8_t*)0x7fff001fed21 = 0xc4;
    *(uint64_t*)0x7fff001fed20 = v3990;

    // 0x180d3dd3a: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4009;

    // 0x180d3dd41: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t318;
    *(uint8_t*)0x7fff001fed16 = t319;
    *(uint8_t*)0x7fff001fed15 = t320;
    *(uint8_t*)0x7fff001fed14 = t321;
    *(uint8_t*)0x7fff001fed13 = t322;
    *(uint8_t*)0x7fff001fed12 = t323;
    *(uint8_t*)0x7fff001fed11 = t324;
    *(uint64_t*)0x7fff001fed10 = v4028;

    // 0x180d3dd55: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t325;
    *(uint8_t*)0x7fff001fedce = t326;
    *(uint8_t*)0x7fff001fedcd = t327;
    *(uint8_t*)0x7fff001fedcc = t328;
    *(uint8_t*)0x7fff001fedcb = t329;
    *(uint8_t*)0x7fff001fedca = t330;
    *(uint8_t*)0x7fff001fedc9 = t331;
    *(uint64_t*)0x7fff001fedc8 = v4048;

    // 0x180d3dd70: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x26;
    *(uint8_t*)0x7fff001fede6 = 0x90;
    *(uint8_t*)0x7fff001fede5 = 0x8a;
    *(uint8_t*)0x7fff001fede4 = 0x40;
    *(uint8_t*)0x7fff001fede3 = 0x32;
    *(uint8_t*)0x7fff001fede2 = 0x9c;
    *(uint8_t*)0x7fff001fede1 = 0x35;
    *(uint64_t*)0x7fff001fede0 = v4085;

    // 0x180d3dd78: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t332;
    *(uint8_t*)0x7fff001fed3e = t333;
    *(uint8_t*)0x7fff001fed3d = t334;
    *(uint8_t*)0x7fff001fed3c = t335;
    *(uint8_t*)0x7fff001fed3b = t336;
    *(uint8_t*)0x7fff001fed3a = t337;
    *(uint8_t*)0x7fff001fed39 = t338;
    *(uint64_t*)0x7fff001fed38 = v4098;

    // 0x180d3dd83: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t339;
    *(uint8_t*)0x7fff001fed76 = t340;
    *(uint8_t*)0x7fff001fed75 = t341;
    *(uint8_t*)0x7fff001fed74 = t342;
    *(uint8_t*)0x7fff001fed73 = t343;
    *(uint8_t*)0x7fff001fed72 = t344;
    *(uint8_t*)0x7fff001fed71 = t345;
    *(uint64_t*)0x7fff001fed70 = v4111;

    // 0x180d3dd91: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t346;
    *(uint8_t*)0x7fff001fed2e = t347;
    *(uint8_t*)0x7fff001fed2d = t348;
    *(uint8_t*)0x7fff001fed2c = t349;
    *(uint8_t*)0x7fff001fed2b = t350;
    *(uint8_t*)0x7fff001fed2a = t351;
    *(uint8_t*)0x7fff001fed29 = t352;
    *(uint64_t*)0x7fff001fed28 = v4124;

    // 0x180d3dd9f: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t353;
    *(uint8_t*)0x7fff001fed5e = t354;
    *(uint8_t*)0x7fff001fed5d = t355;
    *(uint8_t*)0x7fff001fed5c = t356;
    *(uint8_t*)0x7fff001fed5b = t357;
    *(uint8_t*)0x7fff001fed5a = t358;
    *(uint8_t*)0x7fff001fed59 = t359;
    *(uint64_t*)0x7fff001fed58 = v4137;

    // 0x180d3ddad: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t360;
    *(uint8_t*)0x7fff001fed66 = t361;
    *(uint8_t*)0x7fff001fed65 = t362;
    *(uint8_t*)0x7fff001fed64 = t363;
    *(uint8_t*)0x7fff001fed63 = t364;
    *(uint8_t*)0x7fff001fed62 = t365;
    *(uint8_t*)0x7fff001fed61 = t366;
    *(uint64_t*)0x7fff001fed60 = v4150;

    // 0x180d3ddbb: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t367;
    *(uint8_t*)0x7fff001fed46 = t368;
    *(uint8_t*)0x7fff001fed45 = t369;
    *(uint8_t*)0x7fff001fed44 = t370;
    *(uint8_t*)0x7fff001fed43 = t371;
    *(uint8_t*)0x7fff001fed42 = t372;
    *(uint8_t*)0x7fff001fed41 = t373;
    *(uint64_t*)0x7fff001fed40 = v4163;

    // 0x180d3ddc9: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t374;
    *(uint8_t*)0x7fff001fed86 = t375;
    *(uint8_t*)0x7fff001fed85 = t376;
    *(uint8_t*)0x7fff001fed84 = t377;
    *(uint8_t*)0x7fff001fed83 = t378;
    *(uint8_t*)0x7fff001fed82 = t379;
    *(uint8_t*)0x7fff001fed81 = t380;
    *(uint64_t*)0x7fff001fed80 = v4176;

    // 0x180d3ddd7: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v4189;

    // 0x180d3dde5: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t381;
    *(uint8_t*)0x7fff001fedd6 = t382;
    *(uint8_t*)0x7fff001fedd5 = t383;
    *(uint8_t*)0x7fff001fedd4 = t384;
    *(uint8_t*)0x7fff001fedd3 = t385;
    *(uint8_t*)0x7fff001fedd2 = t386;
    *(uint8_t*)0x7fff001fedd1 = t387;
    *(uint64_t*)0x7fff001fedd0 = v4202;

    // 0x180d3ddf0: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t388;
    *(uint8_t*)0x7fff001fed56 = t389;
    *(uint8_t*)0x7fff001fed55 = t390;
    *(uint8_t*)0x7fff001fed54 = t391;
    *(uint8_t*)0x7fff001fed53 = t392;
    *(uint8_t*)0x7fff001fed52 = t393;
    *(uint8_t*)0x7fff001fed51 = t394;
    *(uint64_t*)0x7fff001fed50 = v4215;

    // 0x180d3ddfe: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4228;

    // 0x180d3de0c: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t395;
    *(uint8_t*)0x7fff001fed1e = t396;
    *(uint8_t*)0x7fff001fed1d = t397;
    *(uint8_t*)0x7fff001fed1c = t398;
    *(uint8_t*)0x7fff001fed1b = t399;
    *(uint8_t*)0x7fff001fed1a = t400;
    *(uint8_t*)0x7fff001fed19 = t401;
    *(uint64_t*)0x7fff001fed18 = v4241;

    // 0x180d3de21: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4256;

    // 0x180d3de2f: mov qword ptr [r10 + r13], rsi
    *(uint8_t*)0x7fff001fecf7 = t353;
    *(uint8_t*)0x7fff001fecf6 = t354;
    *(uint8_t*)0x7fff001fecf5 = t355;
    *(uint8_t*)0x7fff001fecf4 = t356;
    *(uint8_t*)0x7fff001fecf3 = t357;
    *(uint8_t*)0x7fff001fecf2 = t358;
    *(uint8_t*)0x7fff001fecf1 = t359;
    *(uint64_t*)0x7fff001fecf0 = v4137;

    // 0x180d3de33: mov qword ptr [r11 + r13], rdi
    *(uint8_t*)0x7fff001fecf7 = t360;
    *(uint8_t*)0x7fff001fecf6 = t361;
    *(uint8_t*)0x7fff001fecf5 = t362;
    *(uint8_t*)0x7fff001fecf4 = t363;
    *(uint8_t*)0x7fff001fecf3 = t364;
    *(uint8_t*)0x7fff001fecf2 = t365;
    *(uint8_t*)0x7fff001fecf1 = t366;
    *(uint64_t*)0x7fff001fecf0 = v4150;

    // 0x180d3de37: mov qword ptr [rbx + r13], rdx
    *(uint8_t*)0x7fff001fecf7 = t388;
    *(uint8_t*)0x7fff001fecf6 = t389;
    *(uint8_t*)0x7fff001fecf5 = t390;
    *(uint8_t*)0x7fff001fecf4 = t391;
    *(uint8_t*)0x7fff001fecf3 = t392;
    *(uint8_t*)0x7fff001fecf2 = t393;
    *(uint8_t*)0x7fff001fecf1 = t394;
    *(uint64_t*)0x7fff001fecf0 = v4215;

    // 0x180d3de76: mov qword ptr [rcx + r13], r10
    *(uint64_t*)0x7fff001fecf0 = v4350;

    // 0x180d3de82: mov qword ptr [rcx + r13], r10
    *(uint8_t*)0x7fff001fecf7 = t402;
    *(uint8_t*)0x7fff001fecf6 = t403;
    *(uint8_t*)0x7fff001fecf5 = t404;
    *(uint8_t*)0x7fff001fecf4 = t405;
    *(uint8_t*)0x7fff001fecf3 = t406;
    *(uint8_t*)0x7fff001fecf2 = t407;
    *(uint8_t*)0x7fff001fecf1 = t408;
    *(uint64_t*)0x7fff001fecf0 = v4365;

    // 0x180d3de9a: cmp rax, rcx
    *(bytes<0>*)<sym> = t409;

    // 0x180d3dea1: mov qword ptr [rcx + r13], rdi
    *(uint8_t*)0x7fff001fecf7 = t410;
    *(uint8_t*)0x7fff001fecf6 = t411;
    *(uint8_t*)0x7fff001fecf5 = t412;
    *(uint8_t*)0x7fff001fecf4 = t413;
    *(uint8_t*)0x7fff001fecf3 = t414;
    *(uint8_t*)0x7fff001fecf2 = t415;
    *(uint8_t*)0x7fff001fecf1 = t416;
    *(uint64_t*)0x7fff001fecf0 = v4308;

    // 0x180d3dea9: mov qword ptr [rcx + r13], r9
    *(uint8_t*)0x7fff001fecf7 = t395;
    *(uint8_t*)0x7fff001fecf6 = t396;
    *(uint8_t*)0x7fff001fecf5 = t397;
    *(uint8_t*)0x7fff001fecf4 = t398;
    *(uint8_t*)0x7fff001fecf3 = t399;
    *(uint8_t*)0x7fff001fecf2 = t400;
    *(uint8_t*)0x7fff001fecf1 = t401;
    *(uint64_t*)0x7fff001fecf0 = v4241;

    // 0x180d3deb1: mov qword ptr [rcx + r13], r14
    *(uint8_t*)0x7fff001fecf7 = t374;
    *(uint8_t*)0x7fff001fecf6 = t375;
    *(uint8_t*)0x7fff001fecf5 = t376;
    *(uint8_t*)0x7fff001fecf4 = t377;
    *(uint8_t*)0x7fff001fecf3 = t378;
    *(uint8_t*)0x7fff001fecf2 = t379;
    *(uint8_t*)0x7fff001fecf1 = t380;
    *(uint64_t*)0x7fff001fecf0 = v4176;

    // 0x180d3deb9: movups xmmword ptr [rcx + r13], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x180d3dec9: mov qword ptr [rdx + r13], rcx
    *(uint8_t*)0x7fff001fecf7 = t417;
    *(uint8_t*)0x7fff001fecf6 = t418;
    *(uint8_t*)0x7fff001fecf5 = t419;
    *(uint8_t*)0x7fff001fecf4 = t420;
    *(uint8_t*)0x7fff001fecf3 = t421;
    *(uint8_t*)0x7fff001fecf2 = t422;
    *(uint8_t*)0x7fff001fecf1 = t423;
    *(uint64_t*)0x7fff001fecf0 = v4466;

    // 0x180d3ded5: and eax, r15d
    *(bytes<0>*)<sym> = t424;

    // 0x180d3dedb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t425;
    *(uint8_t*)0x7fff001fedf6 = t426;
    *(uint8_t*)0x7fff001fedf5 = t427;
    *(uint8_t*)0x7fff001fedf4 = t428;
    *(uint8_t*)0x7fff001fedf3 = t429;
    *(uint8_t*)0x7fff001fedf2 = t430;
    *(uint8_t*)0x7fff001fedf1 = t431;
    *(uint64_t*)0x7fff001fedf0 = v4486;

    // 0x180d3df76: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xda;
    *(uint8_t*)0x7fff001fee06 = 0x7b;
    *(uint8_t*)0x7fff001fee05 = 0x88;
    *(uint8_t*)0x7fff001fee04 = 0x67;
    *(uint8_t*)0x7fff001fee03 = 0x53;
    *(uint8_t*)0x7fff001fee02 = 0xdc;
    *(uint8_t*)0x7fff001fee01 = 0xb2;
    *(uint64_t*)0x7fff001fee00 = v4659;

    // 0x180d3df91: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x37;
    *(uint8_t*)0x7fff001fee0e = 0x90;
    *(uint8_t*)0x7fff001fee0d = 0x51;
    *(uint8_t*)0x7fff001fee0c = 0x45;
    *(uint8_t*)0x7fff001fee0b = 0x82;
    *(uint8_t*)0x7fff001fee0a = 0x17;
    *(uint8_t*)0x7fff001fee09 = 0xbc;
    *(uint64_t*)0x7fff001fee08 = v4699;

    // 0x180d3dfaa: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4729;

    // 0x180d3dff1: mov qword ptr [r12 + r13], rcx
    *(uint64_t*)0x7fff001fecf0 = v4812;

    // 0x180d3e011: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0xfa;
    *(uint8_t*)0x7fff001fedb6 = 0x96;
    *(uint8_t*)0x7fff001fedb5 = 0x16;
    *(uint8_t*)0x7fff001fedb4 = 0xce;
    *(uint8_t*)0x7fff001fedb3 = 0xaa;
    *(uint8_t*)0x7fff001fedb2 = 0x41;
    *(uint8_t*)0x7fff001fedb1 = 0x8f;
    *(uint64_t*)0x7fff001fedb0 = v4854;

    // 0x180d3e025: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4878;

    // 0x180d3e117: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t432;
    *(uint8_t*)0x7fff001fedc6 = t433;
    *(uint8_t*)0x7fff001fedc5 = t434;
    *(uint8_t*)0x7fff001fedc4 = t435;
    *(uint8_t*)0x7fff001fedc3 = t436;
    *(uint8_t*)0x7fff001fedc2 = t437;
    *(uint8_t*)0x7fff001fedc1 = t438;
    *(uint64_t*)0x7fff001fedc0 = v5153;

    // 0x180d3e132: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t439;
    *(uint8_t*)0x7fff001fedfe = t440;
    *(uint8_t*)0x7fff001fedfd = t441;
    *(uint8_t*)0x7fff001fedfc = t442;
    *(uint8_t*)0x7fff001fedfb = t443;
    *(uint8_t*)0x7fff001fedfa = t444;
    *(uint8_t*)0x7fff001fedf9 = t445;
    *(uint64_t*)0x7fff001fedf8 = v5055;

    // 0x180d3e15e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t446;
    *(uint8_t*)0x7fff001fedce = t447;
    *(uint8_t*)0x7fff001fedcd = t448;
    *(uint8_t*)0x7fff001fedcc = t449;
    *(uint8_t*)0x7fff001fedcb = t450;
    *(uint8_t*)0x7fff001fedca = t451;
    *(uint8_t*)0x7fff001fedc9 = t452;
    *(uint64_t*)0x7fff001fedc8 = v5244;

    // 0x180d3e19e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5323;

    // 0x180d3e1e4: mov qword ptr [rcx + r13], r11
    *(uint8_t*)0x7fff001fecf7 = 0xce;
    *(uint8_t*)0x7fff001fecf6 = 0x22;
    *(uint8_t*)0x7fff001fecf5 = 0x74;
    *(uint8_t*)0x7fff001fecf4 = 0xaf;
    *(uint8_t*)0x7fff001fecf3 = 0x6a;
    *(uint8_t*)0x7fff001fecf2 = 0x7b;
    *(uint8_t*)0x7fff001fecf1 = 0x50;
    *(uint64_t*)0x7fff001fecf0 = v5409;

    // 0x180d3e1ed: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5422;

    // 0x180d3e1fb: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t453;
    *(uint8_t*)0x7fff001fedee = t454;
    *(uint8_t*)0x7fff001feded = t455;
    *(uint8_t*)0x7fff001fedec = t456;
    *(uint8_t*)0x7fff001fedeb = t457;
    *(uint8_t*)0x7fff001fedea = t458;
    *(uint8_t*)0x7fff001fede9 = t459;
    *(uint64_t*)0x7fff001fede8 = v5453;

    // 0x180d3e32c: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5795;

    // 0x180d3e3a6: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5830;

    // 0x180d3e3b4: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t460;
    *(uint8_t*)0x7fff001fedae = t461;
    *(uint8_t*)0x7fff001fedad = t462;
    *(uint8_t*)0x7fff001fedac = t463;
    *(uint8_t*)0x7fff001fedab = t464;
    *(uint8_t*)0x7fff001fedaa = t465;
    *(uint8_t*)0x7fff001feda9 = t466;
    *(uint64_t*)0x7fff001feda8 = v5977;

    // 0x180d3e3e4: movzx eax, sil
    *(bytes<0>*)<sym> = t467;
    *(bytes<0>*)<sym> = t468;

    // 0x180d3e3eb: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t469;
    *(uint8_t*)0x7fff001fed9e = t470;
    *(uint8_t*)0x7fff001fed9d = t471;
    *(uint8_t*)0x7fff001fed9c = t472;
    *(uint8_t*)0x7fff001fed9b = t473;
    *(uint8_t*)0x7fff001fed9a = t474;
    *(uint8_t*)0x7fff001fed99 = t475;
    *(uint64_t*)0x7fff001fed98 = v6061;

    // 0x180d3e440: mov qword ptr [r10], rdx
    *(uint8_t*)0x7fff001fee47 = t476;
    *(uint8_t*)0x7fff001fee46 = t477;
    *(uint8_t*)0x7fff001fee45 = t478;
    *(uint8_t*)0x7fff001fee44 = t479;
    *(uint8_t*)0x7fff001fee43 = t480;
    *(uint8_t*)0x7fff001fee42 = t481;
    *(uint8_t*)0x7fff001fee41 = t482;
    *(uint64_t*)0x7fff001fee40 = v5985;

    // 0x180d3e443: mov qword ptr [r10 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t483;
    *(uint8_t*)0x7fff001fee4e = t484;
    *(uint8_t*)0x7fff001fee4d = t485;
    *(uint8_t*)0x7fff001fee4c = t486;
    *(uint8_t*)0x7fff001fee4b = t487;
    *(uint8_t*)0x7fff001fee4a = t488;
    *(uint8_t*)0x7fff001fee49 = t489;
    *(uint64_t*)0x7fff001fee48 = v6095;

    // 0x180d3e496: mov qword ptr [r10 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t490;
    *(uint8_t*)0x7fff001fee7e = t491;
    *(uint8_t*)0x7fff001fee7d = t492;
    *(uint8_t*)0x7fff001fee7c = t493;
    *(uint8_t*)0x7fff001fee7b = t494;
    *(uint8_t*)0x7fff001fee7a = t495;
    *(uint8_t*)0x7fff001fee79 = t496;
    *(uint64_t*)0x7fff001fee78 = v6251;

    // 0x180d3e515: cmp r10, rbx
    *(bytes<0>*)<sym> = v6375;

    // 0x180d3e51f: cmp r10, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d3e596: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t497;
    *(uint8_t*)0x7fff001feebe = t498;
    *(uint8_t*)0x7fff001feebd = t499;
    *(uint8_t*)0x7fff001feebc = t500;
    *(uint8_t*)0x7fff001feebb = t501;
    *(uint8_t*)0x7fff001feeba = t502;
    *(uint8_t*)0x7fff001feeb9 = t503;
    *(uint64_t*)0x7fff001feeb8 = v6574;

    // 0x180d3e634: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t504;
    *(uint8_t*)0x7fff001feec6 = t505;
    *(uint8_t*)0x7fff001feec5 = t506;
    *(uint8_t*)0x7fff001feec4 = t507;
    *(uint8_t*)0x7fff001feec3 = t508;
    *(uint8_t*)0x7fff001feec2 = t509;
    *(uint8_t*)0x7fff001feec1 = t510;
    *(uint64_t*)0x7fff001feec0 = v6766;

    // 0x180d3e65a: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t511;
    *(uint8_t*)0x7fff001feee6 = t512;
    *(uint8_t*)0x7fff001feee5 = t513;
    *(uint8_t*)0x7fff001feee4 = t514;
    *(uint8_t*)0x7fff001feee3 = t515;
    *(uint8_t*)0x7fff001feee2 = t516;
    *(uint8_t*)0x7fff001feee1 = t517;
    *(uint64_t*)0x7fff001feee0 = v6795;

    // 0x180d3e683: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t518;
    *(uint8_t*)0x7fff001fef36 = t519;
    *(uint8_t*)0x7fff001fef35 = t520;
    *(uint8_t*)0x7fff001fef34 = t521;
    *(uint8_t*)0x7fff001fef33 = t522;
    *(uint8_t*)0x7fff001fef32 = t523;
    *(uint8_t*)0x7fff001fef31 = t524;
    *(uint64_t*)0x7fff001fef30 = v6846;

    // 0x180d3e69f: mov qword ptr [r12 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t525;
    *(uint8_t*)0x7fff001fef7e = t526;
    *(uint8_t*)0x7fff001fef7d = t527;
    *(uint8_t*)0x7fff001fef7c = t528;
    *(uint8_t*)0x7fff001fef7b = t529;
    *(uint8_t*)0x7fff001fef7a = t530;
    *(uint8_t*)0x7fff001fef79 = t531;
    *(uint64_t*)0x7fff001fef78 = v6881;

    // 0x180d3e706: mov qword ptr [r12 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v6992;

    // 0x180d3e761: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t532;
    *(uint8_t*)0x7fff001fefbe = t533;
    *(uint8_t*)0x7fff001fefbd = t534;
    *(uint8_t*)0x7fff001fefbc = t535;
    *(uint8_t*)0x7fff001fefbb = t536;
    *(uint8_t*)0x7fff001fefba = t537;
    *(uint8_t*)0x7fff001fefb9 = t538;
    *(uint64_t*)0x7fff001fefb8 = v7083;

    // 0x180d3e7b6: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t539;
    *(uint8_t*)0x7fff001fefde = t540;
    *(uint8_t*)0x7fff001fefdd = t541;
    *(uint8_t*)0x7fff001fefdc = t542;
    *(uint8_t*)0x7fff001fefdb = t543;
    *(uint8_t*)0x7fff001fefda = t544;
    *(uint8_t*)0x7fff001fefd9 = t545;
    *(uint64_t*)0x7fff001fefd8 = v7178;

    // 0x180d3e7cf: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t546;
    *(uint8_t*)0x7fff001fefe6 = t547;
    *(uint8_t*)0x7fff001fefe5 = t548;
    *(uint8_t*)0x7fff001fefe4 = t549;
    *(uint8_t*)0x7fff001fefe3 = t550;
    *(uint8_t*)0x7fff001fefe2 = t551;
    *(uint8_t*)0x7fff001fefe1 = t552;
    *(uint64_t*)0x7fff001fefe0 = v7207;

    // 0x180401232: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x12;
    *(uint64_t*)0x7fff001fee38 = 0x180401237;

    // 0x18040123f: call 0x1801975be
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x12;
    *(uint64_t*)0x7fff001feff8 = 0x180401244;

    // 0x1801975be: push r15
    *(uint8_t*)0x7fff001feff7 = t553;
    *(uint8_t*)0x7fff001feff6 = t554;
    *(uint8_t*)0x7fff001feff5 = t555;
    *(uint8_t*)0x7fff001feff4 = t556;
    *(uint8_t*)0x7fff001feff3 = t557;
    *(uint8_t*)0x7fff001feff2 = t558;
    *(uint8_t*)0x7fff001feff1 = t559;
    *(uint64_t*)0x7fff001feff0 = v7462;

    // 0x1801975c0: push r14
    *(uint8_t*)0x7fff001fefef = t560;
    *(uint8_t*)0x7fff001fefee = t561;
    *(uint8_t*)0x7fff001fefed = t562;
    *(uint8_t*)0x7fff001fefec = t563;
    *(uint8_t*)0x7fff001fefeb = t564;
    *(uint8_t*)0x7fff001fefea = t565;
    *(uint8_t*)0x7fff001fefe9 = t566;
    *(uint64_t*)0x7fff001fefe8 = v7466;

    // 0x1801975c2: push r13
    *(uint8_t*)0x7fff001fefe7 = t567;
    *(uint8_t*)0x7fff001fefe6 = t568;
    *(uint8_t*)0x7fff001fefe5 = t569;
    *(uint8_t*)0x7fff001fefe4 = t570;
    *(uint8_t*)0x7fff001fefe3 = t571;
    *(uint8_t*)0x7fff001fefe2 = t572;
    *(uint8_t*)0x7fff001fefe1 = t573;
    *(uint64_t*)0x7fff001fefe0 = v7486;

    // 0x1801975c4: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7476;

    // 0x1801975c6: push rsi
    *(uint8_t*)0x7fff001fefd7 = t574;
    *(uint8_t*)0x7fff001fefd6 = t575;
    *(uint8_t*)0x7fff001fefd5 = t576;
    *(uint8_t*)0x7fff001fefd4 = t577;
    *(uint8_t*)0x7fff001fefd3 = t578;
    *(uint8_t*)0x7fff001fefd2 = t579;
    *(uint8_t*)0x7fff001fefd1 = t580;
    *(uint64_t*)0x7fff001fefd0 = v7482;

    // 0x1801975c7: push rdi
    *(uint8_t*)0x7fff001fefcf = t581;
    *(uint8_t*)0x7fff001fefce = t582;
    *(uint8_t*)0x7fff001fefcd = t583;
    *(uint8_t*)0x7fff001fefcc = t584;
    *(uint8_t*)0x7fff001fefcb = t585;
    *(uint8_t*)0x7fff001fefca = t586;
    *(uint8_t*)0x7fff001fefc9 = t587;
    *(uint64_t*)0x7fff001fefc8 = v7440;

    // 0x1801975c8: push rbp
    *(uint8_t*)0x7fff001fefc7 = t588;
    *(uint8_t*)0x7fff001fefc6 = t589;
    *(uint8_t*)0x7fff001fefc5 = t590;
    *(uint8_t*)0x7fff001fefc4 = t591;
    *(uint8_t*)0x7fff001fefc3 = t592;
    *(uint8_t*)0x7fff001fefc2 = t593;
    *(uint8_t*)0x7fff001fefc1 = t594;
    *(uint64_t*)0x7fff001fefc0 = v7496;

    // 0x1801975c9: push rbx
    *(uint8_t*)0x7fff001fefbf = t595;
    *(uint8_t*)0x7fff001fefbe = t596;
    *(uint8_t*)0x7fff001fefbd = t597;
    *(uint8_t*)0x7fff001fefbc = t598;
    *(uint8_t*)0x7fff001fefbb = t599;
    *(uint8_t*)0x7fff001fefba = t600;
    *(uint8_t*)0x7fff001fefb9 = t601;
    *(uint64_t*)0x7fff001fefb8 = v7474;

    // 0x1801975ce: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fefb7 = t602;
    *(uint8_t*)0x7fff001fefb6 = t603;
    *(uint8_t*)0x7fff001fefb5 = t604;
    *(uint8_t*)0x7fff001fefb4 = t605;
    *(uint8_t*)0x7fff001fefb3 = t606;
    *(uint8_t*)0x7fff001fefb2 = t607;
    *(uint8_t*)0x7fff001fefb1 = t608;
    *(uint64_t*)0x7fff001fefb0 = v7446;

    // 0x1801975d3: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fefaf = t609;
    *(uint8_t*)0x7fff001fefae = t610;
    *(uint8_t*)0x7fff001fefad = t611;
    *(uint8_t*)0x7fff001fefac = t612;
    *(uint8_t*)0x7fff001fefab = t613;
    *(uint8_t*)0x7fff001fefaa = t614;
    *(uint8_t*)0x7fff001fefa9 = t615;
    *(uint64_t*)0x7fff001fefa8 = v7456;

    // 0x18019765d: mov qword ptr [rsp + 0x30], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7737;

    // 0x1801976a3: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x19;
    *(uint8_t*)0x7fff001fef69 = 0x76;
    *(uint64_t*)0x7fff001fef68 = 0x1801976a5;

    // 0x86977af0cae4762c: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t616;
    *(uint8_t*)0x86977af0cae4762c = t616;

    // 0x86977af0cae4762e: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t617;
    *(uint8_t*)0x86977af0cae4762c = t617;

    // 0x86977af0cae47630: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t618;
    *(uint8_t*)0x86977af0cae4762c = t618;

    // 0x86977af0cae47632: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t619;
    *(uint8_t*)0x86977af0cae4762c = t619;

    // 0x86977af0cae47634: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t620;
    *(uint8_t*)0x86977af0cae4762c = t620;

    // 0x86977af0cae47636: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t621;
    *(uint8_t*)0x86977af0cae4762c = t621;

    // 0x86977af0cae47638: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t622;
    *(uint8_t*)0x86977af0cae4762c = t622;

    // 0x86977af0cae4763a: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t623;
    *(uint8_t*)0x86977af0cae4762c = t623;

    // 0x86977af0cae4763c: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t624;
    *(uint8_t*)0x86977af0cae4762c = t624;

    // 0x86977af0cae4763e: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t625;
    *(uint8_t*)0x86977af0cae4762c = t625;

    // 0x86977af0cae47640: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t626;
    *(uint8_t*)0x86977af0cae4762c = t626;

    // 0x86977af0cae47642: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t627;
    *(uint8_t*)0x86977af0cae4762c = t627;

    // 0x86977af0cae47644: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t628;
    *(uint8_t*)0x86977af0cae4762c = t628;

    // 0x86977af0cae47646: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t629;
    *(uint8_t*)0x86977af0cae4762c = t629;

    // 0x86977af0cae47648: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t630;
    *(uint8_t*)0x86977af0cae4762c = t630;

    // 0x86977af0cae4764a: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t631;
    *(uint8_t*)0x86977af0cae4762c = t631;

    // 0x86977af0cae4764c: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t632;
    *(uint8_t*)0x86977af0cae4762c = t632;

    // 0x86977af0cae4764e: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t633;
    *(uint8_t*)0x86977af0cae4762c = t633;

    // 0x86977af0cae47650: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t634;
    *(uint8_t*)0x86977af0cae4762c = t634;

    // 0x86977af0cae47652: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t635;
    *(uint8_t*)0x86977af0cae4762c = t635;

    // 0x86977af0cae47654: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t636;
    *(uint8_t*)0x86977af0cae4762c = t636;

    // 0x86977af0cae47656: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t637;
    *(uint8_t*)0x86977af0cae4762c = t637;

    // 0x86977af0cae47658: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t638;
    *(uint8_t*)0x86977af0cae4762c = t638;

    // 0x86977af0cae4765a: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t639;
    *(uint8_t*)0x86977af0cae4762c = t639;

    // 0x86977af0cae4765c: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t640;
    *(uint8_t*)0x86977af0cae4762c = t640;

    // 0x86977af0cae4765e: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t641;
    *(uint8_t*)0x86977af0cae4762c = t641;

    // 0x86977af0cae47660: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t642;
    *(uint8_t*)0x86977af0cae4762c = t642;

    // 0x86977af0cae47662: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t643;
    *(uint8_t*)0x86977af0cae4762c = t643;

    // 0x86977af0cae47664: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t644;
    *(uint8_t*)0x86977af0cae4762c = t644;

    // 0x86977af0cae47666: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t645;
    *(uint8_t*)0x86977af0cae4762c = t645;

    // 0x86977af0cae47668: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t646;
    *(uint8_t*)0x86977af0cae4762c = t646;

    // 0x86977af0cae4766a: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t647;
    *(uint8_t*)0x86977af0cae4762c = t647;

    // 0x86977af0cae4766c: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t648;
    *(uint8_t*)0x86977af0cae4762c = t648;

    // 0x86977af0cae4766e: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t649;
    *(uint8_t*)0x86977af0cae4762c = t649;

    // 0x86977af0cae47670: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t650;
    *(uint8_t*)0x86977af0cae4762c = t650;

    // 0x86977af0cae47672: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t651;
    *(uint8_t*)0x86977af0cae4762c = t651;

    // 0x86977af0cae47674: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t652;
    *(uint8_t*)0x86977af0cae4762c = t652;

    // 0x86977af0cae47676: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t653;
    *(uint8_t*)0x86977af0cae4762c = t653;

    // 0x86977af0cae47678: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t654;
    *(uint8_t*)0x86977af0cae4762c = t654;

    // 0x86977af0cae4767a: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t655;
    *(uint8_t*)0x86977af0cae4762c = t655;

    // 0x86977af0cae4767c: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t656;
    *(uint8_t*)0x86977af0cae4762c = t656;

    // 0x86977af0cae4767e: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t657;
    *(uint8_t*)0x86977af0cae4762c = t657;

    // 0x86977af0cae47680: add byte ptr [rax], al
    *(uint8_t*)0x86977af0cae4762c = t658;
    *(uint8_t*)0x86977af0cae4762c = t658;
```
