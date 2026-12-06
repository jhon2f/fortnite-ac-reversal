# Devirtualized pseudocode — chain driver_14044be72

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044be72` |
| seed | `0xe9c1973bd732beb5` |
| insns_emulated | `3682` |
| expected_insns | `983` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a62` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 958 |
| raw mem_writes | 6468 |
| stmts after lifting | 2310 |
| constant-only writes before fold | 1203 |
| constant-only writes after fold  | 1203 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 631 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a64
```

## CSE common sub-expressions

```
    t1 = (v3811 ^ v3807)
    t2 = (v3813 * v3807)
    t3 = (v3824 >> 0x3c)
    t4 = (v3833 >> 0x20)
    t5 = (v3835 >> (zext<64>(extract<7:0>(v3826)) & 0x3f))
    t6 = (v3851 ^ v3849)
    t7 = (v3853 * v3849)
    t8 = (v3864 >> 0x3c)
    t9 = (v3873 >> 0x20)
   t10 = (v3875 >> (zext<64>(extract<7:0>(v3866)) & 0x3f))
   t11 = (v3842 ^ v3820)
   t12 = (v3889 * v3807)
   t13 = (v3882 ^ v3860)
   t14 = (v3900 * v3849)
   t15 = (v3907 ^ v3896)
   t16 = (v3918 ^ v3911)
   t17 = (v3942 ^ v3940)
   t18 = (v3946 * v3940)
   t19 = (v3957 >> 0x3c)
   t20 = (v3966 >> 0x20)
   t21 = (v3968 >> (zext<64>(extract<7:0>(v3959)) & 0x3f))
   t22 = (v3975 ^ v3953)
   t23 = (v3982 * v3940)
   t24 = (v3989 ^ v3896)
   t25 = (v4000 ^ v3993)
   t26 = (v4024 ^ v4022)
   t27 = (v4026 * v4022)
   t28 = (v4037 >> 0x3c)
   t29 = (v4046 >> 0x20)
   t30 = (v4048 >> (zext<64>(extract<7:0>(v4039)) & 0x3f))
   t31 = (v4055 ^ v4033)
   t32 = (v4062 * v4022)
   t33 = (v4069 ^ v3896)
   t34 = (v4080 ^ v4073)
   t35 = (v4136 | v3927)
   t36 = (v4138 | v4082)
   t37 = concat(0x0, ((v4157 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4374)
   t39 = (v4639 | v4652)
   t40 = (v4654 * v4672)
   t41 = (v4689 * v4674)
   t42 = (v4691 - v4672)
   t43 = (v4161 + v4706)
   t44 = (v4853 ^ v4851)
   t45 = (v4855 * v4851)
   t46 = (v4866 >> 0x3c)
   t47 = (v4875 >> 0x20)
   t48 = (v4877 >> (zext<64>(extract<7:0>(v4868)) & 0x3f))
   t49 = (v4884 ^ v4862)
   t50 = (v4903 * v4851)
   t51 = (v4910 ^ v3896)
   t52 = (v4940 - v4899)
   t53 = (v4950 + v4942)
   t54 = (v4952 * v4382)
   t55 = (v4960 + v4899)
   t56 = (v5200 - v5198)
   t57 = (v5418 - v5198)
   t58 = (v5420 - v5223)
   t59 = (v5436 + v5428)
   t60 = (v4964 + v5452)
   t61 = (v5482 + v5484)
   t62 = (v5198 + v5484)
   t63 = (v5502 - v5494)
   t64 = (v5486 + v5723)
   t65 = (v5914 - v4964)
   t66 = (v5916 - v5223)
   t67 = (v5932 - v5723)
   t68 = (v5948 + v5940)
   t69 = (v5981 & v5983)
   t70 = (v5985 + v5985)
   t71 = (v5983 + v6000)
   t72 = (v6002 - v5992)
   t73 = (v6014 * v6016)
   t74 = (v6024 * v6022)
   t75 = (v6004 & v6032)
   t76 = (v6041 >> 0x29)
   t77 = (v6050 >> 0x28)
   t78 = zext<?>(v6059)
   t79 = zext<?>(v6075)
   t80 = (v6006 & v6032)
   t81 = zext<?>(v6099)
   t82 = zext<?>(v6108)
   t83 = (v6109 << 0x29)
   t84 = (v6117 | v6084)
   t85 = (v6124 + v6028)
   t86 = (v6131 * v4654)
   t87 = (v6018 + v6133)
   t88 = (v6165 * v6026)
   t89 = (v6167 - v6133)
   t90 = (v6133 + v6179)
   t91 = (v6028 - v6213)
   t92 = (v6237 * v6026)
   t93 = (v6244 - v6213)
   t94 = (v6179 + v6137)
   t95 = (v6248 - v6266)
   t96 = (v6256 + v6266)
   t97 = (v6300 | v4002)
   t98 = (v6309 - v6311)
   t99 = concat(extract<63:8>(v6026), 0x0)
  t100 = concat(extract<63:8>(v6026), 0xb0)
  t101 = concat(extract<63:8>(v6365), 0x0)
  t102 = (v6302 | v3920)
  t103 = concat(0x0, ((v6415 == 0) ? 0x1 : 0x0))
  t104 = concat(0x0, (0xb0 & ((v6415 == 0) ? 0x1 : 0x0)))
  t105 = zext<?>(v6434)
  t106 = (v6435 | v6264)
  t107 = (v6437 | v6444)
  t108 = (v6473 * v6453)
  t109 = (v6479 + v6475)
  t110 = (v6481 * v6384)
  t111 = (v6522 - v6124)
  t112 = (v6532 * v6504)
  t113 = -(v6124)
  t114 = (v6534 + v6124)
  t115 = (v6540 - v6534)
  t116 = (v6524 - v6534)
  t117 = (v6548 + v6566)
  t118 = (v6558 - v6566)
  t119 = (v6595 + v6570)
  t120 = (v6630 * v6622)
  t121 = (v6638 * v6636)
  t122 = (v6640 + v6624)
  t123 = (v6632 * v6618)
  t124 = (v6658 + v6652)
  t125 = (v6662 + v6652)
  t126 = (v6644 + v6682)
  t127 = (v6674 - v6682)
  t128 = (v6702 + v6686)
  t129 = (v6748 & v6750)
  t130 = (v6738 & v6750)
  t131 = (v6727 >> 0x29)
  t132 = zext<?>(v6782)
  t133 = zext<?>(v6798)
  t134 = zext<?>(v6822)
  t135 = (v6823 << 0x29)
  t136 = (v6906 * v6628)
  t137 = (v6877 + v6914)
  t138 = (v6883 - v6914)
  t139 = (v6918 + v6958)
  t140 = (v6950 - v6958)
  t141 = (v6978 + v6962)
  t142 = (v6999 - v6838)
  t143 = (v7023 - v7025)
  t144 = concat(extract<63:8>(v7013), 0xb0)
  t145 = concat(extract<63:8>(v7118), 0x1)
  t146 = concat(extract<63:8>(v7118), 0x0)
  t147 = (v7180 + v7025)
  t148 = (v7203 - v7205)
  t149 = (v7215 + v7205)
  t150 = (v7238 * v4674)
  t151 = (v7240 + v3007)
  t152 = (v7252 + v4706)
  t153 = (v7244 + v7264)
  t154 = (v7254 - v7264)
  t155 = (v7284 - v7264)
  t156 = (v7268 + v7296)
  t157 = (v7286 - v7296)
  t158 = (v7376 + v4921)
  t159 = (v7378 * v4382)
  t160 = (v7400 - v7386)
  t161 = (v7418 + v7416)
  t162 = (v7432 - v7386)
  t163 = (v7434 - v7428)
  t164 = (v7452 + v7450)
  t165 = (v7386 + v5452)
  t166 = (v7462 + v7428)
  t167 = (v7478 + v7470)
  t168 = (v7596 * v7598)
  t169 = (v7604 + v7600)
  t170 = (v7600 - v7614)
  t171 = (v7626 + v7618)
  t172 = (v7598 * v7640)
  t173 = (v7618 - v7636)
  t174 = (v7646 + v7640)
  t175 = (v7642 + v7557)
  t176 = (v7666 + v7614)
  t177 = (v7674 + v7636)
  t178 = (v7698 + v7690)
  t179 = (v7700 + v5962)
  t180 = (v7884 * v7882)
  t181 = (v7890 >> 0x20)
  t182 = (v7899 >> 0x3c)
  t183 = (v7892 >> (zext<64>(extract<7:0>(v7901)) & 0x3f))
  t184 = (v7908 ^ v7886)
  t185 = (v7917 * v7882)
  t186 = (v7924 ^ v7878)
  t187 = (v7880 << 0x30)
  t188 = (v7935 | v7774)
  t189 = (v7949 * v7928)
  t190 = -(v7951)
  t191 = (v7967 * v7928)
  t192 = (v7973 ^ v7878)
  t193 = (v7975 ^ v7969)
  t194 = (v7989 * v7928)
  t195 = (v7995 - v7991)
  t196 = extract<63:56>(v2048)
  t197 = extract<55:48>(v2048)
  t198 = extract<47:40>(v2048)
  t199 = extract<39:32>(v2048)
  t200 = extract<31:24>(v2048)
  t201 = extract<23:16>(v2048)
  t202 = extract<15:8>(v2048)
  t203 = extract<63:56>(v2050)
  t204 = extract<55:48>(v2050)
  t205 = extract<47:40>(v2050)
  t206 = extract<39:32>(v2050)
  t207 = extract<31:24>(v2050)
  t208 = extract<23:16>(v2050)
  t209 = extract<15:8>(v2050)
  t210 = extract<63:56>(v2054)
  t211 = extract<55:48>(v2054)
  t212 = extract<47:40>(v2054)
  t213 = extract<39:32>(v2054)
  t214 = extract<31:24>(v2054)
  t215 = extract<23:16>(v2054)
  t216 = extract<15:8>(v2054)
  t217 = extract<63:56>(v2058)
  t218 = extract<55:48>(v2058)
  t219 = extract<47:40>(v2058)
  t220 = extract<39:32>(v2058)
  t221 = extract<31:24>(v2058)
  t222 = extract<23:16>(v2058)
  t223 = extract<15:8>(v2058)
  t224 = extract<63:56>(v2056)
  t225 = extract<55:48>(v2056)
  t226 = extract<47:40>(v2056)
  t227 = extract<39:32>(v2056)
  t228 = extract<31:24>(v2056)
  t229 = extract<23:16>(v2056)
  t230 = extract<15:8>(v2056)
  t231 = extract<63:56>(v2051)
  t232 = extract<55:48>(v2051)
  t233 = extract<47:40>(v2051)
  t234 = extract<39:32>(v2051)
  t235 = extract<31:24>(v2051)
  t236 = extract<23:16>(v2051)
  t237 = extract<15:8>(v2051)
  t238 = extract<63:56>(v2053)
  t239 = extract<55:48>(v2053)
  t240 = extract<47:40>(v2053)
  t241 = extract<39:32>(v2053)
  t242 = extract<31:24>(v2053)
  t243 = extract<23:16>(v2053)
  t244 = extract<15:8>(v2053)
  t245 = extract<63:56>(v2055)
  t246 = extract<55:48>(v2055)
  t247 = extract<47:40>(v2055)
  t248 = extract<39:32>(v2055)
  t249 = extract<31:24>(v2055)
  t250 = extract<23:16>(v2055)
  t251 = extract<15:8>(v2055)
  t252 = extract<63:56>(v2057)
  t253 = extract<55:48>(v2057)
  t254 = extract<47:40>(v2057)
  t255 = extract<39:32>(v2057)
  t256 = extract<31:24>(v2057)
  t257 = extract<23:16>(v2057)
  t258 = extract<15:8>(v2057)
  t259 = extract<63:56>(v2403)
  t260 = extract<55:48>(v2403)
  t261 = extract<47:40>(v2403)
  t262 = extract<39:32>(v2403)
  t263 = extract<31:24>(v2403)
  t264 = extract<23:16>(v2403)
  t265 = extract<15:8>(v2403)
  t266 = extract<63:56>(v2059)
  t267 = extract<55:48>(v2059)
  t268 = extract<47:40>(v2059)
  t269 = extract<39:32>(v2059)
  t270 = extract<31:24>(v2059)
  t271 = extract<23:16>(v2059)
  t272 = extract<15:8>(v2059)
  t273 = extract<63:56>(v2049)
  t274 = extract<55:48>(v2049)
  t275 = extract<47:40>(v2049)
  t276 = extract<39:32>(v2049)
  t277 = extract<31:24>(v2049)
  t278 = extract<23:16>(v2049)
  t279 = extract<15:8>(v2049)
  t280 = extract<63:56>(v2805)
  t281 = extract<55:48>(v2805)
  t282 = extract<47:40>(v2805)
  t283 = extract<39:32>(v2805)
  t284 = extract<31:24>(v2805)
  t285 = extract<23:16>(v2805)
  t286 = extract<15:8>(v2805)
  t287 = extract<63:56>(v2818)
  t288 = extract<55:48>(v2818)
  t289 = extract<47:40>(v2818)
  t290 = extract<39:32>(v2818)
  t291 = extract<31:24>(v2818)
  t292 = extract<23:16>(v2818)
  t293 = extract<15:8>(v2818)
  t294 = extract<63:56>(v2907)
  t295 = extract<55:48>(v2907)
  t296 = extract<47:40>(v2907)
  t297 = extract<39:32>(v2907)
  t298 = extract<31:24>(v2907)
  t299 = extract<23:16>(v2907)
  t300 = extract<15:8>(v2907)
  t301 = extract<63:56>(v2940)
  t302 = extract<55:48>(v2940)
  t303 = extract<47:40>(v2940)
  t304 = extract<39:32>(v2940)
  t305 = extract<31:24>(v2940)
  t306 = extract<23:16>(v2940)
  t307 = extract<15:8>(v2940)
  t308 = extract<63:56>(v2955)
  t309 = extract<55:48>(v2955)
  t310 = extract<47:40>(v2955)
  t311 = extract<39:32>(v2955)
  t312 = extract<31:24>(v2955)
  t313 = extract<23:16>(v2955)
  t314 = extract<15:8>(v2955)
  t315 = extract<63:56>(v2981)
  t316 = extract<55:48>(v2981)
  t317 = extract<47:40>(v2981)
  t318 = extract<39:32>(v2981)
  t319 = extract<31:24>(v2981)
  t320 = extract<23:16>(v2981)
  t321 = extract<15:8>(v2981)
  t322 = extract<63:56>(v2994)
  t323 = extract<55:48>(v2994)
  t324 = extract<47:40>(v2994)
  t325 = extract<39:32>(v2994)
  t326 = extract<31:24>(v2994)
  t327 = extract<23:16>(v2994)
  t328 = extract<15:8>(v2994)
  t329 = extract<63:56>(v3007)
  t330 = extract<55:48>(v3007)
  t331 = extract<47:40>(v3007)
  t332 = extract<39:32>(v3007)
  t333 = extract<31:24>(v3007)
  t334 = extract<23:16>(v3007)
  t335 = extract<15:8>(v3007)
  t336 = extract<63:56>(v3020)
  t337 = extract<55:48>(v3020)
  t338 = extract<47:40>(v3020)
  t339 = extract<39:32>(v3020)
  t340 = extract<31:24>(v3020)
  t341 = extract<23:16>(v3020)
  t342 = extract<15:8>(v3020)
  t343 = extract<63:56>(v3920)
  t344 = extract<55:48>(v3920)
  t345 = extract<47:40>(v3920)
  t346 = extract<39:32>(v3920)
  t347 = extract<31:24>(v3920)
  t348 = extract<23:16>(v3920)
  t349 = extract<15:8>(v3920)
  t350 = extract<63:56>(v4002)
  t351 = extract<55:48>(v4002)
  t352 = extract<47:40>(v4002)
  t353 = extract<39:32>(v4002)
  t354 = extract<31:24>(v4002)
  t355 = extract<23:16>(v4002)
  t356 = extract<15:8>(v4002)
  t357 = extract<63:56>(v4082)
  t358 = extract<55:48>(v4082)
  t359 = extract<47:40>(v4082)
  t360 = extract<39:32>(v4082)
  t361 = extract<31:24>(v4082)
  t362 = extract<23:16>(v4082)
  t363 = extract<15:8>(v4082)
  t364 = (extract<31:0>(v4189) & 0x1)
  t365 = extract<63:56>(v4382)
  t366 = extract<55:48>(v4382)
  t367 = extract<47:40>(v4382)
  t368 = extract<39:32>(v4382)
  t369 = extract<31:24>(v4374)
  t370 = extract<23:16>(v4374)
  t371 = extract<15:8>(v4374)
  t372 = extract<63:56>(v4654)
  t373 = extract<55:48>(v4654)
  t374 = extract<47:40>(v4654)
  t375 = extract<39:32>(v4654)
  t376 = extract<31:24>(v4654)
  t377 = extract<23:16>(v4654)
  t378 = extract<15:8>(v4654)
  t379 = extract<63:56>(v4674)
  t380 = extract<55:48>(v4674)
  t381 = extract<47:40>(v4674)
  t382 = extract<39:32>(v4674)
  t383 = extract<31:24>(v4674)
  t384 = extract<23:16>(v4674)
  t385 = extract<15:8>(v4674)
  t386 = extract<63:56>(v4691)
  t387 = extract<55:48>(v4691)
  t388 = extract<47:40>(v4691)
  t389 = extract<39:32>(v4691)
  t390 = extract<31:24>(v4691)
  t391 = extract<23:16>(v4691)
  t392 = extract<15:8>(v4691)
  t393 = extract<63:56>(v4706)
  t394 = extract<55:48>(v4706)
  t395 = extract<47:40>(v4706)
  t396 = extract<39:32>(v4706)
  t397 = extract<31:24>(v4706)
  t398 = extract<23:16>(v4706)
  t399 = extract<15:8>(v4706)
  t400 = extract<63:56>(v4725)
  t401 = extract<55:48>(v4725)
  t402 = extract<47:40>(v4725)
  t403 = extract<39:32>(v4725)
  t404 = extract<31:24>(v4725)
  t405 = extract<23:16>(v4725)
  t406 = extract<15:8>(v4725)
  t407 = extract<63:56>(v4921)
  t408 = extract<55:48>(v4921)
  t409 = extract<47:40>(v4921)
  t410 = extract<39:32>(v4921)
  t411 = extract<31:24>(v4921)
  t412 = extract<23:16>(v4921)
  t413 = extract<15:8>(v4921)
  t414 = extract<63:56>(v5962)
  t415 = extract<55:48>(v5962)
  t416 = extract<47:40>(v5962)
  t417 = extract<39:32>(v5962)
  t418 = extract<31:24>(v5962)
  t419 = extract<23:16>(v5962)
  t420 = extract<15:8>(v5962)
  t421 = (extract<31:0>(v6052) & 0x466657)
  t422 = (v6034 - v6000)
  t423 = (extract<31:0>(v6043) + zext<?>(v6069))
  t424 = (v6034 - v6084)
  t425 = (v6075 - (v6059 + zext<?>(v6093)))
  t426 = (v6099 + 0x23332b)
  t427 = extract<63:56>(v6365)
  t428 = extract<55:48>(v6365)
  t429 = extract<47:40>(v6365)
  t430 = extract<39:32>(v6365)
  t431 = extract<31:24>(v6365)
  t432 = extract<23:16>(v6365)
  t433 = extract<15:8>(v6365)
  t434 = (0xb0 & ((v6415 == 0) ? 0x1 : 0x0))
  t435 = zext<?>(v6433)
  t436 = extract<63:56>(v6489)
  t437 = extract<55:48>(v6489)
  t438 = extract<47:40>(v6489)
  t439 = extract<39:32>(v6489)
  t440 = extract<31:24>(v6489)
  t441 = extract<23:16>(v6489)
  t442 = extract<15:8>(v6489)
  t443 = extract<63:56>(v6504)
  t444 = extract<55:48>(v6504)
  t445 = extract<47:40>(v6504)
  t446 = extract<39:32>(v6504)
  t447 = extract<63:56>(v6599)
  t448 = extract<55:48>(v6599)
  t449 = extract<47:40>(v6599)
  t450 = extract<39:32>(v6599)
  t451 = extract<31:24>(v6599)
  t452 = extract<23:16>(v6599)
  t453 = extract<15:8>(v6599)
  t454 = extract<63:56>(v6706)
  t455 = extract<55:48>(v6706)
  t456 = extract<47:40>(v6706)
  t457 = extract<39:32>(v6706)
  t458 = extract<31:24>(v6706)
  t459 = extract<23:16>(v6706)
  t460 = extract<15:8>(v6706)
  t461 = extract<31:0>(v6773)
  t462 = (v6759 - v6752)
  t463 = (extract<31:0>(v6773) + zext<?>(v6792))
  t464 = (v6798 - (v6782 + zext<?>(v6816)))
  t465 = extract<63:56>(v7055)
  t466 = extract<55:48>(v7055)
  t467 = extract<47:40>(v7055)
  t468 = extract<39:32>(v7055)
  t469 = extract<31:24>(v7055)
  t470 = extract<23:16>(v7055)
  t471 = extract<15:8>(v7055)
  t472 = extract<63:56>(v6292)
  t473 = extract<55:48>(v6292)
  t474 = extract<47:40>(v6292)
  t475 = extract<39:32>(v6292)
  t476 = extract<31:24>(v6292)
  t477 = extract<23:16>(v6292)
  t478 = extract<15:8>(v6292)
  t479 = extract<63:56>(v7079)
  t480 = extract<55:48>(v7079)
  t481 = extract<47:40>(v7079)
  t482 = extract<39:32>(v7079)
  t483 = extract<31:24>(v7079)
  t484 = extract<23:16>(v7079)
  t485 = extract<15:8>(v7079)
  t486 = extract<63:56>(v7092)
  t487 = extract<55:48>(v7092)
  t488 = extract<47:40>(v7092)
  t489 = extract<39:32>(v7092)
  t490 = extract<31:24>(v7092)
  t491 = extract<23:16>(v7092)
  t492 = extract<15:8>(v7092)
  t493 = extract<63:56>(v7105)
  t494 = extract<55:48>(v7105)
  t495 = extract<47:40>(v7105)
  t496 = extract<39:32>(v7105)
  t497 = extract<31:24>(v7105)
  t498 = extract<23:16>(v7105)
  t499 = extract<15:8>(v7105)
  t500 = extract<63:56>(v7118)
  t501 = extract<55:48>(v7118)
  t502 = extract<47:40>(v7118)
  t503 = extract<39:32>(v7118)
  t504 = extract<31:24>(v7118)
  t505 = extract<23:16>(v7118)
  t506 = extract<15:8>(v7118)
  t507 = extract<63:56>(v7021)
  t508 = extract<55:48>(v7021)
  t509 = extract<47:40>(v7021)
  t510 = extract<39:32>(v7021)
  t511 = extract<31:24>(v7021)
  t512 = extract<23:16>(v7021)
  t513 = extract<15:8>(v7021)
  t514 = extract<63:56>(v6982)
  t515 = extract<55:48>(v6982)
  t516 = extract<47:40>(v6982)
  t517 = extract<39:32>(v6982)
  t518 = extract<31:24>(v6982)
  t519 = extract<23:16>(v6982)
  t520 = extract<15:8>(v6982)
  t521 = extract<63:56>(v7184)
  t522 = extract<55:48>(v7184)
  t523 = extract<47:40>(v7184)
  t524 = extract<39:32>(v7184)
  t525 = extract<31:24>(v7184)
  t526 = extract<23:16>(v7184)
  t527 = extract<15:8>(v7184)
  t528 = extract<63:56>(v7219)
  t529 = extract<55:48>(v7219)
  t530 = extract<47:40>(v7219)
  t531 = extract<39:32>(v7219)
  t532 = extract<31:24>(v7219)
  t533 = extract<23:16>(v7219)
  t534 = extract<15:8>(v7219)
  t535 = extract<63:56>(v7322)
  t536 = extract<55:48>(v7322)
  t537 = extract<47:40>(v7322)
  t538 = extract<39:32>(v7322)
  t539 = extract<31:24>(v7322)
  t540 = extract<23:16>(v7322)
  t541 = extract<15:8>(v7322)
  t542 = extract<63:56>(v7492)
  t543 = extract<55:48>(v7492)
  t544 = extract<47:40>(v7492)
  t545 = extract<39:32>(v7492)
  t546 = extract<31:24>(v7492)
  t547 = extract<23:16>(v7492)
  t548 = extract<15:8>(v7492)
  t549 = extract<63:56>(v7756)
  t550 = extract<55:48>(v7756)
  t551 = extract<47:40>(v7756)
  t552 = extract<39:32>(v7756)
  t553 = extract<31:24>(v7756)
  t554 = extract<23:16>(v7756)
  t555 = extract<15:8>(v7756)
  t556 = extract<63:56>(v7764)
  t557 = extract<55:48>(v7764)
  t558 = extract<47:40>(v7764)
  t559 = extract<39:32>(v7764)
  t560 = extract<31:24>(v7764)
  t561 = extract<23:16>(v7764)
  t562 = extract<15:8>(v7764)
  t563 = extract<63:56>(v7796)
  t564 = extract<55:48>(v7796)
  t565 = extract<47:40>(v7796)
  t566 = extract<39:32>(v7796)
  t567 = extract<31:24>(v7796)
  t568 = extract<23:16>(v7796)
  t569 = extract<15:8>(v7796)
  t570 = extract<63:56>(v7794)
  t571 = extract<55:48>(v7794)
  t572 = extract<47:40>(v7794)
  t573 = extract<39:32>(v7794)
  t574 = extract<31:24>(v7794)
  t575 = extract<23:16>(v7794)
  t576 = extract<15:8>(v7794)
  t577 = extract<7:0>(v7942)
  t578 = (0x2 * extract<7:0>(v7942))
  t579 = (0x3 * extract<7:0>(v7942))
  t580 = (0x4 * extract<7:0>(v7942))
  t581 = (0x5 * extract<7:0>(v7942))
  t582 = (0x6 * extract<7:0>(v7942))
  t583 = (0x7 * extract<7:0>(v7942))
  t584 = (0x8 * extract<7:0>(v7942))
  t585 = (0x9 * extract<7:0>(v7942))
  t586 = (0xa * extract<7:0>(v7942))
  t587 = (0xb * extract<7:0>(v7942))
  t588 = (0xc * extract<7:0>(v7942))
  t589 = (0xd * extract<7:0>(v7942))
  t590 = (0xe * extract<7:0>(v7942))
  t591 = (0xf * extract<7:0>(v7942))
  t592 = (0x10 * extract<7:0>(v7942))
  t593 = (0x11 * extract<7:0>(v7942))
  t594 = (0x12 * extract<7:0>(v7942))
  t595 = (0x13 * extract<7:0>(v7942))
  t596 = (0x14 * extract<7:0>(v7942))
  t597 = (0x15 * extract<7:0>(v7942))
  t598 = (0x16 * extract<7:0>(v7942))
  t599 = (0x17 * extract<7:0>(v7942))
  t600 = (0x18 * extract<7:0>(v7942))
  t601 = (0x19 * extract<7:0>(v7942))
  t602 = (0x1a * extract<7:0>(v7942))
  t603 = (0x1b * extract<7:0>(v7942))
  t604 = (0x1c * extract<7:0>(v7942))
  t605 = (0x1d * extract<7:0>(v7942))
  t606 = (0x1e * extract<7:0>(v7942))
  t607 = (0x1f * extract<7:0>(v7942))
  t608 = (0x20 * extract<7:0>(v7942))
  t609 = (0x21 * extract<7:0>(v7942))
  t610 = (0x22 * extract<7:0>(v7942))
  t611 = (0x23 * extract<7:0>(v7942))
  t612 = (0x24 * extract<7:0>(v7942))
  t613 = (0x25 * extract<7:0>(v7942))
  t614 = (0x26 * extract<7:0>(v7942))
  t615 = (0x27 * extract<7:0>(v7942))
  t616 = (0x28 * extract<7:0>(v7942))
  t617 = (0x29 * extract<7:0>(v7942))
  t618 = (0x2a * extract<7:0>(v7942))
  t619 = (0x2b * extract<7:0>(v7942))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14236445f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fd7a0a: mov rbp, rsp
    rbp = v2770;

    // 0x140fd7a14: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140fd7a1f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140fd7a28: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140fd7a31: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140fd7a39: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x140fd7a7d: mov rcx, rsi
    rcx = v2879;

    // 0x140fd7a90: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140fd7a99: imul r8, r14
    r8 = v2899;

    // 0x140fd7aa3: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140fd7aaf: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x140fd7ab7: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140fd7ac6: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140fd7ad5: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140fd7ae4: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140fd7af3: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140fd7aff: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140fd7b47: mov rax, rbx
    rax = v2953;

    // 0x140fd7b50: imul rcx, r14
    rcx = v3077;

    // 0x140fd7b8c: mov r10, rdi
    r10 = v2833;

    // 0x140fd7b9d: mov rdi, rbx
    rdi = v2953;

    // 0x140fd7ba4: mov rbx, r15
    rbx = v3157;

    // 0x140fd7bbd: imul r11, rax
    r11 = v3202;

    // 0x140fd7c00: imul r9, rax
    r9 = v3273;

    // 0x140fd7c11: lea r9, [r8 + r13]
    r9 = v3320;

    // 0x140fd7c3f: or rsi, r13
    rsi = v3344;

    // 0x140fd7c69: imul r9, r14
    r9 = v3430;

    // 0x140fd7c90: mov r13, qword ptr [rbp - 0x18]
    r13 = v3131;

    // 0x140fd7c94: imul r9, r13
    r9 = v3477;

    // 0x140fd7cce: mov rsi, rcx
    rsi = v3529;

    // 0x140fd7ce9: imul r9, rsi
    r9 = v3549;

    // 0x140fd7cfd: mov rax, qword ptr [r9 + r8]
    rax = v3491;

    // 0x140fd7d12: mov r9, rcx
    r9 = v3529;

    // 0x140fd7d25: imul r11, rsi
    r11 = v3624;

    // 0x140fd7d39: mov rax, qword ptr [r9 + r8]
    rax = v3491;

    // 0x140fd7d61: imul r9, rsi
    r9 = v3686;

    // 0x140fd7d8b: imul rbx, r13
    rbx = v3741;

    // 0x140fd7dc0: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2940;

    // 0x140fd7dc4: mov r14, rsi
    r14 = v3809;

    // 0x140fd7dc7: xor r14, r11
    r14 = t1;

    // 0x140fd7dca: imul r14, r11
    r14 = t2;

    // 0x140fd7dce: mov rcx, r14
    rcx = v3820;

    // 0x140fd7dd1: shr rcx, 0x3c
    rcx = t3;

    // 0x140fd7dd5: mov r9, r14
    r9 = v3820;

    // 0x140fd7dd8: shr r9, 0x20
    r9 = t4;

    // 0x140fd7ddc: shr r9, cl
    r9 = t5;

    // 0x140fd7de9: mov rdx, rsi
    rdx = v3809;

    // 0x140fd7dec: xor rdx, rdi
    rdx = t6;

    // 0x140fd7def: imul rdx, rdi
    rdx = t7;

    // 0x140fd7df3: mov rcx, rdx
    rcx = v3860;

    // 0x140fd7df6: shr rcx, 0x3c
    rcx = t8;

    // 0x140fd7dfa: mov rax, rdx
    rax = v3860;

    // 0x140fd7dfd: shr rax, 0x20
    rax = t9;

    // 0x140fd7e01: shr rax, cl
    rax = t10;

    // 0x140fd7e04: xor r9, r14
    r9 = t11;

    // 0x140fd7e07: imul r9, r11
    r9 = t12;

    // 0x140fd7e0b: xor rax, rdx
    rax = t13;

    // 0x140fd7e0e: imul rax, rdi
    rax = t14;

    // 0x140fd7e12: xor rax, r9
    rax = t15;

    // 0x140fd7e1f: xor rcx, rax
    rcx = t16;

    // 0x140fd7e22: mov rdi, rcx
    rdi = v3920;

    // 0x140fd7e36: mov rdx, rsi
    rdx = v3809;

    // 0x140fd7e39: mov r11, rsi
    r11 = v3809;

    // 0x140fd7e3c: xor rdx, rax
    rdx = t17;

    // 0x140fd7e3f: imul rdx, rax
    rdx = t18;

    // 0x140fd7e43: mov rcx, rdx
    rcx = v3953;

    // 0x140fd7e46: shr rcx, 0x3c
    rcx = t19;

    // 0x140fd7e4a: mov rsi, rdx
    rsi = v3953;

    // 0x140fd7e4d: shr rsi, 0x20
    rsi = t20;

    // 0x140fd7e51: shr rsi, cl
    rsi = t21;

    // 0x140fd7e54: xor rsi, rdx
    rsi = t22;

    // 0x140fd7e57: imul rsi, rax
    rsi = t23;

    // 0x140fd7e5b: xor rsi, r9
    rsi = t24;

    // 0x140fd7e68: xor rax, rsi
    rax = t25;

    // 0x140fd7e6b: mov r14, rax
    r14 = v4002;

    // 0x140fd7e7f: mov rdx, r11
    rdx = v3944;

    // 0x140fd7e82: xor rdx, rax
    rdx = t26;

    // 0x140fd7e85: imul rdx, rax
    rdx = t27;

    // 0x140fd7e89: mov rcx, rdx
    rcx = v4033;

    // 0x140fd7e8c: shr rcx, 0x3c
    rcx = t28;

    // 0x140fd7e90: mov rsi, rdx
    rsi = v4033;

    // 0x140fd7e93: shr rsi, 0x20
    rsi = t29;

    // 0x140fd7e97: shr rsi, cl
    rsi = t30;

    // 0x140fd7e9a: xor rsi, rdx
    rsi = t31;

    // 0x140fd7e9d: imul rsi, rax
    rsi = t32;

    // 0x140fd7ea1: xor rsi, r9
    rsi = t33;

    // 0x140fd7eae: xor rdx, rsi
    rdx = t34;

    // 0x140fd7ec2: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3245;

    // 0x140fd7ec6: imul r13, rsi
    r13 = v3799;

    // 0x140fd7ed4: mov rax, r14
    rax = v4009;

    // 0x140fd7ed7: or rax, rdi
    rax = t35;

    // 0x140fd7edc: or rax, rdx
    rax = t36;

    // 0x140fd7ee9: mov r14, qword ptr [rax + r8]
    r14 = v3491;

    // 0x140fd7f00: sete cl
    rcx = t37;

    // 0x140fd7f03: mov r8, rcx
    r8 = v4187;

    // 0x140fd7f34: imul rcx, qword ptr [rbp - 0x18]
    rcx = v4210;

    // 0x140fd7f4c: imul rdx, rsi
    rdx = v4249;

    // 0x140fd7f62: mov r15, r10
    r15 = v3153;

    // 0x140fd7f68: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2953;

    // 0x140fd7fa4: imul rax, rsi
    rax = v4313;

    // 0x140fd7fac: and r8d, dword ptr [rbp - 0x10]
    r8 = t38;

    // 0x140fd7fb0: mov rsi, r8
    rsi = v4375;

    // 0x140fd7fbd: mov r13, qword ptr [rbp - 0x90]
    r13 = v2968;

    // 0x140fd7fc4: mov rax, r13
    rax = v4386;

    // 0x140fd7fc7: xor rax, rdi
    rax = v4384;

    // 0x140fd7fce: mov rcx, rax
    rcx = v4397;

    // 0x140fd7fd5: mov r8, rax
    r8 = v4397;

    // 0x140fd7fec: mov r10, r13
    r10 = v4386;

    // 0x140fd7fef: xor r10, rax
    r10 = v4433;

    // 0x140fd7ff6: mov rcx, r10
    rcx = v4444;

    // 0x140fd7ffd: mov rdx, r10
    rdx = v4444;

    // 0x140fd8004: shr rdx, cl
    rdx = v4459;

    // 0x140fd801f: mov r10, r13
    r10 = v4386;

    // 0x140fd8022: xor r10, rax
    r10 = v4495;

    // 0x140fd8029: mov rcx, r10
    rcx = v4506;

    // 0x140fd8030: mov r11, r10
    r11 = v4506;

    // 0x140fd8068: mov r10, r13
    r10 = v4386;

    // 0x140fd806b: xor r10, rax
    r10 = v4572;

    // 0x140fd8072: mov rcx, r10
    rcx = v4583;

    // 0x140fd8079: mov r11, r10
    r11 = v4583;

    // 0x140fd8080: shr r11, cl
    r11 = v4598;

    // 0x140fd809a: mov r11, rsi
    r11 = v4382;

    // 0x140fd80a1: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4118;

    // 0x140fd80a5: or r11, rbx
    r11 = t39;

    // 0x140fd80af: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3007;

    // 0x140fd80b3: imul r11, rcx
    r11 = t40;

    // 0x140fd80c8: imul r10, r11
    r10 = t41;

    // 0x140fd80d3: sub r10, rcx
    r10 = t42;

    // 0x140fd80dd: add r14, r10
    r14 = t43;

    // 0x140fd80fb: xor r13, rax
    r13 = v4760;

    // 0x140fd8102: mov rcx, r13
    rcx = v4769;

    // 0x140fd8109: mov r11, r13
    r11 = v4769;

    // 0x140fd8145: sub rdx, r13
    rdx = v4841;

    // 0x140fd8152: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2940;

    // 0x140fd8156: xor rdi, rax
    rdi = t44;

    // 0x140fd8159: imul rdi, rax
    rdi = t45;

    // 0x140fd815d: mov rcx, rdi
    rcx = v4862;

    // 0x140fd8160: shr rcx, 0x3c
    rcx = t46;

    // 0x140fd8164: mov r10, rdi
    r10 = v4862;

    // 0x140fd8167: shr r10, 0x20
    r10 = t47;

    // 0x140fd816b: shr r10, cl
    r10 = t48;

    // 0x140fd8175: imul rdx, rbx
    rdx = v4891;

    // 0x140fd8179: xor r10, rdi
    r10 = t49;

    // 0x140fd817c: imul r10, rax
    r10 = t50;

    // 0x140fd8180: xor r10, r9
    r10 = t51;

    // 0x140fd8183: sub r10, r13
    r10 = v4914;

    // 0x140fd818d: mov rax, r10
    rax = v4921;

    // 0x140fd8190: sub rax, rdx
    rax = t52;

    // 0x140fd819d: add r12, rax
    r12 = t53;

    // 0x140fd81a0: imul r12, rsi
    r12 = t54;

    // 0x140fd81a4: add r12, rdx
    r12 = t55;

    // 0x140fd81b1: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3590;

    // 0x140fd81b5: mov r8, rdx
    r8 = v4974;

    // 0x140fd81bf: mov rcx, r8
    rcx = v4985;

    // 0x140fd81c6: mov rsi, r8
    rsi = v4985;

    // 0x140fd81da: mov r9, rdx
    r9 = v4974;

    // 0x140fd81dd: mov r10, rdx
    r10 = v4974;

    // 0x140fd81e7: mov rcx, r9
    rcx = v5027;

    // 0x140fd81ee: mov rdx, r9
    rdx = v5027;

    // 0x140fd8216: mov r8, rax
    r8 = v5087;

    // 0x140fd822a: mov r9, r10
    r9 = v5018;

    // 0x140fd822d: mov rsi, r10
    rsi = v5018;

    // 0x140fd8237: mov rcx, rsi
    rcx = v5120;

    // 0x140fd823e: mov rdi, rsi
    rdi = v5120;

    // 0x140fd8269: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3131;

    // 0x140fd826f: lea rdi, [r12 + r13]
    rdi = v4964;

    // 0x140fd827d: sub r11, rdi
    r11 = t56;

    // 0x140fd8287: imul r11, rax
    r11 = v5202;

    // 0x140fd828b: mov rax, r8
    rax = v5094;

    // 0x140fd82a0: mov r8, r10
    r8 = v5018;

    // 0x140fd82aa: mov rcx, r8
    rcx = v5256;

    // 0x140fd82b1: mov r10, r8
    r10 = v5256;

    // 0x140fd82e6: mov r8, rcx
    r8 = v5329;

    // 0x140fd82f7: mov rsi, r9
    rsi = v5109;

    // 0x140fd8301: mov rcx, rsi
    rcx = v5360;

    // 0x140fd8308: mov r9, rsi
    r9 = v5360;

    // 0x140fd830f: shr r9, cl
    r9 = v5375;

    // 0x140fd8323: mov rax, r9
    rax = v5400;

    // 0x140fd8326: sub rax, rdi
    rax = t57;

    // 0x140fd8329: sub rax, r11
    rax = t58;

    // 0x140fd8336: add r10, rax
    r10 = t59;

    // 0x140fd833d: mov rax, qword ptr [rbp - 0xa0]
    rax = v2792;

    // 0x140fd8344: add rax, r13
    rax = v5450;

    // 0x140fd8355: lea rbx, [r12 + rax]
    rbx = t60;

    // 0x140fd8359: lea rax, [r11 + r10]
    rax = v5223;

    // 0x140fd835d: add rbx, rax
    rbx = t61;

    // 0x140fd8360: add rdi, rax
    rdi = t62;

    // 0x140fd836d: sub r9, rdi
    r9 = t63;

    // 0x140fd837a: mov r8, qword ptr [rbp - 0x78]
    r8 = v4269;

    // 0x140fd837e: mov r14, r8
    r14 = v5514;

    // 0x140fd8381: xor r14, rdi
    r14 = v5512;

    // 0x140fd8388: mov rcx, r14
    rcx = v5525;

    // 0x140fd838f: mov rdx, r14
    rdx = v5525;

    // 0x140fd83a3: mov rax, r8
    rax = v5514;

    // 0x140fd83a6: xor rax, r15
    rax = v5554;

    // 0x140fd83ad: mov rcx, rax
    rcx = v5565;

    // 0x140fd83b4: mov rsi, rax
    rsi = v5565;

    // 0x140fd83e6: mov rdx, r8
    rdx = v5514;

    // 0x140fd83e9: xor rdx, rax
    rdx = v5632;

    // 0x140fd83f0: mov rcx, rdx
    rcx = v5643;

    // 0x140fd83f7: mov r14, rdx
    r14 = v5643;

    // 0x140fd8418: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3153;

    // 0x140fd841c: mov r14, qword ptr [rbp - 0x28]
    r14 = v3245;

    // 0x140fd842a: imul r9, rcx
    r9 = v5504;

    // 0x140fd842e: add rbx, r9
    rbx = t64;

    // 0x140fd8444: mov rdi, r8
    rdi = v5514;

    // 0x140fd8447: xor rdi, rax
    rdi = v5751;

    // 0x140fd844e: mov rcx, rdi
    rcx = v5762;

    // 0x140fd8455: mov r15, rdi
    r15 = v5762;

    // 0x140fd847b: mov r14, rcx
    r14 = v5826;

    // 0x140fd8488: xor r8, rax
    r8 = v5830;

    // 0x140fd848f: mov rcx, r8
    rcx = v5839;

    // 0x140fd8496: mov rdi, r8
    rdi = v5839;

    // 0x140fd84b0: sub rdi, r13
    rdi = v5888;

    // 0x140fd84ba: mov rax, rdi
    rax = v5895;

    // 0x140fd84bd: sub rax, r12
    rax = t65;

    // 0x140fd84c0: sub rax, r11
    rax = t66;

    // 0x140fd84c3: sub rax, r10
    rax = v5924;

    // 0x140fd84c6: sub rax, r9
    rax = t67;

    // 0x140fd84d3: add rcx, rax
    rcx = t68;

    // 0x140fd84da: add rcx, rbx
    rcx = v5727;

    // 0x140fd84eb: mov r11, qword ptr [rbp - 0x20]
    r11 = v2940;

    // 0x140fd84ef: and rcx, r11
    rcx = t69;

    // 0x140fd84f2: add rcx, rcx
    rcx = t70;

    // 0x140fd84ff: lea rax, [r11 + r9]
    rax = t71;

    // 0x140fd8503: mov r10, rax
    r10 = v6002;

    // 0x140fd8506: sub rax, rcx
    rax = t72;

    // 0x140fd8513: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2805;

    // 0x140fd8517: imul r8, rcx
    r8 = t73;

    // 0x140fd8525: mov rsi, rcx
    rsi = v6016;

    // 0x140fd8528: mov rbx, rcx
    rbx = v6016;

    // 0x140fd852b: imul rsi, rdx
    rsi = t74;

    // 0x140fd8539: and r10, rdi
    r10 = t75;

    // 0x140fd853c: mov r15, r11
    r15 = v5983;

    // 0x140fd853f: shr r15, 0x29
    r15 = t76;

    // 0x140fd8543: mov rcx, r11
    rcx = v5983;

    // 0x140fd8546: shr rcx, 0x28
    rcx = t77;

    // 0x140fd854a: and ecx, 0x466657
    rcx = t78;

    // 0x140fd8553: adc r15d, 0
    r15 = t79;

    // 0x140fd8557: and rax, rdi
    rax = t80;

    // 0x140fd855d: sbb r15d, ecx
    r15 = t81;

    // 0x140fd8560: add r15d, 0x23332b
    r15 = t82;

    // 0x140fd8567: shl r15, 0x29
    r15 = t83;

    // 0x140fd856b: or r15, rax
    r15 = t84;

    // 0x140fd856e: lea r9, [r15 + rsi]
    r9 = t85;

    // 0x140fd8572: imul r9, qword ptr [rbp - 0x88]
    r9 = t86;

    // 0x140fd857a: add r8, r9
    r8 = t87;

    // 0x140fd857d: mov rax, qword ptr [rbp - 0x10]
    rax = v5210;

    // 0x140fd8581: or rax, qword ptr [rbp - 0x18]
    rax = v6145;

    // 0x140fd8593: imul rdi, rbx
    rdi = t88;

    // 0x140fd8597: sub rdi, r9
    rdi = t89;

    // 0x140fd859a: imul rdi, rax
    rdi = v6171;

    // 0x140fd859e: mov r11, qword ptr [rbp - 0x40]
    r11 = v3153;

    // 0x140fd85ab: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4174;

    // 0x140fd85b2: mov r10, r12
    r10 = v6202;

    // 0x140fd85b8: add r9, rdi
    r9 = t90;

    // 0x140fd85bb: sub rsi, r9
    rsi = t91;

    // 0x140fd85be: add rsi, r10
    rsi = v6221;

    // 0x140fd85c4: imul rdx, rbx
    rdx = t92;

    // 0x140fd85c8: sub rdx, r9
    rdx = t93;

    // 0x140fd85cb: add rdi, r8
    rdi = t94;

    // 0x140fd85ce: mov rax, qword ptr [rbp - 0x30]
    rax = v5710;

    // 0x140fd85d2: imul rsi, rax
    rsi = v6229;

    // 0x140fd85d6: sub rdx, rsi
    rdx = t95;

    // 0x140fd85d9: add rdi, rsi
    rdi = t96;

    // 0x140fd85dc: mov rsi, r14
    rsi = v5870;

    // 0x140fd85e3: add rdi, rdx
    rdi = v6278;

    // 0x140fd85e6: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4082;

    // 0x140fd85ed: or r8, qword ptr [rbp - 0x100]
    r8 = t97;

    // 0x140fd85f4: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2818;

    // 0x140fd85f8: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2907;

    // 0x140fd85fc: sub rcx, rdx
    rcx = t98;

    // 0x140fd860a: mov bl, byte ptr [rbp - 2]
    rbx = t99;

    // 0x140fd860d: or bl, r9b
    rbx = t100;

    // 0x140fd8618: or r14, rsi
    r14 = v6286;

    // 0x140fd861b: mov r10, rsi
    r10 = v6286;

    // 0x140fd8622: add rcx, rdx
    rcx = v6311;

    // 0x140fd8629: mov r11, rdx
    r11 = v6311;

    // 0x140fd862f: mov cl, byte ptr [rbp - 0x60]
    rcx = t101;

    // 0x140fd863c: mov r13, rbx
    r13 = v6401;

    // 0x140fd863f: or r8, qword ptr [rbp - 0x108]
    r8 = t102;

    // 0x140fd8646: setne bl
    rbx = t103;

    // 0x140fd8649: or bl, cl
    rbx = t103;

    // 0x140fd864b: and sil, bl
    rsi = t104;

    // 0x140fd864e: movzx esi, sil
    rsi = t105;

    // 0x140fd8652: or rsi, rax
    rsi = t106;

    // 0x140fd8655: mov r9, qword ptr [rbp - 0x10]
    r9 = v6147;

    // 0x140fd8659: or rsi, r9
    rsi = t107;

    // 0x140fd865c: or rsi, r10
    rsi = v6446;

    // 0x140fd865f: mov rdx, r10
    rdx = v6359;

    // 0x140fd8673: imul r8, rsi
    r8 = t108;

    // 0x140fd8681: add rcx, r8
    rcx = t109;

    // 0x140fd8684: imul rcx, r11
    rcx = t110;

    // 0x140fd868c: or r13, qword ptr [rbp - 0x38]
    r13 = v4382;

    // 0x140fd8694: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2940;

    // 0x140fd8698: sub rcx, r15
    rcx = t111;

    // 0x140fd869b: mov r8, rcx
    r8 = v6524;

    // 0x140fd869e: imul r8, r13
    r8 = t112;

    // 0x140fd86a2: mov r10, r12
    r10 = v6202;

    // 0x140fd86a5: sub r10, r15
    r10 = t113;

    // 0x140fd86a8: lea r11, [r8 + r15]
    r11 = t114;

    // 0x140fd86ac: sub r10, r8
    r10 = t115;

    // 0x140fd86af: sub rcx, r8
    rcx = t116;

    // 0x140fd86b2: imul r10, r9
    r10 = v6550;

    // 0x140fd86b6: add r11, r10
    r11 = t117;

    // 0x140fd86b9: sub rcx, r10
    rcx = t118;

    // 0x140fd86bc: mov r15, rdx
    r15 = v6460;

    // 0x140fd86bf: or r15, rax
    r15 = v6264;

    // 0x140fd86c2: imul rcx, r15
    rcx = v6578;

    // 0x140fd86c6: add rcx, r11
    rcx = t119;

    // 0x140fd86db: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2953;

    // 0x140fd86e3: mov r13, qword ptr [rbp - 0x88]
    r13 = v4654;

    // 0x140fd86ea: mov rbx, r13
    rbx = v6628;

    // 0x140fd86ed: imul rbx, rcx
    rbx = t120;

    // 0x140fd86fb: mov r8, rbx
    r8 = v6632;

    // 0x140fd86fe: imul r8, rdx
    r8 = t121;

    // 0x140fd8702: add r8, r11
    r8 = t122;

    // 0x140fd8705: imul rbx, r10
    rbx = t123;

    // 0x140fd871b: add r10, rbx
    r10 = t124;

    // 0x140fd871e: add rcx, rbx
    rcx = t125;

    // 0x140fd8721: imul r10, r9
    r10 = v6666;

    // 0x140fd8725: add r8, r10
    r8 = t126;

    // 0x140fd8728: sub rcx, r10
    rcx = t127;

    // 0x140fd872b: imul rcx, r15
    rcx = v6694;

    // 0x140fd872f: add rcx, r8
    rcx = t128;

    // 0x140fd8736: mov rcx, r12
    rcx = v6202;

    // 0x140fd8739: mov r11, qword ptr [rbp - 0x68]
    r11 = v3007;

    // 0x140fd873d: or rcx, r11
    rcx = v6727;

    // 0x140fd8740: lea r8, [r12 + r11]
    r8 = v6727;

    // 0x140fd8744: mov r10, r8
    r10 = v6736;

    // 0x140fd874a: mov rcx, r11
    rcx = v6727;

    // 0x140fd8757: and rcx, rax
    rcx = t129;

    // 0x140fd875a: and r10, rax
    r10 = t130;

    // 0x140fd8761: shr r11, 0x29
    r11 = t131;

    // 0x140fd8768: or ebx, r11d
    rbx = t132;

    // 0x140fd876e: adc r12d, r11d
    r12 = t133;

    // 0x140fd8777: sbb r12d, ebx
    r12 = t134;

    // 0x140fd877a: shl r12, 0x29
    r12 = t135;

    // 0x140fd877e: or r12, r8
    r12 = v6831;

    // 0x140fd8792: mov rax, qword ptr [rbp - 0x40]
    rax = v3153;

    // 0x140fd87a0: add r11, qword ptr [rbp - 0x148]
    r11 = v6860;

    // 0x140fd87e0: imul r11, r13
    r11 = t136;

    // 0x140fd87e4: add r10, r11
    r10 = t137;

    // 0x140fd87e7: sub r8, r11
    r8 = t138;

    // 0x140fd87f4: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2968;

    // 0x140fd87ff: add rcx, r8
    rcx = v6926;

    // 0x140fd8802: add r8, rdx
    r8 = v6926;

    // 0x140fd8805: imul rcx, r9
    rcx = v6942;

    // 0x140fd8809: add r10, rcx
    r10 = t139;

    // 0x140fd880c: sub r8, rcx
    r8 = t140;

    // 0x140fd880f: imul r8, r15
    r8 = v6970;

    // 0x140fd8813: add r8, r10
    r8 = t141;

    // 0x140fd8816: mov r11, qword ptr [rbp - 0xd0]
    r11 = v5305;

    // 0x140fd8824: mov rcx, qword ptr [rbp - 0x158]
    rcx = v2955;

    // 0x140fd882b: sub rcx, r12
    rcx = t142;

    // 0x140fd8832: add rcx, r12
    rcx = v6838;

    // 0x140fd8835: mov r10, rcx
    r10 = v7013;

    // 0x140fd8838: mov rdx, qword ptr [rbp - 0x160]
    rdx = v2981;

    // 0x140fd883f: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3654;

    // 0x140fd8846: sub rdx, rsi
    rdx = t143;

    // 0x140fd884c: mov cl, byte ptr [rbp - 0x50]
    rcx = t144;

    // 0x140fd884f: or cl, bl
    rcx = t144;

    // 0x140fd8858: mov r11, qword ptr [rbp - 0x138]
    r11 = v2673;

    // 0x140fd885f: mov r13, qword ptr [rbp - 0x28]
    r13 = v5962;

    // 0x140fd886a: mov rax, qword ptr [rbp - 0x70]
    rax = v6365;

    // 0x140fd8872: mov rax, qword ptr [rbp - 0x58]
    rax = v6489;

    // 0x140fd887a: mov rax, qword ptr [rbp - 0x20]
    rax = v6599;

    // 0x140fd8885: mov rax, qword ptr [rbp - 0x48]
    rax = v6706;

    // 0x140fd889e: mov r8, r11
    r8 = v7053;

    // 0x140fd88a1: setne al
    rax = t145;

    // 0x140fd88a4: or al, bl
    rax = t145;

    // 0x140fd88a6: and al, cl
    rax = t146;

    // 0x140fd88ab: or rax, r15
    rax = v6588;

    // 0x140fd88ae: imul rdx, rax
    rdx = v7027;

    // 0x140fd88b2: add rdx, rsi
    rdx = t147;

    // 0x140fd88bc: mov rcx, qword ptr [rbp - 0x168]
    rcx = v2994;

    // 0x140fd88c3: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3590;

    // 0x140fd88c7: sub rcx, rdx
    rcx = t148;

    // 0x140fd88ca: imul rcx, rax
    rcx = v7207;

    // 0x140fd88ce: add rcx, rdx
    rcx = t149;

    // 0x140fd88e2: imul rax, qword ptr [rbp - 0x118]
    rax = t150;

    // 0x140fd88ea: add rax, qword ptr [rbp - 0x68]
    rax = t151;

    // 0x140fd88ee: mov rsi, r12
    rsi = v6838;

    // 0x140fd88f1: add rsi, qword ptr [rbp - 0x120]
    rsi = t152;

    // 0x140fd88f8: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4725;

    // 0x140fd88ff: imul rcx, r9
    rcx = v7262;

    // 0x140fd8903: add rax, rcx
    rax = t153;

    // 0x140fd8906: sub rsi, rcx
    rsi = t154;

    // 0x140fd8909: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4691;

    // 0x140fd8910: sub rdx, rcx
    rdx = t155;

    // 0x140fd8913: mov r11, qword ptr [rbp - 0x30]
    r11 = v5710;

    // 0x140fd8917: imul rsi, r11
    rsi = v7276;

    // 0x140fd891b: add rax, rsi
    rax = t156;

    // 0x140fd891e: sub rdx, rsi
    rdx = t157;

    // 0x140fd8921: mov r10, qword ptr [rbp - 0xb0]
    r10 = v6359;

    // 0x140fd892c: add rdx, rax
    rdx = v7300;

    // 0x140fd8936: mov rax, qword ptr [rbp - 0x170]
    rax = v3020;

    // 0x140fd893d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4269;

    // 0x140fd8941: sub rax, rcx
    rax = v7341;

    // 0x140fd8948: add rax, rcx
    rax = v7343;

    // 0x140fd895c: add rax, qword ptr [rbp - 0x110]
    rax = t158;

    // 0x140fd8963: imul rax, qword ptr [rbp - 0x38]
    rax = t159;

    // 0x140fd8968: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2792;

    // 0x140fd8972: sub rcx, qword ptr [rbp - 0xc0]
    rcx = v7392;

    // 0x140fd8979: sub rcx, rax
    rcx = t160;

    // 0x140fd897c: mov rdx, rcx
    rdx = v7408;

    // 0x140fd8989: add rcx, rdx
    rcx = t161;

    // 0x140fd898c: imul rcx, r9
    rcx = v7420;

    // 0x140fd8990: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5895;

    // 0x140fd8997: sub rdx, rax
    rdx = t162;

    // 0x140fd899a: sub rdx, rcx
    rdx = t163;

    // 0x140fd899d: mov rdi, rdx
    rdi = v7442;

    // 0x140fd89aa: add rdx, rdi
    rdx = t164;

    // 0x140fd89ad: add rax, qword ptr [rbp - 0xe8]
    rax = t165;

    // 0x140fd89b4: add rax, rcx
    rax = t166;

    // 0x140fd89c1: add rcx, rax
    rcx = t167;

    // 0x140fd89c8: add rcx, rdx
    rcx = v7480;

    // 0x140fd8a0a: mov rdx, rsi
    rdx = v7390;

    // 0x140fd8a0d: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2831;

    // 0x140fd8a24: add rcx, rax
    rcx = v7569;

    // 0x140fd8a38: mov r13, qword ptr [rbp - 0x60]
    r13 = v6504;

    // 0x140fd8a3c: imul rax, r13
    rax = t168;

    // 0x140fd8a4a: add rcx, rax
    rcx = t169;

    // 0x140fd8a4d: imul rcx, r9
    rcx = v7606;

    // 0x140fd8a51: sub rax, rcx
    rax = t170;

    // 0x140fd8a5e: add rdx, rax
    rdx = t171;

    // 0x140fd8a61: imul rdx, r11
    rdx = v7628;

    // 0x140fd8a6f: imul r13, rdi
    r13 = t172;

    // 0x140fd8a73: sub rax, rdx
    rax = t173;

    // 0x140fd8a76: add rax, rdi
    rax = t174;

    // 0x140fd8a7d: add r13, rsi
    r13 = t175;

    // 0x140fd8a80: add r13, rcx
    r13 = t176;

    // 0x140fd8a83: add r13, rdx
    r13 = t177;

    // 0x140fd8a86: add r13, rax
    r13 = v7682;

    // 0x140fd8a93: add rax, r13
    rax = t178;

    // 0x140fd8a96: add rax, qword ptr [rbp - 0x28]
    rax = t179;

    // 0x140fd8a9a: mov r12, r8
    r12 = v7153;

    // 0x140fd8aa4: pop rbp
    rbp = v2057;

    // 0x14041396d: mov rsp, r12
    rsp = v7716;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6292;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7079;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7092;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7105;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7021;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6982;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7184;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7219;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7322;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7357;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7750;

    // 0x14014ff7b: mov rax, rcx
    rax = v7744;

    // 0x14014ff88: mov r10, rsi
    r10 = v7878;

    // 0x14014ff8b: imul r10, r8
    r10 = t180;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7886;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t181;

    // 0x14014ff96: mov rcx, r10
    rcx = v7886;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t182;

    // 0x14014ff9d: shr rbx, cl
    rbx = t183;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7800;

    // 0x14014ffa3: xor rbx, r10
    rbx = t184;

    // 0x14014ffa6: imul rbx, r8
    rbx = t185;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t186;

    // 0x14014ffad: shl rax, 0x30
    rax = t187;

    // 0x14014ffb1: or rax, r9
    rax = t188;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t189;

    // 0x14014ffc9: neg rcx
    rcx = t190;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t191;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t192;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t193;

    // 0x14014fff8: imul rdx, rbx
    rdx = t194;

    // 0x140150003: sub r9, rdx
    r9 = t195;

    // 0x140150006: mov rdx, rax
    rdx = v7942;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t196;
    *(uint8_t*)0x7fff001fee4e = t197;
    *(uint8_t*)0x7fff001fee4d = t198;
    *(uint8_t*)0x7fff001fee4c = t199;
    *(uint8_t*)0x7fff001fee4b = t200;
    *(uint8_t*)0x7fff001fee4a = t201;
    *(uint8_t*)0x7fff001fee49 = t202;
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
    *(uint8_t*)0x7fff001fee77 = t203;
    *(uint8_t*)0x7fff001fee76 = t204;
    *(uint8_t*)0x7fff001fee75 = t205;
    *(uint8_t*)0x7fff001fee74 = t206;
    *(uint8_t*)0x7fff001fee73 = t207;
    *(uint8_t*)0x7fff001fee72 = t208;
    *(uint8_t*)0x7fff001fee71 = t209;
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
    *(uint8_t*)0x7fff001fee97 = t210;
    *(uint8_t*)0x7fff001fee96 = t211;
    *(uint8_t*)0x7fff001fee95 = t212;
    *(uint8_t*)0x7fff001fee94 = t213;
    *(uint8_t*)0x7fff001fee93 = t214;
    *(uint8_t*)0x7fff001fee92 = t215;
    *(uint8_t*)0x7fff001fee91 = t216;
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
    *(uint8_t*)0x7fff001feecf = t217;
    *(uint8_t*)0x7fff001feece = t218;
    *(uint8_t*)0x7fff001feecd = t219;
    *(uint8_t*)0x7fff001feecc = t220;
    *(uint8_t*)0x7fff001feecb = t221;
    *(uint8_t*)0x7fff001feeca = t222;
    *(uint8_t*)0x7fff001feec9 = t223;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t224;
    *(uint8_t*)0x7fff001fee26 = t225;
    *(uint8_t*)0x7fff001fee25 = t226;
    *(uint8_t*)0x7fff001fee24 = t227;
    *(uint8_t*)0x7fff001fee23 = t228;
    *(uint8_t*)0x7fff001fee22 = t229;
    *(uint8_t*)0x7fff001fee21 = t230;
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
    *(uint8_t*)0x7fff001fef2f = t231;
    *(uint8_t*)0x7fff001fef2e = t232;
    *(uint8_t*)0x7fff001fef2d = t233;
    *(uint8_t*)0x7fff001fef2c = t234;
    *(uint8_t*)0x7fff001fef2b = t235;
    *(uint8_t*)0x7fff001fef2a = t236;
    *(uint8_t*)0x7fff001fef29 = t237;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t238;
    *(uint8_t*)0x7fff001fef3e = t239;
    *(uint8_t*)0x7fff001fef3d = t240;
    *(uint8_t*)0x7fff001fef3c = t241;
    *(uint8_t*)0x7fff001fef3b = t242;
    *(uint8_t*)0x7fff001fef3a = t243;
    *(uint8_t*)0x7fff001fef39 = t244;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t245;
    *(uint8_t*)0x7fff001fef46 = t246;
    *(uint8_t*)0x7fff001fef45 = t247;
    *(uint8_t*)0x7fff001fef44 = t248;
    *(uint8_t*)0x7fff001fef43 = t249;
    *(uint8_t*)0x7fff001fef42 = t250;
    *(uint8_t*)0x7fff001fef41 = t251;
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
    *(uint8_t*)0x7fff001fef67 = t252;
    *(uint8_t*)0x7fff001fef66 = t253;
    *(uint8_t*)0x7fff001fef65 = t254;
    *(uint8_t*)0x7fff001fef64 = t255;
    *(uint8_t*)0x7fff001fef63 = t256;
    *(uint8_t*)0x7fff001fef62 = t257;
    *(uint8_t*)0x7fff001fef61 = t258;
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
    *(uint8_t*)0x7fff001fef97 = t259;
    *(uint8_t*)0x7fff001fef96 = t260;
    *(uint8_t*)0x7fff001fef95 = t261;
    *(uint8_t*)0x7fff001fef94 = t262;
    *(uint8_t*)0x7fff001fef93 = t263;
    *(uint8_t*)0x7fff001fef92 = t264;
    *(uint8_t*)0x7fff001fef91 = t265;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t266;
    *(uint8_t*)0x7fff001fef9e = t267;
    *(uint8_t*)0x7fff001fef9d = t268;
    *(uint8_t*)0x7fff001fef9c = t269;
    *(uint8_t*)0x7fff001fef9b = t270;
    *(uint8_t*)0x7fff001fef9a = t271;
    *(uint8_t*)0x7fff001fef99 = t272;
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
    *(uint8_t*)0x7fff001fefb7 = t273;
    *(uint8_t*)0x7fff001fefb6 = t274;
    *(uint8_t*)0x7fff001fefb5 = t275;
    *(uint8_t*)0x7fff001fefb4 = t276;
    *(uint8_t*)0x7fff001fefb3 = t277;
    *(uint8_t*)0x7fff001fefb2 = t278;
    *(uint8_t*)0x7fff001fefb1 = t279;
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

    // 0x14044be89: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142364470: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142364481: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140fd7a09: push rbp
    *(uint8_t*)0x7fff001fee37 = t252;
    *(uint8_t*)0x7fff001fee36 = t253;
    *(uint8_t*)0x7fff001fee35 = t254;
    *(uint8_t*)0x7fff001fee34 = t255;
    *(uint8_t*)0x7fff001fee33 = t256;
    *(uint8_t*)0x7fff001fee32 = t257;
    *(uint8_t*)0x7fff001fee31 = t258;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fd7a18: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xf2;
    *(uint8_t*)0x7fff001fed96 = 0x91;
    *(uint8_t*)0x7fff001fed95 = 0x36;
    *(uint8_t*)0x7fff001fed94 = 0xa8;
    *(uint8_t*)0x7fff001fed93 = 0x7d;
    *(uint8_t*)0x7fff001fed92 = 0x24;
    *(uint8_t*)0x7fff001fed91 = 0xe2;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x140fd7a24: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t280;
    *(uint8_t*)0x7fff001fede6 = t281;
    *(uint8_t*)0x7fff001fede5 = t282;
    *(uint8_t*)0x7fff001fede4 = t283;
    *(uint8_t*)0x7fff001fede3 = t284;
    *(uint8_t*)0x7fff001fede2 = t285;
    *(uint8_t*)0x7fff001fede1 = t286;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x140fd7a2d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t287;
    *(uint8_t*)0x7fff001fedc6 = t288;
    *(uint8_t*)0x7fff001fedc5 = t289;
    *(uint8_t*)0x7fff001fedc4 = t290;
    *(uint8_t*)0x7fff001fedc3 = t291;
    *(uint8_t*)0x7fff001fedc2 = t292;
    *(uint8_t*)0x7fff001fedc1 = t293;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x140fd7a58: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd6fde41e991db365;

    // 0x140fd7a6c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd6fde41e991db366;

    // 0x140fd7a95: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t294;
    *(uint8_t*)0x7fff001fedde = t295;
    *(uint8_t*)0x7fff001feddd = t296;
    *(uint8_t*)0x7fff001feddc = t297;
    *(uint8_t*)0x7fff001feddb = t298;
    *(uint8_t*)0x7fff001fedda = t299;
    *(uint8_t*)0x7fff001fedd9 = t300;
    *(uint64_t*)0x7fff001fedd8 = v2907;

    // 0x140fd7aab: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t301;
    *(uint8_t*)0x7fff001fee16 = t302;
    *(uint8_t*)0x7fff001fee15 = t303;
    *(uint8_t*)0x7fff001fee14 = t304;
    *(uint8_t*)0x7fff001fee13 = t305;
    *(uint8_t*)0x7fff001fee12 = t306;
    *(uint8_t*)0x7fff001fee11 = t307;
    *(uint64_t*)0x7fff001fee10 = v2940;

    // 0x140fd7abf: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t308;
    *(uint8_t*)0x7fff001fecde = t309;
    *(uint8_t*)0x7fff001fecdd = t310;
    *(uint8_t*)0x7fff001fecdc = t311;
    *(uint8_t*)0x7fff001fecdb = t312;
    *(uint8_t*)0x7fff001fecda = t313;
    *(uint8_t*)0x7fff001fecd9 = t314;
    *(uint64_t*)0x7fff001fecd8 = v2955;

    // 0x140fd7ace: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2968;

    // 0x140fd7add: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t315;
    *(uint8_t*)0x7fff001fecd6 = t316;
    *(uint8_t*)0x7fff001fecd5 = t317;
    *(uint8_t*)0x7fff001fecd4 = t318;
    *(uint8_t*)0x7fff001fecd3 = t319;
    *(uint8_t*)0x7fff001fecd2 = t320;
    *(uint8_t*)0x7fff001fecd1 = t321;
    *(uint64_t*)0x7fff001fecd0 = v2981;

    // 0x140fd7aec: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t322;
    *(uint8_t*)0x7fff001fecce = t323;
    *(uint8_t*)0x7fff001feccd = t324;
    *(uint8_t*)0x7fff001feccc = t325;
    *(uint8_t*)0x7fff001feccb = t326;
    *(uint8_t*)0x7fff001fecca = t327;
    *(uint8_t*)0x7fff001fecc9 = t328;
    *(uint64_t*)0x7fff001fecc8 = v2994;

    // 0x140fd7afb: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t329;
    *(uint8_t*)0x7fff001fedce = t330;
    *(uint8_t*)0x7fff001fedcd = t331;
    *(uint8_t*)0x7fff001fedcc = t332;
    *(uint8_t*)0x7fff001fedcb = t333;
    *(uint8_t*)0x7fff001fedca = t334;
    *(uint8_t*)0x7fff001fedc9 = t335;
    *(uint64_t*)0x7fff001fedc8 = v3007;

    // 0x140fd7b07: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t336;
    *(uint8_t*)0x7fff001fecc6 = t337;
    *(uint8_t*)0x7fff001fecc5 = t338;
    *(uint8_t*)0x7fff001fecc4 = t339;
    *(uint8_t*)0x7fff001fecc3 = t340;
    *(uint8_t*)0x7fff001fecc2 = t341;
    *(uint8_t*)0x7fff001fecc1 = t342;
    *(uint64_t*)0x7fff001fecc0 = v3020;

    // 0x140fd7b54: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2875;

    // 0x140fd7b62: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa9c0ee321c05fbf3;

    // 0x140fd7b65: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140fd7b75: cmp rdi, r10
    *(bytes<0>*)<sym> = 0xa9c0ee321c05fbf4;

    // 0x140fd7b7b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3131;

    // 0x140fd7ba0: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v2953;

    // 0x140fd7bcb: cmp r10, rbx
    *(bytes<0>*)<sym> = 0x44c3673645ff1117;

    // 0x140fd7bce: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140fd7bde: cmp r10, rbx
    *(bytes<0>*)<sym> = 0x44c3673645ff1118;

    // 0x140fd7c04: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3245;

    // 0x140fd7c15: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x5;
    *(uint8_t*)0x7fff001fece2 = 0xf5;
    *(uint8_t*)0x7fff001fece1 = 0xe1;
    *(uint64_t*)0x7fff001fece0 = v3322;

    // 0x140fd7c2d: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd7c38: mov qword ptr [rbp - 0x148], r13
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3367;

    // 0x140fd7c4f: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2831;

    // 0x140fd7ca5: mov qword ptr [rsi + rcx], r9
    *(uint8_t*)0x7fff001fed8f = 0x9a;
    *(uint8_t*)0x7fff001fed8e = 0x13;
    *(uint8_t*)0x7fff001fed8d = 0xd4;
    *(uint8_t*)0x7fff001fed8c = 0xa3;
    *(uint8_t*)0x7fff001fed8b = 0x8c;
    *(uint8_t*)0x7fff001fed8a = 0x8;
    *(uint8_t*)0x7fff001fed89 = 0x52;
    *(uint64_t*)0x7fff001fed88 = v3491;

    // 0x140fd7d01: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x9a;
    *(uint8_t*)0x7fff001fedb6 = 0x13;
    *(uint8_t*)0x7fff001fedb5 = 0xd4;
    *(uint8_t*)0x7fff001fedb4 = 0xa3;
    *(uint8_t*)0x7fff001fedb3 = 0x8c;
    *(uint8_t*)0x7fff001fedb2 = 0x8;
    *(uint8_t*)0x7fff001fedb1 = 0x52;
    *(uint64_t*)0x7fff001fedb0 = v3590;

    // 0x140fd7d3d: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x9a;
    *(uint8_t*)0x7fff001fecf6 = 0x13;
    *(uint8_t*)0x7fff001fecf5 = 0xd4;
    *(uint8_t*)0x7fff001fecf4 = 0xa3;
    *(uint8_t*)0x7fff001fecf3 = 0x8c;
    *(uint8_t*)0x7fff001fecf2 = 0x8;
    *(uint8_t*)0x7fff001fecf1 = 0x52;
    *(uint64_t*)0x7fff001fecf0 = v3654;

    // 0x140fd7d9f: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3762;

    // 0x140fd7e25: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t343;
    *(uint8_t*)0x7fff001fed2e = t344;
    *(uint8_t*)0x7fff001fed2d = t345;
    *(uint8_t*)0x7fff001fed2c = t346;
    *(uint8_t*)0x7fff001fed2b = t347;
    *(uint8_t*)0x7fff001fed2a = t348;
    *(uint8_t*)0x7fff001fed29 = t349;
    *(uint64_t*)0x7fff001fed28 = v3920;

    // 0x140fd7e6e: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t350;
    *(uint8_t*)0x7fff001fed36 = t351;
    *(uint8_t*)0x7fff001fed35 = t352;
    *(uint8_t*)0x7fff001fed34 = t353;
    *(uint8_t*)0x7fff001fed33 = t354;
    *(uint8_t*)0x7fff001fed32 = t355;
    *(uint8_t*)0x7fff001fed31 = t356;
    *(uint64_t*)0x7fff001fed30 = v4002;

    // 0x140fd7eb1: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t357;
    *(uint8_t*)0x7fff001fed3e = t358;
    *(uint8_t*)0x7fff001fed3d = t359;
    *(uint8_t*)0x7fff001fed3c = t360;
    *(uint8_t*)0x7fff001fed3b = t361;
    *(uint8_t*)0x7fff001fed3a = t362;
    *(uint8_t*)0x7fff001fed39 = t363;
    *(uint64_t*)0x7fff001fed38 = v4082;

    // 0x140fd7ed0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4118;

    // 0x140fd7eed: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x140fd7ef9: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4174;

    // 0x140fd7f54: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4269;

    // 0x140fd7f8c: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0xfd;
    *(uint8_t*)0x7fff001fedf6 = 0x5b;
    *(uint8_t*)0x7fff001fedf5 = 0x98;
    *(uint8_t*)0x7fff001fedf4 = 0x58;
    *(uint8_t*)0x7fff001fedf3 = 0xb9;
    *(uint8_t*)0x7fff001fedf2 = 0xad;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v3153;

    // 0x140fd7fa8: mov qword ptr [rax + r11], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4351;

    // 0x140fd7fac: and r8d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t364;

    // 0x140fd809d: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t365;
    *(uint8_t*)0x7fff001fedfe = t366;
    *(uint8_t*)0x7fff001fedfd = t367;
    *(uint8_t*)0x7fff001fedfc = t368;
    *(uint8_t*)0x7fff001fedfb = t369;
    *(uint8_t*)0x7fff001fedfa = t370;
    *(uint8_t*)0x7fff001fedf9 = t371;
    *(uint64_t*)0x7fff001fedf8 = v4382;

    // 0x140fd80a8: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t372;
    *(uint8_t*)0x7fff001fedae = t373;
    *(uint8_t*)0x7fff001fedad = t374;
    *(uint8_t*)0x7fff001fedac = t375;
    *(uint8_t*)0x7fff001fedab = t376;
    *(uint8_t*)0x7fff001fedaa = t377;
    *(uint8_t*)0x7fff001feda9 = t378;
    *(uint64_t*)0x7fff001feda8 = v4654;

    // 0x140fd80b7: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t379;
    *(uint8_t*)0x7fff001fed1e = t380;
    *(uint8_t*)0x7fff001fed1d = t381;
    *(uint8_t*)0x7fff001fed1c = t382;
    *(uint8_t*)0x7fff001fed1b = t383;
    *(uint8_t*)0x7fff001fed1a = t384;
    *(uint8_t*)0x7fff001fed19 = t385;
    *(uint64_t*)0x7fff001fed18 = v4674;

    // 0x140fd80cc: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t386;
    *(uint8_t*)0x7fff001fed06 = t387;
    *(uint8_t*)0x7fff001fed05 = t388;
    *(uint8_t*)0x7fff001fed04 = t389;
    *(uint8_t*)0x7fff001fed03 = t390;
    *(uint8_t*)0x7fff001fed02 = t391;
    *(uint8_t*)0x7fff001fed01 = t392;
    *(uint64_t*)0x7fff001fed00 = v4691;

    // 0x140fd80d6: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t393;
    *(uint8_t*)0x7fff001fed16 = t394;
    *(uint8_t*)0x7fff001fed15 = t395;
    *(uint8_t*)0x7fff001fed14 = t396;
    *(uint8_t*)0x7fff001fed13 = t397;
    *(uint8_t*)0x7fff001fed12 = t398;
    *(uint8_t*)0x7fff001fed11 = t399;
    *(uint64_t*)0x7fff001fed10 = v4706;

    // 0x140fd80e0: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = t400;
    *(uint8_t*)0x7fff001fed0e = t401;
    *(uint8_t*)0x7fff001fed0d = t402;
    *(uint8_t*)0x7fff001fed0c = t403;
    *(uint8_t*)0x7fff001fed0b = t404;
    *(uint8_t*)0x7fff001fed0a = t405;
    *(uint8_t*)0x7fff001fed09 = t406;
    *(uint64_t*)0x7fff001fed08 = v4725;

    // 0x140fd8127: cmp r11, rax
    *(bytes<0>*)<sym> = 0x56ec489a8b1bfe18;

    // 0x140fd8186: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t407;
    *(uint8_t*)0x7fff001fed26 = t408;
    *(uint8_t*)0x7fff001fed25 = t409;
    *(uint8_t*)0x7fff001fed24 = t410;
    *(uint8_t*)0x7fff001fed23 = t411;
    *(uint8_t*)0x7fff001fed22 = t412;
    *(uint8_t*)0x7fff001fed21 = t413;
    *(uint64_t*)0x7fff001fed20 = v4921;

    // 0x140fd8219: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x94;
    *(uint8_t*)0x7fff001fed56 = 0x28;
    *(uint8_t*)0x7fff001fed55 = 0x7;
    *(uint8_t*)0x7fff001fed54 = 0xaa;
    *(uint8_t*)0x7fff001fed53 = 0x5e;
    *(uint8_t*)0x7fff001fed52 = 0xe7;
    *(uint8_t*)0x7fff001fed51 = 0x4c;
    *(uint64_t*)0x7fff001fed50 = v5087;

    // 0x140fd825f: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x25;
    *(uint8_t*)0x7fff001fed5e = 0xe4;
    *(uint8_t*)0x7fff001fed5d = 0x49;
    *(uint8_t*)0x7fff001fed5c = 0x73;
    *(uint8_t*)0x7fff001fed5b = 0xad;
    *(uint8_t*)0x7fff001fed5a = 0x30;
    *(uint8_t*)0x7fff001fed59 = 0x35;
    *(uint64_t*)0x7fff001fed58 = v5169;

    // 0x140fd8283: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5210;

    // 0x140fd82d2: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xa7;
    *(uint8_t*)0x7fff001fed66 = 0x1a;
    *(uint8_t*)0x7fff001fed65 = 0xd4;
    *(uint8_t*)0x7fff001fed64 = 0x4d;
    *(uint8_t*)0x7fff001fed63 = 0xce;
    *(uint8_t*)0x7fff001fed62 = 0x4f;
    *(uint8_t*)0x7fff001fed61 = 0x3b;
    *(uint64_t*)0x7fff001fed60 = v5305;

    // 0x140fd82e9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5329;

    // 0x140fd831c: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0xa4;
    *(uint8_t*)0x7fff001fed46 = 0x24;
    *(uint8_t*)0x7fff001fed45 = 0xd0;
    *(uint8_t*)0x7fff001fed44 = 0x6c;
    *(uint8_t*)0x7fff001fed43 = 0x89;
    *(uint8_t*)0x7fff001fed42 = 0x49;
    *(uint8_t*)0x7fff001fed41 = 0x8e;
    *(uint64_t*)0x7fff001fed40 = v5400;

    // 0x140fd8347: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xf2;
    *(uint8_t*)0x7fff001fed4e = 0x91;
    *(uint8_t*)0x7fff001fed4d = 0x36;
    *(uint8_t*)0x7fff001fed4c = 0xa8;
    *(uint8_t*)0x7fff001fed4b = 0x7d;
    *(uint8_t*)0x7fff001fed4a = 0x24;
    *(uint8_t*)0x7fff001fed49 = 0xe2;
    *(uint64_t*)0x7fff001fed48 = v5452;

    // 0x140fd834e: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4837;

    // 0x140fd8426: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5710;

    // 0x140fd8475: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5a50a5b86b6e4759;

    // 0x140fd84b3: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0xda;
    *(uint8_t*)0x7fff001fed7e = 0x76;
    *(uint8_t*)0x7fff001fed7d = 0xec;
    *(uint8_t*)0x7fff001fed7c = 0xd2;
    *(uint8_t*)0x7fff001fed7b = 0xc2;
    *(uint8_t*)0x7fff001fed7a = 0xb0;
    *(uint8_t*)0x7fff001fed79 = 0xac;
    *(uint64_t*)0x7fff001fed78 = v5895;

    // 0x140fd84dd: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t414;
    *(uint8_t*)0x7fff001fee0e = t415;
    *(uint8_t*)0x7fff001fee0d = t416;
    *(uint8_t*)0x7fff001fee0c = t417;
    *(uint8_t*)0x7fff001fee0b = t418;
    *(uint8_t*)0x7fff001fee0a = t419;
    *(uint8_t*)0x7fff001fee09 = t420;
    *(uint64_t*)0x7fff001fee08 = v5962;

    // 0x140fd854a: and ecx, 0x466657
    *(bytes<0>*)<sym> = t421;

    // 0x140fd8550: cmp r10, r9
    *(bytes<0>*)<sym> = t422;

    // 0x140fd8553: adc r15d, 0
    *(bytes<0>*)<sym> = t423;

    // 0x140fd855a: cmp r10, rax
    *(bytes<0>*)<sym> = t424;

    // 0x140fd855d: sbb r15d, ecx
    *(bytes<0>*)<sym> = t425;

    // 0x140fd8560: add r15d, 0x23332b
    *(bytes<0>*)<sym> = t426;

    // 0x140fd8585: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6147;

    // 0x140fd8625: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t427;
    *(uint8_t*)0x7fff001fedc6 = t428;
    *(uint8_t*)0x7fff001fedc5 = t429;
    *(uint8_t*)0x7fff001fedc4 = t430;
    *(uint8_t*)0x7fff001fedc3 = t431;
    *(uint8_t*)0x7fff001fedc2 = t432;
    *(uint8_t*)0x7fff001fedc1 = t433;
    *(uint64_t*)0x7fff001fedc0 = v6365;

    // 0x140fd864e: movzx esi, sil
    *(bytes<0>*)<sym> = t434;
    *(bytes<0>*)<sym> = t435;

    // 0x140fd8662: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6359;

    // 0x140fd8688: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t436;
    *(uint8_t*)0x7fff001fedde = t437;
    *(uint8_t*)0x7fff001feddd = t438;
    *(uint8_t*)0x7fff001feddc = t439;
    *(uint8_t*)0x7fff001feddb = t440;
    *(uint8_t*)0x7fff001fedda = t441;
    *(uint8_t*)0x7fff001fedd9 = t442;
    *(uint64_t*)0x7fff001fedd8 = v6489;

    // 0x140fd8690: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t443;
    *(uint8_t*)0x7fff001fedd6 = t444;
    *(uint8_t*)0x7fff001fedd5 = t445;
    *(uint8_t*)0x7fff001fedd4 = t446;
    *(uint8_t*)0x7fff001fedd3 = t369;
    *(uint8_t*)0x7fff001fedd2 = t370;
    *(uint8_t*)0x7fff001fedd1 = t371;
    *(uint64_t*)0x7fff001fedd0 = v6504;

    // 0x140fd86c9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t447;
    *(uint8_t*)0x7fff001fee16 = t448;
    *(uint8_t*)0x7fff001fee15 = t449;
    *(uint8_t*)0x7fff001fee14 = t450;
    *(uint8_t*)0x7fff001fee13 = t451;
    *(uint8_t*)0x7fff001fee12 = t452;
    *(uint8_t*)0x7fff001fee11 = t453;
    *(uint64_t*)0x7fff001fee10 = v6599;

    // 0x140fd8732: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t454;
    *(uint8_t*)0x7fff001fedee = t455;
    *(uint8_t*)0x7fff001feded = t456;
    *(uint8_t*)0x7fff001fedec = t457;
    *(uint8_t*)0x7fff001fedeb = t458;
    *(uint8_t*)0x7fff001fedea = t459;
    *(uint8_t*)0x7fff001fede9 = t460;
    *(uint64_t*)0x7fff001fede8 = v6706;

    // 0x140fd8768: or ebx, r11d
    *(bytes<0>*)<sym> = t461;

    // 0x140fd876b: cmp r10, rcx
    *(bytes<0>*)<sym> = t462;

    // 0x140fd876e: adc r12d, r11d
    *(bytes<0>*)<sym> = t463;

    // 0x140fd8774: cmp r10, r8
    *(bytes<0>*)<sym> = v6759;

    // 0x140fd8777: sbb r12d, ebx
    *(bytes<0>*)<sym> = t464;

    // 0x140fd8863: mov qword ptr [r11], r13
    *(uint8_t*)0x7fff001fee47 = t465;
    *(uint8_t*)0x7fff001fee46 = t466;
    *(uint8_t*)0x7fff001fee45 = t467;
    *(uint8_t*)0x7fff001fee44 = t468;
    *(uint8_t*)0x7fff001fee43 = t469;
    *(uint8_t*)0x7fff001fee42 = t470;
    *(uint8_t*)0x7fff001fee41 = t471;
    *(uint64_t*)0x7fff001fee40 = v7055;

    // 0x140fd8866: mov qword ptr [r11 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t472;
    *(uint8_t*)0x7fff001fee4e = t473;
    *(uint8_t*)0x7fff001fee4d = t474;
    *(uint8_t*)0x7fff001fee4c = t475;
    *(uint8_t*)0x7fff001fee4b = t476;
    *(uint8_t*)0x7fff001fee4a = t477;
    *(uint8_t*)0x7fff001fee49 = t478;
    *(uint64_t*)0x7fff001fee48 = v6292;

    // 0x140fd886e: mov qword ptr [r11 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t479;
    *(uint8_t*)0x7fff001fee76 = t480;
    *(uint8_t*)0x7fff001fee75 = t481;
    *(uint8_t*)0x7fff001fee74 = t482;
    *(uint8_t*)0x7fff001fee73 = t483;
    *(uint8_t*)0x7fff001fee72 = t484;
    *(uint8_t*)0x7fff001fee71 = t485;
    *(uint64_t*)0x7fff001fee70 = v7079;

    // 0x140fd8876: mov qword ptr [r11 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t486;
    *(uint8_t*)0x7fff001fee96 = t487;
    *(uint8_t*)0x7fff001fee95 = t488;
    *(uint8_t*)0x7fff001fee94 = t489;
    *(uint8_t*)0x7fff001fee93 = t490;
    *(uint8_t*)0x7fff001fee92 = t491;
    *(uint8_t*)0x7fff001fee91 = t492;
    *(uint64_t*)0x7fff001fee90 = v7092;

    // 0x140fd887e: mov qword ptr [r11 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t493;
    *(uint8_t*)0x7fff001feece = t494;
    *(uint8_t*)0x7fff001feecd = t495;
    *(uint8_t*)0x7fff001feecc = t496;
    *(uint8_t*)0x7fff001feecb = t497;
    *(uint8_t*)0x7fff001feeca = t498;
    *(uint8_t*)0x7fff001feec9 = t499;
    *(uint64_t*)0x7fff001feec8 = v7105;

    // 0x140fd8889: mov qword ptr [r11 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t500;
    *(uint8_t*)0x7fff001feeee = t501;
    *(uint8_t*)0x7fff001feeed = t502;
    *(uint8_t*)0x7fff001feeec = t503;
    *(uint8_t*)0x7fff001feeeb = t504;
    *(uint8_t*)0x7fff001feeea = t505;
    *(uint8_t*)0x7fff001feee9 = t506;
    *(uint64_t*)0x7fff001feee8 = v7118;

    // 0x140fd8890: mov qword ptr [r11 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t507;
    *(uint8_t*)0x7fff001fef2e = t508;
    *(uint8_t*)0x7fff001fef2d = t509;
    *(uint8_t*)0x7fff001fef2c = t510;
    *(uint8_t*)0x7fff001fef2b = t511;
    *(uint8_t*)0x7fff001fef2a = t512;
    *(uint8_t*)0x7fff001fef29 = t513;
    *(uint64_t*)0x7fff001fef28 = v7021;

    // 0x140fd8897: mov qword ptr [r11 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t514;
    *(uint8_t*)0x7fff001fef36 = t515;
    *(uint8_t*)0x7fff001fef35 = t516;
    *(uint8_t*)0x7fff001fef34 = t517;
    *(uint8_t*)0x7fff001fef33 = t518;
    *(uint8_t*)0x7fff001fef32 = t519;
    *(uint8_t*)0x7fff001fef31 = t520;
    *(uint64_t*)0x7fff001fef30 = v6982;

    // 0x140fd88b5: mov qword ptr [r11 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t521;
    *(uint8_t*)0x7fff001fef66 = t522;
    *(uint8_t*)0x7fff001fef65 = t523;
    *(uint8_t*)0x7fff001fef64 = t524;
    *(uint8_t*)0x7fff001fef63 = t525;
    *(uint8_t*)0x7fff001fef62 = t526;
    *(uint8_t*)0x7fff001fef61 = t527;
    *(uint64_t*)0x7fff001fef60 = v7184;

    // 0x140fd88d1: mov qword ptr [r11 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t528;
    *(uint8_t*)0x7fff001fef96 = t529;
    *(uint8_t*)0x7fff001fef95 = t530;
    *(uint8_t*)0x7fff001fef94 = t531;
    *(uint8_t*)0x7fff001fef93 = t532;
    *(uint8_t*)0x7fff001fef92 = t533;
    *(uint8_t*)0x7fff001fef91 = t534;
    *(uint64_t*)0x7fff001fef90 = v7219;

    // 0x140fd892f: mov qword ptr [r8 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t535;
    *(uint8_t*)0x7fff001fef9e = t536;
    *(uint8_t*)0x7fff001fef9d = t537;
    *(uint8_t*)0x7fff001fef9c = t538;
    *(uint8_t*)0x7fff001fef9b = t539;
    *(uint8_t*)0x7fff001fef9a = t540;
    *(uint8_t*)0x7fff001fef99 = t541;
    *(uint64_t*)0x7fff001fef98 = v7322;

    // 0x140fd894b: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7357;

    // 0x140fd89cb: mov qword ptr [r8 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t542;
    *(uint8_t*)0x7fff001fefde = t543;
    *(uint8_t*)0x7fff001fefdd = t544;
    *(uint8_t*)0x7fff001fefdc = t545;
    *(uint8_t*)0x7fff001fefdb = t546;
    *(uint8_t*)0x7fff001fefda = t547;
    *(uint8_t*)0x7fff001fefd9 = t548;
    *(uint64_t*)0x7fff001fefd8 = v7492;

    // 0x140fd89ed: mov qword ptr [r8 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7522;

    // 0x140fd8a27: mov qword ptr [r8 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7577;

    // 0x140413970: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x39;
    *(uint64_t*)0x7fff001fee38 = 0x140413975;

    // 0x14041397d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x39;
    *(uint64_t*)0x7fff001feff8 = 0x140413981;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t549;
    *(uint8_t*)0x7fff001feff6 = t550;
    *(uint8_t*)0x7fff001feff5 = t551;
    *(uint8_t*)0x7fff001feff4 = t552;
    *(uint8_t*)0x7fff001feff3 = t553;
    *(uint8_t*)0x7fff001feff2 = t554;
    *(uint8_t*)0x7fff001feff1 = t555;
    *(uint64_t*)0x7fff001feff0 = v7756;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t556;
    *(uint8_t*)0x7fff001fefee = t557;
    *(uint8_t*)0x7fff001fefed = t558;
    *(uint8_t*)0x7fff001fefec = t559;
    *(uint8_t*)0x7fff001fefeb = t560;
    *(uint8_t*)0x7fff001fefea = t561;
    *(uint8_t*)0x7fff001fefe9 = t562;
    *(uint64_t*)0x7fff001fefe8 = v7764;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t563;
    *(uint8_t*)0x7fff001fefe6 = t564;
    *(uint8_t*)0x7fff001fefe5 = t565;
    *(uint8_t*)0x7fff001fefe4 = t566;
    *(uint8_t*)0x7fff001fefe3 = t567;
    *(uint8_t*)0x7fff001fefe2 = t568;
    *(uint8_t*)0x7fff001fefe1 = t569;
    *(uint64_t*)0x7fff001fefe0 = v7796;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t570;
    *(uint8_t*)0x7fff001fefde = t571;
    *(uint8_t*)0x7fff001fefdd = t572;
    *(uint8_t*)0x7fff001fefdc = t573;
    *(uint8_t*)0x7fff001fefdb = t574;
    *(uint8_t*)0x7fff001fefda = t575;
    *(uint8_t*)0x7fff001fefd9 = t576;
    *(uint64_t*)0x7fff001fefd8 = v7794;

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
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;
```
