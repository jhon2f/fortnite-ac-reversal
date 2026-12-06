# Devirtualized pseudocode — chain driver_14042d2bd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042d2bd` |
| seed | `0x3e4111508efa5ecc` |
| insns_emulated | `3666` |
| expected_insns | `988` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a38` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 976 |
| raw mem_writes | 6286 |
| stmts after lifting | 2188 |
| constant-only writes before fold | 1089 |
| constant-only writes after fold  | 1089 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 556 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a3a
```

## CSE common sub-expressions

```
    t1 = (v2862 & v2860)
    t2 = (0x598 + v2792)
    t3 = (v2871 & v2860)
    t4 = (v2880 >> 0x28)
    t5 = zext<?>(v2897)
    t6 = (v2898 << 0x28)
    t7 = (v2873 - v2913)
    t8 = (v2915 + v2906)
    t9 = (v2933 + v2057)
   t10 = (v3635 - v3157)
   t11 = (v3637 - v3628)
   t12 = (v3653 + v3645)
   t13 = (v3663 + v3628)
   t14 = (v3688 - v3678)
   t15 = (v3703 + v3695)
   t16 = (v3719 - v3678)
   t17 = (v3726 - v3713)
   t18 = (v3742 + v3734)
   t19 = (v3678 + v3157)
   t20 = (v3752 + v3713)
   t21 = (v3760 + v3768)
   t22 = (v4583 ^ v4579)
   t23 = (v4585 * v4579)
   t24 = (v4596 >> 0x3c)
   t25 = (v4605 >> 0x20)
   t26 = (v4607 >> (zext<64>(extract<7:0>(v4598)) & 0x3f))
   t27 = (v4623 ^ v4621)
   t28 = (v4625 * v4621)
   t29 = (v4636 >> 0x3c)
   t30 = (v4645 >> 0x20)
   t31 = (v4647 >> (zext<64>(extract<7:0>(v4638)) & 0x3f))
   t32 = (v4614 ^ v4592)
   t33 = (v4661 * v4579)
   t34 = (v4654 ^ v4632)
   t35 = (v4672 * v4621)
   t36 = (v4685 ^ v4683)
   t37 = (v4687 * v4683)
   t38 = (v4698 >> 0x3c)
   t39 = (v4707 >> 0x20)
   t40 = (v4709 >> (zext<64>(extract<7:0>(v4700)) & 0x3f))
   t41 = (v4716 ^ v4694)
   t42 = (v4723 * v4683)
   t43 = (v4730 ^ v4679)
   t44 = (v4743 ^ v4741)
   t45 = (v4745 * v4741)
   t46 = (v4756 >> 0x3c)
   t47 = (v4765 >> 0x20)
   t48 = (v4767 >> (zext<64>(extract<7:0>(v4758)) & 0x3f))
   t49 = (v4781 ^ v4734)
   t50 = (v4774 ^ v4752)
   t51 = (v4790 * v4741)
   t52 = (v4797 ^ v4679)
   t53 = (v4808 ^ v4801)
   t54 = (v4668 ^ v4679)
   t55 = (v4835 + v4817)
   t56 = (v4810 | v4783)
   t57 = concat(0x0, ((v4857 == 1) ? 0x1 : 0x0))
   t58 = (v4863 ^ v4861)
   t59 = (v4865 * v4861)
   t60 = (v4876 >> 0x3c)
   t61 = (v4885 >> 0x20)
   t62 = (v4887 >> (zext<64>(extract<7:0>(v4878)) & 0x3f))
   t63 = (v4894 ^ v4872)
   t64 = (v4901 * v4861)
   t65 = (v4908 ^ v4679)
   t66 = concat(0x0, ((v4927 == 1) ? 0x1 : 0x0))
   t67 = zext<?>(v4933)
   t68 = (v4958 ^ v4954)
   t69 = (v4960 * v4954)
   t70 = (v4971 >> 0x3c)
   t71 = (v4980 >> 0x20)
   t72 = (v4982 >> (zext<64>(extract<7:0>(v4973)) & 0x3f))
   t73 = (v4989 ^ v4967)
   t74 = (v5005 ^ v5003)
   t75 = (v5007 * v5003)
   t76 = (v5018 >> 0x3c)
   t77 = (v5027 >> 0x20)
   t78 = (v5029 >> (zext<64>(extract<7:0>(v5020)) & 0x3f))
   t79 = (v4996 * v4954)
   t80 = (v5036 ^ v5014)
   t81 = (v5047 * v5003)
   t82 = (v5043 ^ v5054)
   t83 = (v5067 ^ v5065)
   t84 = (v5069 * v5065)
   t85 = (v5080 >> 0x3c)
   t86 = (v5089 >> 0x20)
   t87 = (v5091 >> (zext<64>(extract<7:0>(v5082)) & 0x3f))
   t88 = (v5105 ^ v5058)
   t89 = (v5098 ^ v5076)
   t90 = (v5114 * v5065)
   t91 = (v5121 ^ v5054)
   t92 = (v5132 ^ v5125)
   t93 = (v5134 | v5107)
   t94 = (v5150 ^ v5148)
   t95 = (v5154 * v5148)
   t96 = (v5165 >> 0x3c)
   t97 = (v5174 >> 0x20)
   t98 = (v5176 >> (zext<64>(extract<7:0>(v5167)) & 0x3f))
   t99 = (v5183 ^ v5161)
  t100 = (v5190 * v5148)
  t101 = (v5197 ^ v5054)
  t102 = (v5208 ^ v5201)
  t103 = (v4837 * v4941)
  t104 = (v5234 - v5217)
  t105 = (v5210 | v5141)
  t106 = concat(0x0, ((v5266 == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v5272)
  t108 = (v5295 ^ v5293)
  t109 = (v5297 * v5293)
  t110 = (v5308 >> 0x3c)
  t111 = (v5317 >> 0x20)
  t112 = (v5319 >> (zext<64>(extract<7:0>(v5310)) & 0x3f))
  t113 = (v5326 ^ v5304)
  t114 = (v5333 * v5293)
  t115 = (v5340 ^ v5054)
  t116 = (v5257 + v5217)
  t117 = (v5370 - v5362)
  t118 = (v5380 + v5372)
  t119 = (v5394 ^ v5390)
  t120 = (v5396 * v5390)
  t121 = (v5407 >> 0x3c)
  t122 = (v5416 >> 0x20)
  t123 = (v5418 >> (zext<64>(extract<7:0>(v5409)) & 0x3f))
  t124 = (v5382 * v5280)
  t125 = (v5432 + v5362)
  t126 = (v5425 ^ v5403)
  t127 = (v5444 * v5390)
  t128 = (v5457 ^ v5455)
  t129 = (v5461 * v5455)
  t130 = (v5472 >> 0x3c)
  t131 = (v5481 >> 0x20)
  t132 = (v5483 >> (zext<64>(extract<7:0>(v5474)) & 0x3f))
  t133 = (v5490 ^ v5468)
  t134 = (v5497 * v5455)
  t135 = (v5504 ^ v5451)
  t136 = (v5517 ^ v5515)
  t137 = (v5519 * v5515)
  t138 = (v5530 >> 0x3c)
  t139 = (v5539 >> 0x20)
  t140 = (v5541 >> (zext<64>(extract<7:0>(v5532)) & 0x3f))
  t141 = (v5555 ^ v5508)
  t142 = (v5548 ^ v5526)
  t143 = (v5564 * v5515)
  t144 = (v5571 ^ v5451)
  t145 = (v5582 ^ v5575)
  t146 = (v5602 - v5436)
  t147 = (v5584 | v5557)
  t148 = concat(extract<63:8>(v5631), ((v5636 == 1) ? 0x1 : 0x0))
  t149 = concat(extract<63:8>(v5631), (((v5636 == 1) ? 0x1 : 0x0) & 0x1))
  t150 = (v5651 ^ v5647)
  t151 = (v5653 * v5647)
  t152 = (v5664 >> 0x3c)
  t153 = (v5673 >> 0x20)
  t154 = (v5675 >> (zext<64>(extract<7:0>(v5666)) & 0x3f))
  t155 = (v5682 ^ v5660)
  t156 = (v5689 * v5647)
  t157 = (v5696 ^ v5451)
  t158 = concat(0x0, ((v5715 == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v5722)
  t160 = zext<?>(v5725)
  t161 = (v5748 ^ v5746)
  t162 = (v5750 * v5746)
  t163 = (v5761 >> 0x3c)
  t164 = (v5770 >> 0x20)
  t165 = (v5772 >> (zext<64>(extract<7:0>(v5763)) & 0x3f))
  t166 = (v5779 ^ v5757)
  t167 = (v5786 * v5746)
  t168 = (v5793 ^ v5451)
  t169 = (v5815 - v5436)
  t170 = (v5817 - v5629)
  t171 = (v5846 + v5825)
  t172 = (v5848 * v5733)
  t173 = (v5833 + v6043)
  t174 = (v6060 + v5436)
  t175 = (v6070 - v6062)
  t176 = (v6267 - v5436)
  t177 = (v6274 - v5629)
  t178 = (v6282 - v6043)
  t179 = (v6290 - v6093)
  t180 = (v6306 + v6298)
  t181 = (v6062 + v3092)
  t182 = (v6316 + v6093)
  t183 = (v6332 + v6324)
  t184 = (v6407 | v5244)
  t185 = (v6416 | v4934)
  t186 = (v6418 * v6399)
  t187 = (v6437 - v6429)
  t188 = (v6425 + v6449)
  t189 = (v6399 - v6479)
  t190 = -(v6429)
  t191 = (v6429 + v6449)
  t192 = (v6495 - v6449)
  t193 = (v6519 * v6521)
  t194 = (v6503 + v6523)
  t195 = (v6511 - v6523)
  t196 = (v6487 - v6523)
  t197 = (v6527 + v6553)
  t198 = (v6565 - v6553)
  t199 = (v6615 - v6613)
  t200 = (v6625 * v6617)
  t201 = (v6633 - v6613)
  t202 = (v6640 - v6627)
  t203 = (v6656 + v6648)
  t204 = (v6666 + v6627)
  t205 = (v6680 - v6672)
  t206 = (v6690 * v6521)
  t207 = (v6672 + v6692)
  t208 = (v6682 - v6692)
  t209 = (v6714 + v6698)
  t210 = -(v6698)
  t211 = (v6716 + v6732)
  t212 = (v6746 - v6732)
  t213 = (v6875 & v6885)
  t214 = (v6864 >> 0x28)
  t215 = zext<?>(v6917)
  t216 = zext<?>(v6933)
  t217 = zext<?>(v6957)
  t218 = (v6958 << 0x28)
  t219 = (v6980 - v6973)
  t220 = (v6992 * v6409)
  t221 = (v7000 - v6990)
  t222 = (v7007 - v6994)
  t223 = (v7023 + v7015)
  t224 = (v7033 + v6994)
  t225 = (v6982 - v7037)
  t226 = (v7053 * v6696)
  t227 = (v7037 + v7057)
  t228 = (v7045 - v7057)
  t229 = (v6990 + v7061)
  t230 = -(v7061)
  t231 = (v7077 + v7095)
  t232 = (v7107 - v7095)
  t233 = (v7142 | v7055)
  t234 = (v7169 * v7163)
  t235 = (v7177 + v7167)
  t236 = (v7209 + v7211)
  t237 = (v7215 - v7213)
  t238 = (v7225 + v7217)
  t239 = (v7227 * v6409)
  t240 = (v7251 * v7239)
  t241 = (v7257 - v7253)
  t242 = (v7273 + v7265)
  t243 = (v7285 + v7253)
  t244 = (v7239 - v7289)
  t245 = (v7305 * v7055)
  t246 = (v7289 + v7309)
  t247 = (v7297 - v7309)
  t248 = -(v7313)
  t249 = (v7331 + v7347)
  t250 = (v7321 - v7347)
  t251 = (v7392 - v7211)
  t252 = (v7394 - v7247)
  t253 = (v7412 + v7410)
  t254 = (v7247 + v7213)
  t255 = (v7430 + v7422)
  t256 = (v7414 * v7307)
  t257 = (v7432 + v7440)
  t258 = (v7463 + v5344)
  t259 = (v7465 * v7495)
  t260 = (v7487 + v7497)
  t261 = (v7520 * v7522)
  t262 = (v7528 * v7522)
  t263 = (v7534 + v7530)
  t264 = (v7530 - v7544)
  t265 = (v7556 + v7548)
  t266 = (v7558 * v7495)
  t267 = (v7548 - v7566)
  t268 = (v7578 + v7570)
  t269 = (v7570 - v7588)
  t270 = (v7600 + v7592)
  t271 = (v7602 * v7307)
  t272 = (v7592 - v7610)
  t273 = (v7622 + v7614)
  t274 = (v7614 - v7632)
  t275 = (v7644 + v7636)
  t276 = (v7524 + v7473)
  t277 = (v7658 + v7544)
  t278 = (v7666 + v7566)
  t279 = (v7674 + v7588)
  t280 = (v7682 + v7610)
  t281 = (v7690 + v7632)
  t282 = (v7714 + v7706)
  t283 = (v7716 + v6378)
  t284 = (v7900 * v7898)
  t285 = (v7906 >> 0x20)
  t286 = (v7915 >> 0x3c)
  t287 = (v7908 >> (zext<64>(extract<7:0>(v7917)) & 0x3f))
  t288 = (v7924 ^ v7902)
  t289 = (v7933 * v7898)
  t290 = (v7940 ^ v7894)
  t291 = (v7896 << 0x30)
  t292 = (v7951 | v7790)
  t293 = (v7965 * v7944)
  t294 = -(v7967)
  t295 = (v7983 * v7944)
  t296 = (v7989 ^ v7894)
  t297 = (v7991 ^ v7985)
  t298 = (v8005 * v7944)
  t299 = (v8011 - v8007)
  t300 = extract<63:56>(v2048)
  t301 = extract<55:48>(v2048)
  t302 = extract<47:40>(v2048)
  t303 = extract<39:32>(v2048)
  t304 = extract<31:24>(v2048)
  t305 = extract<23:16>(v2048)
  t306 = extract<15:8>(v2048)
  t307 = extract<63:56>(v2050)
  t308 = extract<55:48>(v2050)
  t309 = extract<47:40>(v2050)
  t310 = extract<39:32>(v2050)
  t311 = extract<31:24>(v2050)
  t312 = extract<23:16>(v2050)
  t313 = extract<15:8>(v2050)
  t314 = extract<63:56>(v2054)
  t315 = extract<55:48>(v2054)
  t316 = extract<47:40>(v2054)
  t317 = extract<39:32>(v2054)
  t318 = extract<31:24>(v2054)
  t319 = extract<23:16>(v2054)
  t320 = extract<15:8>(v2054)
  t321 = extract<63:56>(v2058)
  t322 = extract<55:48>(v2058)
  t323 = extract<47:40>(v2058)
  t324 = extract<39:32>(v2058)
  t325 = extract<31:24>(v2058)
  t326 = extract<23:16>(v2058)
  t327 = extract<15:8>(v2058)
  t328 = extract<63:56>(v2056)
  t329 = extract<55:48>(v2056)
  t330 = extract<47:40>(v2056)
  t331 = extract<39:32>(v2056)
  t332 = extract<31:24>(v2056)
  t333 = extract<23:16>(v2056)
  t334 = extract<15:8>(v2056)
  t335 = extract<63:56>(v2051)
  t336 = extract<55:48>(v2051)
  t337 = extract<47:40>(v2051)
  t338 = extract<39:32>(v2051)
  t339 = extract<31:24>(v2051)
  t340 = extract<23:16>(v2051)
  t341 = extract<15:8>(v2051)
  t342 = extract<63:56>(v2053)
  t343 = extract<55:48>(v2053)
  t344 = extract<47:40>(v2053)
  t345 = extract<39:32>(v2053)
  t346 = extract<31:24>(v2053)
  t347 = extract<23:16>(v2053)
  t348 = extract<15:8>(v2053)
  t349 = extract<63:56>(v2055)
  t350 = extract<55:48>(v2055)
  t351 = extract<47:40>(v2055)
  t352 = extract<39:32>(v2055)
  t353 = extract<31:24>(v2055)
  t354 = extract<23:16>(v2055)
  t355 = extract<15:8>(v2055)
  t356 = extract<63:56>(v2057)
  t357 = extract<55:48>(v2057)
  t358 = extract<47:40>(v2057)
  t359 = extract<39:32>(v2057)
  t360 = extract<31:24>(v2057)
  t361 = extract<23:16>(v2057)
  t362 = extract<15:8>(v2057)
  t363 = extract<63:56>(v2403)
  t364 = extract<55:48>(v2403)
  t365 = extract<47:40>(v2403)
  t366 = extract<39:32>(v2403)
  t367 = extract<31:24>(v2403)
  t368 = extract<23:16>(v2403)
  t369 = extract<15:8>(v2403)
  t370 = extract<63:56>(v2059)
  t371 = extract<55:48>(v2059)
  t372 = extract<47:40>(v2059)
  t373 = extract<39:32>(v2059)
  t374 = extract<31:24>(v2059)
  t375 = extract<23:16>(v2059)
  t376 = extract<15:8>(v2059)
  t377 = extract<63:56>(v2049)
  t378 = extract<55:48>(v2049)
  t379 = extract<47:40>(v2049)
  t380 = extract<39:32>(v2049)
  t381 = extract<31:24>(v2049)
  t382 = extract<23:16>(v2049)
  t383 = extract<15:8>(v2049)
  t384 = extract<63:56>(v2792)
  t385 = extract<55:48>(v2792)
  t386 = extract<47:40>(v2792)
  t387 = extract<39:32>(v2792)
  t388 = extract<31:24>(v2792)
  t389 = extract<23:16>(v2792)
  t390 = extract<15:8>(v2792)
  t391 = (v2873 - v2864)
  t392 = (extract<31:0>(v2882) + zext<?>(v2891))
  t393 = extract<63:56>(v2940)
  t394 = extract<55:48>(v2940)
  t395 = extract<47:40>(v2940)
  t396 = extract<39:32>(v2940)
  t397 = extract<31:24>(v2940)
  t398 = extract<23:16>(v2940)
  t399 = extract<15:8>(v2940)
  t400 = extract<63:56>(v3105)
  t401 = extract<55:48>(v3105)
  t402 = extract<47:40>(v3105)
  t403 = extract<39:32>(v3105)
  t404 = extract<31:24>(v3105)
  t405 = extract<23:16>(v3105)
  t406 = extract<15:8>(v3105)
  t407 = extract<63:56>(v3118)
  t408 = extract<55:48>(v3118)
  t409 = extract<47:40>(v3118)
  t410 = extract<39:32>(v3118)
  t411 = extract<31:24>(v3118)
  t412 = extract<23:16>(v3118)
  t413 = extract<15:8>(v3118)
  t414 = extract<63:56>(v3144)
  t415 = extract<55:48>(v3144)
  t416 = extract<47:40>(v3144)
  t417 = extract<39:32>(v3144)
  t418 = extract<31:24>(v3144)
  t419 = extract<23:16>(v3144)
  t420 = extract<15:8>(v3144)
  t421 = extract<63:56>(v3159)
  t422 = extract<55:48>(v3159)
  t423 = extract<47:40>(v3159)
  t424 = extract<39:32>(v3159)
  t425 = extract<31:24>(v3159)
  t426 = extract<23:16>(v3159)
  t427 = extract<15:8>(v3159)
  t428 = extract<63:56>(v3176)
  t429 = extract<55:48>(v3176)
  t430 = extract<47:40>(v3176)
  t431 = extract<39:32>(v3176)
  t432 = extract<31:24>(v3176)
  t433 = extract<23:16>(v3176)
  t434 = extract<15:8>(v3176)
  t435 = extract<63:56>(v3189)
  t436 = extract<55:48>(v3189)
  t437 = extract<47:40>(v3189)
  t438 = extract<39:32>(v3189)
  t439 = extract<31:24>(v3189)
  t440 = extract<23:16>(v3189)
  t441 = extract<15:8>(v3189)
  t442 = extract<63:56>(v3202)
  t443 = extract<55:48>(v3202)
  t444 = extract<47:40>(v3202)
  t445 = extract<39:32>(v3202)
  t446 = extract<31:24>(v3202)
  t447 = extract<23:16>(v3202)
  t448 = extract<15:8>(v3202)
  t449 = extract<63:56>(v3174)
  t450 = extract<55:48>(v3174)
  t451 = extract<47:40>(v3174)
  t452 = extract<39:32>(v3174)
  t453 = extract<31:24>(v3174)
  t454 = extract<23:16>(v3174)
  t455 = extract<15:8>(v3174)
  t456 = extract<63:56>(v3772)
  t457 = extract<55:48>(v3772)
  t458 = extract<47:40>(v3772)
  t459 = extract<39:32>(v3772)
  t460 = extract<31:24>(v3772)
  t461 = extract<23:16>(v3772)
  t462 = extract<15:8>(v3772)
  t463 = extract<63:56>(v4817)
  t464 = extract<55:48>(v4817)
  t465 = extract<47:40>(v4817)
  t466 = extract<39:32>(v4817)
  t467 = extract<31:24>(v4817)
  t468 = extract<23:16>(v4817)
  t469 = extract<15:8>(v4817)
  t470 = (v4912 - v4919)
  t471 = (extract<31:0>(v4931) & extract<31:0>(v4859))
  t472 = extract<63:56>(v4934)
  t473 = extract<55:48>(v4934)
  t474 = extract<47:40>(v4934)
  t475 = extract<39:32>(v4934)
  t476 = extract<31:24>(v4933)
  t477 = extract<23:16>(v4933)
  t478 = extract<15:8>(v4933)
  t479 = (extract<31:0>(v5270) & 0x1)
  t480 = extract<63:56>(v5273)
  t481 = extract<55:48>(v5273)
  t482 = extract<47:40>(v5273)
  t483 = extract<39:32>(v5273)
  t484 = extract<31:24>(v5272)
  t485 = extract<23:16>(v5272)
  t486 = extract<15:8>(v5272)
  t487 = extract<63:56>(v5344)
  t488 = extract<55:48>(v5344)
  t489 = extract<47:40>(v5344)
  t490 = extract<39:32>(v5344)
  t491 = extract<31:24>(v5344)
  t492 = extract<23:16>(v5344)
  t493 = extract<15:8>(v5344)
  t494 = (v5700 - v5707)
  t495 = (((v5636 == 1) ? 0x1 : 0x0) & 0x1)
  t496 = zext<?>(v5721)
  t497 = (extract<31:0>(v5719) & v5722)
  t498 = extract<63:56>(v5726)
  t499 = extract<55:48>(v5726)
  t500 = extract<47:40>(v5726)
  t501 = extract<39:32>(v5726)
  t502 = extract<31:24>(v5725)
  t503 = extract<23:16>(v5725)
  t504 = extract<15:8>(v5725)
  t505 = extract<63:56>(v5797)
  t506 = extract<55:48>(v5797)
  t507 = extract<47:40>(v5797)
  t508 = extract<39:32>(v5797)
  t509 = extract<31:24>(v5797)
  t510 = extract<23:16>(v5797)
  t511 = extract<15:8>(v5797)
  t512 = extract<63:56>(v5629)
  t513 = extract<55:48>(v5629)
  t514 = extract<47:40>(v5629)
  t515 = extract<39:32>(v5629)
  t516 = extract<31:24>(v5629)
  t517 = extract<23:16>(v5629)
  t518 = extract<15:8>(v5629)
  t519 = extract<63:56>(v6378)
  t520 = extract<55:48>(v6378)
  t521 = extract<47:40>(v6378)
  t522 = extract<39:32>(v6378)
  t523 = extract<31:24>(v6378)
  t524 = extract<23:16>(v6378)
  t525 = extract<15:8>(v6378)
  t526 = extract<63:56>(v6581)
  t527 = extract<55:48>(v6581)
  t528 = extract<47:40>(v6581)
  t529 = extract<39:32>(v6581)
  t530 = extract<31:24>(v6581)
  t531 = extract<23:16>(v6581)
  t532 = extract<15:8>(v6581)
  t533 = extract<63:56>(v6762)
  t534 = extract<55:48>(v6762)
  t535 = extract<47:40>(v6762)
  t536 = extract<39:32>(v6762)
  t537 = extract<31:24>(v6762)
  t538 = extract<23:16>(v6762)
  t539 = extract<15:8>(v6762)
  t540 = extract<31:0>(v6901)
  t541 = (extract<31:0>(v6901) + zext<?>(v6927))
  t542 = (v6933 - (v6917 + zext<?>(v6951)))
  t543 = extract<63:56>(v7121)
  t544 = extract<55:48>(v7121)
  t545 = extract<47:40>(v7121)
  t546 = extract<39:32>(v7121)
  t547 = extract<31:24>(v7121)
  t548 = extract<23:16>(v7121)
  t549 = extract<15:8>(v7121)
  t550 = extract<63:56>(v7181)
  t551 = extract<55:48>(v7181)
  t552 = extract<47:40>(v7181)
  t553 = extract<39:32>(v7181)
  t554 = extract<31:24>(v7181)
  t555 = extract<23:16>(v7181)
  t556 = extract<15:8>(v7181)
  t557 = extract<63:56>(v7373)
  t558 = extract<55:48>(v7373)
  t559 = extract<47:40>(v7373)
  t560 = extract<39:32>(v7373)
  t561 = extract<31:24>(v7373)
  t562 = extract<23:16>(v7373)
  t563 = extract<15:8>(v7373)
  t564 = extract<63:56>(v7444)
  t565 = extract<55:48>(v7444)
  t566 = extract<47:40>(v7444)
  t567 = extract<39:32>(v7444)
  t568 = extract<31:24>(v7444)
  t569 = extract<23:16>(v7444)
  t570 = extract<15:8>(v7444)
  t571 = extract<63:56>(v7501)
  t572 = extract<55:48>(v7501)
  t573 = extract<47:40>(v7501)
  t574 = extract<39:32>(v7501)
  t575 = extract<31:24>(v7501)
  t576 = extract<23:16>(v7501)
  t577 = extract<15:8>(v7501)
  t578 = extract<63:56>(v7780)
  t579 = extract<55:48>(v7780)
  t580 = extract<47:40>(v7780)
  t581 = extract<39:32>(v7780)
  t582 = extract<31:24>(v7780)
  t583 = extract<23:16>(v7780)
  t584 = extract<15:8>(v7780)
  t585 = extract<63:56>(v7812)
  t586 = extract<55:48>(v7812)
  t587 = extract<47:40>(v7812)
  t588 = extract<39:32>(v7812)
  t589 = extract<31:24>(v7812)
  t590 = extract<23:16>(v7812)
  t591 = extract<15:8>(v7812)
  t592 = extract<63:56>(v7810)
  t593 = extract<55:48>(v7810)
  t594 = extract<47:40>(v7810)
  t595 = extract<39:32>(v7810)
  t596 = extract<31:24>(v7810)
  t597 = extract<23:16>(v7810)
  t598 = extract<15:8>(v7810)
  t599 = extract<7:0>(v7958)
  t600 = (0x2 * extract<7:0>(v7958))
  t601 = (0x3 * extract<7:0>(v7958))
  t602 = (0x4 * extract<7:0>(v7958))
  t603 = (0x5 * extract<7:0>(v7958))
  t604 = (0x6 * extract<7:0>(v7958))
  t605 = (0x7 * extract<7:0>(v7958))
  t606 = (0x8 * extract<7:0>(v7958))
  t607 = (0x9 * extract<7:0>(v7958))
  t608 = (0xa * extract<7:0>(v7958))
  t609 = (0xb * extract<7:0>(v7958))
  t610 = (0xc * extract<7:0>(v7958))
  t611 = (0xd * extract<7:0>(v7958))
  t612 = (0xe * extract<7:0>(v7958))
  t613 = (0xf * extract<7:0>(v7958))
  t614 = (0x10 * extract<7:0>(v7958))
  t615 = (0x11 * extract<7:0>(v7958))
  t616 = (0x12 * extract<7:0>(v7958))
  t617 = (0x13 * extract<7:0>(v7958))
  t618 = (0x14 * extract<7:0>(v7958))
  t619 = (0x15 * extract<7:0>(v7958))
  t620 = (0x16 * extract<7:0>(v7958))
  t621 = (0x17 * extract<7:0>(v7958))
  t622 = (0x18 * extract<7:0>(v7958))
  t623 = (0x19 * extract<7:0>(v7958))
  t624 = (0x1a * extract<7:0>(v7958))
  t625 = (0x1b * extract<7:0>(v7958))
  t626 = (0x1c * extract<7:0>(v7958))
  t627 = (0x1d * extract<7:0>(v7958))
  t628 = (0x1e * extract<7:0>(v7958))
  t629 = (0x1f * extract<7:0>(v7958))
  t630 = (0x20 * extract<7:0>(v7958))
  t631 = (0x21 * extract<7:0>(v7958))
  t632 = (0x22 * extract<7:0>(v7958))
  t633 = (0x23 * extract<7:0>(v7958))
  t634 = (0x24 * extract<7:0>(v7958))
  t635 = (0x25 * extract<7:0>(v7958))
  t636 = (0x26 * extract<7:0>(v7958))
  t637 = (0x27 * extract<7:0>(v7958))
  t638 = (0x28 * extract<7:0>(v7958))
  t639 = (0x29 * extract<7:0>(v7958))
  t640 = (0x2a * extract<7:0>(v7958))
  t641 = (0x2b * extract<7:0>(v7958))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425cdfa4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b84427: mov rbp, rsp
    rbp = v2770;

    // 0x142b84431: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x142b8443d: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x142b84445: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x142b84478: mov rdi, rcx
    rdi = v2856;

    // 0x142b84485: mov rcx, rsi
    rcx = v2792;

    // 0x142b84488: and rcx, rdx
    rcx = t1;

    // 0x142b8448b: lea rax, [rsi + 0x598]
    rax = t2;

    // 0x142b84492: and rax, rdx
    rax = t3;

    // 0x142b84495: mov rdx, rsi
    rdx = v2792;

    // 0x142b84498: shr rdx, 0x28
    rdx = t4;

    // 0x142b8449f: adc edx, 0
    rdx = t5;

    // 0x142b844a2: shl rdx, 0x28
    rdx = t6;

    // 0x142b844ad: sub rax, rsi
    rax = t7;

    // 0x142b844b0: add rax, rdx
    rax = t8;

    // 0x142b844c0: add rcx, qword ptr [r12 + 0x120]
    rcx = t9;

    // 0x142b844cf: imul rax, rdi
    rax = v2923;

    // 0x142b844d3: mov r14, rdi
    r14 = v2858;

    // 0x142b844f5: mov rdi, rsi
    rdi = v2913;

    // 0x142b844fb: mov rcx, rdi
    rcx = v2995;

    // 0x142b8450e: imul r8, rbx
    r8 = v3015;

    // 0x142b84538: imul r9, r14
    r9 = v3054;

    // 0x142b8453c: mov r15, r14
    r15 = v2963;

    // 0x142b84542: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142b8454d: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x142b84559: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142b8456e: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x142b84577: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x142b8457f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142b8458e: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x142b84596: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142b8459e: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x142b845ad: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x142b845bc: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x142b84608: imul rdx, rbx
    rdx = v3262;

    // 0x142b84639: imul r9, r15
    r9 = v3301;

    // 0x142b84661: mov r13, r9
    r13 = v3374;

    // 0x142b84690: mov r9, rdi
    r9 = v3421;

    // 0x142b8469d: mov rax, rsi
    rax = v3436;

    // 0x142b846b0: mov rax, r9
    rax = v3423;

    // 0x142b846b3: or rax, r15
    rax = v3082;

    // 0x142b846b6: mov r9, r15
    r9 = v3082;

    // 0x142b846bd: imul rdi, rax
    rdi = v3456;

    // 0x142b846e2: mov rcx, rsi
    rcx = v3436;

    // 0x142b846f5: imul rdx, rax
    rdx = v3540;

    // 0x142b8471c: imul rcx, rax
    rcx = v3587;

    // 0x142b84737: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2940;

    // 0x142b8473e: sub rcx, r8
    rcx = t10;

    // 0x142b84741: sub rcx, rax
    rcx = t11;

    // 0x142b8474e: add rsi, rcx
    rsi = t12;

    // 0x142b84751: imul rsi, rbx
    rsi = v3655;

    // 0x142b84759: add rsi, rax
    rsi = t13;

    // 0x142b84769: sub rax, rsi
    rax = t14;

    // 0x142b84776: add rcx, rax
    rcx = t15;

    // 0x142b84779: imul rcx, r13
    rcx = v3705;

    // 0x142b8478a: sub rax, rsi
    rax = t16;

    // 0x142b8478d: sub rax, rcx
    rax = t17;

    // 0x142b8479a: add rdx, rax
    rdx = t18;

    // 0x142b8479d: add rsi, r8
    rsi = t19;

    // 0x142b847a0: add rsi, rcx
    rsi = t20;

    // 0x142b847a3: imul rdx, r9
    rdx = v3744;

    // 0x142b847a7: add rsi, rdx
    rsi = t21;

    // 0x142b847b3: mov rcx, r14
    rcx = v3172;

    // 0x142b847b9: mov rdx, r14
    rdx = v3172;

    // 0x142b847bc: mov rdi, r14
    rdi = v3172;

    // 0x142b847d1: mov rsi, r8
    rsi = v3831;

    // 0x142b847df: mov rax, r9
    rax = v3844;

    // 0x142b847f1: add rax, r14
    rax = v3857;

    // 0x142b847fb: mov r12, rax
    r12 = v3872;

    // 0x142b847fe: add rax, rsi
    rax = v3837;

    // 0x142b84839: lea r14, [r10 + rdi]
    r14 = v3974;

    // 0x142b8483d: imul r14, rbx
    r14 = v3982;

    // 0x142b84899: mov r12, qword ptr [rbp - 0x20]
    r12 = v3131;

    // 0x142b848a7: mov r13, qword ptr [rbp - 0x80]
    r13 = v3172;

    // 0x142b848ab: mov r15, r13
    r15 = v4126;

    // 0x142b848d3: mov rcx, rdi
    rcx = v4008;

    // 0x142b848dc: mov r8, qword ptr [rbp - 0x38]
    r8 = v3990;

    // 0x142b84952: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3607;

    // 0x142b84986: mov r12, qword ptr [rbp - 0x70]
    r12 = v2807;

    // 0x142b8498d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3935;

    // 0x142b8499a: add r10, rcx
    r10 = v4443;

    // 0x142b8499d: mov r15, qword ptr [rbp - 8]
    r15 = v3374;

    // 0x142b849a1: imul r10, r15
    r10 = v4498;

    // 0x142b849c9: imul rcx, qword ptr [rbp - 0x30]
    rcx = v4522;

    // 0x142b849df: mov r10, qword ptr [rbp - 0x28]
    r10 = v2792;

    // 0x142b849e3: mov rsi, r10
    rsi = v4581;

    // 0x142b849e6: xor rsi, rdx
    rsi = t22;

    // 0x142b849e9: imul rsi, rdx
    rsi = t23;

    // 0x142b849ed: mov rcx, rsi
    rcx = v4592;

    // 0x142b849f0: shr rcx, 0x3c
    rcx = t24;

    // 0x142b849f4: mov r9, rsi
    r9 = v4592;

    // 0x142b849f7: shr r9, 0x20
    r9 = t25;

    // 0x142b849fb: shr r9, cl
    r9 = t26;

    // 0x142b84a08: mov r8, r10
    r8 = v4581;

    // 0x142b84a0b: xor r8, rdi
    r8 = t27;

    // 0x142b84a0e: imul r8, rdi
    r8 = t28;

    // 0x142b84a12: mov rcx, r8
    rcx = v4632;

    // 0x142b84a15: shr rcx, 0x3c
    rcx = t29;

    // 0x142b84a19: mov rax, r8
    rax = v4632;

    // 0x142b84a1c: shr rax, 0x20
    rax = t30;

    // 0x142b84a20: shr rax, cl
    rax = t31;

    // 0x142b84a23: xor r9, rsi
    r9 = t32;

    // 0x142b84a26: imul r9, rdx
    r9 = t33;

    // 0x142b84a2a: xor rax, r8
    rax = t34;

    // 0x142b84a2d: imul rax, rdi
    rax = t35;

    // 0x142b84a3b: mov rdi, r10
    rdi = v4581;

    // 0x142b84a3e: xor rdi, rsi
    rdi = t36;

    // 0x142b84a41: imul rdi, rsi
    rdi = t37;

    // 0x142b84a45: mov rcx, rdi
    rcx = v4694;

    // 0x142b84a48: shr rcx, 0x3c
    rcx = t38;

    // 0x142b84a4c: mov rdx, rdi
    rdx = v4694;

    // 0x142b84a4f: shr rdx, 0x20
    rdx = t39;

    // 0x142b84a53: shr rdx, cl
    rdx = t40;

    // 0x142b84a56: xor rdx, rdi
    rdx = t41;

    // 0x142b84a59: imul rdx, rsi
    rdx = t42;

    // 0x142b84a5d: xor rdx, rax
    rdx = t43;

    // 0x142b84a6a: mov rdi, r10
    rdi = v4581;

    // 0x142b84a6d: xor rdi, rsi
    rdi = t44;

    // 0x142b84a70: imul rdi, rsi
    rdi = t45;

    // 0x142b84a74: mov rcx, rdi
    rcx = v4752;

    // 0x142b84a77: shr rcx, 0x3c
    rcx = t46;

    // 0x142b84a7b: mov r8, rdi
    r8 = v4752;

    // 0x142b84a7e: shr r8, 0x20
    r8 = t47;

    // 0x142b84a82: shr r8, cl
    r8 = t48;

    // 0x142b84a8f: xor rcx, rdx
    rcx = t49;

    // 0x142b84a92: xor r8, rdi
    r8 = t50;

    // 0x142b84a95: imul r8, rsi
    r8 = t51;

    // 0x142b84a99: xor r8, rax
    r8 = t52;

    // 0x142b84aa6: xor rdi, r8
    rdi = t53;

    // 0x142b84aa9: xor r9, rax
    r9 = t54;

    // 0x142b84aba: add rdx, r9
    rdx = t55;

    // 0x142b84abf: or rdi, rcx
    rdi = t56;

    // 0x142b84ac2: sete sil
    rsi = t57;

    // 0x142b84ad0: mov r9, r10
    r9 = v4581;

    // 0x142b84ad3: xor r9, rdi
    r9 = t58;

    // 0x142b84ad6: imul r9, rdi
    r9 = t59;

    // 0x142b84ada: mov rcx, r9
    rcx = v4872;

    // 0x142b84add: shr rcx, 0x3c
    rcx = t60;

    // 0x142b84ae1: mov r8, r9
    r8 = v4872;

    // 0x142b84ae4: shr r8, 0x20
    r8 = t61;

    // 0x142b84ae8: shr r8, cl
    r8 = t62;

    // 0x142b84aeb: xor r8, r9
    r8 = t63;

    // 0x142b84aee: imul r8, rdi
    r8 = t64;

    // 0x142b84af2: xor r8, rax
    r8 = t65;

    // 0x142b84b07: sete al
    rax = t66;

    // 0x142b84b0a: and eax, esi
    rax = t67;

    // 0x142b84b0c: mov r11, rax
    r11 = v4934;

    // 0x142b84b1d: mov r10, qword ptr [rbp - 0x78]
    r10 = v3144;

    // 0x142b84b21: mov rax, r10
    rax = v4956;

    // 0x142b84b24: xor rax, rdi
    rax = t68;

    // 0x142b84b27: imul rax, rdi
    rax = t69;

    // 0x142b84b2b: mov rcx, rax
    rcx = v4967;

    // 0x142b84b2e: shr rcx, 0x3c
    rcx = t70;

    // 0x142b84b32: mov rsi, rax
    rsi = v4967;

    // 0x142b84b35: shr rsi, 0x20
    rsi = t71;

    // 0x142b84b39: shr rsi, cl
    rsi = t72;

    // 0x142b84b3c: xor rsi, rax
    rsi = t73;

    // 0x142b84b49: mov r9, r10
    r9 = v4956;

    // 0x142b84b4c: xor r9, r8
    r9 = t74;

    // 0x142b84b4f: imul r9, r8
    r9 = t75;

    // 0x142b84b53: mov rcx, r9
    rcx = v5014;

    // 0x142b84b56: shr rcx, 0x3c
    rcx = t76;

    // 0x142b84b5a: mov rax, r9
    rax = v5014;

    // 0x142b84b5d: shr rax, 0x20
    rax = t77;

    // 0x142b84b61: shr rax, cl
    rax = t78;

    // 0x142b84b64: imul rsi, rdi
    rsi = t79;

    // 0x142b84b68: xor rax, r9
    rax = t80;

    // 0x142b84b6b: imul rax, r8
    rax = t81;

    // 0x142b84b6f: xor rsi, rax
    rsi = t82;

    // 0x142b84b7c: mov r8, r10
    r8 = v4956;

    // 0x142b84b7f: xor r8, rdi
    r8 = t83;

    // 0x142b84b82: imul r8, rdi
    r8 = t84;

    // 0x142b84b86: mov rcx, r8
    rcx = v5076;

    // 0x142b84b89: shr rcx, 0x3c
    rcx = t85;

    // 0x142b84b8d: mov r9, r8
    r9 = v5076;

    // 0x142b84b90: shr r9, 0x20
    r9 = t86;

    // 0x142b84b94: shr r9, cl
    r9 = t87;

    // 0x142b84ba1: xor rcx, rsi
    rcx = t88;

    // 0x142b84ba4: xor r9, r8
    r9 = t89;

    // 0x142b84ba7: imul r9, rdi
    r9 = t90;

    // 0x142b84bab: xor r9, rax
    r9 = t91;

    // 0x142b84bb8: xor rdi, r9
    rdi = t92;

    // 0x142b84bbb: or rdi, rcx
    rdi = t93;

    // 0x142b84bc8: mov r8, r10
    r8 = v4956;

    // 0x142b84bcb: mov r14, r10
    r14 = v4956;

    // 0x142b84bce: xor r8, rsi
    r8 = t94;

    // 0x142b84bd1: imul r8, rsi
    r8 = t95;

    // 0x142b84bd5: mov rcx, r8
    rcx = v5161;

    // 0x142b84bd8: shr rcx, 0x3c
    rcx = t96;

    // 0x142b84bdc: mov r9, r8
    r9 = v5161;

    // 0x142b84bdf: shr r9, 0x20
    r9 = t97;

    // 0x142b84be3: shr r9, cl
    r9 = t98;

    // 0x142b84be6: xor r9, r8
    r9 = t99;

    // 0x142b84be9: imul r9, rsi
    r9 = t100;

    // 0x142b84bed: xor r9, rax
    r9 = t101;

    // 0x142b84bfa: xor rcx, r9
    rcx = t102;

    // 0x142b84bfd: imul rdx, r11
    rdx = t103;

    // 0x142b84c01: mov r10, qword ptr [rbp - 0x18]
    r10 = v2991;

    // 0x142b84c08: mov r9, r12
    r9 = v4463;

    // 0x142b84c18: sub rsi, rdx
    rsi = t104;

    // 0x142b84c23: imul rsi, r8
    rsi = v5236;

    // 0x142b84c27: or rcx, rdi
    rcx = t105;

    // 0x142b84c2f: sete cl
    rcx = t106;

    // 0x142b84c32: and ecx, r10d
    rcx = t107;

    // 0x142b84c35: mov r11, rcx
    r11 = v5273;

    // 0x142b84c46: mov r8, r14
    r8 = v5152;

    // 0x142b84c49: xor r8, rdi
    r8 = t108;

    // 0x142b84c4c: imul r8, rdi
    r8 = t109;

    // 0x142b84c50: mov rcx, r8
    rcx = v5304;

    // 0x142b84c53: shr rcx, 0x3c
    rcx = t110;

    // 0x142b84c57: mov r10, r8
    r10 = v5304;

    // 0x142b84c5a: shr r10, 0x20
    r10 = t111;

    // 0x142b84c5e: shr r10, cl
    r10 = t112;

    // 0x142b84c61: xor r10, r8
    r10 = t113;

    // 0x142b84c64: imul r10, rdi
    r10 = t114;

    // 0x142b84c68: xor r10, rax
    r10 = t115;

    // 0x142b84c6f: add rsi, rdx
    rsi = t116;

    // 0x142b84c72: mov rax, r10
    rax = v5344;

    // 0x142b84c75: sub rax, rsi
    rax = t117;

    // 0x142b84c82: add rbx, rax
    rbx = t118;

    // 0x142b84c8f: mov r8, qword ptr [rbp - 0x88]
    r8 = v3189;

    // 0x142b84c96: mov rdi, r8
    rdi = v5392;

    // 0x142b84c99: xor rdi, rdx
    rdi = t119;

    // 0x142b84c9c: imul rdi, rdx
    rdi = t120;

    // 0x142b84ca0: mov rcx, rdi
    rcx = v5403;

    // 0x142b84ca3: shr rcx, 0x3c
    rcx = t121;

    // 0x142b84ca7: mov rax, rdi
    rax = v5403;

    // 0x142b84caa: shr rax, 0x20
    rax = t122;

    // 0x142b84cae: shr rax, cl
    rax = t123;

    // 0x142b84cb1: imul rbx, r11
    rbx = t124;

    // 0x142b84cb5: add rbx, rsi
    rbx = t125;

    // 0x142b84cb8: xor rax, rdi
    rax = t126;

    // 0x142b84cbb: imul rax, rdx
    rax = t127;

    // 0x142b84cc9: mov rdi, r8
    rdi = v5392;

    // 0x142b84ccc: mov r11, r8
    r11 = v5392;

    // 0x142b84ccf: xor rdi, rsi
    rdi = t128;

    // 0x142b84cd2: imul rdi, rsi
    rdi = t129;

    // 0x142b84cd6: mov rcx, rdi
    rcx = v5468;

    // 0x142b84cd9: shr rcx, 0x3c
    rcx = t130;

    // 0x142b84cdd: mov rdx, rdi
    rdx = v5468;

    // 0x142b84ce0: shr rdx, 0x20
    rdx = t131;

    // 0x142b84ce4: shr rdx, cl
    rdx = t132;

    // 0x142b84ce7: xor rdx, rdi
    rdx = t133;

    // 0x142b84cea: imul rdx, rsi
    rdx = t134;

    // 0x142b84cee: xor rdx, rax
    rdx = t135;

    // 0x142b84cfb: mov rdi, r8
    rdi = v5392;

    // 0x142b84cfe: xor rdi, rsi
    rdi = t136;

    // 0x142b84d01: imul rdi, rsi
    rdi = t137;

    // 0x142b84d05: mov rcx, rdi
    rcx = v5526;

    // 0x142b84d08: shr rcx, 0x3c
    rcx = t138;

    // 0x142b84d0c: mov r8, rdi
    r8 = v5526;

    // 0x142b84d0f: shr r8, 0x20
    r8 = t139;

    // 0x142b84d13: shr r8, cl
    r8 = t140;

    // 0x142b84d20: xor rcx, rdx
    rcx = t141;

    // 0x142b84d23: xor r8, rdi
    r8 = t142;

    // 0x142b84d26: imul r8, rsi
    r8 = t143;

    // 0x142b84d2a: xor r8, rax
    r8 = t144;

    // 0x142b84d37: xor rdx, r8
    rdx = t145;

    // 0x142b84d3d: mov rdi, r15
    rdi = v4506;

    // 0x142b84d4d: sub r8, rbx
    r8 = t146;

    // 0x142b84d58: imul r8, rsi
    r8 = v5604;

    // 0x142b84d5c: mov r10, r8
    r10 = v5625;

    // 0x142b84d5f: or rdx, rcx
    rdx = t147;

    // 0x142b84d62: sete dl
    rdx = t148;

    // 0x142b84d65: and dl, dil
    rdx = t149;

    // 0x142b84d72: mov r8, r11
    r8 = v5459;

    // 0x142b84d75: mov rdi, r11
    rdi = v5459;

    // 0x142b84d78: xor rdi, rsi
    rdi = t150;

    // 0x142b84d7b: imul rdi, rsi
    rdi = t151;

    // 0x142b84d7f: mov rcx, rdi
    rcx = v5660;

    // 0x142b84d82: shr rcx, 0x3c
    rcx = t152;

    // 0x142b84d86: mov r11, rdi
    r11 = v5660;

    // 0x142b84d89: shr r11, 0x20
    r11 = t153;

    // 0x142b84d8d: shr r11, cl
    r11 = t154;

    // 0x142b84d90: xor r11, rdi
    r11 = t155;

    // 0x142b84d93: imul r11, rsi
    r11 = t156;

    // 0x142b84d97: xor r11, rax
    r11 = t157;

    // 0x142b84dac: sete sil
    rsi = t158;

    // 0x142b84db0: movzx ecx, dl
    rcx = t159;

    // 0x142b84db3: and esi, ecx
    rsi = t160;

    // 0x142b84db5: mov r9, rsi
    r9 = v5726;

    // 0x142b84dc6: mov rdi, r8
    rdi = v5649;

    // 0x142b84dc9: xor rdi, rdx
    rdi = t161;

    // 0x142b84dcc: imul rdi, rdx
    rdi = t162;

    // 0x142b84dd0: mov rcx, rdi
    rcx = v5757;

    // 0x142b84dd3: shr rcx, 0x3c
    rcx = t163;

    // 0x142b84dd7: mov rsi, rdi
    rsi = v5757;

    // 0x142b84dda: shr rsi, 0x20
    rsi = t164;

    // 0x142b84dde: shr rsi, cl
    rsi = t165;

    // 0x142b84de1: xor rsi, rdi
    rsi = t166;

    // 0x142b84de4: imul rsi, rdx
    rsi = t167;

    // 0x142b84de8: xor rsi, rax
    rsi = t168;

    // 0x142b84def: mov rax, rsi
    rax = v5797;

    // 0x142b84df2: sub rax, rbx
    rax = t169;

    // 0x142b84df5: sub rax, r10
    rax = t170;

    // 0x142b84df8: mov rdx, r10
    rdx = v5629;

    // 0x142b84e0c: add r10, rax
    r10 = t171;

    // 0x142b84e19: mov r8, r13
    r8 = v4126;

    // 0x142b84e1c: mov r11, r13
    r11 = v4126;

    // 0x142b84e1f: xor r11, rdi
    r11 = v5856;

    // 0x142b84e26: mov rcx, r11
    rcx = v5869;

    // 0x142b84e2d: mov rsi, r11
    rsi = v5869;

    // 0x142b84e41: mov r12, r13
    r12 = v4126;

    // 0x142b84e44: xor r12, r15
    r12 = v5898;

    // 0x142b84e4b: mov rcx, r12
    rcx = v5909;

    // 0x142b84e52: mov r13, r12
    r13 = v5909;

    // 0x142b84e84: mov r11, r8
    r11 = v5858;

    // 0x142b84e87: xor r11, rdi
    r11 = v5976;

    // 0x142b84e8e: mov rcx, r11
    rcx = v5987;

    // 0x142b84e95: mov r15, r11
    r15 = v5987;

    // 0x142b84eb6: imul r10, r9
    r10 = t172;

    // 0x142b84eba: mov rax, qword ptr [rbp - 0x70]
    rax = v2807;

    // 0x142b84ec1: mov r9, qword ptr [rbp - 0x30]
    r9 = v3082;

    // 0x142b84ec8: lea rdi, [rdx + r10]
    rdi = t173;

    // 0x142b84ecc: add rdi, rbx
    rdi = t174;

    // 0x142b84ed9: sub r15, rdi
    r15 = t175;

    // 0x142b84ee4: imul r15, rax
    r15 = v6072;

    // 0x142b84ef9: mov rdx, r8
    rdx = v5858;

    // 0x142b84efc: xor rdx, r12
    rdx = v6106;

    // 0x142b84f03: mov rcx, rdx
    rcx = v6117;

    // 0x142b84f0a: mov rax, rdx
    rax = v6117;

    // 0x142b84f1e: mov r11, qword ptr [rbp - 0x58]
    r11 = v3772;

    // 0x142b84f22: mov r14, qword ptr [rbp - 0x48]
    r14 = v4560;

    // 0x142b84f4f: mov r9, rdx
    r9 = v6209;

    // 0x142b84f5c: xor r8, rax
    r8 = v6218;

    // 0x142b84f63: mov rcx, r8
    rcx = v6227;

    // 0x142b84f6a: mov r13, r8
    r13 = v6227;

    // 0x142b84f7e: sub r13, rbx
    r13 = t176;

    // 0x142b84f81: sub r13, qword ptr [rbp - 0xa0]
    r13 = t177;

    // 0x142b84f88: sub r13, r10
    r13 = t178;

    // 0x142b84f8b: sub r13, r15
    r13 = t179;

    // 0x142b84f98: add rdx, r13
    rdx = t180;

    // 0x142b84f9b: add rdi, qword ptr [rbp - 0x98]
    rdi = t181;

    // 0x142b84fa2: add rdi, r15
    rdi = t182;

    // 0x142b84faf: add r14, rdi
    r14 = t183;

    // 0x142b84fb2: mov r10, qword ptr [rbp - 0x70]
    r10 = v2807;

    // 0x142b84fbf: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3230;

    // 0x142b84fc6: mov rax, r8
    rax = v6361;

    // 0x142b84fcc: mov r13, r9
    r13 = v6216;

    // 0x142b84fd3: add r14, rdx
    r14 = v6334;

    // 0x142b84fda: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3105;

    // 0x142b84fe1: sub r9, rax
    r9 = v6397;

    // 0x142b84fe4: mov r12, qword ptr [rbp - 0x18]
    r12 = v5273;

    // 0x142b84fe8: or r12, qword ptr [rbp - 0x20]
    r12 = t184;

    // 0x142b84fec: mov rdx, r12
    rdx = v6409;

    // 0x142b84fef: or rdx, qword ptr [rbp - 0x28]
    rdx = t185;

    // 0x142b84ff3: imul rdx, r9
    rdx = t186;

    // 0x142b84ff7: add rax, rdx
    rax = v6425;

    // 0x142b84ffa: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3144;

    // 0x142b84ffe: sub rsi, rax
    rsi = t187;

    // 0x142b85001: mov r11, qword ptr [rbp - 0x10]
    r11 = v5612;

    // 0x142b85005: imul rsi, r11
    rsi = v6439;

    // 0x142b85012: mov rdi, r8
    rdi = v6361;

    // 0x142b85018: add rdx, rsi
    rdx = t188;

    // 0x142b8501b: sub r9, rdx
    r9 = t189;

    // 0x142b8501e: sub rdi, rax
    rdi = t190;

    // 0x142b85021: add rax, rsi
    rax = t191;

    // 0x142b85024: sub rdi, rsi
    rdi = t192;

    // 0x142b85027: mov rcx, r9
    rcx = v6487;

    // 0x142b8502a: mov r15, qword ptr [rbp - 0x38]
    r15 = v5726;

    // 0x142b8502e: imul rcx, r15
    rcx = t193;

    // 0x142b85032: add rax, rcx
    rax = t194;

    // 0x142b85035: sub rdi, rcx
    rdi = t195;

    // 0x142b85038: sub r9, rcx
    r9 = t196;

    // 0x142b8503b: mov rbx, qword ptr [rbp - 8]
    rbx = v6080;

    // 0x142b8503f: imul rdi, rbx
    rdi = v6535;

    // 0x142b85043: add rax, rdi
    rax = t197;

    // 0x142b85046: mov rcx, r9
    rcx = v6543;

    // 0x142b85049: sub rcx, rdi
    rcx = t198;

    // 0x142b85050: mov r9, r13
    r9 = v6372;

    // 0x142b85053: add rcx, rax
    rcx = v6557;

    // 0x142b85056: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2673;

    // 0x142b85065: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3176;

    // 0x142b8506c: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3118;

    // 0x142b85073: sub rdi, rsi
    rdi = t199;

    // 0x142b85076: mov rax, r12
    rax = v6409;

    // 0x142b85079: imul rax, rdi
    rax = t200;

    // 0x142b8508a: sub rcx, rsi
    rcx = t201;

    // 0x142b8508d: sub rcx, rax
    rcx = t202;

    // 0x142b8509a: add rdx, rcx
    rdx = t203;

    // 0x142b8509d: imul rdx, r11
    rdx = v6658;

    // 0x142b850a1: mov r14, r11
    r14 = v6447;

    // 0x142b850a4: add rdx, rax
    rdx = t204;

    // 0x142b850a7: mov rcx, rdi
    rcx = v6617;

    // 0x142b850aa: sub rcx, rdx
    rcx = t205;

    // 0x142b850ad: mov rax, rcx
    rax = v6682;

    // 0x142b850b0: imul rax, r15
    rax = t206;

    // 0x142b850b4: mov r11, r15
    r11 = v6521;

    // 0x142b850b7: add rdx, rax
    rdx = t207;

    // 0x142b850ba: sub rcx, rax
    rcx = t208;

    // 0x142b850bd: mov rax, rsi
    rax = v6613;

    // 0x142b850c0: add rax, rdx
    rax = t209;

    // 0x142b850c3: neg rdx
    rdx = t210;

    // 0x142b850c6: imul rdx, rbx
    rdx = v6724;

    // 0x142b850ca: add rax, rdx
    rax = t211;

    // 0x142b850cd: mov rsi, rax
    rsi = v6736;

    // 0x142b850d0: mov rax, rcx
    rax = v6706;

    // 0x142b850d3: sub rax, rdx
    rax = t212;

    // 0x142b850d6: mov rcx, r9
    rcx = v6579;

    // 0x142b850dd: add rax, rsi
    rax = v6744;

    // 0x142b850e7: mov rbx, r10
    rbx = v6342;

    // 0x142b850ec: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3215;

    // 0x142b850f3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3144;

    // 0x142b850f7: sub rsi, rdx
    rsi = v6789;

    // 0x142b85102: or r9, rcx
    r9 = v6756;

    // 0x142b85105: mov r10, rcx
    r10 = v6756;

    // 0x142b8510c: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2826;

    // 0x142b85113: or rcx, r9
    rcx = v6808;

    // 0x142b8511a: add rcx, rdx
    rcx = v6787;

    // 0x142b85121: mov rcx, r8
    rcx = v6361;

    // 0x142b85124: mov rdi, r8
    rdi = v6361;

    // 0x142b85127: mov rax, qword ptr [rbp - 0x88]
    rax = v3189;

    // 0x142b8512e: or rdi, rax
    rdi = v6864;

    // 0x142b85131: lea rdx, [r8 + rax]
    rdx = v6864;

    // 0x142b85135: mov rsi, rdx
    rsi = v6873;

    // 0x142b85148: and rsi, r15
    rsi = t213;

    // 0x142b8514b: shr rax, 0x28
    rax = t214;

    // 0x142b85155: or edi, eax
    rdi = t215;

    // 0x142b8515a: adc ecx, eax
    rcx = t216;

    // 0x142b85162: sbb ecx, edi
    rcx = t217;

    // 0x142b85164: shl rcx, 0x28
    rcx = t218;

    // 0x142b85168: or rcx, rdx
    rcx = v6966;

    // 0x142b8516b: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3159;

    // 0x142b85172: sub rdi, rcx
    rdi = t219;

    // 0x142b85175: mov r15, rcx
    r15 = v6973;

    // 0x142b85178: mov rcx, rdi
    rcx = v6982;

    // 0x142b8517b: imul rcx, r12
    rcx = t220;

    // 0x142b8518c: sub rdx, r15
    rdx = t221;

    // 0x142b8518f: sub rdx, rcx
    rdx = t222;

    // 0x142b8519c: add rsi, rdx
    rsi = t223;

    // 0x142b8519f: imul rsi, r14
    rsi = v7025;

    // 0x142b851a3: add rsi, rcx
    rsi = t224;

    // 0x142b851a6: sub rdi, rsi
    rdi = t225;

    // 0x142b851a9: mov rcx, rdi
    rcx = v7045;

    // 0x142b851ac: mov r14, r11
    r14 = v6696;

    // 0x142b851af: imul rcx, r11
    rcx = t226;

    // 0x142b851b3: add rsi, rcx
    rsi = t227;

    // 0x142b851b6: sub rdi, rcx
    rdi = t228;

    // 0x142b851b9: add r15, rsi
    r15 = t229;

    // 0x142b851bc: neg rsi
    rsi = t230;

    // 0x142b851bf: mov r11, qword ptr [rbp - 8]
    r11 = v6080;

    // 0x142b851c3: imul rsi, r11
    rsi = v7085;

    // 0x142b851c7: add r15, rsi
    r15 = t231;

    // 0x142b851ca: mov rcx, rdi
    rcx = v7069;

    // 0x142b851cd: sub rcx, rsi
    rcx = t232;

    // 0x142b851d4: add rcx, r15
    rcx = v7099;

    // 0x142b851de: mov rax, qword ptr [rbp - 0xe0]
    rax = v3421;

    // 0x142b851e5: or rax, r11
    rax = v7093;

    // 0x142b851e8: or rax, r14
    rax = t233;

    // 0x142b851eb: or rax, r9
    rax = v7149;

    // 0x142b851ee: mov rcx, rax
    rcx = v7156;

    // 0x142b851f1: mov rax, qword ptr [rbp - 0x80]
    rax = v3172;

    // 0x142b851f5: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4443;

    // 0x142b851fc: imul rax, rcx
    rax = t234;

    // 0x142b85200: add rax, rdx
    rax = t235;

    // 0x142b85217: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3092;

    // 0x142b8521e: mov r9, qword ptr [rbp - 0x60]
    r9 = v4817;

    // 0x142b85222: lea rcx, [rdi + r9]
    rcx = t236;

    // 0x142b85226: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2940;

    // 0x142b8522d: sub rsi, rcx
    rsi = t237;

    // 0x142b8523a: add rdx, rsi
    rdx = t238;

    // 0x142b8523d: mov r8, qword ptr [rbp - 0x100]
    r8 = v3202;

    // 0x142b85244: mov r15, qword ptr [rbp - 0xf8]
    r15 = v3391;

    // 0x142b8524b: sub r8, r15
    r8 = v7235;

    // 0x142b8524e: imul rdx, r12
    rdx = t239;

    // 0x142b85252: mov rbx, r12
    rbx = v6409;

    // 0x142b85255: imul rbx, r8
    rbx = t240;

    // 0x142b85259: sub rax, r15
    rax = v7202;

    // 0x142b8525c: sub rax, rbx
    rax = t241;

    // 0x142b85269: add rsi, rax
    rsi = t242;

    // 0x142b8526c: mov r12, qword ptr [rbp - 0x10]
    r12 = v5612;

    // 0x142b85270: imul rsi, r12
    rsi = v7275;

    // 0x142b85274: add rsi, rbx
    rsi = t243;

    // 0x142b85277: sub r8, rsi
    r8 = t244;

    // 0x142b8527a: mov rax, r8
    rax = v7297;

    // 0x142b8527d: mov r10, r14
    r10 = v7055;

    // 0x142b85280: imul rax, r14
    rax = t245;

    // 0x142b85284: add rsi, rax
    rsi = t246;

    // 0x142b85287: sub r8, rax
    r8 = t247;

    // 0x142b8528a: mov rax, r15
    rax = v7237;

    // 0x142b8528d: add rax, rsi
    rax = v7313;

    // 0x142b85290: neg rsi
    rsi = t248;

    // 0x142b85293: imul rsi, r11
    rsi = v7339;

    // 0x142b85297: add rax, rsi
    rax = t249;

    // 0x142b8529a: sub r8, rsi
    r8 = t250;

    // 0x142b8529d: mov r14, qword ptr [rbp - 0x58]
    r14 = v6756;

    // 0x142b852a5: add r8, rax
    r8 = v7351;

    // 0x142b852af: mov rax, qword ptr [rbp - 0x40]
    rax = v5797;

    // 0x142b852b3: sub rax, r9
    rax = t251;

    // 0x142b852b6: sub rax, rdx
    rax = t252;

    // 0x142b852b9: mov rsi, rax
    rsi = v7402;

    // 0x142b852c6: add rax, rsi
    rax = t253;

    // 0x142b852c9: add rdx, rcx
    rdx = t254;

    // 0x142b852d6: add rcx, rdx
    rcx = t255;

    // 0x142b852d9: imul rax, r10
    rax = t256;

    // 0x142b852dd: add rcx, rax
    rcx = t257;

    // 0x142b852f1: add rax, qword ptr [rbp - 0x50]
    rax = t258;

    // 0x142b852f5: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v2805;

    // 0x142b852fc: mov rdx, rdi
    rdx = v7209;

    // 0x142b8530f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5273;

    // 0x142b85313: imul rax, rdi
    rax = t259;

    // 0x142b85317: add rcx, rax
    rcx = t260;

    // 0x142b8532b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4934;

    // 0x142b8532f: imul rax, rcx
    rax = t261;

    // 0x142b8533d: imul rdx, rcx
    rdx = t262;

    // 0x142b8534b: add rcx, rdx
    rcx = t263;

    // 0x142b8534e: imul rcx, qword ptr [rbp - 0x20]
    rcx = v7536;

    // 0x142b85353: sub rdx, rcx
    rdx = t264;

    // 0x142b85360: add rsi, rdx
    rsi = t265;

    // 0x142b85363: imul rsi, rdi
    rsi = t266;

    // 0x142b85367: sub rdx, rsi
    rdx = t267;

    // 0x142b85374: add rdi, rdx
    rdi = t268;

    // 0x142b85377: imul rdi, r12
    rdi = v7580;

    // 0x142b8537b: sub rdx, rdi
    rdx = t269;

    // 0x142b85388: add r8, rdx
    r8 = t270;

    // 0x142b8538b: imul r8, r10
    r8 = t271;

    // 0x142b8538f: sub rdx, r8
    rdx = t272;

    // 0x142b8539c: add r9, rdx
    r9 = t273;

    // 0x142b8539f: imul r9, r11
    r9 = v7624;

    // 0x142b853a3: sub rdx, r9
    rdx = t274;

    // 0x142b853b0: add r11, rdx
    r11 = t275;

    // 0x142b853b7: add rax, rbx
    rax = t276;

    // 0x142b853ba: add rax, rcx
    rax = t277;

    // 0x142b853bd: add rax, rsi
    rax = t278;

    // 0x142b853c0: add rax, rdi
    rax = t279;

    // 0x142b853c3: add rax, r8
    rax = t280;

    // 0x142b853c6: add rax, r9
    rax = t281;

    // 0x142b853c9: add rax, r11
    rax = v7698;

    // 0x142b853d6: add rcx, rax
    rcx = t282;

    // 0x142b853d9: add rcx, qword ptr [rbp - 0x30]
    rcx = t283;

    // 0x142b853dd: mov r12, r13
    r12 = v6589;

    // 0x142b853e7: pop rbp
    rbp = v2057;

    // 0x14043978f: mov rsp, r12
    rsp = v7732;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6581;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6762;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6841;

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
    r9 = v7121;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7181;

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
    rdx = v7373;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7766;

    // 0x14014ff7b: mov rax, rcx
    rax = v7760;

    // 0x14014ff88: mov r10, rsi
    r10 = v7894;

    // 0x14014ff8b: imul r10, r8
    r10 = t284;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7902;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t285;

    // 0x14014ff96: mov rcx, r10
    rcx = v7902;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t286;

    // 0x14014ff9d: shr rbx, cl
    rbx = t287;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7816;

    // 0x14014ffa3: xor rbx, r10
    rbx = t288;

    // 0x14014ffa6: imul rbx, r8
    rbx = t289;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t290;

    // 0x14014ffad: shl rax, 0x30
    rax = t291;

    // 0x14014ffb1: or rax, r9
    rax = t292;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t293;

    // 0x14014ffc9: neg rcx
    rcx = t294;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t295;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t296;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t297;

    // 0x14014fff8: imul rdx, rbx
    rdx = t298;

    // 0x140150003: sub r9, rdx
    r9 = t299;

    // 0x140150006: mov rdx, rax
    rdx = v7958;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t300;
    *(uint8_t*)0x7fff001fee4e = t301;
    *(uint8_t*)0x7fff001fee4d = t302;
    *(uint8_t*)0x7fff001fee4c = t303;
    *(uint8_t*)0x7fff001fee4b = t304;
    *(uint8_t*)0x7fff001fee4a = t305;
    *(uint8_t*)0x7fff001fee49 = t306;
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
    *(uint8_t*)0x7fff001fee77 = t307;
    *(uint8_t*)0x7fff001fee76 = t308;
    *(uint8_t*)0x7fff001fee75 = t309;
    *(uint8_t*)0x7fff001fee74 = t310;
    *(uint8_t*)0x7fff001fee73 = t311;
    *(uint8_t*)0x7fff001fee72 = t312;
    *(uint8_t*)0x7fff001fee71 = t313;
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
    *(uint8_t*)0x7fff001fee97 = t314;
    *(uint8_t*)0x7fff001fee96 = t315;
    *(uint8_t*)0x7fff001fee95 = t316;
    *(uint8_t*)0x7fff001fee94 = t317;
    *(uint8_t*)0x7fff001fee93 = t318;
    *(uint8_t*)0x7fff001fee92 = t319;
    *(uint8_t*)0x7fff001fee91 = t320;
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
    *(uint8_t*)0x7fff001feecf = t321;
    *(uint8_t*)0x7fff001feece = t322;
    *(uint8_t*)0x7fff001feecd = t323;
    *(uint8_t*)0x7fff001feecc = t324;
    *(uint8_t*)0x7fff001feecb = t325;
    *(uint8_t*)0x7fff001feeca = t326;
    *(uint8_t*)0x7fff001feec9 = t327;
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
    *(uint8_t*)0x7fff001fee27 = t328;
    *(uint8_t*)0x7fff001fee26 = t329;
    *(uint8_t*)0x7fff001fee25 = t330;
    *(uint8_t*)0x7fff001fee24 = t331;
    *(uint8_t*)0x7fff001fee23 = t332;
    *(uint8_t*)0x7fff001fee22 = t333;
    *(uint8_t*)0x7fff001fee21 = t334;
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
    *(uint8_t*)0x7fff001fef2f = t335;
    *(uint8_t*)0x7fff001fef2e = t336;
    *(uint8_t*)0x7fff001fef2d = t337;
    *(uint8_t*)0x7fff001fef2c = t338;
    *(uint8_t*)0x7fff001fef2b = t339;
    *(uint8_t*)0x7fff001fef2a = t340;
    *(uint8_t*)0x7fff001fef29 = t341;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t342;
    *(uint8_t*)0x7fff001fef3e = t343;
    *(uint8_t*)0x7fff001fef3d = t344;
    *(uint8_t*)0x7fff001fef3c = t345;
    *(uint8_t*)0x7fff001fef3b = t346;
    *(uint8_t*)0x7fff001fef3a = t347;
    *(uint8_t*)0x7fff001fef39 = t348;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t349;
    *(uint8_t*)0x7fff001fef46 = t350;
    *(uint8_t*)0x7fff001fef45 = t351;
    *(uint8_t*)0x7fff001fef44 = t352;
    *(uint8_t*)0x7fff001fef43 = t353;
    *(uint8_t*)0x7fff001fef42 = t354;
    *(uint8_t*)0x7fff001fef41 = t355;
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
    *(uint8_t*)0x7fff001fef67 = t356;
    *(uint8_t*)0x7fff001fef66 = t357;
    *(uint8_t*)0x7fff001fef65 = t358;
    *(uint8_t*)0x7fff001fef64 = t359;
    *(uint8_t*)0x7fff001fef63 = t360;
    *(uint8_t*)0x7fff001fef62 = t361;
    *(uint8_t*)0x7fff001fef61 = t362;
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
    *(uint8_t*)0x7fff001fef97 = t363;
    *(uint8_t*)0x7fff001fef96 = t364;
    *(uint8_t*)0x7fff001fef95 = t365;
    *(uint8_t*)0x7fff001fef94 = t366;
    *(uint8_t*)0x7fff001fef93 = t367;
    *(uint8_t*)0x7fff001fef92 = t368;
    *(uint8_t*)0x7fff001fef91 = t369;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t370;
    *(uint8_t*)0x7fff001fef9e = t371;
    *(uint8_t*)0x7fff001fef9d = t372;
    *(uint8_t*)0x7fff001fef9c = t373;
    *(uint8_t*)0x7fff001fef9b = t374;
    *(uint8_t*)0x7fff001fef9a = t375;
    *(uint8_t*)0x7fff001fef99 = t376;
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
    *(uint8_t*)0x7fff001fefb7 = t377;
    *(uint8_t*)0x7fff001fefb6 = t378;
    *(uint8_t*)0x7fff001fefb5 = t379;
    *(uint8_t*)0x7fff001fefb4 = t380;
    *(uint8_t*)0x7fff001fefb3 = t381;
    *(uint8_t*)0x7fff001fefb2 = t382;
    *(uint8_t*)0x7fff001fefb1 = t383;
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

    // 0x14042d2d4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425cdfb5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425cdfc6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142b84426: push rbp
    *(uint8_t*)0x7fff001fee37 = t356;
    *(uint8_t*)0x7fff001fee36 = t357;
    *(uint8_t*)0x7fff001fee35 = t358;
    *(uint8_t*)0x7fff001fee34 = t359;
    *(uint8_t*)0x7fff001fee33 = t360;
    *(uint8_t*)0x7fff001fee32 = t361;
    *(uint8_t*)0x7fff001fee31 = t362;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b84439: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t384;
    *(uint8_t*)0x7fff001fee0e = t385;
    *(uint8_t*)0x7fff001fee0d = t386;
    *(uint8_t*)0x7fff001fee0c = t387;
    *(uint8_t*)0x7fff001fee0b = t388;
    *(uint8_t*)0x7fff001fee0a = t389;
    *(uint8_t*)0x7fff001fee09 = t390;
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x142b84459: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1c68692bc595a8f9;

    // 0x142b8445f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2826;

    // 0x142b84472: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1c68692bc595a8fa;

    // 0x142b8449c: cmp rax, rcx
    *(bytes<0>*)<sym> = t391;

    // 0x142b8449f: adc edx, 0
    *(bytes<0>*)<sym> = t392;

    // 0x142b844c8: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t393;
    *(uint8_t*)0x7fff001feda6 = t394;
    *(uint8_t*)0x7fff001feda5 = t395;
    *(uint8_t*)0x7fff001feda4 = t396;
    *(uint8_t*)0x7fff001feda3 = t397;
    *(uint8_t*)0x7fff001feda2 = t398;
    *(uint8_t*)0x7fff001feda1 = t399;
    *(uint64_t*)0x7fff001feda0 = v2940;

    // 0x142b844ef: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe6019ed6abca6e2c;

    // 0x142b84546: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x6d;
    *(uint8_t*)0x7fff001fed9e = 0xc7;
    *(uint8_t*)0x7fff001fed9d = 0x56;
    *(uint8_t*)0x7fff001fed9c = 0xe1;
    *(uint8_t*)0x7fff001fed9b = 0x67;
    *(uint8_t*)0x7fff001fed9a = 0xeb;
    *(uint8_t*)0x7fff001fed99 = 0x88;
    *(uint64_t*)0x7fff001fed98 = v3092;

    // 0x142b84552: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t400;
    *(uint8_t*)0x7fff001fed7e = t401;
    *(uint8_t*)0x7fff001fed7d = t402;
    *(uint8_t*)0x7fff001fed7c = t403;
    *(uint8_t*)0x7fff001fed7b = t404;
    *(uint8_t*)0x7fff001fed7a = t405;
    *(uint8_t*)0x7fff001fed79 = t406;
    *(uint64_t*)0x7fff001fed78 = v3105;

    // 0x142b8455e: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t407;
    *(uint8_t*)0x7fff001fed6e = t408;
    *(uint8_t*)0x7fff001fed6d = t409;
    *(uint8_t*)0x7fff001fed6c = t410;
    *(uint8_t*)0x7fff001fed6b = t411;
    *(uint8_t*)0x7fff001fed6a = t412;
    *(uint8_t*)0x7fff001fed69 = t413;
    *(uint64_t*)0x7fff001fed68 = v3118;

    // 0x142b8456a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3131;

    // 0x142b84573: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t414;
    *(uint8_t*)0x7fff001fedbe = t415;
    *(uint8_t*)0x7fff001fedbd = t416;
    *(uint8_t*)0x7fff001fedbc = t417;
    *(uint8_t*)0x7fff001fedbb = t418;
    *(uint8_t*)0x7fff001fedba = t419;
    *(uint8_t*)0x7fff001fedb9 = t420;
    *(uint64_t*)0x7fff001fedb8 = v3144;

    // 0x142b84587: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t421;
    *(uint8_t*)0x7fff001fed4e = t422;
    *(uint8_t*)0x7fff001fed4d = t423;
    *(uint8_t*)0x7fff001fed4c = t424;
    *(uint8_t*)0x7fff001fed4b = t425;
    *(uint8_t*)0x7fff001fed4a = t426;
    *(uint8_t*)0x7fff001fed49 = t427;
    *(uint64_t*)0x7fff001fed48 = v3159;

    // 0x142b845a6: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t428;
    *(uint8_t*)0x7fff001fed76 = t429;
    *(uint8_t*)0x7fff001fed75 = t430;
    *(uint8_t*)0x7fff001fed74 = t431;
    *(uint8_t*)0x7fff001fed73 = t432;
    *(uint8_t*)0x7fff001fed72 = t433;
    *(uint8_t*)0x7fff001fed71 = t434;
    *(uint64_t*)0x7fff001fed70 = v3176;

    // 0x142b845b5: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t435;
    *(uint8_t*)0x7fff001fedae = t436;
    *(uint8_t*)0x7fff001fedad = t437;
    *(uint8_t*)0x7fff001fedac = t438;
    *(uint8_t*)0x7fff001fedab = t439;
    *(uint8_t*)0x7fff001fedaa = t440;
    *(uint8_t*)0x7fff001feda9 = t441;
    *(uint64_t*)0x7fff001feda8 = v3189;

    // 0x142b845c4: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t442;
    *(uint8_t*)0x7fff001fed36 = t443;
    *(uint8_t*)0x7fff001fed35 = t444;
    *(uint8_t*)0x7fff001fed34 = t445;
    *(uint8_t*)0x7fff001fed33 = t446;
    *(uint8_t*)0x7fff001fed32 = t447;
    *(uint8_t*)0x7fff001fed31 = t448;
    *(uint64_t*)0x7fff001fed30 = v3202;

    // 0x142b845cf: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3215;

    // 0x142b845e4: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3230;

    // 0x142b8462f: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v2805;

    // 0x142b8465a: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x9dee5921c7a88c7e;

    // 0x142b84664: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v3374;

    // 0x142b84676: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3391;

    // 0x142b84689: cmp r11, rax
    *(bytes<0>*)<sym> = 0x9dee5921c7a88c7d;

    // 0x142b84693: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3421;

    // 0x142b846b9: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3082;

    // 0x142b846d1: mov qword ptr [rdi + rdx], rcx
    *(uint8_t*)0x7fff001fed2f = t449;
    *(uint8_t*)0x7fff001fed2e = t450;
    *(uint8_t*)0x7fff001fed2d = t451;
    *(uint8_t*)0x7fff001fed2c = t452;
    *(uint8_t*)0x7fff001fed2b = t453;
    *(uint8_t*)0x7fff001fed2a = t454;
    *(uint8_t*)0x7fff001fed29 = t455;
    *(uint64_t*)0x7fff001fed28 = v3174;

    // 0x142b84726: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3607;

    // 0x142b84755: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2991;

    // 0x142b847aa: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t456;
    *(uint8_t*)0x7fff001fedde = t457;
    *(uint8_t*)0x7fff001feddd = t458;
    *(uint8_t*)0x7fff001feddc = t459;
    *(uint8_t*)0x7fff001feddb = t460;
    *(uint8_t*)0x7fff001fedda = t461;
    *(uint8_t*)0x7fff001fedd9 = t462;
    *(uint64_t*)0x7fff001fedd8 = v3772;

    // 0x142b847bf: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3172;

    // 0x142b847ed: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3857;

    // 0x142b847f4: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x142b84801: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0xf4;
    *(uint8_t*)0x7fff001fedc6 = 0xeb;
    *(uint8_t*)0x7fff001fedc5 = 0xc6;
    *(uint8_t*)0x7fff001fedc4 = 0x59;
    *(uint8_t*)0x7fff001fedc3 = 0xda;
    *(uint8_t*)0x7fff001fedc2 = 0x17;
    *(uint8_t*)0x7fff001fedc1 = 0x4c;
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x142b84821: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3935;

    // 0x142b84828: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3953;

    // 0x142b8484e: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v3990;

    // 0x142b84860: mov dword ptr [rbp - 0x40], esi
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x142b84888: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b8489d: mov qword ptr [r13 + r15], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v4103;

    // 0x142b848e0: cmp qword ptr [rbp - 0x48], r8
    *(bytes<0>*)<sym> = v3857;

    // 0x142b848e7: cmp rdi, r8
    *(bytes<0>*)<sym> = v4008;

    // 0x142b84908: cmp ebx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x4471b131;

    // 0x142b8493b: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b84943: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x3ba081;

    // 0x142b84978: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x80;
    *(uint8_t*)0x7fff001fedce = 0x1d;
    *(uint8_t*)0x7fff001fedcd = 0xd0;
    *(uint8_t*)0x7fff001fedcc = 0x40;
    *(uint8_t*)0x7fff001fedcb = 0xc4;
    *(uint8_t*)0x7fff001fedca = 0x71;
    *(uint8_t*)0x7fff001fedc9 = 0xb1;
    *(uint64_t*)0x7fff001fedc8 = v4443;

    // 0x142b849d1: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x14;
    *(uint8_t*)0x7fff001fede9 = 0xff;
    *(uint64_t*)0x7fff001fede8 = v4560;

    // 0x142b84aac: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t463;
    *(uint8_t*)0x7fff001fedd6 = t464;
    *(uint8_t*)0x7fff001fedd5 = t465;
    *(uint8_t*)0x7fff001fedd4 = t466;
    *(uint8_t*)0x7fff001fedd3 = t467;
    *(uint8_t*)0x7fff001fedd2 = t468;
    *(uint8_t*)0x7fff001fedd1 = t469;
    *(uint64_t*)0x7fff001fedd0 = v4817;

    // 0x142b84aff: cmp r8, rax
    *(bytes<0>*)<sym> = t470;

    // 0x142b84b0a: and eax, esi
    *(bytes<0>*)<sym> = t471;

    // 0x142b84b0f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t472;
    *(uint8_t*)0x7fff001fee0e = t473;
    *(uint8_t*)0x7fff001fee0d = t474;
    *(uint8_t*)0x7fff001fee0c = t475;
    *(uint8_t*)0x7fff001fee0b = t476;
    *(uint8_t*)0x7fff001fee0a = t477;
    *(uint8_t*)0x7fff001fee09 = t478;
    *(uint64_t*)0x7fff001fee08 = v4934;

    // 0x142b84c1f: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5244;

    // 0x142b84c32: and ecx, r10d
    *(bytes<0>*)<sym> = t479;

    // 0x142b84c38: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t480;
    *(uint8_t*)0x7fff001fee1e = t481;
    *(uint8_t*)0x7fff001fee1d = t482;
    *(uint8_t*)0x7fff001fee1c = t483;
    *(uint8_t*)0x7fff001fee1b = t484;
    *(uint8_t*)0x7fff001fee1a = t485;
    *(uint8_t*)0x7fff001fee19 = t486;
    *(uint64_t*)0x7fff001fee18 = v5273;

    // 0x142b84c6b: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t487;
    *(uint8_t*)0x7fff001fede6 = t488;
    *(uint8_t*)0x7fff001fede5 = t489;
    *(uint8_t*)0x7fff001fede4 = t490;
    *(uint8_t*)0x7fff001fede3 = t491;
    *(uint8_t*)0x7fff001fede2 = t492;
    *(uint8_t*)0x7fff001fede1 = t493;
    *(uint64_t*)0x7fff001fede0 = v5344;

    // 0x142b84d54: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5612;

    // 0x142b84da4: cmp r11, rcx
    *(bytes<0>*)<sym> = t494;

    // 0x142b84db0: movzx ecx, dl
    *(bytes<0>*)<sym> = t495;
    *(bytes<0>*)<sym> = t496;

    // 0x142b84db3: and esi, ecx
    *(bytes<0>*)<sym> = t497;

    // 0x142b84db8: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t498;
    *(uint8_t*)0x7fff001fedfe = t499;
    *(uint8_t*)0x7fff001fedfd = t500;
    *(uint8_t*)0x7fff001fedfc = t501;
    *(uint8_t*)0x7fff001fedfb = t502;
    *(uint8_t*)0x7fff001fedfa = t503;
    *(uint8_t*)0x7fff001fedf9 = t504;
    *(uint64_t*)0x7fff001fedf8 = v5726;

    // 0x142b84deb: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t505;
    *(uint8_t*)0x7fff001fedf6 = t506;
    *(uint8_t*)0x7fff001fedf5 = t507;
    *(uint8_t*)0x7fff001fedf4 = t508;
    *(uint8_t*)0x7fff001fedf3 = t509;
    *(uint8_t*)0x7fff001fedf2 = t510;
    *(uint8_t*)0x7fff001fedf1 = t511;
    *(uint64_t*)0x7fff001fedf0 = v5797;

    // 0x142b84dfb: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t512;
    *(uint8_t*)0x7fff001fed96 = t513;
    *(uint8_t*)0x7fff001fed95 = t514;
    *(uint8_t*)0x7fff001fed94 = t515;
    *(uint8_t*)0x7fff001fed93 = t516;
    *(uint8_t*)0x7fff001fed92 = t517;
    *(uint8_t*)0x7fff001fed91 = t518;
    *(uint64_t*)0x7fff001fed90 = v5629;

    // 0x142b84ee0: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6080;

    // 0x142b84f26: mov qword ptr [rcx + r11], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6150;

    // 0x142b84f43: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x8f5a3a71c6b71d29;

    // 0x142b84fd6: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t519;
    *(uint8_t*)0x7fff001fee06 = t520;
    *(uint8_t*)0x7fff001fee05 = t521;
    *(uint8_t*)0x7fff001fee04 = t522;
    *(uint8_t*)0x7fff001fee03 = t523;
    *(uint8_t*)0x7fff001fee02 = t524;
    *(uint8_t*)0x7fff001fee01 = t525;
    *(uint64_t*)0x7fff001fee00 = v6378;

    // 0x142b8505d: mov qword ptr [r13], r14
    *(uint8_t*)0x7fff001fee47 = t519;
    *(uint8_t*)0x7fff001fee46 = t520;
    *(uint8_t*)0x7fff001fee45 = t521;
    *(uint8_t*)0x7fff001fee44 = t522;
    *(uint8_t*)0x7fff001fee43 = t523;
    *(uint8_t*)0x7fff001fee42 = t524;
    *(uint8_t*)0x7fff001fee41 = t525;
    *(uint64_t*)0x7fff001fee40 = v6378;

    // 0x142b85061: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t526;
    *(uint8_t*)0x7fff001fee4e = t527;
    *(uint8_t*)0x7fff001fee4d = t528;
    *(uint8_t*)0x7fff001fee4c = t529;
    *(uint8_t*)0x7fff001fee4b = t530;
    *(uint8_t*)0x7fff001fee4a = t531;
    *(uint8_t*)0x7fff001fee49 = t532;
    *(uint64_t*)0x7fff001fee48 = v6581;

    // 0x142b850e0: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t533;
    *(uint8_t*)0x7fff001fee76 = t534;
    *(uint8_t*)0x7fff001fee75 = t535;
    *(uint8_t*)0x7fff001fee74 = t536;
    *(uint8_t*)0x7fff001fee73 = t537;
    *(uint8_t*)0x7fff001fee72 = t538;
    *(uint8_t*)0x7fff001fee71 = t539;
    *(uint64_t*)0x7fff001fee70 = v6762;

    // 0x142b85108: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6756;

    // 0x142b8511d: mov qword ptr [r13 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v6841;

    // 0x142b85155: or edi, eax
    *(bytes<0>*)<sym> = t540;

    // 0x142b85157: cmp rsi, r8
    *(bytes<0>*)<sym> = v6894;

    // 0x142b8515a: adc ecx, eax
    *(bytes<0>*)<sym> = t541;

    // 0x142b8515f: cmp rsi, rdx
    *(bytes<0>*)<sym> = v6894;

    // 0x142b85162: sbb ecx, edi
    *(bytes<0>*)<sym> = t542;

    // 0x142b851d7: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t543;
    *(uint8_t*)0x7fff001fef2e = t544;
    *(uint8_t*)0x7fff001fef2d = t545;
    *(uint8_t*)0x7fff001fef2c = t546;
    *(uint8_t*)0x7fff001fef2b = t547;
    *(uint8_t*)0x7fff001fef2a = t548;
    *(uint8_t*)0x7fff001fef29 = t549;
    *(uint64_t*)0x7fff001fef28 = v7121;

    // 0x142b85203: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t550;
    *(uint8_t*)0x7fff001fef36 = t551;
    *(uint8_t*)0x7fff001fef35 = t552;
    *(uint8_t*)0x7fff001fef34 = t553;
    *(uint8_t*)0x7fff001fef33 = t554;
    *(uint8_t*)0x7fff001fef32 = t555;
    *(uint8_t*)0x7fff001fef31 = t556;
    *(uint64_t*)0x7fff001fef30 = v7181;

    // 0x142b852a8: mov qword ptr [r13 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t557;
    *(uint8_t*)0x7fff001fefb6 = t558;
    *(uint8_t*)0x7fff001fefb5 = t559;
    *(uint8_t*)0x7fff001fefb4 = t560;
    *(uint8_t*)0x7fff001fefb3 = t561;
    *(uint8_t*)0x7fff001fefb2 = t562;
    *(uint8_t*)0x7fff001fefb1 = t563;
    *(uint64_t*)0x7fff001fefb0 = v7373;

    // 0x142b852e0: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t564;
    *(uint8_t*)0x7fff001fefde = t565;
    *(uint8_t*)0x7fff001fefdd = t566;
    *(uint8_t*)0x7fff001fefdc = t567;
    *(uint8_t*)0x7fff001fefdb = t568;
    *(uint8_t*)0x7fff001fefda = t569;
    *(uint8_t*)0x7fff001fefd9 = t570;
    *(uint64_t*)0x7fff001fefd8 = v7444;

    // 0x142b8531a: mov qword ptr [r13 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t571;
    *(uint8_t*)0x7fff001fefe6 = t572;
    *(uint8_t*)0x7fff001fefe5 = t573;
    *(uint8_t*)0x7fff001fefe4 = t574;
    *(uint8_t*)0x7fff001fefe3 = t575;
    *(uint8_t*)0x7fff001fefe2 = t576;
    *(uint8_t*)0x7fff001fefe1 = t577;
    *(uint64_t*)0x7fff001fefe0 = v7501;

    // 0x140439792: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x97;
    *(uint64_t*)0x7fff001fee38 = 0x140439797;

    // 0x14043979f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x97;
    *(uint64_t*)0x7fff001feff8 = 0x1404397a3;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v7772;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t578;
    *(uint8_t*)0x7fff001fefee = t579;
    *(uint8_t*)0x7fff001fefed = t580;
    *(uint8_t*)0x7fff001fefec = t581;
    *(uint8_t*)0x7fff001fefeb = t582;
    *(uint8_t*)0x7fff001fefea = t583;
    *(uint8_t*)0x7fff001fefe9 = t584;
    *(uint64_t*)0x7fff001fefe8 = v7780;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t585;
    *(uint8_t*)0x7fff001fefe6 = t586;
    *(uint8_t*)0x7fff001fefe5 = t587;
    *(uint8_t*)0x7fff001fefe4 = t588;
    *(uint8_t*)0x7fff001fefe3 = t589;
    *(uint8_t*)0x7fff001fefe2 = t590;
    *(uint8_t*)0x7fff001fefe1 = t591;
    *(uint64_t*)0x7fff001fefe0 = v7812;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t592;
    *(uint8_t*)0x7fff001fefde = t593;
    *(uint8_t*)0x7fff001fefdd = t594;
    *(uint8_t*)0x7fff001fefdc = t595;
    *(uint8_t*)0x7fff001fefdb = t596;
    *(uint8_t*)0x7fff001fefda = t597;
    *(uint8_t*)0x7fff001fefd9 = t598;
    *(uint64_t*)0x7fff001fefd8 = v7810;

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
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;
```
