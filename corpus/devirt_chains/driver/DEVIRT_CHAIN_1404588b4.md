# Devirtualized pseudocode — chain driver_1404588b4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404588b4` |
| seed | `0xe315f2fb6a04f975` |
| insns_emulated | `3972` |
| expected_insns | `1265` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a72` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1227 |
| raw mem_writes | 6543 |
| stmts after lifting | 2638 |
| constant-only writes before fold | 1511 |
| constant-only writes after fold  | 1511 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 853 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a74
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3511)
    t2 = zext<?>(v3516)
    t3 = zext<?>(v3524)
    t4 = zext<?>(v3527)
    t5 = (v3535 >> 0x19)
    t6 = zext<?>(v3544)
    t7 = zext<?>(v3547)
    t8 = concat(0x0, ((v3571 == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v3579)
   t10 = (v3582 << 0x19)
   t11 = (v3528 | v3584)
   t12 = (v3598 >> 0x32)
   t13 = concat(0x0, ((v3619 == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v3623)
   t15 = zext<?>(v3631)
   t16 = (v3632 << 0x32)
   t17 = (v3591 & v2920)
   t18 = (v3647 | v3640)
   t19 = zext<?>(v4041)
   t20 = (v4063 - v3654)
   t21 = (v4077 - v3654)
   t22 = (v4079 - v4073)
   t23 = zext<?>(v4103)
   t24 = zext<?>(v4119)
   t25 = (v4120 << 0x19)
   t26 = (v4104 | v4130)
   t27 = zext<?>(v4144)
   t28 = (v4073 + v3654)
   t29 = concat(extract<63:16>(v3600), (extract<15:0>(v3600) + zext<?>(v4154)))
   t30 = zext<?>(v4184)
   t31 = (v4185 << 0x32)
   t32 = (v4137 & v4194)
   t33 = (v4196 | v4187)
   t34 = (v4210 - v4203)
   t35 = (v4224 - v4203)
   t36 = (v4220 + v4203)
   t37 = (v4226 - v4220)
   t38 = (v6375 ^ v6371)
   t39 = (v6377 * v6371)
   t40 = (v6388 >> 0x3c)
   t41 = (v6397 >> 0x20)
   t42 = (v6399 >> (zext<64>(extract<7:0>(v6390)) & 0x3f))
   t43 = (v6406 ^ v6384)
   t44 = (v6422 ^ v6420)
   t45 = (v6424 * v6420)
   t46 = (v6435 >> 0x3c)
   t47 = (v6444 >> 0x20)
   t48 = (v6446 >> (zext<64>(extract<7:0>(v6437)) & 0x3f))
   t49 = (v6413 * v6371)
   t50 = (v6453 ^ v6431)
   t51 = (v6464 * v6420)
   t52 = (v6471 ^ v6460)
   t53 = (v6484 ^ v6482)
   t54 = (v6486 * v6482)
   t55 = (v6497 >> 0x3c)
   t56 = (v6506 >> 0x20)
   t57 = (v6508 >> (zext<64>(extract<7:0>(v6499)) & 0x3f))
   t58 = (v6522 ^ v6475)
   t59 = (v6515 ^ v6493)
   t60 = (v6531 * v6482)
   t61 = (v6538 ^ v6460)
   t62 = (v6549 ^ v6542)
   t63 = (v6551 | v6524)
   t64 = (v6567 ^ v6565)
   t65 = (v6569 * v6565)
   t66 = (v6580 >> 0x3c)
   t67 = (v6589 >> 0x20)
   t68 = (v6591 >> (zext<64>(extract<7:0>(v6582)) & 0x3f))
   t69 = (v6598 ^ v6576)
   t70 = (v6605 * v6565)
   t71 = (v6612 ^ v6460)
   t72 = (v6623 ^ v6616)
   t73 = (v6625 | v6558)
   t74 = concat(0x0, ((v6674 == 1) ? 0x1 : 0x0))
   t75 = (v6373 ^ v6678)
   t76 = (v6680 * v6678)
   t77 = (v6691 >> 0x3c)
   t78 = (v6700 >> 0x20)
   t79 = (v6702 >> (zext<64>(extract<7:0>(v6693)) & 0x3f))
   t80 = (v6709 ^ v6687)
   t81 = (v6734 * v6678)
   t82 = (v6741 ^ v6460)
   t83 = (v6745 - v5485)
   t84 = (v6792 + v6784)
   t85 = -(v6897)
   t86 = (v6871 + v6907)
   t87 = (v6861 - v6911)
   t88 = (v6907 + v6897)
   t89 = -(v6927)
   t90 = zext<?>(v6978)
   t91 = zext<?>(v6981)
   t92 = zext<?>(v6989)
   t93 = zext<?>(v6992)
   t94 = zext<?>(v7000)
   t95 = zext<?>(v7009)
   t96 = zext<?>(v7012)
   t97 = zext<?>(v7020)
   t98 = zext<?>(v7029)
   t99 = zext<?>(v7038)
  t100 = zext<?>(v7047)
  t101 = (v7055 >> 0x16)
  t102 = zext<?>(v7064)
  t103 = zext<?>(v7067)
  t104 = (v7075 >> 0x15)
  t105 = zext<?>(v7084)
  t106 = concat(0x0, (((~(v7101) & ~(v7105)) == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v7117)
  t108 = zext<?>(v7128)
  t109 = zext<?>(v7137)
  t110 = (v7138 << 0x16)
  t111 = (v7048 | v7148)
  t112 = zext<?>(v7162)
  t113 = zext<?>(v7170)
  t114 = (v7180 >> 0x2c)
  t115 = (v7178 >> 0x2b)
  t116 = zext<?>(v7196)
  t117 = zext<?>(v7211)
  t118 = concat(0x0, ((v7218 == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v7222)
  t120 = concat(0x0, (((~(v7239) & ~(v7243)) == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v7247)
  t122 = zext<?>(v7255)
  t123 = zext<?>(v7272)
  t124 = zext<?>(v7281)
  t125 = (v7290 & v7155)
  t126 = zext<?>(v7299)
  t127 = (v7300 << 0x2c)
  t128 = (v7292 | v7308)
  t129 = (v7322 - v6927)
  t130 = (v7593 - v7591)
  t131 = (v7720 + v7591)
  t132 = (v7732 - v7724)
  t133 = (v7752 - v7724)
  t134 = (v7724 + v7746)
  t135 = (v7754 - v7746)
  t136 = (v7734 - v7746)
  t137 = (v7762 + v7788)
  t138 = (v7778 - v7788)
  t139 = (v7750 - v7315)
  t140 = (v8009 + v7315)
  t141 = -(v8057)
  t142 = (v8438 + v8458)
  t143 = -(v8458)
  t144 = -(v9038)
  t145 = (v9030 - v9038)
  t146 = (v9064 + v9060)
  t147 = (v9072 - v9060)
  t148 = (v9446 * v9444)
  t149 = (v9452 >> 0x20)
  t150 = (v9461 >> 0x3c)
  t151 = (v9454 >> (zext<64>(extract<7:0>(v9463)) & 0x3f))
  t152 = (v9470 ^ v9448)
  t153 = (v9479 * v9444)
  t154 = (v9486 ^ v9440)
  t155 = (v9442 << 0x30)
  t156 = (v9497 | v9336)
  t157 = (v9511 * v9490)
  t158 = -(v9513)
  t159 = (v9529 * v9490)
  t160 = (v9535 ^ v9440)
  t161 = (v9537 ^ v9531)
  t162 = (v9551 * v9490)
  t163 = (v9557 - v9553)
  t164 = extract<63:56>(v2048)
  t165 = extract<55:48>(v2048)
  t166 = extract<47:40>(v2048)
  t167 = extract<39:32>(v2048)
  t168 = extract<31:24>(v2048)
  t169 = extract<23:16>(v2048)
  t170 = extract<15:8>(v2048)
  t171 = extract<63:56>(v2050)
  t172 = extract<55:48>(v2050)
  t173 = extract<47:40>(v2050)
  t174 = extract<39:32>(v2050)
  t175 = extract<31:24>(v2050)
  t176 = extract<23:16>(v2050)
  t177 = extract<15:8>(v2050)
  t178 = extract<63:56>(v2054)
  t179 = extract<55:48>(v2054)
  t180 = extract<47:40>(v2054)
  t181 = extract<39:32>(v2054)
  t182 = extract<31:24>(v2054)
  t183 = extract<23:16>(v2054)
  t184 = extract<15:8>(v2054)
  t185 = extract<63:56>(v2058)
  t186 = extract<55:48>(v2058)
  t187 = extract<47:40>(v2058)
  t188 = extract<39:32>(v2058)
  t189 = extract<31:24>(v2058)
  t190 = extract<23:16>(v2058)
  t191 = extract<15:8>(v2058)
  t192 = extract<63:56>(v2056)
  t193 = extract<55:48>(v2056)
  t194 = extract<47:40>(v2056)
  t195 = extract<39:32>(v2056)
  t196 = extract<31:24>(v2056)
  t197 = extract<23:16>(v2056)
  t198 = extract<15:8>(v2056)
  t199 = extract<63:56>(v2051)
  t200 = extract<55:48>(v2051)
  t201 = extract<47:40>(v2051)
  t202 = extract<39:32>(v2051)
  t203 = extract<31:24>(v2051)
  t204 = extract<23:16>(v2051)
  t205 = extract<15:8>(v2051)
  t206 = extract<63:56>(v2053)
  t207 = extract<55:48>(v2053)
  t208 = extract<47:40>(v2053)
  t209 = extract<39:32>(v2053)
  t210 = extract<31:24>(v2053)
  t211 = extract<23:16>(v2053)
  t212 = extract<15:8>(v2053)
  t213 = extract<63:56>(v2055)
  t214 = extract<55:48>(v2055)
  t215 = extract<47:40>(v2055)
  t216 = extract<39:32>(v2055)
  t217 = extract<31:24>(v2055)
  t218 = extract<23:16>(v2055)
  t219 = extract<15:8>(v2055)
  t220 = extract<63:56>(v2057)
  t221 = extract<55:48>(v2057)
  t222 = extract<47:40>(v2057)
  t223 = extract<39:32>(v2057)
  t224 = extract<31:24>(v2057)
  t225 = extract<23:16>(v2057)
  t226 = extract<15:8>(v2057)
  t227 = extract<63:56>(v2403)
  t228 = extract<55:48>(v2403)
  t229 = extract<47:40>(v2403)
  t230 = extract<39:32>(v2403)
  t231 = extract<31:24>(v2403)
  t232 = extract<23:16>(v2403)
  t233 = extract<15:8>(v2403)
  t234 = extract<63:56>(v2059)
  t235 = extract<55:48>(v2059)
  t236 = extract<47:40>(v2059)
  t237 = extract<39:32>(v2059)
  t238 = extract<31:24>(v2059)
  t239 = extract<23:16>(v2059)
  t240 = extract<15:8>(v2059)
  t241 = extract<63:56>(v2049)
  t242 = extract<55:48>(v2049)
  t243 = extract<47:40>(v2049)
  t244 = extract<39:32>(v2049)
  t245 = extract<31:24>(v2049)
  t246 = extract<23:16>(v2049)
  t247 = extract<15:8>(v2049)
  t248 = extract<63:56>(v3338)
  t249 = extract<55:48>(v3338)
  t250 = extract<47:40>(v3338)
  t251 = extract<39:32>(v3338)
  t252 = extract<31:24>(v3338)
  t253 = extract<23:16>(v3338)
  t254 = extract<15:8>(v3338)
  t255 = extract<63:56>(v3351)
  t256 = extract<55:48>(v3351)
  t257 = extract<47:40>(v3351)
  t258 = extract<39:32>(v3351)
  t259 = extract<31:24>(v3351)
  t260 = extract<23:16>(v3351)
  t261 = extract<15:8>(v3351)
  t262 = extract<63:56>(v3377)
  t263 = extract<55:48>(v3377)
  t264 = extract<47:40>(v3377)
  t265 = extract<39:32>(v3377)
  t266 = extract<31:24>(v3377)
  t267 = extract<23:16>(v3377)
  t268 = extract<15:8>(v3377)
  t269 = extract<63:56>(v3418)
  t270 = extract<55:48>(v3418)
  t271 = extract<47:40>(v3418)
  t272 = extract<39:32>(v3418)
  t273 = extract<31:24>(v3418)
  t274 = extract<23:16>(v3418)
  t275 = extract<15:8>(v3418)
  t276 = extract<63:56>(v3431)
  t277 = extract<55:48>(v3431)
  t278 = extract<47:40>(v3431)
  t279 = extract<39:32>(v3431)
  t280 = extract<31:24>(v3431)
  t281 = extract<23:16>(v3431)
  t282 = extract<15:8>(v3431)
  t283 = extract<63:56>(v3444)
  t284 = extract<55:48>(v3444)
  t285 = extract<47:40>(v3444)
  t286 = extract<39:32>(v3444)
  t287 = extract<31:24>(v3444)
  t288 = extract<23:16>(v3444)
  t289 = extract<15:8>(v3444)
  t290 = extract<63:56>(v3457)
  t291 = extract<55:48>(v3457)
  t292 = extract<47:40>(v3457)
  t293 = extract<39:32>(v3457)
  t294 = extract<31:24>(v3457)
  t295 = extract<23:16>(v3457)
  t296 = extract<15:8>(v3457)
  t297 = extract<63:56>(v3470)
  t298 = extract<55:48>(v3470)
  t299 = extract<47:40>(v3470)
  t300 = extract<39:32>(v3470)
  t301 = extract<31:24>(v3470)
  t302 = extract<23:16>(v3470)
  t303 = extract<15:8>(v3470)
  t304 = extract<63:56>(v3483)
  t305 = extract<55:48>(v3483)
  t306 = extract<47:40>(v3483)
  t307 = extract<39:32>(v3483)
  t308 = extract<31:24>(v3483)
  t309 = extract<23:16>(v3483)
  t310 = extract<15:8>(v3483)
  t311 = extract<63:56>(v3496)
  t312 = extract<55:48>(v3496)
  t313 = extract<47:40>(v3496)
  t314 = extract<39:32>(v3496)
  t315 = extract<31:24>(v3496)
  t316 = extract<23:16>(v3496)
  t317 = extract<15:8>(v3496)
  t318 = extract<31:0>(v3390)
  t319 = (v3511 & 0x1ffffff)
  t320 = extract<31:0>((0x8 + v3390))
  t321 = (v3524 & 0x1ffffff)
  t322 = extract<31:0>(v3537)
  t323 = (v3544 & 0x1ffffff)
  t324 = extract<31:24>(v3547)
  t325 = extract<23:16>(v3547)
  t326 = extract<15:8>(v3547)
  t327 = (v3527 - 0x8)
  t328 = extract<31:0>((v3577 + v3537))
  t329 = (v3579 & 0x1ffffff)
  t330 = (extract<31:0>(v3621) & extract<31:0>(v3577))
  t331 = (v3623 + extract<31:0>(v3600))
  t332 = (extract<31:0>(v3390) + 0x1c)
  t333 = (v4041 & 0x1ffffff)
  t334 = (v4103 - v3516)
  t335 = (extract<31:0>(v3537) + zext<?>(v4113))
  t336 = (v4119 & 0x1ffffff)
  t337 = (v4144 - v3547)
  t338 = (extract<15:0>(v3600) + zext<?>(v4154))
  t339 = zext<?>(v4183)
  t340 = extract<63:56>(v4450)
  t341 = extract<55:48>(v4450)
  t342 = extract<47:40>(v4450)
  t343 = extract<39:32>(v4450)
  t344 = extract<31:24>(v4450)
  t345 = extract<23:16>(v4450)
  t346 = extract<15:8>(v4450)
  t347 = extract<31:0>(v6976)
  t348 = (v6978 & 0x3fffff)
  t349 = (v6989 & 0x65b3a)
  t350 = (v6992 + v6992)
  t351 = extract<31:0>((0x265b3a + v6976))
  t352 = (v7009 & 0x3fffff)
  t353 = -(v7000)
  t354 = (v7020 + extract<31:0>(v6976))
  t355 = (v7029 + 0x265b3a)
  t356 = (v7038 & 0x3fffff)
  t357 = extract<31:0>(v7057)
  t358 = (v7064 & 0x3fffff)
  t359 = (extract<31:0>(v7077) & 0x3e633)
  t360 = (v7047 - v7012)
  t361 = (v7012 - v6981)
  t362 = ((extract<31:0>(v7057) + 0x21f319) + zext<?>(v7111))
  t363 = (v7117 - v7084)
  t364 = (v7128 - extract<31:0>(v7107))
  t365 = (v7137 & 0x3fffff)
  t366 = (v7117 & 0x3fffff)
  t367 = (extract<31:0>(v7189) & 0x7dacb)
  t368 = (v7084 + extract<31:0>(v7107))
  t369 = (extract<31:0>(v7220) & extract<31:0>(v7107))
  t370 = (v7162 - v7170)
  t371 = (extract<31:0>(v7245) | v7222)
  t372 = (v7247 + v7196)
  t373 = (v7170 - v7067)
  t374 = (extract<31:0>(v7182) + zext<?>(v7266))
  t375 = (v7272 - v7255)
  t376 = (v7281 + 0xbed65)
  t377 = extract<63:56>(v8013)
  t378 = extract<55:48>(v8013)
  t379 = extract<47:40>(v8013)
  t380 = extract<39:32>(v8013)
  t381 = extract<31:24>(v8013)
  t382 = extract<23:16>(v8013)
  t383 = extract<15:8>(v8013)
  t384 = extract<63:56>(v8034)
  t385 = extract<55:48>(v8034)
  t386 = extract<47:40>(v8034)
  t387 = extract<39:32>(v8034)
  t388 = extract<31:24>(v8034)
  t389 = extract<23:16>(v8034)
  t390 = extract<15:8>(v8034)
  t391 = extract<63:56>(v7438)
  t392 = extract<55:48>(v7438)
  t393 = extract<47:40>(v7438)
  t394 = extract<39:32>(v7438)
  t395 = extract<31:24>(v7438)
  t396 = extract<23:16>(v7438)
  t397 = extract<15:8>(v7438)
  t398 = extract<63:56>(v7861)
  t399 = extract<55:48>(v7861)
  t400 = extract<47:40>(v7861)
  t401 = extract<39:32>(v7861)
  t402 = extract<31:24>(v7861)
  t403 = extract<23:16>(v7861)
  t404 = extract<15:8>(v7861)
  t405 = extract<63:56>(v8366)
  t406 = extract<55:48>(v8366)
  t407 = extract<47:40>(v8366)
  t408 = extract<39:32>(v8366)
  t409 = extract<31:24>(v8366)
  t410 = extract<23:16>(v8366)
  t411 = extract<15:8>(v8366)
  t412 = extract<63:56>(v8482)
  t413 = extract<55:48>(v8482)
  t414 = extract<47:40>(v8482)
  t415 = extract<39:32>(v8482)
  t416 = extract<31:24>(v8482)
  t417 = extract<23:16>(v8482)
  t418 = extract<15:8>(v8482)
  t419 = extract<63:56>(v8903)
  t420 = extract<55:48>(v8903)
  t421 = extract<47:40>(v8903)
  t422 = extract<39:32>(v8903)
  t423 = extract<31:24>(v8903)
  t424 = extract<23:16>(v8903)
  t425 = extract<15:8>(v8903)
  t426 = extract<63:56>(v8934)
  t427 = extract<55:48>(v8934)
  t428 = extract<47:40>(v8934)
  t429 = extract<39:32>(v8934)
  t430 = extract<31:24>(v8934)
  t431 = extract<23:16>(v8934)
  t432 = extract<15:8>(v8934)
  t433 = extract<63:56>(v8965)
  t434 = extract<55:48>(v8965)
  t435 = extract<47:40>(v8965)
  t436 = extract<39:32>(v8965)
  t437 = extract<31:24>(v8965)
  t438 = extract<23:16>(v8965)
  t439 = extract<15:8>(v8965)
  t440 = extract<63:56>(v9007)
  t441 = extract<55:48>(v9007)
  t442 = extract<47:40>(v9007)
  t443 = extract<39:32>(v9007)
  t444 = extract<31:24>(v9007)
  t445 = extract<23:16>(v9007)
  t446 = extract<15:8>(v9007)
  t447 = extract<63:56>(v9100)
  t448 = extract<55:48>(v9100)
  t449 = extract<47:40>(v9100)
  t450 = extract<39:32>(v9100)
  t451 = extract<31:24>(v9100)
  t452 = extract<23:16>(v9100)
  t453 = extract<15:8>(v9100)
  t454 = extract<63:56>(v9318)
  t455 = extract<55:48>(v9318)
  t456 = extract<47:40>(v9318)
  t457 = extract<39:32>(v9318)
  t458 = extract<31:24>(v9318)
  t459 = extract<23:16>(v9318)
  t460 = extract<15:8>(v9318)
  t461 = extract<63:56>(v9326)
  t462 = extract<55:48>(v9326)
  t463 = extract<47:40>(v9326)
  t464 = extract<39:32>(v9326)
  t465 = extract<31:24>(v9326)
  t466 = extract<23:16>(v9326)
  t467 = extract<15:8>(v9326)
  t468 = extract<63:56>(v9358)
  t469 = extract<55:48>(v9358)
  t470 = extract<47:40>(v9358)
  t471 = extract<39:32>(v9358)
  t472 = extract<31:24>(v9358)
  t473 = extract<23:16>(v9358)
  t474 = extract<15:8>(v9358)
  t475 = extract<63:56>(v9356)
  t476 = extract<55:48>(v9356)
  t477 = extract<47:40>(v9356)
  t478 = extract<39:32>(v9356)
  t479 = extract<31:24>(v9356)
  t480 = extract<23:16>(v9356)
  t481 = extract<15:8>(v9356)
  t482 = extract<7:0>(v9504)
  t483 = (0x2 * extract<7:0>(v9504))
  t484 = (0x3 * extract<7:0>(v9504))
  t485 = (0x4 * extract<7:0>(v9504))
  t486 = (0x5 * extract<7:0>(v9504))
  t487 = (0x6 * extract<7:0>(v9504))
  t488 = (0x7 * extract<7:0>(v9504))
  t489 = (0x8 * extract<7:0>(v9504))
  t490 = (0x9 * extract<7:0>(v9504))
  t491 = (0xa * extract<7:0>(v9504))
  t492 = (0xb * extract<7:0>(v9504))
  t493 = (0xc * extract<7:0>(v9504))
  t494 = (0xd * extract<7:0>(v9504))
  t495 = (0xe * extract<7:0>(v9504))
  t496 = (0xf * extract<7:0>(v9504))
  t497 = (0x10 * extract<7:0>(v9504))
  t498 = (0x11 * extract<7:0>(v9504))
  t499 = (0x12 * extract<7:0>(v9504))
  t500 = (0x13 * extract<7:0>(v9504))
  t501 = (0x14 * extract<7:0>(v9504))
  t502 = (0x15 * extract<7:0>(v9504))
  t503 = (0x16 * extract<7:0>(v9504))
  t504 = (0x17 * extract<7:0>(v9504))
  t505 = (0x18 * extract<7:0>(v9504))
  t506 = (0x19 * extract<7:0>(v9504))
  t507 = (0x1a * extract<7:0>(v9504))
  t508 = (0x1b * extract<7:0>(v9504))
  t509 = (0x1c * extract<7:0>(v9504))
  t510 = (0x1d * extract<7:0>(v9504))
  t511 = (0x1e * extract<7:0>(v9504))
  t512 = (0x1f * extract<7:0>(v9504))
  t513 = (0x20 * extract<7:0>(v9504))
  t514 = (0x21 * extract<7:0>(v9504))
  t515 = (0x22 * extract<7:0>(v9504))
  t516 = (0x23 * extract<7:0>(v9504))
  t517 = (0x24 * extract<7:0>(v9504))
  t518 = (0x25 * extract<7:0>(v9504))
  t519 = (0x26 * extract<7:0>(v9504))
  t520 = (0x27 * extract<7:0>(v9504))
  t521 = (0x28 * extract<7:0>(v9504))
  t522 = (0x29 * extract<7:0>(v9504))
  t523 = (0x2a * extract<7:0>(v9504))
  t524 = (0x2b * extract<7:0>(v9504))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417259a9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142037b34: mov rbp, rsp
    rbp = v2770;

    // 0x142037b3e: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x142037b46: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x142037b63: mov rdx, rsi
    rdx = v2792;

    // 0x142037b66: mov r10, rsi
    r10 = v2792;

    // 0x142037b7e: or rax, rdx
    rax = v2820;

    // 0x142037b81: mov rdx, r10
    rdx = v2829;

    // 0x142037ba2: or rax, rcx
    rax = v2922;

    // 0x142037baf: mov rdi, r10
    rdi = v2829;

    // 0x142037bb2: xor rdi, rsi
    rdi = v2936;

    // 0x142037bb9: mov rcx, rdi
    rcx = v2947;

    // 0x142037bc0: mov rdx, rdi
    rdx = v2947;

    // 0x142037bd4: mov r9, r10
    r9 = v2829;

    // 0x142037bd7: xor r9, r8
    r9 = v2976;

    // 0x142037bde: mov rcx, r9
    rcx = v2987;

    // 0x142037be5: mov rbx, r9
    rbx = v2987;

    // 0x142037c1b: mov rdi, r10
    rdi = v2829;

    // 0x142037c1e: xor rdi, rdx
    rdi = v3054;

    // 0x142037c25: mov rcx, rdi
    rcx = v3076;

    // 0x142037c2c: mov r8, rdi
    r8 = v3076;

    // 0x142037c53: or rcx, rsi
    rcx = v3047;

    // 0x142037c63: mov rdi, r10
    rdi = v2829;

    // 0x142037c66: xor rdi, rsi
    rdi = v3159;

    // 0x142037c6d: mov rcx, rdi
    rcx = v3170;

    // 0x142037c74: mov r8, rdi
    r8 = v3170;

    // 0x142037cae: imul rcx, rsi
    rcx = v3251;

    // 0x142037cd0: mov rdx, r15
    rdx = v3293;

    // 0x142037cdc: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142037ceb: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x142037cf7: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142037d0c: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x142037d15: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x142037d1d: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142037d29: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142037d38: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142037d44: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x142037d53: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142037d62: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142037d71: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x142037d80: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142037d8f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142037da3: mov r14d, r8d
    r14 = t1;

    // 0x142037dab: and r14d, eax
    r14 = t2;

    // 0x142037dae: lea edx, [r8 + 8]
    rdx = t3;

    // 0x142037db2: and edx, eax
    rdx = t4;

    // 0x142037db4: mov rsi, r8
    rsi = v3390;

    // 0x142037db7: shr rsi, 0x19
    rsi = t5;

    // 0x142037dbb: mov ecx, esi
    rcx = t6;

    // 0x142037dbd: and ecx, eax
    rcx = t7;

    // 0x142037dc7: setb al
    rax = t8;

    // 0x142037dca: lea ecx, [rax + rsi]
    rcx = t9;

    // 0x142037dcd: mov rdi, rcx
    rdi = v3580;

    // 0x142037dd0: shl rdi, 0x19
    rdi = t10;

    // 0x142037dd4: or rdx, rdi
    rdx = t11;

    // 0x142037dd7: mov r9, r8
    r9 = v3390;

    // 0x142037dda: shr r9, 0x32
    r9 = t12;

    // 0x142037de7: sete r10b
    r10 = t13;

    // 0x142037deb: and r10d, eax
    r10 = t14;

    // 0x142037dee: add r10d, r9d
    r10 = t15;

    // 0x142037df1: shl r10, 0x32
    r10 = t16;

    // 0x142037df5: and rdx, r11
    rdx = t17;

    // 0x142037df8: or rdx, r10
    rdx = t18;

    // 0x142037e05: mov r11, r13
    r11 = v3509;

    // 0x142037e08: mov r10, r13
    r10 = v3509;

    // 0x142037e0b: xor r10, rax
    r10 = v3661;

    // 0x142037e12: mov rcx, r10
    rcx = v3674;

    // 0x142037e20: mov r12, r10
    r12 = v3674;

    // 0x142037e37: mov r10, r11
    r10 = v3663;

    // 0x142037e3a: xor r10, r13
    r10 = v3721;

    // 0x142037e41: mov rcx, r10
    rcx = v3732;

    // 0x142037e48: mov rdi, r10
    rdi = v3732;

    // 0x142037e80: mov r12, r11
    r12 = v3663;

    // 0x142037e8a: xor r12, r10
    r12 = v3812;

    // 0x142037e91: mov rcx, r12
    rcx = v3834;

    // 0x142037e98: mov r13, r12
    r13 = v3834;

    // 0x142037ece: or rcx, rax
    rcx = v3792;

    // 0x142037edf: xor r11, rax
    r11 = v3937;

    // 0x142037ee6: mov rcx, r11
    rcx = v3946;

    // 0x142037eed: mov r10, r11
    r10 = v3946;

    // 0x142037f2a: add r8d, 0x1c
    r8 = t19;

    // 0x142037f2e: mov r13, qword ptr [rbp - 0x38]
    r13 = v3231;

    // 0x142037f3e: mov rax, r12
    rax = v4061;

    // 0x142037f41: sub rax, rdx
    rax = t20;

    // 0x142037f44: imul rax, rcx
    rax = v4065;

    // 0x142037f48: mov r10, r15
    r10 = v3293;

    // 0x142037f4b: sub r10, rdx
    r10 = t21;

    // 0x142037f4e: sub r10, rax
    r10 = t22;

    // 0x142037f51: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3280;

    // 0x142037f5e: and r8d, ebx
    r8 = t23;

    // 0x142037f64: adc esi, 0
    rsi = t24;

    // 0x142037f67: mov r14d, esi
    r14 = t24;

    // 0x142037f6a: shl rsi, 0x19
    rsi = t25;

    // 0x142037f6e: or r8, rsi
    r8 = t26;

    // 0x142037f71: and r14d, ebx
    r14 = t27;

    // 0x142037f78: lea rax, [rax + rdx]
    rax = t28;

    // 0x142037f87: adc r9w, 0
    r9 = t29;

    // 0x142037f8c: movzx eax, r9w
    rax = t30;

    // 0x142037f90: shl rax, 0x32
    rax = t31;

    // 0x142037f9e: and r8, rdx
    r8 = t32;

    // 0x142037fa1: or r8, rax
    r8 = t33;

    // 0x142037fa4: mov rax, r12
    rax = v4061;

    // 0x142037fa7: sub rax, r8
    rax = t34;

    // 0x142037faa: imul rax, rcx
    rax = v4212;

    // 0x142037fae: mov rdx, r15
    rdx = v3293;

    // 0x142037fb1: sub rdx, r8
    rdx = t35;

    // 0x142037fb4: lea rsi, [rax + r8]
    rsi = t36;

    // 0x142037fb8: sub rdx, rax
    rdx = t37;

    // 0x142037fbb: mov r10, rdi
    r10 = v4095;

    // 0x142037fd6: mov r14, qword ptr [rbp - 0x20]
    r14 = v2794;

    // 0x142037fdd: mov rdx, r12
    rdx = v4061;

    // 0x142037fe0: mov r9, qword ptr [rbp - 0x68]
    r9 = v3392;

    // 0x142037ff8: imul rdi, rcx
    rdi = v4296;

    // 0x142037ffc: mov r8, r15
    r8 = v3293;

    // 0x142038012: add rax, rsi
    rax = v4336;

    // 0x14203801f: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3364;

    // 0x142038044: imul rdx, rcx
    rdx = v4390;

    // 0x142038054: mov rdi, r10
    rdi = v4244;

    // 0x14203805b: add rax, rsi
    rax = v4426;

    // 0x142038068: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3457;

    // 0x142038073: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3405;

    // 0x14203807a: mov rax, r10
    rax = v4463;

    // 0x14203808a: mov r8, r14
    r8 = v4265;

    // 0x1420380a0: imul rdx, r13
    rdx = v4496;

    // 0x1420380a7: mov rcx, r15
    rcx = v4508;

    // 0x1420380b4: mov r14, rdi
    r14 = v4434;

    // 0x1420380c8: mov rdi, r8
    rdi = v4477;

    // 0x1420380db: imul rax, r13
    rax = v4563;

    // 0x1420380df: mov r8, r13
    r8 = v4050;

    // 0x1420380e2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2829;

    // 0x1420380f4: mov r13, r12
    r13 = v4061;

    // 0x1420380f7: add rsi, rcx
    rsi = v4599;

    // 0x14203811f: mov rsi, rdi
    rsi = v4551;

    // 0x142038126: mov rdx, r15
    rdx = v4508;

    // 0x14203812c: sub rdx, rcx
    rdx = v4659;

    // 0x14203814f: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3908;

    // 0x142038153: or rdi, qword ptr [rbp - 0x70]
    rdi = v3799;

    // 0x14203815b: or r11, r8
    r11 = v4575;

    // 0x14203815e: or r11, rdi
    r11 = v4730;

    // 0x142038161: imul r11, rcx
    r11 = v4702;

    // 0x142038182: add r13, r15
    r13 = v4765;

    // 0x14203818c: sub rcx, r15
    rcx = v4781;

    // 0x14203819c: mov r13, rax
    r13 = v4822;

    // 0x1420381c9: imul rdi, r8
    rdi = v4860;

    // 0x142038204: add rcx, r8
    rcx = v4925;

    // 0x142038218: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3663;

    // 0x14203821f: xor rdi, rax
    rdi = v4956;

    // 0x142038226: mov rcx, rdi
    rcx = v4967;

    // 0x14203822d: mov r8, rdi
    r8 = v4967;

    // 0x142038245: mov r11, r8
    r11 = v5007;

    // 0x142038259: mov rax, rbx
    rax = v4540;

    // 0x14203825c: xor rax, r8
    rax = v5027;

    // 0x142038263: mov rcx, rax
    rcx = v5038;

    // 0x14203826a: mov rdi, rax
    rdi = v5038;

    // 0x142038281: mov r10, rbx
    r10 = v4540;

    // 0x142038284: xor r10, r9
    r10 = v5074;

    // 0x14203828b: mov rcx, r10
    rcx = v5085;

    // 0x142038292: mov rax, r10
    rax = v5085;

    // 0x1420382b4: mov r9, rbx
    r9 = v4540;

    // 0x1420382be: xor r9, r8
    r9 = v5136;

    // 0x1420382c5: mov rcx, r9
    rcx = v5158;

    // 0x1420382cc: mov r10, r9
    r10 = v5158;

    // 0x14203830e: mov r8, rbx
    r8 = v4540;

    // 0x142038311: xor r8, rdi
    r8 = v5241;

    // 0x142038318: mov rcx, r8
    rcx = v5252;

    // 0x14203831f: mov r9, r8
    r9 = v5252;

    // 0x14203837a: mov rsi, rax
    rsi = v5379;

    // 0x14203838b: mov r10, qword ptr [rbp - 0x60]
    r10 = v2829;

    // 0x14203838f: mov r8, r10
    r8 = v5401;

    // 0x142038392: xor r8, rax
    r8 = v5399;

    // 0x142038399: mov rcx, r8
    rcx = v5412;

    // 0x1420383a0: mov r9, r8
    r9 = v5412;

    // 0x1420383b5: imul rdi, rsi
    rdi = v5331;

    // 0x1420383c9: imul r14, qword ptr [rbp - 0x38]
    r14 = v5473;

    // 0x1420383db: mov rax, r10
    rax = v5401;

    // 0x1420383de: xor r10, r9
    r10 = v5493;

    // 0x1420383e5: mov rcx, r10
    rcx = v5504;

    // 0x1420383ec: mov rdi, r10
    rdi = v5504;

    // 0x142038400: mov rbx, rax
    rbx = v5495;

    // 0x142038403: xor rbx, r11
    rbx = v5533;

    // 0x14203840a: mov rcx, rbx
    rcx = v5544;

    // 0x142038411: mov r8, rbx
    r8 = v5544;

    // 0x142038443: mov r10, rax
    r10 = v5495;

    // 0x142038446: xor r10, rdi
    r10 = v5611;

    // 0x14203844d: mov rcx, r10
    rcx = v5622;

    // 0x142038454: mov r11, r10
    r11 = v5622;

    // 0x142038475: mov r12, qword ptr [rbp - 0x18]
    r12 = v3280;

    // 0x1420384a7: mov r10, rax
    r10 = v5495;

    // 0x1420384aa: xor r10, r9
    r10 = v5725;

    // 0x1420384b1: mov rcx, r10
    rcx = v5736;

    // 0x1420384b8: mov r11, r10
    r11 = v5736;

    // 0x1420384df: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4603;

    // 0x1420384f1: mov rsi, r9
    rsi = v5815;

    // 0x142038502: mov r9, rax
    r9 = v5495;

    // 0x142038505: xor r9, rdx
    r9 = v5835;

    // 0x14203850c: mov rcx, r9
    rcx = v5846;

    // 0x142038513: mov r10, r9
    r10 = v5846;

    // 0x14203852a: sub r10, r15
    r10 = v5893;

    // 0x142038544: mov rax, r11
    rax = v5809;

    // 0x142038547: mov r8, r11
    r8 = v5809;

    // 0x14203854a: xor r8, r9
    r8 = v5919;

    // 0x142038551: mov rcx, r8
    rcx = v5932;

    // 0x142038558: mov rdx, r8
    rdx = v5932;

    // 0x14203856f: xor r11, r10
    r11 = v5968;

    // 0x142038576: mov rcx, r11
    rcx = v5977;

    // 0x14203857d: mov r8, r11
    r8 = v5977;

    // 0x142038584: shr r8, cl
    r8 = v5992;

    // 0x14203859f: mov r10, rax
    r10 = v5921;

    // 0x1420385a2: xor r10, r9
    r10 = v6028;

    // 0x1420385a9: mov rcx, r10
    rcx = v6039;

    // 0x1420385b0: mov r11, r10
    r11 = v6039;

    // 0x1420385e2: or rdx, rcx
    rdx = v6070;

    // 0x1420385f5: mov r10, rax
    r10 = v5921;

    // 0x1420385fc: xor r10, r9
    r10 = v6124;

    // 0x142038603: mov rcx, r10
    rcx = v6146;

    // 0x14203860a: mov r11, r10
    r11 = v6146;

    // 0x14203863b: mov r10, r9
    r10 = v6209;

    // 0x14203864c: mov r9, rax
    r9 = v5921;

    // 0x14203864f: xor r9, rdx
    r9 = v6229;

    // 0x142038656: mov rcx, r9
    rcx = v6240;

    // 0x14203865d: mov rax, r9
    rax = v6240;

    // 0x142038678: mov rcx, rax
    rcx = v6280;

    // 0x14203867e: sub rcx, r15
    rcx = v6300;

    // 0x142038681: sub rcx, rbx
    rcx = v6308;

    // 0x14203869d: lea rcx, [rax + r14]
    rcx = v5485;

    // 0x1420386a1: add rcx, r11
    rcx = v6351;

    // 0x1420386bb: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3377;

    // 0x1420386bf: mov r8, rdi
    r8 = v6373;

    // 0x1420386c2: xor r8, rdx
    r8 = t38;

    // 0x1420386c5: imul r8, rdx
    r8 = t39;

    // 0x1420386c9: mov rcx, r8
    rcx = v6384;

    // 0x1420386cc: shr rcx, 0x3c
    rcx = t40;

    // 0x1420386d0: mov r13, r8
    r13 = v6384;

    // 0x1420386d3: shr r13, 0x20
    r13 = t41;

    // 0x1420386d7: shr r13, cl
    r13 = t42;

    // 0x1420386da: xor r13, r8
    r13 = t43;

    // 0x1420386e7: mov r10, rdi
    r10 = v6373;

    // 0x1420386ea: xor r10, r9
    r10 = t44;

    // 0x1420386ed: imul r10, r9
    r10 = t45;

    // 0x1420386f1: mov rcx, r10
    rcx = v6431;

    // 0x1420386f4: shr rcx, 0x3c
    rcx = t46;

    // 0x1420386f8: mov r8, r10
    r8 = v6431;

    // 0x1420386fb: shr r8, 0x20
    r8 = t47;

    // 0x1420386ff: shr r8, cl
    r8 = t48;

    // 0x142038702: imul r13, rdx
    r13 = t49;

    // 0x142038706: xor r8, r10
    r8 = t50;

    // 0x142038709: imul r8, r9
    r8 = t51;

    // 0x14203870d: xor r8, r13
    r8 = t52;

    // 0x14203871a: mov r9, rdi
    r9 = v6373;

    // 0x14203871d: xor r9, rdx
    r9 = t53;

    // 0x142038720: imul r9, rdx
    r9 = t54;

    // 0x142038724: mov rcx, r9
    rcx = v6493;

    // 0x142038727: shr rcx, 0x3c
    rcx = t55;

    // 0x14203872b: mov r10, r9
    r10 = v6493;

    // 0x14203872e: shr r10, 0x20
    r10 = t56;

    // 0x142038732: shr r10, cl
    r10 = t57;

    // 0x14203873f: xor rcx, r8
    rcx = t58;

    // 0x142038742: xor r10, r9
    r10 = t59;

    // 0x142038745: imul r10, rdx
    r10 = t60;

    // 0x142038749: xor r10, r13
    r10 = t61;

    // 0x142038756: xor rdx, r10
    rdx = t62;

    // 0x142038759: or rdx, rcx
    rdx = t63;

    // 0x142038766: mov r9, rdi
    r9 = v6373;

    // 0x142038769: xor r9, r8
    r9 = t64;

    // 0x14203876c: imul r9, r8
    r9 = t65;

    // 0x142038770: mov rcx, r9
    rcx = v6576;

    // 0x142038773: shr rcx, 0x3c
    rcx = t66;

    // 0x142038777: mov r10, r9
    r10 = v6576;

    // 0x14203877a: shr r10, 0x20
    r10 = t67;

    // 0x14203877e: shr r10, cl
    r10 = t68;

    // 0x142038781: xor r10, r9
    r10 = t69;

    // 0x142038784: imul r10, r8
    r10 = t70;

    // 0x142038788: xor r10, r13
    r10 = t71;

    // 0x142038795: xor rcx, r10
    rcx = t72;

    // 0x142038798: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4655;

    // 0x14203879f: mov r10, qword ptr [rbp - 0x20]
    r10 = v2794;

    // 0x1420387b4: or rcx, rdx
    rcx = t73;

    // 0x1420387b7: sete al
    rax = t74;

    // 0x1420387c4: xor rdi, rdx
    rdi = t75;

    // 0x1420387c7: imul rdi, rdx
    rdi = t76;

    // 0x1420387cb: mov rcx, rdi
    rcx = v6687;

    // 0x1420387ce: shr rcx, 0x3c
    rcx = t77;

    // 0x1420387d2: mov r9, rdi
    r9 = v6687;

    // 0x1420387d5: shr r9, 0x20
    r9 = t78;

    // 0x1420387d9: shr r9, cl
    r9 = t79;

    // 0x1420387e2: xor r9, rdi
    r9 = t80;

    // 0x1420387e5: imul r9, rdx
    r9 = t81;

    // 0x1420387e9: xor r9, r13
    r9 = t82;

    // 0x1420387ec: sub r9, r14
    r9 = t83;

    // 0x1420387ef: sub r9, r15
    r9 = v6752;

    // 0x1420387f2: sub r9, rbx
    r9 = v6760;

    // 0x1420387f5: sub r9, r11
    r9 = v6768;

    // 0x1420387f8: sub r9, r12
    r9 = v6776;

    // 0x142038805: add rcx, r9
    rcx = t84;

    // 0x14203880f: add r14, qword ptr [rbp - 0x80]
    r14 = v6802;

    // 0x142038813: add r14, r11
    r14 = v6810;

    // 0x142038816: add r14, r12
    r14 = v6818;

    // 0x14203881d: add r14, rcx
    r14 = v6826;

    // 0x142038824: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3338;

    // 0x14203882b: mov rbx, qword ptr [rbp - 0x108]
    rbx = v4250;

    // 0x142038832: sub rsi, rbx
    rsi = v6857;

    // 0x142038835: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5379;

    // 0x142038839: imul rdx, rsi
    rdx = v6861;

    // 0x14203883d: mov rcx, r10
    rcx = v6636;

    // 0x142038849: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4540;

    // 0x142038853: lea rcx, [rbx + rdx]
    rcx = v6871;

    // 0x142038857: sub rdi, rcx
    rdi = t85;

    // 0x14203885a: imul rdi, qword ptr [rbp - 0x38]
    rdi = v6899;

    // 0x14203885f: add rdx, rdi
    rdx = t86;

    // 0x142038862: sub rsi, rdx
    rsi = t87;

    // 0x142038865: add rdi, rcx
    rdi = t88;

    // 0x142038868: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5815;

    // 0x14203886c: or rcx, qword ptr [rbp - 0x28]
    rcx = v5699;

    // 0x142038883: sub r15, rdi
    r15 = t89;

    // 0x142038886: sub r15, rcx
    r15 = v6954;

    // 0x142038894: mov rax, qword ptr [rbp - 0xb0]
    rax = v3483;

    // 0x14203889b: mov r12d, eax
    r12 = t90;

    // 0x14203889e: and r12d, r9d
    r12 = t91;

    // 0x1420388a1: mov edx, eax
    rdx = t92;

    // 0x1420388a3: and edx, 0x65b3a
    rdx = t93;

    // 0x1420388a9: add edx, edx
    rdx = t94;

    // 0x1420388ab: lea r13d, [rax + 0x265b3a]
    r13 = t95;

    // 0x1420388b2: and r13d, r9d
    r13 = t96;

    // 0x1420388b5: neg edx
    rdx = t97;

    // 0x1420388b7: add edx, eax
    rdx = t98;

    // 0x1420388b9: add edx, 0x265b3a
    rdx = t99;

    // 0x1420388bf: and edx, r9d
    rdx = t100;

    // 0x1420388c2: mov r8, rax
    r8 = v6976;

    // 0x1420388c5: shr r8, 0x16
    r8 = t101;

    // 0x1420388c9: mov r11d, r8d
    r11 = t102;

    // 0x1420388cc: and r11d, r9d
    r11 = t103;

    // 0x1420388cf: mov r10, rax
    r10 = v6976;

    // 0x1420388d2: shr r10, 0x15
    r10 = t104;

    // 0x1420388d6: and r10d, 0x3e633
    r10 = t105;

    // 0x1420388e3: seta r14b
    r14 = t106;

    // 0x1420388ea: adc r8d, 0x21f319
    r8 = t107;

    // 0x1420388f1: mov r13d, r8d
    r13 = t107;

    // 0x1420388f4: sub r13d, r10d
    r13 = t108;

    // 0x1420388f7: sub r13d, r14d
    r13 = t109;

    // 0x1420388fa: mov r12d, r13d
    r12 = t109;

    // 0x1420388fd: shl r13, 0x16
    r13 = t110;

    // 0x142038901: or rdx, r13
    rdx = t111;

    // 0x142038904: and r12d, r9d
    r12 = t112;

    // 0x142038907: and r8d, r9d
    r8 = t113;

    // 0x14203890a: mov r13, rax
    r13 = v6976;

    // 0x14203890d: mov r9, rax
    r9 = v6976;

    // 0x142038910: shr r9, 0x2c
    r9 = t114;

    // 0x142038914: shr r13, 0x2b
    r13 = t115;

    // 0x142038918: and r13d, 0x7dacb
    r13 = t116;

    // 0x142038921: add r10d, r14d
    r10 = t117;

    // 0x142038924: sete al
    rax = t118;

    // 0x142038927: and eax, r14d
    rax = t119;

    // 0x142038930: seta r10b
    r10 = t120;

    // 0x142038934: or r10d, eax
    r10 = t121;

    // 0x142038937: add r10d, r13d
    r10 = t122;

    // 0x14203893d: adc r9d, 0
    r9 = t123;

    // 0x142038941: sub r9d, r10d
    r9 = t124;

    // 0x14203894e: and r8, rdx
    r8 = t125;

    // 0x142038951: add r9d, 0xbed65
    r9 = t126;

    // 0x142038958: shl r9, 0x2c
    r9 = t127;

    // 0x14203895c: or r8, r9
    r8 = t128;

    // 0x14203895f: mov rax, r8
    rax = v7315;

    // 0x142038962: sub rax, rdi
    rax = t129;

    // 0x142038965: sub rax, rcx
    rax = v7324;

    // 0x142038968: sub rax, r15
    rax = v7332;

    // 0x14203896b: add r15, rcx
    r15 = v6944;

    // 0x14203896e: sub rsi, r15
    rsi = v6919;

    // 0x142038971: add r15, rdi
    r15 = v6927;

    // 0x142038974: mov r12, qword ptr [rbp - 0x68]
    r12 = v6645;

    // 0x14203897c: sub rsi, rax
    rsi = v7356;

    // 0x14203897f: add r15, rax
    r15 = v7364;

    // 0x142038991: mov rdi, rbx
    rdi = v6859;

    // 0x142038994: xor rdi, rax
    rdi = v7398;

    // 0x14203899b: mov rcx, rdi
    rcx = v7409;

    // 0x1420389a2: mov rdx, rdi
    rdx = v7409;

    // 0x1420389ac: add r15, rsi
    r15 = v7386;

    // 0x1420389c0: mov rdi, rbx
    rdi = v6859;

    // 0x1420389c3: xor rdi, rax
    rdi = v7457;

    // 0x1420389ca: mov rcx, rdi
    rcx = v7468;

    // 0x1420389d1: mov r9, rdi
    r9 = v7468;

    // 0x1420389fc: mov r9, rbx
    r9 = v6859;

    // 0x1420389ff: xor r9, rdi
    r9 = v7524;

    // 0x142038a06: mov rcx, r9
    rcx = v7535;

    // 0x142038a0d: mov r10, r9
    r10 = v7535;

    // 0x142038a2e: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3431;

    // 0x142038a35: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3470;

    // 0x142038a3c: sub rsi, r10
    rsi = t130;

    // 0x142038a41: or rcx, rax
    rcx = v7517;

    // 0x142038a52: xor rbx, rax
    rbx = v7619;

    // 0x142038a59: mov rcx, rbx
    rcx = v7628;

    // 0x142038a5c: mov r11, rbx
    r11 = v7628;

    // 0x142038a63: mov r9, rbx
    r9 = v7628;

    // 0x142038a6a: shr r9, cl
    r9 = v7645;

    // 0x142038a6d: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4793;

    // 0x142038a74: mov rbx, qword ptr [rbp - 0x110]
    rbx = v4937;

    // 0x142038a7b: mov r14, qword ptr [rbp - 0xf0]
    r14 = v5314;

    // 0x142038aa4: imul rcx, rsi
    rcx = v7595;

    // 0x142038aa8: add rcx, r10
    rcx = t131;

    // 0x142038aab: mov r13, qword ptr [rbp - 0x98]
    r13 = v3351;

    // 0x142038ab2: sub r13, rcx
    r13 = t132;

    // 0x142038ab5: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5379;

    // 0x142038ab9: mov rax, rdi
    rax = v7742;

    // 0x142038abc: imul rax, r13
    rax = v7734;

    // 0x142038ac0: mov r11, qword ptr [rbp - 0x30]
    r11 = v3377;

    // 0x142038ac4: mov rdx, r11
    rdx = v7750;

    // 0x142038ac7: sub rdx, rcx
    rdx = t133;

    // 0x142038aca: add rcx, rax
    rcx = t134;

    // 0x142038acd: sub rdx, rax
    rdx = t135;

    // 0x142038ad0: sub r13, rax
    r13 = t136;

    // 0x142038ad3: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3231;

    // 0x142038ad7: imul rdx, rsi
    rdx = v7770;

    // 0x142038adb: add rcx, rdx
    rcx = t137;

    // 0x142038ade: sub r13, rdx
    r13 = t138;

    // 0x142038ae1: mov rdx, r12
    rdx = v7372;

    // 0x142038ae4: or rdx, qword ptr [rbp - 0x28]
    rdx = v5699;

    // 0x142038ae8: or rdx, qword ptr [rbp - 0x10]
    rdx = v5815;

    // 0x142038aec: mov r10, qword ptr [rbp - 0x40]
    r10 = v6716;

    // 0x142038af0: or rdx, r10
    rdx = v7824;

    // 0x142038af3: mov rax, rdx
    rax = v7826;

    // 0x142038af6: mov rbx, rdx
    rbx = v7826;

    // 0x142038af9: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6209;

    // 0x142038afd: or rax, rdx
    rax = v7837;

    // 0x142038b08: add r13, rcx
    r13 = v7792;

    // 0x142038b18: mov r9, qword ptr [rbp - 0x100]
    r9 = v5355;

    // 0x142038b22: or rbx, rsi
    rbx = v7786;

    // 0x142038b2c: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4010;

    // 0x142038b33: or rcx, rbx
    rcx = v7895;

    // 0x142038b36: or rcx, qword ptr [rbp - 0x50]
    rcx = v7915;

    // 0x142038b3a: or rcx, r9
    rcx = v7922;

    // 0x142038b3d: or rcx, rdx
    rcx = v7929;

    // 0x142038b51: imul rax, rcx
    rax = v7954;

    // 0x142038b62: imul r14, qword ptr [rbp - 0x78]
    r14 = v3364;

    // 0x142038b78: or rax, r10
    rax = v7987;

    // 0x142038b7b: sub r11, r8
    r11 = t139;

    // 0x142038b7e: imul r11, rax
    r11 = v8001;

    // 0x142038b82: add r11, r8
    r11 = t140;

    // 0x142038b89: mov rax, qword ptr [rbp - 0x58]
    rax = v3418;

    // 0x142038b8d: sub rax, qword ptr [rbp - 0xc8]
    rax = v8032;

    // 0x142038b98: mov rbx, rdi
    rbx = v7742;

    // 0x142038b9b: mov r11, rdi
    r11 = v7742;

    // 0x142038b9e: imul rbx, rax
    rbx = v8034;

    // 0x142038ba2: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4540;

    // 0x142038bb2: mov r8, rdi
    r8 = v8061;

    // 0x142038c00: or rdi, rax
    rdi = v8181;

    // 0x142038c3f: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6838;

    // 0x142038c4f: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2673;

    // 0x142038c65: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8013;

    // 0x142038c86: mov rax, qword ptr [rbp - 0xc8]
    rax = v4162;

    // 0x142038c8d: sub rdi, rax
    rdi = v8398;

    // 0x142038c90: sub rdi, rbx
    rdi = t141;

    // 0x142038c93: add rdi, r8
    rdi = v8422;

    // 0x142038c96: add rax, rbx
    rax = v8057;

    // 0x142038c99: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8034;

    // 0x142038ca0: mov r10, qword ptr [rbp - 0x38]
    r10 = v3231;

    // 0x142038ca4: imul rdi, r10
    rdi = v8430;

    // 0x142038ca8: add rax, rdi
    rax = t142;

    // 0x142038cab: sub rcx, rdi
    rcx = t143;

    // 0x142038cb3: add rcx, rax
    rcx = v8462;

    // 0x142038cbd: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2829;

    // 0x142038cc1: mov rsi, rcx
    rsi = v8501;

    // 0x142038ccb: add rsi, qword ptr [rbp - 0xb8]
    rsi = v3663;

    // 0x142038cd2: mov rdx, r11
    rdx = v8055;

    // 0x142038cd5: mov rax, r11
    rax = v8055;

    // 0x142038d06: imul rax, r11
    rax = v8551;

    // 0x142038d0a: sub r14, rsi
    r14 = v8547;

    // 0x142038d11: mov r11, rsi
    r11 = v8565;

    // 0x142038d18: add r14, qword ptr [rbp - 0x70]
    r14 = v5921;

    // 0x142038d1c: sub r14, r11
    r14 = v8573;

    // 0x142038d1f: mov r9, r14
    r9 = v8581;

    // 0x142038d22: mov r8, qword ptr [rbp - 0x28]
    r8 = v5699;

    // 0x142038d2a: sub rsi, r11
    rsi = v8565;

    // 0x142038d2d: sub rsi, r9
    rsi = v8597;

    // 0x142038d30: mov rdi, rsi
    rdi = v8605;

    // 0x142038d33: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5815;

    // 0x142038d48: imul r15, r10
    r15 = v8623;

    // 0x142038d5e: sub rax, r12
    rax = v8646;

    // 0x142038d72: mov r12, rdx
    r12 = v8520;

    // 0x142038d7f: imul r12, r8
    r12 = v8701;

    // 0x142038d83: sub rax, r13
    rax = v8677;

    // 0x142038d89: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6209;

    // 0x142038d91: sub rax, r8
    rax = v8707;

    // 0x142038da1: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6645;

    // 0x142038da9: sub rax, r10
    rax = v8729;

    // 0x142038db9: mov rax, qword ptr [rbp - 0x40]
    rax = v6716;

    // 0x142038dc1: or rax, rdx
    rax = v8747;

    // 0x142038dc4: sub r14, r9
    r14 = v8581;

    // 0x142038dc7: sub r14, rdi
    r14 = v8784;

    // 0x142038dce: sub rsi, rdi
    rsi = v8605;

    // 0x142038dd1: sub rsi, r14
    rsi = v8804;

    // 0x142038dd8: add rbx, qword ptr [rbp - 0x78]
    rbx = v8512;

    // 0x142038ddc: add rbx, r11
    rbx = v8569;

    // 0x142038ddf: add rbx, r9
    rbx = v8593;

    // 0x142038de2: add rbx, rdi
    rbx = v8617;

    // 0x142038de5: add rbx, r14
    rbx = v8800;

    // 0x142038de8: add rbx, rsi
    rbx = v8820;

    // 0x142038deb: mov r9, qword ptr [rbp - 0xd8]
    r9 = v2673;

    // 0x142038e03: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7936;

    // 0x142038e0a: imul rax, rdx
    rax = v8885;

    // 0x142038e1b: imul rcx, qword ptr [rbp - 0xc0]
    rcx = v3431;

    // 0x142038e34: imul rax, rdx
    rax = v8918;

    // 0x142038e45: imul rcx, qword ptr [rbp - 0x130]
    rcx = v3444;

    // 0x142038e5e: imul rax, rdx
    rax = v8949;

    // 0x142038e6f: imul rcx, qword ptr [rbp - 0xe0]
    rcx = v3457;

    // 0x142038e7e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2829;

    // 0x142038e82: mov rax, qword ptr [rbp - 0xb0]
    rax = v3483;

    // 0x142038e89: sub rax, rcx
    rax = v8982;

    // 0x142038e8c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7895;

    // 0x142038e93: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6209;

    // 0x142038e97: or rdx, rdi
    rdx = v8992;

    // 0x142038e9a: imul rdx, rax
    rdx = v8984;

    // 0x142038e9e: add rdx, rcx
    rdx = v9003;

    // 0x142038ea8: mov rax, qword ptr [rbp - 0x48]
    rax = v5379;

    // 0x142038eac: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3496;

    // 0x142038eb3: sub rdx, rcx
    rdx = v9028;

    // 0x142038eb6: imul rax, rdx
    rax = v9030;

    // 0x142038eba: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5921;

    // 0x142038ebe: sub rsi, rcx
    rsi = v9042;

    // 0x142038ec1: sub rsi, rax
    rsi = t144;

    // 0x142038ec4: imul rsi, qword ptr [rbp - 0x38]
    rsi = v9052;

    // 0x142038ec9: add rcx, rax
    rcx = v9038;

    // 0x142038ecc: sub rdx, rax
    rdx = t145;

    // 0x142038ecf: add rcx, rsi
    rcx = t146;

    // 0x142038ed2: sub rdx, rsi
    rdx = t147;

    // 0x142038eda: add rdx, rcx
    rdx = v9080;

    // 0x142038eee: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5007;

    // 0x142038efd: add rax, rcx
    rax = v9121;

    // 0x142038f00: mov rdx, qword ptr [rbp - 0x120]
    rdx = v6280;

    // 0x142038f2f: add rdx, rcx
    rdx = v9177;

    // 0x142038f44: add r12, qword ptr [rbp - 0x58]
    r12 = v9212;

    // 0x142038f48: add r12, r13
    r12 = v9220;

    // 0x142038f4b: add r12, r8
    r12 = v9228;

    // 0x142038f4e: add r12, r10
    r12 = v9236;

    // 0x142038f51: add r12, r15
    r12 = v9244;

    // 0x142038f65: mov r12, r9
    r12 = v8872;

    // 0x142038f6f: pop rbp
    rbp = v2057;

    // 0x14041184d: mov rsp, r12
    rsp = v9278;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7438;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7861;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7970;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8366;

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
    r9 = v8482;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8864;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8903;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8934;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8965;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9007;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9100;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9312;

    // 0x14014ff7b: mov rax, rcx
    rax = v9306;

    // 0x14014ff88: mov r10, rsi
    r10 = v9440;

    // 0x14014ff8b: imul r10, r8
    r10 = t148;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9448;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t149;

    // 0x14014ff96: mov rcx, r10
    rcx = v9448;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t150;

    // 0x14014ff9d: shr rbx, cl
    rbx = t151;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9362;

    // 0x14014ffa3: xor rbx, r10
    rbx = t152;

    // 0x14014ffa6: imul rbx, r8
    rbx = t153;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t154;

    // 0x14014ffad: shl rax, 0x30
    rax = t155;

    // 0x14014ffb1: or rax, r9
    rax = t156;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t157;

    // 0x14014ffc9: neg rcx
    rcx = t158;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t159;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t160;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t161;

    // 0x14014fff8: imul rdx, rbx
    rdx = t162;

    // 0x140150003: sub r9, rdx
    r9 = t163;

    // 0x140150006: mov rdx, rax
    rdx = v9504;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t164;
    *(uint8_t*)0x7fff001fee4e = t165;
    *(uint8_t*)0x7fff001fee4d = t166;
    *(uint8_t*)0x7fff001fee4c = t167;
    *(uint8_t*)0x7fff001fee4b = t168;
    *(uint8_t*)0x7fff001fee4a = t169;
    *(uint8_t*)0x7fff001fee49 = t170;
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
    *(uint8_t*)0x7fff001fee77 = t171;
    *(uint8_t*)0x7fff001fee76 = t172;
    *(uint8_t*)0x7fff001fee75 = t173;
    *(uint8_t*)0x7fff001fee74 = t174;
    *(uint8_t*)0x7fff001fee73 = t175;
    *(uint8_t*)0x7fff001fee72 = t176;
    *(uint8_t*)0x7fff001fee71 = t177;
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
    *(uint8_t*)0x7fff001fee97 = t178;
    *(uint8_t*)0x7fff001fee96 = t179;
    *(uint8_t*)0x7fff001fee95 = t180;
    *(uint8_t*)0x7fff001fee94 = t181;
    *(uint8_t*)0x7fff001fee93 = t182;
    *(uint8_t*)0x7fff001fee92 = t183;
    *(uint8_t*)0x7fff001fee91 = t184;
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
    *(uint8_t*)0x7fff001feecf = t185;
    *(uint8_t*)0x7fff001feece = t186;
    *(uint8_t*)0x7fff001feecd = t187;
    *(uint8_t*)0x7fff001feecc = t188;
    *(uint8_t*)0x7fff001feecb = t189;
    *(uint8_t*)0x7fff001feeca = t190;
    *(uint8_t*)0x7fff001feec9 = t191;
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
    *(uint8_t*)0x7fff001fee27 = t192;
    *(uint8_t*)0x7fff001fee26 = t193;
    *(uint8_t*)0x7fff001fee25 = t194;
    *(uint8_t*)0x7fff001fee24 = t195;
    *(uint8_t*)0x7fff001fee23 = t196;
    *(uint8_t*)0x7fff001fee22 = t197;
    *(uint8_t*)0x7fff001fee21 = t198;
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
    *(uint8_t*)0x7fff001fef2f = t199;
    *(uint8_t*)0x7fff001fef2e = t200;
    *(uint8_t*)0x7fff001fef2d = t201;
    *(uint8_t*)0x7fff001fef2c = t202;
    *(uint8_t*)0x7fff001fef2b = t203;
    *(uint8_t*)0x7fff001fef2a = t204;
    *(uint8_t*)0x7fff001fef29 = t205;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t206;
    *(uint8_t*)0x7fff001fef3e = t207;
    *(uint8_t*)0x7fff001fef3d = t208;
    *(uint8_t*)0x7fff001fef3c = t209;
    *(uint8_t*)0x7fff001fef3b = t210;
    *(uint8_t*)0x7fff001fef3a = t211;
    *(uint8_t*)0x7fff001fef39 = t212;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t213;
    *(uint8_t*)0x7fff001fef46 = t214;
    *(uint8_t*)0x7fff001fef45 = t215;
    *(uint8_t*)0x7fff001fef44 = t216;
    *(uint8_t*)0x7fff001fef43 = t217;
    *(uint8_t*)0x7fff001fef42 = t218;
    *(uint8_t*)0x7fff001fef41 = t219;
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
    *(uint8_t*)0x7fff001fef67 = t220;
    *(uint8_t*)0x7fff001fef66 = t221;
    *(uint8_t*)0x7fff001fef65 = t222;
    *(uint8_t*)0x7fff001fef64 = t223;
    *(uint8_t*)0x7fff001fef63 = t224;
    *(uint8_t*)0x7fff001fef62 = t225;
    *(uint8_t*)0x7fff001fef61 = t226;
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
    *(uint8_t*)0x7fff001fef97 = t227;
    *(uint8_t*)0x7fff001fef96 = t228;
    *(uint8_t*)0x7fff001fef95 = t229;
    *(uint8_t*)0x7fff001fef94 = t230;
    *(uint8_t*)0x7fff001fef93 = t231;
    *(uint8_t*)0x7fff001fef92 = t232;
    *(uint8_t*)0x7fff001fef91 = t233;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t234;
    *(uint8_t*)0x7fff001fef9e = t235;
    *(uint8_t*)0x7fff001fef9d = t236;
    *(uint8_t*)0x7fff001fef9c = t237;
    *(uint8_t*)0x7fff001fef9b = t238;
    *(uint8_t*)0x7fff001fef9a = t239;
    *(uint8_t*)0x7fff001fef99 = t240;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t241;
    *(uint8_t*)0x7fff001fefb6 = t242;
    *(uint8_t*)0x7fff001fefb5 = t243;
    *(uint8_t*)0x7fff001fefb4 = t244;
    *(uint8_t*)0x7fff001fefb3 = t245;
    *(uint8_t*)0x7fff001fefb2 = t246;
    *(uint8_t*)0x7fff001fefb1 = t247;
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

    // 0x1404588cb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417259ba: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417259cb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142037b33: push rbp
    *(uint8_t*)0x7fff001fee37 = t220;
    *(uint8_t*)0x7fff001fee36 = t221;
    *(uint8_t*)0x7fff001fee35 = t222;
    *(uint8_t*)0x7fff001fee34 = t223;
    *(uint8_t*)0x7fff001fee33 = t224;
    *(uint8_t*)0x7fff001fee32 = t225;
    *(uint8_t*)0x7fff001fee31 = t226;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142037b4e: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x142037b71: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xb2;

    // 0x142037b88: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142037c17: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2829;

    // 0x142037c40: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3034;

    // 0x142037c92: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142037ca0: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3231;

    // 0x142037cbe: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xd1b1053de5b9cb1a;

    // 0x142037cc5: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3280;

    // 0x142037ce0: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x90;
    *(uint8_t*)0x7fff001fed4e = 0x12;
    *(uint8_t*)0x7fff001fed4d = 0x9;
    *(uint8_t*)0x7fff001fed4c = 0x8b;
    *(uint8_t*)0x7fff001fed4b = 0xdc;
    *(uint8_t*)0x7fff001fed4a = 0x2c;
    *(uint8_t*)0x7fff001fed49 = 0xfe;
    *(uint64_t*)0x7fff001fed48 = v3321;

    // 0x142037cf0: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t248;
    *(uint8_t*)0x7fff001fedae = t249;
    *(uint8_t*)0x7fff001fedad = t250;
    *(uint8_t*)0x7fff001fedac = t251;
    *(uint8_t*)0x7fff001fedab = t252;
    *(uint8_t*)0x7fff001fedaa = t253;
    *(uint8_t*)0x7fff001feda9 = t254;
    *(uint64_t*)0x7fff001feda8 = v3338;

    // 0x142037cfc: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t255;
    *(uint8_t*)0x7fff001fed9e = t256;
    *(uint8_t*)0x7fff001fed9d = t257;
    *(uint8_t*)0x7fff001fed9c = t258;
    *(uint8_t*)0x7fff001fed9b = t259;
    *(uint8_t*)0x7fff001fed9a = t260;
    *(uint8_t*)0x7fff001fed99 = t261;
    *(uint64_t*)0x7fff001fed98 = v3351;

    // 0x142037d08: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3364;

    // 0x142037d11: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t262;
    *(uint8_t*)0x7fff001fee06 = t263;
    *(uint8_t*)0x7fff001fee05 = t264;
    *(uint8_t*)0x7fff001fee04 = t265;
    *(uint8_t*)0x7fff001fee03 = t266;
    *(uint8_t*)0x7fff001fee02 = t267;
    *(uint8_t*)0x7fff001fee01 = t268;
    *(uint64_t*)0x7fff001fee00 = v3377;

    // 0x142037d25: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3392;

    // 0x142037d31: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3405;

    // 0x142037d40: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t269;
    *(uint8_t*)0x7fff001fedde = t270;
    *(uint8_t*)0x7fff001feddd = t271;
    *(uint8_t*)0x7fff001feddc = t272;
    *(uint8_t*)0x7fff001feddb = t273;
    *(uint8_t*)0x7fff001fedda = t274;
    *(uint8_t*)0x7fff001fedd9 = t275;
    *(uint64_t*)0x7fff001fedd8 = v3418;

    // 0x142037d4c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t276;
    *(uint8_t*)0x7fff001fed76 = t277;
    *(uint8_t*)0x7fff001fed75 = t278;
    *(uint8_t*)0x7fff001fed74 = t279;
    *(uint8_t*)0x7fff001fed73 = t280;
    *(uint8_t*)0x7fff001fed72 = t281;
    *(uint8_t*)0x7fff001fed71 = t282;
    *(uint64_t*)0x7fff001fed70 = v3431;

    // 0x142037d5b: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t283;
    *(uint8_t*)0x7fff001fed06 = t284;
    *(uint8_t*)0x7fff001fed05 = t285;
    *(uint8_t*)0x7fff001fed04 = t286;
    *(uint8_t*)0x7fff001fed03 = t287;
    *(uint8_t*)0x7fff001fed02 = t288;
    *(uint8_t*)0x7fff001fed01 = t289;
    *(uint64_t*)0x7fff001fed00 = v3444;

    // 0x142037d6a: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t290;
    *(uint8_t*)0x7fff001fed56 = t291;
    *(uint8_t*)0x7fff001fed55 = t292;
    *(uint8_t*)0x7fff001fed54 = t293;
    *(uint8_t*)0x7fff001fed53 = t294;
    *(uint8_t*)0x7fff001fed52 = t295;
    *(uint8_t*)0x7fff001fed51 = t296;
    *(uint64_t*)0x7fff001fed50 = v3457;

    // 0x142037d79: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t297;
    *(uint8_t*)0x7fff001fed0e = t298;
    *(uint8_t*)0x7fff001fed0d = t299;
    *(uint8_t*)0x7fff001fed0c = t300;
    *(uint8_t*)0x7fff001fed0b = t301;
    *(uint8_t*)0x7fff001fed0a = t302;
    *(uint8_t*)0x7fff001fed09 = t303;
    *(uint64_t*)0x7fff001fed08 = v3470;

    // 0x142037d88: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t304;
    *(uint8_t*)0x7fff001fed86 = t305;
    *(uint8_t*)0x7fff001fed85 = t306;
    *(uint8_t*)0x7fff001fed84 = t307;
    *(uint8_t*)0x7fff001fed83 = t308;
    *(uint8_t*)0x7fff001fed82 = t309;
    *(uint8_t*)0x7fff001fed81 = t310;
    *(uint64_t*)0x7fff001fed80 = v3483;

    // 0x142037d97: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t311;
    *(uint8_t*)0x7fff001fecfe = t312;
    *(uint8_t*)0x7fff001fecfd = t313;
    *(uint8_t*)0x7fff001fecfc = t314;
    *(uint8_t*)0x7fff001fecfb = t315;
    *(uint8_t*)0x7fff001fecfa = t316;
    *(uint8_t*)0x7fff001fecf9 = t317;
    *(uint64_t*)0x7fff001fecf8 = v3496;

    // 0x142037da3: mov r14d, r8d
    *(bytes<0>*)<sym> = t318;

    // 0x142037dab: and r14d, eax
    *(bytes<0>*)<sym> = t319;

    // 0x142037dae: lea edx, [r8 + 8]
    *(bytes<0>*)<sym> = t320;

    // 0x142037db2: and edx, eax
    *(bytes<0>*)<sym> = t321;

    // 0x142037dbb: mov ecx, esi
    *(bytes<0>*)<sym> = t322;

    // 0x142037dbd: and ecx, eax
    *(bytes<0>*)<sym> = t323;

    // 0x142037dbf: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = t324;
    *(uint8_t*)0x7fff001fee22 = t325;
    *(uint8_t*)0x7fff001fee21 = t326;
    *(uint32_t*)0x7fff001fee20 = v3547;

    // 0x142037dc4: cmp edx, 8
    *(bytes<0>*)<sym> = t327;

    // 0x142037dca: lea ecx, [rax + rsi]
    *(bytes<0>*)<sym> = t328;

    // 0x142037de1: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t329;

    // 0x142037deb: and r10d, eax
    *(bytes<0>*)<sym> = t330;

    // 0x142037dee: add r10d, r9d
    *(bytes<0>*)<sym> = t331;

    // 0x142037e19: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x142037e72: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3799;

    // 0x142037e83: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3663;

    // 0x142037eac: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v3772;

    // 0x142037ec7: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3908;

    // 0x142037f0e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142037f15: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v4010;

    // 0x142037f27: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x142037f2a: add r8d, 0x1c
    *(bytes<0>*)<sym> = t332;

    // 0x142037f5e: and r8d, ebx
    *(bytes<0>*)<sym> = t333;

    // 0x142037f61: cmp r8d, r14d
    *(bytes<0>*)<sym> = t334;

    // 0x142037f64: adc esi, 0
    *(bytes<0>*)<sym> = t335;

    // 0x142037f71: and r14d, ebx
    *(bytes<0>*)<sym> = t336;

    // 0x142037f74: cmp r14d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t337;

    // 0x142037f80: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4162;

    // 0x142037f8c: movzx eax, r9w
    *(bytes<0>*)<sym> = t338;
    *(bytes<0>*)<sym> = t339;

    // 0x142037fc5: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4250;

    // 0x142038023: mov qword ptr [rsi + rax], rdi
    *(uint64_t*)0x7fff001fecf0 = v4358;

    // 0x14203806f: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fecf7 = t340;
    *(uint8_t*)0x7fff001fecf6 = t341;
    *(uint8_t*)0x7fff001fecf5 = t342;
    *(uint8_t*)0x7fff001fecf4 = t343;
    *(uint8_t*)0x7fff001fecf3 = t344;
    *(uint8_t*)0x7fff001fecf2 = t345;
    *(uint8_t*)0x7fff001fecf1 = t346;
    *(uint64_t*)0x7fff001fecf0 = v4450;

    // 0x1420380fa: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4603;

    // 0x142038108: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x9fd0d4b89d2727c9;

    // 0x14203810b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14203811c: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x9fd0d4b89d2727ca;

    // 0x142038157: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4712;

    // 0x142038185: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v4793;

    // 0x142038207: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x14;
    *(uint8_t*)0x7fff001fed21 = 0xff;
    *(uint64_t*)0x7fff001fed20 = v4937;

    // 0x142038248: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x49;
    *(uint8_t*)0x7fff001feda6 = 0x26;
    *(uint8_t*)0x7fff001feda5 = 0xf7;
    *(uint8_t*)0x7fff001feda4 = 0x66;
    *(uint8_t*)0x7fff001feda3 = 0x15;
    *(uint8_t*)0x7fff001feda2 = 0xa;
    *(uint8_t*)0x7fff001feda1 = 0x86;
    *(uint64_t*)0x7fff001feda0 = v5007;

    // 0x1420382b7: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4540;

    // 0x1420382fd: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x37;
    *(uint8_t*)0x7fff001fed3e = 0xdf;
    *(uint8_t*)0x7fff001fed3d = 0xdb;
    *(uint8_t*)0x7fff001fed3c = 0x66;
    *(uint8_t*)0x7fff001fed3b = 0x6e;
    *(uint8_t*)0x7fff001fed3a = 0xd4;
    *(uint8_t*)0x7fff001fed39 = 0xdf;
    *(uint64_t*)0x7fff001fed38 = v5223;

    // 0x142038333: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v4655;

    // 0x14203833f: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5314;

    // 0x142038365: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5355;

    // 0x14203837d: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5379;

    // 0x14203848f: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5699;

    // 0x1420384dc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x69ee83a4645c815e;

    // 0x1420384f4: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5815;

    // 0x1420385f8: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5921;

    // 0x142038628: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14203863e: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6209;

    // 0x142038671: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x33;
    *(uint8_t*)0x7fff001fed16 = 0x48;
    *(uint8_t*)0x7fff001fed15 = 0x14;
    *(uint8_t*)0x7fff001fed14 = 0xec;
    *(uint8_t*)0x7fff001fed13 = 0x32;
    *(uint8_t*)0x7fff001fed12 = 0xf4;
    *(uint8_t*)0x7fff001fed11 = 0x63;
    *(uint64_t*)0x7fff001fed10 = v6280;

    // 0x142038699: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v6338;

    // 0x1420387aa: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6645;

    // 0x1420387de: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6716;

    // 0x142038820: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0xfc;
    *(uint8_t*)0x7fff001fedb6 = 0x97;
    *(uint8_t*)0x7fff001fedb5 = 0x76;
    *(uint8_t*)0x7fff001fedb4 = 0xc5;
    *(uint8_t*)0x7fff001fedb3 = 0xdc;
    *(uint8_t*)0x7fff001fedb2 = 0xd0;
    *(uint8_t*)0x7fff001fedb1 = 0xe3;
    *(uint64_t*)0x7fff001fedb0 = v6838;

    // 0x14203889b: mov r12d, eax
    *(bytes<0>*)<sym> = t347;

    // 0x14203889e: and r12d, r9d
    *(bytes<0>*)<sym> = t348;

    // 0x1420388a1: mov edx, eax
    *(bytes<0>*)<sym> = t347;

    // 0x1420388a3: and edx, 0x65b3a
    *(bytes<0>*)<sym> = t349;

    // 0x1420388a9: add edx, edx
    *(bytes<0>*)<sym> = t350;

    // 0x1420388ab: lea r13d, [rax + 0x265b3a]
    *(bytes<0>*)<sym> = t351;

    // 0x1420388b2: and r13d, r9d
    *(bytes<0>*)<sym> = t352;

    // 0x1420388b5: neg edx
    *(bytes<0>*)<sym> = t353;

    // 0x1420388b7: add edx, eax
    *(bytes<0>*)<sym> = t354;

    // 0x1420388b9: add edx, 0x265b3a
    *(bytes<0>*)<sym> = t355;

    // 0x1420388bf: and edx, r9d
    *(bytes<0>*)<sym> = t356;

    // 0x1420388c9: mov r11d, r8d
    *(bytes<0>*)<sym> = t357;

    // 0x1420388cc: and r11d, r9d
    *(bytes<0>*)<sym> = t358;

    // 0x1420388d6: and r10d, 0x3e633
    *(bytes<0>*)<sym> = t359;

    // 0x1420388e0: cmp edx, r13d
    *(bytes<0>*)<sym> = t360;

    // 0x1420388e7: cmp r13d, r12d
    *(bytes<0>*)<sym> = t361;

    // 0x1420388ea: adc r8d, 0x21f319
    *(bytes<0>*)<sym> = t362;

    // 0x1420388f4: sub r13d, r10d
    *(bytes<0>*)<sym> = t363;

    // 0x1420388f7: sub r13d, r14d
    *(bytes<0>*)<sym> = t364;

    // 0x142038904: and r12d, r9d
    *(bytes<0>*)<sym> = t365;

    // 0x142038907: and r8d, r9d
    *(bytes<0>*)<sym> = t366;

    // 0x142038918: and r13d, 0x7dacb
    *(bytes<0>*)<sym> = t367;

    // 0x142038921: add r10d, r14d
    *(bytes<0>*)<sym> = t368;

    // 0x142038927: and eax, r14d
    *(bytes<0>*)<sym> = t369;

    // 0x14203892d: cmp r12d, r8d
    *(bytes<0>*)<sym> = t370;

    // 0x142038934: or r10d, eax
    *(bytes<0>*)<sym> = t371;

    // 0x142038937: add r10d, r13d
    *(bytes<0>*)<sym> = t372;

    // 0x14203893a: cmp r8d, r11d
    *(bytes<0>*)<sym> = t373;

    // 0x14203893d: adc r9d, 0
    *(bytes<0>*)<sym> = t374;

    // 0x142038941: sub r9d, r10d
    *(bytes<0>*)<sym> = t375;

    // 0x142038951: add r9d, 0xbed65
    *(bytes<0>*)<sym> = t376;

    // 0x142038a82: mov qword ptr [r14 + rcx], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7661;

    // 0x142038a9c: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142038b00: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7839;

    // 0x142038b0d: cmp qword ptr [rbp - 0xf8], 0
    *(bytes<0>*)<sym> = v5223;

    // 0x142038b25: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7895;

    // 0x142038b40: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7936;

    // 0x142038b85: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t377;
    *(uint8_t*)0x7fff001fee06 = t378;
    *(uint8_t*)0x7fff001fee05 = t379;
    *(uint8_t*)0x7fff001fee04 = t380;
    *(uint8_t*)0x7fff001fee03 = t381;
    *(uint8_t*)0x7fff001fee02 = t382;
    *(uint8_t*)0x7fff001fee01 = t383;
    *(uint64_t*)0x7fff001fee00 = v8013;

    // 0x142038b94: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t384;
    *(uint8_t*)0x7fff001fedde = t385;
    *(uint8_t*)0x7fff001feddd = t386;
    *(uint8_t*)0x7fff001feddc = t387;
    *(uint8_t*)0x7fff001feddb = t388;
    *(uint8_t*)0x7fff001fedda = t389;
    *(uint8_t*)0x7fff001fedd9 = t390;
    *(uint64_t*)0x7fff001fedd8 = v8034;

    // 0x142038bcf: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142038bdd: cmp eax, r9d
    *(bytes<0>*)<sym> = 0xfe000001;

    // 0x142038c05: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142038c15: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142038c25: test ecx, 0x1800001
    *(bytes<0>*)<sym> = 0x1800001;

    // 0x142038c32: cmp esi, r9d
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x142038c4b: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x95;
    *(uint8_t*)0x7fff001fede6 = 0xeb;
    *(uint8_t*)0x7fff001fede5 = 0x9d;
    *(uint8_t*)0x7fff001fede4 = 0x3a;
    *(uint8_t*)0x7fff001fede3 = 0x2a;
    *(uint8_t*)0x7fff001fede2 = 0x26;
    *(uint8_t*)0x7fff001fede1 = 0xcb;
    *(uint64_t*)0x7fff001fede0 = v8307;

    // 0x142038c56: mov qword ptr [rdx], rsi
    *(uint8_t*)0x7fff001fee47 = 0x95;
    *(uint8_t*)0x7fff001fee46 = 0xeb;
    *(uint8_t*)0x7fff001fee45 = 0x9d;
    *(uint8_t*)0x7fff001fee44 = 0x3a;
    *(uint8_t*)0x7fff001fee43 = 0x2a;
    *(uint8_t*)0x7fff001fee42 = 0x26;
    *(uint8_t*)0x7fff001fee41 = 0xcb;
    *(uint64_t*)0x7fff001fee40 = v8307;

    // 0x142038c59: mov qword ptr [rdx + 8], r15
    *(uint8_t*)0x7fff001fee4f = t391;
    *(uint8_t*)0x7fff001fee4e = t392;
    *(uint8_t*)0x7fff001fee4d = t393;
    *(uint8_t*)0x7fff001fee4c = t394;
    *(uint8_t*)0x7fff001fee4b = t395;
    *(uint8_t*)0x7fff001fee4a = t396;
    *(uint8_t*)0x7fff001fee49 = t397;
    *(uint64_t*)0x7fff001fee48 = v7438;

    // 0x142038c5d: mov qword ptr [rdx + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t398;
    *(uint8_t*)0x7fff001fee76 = t399;
    *(uint8_t*)0x7fff001fee75 = t400;
    *(uint8_t*)0x7fff001fee74 = t401;
    *(uint8_t*)0x7fff001fee73 = t402;
    *(uint8_t*)0x7fff001fee72 = t403;
    *(uint8_t*)0x7fff001fee71 = t404;
    *(uint64_t*)0x7fff001fee70 = v7861;

    // 0x142038c61: mov qword ptr [rdx + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7970;

    // 0x142038c69: mov qword ptr [rdx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t405;
    *(uint8_t*)0x7fff001fee96 = t406;
    *(uint8_t*)0x7fff001fee95 = t407;
    *(uint8_t*)0x7fff001fee94 = t408;
    *(uint8_t*)0x7fff001fee93 = t409;
    *(uint8_t*)0x7fff001fee92 = t410;
    *(uint8_t*)0x7fff001fee91 = t411;
    *(uint64_t*)0x7fff001fee90 = v8366;

    // 0x142038cb6: mov qword ptr [rdx + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t412;
    *(uint8_t*)0x7fff001fef2e = t413;
    *(uint8_t*)0x7fff001fef2d = t414;
    *(uint8_t*)0x7fff001fef2c = t415;
    *(uint8_t*)0x7fff001fef2b = t416;
    *(uint8_t*)0x7fff001fef2a = t417;
    *(uint8_t*)0x7fff001fef29 = t418;
    *(uint64_t*)0x7fff001fef28 = v8482;

    // 0x142038cdc: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8512;

    // 0x142038d4c: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0xa0;
    *(uint8_t*)0x7fff001fee06 = 0xb7;
    *(uint8_t*)0x7fff001fee05 = 0xcf;
    *(uint8_t*)0x7fff001fee04 = 0xc0;
    *(uint8_t*)0x7fff001fee03 = 0x44;
    *(uint8_t*)0x7fff001fee02 = 0xfb;
    *(uint8_t*)0x7fff001fee01 = 0x35;
    *(uint64_t*)0x7fff001fee00 = v8631;

    // 0x142038d5a: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8662;

    // 0x142038df2: mov qword ptr [r9 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8864;

    // 0x142038e23: mov qword ptr [r9 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t419;
    *(uint8_t*)0x7fff001fef3e = t420;
    *(uint8_t*)0x7fff001fef3d = t421;
    *(uint8_t*)0x7fff001fef3c = t422;
    *(uint8_t*)0x7fff001fef3b = t423;
    *(uint8_t*)0x7fff001fef3a = t424;
    *(uint8_t*)0x7fff001fef39 = t425;
    *(uint64_t*)0x7fff001fef38 = v8903;

    // 0x142038e4d: mov qword ptr [r9 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t426;
    *(uint8_t*)0x7fff001fef46 = t427;
    *(uint8_t*)0x7fff001fef45 = t428;
    *(uint8_t*)0x7fff001fef44 = t429;
    *(uint8_t*)0x7fff001fef43 = t430;
    *(uint8_t*)0x7fff001fef42 = t431;
    *(uint8_t*)0x7fff001fef41 = t432;
    *(uint64_t*)0x7fff001fef40 = v8934;

    // 0x142038e77: mov qword ptr [r9 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t433;
    *(uint8_t*)0x7fff001fef66 = t434;
    *(uint8_t*)0x7fff001fef65 = t435;
    *(uint8_t*)0x7fff001fef64 = t436;
    *(uint8_t*)0x7fff001fef63 = t437;
    *(uint8_t*)0x7fff001fef62 = t438;
    *(uint8_t*)0x7fff001fef61 = t439;
    *(uint64_t*)0x7fff001fef60 = v8965;

    // 0x142038ea1: mov qword ptr [r9 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t440;
    *(uint8_t*)0x7fff001fef9e = t441;
    *(uint8_t*)0x7fff001fef9d = t442;
    *(uint8_t*)0x7fff001fef9c = t443;
    *(uint8_t*)0x7fff001fef9b = t444;
    *(uint8_t*)0x7fff001fef9a = t445;
    *(uint8_t*)0x7fff001fef99 = t446;
    *(uint64_t*)0x7fff001fef98 = v9007;

    // 0x142038edd: mov qword ptr [r9 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t447;
    *(uint8_t*)0x7fff001fefb6 = t448;
    *(uint8_t*)0x7fff001fefb5 = t449;
    *(uint8_t*)0x7fff001fefb4 = t450;
    *(uint8_t*)0x7fff001fefb3 = t451;
    *(uint8_t*)0x7fff001fefb2 = t452;
    *(uint8_t*)0x7fff001fefb1 = t453;
    *(uint64_t*)0x7fff001fefb0 = v9100;

    // 0x142038f32: mov qword ptr [r9 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9185;

    // 0x140411850: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x18;
    *(uint64_t*)0x7fff001fee38 = 0x140411855;

    // 0x14041185d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x18;
    *(uint64_t*)0x7fff001feff8 = 0x140411861;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t454;
    *(uint8_t*)0x7fff001feff6 = t455;
    *(uint8_t*)0x7fff001feff5 = t456;
    *(uint8_t*)0x7fff001feff4 = t457;
    *(uint8_t*)0x7fff001feff3 = t458;
    *(uint8_t*)0x7fff001feff2 = t459;
    *(uint8_t*)0x7fff001feff1 = t460;
    *(uint64_t*)0x7fff001feff0 = v9318;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t461;
    *(uint8_t*)0x7fff001fefee = t462;
    *(uint8_t*)0x7fff001fefed = t463;
    *(uint8_t*)0x7fff001fefec = t464;
    *(uint8_t*)0x7fff001fefeb = t465;
    *(uint8_t*)0x7fff001fefea = t466;
    *(uint8_t*)0x7fff001fefe9 = t467;
    *(uint64_t*)0x7fff001fefe8 = v9326;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t468;
    *(uint8_t*)0x7fff001fefe6 = t469;
    *(uint8_t*)0x7fff001fefe5 = t470;
    *(uint8_t*)0x7fff001fefe4 = t471;
    *(uint8_t*)0x7fff001fefe3 = t472;
    *(uint8_t*)0x7fff001fefe2 = t473;
    *(uint8_t*)0x7fff001fefe1 = t474;
    *(uint64_t*)0x7fff001fefe0 = v9358;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t475;
    *(uint8_t*)0x7fff001fefde = t476;
    *(uint8_t*)0x7fff001fefdd = t477;
    *(uint8_t*)0x7fff001fefdc = t478;
    *(uint8_t*)0x7fff001fefdb = t479;
    *(uint8_t*)0x7fff001fefda = t480;
    *(uint8_t*)0x7fff001fefd9 = t481;
    *(uint64_t*)0x7fff001fefd8 = v9356;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;
```
