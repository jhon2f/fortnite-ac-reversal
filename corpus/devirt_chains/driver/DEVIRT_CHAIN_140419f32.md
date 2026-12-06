# Devirtualized pseudocode — chain driver_140419f32

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140419f32` |
| seed | `0xa98d0444c385a4ab` |
| insns_emulated | `3882` |
| expected_insns | `3608` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a2e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1177 |
| raw mem_writes | 6447 |
| stmts after lifting | 2560 |
| constant-only writes before fold | 1336 |
| constant-only writes after fold  | 1336 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 712 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a30
```

## CSE common sub-expressions

```
    t1 = (v3373 - v3299)
    t2 = (v3375 - v3364)
    t3 = (v3402 + v3394)
    t4 = (v3299 - v3353)
    t5 = (v3412 + v3364)
    t6 = (v3428 + v3420)
    t7 = (v3430 + v3438)
    t8 = (v3498 * v3351)
    t9 = (v3491 + v3312)
   t10 = (v3511 + v2782)
   t11 = (v3523 + 0xffffffffffffff58)
   t12 = (v3531 - v3515)
   t13 = (v3547 + v3539)
   t14 = (v3549 + v3557)
   t15 = (v3569 * v3351)
   t16 = (v3515 + v3571)
   t17 = (v3575 + v3585)
   t18 = zext<?>(v3710)
   t19 = sext<?>(v3710)
   t20 = (v3702 * v3715)
   t21 = (v3767 + 0xc)
   t22 = (v3728 >> 0x21)
   t23 = zext<?>(v3784)
   t24 = (v3752 & v3797)
   t25 = (v3754 & v3797)
   t26 = (v3769 & v3797)
   t27 = zext<?>(v3845)
   t28 = (v3846 << 0x21)
   t29 = (v3854 | v3830)
   t30 = (v3881 - v3861)
   t31 = (v4392 + v3883)
   t32 = (v4516 + v4508)
   t33 = (v4528 - v4540)
   t34 = (v4488 + v4540)
   t35 = (v4566 + v4574)
   t36 = (v4601 * v3351)
   t37 = (v4607 >> 0x21)
   t38 = (v4661 & v3797)
   t39 = concat(0x0, ((v4689 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4701)
   t41 = (v4747 + v4609)
   t42 = (v4755 >> 0x3f)
   t43 = zext<?>(v4770)
   t44 = concat(extract<63:8>(v4771), extract<7:0>(v4763))
   t45 = zext<?>(v4780)
   t46 = zext<?>(v4788)
   t47 = zext<?>(v4796)
   t48 = concat(extract<63:8>(v4797), (extract<7:0>(v4763) ^ extract<7:0>(v4788)))
   t49 = concat(extract<63:8>(v4797), ((extract<7:0>(v4763) ^ extract<7:0>(v4788)) & extract<7:0>(v4763)))
   t50 = concat(extract<63:8>(v4797), (((extract<7:0>(v4763) ^ extract<7:0>(v4788)) & extract<7:0>(v4763)) ^ extract<7:0>(v4788)))
   t51 = zext<?>(v5059)
   t52 = (v5075 * v5073)
   t53 = (v5060 * v5092)
   t54 = (v4869 + v5094)
   t55 = (v5261 + v5253)
   t56 = (v5277 * v3232)
   t57 = sext<?>(v5283)
   t58 = zext<?>(v5297)
   t59 = -(v5305)
   t60 = (v5315 & v5317)
   t61 = (v5326 - v5284)
   t62 = (v5336 & v5317)
   t63 = concat(0x0, (((~(v5354) & ~(v5358)) == 1) ? 0x1 : 0x0))
   t64 = (v5328 + 0x1)
   t65 = (v5362 & v5317)
   t66 = zext<?>(v5386)
   t67 = zext<?>(v5395)
   t68 = zext<?>(v5412)
   t69 = zext<?>(v5421)
   t70 = zext<?>(v5429)
   t71 = concat(extract<63:8>(v5298), (extract<7:0>(v5297) ^ extract<7:0>(v4763)))
   t72 = concat(extract<63:8>(v4763), (extract<7:0>(v4763) ^ extract<7:0>(v5429)))
   t73 = concat(extract<63:8>(v4763), ((extract<7:0>(v4763) ^ extract<7:0>(v5429)) & (extract<7:0>(v5297) ^ extract<7:0>(v4763))))
   t74 = concat(extract<63:8>(v4763), (((extract<7:0>(v4763) ^ extract<7:0>(v5429)) & (extract<7:0>(v5297) ^ extract<7:0>(v4763))) ^ extract<7:0>(v5429)))
   t75 = zext<?>(v5466)
   t76 = (v5510 + v5502)
   t77 = (v5660 + v5668)
   t78 = (v5660 + v5982)
   t79 = (v6000 - v5672)
   t80 = (v6050 + v6002)
   t81 = (v6390 + v5660)
   t82 = (v6397 - v5672)
   t83 = (v5660 - v6413)
   t84 = (v6415 - v6431)
   t85 = (v6454 + v6446)
   t86 = (v6464 + v3173)
   t87 = (v6482 + v6413)
   t88 = (v6490 + v6431)
   t89 = (v6498 + v6510)
   t90 = (v6512 + v6506)
   t91 = (v6541 * v6543)
   t92 = zext<?>(v6613)
   t93 = (v6634 * v6543)
   t94 = (v6658 * v6652)
   t95 = (v6656 * v6543)
   t96 = (v6652 * v6539)
   t97 = (v6796 * v6543)
   t98 = (v6664 + v6792)
   t99 = (v6804 + v6808)
  t100 = (v6792 - v6826)
  t101 = (v6830 + v6798)
  t102 = (v6848 + v6808)
  t103 = (v6894 + v6545)
  t104 = (v6852 - v6826)
  t105 = (v6886 - v6826)
  t106 = (v6896 + v6826)
  t107 = (v6942 - v6958)
  t108 = (v6950 + v6958)
  t109 = (v6970 + v6980)
  t110 = (v7059 * v7061)
  t111 = (v7153 * v7019)
  t112 = (v7245 - v7255)
  t113 = (v7275 + v7259)
  t114 = zext<?>(v7320)
  t115 = zext<?>(v7329)
  t116 = (v7338 * v7330)
  t117 = (v7344 * v7330)
  t118 = (v7350 * v7352)
  t119 = (v7358 * v7340)
  t120 = (v7360 + v7354)
  t121 = (v7372 * v7340)
  t122 = (v7374 + v7346)
  t123 = (v7386 * v7388)
  t124 = (v7390 + v7378)
  t125 = (v7378 + v7388)
  t126 = (v7378 + v7298)
  t127 = (v7453 + v7461)
  t128 = (v7406 + v7475)
  t129 = (v7416 - v7475)
  t130 = (v7388 * v7352)
  t131 = zext<?>(v7516)
  t132 = zext<?>(v7524)
  t133 = (v7562 + v7432)
  t134 = (v7580 - v7471)
  t135 = (v7554 + v7604)
  t136 = zext<?>(v7640)
  t137 = (v7671 >> 0x1b)
  t138 = zext<?>(v7680)
  t139 = zext<?>(v7683)
  t140 = concat(0x0, (((~(v7700) & ~(v7704)) == 1) ? 0x1 : 0x0))
  t141 = concat(0x0, (((~(v7717) & ~(v7721)) == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v7725)
  t143 = zext<?>(v7736)
  t144 = zext<?>(v7744)
  t145 = zext<?>(v7753)
  t146 = zext<?>(v7762)
  t147 = (v7754 << 0x1b)
  t148 = (v7811 >> 0x36)
  t149 = zext<?>(v7833)
  t150 = concat(0x0, (((~(v7850) & ~(v7854)) == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v7858)
  t152 = concat(0x0, ((v7879 == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v7883)
  t154 = zext<?>(v7891)
  t155 = concat(0x0, (((~(v7908) & ~(v7912)) == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v7957)
  t157 = zext<?>(v7966)
  t158 = concat(0x0, ((v7987 == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v7991)
  t160 = zext<?>(v7999)
  t161 = zext<?>(v8007)
  t162 = zext<?>(v8018)
  t163 = zext<?>(v8027)
  t164 = zext<?>(v8036)
  t165 = (v7784 & v8045)
  t166 = (v8037 << 0x36)
  t167 = (v8047 + v8054)
  t168 = (v8061 + v7378)
  t169 = (v8085 - v7471)
  t170 = (v8101 - v7604)
  t171 = (v8119 + v7619)
  t172 = (v8273 * v8255)
  t173 = concat(extract<63:8>(v8345), (v5058 ^ 0x1))
  t174 = zext<?>(v8355)
  t175 = (v8358 * v8367)
  t176 = (v8379 - v8375)
  t177 = (v8381 + v8389)
  t178 = (v8498 * v8500)
  t179 = (v8506 + v8502)
  t180 = (v8508 * v6634)
  t181 = (v8500 * v8496)
  t182 = (v8524 + v8520)
  t183 = (v8526 - v8516)
  t184 = (v8534 + v8542)
  t185 = (v8552 + v8516)
  t186 = (v8568 + v8560)
  t187 = (v8502 - v8560)
  t188 = (v8599 - v8516)
  t189 = (v8609 - v8556)
  t190 = (v8570 + v8595)
  t191 = (v8617 - v8595)
  t192 = (v8641 + v8625)
  t193 = -(v8676)
  t194 = (v8690 - v8668)
  t195 = (v8692 - v8686)
  t196 = (v8710 + v8708)
  t197 = (v8367 - v8668)
  t198 = (v8720 - v8686)
  t199 = (v8668 + v8736)
  t200 = (v8738 + v8686)
  t201 = (v8774 + v8766)
  t202 = (v8776 + v8784)
  t203 = (v8407 | v6614)
  t204 = (v8892 * v8883)
  t205 = (v8906 * v8883)
  t206 = (v8918 + v8914)
  t207 = (v8932 - v8940)
  t208 = (v8954 + v8952)
  t209 = (v8900 + v3273)
  t210 = (v8976 + v8940)
  t211 = (v8984 + v8964)
  t212 = (v9000 + v8992)
  t213 = (v9002 + v6520)
  t214 = (v9184 * v9182)
  t215 = (v9190 >> 0x20)
  t216 = (v9199 >> 0x3c)
  t217 = (v9192 >> (zext<64>(extract<7:0>(v9201)) & 0x3f))
  t218 = (v9208 ^ v9186)
  t219 = (v9217 * v9182)
  t220 = (v9224 ^ v9178)
  t221 = (v9180 << 0x30)
  t222 = (v9235 | v9074)
  t223 = (v9249 * v9228)
  t224 = -(v9251)
  t225 = (v9267 * v9228)
  t226 = (v9273 ^ v9178)
  t227 = (v9275 ^ v9269)
  t228 = (v9289 * v9228)
  t229 = (v9295 - v9291)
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
  t314 = extract<63:56>(v3219)
  t315 = extract<55:48>(v3219)
  t316 = extract<47:40>(v3219)
  t317 = extract<39:32>(v3219)
  t318 = extract<31:24>(v3219)
  t319 = extract<23:16>(v3219)
  t320 = extract<15:8>(v3219)
  t321 = extract<63:56>(v3232)
  t322 = extract<55:48>(v3232)
  t323 = extract<47:40>(v3232)
  t324 = extract<39:32>(v3232)
  t325 = extract<31:24>(v3232)
  t326 = extract<23:16>(v3232)
  t327 = extract<15:8>(v3232)
  t328 = extract<63:56>(v3247)
  t329 = extract<55:48>(v3247)
  t330 = extract<47:40>(v3247)
  t331 = extract<39:32>(v3247)
  t332 = extract<31:24>(v3247)
  t333 = extract<23:16>(v3247)
  t334 = extract<15:8>(v3247)
  t335 = extract<63:56>(v3286)
  t336 = extract<55:48>(v3286)
  t337 = extract<47:40>(v3286)
  t338 = extract<39:32>(v3286)
  t339 = extract<31:24>(v3286)
  t340 = extract<23:16>(v3286)
  t341 = extract<15:8>(v3286)
  t342 = extract<63:56>(v3299)
  t343 = extract<55:48>(v3299)
  t344 = extract<47:40>(v3299)
  t345 = extract<39:32>(v3299)
  t346 = extract<31:24>(v3299)
  t347 = extract<23:16>(v3299)
  t348 = extract<15:8>(v3299)
  t349 = extract<63:56>(v3312)
  t350 = extract<55:48>(v3312)
  t351 = extract<47:40>(v3312)
  t352 = extract<39:32>(v3312)
  t353 = extract<31:24>(v3312)
  t354 = extract<23:16>(v3312)
  t355 = extract<15:8>(v3312)
  t356 = extract<63:56>(v3338)
  t357 = extract<55:48>(v3338)
  t358 = extract<47:40>(v3338)
  t359 = extract<39:32>(v3338)
  t360 = extract<31:24>(v3338)
  t361 = extract<23:16>(v3338)
  t362 = extract<15:8>(v3338)
  t363 = extract<63:56>(v3375)
  t364 = extract<55:48>(v3375)
  t365 = extract<47:40>(v3375)
  t366 = extract<39:32>(v3375)
  t367 = extract<31:24>(v3375)
  t368 = extract<23:16>(v3375)
  t369 = extract<15:8>(v3375)
  t370 = extract<63:56>(v3351)
  t371 = extract<55:48>(v3351)
  t372 = extract<47:40>(v3351)
  t373 = extract<39:32>(v3351)
  t374 = extract<31:24>(v3351)
  t375 = extract<23:16>(v3351)
  t376 = extract<15:8>(v3351)
  t377 = (extract<31:0>(v3286) * 0x1bf68aa3)
  t378 = extract<63:56>(v3715)
  t379 = extract<55:48>(v3715)
  t380 = extract<47:40>(v3715)
  t381 = extract<39:32>(v3715)
  t382 = extract<31:24>(v3710)
  t383 = extract<23:16>(v3710)
  t384 = extract<15:8>(v3710)
  t385 = extract<31:0>(v3777)
  t386 = (v3830 - 0xc)
  t387 = (v3784 + zext<?>(v3839))
  t388 = extract<63:56>(v4609)
  t389 = extract<55:48>(v4609)
  t390 = extract<47:40>(v4609)
  t391 = extract<39:32>(v4609)
  t392 = extract<31:24>(v4609)
  t393 = extract<23:16>(v4609)
  t394 = extract<15:8>(v4609)
  t395 = (v4669 - v4639)
  t396 = ((extract<31:0>(v4691) + extract<31:0>(v4611)) + zext<?>(v4695))
  t397 = extract<31:0>(v4763)
  t398 = (v4701 >> 0x1e)
  t399 = (v4780 & 0x1)
  t400 = (((extract<7:0>(v4763) ^ extract<7:0>(v4788)) & extract<7:0>(v4763)) ^ extract<7:0>(v4788))
  t401 = zext<?>(v5058)
  t402 = extract<63:56>(v5060)
  t403 = extract<55:48>(v5060)
  t404 = extract<47:40>(v5060)
  t405 = extract<39:32>(v5060)
  t406 = extract<31:24>(v5059)
  t407 = extract<23:16>(v5059)
  t408 = extract<15:8>(v5059)
  t409 = extract<63:56>(v5077)
  t410 = extract<55:48>(v5077)
  t411 = extract<47:40>(v5077)
  t412 = extract<39:32>(v5077)
  t413 = extract<31:24>(v5077)
  t414 = extract<23:16>(v5077)
  t415 = extract<15:8>(v5077)
  t416 = extract<31:0>(v5279)
  t417 = extract<63:56>(v5284)
  t418 = extract<55:48>(v5284)
  t419 = extract<47:40>(v5284)
  t420 = extract<39:32>(v5284)
  t421 = extract<31:24>(v5279)
  t422 = extract<23:16>(v5279)
  t423 = extract<15:8>(v5279)
  t424 = (extract<31:0>(v5279) >> 0x1f)
  t425 = (v5319 - v5338)
  t426 = (v5307 - 0x1)
  t427 = ((v5297 + 0xffffffff) + zext<?>(v5378))
  t428 = (v5386 + extract<31:0>(v4611))
  t429 = (v5369 - v5338)
  t430 = ((v5395 + extract<31:0>(v5360)) + zext<?>(v5406))
  t431 = (v5412 >> 0x1e)
  t432 = (v5421 & 0x1)
  t433 = (((extract<7:0>(v4763) ^ extract<7:0>(v5429)) & (extract<7:0>(v5297) ^ extract<7:0>(v4763))) ^ extract<7:0>(v5429))
  t434 = zext<?>(v5465)
  t435 = extract<63:56>(v6520)
  t436 = extract<55:48>(v6520)
  t437 = extract<47:40>(v6520)
  t438 = extract<39:32>(v6520)
  t439 = extract<31:24>(v6520)
  t440 = extract<23:16>(v6520)
  t441 = extract<15:8>(v6520)
  t442 = (0x1 & v5059)
  t443 = extract<63:56>(v6614)
  t444 = extract<55:48>(v6614)
  t445 = extract<47:40>(v6614)
  t446 = extract<39:32>(v6614)
  t447 = extract<31:24>(v6613)
  t448 = extract<23:16>(v6613)
  t449 = extract<15:8>(v6613)
  t450 = extract<63:56>(v6634)
  t451 = extract<55:48>(v6634)
  t452 = extract<47:40>(v6634)
  t453 = extract<39:32>(v6634)
  t454 = extract<63:56>(v6984)
  t455 = extract<55:48>(v6984)
  t456 = extract<47:40>(v6984)
  t457 = extract<39:32>(v6984)
  t458 = extract<31:24>(v6984)
  t459 = extract<23:16>(v6984)
  t460 = extract<15:8>(v6984)
  t461 = (0x61075d43 + v3710)
  t462 = (v7320 + 0x801b2866)
  t463 = extract<63:56>(v7378)
  t464 = extract<55:48>(v7378)
  t465 = extract<47:40>(v7378)
  t466 = extract<39:32>(v7378)
  t467 = extract<31:24>(v7378)
  t468 = extract<23:16>(v7378)
  t469 = extract<15:8>(v7378)
  t470 = extract<31:0>(v7514)
  t471 = extract<63:56>(v7604)
  t472 = extract<55:48>(v7604)
  t473 = extract<47:40>(v7604)
  t474 = extract<39:32>(v7604)
  t475 = extract<31:24>(v7604)
  t476 = extract<23:16>(v7604)
  t477 = extract<15:8>(v7604)
  t478 = (v7524 & 0x7ffffff)
  t479 = extract<31:0>(v7673)
  t480 = -(v7640)
  t481 = (v7680 + extract<31:0>(v7706))
  t482 = (v7725 & 0x7ffffff)
  t483 = (v7725 - v7683)
  t484 = (v7744 - extract<31:0>(v7723))
  t485 = (0x7ffffff & v7753)
  t486 = extract<31:24>(v7762)
  t487 = extract<23:16>(v7762)
  t488 = extract<15:8>(v7762)
  t489 = extract<63:56>(v7813)
  t490 = extract<55:48>(v7813)
  t491 = extract<47:40>(v7813)
  t492 = extract<39:32>(v7813)
  t493 = extract<31:24>(v7813)
  t494 = extract<23:16>(v7813)
  t495 = extract<15:8>(v7813)
  t496 = extract<31:0>(v7813)
  t497 = -(v7736)
  t498 = (extract<31:0>(v7673) + extract<31:0>(v7706))
  t499 = (v7858 & 0x7ffffff)
  t500 = (extract<31:0>(v7881) & extract<31:0>(v7706))
  t501 = (v7883 | extract<31:0>(v7856))
  t502 = (v7762 - v7736)
  t503 = extract<63:56>(v7916)
  t504 = extract<55:48>(v7916)
  t505 = extract<47:40>(v7916)
  t506 = extract<39:32>(v7916)
  t507 = extract<31:24>(v7916)
  t508 = extract<23:16>(v7916)
  t509 = extract<15:8>(v7916)
  t510 = extract<63:56>(v7929)
  t511 = extract<55:48>(v7929)
  t512 = extract<47:40>(v7929)
  t513 = extract<39:32>(v7929)
  t514 = extract<31:24>(v7929)
  t515 = extract<23:16>(v7929)
  t516 = extract<15:8>(v7929)
  t517 = extract<63:56>(v7279)
  t518 = extract<55:48>(v7279)
  t519 = extract<47:40>(v7279)
  t520 = extract<39:32>(v7279)
  t521 = extract<31:24>(v7279)
  t522 = extract<23:16>(v7279)
  t523 = extract<15:8>(v7279)
  t524 = (v7683 + extract<31:0>(v7723))
  t525 = -(v7957)
  t526 = (v7966 & 0x7ffffff)
  t527 = (extract<31:0>(v7989) & extract<31:0>(v7723))
  t528 = (v7991 | extract<31:0>(v7955))
  t529 = (v7999 + v7833)
  t530 = (v8018 + v7891)
  t531 = (v8027 - v8007)
  t532 = extract<63:56>(v8123)
  t533 = extract<55:48>(v8123)
  t534 = extract<47:40>(v8123)
  t535 = extract<39:32>(v8123)
  t536 = extract<31:24>(v8123)
  t537 = extract<23:16>(v8123)
  t538 = extract<15:8>(v8123)
  t539 = extract<63:56>(v8199)
  t540 = extract<55:48>(v8199)
  t541 = extract<47:40>(v8199)
  t542 = extract<39:32>(v8199)
  t543 = extract<31:24>(v8199)
  t544 = extract<23:16>(v8199)
  t545 = extract<15:8>(v8199)
  t546 = extract<63:56>(v8230)
  t547 = extract<55:48>(v8230)
  t548 = extract<47:40>(v8230)
  t549 = extract<39:32>(v8230)
  t550 = extract<31:24>(v8230)
  t551 = extract<23:16>(v8230)
  t552 = extract<15:8>(v8230)
  t553 = (v5058 ^ 0x1)
  t554 = zext<?>(v8354)
  t555 = extract<63:56>(v8647)
  t556 = extract<55:48>(v8647)
  t557 = extract<47:40>(v8647)
  t558 = extract<39:32>(v8647)
  t559 = extract<31:24>(v8647)
  t560 = extract<23:16>(v8647)
  t561 = extract<15:8>(v8647)
  t562 = extract<63:56>(v8788)
  t563 = extract<55:48>(v8788)
  t564 = extract<47:40>(v8788)
  t565 = extract<39:32>(v8788)
  t566 = extract<31:24>(v8788)
  t567 = extract<23:16>(v8788)
  t568 = extract<15:8>(v8788)
  t569 = extract<63:56>(v9056)
  t570 = extract<55:48>(v9056)
  t571 = extract<47:40>(v9056)
  t572 = extract<39:32>(v9056)
  t573 = extract<31:24>(v9056)
  t574 = extract<23:16>(v9056)
  t575 = extract<15:8>(v9056)
  t576 = extract<63:56>(v9064)
  t577 = extract<55:48>(v9064)
  t578 = extract<47:40>(v9064)
  t579 = extract<39:32>(v9064)
  t580 = extract<31:24>(v9064)
  t581 = extract<23:16>(v9064)
  t582 = extract<15:8>(v9064)
  t583 = extract<63:56>(v9096)
  t584 = extract<55:48>(v9096)
  t585 = extract<47:40>(v9096)
  t586 = extract<39:32>(v9096)
  t587 = extract<31:24>(v9096)
  t588 = extract<23:16>(v9096)
  t589 = extract<15:8>(v9096)
  t590 = extract<63:56>(v9094)
  t591 = extract<55:48>(v9094)
  t592 = extract<47:40>(v9094)
  t593 = extract<39:32>(v9094)
  t594 = extract<31:24>(v9094)
  t595 = extract<23:16>(v9094)
  t596 = extract<15:8>(v9094)
  t597 = extract<7:0>(v9242)
  t598 = (0x2 * extract<7:0>(v9242))
  t599 = (0x3 * extract<7:0>(v9242))
  t600 = (0x4 * extract<7:0>(v9242))
  t601 = (0x5 * extract<7:0>(v9242))
  t602 = (0x6 * extract<7:0>(v9242))
  t603 = (0x7 * extract<7:0>(v9242))
  t604 = (0x8 * extract<7:0>(v9242))
  t605 = (0x9 * extract<7:0>(v9242))
  t606 = (0xa * extract<7:0>(v9242))
  t607 = (0xb * extract<7:0>(v9242))
  t608 = (0xc * extract<7:0>(v9242))
  t609 = (0xd * extract<7:0>(v9242))
  t610 = (0xe * extract<7:0>(v9242))
  t611 = (0xf * extract<7:0>(v9242))
  t612 = (0x10 * extract<7:0>(v9242))
  t613 = (0x11 * extract<7:0>(v9242))
  t614 = (0x12 * extract<7:0>(v9242))
  t615 = (0x13 * extract<7:0>(v9242))
  t616 = (0x14 * extract<7:0>(v9242))
  t617 = (0x15 * extract<7:0>(v9242))
  t618 = (0x16 * extract<7:0>(v9242))
  t619 = (0x17 * extract<7:0>(v9242))
  t620 = (0x18 * extract<7:0>(v9242))
  t621 = (0x19 * extract<7:0>(v9242))
  t622 = (0x1a * extract<7:0>(v9242))
  t623 = (0x1b * extract<7:0>(v9242))
  t624 = (0x1c * extract<7:0>(v9242))
  t625 = (0x1d * extract<7:0>(v9242))
  t626 = (0x1e * extract<7:0>(v9242))
  t627 = (0x1f * extract<7:0>(v9242))
  t628 = (0x20 * extract<7:0>(v9242))
  t629 = (0x21 * extract<7:0>(v9242))
  t630 = (0x22 * extract<7:0>(v9242))
  t631 = (0x23 * extract<7:0>(v9242))
  t632 = (0x24 * extract<7:0>(v9242))
  t633 = (0x25 * extract<7:0>(v9242))
  t634 = (0x26 * extract<7:0>(v9242))
  t635 = (0x27 * extract<7:0>(v9242))
  t636 = (0x28 * extract<7:0>(v9242))
  t637 = (0x29 * extract<7:0>(v9242))
  t638 = (0x2a * extract<7:0>(v9242))
  t639 = (0x2b * extract<7:0>(v9242))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14195319b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141203860: mov rbp, rsp
    rbp = v2770;

    // 0x14120386a: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x141203872: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1412038a5: mov r14, rcx
    r14 = v2843;

    // 0x1412038b0: mov rax, rbx
    rax = v2792;

    // 0x1412038bd: mov rdi, rbx
    rdi = v2792;

    // 0x1412038c0: xor rdi, rsi
    rdi = v2862;

    // 0x1412038c7: mov rcx, rdi
    rcx = v2873;

    // 0x1412038ce: mov rdx, rdi
    rdx = v2873;

    // 0x1412038ec: mov rsi, rbx
    rsi = v2792;

    // 0x1412038ef: xor rsi, r8
    rsi = v2921;

    // 0x1412038f6: mov rcx, rsi
    rcx = v2932;

    // 0x1412038fd: mov rdi, rsi
    rdi = v2932;

    // 0x141203928: mov rsi, rbx
    rsi = v2792;

    // 0x14120392b: xor rsi, rdx
    rsi = v2988;

    // 0x141203932: mov rcx, rsi
    rcx = v2999;

    // 0x141203939: mov r9, rsi
    r9 = v2999;

    // 0x141203965: mov rdx, rsi
    rdx = v3035;

    // 0x141203968: sub rdx, rbx
    rdx = v3068;

    // 0x14120396d: or rcx, r8
    rcx = v2981;

    // 0x14120397e: mov r9, rbx
    r9 = v2792;

    // 0x141203981: xor r9, r8
    r9 = v3094;

    // 0x141203988: mov rcx, r9
    rcx = v3105;

    // 0x14120398f: mov r10, r9
    r10 = v3105;

    // 0x1412039bd: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1412039c8: imul rdx, r8
    rdx = v3070;

    // 0x1412039cf: imul rdx, r14
    rdx = v3190;

    // 0x1412039e2: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1412039ee: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1412039fc: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141203a08: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141203a14: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141203a23: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141203a2f: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141203a3e: mov r15, qword ptr [r12 + 0x100]
    r15 = v2055;

    // 0x141203a5c: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x141203a68: mov r14, qword ptr [r12 + 0x170]
    r14 = v2049;

    // 0x141203a8c: mov rdx, r10
    rdx = v3371;

    // 0x141203a8f: sub rdx, rax
    rdx = t1;

    // 0x141203a96: sub rdx, rcx
    rdx = t2;

    // 0x141203aa3: add rsi, rdx
    rsi = t3;

    // 0x141203aa6: sub rax, r9
    rax = t4;

    // 0x141203aa9: add rax, rcx
    rax = t5;

    // 0x141203ab6: add rcx, rax
    rcx = t6;

    // 0x141203ab9: imul rsi, r8
    rsi = v3404;

    // 0x141203abd: add rcx, rsi
    rcx = t7;

    // 0x141203ac0: mov rdx, rdi
    rdx = v3273;

    // 0x141203ac6: mov rdi, r10
    rdi = v3371;

    // 0x141203b04: imul r10, r14
    r10 = t8;

    // 0x141203b08: add rsi, r15
    rsi = t9;

    // 0x141203b0b: add r10, rbp
    r10 = t10;

    // 0x141203b0e: add r10, -0xa8
    r10 = t11;

    // 0x141203b15: sub r10, rsi
    r10 = t12;

    // 0x141203b22: add r15, r10
    r15 = t13;

    // 0x141203b25: imul r9, r8
    r9 = v3481;

    // 0x141203b29: add r15, r9
    r15 = t14;

    // 0x141203b36: imul r9, r14
    r9 = t15;

    // 0x141203b3a: add rsi, r9
    rsi = t16;

    // 0x141203b3d: mov r10, qword ptr [rbp - 0x20]
    r10 = v2843;

    // 0x141203b41: imul r15, r10
    r15 = v3561;

    // 0x141203b45: add rsi, r15
    rsi = t17;

    // 0x141203b48: imul rcx, r10
    rcx = v3442;

    // 0x141203b82: mov rdx, rdi
    rdx = v3460;

    // 0x141203b85: sub rdx, r14
    rdx = v3647;

    // 0x141203b8c: imul rcx, r8
    rcx = v3639;

    // 0x141203bb1: imul edx, dword ptr [rbp - 0x58], 0x1bf68aa3
    rdx = t18;

    // 0x141203bb8: movsxd rax, edx
    rax = t19;

    // 0x141203bbf: imul rsi, rax
    rsi = t20;

    // 0x141203bc7: mov rdx, rbx
    rdx = v2792;

    // 0x141203bce: mov r9, rsi
    r9 = v3728;

    // 0x141203bd1: lea r15, [rsi + rbx]
    r15 = v3728;

    // 0x141203bdc: lea r12, [rsi + rbx]
    r12 = v3728;

    // 0x141203be0: add r12, 0xc
    r12 = t21;

    // 0x141203be4: shr rsi, 0x21
    rsi = t22;

    // 0x141203be8: add esi, edx
    rsi = t23;

    // 0x141203bea: imul rcx, r10
    rcx = v3683;

    // 0x141203bf8: and r9, rbx
    r9 = t24;

    // 0x141203bfb: and r15, rbx
    r15 = t25;

    // 0x141203c08: and r12, rbx
    r12 = t26;

    // 0x141203c0f: adc r10d, esi
    r10 = t27;

    // 0x141203c12: shl r10, 0x21
    r10 = t28;

    // 0x141203c16: or r10, r12
    r10 = t29;

    // 0x141203c24: mov r9, rdi
    r9 = v3460;

    // 0x141203c27: sub r9, r10
    r9 = t30;

    // 0x141203c2a: mov rcx, rax
    rcx = v3868;

    // 0x141203c30: mov rsi, r13
    rsi = v3245;

    // 0x141203c39: mov r12, rax
    r12 = v3868;

    // 0x141203c6b: mov r12, rax
    r12 = v3995;

    // 0x141203c75: mov rcx, r12
    rcx = v4013;

    // 0x141203c7c: mov rdx, r12
    rdx = v4013;

    // 0x141203c83: shr rdx, cl
    rdx = v4028;

    // 0x141203c93: mov r15, rax
    r15 = v3995;

    // 0x141203c9d: mov rcx, r15
    rcx = v4060;

    // 0x141203ca4: mov rdi, r15
    rdi = v4060;

    // 0x141203cdf: mov r15, rax
    r15 = v3995;

    // 0x141203ce9: mov rcx, r15
    rcx = v4151;

    // 0x141203cf0: mov r12, r15
    r12 = v4151;

    // 0x141203d32: mov rdi, rax
    rdi = v3995;

    // 0x141203d3c: mov rcx, rdi
    rcx = v4254;

    // 0x141203d43: mov r15, rdi
    r15 = v4254;

    // 0x141203d7b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3260;

    // 0x141203da6: mov rdi, r14
    rdi = v4340;

    // 0x141203dad: imul rcx, r8
    rcx = v4378;

    // 0x141203db1: add rcx, r9
    rcx = t31;

    // 0x141203db4: add r10, rdi
    r10 = v3861;

    // 0x141203db7: sub rcx, rdi
    rcx = v4396;

    // 0x141203dce: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3618;

    // 0x141203dd2: sub rdi, rsi
    rdi = v4429;

    // 0x141203de2: mov r8, qword ptr [rbp - 0x20]
    r8 = v2843;

    // 0x141203de6: imul rcx, r8
    rcx = v4412;

    // 0x141203dea: imul r9, r8
    r9 = v4449;

    // 0x141203dee: add r9, rsi
    r9 = v4463;

    // 0x141203e13: mov r9, qword ptr [rbp - 0x10]
    r9 = v3375;

    // 0x141203e17: add r9, rdi
    r9 = t32;

    // 0x141203e25: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3299;

    // 0x141203e2c: sub rdi, rsi
    rdi = t33;

    // 0x141203e2f: sub rdi, r9
    rdi = v4542;

    // 0x141203e32: add rcx, rsi
    rcx = t34;

    // 0x141203e35: add rcx, r9
    rcx = v4558;

    // 0x141203e38: imul rdi, r8
    rdi = v4550;

    // 0x141203e3c: add rcx, rdi
    rcx = t35;

    // 0x141203e5e: imul rcx, qword ptr [rbp - 0x100]
    rcx = t36;

    // 0x141203e66: mov r13, rcx
    r13 = v4603;

    // 0x141203e69: mov rsi, rcx
    rsi = v4603;

    // 0x141203e6c: shr r13, 0x21
    r13 = t37;

    // 0x141203e75: mov r8, rdi
    r8 = v4588;

    // 0x141203e7b: mov r9, r8
    r9 = v4629;

    // 0x141203e7e: mov r15, rbx
    r15 = v3797;

    // 0x141203e84: mov r10, rsi
    r10 = v4609;

    // 0x141203e8e: sub r10, rdi
    r10 = v4648;

    // 0x141203e91: and r10, rbx
    r10 = t38;

    // 0x141203e99: sete bl
    rbx = t39;

    // 0x141203e9f: adc ebx, r13d
    rbx = t40;

    // 0x141203ead: add r9d, ebx
    r9 = t40;

    // 0x141203eca: add r8, rsi
    r8 = t41;

    // 0x141203ecd: shr r8, 0x3f
    r8 = t42;

    // 0x141203ed1: mov r10d, r8d
    r10 = t43;

    // 0x141203ed4: xor r10b, cl
    r10 = t44;

    // 0x141203ed7: shr r9d, 0x1e
    r9 = t45;

    // 0x141203edb: and r9d, 1
    r9 = t46;

    // 0x141203edf: mov ebx, r8d
    rbx = t47;

    // 0x141203ee2: xor bl, r9b
    rbx = t48;

    // 0x141203ee5: and bl, r10b
    rbx = t49;

    // 0x141203ee8: xor bl, r9b
    rbx = t50;

    // 0x141203efc: mov rcx, rax
    rcx = v4829;

    // 0x141203f03: mov rsi, rax
    rsi = v4829;

    // 0x141203f28: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2792;

    // 0x141203f2c: mov rdx, rdi
    rdx = v4889;

    // 0x141203f2f: xor rdx, rax
    rdx = v4887;

    // 0x141203f36: mov rcx, rdx
    rcx = v4900;

    // 0x141203f3d: mov r9, rdx
    r9 = v4900;

    // 0x141203f54: mov r15, rdi
    r15 = v4889;

    // 0x141203f57: xor r15, rdx
    r15 = v4936;

    // 0x141203f5e: mov rcx, r15
    rcx = v4947;

    // 0x141203f65: mov r10, r15
    r10 = v4947;

    // 0x141203f87: mov rdx, rdi
    rdx = v4889;

    // 0x141203f8a: xor rdx, rax
    rdx = v4998;

    // 0x141203f91: mov rcx, rdx
    rcx = v5009;

    // 0x141203f98: mov r12, rdx
    r12 = v5009;

    // 0x141203fb6: movzx r11d, bl
    r11 = t51;

    // 0x141203fcb: mov rcx, r11
    rcx = v5060;

    // 0x141203fce: imul rcx, rax
    rcx = t52;

    // 0x141203fe0: imul r11, rax
    r11 = t53;

    // 0x14120400a: mov r10, rdi
    r10 = v4889;

    // 0x14120400d: xor r10, rdx
    r10 = v5134;

    // 0x141204014: mov rcx, r10
    rcx = v5145;

    // 0x14120401b: mov r12, r10
    r12 = v5145;

    // 0x141204058: add rsi, r11
    rsi = t54;

    // 0x141204065: add rcx, rsi
    rcx = t55;

    // 0x14120406c: mov rdi, rcx
    rdi = v5271;

    // 0x141204079: imul r9, qword ptr [rbp - 0x48]
    r9 = t56;

    // 0x14120407e: movsxd rax, r9d
    rax = t57;

    // 0x141204088: shr r9d, 0x1f
    r9 = t58;

    // 0x14120408c: mov rdx, rax
    rdx = v5284;

    // 0x14120408f: neg rdx
    rdx = t59;

    // 0x141204092: mov r15, rdx
    r15 = v5307;

    // 0x14120409f: and r15, r10
    r15 = t60;

    // 0x1412040a2: mov r12, qword ptr [rbp - 0xd8]
    r12 = v4609;

    // 0x1412040a9: sub r12, rax
    r12 = t61;

    // 0x1412040ac: mov rax, r12
    rax = v5328;

    // 0x1412040af: and rax, r10
    rax = t62;

    // 0x1412040b7: seta cl
    rcx = t63;

    // 0x1412040ba: inc r12
    r12 = t64;

    // 0x1412040bd: and r12, r10
    r12 = t65;

    // 0x1412040c4: mov edx, r9d
    rdx = t58;

    // 0x1412040c7: adc edx, -1
    rdx = t66;

    // 0x1412040ca: add edx, r13d
    rdx = t67;

    // 0x1412040d0: adc edx, ecx
    rdx = t68;

    // 0x1412040d2: shr edx, 0x1e
    rdx = t69;

    // 0x1412040d5: and edx, 1
    rdx = t70;

    // 0x1412040d8: xor r9b, r8b
    r9 = t71;

    // 0x1412040db: xor r8b, dl
    r8 = t72;

    // 0x1412040de: and r8b, r9b
    r8 = t73;

    // 0x1412040e1: xor r8b, dl
    r8 = t74;

    // 0x1412040e4: movzx eax, r8b
    rax = t75;

    // 0x1412040eb: mov r14, rax
    r14 = v5469;

    // 0x1412040f2: mov rax, rdi
    rax = v5275;

    // 0x1412040fc: sub rsi, rdi
    rsi = v5253;

    // 0x141204109: add rbx, rsi
    rbx = t76;

    // 0x141204116: mov r10, qword ptr [rbp - 0x40]
    r10 = v3603;

    // 0x14120411a: mov rsi, r10
    rsi = v5522;

    // 0x14120411d: xor rsi, rdx
    rsi = v5520;

    // 0x141204124: mov rcx, rsi
    rcx = v5533;

    // 0x14120412b: mov r8, rsi
    r8 = v5533;

    // 0x141204142: mov r9, r10
    r9 = v5522;

    // 0x141204145: mov r15, r10
    r15 = v5522;

    // 0x141204148: xor r9, rsi
    r9 = v5569;

    // 0x14120414f: mov rcx, r9
    rcx = v5582;

    // 0x141204156: mov rdi, r9
    rdi = v5582;

    // 0x14120416f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2794;

    // 0x141204173: mov r13, qword ptr [rbp - 0x20]
    r13 = v2843;

    // 0x141204181: sub r11, rax
    r11 = v5094;

    // 0x141204184: sub r11, rbx
    r11 = v5652;

    // 0x141204191: lea rdx, [r11 + rcx]
    rdx = t77;

    // 0x141204195: imul rdx, rsi
    rdx = v5670;

    // 0x1412041bf: mov r8, r10
    r8 = v5522;

    // 0x1412041c2: xor r8, rsi
    r8 = v5712;

    // 0x1412041c9: mov rcx, r8
    rcx = v5723;

    // 0x1412041d0: mov r14, r8
    r14 = v5723;

    // 0x14120420f: mov r9, r10
    r9 = v5522;

    // 0x141204212: xor r9, r8
    r9 = v5808;

    // 0x141204219: mov rcx, r9
    rcx = v5819;

    // 0x141204220: mov r14, r9
    r14 = v5819;

    // 0x141204273: mov rax, r15
    rax = v5573;

    // 0x141204276: mov r8, r15
    r8 = v5573;

    // 0x141204279: xor r8, rsi
    r8 = v5929;

    // 0x141204280: mov rcx, r8
    rcx = v5942;

    // 0x141204287: mov r9, r8
    r9 = v5942;

    // 0x1412042a2: lea rsi, [r11 + r9]
    rsi = t78;

    // 0x1412042a6: sub rsi, rdx
    rsi = t79;

    // 0x1412042b3: mov r9, r15
    r9 = v5573;

    // 0x1412042b6: xor r9, r8
    r9 = v6010;

    // 0x1412042bd: mov rcx, r9
    rcx = v6021;

    // 0x1412042c4: mov r15, r9
    r15 = v6021;

    // 0x1412042d8: add rdi, rsi
    rdi = t80;

    // 0x1412042e2: mov rsi, rax
    rsi = v5931;

    // 0x1412042ef: xor rsi, r9
    rsi = v6073;

    // 0x1412042f6: mov rcx, rsi
    rcx = v6082;

    // 0x1412042fd: mov r8, rsi
    r8 = v6082;

    // 0x141204328: mov r14, rax
    r14 = v5931;

    // 0x14120432b: xor r14, rsi
    r14 = v6138;

    // 0x141204332: mov rcx, r14
    rcx = v6149;

    // 0x141204339: mov r15, r14
    r15 = v6149;

    // 0x141204357: mov r14, rax
    r14 = v5931;

    // 0x14120435a: xor r14, rsi
    r14 = v6196;

    // 0x141204361: mov rcx, r14
    rcx = v6207;

    // 0x141204368: mov r12, r14
    r12 = v6207;

    // 0x14120437f: or rcx, r9
    rcx = v6131;

    // 0x1412043a4: or rsi, rcx
    rsi = v6245;

    // 0x1412043b7: mov rax, qword ptr [rbp - 0x50]
    rax = v3166;

    // 0x1412043cc: mov r12, qword ptr [rbp - 0x38]
    r12 = v2792;

    // 0x1412043d0: mov r8, r12
    r8 = v6339;

    // 0x1412043d3: xor r8, rsi
    r8 = v6337;

    // 0x1412043da: mov rcx, r8
    rcx = v6350;

    // 0x1412043e1: mov r9, r8
    r9 = v6350;

    // 0x1412043f6: add r9, r11
    r9 = t81;

    // 0x1412043f9: sub r9, rdx
    r9 = t82;

    // 0x1412043fc: lea rcx, [rdx + rdi]
    rcx = v5672;

    // 0x141204400: sub r9, rdi
    r9 = v6405;

    // 0x141204403: sub r11, rcx
    r11 = t83;

    // 0x141204406: imul r11, r10
    r11 = v6423;

    // 0x141204411: sub r9, r11
    r9 = t84;

    // 0x14120441e: add rdx, r9
    rdx = t85;

    // 0x141204421: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5077;

    // 0x141204425: add rsi, qword ptr [rbp - 0xa0]
    rsi = t86;

    // 0x14120442c: add rsi, qword ptr [rbp - 0x108]
    rsi = v6466;

    // 0x141204433: add rsi, rbx
    rsi = v6474;

    // 0x141204436: add rsi, rcx
    rsi = t87;

    // 0x141204439: add rsi, r11
    rsi = t88;

    // 0x14120443c: imul rdx, rax
    rdx = v6456;

    // 0x14120444a: add rsi, rax
    rsi = t89;

    // 0x14120444d: add rsi, rdx
    rsi = t90;

    // 0x141204462: mov r11, qword ptr [rbp - 0x148]
    r11 = v3219;

    // 0x141204469: imul rax, r11
    rax = t91;

    // 0x14120447a: mov rsi, qword ptr [rbp - 0x118]
    rsi = v5121;

    // 0x141204483: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4127;

    // 0x14120448a: or rdx, rsi
    rdx = v6575;

    // 0x141204494: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4325;

    // 0x1412044a3: mov r14, qword ptr [rbp - 0x88]
    r14 = v5060;

    // 0x1412044aa: and esi, r14d
    rsi = t92;

    // 0x1412044b1: mov rdx, rsi
    rdx = v6614;

    // 0x1412044b4: or rdx, qword ptr [rbp - 0x28]
    rdx = v6632;

    // 0x1412044bc: imul rdx, r11
    rdx = t93;

    // 0x1412044ce: imul r13, rdx
    r13 = t94;

    // 0x1412044d2: imul rsi, r11
    rsi = t95;

    // 0x1412044e2: mov r8, r12
    r8 = v6339;

    // 0x1412044e5: mov r15, r12
    r15 = v6339;

    // 0x1412044f7: mov r9, r8
    r9 = v6707;

    // 0x1412044fe: or rdi, r9
    rdi = v6672;

    // 0x14120452a: or rdi, r9
    rdi = v6778;

    // 0x14120452d: imul rdx, rcx
    rdx = t96;

    // 0x14120453b: imul rcx, r11
    rcx = t97;

    // 0x14120454d: add rsi, rdx
    rsi = t98;

    // 0x141204550: add r8, rsi
    r8 = t99;

    // 0x141204553: mov r15, qword ptr [rbp - 0x90]
    r15 = v5634;

    // 0x14120455a: imul r8, r15
    r8 = v6816;

    // 0x14120455e: sub rdx, r8
    rdx = t100;

    // 0x141204561: add rdx, rcx
    rdx = t101;

    // 0x141204572: add r9, rsi
    r9 = t102;

    // 0x141204575: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2794;

    // 0x14120457f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3618;

    // 0x141204586: add rdi, rsi
    rdi = v6808;

    // 0x141204589: mov rcx, r13
    rcx = v6660;

    // 0x14120458c: add rcx, rax
    rcx = t103;

    // 0x14120458f: sub r9, r8
    r9 = t104;

    // 0x141204592: sub rdi, r8
    rdi = t105;

    // 0x141204595: add rcx, r8
    rcx = t106;

    // 0x141204598: mov r13, qword ptr [rbp - 0x80]
    r13 = v5911;

    // 0x1412045a0: sub r9, rdx
    r9 = v6904;

    // 0x1412045a3: sub rdi, rdx
    rdi = v6912;

    // 0x1412045a6: add rcx, rdx
    rcx = v6920;

    // 0x1412045a9: imul r9, r10
    r9 = v6934;

    // 0x1412045ad: sub rdi, r9
    rdi = t107;

    // 0x1412045b0: add rcx, r9
    rcx = t108;

    // 0x1412045b3: mov r11, qword ptr [rbp - 0x50]
    r11 = v6319;

    // 0x1412045b7: imul rdi, r11
    rdi = v6962;

    // 0x1412045bb: add rcx, rdi
    rcx = t109;

    // 0x1412045c8: mov rcx, r14
    rcx = v6611;

    // 0x1412045dd: mov rdi, rax
    rdi = v7003;

    // 0x1412045fc: add rax, rdi
    rax = v7021;

    // 0x14120460d: add rbx, rdx
    rbx = v7013;

    // 0x141204629: mov r10, qword ptr [rbp - 0x48]
    r10 = v3232;

    // 0x14120462d: imul rdi, r10
    rdi = t110;

    // 0x141204631: add rdi, rbx
    rdi = v7063;

    // 0x141204634: mov r12, qword ptr [rbp - 0xb8]
    r12 = v5235;

    // 0x14120463f: add rax, rdi
    rax = v7077;

    // 0x141204642: lea rdx, [rbx + r10]
    rdx = v7061;

    // 0x141204646: sub rdx, rdi
    rdx = v7089;

    // 0x141204649: mov r8, rdx
    r8 = v7091;

    // 0x14120464c: mov r14, qword ptr [rbp - 0x28]
    r14 = v5469;

    // 0x141204654: add rcx, rbx
    rcx = v7045;

    // 0x141204657: sub rcx, rdi
    rcx = v7107;

    // 0x14120465a: sub rcx, r8
    rcx = v7115;

    // 0x141204665: add rax, r9
    rax = v7135;

    // 0x141204668: sub rdx, r9
    rdx = v7091;

    // 0x14120466b: mov r9, r10
    r9 = v7061;

    // 0x14120466e: imul r9, rsi
    r9 = t111;

    // 0x141204672: add r9, rbx
    r9 = v7155;

    // 0x141204675: mov rsi, r9
    rsi = v7159;

    // 0x141204678: add rbx, qword ptr [rbp - 0x78]
    rbx = v3247;

    // 0x14120467c: sub rsi, rdi
    rsi = v7167;

    // 0x14120467f: sub rbx, rdi
    rbx = v7169;

    // 0x141204682: sub rsi, r8
    rsi = v7177;

    // 0x141204685: sub rbx, r8
    rbx = v7185;

    // 0x141204688: sub rsi, rcx
    rsi = v7193;

    // 0x14120468b: sub rbx, rcx
    rbx = v7201;

    // 0x141204692: add rax, rdx
    rax = v7225;

    // 0x141204695: sub rsi, rdx
    rsi = v7209;

    // 0x141204698: sub rbx, rdx
    rbx = v7217;

    // 0x14120469b: mov r8, qword ptr [rbp - 0xb0]
    r8 = v6310;

    // 0x1412046a2: imul rsi, r8
    rsi = v7237;

    // 0x1412046a6: add rax, rsi
    rax = v7255;

    // 0x1412046a9: sub rbx, rsi
    rbx = t112;

    // 0x1412046ac: imul rbx, r11
    rbx = v7267;

    // 0x1412046b0: add rbx, rax
    rbx = t113;

    // 0x1412046bd: mov rax, qword ptr [rbp - 0x30]
    rax = v2794;

    // 0x1412046c4: mov r10, rcx
    r10 = v7291;

    // 0x1412046d0: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3715;

    // 0x1412046d4: add eax, ecx
    rax = t114;

    // 0x1412046d6: add eax, 0x801b2866
    rax = t115;

    // 0x1412046db: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5060;

    // 0x1412046e2: imul rcx, rax
    rcx = t116;

    // 0x1412046f0: imul rdx, rax
    rdx = t117;

    // 0x1412046f4: mov rsi, rax
    rsi = v7330;

    // 0x141204701: imul rsi, rax
    rsi = t118;

    // 0x14120470f: imul r11, rcx
    r11 = t119;

    // 0x141204713: add r11, rsi
    r11 = t120;

    // 0x141204720: imul rsi, rcx
    rsi = t121;

    // 0x141204724: add rsi, rdx
    rsi = t122;

    // 0x141204731: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3286;

    // 0x141204735: imul r13, rdi
    r13 = t123;

    // 0x141204739: add r13, rsi
    r13 = t124;

    // 0x141204740: add r11, r13
    r11 = v7364;

    // 0x141204743: lea r9, [rsi + rdi]
    r9 = t125;

    // 0x141204747: sub r9, r13
    r9 = v7414;

    // 0x14120474a: mov rdx, r9
    rdx = v7416;

    // 0x141204751: lea r15, [rsi + r10]
    r15 = t126;

    // 0x141204755: mov r14, rsi
    r14 = v7378;

    // 0x14120475c: sub r15, r13
    r15 = v7430;

    // 0x14120475f: sub r15, rdx
    r15 = v7445;

    // 0x14120476c: add r15, rcx
    r15 = t127;

    // 0x14120476f: imul r15, qword ptr [rbp - 0x90]
    r15 = v7463;

    // 0x141204777: lea rcx, [rdx + r15]
    rcx = v7471;

    // 0x14120477b: mov r12, rdx
    r12 = v7426;

    // 0x141204782: add r11, rcx
    r11 = t128;

    // 0x141204785: sub r9, rcx
    r9 = t129;

    // 0x141204788: imul rdi, rax
    rdi = t130;

    // 0x14120478c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3618;

    // 0x141204792: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3338;

    // 0x141204796: or ecx, edx
    rcx = t131;

    // 0x141204798: lea eax, [rsi + rdx]
    rax = t132;

    // 0x14120479b: mov r10, rdx
    r10 = v7514;

    // 0x14120479e: mov edx, eax
    rdx = t132;

    // 0x1412047ab: add r11, r9
    r11 = v7490;

    // 0x1412047ae: mov rcx, rdi
    rcx = v7506;

    // 0x1412047b1: add rcx, r14
    rcx = t133;

    // 0x1412047b4: sub rcx, r13
    rcx = v7564;

    // 0x1412047b7: sub rcx, r12
    rcx = v7572;

    // 0x1412047ba: sub rcx, r15
    rcx = t134;

    // 0x1412047bd: sub rcx, r9
    rcx = v7588;

    // 0x1412047c0: imul rcx, r8
    rcx = v7596;

    // 0x1412047c8: add r11, rcx
    r11 = t135;

    // 0x1412047cb: mov r12, rsi
    r12 = v7510;

    // 0x1412047d8: and edx, ecx
    rdx = t136;

    // 0x1412047e6: mov rsi, r10
    rsi = v7527;

    // 0x1412047e9: shr rsi, 0x1b
    rsi = t137;

    // 0x1412047ed: lea r8d, [r12 + rsi]
    r8 = t138;

    // 0x1412047f1: or r12d, esi
    r12 = t139;

    // 0x1412047f9: seta r9b
    r9 = t140;

    // 0x141204802: seta r10b
    r10 = t141;

    // 0x141204806: add r8d, r9d
    r8 = t142;

    // 0x141204809: mov edi, r8d
    rdi = t142;

    // 0x14120480c: and edi, ecx
    rdi = t143;

    // 0x14120480e: sub r8d, r12d
    r8 = t144;

    // 0x141204811: sub r8d, r10d
    r8 = t145;

    // 0x141204814: and ecx, r8d
    rcx = t146;

    // 0x14120481a: shl r8, 0x1b
    r8 = t147;

    // 0x14120481e: or rax, r8
    rax = v7777;

    // 0x141204821: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3618;

    // 0x14120482d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3338;

    // 0x141204831: shr rdx, 0x36
    rdx = t148;

    // 0x14120483c: or r8d, edx
    r8 = t149;

    // 0x141204844: seta dl
    rdx = t150;

    // 0x141204847: add esi, r9d
    rsi = t151;

    // 0x141204853: sete r14b
    r14 = t152;

    // 0x141204857: and r14d, r9d
    r14 = t153;

    // 0x14120485a: or r14d, edx
    r14 = t154;

    // 0x141204862: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2673;

    // 0x141204869: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6520;

    // 0x141204870: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6984;

    // 0x14120487c: mov rsi, rdx
    rsi = v7914;

    // 0x14120487f: seta cl
    rcx = t155;

    // 0x141204882: add r12d, r10d
    r12 = t156;

    // 0x141204885: neg r12d
    r12 = t157;

    // 0x141204891: sete dl
    rdx = t158;

    // 0x141204894: and edx, r10d
    rdx = t159;

    // 0x141204897: or edx, ecx
    rdx = t160;

    // 0x141204899: add edx, r8d
    rdx = t161;

    // 0x14120489c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7793;

    // 0x1412048a0: add ecx, dword ptr [rbp - 0x60]
    rcx = t162;

    // 0x1412048a3: add ecx, r14d
    rcx = t163;

    // 0x1412048a6: sub ecx, edx
    rcx = t164;

    // 0x1412048b2: and rax, rdx
    rax = t165;

    // 0x1412048b5: shl rcx, 0x36
    rcx = t166;

    // 0x1412048b9: add rax, rcx
    rax = t167;

    // 0x1412048bc: add rax, qword ptr [rbp - 0x78]
    rax = t168;

    // 0x1412048c0: sub rax, r13
    rax = v8069;

    // 0x1412048c3: sub rax, qword ptr [rbp - 0x40]
    rax = v8077;

    // 0x1412048c7: sub rax, r15
    rax = t169;

    // 0x1412048ca: sub rax, qword ptr [rbp - 0x30]
    rax = v8093;

    // 0x1412048ce: sub rax, qword ptr [rbp - 0x58]
    rax = t170;

    // 0x1412048d2: mov r12, qword ptr [rbp - 0x50]
    r12 = v6319;

    // 0x1412048d6: imul rax, r12
    rax = v8109;

    // 0x1412048da: add rax, r11
    rax = t171;

    // 0x1412048e4: mov rax, qword ptr [rbp - 0x120]
    rax = v5892;

    // 0x1412048f2: mov rdx, qword ptr [rbp - 0x168]
    rdx = v2813;

    // 0x1412048f9: or rdx, r12
    rdx = v8117;

    // 0x141204903: or rdx, rax
    rdx = v8160;

    // 0x141204906: mov r10, qword ptr [rbp - 0xb0]
    r10 = v6310;

    // 0x14120490d: or rdx, r10
    rdx = v8167;

    // 0x14120491a: imul rax, rdx
    rax = v8183;

    // 0x14120492b: imul rcx, qword ptr [rbp - 0xd0]
    rcx = v3299;

    // 0x141204944: imul rax, rdx
    rax = v8214;

    // 0x141204955: imul rcx, qword ptr [rbp - 0x150]
    rcx = v3312;

    // 0x141204964: mov r15, rsi
    r15 = v7953;

    // 0x141204971: mov rax, qword ptr [rbp - 0xc8]
    rax = v4588;

    // 0x14120498a: mov rbx, qword ptr [rbp - 0x160]
    rbx = v3325;

    // 0x141204995: mov r8, qword ptr [rbp - 0x88]
    r8 = v5060;

    // 0x14120499c: mov rdi, r8
    rdi = v8265;

    // 0x1412049a3: mov r11, qword ptr [rbp - 0x140]
    r11 = v5284;

    // 0x1412049aa: imul r11, rsi
    r11 = t172;

    // 0x1412049ae: sub rdx, rdi
    rdx = v8251;

    // 0x1412049b1: add r11, rdx
    r11 = v8275;

    // 0x1412049b4: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5235;

    // 0x1412049bf: add rdi, r11
    rdi = v8297;

    // 0x1412049c2: add rax, rdi
    rax = v8301;

    // 0x1412049c5: sub rcx, rdi
    rcx = v8263;

    // 0x1412049cc: add rbx, rdx
    rbx = v8279;

    // 0x1412049cf: sub rbx, r11
    rbx = v8329;

    // 0x1412049d2: mov rdx, r8
    rdx = v8265;

    // 0x1412049d5: xor dl, 1
    rdx = t173;

    // 0x1412049d8: movzx edi, dl
    rdi = t174;

    // 0x1412049db: or rdi, r9
    rdi = v8356;

    // 0x1412049ef: imul rdi, rsi
    rdi = t175;

    // 0x1412049f3: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4869;

    // 0x1412049fa: sub r8, rdi
    r8 = t176;

    // 0x141204a07: add r8, rdx
    r8 = t177;

    // 0x141204a0a: mov r11, qword ptr [rbp - 0x28]
    r11 = v5469;

    // 0x141204a12: mov r14, qword ptr [rbp - 0x90]
    r14 = v5634;

    // 0x141204a19: or r11, r14
    r11 = v8405;

    // 0x141204a1c: mov r9, r11
    r9 = v8407;

    // 0x141204a1f: mov r13, qword ptr [rbp - 0x80]
    r13 = v5911;

    // 0x141204a23: or r9, r13
    r9 = v8414;

    // 0x141204a2a: add rax, r9
    rax = v8425;

    // 0x141204a2d: sub rbx, r9
    rbx = v8337;

    // 0x141204a30: sub rcx, r9
    rcx = v8317;

    // 0x141204a37: add rax, rbx
    rax = v8453;

    // 0x141204a3a: sub rcx, rbx
    rcx = v8445;

    // 0x141204a41: add rcx, rax
    rcx = v8457;

    // 0x141204a59: mov rbx, qword ptr [rbp - 0x100]
    rbx = v3351;

    // 0x141204a60: imul rcx, rbx
    rcx = t178;

    // 0x141204a6e: add r9, rcx
    r9 = t179;

    // 0x141204a71: imul r9, qword ptr [rbp - 0x68]
    r9 = t180;

    // 0x141204a76: imul rbx, rax
    rbx = t181;

    // 0x141204a7a: mov rax, qword ptr [rbp - 0x48]
    rax = v7291;

    // 0x141204a7e: add rax, rbx
    rax = t182;

    // 0x141204a81: sub rax, r9
    rax = t183;

    // 0x141204a8e: add rax, rdx
    rax = t184;

    // 0x141204a91: imul rax, r14
    rax = v8544;

    // 0x141204a95: mov rdx, rax
    rdx = v8552;

    // 0x141204a98: mov r15, r14
    r15 = v8405;

    // 0x141204a9b: add rax, r9
    rax = t185;

    // 0x141204a9e: mov r14, qword ptr [rbp - 0xd8]
    r14 = v4609;

    // 0x141204aa5: add r14, rax
    r14 = t186;

    // 0x141204aa8: sub rcx, rax
    rcx = t187;

    // 0x141204aab: mov rax, r10
    rax = v8174;

    // 0x141204aae: or rax, r13
    rax = v8586;

    // 0x141204ab1: imul rcx, rax
    rcx = v8578;

    // 0x141204ab5: mov rax, rbx
    rax = v8520;

    // 0x141204ab8: sub rax, r9
    rax = t188;

    // 0x141204abb: add rax, qword ptr [rbp - 0x158]
    rax = v8601;

    // 0x141204ac2: sub rax, rdx
    rax = t189;

    // 0x141204ac5: add r14, rcx
    r14 = t190;

    // 0x141204ac8: sub rax, rcx
    rax = t191;

    // 0x141204acb: imul rax, r12
    rax = v8633;

    // 0x141204acf: mov r9, r12
    r9 = v8117;

    // 0x141204ad2: add rax, r14
    rax = t192;

    // 0x141204ad5: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x141204ae4: add r8, rdi
    r8 = v8375;

    // 0x141204ae7: mov rax, r8
    rax = v8668;

    // 0x141204aea: neg rax
    rax = t193;

    // 0x141204aed: imul rax, r15
    rax = v8678;

    // 0x141204af1: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5982;

    // 0x141204af8: sub rcx, r8
    rcx = t194;

    // 0x141204afb: sub rcx, rax
    rcx = t195;

    // 0x141204afe: mov rdi, rcx
    rdi = v8700;

    // 0x141204b0b: add rcx, rdi
    rcx = t196;

    // 0x141204b0e: sub rsi, r8
    rsi = t197;

    // 0x141204b11: sub rsi, rax
    rsi = t198;

    // 0x141204b14: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3173;

    // 0x141204b1b: add r8, rdi
    r8 = t199;

    // 0x141204b1e: add r8, rax
    r8 = t200;

    // 0x141204b25: sub rsi, rcx
    rsi = v8728;

    // 0x141204b28: add r8, rcx
    r8 = v8746;

    // 0x141204b35: add rax, r8
    rax = t201;

    // 0x141204b38: imul rsi, r10
    rsi = v8758;

    // 0x141204b3c: add rax, rsi
    rax = t202;

    // 0x141204b47: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4325;

    // 0x141204b4e: or rcx, r10
    rcx = v8807;

    // 0x141204b51: or rcx, qword ptr [rbp - 0x98]
    rcx = v8809;

    // 0x141204b69: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4869;

    // 0x141204b73: imul rcx, rax
    rcx = v8834;

    // 0x141204b92: or r11, qword ptr [rbp - 0x20]
    r11 = t203;

    // 0x141204ba7: imul rsi, r11
    rsi = t204;

    // 0x141204bbc: imul rcx, r11
    rcx = t205;

    // 0x141204bca: add rax, rcx
    rax = t206;

    // 0x141204bd1: sub rcx, rax
    rcx = v8914;

    // 0x141204bd4: imul r10, rcx
    r10 = v8932;

    // 0x141204bd8: sub rcx, r10
    rcx = t207;

    // 0x141204bdb: mov rdx, rcx
    rdx = v8944;

    // 0x141204be8: add rcx, rdx
    rcx = t208;

    // 0x141204beb: imul rcx, r9
    rcx = v8956;

    // 0x141204bef: add rsi, qword ptr [rbp - 0xf8]
    rsi = t209;

    // 0x141204bf6: add rsi, rax
    rsi = v8968;

    // 0x141204bf9: add rsi, r10
    rsi = t210;

    // 0x141204bfc: add rsi, rcx
    rsi = t211;

    // 0x141204c09: add rax, rsi
    rax = t212;

    // 0x141204c0c: add rax, qword ptr [rbp - 0x10]
    rax = t213;

    // 0x141204c17: pop rbp
    rbp = v2057;

    // 0x1404335d9: mov rsp, r12
    rsp = v8655;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7929;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7279;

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
    r9 = v8123;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8199;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8230;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8477;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8647;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9050;

    // 0x14014ff7b: mov rax, rcx
    rax = v9044;

    // 0x14014ff88: mov r10, rsi
    r10 = v9178;

    // 0x14014ff8b: imul r10, r8
    r10 = t214;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9186;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t215;

    // 0x14014ff96: mov rcx, r10
    rcx = v9186;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t216;

    // 0x14014ff9d: shr rbx, cl
    rbx = t217;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9100;

    // 0x14014ffa3: xor rbx, r10
    rbx = t218;

    // 0x14014ffa6: imul rbx, r8
    rbx = t219;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t220;

    // 0x14014ffad: shl rax, 0x30
    rax = t221;

    // 0x14014ffb1: or rax, r9
    rax = t222;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t223;

    // 0x14014ffc9: neg rcx
    rcx = t224;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t225;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t226;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t227;

    // 0x14014fff8: imul rdx, rbx
    rdx = t228;

    // 0x140150003: sub r9, rdx
    r9 = t229;

    // 0x140150006: mov rdx, rax
    rdx = v9242;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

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
    *(uint8_t*)0x7fff001fee2f = 0x0;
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
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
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

    // 0x140419f49: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1419531ac: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1419531bd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14120385f: push rbp
    *(uint8_t*)0x7fff001fee37 = t286;
    *(uint8_t*)0x7fff001fee36 = t287;
    *(uint8_t*)0x7fff001fee35 = t288;
    *(uint8_t*)0x7fff001fee34 = t289;
    *(uint8_t*)0x7fff001fee33 = t290;
    *(uint8_t*)0x7fff001fee32 = t291;
    *(uint8_t*)0x7fff001fee31 = t292;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141203886: cmp r11, rax
    *(bytes<0>*)<sym> = 0x387fd1e2660eeaf9;

    // 0x14120388c: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v2813;

    // 0x14120389f: cmp r11, rax
    *(bytes<0>*)<sym> = 0x387fd1e2660eeafa;

    // 0x1412038a8: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2843;

    // 0x141203954: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v2968;

    // 0x1412039ad: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412039c1: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x3;
    *(uint8_t*)0x7fff001fed96 = 0x2b;
    *(uint8_t*)0x7fff001fed95 = 0x80;
    *(uint8_t*)0x7fff001fed94 = 0x37;
    *(uint8_t*)0x7fff001fed93 = 0x41;
    *(uint8_t*)0x7fff001fed92 = 0x56;
    *(uint8_t*)0x7fff001fed91 = 0x56;
    *(uint64_t*)0x7fff001fed90 = v3173;

    // 0x1412039e7: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t314;
    *(uint8_t*)0x7fff001fecee = t315;
    *(uint8_t*)0x7fff001feced = t316;
    *(uint8_t*)0x7fff001fecec = t317;
    *(uint8_t*)0x7fff001feceb = t318;
    *(uint8_t*)0x7fff001fecea = t319;
    *(uint8_t*)0x7fff001fece9 = t320;
    *(uint64_t*)0x7fff001fece8 = v3219;

    // 0x1412039f3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t321;
    *(uint8_t*)0x7fff001fedee = t322;
    *(uint8_t*)0x7fff001feded = t323;
    *(uint8_t*)0x7fff001fedec = t324;
    *(uint8_t*)0x7fff001fedeb = t325;
    *(uint8_t*)0x7fff001fedea = t326;
    *(uint8_t*)0x7fff001fede9 = t327;
    *(uint64_t*)0x7fff001fede8 = v3232;

    // 0x141203a04: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t328;
    *(uint8_t*)0x7fff001fedbe = t329;
    *(uint8_t*)0x7fff001fedbd = t330;
    *(uint8_t*)0x7fff001fedbc = t331;
    *(uint8_t*)0x7fff001fedbb = t332;
    *(uint8_t*)0x7fff001fedba = t333;
    *(uint8_t*)0x7fff001fedb9 = t334;
    *(uint64_t*)0x7fff001fedb8 = v3247;

    // 0x141203a10: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3260;

    // 0x141203a1c: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3273;

    // 0x141203a2b: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t335;
    *(uint8_t*)0x7fff001fedde = t336;
    *(uint8_t*)0x7fff001feddd = t337;
    *(uint8_t*)0x7fff001feddc = t338;
    *(uint8_t*)0x7fff001feddb = t339;
    *(uint8_t*)0x7fff001fedda = t340;
    *(uint8_t*)0x7fff001fedd9 = t341;
    *(uint64_t*)0x7fff001fedd8 = v3286;

    // 0x141203a37: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t342;
    *(uint8_t*)0x7fff001fed66 = t343;
    *(uint8_t*)0x7fff001fed65 = t344;
    *(uint8_t*)0x7fff001fed64 = t345;
    *(uint8_t*)0x7fff001fed63 = t346;
    *(uint8_t*)0x7fff001fed62 = t347;
    *(uint8_t*)0x7fff001fed61 = t348;
    *(uint64_t*)0x7fff001fed60 = v3299;

    // 0x141203a46: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = t349;
    *(uint8_t*)0x7fff001fece6 = t350;
    *(uint8_t*)0x7fff001fece5 = t351;
    *(uint8_t*)0x7fff001fece4 = t352;
    *(uint8_t*)0x7fff001fece3 = t353;
    *(uint8_t*)0x7fff001fece2 = t354;
    *(uint8_t*)0x7fff001fece1 = t355;
    *(uint64_t*)0x7fff001fece0 = v3312;

    // 0x141203a55: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3325;

    // 0x141203a64: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t356;
    *(uint8_t*)0x7fff001fedd6 = t357;
    *(uint8_t*)0x7fff001fedd5 = t358;
    *(uint8_t*)0x7fff001fedd4 = t359;
    *(uint8_t*)0x7fff001fedd3 = t360;
    *(uint8_t*)0x7fff001fedd2 = t361;
    *(uint8_t*)0x7fff001fedd1 = t362;
    *(uint64_t*)0x7fff001fedd0 = v3338;

    // 0x141203a74: mov dword ptr [rdx + r9], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x141203a92: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t363;
    *(uint8_t*)0x7fff001fee26 = t364;
    *(uint8_t*)0x7fff001fee25 = t365;
    *(uint8_t*)0x7fff001fee24 = t366;
    *(uint8_t*)0x7fff001fee23 = t367;
    *(uint8_t*)0x7fff001fee22 = t368;
    *(uint8_t*)0x7fff001fee21 = t369;
    *(uint64_t*)0x7fff001fee20 = v3375;

    // 0x141203afd: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = t370;
    *(uint8_t*)0x7fff001fed36 = t371;
    *(uint8_t*)0x7fff001fed35 = t372;
    *(uint8_t*)0x7fff001fed34 = t373;
    *(uint8_t*)0x7fff001fed33 = t374;
    *(uint8_t*)0x7fff001fed32 = t375;
    *(uint8_t*)0x7fff001fed31 = t376;
    *(uint64_t*)0x7fff001fed30 = v3351;

    // 0x141203b53: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3603;

    // 0x141203b88: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3618;

    // 0x141203b90: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3166;

    // 0x141203bb1: imul edx, dword ptr [rbp - 0x58], 0x1bf68aa3
    *(bytes<0>*)<sym> = t377;

    // 0x141203bbb: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t378;
    *(uint8_t*)0x7fff001fedc6 = t379;
    *(uint8_t*)0x7fff001fedc5 = t380;
    *(uint8_t*)0x7fff001fedc4 = t381;
    *(uint8_t*)0x7fff001fedc3 = t382;
    *(uint8_t*)0x7fff001fedc2 = t383;
    *(uint8_t*)0x7fff001fedc1 = t384;
    *(uint64_t*)0x7fff001fedc0 = v3715;

    // 0x141203bc3: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x141203bd5: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x141203be8: add esi, edx
    *(bytes<0>*)<sym> = t385;

    // 0x141203c01: cmp r9, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x141203c0b: cmp r12, 0xc
    *(bytes<0>*)<sym> = t386;

    // 0x141203c0f: adc r10d, esi
    *(bytes<0>*)<sym> = t387;

    // 0x141203c1d: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3868;

    // 0x141203c47: cmp rsi, 1
    *(bytes<0>*)<sym> = 0x1fffffbff;

    // 0x141203c54: cmp r12, rcx
    *(bytes<0>*)<sym> = v3965;

    // 0x141203cce: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4127;

    // 0x141203d17: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4214;

    // 0x141203d66: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa86ae4c2161a936d;

    // 0x141203d6d: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4325;

    // 0x141203df1: mov qword ptr [rcx + r10], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4467;

    // 0x141203e02: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x141203e4d: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4588;

    // 0x141203e87: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t388;
    *(uint8_t*)0x7fff001fed5e = t389;
    *(uint8_t*)0x7fff001fed5d = t390;
    *(uint8_t*)0x7fff001fed5c = t391;
    *(uint8_t*)0x7fff001fed5b = t392;
    *(uint8_t*)0x7fff001fed5a = t393;
    *(uint8_t*)0x7fff001fed59 = t394;
    *(uint64_t*)0x7fff001fed58 = v4609;

    // 0x141203e96: cmp r10, r15
    *(bytes<0>*)<sym> = t395;

    // 0x141203e9c: cmp r10, r9
    *(bytes<0>*)<sym> = v4669;

    // 0x141203e9f: adc ebx, r13d
    *(bytes<0>*)<sym> = t396;

    // 0x141203ea2: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141203ed1: mov r10d, r8d
    *(bytes<0>*)<sym> = t397;

    // 0x141203ed7: shr r9d, 0x1e
    *(bytes<0>*)<sym> = t398;

    // 0x141203edb: and r9d, 1
    *(bytes<0>*)<sym> = t399;

    // 0x141203edf: mov ebx, r8d
    *(bytes<0>*)<sym> = t397;

    // 0x141203f17: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x2c;
    *(uint8_t*)0x7fff001fed76 = 0x43;
    *(uint8_t*)0x7fff001fed75 = 0x55;
    *(uint8_t*)0x7fff001fed74 = 0xa3;
    *(uint8_t*)0x7fff001fed73 = 0xbd;
    *(uint8_t*)0x7fff001fed72 = 0x6b;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v4869;

    // 0x141203fb6: movzx r11d, bl
    *(bytes<0>*)<sym> = t400;
    *(bytes<0>*)<sym> = t401;

    // 0x141203fba: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t402;
    *(uint8_t*)0x7fff001fedae = t403;
    *(uint8_t*)0x7fff001fedad = t404;
    *(uint8_t*)0x7fff001fedac = t405;
    *(uint8_t*)0x7fff001fedab = t406;
    *(uint8_t*)0x7fff001fedaa = t407;
    *(uint8_t*)0x7fff001feda9 = t408;
    *(uint64_t*)0x7fff001feda8 = v5060;

    // 0x141203fd2: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t409;
    *(uint8_t*)0x7fff001fee26 = t410;
    *(uint8_t*)0x7fff001fee25 = t411;
    *(uint8_t*)0x7fff001fee24 = t412;
    *(uint8_t*)0x7fff001fee23 = t413;
    *(uint8_t*)0x7fff001fee22 = t414;
    *(uint8_t*)0x7fff001fee21 = t415;
    *(uint64_t*)0x7fff001fee20 = v5077;

    // 0x141203ff9: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5121;

    // 0x14120403f: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xec;
    *(uint8_t*)0x7fff001fed26 = 0xec;
    *(uint8_t*)0x7fff001fed25 = 0xe9;
    *(uint8_t*)0x7fff001fed24 = 0xfb;
    *(uint8_t*)0x7fff001fed23 = 0xcd;
    *(uint8_t*)0x7fff001fed22 = 0xdf;
    *(uint8_t*)0x7fff001fed21 = 0xda;
    *(uint64_t*)0x7fff001fed20 = v5201;

    // 0x141204051: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5235;

    // 0x14120407e: movsxd rax, r9d
    *(bytes<0>*)<sym> = t416;

    // 0x141204081: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t417;
    *(uint8_t*)0x7fff001fecf6 = t418;
    *(uint8_t*)0x7fff001fecf5 = t419;
    *(uint8_t*)0x7fff001fecf4 = t420;
    *(uint8_t*)0x7fff001fecf3 = t421;
    *(uint8_t*)0x7fff001fecf2 = t422;
    *(uint8_t*)0x7fff001fecf1 = t423;
    *(uint64_t*)0x7fff001fecf0 = v5284;

    // 0x141204088: shr r9d, 0x1f
    *(bytes<0>*)<sym> = t424;

    // 0x1412040b4: cmp r15, rax
    *(bytes<0>*)<sym> = t425;

    // 0x1412040c0: cmp rdx, 1
    *(bytes<0>*)<sym> = t426;

    // 0x1412040c7: adc edx, -1
    *(bytes<0>*)<sym> = t427;

    // 0x1412040ca: add edx, r13d
    *(bytes<0>*)<sym> = t428;

    // 0x1412040cd: cmp r12, rax
    *(bytes<0>*)<sym> = t429;

    // 0x1412040d0: adc edx, ecx
    *(bytes<0>*)<sym> = t430;

    // 0x1412040d2: shr edx, 0x1e
    *(bytes<0>*)<sym> = t431;

    // 0x1412040d5: and edx, 1
    *(bytes<0>*)<sym> = t432;

    // 0x1412040e4: movzx eax, r8b
    *(bytes<0>*)<sym> = t433;
    *(bytes<0>*)<sym> = t434;

    // 0x1412040ee: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5469;

    // 0x1412040f5: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5275;

    // 0x14120417a: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5634;

    // 0x1412041ae: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5699;

    // 0x1412041f7: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5786;

    // 0x141204247: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x96bc35e58627d01c;

    // 0x14120424e: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5892;

    // 0x141204265: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5911;

    // 0x14120429b: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x8;
    *(uint8_t*)0x7fff001fecfe = 0xd8;
    *(uint8_t*)0x7fff001fecfd = 0x3f;
    *(uint8_t*)0x7fff001fecfc = 0x1f;
    *(uint8_t*)0x7fff001fecfb = 0x4a;
    *(uint8_t*)0x7fff001fecfa = 0x61;
    *(uint8_t*)0x7fff001fecf9 = 0x64;
    *(uint64_t*)0x7fff001fecf8 = v5982;

    // 0x1412043be: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6319;

    // 0x14120440a: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6310;

    // 0x141204450: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t435;
    *(uint8_t*)0x7fff001fee26 = t436;
    *(uint8_t*)0x7fff001fee25 = t437;
    *(uint8_t*)0x7fff001fee24 = t438;
    *(uint8_t*)0x7fff001fee23 = t439;
    *(uint8_t*)0x7fff001fee22 = t440;
    *(uint8_t*)0x7fff001fee21 = t441;
    *(uint64_t*)0x7fff001fee20 = v6520;

    // 0x14120446f: cmp qword ptr [rbp - 0x110], 0
    *(bytes<0>*)<sym> = v5201;

    // 0x14120448d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6577;

    // 0x1412044aa: and esi, r14d
    *(bytes<0>*)<sym> = t442;

    // 0x1412044ad: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t443;
    *(uint8_t*)0x7fff001fee16 = t444;
    *(uint8_t*)0x7fff001fee15 = t445;
    *(uint8_t*)0x7fff001fee14 = t446;
    *(uint8_t*)0x7fff001fee13 = t447;
    *(uint8_t*)0x7fff001fee12 = t448;
    *(uint8_t*)0x7fff001fee11 = t449;
    *(uint64_t*)0x7fff001fee10 = v6614;

    // 0x1412044b8: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t450;
    *(uint8_t*)0x7fff001fedce = t451;
    *(uint8_t*)0x7fff001fedcd = t452;
    *(uint8_t*)0x7fff001fedcc = t453;
    *(uint8_t*)0x7fff001fedcb = t447;
    *(uint8_t*)0x7fff001fedca = t448;
    *(uint8_t*)0x7fff001fedc9 = t449;
    *(uint64_t*)0x7fff001fedc8 = v6634;

    // 0x1412044ee: cmp edi, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x141204508: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412045be: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t454;
    *(uint8_t*)0x7fff001fedfe = t455;
    *(uint8_t*)0x7fff001fedfd = t456;
    *(uint8_t*)0x7fff001fedfc = t457;
    *(uint8_t*)0x7fff001fedfb = t458;
    *(uint8_t*)0x7fff001fedfa = t459;
    *(uint8_t*)0x7fff001fedf9 = t460;
    *(uint64_t*)0x7fff001fedf8 = v6984;

    // 0x1412046c7: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x33;
    *(uint8_t*)0x7fff001fedee = 0xc9;
    *(uint8_t*)0x7fff001feded = 0xf6;
    *(uint8_t*)0x7fff001fedec = 0x6b;
    *(uint8_t*)0x7fff001fedeb = 0x70;
    *(uint8_t*)0x7fff001fedea = 0x6b;
    *(uint8_t*)0x7fff001fede9 = 0xd3;
    *(uint64_t*)0x7fff001fede8 = v7291;

    // 0x1412046d4: add eax, ecx
    *(bytes<0>*)<sym> = t461;

    // 0x1412046d6: add eax, 0x801b2866
    *(bytes<0>*)<sym> = t462;

    // 0x141204758: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t463;
    *(uint8_t*)0x7fff001fedbe = t464;
    *(uint8_t*)0x7fff001fedbd = t465;
    *(uint8_t*)0x7fff001fedbc = t466;
    *(uint8_t*)0x7fff001fedbb = t467;
    *(uint8_t*)0x7fff001fedba = t468;
    *(uint8_t*)0x7fff001fedb9 = t469;
    *(uint64_t*)0x7fff001fedb8 = v7378;

    // 0x14120477e: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7426;

    // 0x141204796: or ecx, edx
    *(bytes<0>*)<sym> = t470;

    // 0x141204798: lea eax, [rsi + rdx]
    *(bytes<0>*)<sym> = t470;

    // 0x1412047a7: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7539;

    // 0x1412047c4: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t471;
    *(uint8_t*)0x7fff001fedde = t472;
    *(uint8_t*)0x7fff001feddd = t473;
    *(uint8_t*)0x7fff001feddc = t474;
    *(uint8_t*)0x7fff001feddb = t475;
    *(uint8_t*)0x7fff001fedda = t476;
    *(uint8_t*)0x7fff001fedd9 = t477;
    *(uint64_t*)0x7fff001fedd8 = v7604;

    // 0x1412047d8: and edx, ecx
    *(bytes<0>*)<sym> = t478;

    // 0x1412047ed: lea r8d, [r12 + rsi]
    *(bytes<0>*)<sym> = t479;

    // 0x1412047f1: or r12d, esi
    *(bytes<0>*)<sym> = t479;

    // 0x1412047f7: cmp edi, edx
    *(bytes<0>*)<sym> = t480;

    // 0x141204800: cmp eax, edx
    *(bytes<0>*)<sym> = t480;

    // 0x141204806: add r8d, r9d
    *(bytes<0>*)<sym> = t481;

    // 0x14120480c: and edi, ecx
    *(bytes<0>*)<sym> = t482;

    // 0x14120480e: sub r8d, r12d
    *(bytes<0>*)<sym> = t483;

    // 0x141204811: sub r8d, r10d
    *(bytes<0>*)<sym> = t484;

    // 0x141204814: and ecx, r8d
    *(bytes<0>*)<sym> = t485;

    // 0x141204817: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = t486;
    *(uint8_t*)0x7fff001fedc2 = t487;
    *(uint8_t*)0x7fff001fedc1 = t488;
    *(uint32_t*)0x7fff001fedc0 = v7762;

    // 0x141204829: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7793;

    // 0x141204835: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t489;
    *(uint8_t*)0x7fff001fedd6 = t490;
    *(uint8_t*)0x7fff001fedd5 = t491;
    *(uint8_t*)0x7fff001fedd4 = t492;
    *(uint8_t*)0x7fff001fedd3 = t493;
    *(uint8_t*)0x7fff001fedd2 = t494;
    *(uint8_t*)0x7fff001fedd1 = t495;
    *(uint64_t*)0x7fff001fedd0 = v7813;

    // 0x14120483c: or r8d, edx
    *(bytes<0>*)<sym> = t496;

    // 0x141204841: cmp r14d, edi
    *(bytes<0>*)<sym> = t497;

    // 0x141204847: add esi, r9d
    *(bytes<0>*)<sym> = t498;

    // 0x14120484d: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = t499;

    // 0x141204857: and r14d, r9d
    *(bytes<0>*)<sym> = t500;

    // 0x14120485a: or r14d, edx
    *(bytes<0>*)<sym> = t501;

    // 0x14120485f: cmp dword ptr [rbp - 0x70], edi
    *(bytes<0>*)<sym> = t502;

    // 0x14120486d: mov qword ptr [rdx], rsi
    *(uint8_t*)0x7fff001fee47 = t503;
    *(uint8_t*)0x7fff001fee46 = t504;
    *(uint8_t*)0x7fff001fee45 = t505;
    *(uint8_t*)0x7fff001fee44 = t506;
    *(uint8_t*)0x7fff001fee43 = t507;
    *(uint8_t*)0x7fff001fee42 = t508;
    *(uint8_t*)0x7fff001fee41 = t509;
    *(uint64_t*)0x7fff001fee40 = v7916;

    // 0x141204874: mov qword ptr [rdx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t510;
    *(uint8_t*)0x7fff001fee4e = t511;
    *(uint8_t*)0x7fff001fee4d = t512;
    *(uint8_t*)0x7fff001fee4c = t513;
    *(uint8_t*)0x7fff001fee4b = t514;
    *(uint8_t*)0x7fff001fee4a = t515;
    *(uint8_t*)0x7fff001fee49 = t516;
    *(uint64_t*)0x7fff001fee48 = v7929;

    // 0x141204878: mov qword ptr [rdx + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t517;
    *(uint8_t*)0x7fff001fee76 = t518;
    *(uint8_t*)0x7fff001fee75 = t519;
    *(uint8_t*)0x7fff001fee74 = t520;
    *(uint8_t*)0x7fff001fee73 = t521;
    *(uint8_t*)0x7fff001fee72 = t522;
    *(uint8_t*)0x7fff001fee71 = t523;
    *(uint64_t*)0x7fff001fee70 = v7279;

    // 0x141204882: add r12d, r10d
    *(bytes<0>*)<sym> = t524;

    // 0x141204885: neg r12d
    *(bytes<0>*)<sym> = t525;

    // 0x14120488a: test r12d, 0x7ffffff
    *(bytes<0>*)<sym> = t526;

    // 0x141204894: and edx, r10d
    *(bytes<0>*)<sym> = t527;

    // 0x141204897: or edx, ecx
    *(bytes<0>*)<sym> = t528;

    // 0x141204899: add edx, r8d
    *(bytes<0>*)<sym> = t529;

    // 0x1412048a0: add ecx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t496;

    // 0x1412048a3: add ecx, r14d
    *(bytes<0>*)<sym> = t530;

    // 0x1412048a6: sub ecx, edx
    *(bytes<0>*)<sym> = t531;

    // 0x1412048dd: mov qword ptr [rsi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t532;
    *(uint8_t*)0x7fff001fef2e = t533;
    *(uint8_t*)0x7fff001fef2d = t534;
    *(uint8_t*)0x7fff001fef2c = t535;
    *(uint8_t*)0x7fff001fef2b = t536;
    *(uint8_t*)0x7fff001fef2a = t537;
    *(uint8_t*)0x7fff001fef29 = t538;
    *(uint64_t*)0x7fff001fef28 = v8123;

    // 0x141204933: mov qword ptr [rsi + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t539;
    *(uint8_t*)0x7fff001fef3e = t540;
    *(uint8_t*)0x7fff001fef3d = t541;
    *(uint8_t*)0x7fff001fef3c = t542;
    *(uint8_t*)0x7fff001fef3b = t543;
    *(uint8_t*)0x7fff001fef3a = t544;
    *(uint8_t*)0x7fff001fef39 = t545;
    *(uint64_t*)0x7fff001fef38 = v8199;

    // 0x14120495d: mov qword ptr [rsi + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t546;
    *(uint8_t*)0x7fff001fef46 = t547;
    *(uint8_t*)0x7fff001fef45 = t548;
    *(uint8_t*)0x7fff001fef44 = t549;
    *(uint8_t*)0x7fff001fef43 = t550;
    *(uint8_t*)0x7fff001fef42 = t551;
    *(uint8_t*)0x7fff001fef41 = t552;
    *(uint64_t*)0x7fff001fef40 = v8230;

    // 0x1412049d8: movzx edi, dl
    *(bytes<0>*)<sym> = t553;
    *(bytes<0>*)<sym> = t554;

    // 0x141204a44: mov qword ptr [r15 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8477;

    // 0x141204adc: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t555;
    *(uint8_t*)0x7fff001fefb6 = t556;
    *(uint8_t*)0x7fff001fefb5 = t557;
    *(uint8_t*)0x7fff001fefb4 = t558;
    *(uint8_t*)0x7fff001fefb3 = t559;
    *(uint8_t*)0x7fff001fefb2 = t560;
    *(uint8_t*)0x7fff001fefb1 = t561;
    *(uint64_t*)0x7fff001fefb0 = v8647;

    // 0x141204b3f: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t562;
    *(uint8_t*)0x7fff001fefde = t563;
    *(uint8_t*)0x7fff001fefdd = t564;
    *(uint8_t*)0x7fff001fefdc = t565;
    *(uint8_t*)0x7fff001fefdb = t566;
    *(uint8_t*)0x7fff001fefda = t567;
    *(uint8_t*)0x7fff001fefd9 = t568;
    *(uint64_t*)0x7fff001fefd8 = v8788;

    // 0x141204b8a: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8864;

    // 0x1404335dc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x35;
    *(uint64_t*)0x7fff001fee38 = 0x1404335e1;

    // 0x1404335e9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x35;
    *(uint64_t*)0x7fff001feff8 = 0x1404335ed;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t569;
    *(uint8_t*)0x7fff001feff6 = t570;
    *(uint8_t*)0x7fff001feff5 = t571;
    *(uint8_t*)0x7fff001feff4 = t572;
    *(uint8_t*)0x7fff001feff3 = t573;
    *(uint8_t*)0x7fff001feff2 = t574;
    *(uint8_t*)0x7fff001feff1 = t575;
    *(uint64_t*)0x7fff001feff0 = v9056;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t576;
    *(uint8_t*)0x7fff001fefee = t577;
    *(uint8_t*)0x7fff001fefed = t578;
    *(uint8_t*)0x7fff001fefec = t579;
    *(uint8_t*)0x7fff001fefeb = t580;
    *(uint8_t*)0x7fff001fefea = t581;
    *(uint8_t*)0x7fff001fefe9 = t582;
    *(uint64_t*)0x7fff001fefe8 = v9064;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t583;
    *(uint8_t*)0x7fff001fefe6 = t584;
    *(uint8_t*)0x7fff001fefe5 = t585;
    *(uint8_t*)0x7fff001fefe4 = t586;
    *(uint8_t*)0x7fff001fefe3 = t587;
    *(uint8_t*)0x7fff001fefe2 = t588;
    *(uint8_t*)0x7fff001fefe1 = t589;
    *(uint64_t*)0x7fff001fefe0 = v9096;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t590;
    *(uint8_t*)0x7fff001fefde = t591;
    *(uint8_t*)0x7fff001fefdd = t592;
    *(uint8_t*)0x7fff001fefdc = t593;
    *(uint8_t*)0x7fff001fefdb = t594;
    *(uint8_t*)0x7fff001fefda = t595;
    *(uint8_t*)0x7fff001fefd9 = t596;
    *(uint64_t*)0x7fff001fefd8 = v9094;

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
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;
```
