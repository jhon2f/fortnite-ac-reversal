# Devirtualized pseudocode — chain driver_14042a555

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042a555` |
| seed | `0xc99ee1d815fd2aac` |
| insns_emulated | `4000` |
| expected_insns | `1162` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe1e21a364425fdfa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1320 |
| raw mem_writes | 7232 |
| stmts after lifting | 3800 |
| constant-only writes before fold | 2003 |
| constant-only writes after fold  | 2003 |
| byte-stores coalesced | 261 |
| stmts killed by DCE | 1459 |
| CSE duplicate RHS avoided | 87 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.31 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xee62ab266d9df8f3
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef38
   rip = 0xe1e21a364425fdfc
```

## CSE common sub-expressions

```
    t1 = (0x20 + v2792)
    t2 = (v2792 >> 0x29)
    t3 = (v2805 & v2814)
    t4 = zext<?>(v2831)
    t5 = (v2832 << 0x29)
    t6 = (v2842 | v2816)
    t7 = (v2942 - v2849)
    t8 = (v2988 - v2849)
    t9 = (v2992 + v2979)
   t10 = (v2849 + v2952)
   t11 = (v3000 - v2952)
   t12 = (v3024 + v3016)
   t13 = (v3279 + v2990)
   t14 = (v3281 + v3272)
   t15 = (v3330 - v3196)
   t16 = (v3323 + v3332)
   t17 = (v3359 + v3351)
   t18 = (v3386 - v3394)
   t19 = (v3406 + v3398)
   t20 = (v3427 + v3394)
   t21 = zext<?>(v3448)
   t22 = zext<?>(v3464)
   t23 = zext<?>(v3473)
   t24 = zext<?>(v3486)
   t25 = zext<?>(v3495)
   t26 = (v3431 + v2782)
   t27 = (v3504 + 0xffffffffffffffe0)
   t28 = -(v3431)
   t29 = (v3643 - v3609)
   t30 = (v3668 + v3658)
   t31 = (v3675 - v3600)
   t32 = (v3683 - v3639)
   t33 = (v3699 + v3691)
   t34 = (v3717 + v3725)
   t35 = (v3795 + v3645)
   t36 = -(v3802)
   t37 = (v3804 + v2782)
   t38 = (v3812 + 0xfffffffffffffed0)
   t39 = (v3828 + v3820)
   t40 = (v3795 + v3658)
   t41 = zext<?>(v3846)
   t42 = (v3830 * v3847)
   t43 = (v3838 - v3739)
   t44 = (v3869 + v3854)
   t45 = (v3877 - v3789)
   t46 = (v3893 + v3885)
   t47 = (v3911 + v3919)
   t48 = (v4098 * v3847)
   t49 = (v4116 + v4108)
   t50 = (v4287 + v3332)
   t51 = (v4302 + v4294)
   t52 = (v4314 + v4272)
   t53 = (v4326 - v4318)
   t54 = (v4338 + v4318)
   t55 = (v4453 - v4342)
   t56 = (v4462 * v4478)
   t57 = (v4480 + v4470)
   t58 = (v4615 * v4478)
   t59 = (v4627 + v4623)
   t60 = (v4635 - v4643)
   t61 = (v4655 + v4647)
   t62 = (v4673 + v4681)
   t63 = (v5205 * v3103)
   t64 = (v5213 ^ v5211)
   t65 = (v5217 * v5211)
   t66 = (v5228 >> 0x3c)
   t67 = (v5237 >> 0x20)
   t68 = (v5239 >> (zext<64>(extract<7:0>(v5230)) & 0x3f))
   t69 = (v5246 ^ v5224)
   t70 = (v5273 * v5211)
   t71 = (v5286 ^ v5284)
   t72 = (v5288 * v5284)
   t73 = (v5299 >> 0x3c)
   t74 = (v5308 >> 0x20)
   t75 = (v5310 >> (zext<64>(extract<7:0>(v5301)) & 0x3f))
   t76 = (v5317 ^ v5295)
   t77 = (v5324 * v5284)
   t78 = (v5280 ^ v5331)
   t79 = (v5342 ^ v5335)
   t80 = (v5366 ^ v5364)
   t81 = (v5368 * v5364)
   t82 = (v5379 >> 0x3c)
   t83 = (v5388 >> 0x20)
   t84 = (v5390 >> (zext<64>(extract<7:0>(v5381)) & 0x3f))
   t85 = (v5397 ^ v5375)
   t86 = (v5404 * v5364)
   t87 = (v5411 ^ v5331)
   t88 = (v5424 ^ v5422)
   t89 = (v5437 * v5422)
   t90 = (v5448 >> 0x3c)
   t91 = (v5457 >> 0x20)
   t92 = (v5459 >> (zext<64>(extract<7:0>(v5450)) & 0x3f))
   t93 = (v5473 ^ v5415)
   t94 = (v5466 ^ v5444)
   t95 = (v5493 * v5422)
   t96 = (v5500 ^ v5331)
   t97 = (v5511 ^ v5504)
   t98 = (v5475 | v5351)
   t99 = (v5575 | v5520)
  t100 = concat(0x0, ((v5587 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v5593)
  t102 = (v5616 ^ v5614)
  t103 = (v5618 * v5614)
  t104 = (v5629 >> 0x3c)
  t105 = (v5638 >> 0x20)
  t106 = (v5640 >> (zext<64>(extract<7:0>(v5631)) & 0x3f))
  t107 = (v5647 ^ v5625)
  t108 = (v5654 * v5614)
  t109 = (v5661 ^ v5331)
  t110 = (v5665 - v5672)
  t111 = (v5688 + v5680)
  t112 = (v5690 * v5601)
  t113 = (v5698 + v5672)
  t114 = (v5993 - v5702)
  t115 = (v6112 - v5702)
  t116 = (v6114 - v6016)
  t117 = (v6134 ^ v6130)
  t118 = (v6136 * v6130)
  t119 = (v6147 >> 0x3c)
  t120 = (v6156 >> 0x20)
  t121 = (v6158 >> (zext<64>(extract<7:0>(v6149)) & 0x3f))
  t122 = (v6172 + v6122)
  t123 = (v6165 ^ v6143)
  t124 = (v6182 * v6130)
  t125 = (v6195 ^ v6193)
  t126 = (v6199 * v6193)
  t127 = (v6210 >> 0x3c)
  t128 = (v6219 >> 0x20)
  t129 = (v6221 >> (zext<64>(extract<7:0>(v6212)) & 0x3f))
  t130 = (v6228 ^ v6206)
  t131 = (v6235 * v6193)
  t132 = (v6242 ^ v6189)
  t133 = (v6253 ^ v6246)
  t134 = (v6132 ^ v6262)
  t135 = (v6264 * v6262)
  t136 = (v6275 >> 0x3c)
  t137 = (v6284 >> 0x20)
  t138 = (v6286 >> (zext<64>(extract<7:0>(v6277)) & 0x3f))
  t139 = (v6293 ^ v6271)
  t140 = (v6300 * v6262)
  t141 = (v6307 ^ v6189)
  t142 = (v6320 ^ v6318)
  t143 = (v6322 * v6318)
  t144 = (v6333 >> 0x3c)
  t145 = (v6342 >> 0x20)
  t146 = (v6344 >> (zext<64>(extract<7:0>(v6335)) & 0x3f))
  t147 = (v6358 ^ v6311)
  t148 = (v6360 | v6255)
  t149 = (v6351 ^ v6329)
  t150 = (v6374 * v6318)
  t151 = (v6381 ^ v6189)
  t152 = (v6392 ^ v6385)
  t153 = concat(extract<63:8>(v6403), (extract<7:0>(v3846) & 0x1))
  t154 = (v5702 + v6016)
  t155 = (v6446 - v6438)
  t156 = (v6394 | v6367)
  t157 = concat(0x0, ((v6485 == 0) ? 0x1 : 0x0))
  t158 = zext<?>(v6490)
  t159 = zext<?>(v6493)
  t160 = (v6438 + v6469)
  t161 = (v6522 - v6514)
  t162 = (v5702 + v3051)
  t163 = (v6532 + v6016)
  t164 = (v6548 + v6469)
  t165 = (v6564 + v6556)
  t166 = (v6524 * v6501)
  t167 = (v6566 + v6574)
  t168 = (v6619 ^ v3157)
  t169 = (v6653 * v6655)
  t170 = (v6655 - v6646)
  t171 = -(v6703)
  t172 = (v6703 + v6719)
  t173 = (v6661 - v6731)
  t174 = (v6657 - v6723)
  t175 = (v6747 * v5594)
  t176 = (v6755 + v6723)
  t177 = -(v6723)
  t178 = (v6761 - v6755)
  t179 = (v6739 - v6755)
  t180 = (v6638 + v6769)
  t181 = (v6759 + v6793)
  t182 = (v6777 - v6793)
  t183 = (v6769 - v6793)
  t184 = (v7186 + v7196)
  t185 = (v7228 + v7219)
  t186 = (v6830 + v7254)
  t187 = (v7244 - v7254)
  t188 = (v7266 * v7274)
  t189 = (v7276 + v7258)
  t190 = -(v7301)
  t191 = (v7315 * v7301)
  t192 = (v7317 - v7311)
  t193 = (v7321 * v7329)
  t194 = (v7331 + v7311)
  t195 = (v7335 + v7301)
  t196 = -(v7335)
  t197 = (v7353 - v7301)
  t198 = (v7365 + v2990)
  t199 = zext<?>(v7380)
  t200 = (v7381 + v7355)
  t201 = (v7372 + v7355)
  t202 = (v7343 + v7401)
  t203 = (v7345 - v7401)
  t204 = (v7391 - v7401)
  t205 = (v7445 + v7437)
  t206 = (v7455 + v7471)
  t207 = (v7463 - v7471)
  t208 = (v7483 * v7274)
  t209 = (v7493 + v7475)
  t210 = (v7505 | v5475)
  t211 = concat(extract<63:8>(v7274), 0x0)
  t212 = concat(extract<63:8>(v7475), 0xe0)
  t213 = (v7507 | v5344)
  t214 = concat(extract<63:8>(v7536), ((v7541 == 0) ? 0x1 : 0x0))
  t215 = concat(0x0, (0xe0 & ((v7541 == 0) ? 0x1 : 0x0)))
  t216 = zext<?>(v7560)
  t217 = (v7491 | v7252)
  t218 = (v7579 | v7399)
  t219 = (v7561 | v7581)
  t220 = (v7595 * v3103)
  t221 = (v7597 * v7588)
  t222 = (v7601 + v5215)
  t223 = (v7626 - v7628)
  t224 = (v7638 | v7329)
  t225 = (v7630 * v7647)
  t226 = (v7654 + v7628)
  t227 = (v7752 * v7745)
  t228 = (v7760 - v7754)
  t229 = (v7735 - v7754)
  t230 = (v7768 + v7792)
  t231 = (v7804 - v7792)
  t232 = (v7806 * v7572)
  t233 = (v7814 + v7796)
  t234 = -(v7875)
  t235 = -(v7913)
  t236 = (v7921 * v7563)
  t237 = (v7929 + v7905)
  t238 = -(v7952)
  t239 = (v7954 * v7563)
  t240 = (v7962 + v7952)
  t241 = (v7985 - v7987)
  t242 = (v7989 * v7647)
  t243 = (v7997 + v7987)
  t244 = (v8020 * v8022)
  t245 = (v8022 - v8028)
  t246 = -(v8044)
  t247 = (v8044 + v8062)
  t248 = (v8030 - v8074)
  t249 = (v8024 - v8066)
  t250 = (v8090 * v5594)
  t251 = (v8066 + v8098)
  t252 = -(v8066)
  t253 = (v8104 - v8098)
  t254 = (v8082 - v8098)
  t255 = (v8128 + v8112)
  t256 = (v8102 + v8138)
  t257 = (v8120 - v8138)
  t258 = (v8440 - v8138)
  t259 = (v8442 + v8433)
  t260 = (v8465 + v8458)
  t261 = (v8164 + v8491)
  t262 = (v8481 - v8491)
  t263 = (v8503 * v8511)
  t264 = (v8513 + v8495)
  t265 = (v8540 * v8511)
  t266 = (v8560 + v8568)
  t267 = (v8629 * v5594)
  t268 = (v8619 - v8637)
  t269 = (v8649 + v8641)
  t270 = (v8641 - v8659)
  t271 = (v8671 + v8663)
  t272 = (v8693 + v8685)
  t273 = (v8685 - v8703)
  t274 = (v8715 + v8707)
  t275 = (v8717 * v8511)
  t276 = (v8737 + v8637)
  t277 = (v8745 + v8659)
  t278 = (v8761 + v8703)
  t279 = (v8769 + v8725)
  t280 = (v8785 + v8777)
  t281 = (v8787 + v6578)
  t282 = zext<?>(v9609)
  t283 = zext<?>(v9686)
  t284 = zext<?>(v9763)
  t285 = zext<?>(v9916)
  t286 = zext<?>(v10145)
  t287 = zext<?>(v10184)
  t288 = zext<?>(v10261)
  t289 = zext<?>(v10376)
  t290 = zext<?>(v10415)
  t291 = zext<?>(v10454)
  t292 = (0x20 + v10623)
  t293 = ((v10736 == 1) ? v10738 : v10729)
  t294 = concat(extract<63:8>(v10655), ((v10736 == 1) ? 0x1 : 0x0))
  t295 = concat(0x140400b, ((v10736 == 1) ? 0x1 : 0x0))
  t296 = (v10610 ^ v10776)
  t297 = ((v10790 == 0) ? v10742 : v10776)
  t298 = ((v10790 == 0) ? v10796 : v10794)
  t299 = ((v10790 == 0) ? v10813 : v10811)
  t300 = ((v10790 == 0) ? v10813 : v10817)
  t301 = ((v10790 == 1) ? v10623 : v10668)
  t302 = ((v10790 == 1) ? v10778 : v10670)
  t303 = ((v10790 == 0) ? v10672 : v10829)
  t304 = ((v10849 == 0) ? v10821 : v10778)
  t305 = ((v10849 == 0) ? v10625 : v10833)
  t306 = ((v10849 == 0) ? v10638 : v10672)
  t307 = ((v10849 == 0) ? v10655 : v10837)
  t308 = ((v10871 == 0) ? v10610 : v10859)
  t309 = ((v10880 == 0) ? v10884 : v10882)
  t310 = (v11193 * v11191)
  t311 = (v11199 >> 0x20)
  t312 = (v11208 >> 0x3c)
  t313 = (v11201 >> (zext<64>(extract<7:0>(v11210)) & 0x3f))
  t314 = (v11217 ^ v11195)
  t315 = (v11226 * v11191)
  t316 = (v11233 ^ v11187)
  t317 = (v11189 << 0x30)
  t318 = (v11244 | v11083)
  t319 = (v11258 * v11237)
  t320 = -(v11260)
  t321 = (v11276 * v11237)
  t322 = (v11282 ^ v11187)
  t323 = (v11284 ^ v11278)
  t324 = (v11298 * v11237)
  t325 = (v11304 - v11300)
  t326 = extract<63:56>(v2048)
  t327 = extract<55:48>(v2048)
  t328 = extract<47:40>(v2048)
  t329 = extract<39:32>(v2048)
  t330 = extract<31:24>(v2048)
  t331 = extract<23:16>(v2048)
  t332 = extract<15:8>(v2048)
  t333 = extract<63:56>(v2050)
  t334 = extract<55:48>(v2050)
  t335 = extract<47:40>(v2050)
  t336 = extract<39:32>(v2050)
  t337 = extract<31:24>(v2050)
  t338 = extract<23:16>(v2050)
  t339 = extract<15:8>(v2050)
  t340 = extract<63:56>(v2054)
  t341 = extract<55:48>(v2054)
  t342 = extract<47:40>(v2054)
  t343 = extract<39:32>(v2054)
  t344 = extract<31:24>(v2054)
  t345 = extract<23:16>(v2054)
  t346 = extract<15:8>(v2054)
  t347 = extract<63:56>(v2058)
  t348 = extract<55:48>(v2058)
  t349 = extract<47:40>(v2058)
  t350 = extract<39:32>(v2058)
  t351 = extract<31:24>(v2058)
  t352 = extract<23:16>(v2058)
  t353 = extract<15:8>(v2058)
  t354 = extract<63:56>(v2056)
  t355 = extract<55:48>(v2056)
  t356 = extract<47:40>(v2056)
  t357 = extract<39:32>(v2056)
  t358 = extract<31:24>(v2056)
  t359 = extract<23:16>(v2056)
  t360 = extract<15:8>(v2056)
  t361 = extract<63:56>(v2051)
  t362 = extract<55:48>(v2051)
  t363 = extract<47:40>(v2051)
  t364 = extract<39:32>(v2051)
  t365 = extract<31:24>(v2051)
  t366 = extract<23:16>(v2051)
  t367 = extract<15:8>(v2051)
  t368 = extract<63:56>(v2053)
  t369 = extract<55:48>(v2053)
  t370 = extract<47:40>(v2053)
  t371 = extract<39:32>(v2053)
  t372 = extract<31:24>(v2053)
  t373 = extract<23:16>(v2053)
  t374 = extract<15:8>(v2053)
  t375 = extract<63:56>(v2055)
  t376 = extract<55:48>(v2055)
  t377 = extract<47:40>(v2055)
  t378 = extract<39:32>(v2055)
  t379 = extract<31:24>(v2055)
  t380 = extract<23:16>(v2055)
  t381 = extract<15:8>(v2055)
  t382 = extract<63:56>(v2057)
  t383 = extract<55:48>(v2057)
  t384 = extract<47:40>(v2057)
  t385 = extract<39:32>(v2057)
  t386 = extract<31:24>(v2057)
  t387 = extract<23:16>(v2057)
  t388 = extract<15:8>(v2057)
  t389 = extract<63:56>(v2403)
  t390 = extract<55:48>(v2403)
  t391 = extract<47:40>(v2403)
  t392 = extract<39:32>(v2403)
  t393 = extract<31:24>(v2403)
  t394 = extract<23:16>(v2403)
  t395 = extract<15:8>(v2403)
  t396 = extract<63:56>(v2059)
  t397 = extract<55:48>(v2059)
  t398 = extract<47:40>(v2059)
  t399 = extract<39:32>(v2059)
  t400 = extract<31:24>(v2059)
  t401 = extract<23:16>(v2059)
  t402 = extract<15:8>(v2059)
  t403 = extract<63:56>(v2049)
  t404 = extract<55:48>(v2049)
  t405 = extract<47:40>(v2049)
  t406 = extract<39:32>(v2049)
  t407 = extract<31:24>(v2049)
  t408 = extract<23:16>(v2049)
  t409 = extract<15:8>(v2049)
  t410 = extract<63:56>(v2792)
  t411 = extract<55:48>(v2792)
  t412 = extract<47:40>(v2792)
  t413 = extract<39:32>(v2792)
  t414 = extract<31:24>(v2792)
  t415 = extract<23:16>(v2792)
  t416 = extract<15:8>(v2792)
  t417 = (v2816 - 0x20)
  t418 = (extract<31:0>(v2807) + zext<?>(v2825))
  t419 = extract<63:56>(v3064)
  t420 = extract<55:48>(v3064)
  t421 = extract<47:40>(v3064)
  t422 = extract<39:32>(v3064)
  t423 = extract<31:24>(v3064)
  t424 = extract<23:16>(v3064)
  t425 = extract<15:8>(v3064)
  t426 = extract<63:56>(v3077)
  t427 = extract<55:48>(v3077)
  t428 = extract<47:40>(v3077)
  t429 = extract<39:32>(v3077)
  t430 = extract<31:24>(v3077)
  t431 = extract<23:16>(v3077)
  t432 = extract<15:8>(v3077)
  t433 = extract<63:56>(v3103)
  t434 = extract<55:48>(v3103)
  t435 = extract<47:40>(v3103)
  t436 = extract<39:32>(v3103)
  t437 = extract<31:24>(v3103)
  t438 = extract<23:16>(v3103)
  t439 = extract<15:8>(v3103)
  t440 = extract<63:56>(v3131)
  t441 = extract<55:48>(v3131)
  t442 = extract<47:40>(v3131)
  t443 = extract<39:32>(v3131)
  t444 = extract<31:24>(v3131)
  t445 = extract<23:16>(v3131)
  t446 = extract<15:8>(v3131)
  t447 = extract<63:56>(v3157)
  t448 = extract<55:48>(v3157)
  t449 = extract<47:40>(v3157)
  t450 = extract<39:32>(v3157)
  t451 = extract<31:24>(v3157)
  t452 = extract<23:16>(v3157)
  t453 = extract<15:8>(v3157)
  t454 = extract<63:56>(v3172)
  t455 = extract<55:48>(v3172)
  t456 = extract<47:40>(v3172)
  t457 = extract<39:32>(v3172)
  t458 = extract<31:24>(v3172)
  t459 = extract<23:16>(v3172)
  t460 = extract<15:8>(v3172)
  t461 = extract<63:56>(v3289)
  t462 = extract<55:48>(v3289)
  t463 = extract<47:40>(v3289)
  t464 = extract<39:32>(v3289)
  t465 = extract<31:24>(v3289)
  t466 = extract<23:16>(v3289)
  t467 = extract<15:8>(v3289)
  t468 = extract<63:56>(v3332)
  t469 = extract<55:48>(v3332)
  t470 = extract<47:40>(v3332)
  t471 = extract<39:32>(v3332)
  t472 = extract<31:24>(v3332)
  t473 = extract<23:16>(v3332)
  t474 = extract<15:8>(v3332)
  t475 = extract<31:0>(v3170)
  t476 = extract<63:56>(v3170)
  t477 = extract<55:48>(v3170)
  t478 = extract<47:40>(v3170)
  t479 = extract<39:32>(v3170)
  t480 = extract<31:24>(v3170)
  t481 = extract<23:16>(v3170)
  t482 = extract<15:8>(v3170)
  t483 = (v3448 - 0x92604fd1)
  t484 = (v3464 + 0xddfb6189)
  t485 = (0x92604fd1 + v3473)
  t486 = (v3486 + 0x22049e77)
  t487 = extract<31:24>(v3495)
  t488 = extract<23:16>(v3495)
  t489 = extract<15:8>(v3495)
  t490 = extract<63:56>(v2990)
  t491 = extract<55:48>(v2990)
  t492 = extract<47:40>(v2990)
  t493 = extract<39:32>(v2990)
  t494 = extract<31:24>(v2990)
  t495 = extract<23:16>(v2990)
  t496 = extract<15:8>(v2990)
  t497 = (extract<31:0>(v3451) >> 0x1f)
  t498 = extract<63:56>(v3847)
  t499 = extract<55:48>(v3847)
  t500 = extract<47:40>(v3847)
  t501 = extract<39:32>(v3847)
  t502 = extract<31:24>(v3846)
  t503 = extract<23:16>(v3846)
  t504 = extract<15:8>(v3846)
  t505 = extract<63:56>(v4029)
  t506 = extract<55:48>(v4029)
  t507 = extract<47:40>(v4029)
  t508 = extract<39:32>(v4029)
  t509 = extract<63:56>(v5344)
  t510 = extract<55:48>(v5344)
  t511 = extract<47:40>(v5344)
  t512 = extract<39:32>(v5344)
  t513 = extract<31:24>(v5344)
  t514 = extract<23:16>(v5344)
  t515 = extract<15:8>(v5344)
  t516 = extract<63:56>(v5215)
  t517 = extract<55:48>(v5215)
  t518 = extract<47:40>(v5215)
  t519 = extract<39:32>(v5215)
  t520 = extract<31:24>(v5215)
  t521 = extract<23:16>(v5215)
  t522 = extract<15:8>(v5215)
  t523 = extract<63:56>(v5475)
  t524 = extract<55:48>(v5475)
  t525 = extract<47:40>(v5475)
  t526 = extract<39:32>(v5475)
  t527 = extract<31:24>(v5475)
  t528 = extract<23:16>(v5475)
  t529 = extract<15:8>(v5475)
  t530 = extract<63:56>(v5513)
  t531 = extract<55:48>(v5513)
  t532 = extract<47:40>(v5513)
  t533 = extract<39:32>(v5513)
  t534 = extract<31:24>(v5513)
  t535 = extract<23:16>(v5513)
  t536 = extract<15:8>(v5513)
  t537 = (extract<31:0>(v5591) & 0x1)
  t538 = extract<63:56>(v5594)
  t539 = extract<55:48>(v5594)
  t540 = extract<47:40>(v5594)
  t541 = extract<39:32>(v5594)
  t542 = extract<31:24>(v5593)
  t543 = extract<23:16>(v5593)
  t544 = extract<15:8>(v5593)
  t545 = (extract<7:0>(v3846) & 0x1)
  t546 = zext<?>(v6489)
  t547 = (v6490 & extract<31:0>(v6487))
  t548 = extract<63:56>(v6494)
  t549 = extract<55:48>(v6494)
  t550 = extract<47:40>(v6494)
  t551 = extract<39:32>(v6494)
  t552 = extract<31:24>(v6493)
  t553 = extract<23:16>(v6493)
  t554 = extract<15:8>(v6493)
  t555 = extract<63:56>(v6578)
  t556 = extract<55:48>(v6578)
  t557 = extract<47:40>(v6578)
  t558 = extract<39:32>(v6578)
  t559 = extract<31:24>(v6578)
  t560 = extract<23:16>(v6578)
  t561 = extract<15:8>(v6578)
  t562 = extract<63:56>(v7280)
  t563 = extract<55:48>(v7280)
  t564 = extract<47:40>(v7280)
  t565 = extract<39:32>(v7280)
  t566 = extract<31:24>(v7280)
  t567 = extract<23:16>(v7280)
  t568 = extract<15:8>(v7280)
  t569 = (0xe0 & ((v7541 == 0) ? 0x1 : 0x0))
  t570 = zext<?>(v7559)
  t571 = extract<63:56>(v7605)
  t572 = extract<55:48>(v7605)
  t573 = extract<47:40>(v7605)
  t574 = extract<39:32>(v7605)
  t575 = extract<31:24>(v7605)
  t576 = extract<23:16>(v7605)
  t577 = extract<15:8>(v7605)
  t578 = extract<63:56>(v7818)
  t579 = extract<55:48>(v7818)
  t580 = extract<47:40>(v7818)
  t581 = extract<39:32>(v7818)
  t582 = extract<31:24>(v7818)
  t583 = extract<23:16>(v7818)
  t584 = extract<15:8>(v7818)
  t585 = extract<63:56>(v7933)
  t586 = extract<55:48>(v7933)
  t587 = extract<47:40>(v7933)
  t588 = extract<39:32>(v7933)
  t589 = extract<31:24>(v7933)
  t590 = extract<23:16>(v7933)
  t591 = extract<15:8>(v7933)
  t592 = extract<63:56>(v7966)
  t593 = extract<55:48>(v7966)
  t594 = extract<47:40>(v7966)
  t595 = extract<39:32>(v7966)
  t596 = extract<31:24>(v7966)
  t597 = extract<23:16>(v7966)
  t598 = extract<15:8>(v7966)
  t599 = extract<63:56>(v8001)
  t600 = extract<55:48>(v8001)
  t601 = extract<47:40>(v8001)
  t602 = extract<39:32>(v8001)
  t603 = extract<31:24>(v8001)
  t604 = extract<23:16>(v8001)
  t605 = extract<15:8>(v8001)
  t606 = extract<63:56>(v8268)
  t607 = extract<55:48>(v8268)
  t608 = extract<47:40>(v8268)
  t609 = extract<39:32>(v8268)
  t610 = extract<31:24>(v8268)
  t611 = extract<23:16>(v8268)
  t612 = extract<15:8>(v8268)
  t613 = extract<63:56>(v8283)
  t614 = extract<55:48>(v8283)
  t615 = extract<47:40>(v8283)
  t616 = extract<39:32>(v8283)
  t617 = extract<31:24>(v8283)
  t618 = extract<23:16>(v8283)
  t619 = extract<15:8>(v8283)
  t620 = extract<63:56>(v7497)
  t621 = extract<55:48>(v7497)
  t622 = extract<47:40>(v7497)
  t623 = extract<39:32>(v7497)
  t624 = extract<31:24>(v7497)
  t625 = extract<23:16>(v7497)
  t626 = extract<15:8>(v7497)
  t627 = extract<63:56>(v8307)
  t628 = extract<55:48>(v8307)
  t629 = extract<47:40>(v8307)
  t630 = extract<39:32>(v8307)
  t631 = extract<31:24>(v8307)
  t632 = extract<23:16>(v8307)
  t633 = extract<15:8>(v8307)
  t634 = extract<63:56>(v7658)
  t635 = extract<55:48>(v7658)
  t636 = extract<47:40>(v7658)
  t637 = extract<39:32>(v7658)
  t638 = extract<31:24>(v7658)
  t639 = extract<23:16>(v7658)
  t640 = extract<15:8>(v7658)
  t641 = extract<63:56>(v8331)
  t642 = extract<55:48>(v8331)
  t643 = extract<47:40>(v8331)
  t644 = extract<39:32>(v8331)
  t645 = extract<31:24>(v8331)
  t646 = extract<23:16>(v8331)
  t647 = extract<15:8>(v8331)
  t648 = extract<63:56>(v8344)
  t649 = extract<55:48>(v8344)
  t650 = extract<47:40>(v8344)
  t651 = extract<39:32>(v8344)
  t652 = extract<31:24>(v8344)
  t653 = extract<23:16>(v8344)
  t654 = extract<15:8>(v8344)
  t655 = extract<63:56>(v8357)
  t656 = extract<55:48>(v8357)
  t657 = extract<47:40>(v8357)
  t658 = extract<39:32>(v8357)
  t659 = extract<31:24>(v8357)
  t660 = extract<23:16>(v8357)
  t661 = extract<15:8>(v8357)
  t662 = extract<63:56>(v8370)
  t663 = extract<55:48>(v8370)
  t664 = extract<47:40>(v8370)
  t665 = extract<39:32>(v8370)
  t666 = extract<31:24>(v8370)
  t667 = extract<23:16>(v8370)
  t668 = extract<15:8>(v8370)
  t669 = extract<63:56>(v8517)
  t670 = extract<55:48>(v8517)
  t671 = extract<47:40>(v8517)
  t672 = extract<39:32>(v8517)
  t673 = extract<31:24>(v8517)
  t674 = extract<23:16>(v8517)
  t675 = extract<15:8>(v8517)
  t676 = extract<63:56>(v8572)
  t677 = extract<55:48>(v8572)
  t678 = extract<47:40>(v8572)
  t679 = extract<39:32>(v8572)
  t680 = extract<31:24>(v8572)
  t681 = extract<23:16>(v8572)
  t682 = extract<15:8>(v8572)
  t683 = extract<63:56>(v8829)
  t684 = extract<55:48>(v8829)
  t685 = extract<47:40>(v8829)
  t686 = extract<39:32>(v8829)
  t687 = extract<31:24>(v8829)
  t688 = extract<23:16>(v8829)
  t689 = extract<15:8>(v8829)
  t690 = extract<63:56>(v8835)
  t691 = extract<55:48>(v8835)
  t692 = extract<47:40>(v8835)
  t693 = extract<39:32>(v8835)
  t694 = extract<31:24>(v8835)
  t695 = extract<23:16>(v8835)
  t696 = extract<15:8>(v8835)
  t697 = extract<63:56>(v8841)
  t698 = extract<55:48>(v8841)
  t699 = extract<47:40>(v8841)
  t700 = extract<39:32>(v8841)
  t701 = extract<31:24>(v8841)
  t702 = extract<23:16>(v8841)
  t703 = extract<15:8>(v8841)
  t704 = extract<63:56>(v8849)
  t705 = extract<55:48>(v8849)
  t706 = extract<47:40>(v8849)
  t707 = extract<39:32>(v8849)
  t708 = extract<31:24>(v8849)
  t709 = extract<23:16>(v8849)
  t710 = extract<15:8>(v8849)
  t711 = extract<63:56>(v8861)
  t712 = extract<55:48>(v8861)
  t713 = extract<47:40>(v8861)
  t714 = extract<39:32>(v8861)
  t715 = extract<31:24>(v8861)
  t716 = extract<23:16>(v8861)
  t717 = extract<15:8>(v8861)
  t718 = extract<63:56>(v9129)
  t719 = extract<55:48>(v9129)
  t720 = extract<47:40>(v9129)
  t721 = extract<39:32>(v9129)
  t722 = extract<31:24>(v9129)
  t723 = extract<23:16>(v9129)
  t724 = extract<15:8>(v9129)
  t725 = extract<63:56>(v9176)
  t726 = extract<55:48>(v9176)
  t727 = extract<47:40>(v9176)
  t728 = extract<39:32>(v9176)
  t729 = extract<31:24>(v9176)
  t730 = extract<23:16>(v9176)
  t731 = extract<15:8>(v9176)
  t732 = extract<63:56>(v8879)
  t733 = extract<55:48>(v8879)
  t734 = extract<47:40>(v8879)
  t735 = extract<39:32>(v8879)
  t736 = extract<31:24>(v8879)
  t737 = extract<23:16>(v8879)
  t738 = extract<15:8>(v8879)
  t739 = extract<63:56>(v8859)
  t740 = extract<55:48>(v8859)
  t741 = extract<47:40>(v8859)
  t742 = extract<39:32>(v8859)
  t743 = extract<31:24>(v8859)
  t744 = extract<23:16>(v8859)
  t745 = extract<15:8>(v8859)
  t746 = extract<63:56>(v9254)
  t747 = extract<55:48>(v9254)
  t748 = extract<47:40>(v9254)
  t749 = extract<39:32>(v9254)
  t750 = extract<31:24>(v9254)
  t751 = extract<23:16>(v9254)
  t752 = extract<15:8>(v9254)
  t753 = extract<63:56>(v8863)
  t754 = extract<55:48>(v8863)
  t755 = extract<47:40>(v8863)
  t756 = extract<39:32>(v8863)
  t757 = extract<31:24>(v8863)
  t758 = extract<23:16>(v8863)
  t759 = extract<15:8>(v8863)
  t760 = extract<63:56>(v8865)
  t761 = extract<55:48>(v8865)
  t762 = extract<47:40>(v8865)
  t763 = extract<39:32>(v8865)
  t764 = extract<31:24>(v8865)
  t765 = extract<23:16>(v8865)
  t766 = extract<15:8>(v8865)
  t767 = extract<63:56>(v8871)
  t768 = extract<55:48>(v8871)
  t769 = extract<47:40>(v8871)
  t770 = extract<39:32>(v8871)
  t771 = extract<31:24>(v8871)
  t772 = extract<23:16>(v8871)
  t773 = extract<15:8>(v8871)
  t774 = extract<63:56>(v9251)
  t775 = extract<55:48>(v9251)
  t776 = extract<47:40>(v9251)
  t777 = extract<39:32>(v9251)
  t778 = extract<31:24>(v9251)
  t779 = extract<23:16>(v9251)
  t780 = extract<15:8>(v9251)
  t781 = extract<63:56>(v8881)
  t782 = extract<55:48>(v8881)
  t783 = extract<47:40>(v8881)
  t784 = extract<39:32>(v8881)
  t785 = extract<31:24>(v8881)
  t786 = extract<23:16>(v8881)
  t787 = extract<15:8>(v8881)
  t788 = extract<63:56>(v8885)
  t789 = extract<55:48>(v8885)
  t790 = extract<47:40>(v8885)
  t791 = extract<39:32>(v8885)
  t792 = extract<31:24>(v8885)
  t793 = extract<23:16>(v8885)
  t794 = extract<15:8>(v8885)
  t795 = concat(v8942, v8943, v8944, v8945, v8946, v8947, v8948, v8949, v8923, v8924, v8925, v8926, v8927, v8928, v8929, v8930)
  t796 = concat(v8972, v8973, v8974, v8975, v8976, v8977, v8978, v8979, v8953, v8954, v8955, v8956, v8957, v8958, v8959, v8960)
  t797 = concat(v9013, v9014, v9015, v9016, v9017, v9018, v9019, v9020, v9002, v9003, v9004, v9005, v9006, v9007, v9008, v9009)
  t798 = concat(v9119, v9120, v9121, v9122, v9123, v9124, v9125, v9126, v9081, v9082, v9083, v9084, v9085, v9086, v9087, v9088)
  t799 = concat(v9309, v9310, v9311, v9312, v9313, v9314, v9315, v9316, v9298, v9299, v9300, v9301, v9302, v9303, v9304, v9305)
  t800 = concat(v9331, v9332, v9333, v9334, v9335, v9336, v9337, v9338, v9320, v9321, v9322, v9323, v9324, v9325, v9326, v9327)
  t801 = concat(v9372, v9373, v9374, v9375, v9376, v9377, v9378, v9379, v9353, v9354, v9355, v9356, v9357, v9358, v9359, v9360)
  t802 = concat(v9432, v9433, v9434, v9435, v9436, v9437, v9438, v9439, v9413, v9414, v9415, v9416, v9417, v9418, v9419, v9420)
  t803 = concat(v9462, v9463, v9464, v9465, v9466, v9467, v9468, v9469, v9443, v9444, v9445, v9446, v9447, v9448, v9449, v9450)
  t804 = concat(v9473, v9474, v9475, v9476, v9477, v9478, v9479, v9480, v9454, v9455, v9456, v9457, v9458, v9459, v9460, v9461)
  t805 = extract<63:56>(v10610)
  t806 = extract<55:48>(v10610)
  t807 = extract<47:40>(v10610)
  t808 = extract<39:32>(v10610)
  t809 = extract<31:24>(v10610)
  t810 = extract<23:16>(v10610)
  t811 = extract<15:8>(v10610)
  t812 = extract<63:56>(v10625)
  t813 = extract<55:48>(v10625)
  t814 = extract<47:40>(v10625)
  t815 = extract<39:32>(v10625)
  t816 = extract<31:24>(v10625)
  t817 = extract<23:16>(v10625)
  t818 = extract<15:8>(v10625)
  t819 = extract<63:56>(v10638)
  t820 = extract<55:48>(v10638)
  t821 = extract<47:40>(v10638)
  t822 = extract<39:32>(v10638)
  t823 = extract<31:24>(v10638)
  t824 = extract<23:16>(v10638)
  t825 = extract<15:8>(v10638)
  t826 = extract<63:56>(v10655)
  t827 = extract<55:48>(v10655)
  t828 = extract<47:40>(v10655)
  t829 = extract<39:32>(v10655)
  t830 = extract<31:24>(v10655)
  t831 = extract<23:16>(v10655)
  t832 = extract<15:8>(v10655)
  t833 = extract<63:56>(v10670)
  t834 = extract<55:48>(v10670)
  t835 = extract<47:40>(v10670)
  t836 = extract<39:32>(v10670)
  t837 = extract<31:24>(v10670)
  t838 = extract<23:16>(v10670)
  t839 = extract<15:8>(v10670)
  t840 = extract<63:56>(v10668)
  t841 = extract<55:48>(v10668)
  t842 = extract<47:40>(v10668)
  t843 = extract<39:32>(v10668)
  t844 = extract<31:24>(v10668)
  t845 = extract<23:16>(v10668)
  t846 = extract<15:8>(v10668)
  t847 = ((v10736 == 1) ? 0x1 : 0x0)
  t848 = extract<63:56>(v10798)
  t849 = extract<55:48>(v10798)
  t850 = extract<47:40>(v10798)
  t851 = extract<39:32>(v10798)
  t852 = extract<31:24>(v10798)
  t853 = extract<23:16>(v10798)
  t854 = extract<15:8>(v10798)
  t855 = extract<63:56>(v10873)
  t856 = extract<55:48>(v10873)
  t857 = extract<47:40>(v10873)
  t858 = extract<39:32>(v10873)
  t859 = extract<31:24>(v10873)
  t860 = extract<23:16>(v10873)
  t861 = extract<15:8>(v10873)
  t862 = extract<63:56>(v10851)
  t863 = extract<55:48>(v10851)
  t864 = extract<47:40>(v10851)
  t865 = extract<39:32>(v10851)
  t866 = extract<31:24>(v10851)
  t867 = extract<23:16>(v10851)
  t868 = extract<15:8>(v10851)
  t869 = extract<63:56>(v10853)
  t870 = extract<55:48>(v10853)
  t871 = extract<47:40>(v10853)
  t872 = extract<39:32>(v10853)
  t873 = extract<31:24>(v10853)
  t874 = extract<23:16>(v10853)
  t875 = extract<15:8>(v10853)
  t876 = extract<63:56>(v10855)
  t877 = extract<55:48>(v10855)
  t878 = extract<47:40>(v10855)
  t879 = extract<39:32>(v10855)
  t880 = extract<31:24>(v10855)
  t881 = extract<23:16>(v10855)
  t882 = extract<15:8>(v10855)
  t883 = extract<63:56>(v10857)
  t884 = extract<55:48>(v10857)
  t885 = extract<47:40>(v10857)
  t886 = extract<39:32>(v10857)
  t887 = extract<31:24>(v10857)
  t888 = extract<23:16>(v10857)
  t889 = extract<15:8>(v10857)
  t890 = extract<63:56>(v10792)
  t891 = extract<55:48>(v10792)
  t892 = extract<47:40>(v10792)
  t893 = extract<39:32>(v10792)
  t894 = extract<31:24>(v10792)
  t895 = extract<23:16>(v10792)
  t896 = extract<15:8>(v10792)
  t897 = extract<63:56>(v10823)
  t898 = extract<55:48>(v10823)
  t899 = extract<47:40>(v10823)
  t900 = extract<39:32>(v10823)
  t901 = extract<31:24>(v10823)
  t902 = extract<23:16>(v10823)
  t903 = extract<15:8>(v10823)
  t904 = extract<63:56>(v10827)
  t905 = extract<55:48>(v10827)
  t906 = extract<47:40>(v10827)
  t907 = extract<39:32>(v10827)
  t908 = extract<31:24>(v10827)
  t909 = extract<23:16>(v10827)
  t910 = extract<15:8>(v10827)
  t911 = extract<63:56>(v10831)
  t912 = extract<55:48>(v10831)
  t913 = extract<47:40>(v10831)
  t914 = extract<39:32>(v10831)
  t915 = extract<31:24>(v10831)
  t916 = extract<23:16>(v10831)
  t917 = extract<15:8>(v10831)
  t918 = extract<63:56>(v11065)
  t919 = extract<55:48>(v11065)
  t920 = extract<47:40>(v11065)
  t921 = extract<39:32>(v11065)
  t922 = extract<31:24>(v11065)
  t923 = extract<23:16>(v11065)
  t924 = extract<15:8>(v11065)
  t925 = extract<63:56>(v11073)
  t926 = extract<55:48>(v11073)
  t927 = extract<47:40>(v11073)
  t928 = extract<39:32>(v11073)
  t929 = extract<31:24>(v11073)
  t930 = extract<23:16>(v11073)
  t931 = extract<15:8>(v11073)
  t932 = extract<63:56>(v11105)
  t933 = extract<55:48>(v11105)
  t934 = extract<47:40>(v11105)
  t935 = extract<39:32>(v11105)
  t936 = extract<31:24>(v11105)
  t937 = extract<23:16>(v11105)
  t938 = extract<15:8>(v11105)
  t939 = extract<63:56>(v11103)
  t940 = extract<55:48>(v11103)
  t941 = extract<47:40>(v11103)
  t942 = extract<39:32>(v11103)
  t943 = extract<31:24>(v11103)
  t944 = extract<23:16>(v11103)
  t945 = extract<15:8>(v11103)
  t946 = extract<7:0>(v11251)
  t947 = (0x2 * extract<7:0>(v11251))
  t948 = (0x3 * extract<7:0>(v11251))
  t949 = (0x4 * extract<7:0>(v11251))
  t950 = (0x5 * extract<7:0>(v11251))
  t951 = (0x6 * extract<7:0>(v11251))
  t952 = (0x7 * extract<7:0>(v11251))
  t953 = (0x8 * extract<7:0>(v11251))
  t954 = (0x9 * extract<7:0>(v11251))
  t955 = (0xa * extract<7:0>(v11251))
  t956 = (0xb * extract<7:0>(v11251))
  t957 = (0xc * extract<7:0>(v11251))
  t958 = (0xd * extract<7:0>(v11251))
  t959 = (0xe * extract<7:0>(v11251))
  t960 = (0xf * extract<7:0>(v11251))
  t961 = (0x10 * extract<7:0>(v11251))
  t962 = (0x11 * extract<7:0>(v11251))
  t963 = (0x12 * extract<7:0>(v11251))
  t964 = (0x13 * extract<7:0>(v11251))
  t965 = (0x14 * extract<7:0>(v11251))
  t966 = (0x15 * extract<7:0>(v11251))
  t967 = (0x16 * extract<7:0>(v11251))
  t968 = (0x17 * extract<7:0>(v11251))
  t969 = (0x18 * extract<7:0>(v11251))
  t970 = (0x19 * extract<7:0>(v11251))
  t971 = (0x1a * extract<7:0>(v11251))
  t972 = (0x1b * extract<7:0>(v11251))
  t973 = (0x1c * extract<7:0>(v11251))
  t974 = (0x1d * extract<7:0>(v11251))
  t975 = (0x1e * extract<7:0>(v11251))
  t976 = (0x1f * extract<7:0>(v11251))
  t977 = (0x20 * extract<7:0>(v11251))
  t978 = (0x21 * extract<7:0>(v11251))
  t979 = (0x22 * extract<7:0>(v11251))
  t980 = (0x23 * extract<7:0>(v11251))
  t981 = (0x24 * extract<7:0>(v11251))
  t982 = (0x25 * extract<7:0>(v11251))
  t983 = (0x26 * extract<7:0>(v11251))
  t984 = (0x27 * extract<7:0>(v11251))
  t985 = (0x28 * extract<7:0>(v11251))
  t986 = (0x29 * extract<7:0>(v11251))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1429df654: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14258ad2f: mov rbp, rsp
    rbp = v2770;

    // 0x14258ad39: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14258ad48: lea rax, [rcx + 0x20]
    rax = t1;

    // 0x14258ad4c: shr rcx, 0x29
    rcx = t2;

    // 0x14258ad5a: and rax, rdx
    rax = t3;

    // 0x14258ad61: adc ecx, 0
    rcx = t4;

    // 0x14258ad64: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14258ad6c: shl rcx, 0x29
    rcx = t5;

    // 0x14258ad70: or rcx, rax
    rcx = t6;

    // 0x14258adcc: sub rdx, rcx
    rdx = t7;

    // 0x14258adcf: imul rdx, rbx
    rdx = v2944;

    // 0x14258ade6: mov r10, rdi
    r10 = v2973;

    // 0x14258adf6: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x14258adfe: mov rdi, r9
    rdi = v2986;

    // 0x14258ae01: mov r11, r9
    r11 = v2986;

    // 0x14258ae04: sub rdi, rcx
    rdi = t8;

    // 0x14258ae07: add rdi, rsi
    rdi = t9;

    // 0x14258ae0a: add rcx, rdx
    rcx = t10;

    // 0x14258ae0d: sub rdi, rdx
    rdi = t11;

    // 0x14258ae1a: add rsi, rdi
    rsi = t12;

    // 0x14258ae1d: imul rsi, r10
    rsi = v3026;

    // 0x14258ae21: mov r14, r10
    r14 = v2975;

    // 0x14258ae2b: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x14258ae36: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x14258ae3f: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x14258ae54: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14258ae5d: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14258ae65: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14258ae74: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14258ae83: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14258ae8f: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14258ae9e: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x14258aea6: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14258aeca: mov rsi, r12
    rsi = v3196;

    // 0x14258aecd: mov rdx, rdi
    rdx = v3116;

    // 0x14258aee9: imul rax, rdi
    rax = v3220;

    // 0x14258aef0: mov rdi, rdx
    rdi = v3200;

    // 0x14258af11: add rsi, r11
    rsi = t13;

    // 0x14258af14: add rsi, rax
    rsi = t14;

    // 0x14258af39: mov rdx, r11
    rdx = v2990;

    // 0x14258af3c: sub rdx, r12
    rdx = t15;

    // 0x14258af43: add rax, rdx
    rax = t16;

    // 0x14258af50: add rsi, rax
    rsi = t17;

    // 0x14258af66: imul rsi, r8
    rsi = v3361;

    // 0x14258af6a: sub rdi, rsi
    rdi = t18;

    // 0x14258af77: add rax, rdi
    rax = t19;

    // 0x14258af7e: imul rax, r13
    rax = v3408;

    // 0x14258af82: add rax, rsi
    rax = t20;

    // 0x14258af8e: mov edi, r10d
    rdi = t21;

    // 0x14258af91: mov r12, r10
    r12 = v3170;

    // 0x14258af98: sub edi, esi
    rdi = t22;

    // 0x14258af9a: add edi, 0xddfb6189
    rdi = t23;

    // 0x14258afa0: imul edi, r13d
    rdi = t23;

    // 0x14258afa4: add esi, edi
    rsi = t24;

    // 0x14258afa6: add esi, 0x22049e77
    rsi = t25;

    // 0x14258afac: lea rdi, [rax + rbp]
    rdi = t26;

    // 0x14258afb0: add rdi, -0x20
    rdi = t27;

    // 0x14258afb4: neg rax
    rax = t28;

    // 0x14258afb7: imul rax, r14
    rax = v3514;

    // 0x14258afbb: mov r13, r14
    r13 = v3038;

    // 0x14258afc5: mov r14, r9
    r14 = v3185;

    // 0x14258afd6: lea rsi, [r9 + rax]
    rsi = v3555;

    // 0x14258b009: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3118;

    // 0x14258b013: mov rax, r8
    rax = v3611;

    // 0x14258b026: imul rdi, rbx
    rdi = v3631;

    // 0x14258b02a: mov rsi, r11
    rsi = v2990;

    // 0x14258b02d: mov rcx, r11
    rcx = v2990;

    // 0x14258b037: sub rsi, rdx
    rsi = t29;

    // 0x14258b047: add rax, rsi
    rax = t30;

    // 0x14258b04a: sub rax, r10
    rax = t31;

    // 0x14258b04d: sub rax, rdi
    rax = t32;

    // 0x14258b05a: add r9, rax
    r9 = t33;

    // 0x14258b063: imul r9, r13
    r9 = v3701;

    // 0x14258b067: add r10, r9
    r10 = t34;

    // 0x14258b095: imul r11, rbx
    r11 = v3766;

    // 0x14258b099: imul rdi, rbx
    rdi = v3756;

    // 0x14258b0aa: lea r9, [r8 + rcx]
    r9 = t35;

    // 0x14258b0ae: neg r9
    r9 = t36;

    // 0x14258b0b1: add r9, rbp
    r9 = t37;

    // 0x14258b0b4: add r9, -0x130
    r9 = t38;

    // 0x14258b0c5: add rbx, r9
    rbx = t39;

    // 0x14258b0c8: add r8, rsi
    r8 = t40;

    // 0x14258b0cb: shr r12d, 0x1f
    r12 = t41;

    // 0x14258b0cf: imul rbx, r12
    rbx = t42;

    // 0x14258b0d7: sub r8, rax
    r8 = t43;

    // 0x14258b0da: add r8, rbx
    r8 = t44;

    // 0x14258b0dd: sub r8, rdi
    r8 = t45;

    // 0x14258b0ea: add rsi, r8
    rsi = t46;

    // 0x14258b0f3: imul rsi, r13
    rsi = v3895;

    // 0x14258b0f7: add rax, rsi
    rax = t47;

    // 0x14258b0ff: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3185;

    // 0x14258b10f: mov rbx, rcx
    rbx = v3933;

    // 0x14258b12a: or rdi, rsi
    rdi = v3946;

    // 0x14258b130: mov rsi, rcx
    rsi = v3933;

    // 0x14258b13a: mov ecx, dword ptr [r11 + r14]
    rcx = t25;

    // 0x14258b17d: or rdi, r8
    rdi = v4080;

    // 0x14258b187: mov rax, r10
    rax = v4094;

    // 0x14258b194: imul rax, r12
    rax = t48;

    // 0x14258b198: add rax, rdi
    rax = t49;

    // 0x14258b19b: imul rax, r13
    rax = v4120;

    // 0x14258b19f: mov r12, r13
    r12 = v3526;

    // 0x14258b1bd: mov r9, rdx
    r9 = v4069;

    // 0x14258b1e8: mov r9, rdx
    r9 = v4069;

    // 0x14258b200: mov rdx, rcx
    rdx = v4078;

    // 0x14258b21b: add rax, qword ptr [rbp - 0x40]
    rax = t50;

    // 0x14258b229: add rcx, rax
    rcx = t51;

    // 0x14258b22c: mov r9, qword ptr [rbp - 0x10]
    r9 = v2904;

    // 0x14258b230: imul rcx, r9
    rcx = v4304;

    // 0x14258b234: add rcx, r8
    rcx = t52;

    // 0x14258b237: mov rax, qword ptr [rbp - 0x50]
    rax = v3103;

    // 0x14258b23b: sub rax, rcx
    rax = t53;

    // 0x14258b23e: mov r13, qword ptr [rbp - 0x48]
    r13 = v2885;

    // 0x14258b242: imul rax, r13
    rax = v4328;

    // 0x14258b246: add rax, rcx
    rax = t54;

    // 0x14258b249: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3185;

    // 0x14258b25e: mov r8, rbx
    r8 = v4384;

    // 0x14258b265: or rcx, r8
    rcx = v4360;

    // 0x14258b282: or rcx, r8
    rcx = v4446;

    // 0x14258b285: mov rsi, r10
    rsi = v4094;

    // 0x14258b28b: sub rcx, rax
    rcx = t55;

    // 0x14258b28e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3847;

    // 0x14258b292: imul rsi, rdx
    rsi = t56;

    // 0x14258b296: add rsi, rcx
    rsi = t57;

    // 0x14258b299: imul rsi, r12
    rsi = v4484;

    // 0x14258b2d2: mov rbx, r9
    rbx = v4312;

    // 0x14258b2d5: imul rax, r9
    rax = v4537;

    // 0x14258b306: mov r9, qword ptr [rbp - 0x18]
    r9 = v3200;

    // 0x14258b31d: imul rdi, rdx
    rdi = t58;

    // 0x14258b324: add rsi, rdi
    rsi = t59;

    // 0x14258b327: imul rcx, r13
    rcx = v4578;

    // 0x14258b32b: sub rsi, rcx
    rsi = t60;

    // 0x14258b338: add rdi, rsi
    rdi = t61;

    // 0x14258b341: imul rdi, r12
    rdi = v4657;

    // 0x14258b345: add rax, rdi
    rax = t62;

    // 0x14258b372: imul rsi, rbx
    rsi = v4721;

    // 0x14258b379: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3118;

    // 0x14258b383: mov rdx, r8
    rdx = v4496;

    // 0x14258b3a6: imul rdi, r13
    rdi = v4763;

    // 0x14258b3ca: imul rsi, r12
    rsi = v4802;

    // 0x14258b3ce: add rcx, rsi
    rcx = v4828;

    // 0x14258b3e9: mov r9, qword ptr [rbp - 0x60]
    r9 = v3144;

    // 0x14258b3ed: mov rsi, r9
    rsi = v4855;

    // 0x14258b3f0: xor rsi, rax
    rsi = v4853;

    // 0x14258b3f7: mov rcx, rsi
    rcx = v4866;

    // 0x14258b3fe: mov rdx, rsi
    rdx = v4866;

    // 0x14258b405: shr rdx, cl
    rdx = v4881;

    // 0x14258b415: mov r8, r9
    r8 = v4855;

    // 0x14258b418: xor r8, rdi
    r8 = v4902;

    // 0x14258b41f: mov rcx, r8
    rcx = v4913;

    // 0x14258b426: mov rsi, r8
    rsi = v4913;

    // 0x14258b448: mov r8, r9
    r8 = v4855;

    // 0x14258b44b: mov r10, r9
    r10 = v4855;

    // 0x14258b44e: xor r8, rdi
    r8 = v4964;

    // 0x14258b455: mov rcx, r8
    rcx = v4977;

    // 0x14258b45c: mov r9, r8
    r9 = v4977;

    // 0x14258b494: mov r8, r10
    r8 = v4968;

    // 0x14258b497: xor r8, rsi
    r8 = v5043;

    // 0x14258b49e: mov rcx, r8
    rcx = v5054;

    // 0x14258b4a5: mov r9, r8
    r9 = v5054;

    // 0x14258b4d9: mov r8, r10
    r8 = v4968;

    // 0x14258b4dc: xor r8, rdi
    r8 = v5126;

    // 0x14258b4e3: mov rcx, r8
    rcx = v5137;

    // 0x14258b4ea: mov r9, r8
    r9 = v5137;

    // 0x14258b510: mov r9, rdx
    r9 = v5201;

    // 0x14258b51d: imul rcx, qword ptr [rbp - 0x50]
    rcx = t63;

    // 0x14258b52c: mov r8, rcx
    r8 = v5207;

    // 0x14258b52f: mov r11, rcx
    r11 = v5207;

    // 0x14258b532: xor r8, rdx
    r8 = t64;

    // 0x14258b535: imul r8, rdx
    r8 = t65;

    // 0x14258b539: mov rcx, r8
    rcx = v5224;

    // 0x14258b53c: shr rcx, 0x3c
    rcx = t66;

    // 0x14258b540: mov rdi, r8
    rdi = v5224;

    // 0x14258b543: shr rdi, 0x20
    rdi = t67;

    // 0x14258b547: shr rdi, cl
    rdi = t68;

    // 0x14258b54d: mov r10, r9
    r10 = v5253;

    // 0x14258b554: xor rdi, r8
    rdi = t69;

    // 0x14258b557: imul rdi, rdx
    rdi = t70;

    // 0x14258b565: mov r8, r11
    r8 = v5215;

    // 0x14258b568: xor r8, rsi
    r8 = t71;

    // 0x14258b56b: imul r8, rsi
    r8 = t72;

    // 0x14258b56f: mov rcx, r8
    rcx = v5295;

    // 0x14258b572: shr rcx, 0x3c
    rcx = t73;

    // 0x14258b576: mov rdx, r8
    rdx = v5295;

    // 0x14258b579: shr rdx, 0x20
    rdx = t74;

    // 0x14258b57d: shr rdx, cl
    rdx = t75;

    // 0x14258b580: xor rdx, r8
    rdx = t76;

    // 0x14258b583: imul rdx, rsi
    rdx = t77;

    // 0x14258b587: xor rdi, rdx
    rdi = t78;

    // 0x14258b594: xor rcx, rdi
    rcx = t79;

    // 0x14258b597: mov r14, rcx
    r14 = v5344;

    // 0x14258b5ab: mov r8, r11
    r8 = v5215;

    // 0x14258b5ae: xor r8, rdi
    r8 = t80;

    // 0x14258b5b1: imul r8, rdi
    r8 = t81;

    // 0x14258b5b5: mov rcx, r8
    rcx = v5375;

    // 0x14258b5b8: shr rcx, 0x3c
    rcx = t82;

    // 0x14258b5bc: mov rsi, r8
    rsi = v5375;

    // 0x14258b5bf: shr rsi, 0x20
    rsi = t83;

    // 0x14258b5c3: shr rsi, cl
    rsi = t84;

    // 0x14258b5c6: xor rsi, r8
    rsi = t85;

    // 0x14258b5c9: imul rsi, rdi
    rsi = t86;

    // 0x14258b5cd: xor rsi, rdx
    rsi = t87;

    // 0x14258b5da: mov r8, r11
    r8 = v5215;

    // 0x14258b5e4: xor r8, rdi
    r8 = t88;

    // 0x14258b5e7: imul r8, rdi
    r8 = t89;

    // 0x14258b5eb: mov rcx, r8
    rcx = v5444;

    // 0x14258b5ee: shr rcx, 0x3c
    rcx = t90;

    // 0x14258b5f2: mov r9, r8
    r9 = v5444;

    // 0x14258b5f5: shr r9, 0x20
    r9 = t91;

    // 0x14258b5f9: shr r9, cl
    r9 = t92;

    // 0x14258b606: xor rax, rsi
    rax = t93;

    // 0x14258b610: xor r9, r8
    r9 = t94;

    // 0x14258b613: imul r9, rdi
    r9 = t95;

    // 0x14258b617: xor r9, rdx
    r9 = t96;

    // 0x14258b624: xor rcx, r9
    rcx = t97;

    // 0x14258b627: mov r8, rcx
    r8 = v5513;

    // 0x14258b635: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2904;

    // 0x14258b648: sub rsi, rbx
    rsi = v5548;

    // 0x14258b652: imul rsi, rcx
    rsi = v5550;

    // 0x14258b656: or rax, r14
    rax = t98;

    // 0x14258b659: or rax, r8
    rax = t99;

    // 0x14258b661: sete cl
    rcx = t100;

    // 0x14258b664: and ecx, edi
    rcx = t101;

    // 0x14258b666: mov rax, rcx
    rax = v5594;

    // 0x14258b677: mov r8, r11
    r8 = v5215;

    // 0x14258b67a: xor r8, rdi
    r8 = t102;

    // 0x14258b67d: imul r8, rdi
    r8 = t103;

    // 0x14258b681: mov rcx, r8
    rcx = v5625;

    // 0x14258b684: shr rcx, 0x3c
    rcx = t104;

    // 0x14258b688: mov r9, r8
    r9 = v5625;

    // 0x14258b68b: shr r9, 0x20
    r9 = t105;

    // 0x14258b68f: shr r9, cl
    r9 = t106;

    // 0x14258b692: xor r9, r8
    r9 = t107;

    // 0x14258b695: imul r9, rdi
    r9 = t108;

    // 0x14258b699: xor r9, rdx
    r9 = t109;

    // 0x14258b69c: add rsi, rbx
    rsi = v5571;

    // 0x14258b69f: sub r9, rsi
    r9 = t110;

    // 0x14258b6ac: add rdx, r9
    rdx = t111;

    // 0x14258b6af: imul rdx, rax
    rdx = t112;

    // 0x14258b6b3: add rdx, rsi
    rdx = t113;

    // 0x14258b6c0: mov r11, qword ptr [rbp - 0x38]
    r11 = v3090;

    // 0x14258b6c4: mov rdi, r11
    rdi = v5712;

    // 0x14258b6ce: mov rcx, rdi
    rcx = v5723;

    // 0x14258b6d5: mov rax, rdi
    rax = v5723;

    // 0x14258b6e9: mov r9, r11
    r9 = v5712;

    // 0x14258b6f3: mov rcx, r9
    rcx = v5763;

    // 0x14258b6fa: mov r10, r9
    r10 = v5763;

    // 0x14258b72c: mov r8, r11
    r8 = v5712;

    // 0x14258b736: mov rcx, r8
    rcx = v5841;

    // 0x14258b73d: mov r9, r8
    r9 = v5841;

    // 0x14258b768: mov r9, r11
    r9 = v5712;

    // 0x14258b772: mov rcx, r9
    rcx = v5908;

    // 0x14258b779: mov r10, r9
    r10 = v5908;

    // 0x14258b7b6: sub rsi, rdx
    rsi = t114;

    // 0x14258b7c1: imul rsi, r8
    rsi = v5995;

    // 0x14258b7d9: mov r8, r11
    r8 = v5712;

    // 0x14258b7e3: mov rcx, r8
    rcx = v6047;

    // 0x14258b7ea: mov r11, r8
    r11 = v6047;

    // 0x14258b808: mov rdi, r11
    rdi = v6094;

    // 0x14258b80b: sub rdi, rdx
    rdi = t115;

    // 0x14258b80e: sub rdi, rsi
    rdi = t116;

    // 0x14258b81b: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2792;

    // 0x14258b822: mov r9, r10
    r9 = v6132;

    // 0x14258b825: xor r9, r8
    r9 = t117;

    // 0x14258b828: imul r9, r8
    r9 = t118;

    // 0x14258b82c: mov rcx, r9
    rcx = v6143;

    // 0x14258b82f: shr rcx, 0x3c
    rcx = t119;

    // 0x14258b833: mov r11, r9
    r11 = v6143;

    // 0x14258b836: shr r11, 0x20
    r11 = t120;

    // 0x14258b83a: shr r11, cl
    r11 = t121;

    // 0x14258b847: add rax, rdi
    rax = t122;

    // 0x14258b84a: xor r11, r9
    r11 = t123;

    // 0x14258b84d: imul r11, r8
    r11 = t124;

    // 0x14258b85b: mov r8, r10
    r8 = v6132;

    // 0x14258b85e: mov rbx, r10
    rbx = v6132;

    // 0x14258b861: xor r8, rdi
    r8 = t125;

    // 0x14258b864: imul r8, rdi
    r8 = t126;

    // 0x14258b868: mov rcx, r8
    rcx = v6206;

    // 0x14258b86b: shr rcx, 0x3c
    rcx = t127;

    // 0x14258b86f: mov r9, r8
    r9 = v6206;

    // 0x14258b872: shr r9, 0x20
    r9 = t128;

    // 0x14258b876: shr r9, cl
    r9 = t129;

    // 0x14258b879: xor r9, r8
    r9 = t130;

    // 0x14258b87c: imul r9, rdi
    r9 = t131;

    // 0x14258b880: xor r9, r11
    r9 = t132;

    // 0x14258b88d: xor rdi, r9
    rdi = t133;

    // 0x14258b89a: xor r10, r9
    r10 = t134;

    // 0x14258b89d: imul r10, r9
    r10 = t135;

    // 0x14258b8a1: mov rcx, r10
    rcx = v6271;

    // 0x14258b8a4: shr rcx, 0x3c
    rcx = t136;

    // 0x14258b8a8: mov r8, r10
    r8 = v6271;

    // 0x14258b8ab: shr r8, 0x20
    r8 = t137;

    // 0x14258b8af: shr r8, cl
    r8 = t138;

    // 0x14258b8b2: xor r8, r10
    r8 = t139;

    // 0x14258b8b5: imul r8, r9
    r8 = t140;

    // 0x14258b8b9: xor r8, r11
    r8 = t141;

    // 0x14258b8c6: mov r10, rbx
    r10 = v6197;

    // 0x14258b8c9: xor r10, r9
    r10 = t142;

    // 0x14258b8cc: imul r10, r9
    r10 = t143;

    // 0x14258b8d0: mov rcx, r10
    rcx = v6329;

    // 0x14258b8d3: shr rcx, 0x3c
    rcx = t144;

    // 0x14258b8d7: mov rbx, r10
    rbx = v6329;

    // 0x14258b8da: shr rbx, 0x20
    rbx = t145;

    // 0x14258b8de: shr rbx, cl
    rbx = t146;

    // 0x14258b8eb: xor rcx, r8
    rcx = t147;

    // 0x14258b8ee: or rcx, rdi
    rcx = t148;

    // 0x14258b8f1: xor rbx, r10
    rbx = t149;

    // 0x14258b8f4: imul rbx, r9
    rbx = t150;

    // 0x14258b8f8: xor rbx, r11
    rbx = t151;

    // 0x14258b905: xor rdi, rbx
    rdi = t152;

    // 0x14258b908: mov r8, r12
    r8 = v4132;

    // 0x14258b90b: mov r10, qword ptr [rbp - 0x30]
    r10 = v3847;

    // 0x14258b90f: and r10b, r8b
    r10 = t153;

    // 0x14258b920: lea r8, [rdx + rsi]
    r8 = t154;

    // 0x14258b924: add r8, rax
    r8 = v6436;

    // 0x14258b931: sub r9, r8
    r9 = t155;

    // 0x14258b93f: imul r9, r11
    r9 = v6448;

    // 0x14258b945: or rdi, rcx
    rdi = t156;

    // 0x14258b948: setne bl
    rbx = t157;

    // 0x14258b94b: movzx ecx, r10b
    rcx = t158;

    // 0x14258b94f: and ecx, ebx
    rcx = t159;

    // 0x14258b951: mov rdi, rcx
    rdi = v6494;

    // 0x14258b958: add r8, r9
    r8 = t160;

    // 0x14258b965: sub rcx, r8
    rcx = t161;

    // 0x14258b968: add rdx, qword ptr [rbp - 0xb8]
    rdx = t162;

    // 0x14258b96f: add rdx, rsi
    rdx = t163;

    // 0x14258b972: add rdx, rax
    rdx = v6540;

    // 0x14258b975: add rdx, r9
    rdx = t164;

    // 0x14258b982: add rax, rdx
    rax = t165;

    // 0x14258b985: imul rcx, rdi
    rcx = t166;

    // 0x14258b989: add rax, rcx
    rax = t167;

    // 0x14258b9cb: xor r13, qword ptr [rbp - 0xb0]
    r13 = t168;

    // 0x14258b9dc: mov r12, qword ptr [rbp - 0x28]
    r12 = v3064;

    // 0x14258b9e0: imul rax, r12
    rax = t169;

    // 0x14258b9e4: sub r12, r13
    r12 = t170;

    // 0x14258b9e7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5253;

    // 0x14258b9f8: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4044;

    // 0x14258b9fc: mov rsi, rdi
    rsi = v6692;

    // 0x14258ba02: add r13, rdx
    r13 = v6646;

    // 0x14258ba05: sub rsi, r13
    rsi = t171;

    // 0x14258ba08: imul rsi, qword ptr [rbp - 0x18]
    rsi = v6711;

    // 0x14258ba0d: add r13, rsi
    r13 = t172;

    // 0x14258ba10: add rsi, rdx
    rsi = v6719;

    // 0x14258ba13: sub r12, rsi
    r12 = t173;

    // 0x14258ba16: sub rax, r13
    rax = t174;

    // 0x14258ba19: imul rax, qword ptr [rbp - 0x10]
    rax = t175;

    // 0x14258ba1e: lea r11, [rax + r13]
    r11 = t176;

    // 0x14258ba22: neg r13
    r13 = t177;

    // 0x14258ba25: sub r13, rax
    r13 = t178;

    // 0x14258ba28: sub r12, rax
    r12 = t179;

    // 0x14258ba2b: add r10, r13
    r10 = t180;

    // 0x14258ba2e: imul r10, qword ptr [rbp - 0x78]
    r10 = v6785;

    // 0x14258ba33: add r11, r10
    r11 = t181;

    // 0x14258ba36: sub r12, r10
    r12 = t182;

    // 0x14258ba39: mov rax, r12
    rax = v6805;

    // 0x14258ba44: add r11, rax
    r11 = v6797;

    // 0x14258ba47: mov rdx, rdi
    rdx = v6692;

    // 0x14258ba71: mov rax, rdx
    rax = v6838;

    // 0x14258ba78: mov r14, rdx
    r14 = v6838;

    // 0x14258baba: mov r8, rdx
    r8 = v6838;

    // 0x14258bb0b: sub r13, r10
    r13 = t183;

    // 0x14258bb1b: add r13, r15
    r13 = t184;

    // 0x14258bb27: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6815;

    // 0x14258bb2b: sub r13, rcx
    r13 = v7203;

    // 0x14258bb2e: add r13, rax
    r13 = t185;

    // 0x14258bb31: sub r12, rcx
    r12 = v6805;

    // 0x14258bb34: mov r10, qword ptr [rbp - 0x98]
    r10 = v6456;

    // 0x14258bb3b: imul r13, r10
    r13 = v7236;

    // 0x14258bb3f: add r11, r13
    r11 = t186;

    // 0x14258bb42: sub r12, r13
    r12 = t187;

    // 0x14258bb45: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6494;

    // 0x14258bb49: imul r12, rbx
    r12 = t188;

    // 0x14258bb4d: add r12, r11
    r12 = t189;

    // 0x14258bb54: mov rax, qword ptr [rbp - 0xa8]
    rax = v4496;

    // 0x14258bb5b: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3077;

    // 0x14258bb62: sub rax, rsi
    rax = t190;

    // 0x14258bb65: imul rax, qword ptr [rbp - 0x18]
    rax = v7303;

    // 0x14258bb74: imul rcx, rsi
    rcx = t191;

    // 0x14258bb78: sub rcx, rax
    rcx = t192;

    // 0x14258bb7b: mov r9, qword ptr [rbp - 0x10]
    r9 = v5594;

    // 0x14258bb7f: imul rcx, r9
    rcx = t193;

    // 0x14258bb83: add rcx, rax
    rcx = t194;

    // 0x14258bb86: lea rax, [rcx + rsi]
    rax = t195;

    // 0x14258bb8a: neg rcx
    rcx = t196;

    // 0x14258bb8d: mov rdx, rcx
    rdx = v7345;

    // 0x14258bb90: sub rdx, rsi
    rdx = t197;

    // 0x14258bba4: add rsi, qword ptr [rbp - 0xf8]
    rsi = t198;

    // 0x14258bbab: mov edi, dword ptr [rbp - 0x68]
    rdi = t199;

    // 0x14258bbae: add rdi, rdx
    rdi = t200;

    // 0x14258bbb1: add rsi, rdx
    rsi = t201;

    // 0x14258bbb4: mov r12, qword ptr [rbp - 0x78]
    r12 = v6003;

    // 0x14258bbb8: imul rdi, r12
    rdi = v7383;

    // 0x14258bbbc: add rax, rdi
    rax = t202;

    // 0x14258bbbf: sub rcx, rdi
    rcx = t203;

    // 0x14258bbc2: sub rsi, rdi
    rsi = t204;

    // 0x14258bbc5: mov rdx, rcx
    rdx = v7413;

    // 0x14258bbc8: mov r8, qword ptr [rbp - 0x38]
    r8 = v6076;

    // 0x14258bbd0: sub rsi, rdx
    rsi = v7421;

    // 0x14258bbdd: add rdi, rsi
    rdi = t205;

    // 0x14258bbe0: add rax, rdx
    rax = v7405;

    // 0x14258bbe3: sub rcx, rdx
    rcx = v7413;

    // 0x14258bbe6: imul rdi, r10
    rdi = v7447;

    // 0x14258bbea: add rax, rdi
    rax = t206;

    // 0x14258bbed: sub rcx, rdi
    rcx = t207;

    // 0x14258bbf0: mov rdi, rbx
    rdi = v7274;

    // 0x14258bbf3: imul rcx, rbx
    rcx = t208;

    // 0x14258bbf7: add rcx, rax
    rcx = t209;

    // 0x14258bbfa: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5513;

    // 0x14258bc01: or rdx, qword ptr [rbp - 0xd0]
    rdx = t210;

    // 0x14258bc08: mov bl, byte ptr [rbp - 0x70]
    rbx = t211;

    // 0x14258bc0b: mov al, byte ptr [rbp - 1]
    rax = t212;

    // 0x14258bc0e: or al, bl
    rax = t212;

    // 0x14258bc1a: or rdx, qword ptr [rbp - 0xd8]
    rdx = t213;

    // 0x14258bc21: setne dl
    rdx = t214;

    // 0x14258bc24: or dl, bl
    rdx = t214;

    // 0x14258bc26: and al, dl
    rax = t215;

    // 0x14258bc28: movzx eax, al
    rax = t216;

    // 0x14258bc2b: or rdi, r10
    rdi = t217;

    // 0x14258bc2e: mov r14, rdi
    r14 = v7563;

    // 0x14258bc31: or r14, r8
    r14 = v7570;

    // 0x14258bc34: mov rsi, r14
    rsi = v7572;

    // 0x14258bc37: or rsi, r12
    rsi = t218;

    // 0x14258bc3a: or rax, rsi
    rax = t219;

    // 0x14258bc47: imul rdx, qword ptr [rbp - 0x50]
    rdx = t220;

    // 0x14258bc4c: imul rdx, rax
    rdx = t221;

    // 0x14258bc50: add rdx, qword ptr [rbp - 0xe0]
    rdx = t222;

    // 0x14258bc5b: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v2792;

    // 0x14258bc62: mov r13, rbx
    r13 = v7624;

    // 0x14258bc65: mov rax, qword ptr [rbp - 0x100]
    rax = v3591;

    // 0x14258bc6c: sub r13, rax
    r13 = t223;

    // 0x14258bc6f: or rsi, r15
    rsi = v7581;

    // 0x14258bc72: mov rdx, r9
    rdx = v7329;

    // 0x14258bc75: or rsi, r9
    rsi = t224;

    // 0x14258bc78: imul r13, rsi
    r13 = t225;

    // 0x14258bc7c: add r13, rax
    r13 = t226;

    // 0x14258bc7f: mov r10, qword ptr [rbp - 0x58]
    r10 = v4044;

    // 0x14258bc83: mov rax, r10
    rax = v7666;

    // 0x14258bcab: or r8, rax
    r8 = v7710;

    // 0x14258bcae: mov r11, qword ptr [rbp - 0x88]
    r11 = v3131;

    // 0x14258bcb5: sub r11, r8
    r11 = v7733;

    // 0x14258bcb8: mov r9, r8
    r9 = v7726;

    // 0x14258bcbb: or r15, rdx
    r15 = v7645;

    // 0x14258bcbe: mov rax, r11
    rax = v7735;

    // 0x14258bcc1: imul rax, r15
    rax = t227;

    // 0x14258bcc5: mov r8, rbx
    r8 = v7624;

    // 0x14258bcc8: sub r8, r9
    r8 = v7758;

    // 0x14258bccb: add r9, rax
    r9 = v7754;

    // 0x14258bcce: sub r8, rax
    r8 = t228;

    // 0x14258bcd1: sub r11, rax
    r11 = t229;

    // 0x14258bcd4: imul r8, r12
    r8 = v7776;

    // 0x14258bcd8: add r9, r8
    r9 = t230;

    // 0x14258bcdb: mov rax, r11
    rax = v7784;

    // 0x14258bcde: sub rax, r8
    rax = t231;

    // 0x14258bce1: imul rax, r14
    rax = t232;

    // 0x14258bce5: add rax, r9
    rax = t233;

    // 0x14258bcef: mov rax, qword ptr [rbp - 0x60]
    rax = v3144;

    // 0x14258bcf3: mov r9, qword ptr [rbp - 0x80]
    r9 = v3185;

    // 0x14258bcf7: sub rax, r9
    rax = v7837;

    // 0x14258bcfe: mov r8, qword ptr [rbp - 0x120]
    r8 = v3289;

    // 0x14258bd05: sub r8, r9
    r8 = v7853;

    // 0x14258bd08: sub r8, r15
    r8 = v7855;

    // 0x14258bd0b: imul r8, r12
    r8 = v7863;

    // 0x14258bd0f: add r8, r15
    r8 = v7871;

    // 0x14258bd12: add r9, r8
    r9 = v7875;

    // 0x14258bd15: sub rax, r8
    rax = t234;

    // 0x14258bd18: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6076;

    // 0x14258bd20: add r9, rax
    r9 = v7883;

    // 0x14258bd23: add rax, r8
    rax = v7875;

    // 0x14258bd26: neg rax
    rax = t235;

    // 0x14258bd29: imul rax, rdi
    rax = t236;

    // 0x14258bd2d: add rax, r9
    rax = t237;

    // 0x14258bd34: mov rax, qword ptr [rbp - 0xb0]
    rax = v3157;

    // 0x14258bd3b: sub r10, rax
    r10 = t238;

    // 0x14258bd3e: imul r10, rdi
    r10 = t239;

    // 0x14258bd42: add r10, rax
    r10 = t240;

    // 0x14258bd49: mov rax, qword ptr [rbp - 0x68]
    rax = v3170;

    // 0x14258bd4d: mov rdi, qword ptr [rbp - 0x110]
    rdi = v4029;

    // 0x14258bd54: sub rax, rdi
    rax = t241;

    // 0x14258bd57: imul rax, rsi
    rax = t242;

    // 0x14258bd5b: add rax, rdi
    rax = t243;

    // 0x14258bd6c: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3172;

    // 0x14258bd73: imul rax, rsi
    rax = t244;

    // 0x14258bd77: mov r15, qword ptr [rbp - 0x50]
    r15 = v3103;

    // 0x14258bd7b: sub rsi, r15
    rsi = t245;

    // 0x14258bd7e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5253;

    // 0x14258bd86: add r15, rdi
    r15 = v8028;

    // 0x14258bd89: mov r8, qword ptr [rbp - 0x108]
    r8 = v4069;

    // 0x14258bd90: sub r8, r15
    r8 = t246;

    // 0x14258bd93: imul r8, qword ptr [rbp - 0x18]
    r8 = v8054;

    // 0x14258bd98: add r15, r8
    r15 = t247;

    // 0x14258bd9b: add r8, rdi
    r8 = v8062;

    // 0x14258bd9e: sub rsi, r8
    rsi = t248;

    // 0x14258bda1: sub rax, r15
    rax = t249;

    // 0x14258bda4: imul rax, qword ptr [rbp - 0x10]
    rax = t250;

    // 0x14258bda9: lea rdi, [r15 + rax]
    rdi = t251;

    // 0x14258bdad: neg r15
    r15 = t252;

    // 0x14258bdb0: sub r15, rax
    r15 = t253;

    // 0x14258bdb3: sub rsi, rax
    rsi = t254;

    // 0x14258bdb6: mov r11, rbx
    r11 = v7624;

    // 0x14258bdb9: add r11, r15
    r11 = t255;

    // 0x14258bdbc: imul r11, r12
    r11 = v8130;

    // 0x14258bdc0: add rdi, r11
    rdi = t256;

    // 0x14258bdc3: sub rsi, r11
    rsi = t257;

    // 0x14258bdc6: mov r14, rsi
    r14 = v8150;

    // 0x14258bdcd: add rdi, r14
    rdi = v8142;

    // 0x14258bdd6: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4496;

    // 0x14258bdea: mov r8, rdx
    r8 = v8174;

    // 0x14258be1a: mov r9, qword ptr [rbp - 0x30]
    r9 = v6578;

    // 0x14258be1e: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2673;

    // 0x14258be29: mov r9, qword ptr [rbp - 0x28]
    r9 = v7280;

    // 0x14258be37: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7605;

    // 0x14258be48: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7818;

    // 0x14258be57: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7933;

    // 0x14258be63: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7966;

    // 0x14258be6f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8001;

    // 0x14258bea5: mov rdx, r15
    rdx = v8112;

    // 0x14258bea8: sub rdx, r11
    rdx = t258;

    // 0x14258beab: add rdx, rax
    rdx = t259;

    // 0x14258beb2: sub rdx, r14
    rdx = v8450;

    // 0x14258beb5: add rdx, rcx
    rdx = t260;

    // 0x14258beb8: sub rsi, r14
    rsi = v8150;

    // 0x14258bebb: mov r10, qword ptr [rbp - 0x98]
    r10 = v6456;

    // 0x14258bec2: imul rdx, r10
    rdx = v8473;

    // 0x14258bec6: add rdi, rdx
    rdi = t261;

    // 0x14258bec9: sub rsi, rdx
    rsi = t262;

    // 0x14258becc: mov r11, qword ptr [rbp - 0x48]
    r11 = v6494;

    // 0x14258bed0: imul rsi, r11
    rsi = t263;

    // 0x14258bed4: add rsi, rdi
    rsi = t264;

    // 0x14258bee9: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6094;

    // 0x14258befa: mov rdx, rcx
    rdx = v8548;

    // 0x14258bf0a: imul rax, r11
    rax = t265;

    // 0x14258bf0e: add rcx, rax
    rcx = t266;

    // 0x14258bf23: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5253;

    // 0x14258bf43: add rcx, rdx
    rcx = v8605;

    // 0x14258bf46: imul rcx, qword ptr [rbp - 0x18]
    rcx = v8607;

    // 0x14258bf5b: imul rsi, qword ptr [rbp - 0x10]
    rsi = t267;

    // 0x14258bf60: sub rdx, rsi
    rdx = t268;

    // 0x14258bf6d: add rdi, rdx
    rdi = t269;

    // 0x14258bf70: imul rdi, qword ptr [rbp - 0x78]
    rdi = v8651;

    // 0x14258bf75: sub rdx, rdi
    rdx = t270;

    // 0x14258bf82: add r8, rdx
    r8 = t271;

    // 0x14258bf8a: sub rdx, r8
    rdx = v8663;

    // 0x14258bf97: add r9, rdx
    r9 = t272;

    // 0x14258bf9a: imul r9, r10
    r9 = v8695;

    // 0x14258bf9e: sub rdx, r9
    rdx = t273;

    // 0x14258bfab: add r10, rdx
    r10 = t274;

    // 0x14258bfae: imul r10, r11
    r10 = t275;

    // 0x14258bfb2: add rax, qword ptr [rbp - 0x90]
    rax = v3118;

    // 0x14258bfbc: add rax, rsi
    rax = t276;

    // 0x14258bfbf: add rax, rdi
    rax = t277;

    // 0x14258bfc2: add rax, r8
    rax = v8753;

    // 0x14258bfc5: add rax, r9
    rax = t278;

    // 0x14258bfc8: add rax, r10
    rax = t279;

    // 0x14258bfd5: add rcx, rax
    rcx = t280;

    // 0x14258bfd8: add rcx, qword ptr [rbp - 0x30]
    rcx = t281;

    // 0x14258bfe3: pop rbp
    rbp = v2057;

    // 0x14044fd1c: mov rsp, r12
    rsp = v8270;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8283;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7497;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8307;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7658;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8331;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8344;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8357;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8370;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8517;

    // 0x14038d2f8: pop rax
    rax = v8861;

    // 0x14038d313: pop rax
    rax = v9129;

    // 0x14038d3d5: pop rbx
    rbx = v8879;

    // 0x14038d3d6: pop rax
    rax = v9176;

    // 0x14017b895: mov rax, qword ptr [r12 + 0xb8]
    rax = v9238;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9554;

    // 0x14038efcd: mov rsp, r12
    rsp = v9521;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t282;
    zmm0 = t283;
    zmm0 = t284;
    zmm0 = t285;
    zmm0 = t286;
    zmm0 = t287;
    zmm0 = t288;
    zmm0 = t289;
    zmm0 = t290;
    zmm0 = t291;

    // 0x14038f004: mov r12, rsp
    r12 = v9594;

    // 0x141407120: mov rbp, rsp
    rbp = v10588;

    // 0x141407127: mov r8, qword ptr [r12]
    r8 = v8829;

    // 0x14140712f: mov r10, qword ptr [r12 + 0x28]
    r10 = v8835;

    // 0x141407134: mov rcx, qword ptr [r12 + 0x48]
    rcx = v8841;

    // 0x14140713d: mov rax, qword ptr [r12 + 0x80]
    rax = v8849;

    // 0x141407159: mov rdx, qword ptr [r12 + 0xe0]
    rdx = v8859;

    // 0x141407165: mov r14, qword ptr [r12 + 0x148]
    r14 = v9251;

    // 0x14140716d: mov r13, qword ptr [r12 + 0x150]
    r13 = v8881;

    // 0x141407175: mov r11, qword ptr [r12 + 0x168]
    r11 = v8885;

    // 0x141407195: lea rax, [r10 + 0x20]
    rax = t292;

    // 0x1414071a0: cmove rax, rcx
    rax = t293;

    // 0x1414071b2: sete dl
    rdx = t294;

    // 0x1414071bc: or bl, dl
    rbx = t295;

    // 0x1414071c8: xor r8, r15
    r8 = t296;

    // 0x1414071cd: cmovne r15, rcx
    r15 = t297;

    // 0x1414071df: cmovne rcx, rax
    rcx = t298;

    // 0x1414071f2: cmovne rax, rdx
    rax = t299;

    // 0x1414071fd: cmovne rcx, rdx
    rcx = t300;

    // 0x141407201: mov rdi, r10
    rdi = v10623;

    // 0x141407204: cmove r14, r10
    r14 = t301;

    // 0x14140720b: cmove r13, r8
    r13 = t302;

    // 0x141407212: cmovne r10, r11
    r10 = t303;

    // 0x141407220: mov rcx, rax
    rcx = v10825;

    // 0x141407228: cmovne r8, rdi
    r8 = t304;

    // 0x14140722c: cmovne rdx, qword ptr [rbp - 0x20]
    rdx = t305;

    // 0x141407231: cmovne r11, qword ptr [rbp - 0x28]
    r11 = t306;

    // 0x141407236: cmovne rcx, qword ptr [rbp - 0x30]
    rcx = t307;

    // 0x141407241: cmovne rax, qword ptr [rbp - 0x18]
    rax = t308;

    // 0x141407250: cmovne rbx, rdi
    rbx = t309;

    // 0x1414072a8: mov rax, qword ptr [rbp - 0x10]
    rax = v10798;

    // 0x1414072b0: pop rbp
    rbp = v8871;

    // 0x14040cf83: mov rsp, r12
    rsp = v10569;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v10873;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v10851;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x600000000400;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v10853;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v10855;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v10857;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v10792;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v8863;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v8865;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v8871;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v10823;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v10827;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v10831;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11059;

    // 0x14014ff7b: mov rax, rcx
    rax = v11053;

    // 0x14014ff88: mov r10, rsi
    r10 = v11187;

    // 0x14014ff8b: imul r10, r8
    r10 = t310;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11195;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t311;

    // 0x14014ff96: mov rcx, r10
    rcx = v11195;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t312;

    // 0x14014ff9d: shr rbx, cl
    rbx = t313;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11109;

    // 0x14014ffa3: xor rbx, r10
    rbx = t314;

    // 0x14014ffa6: imul rbx, r8
    rbx = t315;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t316;

    // 0x14014ffad: shl rax, 0x30
    rax = t317;

    // 0x14014ffb1: or rax, r9
    rax = t318;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t319;

    // 0x14014ffc9: neg rcx
    rcx = t320;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t321;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t322;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t323;

    // 0x14014fff8: imul rdx, rbx
    rdx = t324;

    // 0x140150003: sub r9, rdx
    r9 = t325;

    // 0x140150006: mov rdx, rax
    rdx = v11251;

    // 0x140150009: call r9
    rsp = 0x7fff001fef38;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t326;
    *(uint8_t*)0x7fff001fee4e = t327;
    *(uint8_t*)0x7fff001fee4d = t328;
    *(uint8_t*)0x7fff001fee4c = t329;
    *(uint8_t*)0x7fff001fee4b = t330;
    *(uint8_t*)0x7fff001fee4a = t331;
    *(uint8_t*)0x7fff001fee49 = t332;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t333;
    *(uint8_t*)0x7fff001fee76 = t334;
    *(uint8_t*)0x7fff001fee75 = t335;
    *(uint8_t*)0x7fff001fee74 = t336;
    *(uint8_t*)0x7fff001fee73 = t337;
    *(uint8_t*)0x7fff001fee72 = t338;
    *(uint8_t*)0x7fff001fee71 = t339;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t340;
    *(uint8_t*)0x7fff001fee96 = t341;
    *(uint8_t*)0x7fff001fee95 = t342;
    *(uint8_t*)0x7fff001fee94 = t343;
    *(uint8_t*)0x7fff001fee93 = t344;
    *(uint8_t*)0x7fff001fee92 = t345;
    *(uint8_t*)0x7fff001fee91 = t346;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t347;
    *(uint8_t*)0x7fff001feece = t348;
    *(uint8_t*)0x7fff001feecd = t349;
    *(uint8_t*)0x7fff001feecc = t350;
    *(uint8_t*)0x7fff001feecb = t351;
    *(uint8_t*)0x7fff001feeca = t352;
    *(uint8_t*)0x7fff001feec9 = t353;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t354;
    *(uint8_t*)0x7fff001fee26 = t355;
    *(uint8_t*)0x7fff001fee25 = t356;
    *(uint8_t*)0x7fff001fee24 = t357;
    *(uint8_t*)0x7fff001fee23 = t358;
    *(uint8_t*)0x7fff001fee22 = t359;
    *(uint8_t*)0x7fff001fee21 = t360;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t361;
    *(uint8_t*)0x7fff001fef2e = t362;
    *(uint8_t*)0x7fff001fef2d = t363;
    *(uint8_t*)0x7fff001fef2c = t364;
    *(uint8_t*)0x7fff001fef2b = t365;
    *(uint8_t*)0x7fff001fef2a = t366;
    *(uint8_t*)0x7fff001fef29 = t367;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t368;
    *(uint8_t*)0x7fff001fef3e = t369;
    *(uint8_t*)0x7fff001fef3d = t370;
    *(uint8_t*)0x7fff001fef3c = t371;
    *(uint8_t*)0x7fff001fef3b = t372;
    *(uint8_t*)0x7fff001fef3a = t373;
    *(uint8_t*)0x7fff001fef39 = t374;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t375;
    *(uint8_t*)0x7fff001fef46 = t376;
    *(uint8_t*)0x7fff001fef45 = t377;
    *(uint8_t*)0x7fff001fef44 = t378;
    *(uint8_t*)0x7fff001fef43 = t379;
    *(uint8_t*)0x7fff001fef42 = t380;
    *(uint8_t*)0x7fff001fef41 = t381;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t382;
    *(uint8_t*)0x7fff001fef66 = t383;
    *(uint8_t*)0x7fff001fef65 = t384;
    *(uint8_t*)0x7fff001fef64 = t385;
    *(uint8_t*)0x7fff001fef63 = t386;
    *(uint8_t*)0x7fff001fef62 = t387;
    *(uint8_t*)0x7fff001fef61 = t388;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t389;
    *(uint8_t*)0x7fff001fef96 = t390;
    *(uint8_t*)0x7fff001fef95 = t391;
    *(uint8_t*)0x7fff001fef94 = t392;
    *(uint8_t*)0x7fff001fef93 = t393;
    *(uint8_t*)0x7fff001fef92 = t394;
    *(uint8_t*)0x7fff001fef91 = t395;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t396;
    *(uint8_t*)0x7fff001fef9e = t397;
    *(uint8_t*)0x7fff001fef9d = t398;
    *(uint8_t*)0x7fff001fef9c = t399;
    *(uint8_t*)0x7fff001fef9b = t400;
    *(uint8_t*)0x7fff001fef9a = t401;
    *(uint8_t*)0x7fff001fef99 = t402;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t403;
    *(uint8_t*)0x7fff001fefb6 = t404;
    *(uint8_t*)0x7fff001fefb5 = t405;
    *(uint8_t*)0x7fff001fefb4 = t406;
    *(uint8_t*)0x7fff001fefb3 = t407;
    *(uint8_t*)0x7fff001fefb2 = t408;
    *(uint8_t*)0x7fff001fefb1 = t409;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14042a56c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429df665: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429df676: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14258ad2e: push rbp
    *(uint8_t*)0x7fff001fee37 = t382;
    *(uint8_t*)0x7fff001fee36 = t383;
    *(uint8_t*)0x7fff001fee35 = t384;
    *(uint8_t*)0x7fff001fee34 = t385;
    *(uint8_t*)0x7fff001fee33 = t386;
    *(uint8_t*)0x7fff001fee32 = t387;
    *(uint8_t*)0x7fff001fee31 = t388;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14258ad41: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t410;
    *(uint8_t*)0x7fff001fed96 = t411;
    *(uint8_t*)0x7fff001fed95 = t412;
    *(uint8_t*)0x7fff001fed94 = t413;
    *(uint8_t*)0x7fff001fed93 = t414;
    *(uint8_t*)0x7fff001fed92 = t415;
    *(uint8_t*)0x7fff001fed91 = t416;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x14258ad5d: cmp rax, 0x20
    *(bytes<0>*)<sym> = t417;

    // 0x14258ad61: adc ecx, 0
    *(bytes<0>*)<sym> = t418;

    // 0x14258ad7d: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6eec8f0ef4c00f73;

    // 0x14258ad90: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x6eec8f0ef4c00f74;

    // 0x14258ada4: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x8820f9e91acc4e2c;

    // 0x14258adab: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2904;

    // 0x14258adb9: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x8820f9e91acc4e2b;

    // 0x14258addf: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x24131d54e8004bec;

    // 0x14258ae24: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x14258ae2f: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x6d;
    *(uint8_t*)0x7fff001fed7e = 0x3a;
    *(uint8_t*)0x7fff001fed7d = 0xb3;
    *(uint8_t*)0x7fff001fed7c = 0x1c;
    *(uint8_t*)0x7fff001fed7b = 0xe6;
    *(uint8_t*)0x7fff001fed7a = 0x4b;
    *(uint8_t*)0x7fff001fed79 = 0xf3;
    *(uint64_t*)0x7fff001fed78 = v3051;

    // 0x14258ae3b: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t419;
    *(uint8_t*)0x7fff001fee0e = t420;
    *(uint8_t*)0x7fff001fee0d = t421;
    *(uint8_t*)0x7fff001fee0c = t422;
    *(uint8_t*)0x7fff001fee0b = t423;
    *(uint8_t*)0x7fff001fee0a = t424;
    *(uint8_t*)0x7fff001fee09 = t425;
    *(uint64_t*)0x7fff001fee08 = v3064;

    // 0x14258ae44: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t426;
    *(uint8_t*)0x7fff001fed1e = t427;
    *(uint8_t*)0x7fff001fed1d = t428;
    *(uint8_t*)0x7fff001fed1c = t429;
    *(uint8_t*)0x7fff001fed1b = t430;
    *(uint8_t*)0x7fff001fed1a = t431;
    *(uint8_t*)0x7fff001fed19 = t432;
    *(uint64_t*)0x7fff001fed18 = v3077;

    // 0x14258ae50: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3090;

    // 0x14258ae59: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t433;
    *(uint8_t*)0x7fff001fede6 = t434;
    *(uint8_t*)0x7fff001fede5 = t435;
    *(uint8_t*)0x7fff001fede4 = t436;
    *(uint8_t*)0x7fff001fede3 = t437;
    *(uint8_t*)0x7fff001fede2 = t438;
    *(uint8_t*)0x7fff001fede1 = t439;
    *(uint64_t*)0x7fff001fede0 = v3103;

    // 0x14258ae6d: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3118;

    // 0x14258ae7c: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t440;
    *(uint8_t*)0x7fff001fedae = t441;
    *(uint8_t*)0x7fff001fedad = t442;
    *(uint8_t*)0x7fff001fedac = t443;
    *(uint8_t*)0x7fff001fedab = t444;
    *(uint8_t*)0x7fff001fedaa = t445;
    *(uint8_t*)0x7fff001feda9 = t446;
    *(uint64_t*)0x7fff001feda8 = v3131;

    // 0x14258ae8b: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3144;

    // 0x14258ae97: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t447;
    *(uint8_t*)0x7fff001fed86 = t448;
    *(uint8_t*)0x7fff001fed85 = t449;
    *(uint8_t*)0x7fff001fed84 = t450;
    *(uint8_t*)0x7fff001fed83 = t451;
    *(uint8_t*)0x7fff001fed82 = t452;
    *(uint8_t*)0x7fff001fed81 = t453;
    *(uint64_t*)0x7fff001fed80 = v3157;

    // 0x14258aeae: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t454;
    *(uint8_t*)0x7fff001fed0e = t455;
    *(uint8_t*)0x7fff001fed0d = t456;
    *(uint8_t*)0x7fff001fed0c = t457;
    *(uint8_t*)0x7fff001fed0b = t458;
    *(uint8_t*)0x7fff001fed0a = t459;
    *(uint8_t*)0x7fff001fed09 = t460;
    *(uint64_t*)0x7fff001fed08 = v3172;

    // 0x14258aef3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3200;

    // 0x14258af17: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t461;
    *(uint8_t*)0x7fff001fed16 = t462;
    *(uint8_t*)0x7fff001fed15 = t463;
    *(uint8_t*)0x7fff001fed14 = t464;
    *(uint8_t*)0x7fff001fed13 = t465;
    *(uint8_t*)0x7fff001fed12 = t466;
    *(uint8_t*)0x7fff001fed11 = t467;
    *(uint64_t*)0x7fff001fed10 = v3289;

    // 0x14258af28: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001fee17 = t461;
    *(uint8_t*)0x7fff001fee16 = t462;
    *(uint8_t*)0x7fff001fee15 = t463;
    *(uint8_t*)0x7fff001fee14 = t464;
    *(uint8_t*)0x7fff001fee13 = t465;
    *(uint8_t*)0x7fff001fee12 = t466;
    *(uint8_t*)0x7fff001fee11 = t467;
    *(uint64_t*)0x7fff001fee10 = v3289;

    // 0x14258af3f: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t468;
    *(uint8_t*)0x7fff001fedf6 = t469;
    *(uint8_t*)0x7fff001fedf5 = t470;
    *(uint8_t*)0x7fff001fedf4 = t471;
    *(uint8_t*)0x7fff001fedf3 = t472;
    *(uint8_t*)0x7fff001fedf2 = t473;
    *(uint8_t*)0x7fff001fedf1 = t474;
    *(uint64_t*)0x7fff001fedf0 = v3332;

    // 0x14258af7a: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v2885;

    // 0x14258af8e: mov edi, r10d
    *(bytes<0>*)<sym> = t475;

    // 0x14258af94: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t476;
    *(uint8_t*)0x7fff001fedce = t477;
    *(uint8_t*)0x7fff001fedcd = t478;
    *(uint8_t*)0x7fff001fedcc = t479;
    *(uint8_t*)0x7fff001fedcb = t480;
    *(uint8_t*)0x7fff001fedca = t481;
    *(uint8_t*)0x7fff001fedc9 = t482;
    *(uint64_t*)0x7fff001fedc8 = v3170;

    // 0x14258af98: sub edi, esi
    *(bytes<0>*)<sym> = t483;

    // 0x14258af9a: add edi, 0xddfb6189
    *(bytes<0>*)<sym> = t484;

    // 0x14258afa4: add esi, edi
    *(bytes<0>*)<sym> = t485;

    // 0x14258afa6: add esi, 0x22049e77
    *(bytes<0>*)<sym> = t486;

    // 0x14258afbe: mov dword ptr [rax + rdi], esi
    *(uint8_t*)0x7fff001fee13 = t487;
    *(uint8_t*)0x7fff001fee12 = t488;
    *(uint8_t*)0x7fff001fee11 = t489;
    *(uint32_t*)0x7fff001fee10 = v3495;

    // 0x14258afc1: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v3185;

    // 0x14258afe7: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258b030: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t490;
    *(uint8_t*)0x7fff001fed3e = t491;
    *(uint8_t*)0x7fff001fed3d = t492;
    *(uint8_t*)0x7fff001fed3c = t493;
    *(uint8_t*)0x7fff001fed3b = t494;
    *(uint8_t*)0x7fff001fed3a = t495;
    *(uint8_t*)0x7fff001fed39 = t496;
    *(uint64_t*)0x7fff001fed38 = v2990;

    // 0x14258b08e: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x43;
    *(uint8_t*)0x7fff001fed36 = 0xf7;
    *(uint8_t*)0x7fff001fed35 = 0xb5;
    *(uint8_t*)0x7fff001fed34 = 0x79;
    *(uint8_t*)0x7fff001fed33 = 0xa2;
    *(uint8_t*)0x7fff001fed32 = 0x67;
    *(uint8_t*)0x7fff001fed31 = 0x94;
    *(uint64_t*)0x7fff001fed30 = v3591;

    // 0x14258b0cb: shr r12d, 0x1f
    *(bytes<0>*)<sym> = t497;

    // 0x14258b0d3: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t498;
    *(uint8_t*)0x7fff001fee06 = t499;
    *(uint8_t*)0x7fff001fee05 = t500;
    *(uint8_t*)0x7fff001fee04 = t501;
    *(uint8_t*)0x7fff001fee03 = t502;
    *(uint8_t*)0x7fff001fee02 = t503;
    *(uint8_t*)0x7fff001fee01 = t504;
    *(uint64_t*)0x7fff001fee00 = v3847;

    // 0x14258b11c: cmp edi, esi
    *(bytes<0>*)<sym> = 0x88;

    // 0x14258b137: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258b13e: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t505;
    *(uint8_t*)0x7fff001fed26 = t506;
    *(uint8_t*)0x7fff001fed25 = t507;
    *(uint8_t*)0x7fff001fed24 = t508;
    *(uint8_t*)0x7fff001fed23 = t487;
    *(uint8_t*)0x7fff001fed22 = t488;
    *(uint8_t*)0x7fff001fed21 = t489;
    *(uint64_t*)0x7fff001fed20 = v4029;

    // 0x14258b153: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4044;

    // 0x14258b1c0: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4069;

    // 0x14258b1d1: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x1bb53c;

    // 0x14258b1ef: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x21f588;

    // 0x14258b20a: mov qword ptr [rax + r8], rdi
    *(uint8_t*)0x8f = 0x4c;
    *(uint8_t*)0x8e = 0xff;
    *(uint8_t*)0x8d = 0xd0;
    *(uint8_t*)0x8c = 0xfa;
    *(uint8_t*)0x8b = 0xc4;
    *(uint8_t*)0x8a = 0x1b;
    *(uint8_t*)0x89 = 0xb5;
    *(uint64_t*)0x88 = v4265;

    // 0x14258b255: cmp ecx, 0x30
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258b26b: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258b2a1: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4496;

    // 0x14258b3db: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8d;
    *(uint64_t*)0x7fff001ff008 = v4832;

    // 0x14258b50a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3905b04bb394532d;

    // 0x14258b550: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v5253;

    // 0x14258b59a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t509;
    *(uint8_t*)0x7fff001fed5e = t510;
    *(uint8_t*)0x7fff001fed5d = t511;
    *(uint8_t*)0x7fff001fed5c = t512;
    *(uint8_t*)0x7fff001fed5b = t513;
    *(uint8_t*)0x7fff001fed5a = t514;
    *(uint8_t*)0x7fff001fed59 = t515;
    *(uint64_t*)0x7fff001fed58 = v5344;

    // 0x14258b5dd: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t516;
    *(uint8_t*)0x7fff001fed56 = t517;
    *(uint8_t*)0x7fff001fed55 = t518;
    *(uint8_t*)0x7fff001fed54 = t519;
    *(uint8_t*)0x7fff001fed53 = t520;
    *(uint8_t*)0x7fff001fed52 = t521;
    *(uint8_t*)0x7fff001fed51 = t522;
    *(uint64_t*)0x7fff001fed50 = v5215;

    // 0x14258b609: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t523;
    *(uint8_t*)0x7fff001fed66 = t524;
    *(uint8_t*)0x7fff001fed65 = t525;
    *(uint8_t*)0x7fff001fed64 = t526;
    *(uint8_t*)0x7fff001fed63 = t527;
    *(uint8_t*)0x7fff001fed62 = t528;
    *(uint8_t*)0x7fff001fed61 = t529;
    *(uint64_t*)0x7fff001fed60 = v5475;

    // 0x14258b62a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t530;
    *(uint8_t*)0x7fff001fed6e = t531;
    *(uint8_t*)0x7fff001fed6d = t532;
    *(uint8_t*)0x7fff001fed6c = t533;
    *(uint8_t*)0x7fff001fed6b = t534;
    *(uint8_t*)0x7fff001fed6a = t535;
    *(uint8_t*)0x7fff001fed69 = t536;
    *(uint64_t*)0x7fff001fed68 = v5513;

    // 0x14258b64e: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5558;

    // 0x14258b664: and ecx, edi
    *(bytes<0>*)<sym> = t537;

    // 0x14258b669: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t538;
    *(uint8_t*)0x7fff001fee26 = t539;
    *(uint8_t*)0x7fff001fee25 = t540;
    *(uint8_t*)0x7fff001fee24 = t541;
    *(uint8_t*)0x7fff001fee23 = t542;
    *(uint8_t*)0x7fff001fee22 = t543;
    *(uint8_t*)0x7fff001fee21 = t544;
    *(uint64_t*)0x7fff001fee20 = v5594;

    // 0x14258b7bd: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6003;

    // 0x14258b801: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x99;
    *(uint8_t*)0x7fff001fed4e = 0x4b;
    *(uint8_t*)0x7fff001fed4d = 0x99;
    *(uint8_t*)0x7fff001fed4c = 0x5c;
    *(uint8_t*)0x7fff001fed4b = 0x50;
    *(uint8_t*)0x7fff001fed4a = 0x81;
    *(uint8_t*)0x7fff001fed49 = 0xec;
    *(uint64_t*)0x7fff001fed48 = v6094;

    // 0x14258b919: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v6076;

    // 0x14258b938: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v6456;

    // 0x14258b94b: movzx ecx, r10b
    *(bytes<0>*)<sym> = t545;
    *(bytes<0>*)<sym> = t546;

    // 0x14258b94f: and ecx, ebx
    *(bytes<0>*)<sym> = t547;

    // 0x14258b954: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t548;
    *(uint8_t*)0x7fff001fedee = t549;
    *(uint8_t*)0x7fff001feded = t550;
    *(uint8_t*)0x7fff001fedec = t551;
    *(uint8_t*)0x7fff001fedeb = t552;
    *(uint8_t*)0x7fff001fedea = t553;
    *(uint8_t*)0x7fff001fede9 = t554;
    *(uint64_t*)0x7fff001fede8 = v6494;

    // 0x14258b98c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t555;
    *(uint8_t*)0x7fff001fee06 = t556;
    *(uint8_t*)0x7fff001fee05 = t557;
    *(uint8_t*)0x7fff001fee04 = t558;
    *(uint8_t*)0x7fff001fee03 = t559;
    *(uint8_t*)0x7fff001fee02 = t560;
    *(uint8_t*)0x7fff001fee01 = t561;
    *(uint64_t*)0x7fff001fee00 = v6578;

    // 0x14258b99a: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0xd9;
    *(uint8_t*)0x7fff001fed76 = 0x3;
    *(uint8_t*)0x7fff001fed75 = 0x4c;
    *(uint8_t*)0x7fff001fed74 = 0x56;
    *(uint8_t*)0x7fff001fed73 = 0x38;
    *(uint8_t*)0x7fff001fed72 = 0xfb;
    *(uint8_t*)0x7fff001fed71 = 0xab;
    *(uint64_t*)0x7fff001fed70 = v2840;

    // 0x14258ba40: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6815;

    // 0x14258ba88: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258ba90: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258bacd: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258bade: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258baed: test r14d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258bafb: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258bb50: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t562;
    *(uint8_t*)0x7fff001fee0e = t563;
    *(uint8_t*)0x7fff001fee0d = t564;
    *(uint8_t*)0x7fff001fee0c = t565;
    *(uint8_t*)0x7fff001fee0b = t566;
    *(uint8_t*)0x7fff001fee0a = t567;
    *(uint8_t*)0x7fff001fee09 = t568;
    *(uint64_t*)0x7fff001fee08 = v7280;

    // 0x14258bbab: mov edi, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t475;

    // 0x14258bc28: movzx eax, al
    *(bytes<0>*)<sym> = t569;
    *(bytes<0>*)<sym> = t570;

    // 0x14258bc57: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t571;
    *(uint8_t*)0x7fff001fedc6 = t572;
    *(uint8_t*)0x7fff001fedc5 = t573;
    *(uint8_t*)0x7fff001fedc4 = t574;
    *(uint8_t*)0x7fff001fedc3 = t575;
    *(uint8_t*)0x7fff001fedc2 = t576;
    *(uint8_t*)0x7fff001fedc1 = t577;
    *(uint64_t*)0x7fff001fedc0 = v7605;

    // 0x14258bce8: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t578;
    *(uint8_t*)0x7fff001fedae = t579;
    *(uint8_t*)0x7fff001fedad = t580;
    *(uint8_t*)0x7fff001fedac = t581;
    *(uint8_t*)0x7fff001fedab = t582;
    *(uint8_t*)0x7fff001fedaa = t583;
    *(uint8_t*)0x7fff001feda9 = t584;
    *(uint64_t*)0x7fff001feda8 = v7818;

    // 0x14258bd30: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t585;
    *(uint8_t*)0x7fff001fedd6 = t586;
    *(uint8_t*)0x7fff001fedd5 = t587;
    *(uint8_t*)0x7fff001fedd4 = t588;
    *(uint8_t*)0x7fff001fedd3 = t589;
    *(uint8_t*)0x7fff001fedd2 = t590;
    *(uint8_t*)0x7fff001fedd1 = t591;
    *(uint64_t*)0x7fff001fedd0 = v7933;

    // 0x14258bd45: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t592;
    *(uint8_t*)0x7fff001fedde = t593;
    *(uint8_t*)0x7fff001feddd = t594;
    *(uint8_t*)0x7fff001feddc = t595;
    *(uint8_t*)0x7fff001feddb = t596;
    *(uint8_t*)0x7fff001fedda = t597;
    *(uint8_t*)0x7fff001fedd9 = t598;
    *(uint64_t*)0x7fff001fedd8 = v7966;

    // 0x14258bd5e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t599;
    *(uint8_t*)0x7fff001fedce = t600;
    *(uint8_t*)0x7fff001fedcd = t601;
    *(uint8_t*)0x7fff001fedcc = t602;
    *(uint8_t*)0x7fff001fedcb = t603;
    *(uint8_t*)0x7fff001fedca = t604;
    *(uint8_t*)0x7fff001fedc9 = t605;
    *(uint64_t*)0x7fff001fedc8 = v8001;

    // 0x14258bdf3: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258be17: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258be25: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t606;
    *(uint8_t*)0x7fff001fee46 = t607;
    *(uint8_t*)0x7fff001fee45 = t608;
    *(uint8_t*)0x7fff001fee44 = t609;
    *(uint8_t*)0x7fff001fee43 = t610;
    *(uint8_t*)0x7fff001fee42 = t611;
    *(uint8_t*)0x7fff001fee41 = t612;
    *(uint64_t*)0x7fff001fee40 = v8268;

    // 0x14258be2d: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t613;
    *(uint8_t*)0x7fff001fee4e = t614;
    *(uint8_t*)0x7fff001fee4d = t615;
    *(uint8_t*)0x7fff001fee4c = t616;
    *(uint8_t*)0x7fff001fee4b = t617;
    *(uint8_t*)0x7fff001fee4a = t618;
    *(uint8_t*)0x7fff001fee49 = t619;
    *(uint64_t*)0x7fff001fee48 = v8283;

    // 0x14258be32: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t620;
    *(uint8_t*)0x7fff001fee76 = t621;
    *(uint8_t*)0x7fff001fee75 = t622;
    *(uint8_t*)0x7fff001fee74 = t623;
    *(uint8_t*)0x7fff001fee73 = t624;
    *(uint8_t*)0x7fff001fee72 = t625;
    *(uint8_t*)0x7fff001fee71 = t626;
    *(uint64_t*)0x7fff001fee70 = v7497;

    // 0x14258be3b: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t627;
    *(uint8_t*)0x7fff001fee96 = t628;
    *(uint8_t*)0x7fff001fee95 = t629;
    *(uint8_t*)0x7fff001fee94 = t630;
    *(uint8_t*)0x7fff001fee93 = t631;
    *(uint8_t*)0x7fff001fee92 = t632;
    *(uint8_t*)0x7fff001fee91 = t633;
    *(uint64_t*)0x7fff001fee90 = v8307;

    // 0x14258be40: mov qword ptr [r12 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t634;
    *(uint8_t*)0x7fff001feece = t635;
    *(uint8_t*)0x7fff001feecd = t636;
    *(uint8_t*)0x7fff001feecc = t637;
    *(uint8_t*)0x7fff001feecb = t638;
    *(uint8_t*)0x7fff001feeca = t639;
    *(uint8_t*)0x7fff001feec9 = t640;
    *(uint64_t*)0x7fff001feec8 = v7658;

    // 0x14258be4f: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t641;
    *(uint8_t*)0x7fff001fef2e = t642;
    *(uint8_t*)0x7fff001fef2d = t643;
    *(uint8_t*)0x7fff001fef2c = t644;
    *(uint8_t*)0x7fff001fef2b = t645;
    *(uint8_t*)0x7fff001fef2a = t646;
    *(uint8_t*)0x7fff001fef29 = t647;
    *(uint64_t*)0x7fff001fef28 = v8331;

    // 0x14258be5b: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t648;
    *(uint8_t*)0x7fff001fef36 = t649;
    *(uint8_t*)0x7fff001fef35 = t650;
    *(uint8_t*)0x7fff001fef34 = t651;
    *(uint8_t*)0x7fff001fef33 = t652;
    *(uint8_t*)0x7fff001fef32 = t653;
    *(uint8_t*)0x7fff001fef31 = t654;
    *(uint64_t*)0x7fff001fef30 = v8344;

    // 0x14258be67: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t655;
    *(uint8_t*)0x7fff001fef46 = t656;
    *(uint8_t*)0x7fff001fef45 = t657;
    *(uint8_t*)0x7fff001fef44 = t658;
    *(uint8_t*)0x7fff001fef43 = t659;
    *(uint8_t*)0x7fff001fef42 = t660;
    *(uint8_t*)0x7fff001fef41 = t661;
    *(uint64_t*)0x7fff001fef40 = v8357;

    // 0x14258be73: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t662;
    *(uint8_t*)0x7fff001fef9e = t663;
    *(uint8_t*)0x7fff001fef9d = t664;
    *(uint8_t*)0x7fff001fef9c = t665;
    *(uint8_t*)0x7fff001fef9b = t666;
    *(uint8_t*)0x7fff001fef9a = t667;
    *(uint8_t*)0x7fff001fef99 = t668;
    *(uint64_t*)0x7fff001fef98 = v8370;

    // 0x14258be81: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14258bed7: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t669;
    *(uint8_t*)0x7fff001fefb6 = t670;
    *(uint8_t*)0x7fff001fefb5 = t671;
    *(uint8_t*)0x7fff001fefb4 = t672;
    *(uint8_t*)0x7fff001fefb3 = t673;
    *(uint8_t*)0x7fff001fefb2 = t674;
    *(uint8_t*)0x7fff001fefb1 = t675;
    *(uint64_t*)0x7fff001fefb0 = v8517;

    // 0x14258bf11: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t676;
    *(uint8_t*)0x7fff001fefde = t677;
    *(uint8_t*)0x7fff001fefdd = t678;
    *(uint8_t*)0x7fff001fefdc = t679;
    *(uint8_t*)0x7fff001fefdb = t680;
    *(uint8_t*)0x7fff001fefda = t681;
    *(uint8_t*)0x7fff001fefd9 = t682;
    *(uint64_t*)0x7fff001fefd8 = v8572;

    // 0x14044fd2c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xfd;
    *(uint64_t*)0x7fff001feff8 = 0x14044fd30;

    // 0x1403cfba7: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x1403cfbac;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t683;
    *(uint8_t*)0x7fff001fee3e = t684;
    *(uint8_t*)0x7fff001fee3d = t685;
    *(uint8_t*)0x7fff001fee3c = t686;
    *(uint8_t*)0x7fff001fee3b = t687;
    *(uint8_t*)0x7fff001fee3a = t688;
    *(uint8_t*)0x7fff001fee39 = t689;
    *(uint64_t*)0x7fff001fee38 = v8829;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t690;
    *(uint8_t*)0x7fff001fee66 = t691;
    *(uint8_t*)0x7fff001fee65 = t692;
    *(uint8_t*)0x7fff001fee64 = t693;
    *(uint8_t*)0x7fff001fee63 = t694;
    *(uint8_t*)0x7fff001fee62 = t695;
    *(uint8_t*)0x7fff001fee61 = t696;
    *(uint64_t*)0x7fff001fee60 = v8835;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v8839;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t697;
    *(uint8_t*)0x7fff001fee86 = t698;
    *(uint8_t*)0x7fff001fee85 = t699;
    *(uint8_t*)0x7fff001fee84 = t700;
    *(uint8_t*)0x7fff001fee83 = t701;
    *(uint8_t*)0x7fff001fee82 = t702;
    *(uint8_t*)0x7fff001fee81 = t703;
    *(uint64_t*)0x7fff001fee80 = v8841;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t704;
    *(uint8_t*)0x7fff001feebe = t705;
    *(uint8_t*)0x7fff001feebd = t706;
    *(uint8_t*)0x7fff001feebc = t707;
    *(uint8_t*)0x7fff001feebb = t708;
    *(uint8_t*)0x7fff001feeba = t709;
    *(uint8_t*)0x7fff001feeb9 = t710;
    *(uint64_t*)0x7fff001feeb8 = v8849;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t711;
    *(uint8_t*)0x7fff001fee2e = t712;
    *(uint8_t*)0x7fff001fee2d = t713;
    *(uint8_t*)0x7fff001fee2c = t714;
    *(uint8_t*)0x7fff001fee2b = t715;
    *(uint8_t*)0x7fff001fee2a = t716;
    *(uint8_t*)0x7fff001fee29 = t717;
    *(uint64_t*)0x7fff001fee28 = v8861;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v9115;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t718;
    *(uint8_t*)0x7fff001fee2e = t719;
    *(uint8_t*)0x7fff001fee2d = t720;
    *(uint8_t*)0x7fff001fee2c = t721;
    *(uint8_t*)0x7fff001fee2b = t722;
    *(uint8_t*)0x7fff001fee2a = t723;
    *(uint8_t*)0x7fff001fee29 = t724;
    *(uint64_t*)0x7fff001fee28 = v9129;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v9163;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t725;
    *(uint8_t*)0x7fff001fee26 = t726;
    *(uint8_t*)0x7fff001fee25 = t727;
    *(uint8_t*)0x7fff001fee24 = t728;
    *(uint8_t*)0x7fff001fee23 = t729;
    *(uint8_t*)0x7fff001fee22 = t730;
    *(uint8_t*)0x7fff001fee21 = t731;
    *(uint64_t*)0x7fff001fee20 = v9176;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t732;
    *(uint8_t*)0x7fff001fee1e = t733;
    *(uint8_t*)0x7fff001fee1d = t734;
    *(uint8_t*)0x7fff001fee1c = t735;
    *(uint8_t*)0x7fff001fee1b = t736;
    *(uint8_t*)0x7fff001fee1a = t737;
    *(uint8_t*)0x7fff001fee19 = t738;
    *(uint64_t*)0x7fff001fee18 = v8879;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v9238;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t739;
    *(uint8_t*)0x7fff001fef1e = t740;
    *(uint8_t*)0x7fff001fef1d = t741;
    *(uint8_t*)0x7fff001fef1c = t742;
    *(uint8_t*)0x7fff001fef1b = t743;
    *(uint8_t*)0x7fff001fef1a = t744;
    *(uint8_t*)0x7fff001fef19 = t745;
    *(uint64_t*)0x7fff001fef18 = v8859;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t746;
    *(uint8_t*)0x7fff001fef26 = t747;
    *(uint8_t*)0x7fff001fef25 = t748;
    *(uint8_t*)0x7fff001fef24 = t749;
    *(uint8_t*)0x7fff001fef23 = t750;
    *(uint8_t*)0x7fff001fef22 = t751;
    *(uint8_t*)0x7fff001fef21 = t752;
    *(uint64_t*)0x7fff001fef20 = v9254;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t753;
    *(uint8_t*)0x7fff001fef2e = t754;
    *(uint8_t*)0x7fff001fef2d = t755;
    *(uint8_t*)0x7fff001fef2c = t756;
    *(uint8_t*)0x7fff001fef2b = t757;
    *(uint8_t*)0x7fff001fef2a = t758;
    *(uint8_t*)0x7fff001fef29 = t759;
    *(uint64_t*)0x7fff001fef28 = v8863;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t760;
    *(uint8_t*)0x7fff001fef36 = t761;
    *(uint8_t*)0x7fff001fef35 = t762;
    *(uint8_t*)0x7fff001fef34 = t763;
    *(uint8_t*)0x7fff001fef33 = t764;
    *(uint8_t*)0x7fff001fef32 = t765;
    *(uint8_t*)0x7fff001fef31 = t766;
    *(uint64_t*)0x7fff001fef30 = v8865;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v8867;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t767;
    *(uint8_t*)0x7fff001fef56 = t768;
    *(uint8_t*)0x7fff001fef55 = t769;
    *(uint8_t*)0x7fff001fef54 = t770;
    *(uint8_t*)0x7fff001fef53 = t771;
    *(uint8_t*)0x7fff001fef52 = t772;
    *(uint8_t*)0x7fff001fef51 = t773;
    *(uint64_t*)0x7fff001fef50 = v8871;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v8873;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t774;
    *(uint8_t*)0x7fff001fef86 = t775;
    *(uint8_t*)0x7fff001fef85 = t776;
    *(uint8_t*)0x7fff001fef84 = t777;
    *(uint8_t*)0x7fff001fef83 = t778;
    *(uint8_t*)0x7fff001fef82 = t779;
    *(uint8_t*)0x7fff001fef81 = t780;
    *(uint64_t*)0x7fff001fef80 = v9251;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t781;
    *(uint8_t*)0x7fff001fef8e = t782;
    *(uint8_t*)0x7fff001fef8d = t783;
    *(uint8_t*)0x7fff001fef8c = t784;
    *(uint8_t*)0x7fff001fef8b = t785;
    *(uint8_t*)0x7fff001fef8a = t786;
    *(uint8_t*)0x7fff001fef89 = t787;
    *(uint64_t*)0x7fff001fef88 = v8881;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t788;
    *(uint8_t*)0x7fff001fefa6 = t789;
    *(uint8_t*)0x7fff001fefa5 = t790;
    *(uint8_t*)0x7fff001fefa4 = t791;
    *(uint8_t*)0x7fff001fefa3 = t792;
    *(uint8_t*)0x7fff001fefa2 = t793;
    *(uint8_t*)0x7fff001fefa1 = t794;
    *(uint64_t*)0x7fff001fefa0 = v8885;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x14017b89d: mov qword ptr [r12 + 0x190], 0xffffffffffffff98
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff98;

    // 0x14017b8b0: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v9554;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v9576;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t795;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v8942;
    *(uint8_t*)0x7fff001fedde = v8943;
    *(uint8_t*)0x7fff001feddd = v8944;
    *(uint8_t*)0x7fff001feddc = v8945;
    *(uint8_t*)0x7fff001feddb = v8946;
    *(uint8_t*)0x7fff001fedda = v8947;
    *(uint8_t*)0x7fff001fedd9 = v8948;
    *(uint8_t*)0x7fff001fedd7 = v8923;
    *(uint8_t*)0x7fff001fedd6 = v8924;
    *(uint8_t*)0x7fff001fedd5 = v8925;
    *(uint8_t*)0x7fff001fedd4 = v8926;
    *(uint8_t*)0x7fff001fedd3 = v8927;
    *(uint8_t*)0x7fff001fedd2 = v8928;
    *(uint8_t*)0x7fff001fedd1 = v8929;
    *(uint128_t*)0x7fff001fedd0 = v9609;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t796;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v8972;
    *(uint8_t*)0x7fff001fedfe = v8973;
    *(uint8_t*)0x7fff001fedfd = v8974;
    *(uint8_t*)0x7fff001fedfc = v8975;
    *(uint8_t*)0x7fff001fedfb = v8976;
    *(uint8_t*)0x7fff001fedfa = v8977;
    *(uint8_t*)0x7fff001fedf9 = v8978;
    *(uint8_t*)0x7fff001fedf7 = v8953;
    *(uint8_t*)0x7fff001fedf6 = v8954;
    *(uint8_t*)0x7fff001fedf5 = v8955;
    *(uint8_t*)0x7fff001fedf4 = v8956;
    *(uint8_t*)0x7fff001fedf3 = v8957;
    *(uint8_t*)0x7fff001fedf2 = v8958;
    *(uint8_t*)0x7fff001fedf1 = v8959;
    *(uint128_t*)0x7fff001fedf0 = v9686;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t797;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v9013;
    *(uint8_t*)0x7fff001fee1e = v9014;
    *(uint8_t*)0x7fff001fee1d = v9015;
    *(uint8_t*)0x7fff001fee1c = v9016;
    *(uint8_t*)0x7fff001fee1b = v9017;
    *(uint8_t*)0x7fff001fee1a = v9018;
    *(uint8_t*)0x7fff001fee19 = v9019;
    *(uint8_t*)0x7fff001fee17 = v9002;
    *(uint8_t*)0x7fff001fee16 = v9003;
    *(uint8_t*)0x7fff001fee15 = v9004;
    *(uint8_t*)0x7fff001fee14 = v9005;
    *(uint8_t*)0x7fff001fee13 = v9006;
    *(uint8_t*)0x7fff001fee12 = v9007;
    *(uint8_t*)0x7fff001fee11 = v9008;
    *(uint128_t*)0x7fff001fee10 = v9763;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t798;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v9119;
    *(uint8_t*)0x7fff001fee5e = v9120;
    *(uint8_t*)0x7fff001fee5d = v9121;
    *(uint8_t*)0x7fff001fee5c = v9122;
    *(uint8_t*)0x7fff001fee5b = v9123;
    *(uint8_t*)0x7fff001fee5a = v9124;
    *(uint8_t*)0x7fff001fee59 = v9125;
    *(uint8_t*)0x7fff001fee58 = v9126;
    *(uint8_t*)0x7fff001fee57 = v9081;
    *(uint8_t*)0x7fff001fee56 = v9082;
    *(uint8_t*)0x7fff001fee55 = v9083;
    *(uint8_t*)0x7fff001fee54 = v9084;
    *(uint8_t*)0x7fff001fee53 = v9085;
    *(uint8_t*)0x7fff001fee52 = v9086;
    *(uint8_t*)0x7fff001fee51 = v9087;
    *(uint128_t*)0x7fff001fee50 = v9916;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x3d;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t799;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v9309;
    *(uint8_t*)0x7fff001feebe = v9310;
    *(uint8_t*)0x7fff001feebd = v9311;
    *(uint8_t*)0x7fff001feebc = v9312;
    *(uint8_t*)0x7fff001feebb = v9313;
    *(uint8_t*)0x7fff001feeba = v9314;
    *(uint8_t*)0x7fff001feeb9 = v9315;
    *(uint8_t*)0x7fff001feeb7 = v9298;
    *(uint8_t*)0x7fff001feeb6 = v9299;
    *(uint8_t*)0x7fff001feeb5 = v9300;
    *(uint8_t*)0x7fff001feeb4 = v9301;
    *(uint8_t*)0x7fff001feeb3 = v9302;
    *(uint8_t*)0x7fff001feeb2 = v9303;
    *(uint8_t*)0x7fff001feeb1 = v9304;
    *(uint128_t*)0x7fff001feeb0 = v10145;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t800;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = v9331;
    *(uint8_t*)0x7fff001feece = v9332;
    *(uint8_t*)0x7fff001feecd = v9333;
    *(uint8_t*)0x7fff001feecc = v9334;
    *(uint8_t*)0x7fff001feecb = v9335;
    *(uint8_t*)0x7fff001feeca = v9336;
    *(uint8_t*)0x7fff001feec9 = v9337;
    *(uint8_t*)0x7fff001feec7 = v9320;
    *(uint8_t*)0x7fff001feec6 = v9321;
    *(uint8_t*)0x7fff001feec5 = v9322;
    *(uint8_t*)0x7fff001feec4 = v9323;
    *(uint8_t*)0x7fff001feec3 = v9324;
    *(uint8_t*)0x7fff001feec2 = v9325;
    *(uint8_t*)0x7fff001feec1 = v9326;
    *(uint128_t*)0x7fff001feec0 = v10184;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t801;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v9372;
    *(uint8_t*)0x7fff001feeee = v9373;
    *(uint8_t*)0x7fff001feeed = v9374;
    *(uint8_t*)0x7fff001feeec = v9375;
    *(uint8_t*)0x7fff001feeeb = v9376;
    *(uint8_t*)0x7fff001feeea = v9377;
    *(uint8_t*)0x7fff001feee9 = v9378;
    *(uint8_t*)0x7fff001feee7 = v9353;
    *(uint8_t*)0x7fff001feee6 = v9354;
    *(uint8_t*)0x7fff001feee5 = v9355;
    *(uint8_t*)0x7fff001feee4 = v9356;
    *(uint8_t*)0x7fff001feee3 = v9357;
    *(uint8_t*)0x7fff001feee2 = v9358;
    *(uint8_t*)0x7fff001feee1 = v9359;
    *(uint128_t*)0x7fff001feee0 = v10261;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t802;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = v9432;
    *(uint8_t*)0x7fff001fef1e = v9433;
    *(uint8_t*)0x7fff001fef1d = v9434;
    *(uint8_t*)0x7fff001fef1c = v9435;
    *(uint8_t*)0x7fff001fef1b = v9436;
    *(uint8_t*)0x7fff001fef1a = v9437;
    *(uint8_t*)0x7fff001fef19 = v9438;
    *(uint8_t*)0x7fff001fef17 = v9413;
    *(uint8_t*)0x7fff001fef16 = v9414;
    *(uint8_t*)0x7fff001fef15 = v9415;
    *(uint8_t*)0x7fff001fef14 = v9416;
    *(uint8_t*)0x7fff001fef13 = v9417;
    *(uint8_t*)0x7fff001fef12 = v9418;
    *(uint8_t*)0x7fff001fef11 = v9419;
    *(uint128_t*)0x7fff001fef10 = v10376;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t803;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = v9462;
    *(uint8_t*)0x7fff001fef2e = v9463;
    *(uint8_t*)0x7fff001fef2d = v9464;
    *(uint8_t*)0x7fff001fef2c = v9465;
    *(uint8_t*)0x7fff001fef2b = v9466;
    *(uint8_t*)0x7fff001fef2a = v9467;
    *(uint8_t*)0x7fff001fef29 = v9468;
    *(uint8_t*)0x7fff001fef27 = v9443;
    *(uint8_t*)0x7fff001fef26 = v9444;
    *(uint8_t*)0x7fff001fef25 = v9445;
    *(uint8_t*)0x7fff001fef24 = v9446;
    *(uint8_t*)0x7fff001fef23 = v9447;
    *(uint8_t*)0x7fff001fef22 = v9448;
    *(uint8_t*)0x7fff001fef21 = v9449;
    *(uint128_t*)0x7fff001fef20 = v10415;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t804;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef3f = v9473;
    *(uint8_t*)0x7fff001fef3e = v9474;
    *(uint8_t*)0x7fff001fef3d = v9475;
    *(uint8_t*)0x7fff001fef3c = v9476;
    *(uint8_t*)0x7fff001fef3b = v9477;
    *(uint8_t*)0x7fff001fef3a = v9478;
    *(uint8_t*)0x7fff001fef39 = v9479;
    *(uint8_t*)0x7fff001fef37 = v9454;
    *(uint8_t*)0x7fff001fef36 = v9455;
    *(uint8_t*)0x7fff001fef35 = v9456;
    *(uint8_t*)0x7fff001fef34 = v9457;
    *(uint8_t*)0x7fff001fef33 = v9458;
    *(uint8_t*)0x7fff001fef32 = v9459;
    *(uint8_t*)0x7fff001fef31 = v9460;
    *(uint128_t*)0x7fff001fef30 = v10454;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140711f: push rbp
    *(uint8_t*)0x7fff001fedc7 = t767;
    *(uint8_t*)0x7fff001fedc6 = t768;
    *(uint8_t*)0x7fff001fedc5 = t769;
    *(uint8_t*)0x7fff001fedc4 = t770;
    *(uint8_t*)0x7fff001fedc3 = t771;
    *(uint8_t*)0x7fff001fedc2 = t772;
    *(uint8_t*)0x7fff001fedc1 = t773;
    *(uint64_t*)0x7fff001fedc0 = v8871;

    // 0x14140712b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fedaf = t805;
    *(uint8_t*)0x7fff001fedae = t806;
    *(uint8_t*)0x7fff001fedad = t807;
    *(uint8_t*)0x7fff001fedac = t808;
    *(uint8_t*)0x7fff001fedab = t809;
    *(uint8_t*)0x7fff001fedaa = t810;
    *(uint8_t*)0x7fff001feda9 = t811;
    *(uint64_t*)0x7fff001feda8 = v10610;

    // 0x141407139: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001feda7 = t812;
    *(uint8_t*)0x7fff001feda6 = t813;
    *(uint8_t*)0x7fff001feda5 = t814;
    *(uint8_t*)0x7fff001feda4 = t815;
    *(uint8_t*)0x7fff001feda3 = t816;
    *(uint8_t*)0x7fff001feda2 = t817;
    *(uint8_t*)0x7fff001feda1 = t818;
    *(uint64_t*)0x7fff001feda0 = v10625;

    // 0x141407145: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fed9f = t819;
    *(uint8_t*)0x7fff001fed9e = t820;
    *(uint8_t*)0x7fff001fed9d = t821;
    *(uint8_t*)0x7fff001fed9c = t822;
    *(uint8_t*)0x7fff001fed9b = t823;
    *(uint8_t*)0x7fff001fed9a = t824;
    *(uint8_t*)0x7fff001fed99 = t825;
    *(uint64_t*)0x7fff001fed98 = v10638;

    // 0x141407161: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fed97 = t826;
    *(uint8_t*)0x7fff001fed96 = t827;
    *(uint8_t*)0x7fff001fed95 = t828;
    *(uint8_t*)0x7fff001fed94 = t829;
    *(uint8_t*)0x7fff001fed93 = t830;
    *(uint8_t*)0x7fff001fed92 = t831;
    *(uint8_t*)0x7fff001fed91 = t832;
    *(uint64_t*)0x7fff001fed90 = v10655;

    // 0x14140717d: mov qword ptr [rsi - 8], rcx
    *(uint8_t*)0x7fff001feff7 = t812;
    *(uint8_t*)0x7fff001feff6 = t813;
    *(uint8_t*)0x7fff001feff5 = t814;
    *(uint8_t*)0x7fff001feff4 = t815;
    *(uint8_t*)0x7fff001feff3 = t816;
    *(uint8_t*)0x7fff001feff2 = t817;
    *(uint8_t*)0x7fff001feff1 = t818;
    *(uint64_t*)0x7fff001feff0 = v10625;

    // 0x141407181: mov qword ptr [rsi - 0x10], rax
    *(uint8_t*)0x7fff001fefef = t819;
    *(uint8_t*)0x7fff001fefee = t820;
    *(uint8_t*)0x7fff001fefed = t821;
    *(uint8_t*)0x7fff001fefec = t822;
    *(uint8_t*)0x7fff001fefeb = t823;
    *(uint8_t*)0x7fff001fefea = t824;
    *(uint8_t*)0x7fff001fefe9 = t825;
    *(uint64_t*)0x7fff001fefe8 = v10638;

    // 0x141407185: mov qword ptr [rsi - 0x18], r13
    *(uint8_t*)0x7fff001fefe7 = t833;
    *(uint8_t*)0x7fff001fefe6 = t834;
    *(uint8_t*)0x7fff001fefe5 = t835;
    *(uint8_t*)0x7fff001fefe4 = t836;
    *(uint8_t*)0x7fff001fefe3 = t837;
    *(uint8_t*)0x7fff001fefe2 = t838;
    *(uint8_t*)0x7fff001fefe1 = t839;
    *(uint64_t*)0x7fff001fefe0 = v10670;

    // 0x141407189: mov qword ptr [rsi - 0x20], r14
    *(uint8_t*)0x7fff001fefdf = t840;
    *(uint8_t*)0x7fff001fefde = t841;
    *(uint8_t*)0x7fff001fefdd = t842;
    *(uint8_t*)0x7fff001fefdc = t843;
    *(uint8_t*)0x7fff001fefdb = t844;
    *(uint8_t*)0x7fff001fefda = t845;
    *(uint8_t*)0x7fff001fefd9 = t846;
    *(uint64_t*)0x7fff001fefd8 = v10668;

    // 0x14140718d: mov qword ptr [rsi - 0x28], 0xeacf907
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0xe;
    *(uint8_t*)0x7fff001fefd2 = 0xac;
    *(uint8_t*)0x7fff001fefd1 = 0xf9;
    *(uint64_t*)0x7fff001fefd0 = 0xeacf907;

    // 0x141407199: test r11, r11
    *(bytes<0>*)<sym> = v10672;

    // 0x1414071a8: mov qword ptr [r9 + 0x373f55], rcx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v10742;

    // 0x1414071b5: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1414071cb: test bl, bl
    *(bytes<0>*)<sym> = t847;

    // 0x1414071e3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fedb7 = t848;
    *(uint8_t*)0x7fff001fedb6 = t849;
    *(uint8_t*)0x7fff001fedb5 = t850;
    *(uint8_t*)0x7fff001fedb4 = t851;
    *(uint8_t*)0x7fff001fedb3 = t852;
    *(uint8_t*)0x7fff001fedb2 = t853;
    *(uint8_t*)0x7fff001fedb1 = t854;
    *(uint64_t*)0x7fff001fedb0 = v10798;

    // 0x141407226: test bl, bl
    *(bytes<0>*)<sym> = t847;

    // 0x14140723f: test bl, bl
    *(bytes<0>*)<sym> = t847;

    // 0x141407246: test bl, bl
    *(bytes<0>*)<sym> = t847;

    // 0x14140725b: mov qword ptr [rbx], r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x14;
    *(uint8_t*)0x7fff001fef99 = 0xff;
    *(uint64_t*)0x7fff001fef98 = v10888;

    // 0x14140725e: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fedd7 = t855;
    *(uint8_t*)0x7fff001fedd6 = t856;
    *(uint8_t*)0x7fff001fedd5 = t857;
    *(uint8_t*)0x7fff001fedd4 = t858;
    *(uint8_t*)0x7fff001fedd3 = t859;
    *(uint8_t*)0x7fff001fedd2 = t860;
    *(uint8_t*)0x7fff001fedd1 = t861;
    *(uint64_t*)0x7fff001fedd0 = v10873;

    // 0x141407262: mov qword ptr [r12 + 0x28], r8
    *(uint8_t*)0x7fff001fedff = t862;
    *(uint8_t*)0x7fff001fedfe = t863;
    *(uint8_t*)0x7fff001fedfd = t864;
    *(uint8_t*)0x7fff001fedfc = t865;
    *(uint8_t*)0x7fff001fedfb = t866;
    *(uint8_t*)0x7fff001fedfa = t867;
    *(uint8_t*)0x7fff001fedf9 = t868;
    *(uint64_t*)0x7fff001fedf8 = v10851;

    // 0x141407267: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee1f = t869;
    *(uint8_t*)0x7fff001fee1e = t870;
    *(uint8_t*)0x7fff001fee1d = t871;
    *(uint8_t*)0x7fff001fee1c = t872;
    *(uint8_t*)0x7fff001fee1b = t873;
    *(uint8_t*)0x7fff001fee1a = t874;
    *(uint8_t*)0x7fff001fee19 = t875;
    *(uint64_t*)0x7fff001fee18 = v10853;

    // 0x14140726c: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001fee57 = t876;
    *(uint8_t*)0x7fff001fee56 = t877;
    *(uint8_t*)0x7fff001fee55 = t878;
    *(uint8_t*)0x7fff001fee54 = t879;
    *(uint8_t*)0x7fff001fee53 = t880;
    *(uint8_t*)0x7fff001fee52 = t881;
    *(uint8_t*)0x7fff001fee51 = t882;
    *(uint64_t*)0x7fff001fee50 = v10855;

    // 0x141407278: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xef;
    *(uint64_t*)0x7fff001fee70 = v10951;

    // 0x141407280: mov qword ptr [r12 + 0xe0], rcx
    *(uint8_t*)0x7fff001feeb7 = t883;
    *(uint8_t*)0x7fff001feeb6 = t884;
    *(uint8_t*)0x7fff001feeb5 = t885;
    *(uint8_t*)0x7fff001feeb4 = t886;
    *(uint8_t*)0x7fff001feeb3 = t887;
    *(uint8_t*)0x7fff001feeb2 = t888;
    *(uint8_t*)0x7fff001feeb1 = t889;
    *(uint64_t*)0x7fff001feeb0 = v10857;

    // 0x141407288: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001feebf = t890;
    *(uint8_t*)0x7fff001feebe = t891;
    *(uint8_t*)0x7fff001feebd = t892;
    *(uint8_t*)0x7fff001feebc = t893;
    *(uint8_t*)0x7fff001feebb = t894;
    *(uint8_t*)0x7fff001feeba = t895;
    *(uint8_t*)0x7fff001feeb9 = t896;
    *(uint64_t*)0x7fff001feeb8 = v10792;

    // 0x141407290: mov qword ptr [r12 + 0x148], r14
    *(uint8_t*)0x7fff001fef1f = t897;
    *(uint8_t*)0x7fff001fef1e = t898;
    *(uint8_t*)0x7fff001fef1d = t899;
    *(uint8_t*)0x7fff001fef1c = t900;
    *(uint8_t*)0x7fff001fef1b = t901;
    *(uint8_t*)0x7fff001fef1a = t902;
    *(uint8_t*)0x7fff001fef19 = t903;
    *(uint64_t*)0x7fff001fef18 = v10823;

    // 0x141407298: mov qword ptr [r12 + 0x150], r13
    *(uint8_t*)0x7fff001fef27 = t904;
    *(uint8_t*)0x7fff001fef26 = t905;
    *(uint8_t*)0x7fff001fef25 = t906;
    *(uint8_t*)0x7fff001fef24 = t907;
    *(uint8_t*)0x7fff001fef23 = t908;
    *(uint8_t*)0x7fff001fef22 = t909;
    *(uint8_t*)0x7fff001fef21 = t910;
    *(uint64_t*)0x7fff001fef20 = v10827;

    // 0x1414072a0: mov qword ptr [r12 + 0x168], r10
    *(uint8_t*)0x7fff001fef3f = t911;
    *(uint8_t*)0x7fff001fef3e = t912;
    *(uint8_t*)0x7fff001fef3d = t913;
    *(uint8_t*)0x7fff001fef3c = t914;
    *(uint8_t*)0x7fff001fef3b = t915;
    *(uint8_t*)0x7fff001fef3a = t916;
    *(uint8_t*)0x7fff001fef39 = t917;
    *(uint64_t*)0x7fff001fef38 = v10831;

    // 0x14040cf86: call 0x14038d3d8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x40;
    *(uint8_t*)0x7fff001fedc9 = 0xcf;
    *(uint64_t*)0x7fff001fedc8 = 0x14040cf8b;

    // 0x14040cf93: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x40;
    *(uint8_t*)0x7fff001fef89 = 0xcf;
    *(uint64_t*)0x7fff001fef88 = 0x14040cf97;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef87 = t918;
    *(uint8_t*)0x7fff001fef86 = t919;
    *(uint8_t*)0x7fff001fef85 = t920;
    *(uint8_t*)0x7fff001fef84 = t921;
    *(uint8_t*)0x7fff001fef83 = t922;
    *(uint8_t*)0x7fff001fef82 = t923;
    *(uint8_t*)0x7fff001fef81 = t924;
    *(uint64_t*)0x7fff001fef80 = v11065;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef7f = t925;
    *(uint8_t*)0x7fff001fef7e = t926;
    *(uint8_t*)0x7fff001fef7d = t927;
    *(uint8_t*)0x7fff001fef7c = t928;
    *(uint8_t*)0x7fff001fef7b = t929;
    *(uint8_t*)0x7fff001fef7a = t930;
    *(uint8_t*)0x7fff001fef79 = t931;
    *(uint64_t*)0x7fff001fef78 = v11073;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef77 = t932;
    *(uint8_t*)0x7fff001fef76 = t933;
    *(uint8_t*)0x7fff001fef75 = t934;
    *(uint8_t*)0x7fff001fef74 = t935;
    *(uint8_t*)0x7fff001fef73 = t936;
    *(uint8_t*)0x7fff001fef72 = t937;
    *(uint8_t*)0x7fff001fef71 = t938;
    *(uint64_t*)0x7fff001fef70 = v11105;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef6f = t939;
    *(uint8_t*)0x7fff001fef6e = t940;
    *(uint8_t*)0x7fff001fef6d = t941;
    *(uint8_t*)0x7fff001fef6c = t942;
    *(uint8_t*)0x7fff001fef6b = t943;
    *(uint8_t*)0x7fff001fef6a = t944;
    *(uint8_t*)0x7fff001fef69 = t945;
    *(uint64_t*)0x7fff001fef68 = v11103;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x15;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = 0x14015000c;

    // 0xe1e21a364425eb1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0xe1e21a364425eb1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0xe1e21a364425eb1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0xe1e21a364425eb20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0xe1e21a364425eb22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0xe1e21a364425eb24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0xe1e21a364425eb26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0xe1e21a364425eb28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0xe1e21a364425eb2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0xe1e21a364425eb2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0xe1e21a364425eb2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0xe1e21a364425eb30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0xe1e21a364425eb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0xe1e21a364425eb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0xe1e21a364425eb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0xe1e21a364425eb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0xe1e21a364425eb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0xe1e21a364425eb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0xe1e21a364425eb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0xe1e21a364425eb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0xe1e21a364425eb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0xe1e21a364425eb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0xe1e21a364425eb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0xe1e21a364425eb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0xe1e21a364425eb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0xe1e21a364425eb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0xe1e21a364425eb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0xe1e21a364425eb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0xe1e21a364425eb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0xe1e21a364425eb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0xe1e21a364425eb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0xe1e21a364425eb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0xe1e21a364425eb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0xe1e21a364425eb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0xe1e21a364425eb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0xe1e21a364425eb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0xe1e21a364425eb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0xe1e21a364425eb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0xe1e21a364425eb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;

    // 0xe1e21a364425eb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t985;
    *(uint8_t*)0x0 = t985;

    // 0xe1e21a364425eb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;
```
