# Devirtualized pseudocode — chain driver_140457f8b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140457f8b` |
| seed | `0xea1c88a2011fc828` |
| insns_emulated | `3510` |
| expected_insns | `834` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb75025aa16b43335` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 804 |
| raw mem_writes | 6218 |
| stmts after lifting | 1878 |
| constant-only writes before fold | 975 |
| constant-only writes after fold  | 975 |
| byte-stores coalesced | 94 |
| stmts killed by DCE | 446 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0xb75025aa16b41ec9
   rcx = 0x0
   rdx = 0x150
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb75025aa16b43337
```

## CSE common sub-expressions

```
    t1 = (v3246 - v2833)
    t2 = (v3259 - v2841)
    t3 = (v3269 + v3276)
    t4 = (v3300 + v3292)
    t5 = (v3360 + v3147)
    t6 = -(v3367)
    t7 = (v3369 + v2821)
    t8 = (v3377 + 0xffffffffffffff18)
    t9 = (v3393 + v3385)
   t10 = (v3360 + v3276)
   t11 = (v3447 - v3310)
   t12 = (v3463 + v3455)
   t13 = (v3483 + v3310)
   t14 = (v4131 ^ v4129)
   t15 = (v4133 * v4129)
   t16 = (v4144 >> 0x3c)
   t17 = (v4153 >> 0x20)
   t18 = (v4155 >> (zext<64>(extract<7:0>(v4146)) & 0x3f))
   t19 = (v4162 ^ v4140)
   t20 = (v4178 ^ v4176)
   t21 = (v4180 * v4176)
   t22 = (v4191 >> 0x3c)
   t23 = (v4200 >> 0x20)
   t24 = (v4202 >> (zext<64>(extract<7:0>(v4193)) & 0x3f))
   t25 = (v4169 * v4129)
   t26 = (v4209 ^ v4187)
   t27 = (v4220 * v4176)
   t28 = (v4233 ^ v4231)
   t29 = (v4235 * v4231)
   t30 = (v4246 >> 0x3c)
   t31 = (v4255 >> 0x20)
   t32 = (v4257 >> (zext<64>(extract<7:0>(v4248)) & 0x3f))
   t33 = (v4264 ^ v4242)
   t34 = (v4271 * v4231)
   t35 = (v4278 ^ v4216)
   t36 = (v4289 ^ v4282)
   t37 = (v4300 ^ v4298)
   t38 = (v4302 * v4298)
   t39 = (v4313 >> 0x3c)
   t40 = (v4322 >> 0x20)
   t41 = (v4324 >> (zext<64>(extract<7:0>(v4315)) & 0x3f))
   t42 = (v4331 ^ v4309)
   t43 = (v4338 * v4298)
   t44 = (v4345 ^ v4216)
   t45 = (v4356 ^ v4349)
   t46 = (v4227 ^ v4216)
   t47 = (v4383 + v4365)
   t48 = (v4358 | v4291)
   t49 = concat(0x0, ((v4405 == 1) ? 0x1 : 0x0))
   t50 = (v4521 ^ v4519)
   t51 = (v4523 * v4519)
   t52 = (v4534 >> 0x3c)
   t53 = (v4543 >> 0x20)
   t54 = (v4545 >> (zext<64>(extract<7:0>(v4536)) & 0x3f))
   t55 = (v4552 ^ v4530)
   t56 = (v4572 * v4519)
   t57 = (v4579 ^ v4216)
   t58 = concat(0x0, ((v4605 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v4649)
   t60 = (v4385 * v4650)
   t61 = (v4701 - v4697)
   t62 = (v4711 + v4703)
   t63 = (v4735 ^ v4733)
   t64 = (v4737 * v4733)
   t65 = (v4748 >> 0x3c)
   t66 = (v4757 >> 0x20)
   t67 = (v4759 >> (zext<64>(extract<7:0>(v4750)) & 0x3f))
   t68 = (v4766 ^ v4744)
   t69 = (v4782 ^ v4780)
   t70 = (v4784 * v4780)
   t71 = (v4795 >> 0x3c)
   t72 = (v4804 >> 0x20)
   t73 = (v4806 >> (zext<64>(extract<7:0>(v4797)) & 0x3f))
   t74 = (v4773 * v4733)
   t75 = (v4813 ^ v4791)
   t76 = (v4824 * v4780)
   t77 = (v4831 ^ v4820)
   t78 = (v4844 ^ v4842)
   t79 = (v4846 * v4842)
   t80 = (v4857 >> 0x3c)
   t81 = (v4866 >> 0x20)
   t82 = (v4868 >> (zext<64>(extract<7:0>(v4859)) & 0x3f))
   t83 = (v4882 ^ v4835)
   t84 = (v4875 ^ v4853)
   t85 = (v4891 * v4842)
   t86 = (v4898 ^ v4820)
   t87 = (v4909 ^ v4902)
   t88 = (v4911 | v4884)
   t89 = (v4927 ^ v4925)
   t90 = (v4929 * v4925)
   t91 = (v4940 >> 0x3c)
   t92 = (v4949 >> 0x20)
   t93 = (v4951 >> (zext<64>(extract<7:0>(v4942)) & 0x3f))
   t94 = (v4958 ^ v4936)
   t95 = (v4965 * v4925)
   t96 = (v4972 ^ v4820)
   t97 = (v4983 ^ v4976)
   t98 = (v5016 - v4725)
   t99 = (v4985 | v4918)
  t100 = concat(0x0, ((v5042 == 1) ? 0x1 : 0x0))
  t101 = (v4127 ^ v5046)
  t102 = (v5048 * v5046)
  t103 = (v5059 >> 0x3c)
  t104 = (v5068 >> 0x20)
  t105 = (v5070 >> (zext<64>(extract<7:0>(v5061)) & 0x3f))
  t106 = zext<?>(v5084)
  t107 = (v5077 ^ v5055)
  t108 = (v5103 * v5046)
  t109 = (v5110 ^ v4820)
  t110 = (v5132 - v4725)
  t111 = (v5134 - v5026)
  t112 = (v5150 + v5142)
  t113 = (v5152 * v5085)
  t114 = (v5026 + v5160)
  t115 = (v5175 + v4725)
  t116 = (v5196 - v5188)
  t117 = (v5233 ^ v5231)
  t118 = (v5235 * v5231)
  t119 = (v5246 >> 0x3c)
  t120 = (v5255 >> 0x20)
  t121 = (v5257 >> (zext<64>(extract<7:0>(v5248)) & 0x3f))
  t122 = (v5271 - v5223)
  t123 = (v5264 ^ v5242)
  t124 = (v5281 * v5231)
  t125 = (v5294 ^ v5292)
  t126 = (v5296 * v5292)
  t127 = (v5307 >> 0x3c)
  t128 = (v5316 >> 0x20)
  t129 = (v5318 >> (zext<64>(extract<7:0>(v5309)) & 0x3f))
  t130 = (v5325 ^ v5303)
  t131 = (v5332 * v5292)
  t132 = (v5288 ^ v5339)
  t133 = (v5350 ^ v5343)
  t134 = (v5361 ^ v5359)
  t135 = (v5363 * v5359)
  t136 = (v5374 >> 0x3c)
  t137 = (v5383 >> 0x20)
  t138 = (v5385 >> (zext<64>(extract<7:0>(v5376)) & 0x3f))
  t139 = (v5392 ^ v5370)
  t140 = (v5399 * v5359)
  t141 = (v5406 ^ v5339)
  t142 = (v5417 ^ v5410)
  t143 = (v5419 | v5352)
  t144 = concat(extract<63:8>(v5352), ((v5459 == 1) ? 0x1 : 0x0))
  t145 = concat(extract<63:8>(v5352), 0x0)
  t146 = (v5472 ^ v5470)
  t147 = (v5474 * v5470)
  t148 = (v5485 >> 0x3c)
  t149 = (v5494 >> 0x20)
  t150 = (v5496 >> (zext<64>(extract<7:0>(v5487)) & 0x3f))
  t151 = (v5503 ^ v5481)
  t152 = (v5510 * v5470)
  t153 = (v5517 ^ v5339)
  t154 = concat(0x0, ((v5536 == 1) ? 0x1 : 0x0))
  t155 = (v4472 ^ v5551)
  t156 = (v5553 * v5551)
  t157 = (v5564 >> 0x3c)
  t158 = (v5573 >> 0x20)
  t159 = (v5575 >> (zext<64>(extract<7:0>(v5566)) & 0x3f))
  t160 = (v5582 ^ v5560)
  t161 = (v5589 * v5551)
  t162 = (v5596 ^ v5339)
  t163 = (v5600 - v4725)
  t164 = (v5607 - v5026)
  t165 = (v5615 - v5160)
  t166 = (v5647 + v5639)
  t167 = (v4725 + v4407)
  t168 = (v5657 + v5175)
  t169 = (v5689 + v5681)
  t170 = (v5752 - v5722)
  t171 = (v5775 * v5754)
  t172 = (v5781 | v4998)
  t173 = (v5812 - v5777)
  t174 = (v5820 * v5803)
  t175 = (v5722 + v5777)
  t176 = (v5840 - v5777)
  t177 = (v5832 + v5828)
  t178 = (v5842 - v5828)
  t179 = (v5935 - v5926)
  t180 = (v5945 + v5937)
  t181 = (v5964 | v5973)
  t182 = (v5947 * v5991)
  t183 = (v6000 + v6008)
  t184 = (v6132 - v6125)
  t185 = (v6134 * v5991)
  t186 = (v6142 + v6125)
  t187 = (v6220 * v6194)
  t188 = (v6204 - v6222)
  t189 = (v6226 * v5973)
  t190 = (v6212 - v6222)
  t191 = (v6222 + v6234)
  t192 = (v6238 - v6234)
  t193 = (v6194 - v6246)
  t194 = (v6169 + v6246)
  t195 = (v6328 + v6320)
  t196 = (v5768 * v6442)
  t197 = (v6462 - v6454)
  t198 = (v6430 + v6464)
  t199 = (v6472 * v5973)
  t200 = (v6486 - v6454)
  t201 = (v6493 - v6480)
  t202 = (v6509 + v6501)
  t203 = (v6450 + v6480)
  t204 = (v6527 - v6519)
  t205 = (v6480 + v6454)
  t206 = (v6632 + v6604)
  t207 = (v6634 + v6630)
  t208 = (v6664 + v6656)
  t209 = (v6666 * v6690)
  t210 = (v6674 + v6692)
  t211 = (v6682 - v6692)
  t212 = (v6712 + v6704)
  t213 = (v6594 + v4365)
  t214 = (v6766 * v6768)
  t215 = (v6774 * v6768)
  t216 = (v6780 + v6776)
  t217 = (v6802 + v6794)
  t218 = (v6794 - v6812)
  t219 = (v6824 + v6816)
  t220 = (v6826 * v6690)
  t221 = (v6816 - v6834)
  t222 = (v6838 + v6846)
  t223 = (v6862 + v6854)
  t224 = (v6876 + v6846)
  t225 = (v6770 + v6630)
  t226 = (v6904 + v6812)
  t227 = (v6912 + v6834)
  t228 = (v6952 + v6944)
  t229 = (v6954 + v5733)
  t230 = extract<63:56>(v2048)
  t231 = extract<55:48>(v2048)
  t232 = extract<47:40>(v2048)
  t233 = extract<39:32>(v2048)
  t234 = extract<31:24>(v2048)
  t235 = extract<23:16>(v2048)
  t236 = extract<15:8>(v2048)
  t237 = extract<63:56>(v2050)
  t238 = extract<55:48>(v2050)
  t239 = extract<47:40>(v2050)
  t240 = extract<39:32>(v2050)
  t241 = extract<31:24>(v2050)
  t242 = extract<23:16>(v2050)
  t243 = extract<15:8>(v2050)
  t244 = extract<63:56>(v2054)
  t245 = extract<55:48>(v2054)
  t246 = extract<47:40>(v2054)
  t247 = extract<39:32>(v2054)
  t248 = extract<31:24>(v2054)
  t249 = extract<23:16>(v2054)
  t250 = extract<15:8>(v2054)
  t251 = extract<63:56>(v2058)
  t252 = extract<55:48>(v2058)
  t253 = extract<47:40>(v2058)
  t254 = extract<39:32>(v2058)
  t255 = extract<31:24>(v2058)
  t256 = extract<23:16>(v2058)
  t257 = extract<15:8>(v2058)
  t258 = extract<63:56>(v2056)
  t259 = extract<55:48>(v2056)
  t260 = extract<47:40>(v2056)
  t261 = extract<39:32>(v2056)
  t262 = extract<31:24>(v2056)
  t263 = extract<23:16>(v2056)
  t264 = extract<15:8>(v2056)
  t265 = extract<63:56>(v2051)
  t266 = extract<55:48>(v2051)
  t267 = extract<47:40>(v2051)
  t268 = extract<39:32>(v2051)
  t269 = extract<31:24>(v2051)
  t270 = extract<23:16>(v2051)
  t271 = extract<15:8>(v2051)
  t272 = extract<63:56>(v2053)
  t273 = extract<55:48>(v2053)
  t274 = extract<47:40>(v2053)
  t275 = extract<39:32>(v2053)
  t276 = extract<31:24>(v2053)
  t277 = extract<23:16>(v2053)
  t278 = extract<15:8>(v2053)
  t279 = extract<63:56>(v2055)
  t280 = extract<55:48>(v2055)
  t281 = extract<47:40>(v2055)
  t282 = extract<39:32>(v2055)
  t283 = extract<31:24>(v2055)
  t284 = extract<23:16>(v2055)
  t285 = extract<15:8>(v2055)
  t286 = extract<63:56>(v2057)
  t287 = extract<55:48>(v2057)
  t288 = extract<47:40>(v2057)
  t289 = extract<39:32>(v2057)
  t290 = extract<31:24>(v2057)
  t291 = extract<23:16>(v2057)
  t292 = extract<15:8>(v2057)
  t293 = extract<63:56>(v2403)
  t294 = extract<55:48>(v2403)
  t295 = extract<47:40>(v2403)
  t296 = extract<39:32>(v2403)
  t297 = extract<31:24>(v2403)
  t298 = extract<23:16>(v2403)
  t299 = extract<15:8>(v2403)
  t300 = extract<63:56>(v2059)
  t301 = extract<55:48>(v2059)
  t302 = extract<47:40>(v2059)
  t303 = extract<39:32>(v2059)
  t304 = extract<31:24>(v2059)
  t305 = extract<23:16>(v2059)
  t306 = extract<15:8>(v2059)
  t307 = extract<63:56>(v2049)
  t308 = extract<55:48>(v2049)
  t309 = extract<47:40>(v2049)
  t310 = extract<39:32>(v2049)
  t311 = extract<31:24>(v2049)
  t312 = extract<23:16>(v2049)
  t313 = extract<15:8>(v2049)
  t314 = extract<63:56>(v3147)
  t315 = extract<55:48>(v3147)
  t316 = extract<47:40>(v3147)
  t317 = extract<39:32>(v3147)
  t318 = extract<31:24>(v3147)
  t319 = extract<23:16>(v3147)
  t320 = extract<15:8>(v3147)
  t321 = extract<63:56>(v3505)
  t322 = extract<55:48>(v3505)
  t323 = extract<47:40>(v3505)
  t324 = extract<39:32>(v3505)
  t325 = extract<31:24>(v3505)
  t326 = extract<23:16>(v3505)
  t327 = extract<15:8>(v3505)
  t328 = extract<63:56>(v3808)
  t329 = extract<55:48>(v3808)
  t330 = extract<47:40>(v3808)
  t331 = extract<39:32>(v3808)
  t332 = extract<31:24>(v3808)
  t333 = extract<23:16>(v3808)
  t334 = extract<15:8>(v3808)
  t335 = extract<63:56>(v4365)
  t336 = extract<55:48>(v4365)
  t337 = extract<47:40>(v4365)
  t338 = extract<39:32>(v4365)
  t339 = extract<31:24>(v4365)
  t340 = extract<23:16>(v4365)
  t341 = extract<15:8>(v4365)
  t342 = extract<63:56>(v4420)
  t343 = extract<55:48>(v4420)
  t344 = extract<47:40>(v4420)
  t345 = extract<39:32>(v4420)
  t346 = extract<31:24>(v4420)
  t347 = extract<23:16>(v4420)
  t348 = extract<15:8>(v4420)
  t349 = extract<63:56>(v4433)
  t350 = extract<55:48>(v4433)
  t351 = extract<47:40>(v4433)
  t352 = extract<39:32>(v4433)
  t353 = extract<31:24>(v4433)
  t354 = extract<23:16>(v4433)
  t355 = extract<15:8>(v4433)
  t356 = extract<63:56>(v4446)
  t357 = extract<55:48>(v4446)
  t358 = extract<47:40>(v4446)
  t359 = extract<39:32>(v4446)
  t360 = extract<31:24>(v4446)
  t361 = extract<23:16>(v4446)
  t362 = extract<15:8>(v4446)
  t363 = extract<63:56>(v4474)
  t364 = extract<55:48>(v4474)
  t365 = extract<47:40>(v4474)
  t366 = extract<39:32>(v4474)
  t367 = extract<31:24>(v4474)
  t368 = extract<23:16>(v4474)
  t369 = extract<15:8>(v4474)
  t370 = (v4583 - v4590)
  t371 = (extract<31:0>(v4607) & extract<31:0>(v4517))
  t372 = extract<63:56>(v4650)
  t373 = extract<55:48>(v4650)
  t374 = extract<47:40>(v4650)
  t375 = extract<39:32>(v4650)
  t376 = extract<31:24>(v4649)
  t377 = extract<23:16>(v4649)
  t378 = extract<15:8>(v4649)
  t379 = (extract<31:0>(v5044) & 0x1)
  t380 = extract<63:56>(v5085)
  t381 = extract<55:48>(v5085)
  t382 = extract<47:40>(v5085)
  t383 = extract<39:32>(v5085)
  t384 = extract<31:24>(v5084)
  t385 = extract<23:16>(v5084)
  t386 = extract<15:8>(v5084)
  t387 = extract<63:56>(v5114)
  t388 = extract<55:48>(v5114)
  t389 = extract<47:40>(v5114)
  t390 = extract<39:32>(v5114)
  t391 = extract<31:24>(v5114)
  t392 = extract<23:16>(v5114)
  t393 = extract<15:8>(v5114)
  t394 = extract<63:56>(v5175)
  t395 = extract<55:48>(v5175)
  t396 = extract<47:40>(v5175)
  t397 = extract<39:32>(v5175)
  t398 = extract<31:24>(v5175)
  t399 = extract<23:16>(v5175)
  t400 = extract<15:8>(v5175)
  t401 = (v5521 - v5528)
  t402 = extract<63:56>(v5733)
  t403 = extract<55:48>(v5733)
  t404 = extract<47:40>(v5733)
  t405 = extract<39:32>(v5733)
  t406 = extract<31:24>(v5733)
  t407 = extract<23:16>(v5733)
  t408 = extract<15:8>(v5733)
  t409 = extract<63:56>(v5783)
  t410 = extract<55:48>(v5783)
  t411 = extract<47:40>(v5783)
  t412 = extract<39:32>(v5783)
  t413 = extract<31:24>(v5783)
  t414 = extract<23:16>(v5783)
  t415 = extract<15:8>(v5783)
  t416 = extract<63:56>(v5892)
  t417 = extract<55:48>(v5892)
  t418 = extract<47:40>(v5892)
  t419 = extract<39:32>(v5892)
  t420 = extract<31:24>(v5892)
  t421 = extract<23:16>(v5892)
  t422 = extract<15:8>(v5892)
  t423 = extract<63:56>(v6012)
  t424 = extract<55:48>(v6012)
  t425 = extract<47:40>(v6012)
  t426 = extract<39:32>(v6012)
  t427 = extract<31:24>(v6012)
  t428 = extract<23:16>(v6012)
  t429 = extract<15:8>(v6012)
  t430 = extract<63:56>(v6146)
  t431 = extract<55:48>(v6146)
  t432 = extract<47:40>(v6146)
  t433 = extract<39:32>(v6146)
  t434 = extract<31:24>(v6146)
  t435 = extract<23:16>(v6146)
  t436 = extract<15:8>(v6146)
  t437 = extract<63:56>(v6342)
  t438 = extract<55:48>(v6342)
  t439 = extract<47:40>(v6342)
  t440 = extract<39:32>(v6342)
  t441 = extract<31:24>(v6342)
  t442 = extract<23:16>(v6342)
  t443 = extract<15:8>(v6342)
  t444 = extract<63:56>(v6398)
  t445 = extract<55:48>(v6398)
  t446 = extract<47:40>(v6398)
  t447 = extract<39:32>(v6398)
  t448 = extract<31:24>(v6398)
  t449 = extract<23:16>(v6398)
  t450 = extract<15:8>(v6398)
  t451 = extract<63:56>(v6571)
  t452 = extract<55:48>(v6571)
  t453 = extract<47:40>(v6571)
  t454 = extract<39:32>(v6571)
  t455 = extract<31:24>(v6571)
  t456 = extract<23:16>(v6571)
  t457 = extract<15:8>(v6571)
  t458 = extract<63:56>(v6728)
  t459 = extract<55:48>(v6728)
  t460 = extract<47:40>(v6728)
  t461 = extract<39:32>(v6728)
  t462 = extract<31:24>(v6728)
  t463 = extract<23:16>(v6728)
  t464 = extract<15:8>(v6728)
  t465 = extract<63:56>(v6747)
  t466 = extract<55:48>(v6747)
  t467 = extract<47:40>(v6747)
  t468 = extract<39:32>(v6747)
  t469 = extract<31:24>(v6747)
  t470 = extract<23:16>(v6747)
  t471 = extract<15:8>(v6747)
  t472 = extract<7:0>(v7030)
  t473 = (0x2 * extract<7:0>(v7030))
  t474 = (0x3 * extract<7:0>(v7030))
  t475 = (0x4 * extract<7:0>(v7030))
  t476 = (0x5 * extract<7:0>(v7030))
  t477 = (0x6 * extract<7:0>(v7030))
  t478 = (0x7 * extract<7:0>(v7030))
  t479 = (0x8 * extract<7:0>(v7030))
  t480 = (0x9 * extract<7:0>(v7030))
  t481 = (0xa * extract<7:0>(v7030))
  t482 = (0xb * extract<7:0>(v7030))
  t483 = (0xc * extract<7:0>(v7030))
  t484 = (0xd * extract<7:0>(v7030))
  t485 = (0xe * extract<7:0>(v7030))
  t486 = (0xf * extract<7:0>(v7030))
  t487 = (0x10 * extract<7:0>(v7030))
  t488 = (0x11 * extract<7:0>(v7030))
  t489 = (0x12 * extract<7:0>(v7030))
  t490 = (0x13 * extract<7:0>(v7030))
  t491 = (0x14 * extract<7:0>(v7030))
  t492 = (0x15 * extract<7:0>(v7030))
  t493 = (0x16 * extract<7:0>(v7030))
  t494 = (0x17 * extract<7:0>(v7030))
  t495 = (0x18 * extract<7:0>(v7030))
  t496 = (0x19 * extract<7:0>(v7030))
  t497 = (0x1a * extract<7:0>(v7030))
  t498 = (0x1b * extract<7:0>(v7030))
  t499 = (0x1c * extract<7:0>(v7030))
  t500 = (0x1d * extract<7:0>(v7030))
  t501 = (0x1e * extract<7:0>(v7030))
  t502 = (0x1f * extract<7:0>(v7030))
  t503 = (0x20 * extract<7:0>(v7030))
  t504 = (0x21 * extract<7:0>(v7030))
  t505 = (0x22 * extract<7:0>(v7030))
  t506 = (0x23 * extract<7:0>(v7030))
  t507 = (0x24 * extract<7:0>(v7030))
  t508 = (0x25 * extract<7:0>(v7030))
  t509 = (0x26 * extract<7:0>(v7030))
  t510 = (0x27 * extract<7:0>(v7030))
  t511 = (0x28 * extract<7:0>(v7030))
  t512 = (0x29 * extract<7:0>(v7030))
  t513 = (0x2a * extract<7:0>(v7030))
  t514 = (0x2b * extract<7:0>(v7030))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14275c8bd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a07045: mov rbp, rsp
    rbp = v2809;

    // 0x142a0704f: mov r15, r12
    r15 = v2673;

    // 0x142a07052: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x142a0705a: mov rsi, qword ptr [r12 + 0x1a8]
    rsi = v2755;

    // 0x142a07062: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v2770;

    // 0x142a0707e: mov rdi, r12
    rdi = v2848;

    // 0x142a0709b: mov r9, rsi
    r9 = v2835;

    // 0x142a0709e: mov r10, rsi
    r10 = v2835;

    // 0x142a070a8: mov rcx, r9
    rcx = v2883;

    // 0x142a070af: mov rsi, r9
    rsi = v2883;

    // 0x142a070cd: mov r9, r10
    r9 = v2874;

    // 0x142a070d7: mov rcx, r9
    rcx = v2942;

    // 0x142a070de: mov r8, r9
    r8 = v2942;

    // 0x142a07109: mov r9, r10
    r9 = v2874;

    // 0x142a0710c: mov r13, r10
    r13 = v2874;

    // 0x142a0711a: mov rcx, r9
    rcx = v3022;

    // 0x142a07121: mov r10, r9
    r10 = v3022;

    // 0x142a07135: mov rax, r8
    rax = v2978;

    // 0x142a0715c: mov r9, r13
    r9 = v3002;

    // 0x142a07166: mov rcx, r9
    rcx = v3118;

    // 0x142a0716d: mov r10, r9
    r10 = v3118;

    // 0x142a07177: mov r8, qword ptr [r15 + 0x120]
    r8 = v2057;

    // 0x142a071ba: mov rax, rsi
    rax = v3220;

    // 0x142a071c8: mov rsi, r8
    rsi = v3147;

    // 0x142a071cf: sub rsi, r11
    rsi = t1;

    // 0x142a071df: sub rsi, rbx
    rsi = t2;

    // 0x142a071e2: add rdi, rsi
    rdi = t3;

    // 0x142a071e5: sub rdi, rdx
    rdi = v3284;

    // 0x142a071f2: add rcx, rdi
    rcx = t4;

    // 0x142a071f5: imul rcx, rax
    rcx = v3302;

    // 0x142a0722d: lea r9, [rdi + r8]
    r9 = t5;

    // 0x142a07231: neg r9
    r9 = t6;

    // 0x142a07234: add r9, rbp
    r9 = t7;

    // 0x142a07237: add r9, -0xe8
    r9 = t8;

    // 0x142a07248: add r10, r9
    r10 = t9;

    // 0x142a0724b: add rdi, rsi
    rdi = t10;

    // 0x142a0724e: mov r9, r15
    r9 = v2831;

    // 0x142a07251: mov r13, qword ptr [r15 + 0xf0]
    r13 = v2406;

    // 0x142a07266: add rdi, r10
    rdi = v3403;

    // 0x142a07269: sub rdi, rdx
    rdi = v3439;

    // 0x142a0726c: sub rdi, rcx
    rdi = t11;

    // 0x142a07279: add rsi, rdi
    rsi = t12;

    // 0x142a0727c: mov rdi, rbx
    rdi = v2841;

    // 0x142a07282: add rdi, rdx
    rdi = v3475;

    // 0x142a07285: add rdi, rcx
    rdi = t13;

    // 0x142a07288: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3345;

    // 0x142a07290: add rdi, rsi
    rdi = v3491;

    // 0x142a072a4: mov rcx, qword ptr [r15 + 0xa8]
    rcx = v2315;

    // 0x142a072ae: mov rsi, r12
    rsi = v3535;

    // 0x142a072d3: lea r10, [r8 + rdx]
    r10 = v3526;

    // 0x142a0730b: add rdi, r11
    rdi = v3623;

    // 0x142a0730e: mov r15, qword ptr [rbp - 0x20]
    r15 = v3220;

    // 0x142a07312: imul rsi, r15
    rsi = v3588;

    // 0x142a07329: add r8, rdx
    r8 = v3667;

    // 0x142a07333: add r8, rax
    r8 = v3683;

    // 0x142a07336: mov rsi, r13
    rsi = v3413;

    // 0x142a07347: mov rax, rsi
    rax = v3705;

    // 0x142a0734d: mov rcx, rax
    rcx = v3716;

    // 0x142a0739c: mov r12, r9
    r12 = v3411;

    // 0x142a0739f: add rsi, qword ptr [r9 + 0x150]
    rsi = v2403;

    // 0x142a073be: add rax, rcx
    rax = v3721;

    // 0x142a073cd: mov r11, rax
    r11 = v3847;

    // 0x142a073d3: add r11, r11
    r11 = v3867;

    // 0x142a073d6: lea rcx, [rax + rdi]
    rcx = v3863;

    // 0x142a073da: mov r10, rcx
    r10 = v3882;

    // 0x142a073dd: sub rcx, r11
    rcx = v3882;

    // 0x142a073e3: mov r9, rax
    r9 = v3847;

    // 0x142a07428: mov rcx, r9
    rcx = v4010;

    // 0x142a0742f: mov rax, qword ptr [rbp - 0x70]
    rax = v2833;

    // 0x142a07456: imul rdx, r15
    rdx = v4050;

    // 0x142a0747e: add rax, rsi
    rax = v4107;

    // 0x142a07481: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x142a07490: mov r10, r9
    r10 = v4127;

    // 0x142a07493: xor r10, rsi
    r10 = t14;

    // 0x142a07496: imul r10, rsi
    r10 = t15;

    // 0x142a0749a: mov rcx, r10
    rcx = v4140;

    // 0x142a0749d: shr rcx, 0x3c
    rcx = t16;

    // 0x142a074a1: mov rdx, r10
    rdx = v4140;

    // 0x142a074a4: shr rdx, 0x20
    rdx = t17;

    // 0x142a074a8: shr rdx, cl
    rdx = t18;

    // 0x142a074ab: xor rdx, r10
    rdx = t19;

    // 0x142a074b8: mov r11, r9
    r11 = v4127;

    // 0x142a074bb: xor r11, r10
    r11 = t20;

    // 0x142a074be: imul r11, r10
    r11 = t21;

    // 0x142a074c2: mov rcx, r11
    rcx = v4187;

    // 0x142a074c5: shr rcx, 0x3c
    rcx = t22;

    // 0x142a074c9: mov rdi, r11
    rdi = v4187;

    // 0x142a074cc: shr rdi, 0x20
    rdi = t23;

    // 0x142a074d0: shr rdi, cl
    rdi = t24;

    // 0x142a074d3: imul rdx, rsi
    rdx = t25;

    // 0x142a074d7: xor rdi, r11
    rdi = t26;

    // 0x142a074da: imul rdi, r10
    rdi = t27;

    // 0x142a074e8: mov r10, r9
    r10 = v4127;

    // 0x142a074eb: xor r10, rsi
    r10 = t28;

    // 0x142a074ee: imul r10, rsi
    r10 = t29;

    // 0x142a074f2: mov rcx, r10
    rcx = v4242;

    // 0x142a074f5: shr rcx, 0x3c
    rcx = t30;

    // 0x142a074f9: mov r11, r10
    r11 = v4242;

    // 0x142a074fc: shr r11, 0x20
    r11 = t31;

    // 0x142a07500: shr r11, cl
    r11 = t32;

    // 0x142a07503: xor r11, r10
    r11 = t33;

    // 0x142a07506: imul r11, rsi
    r11 = t34;

    // 0x142a0750a: xor r11, rdx
    r11 = t35;

    // 0x142a07517: xor r10, r11
    r10 = t36;

    // 0x142a07524: mov r11, r9
    r11 = v4127;

    // 0x142a07527: xor r11, rsi
    r11 = t37;

    // 0x142a0752a: imul r11, rsi
    r11 = t38;

    // 0x142a0752e: mov rcx, r11
    rcx = v4309;

    // 0x142a07531: shr rcx, 0x3c
    rcx = t39;

    // 0x142a07535: mov r14, r11
    r14 = v4309;

    // 0x142a07538: shr r14, 0x20
    r14 = t40;

    // 0x142a0753c: shr r14, cl
    r14 = t41;

    // 0x142a0753f: xor r14, r11
    r14 = t42;

    // 0x142a07542: imul r14, rsi
    r14 = t43;

    // 0x142a07546: xor r14, rdx
    r14 = t44;

    // 0x142a07553: xor rcx, r14
    rcx = t45;

    // 0x142a07556: xor rdi, rdx
    rdi = t46;

    // 0x142a0756a: add r14, rdi
    r14 = t47;

    // 0x142a0756f: or rcx, r10
    rcx = t48;

    // 0x142a07572: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142a0757a: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x142a07583: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142a0758f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142a0759e: mov rcx, r12
    rcx = v3806;

    // 0x142a075a8: mov r12, qword ptr [r12 + 0x158]
    r12 = v2059;

    // 0x142a075b0: mov rdi, qword ptr [rcx + 0x170]
    rdi = v2049;

    // 0x142a075be: mov rcx, qword ptr [rcx + 0x198]
    rcx = v2729;

    // 0x142a075d3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3505;

    // 0x142a075df: sete sil
    rsi = t49;

    // 0x142a075ed: mov rdi, r9
    rdi = v4127;

    // 0x142a075f0: xor rdi, r10
    rdi = t50;

    // 0x142a075f3: imul rdi, r10
    rdi = t51;

    // 0x142a075f7: mov rcx, rdi
    rcx = v4530;

    // 0x142a075fa: shr rcx, 0x3c
    rcx = t52;

    // 0x142a075fe: mov rbx, rdi
    rbx = v4530;

    // 0x142a07601: shr rbx, 0x20
    rbx = t53;

    // 0x142a07605: shr rbx, cl
    rbx = t54;

    // 0x142a07616: xor rbx, rdi
    rbx = t55;

    // 0x142a07619: imul rbx, r10
    rbx = t56;

    // 0x142a0761d: xor rbx, rdx
    rbx = t57;

    // 0x142a0762f: sete dl
    rdx = t58;

    // 0x142a0763c: mov r8, qword ptr [rbp - 0x10]
    r8 = v2874;

    // 0x142a07647: mov rcx, r8
    rcx = v4620;

    // 0x142a0764e: mov rdi, r8
    rdi = v4620;

    // 0x142a07658: and edx, esi
    rdx = t59;

    // 0x142a07670: imul r14, rdx
    r14 = t60;

    // 0x142a07674: mov rax, rdi
    rax = v4679;

    // 0x142a07677: sub rax, r14
    rax = t61;

    // 0x142a07684: add rsi, rax
    rsi = t62;

    // 0x142a0768c: add rsi, r14
    rsi = v4697;

    // 0x142a07699: mov rdi, r9
    rdi = v4127;

    // 0x142a0769c: xor rdi, rax
    rdi = t63;

    // 0x142a0769f: imul rdi, rax
    rdi = t64;

    // 0x142a076a3: mov rcx, rdi
    rcx = v4744;

    // 0x142a076a6: shr rcx, 0x3c
    rcx = t65;

    // 0x142a076aa: mov rdx, rdi
    rdx = v4744;

    // 0x142a076ad: shr rdx, 0x20
    rdx = t66;

    // 0x142a076b1: shr rdx, cl
    rdx = t67;

    // 0x142a076b4: xor rdx, rdi
    rdx = t68;

    // 0x142a076c1: mov r10, r9
    r10 = v4127;

    // 0x142a076c4: xor r10, rdi
    r10 = t69;

    // 0x142a076c7: imul r10, rdi
    r10 = t70;

    // 0x142a076cb: mov rcx, r10
    rcx = v4791;

    // 0x142a076ce: shr rcx, 0x3c
    rcx = t71;

    // 0x142a076d2: mov r8, r10
    r8 = v4791;

    // 0x142a076d5: shr r8, 0x20
    r8 = t72;

    // 0x142a076d9: shr r8, cl
    r8 = t73;

    // 0x142a076dc: imul rdx, rax
    rdx = t74;

    // 0x142a076e0: xor r8, r10
    r8 = t75;

    // 0x142a076e3: imul r8, rdi
    r8 = t76;

    // 0x142a076e7: xor r8, rdx
    r8 = t77;

    // 0x142a076f4: mov rdi, r9
    rdi = v4127;

    // 0x142a076f7: xor rdi, rax
    rdi = t78;

    // 0x142a076fa: imul rdi, rax
    rdi = t79;

    // 0x142a076fe: mov rcx, rdi
    rcx = v4853;

    // 0x142a07701: shr rcx, 0x3c
    rcx = t80;

    // 0x142a07705: mov r10, rdi
    r10 = v4853;

    // 0x142a07708: shr r10, 0x20
    r10 = t81;

    // 0x142a0770c: shr r10, cl
    r10 = t82;

    // 0x142a07719: xor rcx, r8
    rcx = t83;

    // 0x142a0771c: xor r10, rdi
    r10 = t84;

    // 0x142a0771f: imul r10, rax
    r10 = t85;

    // 0x142a07723: xor r10, rdx
    r10 = t86;

    // 0x142a07730: xor rax, r10
    rax = t87;

    // 0x142a07733: or rax, rcx
    rax = t88;

    // 0x142a07740: mov r8, r9
    r8 = v4127;

    // 0x142a07743: xor r8, rdi
    r8 = t89;

    // 0x142a07746: imul r8, rdi
    r8 = t90;

    // 0x142a0774a: mov rcx, r8
    rcx = v4936;

    // 0x142a0774d: shr rcx, 0x3c
    rcx = t91;

    // 0x142a07751: mov r10, r8
    r10 = v4936;

    // 0x142a07754: shr r10, 0x20
    r10 = t92;

    // 0x142a07758: shr r10, cl
    r10 = t93;

    // 0x142a0775b: xor r10, r8
    r10 = t94;

    // 0x142a0775e: imul r10, rdi
    r10 = t95;

    // 0x142a07762: xor r10, rdx
    r10 = t96;

    // 0x142a0776f: xor rcx, r10
    rcx = t97;

    // 0x142a07772: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2837;

    // 0x142a07779: mov r11, r15
    r11 = v3643;

    // 0x142a0778d: sub rbx, rsi
    rbx = t98;

    // 0x142a07790: imul rbx, r8
    rbx = v5018;

    // 0x142a07797: or rcx, rax
    rcx = t99;

    // 0x142a0779a: sete r8b
    r8 = t100;

    // 0x142a077a8: xor r9, rax
    r9 = t101;

    // 0x142a077ab: imul r9, rax
    r9 = t102;

    // 0x142a077af: mov rcx, r9
    rcx = v5055;

    // 0x142a077b2: shr rcx, 0x3c
    rcx = t103;

    // 0x142a077b6: mov r10, r9
    r10 = v5055;

    // 0x142a077b9: shr r10, 0x20
    r10 = t104;

    // 0x142a077bd: shr r10, cl
    r10 = t105;

    // 0x142a077c0: and r8d, r11d
    r8 = t106;

    // 0x142a077c7: xor r10, r9
    r10 = t107;

    // 0x142a077ca: imul r10, rax
    r10 = t108;

    // 0x142a077ce: xor r10, rdx
    r10 = t109;

    // 0x142a077d8: mov rax, r10
    rax = v5114;

    // 0x142a077db: sub rax, rsi
    rax = t110;

    // 0x142a077de: sub rax, rbx
    rax = t111;

    // 0x142a077eb: add r9, rax
    r9 = t112;

    // 0x142a077ee: imul r9, r8
    r9 = t113;

    // 0x142a077f4: mov r10, qword ptr [rbp - 0x18]
    r10 = v3345;

    // 0x142a077fb: lea rax, [rbx + r9]
    rax = t114;

    // 0x142a07803: add rax, rsi
    rax = t115;

    // 0x142a07810: sub r8, rax
    r8 = t116;

    // 0x142a07821: add rax, r8
    rax = v5188;

    // 0x142a0782e: mov r11, r12
    r11 = v4472;

    // 0x142a07831: xor r11, rdx
    r11 = t117;

    // 0x142a07834: imul r11, rdx
    r11 = t118;

    // 0x142a07838: mov rcx, r11
    rcx = v5242;

    // 0x142a0783b: shr rcx, 0x3c
    rcx = t119;

    // 0x142a0783f: mov r14, r11
    r14 = v5242;

    // 0x142a07842: shr r14, 0x20
    r14 = t120;

    // 0x142a07846: shr r14, cl
    r14 = t121;

    // 0x142a07853: sub rdi, rax
    rdi = t122;

    // 0x142a07856: xor r14, r11
    r14 = t123;

    // 0x142a07859: imul r14, rdx
    r14 = t124;

    // 0x142a07867: mov r11, r12
    r11 = v4472;

    // 0x142a0786a: xor r11, rdx
    r11 = t125;

    // 0x142a0786d: imul r11, rdx
    r11 = t126;

    // 0x142a07871: mov rcx, r11
    rcx = v5303;

    // 0x142a07874: shr rcx, 0x3c
    rcx = t127;

    // 0x142a07878: mov rax, r11
    rax = v5303;

    // 0x142a0787b: shr rax, 0x20
    rax = t128;

    // 0x142a0787f: shr rax, cl
    rax = t129;

    // 0x142a07882: xor rax, r11
    rax = t130;

    // 0x142a07885: imul rax, rdx
    rax = t131;

    // 0x142a07889: xor r14, rax
    r14 = t132;

    // 0x142a07896: xor rdx, r14
    rdx = t133;

    // 0x142a078a3: mov r15, r12
    r15 = v4472;

    // 0x142a078a6: xor r15, r11
    r15 = t134;

    // 0x142a078a9: imul r15, r11
    r15 = t135;

    // 0x142a078ad: mov rcx, r15
    rcx = v5370;

    // 0x142a078b0: shr rcx, 0x3c
    rcx = t136;

    // 0x142a078b4: mov r14, r15
    r14 = v5370;

    // 0x142a078b7: shr r14, 0x20
    r14 = t137;

    // 0x142a078bb: shr r14, cl
    r14 = t138;

    // 0x142a078be: xor r14, r15
    r14 = t139;

    // 0x142a078c1: imul r14, r11
    r14 = t140;

    // 0x142a078c5: xor r14, rax
    r14 = t141;

    // 0x142a078d2: xor rcx, r14
    rcx = t142;

    // 0x142a078d5: mov r14, r10
    r14 = v5166;

    // 0x142a078eb: or rcx, rdx
    rcx = t143;

    // 0x142a078ee: sete dl
    rdx = t144;

    // 0x142a078f1: and dl, r14b
    rdx = t145;

    // 0x142a078fe: mov r14, r12
    r14 = v4472;

    // 0x142a07901: xor r14, r11
    r14 = t146;

    // 0x142a07904: imul r14, r11
    r14 = t147;

    // 0x142a07908: mov rcx, r14
    rcx = v5481;

    // 0x142a0790b: shr rcx, 0x3c
    rcx = t148;

    // 0x142a0790f: mov r15, r14
    r15 = v5481;

    // 0x142a07912: shr r15, 0x20
    r15 = t149;

    // 0x142a07916: shr r15, cl
    r15 = t150;

    // 0x142a07919: xor r15, r14
    r15 = t151;

    // 0x142a0791c: imul r15, r11
    r15 = t152;

    // 0x142a07920: xor r15, rax
    r15 = t153;

    // 0x142a07936: sete r10b
    r10 = t154;

    // 0x142a0794a: xor r12, rdx
    r12 = t155;

    // 0x142a0794d: imul r12, rdx
    r12 = t156;

    // 0x142a07951: mov rcx, r12
    rcx = v5560;

    // 0x142a07954: shr rcx, 0x3c
    rcx = t157;

    // 0x142a07958: mov r11, r12
    r11 = v5560;

    // 0x142a0795b: shr r11, 0x20
    r11 = t158;

    // 0x142a0795f: shr r11, cl
    r11 = t159;

    // 0x142a07962: xor r11, r12
    r11 = t160;

    // 0x142a07965: imul r11, rdx
    r11 = t161;

    // 0x142a07969: xor r11, rax
    r11 = t162;

    // 0x142a0796c: sub r11, rsi
    r11 = t163;

    // 0x142a0796f: sub r11, rbx
    r11 = t164;

    // 0x142a07972: sub r11, r9
    r11 = t165;

    // 0x142a07975: sub r11, r8
    r11 = v5623;

    // 0x142a07978: sub r11, rdi
    r11 = v5631;

    // 0x142a07985: add rax, r11
    rax = t166;

    // 0x142a07988: add rsi, qword ptr [rbp - 0x68]
    rsi = t167;

    // 0x142a0798c: add rsi, qword ptr [rbp - 0x40]
    rsi = t168;

    // 0x142a07990: add rsi, r8
    rsi = v5665;

    // 0x142a07993: add rsi, rdi
    rsi = v5673;

    // 0x142a079a0: add rbx, rsi
    rbx = t169;

    // 0x142a079a3: mov r9, qword ptr [rbp - 0x50]
    r9 = v2837;

    // 0x142a079b0: mov r14, qword ptr [rbp - 0x60]
    r14 = v4487;

    // 0x142a079b4: mov rdx, r14
    rdx = v5718;

    // 0x142a079be: add rbx, rax
    rbx = v5691;

    // 0x142a079c5: mov rax, qword ptr [rbp - 0x48]
    rax = v4420;

    // 0x142a079c9: sub rax, rdx
    rax = t170;

    // 0x142a079cc: mov r11, qword ptr [rbp - 0x38]
    r11 = v3181;

    // 0x142a079d0: mov r13, r11
    r13 = v5762;

    // 0x142a079d3: mov r15, qword ptr [rbp - 0x58]
    r15 = v4650;

    // 0x142a079d7: or r13, r15
    r13 = v5766;

    // 0x142a079da: mov rcx, r13
    rcx = v5768;

    // 0x142a079dd: imul rcx, rax
    rcx = t171;

    // 0x142a079e1: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5085;

    // 0x142a079e5: or rsi, qword ptr [rbp - 0x28]
    rsi = t172;

    // 0x142a079ed: mov r12, qword ptr [rbp - 0x88]
    r12 = v5206;

    // 0x142a079f4: or rsi, r12
    rsi = v5783;

    // 0x142a079f7: mov r8, qword ptr [rbp - 0x30]
    r8 = v4504;

    // 0x142a079fe: sub r8, rcx
    r8 = t173;

    // 0x142a07a01: imul r8, rsi
    r8 = t174;

    // 0x142a07a05: add rdx, rcx
    rdx = t175;

    // 0x142a07a08: mov rsi, rax
    rsi = v5754;

    // 0x142a07a0b: sub rsi, rcx
    rsi = t176;

    // 0x142a07a0e: add rdx, r8
    rdx = t177;

    // 0x142a07a11: sub rsi, r8
    rsi = t178;

    // 0x142a07a14: mov rcx, r10
    rcx = v5544;

    // 0x142a07a17: mov rax, qword ptr [rbp - 0x10]
    rax = v5437;

    // 0x142a07a1b: or rcx, rax
    rcx = v5868;

    // 0x142a07a26: add rsi, rdx
    rsi = v5850;

    // 0x142a07a29: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3806;

    // 0x142a07a44: mov rcx, r9
    rcx = v5699;

    // 0x142a07a47: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4433;

    // 0x142a07a4e: sub rdx, rsi
    rdx = t179;

    // 0x142a07a5b: add r8, rdx
    r8 = t180;

    // 0x142a07a5e: mov r9, r15
    r9 = v5766;

    // 0x142a07a61: or r9, rax
    r9 = v5955;

    // 0x142a07a64: or r9, r12
    r9 = v5957;

    // 0x142a07a67: mov rax, r12
    rax = v5801;

    // 0x142a07a6a: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5783;

    // 0x142a07a6e: or r9, rbx
    r9 = t181;

    // 0x142a07a71: mov rdx, r10
    rdx = v5544;

    // 0x142a07a74: or rdx, r11
    rdx = v5762;

    // 0x142a07a77: or rdx, r9
    rdx = v5975;

    // 0x142a07a87: imul r8, rdx
    r8 = t182;

    // 0x142a07a8b: add r9, r8
    r9 = t183;

    // 0x142a07a92: mov rsi, r14
    rsi = v5718;

    // 0x142a07ad6: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4446;

    // 0x142a07add: sub rsi, r12
    rsi = t184;

    // 0x142a07ae0: imul rsi, rdx
    rsi = t185;

    // 0x142a07ae4: add rsi, r12
    rsi = t186;

    // 0x142a07af8: mov r11, rcx
    r11 = v5933;

    // 0x142a07b15: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3413;

    // 0x142a07b20: add rsi, r9
    rsi = v6178;

    // 0x142a07b23: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4010;

    // 0x142a07b2a: add r8, r9
    r8 = v6178;

    // 0x142a07b2d: mov r9, r13
    r9 = v5768;

    // 0x142a07b30: imul r9, rsi
    r9 = t187;

    // 0x142a07b34: sub rcx, r9
    rcx = t188;

    // 0x142a07b37: imul rcx, rbx
    rcx = t189;

    // 0x142a07b3b: sub r8, r9
    r8 = t190;

    // 0x142a07b3e: add r9, rcx
    r9 = t191;

    // 0x142a07b41: sub r8, rcx
    r8 = t192;

    // 0x142a07b44: sub rsi, r9
    rsi = t193;

    // 0x142a07b47: add rdx, r9
    rdx = t194;

    // 0x142a07b4a: mov r9, rsi
    r9 = v6262;

    // 0x142a07b51: sub r8, r9
    r8 = v6254;

    // 0x142a07b54: sub rsi, r9
    rsi = v6262;

    // 0x142a07b57: add rdx, r9
    rdx = v6270;

    // 0x142a07b5f: sub rsi, r8
    rsi = v6292;

    // 0x142a07b62: add rdx, r8
    rdx = v6300;

    // 0x142a07b6f: add r8, rdx
    r8 = t195;

    // 0x142a07b76: add r8, rsi
    r8 = v6330;

    // 0x142a07b92: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3417;

    // 0x142a07ba2: or rsi, r10
    rsi = v6383;

    // 0x142a07ba5: mov r15, r10
    r15 = v5544;

    // 0x142a07ba8: imul rsi, qword ptr [rbp - 0xd8]
    rsi = v3808;

    // 0x142a07bb0: add rsi, rdx
    rsi = v6394;

    // 0x142a07bc4: mov r8, r11
    r8 = v6167;

    // 0x142a07bd7: mov r9, qword ptr [rbp - 0x30]
    r9 = v4504;

    // 0x142a07bdb: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4474;

    // 0x142a07be2: sub r11, r9
    r11 = v6440;

    // 0x142a07be5: imul r13, r11
    r13 = t196;

    // 0x142a07be9: add r9, r13
    r9 = v6450;

    // 0x142a07bec: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3147;

    // 0x142a07bf3: sub rsi, r9
    rsi = t197;

    // 0x142a07bf6: add rdx, rsi
    rdx = t198;

    // 0x142a07bf9: imul rdx, rbx
    rdx = t199;

    // 0x142a07c0a: sub rsi, r9
    rsi = t200;

    // 0x142a07c0d: sub rsi, rdx
    rsi = t201;

    // 0x142a07c1a: add r8, rsi
    r8 = t202;

    // 0x142a07c1d: add r13, rdx
    r13 = t203;

    // 0x142a07c20: mov rsi, r11
    rsi = v6442;

    // 0x142a07c23: sub rsi, r13
    rsi = t204;

    // 0x142a07c2a: mov r11, rax
    r11 = v5971;

    // 0x142a07c2d: sub rsi, r8
    rsi = v6529;

    // 0x142a07c35: add rdx, r9
    rdx = t205;

    // 0x142a07c38: add rdx, r8
    rdx = v6555;

    // 0x142a07c3b: add rdx, rsi
    rdx = v6563;

    // 0x142a07c4f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4407;

    // 0x142a07c56: mov r9, qword ptr [rbp - 0x60]
    r9 = v4487;

    // 0x142a07c71: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2833;

    // 0x142a07c75: mov r10, qword ptr [rbp - 0x90]
    r10 = v5114;

    // 0x142a07c7c: add r10, rcx
    r10 = t206;

    // 0x142a07c7f: add r10, rbx
    r10 = t207;

    // 0x142a07c82: mov r8, qword ptr [rbp - 0x38]
    r8 = v3181;

    // 0x142a07c8a: sub r10, rdx
    r10 = v6642;

    // 0x142a07c97: add rsi, r10
    rsi = t208;

    // 0x142a07c9a: add r9, rdx
    r9 = v6602;

    // 0x142a07c9d: sub rcx, rdx
    rcx = v6604;

    // 0x142a07ca0: mov r10, qword ptr [rbp - 0x20]
    r10 = v5085;

    // 0x142a07ca4: imul rsi, r10
    rsi = t209;

    // 0x142a07ca8: add r9, rsi
    r9 = t210;

    // 0x142a07cab: sub rcx, rsi
    rcx = t211;

    // 0x142a07cb8: add rdx, rcx
    rdx = t212;

    // 0x142a07cbb: mov r14, qword ptr [rbp - 0x10]
    r14 = v5437;

    // 0x142a07cc3: add rdx, r9
    rdx = v6696;

    // 0x142a07ccd: add rax, qword ptr [rbp - 0xc0]
    rax = t213;

    // 0x142a07ce5: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4650;

    // 0x142a07ce9: imul rax, rdx
    rax = t214;

    // 0x142a07cf7: imul rcx, rdx
    rcx = t215;

    // 0x142a07d05: add rdx, rcx
    rdx = t216;

    // 0x142a07d0c: sub rcx, rdx
    rcx = v6776;

    // 0x142a07d19: add rsi, rcx
    rsi = t217;

    // 0x142a07d1c: imul rsi, qword ptr [rbp - 0x28]
    rsi = v6804;

    // 0x142a07d21: sub rcx, rsi
    rcx = t218;

    // 0x142a07d2e: add r8, rcx
    r8 = t219;

    // 0x142a07d31: imul r8, r10
    r8 = t220;

    // 0x142a07d35: sub rcx, r8
    rcx = t221;

    // 0x142a07d42: lea r10, [rcx + r9]
    r10 = t222;

    // 0x142a07d4a: sub rcx, r10
    rcx = v6838;

    // 0x142a07d57: add r11, rcx
    r11 = t223;

    // 0x142a07d5e: sub rcx, r11
    rcx = v6854;

    // 0x142a07d61: add rcx, r9
    rcx = t224;

    // 0x142a07d68: add rax, rbx
    rax = t225;

    // 0x142a07d6b: add rax, rdx
    rax = v6896;

    // 0x142a07d6e: add rax, rsi
    rax = t226;

    // 0x142a07d71: add rax, r8
    rax = t227;

    // 0x142a07d74: add rax, r10
    rax = v6920;

    // 0x142a07d77: add rax, r11
    rax = v6928;

    // 0x142a07d7a: add rax, rcx
    rax = v6936;

    // 0x142a07d87: add rcx, rax
    rcx = t228;

    // 0x142a07d8a: add rcx, qword ptr [rbp - 0x18]
    rcx = t229;

    // 0x142a07d8e: mov r12, rdi
    r12 = v5900;

    // 0x142a07d98: pop rbp
    rbp = v2057;

    // 0x14048f0ca: mov rsp, r12
    rsp = v6970;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5892;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6012;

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
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6146;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6342;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v6398;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6571;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048f0da: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t230;
    *(uint8_t*)0x7fff001fee4e = t231;
    *(uint8_t*)0x7fff001fee4d = t232;
    *(uint8_t*)0x7fff001fee4c = t233;
    *(uint8_t*)0x7fff001fee4b = t234;
    *(uint8_t*)0x7fff001fee4a = t235;
    *(uint8_t*)0x7fff001fee49 = t236;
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
    *(uint8_t*)0x7fff001fee77 = t237;
    *(uint8_t*)0x7fff001fee76 = t238;
    *(uint8_t*)0x7fff001fee75 = t239;
    *(uint8_t*)0x7fff001fee74 = t240;
    *(uint8_t*)0x7fff001fee73 = t241;
    *(uint8_t*)0x7fff001fee72 = t242;
    *(uint8_t*)0x7fff001fee71 = t243;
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
    *(uint8_t*)0x7fff001fee97 = t244;
    *(uint8_t*)0x7fff001fee96 = t245;
    *(uint8_t*)0x7fff001fee95 = t246;
    *(uint8_t*)0x7fff001fee94 = t247;
    *(uint8_t*)0x7fff001fee93 = t248;
    *(uint8_t*)0x7fff001fee92 = t249;
    *(uint8_t*)0x7fff001fee91 = t250;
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
    *(uint8_t*)0x7fff001feecf = t251;
    *(uint8_t*)0x7fff001feece = t252;
    *(uint8_t*)0x7fff001feecd = t253;
    *(uint8_t*)0x7fff001feecc = t254;
    *(uint8_t*)0x7fff001feecb = t255;
    *(uint8_t*)0x7fff001feeca = t256;
    *(uint8_t*)0x7fff001feec9 = t257;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t258;
    *(uint8_t*)0x7fff001fee26 = t259;
    *(uint8_t*)0x7fff001fee25 = t260;
    *(uint8_t*)0x7fff001fee24 = t261;
    *(uint8_t*)0x7fff001fee23 = t262;
    *(uint8_t*)0x7fff001fee22 = t263;
    *(uint8_t*)0x7fff001fee21 = t264;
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
    *(uint8_t*)0x7fff001fef2f = t265;
    *(uint8_t*)0x7fff001fef2e = t266;
    *(uint8_t*)0x7fff001fef2d = t267;
    *(uint8_t*)0x7fff001fef2c = t268;
    *(uint8_t*)0x7fff001fef2b = t269;
    *(uint8_t*)0x7fff001fef2a = t270;
    *(uint8_t*)0x7fff001fef29 = t271;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t272;
    *(uint8_t*)0x7fff001fef3e = t273;
    *(uint8_t*)0x7fff001fef3d = t274;
    *(uint8_t*)0x7fff001fef3c = t275;
    *(uint8_t*)0x7fff001fef3b = t276;
    *(uint8_t*)0x7fff001fef3a = t277;
    *(uint8_t*)0x7fff001fef39 = t278;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t279;
    *(uint8_t*)0x7fff001fef46 = t280;
    *(uint8_t*)0x7fff001fef45 = t281;
    *(uint8_t*)0x7fff001fef44 = t282;
    *(uint8_t*)0x7fff001fef43 = t283;
    *(uint8_t*)0x7fff001fef42 = t284;
    *(uint8_t*)0x7fff001fef41 = t285;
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
    *(uint8_t*)0x7fff001fef67 = t286;
    *(uint8_t*)0x7fff001fef66 = t287;
    *(uint8_t*)0x7fff001fef65 = t288;
    *(uint8_t*)0x7fff001fef64 = t289;
    *(uint8_t*)0x7fff001fef63 = t290;
    *(uint8_t*)0x7fff001fef62 = t291;
    *(uint8_t*)0x7fff001fef61 = t292;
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
    *(uint8_t*)0x7fff001fef97 = t293;
    *(uint8_t*)0x7fff001fef96 = t294;
    *(uint8_t*)0x7fff001fef95 = t295;
    *(uint8_t*)0x7fff001fef94 = t296;
    *(uint8_t*)0x7fff001fef93 = t297;
    *(uint8_t*)0x7fff001fef92 = t298;
    *(uint8_t*)0x7fff001fef91 = t299;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t300;
    *(uint8_t*)0x7fff001fef9e = t301;
    *(uint8_t*)0x7fff001fef9d = t302;
    *(uint8_t*)0x7fff001fef9c = t303;
    *(uint8_t*)0x7fff001fef9b = t304;
    *(uint8_t*)0x7fff001fef9a = t305;
    *(uint8_t*)0x7fff001fef99 = t306;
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
    *(uint8_t*)0x7fff001fefb7 = t307;
    *(uint8_t*)0x7fff001fefb6 = t308;
    *(uint8_t*)0x7fff001fefb5 = t309;
    *(uint8_t*)0x7fff001fefb4 = t310;
    *(uint8_t*)0x7fff001fefb3 = t311;
    *(uint8_t*)0x7fff001fefb2 = t312;
    *(uint8_t*)0x7fff001fefb1 = t313;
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

    // 0x140457fa2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14275c8ce: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14275c8dc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14275c8ee: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xf7;
    *(uint8_t*)0x7fff001fefe6 = 0xec;
    *(uint8_t*)0x7fff001fefe5 = 0x47;
    *(uint8_t*)0x7fff001fefe4 = 0xae;
    *(uint8_t*)0x7fff001fefe3 = 0xbf;
    *(uint8_t*)0x7fff001fefe2 = 0x8a;
    *(uint8_t*)0x7fff001fefe1 = 0xf3;
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14275c900: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0xe1;
    *(uint8_t*)0x7fff001fefee = 0x82;
    *(uint8_t*)0x7fff001fefed = 0xd5;
    *(uint8_t*)0x7fff001fefec = 0x3e;
    *(uint8_t*)0x7fff001fefeb = 0x2b;
    *(uint8_t*)0x7fff001fefea = 0x75;
    *(uint8_t*)0x7fff001fefe9 = 0x5e;
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x14275c915: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x142a07044: push rbp
    *(uint8_t*)0x7fff001fee37 = t286;
    *(uint8_t*)0x7fff001fee36 = t287;
    *(uint8_t*)0x7fff001fee35 = t288;
    *(uint8_t*)0x7fff001fee34 = t289;
    *(uint8_t*)0x7fff001fee33 = t290;
    *(uint8_t*)0x7fff001fee32 = t291;
    *(uint8_t*)0x7fff001fee31 = t292;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a0710f: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2874;

    // 0x142a07138: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2978;

    // 0x142a07192: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xcec2b8c1fa8cdbe3;

    // 0x142a0719f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3181;

    // 0x142a071b3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x32a6fd7a9e94a66;

    // 0x142a071bd: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3220;

    // 0x142a071c1: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t314;
    *(uint8_t*)0x7fff001fed56 = t315;
    *(uint8_t*)0x7fff001fed55 = t316;
    *(uint8_t*)0x7fff001fed54 = t317;
    *(uint8_t*)0x7fff001fed53 = t318;
    *(uint8_t*)0x7fff001fed52 = t319;
    *(uint8_t*)0x7fff001fed51 = t320;
    *(uint64_t*)0x7fff001fed50 = v3147;

    // 0x142a071cb: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v2833;

    // 0x142a07203: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xd55fa4bf6c30bbdb;

    // 0x142a07206: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142a07216: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xd55fa4bf6c30bbdc;

    // 0x142a0721c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3345;

    // 0x142a07262: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3417;

    // 0x142a07293: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t321;
    *(uint8_t*)0x7fff001fee06 = t322;
    *(uint8_t*)0x7fff001fee05 = t323;
    *(uint8_t*)0x7fff001fee04 = t324;
    *(uint8_t*)0x7fff001fee03 = t325;
    *(uint8_t*)0x7fff001fee02 = t326;
    *(uint8_t*)0x7fff001fee01 = t327;
    *(uint64_t*)0x7fff001fee00 = v3505;

    // 0x142a0736e: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3413;

    // 0x142a07387: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3787;

    // 0x142a073a6: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t328;
    *(uint8_t*)0x7fff001fed5e = t329;
    *(uint8_t*)0x7fff001fed5d = t330;
    *(uint8_t*)0x7fff001fed5c = t331;
    *(uint8_t*)0x7fff001fed5b = t332;
    *(uint8_t*)0x7fff001fed5a = t333;
    *(uint8_t*)0x7fff001fed59 = t334;
    *(uint64_t*)0x7fff001fed58 = v3808;

    // 0x142a073b7: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x8b;
    *(uint8_t*)0x7fff001fede6 = 0x40;
    *(uint8_t*)0x7fff001fede5 = 0x76;
    *(uint8_t*)0x7fff001fede4 = 0x54;
    *(uint8_t*)0x7fff001fede3 = 0x20;
    *(uint8_t*)0x7fff001fede2 = 0xd;
    *(uint8_t*)0x7fff001fede1 = 0xa3;
    *(uint64_t*)0x7fff001fede0 = v2837;

    // 0x142a07408: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a07410: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a0742b: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0xb7;
    *(uint8_t*)0x7fff001fedb6 = 0x50;
    *(uint8_t*)0x7fff001fedb5 = 0x25;
    *(uint8_t*)0x7fff001fedb4 = 0xaa;
    *(uint8_t*)0x7fff001fedb3 = 0x16;
    *(uint8_t*)0x7fff001fedb2 = 0xb4;
    *(uint8_t*)0x7fff001fedb1 = 0x1e;
    *(uint64_t*)0x7fff001fedb0 = v4010;

    // 0x142a07559: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t335;
    *(uint8_t*)0x7fff001fed76 = t336;
    *(uint8_t*)0x7fff001fed75 = t337;
    *(uint8_t*)0x7fff001fed74 = t338;
    *(uint8_t*)0x7fff001fed73 = t339;
    *(uint8_t*)0x7fff001fed72 = t340;
    *(uint8_t*)0x7fff001fed71 = t341;
    *(uint64_t*)0x7fff001fed70 = v4365;

    // 0x142a07576: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xe2;
    *(uint8_t*)0x7fff001fedce = 0xbb;
    *(uint8_t*)0x7fff001fedcd = 0x5d;
    *(uint8_t*)0x7fff001fedcc = 0xf0;
    *(uint8_t*)0x7fff001fedcb = 0xd0;
    *(uint8_t*)0x7fff001fedca = 0x43;
    *(uint8_t*)0x7fff001fedc9 = 0xd2;
    *(uint64_t*)0x7fff001fedc8 = v4407;

    // 0x142a0757f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t342;
    *(uint8_t*)0x7fff001fedee = t343;
    *(uint8_t*)0x7fff001feded = t344;
    *(uint8_t*)0x7fff001fedec = t345;
    *(uint8_t*)0x7fff001fedeb = t346;
    *(uint8_t*)0x7fff001fedea = t347;
    *(uint8_t*)0x7fff001fede9 = t348;
    *(uint64_t*)0x7fff001fede8 = v4420;

    // 0x142a07588: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t349;
    *(uint8_t*)0x7fff001fed96 = t350;
    *(uint8_t*)0x7fff001fed95 = t351;
    *(uint8_t*)0x7fff001fed94 = t352;
    *(uint8_t*)0x7fff001fed93 = t353;
    *(uint8_t*)0x7fff001fed92 = t354;
    *(uint8_t*)0x7fff001fed91 = t355;
    *(uint64_t*)0x7fff001fed90 = v4433;

    // 0x142a07597: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t356;
    *(uint8_t*)0x7fff001fed8e = t357;
    *(uint8_t*)0x7fff001fed8d = t358;
    *(uint8_t*)0x7fff001fed8c = t359;
    *(uint8_t*)0x7fff001fed8b = t360;
    *(uint8_t*)0x7fff001fed8a = t361;
    *(uint8_t*)0x7fff001fed89 = t362;
    *(uint64_t*)0x7fff001fed88 = v4446;

    // 0x142a075a1: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v3806;

    // 0x142a075b7: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t363;
    *(uint8_t*)0x7fff001fed86 = t364;
    *(uint8_t*)0x7fff001fed85 = t365;
    *(uint8_t*)0x7fff001fed84 = t366;
    *(uint8_t*)0x7fff001fed83 = t367;
    *(uint8_t*)0x7fff001fed82 = t368;
    *(uint8_t*)0x7fff001fed81 = t369;
    *(uint64_t*)0x7fff001fed80 = v4474;

    // 0x142a075c5: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x3f;
    *(uint8_t*)0x7fff001fedd6 = 0x6e;
    *(uint8_t*)0x7fff001fedd5 = 0xd5;
    *(uint8_t*)0x7fff001fedd4 = 0xf3;
    *(uint8_t*)0x7fff001fedd3 = 0xa0;
    *(uint8_t*)0x7fff001fedd2 = 0x6;
    *(uint8_t*)0x7fff001fedd1 = 0xd8;
    *(uint64_t*)0x7fff001fedd0 = v4487;

    // 0x142a075db: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4504;

    // 0x142a07612: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x7fff001ff00f = 0xb7;
    *(uint8_t*)0x7fff001ff00e = 0x50;
    *(uint8_t*)0x7fff001ff00d = 0x25;
    *(uint8_t*)0x7fff001ff00c = 0xaa;
    *(uint8_t*)0x7fff001ff00b = 0x16;
    *(uint8_t*)0x7fff001ff00a = 0xb4;
    *(uint8_t*)0x7fff001ff009 = 0x1e;
    *(uint64_t*)0x7fff001ff008 = v4119;

    // 0x142a0762c: cmp rbx, rax
    *(bytes<0>*)<sym> = t370;

    // 0x142a07658: and edx, esi
    *(bytes<0>*)<sym> = t371;

    // 0x142a0765a: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t372;
    *(uint8_t*)0x7fff001fedde = t373;
    *(uint8_t*)0x7fff001feddd = t374;
    *(uint8_t*)0x7fff001feddc = t375;
    *(uint8_t*)0x7fff001feddb = t376;
    *(uint8_t*)0x7fff001fedda = t377;
    *(uint8_t*)0x7fff001fedd9 = t378;
    *(uint64_t*)0x7fff001fedd8 = v4650;

    // 0x142a07669: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x8b;
    *(uint8_t*)0x7fff001fed7e = 0x4c;
    *(uint8_t*)0x7fff001fed7d = 0x45;
    *(uint8_t*)0x7fff001fed7c = 0xf;
    *(uint8_t*)0x7fff001fed7b = 0xd6;
    *(uint8_t*)0x7fff001fed7a = 0x57;
    *(uint8_t*)0x7fff001fed79 = 0xdf;
    *(uint64_t*)0x7fff001fed78 = v4679;

    // 0x142a0777f: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4998;

    // 0x142a077c0: and r8d, r11d
    *(bytes<0>*)<sym> = t379;

    // 0x142a077c3: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t380;
    *(uint8_t*)0x7fff001fee16 = t381;
    *(uint8_t*)0x7fff001fee15 = t382;
    *(uint8_t*)0x7fff001fee14 = t383;
    *(uint8_t*)0x7fff001fee13 = t384;
    *(uint8_t*)0x7fff001fee12 = t385;
    *(uint8_t*)0x7fff001fee11 = t386;
    *(uint64_t*)0x7fff001fee10 = v5085;

    // 0x142a077d1: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t387;
    *(uint8_t*)0x7fff001feda6 = t388;
    *(uint8_t*)0x7fff001feda5 = t389;
    *(uint8_t*)0x7fff001feda4 = t390;
    *(uint8_t*)0x7fff001feda3 = t391;
    *(uint8_t*)0x7fff001feda2 = t392;
    *(uint8_t*)0x7fff001feda1 = t393;
    *(uint64_t*)0x7fff001feda0 = v5114;

    // 0x142a077ff: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t394;
    *(uint8_t*)0x7fff001fedf6 = t395;
    *(uint8_t*)0x7fff001fedf5 = t396;
    *(uint8_t*)0x7fff001fedf4 = t397;
    *(uint8_t*)0x7fff001fedf3 = t398;
    *(uint8_t*)0x7fff001fedf2 = t399;
    *(uint8_t*)0x7fff001fedf1 = t400;
    *(uint64_t*)0x7fff001fedf0 = v5175;

    // 0x142a07816: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5206;

    // 0x142a078e3: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5437;

    // 0x142a0792d: cmp r15, rcx
    *(bytes<0>*)<sym> = t401;

    // 0x142a079c1: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t402;
    *(uint8_t*)0x7fff001fee1e = t403;
    *(uint8_t*)0x7fff001fee1d = t404;
    *(uint8_t*)0x7fff001fee1c = t405;
    *(uint8_t*)0x7fff001fee1b = t406;
    *(uint8_t*)0x7fff001fee1a = t407;
    *(uint8_t*)0x7fff001fee19 = t408;
    *(uint64_t*)0x7fff001fee18 = v5733;

    // 0x142a079e9: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t409;
    *(uint8_t*)0x7fff001fedf6 = t410;
    *(uint8_t*)0x7fff001fedf5 = t411;
    *(uint8_t*)0x7fff001fedf4 = t412;
    *(uint8_t*)0x7fff001fedf3 = t413;
    *(uint8_t*)0x7fff001fedf2 = t414;
    *(uint8_t*)0x7fff001fedf1 = t415;
    *(uint64_t*)0x7fff001fedf0 = v5783;

    // 0x142a07a1e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5870;

    // 0x142a07a30: mov qword ptr [rdi], rbx
    *(uint8_t*)0x7fff001fee47 = t402;
    *(uint8_t*)0x7fff001fee46 = t403;
    *(uint8_t*)0x7fff001fee45 = t404;
    *(uint8_t*)0x7fff001fee44 = t405;
    *(uint8_t*)0x7fff001fee43 = t406;
    *(uint8_t*)0x7fff001fee42 = t407;
    *(uint8_t*)0x7fff001fee41 = t408;
    *(uint64_t*)0x7fff001fee40 = v5733;

    // 0x142a07a33: mov qword ptr [rdi + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t416;
    *(uint8_t*)0x7fff001fee4e = t417;
    *(uint8_t*)0x7fff001fee4d = t418;
    *(uint8_t*)0x7fff001fee4c = t419;
    *(uint8_t*)0x7fff001fee4b = t420;
    *(uint8_t*)0x7fff001fee4a = t421;
    *(uint8_t*)0x7fff001fee49 = t422;
    *(uint64_t*)0x7fff001fee48 = v5892;

    // 0x142a07a8e: mov qword ptr [rdi + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t423;
    *(uint8_t*)0x7fff001fee76 = t424;
    *(uint8_t*)0x7fff001fee75 = t425;
    *(uint8_t*)0x7fff001fee74 = t426;
    *(uint8_t*)0x7fff001fee73 = t427;
    *(uint8_t*)0x7fff001fee72 = t428;
    *(uint8_t*)0x7fff001fee71 = t429;
    *(uint64_t*)0x7fff001fee70 = v6012;

    // 0x142a07ab9: cmp r11, r15
    *(bytes<0>*)<sym> = 0xfffffff3a006d83a;

    // 0x142a07ac6: cmp r11, r15
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x142a07ae7: mov qword ptr [rdi + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t430;
    *(uint8_t*)0x7fff001fef2e = t431;
    *(uint8_t*)0x7fff001fef2d = t432;
    *(uint8_t*)0x7fff001fef2c = t433;
    *(uint8_t*)0x7fff001fef2b = t434;
    *(uint8_t*)0x7fff001fef2a = t435;
    *(uint8_t*)0x7fff001fef29 = t436;
    *(uint64_t*)0x7fff001fef28 = v6146;

    // 0x142a07b79: mov qword ptr [rdi + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t437;
    *(uint8_t*)0x7fff001fef36 = t438;
    *(uint8_t*)0x7fff001fef35 = t439;
    *(uint8_t*)0x7fff001fef34 = t440;
    *(uint8_t*)0x7fff001fef33 = t441;
    *(uint8_t*)0x7fff001fef32 = t442;
    *(uint8_t*)0x7fff001fef31 = t443;
    *(uint64_t*)0x7fff001fef30 = v6342;

    // 0x142a07bb3: mov qword ptr [rdi + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t444;
    *(uint8_t*)0x7fff001fef96 = t445;
    *(uint8_t*)0x7fff001fef95 = t446;
    *(uint8_t*)0x7fff001fef94 = t447;
    *(uint8_t*)0x7fff001fef93 = t448;
    *(uint8_t*)0x7fff001fef92 = t449;
    *(uint8_t*)0x7fff001fef91 = t450;
    *(uint64_t*)0x7fff001fef90 = v6398;

    // 0x142a07c3e: mov qword ptr [rdi + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t451;
    *(uint8_t*)0x7fff001fefb6 = t452;
    *(uint8_t*)0x7fff001fefb5 = t453;
    *(uint8_t*)0x7fff001fefb4 = t454;
    *(uint8_t*)0x7fff001fefb3 = t455;
    *(uint8_t*)0x7fff001fefb2 = t456;
    *(uint8_t*)0x7fff001fefb1 = t457;
    *(uint64_t*)0x7fff001fefb0 = v6571;

    // 0x142a07cc6: mov qword ptr [rdi + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t458;
    *(uint8_t*)0x7fff001fefde = t459;
    *(uint8_t*)0x7fff001fefdd = t460;
    *(uint8_t*)0x7fff001fefdc = t461;
    *(uint8_t*)0x7fff001fefdb = t462;
    *(uint8_t*)0x7fff001fefda = t463;
    *(uint8_t*)0x7fff001fefd9 = t464;
    *(uint64_t*)0x7fff001fefd8 = v6728;

    // 0x142a07cd4: mov qword ptr [rdi + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t465;
    *(uint8_t*)0x7fff001feff6 = t466;
    *(uint8_t*)0x7fff001feff5 = t467;
    *(uint8_t*)0x7fff001feff4 = t468;
    *(uint8_t*)0x7fff001feff3 = t469;
    *(uint8_t*)0x7fff001feff2 = t470;
    *(uint8_t*)0x7fff001feff1 = t471;
    *(uint64_t*)0x7fff001feff0 = v6747;

    // 0x14048f0cd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xf0;
    *(uint64_t*)0x7fff001fee38 = 0x14048f0d2;

    // 0x14048f0da: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xf0;
    *(uint64_t*)0x7fff001feff8 = 0x14048f0de;

    // 0xb75025aa16b41ec9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t472;
    *(uint8_t*)0xb75025aa16b41ec9 = t472;

    // 0xb75025aa16b41ecb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t473;
    *(uint8_t*)0xb75025aa16b41ec9 = t473;

    // 0xb75025aa16b41ecd: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t474;
    *(uint8_t*)0xb75025aa16b41ec9 = t474;

    // 0xb75025aa16b41ecf: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t475;
    *(uint8_t*)0xb75025aa16b41ec9 = t475;

    // 0xb75025aa16b41ed1: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t476;
    *(uint8_t*)0xb75025aa16b41ec9 = t476;

    // 0xb75025aa16b41ed3: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t477;
    *(uint8_t*)0xb75025aa16b41ec9 = t477;

    // 0xb75025aa16b41ed5: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t478;
    *(uint8_t*)0xb75025aa16b41ec9 = t478;

    // 0xb75025aa16b41ed7: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t479;
    *(uint8_t*)0xb75025aa16b41ec9 = t479;

    // 0xb75025aa16b41ed9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t480;
    *(uint8_t*)0xb75025aa16b41ec9 = t480;

    // 0xb75025aa16b41edb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t481;
    *(uint8_t*)0xb75025aa16b41ec9 = t481;

    // 0xb75025aa16b41edd: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t482;
    *(uint8_t*)0xb75025aa16b41ec9 = t482;

    // 0xb75025aa16b41edf: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t483;
    *(uint8_t*)0xb75025aa16b41ec9 = t483;

    // 0xb75025aa16b41ee1: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t484;
    *(uint8_t*)0xb75025aa16b41ec9 = t484;

    // 0xb75025aa16b41ee3: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t485;
    *(uint8_t*)0xb75025aa16b41ec9 = t485;

    // 0xb75025aa16b41ee5: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t486;
    *(uint8_t*)0xb75025aa16b41ec9 = t486;

    // 0xb75025aa16b41ee7: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t487;
    *(uint8_t*)0xb75025aa16b41ec9 = t487;

    // 0xb75025aa16b41ee9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t488;
    *(uint8_t*)0xb75025aa16b41ec9 = t488;

    // 0xb75025aa16b41eeb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t489;
    *(uint8_t*)0xb75025aa16b41ec9 = t489;

    // 0xb75025aa16b41eed: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t490;
    *(uint8_t*)0xb75025aa16b41ec9 = t490;

    // 0xb75025aa16b41eef: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t491;
    *(uint8_t*)0xb75025aa16b41ec9 = t491;

    // 0xb75025aa16b41ef1: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t492;
    *(uint8_t*)0xb75025aa16b41ec9 = t492;

    // 0xb75025aa16b41ef3: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t493;
    *(uint8_t*)0xb75025aa16b41ec9 = t493;

    // 0xb75025aa16b41ef5: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t494;
    *(uint8_t*)0xb75025aa16b41ec9 = t494;

    // 0xb75025aa16b41ef7: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t495;
    *(uint8_t*)0xb75025aa16b41ec9 = t495;

    // 0xb75025aa16b41ef9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t496;
    *(uint8_t*)0xb75025aa16b41ec9 = t496;

    // 0xb75025aa16b41efb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t497;
    *(uint8_t*)0xb75025aa16b41ec9 = t497;

    // 0xb75025aa16b41efd: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t498;
    *(uint8_t*)0xb75025aa16b41ec9 = t498;

    // 0xb75025aa16b41eff: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t499;
    *(uint8_t*)0xb75025aa16b41ec9 = t499;

    // 0xb75025aa16b41f01: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t500;
    *(uint8_t*)0xb75025aa16b41ec9 = t500;

    // 0xb75025aa16b41f03: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t501;
    *(uint8_t*)0xb75025aa16b41ec9 = t501;

    // 0xb75025aa16b41f05: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t502;
    *(uint8_t*)0xb75025aa16b41ec9 = t502;

    // 0xb75025aa16b41f07: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t503;
    *(uint8_t*)0xb75025aa16b41ec9 = t503;

    // 0xb75025aa16b41f09: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t504;
    *(uint8_t*)0xb75025aa16b41ec9 = t504;

    // 0xb75025aa16b41f0b: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t505;
    *(uint8_t*)0xb75025aa16b41ec9 = t505;

    // 0xb75025aa16b41f0d: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t506;
    *(uint8_t*)0xb75025aa16b41ec9 = t506;

    // 0xb75025aa16b41f0f: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t507;
    *(uint8_t*)0xb75025aa16b41ec9 = t507;

    // 0xb75025aa16b41f11: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t508;
    *(uint8_t*)0xb75025aa16b41ec9 = t508;

    // 0xb75025aa16b41f13: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t509;
    *(uint8_t*)0xb75025aa16b41ec9 = t509;

    // 0xb75025aa16b41f15: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t510;
    *(uint8_t*)0xb75025aa16b41ec9 = t510;

    // 0xb75025aa16b41f17: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t511;
    *(uint8_t*)0xb75025aa16b41ec9 = t511;

    // 0xb75025aa16b41f19: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t512;
    *(uint8_t*)0xb75025aa16b41ec9 = t512;

    // 0xb75025aa16b41f1b: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t513;
    *(uint8_t*)0xb75025aa16b41ec9 = t513;

    // 0xb75025aa16b41f1d: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t514;
    *(uint8_t*)0xb75025aa16b41ec9 = t514;
```
