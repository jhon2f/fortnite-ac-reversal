# Devirtualized pseudocode — chain driver_14047c487

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047c487` |
| seed | `0x6a58be26bd4fa8b4` |
| insns_emulated | `3591` |
| expected_insns | `931` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9831cae27ba33a68` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 872 |
| raw mem_writes | 6445 |
| stmts after lifting | 2205 |
| constant-only writes before fold | 1082 |
| constant-only writes after fold  | 1082 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 541 |
| CSE duplicate RHS avoided | 81 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x9831cae27ba3261c
   rcx = 0x0
   rdx = 0x600000000400
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x9831cae27ba33a6a
```

## CSE common sub-expressions

```
    t1 = (v3293 ^ v3291)
    t2 = (v3297 * v3291)
    t3 = (v3308 >> 0x3c)
    t4 = (v3317 >> 0x20)
    t5 = (v3319 >> (zext<64>(extract<7:0>(v3310)) & 0x3f))
    t6 = (v3326 ^ v3304)
    t7 = (v3295 ^ v3342)
    t8 = (v3346 * v3342)
    t9 = (v3357 >> 0x3c)
   t10 = (v3366 >> 0x20)
   t11 = (v3368 >> (zext<64>(extract<7:0>(v3359)) & 0x3f))
   t12 = (v3340 * v3291)
   t13 = (v3375 ^ v3353)
   t14 = (v3386 * v3342)
   t15 = (v3393 ^ v3382)
   t16 = (v3406 ^ v3404)
   t17 = (v3419 * v3404)
   t18 = (v3430 >> 0x3c)
   t19 = (v3439 >> 0x20)
   t20 = (v3441 >> (zext<64>(extract<7:0>(v3432)) & 0x3f))
   t21 = (v3455 ^ v3397)
   t22 = (v3448 ^ v3426)
   t23 = (v3464 * v3404)
   t24 = (v3471 ^ v3382)
   t25 = (v3493 ^ v3486)
   t26 = (v3495 | v3457)
   t27 = concat(extract<63:8>(v3486), ((v3549 == 1) ? 0x1 : 0x0))
   t28 = (v3555 ^ v3553)
   t29 = (v3557 * v3553)
   t30 = (v3568 >> 0x3c)
   t31 = (v3577 >> 0x20)
   t32 = (v3579 >> (zext<64>(extract<7:0>(v3570)) & 0x3f))
   t33 = (v3586 ^ v3564)
   t34 = (v3593 * v3553)
   t35 = concat(extract<63:8>(v3486), (((v3549 == 1) ? 0x1 : 0x0) & 0x1))
   t36 = (v3600 ^ v3382)
   t37 = concat(0x0, ((v3626 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3633)
   t39 = zext<?>(v3636)
   t40 = (v3661 ^ v3659)
   t41 = (v3663 * v3659)
   t42 = (v3674 >> 0x3c)
   t43 = (v3683 >> 0x20)
   t44 = (v3685 >> (zext<64>(extract<7:0>(v3676)) & 0x3f))
   t45 = (v3692 ^ v3670)
   t46 = (v3708 ^ v3706)
   t47 = (v3710 * v3706)
   t48 = (v3721 >> 0x3c)
   t49 = (v3730 >> 0x20)
   t50 = (v3732 >> (zext<64>(extract<7:0>(v3723)) & 0x3f))
   t51 = (v3699 * v3659)
   t52 = (v3739 ^ v3717)
   t53 = (v3750 * v3706)
   t54 = (v3757 ^ v3746)
   t55 = (v3770 ^ v3768)
   t56 = (v3783 * v3768)
   t57 = (v3794 >> 0x3c)
   t58 = (v3803 >> 0x20)
   t59 = (v3805 >> (zext<64>(extract<7:0>(v3796)) & 0x3f))
   t60 = (v3819 ^ v3761)
   t61 = (v3812 ^ v3790)
   t62 = (v3828 * v3768)
   t63 = (v3835 ^ v3746)
   t64 = (v3857 ^ v3839)
   t65 = (v3859 | v3821)
   t66 = (v3657 ^ v3873)
   t67 = (v3875 * v3873)
   t68 = (v3886 >> 0x3c)
   t69 = (v3895 >> 0x20)
   t70 = (v3897 >> (zext<64>(extract<7:0>(v3888)) & 0x3f))
   t71 = (v3904 ^ v3882)
   t72 = (v3911 * v3873)
   t73 = (v3918 ^ v3746)
   t74 = (v3929 ^ v3922)
   t75 = (v3931 | v3866)
   t76 = concat(0x0, ((v3961 == 1) ? 0x1 : 0x0))
   t77 = (v4063 | v3644)
   t78 = (v4088 * v4070)
   t79 = (v4094 + v4090)
   t80 = (v4096 * v2051)
   t81 = (v5106 >> 0x26)
   t82 = (v5136 & v4214)
   t83 = (v5418 ^ v5420)
   t84 = (v5422 * v5420)
   t85 = (v5433 >> 0x3c)
   t86 = (v5442 >> 0x20)
   t87 = (v5444 >> (zext<64>(extract<7:0>(v5435)) & 0x3f))
   t88 = (v5451 ^ v5429)
   t89 = (v5467 ^ v5465)
   t90 = (v5469 * v5465)
   t91 = (v5480 >> 0x3c)
   t92 = (v5489 >> 0x20)
   t93 = (v5491 >> (zext<64>(extract<7:0>(v5482)) & 0x3f))
   t94 = (v5458 * v5420)
   t95 = (v5498 ^ v5476)
   t96 = (v5509 * v5465)
   t97 = (v5516 ^ v5505)
   t98 = (v5416 ^ v5527)
   t99 = (v5531 * v5527)
  t100 = (v5542 >> 0x3c)
  t101 = (v5551 >> 0x20)
  t102 = (v5553 >> (zext<64>(extract<7:0>(v5544)) & 0x3f))
  t103 = (v5567 + v5520)
  t104 = (v5560 ^ v5538)
  t105 = (v5577 * v5527)
  t106 = (v5584 ^ v5505)
  t107 = (v5595 ^ v5588)
  t108 = (v5606 ^ v5604)
  t109 = (v5608 * v5604)
  t110 = (v5619 >> 0x3c)
  t111 = (v5628 >> 0x20)
  t112 = (v5630 >> (zext<64>(extract<7:0>(v5621)) & 0x3f))
  t113 = (v5637 ^ v5615)
  t114 = (v5644 * v5604)
  t115 = (v5651 ^ v5505)
  t116 = (v5662 ^ v5655)
  t117 = (v5664 | v5597)
  t118 = concat(0x0, ((v5683 == 1) ? 0x1 : 0x0))
  t119 = (v5689 ^ v5687)
  t120 = (v5691 * v5687)
  t121 = (v5702 >> 0x3c)
  t122 = (v5711 >> 0x20)
  t123 = (v5713 >> (zext<64>(extract<7:0>(v5704)) & 0x3f))
  t124 = (v5720 ^ v5698)
  t125 = (v5727 * v5687)
  t126 = (v5734 ^ v5505)
  t127 = concat(0x0, ((v5753 == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v5759)
  t129 = (v5780 * v4070)
  t130 = (v5786 + v5782)
  t131 = (v5788 * v5796)
  t132 = (v4214 + v5835)
  t133 = (v5529 + v5835)
  t134 = (v5569 * v5767)
  t135 = (v5991 - v5956)
  t136 = (v6001 + v5956)
  t137 = (v5949 - v6005)
  t138 = (v6021 + v6013)
  t139 = (v6062 + v6054)
  t140 = (v6054 + v6072)
  t141 = (v6054 + v6076)
  t142 = (v6076 ^ v6097)
  t143 = (v6099 * v6097)
  t144 = (v6110 >> 0x3c)
  t145 = (v6119 >> 0x20)
  t146 = (v6121 >> (zext<64>(extract<7:0>(v6112)) & 0x3f))
  t147 = (v6128 ^ v6106)
  t148 = (v6149 * v6097)
  t149 = (v6156 ^ v3382)
  t150 = (v6167 - v6141)
  t151 = (v6194 + v6160)
  t152 = (v6160 - v6141)
  t153 = (v6215 - v6190)
  t154 = (v6231 + v6223)
  t155 = (v6243 ^ v6241)
  t156 = (v6245 * v6241)
  t157 = (v6256 >> 0x3c)
  t158 = (v6265 >> 0x20)
  t159 = (v6267 >> (zext<64>(extract<7:0>(v6258)) & 0x3f))
  t160 = (v6274 ^ v6252)
  t161 = (v6281 * v6241)
  t162 = (v6288 ^ v3746)
  t163 = (v6233 * v6299)
  t164 = (v6190 + v6301)
  t165 = (v6305 + v6141)
  t166 = (v6315 - v6141)
  t167 = (v6317 - v6190)
  t168 = (v6325 - v6301)
  t169 = (v6341 - v6307)
  t170 = (v6363 + v6355)
  t171 = (v6307 + v4130)
  t172 = (v6389 + v6381)
  t173 = (v6074 - v6468)
  t174 = (v6064 - v6468)
  t175 = (v6486 - v6482)
  t176 = (v6468 + v6440)
  t177 = (v6502 + v6482)
  t178 = (v6494 * v6522)
  t179 = (v6510 + v6540)
  t180 = (v6585 * v6587)
  t181 = (v6589 - v6578)
  t182 = (v6593 + v6601)
  t183 = (v6611 + v6578)
  t184 = (v6587 - v6615)
  t185 = (v6623 + v6601)
  t186 = (v6661 * v5760)
  t187 = (v6667 + v6663)
  t188 = (v6701 | v6708)
  t189 = (v6717 * v6708)
  t190 = (v6663 - v6677)
  t191 = (v6742 + v6734)
  t192 = (v6775 + v6767)
  t193 = (v6767 - v6785)
  t194 = (v6797 + v6789)
  t195 = (v6799 * v6708)
  t196 = (v6641 - v6615)
  t197 = (v6838 + v6830)
  t198 = (v6848 - v6864)
  t199 = (v6856 + v6864)
  t200 = (v6884 + v6876)
  t201 = (v6868 * v6894)
  t202 = (v6886 + v6896)
  t203 = (v6932 - v6934)
  t204 = (v6936 * v6710)
  t205 = (v6944 + v6934)
  t206 = (v7062 * v6894)
  t207 = (v7070 + v7078)
  t208 = (v7101 * v7103)
  t209 = (v7109 + v7105)
  t210 = (v7111 * v4175)
  t211 = (v7134 * v7103)
  t212 = (v7140 + v7136)
  t213 = (v7142 * v4188)
  t214 = (v6811 | v3989)
  t215 = (v7174 * v7176)
  t216 = (v7165 * v7176)
  t217 = (v7186 * v7182)
  t218 = (v7188 + v7178)
  t219 = (v7200 * v7176)
  t220 = (v7182 * v7172)
  t221 = (v7206 + v7202)
  t222 = (v7253 * v6710)
  t223 = (v7255 + v7245)
  t224 = (v7278 * v6710)
  t225 = (v7280 + v6432)
  t226 = (v7309 - v7305)
  t227 = (v7303 - v7305)
  t228 = (v7323 - v7319)
  t229 = (v7331 * v6894)
  t230 = (v7305 + v7245)
  t231 = (v7343 + v7319)
  t232 = (v7351 + v7339)
  t233 = (v7378 - v7380)
  t234 = (v6292 - v7380)
  t235 = (v7410 + v7402)
  t236 = (v7380 + v4130)
  t237 = (v7440 + v7432)
  t238 = (v7469 * v5760)
  t239 = (v6789 - v6807)
  t240 = (v7483 + v7475)
  t241 = (v7471 + v4171)
  t242 = (v7497 + v6677)
  t243 = (v7513 + v6785)
  t244 = (v7521 + v6807)
  t245 = (v7545 + v7537)
  t246 = (v7547 + v6403)
  t247 = extract<63:56>(v2048)
  t248 = extract<55:48>(v2048)
  t249 = extract<47:40>(v2048)
  t250 = extract<39:32>(v2048)
  t251 = extract<31:24>(v2048)
  t252 = extract<23:16>(v2048)
  t253 = extract<15:8>(v2048)
  t254 = extract<63:56>(v2050)
  t255 = extract<55:48>(v2050)
  t256 = extract<47:40>(v2050)
  t257 = extract<39:32>(v2050)
  t258 = extract<31:24>(v2050)
  t259 = extract<23:16>(v2050)
  t260 = extract<15:8>(v2050)
  t261 = extract<63:56>(v2054)
  t262 = extract<55:48>(v2054)
  t263 = extract<47:40>(v2054)
  t264 = extract<39:32>(v2054)
  t265 = extract<31:24>(v2054)
  t266 = extract<23:16>(v2054)
  t267 = extract<15:8>(v2054)
  t268 = extract<63:56>(v2058)
  t269 = extract<55:48>(v2058)
  t270 = extract<47:40>(v2058)
  t271 = extract<39:32>(v2058)
  t272 = extract<31:24>(v2058)
  t273 = extract<23:16>(v2058)
  t274 = extract<15:8>(v2058)
  t275 = extract<63:56>(v2056)
  t276 = extract<55:48>(v2056)
  t277 = extract<47:40>(v2056)
  t278 = extract<39:32>(v2056)
  t279 = extract<31:24>(v2056)
  t280 = extract<23:16>(v2056)
  t281 = extract<15:8>(v2056)
  t282 = extract<63:56>(v2051)
  t283 = extract<55:48>(v2051)
  t284 = extract<47:40>(v2051)
  t285 = extract<39:32>(v2051)
  t286 = extract<31:24>(v2051)
  t287 = extract<23:16>(v2051)
  t288 = extract<15:8>(v2051)
  t289 = extract<63:56>(v2053)
  t290 = extract<55:48>(v2053)
  t291 = extract<47:40>(v2053)
  t292 = extract<39:32>(v2053)
  t293 = extract<31:24>(v2053)
  t294 = extract<23:16>(v2053)
  t295 = extract<15:8>(v2053)
  t296 = extract<63:56>(v2055)
  t297 = extract<55:48>(v2055)
  t298 = extract<47:40>(v2055)
  t299 = extract<39:32>(v2055)
  t300 = extract<31:24>(v2055)
  t301 = extract<23:16>(v2055)
  t302 = extract<15:8>(v2055)
  t303 = extract<63:56>(v2057)
  t304 = extract<55:48>(v2057)
  t305 = extract<47:40>(v2057)
  t306 = extract<39:32>(v2057)
  t307 = extract<31:24>(v2057)
  t308 = extract<23:16>(v2057)
  t309 = extract<15:8>(v2057)
  t310 = extract<63:56>(v2403)
  t311 = extract<55:48>(v2403)
  t312 = extract<47:40>(v2403)
  t313 = extract<39:32>(v2403)
  t314 = extract<31:24>(v2403)
  t315 = extract<23:16>(v2403)
  t316 = extract<15:8>(v2403)
  t317 = extract<63:56>(v2059)
  t318 = extract<55:48>(v2059)
  t319 = extract<47:40>(v2059)
  t320 = extract<39:32>(v2059)
  t321 = extract<31:24>(v2059)
  t322 = extract<23:16>(v2059)
  t323 = extract<15:8>(v2059)
  t324 = extract<63:56>(v2049)
  t325 = extract<55:48>(v2049)
  t326 = extract<47:40>(v2049)
  t327 = extract<39:32>(v2049)
  t328 = extract<31:24>(v2049)
  t329 = extract<23:16>(v2049)
  t330 = extract<15:8>(v2049)
  t331 = extract<63:56>(v3344)
  t332 = extract<55:48>(v3344)
  t333 = extract<47:40>(v3344)
  t334 = extract<39:32>(v3344)
  t335 = extract<31:24>(v3344)
  t336 = extract<23:16>(v3344)
  t337 = extract<15:8>(v3344)
  t338 = extract<63:56>(v3382)
  t339 = extract<55:48>(v3382)
  t340 = extract<47:40>(v3382)
  t341 = extract<39:32>(v3382)
  t342 = extract<31:24>(v3382)
  t343 = extract<23:16>(v3382)
  t344 = extract<15:8>(v3382)
  t345 = (v3611 - v3618)
  t346 = (((v3549 == 1) ? 0x1 : 0x0) & 0x1)
  t347 = zext<?>(v3632)
  t348 = (extract<31:0>(v3630) & v3633)
  t349 = extract<63:56>(v3637)
  t350 = extract<55:48>(v3637)
  t351 = extract<47:40>(v3637)
  t352 = extract<39:32>(v3637)
  t353 = extract<31:24>(v3636)
  t354 = extract<23:16>(v3636)
  t355 = extract<15:8>(v3636)
  t356 = extract<63:56>(v3657)
  t357 = extract<55:48>(v3657)
  t358 = extract<47:40>(v3657)
  t359 = extract<39:32>(v3657)
  t360 = extract<31:24>(v3657)
  t361 = extract<23:16>(v3657)
  t362 = extract<15:8>(v3657)
  t363 = extract<63:56>(v3746)
  t364 = extract<55:48>(v3746)
  t365 = extract<47:40>(v3746)
  t366 = extract<39:32>(v3746)
  t367 = extract<31:24>(v3746)
  t368 = extract<23:16>(v3746)
  t369 = extract<15:8>(v3746)
  t370 = extract<63:56>(v4070)
  t371 = extract<55:48>(v4070)
  t372 = extract<47:40>(v4070)
  t373 = extract<39:32>(v4070)
  t374 = extract<31:24>(v4070)
  t375 = extract<23:16>(v4070)
  t376 = extract<15:8>(v4070)
  t377 = extract<63:56>(v4115)
  t378 = extract<55:48>(v4115)
  t379 = extract<47:40>(v4115)
  t380 = extract<39:32>(v4115)
  t381 = extract<31:24>(v4115)
  t382 = extract<23:16>(v4115)
  t383 = extract<15:8>(v4115)
  t384 = extract<63:56>(v4143)
  t385 = extract<55:48>(v4143)
  t386 = extract<47:40>(v4143)
  t387 = extract<39:32>(v4143)
  t388 = extract<31:24>(v4143)
  t389 = extract<23:16>(v4143)
  t390 = extract<15:8>(v4143)
  t391 = extract<63:56>(v4156)
  t392 = extract<55:48>(v4156)
  t393 = extract<47:40>(v4156)
  t394 = extract<39:32>(v4156)
  t395 = extract<31:24>(v4156)
  t396 = extract<23:16>(v4156)
  t397 = extract<15:8>(v4156)
  t398 = extract<63:56>(v4175)
  t399 = extract<55:48>(v4175)
  t400 = extract<47:40>(v4175)
  t401 = extract<39:32>(v4175)
  t402 = extract<31:24>(v4175)
  t403 = extract<23:16>(v4175)
  t404 = extract<15:8>(v4175)
  t405 = extract<63:56>(v4188)
  t406 = extract<55:48>(v4188)
  t407 = extract<47:40>(v4188)
  t408 = extract<39:32>(v4188)
  t409 = extract<31:24>(v4188)
  t410 = extract<23:16>(v4188)
  t411 = extract<15:8>(v4188)
  t412 = extract<63:56>(v4201)
  t413 = extract<55:48>(v4201)
  t414 = extract<47:40>(v4201)
  t415 = extract<39:32>(v4201)
  t416 = extract<31:24>(v4201)
  t417 = extract<23:16>(v4201)
  t418 = extract<15:8>(v4201)
  t419 = extract<63:56>(v4216)
  t420 = extract<55:48>(v4216)
  t421 = extract<47:40>(v4216)
  t422 = extract<39:32>(v4216)
  t423 = extract<31:24>(v4216)
  t424 = extract<23:16>(v4216)
  t425 = extract<15:8>(v4216)
  t426 = extract<63:56>(v4169)
  t427 = extract<55:48>(v4169)
  t428 = extract<47:40>(v4169)
  t429 = extract<39:32>(v4169)
  t430 = extract<31:24>(v4169)
  t431 = extract<23:16>(v4169)
  t432 = extract<15:8>(v4169)
  t433 = extract<63:56>(v4487)
  t434 = extract<55:48>(v4487)
  t435 = extract<47:40>(v4487)
  t436 = extract<39:32>(v4487)
  t437 = extract<31:24>(v4487)
  t438 = extract<23:16>(v4487)
  t439 = extract<15:8>(v4487)
  t440 = extract<63:56>(v4551)
  t441 = extract<55:48>(v4551)
  t442 = extract<47:40>(v4551)
  t443 = extract<39:32>(v4551)
  t444 = extract<31:24>(v4551)
  t445 = extract<23:16>(v4551)
  t446 = extract<15:8>(v4551)
  t447 = extract<63:56>(v4214)
  t448 = extract<55:48>(v4214)
  t449 = extract<47:40>(v4214)
  t450 = extract<39:32>(v4214)
  t451 = extract<31:24>(v4214)
  t452 = extract<23:16>(v4214)
  t453 = extract<15:8>(v4214)
  t454 = (v5738 - v5745)
  t455 = (extract<31:0>(v5757) & extract<31:0>(v5685))
  t456 = extract<63:56>(v5760)
  t457 = extract<55:48>(v5760)
  t458 = extract<47:40>(v5760)
  t459 = extract<39:32>(v5760)
  t460 = extract<31:24>(v5759)
  t461 = extract<23:16>(v5759)
  t462 = extract<15:8>(v5759)
  t463 = extract<63:56>(v5798)
  t464 = extract<55:48>(v5798)
  t465 = extract<47:40>(v5798)
  t466 = extract<39:32>(v5798)
  t467 = extract<31:24>(v5798)
  t468 = extract<23:16>(v5798)
  t469 = extract<15:8>(v5798)
  t470 = extract<63:56>(v5843)
  t471 = extract<55:48>(v5843)
  t472 = extract<47:40>(v5843)
  t473 = extract<39:32>(v5843)
  t474 = extract<31:24>(v5843)
  t475 = extract<23:16>(v5843)
  t476 = extract<15:8>(v5843)
  t477 = extract<63:56>(v5862)
  t478 = extract<55:48>(v5862)
  t479 = extract<47:40>(v5862)
  t480 = extract<39:32>(v5862)
  t481 = extract<31:24>(v5862)
  t482 = extract<23:16>(v5862)
  t483 = extract<15:8>(v5862)
  t484 = extract<63:56>(v6078)
  t485 = extract<55:48>(v6078)
  t486 = extract<47:40>(v6078)
  t487 = extract<39:32>(v6078)
  t488 = extract<31:24>(v6078)
  t489 = extract<23:16>(v6078)
  t490 = extract<15:8>(v6078)
  t491 = extract<63:56>(v6196)
  t492 = extract<55:48>(v6196)
  t493 = extract<47:40>(v6196)
  t494 = extract<39:32>(v6196)
  t495 = extract<31:24>(v6196)
  t496 = extract<23:16>(v6196)
  t497 = extract<15:8>(v6196)
  t498 = extract<63:56>(v6403)
  t499 = extract<55:48>(v6403)
  t500 = extract<47:40>(v6403)
  t501 = extract<39:32>(v6403)
  t502 = extract<31:24>(v6403)
  t503 = extract<23:16>(v6403)
  t504 = extract<15:8>(v6403)
  t505 = extract<63:56>(v6522)
  t506 = extract<55:48>(v6522)
  t507 = extract<47:40>(v6522)
  t508 = extract<39:32>(v6522)
  t509 = extract<63:56>(v6544)
  t510 = extract<55:48>(v6544)
  t511 = extract<47:40>(v6544)
  t512 = extract<39:32>(v6544)
  t513 = extract<31:24>(v6544)
  t514 = extract<23:16>(v6544)
  t515 = extract<15:8>(v6544)
  t516 = extract<63:56>(v6677)
  t517 = extract<55:48>(v6677)
  t518 = extract<47:40>(v6677)
  t519 = extract<39:32>(v6677)
  t520 = extract<31:24>(v6677)
  t521 = extract<23:16>(v6677)
  t522 = extract<15:8>(v6677)
  t523 = extract<63:56>(v6719)
  t524 = extract<55:48>(v6719)
  t525 = extract<47:40>(v6719)
  t526 = extract<39:32>(v6719)
  t527 = extract<31:24>(v6719)
  t528 = extract<23:16>(v6719)
  t529 = extract<15:8>(v6719)
  t530 = extract<63:56>(v6900)
  t531 = extract<55:48>(v6900)
  t532 = extract<47:40>(v6900)
  t533 = extract<39:32>(v6900)
  t534 = extract<31:24>(v6900)
  t535 = extract<23:16>(v6900)
  t536 = extract<15:8>(v6900)
  t537 = extract<63:56>(v6919)
  t538 = extract<55:48>(v6919)
  t539 = extract<47:40>(v6919)
  t540 = extract<39:32>(v6919)
  t541 = extract<31:24>(v6919)
  t542 = extract<23:16>(v6919)
  t543 = extract<15:8>(v6919)
  t544 = extract<63:56>(v6948)
  t545 = extract<55:48>(v6948)
  t546 = extract<47:40>(v6948)
  t547 = extract<39:32>(v6948)
  t548 = extract<31:24>(v6948)
  t549 = extract<23:16>(v6948)
  t550 = extract<15:8>(v6948)
  t551 = extract<63:56>(v6967)
  t552 = extract<55:48>(v6967)
  t553 = extract<47:40>(v6967)
  t554 = extract<39:32>(v6967)
  t555 = extract<31:24>(v6967)
  t556 = extract<23:16>(v6967)
  t557 = extract<15:8>(v6967)
  t558 = extract<63:56>(v7082)
  t559 = extract<55:48>(v7082)
  t560 = extract<47:40>(v7082)
  t561 = extract<39:32>(v7082)
  t562 = extract<31:24>(v7082)
  t563 = extract<23:16>(v7082)
  t564 = extract<15:8>(v7082)
  t565 = extract<63:56>(v7119)
  t566 = extract<55:48>(v7119)
  t567 = extract<47:40>(v7119)
  t568 = extract<39:32>(v7119)
  t569 = extract<31:24>(v7119)
  t570 = extract<23:16>(v7119)
  t571 = extract<15:8>(v7119)
  t572 = extract<63:56>(v7150)
  t573 = extract<55:48>(v7150)
  t574 = extract<47:40>(v7150)
  t575 = extract<39:32>(v7150)
  t576 = extract<31:24>(v7150)
  t577 = extract<23:16>(v7150)
  t578 = extract<15:8>(v7150)
  t579 = extract<63:56>(v7224)
  t580 = extract<55:48>(v7224)
  t581 = extract<47:40>(v7224)
  t582 = extract<39:32>(v7224)
  t583 = extract<31:24>(v7224)
  t584 = extract<23:16>(v7224)
  t585 = extract<15:8>(v7224)
  t586 = extract<63:56>(v7259)
  t587 = extract<55:48>(v7259)
  t588 = extract<47:40>(v7259)
  t589 = extract<39:32>(v7259)
  t590 = extract<31:24>(v7259)
  t591 = extract<23:16>(v7259)
  t592 = extract<15:8>(v7259)
  t593 = extract<63:56>(v7284)
  t594 = extract<55:48>(v7284)
  t595 = extract<47:40>(v7284)
  t596 = extract<39:32>(v7284)
  t597 = extract<31:24>(v7284)
  t598 = extract<23:16>(v7284)
  t599 = extract<15:8>(v7284)
  t600 = extract<63:56>(v7359)
  t601 = extract<55:48>(v7359)
  t602 = extract<47:40>(v7359)
  t603 = extract<39:32>(v7359)
  t604 = extract<31:24>(v7359)
  t605 = extract<23:16>(v7359)
  t606 = extract<15:8>(v7359)
  t607 = extract<63:56>(v7450)
  t608 = extract<55:48>(v7450)
  t609 = extract<47:40>(v7450)
  t610 = extract<39:32>(v7450)
  t611 = extract<31:24>(v7450)
  t612 = extract<23:16>(v7450)
  t613 = extract<15:8>(v7450)
  t614 = extract<7:0>(v7621)
  t615 = (0x2 * extract<7:0>(v7621))
  t616 = (0x3 * extract<7:0>(v7621))
  t617 = (0x4 * extract<7:0>(v7621))
  t618 = (0x5 * extract<7:0>(v7621))
  t619 = (0x6 * extract<7:0>(v7621))
  t620 = (0x7 * extract<7:0>(v7621))
  t621 = (0x8 * extract<7:0>(v7621))
  t622 = (0x9 * extract<7:0>(v7621))
  t623 = (0xa * extract<7:0>(v7621))
  t624 = (0xb * extract<7:0>(v7621))
  t625 = (0xc * extract<7:0>(v7621))
  t626 = (0xd * extract<7:0>(v7621))
  t627 = (0xe * extract<7:0>(v7621))
  t628 = (0xf * extract<7:0>(v7621))
  t629 = (0x10 * extract<7:0>(v7621))
  t630 = (0x11 * extract<7:0>(v7621))
  t631 = (0x12 * extract<7:0>(v7621))
  t632 = (0x13 * extract<7:0>(v7621))
  t633 = (0x14 * extract<7:0>(v7621))
  t634 = (0x15 * extract<7:0>(v7621))
  t635 = (0x16 * extract<7:0>(v7621))
  t636 = (0x17 * extract<7:0>(v7621))
  t637 = (0x18 * extract<7:0>(v7621))
  t638 = (0x19 * extract<7:0>(v7621))
  t639 = (0x1a * extract<7:0>(v7621))
  t640 = (0x1b * extract<7:0>(v7621))
  t641 = (0x1c * extract<7:0>(v7621))
  t642 = (0x1d * extract<7:0>(v7621))
  t643 = (0x1e * extract<7:0>(v7621))
  t644 = (0x1f * extract<7:0>(v7621))
  t645 = (0x20 * extract<7:0>(v7621))
  t646 = (0x21 * extract<7:0>(v7621))
  t647 = (0x22 * extract<7:0>(v7621))
  t648 = (0x23 * extract<7:0>(v7621))
  t649 = (0x24 * extract<7:0>(v7621))
  t650 = (0x25 * extract<7:0>(v7621))
  t651 = (0x26 * extract<7:0>(v7621))
  t652 = (0x27 * extract<7:0>(v7621))
  t653 = (0x28 * extract<7:0>(v7621))
  t654 = (0x29 * extract<7:0>(v7621))
  t655 = (0x2a * extract<7:0>(v7621))
  t656 = (0x2b * extract<7:0>(v7621))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142659caa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141331318: mov rbp, rsp
    rbp = v2770;

    // 0x141331322: mov r13, r12
    r13 = v2673;

    // 0x14133132a: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141331332: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x14133136b: mov rax, rcx
    rax = v2796;

    // 0x141331382: mov rax, rcx
    rax = v2796;

    // 0x141331389: mov rcx, r15
    rcx = v2865;

    // 0x14133139c: imul r8, rdi
    r8 = v2898;

    // 0x1413313a0: mov r9, rdi
    r9 = v2840;

    // 0x1413313e0: mov r11, rbx
    r11 = v2794;

    // 0x1413313ea: mov rcx, r11
    rcx = v2999;

    // 0x1413313f1: mov r10, r11
    r10 = v2999;

    // 0x14133140c: mov r8, rbx
    r8 = v2794;

    // 0x141331416: mov rcx, r8
    rcx = v3050;

    // 0x14133141d: mov rax, r8
    rax = v3050;

    // 0x141331431: mov rdx, rax
    rdx = v3086;

    // 0x14133144b: mov rax, rbx
    rax = v2794;

    // 0x141331459: mov rcx, rbx
    rcx = v3130;

    // 0x141331460: mov r10, rbx
    r10 = v3130;

    // 0x141331482: mov rbx, rax
    rbx = v3110;

    // 0x14133148c: mov rcx, rbx
    rcx = v3199;

    // 0x141331493: mov r14, rbx
    r14 = v3199;

    // 0x1413314ce: mov rax, r10
    rax = v3285;

    // 0x1413314d1: mov rcx, qword ptr [r13 + 0x158]
    rcx = v2059;

    // 0x1413314e2: mov r10, rcx
    r10 = v3289;

    // 0x1413314e5: mov rbx, rcx
    rbx = v3289;

    // 0x1413314e8: xor r10, r8
    r10 = t1;

    // 0x1413314eb: imul r10, r8
    r10 = t2;

    // 0x1413314ef: mov rcx, r10
    rcx = v3304;

    // 0x1413314f2: shr rcx, 0x3c
    rcx = t3;

    // 0x1413314f6: mov rdx, r10
    rdx = v3304;

    // 0x1413314f9: shr rdx, 0x20
    rdx = t4;

    // 0x1413314fd: shr rdx, cl
    rdx = t5;

    // 0x141331500: xor rdx, r10
    rdx = t6;

    // 0x141331503: mov r14, rdx
    r14 = v3333;

    // 0x141331510: mov rdx, rbx
    rdx = v3295;

    // 0x141331513: xor rbx, r11
    rbx = t7;

    // 0x141331516: imul rbx, r11
    rbx = t8;

    // 0x14133151a: mov rcx, rbx
    rcx = v3353;

    // 0x14133151d: shr rcx, 0x3c
    rcx = t9;

    // 0x141331521: mov r10, rbx
    r10 = v3353;

    // 0x141331524: shr r10, 0x20
    r10 = t10;

    // 0x141331528: shr r10, cl
    r10 = t11;

    // 0x14133152b: imul r14, r8
    r14 = t12;

    // 0x14133152f: xor r10, rbx
    r10 = t13;

    // 0x141331532: imul r10, r11
    r10 = t14;

    // 0x141331536: xor r10, r14
    r10 = t15;

    // 0x141331543: mov r11, rdx
    r11 = v3344;

    // 0x14133154a: xor r11, r8
    r11 = t16;

    // 0x14133154d: imul r11, r8
    r11 = t17;

    // 0x141331551: mov rcx, r11
    rcx = v3426;

    // 0x141331554: shr rcx, 0x3c
    rcx = t18;

    // 0x141331558: mov rbx, r11
    rbx = v3426;

    // 0x14133155b: shr rbx, 0x20
    rbx = t19;

    // 0x14133155f: shr rbx, cl
    rbx = t20;

    // 0x14133156c: xor rcx, r10
    rcx = t21;

    // 0x14133156f: xor rbx, r11
    rbx = t22;

    // 0x141331572: imul rbx, r8
    rbx = t23;

    // 0x14133157a: xor rbx, r14
    rbx = t24;

    // 0x141331587: xor r8, rbx
    r8 = t25;

    // 0x14133159f: or r8, rcx
    r8 = t26;

    // 0x1413315a2: sete bl
    rbx = t27;

    // 0x1413315af: mov r10, rdx
    r10 = v3344;

    // 0x1413315b2: xor r10, r8
    r10 = t28;

    // 0x1413315b5: imul r10, r8
    r10 = t29;

    // 0x1413315b9: mov rcx, r10
    rcx = v3564;

    // 0x1413315bc: shr rcx, 0x3c
    rcx = t30;

    // 0x1413315c0: mov r11, r10
    r11 = v3564;

    // 0x1413315c3: shr r11, 0x20
    r11 = t31;

    // 0x1413315c7: shr r11, cl
    r11 = t32;

    // 0x1413315ca: xor r11, r10
    r11 = t33;

    // 0x1413315cd: imul r11, r8
    r11 = t34;

    // 0x1413315d1: and bl, dil
    rbx = t35;

    // 0x1413315d4: xor r11, r14
    r11 = t36;

    // 0x1413315e9: sete al
    rax = t37;

    // 0x1413315ec: movzx ecx, bl
    rcx = t38;

    // 0x1413315ef: and eax, ecx
    rax = t39;

    // 0x1413315f1: mov rdx, rax
    rdx = v3637;

    // 0x1413315f8: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x141331609: mov r10, rax
    r10 = v3657;

    // 0x14133160c: xor r10, r8
    r10 = t40;

    // 0x14133160f: imul r10, r8
    r10 = t41;

    // 0x141331613: mov rcx, r10
    rcx = v3670;

    // 0x141331616: shr rcx, 0x3c
    rcx = t42;

    // 0x14133161a: mov r14, r10
    r14 = v3670;

    // 0x14133161d: shr r14, 0x20
    r14 = t43;

    // 0x141331621: shr r14, cl
    r14 = t44;

    // 0x141331624: xor r14, r10
    r14 = t45;

    // 0x141331631: mov rbx, rax
    rbx = v3657;

    // 0x141331634: xor rbx, r11
    rbx = t46;

    // 0x141331637: imul rbx, r11
    rbx = t47;

    // 0x14133163b: mov rcx, rbx
    rcx = v3717;

    // 0x14133163e: shr rcx, 0x3c
    rcx = t48;

    // 0x141331642: mov r10, rbx
    r10 = v3717;

    // 0x141331645: shr r10, 0x20
    r10 = t49;

    // 0x141331649: shr r10, cl
    r10 = t50;

    // 0x14133164c: imul r14, r8
    r14 = t51;

    // 0x141331650: xor r10, rbx
    r10 = t52;

    // 0x141331653: imul r10, r11
    r10 = t53;

    // 0x141331657: xor r10, r14
    r10 = t54;

    // 0x141331664: mov r11, rax
    r11 = v3657;

    // 0x14133166b: xor r11, r8
    r11 = t55;

    // 0x14133166e: imul r11, r8
    r11 = t56;

    // 0x141331672: mov rcx, r11
    rcx = v3790;

    // 0x141331675: shr rcx, 0x3c
    rcx = t57;

    // 0x141331679: mov rbx, r11
    rbx = v3790;

    // 0x14133167c: shr rbx, 0x20
    rbx = t58;

    // 0x141331680: shr rbx, cl
    rbx = t59;

    // 0x14133168d: xor rcx, r10
    rcx = t60;

    // 0x141331690: xor rbx, r11
    rbx = t61;

    // 0x141331693: imul rbx, r8
    rbx = t62;

    // 0x141331697: xor rbx, r14
    rbx = t63;

    // 0x1413316a8: xor r8, rbx
    r8 = t64;

    // 0x1413316ab: or r8, rcx
    r8 = t65;

    // 0x1413316b8: xor rax, r10
    rax = t66;

    // 0x1413316bb: imul rax, r10
    rax = t67;

    // 0x1413316bf: mov rcx, rax
    rcx = v3882;

    // 0x1413316c2: shr rcx, 0x3c
    rcx = t68;

    // 0x1413316c6: mov rbx, rax
    rbx = v3882;

    // 0x1413316c9: shr rbx, 0x20
    rbx = t69;

    // 0x1413316cd: shr rbx, cl
    rbx = t70;

    // 0x1413316d0: xor rbx, rax
    rbx = t71;

    // 0x1413316d3: imul rbx, r10
    rbx = t72;

    // 0x1413316d7: xor rbx, r14
    rbx = t73;

    // 0x1413316e4: xor r10, rbx
    r10 = t74;

    // 0x1413316e7: mov r14, qword ptr [rbp - 0x30]
    r14 = v2975;

    // 0x1413316f3: or r10, r8
    r10 = t75;

    // 0x1413316f6: sete al
    rax = t76;

    // 0x141331711: or r8, rdi
    r8 = v3987;

    // 0x14133172f: or rax, rdi
    rax = v4025;

    // 0x141331736: or r8, qword ptr [rbp - 0x68]
    r8 = v3989;

    // 0x14133173a: or r8, rax
    r8 = v4056;

    // 0x14133173d: or r8, rdx
    r8 = t77;

    // 0x141331751: imul rcx, r8
    rcx = t78;

    // 0x14133175f: add rax, rcx
    rax = t79;

    // 0x141331769: imul rax, qword ptr [r13 + 0xe8]
    rax = t80;

    // 0x141331778: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x141331783: mov rax, qword ptr [r13 + 8]
    rax = v2048;

    // 0x14133178e: mov rax, qword ptr [r13 + 0x30]
    rax = v2050;

    // 0x141331799: mov rcx, qword ptr [r13 + 0x50]
    rcx = v2054;

    // 0x14133179d: mov r10, qword ptr [r13 + 0xc0]
    r10 = v2390;

    // 0x1413317a4: mov rbx, qword ptr [r13 + 0xf0]
    rbx = v2406;

    // 0x1413317ab: mov rax, qword ptr [r13 + 0xf8]
    rax = v2053;

    // 0x1413317b6: mov r8, qword ptr [r13 + 0x100]
    r8 = v2055;

    // 0x1413317c4: mov rdx, qword ptr [r13 + 0x120]
    rdx = v2057;

    // 0x1413317d2: mov r11, qword ptr [r13 + 0x150]
    r11 = v2403;

    // 0x1413317d9: mov rdi, qword ptr [r13 + 0x170]
    rdi = v2049;

    // 0x1413317ff: mov rdi, r15
    rdi = v2865;

    // 0x141331812: mov r13, qword ptr [rbp - 0x10]
    r13 = v2840;

    // 0x141331816: imul r8, r13
    r8 = v4263;

    // 0x14133181a: mov r9, qword ptr [rbp - 0x58]
    r9 = v2796;

    // 0x14133183f: mov rsi, r15
    rsi = v2865;

    // 0x141331852: imul rdi, r13
    rdi = v4329;

    // 0x141331859: mov r8, r9
    r8 = v4277;

    // 0x14133187a: mov rsi, r15
    rsi = v2865;

    // 0x14133188d: imul rdi, r13
    rdi = v4393;

    // 0x1413318a1: mov rax, qword ptr [rbp - 0x28]
    rax = v2794;

    // 0x1413318b6: mov rsi, r15
    rsi = v2865;

    // 0x1413318c9: imul rdi, r13
    rdi = v4457;

    // 0x1413318dd: mov rax, qword ptr [rbp - 0x60]
    rax = v3657;

    // 0x1413318f2: mov rsi, r15
    rsi = v2865;

    // 0x141331905: imul rdi, r13
    rdi = v4521;

    // 0x141331919: mov rax, qword ptr [rbp - 8]
    rax = v3344;

    // 0x14133192e: mov rsi, r15
    rsi = v2865;

    // 0x141331941: imul rdi, r13
    rdi = v4585;

    // 0x141331966: mov rsi, r15
    rsi = v2865;

    // 0x141331979: imul rdi, r13
    rdi = v4647;

    // 0x14133199b: mov r9, r12
    r9 = v2798;

    // 0x1413319da: imul rcx, r13
    rcx = v4750;

    // 0x1413319f2: mov rdx, rax
    rdx = v4766;

    // 0x141331a23: imul rsi, r13
    rsi = v4827;

    // 0x141331a2a: mov r12, r10
    r12 = v4171;

    // 0x141331a52: mov rcx, r15
    rcx = v2865;

    // 0x141331a65: imul rsi, r13
    rsi = v4902;

    // 0x141331aa8: mov rdx, rax
    rdx = v4975;

    // 0x141331aab: imul rdx, r13
    rdx = v4983;

    // 0x141331acf: mov r15, qword ptr [rbp - 0x20]
    r15 = v2956;

    // 0x141331ad3: imul rdi, r15
    rdi = v5016;

    // 0x141331aea: add rcx, rax
    rcx = v5066;

    // 0x141331af4: mov rax, rbx
    rax = v4173;

    // 0x141331aff: mov rdi, r11
    rdi = v4214;

    // 0x141331b02: shr rdi, 0x26
    rdi = t81;

    // 0x141331b0a: add rdi, rax
    rdi = v5102;

    // 0x141331b27: and rax, r11
    rax = t82;

    // 0x141331b2d: mov r8, rdi
    r8 = v5119;

    // 0x141331b38: add rdi, rax
    rdi = v5152;

    // 0x141331b52: add rax, rdi
    rax = v5206;

    // 0x141331b55: mov r10, rax
    r10 = v5208;

    // 0x141331b58: sub rax, rdx
    rax = v5208;

    // 0x141331b5f: mov rbx, rdi
    rbx = v5173;

    // 0x141331b73: mov r8, rdi
    r8 = v5173;

    // 0x141331ba8: mov rax, rbx
    rax = v5335;

    // 0x141331bbb: imul rdx, r15
    rdx = v5373;

    // 0x141331bdd: mov r8, qword ptr [rbp - 0x18]
    r8 = v4216;

    // 0x141331be1: mov rdx, r8
    rdx = v5416;

    // 0x141331bee: xor rdx, rbx
    rdx = t83;

    // 0x141331bf1: imul rdx, rbx
    rdx = t84;

    // 0x141331bf5: mov rcx, rdx
    rcx = v5429;

    // 0x141331bf8: shr rcx, 0x3c
    rcx = t85;

    // 0x141331bfc: mov rax, rdx
    rax = v5429;

    // 0x141331bff: shr rax, 0x20
    rax = t86;

    // 0x141331c03: shr rax, cl
    rax = t87;

    // 0x141331c06: xor rax, rdx
    rax = t88;

    // 0x141331c13: mov rdi, r8
    rdi = v5416;

    // 0x141331c16: xor rdi, rsi
    rdi = t89;

    // 0x141331c19: imul rdi, rsi
    rdi = t90;

    // 0x141331c1d: mov rcx, rdi
    rcx = v5476;

    // 0x141331c20: shr rcx, 0x3c
    rcx = t91;

    // 0x141331c24: mov rdx, rdi
    rdx = v5476;

    // 0x141331c27: shr rdx, 0x20
    rdx = t92;

    // 0x141331c2b: shr rdx, cl
    rdx = t93;

    // 0x141331c2e: imul rax, rbx
    rax = t94;

    // 0x141331c32: xor rdx, rdi
    rdx = t95;

    // 0x141331c35: imul rdx, rsi
    rdx = t96;

    // 0x141331c39: xor rdx, rax
    rdx = t97;

    // 0x141331c46: mov rbx, r8
    rbx = v5416;

    // 0x141331c49: xor r8, rsi
    r8 = t98;

    // 0x141331c4c: imul r8, rsi
    r8 = t99;

    // 0x141331c50: mov rcx, r8
    rcx = v5538;

    // 0x141331c53: shr rcx, 0x3c
    rcx = t100;

    // 0x141331c57: mov r10, r8
    r10 = v5538;

    // 0x141331c5a: shr r10, 0x20
    r10 = t101;

    // 0x141331c5e: shr r10, cl
    r10 = t102;

    // 0x141331c6b: add rdi, rdx
    rdi = t103;

    // 0x141331c6e: xor r10, r8
    r10 = t104;

    // 0x141331c71: imul r10, rsi
    r10 = t105;

    // 0x141331c75: xor r10, rax
    r10 = t106;

    // 0x141331c82: xor rsi, r10
    rsi = t107;

    // 0x141331c8f: mov r8, rbx
    r8 = v5529;

    // 0x141331c92: xor r8, rdx
    r8 = t108;

    // 0x141331c95: imul r8, rdx
    r8 = t109;

    // 0x141331c99: mov rcx, r8
    rcx = v5615;

    // 0x141331c9c: shr rcx, 0x3c
    rcx = t110;

    // 0x141331ca0: mov r10, r8
    r10 = v5615;

    // 0x141331ca3: shr r10, 0x20
    r10 = t111;

    // 0x141331ca7: shr r10, cl
    r10 = t112;

    // 0x141331caa: xor r10, r8
    r10 = t113;

    // 0x141331cad: imul r10, rdx
    r10 = t114;

    // 0x141331cb1: xor r10, rax
    r10 = t115;

    // 0x141331cbe: xor rcx, r10
    rcx = t116;

    // 0x141331cc3: or rcx, rsi
    rcx = t117;

    // 0x141331cc6: sete dl
    rdx = t118;

    // 0x141331cd3: mov r8, rbx
    r8 = v5529;

    // 0x141331cd6: xor r8, rsi
    r8 = t119;

    // 0x141331cd9: imul r8, rsi
    r8 = t120;

    // 0x141331cdd: mov rcx, r8
    rcx = v5698;

    // 0x141331ce0: shr rcx, 0x3c
    rcx = t121;

    // 0x141331ce4: mov r10, r8
    r10 = v5698;

    // 0x141331ce7: shr r10, 0x20
    r10 = t122;

    // 0x141331ceb: shr r10, cl
    r10 = t123;

    // 0x141331cee: xor r10, r8
    r10 = t124;

    // 0x141331cf1: imul r10, rsi
    r10 = t125;

    // 0x141331cf5: xor r10, rax
    r10 = t126;

    // 0x141331d0a: sete al
    rax = t127;

    // 0x141331d0d: and eax, edx
    rax = t128;

    // 0x141331d0f: mov rsi, rax
    rsi = v5760;

    // 0x141331d20: imul rax, qword ptr [rbp - 0x90]
    rax = t129;

    // 0x141331d32: add rcx, rax
    rcx = t130;

    // 0x141331d35: mov rax, qword ptr [rbp - 0x28]
    rax = v2794;

    // 0x141331d39: imul rcx, rax
    rcx = t131;

    // 0x141331d65: add r11, rcx
    r11 = t132;

    // 0x141331d6f: add rbx, rcx
    rbx = t133;

    // 0x141331d91: mov rcx, rax
    rcx = v5909;

    // 0x141331d98: mov r8, rax
    r8 = v5909;

    // 0x141331dad: imul rdi, rsi
    rdi = t134;

    // 0x141331db1: mov rax, r13
    rax = v4271;

    // 0x141331dcc: sub r10, rdi
    r10 = t135;

    // 0x141331dcf: imul r10, rax
    r10 = v5993;

    // 0x141331dd3: add r10, rdi
    r10 = t136;

    // 0x141331dd6: sub r8, r10
    r8 = t137;

    // 0x141331de3: add rsi, r8
    rsi = t138;

    // 0x141331df3: mov rax, qword ptr [rbp - 0xb0]
    rax = v2844;

    // 0x141331dfd: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2792;

    // 0x141331e11: mov rax, qword ptr [rbp - 0x88]
    rax = v4143;

    // 0x141331e18: add rax, r8
    rax = t139;

    // 0x141331e1b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4175;

    // 0x141331e1f: lea r11, [r8 + rcx]
    r11 = t140;

    // 0x141331e23: mov rdi, qword ptr [rbp - 8]
    rdi = v3344;

    // 0x141331e27: add r8, rdi
    r8 = t141;

    // 0x141331e38: xor rdi, rbx
    rdi = t142;

    // 0x141331e3b: imul rdi, rbx
    rdi = t143;

    // 0x141331e3f: mov rcx, rdi
    rcx = v6106;

    // 0x141331e42: shr rcx, 0x3c
    rcx = t144;

    // 0x141331e46: mov r8, rdi
    r8 = v6106;

    // 0x141331e49: shr r8, 0x20
    r8 = t145;

    // 0x141331e4d: shr r8, cl
    r8 = t146;

    // 0x141331e50: mov r9, qword ptr [rbp - 0x68]
    r9 = v3502;

    // 0x141331e58: add rsi, r10
    rsi = v6005;

    // 0x141331e5b: xor r8, rdi
    r8 = t147;

    // 0x141331e5e: imul r8, rbx
    r8 = t148;

    // 0x141331e62: xor r8, qword ptr [rbp - 0x48]
    r8 = t149;

    // 0x141331e70: sub rdi, rsi
    rdi = t150;

    // 0x141331e7e: imul rdi, rcx
    rdi = v6169;

    // 0x141331e8c: add rcx, r8
    rcx = t151;

    // 0x141331e93: sub r8, rsi
    r8 = t152;

    // 0x141331e96: sub r8, rdi
    r8 = t153;

    // 0x141331ea3: add rbx, r8
    rbx = t154;

    // 0x141331eb0: mov r13, qword ptr [rbp - 0x60]
    r13 = v3657;

    // 0x141331eb4: xor r13, r15
    r13 = t155;

    // 0x141331eb7: imul r13, r15
    r13 = t156;

    // 0x141331ebb: mov rcx, r13
    rcx = v6252;

    // 0x141331ebe: shr rcx, 0x3c
    rcx = t157;

    // 0x141331ec2: mov r14, r13
    r14 = v6252;

    // 0x141331ec5: shr r14, 0x20
    r14 = t158;

    // 0x141331ec9: shr r14, cl
    r14 = t159;

    // 0x141331ecc: xor r14, r13
    r14 = t160;

    // 0x141331ecf: imul r14, r15
    r14 = t161;

    // 0x141331ed3: xor r14, qword ptr [rbp - 0x40]
    r14 = t162;

    // 0x141331ed7: mov r8, qword ptr [rbp - 0x70]
    r8 = v3637;

    // 0x141331edb: imul rbx, r8
    rbx = t163;

    // 0x141331edf: lea rcx, [rdi + rbx]
    rcx = t164;

    // 0x141331ee3: add rcx, rsi
    rcx = t165;

    // 0x141331ee6: mov r15, r14
    r15 = v6292;

    // 0x141331ee9: sub r15, rsi
    r15 = t166;

    // 0x141331eec: sub r15, rdi
    r15 = t167;

    // 0x141331eef: sub r15, rbx
    r15 = t168;

    // 0x141331efc: sub rsi, rcx
    rsi = t169;

    // 0x141331f07: sub r15, rsi
    r15 = v6333;

    // 0x141331f14: add rdi, r15
    rdi = t170;

    // 0x141331f17: add rcx, qword ptr [rbp - 0x98]
    rcx = t171;

    // 0x141331f1e: add rcx, rsi
    rcx = v6373;

    // 0x141331f2b: add rsi, rcx
    rsi = t172;

    // 0x141331f36: add rsi, rdi
    rsi = v6391;

    // 0x141331f4e: mov rbx, rcx
    rbx = v6432;

    // 0x141331f55: mov rdx, r9
    rdx = v6135;

    // 0x141331f58: mov r10, r9
    r10 = v6135;

    // 0x141331f5b: mov r13, qword ptr [rbp - 0x10]
    r13 = v5973;

    // 0x141331f5f: or r10, r13
    r10 = v6457;

    // 0x141331f62: mov rcx, r10
    rcx = v6459;

    // 0x141331f65: imul rcx, rax
    rcx = v6064;

    // 0x141331f69: sub r11, rcx
    r11 = t173;

    // 0x141331f6c: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v6177;

    // 0x141331f73: imul r11, rdi
    r11 = v6472;

    // 0x141331f77: sub rax, rcx
    rax = t174;

    // 0x141331f7a: sub rax, r11
    rax = t175;

    // 0x141331f7d: add rcx, rbx
    rcx = t176;

    // 0x141331f80: add rcx, r11
    rcx = t177;

    // 0x141331f83: mov r9, r8
    r9 = v6299;

    // 0x141331f86: mov r15, qword ptr [rbp - 0x78]
    r15 = v4038;

    // 0x141331f8a: or r9, r15
    r9 = v6518;

    // 0x141331f91: imul rax, r9
    rax = t178;

    // 0x141331f95: add rcx, rax
    rcx = t179;

    // 0x141331fab: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4690;

    // 0x141331fbf: mov r8, qword ptr [rbp - 0x118]
    r8 = v4156;

    // 0x141331fc6: imul rsi, r8
    rsi = t180;

    // 0x141331fca: sub rsi, rax
    rsi = t181;

    // 0x141331fd7: add rsi, rcx
    rsi = t182;

    // 0x141331fda: imul rsi, r13
    rsi = v6603;

    // 0x141331fde: add rsi, rax
    rsi = t183;

    // 0x141331fe1: sub r8, rsi
    r8 = t184;

    // 0x141331fe4: add r8, rcx
    r8 = t185;

    // 0x141331ff4: mov r11, rdi
    r11 = v6480;

    // 0x141331ff7: mov rbx, rdi
    rbx = v6480;

    // 0x141331ffd: mov rax, r13
    rax = v6457;

    // 0x14133200a: imul rdi, qword ptr [rbp - 0x20]
    rdi = t186;

    // 0x141332019: add r13, rdi
    r13 = t187;

    // 0x14133201c: imul r13, rax
    r13 = v6669;

    // 0x141332024: mov rax, rdx
    rax = v6453;

    // 0x141332027: or r11, rdx
    r11 = v6652;

    // 0x14133202a: or r11, r15
    r11 = v6694;

    // 0x14133202d: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3637;

    // 0x141332031: or r11, rdx
    r11 = t188;

    // 0x141332034: mov rcx, qword ptr [rbp - 8]
    rcx = v6196;

    // 0x141332038: imul rcx, rdx
    rcx = t189;

    // 0x141332040: sub rdi, r13
    rdi = t190;

    // 0x14133204d: add rcx, rdi
    rcx = t191;

    // 0x141332058: sub rdi, rcx
    rdi = v6734;

    // 0x141332065: add r13, rdi
    r13 = t192;

    // 0x141332068: imul r13, rbx
    r13 = v6777;

    // 0x14133206c: sub rdi, r13
    rdi = t193;

    // 0x141332079: add r15, rdi
    r15 = t194;

    // 0x14133207c: imul r15, rdx
    r15 = t195;

    // 0x141332080: or rdx, rax
    rdx = v6708;

    // 0x141332087: sub r9, rsi
    r9 = t196;

    // 0x14133208a: sub r9, rax
    r9 = v6822;

    // 0x141332097: add rcx, r9
    rcx = t197;

    // 0x14133209a: sub r8, rax
    r8 = v6631;

    // 0x14133209d: add rax, rsi
    rax = v6615;

    // 0x1413320a0: imul rcx, rbx
    rcx = v6840;

    // 0x1413320a4: sub r8, rcx
    r8 = t198;

    // 0x1413320a7: add rax, rcx
    rax = t199;

    // 0x1413320b4: add rcx, rax
    rcx = t200;

    // 0x1413320b7: mov r9, qword ptr [rbp - 0x38]
    r9 = v6522;

    // 0x1413320bb: imul r8, r9
    r8 = t201;

    // 0x1413320bf: add rcx, r8
    rcx = t202;

    // 0x1413320c7: mov rax, qword ptr [rbp - 0xe0]
    rax = v5798;

    // 0x1413320d3: mov rax, qword ptr [rbp - 0x60]
    rax = v3657;

    // 0x1413320d7: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4143;

    // 0x1413320de: sub rax, rcx
    rax = t203;

    // 0x1413320e1: imul rax, r11
    rax = t204;

    // 0x1413320e5: add rax, rcx
    rax = t205;

    // 0x1413320f0: mov rax, qword ptr [rbp - 0x128]
    rax = v4115;

    // 0x1413320ff: mov rax, qword ptr [rbp - 0xb0]
    rax = v2844;

    // 0x14133210d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4173;

    // 0x14133211e: add rcx, rsi
    rcx = v6992;

    // 0x141332124: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4731;

    // 0x14133212f: mov rax, r10
    rax = v6459;

    // 0x141332132: imul rax, rcx
    rax = v7002;

    // 0x141332139: add rsi, qword ptr [rbp - 0x30]
    rsi = v5335;

    // 0x141332147: imul rsi, rbx
    rsi = v7034;

    // 0x14133214e: add rax, rsi
    rax = v7058;

    // 0x141332151: imul rcx, r9
    rcx = t206;

    // 0x141332155: add rax, rcx
    rax = t207;

    // 0x14133216a: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4070;

    // 0x141332171: imul rax, rsi
    rax = t208;

    // 0x14133217f: add rcx, rax
    rcx = t209;

    // 0x141332182: imul rcx, qword ptr [rbp - 0x80]
    rcx = t210;

    // 0x141332199: imul rax, rsi
    rax = t211;

    // 0x1413321a7: add rcx, rax
    rcx = t212;

    // 0x1413321aa: imul rcx, qword ptr [rbp - 0x130]
    rcx = t213;

    // 0x1413321ba: or rdx, qword ptr [rbp - 0x138]
    rdx = t214;

    // 0x1413321cf: mov r8, qword ptr [rbp - 0x120]
    r8 = v4201;

    // 0x1413321d6: imul rcx, r8
    rcx = t215;

    // 0x1413321da: imul rdx, r8
    rdx = t216;

    // 0x1413321e8: imul rsi, rdx
    rsi = t217;

    // 0x1413321ec: add rsi, rcx
    rsi = t218;

    // 0x1413321f9: imul rcx, r8
    rcx = t219;

    // 0x1413321fd: imul rdx, rax
    rdx = t220;

    // 0x141332201: add rdx, rcx
    rdx = t221;

    // 0x141332204: mov r8, qword ptr [rbp - 0x78]
    r8 = v4038;

    // 0x14133220c: add rdx, rsi
    rdx = v7192;

    // 0x141332228: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5843;

    // 0x14133222f: imul rcx, r11
    rcx = t222;

    // 0x141332233: add rcx, rax
    rcx = t223;

    // 0x14133223e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6078;

    // 0x141332242: imul rcx, r11
    rcx = t224;

    // 0x141332246: add rcx, qword ptr [rbp - 0x48]
    rcx = t225;

    // 0x141332252: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5862;

    // 0x141332256: imul r10, rcx
    r10 = v7303;

    // 0x14133225a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5881;

    // 0x141332261: sub rdx, r10
    rdx = t226;

    // 0x141332264: imul rdx, rbx
    rdx = v7311;

    // 0x141332268: sub rcx, r10
    rcx = t227;

    // 0x14133226b: sub rcx, rdx
    rcx = t228;

    // 0x14133226e: imul rcx, r9
    rcx = t229;

    // 0x141332272: add r10, rax
    r10 = t230;

    // 0x141332275: add r10, rdx
    r10 = t231;

    // 0x141332278: add r10, rcx
    r10 = t232;

    // 0x14133228d: mov rdx, qword ptr [rbp - 8]
    rdx = v6719;

    // 0x141332291: sub rax, rdx
    rax = t233;

    // 0x14133229c: sub r14, rdx
    r14 = t234;

    // 0x14133229f: sub r14, rax
    r14 = v7394;

    // 0x1413322ac: add rcx, r14
    rcx = t235;

    // 0x1413322b7: add rdx, qword ptr [rbp - 0x98]
    rdx = t236;

    // 0x1413322be: add rdx, rax
    rdx = v7424;

    // 0x1413322cb: add rax, rdx
    rax = t237;

    // 0x1413322ce: add rax, rcx
    rax = v7442;

    // 0x1413322e3: imul rax, qword ptr [rbp - 0x20]
    rax = t238;

    // 0x1413322e8: sub rdi, r15
    rdi = t239;

    // 0x1413322f5: add rcx, rdi
    rcx = t240;

    // 0x1413322fc: add rax, qword ptr [rbp - 0xf0]
    rax = t241;

    // 0x141332303: add rax, qword ptr [rbp - 0x10]
    rax = t242;

    // 0x141332307: add rax, qword ptr [rbp - 0x40]
    rax = v7505;

    // 0x14133230b: add rax, r13
    rax = t243;

    // 0x14133230e: add rax, r15
    rax = t244;

    // 0x141332311: add rax, rcx
    rax = v7529;

    // 0x14133231e: add rcx, rax
    rcx = t245;

    // 0x141332321: add rcx, qword ptr [rbp - 0x50]
    rcx = t246;

    // 0x14133232c: pop rbp
    rbp = v2057;

    // 0x140427def: mov rsp, r12
    rsp = v6050;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6544;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6900;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6919;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6948;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6967;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7082;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7119;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7150;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7224;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7259;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7284;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7359;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140427dff: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t247;
    *(uint8_t*)0x7fff001fee4e = t248;
    *(uint8_t*)0x7fff001fee4d = t249;
    *(uint8_t*)0x7fff001fee4c = t250;
    *(uint8_t*)0x7fff001fee4b = t251;
    *(uint8_t*)0x7fff001fee4a = t252;
    *(uint8_t*)0x7fff001fee49 = t253;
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
    *(uint8_t*)0x7fff001fee77 = t254;
    *(uint8_t*)0x7fff001fee76 = t255;
    *(uint8_t*)0x7fff001fee75 = t256;
    *(uint8_t*)0x7fff001fee74 = t257;
    *(uint8_t*)0x7fff001fee73 = t258;
    *(uint8_t*)0x7fff001fee72 = t259;
    *(uint8_t*)0x7fff001fee71 = t260;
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
    *(uint8_t*)0x7fff001fee97 = t261;
    *(uint8_t*)0x7fff001fee96 = t262;
    *(uint8_t*)0x7fff001fee95 = t263;
    *(uint8_t*)0x7fff001fee94 = t264;
    *(uint8_t*)0x7fff001fee93 = t265;
    *(uint8_t*)0x7fff001fee92 = t266;
    *(uint8_t*)0x7fff001fee91 = t267;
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
    *(uint8_t*)0x7fff001feecf = t268;
    *(uint8_t*)0x7fff001feece = t269;
    *(uint8_t*)0x7fff001feecd = t270;
    *(uint8_t*)0x7fff001feecc = t271;
    *(uint8_t*)0x7fff001feecb = t272;
    *(uint8_t*)0x7fff001feeca = t273;
    *(uint8_t*)0x7fff001feec9 = t274;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t275;
    *(uint8_t*)0x7fff001fee26 = t276;
    *(uint8_t*)0x7fff001fee25 = t277;
    *(uint8_t*)0x7fff001fee24 = t278;
    *(uint8_t*)0x7fff001fee23 = t279;
    *(uint8_t*)0x7fff001fee22 = t280;
    *(uint8_t*)0x7fff001fee21 = t281;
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
    *(uint8_t*)0x7fff001fef2f = t282;
    *(uint8_t*)0x7fff001fef2e = t283;
    *(uint8_t*)0x7fff001fef2d = t284;
    *(uint8_t*)0x7fff001fef2c = t285;
    *(uint8_t*)0x7fff001fef2b = t286;
    *(uint8_t*)0x7fff001fef2a = t287;
    *(uint8_t*)0x7fff001fef29 = t288;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t289;
    *(uint8_t*)0x7fff001fef3e = t290;
    *(uint8_t*)0x7fff001fef3d = t291;
    *(uint8_t*)0x7fff001fef3c = t292;
    *(uint8_t*)0x7fff001fef3b = t293;
    *(uint8_t*)0x7fff001fef3a = t294;
    *(uint8_t*)0x7fff001fef39 = t295;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t296;
    *(uint8_t*)0x7fff001fef46 = t297;
    *(uint8_t*)0x7fff001fef45 = t298;
    *(uint8_t*)0x7fff001fef44 = t299;
    *(uint8_t*)0x7fff001fef43 = t300;
    *(uint8_t*)0x7fff001fef42 = t301;
    *(uint8_t*)0x7fff001fef41 = t302;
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
    *(uint8_t*)0x7fff001fef67 = t303;
    *(uint8_t*)0x7fff001fef66 = t304;
    *(uint8_t*)0x7fff001fef65 = t305;
    *(uint8_t*)0x7fff001fef64 = t306;
    *(uint8_t*)0x7fff001fef63 = t307;
    *(uint8_t*)0x7fff001fef62 = t308;
    *(uint8_t*)0x7fff001fef61 = t309;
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
    *(uint8_t*)0x7fff001fef97 = t310;
    *(uint8_t*)0x7fff001fef96 = t311;
    *(uint8_t*)0x7fff001fef95 = t312;
    *(uint8_t*)0x7fff001fef94 = t313;
    *(uint8_t*)0x7fff001fef93 = t314;
    *(uint8_t*)0x7fff001fef92 = t315;
    *(uint8_t*)0x7fff001fef91 = t316;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t317;
    *(uint8_t*)0x7fff001fef9e = t318;
    *(uint8_t*)0x7fff001fef9d = t319;
    *(uint8_t*)0x7fff001fef9c = t320;
    *(uint8_t*)0x7fff001fef9b = t321;
    *(uint8_t*)0x7fff001fef9a = t322;
    *(uint8_t*)0x7fff001fef99 = t323;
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
    *(uint8_t*)0x7fff001fefb7 = t324;
    *(uint8_t*)0x7fff001fefb6 = t325;
    *(uint8_t*)0x7fff001fefb5 = t326;
    *(uint8_t*)0x7fff001fefb4 = t327;
    *(uint8_t*)0x7fff001fefb3 = t328;
    *(uint8_t*)0x7fff001fefb2 = t329;
    *(uint8_t*)0x7fff001fefb1 = t330;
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

    // 0x14047c49e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142659cbb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142659ccc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141331317: push rbp
    *(uint8_t*)0x7fff001fee37 = t303;
    *(uint8_t*)0x7fff001fee36 = t304;
    *(uint8_t*)0x7fff001fee35 = t305;
    *(uint8_t*)0x7fff001fee34 = t306;
    *(uint8_t*)0x7fff001fee33 = t307;
    *(uint8_t*)0x7fff001fee32 = t308;
    *(uint8_t*)0x7fff001fee31 = t309;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141331351: cmp r12, rax
    *(bytes<0>*)<sym> = 0x3be2a0669bba7ae7;

    // 0x141331364: cmp r12, rax
    *(bytes<0>*)<sym> = 0x3be2a0669bba7ae8;

    // 0x141331371: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xff;
    *(uint8_t*)0x7fff001fed86 = 0xff;
    *(uint8_t*)0x7fff001fed85 = 0x80;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0xff;
    *(uint8_t*)0x7fff001fed82 = 0xe0;
    *(uint8_t*)0x7fff001fed81 = 0x10;
    *(uint64_t*)0x7fff001fed80 = v2844;

    // 0x141331385: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v2796;

    // 0x1413313a3: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2840;

    // 0x1413313b9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x184493e57963f230;

    // 0x1413313cc: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xd123f2658b5b45c4;

    // 0x1413313d2: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2975;

    // 0x14133144e: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x141331474: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3097;

    // 0x141331546: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t331;
    *(uint8_t*)0x7fff001fee2e = t332;
    *(uint8_t*)0x7fff001fee2d = t333;
    *(uint8_t*)0x7fff001fee2c = t334;
    *(uint8_t*)0x7fff001fee2b = t335;
    *(uint8_t*)0x7fff001fee2a = t336;
    *(uint8_t*)0x7fff001fee29 = t337;
    *(uint64_t*)0x7fff001fee28 = v3344;

    // 0x141331576: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t338;
    *(uint8_t*)0x7fff001fedee = t339;
    *(uint8_t*)0x7fff001feded = t340;
    *(uint8_t*)0x7fff001fedec = t341;
    *(uint8_t*)0x7fff001fedeb = t342;
    *(uint8_t*)0x7fff001fedea = t343;
    *(uint8_t*)0x7fff001fede9 = t344;
    *(uint64_t*)0x7fff001fede8 = v3382;

    // 0x14133158d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3502;

    // 0x141331591: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2956;

    // 0x1413315e1: cmp r11, rcx
    *(bytes<0>*)<sym> = t345;

    // 0x1413315ec: movzx ecx, bl
    *(bytes<0>*)<sym> = t346;
    *(bytes<0>*)<sym> = t347;

    // 0x1413315ef: and eax, ecx
    *(bytes<0>*)<sym> = t348;

    // 0x1413315f4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t349;
    *(uint8_t*)0x7fff001fedc6 = t350;
    *(uint8_t*)0x7fff001fedc5 = t351;
    *(uint8_t*)0x7fff001fedc4 = t352;
    *(uint8_t*)0x7fff001fedc3 = t353;
    *(uint8_t*)0x7fff001fedc2 = t354;
    *(uint8_t*)0x7fff001fedc1 = t355;
    *(uint64_t*)0x7fff001fedc0 = v3637;

    // 0x141331667: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t356;
    *(uint8_t*)0x7fff001fedd6 = t357;
    *(uint8_t*)0x7fff001fedd5 = t358;
    *(uint8_t*)0x7fff001fedd4 = t359;
    *(uint8_t*)0x7fff001fedd3 = t360;
    *(uint8_t*)0x7fff001fedd2 = t361;
    *(uint8_t*)0x7fff001fedd1 = t362;
    *(uint64_t*)0x7fff001fedd0 = v3657;

    // 0x14133169a: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t363;
    *(uint8_t*)0x7fff001fedf6 = t364;
    *(uint8_t*)0x7fff001fedf5 = t365;
    *(uint8_t*)0x7fff001fedf4 = t366;
    *(uint8_t*)0x7fff001fedf3 = t367;
    *(uint8_t*)0x7fff001fedf2 = t368;
    *(uint8_t*)0x7fff001fedf1 = t369;
    *(uint64_t*)0x7fff001fedf0 = v3746;

    // 0x141331714: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3989;

    // 0x14133171e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4007;

    // 0x141331728: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4025;

    // 0x141331732: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4038;

    // 0x141331740: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t370;
    *(uint8_t*)0x7fff001feda6 = t371;
    *(uint8_t*)0x7fff001feda5 = t372;
    *(uint8_t*)0x7fff001feda4 = t373;
    *(uint8_t*)0x7fff001feda3 = t374;
    *(uint8_t*)0x7fff001feda2 = t375;
    *(uint8_t*)0x7fff001feda1 = t376;
    *(uint64_t*)0x7fff001feda0 = v4070;

    // 0x141331762: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x141331771: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t377;
    *(uint8_t*)0x7fff001fed0e = t378;
    *(uint8_t*)0x7fff001fed0d = t379;
    *(uint8_t*)0x7fff001fed0c = t380;
    *(uint8_t*)0x7fff001fed0b = t381;
    *(uint8_t*)0x7fff001fed0a = t382;
    *(uint8_t*)0x7fff001fed09 = t383;
    *(uint64_t*)0x7fff001fed08 = v4115;

    // 0x14133177c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x70;
    *(uint8_t*)0x7fff001fed9e = 0xdc;
    *(uint8_t*)0x7fff001fed9d = 0x8e;
    *(uint8_t*)0x7fff001fed9c = 0xe8;
    *(uint8_t*)0x7fff001fed9b = 0xf8;
    *(uint8_t*)0x7fff001fed9a = 0x18;
    *(uint8_t*)0x7fff001fed99 = 0x2c;
    *(uint64_t*)0x7fff001fed98 = v4130;

    // 0x141331787: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t384;
    *(uint8_t*)0x7fff001fedae = t385;
    *(uint8_t*)0x7fff001fedad = t386;
    *(uint8_t*)0x7fff001fedac = t387;
    *(uint8_t*)0x7fff001fedab = t388;
    *(uint8_t*)0x7fff001fedaa = t389;
    *(uint8_t*)0x7fff001feda9 = t390;
    *(uint64_t*)0x7fff001feda8 = v4143;

    // 0x141331792: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t391;
    *(uint8_t*)0x7fff001fed1e = t392;
    *(uint8_t*)0x7fff001fed1d = t393;
    *(uint8_t*)0x7fff001fed1c = t394;
    *(uint8_t*)0x7fff001fed1b = t395;
    *(uint8_t*)0x7fff001fed1a = t396;
    *(uint8_t*)0x7fff001fed19 = t397;
    *(uint64_t*)0x7fff001fed18 = v4156;

    // 0x1413317b2: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t398;
    *(uint8_t*)0x7fff001fedb6 = t399;
    *(uint8_t*)0x7fff001fedb5 = t400;
    *(uint8_t*)0x7fff001fedb4 = t401;
    *(uint8_t*)0x7fff001fedb3 = t402;
    *(uint8_t*)0x7fff001fedb2 = t403;
    *(uint8_t*)0x7fff001fedb1 = t404;
    *(uint64_t*)0x7fff001fedb0 = v4175;

    // 0x1413317bd: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t405;
    *(uint8_t*)0x7fff001fed06 = t406;
    *(uint8_t*)0x7fff001fed05 = t407;
    *(uint8_t*)0x7fff001fed04 = t408;
    *(uint8_t*)0x7fff001fed03 = t409;
    *(uint8_t*)0x7fff001fed02 = t410;
    *(uint8_t*)0x7fff001fed01 = t411;
    *(uint64_t*)0x7fff001fed00 = v4188;

    // 0x1413317cb: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t412;
    *(uint8_t*)0x7fff001fed16 = t413;
    *(uint8_t*)0x7fff001fed15 = t414;
    *(uint8_t*)0x7fff001fed14 = t415;
    *(uint8_t*)0x7fff001fed13 = t416;
    *(uint8_t*)0x7fff001fed12 = t417;
    *(uint8_t*)0x7fff001fed11 = t418;
    *(uint64_t*)0x7fff001fed10 = v4201;

    // 0x1413317e0: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t419;
    *(uint8_t*)0x7fff001fee1e = t420;
    *(uint8_t*)0x7fff001fee1d = t421;
    *(uint8_t*)0x7fff001fee1c = t422;
    *(uint8_t*)0x7fff001fee1b = t423;
    *(uint8_t*)0x7fff001fee1a = t424;
    *(uint8_t*)0x7fff001fee19 = t425;
    *(uint64_t*)0x7fff001fee18 = v4216;

    // 0x1413317ee: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fecf7 = t405;
    *(uint8_t*)0x7fff001fecf6 = t406;
    *(uint8_t*)0x7fff001fecf5 = t407;
    *(uint8_t*)0x7fff001fecf4 = t408;
    *(uint8_t*)0x7fff001fecf3 = t409;
    *(uint8_t*)0x7fff001fecf2 = t410;
    *(uint8_t*)0x7fff001fecf1 = t411;
    *(uint64_t*)0x7fff001fecf0 = v4188;

    // 0x14133182e: mov qword ptr [rdi + rsi], rcx
    *(uint8_t*)0x7fff001fecf7 = t426;
    *(uint8_t*)0x7fff001fecf6 = t427;
    *(uint8_t*)0x7fff001fecf5 = t428;
    *(uint8_t*)0x7fff001fecf4 = t429;
    *(uint8_t*)0x7fff001fecf3 = t430;
    *(uint8_t*)0x7fff001fecf2 = t431;
    *(uint8_t*)0x7fff001fecf1 = t432;
    *(uint64_t*)0x7fff001fecf0 = v4169;

    // 0x141331869: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x7fff001fecf7 = t398;
    *(uint8_t*)0x7fff001fecf6 = t399;
    *(uint8_t*)0x7fff001fecf5 = t400;
    *(uint8_t*)0x7fff001fecf4 = t401;
    *(uint8_t*)0x7fff001fecf3 = t402;
    *(uint8_t*)0x7fff001fecf2 = t403;
    *(uint8_t*)0x7fff001fecf1 = t404;
    *(uint64_t*)0x7fff001fecf0 = v4175;

    // 0x1413318a5: mov qword ptr [rsi + rcx], rax
    *(uint64_t*)0x7fff001fecf0 = v4423;

    // 0x1413318e1: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x7fff001fecf7 = t433;
    *(uint8_t*)0x7fff001fecf6 = t434;
    *(uint8_t*)0x7fff001fecf5 = t435;
    *(uint8_t*)0x7fff001fecf4 = t436;
    *(uint8_t*)0x7fff001fecf3 = t437;
    *(uint8_t*)0x7fff001fecf2 = t438;
    *(uint8_t*)0x7fff001fecf1 = t439;
    *(uint64_t*)0x7fff001fecf0 = v4487;

    // 0x14133191d: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x7fff001fecf7 = t440;
    *(uint8_t*)0x7fff001fecf6 = t441;
    *(uint8_t*)0x7fff001fecf5 = t442;
    *(uint8_t*)0x7fff001fecf4 = t443;
    *(uint8_t*)0x7fff001fecf3 = t444;
    *(uint8_t*)0x7fff001fecf2 = t445;
    *(uint8_t*)0x7fff001fecf1 = t446;
    *(uint64_t*)0x7fff001fecf0 = v4551;

    // 0x141331955: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001fecf7 = t412;
    *(uint8_t*)0x7fff001fecf6 = t413;
    *(uint8_t*)0x7fff001fecf5 = t414;
    *(uint8_t*)0x7fff001fecf4 = t415;
    *(uint8_t*)0x7fff001fecf3 = t416;
    *(uint8_t*)0x7fff001fecf2 = t417;
    *(uint8_t*)0x7fff001fecf1 = t418;
    *(uint64_t*)0x7fff001fecf0 = v4201;

    // 0x14133198d: mov qword ptr [rsi + rcx], r11
    *(uint8_t*)0x7fff001fecf7 = t447;
    *(uint8_t*)0x7fff001fecf6 = t448;
    *(uint8_t*)0x7fff001fecf5 = t449;
    *(uint8_t*)0x7fff001fecf4 = t450;
    *(uint8_t*)0x7fff001fecf3 = t451;
    *(uint8_t*)0x7fff001fecf2 = t452;
    *(uint8_t*)0x7fff001fecf1 = t453;
    *(uint64_t*)0x7fff001fecf0 = v4214;

    // 0x1413319bb: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x37;
    *(uint8_t*)0x7fff001fed2d = 0xa0;
    *(uint8_t*)0x7fff001fed2c = 0x8;
    *(uint8_t*)0x7fff001fed2b = 0x84;
    *(uint8_t*)0x7fff001fed2a = 0x8a;
    *(uint8_t*)0x7fff001fed29 = 0x56;
    *(uint64_t*)0x7fff001fed28 = v4711;

    // 0x1413319cf: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xd8;
    *(uint8_t*)0x7fff001fed26 = 0x3b;
    *(uint8_t*)0x7fff001fed25 = 0xe2;
    *(uint8_t*)0x7fff001fed24 = 0x53;
    *(uint8_t*)0x7fff001fed23 = 0xc4;
    *(uint8_t*)0x7fff001fed22 = 0x69;
    *(uint8_t*)0x7fff001fed21 = 0xb5;
    *(uint64_t*)0x7fff001fed20 = v4731;

    // 0x1413319ee: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001fecf0 = v4701;

    // 0x1413319f5: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x27;
    *(uint8_t*)0x7fff001fed36 = 0xc4;
    *(uint8_t*)0x7fff001fed35 = 0x9d;
    *(uint8_t*)0x7fff001fed34 = 0xab;
    *(uint8_t*)0x7fff001fed33 = 0x3b;
    *(uint8_t*)0x7fff001fed32 = 0xb6;
    *(uint8_t*)0x7fff001fed31 = 0x3a;
    *(uint64_t*)0x7fff001fed30 = v4766;

    // 0x141331a2d: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v4171;

    // 0x141331a41: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x27;
    *(uint8_t*)0x7fff001fecf6 = 0xc4;
    *(uint8_t*)0x7fff001fecf5 = 0x9d;
    *(uint8_t*)0x7fff001fecf4 = 0xab;
    *(uint64_t*)0x7fff001fecf0 = v4785;

    // 0x141331a88: mov dword ptr [rsi + rax], ecx
    *(uint8_t*)0x7fff001fecf3 = 0x34;
    *(uint8_t*)0x7fff001fecf2 = 0xa;
    *(uint8_t*)0x7fff001fecf1 = 0x3b;
    *(uint32_t*)0x7fff001fecf0 = 0x340a3b70;

    // 0x141331aed: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4173;

    // 0x141331b86: cmp r10, r8
    *(bytes<0>*)<sym> = v5260;

    // 0x141331b8f: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141331ba1: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x98;
    *(uint8_t*)0x7fff001fee06 = 0x31;
    *(uint8_t*)0x7fff001fee05 = 0xca;
    *(uint8_t*)0x7fff001fee04 = 0xe2;
    *(uint8_t*)0x7fff001fee03 = 0x7b;
    *(uint8_t*)0x7fff001fee02 = 0xa3;
    *(uint8_t*)0x7fff001fee01 = 0x26;
    *(uint64_t*)0x7fff001fee00 = v5335;

    // 0x141331bd9: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0x98;
    *(uint8_t*)0x7fff001ff00e = 0x31;
    *(uint8_t*)0x7fff001ff00d = 0xca;
    *(uint8_t*)0x7fff001ff00c = 0xe2;
    *(uint8_t*)0x7fff001ff00b = 0x7b;
    *(uint8_t*)0x7fff001ff00a = 0xa3;
    *(uint8_t*)0x7fff001ff009 = 0x26;
    *(uint64_t*)0x7fff001ff008 = v5395;

    // 0x141331d02: cmp r10, rax
    *(bytes<0>*)<sym> = t454;

    // 0x141331d0d: and eax, edx
    *(bytes<0>*)<sym> = t455;

    // 0x141331d12: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t456;
    *(uint8_t*)0x7fff001fee16 = t457;
    *(uint8_t*)0x7fff001fee15 = t458;
    *(uint8_t*)0x7fff001fee14 = t459;
    *(uint8_t*)0x7fff001fee13 = t460;
    *(uint8_t*)0x7fff001fee12 = t461;
    *(uint8_t*)0x7fff001fee11 = t462;
    *(uint64_t*)0x7fff001fee10 = v5760;

    // 0x141331d3d: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t463;
    *(uint8_t*)0x7fff001fed56 = t464;
    *(uint8_t*)0x7fff001fed55 = t465;
    *(uint8_t*)0x7fff001fed54 = t466;
    *(uint8_t*)0x7fff001fed53 = t467;
    *(uint8_t*)0x7fff001fed52 = t468;
    *(uint8_t*)0x7fff001fed51 = t469;
    *(uint64_t*)0x7fff001fed50 = v5798;

    // 0x141331d51: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x69;
    *(uint8_t*)0x7fff001fed5e = 0x2a;
    *(uint8_t*)0x7fff001fed5d = 0x3e;
    *(uint8_t*)0x7fff001fed5c = 0xe4;
    *(uint8_t*)0x7fff001fed5b = 0x74;
    *(uint8_t*)0x7fff001fed5a = 0x8a;
    *(uint8_t*)0x7fff001fed59 = 0x1b;
    *(uint64_t*)0x7fff001fed58 = v5815;

    // 0x141331d68: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t470;
    *(uint8_t*)0x7fff001fed66 = t471;
    *(uint8_t*)0x7fff001fed65 = t472;
    *(uint8_t*)0x7fff001fed64 = t473;
    *(uint8_t*)0x7fff001fed63 = t474;
    *(uint8_t*)0x7fff001fed62 = t475;
    *(uint8_t*)0x7fff001fed61 = t476;
    *(uint64_t*)0x7fff001fed60 = v5843;

    // 0x141331d72: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t477;
    *(uint8_t*)0x7fff001fee1e = t478;
    *(uint8_t*)0x7fff001fee1d = t479;
    *(uint8_t*)0x7fff001fee1c = t480;
    *(uint8_t*)0x7fff001fee1b = t481;
    *(uint8_t*)0x7fff001fee1a = t482;
    *(uint8_t*)0x7fff001fee19 = t483;
    *(uint64_t*)0x7fff001fee18 = v5862;

    // 0x141331d79: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x48;
    *(uint8_t*)0x7fff001fed6e = 0x44;
    *(uint8_t*)0x7fff001fed6d = 0x3d;
    *(uint8_t*)0x7fff001fed6c = 0xcc;
    *(uint8_t*)0x7fff001fed6b = 0x44;
    *(uint8_t*)0x7fff001fed6a = 0x6a;
    *(uint8_t*)0x7fff001fed69 = 0x2f;
    *(uint64_t*)0x7fff001fed68 = v5881;

    // 0x141331db4: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x90;
    *(uint8_t*)0x7fff001fed76 = 0x5f;
    *(uint8_t*)0x7fff001fed75 = 0xc6;
    *(uint8_t*)0x7fff001fed74 = 0x77;
    *(uint8_t*)0x7fff001fed73 = 0xcd;
    *(uint8_t*)0x7fff001fed72 = 0xb5;
    *(uint8_t*)0x7fff001fed71 = 0xcb;
    *(uint64_t*)0x7fff001fed70 = v4690;

    // 0x141331dbe: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5973;

    // 0x141331e2a: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t484;
    *(uint8_t*)0x7fff001fee0e = t485;
    *(uint8_t*)0x7fff001fee0d = t486;
    *(uint8_t*)0x7fff001fee0c = t487;
    *(uint8_t*)0x7fff001fee0b = t488;
    *(uint8_t*)0x7fff001fee0a = t489;
    *(uint8_t*)0x7fff001fee09 = t490;
    *(uint64_t*)0x7fff001fee08 = v6078;

    // 0x141331e77: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6177;

    // 0x141331e8f: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t491;
    *(uint8_t*)0x7fff001fee2e = t492;
    *(uint8_t*)0x7fff001fee2d = t493;
    *(uint8_t*)0x7fff001fee2c = t494;
    *(uint8_t*)0x7fff001fee2b = t495;
    *(uint8_t*)0x7fff001fee2a = t496;
    *(uint8_t*)0x7fff001fee29 = t497;
    *(uint64_t*)0x7fff001fee28 = v6196;

    // 0x141331f39: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t498;
    *(uint8_t*)0x7fff001fede6 = t499;
    *(uint8_t*)0x7fff001fede5 = t500;
    *(uint8_t*)0x7fff001fede4 = t501;
    *(uint8_t*)0x7fff001fede3 = t502;
    *(uint8_t*)0x7fff001fede2 = t503;
    *(uint8_t*)0x7fff001fede1 = t504;
    *(uint64_t*)0x7fff001fede0 = v6403;

    // 0x141331f51: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xd7;
    *(uint8_t*)0x7fff001fedee = 0xbc;
    *(uint8_t*)0x7fff001feded = 0x61;
    *(uint8_t*)0x7fff001fedec = 0xcb;
    *(uint8_t*)0x7fff001fedeb = 0x3c;
    *(uint8_t*)0x7fff001fedea = 0x1e;
    *(uint8_t*)0x7fff001fede9 = 0x11;
    *(uint64_t*)0x7fff001fede8 = v6432;

    // 0x141331f8d: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t505;
    *(uint8_t*)0x7fff001fedfe = t506;
    *(uint8_t*)0x7fff001fedfd = t507;
    *(uint8_t*)0x7fff001fedfc = t508;
    *(uint8_t*)0x7fff001fedfb = t353;
    *(uint8_t*)0x7fff001fedfa = t354;
    *(uint8_t*)0x7fff001fedf9 = t355;
    *(uint64_t*)0x7fff001fedf8 = v6522;

    // 0x141331f98: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t498;
    *(uint8_t*)0x7fff001fee46 = t499;
    *(uint8_t*)0x7fff001fee45 = t500;
    *(uint8_t*)0x7fff001fee44 = t501;
    *(uint8_t*)0x7fff001fee43 = t502;
    *(uint8_t*)0x7fff001fee42 = t503;
    *(uint8_t*)0x7fff001fee41 = t504;
    *(uint64_t*)0x7fff001fee40 = v6403;

    // 0x141331f9c: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t509;
    *(uint8_t*)0x7fff001fee4e = t510;
    *(uint8_t*)0x7fff001fee4d = t511;
    *(uint8_t*)0x7fff001fee4c = t512;
    *(uint8_t*)0x7fff001fee4b = t513;
    *(uint8_t*)0x7fff001fee4a = t514;
    *(uint8_t*)0x7fff001fee49 = t515;
    *(uint64_t*)0x7fff001fee48 = v6544;

    // 0x141332020: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t516;
    *(uint8_t*)0x7fff001fee26 = t517;
    *(uint8_t*)0x7fff001fee25 = t518;
    *(uint8_t*)0x7fff001fee24 = t519;
    *(uint8_t*)0x7fff001fee23 = t520;
    *(uint8_t*)0x7fff001fee22 = t521;
    *(uint8_t*)0x7fff001fee21 = t522;
    *(uint64_t*)0x7fff001fee20 = v6677;

    // 0x14133203c: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t523;
    *(uint8_t*)0x7fff001fee2e = t524;
    *(uint8_t*)0x7fff001fee2d = t525;
    *(uint8_t*)0x7fff001fee2c = t526;
    *(uint8_t*)0x7fff001fee2b = t527;
    *(uint8_t*)0x7fff001fee2a = t528;
    *(uint8_t*)0x7fff001fee29 = t529;
    *(uint64_t*)0x7fff001fee28 = v6719;

    // 0x141332054: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6752;

    // 0x1413320c2: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t530;
    *(uint8_t*)0x7fff001fee76 = t531;
    *(uint8_t*)0x7fff001fee75 = t532;
    *(uint8_t*)0x7fff001fee74 = t533;
    *(uint8_t*)0x7fff001fee73 = t534;
    *(uint8_t*)0x7fff001fee72 = t535;
    *(uint8_t*)0x7fff001fee71 = t536;
    *(uint64_t*)0x7fff001fee70 = v6900;

    // 0x1413320ce: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t537;
    *(uint8_t*)0x7fff001fee8e = t538;
    *(uint8_t*)0x7fff001fee8d = t539;
    *(uint8_t*)0x7fff001fee8c = t540;
    *(uint8_t*)0x7fff001fee8b = t541;
    *(uint8_t*)0x7fff001fee8a = t542;
    *(uint8_t*)0x7fff001fee89 = t543;
    *(uint64_t*)0x7fff001fee88 = v6919;

    // 0x1413320e8: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t544;
    *(uint8_t*)0x7fff001feece = t545;
    *(uint8_t*)0x7fff001feecd = t546;
    *(uint8_t*)0x7fff001feecc = t547;
    *(uint8_t*)0x7fff001feecb = t548;
    *(uint8_t*)0x7fff001feeca = t549;
    *(uint8_t*)0x7fff001feec9 = t550;
    *(uint64_t*)0x7fff001feec8 = v6948;

    // 0x1413320f7: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t551;
    *(uint8_t*)0x7fff001fef2e = t552;
    *(uint8_t*)0x7fff001fef2d = t553;
    *(uint8_t*)0x7fff001fef2c = t554;
    *(uint8_t*)0x7fff001fef2b = t555;
    *(uint8_t*)0x7fff001fef2a = t556;
    *(uint8_t*)0x7fff001fef29 = t557;
    *(uint64_t*)0x7fff001fef28 = v6967;

    // 0x141332158: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t558;
    *(uint8_t*)0x7fff001fef36 = t559;
    *(uint8_t*)0x7fff001fef35 = t560;
    *(uint8_t*)0x7fff001fef34 = t561;
    *(uint8_t*)0x7fff001fef33 = t562;
    *(uint8_t*)0x7fff001fef32 = t563;
    *(uint8_t*)0x7fff001fef31 = t564;
    *(uint64_t*)0x7fff001fef30 = v7082;

    // 0x141332187: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t565;
    *(uint8_t*)0x7fff001fef3e = t566;
    *(uint8_t*)0x7fff001fef3d = t567;
    *(uint8_t*)0x7fff001fef3c = t568;
    *(uint8_t*)0x7fff001fef3b = t569;
    *(uint8_t*)0x7fff001fef3a = t570;
    *(uint8_t*)0x7fff001fef39 = t571;
    *(uint64_t*)0x7fff001fef38 = v7119;

    // 0x1413321b2: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t572;
    *(uint8_t*)0x7fff001fef46 = t573;
    *(uint8_t*)0x7fff001fef45 = t574;
    *(uint8_t*)0x7fff001fef44 = t575;
    *(uint8_t*)0x7fff001fef43 = t576;
    *(uint8_t*)0x7fff001fef42 = t577;
    *(uint8_t*)0x7fff001fef41 = t578;
    *(uint64_t*)0x7fff001fef40 = v7150;

    // 0x14133220f: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t579;
    *(uint8_t*)0x7fff001fef66 = t580;
    *(uint8_t*)0x7fff001fef65 = t581;
    *(uint8_t*)0x7fff001fef64 = t582;
    *(uint8_t*)0x7fff001fef63 = t583;
    *(uint8_t*)0x7fff001fef62 = t584;
    *(uint8_t*)0x7fff001fef61 = t585;
    *(uint64_t*)0x7fff001fef60 = v7224;

    // 0x141332236: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t586;
    *(uint8_t*)0x7fff001fef96 = t587;
    *(uint8_t*)0x7fff001fef95 = t588;
    *(uint8_t*)0x7fff001fef94 = t589;
    *(uint8_t*)0x7fff001fef93 = t590;
    *(uint8_t*)0x7fff001fef92 = t591;
    *(uint8_t*)0x7fff001fef91 = t592;
    *(uint64_t*)0x7fff001fef90 = v7259;

    // 0x14133224a: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t593;
    *(uint8_t*)0x7fff001fef9e = t594;
    *(uint8_t*)0x7fff001fef9d = t595;
    *(uint8_t*)0x7fff001fef9c = t596;
    *(uint8_t*)0x7fff001fef9b = t597;
    *(uint8_t*)0x7fff001fef9a = t598;
    *(uint8_t*)0x7fff001fef99 = t599;
    *(uint64_t*)0x7fff001fef98 = v7284;

    // 0x14133227b: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t600;
    *(uint8_t*)0x7fff001fefb6 = t601;
    *(uint8_t*)0x7fff001fefb5 = t602;
    *(uint8_t*)0x7fff001fefb4 = t603;
    *(uint8_t*)0x7fff001fefb3 = t604;
    *(uint8_t*)0x7fff001fefb2 = t605;
    *(uint8_t*)0x7fff001fefb1 = t606;
    *(uint64_t*)0x7fff001fefb0 = v7359;

    // 0x1413322d1: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t607;
    *(uint8_t*)0x7fff001fefde = t608;
    *(uint8_t*)0x7fff001fefdd = t609;
    *(uint8_t*)0x7fff001fefdc = t610;
    *(uint8_t*)0x7fff001fefdb = t611;
    *(uint8_t*)0x7fff001fefda = t612;
    *(uint8_t*)0x7fff001fefd9 = t613;
    *(uint64_t*)0x7fff001fefd8 = v7450;

    // 0x140427df2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x7d;
    *(uint64_t*)0x7fff001fee38 = 0x140427df7;

    // 0x140427dff: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x7e;
    *(uint64_t*)0x7fff001feff8 = 0x140427e03;

    // 0x9831cae27ba3261c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t614;
    *(uint8_t*)0x9831cae27ba3261c = t614;

    // 0x9831cae27ba3261e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t615;
    *(uint8_t*)0x9831cae27ba3261c = t615;

    // 0x9831cae27ba32620: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t616;
    *(uint8_t*)0x9831cae27ba3261c = t616;

    // 0x9831cae27ba32622: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t617;
    *(uint8_t*)0x9831cae27ba3261c = t617;

    // 0x9831cae27ba32624: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t618;
    *(uint8_t*)0x9831cae27ba3261c = t618;

    // 0x9831cae27ba32626: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t619;
    *(uint8_t*)0x9831cae27ba3261c = t619;

    // 0x9831cae27ba32628: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t620;
    *(uint8_t*)0x9831cae27ba3261c = t620;

    // 0x9831cae27ba3262a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t621;
    *(uint8_t*)0x9831cae27ba3261c = t621;

    // 0x9831cae27ba3262c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t622;
    *(uint8_t*)0x9831cae27ba3261c = t622;

    // 0x9831cae27ba3262e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t623;
    *(uint8_t*)0x9831cae27ba3261c = t623;

    // 0x9831cae27ba32630: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t624;
    *(uint8_t*)0x9831cae27ba3261c = t624;

    // 0x9831cae27ba32632: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t625;
    *(uint8_t*)0x9831cae27ba3261c = t625;

    // 0x9831cae27ba32634: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t626;
    *(uint8_t*)0x9831cae27ba3261c = t626;

    // 0x9831cae27ba32636: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t627;
    *(uint8_t*)0x9831cae27ba3261c = t627;

    // 0x9831cae27ba32638: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t628;
    *(uint8_t*)0x9831cae27ba3261c = t628;

    // 0x9831cae27ba3263a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t629;
    *(uint8_t*)0x9831cae27ba3261c = t629;

    // 0x9831cae27ba3263c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t630;
    *(uint8_t*)0x9831cae27ba3261c = t630;

    // 0x9831cae27ba3263e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t631;
    *(uint8_t*)0x9831cae27ba3261c = t631;

    // 0x9831cae27ba32640: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t632;
    *(uint8_t*)0x9831cae27ba3261c = t632;

    // 0x9831cae27ba32642: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t633;
    *(uint8_t*)0x9831cae27ba3261c = t633;

    // 0x9831cae27ba32644: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t634;
    *(uint8_t*)0x9831cae27ba3261c = t634;

    // 0x9831cae27ba32646: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t635;
    *(uint8_t*)0x9831cae27ba3261c = t635;

    // 0x9831cae27ba32648: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t636;
    *(uint8_t*)0x9831cae27ba3261c = t636;

    // 0x9831cae27ba3264a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t637;
    *(uint8_t*)0x9831cae27ba3261c = t637;

    // 0x9831cae27ba3264c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t638;
    *(uint8_t*)0x9831cae27ba3261c = t638;

    // 0x9831cae27ba3264e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t639;
    *(uint8_t*)0x9831cae27ba3261c = t639;

    // 0x9831cae27ba32650: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t640;
    *(uint8_t*)0x9831cae27ba3261c = t640;

    // 0x9831cae27ba32652: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t641;
    *(uint8_t*)0x9831cae27ba3261c = t641;

    // 0x9831cae27ba32654: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t642;
    *(uint8_t*)0x9831cae27ba3261c = t642;

    // 0x9831cae27ba32656: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t643;
    *(uint8_t*)0x9831cae27ba3261c = t643;

    // 0x9831cae27ba32658: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t644;
    *(uint8_t*)0x9831cae27ba3261c = t644;

    // 0x9831cae27ba3265a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t645;
    *(uint8_t*)0x9831cae27ba3261c = t645;

    // 0x9831cae27ba3265c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t646;
    *(uint8_t*)0x9831cae27ba3261c = t646;

    // 0x9831cae27ba3265e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t647;
    *(uint8_t*)0x9831cae27ba3261c = t647;

    // 0x9831cae27ba32660: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t648;
    *(uint8_t*)0x9831cae27ba3261c = t648;

    // 0x9831cae27ba32662: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t649;
    *(uint8_t*)0x9831cae27ba3261c = t649;

    // 0x9831cae27ba32664: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t650;
    *(uint8_t*)0x9831cae27ba3261c = t650;

    // 0x9831cae27ba32666: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t651;
    *(uint8_t*)0x9831cae27ba3261c = t651;

    // 0x9831cae27ba32668: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t652;
    *(uint8_t*)0x9831cae27ba3261c = t652;

    // 0x9831cae27ba3266a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t653;
    *(uint8_t*)0x9831cae27ba3261c = t653;

    // 0x9831cae27ba3266c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t654;
    *(uint8_t*)0x9831cae27ba3261c = t654;

    // 0x9831cae27ba3266e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t655;
    *(uint8_t*)0x9831cae27ba3261c = t655;

    // 0x9831cae27ba32670: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t656;
    *(uint8_t*)0x9831cae27ba3261c = t656;
```
