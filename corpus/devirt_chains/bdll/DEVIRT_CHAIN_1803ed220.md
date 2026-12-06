# Devirtualized pseudocode — chain bdll_1803ed220

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ed220` |
| seed | `0xcdc3693ff2d68ea1` |
| insns_emulated | `4000` |
| expected_insns | `1108` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db6813cf` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2071 |
| raw mem_writes | 6108 |
| stmts after lifting | 4943 |
| constant-only writes before fold | 2976 |
| constant-only writes after fold  | 2976 |
| byte-stores coalesced | 287 |
| stmts killed by DCE | 2249 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.30 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x4
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db6813d1
```

## CSE common sub-expressions

```
    t1 = (v2944 - v2813)
    t2 = (v2967 + v2957)
    t3 = (v2974 - v2819)
    t4 = (v2998 + v2990)
    t5 = (v3356 + v2957)
    t6 = (v3363 - v3327)
    t7 = (v3391 + v3383)
    t8 = zext<?>(v3502)
    t9 = zext<?>(v3507)
   t10 = (v3515 >> 0x15)
   t11 = concat(0x0, ((v3533 == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v3541)
   t13 = (v3550 << 0x15)
   t14 = (v3508 | v3552)
   t15 = (v3566 >> 0x2a)
   t16 = concat(0x0, ((v3587 == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v3591)
   t18 = zext<?>(v3599)
   t19 = zext<?>(v3608)
   t20 = (v3600 << 0x2a)
   t21 = (v3559 & v3623)
   t22 = (v3625 | v3616)
   t23 = (v3639 >> 0x3f)
   t24 = concat(extract<63:8>(v3609), ((v3653 == 1) ? 0x1 : 0x0))
   t25 = concat(0x0, (((v3533 == 1) ? 0x1 : 0x0) & ((v3653 == 1) ? 0x1 : 0x0)))
   t26 = concat(0x0, ((((v3533 == 1) ? 0x1 : 0x0) & ((v3653 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3641)))
   t27 = zext<?>(v3672)
   t28 = (v3673 << 0x3f)
   t29 = ((extract<0:0>((v3632 >> 0x3f)) == 0) ? v3632 : (v3632 & (v3632 - 0x8000000000000000)))
   t30 = (v3683 | v3675)
   t31 = (v3692 - v3685)
   t32 = (v3727 - v3719)
   t33 = (v3754 & v3752)
   t34 = (0x8 + v3204)
   t35 = (v3763 & v3752)
   t36 = (v3204 >> 0x25)
   t37 = zext<?>(v3798)
   t38 = (v3799 << 0x25)
   t39 = (v3776 - v3719)
   t40 = (v3814 + v3807)
   t41 = (v4417 ^ v4413)
   t42 = (v4419 * v4413)
   t43 = (v4430 >> 0x3c)
   t44 = (v4439 >> 0x20)
   t45 = (v4441 >> (zext<64>(extract<7:0>(v4432)) & 0x3f))
   t46 = (v4448 ^ v4426)
   t47 = (v4464 ^ v4462)
   t48 = (v4466 * v4462)
   t49 = (v4477 >> 0x3c)
   t50 = (v4486 >> 0x20)
   t51 = (v4488 >> (zext<64>(extract<7:0>(v4479)) & 0x3f))
   t52 = (v4455 * v4413)
   t53 = (v4495 ^ v4473)
   t54 = (v4506 * v4462)
   t55 = (v4513 ^ v4502)
   t56 = (v4526 ^ v4524)
   t57 = (v4530 * v4524)
   t58 = (v4541 >> 0x3c)
   t59 = (v4550 >> 0x20)
   t60 = (v4552 >> (zext<64>(extract<7:0>(v4543)) & 0x3f))
   t61 = (v4566 ^ v4517)
   t62 = (v4559 ^ v4537)
   t63 = (v4588 * v4524)
   t64 = (v4595 ^ v4502)
   t65 = (v4606 ^ v4599)
   t66 = (v4630 ^ v4628)
   t67 = (v4632 * v4628)
   t68 = (v4643 >> 0x3c)
   t69 = (v4652 >> 0x20)
   t70 = (v4654 >> (zext<64>(extract<7:0>(v4645)) & 0x3f))
   t71 = (v4661 ^ v4639)
   t72 = (v4668 * v4628)
   t73 = (v4675 ^ v4502)
   t74 = (v4686 ^ v4679)
   t75 = (v4750 | v4575)
   t76 = (v4752 | v4695)
   t77 = concat(0x0, ((v4764 == 1) ? 0x1 : 0x0))
   t78 = (v4792 ^ v4790)
   t79 = (v4794 * v4790)
   t80 = (v4805 >> 0x3c)
   t81 = (v4814 >> 0x20)
   t82 = (v4816 >> (zext<64>(extract<7:0>(v4807)) & 0x3f))
   t83 = (v4823 ^ v4801)
   t84 = (v4830 * v4790)
   t85 = (v4837 ^ v4502)
   t86 = (v4877 + v4869)
   t87 = concat(extract<63:8>(v4615), 0x0)
   t88 = zext<?>(v5259)
   t89 = concat(extract<63:8>(v5260), 0x0)
   t90 = (v6789 * v6791)
   t91 = (v7160 * v7162)
   t92 = (v7162 - v7168)
   t93 = (v7164 - v7168)
   t94 = (v7283 ^ v3284)
   t95 = (v7298 * v7300)
   t96 = (v7300 - v7291)
   t97 = (v7302 - v7291)
   t98 = (v7356 - v7291)
   t99 = (v7476 - v7291)
  t100 = (v7503 + v7495)
  t101 = (v7832 | v4568)
  t102 = (v7834 | v4608)
  t103 = concat(extract<63:8>(v7841), ((v7846 == 0) ? 0x1 : 0x0))
  t104 = concat(extract<63:8>(v7841), (((v7846 == 0) ? 0x1 : 0x0) | 0x1))
  t105 = concat(extract<63:8>(v7841), ((((v7846 == 0) ? 0x1 : 0x0) | 0x1) & 0x95))
  t106 = zext<?>(v7865)
  t107 = zext<?>(v7868)
  t108 = (v8273 + v4841)
  t109 = (v8758 * v8756)
  t110 = (v8764 >> 0x20)
  t111 = (v8773 >> 0x3c)
  t112 = (v8766 >> (zext<64>(extract<7:0>(v8775)) & 0x3f))
  t113 = concat(extract<63:8>(v8824), 0x0)
  t114 = (v9969 + v10005)
  t115 = zext<?>(v10107)
  t116 = concat(extract<63:8>(v10108), 0x0)
  t117 = (v10393 - v10395)
  t118 = (v9651 + v10397)
  t119 = (v10405 - v10386)
  t120 = (v10446 & v10444)
  t121 = (0x8 + v10395)
  t122 = (v10455 & v10444)
  t123 = (v10464 >> 0x27)
  t124 = zext<?>(v10481)
  t125 = (v10457 + v10397)
  t126 = (v10482 << 0x27)
  t127 = (v10490 + v10498)
  t128 = (v10505 - v10386)
  t129 = (v10386 + v10395)
  t130 = (v10005 + v9893)
  t131 = (v11054 - v11050)
  t132 = (v11070 - v11050)
  t133 = (v11145 ^ v11141)
  t134 = (v11147 * v11141)
  t135 = (v11158 >> 0x3c)
  t136 = (v11167 >> 0x20)
  t137 = (v11169 >> (zext<64>(extract<7:0>(v11160)) & 0x3f))
  t138 = (v11176 ^ v11154)
  t139 = (v11194 ^ v11192)
  t140 = (v11196 * v11192)
  t141 = (v11207 >> 0x3c)
  t142 = (v11216 >> 0x20)
  t143 = (v11218 >> (zext<64>(extract<7:0>(v11209)) & 0x3f))
  t144 = (v11190 * v11141)
  t145 = (v11225 ^ v11203)
  t146 = (v11236 * v11192)
  t147 = (v11249 ^ v11247)
  t148 = (v11251 * v11247)
  t149 = (v11262 >> 0x3c)
  t150 = (v11271 >> 0x20)
  t151 = (v11273 >> (zext<64>(extract<7:0>(v11264)) & 0x3f))
  t152 = (v11280 ^ v11258)
  t153 = (v11287 * v11247)
  t154 = (v11294 ^ v11243)
  t155 = (v11305 ^ v11298)
  t156 = (v11316 ^ v11314)
  t157 = (v11318 * v11314)
  t158 = (v11329 >> 0x3c)
  t159 = (v11338 >> 0x20)
  t160 = (v11340 >> (zext<64>(extract<7:0>(v11331)) & 0x3f))
  t161 = (v11347 ^ v11325)
  t162 = (v11354 * v11314)
  t163 = (v11361 ^ v11243)
  t164 = (v11372 ^ v11365)
  t165 = (v11441 ^ v11243)
  t166 = (v11461 + v11443)
  t167 = (v11374 | v11307)
  t168 = concat(0x0, ((v11483 == 1) ? 0x1 : 0x0))
  t169 = (v11489 ^ v11487)
  t170 = (v11491 * v11487)
  t171 = (v11502 >> 0x3c)
  t172 = (v11511 >> 0x20)
  t173 = (v11513 >> (zext<64>(extract<7:0>(v11504)) & 0x3f))
  t174 = (v11520 ^ v11498)
  t175 = (v11527 * v11487)
  t176 = (v11534 ^ v11243)
  t177 = concat(0x0, ((v11553 == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v11576)
  t179 = (v11463 * v11577)
  t180 = (v11725 - v11701)
  t181 = (v11735 + v11701)
  t182 = (v12117 - v12109)
  t183 = (v12127 + v12119)
  t184 = (v12286 - v12203)
  t185 = concat(extract<63:8>(v11701), 0x0)
  t186 = zext<?>(v12507)
  t187 = concat(extract<63:8>(v12508), 0x0)
  t188 = (v12626 - v12203)
  t189 = (v12644 + v12636)
  t190 = (v12658 ^ v12654)
  t191 = (v12660 * v12654)
  t192 = (v12671 >> 0x3c)
  t193 = (v12680 >> 0x20)
  t194 = (v12682 >> (zext<64>(extract<7:0>(v12673)) & 0x3f))
  t195 = (v12698 ^ v12696)
  t196 = (v12700 * v12696)
  t197 = (v12711 >> 0x3c)
  t198 = (v12720 >> 0x20)
  t199 = (v12722 >> (zext<64>(extract<7:0>(v12713)) & 0x3f))
  t200 = (v12689 ^ v12667)
  t201 = (v12736 * v12654)
  t202 = (v12729 ^ v12707)
  t203 = (v12747 * v12696)
  t204 = (v12754 ^ v12743)
  t205 = (v12765 ^ v12758)
  t206 = (v12776 ^ v12774)
  t207 = (v12778 * v12774)
  t208 = (v12789 >> 0x3c)
  t209 = (v12798 >> 0x20)
  t210 = (v12800 >> (zext<64>(extract<7:0>(v12791)) & 0x3f))
  t211 = (v12807 ^ v12785)
  t212 = (v12814 * v12774)
  t213 = (v12821 ^ v12743)
  t214 = (v12832 ^ v12825)
  t215 = (v12843 ^ v12841)
  t216 = (v12845 * v12841)
  t217 = (v12856 >> 0x3c)
  t218 = (v12865 >> 0x20)
  t219 = (v12867 >> (zext<64>(extract<7:0>(v12858)) & 0x3f))
  t220 = (v12834 | v12767)
  t221 = (v12874 ^ v12852)
  t222 = (v12888 * v12841)
  t223 = (v12895 ^ v12743)
  t224 = (v12906 ^ v12899)
  t225 = (v12962 - v12954)
  t226 = (v12908 | v12881)
  t227 = concat(0x0, ((v13001 == 1) ? 0x1 : 0x0))
  t228 = (v13009 ^ v13005)
  t229 = (v13011 * v13005)
  t230 = (v13022 >> 0x3c)
  t231 = (v13031 >> 0x20)
  t232 = (v13033 >> (zext<64>(extract<7:0>(v13024)) & 0x3f))
  t233 = (v13040 ^ v13018)
  t234 = (v13047 * v13005)
  t235 = (v13054 ^ v12743)
  t236 = (v13058 - v12203)
  t237 = (v13097 + v13089)
  t238 = (v12954 + v9564)
  t239 = (v13123 + v13115)
  t240 = (v13176 - v13180)
  t241 = (v13199 + v13180)
  t242 = (v13180 & 0xffffffffffffff00)
  t243 = (v13237 | v13230)
  t244 = (v13246 * v13239)
  t245 = (v13239 - v13222)
  t246 = (v13248 - v13222)
  t247 = (v13284 - v13222)
  t248 = -(v13353)
  t249 = (v13353 + v13367)
  t250 = (v13373 - v13380)
  t251 = (v13396 + v13388)
  t252 = (v13357 - v13418)
  t253 = (v13434 - v13410)
  t254 = (v13502 - v13492)
  t255 = (v13518 * v13500)
  t256 = (v13520 - v13512)
  t257 = (v13540 - v13512)
  t258 = (v13500 - v13600)
  t259 = (v13610 + v13600)
  t260 = (v13629 - v13614)
  t261 = (v13643 - v13614)
  t262 = (v13681 - v13683)
  t263 = (v13693 + v13685)
  t264 = concat(extract<63:8>(v13345), 0x1)
  t265 = concat(extract<63:8>(v13345), 0x0)
  t266 = (v13878 * v13896)
  t267 = (v13892 - v13898)
  t268 = (v13910 + v13902)
  t269 = (v13934 + v13902)
  t270 = (v13936 - v13930)
  t271 = (v13954 + v13944)
  t272 = (v13968 + v13902)
  t273 = (v13972 - v13952)
  t274 = (v14002 + v13994)
  t275 = (v14012 - v13952)
  t276 = (v13898 + v13888)
  t277 = (v14054 + v13952)
  t278 = (v14086 + v14078)
  t279 = (v14318 + v11443)
  t280 = (v14320 * v13896)
  t281 = (v14332 - v14328)
  t282 = (v14328 + v14342)
  t283 = (v14352 - v14344)
  t284 = (v14378 + v14376)
  t285 = (v14396 + v14388)
  t286 = (v14458 * v13896)
  t287 = (v14464 * v13896)
  t288 = (v14470 + v14466)
  t289 = (v14466 - v14480)
  t290 = (v14492 + v14484)
  t291 = (v14514 + v14506)
  t292 = (v14536 + v14528)
  t293 = (v14558 + v14550)
  t294 = (v14580 + v14572)
  t295 = (v14460 + v13966)
  t296 = (v14594 + v14480)
  t297 = (v14650 + v14642)
  t298 = (v14652 + v13157)
  t299 = (v14888 * v14886)
  t300 = (v14894 >> 0x20)
  t301 = (v14903 >> 0x3c)
  t302 = (v14896 >> (zext<64>(extract<7:0>(v14905)) & 0x3f))
  t303 = (v14890 ^ v14912)
  t304 = (v14950 * v14886)
  t305 = (v14957 ^ v14724)
  t306 = (v15012 * v14961)
  t307 = (v15018 ^ v15014)
  t308 = zext<?>(v15040)
  t309 = (v15050 * v14961)
  t310 = (v15056 ^ v15052)
  t311 = (((~(v15105) & ~(v15109)) == 1) ? v15058 : v15101)
  t312 = (v15113 * v14961)
  t313 = (v15119 ^ v14724)
  t314 = (v15132 ^ v15115)
  t315 = (v15146 * v14961)
  t316 = (v15152 - v15148)
  t317 = extract<63:56>(v2059)
  t318 = extract<55:48>(v2059)
  t319 = extract<47:40>(v2059)
  t320 = extract<39:32>(v2059)
  t321 = extract<31:24>(v2059)
  t322 = extract<23:16>(v2059)
  t323 = extract<15:8>(v2059)
  t324 = extract<63:56>(v2050)
  t325 = extract<55:48>(v2050)
  t326 = extract<47:40>(v2050)
  t327 = extract<39:32>(v2050)
  t328 = extract<31:24>(v2050)
  t329 = extract<23:16>(v2050)
  t330 = extract<15:8>(v2050)
  t331 = extract<63:56>(v2056)
  t332 = extract<55:48>(v2056)
  t333 = extract<47:40>(v2056)
  t334 = extract<39:32>(v2056)
  t335 = extract<31:24>(v2056)
  t336 = extract<23:16>(v2056)
  t337 = extract<15:8>(v2056)
  t338 = extract<63:56>(v2048)
  t339 = extract<55:48>(v2048)
  t340 = extract<47:40>(v2048)
  t341 = extract<39:32>(v2048)
  t342 = extract<31:24>(v2048)
  t343 = extract<23:16>(v2048)
  t344 = extract<15:8>(v2048)
  t345 = extract<63:56>(v2049)
  t346 = extract<55:48>(v2049)
  t347 = extract<47:40>(v2049)
  t348 = extract<39:32>(v2049)
  t349 = extract<31:24>(v2049)
  t350 = extract<23:16>(v2049)
  t351 = extract<15:8>(v2049)
  t352 = extract<63:56>(v2055)
  t353 = extract<55:48>(v2055)
  t354 = extract<47:40>(v2055)
  t355 = extract<39:32>(v2055)
  t356 = extract<31:24>(v2055)
  t357 = extract<23:16>(v2055)
  t358 = extract<15:8>(v2055)
  t359 = extract<63:56>(v2054)
  t360 = extract<55:48>(v2054)
  t361 = extract<47:40>(v2054)
  t362 = extract<39:32>(v2054)
  t363 = extract<31:24>(v2054)
  t364 = extract<23:16>(v2054)
  t365 = extract<15:8>(v2054)
  t366 = extract<63:56>(v2051)
  t367 = extract<55:48>(v2051)
  t368 = extract<47:40>(v2051)
  t369 = extract<39:32>(v2051)
  t370 = extract<31:24>(v2051)
  t371 = extract<23:16>(v2051)
  t372 = extract<15:8>(v2051)
  t373 = extract<63:56>(v2247)
  t374 = extract<55:48>(v2247)
  t375 = extract<47:40>(v2247)
  t376 = extract<39:32>(v2247)
  t377 = extract<31:24>(v2247)
  t378 = extract<23:16>(v2247)
  t379 = extract<15:8>(v2247)
  t380 = extract<63:56>(v2058)
  t381 = extract<55:48>(v2058)
  t382 = extract<47:40>(v2058)
  t383 = extract<39:32>(v2058)
  t384 = extract<31:24>(v2058)
  t385 = extract<23:16>(v2058)
  t386 = extract<15:8>(v2058)
  t387 = extract<63:56>(v2053)
  t388 = extract<55:48>(v2053)
  t389 = extract<47:40>(v2053)
  t390 = extract<39:32>(v2053)
  t391 = extract<31:24>(v2053)
  t392 = extract<23:16>(v2053)
  t393 = extract<15:8>(v2053)
  t394 = extract<63:56>(v2057)
  t395 = extract<55:48>(v2057)
  t396 = extract<47:40>(v2057)
  t397 = extract<39:32>(v2057)
  t398 = extract<31:24>(v2057)
  t399 = extract<23:16>(v2057)
  t400 = extract<15:8>(v2057)
  t401 = extract<63:56>(v2944)
  t402 = extract<55:48>(v2944)
  t403 = extract<47:40>(v2944)
  t404 = extract<39:32>(v2944)
  t405 = extract<31:24>(v2944)
  t406 = extract<23:16>(v2944)
  t407 = extract<15:8>(v2944)
  t408 = extract<63:56>(v3152)
  t409 = extract<55:48>(v3152)
  t410 = extract<47:40>(v3152)
  t411 = extract<39:32>(v3152)
  t412 = extract<31:24>(v3152)
  t413 = extract<23:16>(v3152)
  t414 = extract<15:8>(v3152)
  t415 = extract<63:56>(v3178)
  t416 = extract<55:48>(v3178)
  t417 = extract<47:40>(v3178)
  t418 = extract<39:32>(v3178)
  t419 = extract<31:24>(v3178)
  t420 = extract<23:16>(v3178)
  t421 = extract<15:8>(v3178)
  t422 = extract<63:56>(v3191)
  t423 = extract<55:48>(v3191)
  t424 = extract<47:40>(v3191)
  t425 = extract<39:32>(v3191)
  t426 = extract<31:24>(v3191)
  t427 = extract<23:16>(v3191)
  t428 = extract<15:8>(v3191)
  t429 = extract<63:56>(v3206)
  t430 = extract<55:48>(v3206)
  t431 = extract<47:40>(v3206)
  t432 = extract<39:32>(v3206)
  t433 = extract<31:24>(v3206)
  t434 = extract<23:16>(v3206)
  t435 = extract<15:8>(v3206)
  t436 = extract<63:56>(v3219)
  t437 = extract<55:48>(v3219)
  t438 = extract<47:40>(v3219)
  t439 = extract<39:32>(v3219)
  t440 = extract<31:24>(v3219)
  t441 = extract<23:16>(v3219)
  t442 = extract<15:8>(v3219)
  t443 = extract<63:56>(v3232)
  t444 = extract<55:48>(v3232)
  t445 = extract<47:40>(v3232)
  t446 = extract<39:32>(v3232)
  t447 = extract<31:24>(v3232)
  t448 = extract<23:16>(v3232)
  t449 = extract<15:8>(v3232)
  t450 = extract<63:56>(v3284)
  t451 = extract<55:48>(v3284)
  t452 = extract<47:40>(v3284)
  t453 = extract<39:32>(v3284)
  t454 = extract<31:24>(v3284)
  t455 = extract<23:16>(v3284)
  t456 = extract<15:8>(v3284)
  t457 = extract<31:0>((0x8 + v3204))
  t458 = (v3502 & 0x1fffff)
  t459 = (v3507 - 0x8)
  t460 = (extract<31:0>(v3517) + extract<31:0>(v3539))
  t461 = (v3541 & 0x1fffff)
  t462 = (extract<31:0>(v3589) & extract<31:0>(v3539))
  t463 = (v3591 + extract<31:0>(v3568))
  t464 = (v3541 | v3599)
  t465 = (v3608 & 0x1fffff)
  t466 = ((((v3533 == 1) ? 0x1 : 0x0) & ((v3653 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3641))
  t467 = zext<?>(v3671)
  t468 = extract<63:56>(v3204)
  t469 = extract<55:48>(v3204)
  t470 = extract<47:40>(v3204)
  t471 = extract<39:32>(v3204)
  t472 = extract<31:24>(v3204)
  t473 = extract<23:16>(v3204)
  t474 = extract<15:8>(v3204)
  t475 = (v3776 - v3756)
  t476 = (extract<31:0>(v3783) + zext<?>(v3792))
  t477 = extract<63:56>(v4568)
  t478 = extract<55:48>(v4568)
  t479 = extract<47:40>(v4568)
  t480 = extract<39:32>(v4568)
  t481 = extract<31:24>(v4568)
  t482 = extract<23:16>(v4568)
  t483 = extract<15:8>(v4568)
  t484 = extract<63:56>(v4608)
  t485 = extract<55:48>(v4608)
  t486 = extract<47:40>(v4608)
  t487 = extract<39:32>(v4608)
  t488 = extract<31:24>(v4608)
  t489 = extract<23:16>(v4608)
  t490 = extract<15:8>(v4608)
  t491 = extract<63:56>(v4688)
  t492 = extract<55:48>(v4688)
  t493 = extract<47:40>(v4688)
  t494 = extract<39:32>(v4688)
  t495 = extract<31:24>(v4688)
  t496 = extract<23:16>(v4688)
  t497 = extract<15:8>(v4688)
  t498 = extract<63:56>(v4841)
  t499 = extract<55:48>(v4841)
  t500 = extract<47:40>(v4841)
  t501 = extract<39:32>(v4841)
  t502 = extract<31:24>(v4841)
  t503 = extract<23:16>(v4841)
  t504 = extract<15:8>(v4841)
  t505 = extract<31:0>(v5090)
  t506 = extract<63:56>(v7459)
  t507 = extract<55:48>(v7459)
  t508 = extract<47:40>(v7459)
  t509 = extract<39:32>(v7459)
  t510 = extract<31:24>(v7459)
  t511 = extract<23:16>(v7459)
  t512 = extract<15:8>(v7459)
  t513 = extract<63:56>(v7566)
  t514 = extract<55:48>(v7566)
  t515 = extract<47:40>(v7566)
  t516 = extract<39:32>(v7566)
  t517 = extract<31:24>(v7566)
  t518 = extract<23:16>(v7566)
  t519 = extract<15:8>(v7566)
  t520 = ((((v7846 == 0) ? 0x1 : 0x0) | 0x1) & 0x95)
  t521 = zext<?>(v7864)
  t522 = (v7865 & 0x1)
  t523 = extract<63:56>(v7262)
  t524 = extract<55:48>(v7262)
  t525 = extract<47:40>(v7262)
  t526 = extract<39:32>(v7262)
  t527 = extract<31:24>(v7262)
  t528 = extract<23:16>(v7262)
  t529 = extract<15:8>(v7262)
  t530 = extract<63:56>(v7408)
  t531 = extract<55:48>(v7408)
  t532 = extract<47:40>(v7408)
  t533 = extract<39:32>(v7408)
  t534 = extract<31:24>(v7408)
  t535 = extract<23:16>(v7408)
  t536 = extract<15:8>(v7408)
  t537 = extract<63:56>(v8039)
  t538 = extract<55:48>(v8039)
  t539 = extract<47:40>(v8039)
  t540 = extract<39:32>(v8039)
  t541 = extract<31:24>(v8039)
  t542 = extract<23:16>(v8039)
  t543 = extract<15:8>(v8039)
  t544 = extract<63:56>(v8052)
  t545 = extract<55:48>(v8052)
  t546 = extract<47:40>(v8052)
  t547 = extract<39:32>(v8052)
  t548 = extract<31:24>(v8052)
  t549 = extract<23:16>(v8052)
  t550 = extract<15:8>(v8052)
  t551 = extract<63:56>(v8127)
  t552 = extract<55:48>(v8127)
  t553 = extract<47:40>(v8127)
  t554 = extract<39:32>(v8127)
  t555 = extract<31:24>(v8127)
  t556 = extract<23:16>(v8127)
  t557 = extract<15:8>(v8127)
  t558 = extract<63:56>(v8590)
  t559 = extract<55:48>(v8590)
  t560 = extract<47:40>(v8590)
  t561 = extract<39:32>(v8590)
  t562 = extract<31:24>(v8590)
  t563 = extract<23:16>(v8590)
  t564 = extract<15:8>(v8590)
  t565 = extract<63:56>(v8594)
  t566 = extract<55:48>(v8594)
  t567 = extract<47:40>(v8594)
  t568 = extract<39:32>(v8594)
  t569 = extract<31:24>(v8594)
  t570 = extract<23:16>(v8594)
  t571 = extract<15:8>(v8594)
  t572 = extract<63:56>(v8614)
  t573 = extract<55:48>(v8614)
  t574 = extract<47:40>(v8614)
  t575 = extract<39:32>(v8614)
  t576 = extract<31:24>(v8614)
  t577 = extract<23:16>(v8614)
  t578 = extract<15:8>(v8614)
  t579 = extract<63:56>(v8610)
  t580 = extract<55:48>(v8610)
  t581 = extract<47:40>(v8610)
  t582 = extract<39:32>(v8610)
  t583 = extract<31:24>(v8610)
  t584 = extract<23:16>(v8610)
  t585 = extract<15:8>(v8610)
  t586 = extract<63:56>(v8568)
  t587 = extract<55:48>(v8568)
  t588 = extract<47:40>(v8568)
  t589 = extract<39:32>(v8568)
  t590 = extract<31:24>(v8568)
  t591 = extract<23:16>(v8568)
  t592 = extract<15:8>(v8568)
  t593 = extract<63:56>(v8624)
  t594 = extract<55:48>(v8624)
  t595 = extract<47:40>(v8624)
  t596 = extract<39:32>(v8624)
  t597 = extract<31:24>(v8624)
  t598 = extract<23:16>(v8624)
  t599 = extract<15:8>(v8624)
  t600 = extract<63:56>(v8602)
  t601 = extract<55:48>(v8602)
  t602 = extract<47:40>(v8602)
  t603 = extract<39:32>(v8602)
  t604 = extract<31:24>(v8602)
  t605 = extract<23:16>(v8602)
  t606 = extract<15:8>(v8602)
  t607 = extract<63:56>(v8812)
  t608 = extract<55:48>(v8812)
  t609 = extract<47:40>(v8812)
  t610 = extract<39:32>(v8812)
  t611 = extract<31:24>(v8812)
  t612 = extract<23:16>(v8812)
  t613 = extract<15:8>(v8812)
  t614 = extract<63:56>(v8782)
  t615 = extract<55:48>(v8782)
  t616 = extract<47:40>(v8782)
  t617 = extract<39:32>(v8782)
  t618 = extract<31:24>(v8782)
  t619 = extract<23:16>(v8782)
  t620 = extract<15:8>(v8782)
  t621 = extract<63:56>(v8806)
  t622 = extract<55:48>(v8806)
  t623 = extract<47:40>(v8806)
  t624 = extract<39:32>(v8806)
  t625 = extract<31:24>(v8806)
  t626 = extract<23:16>(v8806)
  t627 = extract<15:8>(v8806)
  t628 = extract<63:56>(v8775)
  t629 = extract<55:48>(v8775)
  t630 = extract<47:40>(v8775)
  t631 = extract<39:32>(v8775)
  t632 = extract<31:24>(v8775)
  t633 = extract<23:16>(v8775)
  t634 = extract<15:8>(v8775)
  t635 = extract<63:56>(v8827)
  t636 = extract<55:48>(v8827)
  t637 = extract<47:40>(v8827)
  t638 = extract<39:32>(v8827)
  t639 = extract<31:24>(v8827)
  t640 = extract<23:16>(v8827)
  t641 = extract<15:8>(v8827)
  t642 = extract<63:56>(v8824)
  t643 = extract<55:48>(v8824)
  t644 = extract<47:40>(v8824)
  t645 = extract<39:32>(v8824)
  t646 = extract<31:24>(v8824)
  t647 = extract<23:16>(v8824)
  t648 = extract<15:8>(v8824)
  t649 = extract<63:56>(v8596)
  t650 = extract<55:48>(v8596)
  t651 = extract<47:40>(v8596)
  t652 = extract<39:32>(v8596)
  t653 = extract<31:24>(v8596)
  t654 = extract<23:16>(v8596)
  t655 = extract<15:8>(v8596)
  t656 = extract<63:56>(v9019)
  t657 = extract<55:48>(v9019)
  t658 = extract<47:40>(v9019)
  t659 = extract<39:32>(v9019)
  t660 = extract<31:24>(v9019)
  t661 = extract<23:16>(v9019)
  t662 = extract<15:8>(v9019)
  t663 = extract<63:56>(v8815)
  t664 = extract<55:48>(v8815)
  t665 = extract<47:40>(v8815)
  t666 = extract<39:32>(v8815)
  t667 = extract<31:24>(v8815)
  t668 = extract<23:16>(v8815)
  t669 = extract<15:8>(v8815)
  t670 = extract<63:56>(v8821)
  t671 = extract<55:48>(v8821)
  t672 = extract<47:40>(v8821)
  t673 = extract<39:32>(v8821)
  t674 = extract<31:24>(v8821)
  t675 = extract<23:16>(v8821)
  t676 = extract<15:8>(v8821)
  t677 = extract<63:56>(v8809)
  t678 = extract<55:48>(v8809)
  t679 = extract<47:40>(v8809)
  t680 = extract<39:32>(v8809)
  t681 = extract<31:24>(v8809)
  t682 = extract<23:16>(v8809)
  t683 = extract<15:8>(v8809)
  t684 = extract<63:56>(v9776)
  t685 = extract<55:48>(v9776)
  t686 = extract<47:40>(v9776)
  t687 = extract<39:32>(v9776)
  t688 = extract<31:24>(v9776)
  t689 = extract<23:16>(v9776)
  t690 = extract<15:8>(v9776)
  t691 = extract<63:56>(v9789)
  t692 = extract<55:48>(v9789)
  t693 = extract<47:40>(v9789)
  t694 = extract<39:32>(v9789)
  t695 = extract<31:24>(v9789)
  t696 = extract<23:16>(v9789)
  t697 = extract<15:8>(v9789)
  t698 = extract<63:56>(v9815)
  t699 = extract<55:48>(v9815)
  t700 = extract<47:40>(v9815)
  t701 = extract<39:32>(v9815)
  t702 = extract<31:24>(v9815)
  t703 = extract<23:16>(v9815)
  t704 = extract<15:8>(v9815)
  t705 = extract<63:56>(v9841)
  t706 = extract<55:48>(v9841)
  t707 = extract<47:40>(v9841)
  t708 = extract<39:32>(v9841)
  t709 = extract<31:24>(v9841)
  t710 = extract<23:16>(v9841)
  t711 = extract<15:8>(v9841)
  t712 = extract<63:56>(v9854)
  t713 = extract<55:48>(v9854)
  t714 = extract<47:40>(v9854)
  t715 = extract<39:32>(v9854)
  t716 = extract<31:24>(v9854)
  t717 = extract<23:16>(v9854)
  t718 = extract<15:8>(v9854)
  t719 = extract<63:56>(v9867)
  t720 = extract<55:48>(v9867)
  t721 = extract<47:40>(v9867)
  t722 = extract<39:32>(v9867)
  t723 = extract<31:24>(v9867)
  t724 = extract<23:16>(v9867)
  t725 = extract<15:8>(v9867)
  t726 = extract<63:56>(v9893)
  t727 = extract<55:48>(v9893)
  t728 = extract<47:40>(v9893)
  t729 = extract<39:32>(v9893)
  t730 = extract<31:24>(v9893)
  t731 = extract<23:16>(v9893)
  t732 = extract<15:8>(v9893)
  t733 = extract<63:56>(v9906)
  t734 = extract<55:48>(v9906)
  t735 = extract<47:40>(v9906)
  t736 = extract<39:32>(v9906)
  t737 = extract<31:24>(v9906)
  t738 = extract<23:16>(v9906)
  t739 = extract<15:8>(v9906)
  t740 = extract<63:56>(v10013)
  t741 = extract<55:48>(v10013)
  t742 = extract<47:40>(v10013)
  t743 = extract<39:32>(v10013)
  t744 = extract<31:24>(v10013)
  t745 = extract<23:16>(v10013)
  t746 = extract<15:8>(v10013)
  t747 = extract<31:0>(v9613)
  t748 = (v10457 - v10448)
  t749 = (extract<31:0>(v10466) + zext<?>(v10475))
  t750 = extract<63:56>(v11443)
  t751 = extract<55:48>(v11443)
  t752 = extract<47:40>(v11443)
  t753 = extract<39:32>(v11443)
  t754 = extract<31:24>(v11443)
  t755 = extract<23:16>(v11443)
  t756 = extract<15:8>(v11443)
  t757 = (v11538 - v11545)
  t758 = (extract<31:0>(v11574) & extract<31:0>(v11485))
  t759 = extract<63:56>(v11577)
  t760 = extract<55:48>(v11577)
  t761 = extract<47:40>(v11577)
  t762 = extract<39:32>(v11577)
  t763 = extract<31:24>(v11576)
  t764 = extract<23:16>(v11576)
  t765 = extract<15:8>(v11576)
  t766 = extract<63:56>(v12065)
  t767 = extract<55:48>(v12065)
  t768 = extract<47:40>(v12065)
  t769 = extract<39:32>(v12065)
  t770 = extract<31:24>(v12065)
  t771 = extract<23:16>(v12065)
  t772 = extract<15:8>(v12065)
  t773 = extract<31:0>(v12330)
  t774 = extract<63:56>(v13157)
  t775 = extract<55:48>(v13157)
  t776 = extract<47:40>(v13157)
  t777 = extract<39:32>(v13157)
  t778 = extract<31:24>(v13157)
  t779 = extract<23:16>(v13157)
  t780 = extract<15:8>(v13157)
  t781 = extract<63:56>(v13736)
  t782 = extract<55:48>(v13736)
  t783 = extract<47:40>(v13736)
  t784 = extract<39:32>(v13736)
  t785 = extract<31:24>(v13736)
  t786 = extract<23:16>(v13736)
  t787 = extract<15:8>(v13736)
  t788 = extract<63:56>(v13345)
  t789 = extract<55:48>(v13345)
  t790 = extract<47:40>(v13345)
  t791 = extract<39:32>(v13345)
  t792 = extract<31:24>(v13345)
  t793 = extract<23:16>(v13345)
  t794 = extract<15:8>(v13345)
  t795 = extract<63:56>(v13468)
  t796 = extract<55:48>(v13468)
  t797 = extract<47:40>(v13468)
  t798 = extract<39:32>(v13468)
  t799 = extract<31:24>(v13468)
  t800 = extract<23:16>(v13468)
  t801 = extract<15:8>(v13468)
  t802 = extract<63:56>(v13673)
  t803 = extract<55:48>(v13673)
  t804 = extract<47:40>(v13673)
  t805 = extract<39:32>(v13673)
  t806 = extract<31:24>(v13673)
  t807 = extract<23:16>(v13673)
  t808 = extract<15:8>(v13673)
  t809 = extract<63:56>(v14096)
  t810 = extract<55:48>(v14096)
  t811 = extract<47:40>(v14096)
  t812 = extract<39:32>(v14096)
  t813 = extract<31:24>(v14096)
  t814 = extract<23:16>(v14096)
  t815 = extract<15:8>(v14096)
  t816 = extract<63:56>(v14410)
  t817 = extract<55:48>(v14410)
  t818 = extract<47:40>(v14410)
  t819 = extract<39:32>(v14410)
  t820 = extract<31:24>(v14410)
  t821 = extract<23:16>(v14410)
  t822 = extract<15:8>(v14410)
  t823 = extract<63:56>(v14718)
  t824 = extract<55:48>(v14718)
  t825 = extract<47:40>(v14718)
  t826 = extract<39:32>(v14718)
  t827 = extract<31:24>(v14718)
  t828 = extract<23:16>(v14718)
  t829 = extract<15:8>(v14718)
  t830 = extract<63:56>(v14722)
  t831 = extract<55:48>(v14722)
  t832 = extract<47:40>(v14722)
  t833 = extract<39:32>(v14722)
  t834 = extract<31:24>(v14722)
  t835 = extract<23:16>(v14722)
  t836 = extract<15:8>(v14722)
  t837 = extract<63:56>(v14742)
  t838 = extract<55:48>(v14742)
  t839 = extract<47:40>(v14742)
  t840 = extract<39:32>(v14742)
  t841 = extract<31:24>(v14742)
  t842 = extract<23:16>(v14742)
  t843 = extract<15:8>(v14742)
  t844 = extract<63:56>(v14696)
  t845 = extract<55:48>(v14696)
  t846 = extract<47:40>(v14696)
  t847 = extract<39:32>(v14696)
  t848 = extract<31:24>(v14696)
  t849 = extract<23:16>(v14696)
  t850 = extract<15:8>(v14696)
  t851 = extract<63:56>(v14752)
  t852 = extract<55:48>(v14752)
  t853 = extract<47:40>(v14752)
  t854 = extract<39:32>(v14752)
  t855 = extract<31:24>(v14752)
  t856 = extract<23:16>(v14752)
  t857 = extract<15:8>(v14752)
  t858 = extract<63:56>(v14730)
  t859 = extract<55:48>(v14730)
  t860 = extract<47:40>(v14730)
  t861 = extract<39:32>(v14730)
  t862 = extract<31:24>(v14730)
  t863 = extract<23:16>(v14730)
  t864 = extract<15:8>(v14730)
  t865 = extract<63:56>(v14878)
  t866 = extract<55:48>(v14878)
  t867 = extract<47:40>(v14878)
  t868 = extract<39:32>(v14878)
  t869 = extract<31:24>(v14878)
  t870 = extract<23:16>(v14878)
  t871 = extract<15:8>(v14878)
  t872 = extract<31:0>(v15020)
  t873 = -(v15067)
  t874 = extract<63:56>(v14724)
  t875 = extract<55:48>(v14724)
  t876 = extract<47:40>(v14724)
  t877 = extract<39:32>(v14724)
  t878 = extract<31:24>(v14724)
  t879 = extract<23:16>(v14724)
  t880 = extract<15:8>(v14724)
  t881 = extract<7:0>(v15148)
  t882 = (0x2 * extract<7:0>(v15148))
  t883 = (0x3 * extract<7:0>(v15148))
  t884 = (0x4 * extract<7:0>(v15148))
  t885 = (0x5 * extract<7:0>(v15148))
  t886 = (0x6 * extract<7:0>(v15148))
  t887 = (0x7 * extract<7:0>(v15148))
  t888 = (0x8 * extract<7:0>(v15148))
  t889 = (0x9 * extract<7:0>(v15148))
  t890 = (0xa * extract<7:0>(v15148))
  t891 = (0xb * extract<7:0>(v15148))
  t892 = (0xc * extract<7:0>(v15148))
  t893 = (0xd * extract<7:0>(v15148))
  t894 = (0xe * extract<7:0>(v15148))
  t895 = (0xf * extract<7:0>(v15148))
  t896 = (0x10 * extract<7:0>(v15148))
  t897 = (0x11 * extract<7:0>(v15148))
  t898 = (0x12 * extract<7:0>(v15148))
  t899 = (0x13 * extract<7:0>(v15148))
  t900 = (0x14 * extract<7:0>(v15148))
  t901 = (0x15 * extract<7:0>(v15148))
  t902 = (0x16 * extract<7:0>(v15148))
  t903 = (0x17 * extract<7:0>(v15148))
  t904 = (0x18 * extract<7:0>(v15148))
  t905 = (0x19 * extract<7:0>(v15148))
  t906 = (0x1a * extract<7:0>(v15148))
  t907 = (0x1b * extract<7:0>(v15148))
  t908 = (0x1c * extract<7:0>(v15148))
  t909 = (0x1d * extract<7:0>(v15148))
  t910 = (0x1e * extract<7:0>(v15148))
  t911 = (0x1f * extract<7:0>(v15148))
  t912 = (0x20 * extract<7:0>(v15148))
  t913 = (0x21 * extract<7:0>(v15148))
  t914 = (0x22 * extract<7:0>(v15148))
  t915 = (0x23 * extract<7:0>(v15148))
  t916 = (0x24 * extract<7:0>(v15148))
  t917 = (0x25 * extract<7:0>(v15148))
  t918 = (0x26 * extract<7:0>(v15148))
  t919 = (0x27 * extract<7:0>(v15148))
  t920 = (0x28 * extract<7:0>(v15148))
  t921 = (0x29 * extract<7:0>(v15148))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18002488b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d0bcc8: mov rbp, rsp
    rbp = v2791;

    // 0x180d0bcd2: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x180d0bcda: mov rcx, qword ptr [r12 + 0x1a8]
    rcx = v2752;

    // 0x180d0bd1b: mov rbx, r8
    rbx = v2859;

    // 0x180d0bd21: mov rdx, rbx
    rdx = v2863;

    // 0x180d0bd66: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x180d0bd6f: sub rdx, rdi
    rdx = t1;

    // 0x180d0bd7f: add r11, rdx
    r11 = t2;

    // 0x180d0bd82: sub r11, r9
    r11 = t3;

    // 0x180d0bd85: sub r11, rax
    r11 = v2982;

    // 0x180d0bd92: add r10, r11
    r10 = t4;

    // 0x180d0bdad: add rax, r9
    rax = v2819;

    // 0x180d0bdc0: sub r9, r10
    r9 = v3048;

    // 0x180d0bdd3: add rax, r10
    rax = v3074;

    // 0x180d0bdda: add rax, r11
    rax = v3082;

    // 0x180d0bde4: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x180d0be01: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x180d0be0a: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x180d0be16: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x180d0be22: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x180d0be2e: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x180d0be36: mov r9, qword ptr [r12 + 0xc8]
    r9 = v2051;

    // 0x180d0be45: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x180d0be54: mov r9, qword ptr [r12 + 0x138]
    r9 = v2053;

    // 0x180d0be81: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x180d0be90: mov r9, qword ptr [r12 + 0x178]
    r9 = v2057;

    // 0x180d0bed0: mov r10, rbx
    r10 = v2863;

    // 0x180d0bef0: add r10, rdx
    r10 = t5;

    // 0x180d0bef7: sub r10, r9
    r10 = t6;

    // 0x180d0befa: sub r10, rax
    r10 = v3375;

    // 0x180d0bf07: add rdx, r10
    rdx = t7;

    // 0x180d0bf0a: add rax, r9
    rax = v3327;

    // 0x180d0bf25: sub r9, rdx
    r9 = v3433;

    // 0x180d0bf38: add rax, rdx
    rax = v3459;

    // 0x180d0bf3f: add rax, r10
    rax = v3467;

    // 0x180d0bf54: lea eax, [rsi + 8]
    rax = t8;

    // 0x180d0bf5c: and eax, edx
    rax = t9;

    // 0x180d0bf5e: mov r9, rsi
    r9 = v3204;

    // 0x180d0bf61: shr r9, 0x15
    r9 = t10;

    // 0x180d0bf6a: setb dl
    rdx = t11;

    // 0x180d0bf6d: add r9d, edx
    r9 = t12;

    // 0x180d0bf70: mov r10, r9
    r10 = v3542;

    // 0x180d0bf73: shl r10, 0x15
    r10 = t13;

    // 0x180d0bf77: or rax, r10
    rax = t14;

    // 0x180d0bf7a: mov r10, rsi
    r10 = v3204;

    // 0x180d0bf7d: shr r10, 0x2a
    r10 = t15;

    // 0x180d0bf8b: sete r11b
    r11 = t16;

    // 0x180d0bf8f: and r11d, edx
    r11 = t17;

    // 0x180d0bf92: add r11d, r10d
    r11 = t18;

    // 0x180d0bf95: or r9d, r11d
    r9 = t19;

    // 0x180d0bf98: shl r11, 0x2a
    r11 = t20;

    // 0x180d0bfa6: and rax, r10
    rax = t21;

    // 0x180d0bfa9: or rax, r11
    rax = t22;

    // 0x180d0bfac: mov r10, rsi
    r10 = v3204;

    // 0x180d0bfaf: shr r10, 0x3f
    r10 = t23;

    // 0x180d0bfba: sete r9b
    r9 = t24;

    // 0x180d0bfbe: and dl, r9b
    rdx = t25;

    // 0x180d0bfc1: xor dl, r10b
    rdx = t26;

    // 0x180d0bfc4: movzx edx, dl
    rdx = t27;

    // 0x180d0bfc7: shl rdx, 0x3f
    rdx = t28;

    // 0x180d0bfcb: btr rax, 0x3f
    rax = t29;

    // 0x180d0bfd0: or rax, rdx
    rax = t30;

    // 0x180d0bfd3: mov r10, r8
    r10 = v2859;

    // 0x180d0bfd6: sub r10, rax
    r10 = t31;

    // 0x180d0bfd9: mov r12, r13
    r12 = v2857;

    // 0x180d0bfe4: add r10, rax
    r10 = v3685;

    // 0x180d0bfe7: mov r13, qword ptr [rbp - 0x10]
    r13 = v2944;

    // 0x180d0bfeb: sub r13, r10
    r13 = t32;

    // 0x180d0c000: mov rax, rsi
    rax = v3204;

    // 0x180d0c003: and rax, r11
    rax = t33;

    // 0x180d0c006: lea r9, [rsi + 8]
    r9 = t34;

    // 0x180d0c011: and r9, r11
    r9 = t35;

    // 0x180d0c014: shr rsi, 0x25
    rsi = t36;

    // 0x180d0c01b: adc esi, 0
    rsi = t37;

    // 0x180d0c01e: shl rsi, 0x25
    rsi = t38;

    // 0x180d0c022: sub r9, r10
    r9 = t39;

    // 0x180d0c025: add r9, rsi
    r9 = t40;

    // 0x180d0c059: sub rdx, rax
    rdx = v3870;

    // 0x180d0c06c: add rsi, rax
    rsi = v3896;

    // 0x180d0c073: add rsi, r11
    rsi = v3904;

    // 0x180d0c087: mov r12, rcx
    r12 = v2815;

    // 0x180d0c0a1: mov rax, qword ptr [rbp - 0x98]
    rax = v2912;

    // 0x180d0c0a8: or rax, r15
    rax = v3972;

    // 0x180d0c0af: imul rcx, rax
    rcx = v3964;

    // 0x180d0c0b3: mov rsi, rcx
    rsi = v3992;

    // 0x180d0c0c0: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3271;

    // 0x180d0c0c7: mov r11, rbx
    r11 = v4000;

    // 0x180d0c0ca: xor r11, r8
    r11 = v3998;

    // 0x180d0c0d1: mov rcx, r11
    rcx = v4011;

    // 0x180d0c0d8: mov rax, r11
    rax = v4011;

    // 0x180d0c0fa: mov r8, rbx
    r8 = v4000;

    // 0x180d0c0fd: mov rsi, rbx
    rsi = v4000;

    // 0x180d0c100: xor r8, rdx
    r8 = v4070;

    // 0x180d0c107: mov rcx, r8
    rcx = v4083;

    // 0x180d0c10e: mov r11, r8
    r11 = v4083;

    // 0x180d0c139: xor rbx, r11
    rbx = v4140;

    // 0x180d0c140: mov rcx, rbx
    rcx = v4149;

    // 0x180d0c147: mov rdx, rbx
    rdx = v4149;

    // 0x180d0c165: mov rbx, rsi
    rbx = v4074;

    // 0x180d0c168: xor rbx, r11
    rbx = v4196;

    // 0x180d0c16f: mov rcx, rbx
    rcx = v4207;

    // 0x180d0c176: mov r14, rbx
    r14 = v4207;

    // 0x180d0c1a4: sub r9, qword ptr [rbp - 0x10]
    r9 = v3822;

    // 0x180d0c1c5: mov rbx, rsi
    rbx = v4074;

    // 0x180d0c1c8: xor rbx, r11
    rbx = v4311;

    // 0x180d0c1cf: mov rcx, rbx
    rcx = v4322;

    // 0x180d0c1d6: mov r14, rbx
    r14 = v4322;

    // 0x180d0c208: mov rdi, rax
    rdi = v4393;

    // 0x180d0c21c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3191;

    // 0x180d0c220: mov r11, rsi
    r11 = v4415;

    // 0x180d0c223: xor r11, rdx
    r11 = t41;

    // 0x180d0c226: imul r11, rdx
    r11 = t42;

    // 0x180d0c22a: mov rcx, r11
    rcx = v4426;

    // 0x180d0c22d: shr rcx, 0x3c
    rcx = t43;

    // 0x180d0c231: mov rax, r11
    rax = v4426;

    // 0x180d0c234: shr rax, 0x20
    rax = t44;

    // 0x180d0c238: shr rax, cl
    rax = t45;

    // 0x180d0c23b: xor rax, r11
    rax = t46;

    // 0x180d0c248: mov r14, rsi
    r14 = v4415;

    // 0x180d0c24b: xor r14, rbx
    r14 = t47;

    // 0x180d0c24e: imul r14, rbx
    r14 = t48;

    // 0x180d0c252: mov rcx, r14
    rcx = v4473;

    // 0x180d0c255: shr rcx, 0x3c
    rcx = t49;

    // 0x180d0c259: mov r11, r14
    r11 = v4473;

    // 0x180d0c25c: shr r11, 0x20
    r11 = t50;

    // 0x180d0c260: shr r11, cl
    r11 = t51;

    // 0x180d0c263: imul rax, rdx
    rax = t52;

    // 0x180d0c267: xor r11, r14
    r11 = t53;

    // 0x180d0c26a: imul r11, rbx
    r11 = t54;

    // 0x180d0c26e: xor r11, rax
    r11 = t55;

    // 0x180d0c27b: mov rbx, rsi
    rbx = v4415;

    // 0x180d0c27e: mov r13, rsi
    r13 = v4415;

    // 0x180d0c281: xor rbx, rdx
    rbx = t56;

    // 0x180d0c284: imul rbx, rdx
    rbx = t57;

    // 0x180d0c288: mov rcx, rbx
    rcx = v4537;

    // 0x180d0c28b: shr rcx, 0x3c
    rcx = t58;

    // 0x180d0c28f: mov r14, rbx
    r14 = v4537;

    // 0x180d0c292: shr r14, 0x20
    r14 = t59;

    // 0x180d0c296: shr r14, cl
    r14 = t60;

    // 0x180d0c2a3: xor rcx, r11
    rcx = t61;

    // 0x180d0c2a6: mov rsi, rcx
    rsi = v4568;

    // 0x180d0c2b0: xor r14, rbx
    r14 = t62;

    // 0x180d0c2b3: imul r14, rdx
    r14 = t63;

    // 0x180d0c2b7: xor r14, rax
    r14 = t64;

    // 0x180d0c2c4: xor rcx, r14
    rcx = t65;

    // 0x180d0c2c7: mov r14, rcx
    r14 = v4608;

    // 0x180d0c2db: mov r11, r13
    r11 = v4528;

    // 0x180d0c2de: xor r11, rdx
    r11 = t66;

    // 0x180d0c2e1: imul r11, rdx
    r11 = t67;

    // 0x180d0c2e5: mov rcx, r11
    rcx = v4639;

    // 0x180d0c2e8: shr rcx, 0x3c
    rcx = t68;

    // 0x180d0c2ec: mov rbx, r11
    rbx = v4639;

    // 0x180d0c2ef: shr rbx, 0x20
    rbx = t69;

    // 0x180d0c2f3: shr rbx, cl
    rbx = t70;

    // 0x180d0c2f6: xor rbx, r11
    rbx = t71;

    // 0x180d0c2f9: imul rbx, rdx
    rbx = t72;

    // 0x180d0c2fd: xor rbx, rax
    rbx = t73;

    // 0x180d0c30a: xor rcx, rbx
    rcx = t74;

    // 0x180d0c30d: mov r11, rcx
    r11 = v4688;

    // 0x180d0c31b: mov r15, r12
    r15 = v3944;

    // 0x180d0c321: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2857;

    // 0x180d0c338: sub rdx, r8
    rdx = v4736;

    // 0x180d0c33f: mov rcx, r14
    rcx = v4615;

    // 0x180d0c342: or rcx, rsi
    rcx = t75;

    // 0x180d0c345: or rcx, r11
    rcx = t76;

    // 0x180d0c34d: sete cl
    rcx = t77;

    // 0x180d0c352: mov rsi, rcx
    rsi = v4770;

    // 0x180d0c366: mov r11, r13
    r11 = v4528;

    // 0x180d0c369: xor r11, rdi
    r11 = t78;

    // 0x180d0c36c: imul r11, rdi
    r11 = t79;

    // 0x180d0c370: mov rcx, r11
    rcx = v4801;

    // 0x180d0c373: shr rcx, 0x3c
    rcx = t80;

    // 0x180d0c377: mov rbx, r11
    rbx = v4801;

    // 0x180d0c37a: shr rbx, 0x20
    rbx = t81;

    // 0x180d0c37e: shr rbx, cl
    rbx = t82;

    // 0x180d0c381: xor rbx, r11
    rbx = t83;

    // 0x180d0c384: imul rbx, rdi
    rbx = t84;

    // 0x180d0c388: xor rbx, rax
    rbx = t85;

    // 0x180d0c392: add rdx, r8
    rdx = v4708;

    // 0x180d0c395: mov rax, rbx
    rax = v4841;

    // 0x180d0c398: sub rax, rdx
    rax = v4867;

    // 0x180d0c3a5: add rdi, rax
    rdi = t86;

    // 0x180d0c3b2: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3489;

    // 0x180d0c3b6: mov r8, rbx
    r8 = v4889;

    // 0x180d0c3b9: xor r8, rax
    r8 = v4887;

    // 0x180d0c3c0: mov rcx, r8
    rcx = v4900;

    // 0x180d0c3c7: mov r11, r8
    r11 = v4900;

    // 0x180d0c3d5: add rdi, rdx
    rdi = v4859;

    // 0x180d0c3ed: mov rdx, rbx
    rdx = v4889;

    // 0x180d0c3f0: xor rdx, rax
    rdx = v4963;

    // 0x180d0c3f7: mov rcx, rdx
    rcx = v4974;

    // 0x180d0c3fe: mov r8, rdx
    r8 = v4974;

    // 0x180d0c419: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2942;

    // 0x180d0c42a: sub r12, rdi
    r12 = v5036;

    // 0x180d0c452: sete r14b
    r14 = t87;

    // 0x180d0c464: mov rdx, rbx
    rdx = v4889;

    // 0x180d0c467: xor rdx, rax
    rdx = v5096;

    // 0x180d0c46e: mov rcx, rdx
    rcx = v5107;

    // 0x180d0c475: mov r8, rdx
    r8 = v5107;

    // 0x180d0c4a2: mov r13, rcx
    r13 = v5181;

    // 0x180d0c4b3: mov r8, rbx
    r8 = v4889;

    // 0x180d0c4b6: mov rdi, rbx
    rdi = v4889;

    // 0x180d0c4b9: xor r8, rdx
    r8 = v5196;

    // 0x180d0c4c0: mov rcx, r8
    rcx = v5209;

    // 0x180d0c4c7: mov rbx, r8
    rbx = v5209;

    // 0x180d0c4d1: mov rax, qword ptr [rbp - 0x10]
    rax = v3737;

    // 0x180d0c4d5: add rax, r10
    rax = v3719;

    // 0x180d0c4df: mov edx, r14d
    rdx = t88;

    // 0x180d0c4e2: and dl, r13b
    rdx = t89;

    // 0x180d0c4e5: and dl, sil
    rdx = t89;

    // 0x180d0c515: mov r10, rdi
    r10 = v5200;

    // 0x180d0c518: xor r10, r8
    r10 = v5321;

    // 0x180d0c51f: mov rcx, r10
    rcx = v5332;

    // 0x180d0c526: mov rbx, r10
    rbx = v5332;

    // 0x180d0c545: mov rax, rbx
    rax = v5374;

    // 0x180d0c548: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4933;

    // 0x180d0c54c: sub rax, rbx
    rax = v5392;

    // 0x180d0c54f: mov rdi, r12
    rdi = v5059;

    // 0x180d0c556: sub rax, r12
    rax = v5396;

    // 0x180d0c563: mov r11, rsi
    r11 = v5361;

    // 0x180d0c566: xor r11, r10
    r11 = v5425;

    // 0x180d0c56d: mov rcx, r11
    rcx = v5436;

    // 0x180d0c574: mov r8, r11
    r8 = v5436;

    // 0x180d0c59c: mov r11, rsi
    r11 = v5361;

    // 0x180d0c59f: xor r11, r10
    r11 = v5486;

    // 0x180d0c5a6: mov rcx, r11
    rcx = v5497;

    // 0x180d0c5ad: mov rax, r11
    rax = v5497;

    // 0x180d0c5d2: mov r12, qword ptr [rbp - 0x30]
    r12 = v3029;

    // 0x180d0c5dd: add rdx, rbx
    rdx = v5394;

    // 0x180d0c5ea: sub r10, rdx
    r10 = v5582;

    // 0x180d0c616: mov r11, rsi
    r11 = v5361;

    // 0x180d0c619: xor r11, r8
    r11 = v5628;

    // 0x180d0c620: mov rcx, r11
    rcx = v5639;

    // 0x180d0c627: mov r15, r11
    r15 = v5639;

    // 0x180d0c659: mov r11, rsi
    r11 = v5361;

    // 0x180d0c663: xor r11, r8
    r11 = v5705;

    // 0x180d0c66a: mov rcx, r11
    rcx = v5727;

    // 0x180d0c671: mov r15, r11
    r15 = v5727;

    // 0x180d0c685: mov r13, qword ptr [rbp - 0x88]
    r13 = v3312;

    // 0x180d0c68c: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3916;

    // 0x180d0c6c5: xor rsi, r15
    rsi = v5826;

    // 0x180d0c6cc: mov rcx, rsi
    rcx = v5835;

    // 0x180d0c6d3: mov r12, rsi
    r12 = v5835;

    // 0x180d0c6e7: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4040;

    // 0x180d0c6fc: sub r12, qword ptr [rbp - 0x18]
    r12 = v5892;

    // 0x180d0c700: sub r12, qword ptr [rbp - 0x48]
    r12 = v5899;

    // 0x180d0c704: sub r12, r9
    r12 = v5907;

    // 0x180d0c707: sub r12, r10
    r12 = v5915;

    // 0x180d0c717: add rdx, qword ptr [rbp - 0xe8]
    rdx = v3113;

    // 0x180d0c71e: add rdx, r10
    rdx = v5941;

    // 0x180d0c73d: add rcx, rax
    rcx = v5959;

    // 0x180d0c747: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3029;

    // 0x180d0c755: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3944;

    // 0x180d0c782: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5181;

    // 0x180d0c79a: or rax, qword ptr [rbp - 0x98]
    rax = v2912;

    // 0x180d0c7a5: or rax, rdx
    rax = v6151;

    // 0x180d0c7a8: or rax, r14
    rax = v6169;

    // 0x180d0c7b5: imul rcx, rax
    rcx = v6183;

    // 0x180d0c7c3: mul rdx
    rax = v6189;

    // 0x180d0c7c6: add rdx, rcx
    rdx = v6185;

    // 0x180d0c7e3: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3139;

    // 0x180d0c7eb: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3126;

    // 0x180d0c7fa: add rdx, rsi
    rdx = v6232;

    // 0x180d0c7fd: add rdx, rcx
    rdx = v6226;

    // 0x180d0c804: mov r12, qword ptr [rbp - 0x28]
    r12 = v3489;

    // 0x180d0c80b: mov r13, qword ptr [rbp - 0x88]
    r13 = v3312;

    // 0x180d0c829: mov rax, r12
    rax = v6279;

    // 0x180d0c830: mov rcx, r13
    rcx = v6283;

    // 0x180d0c859: or rdx, rsi
    rdx = v6400;

    // 0x180d0c863: mov r9, r13
    r9 = v6283;

    // 0x180d0c8c8: or rdx, rax
    rdx = v6607;

    // 0x180d0c8cb: mov r9, r13
    r9 = v6283;

    // 0x180d0c8d2: mov rax, qword ptr [rbp - 0x28]
    rax = v3489;

    // 0x180d0c920: btr rdx, 0x3f
    rdx = v6614;

    // 0x180d0c925: or rdx, rax
    rdx = v6756;

    // 0x180d0c928: mov rax, qword ptr [rbp - 0xb8]
    rax = v4770;

    // 0x180d0c92f: or rax, qword ptr [rbp - 0xc8]
    rax = v4718;

    // 0x180d0c936: or rax, qword ptr [rbp - 0xc0]
    rax = v4393;

    // 0x180d0c947: mov r8, qword ptr [rbp - 0x78]
    r8 = v3152;

    // 0x180d0c94b: imul rsi, r8
    rsi = t90;

    // 0x180d0c94f: sub r8, rdx
    r8 = v6791;

    // 0x180d0c952: mov rcx, r8
    rcx = v6797;

    // 0x180d0c959: add rdx, rcx
    rdx = v6807;

    // 0x180d0c95c: sub rsi, rdx
    rsi = v6793;

    // 0x180d0c95f: mov r15, qword ptr [rbp - 0x100]
    r15 = v5046;

    // 0x180d0c96a: add rcx, rsi
    rcx = v6829;

    // 0x180d0c96d: sub r8, rcx
    r8 = v6797;

    // 0x180d0c970: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3489;

    // 0x180d0c974: mov r10, rdi
    r10 = v6849;

    // 0x180d0c984: mov rbx, r13
    rbx = v6283;

    // 0x180d0c987: mov r11, r13
    r11 = v6283;

    // 0x180d0c990: mov r13, rdi
    r13 = v6849;

    // 0x180d0c993: mov r14, rdi
    r14 = v6849;

    // 0x180d0c996: sub r13, rbx
    r13 = v6881;

    // 0x180d0c999: mov rdi, rbx
    rdi = v6862;

    // 0x180d0c99f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5539;

    // 0x180d0c9ae: add r9, r8
    r9 = v6904;

    // 0x180d0c9b1: mov r12, qword ptr [rbp - 0x18]
    r12 = v5969;

    // 0x180d0c9b5: or r12, qword ptr [rbp - 0x10]
    r12 = v5592;

    // 0x180d0c9b9: mov rbx, r14
    rbx = v6883;

    // 0x180d0c9c0: mov r14, rdi
    r14 = v6893;

    // 0x180d0c9d7: sub r13, rdx
    r13 = v6895;

    // 0x180d0c9de: add r13, rbx
    r13 = v6993;

    // 0x180d0c9e1: sub r13, rsi
    r13 = v7000;

    // 0x180d0c9e4: sub r13, r8
    r13 = v7008;

    // 0x180d0c9eb: add r13, r9
    r13 = v6910;

    // 0x180d0c9f2: mov r13, qword ptr [rbp - 0x90]
    r13 = v3178;

    // 0x180d0c9f9: mov r8, qword ptr [rbp - 0xf0]
    r8 = v5361;

    // 0x180d0ca00: sub r13, r8
    r13 = v7047;

    // 0x180d0ca03: mov rdx, rax
    rdx = v6782;

    // 0x180d0ca18: sub rsi, rdx
    rsi = v7067;

    // 0x180d0ca1f: add rsi, rdx
    rsi = v7061;

    // 0x180d0ca22: add r8, rsi
    r8 = v7083;

    // 0x180d0ca25: mov rdx, r13
    rdx = v7051;

    // 0x180d0ca28: sub rdx, rsi
    rdx = v7099;

    // 0x180d0ca2f: add r8, rdx
    r8 = v7109;

    // 0x180d0ca32: add rdx, rsi
    rdx = v7083;

    // 0x180d0ca3c: add rdx, r8
    rdx = v7113;

    // 0x180d0ca50: mov r8, qword ptr [rbp - 0x38]
    r8 = v3191;

    // 0x180d0ca54: imul rdx, r8
    rdx = t91;

    // 0x180d0ca58: mov r9, qword ptr [rbp - 0x150]
    r9 = v3204;

    // 0x180d0ca5f: sub r8, r9
    r8 = t92;

    // 0x180d0ca62: mov rsi, rax
    rsi = v6782;

    // 0x180d0ca69: sub rdx, r9
    rdx = t93;

    // 0x180d0ca6c: sub rdx, rsi
    rdx = v7184;

    // 0x180d0ca73: add rdx, rsi
    rdx = v7180;

    // 0x180d0ca76: add r9, rdx
    r9 = v7168;

    // 0x180d0ca79: sub r8, rdx
    r8 = v7170;

    // 0x180d0ca80: mov r13, rcx
    r13 = v6902;

    // 0x180d0ca83: add r9, r8
    r9 = v7212;

    // 0x180d0ca86: add r8, rdx
    r8 = v7204;

    // 0x180d0ca90: add r8, r9
    r8 = v7234;

    // 0x180d0ca9d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3944;

    // 0x180d0cab4: xor rdx, qword ptr [rbp - 0xd8]
    rdx = t94;

    // 0x180d0cac5: mov r10, qword ptr [rbp - 0x168]
    r10 = v3206;

    // 0x180d0cacc: imul r9, r10
    r9 = t95;

    // 0x180d0cad0: sub r10, rdx
    r10 = t96;

    // 0x180d0cad3: mov rsi, rax
    rsi = v6782;

    // 0x180d0cada: sub r9, rdx
    r9 = t97;

    // 0x180d0cadd: sub r9, rsi
    r9 = v7320;

    // 0x180d0cae4: add r9, rsi
    r9 = v7316;

    // 0x180d0cae7: sub r10, r9
    r10 = v7306;

    // 0x180d0caea: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3232;

    // 0x180d0caf1: sub r14, rdx
    r14 = t98;

    // 0x180d0caf4: mov rdi, r14
    rdi = v7358;

    // 0x180d0caf7: sub rdi, r9
    rdi = v7366;

    // 0x180d0cafa: add r9, rdx
    r9 = v7291;

    // 0x180d0cb01: add r9, r10
    r9 = v7376;

    // 0x180d0cb04: sub rdi, r10
    rdi = v7368;

    // 0x180d0cb0b: add rdi, r9
    rdi = v7388;

    // 0x180d0cb0e: mov r9, qword ptr [rbp - 0x40]
    r9 = v6151;

    // 0x180d0cb12: or r9, r13
    r9 = v7416;

    // 0x180d0cb15: or r9, r12
    r9 = v7418;

    // 0x180d0cb26: imul r10, r9
    r10 = v7443;

    // 0x180d0cb37: imul rsi, qword ptr [rbp - 0x170]
    rsi = v3219;

    // 0x180d0cb54: sub r10, rdx
    r10 = t99;

    // 0x180d0cb57: sub r10, rax
    r10 = v7487;

    // 0x180d0cb64: add r11, r10
    r11 = t100;

    // 0x180d0cb67: mov r10, r13
    r10 = v7232;

    // 0x180d0cb6a: or r10, r15
    r10 = v6827;

    // 0x180d0cb6d: mov r9, r15
    r9 = v6827;

    // 0x180d0cb74: add rdx, rax
    rdx = v7291;

    // 0x180d0cb77: mov rcx, r14
    rcx = v7358;

    // 0x180d0cb7a: sub rcx, rax
    rcx = v7536;

    // 0x180d0cb7d: add rdx, r11
    rdx = v7528;

    // 0x180d0cb80: sub rcx, r11
    rcx = v7538;

    // 0x180d0cb87: add rcx, rdx
    rcx = v7546;

    // 0x180d0cb91: mov r11, qword ptr [rbp - 0xf8]
    r11 = v6039;

    // 0x180d0cba6: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5868;

    // 0x180d0cbaa: mov rax, rcx
    rax = v7596;

    // 0x180d0cbbe: add rdx, r10
    rdx = v7607;

    // 0x180d0cbc1: mov rbx, qword ptr [rbp - 0x178]
    rbx = v3258;

    // 0x180d0cbc8: sub rax, rbx
    rax = v7600;

    // 0x180d0cbcb: mov r10, qword ptr [rbp - 0x180]
    r10 = v3245;

    // 0x180d0cbd2: sbb rdx, r10
    rdx = v7611;

    // 0x180d0cbdd: mov r11, rax
    r11 = v7643;

    // 0x180d0cbe0: add r11, rbx
    r11 = v7619;

    // 0x180d0cbe3: mov r15, rdx
    r15 = v7639;

    // 0x180d0cbe9: sub rcx, rbx
    rcx = v7596;

    // 0x180d0cbf2: sbb r12, r10
    r12 = v7675;

    // 0x180d0cbf5: mov r10, rax
    r10 = v7643;

    // 0x180d0cc00: sbb rbx, rdx
    rbx = v7695;

    // 0x180d0cc03: sub rcx, rax
    rcx = v7667;

    // 0x180d0cc06: sbb r12, rdx
    r12 = v7677;

    // 0x180d0cc09: mov rax, qword ptr [rbp - 0x20]
    rax = v6104;

    // 0x180d0cc15: add r11, rcx
    r11 = v7727;

    // 0x180d0cc1b: sub r10, rcx
    r10 = v7687;

    // 0x180d0cc1e: sbb rbx, r12
    rbx = v7697;

    // 0x180d0cc21: mov rax, qword ptr [rbp - 0x48]
    rax = v6066;

    // 0x180d0cc2d: add r10, r11
    r10 = v7731;

    // 0x180d0cc33: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3271;

    // 0x180d0cc3a: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3312;

    // 0x180d0cc41: sub rsi, r12
    rsi = v7791;

    // 0x180d0cc44: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6131;

    // 0x180d0cc53: mov r11, qword ptr [rbp - 0x158]
    r11 = v4371;

    // 0x180d0cc64: mov r11, qword ptr [rbp - 0x130]
    r11 = v4688;

    // 0x180d0cc6b: or r11, qword ptr [rbp - 0x138]
    r11 = t101;

    // 0x180d0cc72: or r11, qword ptr [rbp - 0x140]
    r11 = t102;

    // 0x180d0cc79: setne r11b
    r11 = t103;

    // 0x180d0cc7d: or r11b, r15b
    r11 = t104;

    // 0x180d0cc80: and r11b, al
    r11 = t105;

    // 0x180d0cc83: movzx eax, r11b
    rax = t106;

    // 0x180d0cc87: and eax, edx
    rax = t107;

    // 0x180d0cc89: mov r14, r9
    r14 = v7522;

    // 0x180d0cc8c: or rax, r9
    rax = v7869;

    // 0x180d0cc8f: or rax, r13
    rax = v7878;

    // 0x180d0cc92: mov r9, qword ptr [rbp - 0x68]
    r9 = v6920;

    // 0x180d0cc96: or rax, r9
    rax = v7885;

    // 0x180d0cc9d: add rax, r12
    rax = v7789;

    // 0x180d0cca0: mov r15, qword ptr [rbp - 0x110]
    r15 = v5292;

    // 0x180d0ccae: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3284;

    // 0x180d0ccb5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3489;

    // 0x180d0ccb9: sub r11, rsi
    r11 = v7922;

    // 0x180d0ccbc: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2912;

    // 0x180d0cccc: mov r12, qword ptr [rbp - 0x108]
    r12 = v2673;

    // 0x180d0ccd3: mov r15, qword ptr [rbp - 0x60]
    r15 = v5991;

    // 0x180d0ccdb: mov r13, qword ptr [rbp - 0x30]
    r13 = v6236;

    // 0x180d0cce4: mov r13, qword ptr [rbp - 0x70]
    r13 = v6260;

    // 0x180d0cced: mov r13, qword ptr [rbp - 0x78]
    r13 = v7028;

    // 0x180d0ccf6: mov r13, qword ptr [rbp - 0x90]
    r13 = v7141;

    // 0x180d0cd12: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7459;

    // 0x180d0cd1e: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7566;

    // 0x180d0cd4f: or rax, r9
    rax = v8114;

    // 0x180d0cd52: imul rax, r11
    rax = v7926;

    // 0x180d0cd56: add rax, rsi
    rax = v8123;

    // 0x180d0cd61: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3113;

    // 0x180d0cd68: mov rax, rsi
    rax = v8146;

    // 0x180d0cd6b: mov rdi, qword ptr [rbp - 0x188]
    rdi = v3297;

    // 0x180d0cd86: sub rax, rcx
    rax = v8152;

    // 0x180d0cd9d: add rcx, rdi
    rcx = v8150;

    // 0x180d0cda0: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5539;

    // 0x180d0cdab: add rdx, rcx
    rdx = v8200;

    // 0x180d0cdda: add rax, qword ptr [rbp - 0x148]
    rax = t108;

    // 0x180d0cde1: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3165;

    // 0x180d0cde8: mov rdx, rsi
    rdx = v8146;

    // 0x180d0cdfb: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4770;

    // 0x180d0ce06: add rcx, rax
    rcx = v8297;

    // 0x180d0ce1b: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4393;

    // 0x180d0ce3e: add rcx, rdx
    rcx = v8344;

    // 0x180d0ce49: sub rdx, rcx
    rdx = v8340;

    // 0x180d0ce56: add rsi, rdx
    rsi = v8366;

    // 0x180d0ce5d: sub rdx, rsi
    rdx = v8358;

    // 0x180d0ce6a: add rdi, rdx
    rdi = v8388;

    // 0x180d0ce71: sub rdx, rdi
    rdx = v8380;

    // 0x180d0ce7e: add r8, rdx
    r8 = v8410;

    // 0x180d0ce85: sub rdx, r8
    rdx = v8402;

    // 0x180d0ce92: add r9, rdx
    r9 = v8432;

    // 0x180d0ce9a: sub rdx, r9
    rdx = v8424;

    // 0x180d0cea7: add r10, rdx
    r10 = v8454;

    // 0x180d0ceaf: add rax, r11
    rax = v8283;

    // 0x180d0ceb2: add rax, rcx
    rax = v8468;

    // 0x180d0ceb5: add rax, rsi
    rax = v8476;

    // 0x180d0ceb8: add rax, rdi
    rax = v8484;

    // 0x180d0cebb: add rax, r8
    rax = v8492;

    // 0x180d0cebe: add rax, r9
    rax = v8500;

    // 0x180d0cec1: add rax, r10
    rax = v8508;

    // 0x180d0cedb: pop rbp
    rbp = v2057;

    // 0x180406765: mov rsp, r12
    rsp = v7950;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7991;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8004;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7262;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7408;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8039;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8052;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7905;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8127;

    // 0x18006d4e4: mov r14, r8
    r14 = v8574;

    // 0x18006d4e7: mov r12, rdx
    r12 = v8584;

    // 0x18006d4ea: mov rbx, rcx
    rbx = v8582;

    // 0x18006d4f7: mov rdi, r9
    rdi = v8596;

    // 0x18006d4fa: imul rdi, rdx
    rdi = t109;

    // 0x18006d4fe: mov r8, rdi
    r8 = v8760;

    // 0x18006d501: shr r8, 0x20
    r8 = t110;

    // 0x18006d505: mov rcx, rdi
    rcx = v8760;

    // 0x18006d508: shr rcx, 0x3c
    rcx = t111;

    // 0x18006d50c: shr r8, cl
    r8 = t112;

    // 0x18006d728: pop rbx
    rbx = v8602;

    // 0x18006d729: pop rbp
    rbp = v8624;

    // 0x18006d72a: pop rdi
    rdi = v8568;

    // 0x18006d72b: pop rsi
    rsi = v8610;

    // 0x18006d72c: pop r12
    r12 = v8604;

    // 0x18006d72e: pop r13
    r13 = v8614;

    // 0x18006d730: pop r14
    r14 = v8594;

    // 0x18006d732: pop r15
    r15 = v8590;

    // 0x180390143: pop rax
    rax = v8622;

    // 0x18039025e: pop rbx
    rbx = v8806;

    // 0x18039025f: pop rax
    rax = v8895;

    // 0x1803901b4: pop rax
    rax = v9022;

    // 0x180f4e1d2: mov rax, qword ptr [r12]
    rax = v9449;

    // 0x1816d1914: mov rbp, rsp
    rbp = v9542;

    // 0x1816d191e: mov rax, qword ptr [r12]
    rax = v9482;

    // 0x1816d1929: mov r13, qword ptr [r12 + 0xc0]
    r13 = v9170;

    // 0x1816d1931: mov r10, qword ptr [r12 + 0x198]
    r10 = v9503;

    // 0x1816d1946: mov r9, rax
    r9 = v9583;

    // 0x1816d195d: setb r14b
    r14 = t113;

    // 0x1816d1977: mov r8, rcx
    r8 = v9636;

    // 0x1816d1988: mov rdi, rsi
    rdi = v9651;

    // 0x1816d198e: mov rcx, rdi
    rcx = v9655;

    // 0x1816d19a1: imul rax, r8
    rax = v9675;

    // 0x1816d19ee: mov rcx, qword ptr [r12 + 8]
    rcx = v8812;

    // 0x1816d19f7: mov rcx, qword ptr [r12 + 0x38]
    rcx = v8782;

    // 0x1816d1a03: mov rcx, qword ptr [r12 + 0x50]
    rcx = v9006;

    // 0x1816d1a0f: mov rcx, qword ptr [r12 + 0x78]
    rcx = v8775;

    // 0x1816d1a1b: mov rcx, qword ptr [r12 + 0x80]
    rcx = v8756;

    // 0x1816d1a2a: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v8824;

    // 0x1816d1a36: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v8596;

    // 0x1816d1a45: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v9019;

    // 0x1816d1a51: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v8818;

    // 0x1816d1a60: mov rcx, qword ptr [r12 + 0x120]
    rcx = v8815;

    // 0x1816d1a6f: mov rcx, qword ptr [r12 + 0x138]
    rcx = v8821;

    // 0x1816d1a7e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v9183;

    // 0x1816d1ab2: mov r8, qword ptr [r12 + 0xa0]
    r8 = v8827;

    // 0x1816d1ad3: mov rbx, r10
    rbx = v9579;

    // 0x1816d1ae6: add r8, rcx
    r8 = t114;

    // 0x1816d1b1b: mov r12, rbx
    r12 = v9994;

    // 0x1816d1b22: mov rax, r11
    rax = v10072;

    // 0x1816d1b29: mov r9, rdi
    r9 = v9655;

    // 0x1816d1b3c: mov r9d, r14d
    r9 = t115;

    // 0x1816d1b3f: or r9b, al
    r9 = t116;

    // 0x1816d1b4d: add r8, r11
    r8 = v10123;

    // 0x1816d1b6b: mov r11, rdi
    r11 = v9655;

    // 0x1816d1b85: add r8, r14
    r8 = v10176;

    // 0x1816d1ba3: mov r14, rdi
    r14 = v9655;

    // 0x1816d1c2b: mov r15, qword ptr [rbp - 0x68]
    r15 = v9841;

    // 0x1816d1c2f: sub r11, r15
    r11 = t117;

    // 0x1816d1c32: add rsi, r11
    rsi = t118;

    // 0x1816d1c35: sub rsi, r8
    rsi = t119;

    // 0x1816d1c58: mov rax, r15
    rax = v10395;

    // 0x1816d1c5b: and rax, r14
    rax = t120;

    // 0x1816d1c5e: lea r9, [r15 + 8]
    r9 = t121;

    // 0x1816d1c62: and r9, r14
    r9 = t122;

    // 0x1816d1c65: mov r14, r15
    r14 = v10395;

    // 0x1816d1c68: shr r14, 0x27
    r14 = t123;

    // 0x1816d1c6f: adc r14d, 0
    r14 = t124;

    // 0x1816d1c73: add r9, r11
    r9 = t125;

    // 0x1816d1c76: shl r14, 0x27
    r14 = t126;

    // 0x1816d1c7a: add r9, r14
    r9 = t127;

    // 0x1816d1c7d: sub r9, r8
    r9 = t128;

    // 0x1816d1c80: sub r9, rsi
    r9 = v10513;

    // 0x1816d1c83: add r8, r15
    r8 = t129;

    // 0x1816d1c86: add r8, rsi
    r8 = v10529;

    // 0x1816d1c8d: add r8, r9
    r8 = v10537;

    // 0x1816d1c9d: mov rsi, rdi
    rsi = v9655;

    // 0x1816d1cb7: imul r11, r9
    r11 = v10578;

    // 0x1816d1ccf: mov r15, r12
    r15 = v10070;

    // 0x1816d1cf6: mov rsi, rdi
    rsi = v9655;

    // 0x1816d1d09: imul r11, r9
    r11 = v10687;

    // 0x1816d1d24: mov rsi, rdi
    rsi = v9655;

    // 0x1816d1d37: imul r11, r9
    r11 = v10747;

    // 0x1816d1d62: imul rsi, r9
    rsi = v10805;

    // 0x1816d1da1: mov r12, qword ptr [rbp - 0x90]
    r12 = v9636;

    // 0x1816d1da8: imul r14, r12
    r14 = v10883;

    // 0x1816d1dcc: mov r10, qword ptr [rbp - 0x60]
    r10 = v10072;

    // 0x1816d1de4: sub rsi, rdi
    rsi = v10947;

    // 0x1816d1df7: add r14, rdi
    r14 = v10973;

    // 0x1816d1e02: add r14, r11
    r14 = v10981;

    // 0x1816d1e29: imul rdi, r12
    rdi = v11042;

    // 0x1816d1e2d: add rcx, qword ptr [rbp - 0xb0]
    rcx = t130;

    // 0x1816d1e34: sub rcx, rdi
    rcx = t131;

    // 0x1816d1e37: mov rsi, qword ptr [rbp - 0x10]
    rsi = v10013;

    // 0x1816d1e3b: sub rsi, rdi
    rsi = t132;

    // 0x1816d1e45: sub rsi, rcx
    rsi = v11072;

    // 0x1816d1e48: add rdi, rcx
    rdi = v11080;

    // 0x1816d1e5c: add rcx, rsi
    rcx = v11110;

    // 0x1816d1e6d: mov r9, qword ptr [rbp - 0x80]
    r9 = v9776;

    // 0x1816d1e71: mov rdx, r9
    rdx = v11143;

    // 0x1816d1e74: xor rdx, rax
    rdx = t133;

    // 0x1816d1e77: imul rdx, rax
    rdx = t134;

    // 0x1816d1e7b: mov rcx, rdx
    rcx = v11154;

    // 0x1816d1e7e: shr rcx, 0x3c
    rcx = t135;

    // 0x1816d1e82: mov rsi, rdx
    rsi = v11154;

    // 0x1816d1e85: shr rsi, 0x20
    rsi = t136;

    // 0x1816d1e89: shr rsi, cl
    rsi = t137;

    // 0x1816d1e8c: xor rsi, rdx
    rsi = t138;

    // 0x1816d1e8f: mov r10, rsi
    r10 = v11183;

    // 0x1816d1e9c: mov rdi, r9
    rdi = v11143;

    // 0x1816d1e9f: xor rdi, rsi
    rdi = t139;

    // 0x1816d1ea2: imul rdi, rsi
    rdi = t140;

    // 0x1816d1ea6: mov rcx, rdi
    rcx = v11203;

    // 0x1816d1ea9: shr rcx, 0x3c
    rcx = t141;

    // 0x1816d1ead: mov rdx, rdi
    rdx = v11203;

    // 0x1816d1eb0: shr rdx, 0x20
    rdx = t142;

    // 0x1816d1eb4: shr rdx, cl
    rdx = t143;

    // 0x1816d1eb7: imul r10, rax
    r10 = t144;

    // 0x1816d1ebb: xor rdx, rdi
    rdx = t145;

    // 0x1816d1ebe: imul rdx, rsi
    rdx = t146;

    // 0x1816d1ecc: mov rsi, r9
    rsi = v11143;

    // 0x1816d1ecf: xor rsi, rax
    rsi = t147;

    // 0x1816d1ed2: imul rsi, rax
    rsi = t148;

    // 0x1816d1ed6: mov rcx, rsi
    rcx = v11258;

    // 0x1816d1ed9: shr rcx, 0x3c
    rcx = t149;

    // 0x1816d1edd: mov rdi, rsi
    rdi = v11258;

    // 0x1816d1ee0: shr rdi, 0x20
    rdi = t150;

    // 0x1816d1ee4: shr rdi, cl
    rdi = t151;

    // 0x1816d1ee7: xor rdi, rsi
    rdi = t152;

    // 0x1816d1eea: imul rdi, rax
    rdi = t153;

    // 0x1816d1eee: xor rdi, rdx
    rdi = t154;

    // 0x1816d1efb: xor rax, rdi
    rax = t155;

    // 0x1816d1f08: mov rdi, r9
    rdi = v11143;

    // 0x1816d1f0b: xor rdi, rsi
    rdi = t156;

    // 0x1816d1f0e: imul rdi, rsi
    rdi = t157;

    // 0x1816d1f12: mov rcx, rdi
    rcx = v11325;

    // 0x1816d1f15: shr rcx, 0x3c
    rcx = t158;

    // 0x1816d1f19: mov r11, rdi
    r11 = v11325;

    // 0x1816d1f1c: shr r11, 0x20
    r11 = t159;

    // 0x1816d1f20: shr r11, cl
    r11 = t160;

    // 0x1816d1f23: xor r11, rdi
    r11 = t161;

    // 0x1816d1f26: imul r11, rsi
    r11 = t162;

    // 0x1816d1f2a: xor r11, rdx
    r11 = t163;

    // 0x1816d1f37: xor rcx, r11
    rcx = t164;

    // 0x1816d1f6a: mov rsi, r10
    rsi = v11232;

    // 0x1816d1f6d: xor rsi, rdx
    rsi = t165;

    // 0x1816d1f81: add rbx, rsi
    rbx = t166;

    // 0x1816d1f86: or rcx, rax
    rcx = t167;

    // 0x1816d1f89: sete sil
    rsi = t168;

    // 0x1816d1f97: mov rax, r9
    rax = v11143;

    // 0x1816d1f9a: xor rax, rdi
    rax = t169;

    // 0x1816d1f9d: imul rax, rdi
    rax = t170;

    // 0x1816d1fa1: mov rcx, rax
    rcx = v11498;

    // 0x1816d1fa4: shr rcx, 0x3c
    rcx = t171;

    // 0x1816d1fa8: mov r11, rax
    r11 = v11498;

    // 0x1816d1fab: shr r11, 0x20
    r11 = t172;

    // 0x1816d1faf: shr r11, cl
    r11 = t173;

    // 0x1816d1fb2: xor r11, rax
    r11 = t174;

    // 0x1816d1fb5: imul r11, rdi
    r11 = t175;

    // 0x1816d1fb9: xor r11, rdx
    r11 = t176;

    // 0x1816d1fc9: mov rax, qword ptr [rbp - 0xa8]
    rax = v10366;

    // 0x1816d1fd0: mov rcx, qword ptr [rbp - 0x98]
    rcx = v10235;

    // 0x1816d1fd7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v10254;

    // 0x1816d1ff2: sete r9b
    r9 = t177;

    // 0x1816d1ff6: and r9d, esi
    r9 = t178;

    // 0x1816d200a: mov rsi, rcx
    rsi = v11570;

    // 0x1816d200d: mov rdx, rcx
    rdx = v11570;

    // 0x1816d2010: xor rsi, r10
    rsi = v11595;

    // 0x1816d2017: mov rcx, rsi
    rcx = v11608;

    // 0x1816d201e: mov rax, rsi
    rax = v11608;

    // 0x1816d2032: mov r8, rdx
    r8 = v11599;

    // 0x1816d2035: mov r11, rdx
    r11 = v11599;

    // 0x1816d2038: xor r8, rdi
    r8 = v11637;

    // 0x1816d203f: mov rcx, r8
    rcx = v11650;

    // 0x1816d2046: mov rdx, r8
    rdx = v11650;

    // 0x1816d205e: imul rbx, r9
    rbx = t179;

    // 0x1816d2076: sub rdi, rbx
    rdi = t180;

    // 0x1816d2079: imul rdi, rcx
    rdi = v11727;

    // 0x1816d20a9: mov rsi, r11
    rsi = v11641;

    // 0x1816d20ac: xor rsi, rax
    rsi = v11784;

    // 0x1816d20b3: mov rcx, rsi
    rcx = v11795;

    // 0x1816d20ba: mov r8, rsi
    r8 = v11795;

    // 0x1816d20ce: mov r15, qword ptr [rbp - 0x58]
    r15 = v10647;

    // 0x1816d20d2: mov r10, qword ptr [rbp - 0x18]
    r10 = v10607;

    // 0x1816d210a: mov rsi, r11
    rsi = v11641;

    // 0x1816d2114: xor rsi, rax
    rsi = v11885;

    // 0x1816d211b: mov rcx, rsi
    rcx = v11907;

    // 0x1816d2122: mov r8, rsi
    r8 = v11907;

    // 0x1816d2136: mov r13, qword ptr [rbp - 0x28]
    r13 = v10707;

    // 0x1816d217a: mov r8, r11
    r8 = v11641;

    // 0x1816d217d: xor r8, rax
    r8 = v12023;

    // 0x1816d2184: mov rcx, r8
    rcx = v12034;

    // 0x1816d218b: mov r9, r8
    r9 = v12034;

    // 0x1816d219f: mov r15, qword ptr [rbp - 0x38]
    r15 = v9867;

    // 0x1816d21a3: mov r11, qword ptr [rbp - 0x20]
    r11 = v10767;

    // 0x1816d21b9: add rdi, rbx
    rdi = t181;

    // 0x1816d21bc: mov rax, r9
    rax = v12091;

    // 0x1816d21bf: sub rax, rdi
    rax = t182;

    // 0x1816d21cc: add r13, rax
    r13 = t183;

    // 0x1816d21e8: mov r9, qword ptr [rbp - 0x88]
    r9 = v9919;

    // 0x1816d21ef: mov rsi, r9
    rsi = v12163;

    // 0x1816d21f2: xor rsi, rdx
    rsi = v12161;

    // 0x1816d21f9: mov rcx, rsi
    rcx = v12174;

    // 0x1816d2200: mov rax, rsi
    rax = v12174;

    // 0x1816d220a: add r13, rdi
    r13 = v12109;

    // 0x1816d221e: mov rsi, r9
    rsi = v12163;

    // 0x1816d2221: mov r10, r9
    r10 = v12163;

    // 0x1816d2224: xor rsi, rdx
    rsi = v12222;

    // 0x1816d222b: mov rcx, rsi
    rcx = v12235;

    // 0x1816d2232: mov rdi, rsi
    rdi = v12235;

    // 0x1816d2243: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10628;

    // 0x1816d2247: mov r9, qword ptr [rbp - 0x60]
    r9 = v10072;

    // 0x1816d2258: sub r12, r13
    r12 = t184;

    // 0x1816d2276: sete bl
    rbx = t185;

    // 0x1816d2286: mov rsi, r10
    rsi = v12226;

    // 0x1816d2289: mov r15, r10
    r15 = v12226;

    // 0x1816d228c: xor rsi, rdx
    rsi = v12336;

    // 0x1816d2293: mov rcx, rsi
    rcx = v12349;

    // 0x1816d229a: mov rdi, rsi
    rdi = v12349;

    // 0x1816d22ae: mov r8, qword ptr [rbp - 0x30]
    r8 = v10836;

    // 0x1816d22b2: mov r10, qword ptr [rbp - 0x50]
    r10 = v11422;

    // 0x1816d22e6: mov rsi, r15
    rsi = v12340;

    // 0x1816d22e9: xor rsi, rdx
    rsi = v12441;

    // 0x1816d22f0: mov rcx, rsi
    rcx = v12452;

    // 0x1816d22f7: mov rdi, rsi
    rdi = v12452;

    // 0x1816d230b: mov r8, qword ptr [rbp - 0x10]
    r8 = v11122;

    // 0x1816d231a: mov r14d, ebx
    r14 = t186;

    // 0x1816d231d: and r14b, r10b
    r14 = t187;

    // 0x1816d2320: and r14b, r9b
    r14 = t187;

    // 0x1816d2345: mov rsi, r15
    rsi = v12340;

    // 0x1816d2348: xor rsi, rdx
    rsi = v12557;

    // 0x1816d234f: mov rcx, rsi
    rcx = v12568;

    // 0x1816d2356: mov rdi, rsi
    rdi = v12568;

    // 0x1816d2371: mov rax, rdi
    rax = v12608;

    // 0x1816d2374: sub rax, r13
    rax = t188;

    // 0x1816d2377: sub rax, r12
    rax = v12628;

    // 0x1816d2384: add r11, rax
    r11 = t189;

    // 0x1816d2391: mov r10, qword ptr [rbp - 0x68]
    r10 = v9841;

    // 0x1816d2395: mov rsi, r10
    rsi = v12656;

    // 0x1816d2398: xor rsi, rax
    rsi = t190;

    // 0x1816d239b: imul rsi, rax
    rsi = t191;

    // 0x1816d239f: mov rcx, rsi
    rcx = v12667;

    // 0x1816d23a2: shr rcx, 0x3c
    rcx = t192;

    // 0x1816d23a6: mov rdx, rsi
    rdx = v12667;

    // 0x1816d23a9: shr rdx, 0x20
    rdx = t193;

    // 0x1816d23ad: shr rdx, cl
    rdx = t194;

    // 0x1816d23ba: mov rbx, r10
    rbx = v12656;

    // 0x1816d23bd: xor rbx, r9
    rbx = t195;

    // 0x1816d23c0: imul rbx, r9
    rbx = t196;

    // 0x1816d23c4: mov rcx, rbx
    rcx = v12707;

    // 0x1816d23c7: shr rcx, 0x3c
    rcx = t197;

    // 0x1816d23cb: mov r15, rbx
    r15 = v12707;

    // 0x1816d23ce: shr r15, 0x20
    r15 = t198;

    // 0x1816d23d2: shr r15, cl
    r15 = t199;

    // 0x1816d23d5: xor rdx, rsi
    rdx = t200;

    // 0x1816d23d8: imul rdx, rax
    rdx = t201;

    // 0x1816d23dc: xor r15, rbx
    r15 = t202;

    // 0x1816d23df: imul r15, r9
    r15 = t203;

    // 0x1816d23e3: xor r15, rdx
    r15 = t204;

    // 0x1816d23f0: xor rax, r15
    rax = t205;

    // 0x1816d23fd: mov r9, r10
    r9 = v12656;

    // 0x1816d2400: xor r9, rsi
    r9 = t206;

    // 0x1816d2403: imul r9, rsi
    r9 = t207;

    // 0x1816d2407: mov rcx, r9
    rcx = v12785;

    // 0x1816d240a: shr rcx, 0x3c
    rcx = t208;

    // 0x1816d240e: mov rbx, r9
    rbx = v12785;

    // 0x1816d2411: shr rbx, 0x20
    rbx = t209;

    // 0x1816d2415: shr rbx, cl
    rbx = t210;

    // 0x1816d2418: xor rbx, r9
    rbx = t211;

    // 0x1816d241b: imul rbx, rsi
    rbx = t212;

    // 0x1816d241f: xor rbx, rdx
    rbx = t213;

    // 0x1816d242c: xor rsi, rbx
    rsi = t214;

    // 0x1816d2439: mov rbx, r10
    rbx = v12656;

    // 0x1816d243c: xor rbx, r9
    rbx = t215;

    // 0x1816d243f: imul rbx, r9
    rbx = t216;

    // 0x1816d2443: mov rcx, rbx
    rcx = v12852;

    // 0x1816d2446: shr rcx, 0x3c
    rcx = t217;

    // 0x1816d244a: mov r15, rbx
    r15 = v12852;

    // 0x1816d244d: shr r15, 0x20
    r15 = t218;

    // 0x1816d2451: shr r15, cl
    r15 = t219;

    // 0x1816d2454: or rsi, rax
    rsi = t220;

    // 0x1816d2457: xor r15, rbx
    r15 = t221;

    // 0x1816d245a: imul r15, r9
    r15 = t222;

    // 0x1816d245e: xor r15, rdx
    r15 = t223;

    // 0x1816d246b: xor rcx, r15
    rcx = t224;

    // 0x1816d247d: mov r14, qword ptr [rbp - 0x48]
    r14 = v10628;

    // 0x1816d2484: mov r10, qword ptr [rbp - 0x78]
    r10 = v10442;

    // 0x1816d248f: add r15, r13
    r15 = v12203;

    // 0x1816d249c: sub rax, r15
    rax = t225;

    // 0x1816d24ac: or rcx, rsi
    rcx = t226;

    // 0x1816d24af: sete dil
    rdi = t227;

    // 0x1816d24bd: mov rsi, qword ptr [rbp - 0x68]
    rsi = v9841;

    // 0x1816d24c1: mov r9, rsi
    r9 = v13007;

    // 0x1816d24c4: xor r9, r8
    r9 = t228;

    // 0x1816d24c7: imul r9, r8
    r9 = t229;

    // 0x1816d24cb: mov rcx, r9
    rcx = v13018;

    // 0x1816d24ce: shr rcx, 0x3c
    rcx = t230;

    // 0x1816d24d2: mov rbx, r9
    rbx = v13018;

    // 0x1816d24d5: shr rbx, 0x20
    rbx = t231;

    // 0x1816d24d9: shr rbx, cl
    rbx = t232;

    // 0x1816d24dc: xor rbx, r9
    rbx = t233;

    // 0x1816d24df: imul rbx, r8
    rbx = t234;

    // 0x1816d24e3: xor rbx, rdx
    rbx = t235;

    // 0x1816d24e6: sub rbx, r13
    rbx = t236;

    // 0x1816d24e9: sub rbx, r12
    rbx = v13065;

    // 0x1816d24ec: sub rbx, r11
    rbx = v13073;

    // 0x1816d24ef: sub rbx, rax
    rbx = v13081;

    // 0x1816d24fc: add rcx, rbx
    rcx = t237;

    // 0x1816d24ff: add r15, qword ptr [rbp - 0xa0]
    r15 = t238;

    // 0x1816d2506: add r15, rax
    r15 = v13107;

    // 0x1816d2513: add rax, r15
    rax = t239;

    // 0x1816d251d: mov r8, rdi
    r8 = v13133;

    // 0x1816d2527: add rax, rcx
    rax = v13125;

    // 0x1816d252e: mov rdx, rsi
    rdx = v13007;

    // 0x1816d2531: mov r15, rsi
    r15 = v13007;

    // 0x1816d2534: mov rsi, qword ptr [rbp - 0x118]
    rsi = v9789;

    // 0x1816d253b: sub rdx, rsi
    rdx = t240;

    // 0x1816d253e: mov r10, qword ptr [rbp - 0x38]
    r10 = v12139;

    // 0x1816d2542: or r10, qword ptr [rbp - 0x40]
    r10 = v11707;

    // 0x1816d2546: imul rdx, r10
    rdx = v13182;

    // 0x1816d254a: mov r11, r14
    r11 = v12939;

    // 0x1816d2554: add rdx, rsi
    rdx = t241;

    // 0x1816d2557: and rsi, 0xffffffffffffff00
    rsi = t242;

    // 0x1816d2561: or rax, rsi
    rax = t243;

    // 0x1816d256e: imul rsi, rax
    rsi = t244;

    // 0x1816d2572: sub rax, rdx
    rax = t245;

    // 0x1816d2575: mov r13, qword ptr [rbp - 0x20]
    r13 = v12296;

    // 0x1816d257d: sub rsi, rdx
    rsi = t246;

    // 0x1816d2580: sub rsi, rax
    rsi = v13266;

    // 0x1816d2583: mov rbx, qword ptr [rbp - 0x120]
    rbx = v9880;

    // 0x1816d258a: mov rdi, rbx
    rdi = v13282;

    // 0x1816d258d: sub rdi, rdx
    rdi = t247;

    // 0x1816d2590: sub rdi, rax
    rdi = v13286;

    // 0x1816d2593: add rax, rdx
    rax = v13222;

    // 0x1816d2596: mov r12, qword ptr [rbp - 0x18]
    r12 = v12917;

    // 0x1816d259e: sub rdi, rsi
    rdi = v13294;

    // 0x1816d25a1: add rax, rsi
    rax = v13302;

    // 0x1816d25a4: mov r14, r8
    r14 = v13144;

    // 0x1816d25a7: or r14, qword ptr [rbp - 0x10]
    r14 = v12972;

    // 0x1816d25af: add rax, rdi
    rax = v13324;

    // 0x1816d25b2: mov rcx, qword ptr [rbp - 0x128]
    rcx = v9815;

    // 0x1816d25b9: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v11641;

    // 0x1816d25c0: sub rdx, rcx
    rdx = t248;

    // 0x1816d25c3: mov rsi, r10
    rsi = v13192;

    // 0x1816d25c6: imul rsi, rdx
    rsi = v13357;

    // 0x1816d25d7: add rcx, rsi
    rcx = t249;

    // 0x1816d25da: sub rdi, rcx
    rdi = t250;

    // 0x1816d25e7: add r8, rdi
    r8 = t251;

    // 0x1816d25ee: add rcx, r8
    rcx = v13380;

    // 0x1816d25f1: add r8, rsi
    r8 = v13367;

    // 0x1816d25f4: sub rdx, r8
    rdx = t252;

    // 0x1816d2601: sub rsi, rcx
    rsi = t253;

    // 0x1816d2608: sub rdx, rsi
    rdx = v13426;

    // 0x1816d260b: add rsi, rcx
    rsi = v13410;

    // 0x1816d2612: add rsi, rdx
    rsi = v13456;

    // 0x1816d2615: mov rcx, qword ptr [rbp - 0x130]
    rcx = v9828;

    // 0x1816d261c: mov rdi, qword ptr [rbp - 0x98]
    rdi = v10235;

    // 0x1816d2626: imul rdi, r10
    rdi = v13480;

    // 0x1816d262d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v9776;

    // 0x1816d2631: mov r9, rcx
    r9 = v13500;

    // 0x1816d2634: sub r9, rdi
    r9 = t254;

    // 0x1816d2637: mov r11, rdi
    r11 = v13492;

    // 0x1816d2648: imul rdi, rcx
    rdi = t255;

    // 0x1816d264c: sub rdi, r11
    rdi = t256;

    // 0x1816d264f: sub rdi, r9
    rdi = v13524;

    // 0x1816d2652: mov r8, r15
    r8 = v13178;

    // 0x1816d2655: sub r8, r11
    r8 = t257;

    // 0x1816d2658: sub r8, r9
    r8 = v13542;

    // 0x1816d265b: add r9, r11
    r9 = v13512;

    // 0x1816d265e: mov r11, r12
    r11 = v13310;

    // 0x1816d2665: sub r8, rdi
    r8 = v13550;

    // 0x1816d2668: add r9, rdi
    r9 = v13558;

    // 0x1816d266f: add r9, r8
    r9 = v13580;

    // 0x1816d2672: mov rdi, qword ptr [rbp - 0x138]
    rdi = v9854;

    // 0x1816d2679: sub rcx, rdi
    rcx = t258;

    // 0x1816d267c: imul rcx, r10
    rcx = v13602;

    // 0x1816d2680: add rcx, rdi
    rcx = t259;

    // 0x1816d2683: or r11, r13
    r11 = v13260;

    // 0x1816d2686: mov rdx, rbx
    rdx = v13282;

    // 0x1816d2689: sub rdx, rcx
    rdx = t260;

    // 0x1816d2690: mov r8, qword ptr [rbp - 0x140]
    r8 = v9906;

    // 0x1816d2697: sub r8, rcx
    r8 = t261;

    // 0x1816d269a: sub r8, rdx
    r8 = v13645;

    // 0x1816d269d: add rdx, rcx
    rdx = v13614;

    // 0x1816d26a4: add rdx, r8
    rdx = v13661;

    // 0x1816d26a7: mov r8, qword ptr [rbp - 0xb0]
    r8 = v9893;

    // 0x1816d26ae: mov rcx, qword ptr [rbp - 0x100]
    rcx = v11014;

    // 0x1816d26b5: sub r8, rcx
    r8 = t262;

    // 0x1816d26c2: add rdi, r8
    rdi = t263;

    // 0x1816d26c5: mov r15, qword ptr [rbp - 0xd8]
    r15 = v11994;

    // 0x1816d26d3: mov r8, qword ptr [rbp - 0x48]
    r8 = v10628;

    // 0x1816d26ea: mov r15, qword ptr [rbp - 0x148]
    r15 = v9445;

    // 0x1816d26f1: mov r13, qword ptr [rbp - 0x28]
    r13 = v13157;

    // 0x1816d270e: setne al
    rax = t264;

    // 0x1816d2711: or al, r8b
    rax = t264;

    // 0x1816d2714: and al, bl
    rax = t265;

    // 0x1816d2716: or r11, r14
    r11 = v13334;

    // 0x1816d271c: or r11, rax
    r11 = v13816;

    // 0x1816d2730: add rax, r11
    rax = v13831;

    // 0x1816d2759: mov r8, qword ptr [rbp - 0x108]
    r8 = v9577;

    // 0x1816d2779: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v11577;

    // 0x1816d2780: imul rax, rbx
    rax = t266;

    // 0x1816d2784: sub r8, rax
    r8 = t267;

    // 0x1816d2791: add rsi, r8
    rsi = t268;

    // 0x1816d2794: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v10366;

    // 0x1816d279b: add rcx, rsi
    rcx = v13912;

    // 0x1816d279e: imul rcx, r10
    rcx = v13922;

    // 0x1816d27a2: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v11401;

    // 0x1816d27a9: add rdx, r8
    rdx = t269;

    // 0x1816d27ac: sub rdx, rcx
    rdx = t270;

    // 0x1816d27af: mov r10, rcx
    r10 = v13930;

    // 0x1816d27bc: add rcx, rdx
    rcx = t271;

    // 0x1816d27c9: mov r12, qword ptr [rbp - 0xb8]
    r12 = v9802;

    // 0x1816d27d4: add rdi, r8
    rdi = t272;

    // 0x1816d27d7: mov r13, qword ptr [rbp - 0x20]
    r13 = v12296;

    // 0x1816d27df: sub rdi, r10
    rdi = t273;

    // 0x1816d27e2: sub rdi, rcx
    rdi = v13986;

    // 0x1816d27ef: add r8, rdi
    r8 = t274;

    // 0x1816d27f2: add rsi, qword ptr [rbp - 0x88]
    rsi = v13912;

    // 0x1816d27f9: mov r11, qword ptr [rbp - 0x18]
    r11 = v12917;

    // 0x1816d2801: sub rsi, r10
    rsi = t275;

    // 0x1816d2804: sub rsi, rcx
    rsi = v14026;

    // 0x1816d2807: sub rsi, r8
    rsi = v14034;

    // 0x1816d280e: add rax, r9
    rax = t276;

    // 0x1816d2811: add rax, r10
    rax = t277;

    // 0x1816d2814: add rax, rcx
    rax = v14062;

    // 0x1816d2817: add rax, r8
    rax = v14070;

    // 0x1816d2824: add rcx, rax
    rcx = t278;

    // 0x1816d2827: add rcx, rsi
    rcx = v14088;

    // 0x1816d2831: mov rcx, qword ptr [rbp - 0x158]
    rcx = v9945;

    // 0x1816d2849: mov rsi, qword ptr [rbp - 0x160]
    rsi = v9932;

    // 0x1816d2863: mov rax, qword ptr [rbp - 0x90]
    rax = v9636;

    // 0x1816d286a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v10442;

    // 0x1816d2870: mov rdi, qword ptr [rbp - 0x60]
    rdi = v10072;

    // 0x1816d28a4: mov r14, qword ptr [rbp - 0xc8]
    r14 = v13133;

    // 0x1816d28b3: mov rax, rcx
    rax = v14254;

    // 0x1816d28b6: mul rdx
    rax = v14139;

    // 0x1816d28b9: imul rsi, rcx
    rsi = v14147;

    // 0x1816d28bd: add rdx, rsi
    rdx = v14268;

    // 0x1816d28e6: add rax, qword ptr [rbp - 0x110]
    rax = t279;

    // 0x1816d28ed: imul rax, rbx
    rax = t280;

    // 0x1816d28f1: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v12608;

    // 0x1816d28f8: sub rdx, rax
    rdx = t281;

    // 0x1816d28fb: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v9564;

    // 0x1816d2902: add rax, rsi
    rax = t282;

    // 0x1816d290f: sub rcx, rax
    rcx = t283;

    // 0x1816d2912: mov r8, qword ptr [rbp - 0x38]
    r8 = v12139;

    // 0x1816d291a: sub rdx, rcx
    rdx = v14334;

    // 0x1816d291d: mov r9, rdx
    r9 = v14368;

    // 0x1816d292a: add rdx, r9
    rdx = t284;

    // 0x1816d292d: add rcx, rax
    rcx = v14344;

    // 0x1816d293a: add rax, rcx
    rax = t285;

    // 0x1816d2941: add rax, rdx
    rax = v14398;

    // 0x1816d296d: imul rax, rbx
    rax = t286;

    // 0x1816d297b: imul rdx, rbx
    rdx = t287;

    // 0x1816d2989: add rcx, rdx
    rcx = t288;

    // 0x1816d298c: imul rcx, qword ptr [rbp - 0x40]
    rcx = v14472;

    // 0x1816d2991: sub rdx, rcx
    rdx = t289;

    // 0x1816d299e: add rsi, rdx
    rsi = t290;

    // 0x1816d29a5: sub rdx, rsi
    rdx = v14484;

    // 0x1816d29b2: add rdi, rdx
    rdi = t291;

    // 0x1816d29b9: sub rdx, rdi
    rdx = v14506;

    // 0x1816d29c6: add r8, rdx
    r8 = t292;

    // 0x1816d29cd: sub rdx, r8
    rdx = v14528;

    // 0x1816d29da: add r9, rdx
    r9 = t293;

    // 0x1816d29e2: sub rdx, r9
    rdx = v14550;

    // 0x1816d29ef: add r10, rdx
    r10 = t294;

    // 0x1816d29f6: add rax, r12
    rax = t295;

    // 0x1816d29f9: add rax, rcx
    rax = t296;

    // 0x1816d29fc: add rax, rsi
    rax = v14602;

    // 0x1816d29ff: add rax, rdi
    rax = v14610;

    // 0x1816d2a02: add rax, r8
    rax = v14618;

    // 0x1816d2a05: add rax, r9
    rax = v14626;

    // 0x1816d2a08: add rax, r10
    rax = v14634;

    // 0x1816d2a15: add rcx, rax
    rcx = t297;

    // 0x1816d2a18: add rcx, qword ptr [rbp - 0x28]
    rcx = t298;

    // 0x1816d2a1c: mov r12, r15
    r12 = v13734;

    // 0x1816d2a26: pop rbp
    rbp = v8809;

    // 0x180403f04: mov rsp, r12
    rsp = v14668;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8812;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13345;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13468;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13592;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8586;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8827;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8824;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13673;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9019;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8818;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v13839;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8821;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14096;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8809;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8628;

    // 0x180019c50: mov r15, r8
    r15 = v14702;

    // 0x180019c53: mov rbp, rdx
    rbp = v14712;

    // 0x180019c56: mov rsi, rcx
    rsi = v14710;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v12483;

    // 0x180019c6b: mov rdi, r9
    rdi = v14724;

    // 0x180019c6e: imul rdi, rdx
    rdi = t299;

    // 0x180019c72: mov r8, rdi
    r8 = v14890;

    // 0x180019c75: shr r8, 0x20
    r8 = t300;

    // 0x180019c79: mov rcx, rdi
    rcx = v14890;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t301;

    // 0x180019c80: shr r8, cl
    r8 = t302;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v14929;

    // 0x180019c97: sub rcx, r12
    rcx = v14931;

    // 0x180019ca3: xor rdi, r8
    rdi = t303;

    // 0x180019ca6: imul rdi, rdx
    rdi = t304;

    // 0x180019caa: xor rdi, r9
    rdi = t305;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v14927;

    // 0x180019cb8: sub rcx, r13
    rcx = v14981;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v14884;

    // 0x180019cc4: sub rax, r13
    rax = v14929;

    // 0x180019cd1: imul rcx, rdi
    rcx = t306;

    // 0x180019cdf: xor r15, rcx
    r15 = t307;

    // 0x180019ce7: mov rbp, rax
    rbp = v15004;

    // 0x180019cea: mov ecx, r15d
    rcx = t308;

    // 0x180019cfa: imul rcx, rdi
    rcx = t309;

    // 0x180019d08: xor rdx, rcx
    rdx = t310;

    // 0x180019d0b: mov rcx, rdx
    rcx = v15058;

    // 0x180019d0e: xor rcx, rbp
    rcx = v15065;

    // 0x180019d11: add rbp, rax
    rbp = v15004;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v15002;

    // 0x180019d23: cmova rbp, rdx
    rbp = t311;

    // 0x180019d31: imul rax, rdi
    rax = t312;

    // 0x180019d44: xor rcx, r9
    rcx = t313;

    // 0x180019d47: xor rcx, rax
    rcx = t314;

    // 0x180019d54: imul rax, rdi
    rax = t315;

    // 0x180019d5f: sub r8, rax
    r8 = t316;

    // 0x180019d62: mov rdx, rbp
    rdx = v15111;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t317;
    *(uint8_t*)0x7fff001fee4e = t318;
    *(uint8_t*)0x7fff001fee4d = t319;
    *(uint8_t*)0x7fff001fee4c = t320;
    *(uint8_t*)0x7fff001fee4b = t321;
    *(uint8_t*)0x7fff001fee4a = t322;
    *(uint8_t*)0x7fff001fee49 = t323;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t324;
    *(uint8_t*)0x7fff001fee7e = t325;
    *(uint8_t*)0x7fff001fee7d = t326;
    *(uint8_t*)0x7fff001fee7c = t327;
    *(uint8_t*)0x7fff001fee7b = t328;
    *(uint8_t*)0x7fff001fee7a = t329;
    *(uint8_t*)0x7fff001fee79 = t330;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t331;
    *(uint8_t*)0x7fff001fee26 = t332;
    *(uint8_t*)0x7fff001fee25 = t333;
    *(uint8_t*)0x7fff001fee24 = t334;
    *(uint8_t*)0x7fff001fee23 = t335;
    *(uint8_t*)0x7fff001fee22 = t336;
    *(uint8_t*)0x7fff001fee21 = t337;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t338;
    *(uint8_t*)0x7fff001feebe = t339;
    *(uint8_t*)0x7fff001feebd = t340;
    *(uint8_t*)0x7fff001feebc = t341;
    *(uint8_t*)0x7fff001feebb = t342;
    *(uint8_t*)0x7fff001feeba = t343;
    *(uint8_t*)0x7fff001feeb9 = t344;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t345;
    *(uint8_t*)0x7fff001feec6 = t346;
    *(uint8_t*)0x7fff001feec5 = t347;
    *(uint8_t*)0x7fff001feec4 = t348;
    *(uint8_t*)0x7fff001feec3 = t349;
    *(uint8_t*)0x7fff001feec2 = t350;
    *(uint8_t*)0x7fff001feec1 = t351;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t352;
    *(uint8_t*)0x7fff001feee6 = t353;
    *(uint8_t*)0x7fff001feee5 = t354;
    *(uint8_t*)0x7fff001feee4 = t355;
    *(uint8_t*)0x7fff001feee3 = t356;
    *(uint8_t*)0x7fff001feee2 = t357;
    *(uint8_t*)0x7fff001feee1 = t358;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t359;
    *(uint8_t*)0x7fff001feefe = t360;
    *(uint8_t*)0x7fff001feefd = t361;
    *(uint8_t*)0x7fff001feefc = t362;
    *(uint8_t*)0x7fff001feefb = t363;
    *(uint8_t*)0x7fff001feefa = t364;
    *(uint8_t*)0x7fff001feef9 = t365;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t366;
    *(uint8_t*)0x7fff001fef0e = t367;
    *(uint8_t*)0x7fff001fef0d = t368;
    *(uint8_t*)0x7fff001fef0c = t369;
    *(uint8_t*)0x7fff001fef0b = t370;
    *(uint8_t*)0x7fff001fef0a = t371;
    *(uint8_t*)0x7fff001fef09 = t372;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t373;
    *(uint8_t*)0x7fff001fef36 = t374;
    *(uint8_t*)0x7fff001fef35 = t375;
    *(uint8_t*)0x7fff001fef34 = t376;
    *(uint8_t*)0x7fff001fef33 = t377;
    *(uint8_t*)0x7fff001fef32 = t378;
    *(uint8_t*)0x7fff001fef31 = t379;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t380;
    *(uint8_t*)0x7fff001fef66 = t381;
    *(uint8_t*)0x7fff001fef65 = t382;
    *(uint8_t*)0x7fff001fef64 = t383;
    *(uint8_t*)0x7fff001fef63 = t384;
    *(uint8_t*)0x7fff001fef62 = t385;
    *(uint8_t*)0x7fff001fef61 = t386;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t387;
    *(uint8_t*)0x7fff001fef7e = t388;
    *(uint8_t*)0x7fff001fef7d = t389;
    *(uint8_t*)0x7fff001fef7c = t390;
    *(uint8_t*)0x7fff001fef7b = t391;
    *(uint8_t*)0x7fff001fef7a = t392;
    *(uint8_t*)0x7fff001fef79 = t393;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t394;
    *(uint8_t*)0x7fff001fefbe = t395;
    *(uint8_t*)0x7fff001fefbd = t396;
    *(uint8_t*)0x7fff001fefbc = t397;
    *(uint8_t*)0x7fff001fefbb = t398;
    *(uint8_t*)0x7fff001fefba = t399;
    *(uint8_t*)0x7fff001fefb9 = t400;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803ed237: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18002489c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800248a7: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0xb67b01e3f33588ef5670c5bb69400856;

    // 0x1800248bd: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x180d0bcc7: push rbp
    *(uint8_t*)0x7fff001fee37 = t394;
    *(uint8_t*)0x7fff001fee36 = t395;
    *(uint8_t*)0x7fff001fee35 = t396;
    *(uint8_t*)0x7fff001fee34 = t397;
    *(uint8_t*)0x7fff001fee33 = t398;
    *(uint8_t*)0x7fff001fee32 = t399;
    *(uint8_t*)0x7fff001fee31 = t400;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d0bcf9: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xedc6efd6711c4285;

    // 0x180d0bd0d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xedc6efd6711c4286;

    // 0x180d0bd44: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xd512cc718f7b2ca5;

    // 0x180d0bd4b: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v2912;

    // 0x180d0bd5f: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xd512cc718f7b2ca6;

    // 0x180d0bd6b: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t401;
    *(uint8_t*)0x7fff001fee26 = t402;
    *(uint8_t*)0x7fff001fee25 = t403;
    *(uint8_t*)0x7fff001fee24 = t404;
    *(uint8_t*)0x7fff001fee23 = t405;
    *(uint8_t*)0x7fff001fee22 = t406;
    *(uint8_t*)0x7fff001fee21 = t407;
    *(uint64_t*)0x7fff001fee20 = v2944;

    // 0x180d0bda6: cmp rcx, r11
    *(bytes<0>*)<sym> = 0xc9f879ea2eb162b8;

    // 0x180d0bddd: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x180d0bde8: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v3113;

    // 0x180d0bdf4: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3126;

    // 0x180d0bdfd: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3139;

    // 0x180d0be06: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t408;
    *(uint8_t*)0x7fff001fedbe = t409;
    *(uint8_t*)0x7fff001fedbd = t410;
    *(uint8_t*)0x7fff001fedbc = t411;
    *(uint8_t*)0x7fff001fedbb = t412;
    *(uint8_t*)0x7fff001fedba = t413;
    *(uint8_t*)0x7fff001fedb9 = t414;
    *(uint64_t*)0x7fff001fedb8 = v3152;

    // 0x180d0be0f: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v3165;

    // 0x180d0be1b: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t415;
    *(uint8_t*)0x7fff001feda6 = t416;
    *(uint8_t*)0x7fff001feda5 = t417;
    *(uint8_t*)0x7fff001feda4 = t418;
    *(uint8_t*)0x7fff001feda3 = t419;
    *(uint8_t*)0x7fff001feda2 = t420;
    *(uint8_t*)0x7fff001feda1 = t421;
    *(uint64_t*)0x7fff001feda0 = v3178;

    // 0x180d0be2a: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t422;
    *(uint8_t*)0x7fff001fedfe = t423;
    *(uint8_t*)0x7fff001fedfd = t424;
    *(uint8_t*)0x7fff001fedfc = t425;
    *(uint8_t*)0x7fff001fedfb = t426;
    *(uint8_t*)0x7fff001fedfa = t427;
    *(uint8_t*)0x7fff001fedf9 = t428;
    *(uint64_t*)0x7fff001fedf8 = v3191;

    // 0x180d0be3e: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t429;
    *(uint8_t*)0x7fff001fecce = t430;
    *(uint8_t*)0x7fff001feccd = t431;
    *(uint8_t*)0x7fff001feccc = t432;
    *(uint8_t*)0x7fff001feccb = t433;
    *(uint8_t*)0x7fff001fecca = t434;
    *(uint8_t*)0x7fff001fecc9 = t435;
    *(uint64_t*)0x7fff001fecc8 = v3206;

    // 0x180d0be4d: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t436;
    *(uint8_t*)0x7fff001fecc6 = t437;
    *(uint8_t*)0x7fff001fecc5 = t438;
    *(uint8_t*)0x7fff001fecc4 = t439;
    *(uint8_t*)0x7fff001fecc3 = t440;
    *(uint8_t*)0x7fff001fecc2 = t441;
    *(uint8_t*)0x7fff001fecc1 = t442;
    *(uint64_t*)0x7fff001fecc0 = v3219;

    // 0x180d0be5c: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t443;
    *(uint8_t*)0x7fff001fed96 = t444;
    *(uint8_t*)0x7fff001fed95 = t445;
    *(uint8_t*)0x7fff001fed94 = t446;
    *(uint8_t*)0x7fff001fed93 = t447;
    *(uint8_t*)0x7fff001fed92 = t448;
    *(uint8_t*)0x7fff001fed91 = t449;
    *(uint64_t*)0x7fff001fed90 = v3232;

    // 0x180d0be6b: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3245;

    // 0x180d0be7a: mov qword ptr [rbp - 0x178], r9
    *(uint64_t*)0x7fff001fecb8 = v3258;

    // 0x180d0be89: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v3271;

    // 0x180d0be98: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t450;
    *(uint8_t*)0x7fff001fed5e = t451;
    *(uint8_t*)0x7fff001fed5d = t452;
    *(uint8_t*)0x7fff001fed5c = t453;
    *(uint8_t*)0x7fff001fed5b = t454;
    *(uint8_t*)0x7fff001fed5a = t455;
    *(uint8_t*)0x7fff001fed59 = t456;
    *(uint64_t*)0x7fff001fed58 = v3284;

    // 0x180d0bea7: mov qword ptr [rbp - 0x188], r9
    *(uint64_t*)0x7fff001feca8 = v3297;

    // 0x180d0bebc: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3312;

    // 0x180d0bf11: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v2942;

    // 0x180d0bf50: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3489;

    // 0x180d0bf54: lea eax, [rsi + 8]
    *(bytes<0>*)<sym> = t457;

    // 0x180d0bf5c: and eax, edx
    *(bytes<0>*)<sym> = t458;

    // 0x180d0bf67: cmp eax, 8
    *(bytes<0>*)<sym> = t459;

    // 0x180d0bf6d: add r9d, edx
    *(bytes<0>*)<sym> = t460;

    // 0x180d0bf84: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = t461;

    // 0x180d0bf8f: and r11d, edx
    *(bytes<0>*)<sym> = t462;

    // 0x180d0bf92: add r11d, r10d
    *(bytes<0>*)<sym> = t463;

    // 0x180d0bf95: or r9d, r11d
    *(bytes<0>*)<sym> = t464;

    // 0x180d0bfb3: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = t465;

    // 0x180d0bfc4: movzx edx, dl
    *(bytes<0>*)<sym> = t466;
    *(bytes<0>*)<sym> = t467;

    // 0x180d0bfdc: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2857;

    // 0x180d0bff2: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3737;

    // 0x180d0c00a: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t468;
    *(uint8_t*)0x7fff001fece6 = t469;
    *(uint8_t*)0x7fff001fece5 = t470;
    *(uint8_t*)0x7fff001fece4 = t471;
    *(uint8_t*)0x7fff001fece3 = t472;
    *(uint8_t*)0x7fff001fece2 = t473;
    *(uint8_t*)0x7fff001fece1 = t474;
    *(uint64_t*)0x7fff001fece0 = v3204;

    // 0x180d0c018: cmp r9, rax
    *(bytes<0>*)<sym> = t475;

    // 0x180d0c01b: adc esi, 0
    *(bytes<0>*)<sym> = t476;

    // 0x180d0c076: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3916;

    // 0x180d0c0ab: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3029;

    // 0x180d0c0e5: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4040;

    // 0x180d0c1b1: mov qword ptr [rbp - 0x160], rdi
    *(uint64_t*)0x7fff001fecd0 = v4291;

    // 0x180d0c1f7: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v4371;

    // 0x180d0c20b: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4393;

    // 0x180d0c2a9: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t477;
    *(uint8_t*)0x7fff001fecfe = t478;
    *(uint8_t*)0x7fff001fecfd = t479;
    *(uint8_t*)0x7fff001fecfc = t480;
    *(uint8_t*)0x7fff001fecfb = t481;
    *(uint8_t*)0x7fff001fecfa = t482;
    *(uint8_t*)0x7fff001fecf9 = t483;
    *(uint64_t*)0x7fff001fecf8 = v4568;

    // 0x180d0c2ca: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t484;
    *(uint8_t*)0x7fff001fecf6 = t485;
    *(uint8_t*)0x7fff001fecf5 = t486;
    *(uint8_t*)0x7fff001fecf4 = t487;
    *(uint8_t*)0x7fff001fecf3 = t488;
    *(uint8_t*)0x7fff001fecf2 = t489;
    *(uint8_t*)0x7fff001fecf1 = t490;
    *(uint64_t*)0x7fff001fecf0 = v4608;

    // 0x180d0c310: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t491;
    *(uint8_t*)0x7fff001fed06 = t492;
    *(uint8_t*)0x7fff001fed05 = t493;
    *(uint8_t*)0x7fff001fed04 = t494;
    *(uint8_t*)0x7fff001fed03 = t495;
    *(uint8_t*)0x7fff001fed02 = t496;
    *(uint8_t*)0x7fff001fed01 = t497;
    *(uint64_t*)0x7fff001fed00 = v4688;

    // 0x180d0c327: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4718;

    // 0x180d0c355: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4770;

    // 0x180d0c38b: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = t498;
    *(uint8_t*)0x7fff001fecee = t499;
    *(uint8_t*)0x7fff001feced = t500;
    *(uint8_t*)0x7fff001fecec = t501;
    *(uint8_t*)0x7fff001feceb = t502;
    *(uint8_t*)0x7fff001fecea = t503;
    *(uint8_t*)0x7fff001fece9 = t504;
    *(uint64_t*)0x7fff001fece8 = v4841;

    // 0x180d0c3d8: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4933;

    // 0x180d0c40f: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v3944;

    // 0x180d0c430: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v5046;

    // 0x180d0c44b: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v5072;

    // 0x180d0c498: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v5163;

    // 0x180d0c4a5: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5181;

    // 0x180d0c4df: mov edx, r14d
    *(bytes<0>*)<sym> = t505;

    // 0x180d0c4fa: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v5292;

    // 0x180d0c508: mov dword ptr [rbp - 0x40], esi
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x180d0c53e: mov qword ptr [rbp - 0x118], rbx
    *(uint64_t*)0x7fff001fed18 = v5374;

    // 0x180d0c552: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v5059;

    // 0x180d0c5c4: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v5539;

    // 0x180d0c5f0: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5592;

    // 0x180d0c605: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x8dae69403c02681e;

    // 0x180d0c648: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb552e94e4ade53d0;

    // 0x180d0c65c: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v5361;

    // 0x180d0c690: mov qword ptr [rcx + rbx], r13
    *(uint64_t*)0x7fff001ff020 = v5758;

    // 0x180d0c6b4: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8cf202dca7f5939a;

    // 0x180d0c6ee: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5868;

    // 0x180d0c735: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5969;

    // 0x180d0c740: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5991;

    // 0x180d0c763: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v6039;

    // 0x180d0c772: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v6066;

    // 0x180d0c788: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6104;

    // 0x180d0c793: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6131;

    // 0x180d0c7a1: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6151;

    // 0x180d0c7f6: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6236;

    // 0x180d0c800: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v6260;

    // 0x180d0c83a: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0c843: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0c86c: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0c884: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0c892: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0c8dd: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0c8ed: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0c903: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0c9c7: cmp r13, r10
    *(bytes<0>*)<sym> = v6895;

    // 0x180d0c9cd: cmp r11, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180d0c9ee: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v7028;

    // 0x180d0ca3f: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v7141;

    // 0x180d0cb18: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v6920;

    // 0x180d0cb3f: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t506;
    *(uint8_t*)0x7fff001fedfe = t507;
    *(uint8_t*)0x7fff001fedfd = t508;
    *(uint8_t*)0x7fff001fedfc = t509;
    *(uint8_t*)0x7fff001fedfb = t510;
    *(uint8_t*)0x7fff001fedfa = t511;
    *(uint8_t*)0x7fff001fedf9 = t512;
    *(uint64_t*)0x7fff001fedf8 = v7459;

    // 0x180d0cb8a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t513;
    *(uint8_t*)0x7fff001fed96 = t514;
    *(uint8_t*)0x7fff001fed95 = t515;
    *(uint8_t*)0x7fff001fed94 = t516;
    *(uint8_t*)0x7fff001fed93 = t517;
    *(uint8_t*)0x7fff001fed92 = t518;
    *(uint8_t*)0x7fff001fed91 = t519;
    *(uint64_t*)0x7fff001fed90 = v7566;

    // 0x180d0cc83: movzx eax, r11b
    *(bytes<0>*)<sym> = t520;
    *(bytes<0>*)<sym> = t521;

    // 0x180d0cc87: and eax, edx
    *(bytes<0>*)<sym> = t522;

    // 0x180d0ccd7: mov qword ptr [r12], r15
    *(uint64_t*)0x7fff001fee40 = v7952;

    // 0x180d0ccdf: mov qword ptr [r12 + 0x18], r13
    *(uint64_t*)0x7fff001fee58 = v7965;

    // 0x180d0cce8: mov qword ptr [r12 + 0x20], r13
    *(uint64_t*)0x7fff001fee60 = v7978;

    // 0x180d0ccf1: mov qword ptr [r12 + 0x38], r13
    *(uint64_t*)0x7fff001fee78 = v7991;

    // 0x180d0ccfd: mov qword ptr [r12 + 0x78], r13
    *(uint64_t*)0x7fff001feeb8 = v8004;

    // 0x180d0cd02: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t523;
    *(uint8_t*)0x7fff001feec6 = t524;
    *(uint8_t*)0x7fff001feec5 = t525;
    *(uint8_t*)0x7fff001feec4 = t526;
    *(uint8_t*)0x7fff001feec3 = t527;
    *(uint8_t*)0x7fff001feec2 = t528;
    *(uint8_t*)0x7fff001feec1 = t529;
    *(uint64_t*)0x7fff001feec0 = v7262;

    // 0x180d0cd0a: mov qword ptr [r12 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t530;
    *(uint8_t*)0x7fff001fef0e = t531;
    *(uint8_t*)0x7fff001fef0d = t532;
    *(uint8_t*)0x7fff001fef0c = t533;
    *(uint8_t*)0x7fff001fef0b = t534;
    *(uint8_t*)0x7fff001fef0a = t535;
    *(uint8_t*)0x7fff001fef09 = t536;
    *(uint64_t*)0x7fff001fef08 = v7408;

    // 0x180d0cd16: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t537;
    *(uint8_t*)0x7fff001fef66 = t538;
    *(uint8_t*)0x7fff001fef65 = t539;
    *(uint8_t*)0x7fff001fef64 = t540;
    *(uint8_t*)0x7fff001fef63 = t541;
    *(uint8_t*)0x7fff001fef62 = t542;
    *(uint8_t*)0x7fff001fef61 = t543;
    *(uint64_t*)0x7fff001fef60 = v8039;

    // 0x180d0cd25: mov qword ptr [r12 + 0x138], rdi
    *(uint8_t*)0x7fff001fef7f = t544;
    *(uint8_t*)0x7fff001fef7e = t545;
    *(uint8_t*)0x7fff001fef7d = t546;
    *(uint8_t*)0x7fff001fef7c = t547;
    *(uint8_t*)0x7fff001fef7b = t548;
    *(uint8_t*)0x7fff001fef7a = t549;
    *(uint8_t*)0x7fff001fef79 = t550;
    *(uint64_t*)0x7fff001fef78 = v8052;

    // 0x180d0cd2d: mov qword ptr [r12 + 0x150], r10
    *(uint64_t*)0x7fff001fef90 = v7773;

    // 0x180d0cd35: mov qword ptr [r12 + 0x158], rbx
    *(uint64_t*)0x7fff001fef98 = v7781;

    // 0x180d0cd3d: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v7905;

    // 0x180d0cd59: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t551;
    *(uint8_t*)0x7fff001fefbe = t552;
    *(uint8_t*)0x7fff001fefbd = t553;
    *(uint8_t*)0x7fff001fefbc = t554;
    *(uint8_t*)0x7fff001fefbb = t555;
    *(uint8_t*)0x7fff001fefba = t556;
    *(uint8_t*)0x7fff001fefb9 = t557;
    *(uint64_t*)0x7fff001fefb8 = v8127;

    // 0x180d0cdae: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8214;

    // 0x180d0cdb8: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8233;

    // 0x180d0cdc0: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8233;

    // 0x180d0cdc8: mov qword ptr [r12 + 0x1a8], rdi
    *(uint64_t*)0x7fff001fefe8 = v8150;

    // 0x180d0ce09: mov qword ptr [r12 + 0x1b8], rcx
    *(uint64_t*)0x7fff001feff8 = v8311;

    // 0x18006d4d4: push r15
    *(uint8_t*)0x7fff001feff7 = t558;
    *(uint8_t*)0x7fff001feff6 = t559;
    *(uint8_t*)0x7fff001feff5 = t560;
    *(uint8_t*)0x7fff001feff4 = t561;
    *(uint8_t*)0x7fff001feff3 = t562;
    *(uint8_t*)0x7fff001feff2 = t563;
    *(uint8_t*)0x7fff001feff1 = t564;
    *(uint64_t*)0x7fff001feff0 = v8590;

    // 0x18006d4d6: push r14
    *(uint8_t*)0x7fff001fefef = t565;
    *(uint8_t*)0x7fff001fefee = t566;
    *(uint8_t*)0x7fff001fefed = t567;
    *(uint8_t*)0x7fff001fefec = t568;
    *(uint8_t*)0x7fff001fefeb = t569;
    *(uint8_t*)0x7fff001fefea = t570;
    *(uint8_t*)0x7fff001fefe9 = t571;
    *(uint64_t*)0x7fff001fefe8 = v8594;

    // 0x18006d4d8: push r13
    *(uint8_t*)0x7fff001fefe7 = t572;
    *(uint8_t*)0x7fff001fefe6 = t573;
    *(uint8_t*)0x7fff001fefe5 = t574;
    *(uint8_t*)0x7fff001fefe4 = t575;
    *(uint8_t*)0x7fff001fefe3 = t576;
    *(uint8_t*)0x7fff001fefe2 = t577;
    *(uint8_t*)0x7fff001fefe1 = t578;
    *(uint64_t*)0x7fff001fefe0 = v8614;

    // 0x18006d4da: push r12
    *(uint64_t*)0x7fff001fefd8 = v8604;

    // 0x18006d4dc: push rsi
    *(uint8_t*)0x7fff001fefd7 = t579;
    *(uint8_t*)0x7fff001fefd6 = t580;
    *(uint8_t*)0x7fff001fefd5 = t581;
    *(uint8_t*)0x7fff001fefd4 = t582;
    *(uint8_t*)0x7fff001fefd3 = t583;
    *(uint8_t*)0x7fff001fefd2 = t584;
    *(uint8_t*)0x7fff001fefd1 = t585;
    *(uint64_t*)0x7fff001fefd0 = v8610;

    // 0x18006d4dd: push rdi
    *(uint8_t*)0x7fff001fefcf = t586;
    *(uint8_t*)0x7fff001fefce = t587;
    *(uint8_t*)0x7fff001fefcd = t588;
    *(uint8_t*)0x7fff001fefcc = t589;
    *(uint8_t*)0x7fff001fefcb = t590;
    *(uint8_t*)0x7fff001fefca = t591;
    *(uint8_t*)0x7fff001fefc9 = t592;
    *(uint64_t*)0x7fff001fefc8 = v8568;

    // 0x18006d4de: push rbp
    *(uint8_t*)0x7fff001fefc7 = t593;
    *(uint8_t*)0x7fff001fefc6 = t594;
    *(uint8_t*)0x7fff001fefc5 = t595;
    *(uint8_t*)0x7fff001fefc4 = t596;
    *(uint8_t*)0x7fff001fefc3 = t597;
    *(uint8_t*)0x7fff001fefc2 = t598;
    *(uint8_t*)0x7fff001fefc1 = t599;
    *(uint64_t*)0x7fff001fefc0 = v8624;

    // 0x18006d4df: push rbx
    *(uint8_t*)0x7fff001fefbf = t600;
    *(uint8_t*)0x7fff001fefbe = t601;
    *(uint8_t*)0x7fff001fefbd = t602;
    *(uint8_t*)0x7fff001fefbc = t603;
    *(uint8_t*)0x7fff001fefbb = t604;
    *(uint8_t*)0x7fff001fefba = t605;
    *(uint8_t*)0x7fff001fefb9 = t606;
    *(uint64_t*)0x7fff001fefb8 = v8602;

    // 0x18006d50f: test r14, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t607;
    *(uint8_t*)0x7fff001fee4e = t608;
    *(uint8_t*)0x7fff001fee4d = t609;
    *(uint8_t*)0x7fff001fee4c = t610;
    *(uint8_t*)0x7fff001fee4b = t611;
    *(uint8_t*)0x7fff001fee4a = t612;
    *(uint8_t*)0x7fff001fee49 = t613;
    *(uint64_t*)0x7fff001fee48 = v8812;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v8622;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8881;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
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
    *(uint8_t*)0x7fff001fee7f = t614;
    *(uint8_t*)0x7fff001fee7e = t615;
    *(uint8_t*)0x7fff001fee7d = t616;
    *(uint8_t*)0x7fff001fee7c = t617;
    *(uint8_t*)0x7fff001fee7b = t618;
    *(uint8_t*)0x7fff001fee7a = t619;
    *(uint8_t*)0x7fff001fee79 = t620;
    *(uint64_t*)0x7fff001fee78 = v8782;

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
    *(uint64_t*)0x7fff001fee28 = v8895;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t621;
    *(uint8_t*)0x7fff001fee26 = t622;
    *(uint8_t*)0x7fff001fee25 = t623;
    *(uint8_t*)0x7fff001fee24 = t624;
    *(uint8_t*)0x7fff001fee23 = t625;
    *(uint8_t*)0x7fff001fee22 = t626;
    *(uint8_t*)0x7fff001fee21 = t627;
    *(uint64_t*)0x7fff001fee20 = v8806;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v9006;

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
    *(uint8_t*)0x7fff001feebf = t628;
    *(uint8_t*)0x7fff001feebe = t629;
    *(uint8_t*)0x7fff001feebd = t630;
    *(uint8_t*)0x7fff001feebc = t631;
    *(uint8_t*)0x7fff001feebb = t632;
    *(uint8_t*)0x7fff001feeba = t633;
    *(uint8_t*)0x7fff001feeb9 = t634;
    *(uint64_t*)0x7fff001feeb8 = v8775;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v8756;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8586;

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
    *(uint8_t*)0x7fff001feee7 = t635;
    *(uint8_t*)0x7fff001feee6 = t636;
    *(uint8_t*)0x7fff001feee5 = t637;
    *(uint8_t*)0x7fff001feee4 = t638;
    *(uint8_t*)0x7fff001feee3 = t639;
    *(uint8_t*)0x7fff001feee2 = t640;
    *(uint8_t*)0x7fff001feee1 = t641;
    *(uint64_t*)0x7fff001feee0 = v8827;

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
    *(uint8_t*)0x7fff001feeff = t642;
    *(uint8_t*)0x7fff001feefe = t643;
    *(uint8_t*)0x7fff001feefd = t644;
    *(uint8_t*)0x7fff001feefc = t645;
    *(uint8_t*)0x7fff001feefb = t646;
    *(uint8_t*)0x7fff001feefa = t647;
    *(uint8_t*)0x7fff001feef9 = t648;
    *(uint64_t*)0x7fff001feef8 = v8824;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v9022;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v9170;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t649;
    *(uint8_t*)0x7fff001fef0e = t650;
    *(uint8_t*)0x7fff001fef0d = t651;
    *(uint8_t*)0x7fff001fef0c = t652;
    *(uint8_t*)0x7fff001fef0b = t653;
    *(uint8_t*)0x7fff001fef0a = t654;
    *(uint8_t*)0x7fff001fef09 = t655;
    *(uint64_t*)0x7fff001fef08 = v8596;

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
    *(uint8_t*)0x7fff001fef37 = t656;
    *(uint8_t*)0x7fff001fef36 = t657;
    *(uint8_t*)0x7fff001fef35 = t658;
    *(uint8_t*)0x7fff001fef34 = t659;
    *(uint8_t*)0x7fff001fef33 = t660;
    *(uint8_t*)0x7fff001fef32 = t661;
    *(uint8_t*)0x7fff001fef31 = t662;
    *(uint64_t*)0x7fff001fef30 = v9019;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8818;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t663;
    *(uint8_t*)0x7fff001fef66 = t664;
    *(uint8_t*)0x7fff001fef65 = t665;
    *(uint8_t*)0x7fff001fef64 = t666;
    *(uint8_t*)0x7fff001fef63 = t667;
    *(uint8_t*)0x7fff001fef62 = t668;
    *(uint8_t*)0x7fff001fef61 = t669;
    *(uint64_t*)0x7fff001fef60 = v8815;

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
    *(uint8_t*)0x7fff001fef7f = t670;
    *(uint8_t*)0x7fff001fef7e = t671;
    *(uint8_t*)0x7fff001fef7d = t672;
    *(uint8_t*)0x7fff001fef7c = t673;
    *(uint8_t*)0x7fff001fef7b = t674;
    *(uint8_t*)0x7fff001fef7a = t675;
    *(uint8_t*)0x7fff001fef79 = t676;
    *(uint64_t*)0x7fff001fef78 = v8821;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v9183;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t677;
    *(uint8_t*)0x7fff001fefbe = t678;
    *(uint8_t*)0x7fff001fefbd = t679;
    *(uint8_t*)0x7fff001fefbc = t680;
    *(uint8_t*)0x7fff001fefbb = t681;
    *(uint8_t*)0x7fff001fefba = t682;
    *(uint8_t*)0x7fff001fefb9 = t683;
    *(uint64_t*)0x7fff001fefb8 = v8809;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v8628;

    // 0x180406791: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9449;

    // 0x180f4e1e3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9482;

    // 0x180f4e1f4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9503;

    // 0x1816d1913: push rbp
    *(uint8_t*)0x7fff001fee37 = t677;
    *(uint8_t*)0x7fff001fee36 = t678;
    *(uint8_t*)0x7fff001fee35 = t679;
    *(uint8_t*)0x7fff001fee34 = t680;
    *(uint8_t*)0x7fff001fee33 = t681;
    *(uint8_t*)0x7fff001fee32 = t682;
    *(uint8_t*)0x7fff001fee31 = t683;
    *(uint64_t*)0x7fff001fee30 = v8809;

    // 0x1816d1922: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x2b;
    *(uint8_t*)0x7fff001fed96 = 0x84;
    *(uint8_t*)0x7fff001fed95 = 0x51;
    *(uint8_t*)0x7fff001fed94 = 0x9d;
    *(uint8_t*)0x7fff001fed93 = 0x27;
    *(uint8_t*)0x7fff001fed92 = 0xbd;
    *(uint8_t*)0x7fff001fed91 = 0x87;
    *(uint64_t*)0x7fff001fed90 = v9564;

    // 0x1816d1949: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xf0;
    *(uint8_t*)0x7fff001fece6 = 0xe4;
    *(uint8_t*)0x7fff001fece5 = 0x48;
    *(uint8_t*)0x7fff001fece4 = 0x8b;
    *(uint8_t*)0x7fff001fece3 = 0xad;
    *(uint8_t*)0x7fff001fece2 = 0xdf;
    *(uint8_t*)0x7fff001fece1 = 0x79;
    *(uint64_t*)0x7fff001fece0 = v9583;

    // 0x1816d195a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2e9bbe3f02b22513;

    // 0x1816d1961: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1816d1971: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2e9bbe3f02b22514;

    // 0x1816d197a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9636;

    // 0x1816d19b8: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0xe6;
    *(uint8_t*)0x7fff001fecce = 0x5e;
    *(uint8_t*)0x7fff001feccd = 0xef;
    *(uint8_t*)0x7fff001feccc = 0x5;
    *(uint8_t*)0x7fff001feccb = 0xfd;
    *(uint8_t*)0x7fff001fecca = 0xee;
    *(uint8_t*)0x7fff001fecc9 = 0x5;
    *(uint64_t*)0x7fff001fecc8 = v9705;

    // 0x1816d19ce: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x8f;
    *(uint8_t*)0x7fff001fecc6 = 0x9a;
    *(uint8_t*)0x7fff001fecc5 = 0xc9;
    *(uint8_t*)0x7fff001fecc4 = 0xa0;
    *(uint8_t*)0x7fff001fecc3 = 0xce;
    *(uint8_t*)0x7fff001fecc2 = 0xda;
    *(uint8_t*)0x7fff001fecc1 = 0xd3;
    *(uint64_t*)0x7fff001fecc0 = v9732;

    // 0x1816d19d9: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v9751;

    // 0x1816d19f3: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t684;
    *(uint8_t*)0x7fff001fedb6 = t685;
    *(uint8_t*)0x7fff001fedb5 = t686;
    *(uint8_t*)0x7fff001fedb4 = t687;
    *(uint8_t*)0x7fff001fedb3 = t688;
    *(uint8_t*)0x7fff001fedb2 = t689;
    *(uint8_t*)0x7fff001fedb1 = t690;
    *(uint64_t*)0x7fff001fedb0 = v9776;

    // 0x1816d19fc: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t691;
    *(uint8_t*)0x7fff001fed1e = t692;
    *(uint8_t*)0x7fff001fed1d = t693;
    *(uint8_t*)0x7fff001fed1c = t694;
    *(uint8_t*)0x7fff001fed1b = t695;
    *(uint8_t*)0x7fff001fed1a = t696;
    *(uint8_t*)0x7fff001fed19 = t697;
    *(uint64_t*)0x7fff001fed18 = v9789;

    // 0x1816d1a08: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xb6;
    *(uint64_t*)0x7fff001fed78 = v9802;

    // 0x1816d1a14: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t698;
    *(uint8_t*)0x7fff001fed0e = t699;
    *(uint8_t*)0x7fff001fed0d = t700;
    *(uint8_t*)0x7fff001fed0c = t701;
    *(uint8_t*)0x7fff001fed0b = t702;
    *(uint8_t*)0x7fff001fed0a = t703;
    *(uint8_t*)0x7fff001fed09 = t704;
    *(uint64_t*)0x7fff001fed08 = v9815;

    // 0x1816d1a23: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x94;
    *(uint8_t*)0x7fff001fed06 = 0xd0;
    *(uint8_t*)0x7fff001fed05 = 0x49;
    *(uint8_t*)0x7fff001fed04 = 0xbb;
    *(uint8_t*)0x7fff001fed03 = 0x13;
    *(uint8_t*)0x7fff001fed02 = 0x31;
    *(uint8_t*)0x7fff001fed01 = 0x11;
    *(uint64_t*)0x7fff001fed00 = v9828;

    // 0x1816d1a32: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t705;
    *(uint8_t*)0x7fff001fedce = t706;
    *(uint8_t*)0x7fff001fedcd = t707;
    *(uint8_t*)0x7fff001fedcc = t708;
    *(uint8_t*)0x7fff001fedcb = t709;
    *(uint8_t*)0x7fff001fedca = t710;
    *(uint8_t*)0x7fff001fedc9 = t711;
    *(uint64_t*)0x7fff001fedc8 = v9841;

    // 0x1816d1a3e: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t712;
    *(uint8_t*)0x7fff001fecfe = t713;
    *(uint8_t*)0x7fff001fecfd = t714;
    *(uint8_t*)0x7fff001fecfc = t715;
    *(uint8_t*)0x7fff001fecfb = t716;
    *(uint8_t*)0x7fff001fecfa = t717;
    *(uint8_t*)0x7fff001fecf9 = t718;
    *(uint64_t*)0x7fff001fecf8 = v9854;

    // 0x1816d1a4d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t719;
    *(uint8_t*)0x7fff001fedfe = t720;
    *(uint8_t*)0x7fff001fedfd = t721;
    *(uint8_t*)0x7fff001fedfc = t722;
    *(uint8_t*)0x7fff001fedfb = t723;
    *(uint8_t*)0x7fff001fedfa = t724;
    *(uint8_t*)0x7fff001fedf9 = t725;
    *(uint64_t*)0x7fff001fedf8 = v9867;

    // 0x1816d1a59: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v9880;

    // 0x1816d1a68: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t726;
    *(uint8_t*)0x7fff001fed86 = t727;
    *(uint8_t*)0x7fff001fed85 = t728;
    *(uint8_t*)0x7fff001fed84 = t729;
    *(uint8_t*)0x7fff001fed83 = t730;
    *(uint8_t*)0x7fff001fed82 = t731;
    *(uint8_t*)0x7fff001fed81 = t732;
    *(uint64_t*)0x7fff001fed80 = v9893;

    // 0x1816d1a77: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t733;
    *(uint8_t*)0x7fff001fecf6 = t734;
    *(uint8_t*)0x7fff001fecf5 = t735;
    *(uint8_t*)0x7fff001fecf4 = t736;
    *(uint8_t*)0x7fff001fecf3 = t737;
    *(uint8_t*)0x7fff001fecf2 = t738;
    *(uint8_t*)0x7fff001fecf1 = t739;
    *(uint64_t*)0x7fff001fecf0 = v9906;

    // 0x1816d1a86: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9919;

    // 0x1816d1a95: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v9932;

    // 0x1816d1aa4: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9945;

    // 0x1816d1aab: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v9445;

    // 0x1816d1ac4: movdqu xmmword ptr [rdx + rax], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0x8f9ac9a0cedad300;

    // 0x1816d1ae9: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t740;
    *(uint8_t*)0x7fff001fee26 = t741;
    *(uint8_t*)0x7fff001fee25 = t742;
    *(uint8_t*)0x7fff001fee24 = t743;
    *(uint8_t*)0x7fff001fee23 = t744;
    *(uint8_t*)0x7fff001fee22 = t745;
    *(uint8_t*)0x7fff001fee21 = t746;
    *(uint64_t*)0x7fff001fee20 = v10013;

    // 0x1816d1b04: cmp r10, r9
    *(bytes<0>*)<sym> = 0xfd6f111012a6b487;

    // 0x1816d1b18: cmp rbx, r9
    *(bytes<0>*)<sym> = 0xfd6f111012a6b488;

    // 0x1816d1b25: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10072;

    // 0x1816d1b3c: mov r9d, r14d
    *(bytes<0>*)<sym> = t747;

    // 0x1816d1bc6: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf1;
    *(uint64_t*)0x7fff001fed98 = v10235;

    // 0x1816d1bd1: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v10254;

    // 0x1816d1bf1: cmp r11d, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1816d1bfd: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816d1c0d: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10366;

    // 0x1816d1c48: cmp r12, r9
    *(bytes<0>*)<sym> = 0xc09128a33238cda4;

    // 0x1816d1c6c: cmp r9, rax
    *(bytes<0>*)<sym> = t748;

    // 0x1816d1c6f: adc r14d, 0
    *(bytes<0>*)<sym> = t749;

    // 0x1816d1cc1: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10607;

    // 0x1816d1ce5: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v10647;

    // 0x1816d1d13: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v10707;

    // 0x1816d1d41: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v10767;

    // 0x1816d1d69: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v9577;

    // 0x1816d1d73: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0xa2;
    *(uint8_t*)0x7fff001fee06 = 0x9b;
    *(uint8_t*)0x7fff001fee05 = 0x2;
    *(uint8_t*)0x7fff001fee04 = 0xe2;
    *(uint64_t*)0x7fff001fee00 = v10836;

    // 0x1816d1dfa: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10442;

    // 0x1816d1e12: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x57;
    *(uint8_t*)0x7fff001fed36 = 0x42;
    *(uint8_t*)0x7fff001fed35 = 0x7b;
    *(uint8_t*)0x7fff001fed34 = 0xf;
    *(uint8_t*)0x7fff001fed33 = 0x15;
    *(uint8_t*)0x7fff001fed32 = 0xd8;
    *(uint8_t*)0x7fff001fed31 = 0x2a;
    *(uint64_t*)0x7fff001fed30 = v11014;

    // 0x1816d1e5f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v11122;

    // 0x1816d1f47: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x8b;
    *(uint8_t*)0x7fff001fedee = 0x67;
    *(uint8_t*)0x7fff001feded = 0xc6;
    *(uint8_t*)0x7fff001fedec = 0x54;
    *(uint8_t*)0x7fff001fedeb = 0xaa;
    *(uint8_t*)0x7fff001fedea = 0xe8;
    *(uint8_t*)0x7fff001fede9 = 0xfb;
    *(uint64_t*)0x7fff001fede8 = v10628;

    // 0x1816d1f52: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0xc6;
    *(uint8_t*)0x7fff001fed3e = 0x36;
    *(uint8_t*)0x7fff001fed3d = 0x8d;
    *(uint8_t*)0x7fff001fed3c = 0x98;
    *(uint8_t*)0x7fff001fed3b = 0xe;
    *(uint8_t*)0x7fff001fed3a = 0x9f;
    *(uint8_t*)0x7fff001fed39 = 0x9e;
    *(uint64_t*)0x7fff001fed38 = v11401;

    // 0x1816d1f66: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0xd7;
    *(uint8_t*)0x7fff001fede6 = 0xa3;
    *(uint8_t*)0x7fff001fede5 = 0xb1;
    *(uint8_t*)0x7fff001fede4 = 0x6a;
    *(uint64_t*)0x7fff001fede0 = v11422;

    // 0x1816d1f70: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t750;
    *(uint8_t*)0x7fff001fed26 = t751;
    *(uint8_t*)0x7fff001fed25 = t752;
    *(uint8_t*)0x7fff001fed24 = t753;
    *(uint8_t*)0x7fff001fed23 = t754;
    *(uint8_t*)0x7fff001fed22 = t755;
    *(uint8_t*)0x7fff001fed21 = t756;
    *(uint64_t*)0x7fff001fed20 = v11443;

    // 0x1816d1fc6: cmp r11, rax
    *(bytes<0>*)<sym> = t757;

    // 0x1816d1fdb: mov dword ptr [rdx + rcx], eax
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint8_t*)0x7fff001ff120 = 0x0;
    *(uint32_t*)0x7fff001ff120 = 0x0;

    // 0x1816d1ff6: and r9d, esi
    *(bytes<0>*)<sym> = t758;

    // 0x1816d1ff9: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t759;
    *(uint8_t*)0x7fff001fed46 = t760;
    *(uint8_t*)0x7fff001fed45 = t761;
    *(uint8_t*)0x7fff001fed44 = t762;
    *(uint8_t*)0x7fff001fed43 = t763;
    *(uint8_t*)0x7fff001fed42 = t764;
    *(uint8_t*)0x7fff001fed41 = t765;
    *(uint64_t*)0x7fff001fed40 = v11577;

    // 0x1816d2068: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11707;

    // 0x1816d208f: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x36;
    *(uint8_t*)0x7fff001fed4e = 0x45;
    *(uint8_t*)0x7fff001fed4d = 0xce;
    *(uint8_t*)0x7fff001fed4c = 0xf3;
    *(uint8_t*)0x7fff001fed4b = 0x4a;
    *(uint8_t*)0x7fff001fed4a = 0x7b;
    *(uint8_t*)0x7fff001fed49 = 0x49;
    *(uint64_t*)0x7fff001fed48 = v11755;

    // 0x1816d209c: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1816d20d6: mov qword ptr [rcx + r10], r15
    *(uint64_t*)0x7fff001feca0 = v11826;

    // 0x1816d20f1: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xee;
    *(uint8_t*)0x7fff001fed56 = 0xe4;
    *(uint8_t*)0x7fff001fed55 = 0xab;
    *(uint8_t*)0x7fff001fed54 = 0x3d;
    *(uint8_t*)0x7fff001fed53 = 0xf5;
    *(uint8_t*)0x7fff001fed52 = 0xa0;
    *(uint8_t*)0x7fff001fed51 = 0xb4;
    *(uint64_t*)0x7fff001fed50 = v11861;

    // 0x1816d20fc: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1816d210d: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v11641;

    // 0x1816d213a: mov qword ptr [rcx + r13], r15
    *(uint64_t*)0x7fff001feca0 = v11826;

    // 0x1816d2160: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xe2;
    *(uint8_t*)0x7fff001fed5e = 0x80;
    *(uint8_t*)0x7fff001fed5d = 0xde;
    *(uint8_t*)0x7fff001fed5c = 0x99;
    *(uint8_t*)0x7fff001fed5b = 0x8c;
    *(uint8_t*)0x7fff001fed5a = 0x9f;
    *(uint8_t*)0x7fff001fed59 = 0x8a;
    *(uint64_t*)0x7fff001fed58 = v11994;

    // 0x1816d216d: mov dword ptr [rbp - 0x6c], eax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x1816d21a7: mov qword ptr [rcx + r11], r15
    *(uint8_t*)0x7fff001feca7 = t766;
    *(uint8_t*)0x7fff001feca6 = t767;
    *(uint8_t*)0x7fff001feca5 = t768;
    *(uint8_t*)0x7fff001feca4 = t769;
    *(uint8_t*)0x7fff001feca3 = t770;
    *(uint8_t*)0x7fff001feca2 = t771;
    *(uint8_t*)0x7fff001feca1 = t772;
    *(uint64_t*)0x7fff001feca0 = v12065;

    // 0x1816d21b5: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0xb5;
    *(uint8_t*)0x7fff001fedde = 0xdb;
    *(uint8_t*)0x7fff001feddd = 0x46;
    *(uint8_t*)0x7fff001feddc = 0x3c;
    *(uint8_t*)0x7fff001feddb = 0xa8;
    *(uint8_t*)0x7fff001fedda = 0x67;
    *(uint8_t*)0x7fff001fedd9 = 0xaa;
    *(uint64_t*)0x7fff001fedd8 = v12091;

    // 0x1816d21d6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12139;

    // 0x1816d225e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12296;

    // 0x1816d2273: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb3094204dd903164;

    // 0x1816d2279: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1816d22b6: mov qword ptr [rcx + r8], r10
    *(uint8_t*)0x7fff001feca7 = 0xd7;
    *(uint8_t*)0x7fff001feca6 = 0xa3;
    *(uint8_t*)0x7fff001feca5 = 0xb1;
    *(uint8_t*)0x7fff001feca4 = 0x6a;
    *(uint8_t*)0x7fff001feca3 = 0x40;
    *(uint8_t*)0x7fff001feca2 = 0x52;
    *(uint8_t*)0x7fff001feca1 = 0x5;
    *(uint64_t*)0x7fff001feca0 = v12382;

    // 0x1816d22d0: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb5d54e8358c88b65;

    // 0x1816d22d9: mov dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1816d230f: mov qword ptr [rcx + r14], r8
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v12483;

    // 0x1816d231a: mov r14d, ebx
    *(bytes<0>*)<sym> = t773;

    // 0x1816d2332: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x2ec873d9f76f6772;

    // 0x1816d2338: mov dword ptr [rbp - 0x30], edx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1816d236a: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x61;
    *(uint8_t*)0x7fff001fed76 = 0xf2;
    *(uint8_t*)0x7fff001fed75 = 0xa3;
    *(uint8_t*)0x7fff001fed74 = 0xe1;
    *(uint8_t*)0x7fff001fed73 = 0x33;
    *(uint8_t*)0x7fff001fed72 = 0xcd;
    *(uint8_t*)0x7fff001fed71 = 0x8b;
    *(uint64_t*)0x7fff001fed70 = v12608;

    // 0x1816d2475: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12917;

    // 0x1816d24a2: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12972;

    // 0x1816d2520: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v13133;

    // 0x1816d252a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t774;
    *(uint8_t*)0x7fff001fee0e = t775;
    *(uint8_t*)0x7fff001fee0d = t776;
    *(uint8_t*)0x7fff001fee0c = t777;
    *(uint8_t*)0x7fff001fee0b = t778;
    *(uint8_t*)0x7fff001fee0a = t779;
    *(uint8_t*)0x7fff001fee09 = t780;
    *(uint64_t*)0x7fff001fee08 = v13157;

    // 0x1816d26f5: mov qword ptr [r15], r13
    *(uint8_t*)0x7fff001fee47 = t781;
    *(uint8_t*)0x7fff001fee46 = t782;
    *(uint8_t*)0x7fff001fee45 = t783;
    *(uint8_t*)0x7fff001fee44 = t784;
    *(uint8_t*)0x7fff001fee43 = t785;
    *(uint8_t*)0x7fff001fee42 = t786;
    *(uint8_t*)0x7fff001fee41 = t787;
    *(uint64_t*)0x7fff001fee40 = v13736;

    // 0x1816d26f8: mov qword ptr [r15 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t788;
    *(uint8_t*)0x7fff001fee7e = t789;
    *(uint8_t*)0x7fff001fee7d = t790;
    *(uint8_t*)0x7fff001fee7c = t791;
    *(uint8_t*)0x7fff001fee7b = t792;
    *(uint8_t*)0x7fff001fee7a = t793;
    *(uint8_t*)0x7fff001fee79 = t794;
    *(uint64_t*)0x7fff001fee78 = v13345;

    // 0x1816d26fc: mov qword ptr [r15 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t795;
    *(uint8_t*)0x7fff001feebe = t796;
    *(uint8_t*)0x7fff001feebd = t797;
    *(uint8_t*)0x7fff001feebc = t798;
    *(uint8_t*)0x7fff001feebb = t799;
    *(uint8_t*)0x7fff001feeba = t800;
    *(uint8_t*)0x7fff001feeb9 = t801;
    *(uint64_t*)0x7fff001feeb8 = v13468;

    // 0x1816d2700: mov qword ptr [r15 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xf1;
    *(uint64_t*)0x7fff001feec0 = v13592;

    // 0x1816d2707: mov qword ptr [r15 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t802;
    *(uint8_t*)0x7fff001fef0e = t803;
    *(uint8_t*)0x7fff001fef0d = t804;
    *(uint8_t*)0x7fff001fef0c = t805;
    *(uint8_t*)0x7fff001fef0b = t806;
    *(uint8_t*)0x7fff001fef0a = t807;
    *(uint8_t*)0x7fff001fef09 = t808;
    *(uint64_t*)0x7fff001fef08 = v13673;

    // 0x1816d2733: mov qword ptr [r15 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v13839;

    // 0x1816d282a: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t809;
    *(uint8_t*)0x7fff001fefb6 = t810;
    *(uint8_t*)0x7fff001fefb5 = t811;
    *(uint8_t*)0x7fff001fefb4 = t812;
    *(uint8_t*)0x7fff001fefb3 = t813;
    *(uint8_t*)0x7fff001fefb2 = t814;
    *(uint8_t*)0x7fff001fefb1 = t815;
    *(uint64_t*)0x7fff001fefb0 = v14096;

    // 0x1816d28ce: mov qword ptr [r15 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v14280;

    // 0x1816d28d5: mov qword ptr [r15 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v14288;

    // 0x1816d2944: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t816;
    *(uint8_t*)0x7fff001fefde = t817;
    *(uint8_t*)0x7fff001fefdd = t818;
    *(uint8_t*)0x7fff001fefdc = t819;
    *(uint8_t*)0x7fff001fefdb = t820;
    *(uint8_t*)0x7fff001fefda = t821;
    *(uint8_t*)0x7fff001fefd9 = t822;
    *(uint64_t*)0x7fff001fefd8 = v14410;

    // 0x1816d295c: mov qword ptr [r15 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v14439;

    // 0x180403f07: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x3f;
    *(uint64_t*)0x7fff001fee38 = 0x180403f0c;

    // 0x180403f14: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x3f;
    *(uint64_t*)0x7fff001feff8 = 0x180403f19;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t823;
    *(uint8_t*)0x7fff001feff6 = t824;
    *(uint8_t*)0x7fff001feff5 = t825;
    *(uint8_t*)0x7fff001feff4 = t826;
    *(uint8_t*)0x7fff001feff3 = t827;
    *(uint8_t*)0x7fff001feff2 = t828;
    *(uint8_t*)0x7fff001feff1 = t829;
    *(uint64_t*)0x7fff001feff0 = v14718;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t830;
    *(uint8_t*)0x7fff001fefee = t831;
    *(uint8_t*)0x7fff001fefed = t832;
    *(uint8_t*)0x7fff001fefec = t833;
    *(uint8_t*)0x7fff001fefeb = t834;
    *(uint8_t*)0x7fff001fefea = t835;
    *(uint8_t*)0x7fff001fefe9 = t836;
    *(uint64_t*)0x7fff001fefe8 = v14722;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t837;
    *(uint8_t*)0x7fff001fefe6 = t838;
    *(uint8_t*)0x7fff001fefe5 = t839;
    *(uint8_t*)0x7fff001fefe4 = t840;
    *(uint8_t*)0x7fff001fefe3 = t841;
    *(uint8_t*)0x7fff001fefe2 = t842;
    *(uint8_t*)0x7fff001fefe1 = t843;
    *(uint64_t*)0x7fff001fefe0 = v14742;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v14732;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v14738;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t844;
    *(uint8_t*)0x7fff001fefce = t845;
    *(uint8_t*)0x7fff001fefcd = t846;
    *(uint8_t*)0x7fff001fefcc = t847;
    *(uint8_t*)0x7fff001fefcb = t848;
    *(uint8_t*)0x7fff001fefca = t849;
    *(uint8_t*)0x7fff001fefc9 = t850;
    *(uint64_t*)0x7fff001fefc8 = v14696;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t851;
    *(uint8_t*)0x7fff001fefc6 = t852;
    *(uint8_t*)0x7fff001fefc5 = t853;
    *(uint8_t*)0x7fff001fefc4 = t854;
    *(uint8_t*)0x7fff001fefc3 = t855;
    *(uint8_t*)0x7fff001fefc2 = t856;
    *(uint8_t*)0x7fff001fefc1 = t857;
    *(uint64_t*)0x7fff001fefc0 = v14752;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t858;
    *(uint8_t*)0x7fff001fefbe = t859;
    *(uint8_t*)0x7fff001fefbd = t860;
    *(uint8_t*)0x7fff001fefbc = t861;
    *(uint8_t*)0x7fff001fefbb = t862;
    *(uint8_t*)0x7fff001fefba = t863;
    *(uint8_t*)0x7fff001fefb9 = t864;
    *(uint64_t*)0x7fff001fefb8 = v14730;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v14884;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v14884;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t865;
    *(uint8_t*)0x7fff001fefb6 = t866;
    *(uint8_t*)0x7fff001fefb5 = t867;
    *(uint8_t*)0x7fff001fefb4 = t868;
    *(uint8_t*)0x7fff001fefb3 = t869;
    *(uint8_t*)0x7fff001fefb2 = t870;
    *(uint8_t*)0x7fff001fefb1 = t871;
    *(uint64_t*)0x7fff001fefb0 = v14878;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v14983;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x7f;
    *(uint8_t*)0x7fff001fef84 = 0xff;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x1f;
    *(uint8_t*)0x7fff001fef81 = 0xf1;
    *(uint64_t*)0x7fff001fef80 = v14880;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t872;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v15002;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t873;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t874;
    *(uint8_t*)0x7fff001fefa6 = t875;
    *(uint8_t*)0x7fff001fefa5 = t876;
    *(uint8_t*)0x7fff001fefa4 = t877;
    *(uint8_t*)0x7fff001fefa3 = t878;
    *(uint8_t*)0x7fff001fefa2 = t879;
    *(uint8_t*)0x7fff001fefa1 = t880;
    *(uint64_t*)0x7fff001fefa0 = v14724;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t910;
    *(uint8_t*)0x0 = t910;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t911;
    *(uint8_t*)0x0 = t911;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t912;
    *(uint8_t*)0x0 = t912;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t913;
    *(uint8_t*)0x0 = t913;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t914;
    *(uint8_t*)0x0 = t914;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t915;
    *(uint8_t*)0x0 = t915;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t916;
    *(uint8_t*)0x0 = t916;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t917;
    *(uint8_t*)0x0 = t917;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t918;
    *(uint8_t*)0x0 = t918;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t919;
    *(uint8_t*)0x0 = t919;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t920;
    *(uint8_t*)0x0 = t920;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t921;
    *(uint8_t*)0x0 = t921;
```
