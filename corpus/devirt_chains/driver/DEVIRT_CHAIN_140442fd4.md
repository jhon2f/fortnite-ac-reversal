# Devirtualized pseudocode — chain driver_140442fd4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140442fd4` |
| seed | `0x533bbbb294da9fb9` |
| insns_emulated | `4000` |
| expected_insns | `1524` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x358368c77a1da18c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1418 |
| raw mem_writes | 6616 |
| stmts after lifting | 8034 |
| constant-only writes before fold | 6730 |
| constant-only writes after fold  | 6730 |
| byte-stores coalesced | 180 |
| stmts killed by DCE | 5785 |
| CSE duplicate RHS avoided | 24 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x86a2a3cab26cb8b3
   rdx = 0x0
   r12 = 0x86caf4878f36072a
   r13 = 0x7fff001ff030
   rsp = 0x7fff001fefa8
   rip = 0x358368c77a1da18e
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2796)
    t2 = zext<?>(v2799)
    t3 = zext<?>(v2814)
    t4 = zext<?>(v2817)
    t5 = (v2825 >> 0x17)
    t6 = zext<?>(v2845)
    t7 = zext<?>(v2848)
    t8 = zext<?>(v2873)
    t9 = zext<?>(v2876)
   t10 = zext<?>(v2887)
   t11 = (v2877 << 0x17)
   t12 = (v2818 | v2895)
   t13 = (v2909 >> 0x2e)
   t14 = zext<?>(v2937)
   t15 = (v2938 << 0x2e)
   t16 = (v2902 & v2953)
   t17 = (v2955 | v2946)
   t18 = (v3015 - v2962)
   t19 = (v3277 + v3258)
   t20 = (v3319 + v3300)
   t21 = zext<?>(v3342)
   t22 = zext<?>(v3347)
   t23 = zext<?>(v3355)
   t24 = zext<?>(v3358)
   t25 = (v3366 >> 0x17)
   t26 = zext<?>(v3377)
   t27 = zext<?>(v3380)
   t28 = zext<?>(v3398)
   t29 = zext<?>(v3401)
   t30 = (v3402 << 0x17)
   t31 = (v3359 | v3414)
   t32 = zext<?>(v3428)
   t33 = (v3436 >> 0x2e)
   t34 = zext<?>(v3466)
   t35 = zext<?>(v3469)
   t36 = (v3470 << 0x2e)
   t37 = (v3421 & v3672)
   t38 = (v3674 | v3665)
   t39 = (v3690 - v3681)
   t40 = zext<?>(v3710)
   t41 = zext<?>(v3713)
   t42 = concat(0x0, ((v3730 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v3740)
   t44 = (v3743 << 0x17)
   t45 = (v3714 | v3745)
   t46 = concat(0x0, ((v3771 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3775)
   t48 = zext<?>(v3785)
   t49 = (v3786 << 0x2e)
   t50 = (v3752 & v3672)
   t51 = (v3801 | v3794)
   t52 = (v3815 - v3808)
   t53 = zext<?>(v3848)
   t54 = zext<?>(v3851)
   t55 = concat(0x0, ((v3868 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v3876)
   t57 = (v3885 << 0x17)
   t58 = (v3852 | v3887)
   t59 = concat(0x0, ((v3913 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v3917)
   t61 = zext<?>(v3925)
   t62 = (v3926 << 0x2e)
   t63 = (v3894 & v3672)
   t64 = (v3943 | v3934)
   t65 = (v3957 - v3950)
   t66 = zext<?>(v3984)
   t67 = zext<?>(v3989)
   t68 = zext<?>(v4007)
   t69 = zext<?>(v4010)
   t70 = (v4011 << 0x17)
   t71 = (v3990 | v4021)
   t72 = zext<?>(v4035)
   t73 = zext<?>(v4055)
   t74 = zext<?>(v4058)
   t75 = (v4059 << 0x2e)
   t76 = (v4028 & v3941)
   t77 = (v4076 | v4069)
   t78 = (v4090 - v4083)
   t79 = zext<?>(v4122)
   t80 = zext<?>(v4127)
   t81 = zext<?>(v4143)
   t82 = zext<?>(v4146)
   t83 = (v4147 << 0x17)
   t84 = (v4128 | v4157)
   t85 = zext<?>(v4171)
   t86 = zext<?>(v4191)
   t87 = zext<?>(v4194)
   t88 = (v4195 << 0x2e)
   t89 = (v4164 & v3941)
   t90 = (v4210 | v4203)
   t91 = (v4226 - v4217)
   t92 = concat(extract<63:8>(v4172), 0x1)
   t93 = zext<?>(v4578)
   t94 = zext<?>(v4583)
   t95 = zext<?>(v4588)
   t96 = zext<?>(v4608)
   t97 = (v4609 << 0x17)
   t98 = (v4589 | v4619)
   t99 = zext<?>(v4633)
  t100 = zext<?>(v4651)
  t101 = zext<?>(v4654)
  t102 = (v4655 << 0x2e)
  t103 = (v4626 & v4670)
  t104 = (v4672 | v4663)
  t105 = (v4686 - v4679)
  t106 = zext<?>(v4861)
  t107 = zext<?>(v4866)
  t108 = zext<?>(v4884)
  t109 = (v4885 << 0x17)
  t110 = (v4867 | v4895)
  t111 = zext<?>(v4909)
  t112 = zext<?>(v4925)
  t113 = (v4926 << 0x2e)
  t114 = (v4902 & v4670)
  t115 = (v4941 | v4934)
  t116 = (v5269 + v3593)
  t117 = (v5284 - v5276)
  t118 = (v5259 + v5286)
  t119 = (v5308 - v5276)
  t120 = (v5326 + v5318)
  t121 = (v5369 - v4948)
  t122 = zext<?>(v6557)
  t123 = (v7637 ^ v7633)
  t124 = (v7639 * v7633)
  t125 = (v7650 >> 0x3c)
  t126 = (v7659 >> 0x20)
  t127 = (v7661 >> (zext<64>(extract<7:0>(v7652)) & 0x3f))
  t128 = (v7668 ^ v7646)
  t129 = (v7685 * v7633)
  t130 = (v7698 ^ v7696)
  t131 = (v7702 * v7696)
  t132 = (v7713 >> 0x3c)
  t133 = (v7722 >> 0x20)
  t134 = (v7724 >> (zext<64>(extract<7:0>(v7715)) & 0x3f))
  t135 = (v7731 ^ v7709)
  t136 = (v7738 * v7696)
  t137 = (v7745 ^ v7692)
  t138 = concat(0x0, ((v7852 == 1) ? 0x1 : 0x0))
  t139 = (v7862 ^ v7860)
  t140 = (v7864 * v7860)
  t141 = (v7875 >> 0x3c)
  t142 = (v7884 >> 0x20)
  t143 = (v7886 >> (zext<64>(extract<7:0>(v7877)) & 0x3f))
  t144 = (v7893 ^ v7871)
  t145 = (v7900 * v7860)
  t146 = (v7907 ^ v7692)
  t147 = concat(0x0, ((v7933 == 1) ? 0x1 : 0x0))
  t148 = (v7952 ^ v7950)
  t149 = (v7956 * v7950)
  t150 = (v7967 >> 0x3c)
  t151 = (v7976 >> 0x20)
  t152 = (v7978 >> (zext<64>(extract<7:0>(v7969)) & 0x3f))
  t153 = (v7985 ^ v7963)
  t154 = (v7992 * v7950)
  t155 = zext<?>(v8003)
  t156 = concat(extract<63:8>(v8004), (((v7852 == 1) ? 0x1 : 0x0) & ((v7933 == 1) ? 0x1 : 0x0)))
  t157 = concat(extract<63:8>(v8004), 0x0)
  t158 = (v7999 ^ v7692)
  t159 = concat(0x0, ((v8042 == 1) ? 0x1 : 0x0))
  t160 = (v8160 ^ v8158)
  t161 = (v8162 * v8158)
  t162 = (v8173 >> 0x3c)
  t163 = (v8182 >> 0x20)
  t164 = (v8184 >> (zext<64>(extract<7:0>(v8175)) & 0x3f))
  t165 = (v8191 ^ v8169)
  t166 = (v8204 * v8158)
  t167 = (v8211 ^ v7692)
  t168 = (v8265 + v8257)
  t169 = (v8374 * v8376)
  t170 = (v8579 ^ v3580)
  t171 = (v8594 - v8587)
  t172 = (v8668 - v8587)
  t173 = (v8682 - v8587)
  t174 = (v8815 - v8817)
  t175 = (v8827 + v8817)
  t176 = zext<?>(v8850)
  t177 = extract<63:0>(v4578)
  t178 = extract<63:0>(v8850)
  t179 = (v8901 + zext<?>(v8895))
  t180 = concat(0x0, (((v8042 == 1) ? 0x1 : 0x0) & ((v7852 == 1) ? 0x1 : 0x0)))
  t181 = concat(extract<63:8>(v9439), 0x0)
  t182 = (v9790 - v9783)
  t183 = (v9800 + v9792)
  t184 = (v9946 - v9948)
  t185 = (v9960 + v9948)
  t186 = (v9972 - v9974)
  t187 = (v9984 + v9974)
  t188 = -(v10035)
  t189 = -((v10045 + zext<?>(v10039)))
  t190 = (v10045 + zext<?>(v10080))
  t191 = -(v10086)
  t192 = -((v10045 + zext<?>(v10111)))
  t193 = (v10133 - zext<?>(v10127))
  t194 = (v10090 + zext<?>(v10155))
  t195 = (v10538 + v8215)
  t196 = zext<?>(v10862)
  t197 = (v10949 * v10947)
  t198 = (v10955 >> 0x20)
  t199 = (v10964 >> 0x3c)
  t200 = (v10957 >> (zext<64>(extract<7:0>(v10966)) & 0x3f))
  t201 = (v10973 ^ v10951)
  t202 = (v10982 * v10947)
  t203 = (v10989 ^ v10943)
  t204 = (v11014 * v10993)
  t205 = -(v11016)
  t206 = (v11032 * v10993)
  t207 = (v11038 ^ v10943)
  t208 = (v11040 ^ v11034)
  t209 = (v11054 * v10993)
  t210 = (v11060 - v11056)
  t211 = extract<63:56>(v2048)
  t212 = extract<55:48>(v2048)
  t213 = extract<47:40>(v2048)
  t214 = extract<39:32>(v2048)
  t215 = extract<31:24>(v2048)
  t216 = extract<23:16>(v2048)
  t217 = extract<15:8>(v2048)
  t218 = extract<63:56>(v2050)
  t219 = extract<55:48>(v2050)
  t220 = extract<47:40>(v2050)
  t221 = extract<39:32>(v2050)
  t222 = extract<31:24>(v2050)
  t223 = extract<23:16>(v2050)
  t224 = extract<15:8>(v2050)
  t225 = extract<63:56>(v2054)
  t226 = extract<55:48>(v2054)
  t227 = extract<47:40>(v2054)
  t228 = extract<39:32>(v2054)
  t229 = extract<31:24>(v2054)
  t230 = extract<23:16>(v2054)
  t231 = extract<15:8>(v2054)
  t232 = extract<63:56>(v2058)
  t233 = extract<55:48>(v2058)
  t234 = extract<47:40>(v2058)
  t235 = extract<39:32>(v2058)
  t236 = extract<31:24>(v2058)
  t237 = extract<23:16>(v2058)
  t238 = extract<15:8>(v2058)
  t239 = extract<63:56>(v2056)
  t240 = extract<55:48>(v2056)
  t241 = extract<47:40>(v2056)
  t242 = extract<39:32>(v2056)
  t243 = extract<31:24>(v2056)
  t244 = extract<23:16>(v2056)
  t245 = extract<15:8>(v2056)
  t246 = extract<63:56>(v2051)
  t247 = extract<55:48>(v2051)
  t248 = extract<47:40>(v2051)
  t249 = extract<39:32>(v2051)
  t250 = extract<31:24>(v2051)
  t251 = extract<23:16>(v2051)
  t252 = extract<15:8>(v2051)
  t253 = extract<63:56>(v2053)
  t254 = extract<55:48>(v2053)
  t255 = extract<47:40>(v2053)
  t256 = extract<39:32>(v2053)
  t257 = extract<31:24>(v2053)
  t258 = extract<23:16>(v2053)
  t259 = extract<15:8>(v2053)
  t260 = extract<63:56>(v2055)
  t261 = extract<55:48>(v2055)
  t262 = extract<47:40>(v2055)
  t263 = extract<39:32>(v2055)
  t264 = extract<31:24>(v2055)
  t265 = extract<23:16>(v2055)
  t266 = extract<15:8>(v2055)
  t267 = extract<63:56>(v2057)
  t268 = extract<55:48>(v2057)
  t269 = extract<47:40>(v2057)
  t270 = extract<39:32>(v2057)
  t271 = extract<31:24>(v2057)
  t272 = extract<23:16>(v2057)
  t273 = extract<15:8>(v2057)
  t274 = extract<63:56>(v2403)
  t275 = extract<55:48>(v2403)
  t276 = extract<47:40>(v2403)
  t277 = extract<39:32>(v2403)
  t278 = extract<31:24>(v2403)
  t279 = extract<23:16>(v2403)
  t280 = extract<15:8>(v2403)
  t281 = extract<63:56>(v2059)
  t282 = extract<55:48>(v2059)
  t283 = extract<47:40>(v2059)
  t284 = extract<39:32>(v2059)
  t285 = extract<31:24>(v2059)
  t286 = extract<23:16>(v2059)
  t287 = extract<15:8>(v2059)
  t288 = extract<63:56>(v2049)
  t289 = extract<55:48>(v2049)
  t290 = extract<47:40>(v2049)
  t291 = extract<39:32>(v2049)
  t292 = extract<31:24>(v2049)
  t293 = extract<23:16>(v2049)
  t294 = extract<15:8>(v2049)
  t295 = extract<31:0>(v2792)
  t296 = (v2796 & 0x7fffff)
  t297 = extract<31:24>(v2799)
  t298 = extract<23:16>(v2799)
  t299 = extract<15:8>(v2799)
  t300 = extract<31:0>((0x108 + v2792))
  t301 = (v2814 & 0x7fffff)
  t302 = extract<63:56>(v2827)
  t303 = extract<55:48>(v2827)
  t304 = extract<47:40>(v2827)
  t305 = extract<39:32>(v2827)
  t306 = extract<31:24>(v2827)
  t307 = extract<23:16>(v2827)
  t308 = extract<15:8>(v2827)
  t309 = extract<31:0>(v2827)
  t310 = (v2845 & 0x7fffff)
  t311 = extract<31:24>(v2848)
  t312 = extract<23:16>(v2848)
  t313 = extract<15:8>(v2848)
  t314 = (v2817 - v2799)
  t315 = (v2873 + zext<?>(v2867))
  t316 = (v2876 & 0x7fffff)
  t317 = extract<63:56>(v2911)
  t318 = extract<55:48>(v2911)
  t319 = extract<47:40>(v2911)
  t320 = extract<39:32>(v2911)
  t321 = extract<31:24>(v2911)
  t322 = extract<23:16>(v2911)
  t323 = extract<15:8>(v2911)
  t324 = (v2887 - v2848)
  t325 = (extract<31:0>(v2911) + zext<?>(v2931))
  t326 = extract<63:56>(v3279)
  t327 = extract<55:48>(v3279)
  t328 = extract<47:40>(v3279)
  t329 = extract<39:32>(v3279)
  t330 = extract<31:24>(v3279)
  t331 = extract<23:16>(v3279)
  t332 = extract<15:8>(v3279)
  t333 = extract<63:56>(v3321)
  t334 = extract<55:48>(v3321)
  t335 = extract<47:40>(v3321)
  t336 = extract<39:32>(v3321)
  t337 = extract<31:24>(v3321)
  t338 = extract<23:16>(v3321)
  t339 = extract<15:8>(v3321)
  t340 = extract<31:0>(v3340)
  t341 = (v3342 & 0x7fffff)
  t342 = extract<31:0>((0x60 + v3340))
  t343 = (v3355 & 0x7fffff)
  t344 = extract<31:0>(v3370)
  t345 = (v3377 & 0x7fffff)
  t346 = (v3358 - v3347)
  t347 = (v3398 + zext<?>(v3392))
  t348 = (v3401 & 0x7fffff)
  t349 = extract<63:56>(v3368)
  t350 = extract<55:48>(v3368)
  t351 = extract<47:40>(v3368)
  t352 = extract<39:32>(v3368)
  t353 = extract<31:24>(v3368)
  t354 = extract<23:16>(v3368)
  t355 = extract<15:8>(v3368)
  t356 = (v3428 - v3380)
  t357 = extract<31:0>(v3451)
  t358 = (v3466 + zext<?>(v3460))
  t359 = extract<63:56>(v3502)
  t360 = extract<55:48>(v3502)
  t361 = extract<47:40>(v3502)
  t362 = extract<39:32>(v3502)
  t363 = extract<31:24>(v3502)
  t364 = extract<23:16>(v3502)
  t365 = extract<15:8>(v3502)
  t366 = extract<63:56>(v3515)
  t367 = extract<55:48>(v3515)
  t368 = extract<47:40>(v3515)
  t369 = extract<39:32>(v3515)
  t370 = extract<31:24>(v3515)
  t371 = extract<23:16>(v3515)
  t372 = extract<15:8>(v3515)
  t373 = extract<63:56>(v3554)
  t374 = extract<55:48>(v3554)
  t375 = extract<47:40>(v3554)
  t376 = extract<39:32>(v3554)
  t377 = extract<31:24>(v3554)
  t378 = extract<23:16>(v3554)
  t379 = extract<15:8>(v3554)
  t380 = extract<63:56>(v3580)
  t381 = extract<55:48>(v3580)
  t382 = extract<47:40>(v3580)
  t383 = extract<39:32>(v3580)
  t384 = extract<31:24>(v3580)
  t385 = extract<23:16>(v3580)
  t386 = extract<15:8>(v3580)
  t387 = extract<63:56>(v3593)
  t388 = extract<55:48>(v3593)
  t389 = extract<47:40>(v3593)
  t390 = extract<39:32>(v3593)
  t391 = extract<31:24>(v3593)
  t392 = extract<23:16>(v3593)
  t393 = extract<15:8>(v3593)
  t394 = extract<63:56>(v3606)
  t395 = extract<55:48>(v3606)
  t396 = extract<47:40>(v3606)
  t397 = extract<39:32>(v3606)
  t398 = extract<31:24>(v3606)
  t399 = extract<23:16>(v3606)
  t400 = extract<15:8>(v3606)
  t401 = extract<63:56>(v3645)
  t402 = extract<55:48>(v3645)
  t403 = extract<47:40>(v3645)
  t404 = extract<39:32>(v3645)
  t405 = extract<31:24>(v3645)
  t406 = extract<23:16>(v3645)
  t407 = extract<15:8>(v3645)
  t408 = extract<31:0>((v3706 + v2792))
  t409 = (v3710 & 0x7fffff)
  t410 = (v3713 - 0x10c)
  t411 = extract<31:0>((v3736 + v3738))
  t412 = (v3740 & 0x7fffff)
  t413 = (extract<31:0>(v3773) & extract<31:0>(v3736))
  t414 = (v3775 + extract<31:0>(v3783))
  t415 = extract<31:0>((0x70 + v3438))
  t416 = (v3848 & 0x7fffff)
  t417 = (v3851 - 0x70)
  t418 = (extract<31:0>(v3370) + extract<31:0>(v3874))
  t419 = (v3876 & 0x7fffff)
  t420 = (extract<31:0>(v3915) & extract<31:0>(v3874))
  t421 = (v3917 + extract<31:0>(v3451))
  t422 = extract<63:56>(v3708)
  t423 = extract<55:48>(v3708)
  t424 = extract<47:40>(v3708)
  t425 = extract<39:32>(v3708)
  t426 = extract<31:24>(v3708)
  t427 = extract<23:16>(v3708)
  t428 = extract<15:8>(v3708)
  t429 = extract<31:0>((0x11c + v3708))
  t430 = (v3984 & 0x7fffff)
  t431 = (v3989 - v2799)
  t432 = extract<31:0>(v3738)
  t433 = (v4007 + zext<?>(v4001))
  t434 = (v4010 & 0x7fffff)
  t435 = (v4035 - v2848)
  t436 = extract<31:0>(v4053)
  t437 = (v4055 + zext<?>(v4047))
  t438 = extract<31:0>((0x260 + v3708))
  t439 = (v4122 & 0x7fffff)
  t440 = (v4127 - v2799)
  t441 = (v4143 + zext<?>(v4137))
  t442 = (v4146 & 0x7fffff)
  t443 = (v4171 - v2848)
  t444 = (v4191 + zext<?>(v4183))
  t445 = concat(v1247, v1245, v1243, v1241, v1239, v1237, v1235, v1233, v1231, v1229, v1227, v1225, v1223, v1221, v1219, v1217)
  t446 = extract<31:0>((0x264 + v4581))
  t447 = (v4583 & 0x7fffff)
  t448 = (v4588 - v2799)
  t449 = (extract<31:0>(v4606) + zext<?>(v4600))
  t450 = (v4608 & 0x7fffff)
  t451 = (v4633 - v2848)
  t452 = extract<31:0>(v4649)
  t453 = (v4651 + zext<?>(v4643))
  t454 = extract<31:0>((0x274 + v4581))
  t455 = (v4861 & 0x7fffff)
  t456 = (v4866 - v2799)
  t457 = (extract<31:0>(v4882) + zext<?>(v4876))
  t458 = (v4884 & 0x7fffff)
  t459 = (v4909 - v2848)
  t460 = (extract<31:0>(v4649) + zext<?>(v4919))
  t461 = extract<63:56>(v5350)
  t462 = extract<55:48>(v5350)
  t463 = extract<47:40>(v5350)
  t464 = extract<39:32>(v5350)
  t465 = extract<31:24>(v5350)
  t466 = extract<23:16>(v5350)
  t467 = extract<15:8>(v5350)
  t468 = concat(v1255, v1253, v1251, v1249)
  t469 = (v7837 - v7844)
  t470 = ((v7852 == 1) ? 0x1 : 0x0)
  t471 = (v7911 - v7918)
  t472 = extract<31:0>(v7854)
  t473 = (v8020 - v8027)
  t474 = extract<63:56>(v8215)
  t475 = extract<55:48>(v8215)
  t476 = extract<47:40>(v8215)
  t477 = extract<39:32>(v8215)
  t478 = extract<31:24>(v8215)
  t479 = extract<23:16>(v8215)
  t480 = extract<15:8>(v8215)
  t481 = extract<63:56>(v8649)
  t482 = extract<55:48>(v8649)
  t483 = extract<47:40>(v8649)
  t484 = extract<39:32>(v8649)
  t485 = extract<31:24>(v8649)
  t486 = extract<23:16>(v8649)
  t487 = extract<15:8>(v8649)
  t488 = extract<63:56>(v8721)
  t489 = extract<55:48>(v8721)
  t490 = extract<47:40>(v8721)
  t491 = extract<39:32>(v8721)
  t492 = extract<31:24>(v8721)
  t493 = extract<23:16>(v8721)
  t494 = extract<15:8>(v8721)
  t495 = extract<63:56>(v8831)
  t496 = extract<55:48>(v8831)
  t497 = extract<47:40>(v8831)
  t498 = extract<39:32>(v8831)
  t499 = extract<31:24>(v8831)
  t500 = extract<23:16>(v8831)
  t501 = extract<15:8>(v8831)
  t502 = concat(extract<31:0>((v4578 >> 0x60)), extract<31:0>((v4578 >> 0x40)), extract<31:0>((v4578 >> 0x60)), extract<31:0>((v4578 >> 0x40)))
  t503 = extract<63:56>(v8859)
  t504 = extract<55:48>(v8859)
  t505 = extract<47:40>(v8859)
  t506 = extract<39:32>(v8859)
  t507 = extract<31:24>(v8859)
  t508 = extract<23:16>(v8859)
  t509 = extract<15:8>(v8859)
  t510 = extract<31:24>((v4578 >> 0x60))
  t511 = extract<23:16>((v4578 >> 0x60))
  t512 = extract<15:8>((v4578 >> 0x60))
  t513 = extract<7:0>((v4578 >> 0x60))
  t514 = extract<31:24>((v4578 >> 0x40))
  t515 = extract<23:16>((v4578 >> 0x40))
  t516 = extract<15:8>((v4578 >> 0x40))
  t517 = extract<63:56>(v9400)
  t518 = extract<55:48>(v9400)
  t519 = extract<47:40>(v9400)
  t520 = extract<39:32>(v9400)
  t521 = extract<31:24>(v9400)
  t522 = extract<23:16>(v9400)
  t523 = extract<15:8>(v9400)
  t524 = extract<63:56>(v9413)
  t525 = extract<55:48>(v9413)
  t526 = extract<47:40>(v9413)
  t527 = extract<39:32>(v9413)
  t528 = extract<31:24>(v9413)
  t529 = extract<23:16>(v9413)
  t530 = extract<15:8>(v9413)
  t531 = extract<63:56>(v9426)
  t532 = extract<55:48>(v9426)
  t533 = extract<47:40>(v9426)
  t534 = extract<39:32>(v9426)
  t535 = extract<31:24>(v9426)
  t536 = extract<23:16>(v9426)
  t537 = extract<15:8>(v9426)
  t538 = extract<63:56>(v9439)
  t539 = extract<55:48>(v9439)
  t540 = extract<47:40>(v9439)
  t541 = extract<39:32>(v9439)
  t542 = extract<31:24>(v9439)
  t543 = extract<23:16>(v9439)
  t544 = extract<15:8>(v9439)
  t545 = extract<63:56>(v9964)
  t546 = extract<55:48>(v9964)
  t547 = extract<47:40>(v9964)
  t548 = extract<39:32>(v9964)
  t549 = extract<31:24>(v9964)
  t550 = extract<23:16>(v9964)
  t551 = extract<15:8>(v9964)
  t552 = extract<63:56>(v9988)
  t553 = extract<55:48>(v9988)
  t554 = extract<47:40>(v9988)
  t555 = extract<39:32>(v9988)
  t556 = extract<31:24>(v9988)
  t557 = extract<23:16>(v9988)
  t558 = extract<15:8>(v9988)
  t559 = extract<63:56>(v10161)
  t560 = extract<55:48>(v10161)
  t561 = extract<47:40>(v10161)
  t562 = extract<39:32>(v10161)
  t563 = extract<31:24>(v10161)
  t564 = extract<23:16>(v10161)
  t565 = extract<15:8>(v10161)
  t566 = concat(v10192, v10193, v10194, v10195, v10196, v10197, v10198, v10199, v10181, v10182, v10183, v10184, v10185, v10186, v10187, v10188)
  t567 = extract<63:56>(v10820)
  t568 = extract<55:48>(v10820)
  t569 = extract<47:40>(v10820)
  t570 = extract<39:32>(v10820)
  t571 = extract<31:24>(v10820)
  t572 = extract<23:16>(v10820)
  t573 = extract<15:8>(v10820)
  t574 = extract<63:56>(v10828)
  t575 = extract<55:48>(v10828)
  t576 = extract<47:40>(v10828)
  t577 = extract<39:32>(v10828)
  t578 = extract<31:24>(v10828)
  t579 = extract<23:16>(v10828)
  t580 = extract<15:8>(v10828)
  t581 = extract<63:56>(v10860)
  t582 = extract<55:48>(v10860)
  t583 = extract<47:40>(v10860)
  t584 = extract<39:32>(v10860)
  t585 = extract<31:24>(v10860)
  t586 = extract<23:16>(v10860)
  t587 = extract<15:8>(v10860)
  t588 = extract<63:56>(v10858)
  t589 = extract<55:48>(v10858)
  t590 = extract<47:40>(v10858)
  t591 = extract<39:32>(v10858)
  t592 = extract<31:24>(v10858)
  t593 = extract<23:16>(v10858)
  t594 = extract<15:8>(v10858)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421ed75b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14230fde2: mov rbp, rsp
    rbp = v2770;

    // 0x14230fdec: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x14230fdf9: mov ecx, r13d
    rcx = t1;

    // 0x14230fdfc: and ecx, edi
    rcx = t2;

    // 0x14230fe01: lea esi, [r13 + 0x108]
    rsi = t3;

    // 0x14230fe08: and esi, edi
    rsi = t4;

    // 0x14230fe0a: mov rdx, r13
    rdx = v2792;

    // 0x14230fe0d: shr rdx, 0x17
    rdx = t5;

    // 0x14230fe15: mov eax, edx
    rax = t6;

    // 0x14230fe17: and eax, edi
    rax = t7;

    // 0x14230fe19: mov ebx, eax
    rbx = t7;

    // 0x14230fe20: mov eax, edx
    rax = t8;

    // 0x14230fe22: adc eax, 0
    rax = t9;

    // 0x14230fe25: mov ecx, eax
    rcx = t9;

    // 0x14230fe27: and ecx, edi
    rcx = t10;

    // 0x14230fe29: shl rax, 0x17
    rax = t11;

    // 0x14230fe2d: or rsi, rax
    rsi = t12;

    // 0x14230fe30: mov rax, r13
    rax = v2792;

    // 0x14230fe33: shr rax, 0x2e
    rax = t13;

    // 0x14230fe3d: adc eax, 0
    rax = t14;

    // 0x14230fe40: shl rax, 0x2e
    rax = t15;

    // 0x14230fe4e: and rsi, rcx
    rsi = t16;

    // 0x14230fe51: or rsi, rax
    rsi = t17;

    // 0x14230fe54: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x14230fe8c: sub rbx, rsi
    rbx = t18;

    // 0x14230fec5: mov r11, rcx
    r11 = v3077;

    // 0x14230ff32: add rax, rdi
    rax = v3161;

    // 0x14230ff4e: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14230ff5d: mov r10, r11
    r10 = v3085;

    // 0x14230ff6a: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x14230ff72: add rdi, r10
    rdi = t19;

    // 0x14230ff7c: mov rdi, rcx
    rdi = v3140;

    // 0x14230ff89: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14230ff91: add rax, rdi
    rax = t20;

    // 0x14230ff9b: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14230ffa0: mov r11d, eax
    r11 = t21;

    // 0x14230ffa8: and r11d, ecx
    r11 = t22;

    // 0x14230ffab: lea r14d, [rax + 0x60]
    r14 = t23;

    // 0x14230ffaf: and r14d, ecx
    r14 = t24;

    // 0x14230ffb2: mov rdi, rax
    rdi = v3340;

    // 0x14230ffb5: mov r10, rax
    r10 = v3340;

    // 0x14230ffb8: shr rdi, 0x17
    rdi = t25;

    // 0x14230ffbc: mov r15d, edi
    r15 = t26;

    // 0x14230ffbf: and r15d, ecx
    r15 = t27;

    // 0x14230ffcb: mov r11d, edi
    r11 = t28;

    // 0x14230ffce: adc r11d, 0
    r11 = t29;

    // 0x14230ffd2: mov rax, r12
    rax = v2673;

    // 0x14230ffd5: mov r12d, r11d
    r12 = t29;

    // 0x14230ffd8: shl r11, 0x17
    r11 = t30;

    // 0x14230ffdc: or r14, r11
    r14 = t31;

    // 0x14230ffdf: and r12d, r8d
    r12 = t32;

    // 0x14230ffe2: mov r11, r10
    r11 = v3368;

    // 0x14230ffe5: mov rcx, r10
    rcx = v3368;

    // 0x14230ffef: shr r11, 0x2e
    r11 = t33;

    // 0x14230fff6: mov r15d, r11d
    r15 = t34;

    // 0x14230fff9: adc r15d, 0
    r15 = t35;

    // 0x142310004: mov r12, qword ptr [rax]
    r12 = v2710;

    // 0x14231000e: mov r10, qword ptr [rax + 8]
    r10 = v2048;

    // 0x142310019: mov r10, qword ptr [rax + 0x30]
    r10 = v2050;

    // 0x14231002c: mov r10, qword ptr [rax + 0xc0]
    r10 = v2390;

    // 0x14231003a: mov r10, qword ptr [rax + 0xe8]
    r10 = v2051;

    // 0x142310048: mov r10, qword ptr [rax + 0xf0]
    r10 = v2406;

    // 0x142310056: mov r10, qword ptr [rax + 0x100]
    r10 = v2055;

    // 0x142310064: mov r12, qword ptr [rax + 0x150]
    r12 = v2403;

    // 0x142310072: mov r12, qword ptr [rax + 0x158]
    r12 = v2059;

    // 0x14231009c: mov rax, qword ptr [rax + 0x170]
    rax = v2049;

    // 0x1423100ad: shl r15, 0x2e
    r15 = t36;

    // 0x1423100bb: and r14, rax
    r14 = t37;

    // 0x1423100be: or r14, r15
    r14 = t38;

    // 0x1423100c8: mov rsi, r12
    rsi = v3688;

    // 0x1423100cb: sub rsi, r14
    rsi = t39;

    // 0x1423100dc: mov r10, r13
    r10 = v2792;

    // 0x1423100df: lea esi, [rbx + r13]
    rsi = t40;

    // 0x1423100e3: and esi, r8d
    rsi = t41;

    // 0x1423100eb: setb r14b
    r14 = t42;

    // 0x1423100ef: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2827;

    // 0x1423100f3: lea ebx, [r14 + rdx]
    rbx = t43;

    // 0x1423100f7: mov r15, rbx
    r15 = v3741;

    // 0x1423100fa: shl r15, 0x17
    r15 = t44;

    // 0x1423100fe: or rsi, r15
    rsi = t45;

    // 0x14231010a: sete r15b
    r15 = t46;

    // 0x14231010e: and r15d, r14d
    r15 = t47;

    // 0x142310111: mov r13, qword ptr [rbp - 0x38]
    r13 = v2911;

    // 0x142310115: add r15d, r13d
    r15 = t48;

    // 0x142310118: shl r15, 0x2e
    r15 = t49;

    // 0x14231011c: and rsi, rax
    rsi = t50;

    // 0x14231011f: or rsi, r15
    rsi = t51;

    // 0x142310122: mov rbx, r12
    rbx = v3688;

    // 0x142310125: sub rbx, rsi
    rbx = t52;

    // 0x142310130: lea esi, [rcx + 0x70]
    rsi = t53;

    // 0x142310133: and esi, r8d
    rsi = t54;

    // 0x14231013b: setb bl
    rbx = t55;

    // 0x14231013e: add edi, ebx
    rdi = t56;

    // 0x142310140: mov r14, rdi
    r14 = v3877;

    // 0x142310143: shl r14, 0x17
    r14 = t57;

    // 0x142310147: or rsi, r14
    rsi = t58;

    // 0x142310153: sete r14b
    r14 = t59;

    // 0x142310157: and r14d, ebx
    r14 = t60;

    // 0x14231015a: add r14d, r11d
    r14 = t61;

    // 0x14231015d: shl r14, 0x2e
    r14 = t62;

    // 0x142310161: mov r8, rax
    r8 = v3672;

    // 0x142310164: and rsi, rax
    rsi = t63;

    // 0x142310167: or rsi, r14
    rsi = t64;

    // 0x14231016a: mov r11, r12
    r11 = v3688;

    // 0x14231016d: sub r11, rsi
    r11 = t65;

    // 0x142310174: mov rax, r9
    rax = v3013;

    // 0x14231017b: lea edi, [r10 + 0x11c]
    rdi = t66;

    // 0x142310188: and edi, r9d
    rdi = t67;

    // 0x14231018b: mov ecx, dword ptr [rbp - 0x18]
    rcx = t2;

    // 0x142310190: mov ebx, edx
    rbx = t68;

    // 0x142310192: adc ebx, 0
    rbx = t69;

    // 0x142310195: mov r14d, ebx
    r14 = t69;

    // 0x142310198: shl rbx, 0x17
    rbx = t70;

    // 0x14231019c: or rdi, rbx
    rdi = t71;

    // 0x14231019f: and r14d, r9d
    r14 = t72;

    // 0x1423101a2: mov r15d, dword ptr [rbp - 0x20]
    r15 = t7;

    // 0x1423101a9: mov r9, r13
    r9 = v3783;

    // 0x1423101ac: mov ebx, r9d
    rbx = t73;

    // 0x1423101af: adc ebx, 0
    rbx = t74;

    // 0x1423101b6: shl rbx, 0x2e
    rbx = t75;

    // 0x1423101ba: and rdi, r8
    rdi = t76;

    // 0x1423101bd: or rdi, rbx
    rdi = t77;

    // 0x1423101c0: mov r11, r12
    r11 = v3688;

    // 0x1423101c3: sub r11, rdi
    r11 = t78;

    // 0x1423101d2: lea esi, [r10 + 0x260]
    rsi = t79;

    // 0x1423101df: and esi, r10d
    rsi = t80;

    // 0x1423101e4: mov edi, edx
    rdi = t81;

    // 0x1423101e6: adc edi, 0
    rdi = t82;

    // 0x1423101e9: mov ebx, edi
    rbx = t82;

    // 0x1423101eb: shl rdi, 0x17
    rdi = t83;

    // 0x1423101ef: or rsi, rdi
    rsi = t84;

    // 0x1423101f2: and ebx, r10d
    rbx = t85;

    // 0x1423101fe: mov r10d, r15d
    r10 = t7;

    // 0x142310201: mov edi, r9d
    rdi = t86;

    // 0x142310204: adc edi, 0
    rdi = t87;

    // 0x142310207: shl rdi, 0x2e
    rdi = t88;

    // 0x14231020b: and rsi, r8
    rsi = t89;

    // 0x14231020e: or rsi, rdi
    rsi = t90;

    // 0x142310211: mov r13, r12
    r13 = v3688;

    // 0x142310214: mov rdi, r12
    rdi = v3688;

    // 0x142310217: sub rdi, rsi
    rdi = t91;

    // 0x14231022e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2969;

    // 0x142310248: mov rax, rdi
    rax = v4277;

    // 0x14231024f: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3243;

    // 0x142310259: mov rdi, r13
    rdi = v4294;

    // 0x14231026c: mov bl, byte ptr [rbp - 0x78]
    rbx = t92;

    // 0x14231026f: or bl, al
    rbx = t92;

    // 0x142310274: imul r11, rbx
    r11 = v4314;

    // 0x14231027b: mov rax, rcx
    rax = v4292;

    // 0x1423102a9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3528;

    // 0x1423102b3: mov rdi, rcx
    rdi = v4387;

    // 0x1423102c8: mov r11, r15
    r11 = v4424;

    // 0x1423102d2: mov r11, rcx
    r11 = v4387;

    // 0x142310311: mov r14, rax
    r14 = v4345;

    // 0x14231031a: mov rax, qword ptr [rbp - 0x48]
    rax = v3971;

    // 0x142310329: mov r14, r9
    r14 = v4546;

    // 0x14231032f: add rsi, r15
    rsi = v4496;

    // 0x142310332: sub r14, r15
    r14 = v4550;

    // 0x14231033a: movdqu xmm0, xmmword ptr [r14 + rsi]
    zmm0 = t93;

    // 0x142310340: mov r8, qword ptr [rbp - 0x80]
    r8 = v3708;

    // 0x142310344: lea esi, [r8 + 0x264]
    rsi = t94;

    // 0x142310351: and esi, r12d
    rsi = t95;

    // 0x142310354: mov edx, dword ptr [rbp - 0x18]
    rdx = t2;

    // 0x142310359: mov r14, qword ptr [rbp - 0x10]
    r14 = v2827;

    // 0x14231035d: adc r14d, 0
    r14 = t96;

    // 0x142310361: mov r15d, r14d
    r15 = t96;

    // 0x142310364: shl r14, 0x17
    r14 = t97;

    // 0x142310368: or rsi, r14
    rsi = t98;

    // 0x14231036b: and r15d, r12d
    r15 = t99;

    // 0x142310371: mov r10, qword ptr [rbp - 0x38]
    r10 = v2911;

    // 0x142310375: mov r14d, r10d
    r14 = t100;

    // 0x142310378: adc r14d, 0
    r14 = t101;

    // 0x14231037c: shl r14, 0x2e
    r14 = t102;

    // 0x14231038a: and rsi, r12
    rsi = t103;

    // 0x14231038d: or rsi, r14
    rsi = t104;

    // 0x142310390: mov r14, r9
    r14 = v4546;

    // 0x142310393: sub r14, rsi
    r14 = t105;

    // 0x1423103b7: mov r15, rdi
    r15 = v4747;

    // 0x1423103e2: mov rcx, r9
    rcx = v4546;

    // 0x1423103ec: mov rdi, rax
    rdi = v4540;

    // 0x1423103f3: lea r15d, [r8 + 0x274]
    r15 = t106;

    // 0x1423103ff: and r15d, ecx
    r15 = t107;

    // 0x142310405: mov rax, qword ptr [rbp - 0x10]
    rax = v2827;

    // 0x142310409: adc eax, 0
    rax = t108;

    // 0x14231040c: mov r8d, eax
    r8 = t108;

    // 0x14231040f: shl rax, 0x17
    rax = t109;

    // 0x142310413: or r15, rax
    r15 = t110;

    // 0x142310416: and r8d, ecx
    r8 = t111;

    // 0x14231041d: adc r10d, 0
    r10 = t112;

    // 0x142310421: shl r10, 0x2e
    r10 = t113;

    // 0x142310425: and r15, r12
    r15 = t114;

    // 0x142310428: or r15, r10
    r15 = t115;

    // 0x142310435: mov r10, qword ptr [rbp - 0x50]
    r10 = v2969;

    // 0x14231043c: mov rdx, r13
    rdx = v4294;

    // 0x14231044f: imul r8, rbx
    r8 = v4978;

    // 0x142310453: mov r12, qword ptr [rbp - 0x88]
    r12 = v3243;

    // 0x142310471: mov rdx, r13
    rdx = v4294;

    // 0x142310484: imul r8, rbx
    r8 = v5040;

    // 0x14231049b: mov rdx, r13
    rdx = v4294;

    // 0x1423104ae: imul r8, rbx
    r8 = v5089;

    // 0x1423104cc: mov rdx, r13
    rdx = v4294;

    // 0x1423104df: imul r8, rbx
    r8 = v5149;

    // 0x1423104fd: mov rdx, r13
    rdx = v4294;

    // 0x142310510: imul r8, rbx
    r8 = v5209;

    // 0x142310548: add rdx, qword ptr [rbp - 0x128]
    rdx = t116;

    // 0x14231054f: mov r8, r12
    r8 = v4990;

    // 0x142310552: sub r8, rdx
    r8 = t117;

    // 0x142310555: add rcx, r8
    rcx = t118;

    // 0x14231055c: mov rax, r9
    rax = v4546;

    // 0x14231055f: mov r8, r9
    r8 = v4546;

    // 0x142310562: sub r8, rdx
    r8 = t119;

    // 0x142310565: sub r8, rcx
    r8 = v5310;

    // 0x142310572: add r9, r8
    r9 = t120;

    // 0x142310575: add rcx, rdx
    rcx = v5276;

    // 0x142310578: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4277;

    // 0x142310580: add rcx, r9
    rcx = v5336;

    // 0x14231058a: mov rdx, rax
    rdx = v5306;

    // 0x14231058d: sub rdx, r15
    rdx = t121;

    // 0x142310598: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3077;

    // 0x1423105ee: mov rcx, r12
    rcx = v4990;

    // 0x1423105f1: mov r14, qword ptr [rbp - 0x118]
    r14 = v3541;

    // 0x142310622: mov rdx, rax
    rdx = v5555;

    // 0x142310628: sub rdx, r8
    rdx = v5565;

    // 0x14231063b: add rsi, r8
    rsi = v5591;

    // 0x14231063e: mov r8, rbx
    r8 = v5344;

    // 0x142310645: add rsi, r9
    rsi = v5599;

    // 0x142310683: sub rax, rcx
    rax = v5680;

    // 0x142310696: mov rbx, r14
    rbx = v5506;

    // 0x142310699: add r9, rcx
    r9 = v5706;

    // 0x1423106a0: mov rsi, r8
    rsi = v5607;

    // 0x1423106a3: add r9, rdx
    r9 = v5716;

    // 0x1423106ad: mov r9, qword ptr [rbp - 0x28]
    r9 = v3140;

    // 0x1423106d1: mov rax, r8
    rax = v5778;

    // 0x1423106e8: sub rcx, rax
    rcx = v5801;

    // 0x14231071c: mov r13, rsi
    r13 = v5728;

    // 0x142310739: sub r8, rax
    r8 = v5778;

    // 0x14231073f: add r14, rax
    r14 = v5915;

    // 0x142310742: sub r8, rdx
    r8 = v5907;

    // 0x142310745: add r14, rdx
    r14 = v5923;

    // 0x14231074c: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3567;

    // 0x142310753: mov rcx, rsi
    rcx = v5951;

    // 0x142310764: mov rax, rcx
    rax = v5955;

    // 0x14231076a: mov r9, rax
    r9 = v5966;

    // 0x14231076d: add r14, r8
    r14 = v5939;

    // 0x1423107a8: add rax, r9
    rax = v5971;

    // 0x1423107b8: mov r14, rax
    r14 = v6029;

    // 0x1423107be: add r14, r14
    r14 = v6049;

    // 0x1423107c1: lea r10, [rax + r8]
    r10 = v6045;

    // 0x1423107c5: mov r9, r10
    r9 = v6064;

    // 0x1423107c8: sub r10, r14
    r10 = v6064;

    // 0x1423107cb: mov r14, rax
    r14 = v6029;

    // 0x142310814: mov rax, rdx
    rax = v6192;

    // 0x142310842: add rax, rdx
    rax = v6240;

    // 0x142310856: mov r10, qword ptr [rbp - 0x58]
    r10 = v3528;

    // 0x14231085a: mov rdx, r10
    rdx = v6273;

    // 0x142310864: mov rcx, rdx
    rcx = v6284;

    // 0x14231086b: mov r8, rdx
    r8 = v6284;

    // 0x142310878: mov r12, r8
    r12 = v6313;

    // 0x142310885: mov r9, r10
    r9 = v6273;

    // 0x14231088f: mov rcx, r9
    rcx = v6333;

    // 0x142310896: mov rdx, r9
    rdx = v6333;

    // 0x1423108b5: mov r8, r10
    r8 = v6273;

    // 0x1423108bf: mov rcx, r8
    rcx = v6388;

    // 0x1423108c6: mov r14, r8
    r14 = v6388;

    // 0x1423108f1: mov r8, r10
    r8 = v6273;

    // 0x1423108fb: mov rcx, r8
    rcx = v6455;

    // 0x142310902: mov r14, r8
    r14 = v6455;

    // 0x142310940: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4816;

    // 0x142310944: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4844;

    // 0x142310948: mov esi, dword ptr [rsi + rcx]
    rsi = t122;

    // 0x142310959: mov r14, r10
    r14 = v6273;

    // 0x142310963: mov rcx, r14
    rcx = v6573;

    // 0x14231096a: mov r12, r14
    r12 = v6573;

    // 0x142310974: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5379;

    // 0x14231099f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5000;

    // 0x1423109a3: mov rcx, qword ptr [rcx + rsi]
    rcx = v4366;

    // 0x1423109b8: mov rcx, qword ptr [rcx + r11]
    rcx = v4366;

    // 0x1423109bf: mov r9, rdx
    r9 = v6667;

    // 0x1423109cc: mov rdi, rcx
    rdi = v6665;

    // 0x1423109cf: mov r10, rcx
    r10 = v6665;

    // 0x1423109d9: mov rcx, rdi
    rcx = v6684;

    // 0x1423109e0: mov rdx, rdi
    rdx = v6684;

    // 0x142310a05: mov rdi, r10
    rdi = v6675;

    // 0x142310a08: mov r11, r10
    r11 = v6675;

    // 0x142310a12: mov rcx, rdi
    rcx = v6755;

    // 0x142310a19: mov r8, rdi
    r8 = v6755;

    // 0x142310a2e: mov r12, qword ptr [rbp - 0x50]
    r12 = v2969;

    // 0x142310a35: mov r10, qword ptr [rbp - 0x48]
    r10 = v3971;

    // 0x142310a4d: sub rsi, rax
    rsi = v6823;

    // 0x142310a70: mov rbx, rcx
    rbx = v6871;

    // 0x142310a81: mov r8, r11
    r8 = v6746;

    // 0x142310a8b: mov rcx, r8
    rcx = v6897;

    // 0x142310a92: mov r9, r8
    r9 = v6897;

    // 0x142310acc: mov r8, r11
    r8 = v6746;

    // 0x142310add: mov rcx, r8
    rcx = v6992;

    // 0x142310ae4: mov r9, r8
    r9 = v6992;

    // 0x142310b2a: mov r8, r11
    r8 = v6746;

    // 0x142310b34: mov rcx, r8
    rcx = v7102;

    // 0x142310b3b: mov r9, r8
    r9 = v7102;

    // 0x142310b56: add rsi, rax
    rsi = v6795;

    // 0x142310b59: mov rax, r9
    rax = v7142;

    // 0x142310b5c: sub rax, rsi
    rax = v7168;

    // 0x142310b72: mov r9, rax
    r9 = v7190;

    // 0x142310b83: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3567;

    // 0x142310b8a: mov rdi, r8
    rdi = v7212;

    // 0x142310b8d: xor rdi, rdx
    rdi = v7210;

    // 0x142310b94: mov rcx, rdi
    rcx = v7223;

    // 0x142310b9b: mov rax, rdi
    rax = v7223;

    // 0x142310ba9: add r15, rsi
    r15 = v7160;

    // 0x142310bbd: mov rsi, r8
    rsi = v7212;

    // 0x142310bc0: xor rsi, rdx
    rsi = v7275;

    // 0x142310bc7: mov rcx, rsi
    rcx = v7286;

    // 0x142310bce: mov rdi, rsi
    rdi = v7286;

    // 0x142310be2: mov r11, r13
    r11 = v5875;

    // 0x142310bf2: sub rdx, r15
    rdx = v7337;

    // 0x142310c00: mov r10, rdx
    r10 = v7360;

    // 0x142310c21: mov rsi, r8
    rsi = v7212;

    // 0x142310c24: xor rsi, rdx
    rsi = v7387;

    // 0x142310c2b: mov rcx, rsi
    rcx = v7398;

    // 0x142310c32: mov rdi, rsi
    rdi = v7398;

    // 0x142310c61: mov rsi, r8
    rsi = v7212;

    // 0x142310c64: xor rsi, rdx
    rsi = v7459;

    // 0x142310c6b: mov rcx, rsi
    rcx = v7470;

    // 0x142310c72: mov rdi, rsi
    rdi = v7470;

    // 0x142310ca5: mov rsi, r8
    rsi = v7212;

    // 0x142310ca8: xor rsi, rdx
    rsi = v7533;

    // 0x142310caf: mov rcx, rsi
    rcx = v7544;

    // 0x142310cb6: mov rdi, rsi
    rdi = v7544;

    // 0x142310cd1: mov rax, rdi
    rax = v7584;

    // 0x142310cd4: sub rax, r15
    rax = v7602;

    // 0x142310cd7: mov rdi, r10
    rdi = v7364;

    // 0x142310ce1: sub rax, r10
    rax = v7604;

    // 0x142310cee: mov r8, qword ptr [rbp - 0x110]
    r8 = v3645;

    // 0x142310cf5: mov rsi, r8
    rsi = v7635;

    // 0x142310cf8: xor rsi, rdx
    rsi = t123;

    // 0x142310cfb: imul rsi, rdx
    rsi = t124;

    // 0x142310cff: mov rcx, rsi
    rcx = v7646;

    // 0x142310d02: shr rcx, 0x3c
    rcx = t125;

    // 0x142310d06: mov r13, rsi
    r13 = v7646;

    // 0x142310d09: shr r13, 0x20
    r13 = t126;

    // 0x142310d0d: shr r13, cl
    r13 = t127;

    // 0x142310d1d: xor r13, rsi
    r13 = t128;

    // 0x142310d20: imul r13, rdx
    r13 = t129;

    // 0x142310d2e: mov rdx, r8
    rdx = v7635;

    // 0x142310d31: mov rbx, r8
    rbx = v7635;

    // 0x142310d34: xor rdx, rax
    rdx = t130;

    // 0x142310d37: imul rdx, rax
    rdx = t131;

    // 0x142310d3b: mov rcx, rdx
    rcx = v7709;

    // 0x142310d3e: shr rcx, 0x3c
    rcx = t132;

    // 0x142310d42: mov r10, rdx
    r10 = v7709;

    // 0x142310d45: shr r10, 0x20
    r10 = t133;

    // 0x142310d49: shr r10, cl
    r10 = t134;

    // 0x142310d4c: xor r10, rdx
    r10 = t135;

    // 0x142310d4f: imul r10, rax
    r10 = t136;

    // 0x142310d70: mov r8, qword ptr [rbp - 0xf8]
    r8 = v5894;

    // 0x142310d7e: add rsi, r15
    rsi = v7256;

    // 0x142310d8b: sub r9, rsi
    r9 = v7810;

    // 0x142310d99: xor r10, r13
    r10 = t137;

    // 0x142310da9: sete dil
    rdi = t138;

    // 0x142310dbb: mov r10, rbx
    r10 = v7700;

    // 0x142310dbe: xor r10, rax
    r10 = t139;

    // 0x142310dc1: imul r10, rax
    r10 = t140;

    // 0x142310dc5: mov rcx, r10
    rcx = v7871;

    // 0x142310dc8: shr rcx, 0x3c
    rcx = t141;

    // 0x142310dcc: mov r11, r10
    r11 = v7871;

    // 0x142310dcf: shr r11, 0x20
    r11 = t142;

    // 0x142310dd3: shr r11, cl
    r11 = t143;

    // 0x142310dd6: xor r11, r10
    r11 = t144;

    // 0x142310dd9: imul r11, rax
    r11 = t145;

    // 0x142310ddd: xor r11, r13
    r11 = t146;

    // 0x142310def: sete cl
    rcx = t147;

    // 0x142310df2: mov rax, rcx
    rax = v7935;

    // 0x142310e03: mov r10, rbx
    r10 = v7700;

    // 0x142310e06: mov r12, rbx
    r12 = v7700;

    // 0x142310e09: xor r10, rdx
    r10 = t148;

    // 0x142310e0c: imul r10, rdx
    r10 = t149;

    // 0x142310e10: mov rcx, r10
    rcx = v7963;

    // 0x142310e13: shr rcx, 0x3c
    rcx = t150;

    // 0x142310e17: mov r11, r10
    r11 = v7963;

    // 0x142310e1a: shr r11, 0x20
    r11 = t151;

    // 0x142310e1e: shr r11, cl
    r11 = t152;

    // 0x142310e21: xor r11, r10
    r11 = t153;

    // 0x142310e24: imul r11, rdx
    r11 = t154;

    // 0x142310e28: mov edx, edi
    rdx = t155;

    // 0x142310e2a: and dl, al
    rdx = t156;

    // 0x142310e2c: and dl, r8b
    rdx = t157;

    // 0x142310e2f: xor r11, r13
    r11 = t158;

    // 0x142310e4b: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5109;

    // 0x142310e52: mov rax, qword ptr [rcx + r8]
    rax = v4366;

    // 0x142310e67: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5169;

    // 0x142310e6e: mov rax, qword ptr [rcx + r8]
    rax = v4366;

    // 0x142310e83: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5229;

    // 0x142310e8a: mov rax, qword ptr [rcx + r8]
    rax = v4366;

    // 0x142310e9f: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5350;

    // 0x142310ec4: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5429;

    // 0x142310ec8: mov r10, qword ptr [rbp - 0x30]
    r10 = v5404;

    // 0x142310ed1: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5852;

    // 0x142310ed5: mov r10, qword ptr [rbp - 0x28]
    r10 = v5827;

    // 0x142310edd: sete bl
    rbx = t159;

    // 0x142310eea: mov rax, r12
    rax = v7954;

    // 0x142310eed: xor rax, r11
    rax = t160;

    // 0x142310ef0: imul rax, r11
    rax = t161;

    // 0x142310ef4: mov rcx, rax
    rcx = v8169;

    // 0x142310ef7: shr rcx, 0x3c
    rcx = t162;

    // 0x142310efb: mov r12, rax
    r12 = v8169;

    // 0x142310efe: shr r12, 0x20
    r12 = t163;

    // 0x142310f02: shr r12, cl
    r12 = t164;

    // 0x142310f0f: mov r10, qword ptr [rbp - 0x98]
    r10 = v5613;

    // 0x142310f1a: xor r12, rax
    r12 = t165;

    // 0x142310f1d: imul r12, r11
    r12 = t166;

    // 0x142310f21: xor r12, r13
    r12 = t167;

    // 0x142310f2b: sub r12, r15
    r12 = v8215;

    // 0x142310f2e: sub r12, qword ptr [rbp - 0x90]
    r12 = v8233;

    // 0x142310f35: sub r12, r14
    r12 = v8241;

    // 0x142310f38: sub r12, r9
    r12 = v8249;

    // 0x142310f45: add rdi, r12
    rdi = t168;

    // 0x142310f48: add rsi, qword ptr [rbp - 0x140]
    rsi = v3489;

    // 0x142310f4f: add rsi, r9
    rsi = v8275;

    // 0x142310f68: mov r10, rax
    r10 = v8303;

    // 0x142310f72: add rcx, rdi
    rcx = v8293;

    // 0x142310f79: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2969;

    // 0x142310f85: mov rdx, r8
    rdx = v8202;

    // 0x142310f95: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3502;

    // 0x142310f9c: imul rax, rsi
    rax = t169;

    // 0x142310fa0: sub rax, rdx
    rax = v8378;

    // 0x142310fa3: mov r9, qword ptr [rbp - 0x60]
    r9 = v7190;

    // 0x142310fa7: mov rcx, r9
    rcx = v8390;

    // 0x142310faa: mov r11, qword ptr [rbp - 0x160]
    r11 = v6805;

    // 0x142310fb1: or rcx, r11
    rcx = v8394;

    // 0x142310fb8: mov r14, rcx
    r14 = v8396;

    // 0x142310fbf: add rax, rdx
    rax = v8367;

    // 0x142310fd6: mov r15, rdi
    r15 = v8346;

    // 0x142310fd9: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3243;

    // 0x142310fe0: sub rcx, rax
    rcx = v8450;

    // 0x142310ff3: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7347;

    // 0x142310ffb: mov rcx, rsi
    rcx = v8376;

    // 0x142310ffe: sub rcx, rax
    rcx = v8484;

    // 0x142311001: sub rcx, r12
    rcx = v8486;

    // 0x142311004: add r12, rax
    r12 = v8420;

    // 0x142311007: mov rax, r10
    rax = v8314;

    // 0x14231100a: or rax, qword ptr [rbp - 0x68]
    rax = v7820;

    // 0x14231100e: mov r10, rax
    r10 = v8512;

    // 0x142311011: mov rsi, rax
    rsi = v8512;

    // 0x14231101b: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v7767;

    // 0x142311022: or r10, rdx
    r10 = v8534;

    // 0x142311029: mov r13, r10
    r13 = v8536;

    // 0x142311033: add r12, rcx
    r12 = v8543;

    // 0x142311050: xor rax, qword ptr [rbp - 0x120]
    rax = t170;

    // 0x142311057: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3515;

    // 0x14231105e: sub rcx, rax
    rcx = t171;

    // 0x142311061: mov r10, r11
    r10 = v8394;

    // 0x142311064: or r10, rdi
    r10 = v8478;

    // 0x142311067: or r10, rdx
    r10 = v8534;

    // 0x14231106a: or r10, rsi
    r10 = v8521;

    // 0x14231106d: or r10, r9
    r10 = v8390;

    // 0x14231107b: add rcx, rax
    rcx = v8587;

    // 0x142311085: mov rcx, qword ptr [rbp - 0x148]
    rcx = v8082;

    // 0x14231108c: sub rcx, rax
    rcx = t172;

    // 0x142311093: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3528;

    // 0x142311097: sub rdx, rax
    rdx = t173;

    // 0x14231109a: add rax, rcx
    rax = v8587;

    // 0x14231109d: sub rdx, rcx
    rdx = v8684;

    // 0x1423110a0: mov rcx, r13
    rcx = v8547;

    // 0x1423110a3: or rcx, rdi
    rcx = v8478;

    // 0x1423110aa: add rdx, rax
    rdx = v8692;

    // 0x1423110b1: mov rdx, qword ptr [rbp - 0x168]
    rdx = v7062;

    // 0x1423110c4: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3368;

    // 0x1423110cb: sub rdi, r8
    rdi = v8753;

    // 0x1423110e7: or rdx, rcx
    rdx = v8795;

    // 0x1423110f1: mov rax, qword ptr [rbp - 0x80]
    rax = v3708;

    // 0x1423110f5: mov rcx, qword ptr [rbp - 0x150]
    rcx = v8065;

    // 0x1423110fc: sub rax, rcx
    rax = t174;

    // 0x1423110ff: imul rax, rdx
    rax = v8819;

    // 0x142311103: add rax, rcx
    rax = t175;

    // 0x14231110a: pshufd xmm1, xmm0, 0xee
    zmm1 = t176;

    // 0x14231110f: mov rax, rdi
    rax = v8755;

    // 0x142311112: imul rax, rdx
    rax = v8853;

    // 0x142311116: add rax, r8
    rax = v8855;

    // 0x142311120: movq rax, xmm0
    rax = t177;

    // 0x142311129: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3161;

    // 0x142311130: add r14, rax
    r14 = v8878;

    // 0x142311133: movq rax, xmm1
    rax = t178;

    // 0x14231113f: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v3182;

    // 0x142311146: adc rdx, rax
    rdx = t179;

    // 0x142311158: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6871;

    // 0x14231116d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4277;

    // 0x142311173: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5894;

    // 0x142311185: and bl, byte ptr [rbp - 3]
    rbx = t180;

    // 0x14231118e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7935;

    // 0x14231119a: mov r11, rdx
    r11 = v8916;

    // 0x1423111a9: mov rax, qword ptr [rbp - 0x1e8]
    rax = v3203;

    // 0x1423111b0: sub rax, r14
    rax = v9074;

    // 0x1423111b3: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v3224;

    // 0x1423111ba: sbb rcx, r11
    rcx = v9084;

    // 0x1423111c4: or rdx, rcx
    rdx = v9094;

    // 0x1423111c7: add r14, qword ptr [rbp - 0x108]
    r14 = v5457;

    // 0x1423111d5: add r14, rax
    r14 = v9098;

    // 0x1423111e5: mov rbx, r8
    rbx = v8202;

    // 0x1423111f0: mov r10, r8
    r10 = v8202;

    // 0x142311211: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v5730;

    // 0x14231122d: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v5973;

    // 0x142311234: mov rsi, qword ptr [rbp - 0x198]
    rsi = v6252;

    // 0x142311257: or rax, rsi
    rax = v9257;

    // 0x14231128d: mov r9, qword ptr [rbp - 0x1f0]
    r9 = v3410;

    // 0x142311294: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8327;

    // 0x14231129f: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v8649;

    // 0x1423112aa: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8721;

    // 0x1423112b2: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v8859;

    // 0x1423112bd: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8831;

    // 0x1423112d6: seta cl
    rcx = t181;

    // 0x1423112f9: or rax, rbx
    rax = v9526;

    // 0x1423112fc: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v3554;

    // 0x142311303: sub rcx, rax
    rcx = v9540;

    // 0x142311306: mov r10, qword ptr [rbp - 0x158]
    r10 = v8627;

    // 0x142311311: add rcx, rax
    rcx = v9533;

    // 0x142311325: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3567;

    // 0x142311330: mov r8, qword ptr [rbp - 0xa8]
    r8 = v8099;

    // 0x142311337: sub rax, r8
    rax = v9579;

    // 0x14231133a: mov r11, qword ptr [rbp - 0x28]
    r11 = v8396;

    // 0x142311342: add rax, r8
    rax = v9583;

    // 0x142311345: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v6192;

    // 0x14231134c: sub rdx, rax
    rdx = v9607;

    // 0x14231134f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7347;

    // 0x142311357: sub rcx, rax
    rcx = v9577;

    // 0x14231135a: add rax, rdx
    rax = v9619;

    // 0x14231135d: sub rcx, rdx
    rcx = v9623;

    // 0x142311360: mov rdi, qword ptr [rbp - 0x90]
    rdi = v8536;

    // 0x14231136b: add rcx, rax
    rcx = v9631;

    // 0x142311375: mov rcx, qword ptr [rbp - 0x200]
    rcx = v3258;

    // 0x14231137c: add rcx, r8
    rcx = v9672;

    // 0x142311383: mov rax, qword ptr [rbp - 0x130]
    rax = v3057;

    // 0x14231138a: add rax, rcx
    rax = v9686;

    // 0x14231138d: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8430;

    // 0x1423113a8: mov rdx, qword ptr [rbp - 0x208]
    rdx = v3279;

    // 0x1423113af: sub rdx, rax
    rdx = v9720;

    // 0x1423113b2: sub rdx, rcx
    rdx = v9722;

    // 0x1423113b5: add rcx, qword ptr [rbp - 0x38]
    rcx = v5429;

    // 0x1423113b9: add rcx, rax
    rcx = v9738;

    // 0x1423113c0: mov r13, rdi
    r13 = v9647;

    // 0x1423113c3: add rcx, rdx
    rcx = v9746;

    // 0x1423113d7: mov r15, qword ptr [rbp - 0x50]
    r15 = v2969;

    // 0x1423113de: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3580;

    // 0x1423113e5: sub rdx, rax
    rdx = t182;

    // 0x1423113f2: add rcx, rdx
    rcx = t183;

    // 0x142311406: add rdx, rcx
    rdx = v9816;

    // 0x142311410: mov r8, qword ptr [rbp - 0x218]
    r8 = v3300;

    // 0x14231142f: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3120;

    // 0x142311436: add rdx, r8
    rdx = v9866;

    // 0x142311439: mov rax, rcx
    rax = v9859;

    // 0x142311450: mov rax, qword ptr [rbp - 0x230]
    rax = v3321;

    // 0x142311457: sub rax, rdx
    rax = v9900;

    // 0x14231145a: sub rax, r8
    rax = v9902;

    // 0x14231145d: add r8, qword ptr [rbp - 0x70]
    r8 = v5852;

    // 0x142311461: add r8, rdx
    r8 = v9918;

    // 0x142311468: add r8, rax
    r8 = v9926;

    // 0x14231146b: mov r14, qword ptr [rbp - 0x128]
    r14 = v3593;

    // 0x142311472: mov rax, qword ptr [rbp - 0x1a0]
    rax = v6650;

    // 0x142311479: sub r14, rax
    r14 = t184;

    // 0x14231147c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8797;

    // 0x142311483: imul r14, rdx
    r14 = v9950;

    // 0x142311487: add r14, rax
    r14 = t185;

    // 0x14231148a: mov r10, qword ptr [rbp - 0x210]
    r10 = v3606;

    // 0x142311491: mov rax, qword ptr [rbp - 0x170]
    rax = v8048;

    // 0x142311498: sub r10, rax
    r10 = t186;

    // 0x14231149b: imul r10, rdx
    r10 = v9976;

    // 0x14231149f: add r10, rax
    r10 = t187;

    // 0x1423114ac: mov rax, qword ptr [rbp - 0x220]
    rax = v3632;

    // 0x1423114c1: mov r11, rax
    r11 = v9998;

    // 0x1423114c7: add rdx, rdi
    rdx = v10000;

    // 0x1423114ca: mov rbx, qword ptr [rbp - 0x228]
    rbx = v3619;

    // 0x1423114d5: add rsi, rdx
    rsi = v10013;

    // 0x1423114d8: mov rdi, qword ptr [rbp - 0x78]
    rdi = v8878;

    // 0x1423114dc: sub rax, rdi
    rax = t188;

    // 0x1423114df: mov r12, qword ptr [rbp - 0xc8]
    r12 = v8901;

    // 0x1423114e6: sbb rsi, r12
    rsi = t189;

    // 0x1423114f0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8951;

    // 0x1423114fc: mov rdx, rax
    rdx = v10072;

    // 0x1423114ff: add rdx, rdi
    rdx = v10035;

    // 0x142311502: mov r8, rdi
    r8 = v10035;

    // 0x142311505: mov rdi, rsi
    rdi = v10068;

    // 0x142311508: adc rdi, r12
    rdi = t190;

    // 0x142311512: sub r11, r8
    r11 = t191;

    // 0x142311515: sbb rbx, r12
    rbx = t192;

    // 0x142311518: sub r11, rax
    r11 = v10109;

    // 0x14231151b: mov rax, rbx
    rax = v10117;

    // 0x14231151e: sbb rax, rsi
    rax = t193;

    // 0x142311521: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9035;

    // 0x14231152d: add r11, rdx
    r11 = v10078;

    // 0x142311530: adc rax, rdi
    rax = t194;

    // 0x14231154f: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3645;

    // 0x142311556: mov rdi, qword ptr [rbp - 0x48]
    rdi = v9211;

    // 0x14231155a: sub rsi, rdi
    rsi = v10210;

    // 0x14231155d: mov r10, qword ptr [rbp - 0x28]
    r10 = v8396;

    // 0x142311561: mov rax, r10
    rax = v10222;

    // 0x142311568: sub rcx, rdi
    rcx = v10202;

    // 0x14231156b: sub rcx, rax
    rcx = v10230;

    // 0x14231157b: sub rsi, rax
    rsi = v10214;

    // 0x14231157e: add rax, rdi
    rax = v10212;

    // 0x142311581: mov r12, qword ptr [rbp - 0x18]
    r12 = v7347;

    // 0x142311589: add rax, rdx
    rax = v10274;

    // 0x14231158c: sub rsi, rdx
    rsi = v10256;

    // 0x142311593: add rsi, rax
    rsi = v10278;

    // 0x14231159d: mov r8, qword ptr [rbp - 0x140]
    r8 = v3489;

    // 0x1423115a4: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v6511;

    // 0x1423115c3: mov r14, r10
    r14 = v10222;

    // 0x1423115c6: add rdx, rax
    rdx = v10319;

    // 0x1423115c9: mov rsi, qword ptr [rbp - 0x188]
    rsi = v7584;

    // 0x1423115e0: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v7767;

    // 0x1423115fb: sub rsi, rdx
    rsi = v10390;

    // 0x1423115fe: sub rsi, rax
    rsi = v10398;

    // 0x14231160e: add rax, rcx
    rax = v10321;

    // 0x142311611: add rax, rdx
    rax = v10424;

    // 0x142311621: mov r11, qword ptr [rbp - 0xc0]
    r11 = v8512;

    // 0x14231162c: add rcx, rdi
    rcx = v10442;

    // 0x142311643: mov rdx, r8
    rdx = v10317;

    // 0x142311646: mov r10, qword ptr [rbp - 0x118]
    r10 = v3541;

    // 0x142311672: sub rdx, rsi
    rdx = v10506;

    // 0x142311682: add rdi, qword ptr [rbp - 0xb8]
    rdi = t195;

    // 0x142311691: add rsi, rax
    rsi = v10477;

    // 0x1423116a1: add rax, rdi
    rax = v10568;

    // 0x1423116c1: add rcx, rax
    rcx = v10498;

    // 0x1423116d5: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v6713;

    // 0x1423116f8: add rcx, rdx
    rcx = v10642;

    // 0x1423116ff: sub rdx, rcx
    rdx = v10638;

    // 0x14231170c: add rsi, rdx
    rsi = v10664;

    // 0x142311713: sub rdx, rsi
    rdx = v10656;

    // 0x142311720: add rdi, rdx
    rdi = v10686;

    // 0x142311727: sub rdx, rdi
    rdx = v10678;

    // 0x142311734: add r8, rdx
    r8 = v10708;

    // 0x14231173b: add rax, r10
    rax = v10486;

    // 0x14231173e: add rax, rcx
    rax = v10722;

    // 0x142311741: add rax, rsi
    rax = v10730;

    // 0x142311744: add rax, rdi
    rax = v10738;

    // 0x142311747: add rax, r8
    rax = v10746;

    // 0x14231175b: mov r12, r9
    r12 = v9374;

    // 0x142311765: pop rbp
    rbp = v2057;

    // 0x1403d2d92: mov rsp, r12
    rsp = v10780;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8560;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9400;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9413;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9426;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9439;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9556;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9653;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9760;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9824;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9938;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9964;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9988;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t196;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10298;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10814;

    // 0x14014ff7b: mov rax, rcx
    rax = v10808;

    // 0x14014ff88: mov r10, rsi
    r10 = v10943;

    // 0x14014ff8b: imul r10, r8
    r10 = t197;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10951;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t198;

    // 0x14014ff96: mov rcx, r10
    rcx = v10951;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t199;

    // 0x14014ff9d: shr rbx, cl
    rbx = t200;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10865;

    // 0x14014ffa3: xor rbx, r10
    rbx = t201;

    // 0x14014ffa6: imul rbx, r8
    rbx = t202;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t203;

    // 0x14014ffb1: or rax, r9
    rax = v10838;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t204;

    // 0x14014ffc9: neg rcx
    rcx = t205;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t206;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t207;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t208;

    // 0x14014fff8: imul rdx, rbx
    rdx = t209;

    // 0x140150003: sub r9, rdx
    r9 = t210;

    // 0x140150006: mov rdx, rax
    rdx = v11007;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t211;
    *(uint8_t*)0x7fff001fee4e = t212;
    *(uint8_t*)0x7fff001fee4d = t213;
    *(uint8_t*)0x7fff001fee4c = t214;
    *(uint8_t*)0x7fff001fee4b = t215;
    *(uint8_t*)0x7fff001fee4a = t216;
    *(uint8_t*)0x7fff001fee49 = t217;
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
    *(uint8_t*)0x7fff001fee77 = t218;
    *(uint8_t*)0x7fff001fee76 = t219;
    *(uint8_t*)0x7fff001fee75 = t220;
    *(uint8_t*)0x7fff001fee74 = t221;
    *(uint8_t*)0x7fff001fee73 = t222;
    *(uint8_t*)0x7fff001fee72 = t223;
    *(uint8_t*)0x7fff001fee71 = t224;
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
    *(uint8_t*)0x7fff001fee97 = t225;
    *(uint8_t*)0x7fff001fee96 = t226;
    *(uint8_t*)0x7fff001fee95 = t227;
    *(uint8_t*)0x7fff001fee94 = t228;
    *(uint8_t*)0x7fff001fee93 = t229;
    *(uint8_t*)0x7fff001fee92 = t230;
    *(uint8_t*)0x7fff001fee91 = t231;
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
    *(uint8_t*)0x7fff001feecf = t232;
    *(uint8_t*)0x7fff001feece = t233;
    *(uint8_t*)0x7fff001feecd = t234;
    *(uint8_t*)0x7fff001feecc = t235;
    *(uint8_t*)0x7fff001feecb = t236;
    *(uint8_t*)0x7fff001feeca = t237;
    *(uint8_t*)0x7fff001feec9 = t238;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t239;
    *(uint8_t*)0x7fff001fee26 = t240;
    *(uint8_t*)0x7fff001fee25 = t241;
    *(uint8_t*)0x7fff001fee24 = t242;
    *(uint8_t*)0x7fff001fee23 = t243;
    *(uint8_t*)0x7fff001fee22 = t244;
    *(uint8_t*)0x7fff001fee21 = t245;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t246;
    *(uint8_t*)0x7fff001fef2e = t247;
    *(uint8_t*)0x7fff001fef2d = t248;
    *(uint8_t*)0x7fff001fef2c = t249;
    *(uint8_t*)0x7fff001fef2b = t250;
    *(uint8_t*)0x7fff001fef2a = t251;
    *(uint8_t*)0x7fff001fef29 = t252;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t253;
    *(uint8_t*)0x7fff001fef3e = t254;
    *(uint8_t*)0x7fff001fef3d = t255;
    *(uint8_t*)0x7fff001fef3c = t256;
    *(uint8_t*)0x7fff001fef3b = t257;
    *(uint8_t*)0x7fff001fef3a = t258;
    *(uint8_t*)0x7fff001fef39 = t259;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t260;
    *(uint8_t*)0x7fff001fef46 = t261;
    *(uint8_t*)0x7fff001fef45 = t262;
    *(uint8_t*)0x7fff001fef44 = t263;
    *(uint8_t*)0x7fff001fef43 = t264;
    *(uint8_t*)0x7fff001fef42 = t265;
    *(uint8_t*)0x7fff001fef41 = t266;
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
    *(uint8_t*)0x7fff001fef67 = t267;
    *(uint8_t*)0x7fff001fef66 = t268;
    *(uint8_t*)0x7fff001fef65 = t269;
    *(uint8_t*)0x7fff001fef64 = t270;
    *(uint8_t*)0x7fff001fef63 = t271;
    *(uint8_t*)0x7fff001fef62 = t272;
    *(uint8_t*)0x7fff001fef61 = t273;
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
    *(uint8_t*)0x7fff001fef97 = t274;
    *(uint8_t*)0x7fff001fef96 = t275;
    *(uint8_t*)0x7fff001fef95 = t276;
    *(uint8_t*)0x7fff001fef94 = t277;
    *(uint8_t*)0x7fff001fef93 = t278;
    *(uint8_t*)0x7fff001fef92 = t279;
    *(uint8_t*)0x7fff001fef91 = t280;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t281;
    *(uint8_t*)0x7fff001fef9e = t282;
    *(uint8_t*)0x7fff001fef9d = t283;
    *(uint8_t*)0x7fff001fef9c = t284;
    *(uint8_t*)0x7fff001fef9b = t285;
    *(uint8_t*)0x7fff001fef9a = t286;
    *(uint8_t*)0x7fff001fef99 = t287;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t288;
    *(uint8_t*)0x7fff001fefb6 = t289;
    *(uint8_t*)0x7fff001fefb5 = t290;
    *(uint8_t*)0x7fff001fefb4 = t291;
    *(uint8_t*)0x7fff001fefb3 = t292;
    *(uint8_t*)0x7fff001fefb2 = t293;
    *(uint8_t*)0x7fff001fefb1 = t294;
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

    // 0x140442feb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421ed76c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421ed77d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14230fde1: push rbp
    *(uint8_t*)0x7fff001fee37 = t267;
    *(uint8_t*)0x7fff001fee36 = t268;
    *(uint8_t*)0x7fff001fee35 = t269;
    *(uint8_t*)0x7fff001fee34 = t270;
    *(uint8_t*)0x7fff001fee33 = t271;
    *(uint8_t*)0x7fff001fee32 = t272;
    *(uint8_t*)0x7fff001fee31 = t273;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14230fdf9: mov ecx, r13d
    *(bytes<0>*)<sym> = t295;

    // 0x14230fdfc: and ecx, edi
    *(bytes<0>*)<sym> = t296;

    // 0x14230fdfe: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fee1b = t297;
    *(uint8_t*)0x7fff001fee1a = t298;
    *(uint8_t*)0x7fff001fee19 = t299;
    *(uint32_t*)0x7fff001fee18 = v2799;

    // 0x14230fe01: lea esi, [r13 + 0x108]
    *(bytes<0>*)<sym> = t300;

    // 0x14230fe08: and esi, edi
    *(bytes<0>*)<sym> = t301;

    // 0x14230fe11: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t302;
    *(uint8_t*)0x7fff001fee26 = t303;
    *(uint8_t*)0x7fff001fee25 = t304;
    *(uint8_t*)0x7fff001fee24 = t305;
    *(uint8_t*)0x7fff001fee23 = t306;
    *(uint8_t*)0x7fff001fee22 = t307;
    *(uint8_t*)0x7fff001fee21 = t308;
    *(uint64_t*)0x7fff001fee20 = v2827;

    // 0x14230fe15: mov eax, edx
    *(bytes<0>*)<sym> = t309;

    // 0x14230fe17: and eax, edi
    *(bytes<0>*)<sym> = t310;

    // 0x14230fe1b: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = t311;
    *(uint8_t*)0x7fff001fee12 = t312;
    *(uint8_t*)0x7fff001fee11 = t313;
    *(uint32_t*)0x7fff001fee10 = v2848;

    // 0x14230fe1e: cmp esi, ecx
    *(bytes<0>*)<sym> = t314;

    // 0x14230fe20: mov eax, edx
    *(bytes<0>*)<sym> = t309;

    // 0x14230fe22: adc eax, 0
    *(bytes<0>*)<sym> = t315;

    // 0x14230fe27: and ecx, edi
    *(bytes<0>*)<sym> = t316;

    // 0x14230fe37: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t317;
    *(uint8_t*)0x7fff001fedfe = t318;
    *(uint8_t*)0x7fff001fedfd = t319;
    *(uint8_t*)0x7fff001fedfc = t320;
    *(uint8_t*)0x7fff001fedfb = t321;
    *(uint8_t*)0x7fff001fedfa = t322;
    *(uint8_t*)0x7fff001fedf9 = t323;
    *(uint64_t*)0x7fff001fedf8 = v2911;

    // 0x14230fe3b: cmp ecx, ebx
    *(bytes<0>*)<sym> = t324;

    // 0x14230fe3d: adc eax, 0
    *(bytes<0>*)<sym> = t325;

    // 0x14230fe5c: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x5c;
    *(uint8_t*)0x7fff001fede6 = 0x66;
    *(uint8_t*)0x7fff001fede5 = 0x88;
    *(uint8_t*)0x7fff001fede4 = 0x5;
    *(uint8_t*)0x7fff001fede3 = 0xa5;
    *(uint8_t*)0x7fff001fede2 = 0x6;
    *(uint8_t*)0x7fff001fede1 = 0x5f;
    *(uint64_t*)0x7fff001fede0 = v2969;

    // 0x14230fe6a: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfb6561d41bf2029f;

    // 0x14230fe7e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfb6561d41bf202a0;

    // 0x14230fea1: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x14;

    // 0x14230feb1: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xbd;
    *(uint8_t*)0x7fff001fed06 = 0x3e;
    *(uint8_t*)0x7fff001fed05 = 0xda;
    *(uint8_t*)0x7fff001fed04 = 0xf8;
    *(uint8_t*)0x7fff001fed03 = 0x26;
    *(uint8_t*)0x7fff001fed02 = 0x58;
    *(uint8_t*)0x7fff001fed01 = 0x83;
    *(uint64_t*)0x7fff001fed00 = v3057;

    // 0x14230fec8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3077;

    // 0x14230fed9: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v3100;

    // 0x14230feea: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xa4;
    *(uint8_t*)0x7fff001fecfe = 0xd0;
    *(uint8_t*)0x7fff001fecfd = 0x83;
    *(uint8_t*)0x7fff001fecfc = 0xd1;
    *(uint8_t*)0x7fff001fecfb = 0x61;
    *(uint8_t*)0x7fff001fecfa = 0xeb;
    *(uint8_t*)0x7fff001fecf9 = 0x39;
    *(uint64_t*)0x7fff001fecf8 = v3120;

    // 0x14230fefe: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3140;

    // 0x14230ff0f: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v3161;

    // 0x14230ff23: mov qword ptr [rbp - 0x1d8], r10
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3182;

    // 0x14230ff35: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3203;

    // 0x14230ff47: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3224;

    // 0x14230ff56: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v3243;

    // 0x14230ff63: mov qword ptr [rbp - 0x200], r10
    *(uint8_t*)0x7fff001fec37 = 0xff;
    *(uint8_t*)0x7fff001fec36 = 0xff;
    *(uint8_t*)0x7fff001fec35 = 0x80;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0xff;
    *(uint8_t*)0x7fff001fec32 = 0xe0;
    *(uint8_t*)0x7fff001fec31 = 0xf;
    *(uint64_t*)0x7fff001fec30 = v3258;

    // 0x14230ff75: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = t326;
    *(uint8_t*)0x7fff001fec2e = t327;
    *(uint8_t*)0x7fff001fec2d = t328;
    *(uint8_t*)0x7fff001fec2c = t329;
    *(uint8_t*)0x7fff001fec2b = t330;
    *(uint8_t*)0x7fff001fec2a = t331;
    *(uint8_t*)0x7fff001fec29 = t332;
    *(uint64_t*)0x7fff001fec28 = v3279;

    // 0x14230ff82: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = 0xff;
    *(uint8_t*)0x7fff001fec1e = 0xff;
    *(uint8_t*)0x7fff001fec1d = 0x80;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0xff;
    *(uint8_t*)0x7fff001fec1a = 0xe0;
    *(uint8_t*)0x7fff001fec19 = 0xf;
    *(uint64_t*)0x7fff001fec18 = v3300;

    // 0x14230ff94: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = t333;
    *(uint8_t*)0x7fff001fec06 = t334;
    *(uint8_t*)0x7fff001fec05 = t335;
    *(uint8_t*)0x7fff001fec04 = t336;
    *(uint8_t*)0x7fff001fec03 = t337;
    *(uint8_t*)0x7fff001fec02 = t338;
    *(uint8_t*)0x7fff001fec01 = t339;
    *(uint64_t*)0x7fff001fec00 = v3321;

    // 0x14230ffa0: mov r11d, eax
    *(bytes<0>*)<sym> = t340;

    // 0x14230ffa8: and r11d, ecx
    *(bytes<0>*)<sym> = t341;

    // 0x14230ffab: lea r14d, [rax + 0x60]
    *(bytes<0>*)<sym> = t342;

    // 0x14230ffaf: and r14d, ecx
    *(bytes<0>*)<sym> = t343;

    // 0x14230ffbc: mov r15d, edi
    *(bytes<0>*)<sym> = t344;

    // 0x14230ffbf: and r15d, ecx
    *(bytes<0>*)<sym> = t345;

    // 0x14230ffc8: cmp r14d, r11d
    *(bytes<0>*)<sym> = t346;

    // 0x14230ffcb: mov r11d, edi
    *(bytes<0>*)<sym> = t344;

    // 0x14230ffce: adc r11d, 0
    *(bytes<0>*)<sym> = t347;

    // 0x14230ffdf: and r12d, r8d
    *(bytes<0>*)<sym> = t348;

    // 0x14230ffe8: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t349;
    *(uint8_t*)0x7fff001fed5e = t350;
    *(uint8_t*)0x7fff001fed5d = t351;
    *(uint8_t*)0x7fff001fed5c = t352;
    *(uint8_t*)0x7fff001fed5b = t353;
    *(uint8_t*)0x7fff001fed5a = t354;
    *(uint8_t*)0x7fff001fed59 = t355;
    *(uint64_t*)0x7fff001fed58 = v3368;

    // 0x14230fff3: cmp r12d, r15d
    *(bytes<0>*)<sym> = t356;

    // 0x14230fff6: mov r15d, r11d
    *(bytes<0>*)<sym> = t357;

    // 0x14230fff9: adc r15d, 0
    *(bytes<0>*)<sym> = t358;

    // 0x14230fffd: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x7f;
    *(uint8_t*)0x7fff001fec44 = 0xff;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x1f;
    *(uint8_t*)0x7fff001fec41 = 0xee;
    *(uint64_t*)0x7fff001fec40 = v3410;

    // 0x142310007: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x95;
    *(uint8_t*)0x7fff001fecf6 = 0xe9;
    *(uint8_t*)0x7fff001fecf5 = 0x1a;
    *(uint8_t*)0x7fff001fecf4 = 0x5c;
    *(uint8_t*)0x7fff001fecf3 = 0x15;
    *(uint8_t*)0x7fff001fecf2 = 0x12;
    *(uint8_t*)0x7fff001fecf1 = 0x6c;
    *(uint64_t*)0x7fff001fecf0 = v3489;

    // 0x142310012: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t359;
    *(uint8_t*)0x7fff001fed76 = t360;
    *(uint8_t*)0x7fff001fed75 = t361;
    *(uint8_t*)0x7fff001fed74 = t362;
    *(uint8_t*)0x7fff001fed73 = t363;
    *(uint8_t*)0x7fff001fed72 = t364;
    *(uint8_t*)0x7fff001fed71 = t365;
    *(uint64_t*)0x7fff001fed70 = v3502;

    // 0x14231001d: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t366;
    *(uint8_t*)0x7fff001fed56 = t367;
    *(uint8_t*)0x7fff001fed55 = t368;
    *(uint8_t*)0x7fff001fed54 = t369;
    *(uint8_t*)0x7fff001fed53 = t370;
    *(uint8_t*)0x7fff001fed52 = t371;
    *(uint8_t*)0x7fff001fed51 = t372;
    *(uint64_t*)0x7fff001fed50 = v3515;

    // 0x142310028: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3528;

    // 0x142310033: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v3541;

    // 0x142310041: mov qword ptr [rbp - 0x1f8], r10
    *(uint8_t*)0x7fff001fec3f = t373;
    *(uint8_t*)0x7fff001fec3e = t374;
    *(uint8_t*)0x7fff001fec3d = t375;
    *(uint8_t*)0x7fff001fec3c = t376;
    *(uint8_t*)0x7fff001fec3b = t377;
    *(uint8_t*)0x7fff001fec3a = t378;
    *(uint8_t*)0x7fff001fec39 = t379;
    *(uint64_t*)0x7fff001fec38 = v3554;

    // 0x14231004f: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3567;

    // 0x14231005d: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t380;
    *(uint8_t*)0x7fff001fed16 = t381;
    *(uint8_t*)0x7fff001fed15 = t382;
    *(uint8_t*)0x7fff001fed14 = t383;
    *(uint8_t*)0x7fff001fed13 = t384;
    *(uint8_t*)0x7fff001fed12 = t385;
    *(uint8_t*)0x7fff001fed11 = t386;
    *(uint64_t*)0x7fff001fed10 = v3580;

    // 0x14231006b: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = t387;
    *(uint8_t*)0x7fff001fed0e = t388;
    *(uint8_t*)0x7fff001fed0d = t389;
    *(uint8_t*)0x7fff001fed0c = t390;
    *(uint8_t*)0x7fff001fed0b = t391;
    *(uint8_t*)0x7fff001fed0a = t392;
    *(uint8_t*)0x7fff001fed09 = t393;
    *(uint64_t*)0x7fff001fed08 = v3593;

    // 0x142310079: mov qword ptr [rbp - 0x210], r12
    *(uint8_t*)0x7fff001fec27 = t394;
    *(uint8_t*)0x7fff001fec26 = t395;
    *(uint8_t*)0x7fff001fec25 = t396;
    *(uint8_t*)0x7fff001fec24 = t397;
    *(uint8_t*)0x7fff001fec23 = t398;
    *(uint8_t*)0x7fff001fec22 = t399;
    *(uint8_t*)0x7fff001fec21 = t400;
    *(uint64_t*)0x7fff001fec20 = v3606;

    // 0x142310087: mov qword ptr [rbp - 0x228], r12
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v3619;

    // 0x142310095: mov qword ptr [rbp - 0x220], r12
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v3632;

    // 0x1423100a3: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t401;
    *(uint8_t*)0x7fff001fed26 = t402;
    *(uint8_t*)0x7fff001fed25 = t403;
    *(uint8_t*)0x7fff001fed24 = t404;
    *(uint8_t*)0x7fff001fed23 = t405;
    *(uint8_t*)0x7fff001fed22 = t406;
    *(uint8_t*)0x7fff001fed21 = t407;
    *(uint64_t*)0x7fff001fed20 = v3645;

    // 0x1423100aa: mov dword ptr [rbx + rsi], edx
    *(uint8_t*)0x10b = 0x0;
    *(uint8_t*)0x10a = 0x0;
    *(uint8_t*)0x109 = 0x0;
    *(uint8_t*)0x108 = 0x14;
    *(uint32_t*)0x108 = 0x14;

    // 0x1423100df: lea esi, [rbx + r13]
    *(bytes<0>*)<sym> = t408;

    // 0x1423100e3: and esi, r8d
    *(bytes<0>*)<sym> = t409;

    // 0x1423100e9: cmp esi, ebx
    *(bytes<0>*)<sym> = t410;

    // 0x1423100f3: lea ebx, [r14 + rdx]
    *(bytes<0>*)<sym> = t411;

    // 0x142310104: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = t412;

    // 0x14231010e: and r15d, r14d
    *(bytes<0>*)<sym> = t413;

    // 0x142310115: add r15d, r13d
    *(bytes<0>*)<sym> = t414;

    // 0x14231012c: movups xmmword ptr [rbx + rsi], xmm0
    *(uint8_t*)0x11b = 0x0;
    *(uint8_t*)0x11a = 0x0;
    *(uint8_t*)0x119 = 0x0;
    *(uint8_t*)0x118 = 0x0;
    *(uint8_t*)0x117 = 0x0;
    *(uint8_t*)0x116 = 0x0;
    *(uint8_t*)0x115 = 0x0;
    *(uint8_t*)0x114 = 0x0;
    *(uint8_t*)0x113 = 0x0;
    *(uint8_t*)0x112 = 0x0;
    *(uint8_t*)0x111 = 0x0;
    *(uint8_t*)0x110 = 0x0;
    *(uint8_t*)0x10f = 0x0;
    *(uint8_t*)0x10e = 0x0;
    *(uint8_t*)0x10d = 0x0;
    *(uint128_t*)0x10c = 0x0;

    // 0x142310130: lea esi, [rcx + 0x70]
    *(bytes<0>*)<sym> = t415;

    // 0x142310133: and esi, r8d
    *(bytes<0>*)<sym> = t416;

    // 0x142310138: cmp esi, 0x70
    *(bytes<0>*)<sym> = t417;

    // 0x14231013e: add edi, ebx
    *(bytes<0>*)<sym> = t418;

    // 0x14231014d: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t419;

    // 0x142310157: and r14d, ebx
    *(bytes<0>*)<sym> = t420;

    // 0x14231015a: add r14d, r11d
    *(bytes<0>*)<sym> = t421;

    // 0x142310177: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t422;
    *(uint8_t*)0x7fff001fedb6 = t423;
    *(uint8_t*)0x7fff001fedb5 = t424;
    *(uint8_t*)0x7fff001fedb4 = t425;
    *(uint8_t*)0x7fff001fedb3 = t426;
    *(uint8_t*)0x7fff001fedb2 = t427;
    *(uint8_t*)0x7fff001fedb1 = t428;
    *(uint64_t*)0x7fff001fedb0 = v3708;

    // 0x14231017b: lea edi, [r10 + 0x11c]
    *(bytes<0>*)<sym> = t429;

    // 0x142310188: and edi, r9d
    *(bytes<0>*)<sym> = t430;

    // 0x14231018e: cmp edi, ecx
    *(bytes<0>*)<sym> = t431;

    // 0x142310190: mov ebx, edx
    *(bytes<0>*)<sym> = t432;

    // 0x142310192: adc ebx, 0
    *(bytes<0>*)<sym> = t433;

    // 0x14231019f: and r14d, r9d
    *(bytes<0>*)<sym> = t434;

    // 0x1423101a6: cmp r14d, r15d
    *(bytes<0>*)<sym> = t435;

    // 0x1423101ac: mov ebx, r9d
    *(bytes<0>*)<sym> = t436;

    // 0x1423101af: adc ebx, 0
    *(bytes<0>*)<sym> = t437;

    // 0x1423101c6: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3971;

    // 0x1423101ce: mov dword ptr [r11 + rdi], esi
    *(uint8_t*)0x11f = 0x0;
    *(uint8_t*)0x11e = 0x0;
    *(uint8_t*)0x11d = 0x0;
    *(uint8_t*)0x11c = 0x0;
    *(uint32_t*)0x11c = 0x0;

    // 0x1423101d2: lea esi, [r10 + 0x260]
    *(bytes<0>*)<sym> = t438;

    // 0x1423101df: and esi, r10d
    *(bytes<0>*)<sym> = t439;

    // 0x1423101e2: cmp esi, ecx
    *(bytes<0>*)<sym> = t440;

    // 0x1423101e4: mov edi, edx
    *(bytes<0>*)<sym> = t432;

    // 0x1423101e6: adc edi, 0
    *(bytes<0>*)<sym> = t441;

    // 0x1423101f2: and ebx, r10d
    *(bytes<0>*)<sym> = t442;

    // 0x1423101fb: cmp ebx, r15d
    *(bytes<0>*)<sym> = t443;

    // 0x142310201: mov edi, r9d
    *(bytes<0>*)<sym> = t436;

    // 0x142310204: adc edi, 0
    *(bytes<0>*)<sym> = t444;

    // 0x142310221: mov dword ptr [rdi + rsi], eax
    *(uint8_t*)0x263 = 0x0;
    *(uint8_t*)0x262 = 0x0;
    *(uint8_t*)0x261 = 0x0;
    *(uint8_t*)0x260 = 0x14;
    *(uint32_t*)0x260 = 0x14;

    // 0x142310241: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xcd26a3177fe0f39e;

    // 0x14231024b: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4277;

    // 0x1423102a5: mov qword ptr [rdi + rsi], r11
    *(uint8_t*)0x7fff001febf7 = 0xf1;
    *(uint8_t*)0x7fff001febf6 = 0x1b;
    *(uint8_t*)0x7fff001febf5 = 0xab;
    *(uint8_t*)0x7fff001febf4 = 0xcc;
    *(uint8_t*)0x7fff001febf3 = 0xd3;
    *(uint8_t*)0x7fff001febf2 = 0x48;
    *(uint8_t*)0x7fff001febf1 = 0x91;
    *(uint64_t*)0x7fff001febf0 = v4366;

    // 0x1423102bd: cmp esi, 0x60
    *(bytes<0>*)<sym> = 0x400;

    // 0x1423102dc: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = 0x400000;

    // 0x14231033a: movdqu xmm0, xmmword ptr [r14 + rsi]
    *(bytes<0>*)<sym> = t445;

    // 0x142310344: lea esi, [r8 + 0x264]
    *(bytes<0>*)<sym> = t446;

    // 0x142310351: and esi, r12d
    *(bytes<0>*)<sym> = t447;

    // 0x142310357: cmp esi, edx
    *(bytes<0>*)<sym> = t448;

    // 0x14231035d: adc r14d, 0
    *(bytes<0>*)<sym> = t449;

    // 0x14231036b: and r15d, r12d
    *(bytes<0>*)<sym> = t450;

    // 0x14231036e: cmp r15d, r10d
    *(bytes<0>*)<sym> = t451;

    // 0x142310375: mov r14d, r10d
    *(bytes<0>*)<sym> = t452;

    // 0x142310378: adc r14d, 0
    *(bytes<0>*)<sym> = t453;

    // 0x14231039a: movdqu xmmword ptr [r14 + rsi], xmm0
    *(uint8_t*)0x273 = v1247;
    *(uint8_t*)0x272 = v1245;
    *(uint8_t*)0x271 = v1243;
    *(uint8_t*)0x270 = v1241;
    *(uint8_t*)0x26f = v1239;
    *(uint8_t*)0x26e = v1237;
    *(uint8_t*)0x26d = v1235;
    *(uint8_t*)0x26c = v1233;
    *(uint8_t*)0x26b = v1231;
    *(uint8_t*)0x26a = v1229;
    *(uint8_t*)0x269 = v1227;
    *(uint8_t*)0x268 = v1225;
    *(uint8_t*)0x267 = v1223;
    *(uint8_t*)0x266 = v1221;
    *(uint8_t*)0x265 = v1219;
    *(uint128_t*)0x264 = v4578;

    // 0x1423103ad: cmp esi, 0x70
    *(bytes<0>*)<sym> = 0x400;

    // 0x1423103c4: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x400000;

    // 0x1423103de: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4816;

    // 0x1423103ef: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4844;

    // 0x1423103f3: lea r15d, [r8 + 0x274]
    *(bytes<0>*)<sym> = t454;

    // 0x1423103ff: and r15d, ecx
    *(bytes<0>*)<sym> = t455;

    // 0x142310402: cmp r15d, edx
    *(bytes<0>*)<sym> = t456;

    // 0x142310409: adc eax, 0
    *(bytes<0>*)<sym> = t457;

    // 0x142310416: and r8d, ecx
    *(bytes<0>*)<sym> = t458;

    // 0x142310419: cmp r8d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t459;

    // 0x14231041d: adc r10d, 0
    *(bytes<0>*)<sym> = t460;

    // 0x142310460: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5000;

    // 0x1423104b8: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v5109;

    // 0x1423104e9: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v5169;

    // 0x14231051a: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v5229;

    // 0x142310583: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t461;
    *(uint8_t*)0x7fff001fed96 = t462;
    *(uint8_t*)0x7fff001fed95 = t463;
    *(uint8_t*)0x7fff001fed94 = t464;
    *(uint8_t*)0x7fff001fed93 = t465;
    *(uint8_t*)0x7fff001fed92 = t466;
    *(uint8_t*)0x7fff001fed91 = t467;
    *(uint64_t*)0x7fff001fed90 = v5350;

    // 0x142310594: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5379;

    // 0x1423105a3: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5404;

    // 0x1423105bb: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v5429;

    // 0x1423105cf: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5457;

    // 0x1423105da: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5476;

    // 0x142310648: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v5613;

    // 0x1423106a6: mov qword ptr [rbp - 0x1c0], r9
    *(uint8_t*)0x7fff001fec77 = 0x75;
    *(uint8_t*)0x7fff001fec76 = 0xf4;
    *(uint8_t*)0x7fff001fec75 = 0x34;
    *(uint8_t*)0x7fff001fec74 = 0x92;
    *(uint8_t*)0x7fff001fec73 = 0x9e;
    *(uint8_t*)0x7fff001fec72 = 0xc8;
    *(uint8_t*)0x7fff001fec71 = 0x7b;
    *(uint64_t*)0x7fff001fec70 = v5730;

    // 0x1423106fc: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v5827;

    // 0x142310714: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v5852;

    // 0x14231072b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb8c68f562b4a7554;

    // 0x142310732: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5894;

    // 0x142310770: mov qword ptr [rbp - 0x1a8], r14
    *(uint8_t*)0x7fff001fec8f = 0x9c;
    *(uint8_t*)0x7fff001fec8e = 0x9d;
    *(uint8_t*)0x7fff001fec8d = 0x7a;
    *(uint8_t*)0x7fff001fec8c = 0xbd;
    *(uint8_t*)0x7fff001fec8b = 0xf3;
    *(uint8_t*)0x7fff001fec8a = 0xd0;
    *(uint8_t*)0x7fff001fec89 = 0x5c;
    *(uint64_t*)0x7fff001fec88 = v5973;

    // 0x1423107f4: cmp r10, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423107fe: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x142310817: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0xa5;
    *(uint8_t*)0x7fff001fec7e = 0xee;
    *(uint8_t*)0x7fff001fec7d = 0xb1;
    *(uint8_t*)0x7fff001fec7c = 0xd4;
    *(uint8_t*)0x7fff001fec7b = 0x28;
    *(uint8_t*)0x7fff001fec7a = 0xb6;
    *(uint8_t*)0x7fff001fec79 = 0xfd;
    *(uint64_t*)0x7fff001fec78 = v6192;

    // 0x142310845: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x40;
    *(uint8_t*)0x7fff001fec9a = 0x14;
    *(uint8_t*)0x7fff001fec99 = 0xff;
    *(uint64_t*)0x7fff001fec98 = v6252;

    // 0x142310926: mov qword ptr [rbp - 0x1c8], r12
    *(uint8_t*)0x7fff001fec6f = 0x46;
    *(uint8_t*)0x7fff001fec6e = 0xc2;
    *(uint8_t*)0x7fff001fec6d = 0x73;
    *(uint8_t*)0x7fff001fec6c = 0x66;
    *(uint8_t*)0x7fff001fec6b = 0xd5;
    *(uint8_t*)0x7fff001fec6a = 0xd4;
    *(uint8_t*)0x7fff001fec69 = 0x7a;
    *(uint64_t*)0x7fff001fec68 = v6511;

    // 0x142310948: mov esi, dword ptr [rsi + rcx]
    *(bytes<0>*)<sym> = t468;

    // 0x142310978: mov dword ptr [rcx + r15], esi
    *(uint8_t*)0x277 = v1255;
    *(uint8_t*)0x276 = v1253;
    *(uint8_t*)0x275 = v1251;
    *(uint8_t*)0x274 = v1249;
    *(uint32_t*)0x274 = v6557;

    // 0x142310992: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4cba104514cbfb93;

    // 0x1423109a7: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0xf1;
    *(uint8_t*)0x7fff001fec96 = 0x1b;
    *(uint8_t*)0x7fff001fec95 = 0xab;
    *(uint8_t*)0x7fff001fec94 = 0xcc;
    *(uint8_t*)0x7fff001fec93 = 0xd3;
    *(uint8_t*)0x7fff001fec92 = 0x48;
    *(uint8_t*)0x7fff001fec91 = 0x91;
    *(uint64_t*)0x7fff001fec90 = v6650;

    // 0x1423109ed: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v6713;

    // 0x142310a3c: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v6805;

    // 0x142310a66: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x3a;
    *(uint8_t*)0x7fff001fecb6 = 0x22;
    *(uint8_t*)0x7fff001fecb5 = 0xd6;
    *(uint8_t*)0x7fff001fecb4 = 0x68;
    *(uint8_t*)0x7fff001fecb3 = 0x8a;
    *(uint8_t*)0x7fff001fecb2 = 0xf2;
    *(uint8_t*)0x7fff001fecb1 = 0x17;
    *(uint64_t*)0x7fff001fecb0 = v6853;

    // 0x142310a73: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6871;

    // 0x142310ab3: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0xc3;
    *(uint8_t*)0x7fff001fecbe = 0xc5;
    *(uint8_t*)0x7fff001fecbd = 0x44;
    *(uint8_t*)0x7fff001fecbc = 0xd1;
    *(uint8_t*)0x7fff001fecbb = 0x82;
    *(uint8_t*)0x7fff001fecba = 0x74;
    *(uint8_t*)0x7fff001fecb9 = 0x51;
    *(uint64_t*)0x7fff001fecb8 = v6946;

    // 0x142310abe: mov byte ptr [rbp - 5], r14b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x142310acf: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = 0xf1;
    *(uint8_t*)0x7fff001feca6 = 0x1b;
    *(uint8_t*)0x7fff001feca5 = 0xab;
    *(uint8_t*)0x7fff001feca4 = 0xcc;
    *(uint8_t*)0x7fff001feca3 = 0xd3;
    *(uint8_t*)0x7fff001feca2 = 0x48;
    *(uint8_t*)0x7fff001feca1 = 0x91;
    *(uint64_t*)0x7fff001feca0 = v6746;

    // 0x142310b0d: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x55;
    *(uint8_t*)0x7fff001fecce = 0x15;
    *(uint8_t*)0x7fff001feccd = 0xd7;
    *(uint8_t*)0x7fff001feccc = 0x61;
    *(uint8_t*)0x7fff001feccb = 0x15;
    *(uint8_t*)0x7fff001fecca = 0xd2;
    *(uint8_t*)0x7fff001fecc9 = 0x28;
    *(uint64_t*)0x7fff001fecc8 = v7062;

    // 0x142310b1a: mov dword ptr [rbp - 0xe4], ecx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x142310b4f: mov qword ptr [rbp - 0x1b0], r9
    *(uint8_t*)0x7fff001fec87 = 0x5;
    *(uint8_t*)0x7fff001fec86 = 0x11;
    *(uint8_t*)0x7fff001fec85 = 0x58;
    *(uint8_t*)0x7fff001fec84 = 0x59;
    *(uint8_t*)0x7fff001fec83 = 0xcb;
    *(uint8_t*)0x7fff001fec82 = 0x81;
    *(uint8_t*)0x7fff001fec81 = 0xaa;
    *(uint64_t*)0x7fff001fec80 = v7142;

    // 0x142310b75: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7190;

    // 0x142310bf8: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7347;

    // 0x142310c10: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc8ec93bddf844bbb;

    // 0x142310c13: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142310c50: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x5196c960f83afd92;

    // 0x142310c53: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142310c90: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xaf389450487a1a71;

    // 0x142310c97: mov byte ptr [rbp - 4], r9b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x142310cca: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0xf1;
    *(uint8_t*)0x7fff001fecae = 0xa2;
    *(uint8_t*)0x7fff001fecad = 0x37;
    *(uint8_t*)0x7fff001fecac = 0xd8;
    *(uint8_t*)0x7fff001fecab = 0x1c;
    *(uint8_t*)0x7fff001fecaa = 0x4d;
    *(uint8_t*)0x7fff001feca9 = 0x8a;
    *(uint64_t*)0x7fff001feca8 = v7584;

    // 0x142310cda: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v7364;

    // 0x142310d62: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7767;

    // 0x142310d91: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7820;

    // 0x142310da6: cmp r10, rax
    *(bytes<0>*)<sym> = t469;

    // 0x142310dad: mov byte ptr [rbp - 3], dil
    *(uint8_t*)0x7fff001fee2d = t470;
    *(uint8_t*)0x7fff001fee2d = t470;

    // 0x142310dec: cmp r11, rax
    *(bytes<0>*)<sym> = t471;

    // 0x142310df5: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7935;

    // 0x142310e28: mov edx, edi
    *(bytes<0>*)<sym> = t472;

    // 0x142310e3e: cmp r11, rcx
    *(bytes<0>*)<sym> = t473;

    // 0x142310e56: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0xf1;
    *(uint8_t*)0x7fff001fecc6 = 0x1b;
    *(uint8_t*)0x7fff001fecc5 = 0xab;
    *(uint8_t*)0x7fff001fecc4 = 0xcc;
    *(uint8_t*)0x7fff001fecc3 = 0xd3;
    *(uint8_t*)0x7fff001fecc2 = 0x48;
    *(uint8_t*)0x7fff001fecc1 = 0x91;
    *(uint64_t*)0x7fff001fecc0 = v8048;

    // 0x142310e72: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xf1;
    *(uint8_t*)0x7fff001fece6 = 0x1b;
    *(uint8_t*)0x7fff001fece5 = 0xab;
    *(uint8_t*)0x7fff001fece4 = 0xcc;
    *(uint8_t*)0x7fff001fece3 = 0xd3;
    *(uint8_t*)0x7fff001fece2 = 0x48;
    *(uint8_t*)0x7fff001fece1 = 0x91;
    *(uint64_t*)0x7fff001fece0 = v8065;

    // 0x142310e8e: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xf1;
    *(uint8_t*)0x7fff001fecee = 0x1b;
    *(uint8_t*)0x7fff001feced = 0xab;
    *(uint8_t*)0x7fff001fecec = 0xcc;
    *(uint8_t*)0x7fff001feceb = 0xd3;
    *(uint8_t*)0x7fff001fecea = 0x48;
    *(uint8_t*)0x7fff001fece9 = 0x91;
    *(uint64_t*)0x7fff001fece8 = v8082;

    // 0x142310eaa: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8099;

    // 0x142310ecc: movups xmmword ptr [r10 + rcx], xmm1
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint128_t*)0x7fff001ff030 = 0x0;

    // 0x142310ed9: mov qword ptr [r10 + rcx], rax
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v8099;

    // 0x142310f24: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = t474;
    *(uint8_t*)0x7fff001fed7e = t475;
    *(uint8_t*)0x7fff001fed7d = t476;
    *(uint8_t*)0x7fff001fed7c = t477;
    *(uint8_t*)0x7fff001fed7b = t478;
    *(uint8_t*)0x7fff001fed7a = t479;
    *(uint8_t*)0x7fff001fed79 = t480;
    *(uint64_t*)0x7fff001fed78 = v8215;

    // 0x142310f6b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8303;

    // 0x142310f75: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xce;
    *(uint8_t*)0x7fff001fee06 = 0xb5;
    *(uint8_t*)0x7fff001fee05 = 0xcb;
    *(uint8_t*)0x7fff001fee04 = 0x99;
    *(uint8_t*)0x7fff001fee03 = 0xd7;
    *(uint8_t*)0x7fff001fee02 = 0xf5;
    *(uint8_t*)0x7fff001fee01 = 0x90;
    *(uint64_t*)0x7fff001fee00 = v8327;

    // 0x142310fbb: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8396;

    // 0x142310fcf: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0xb2;
    *(uint8_t*)0x7fff001fed96 = 0x75;
    *(uint8_t*)0x7fff001fed95 = 0x92;
    *(uint8_t*)0x7fff001fed94 = 0x67;
    *(uint8_t*)0x7fff001fed93 = 0xf1;
    *(uint8_t*)0x7fff001fed92 = 0x16;
    *(uint8_t*)0x7fff001fed91 = 0xcc;
    *(uint64_t*)0x7fff001fed90 = v8430;

    // 0x142311014: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8512;

    // 0x14231102c: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8536;

    // 0x142311070: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8627;

    // 0x14231107e: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t481;
    *(uint8_t*)0x7fff001fed56 = t482;
    *(uint8_t*)0x7fff001fed55 = t483;
    *(uint8_t*)0x7fff001fed54 = t484;
    *(uint8_t*)0x7fff001fed53 = t485;
    *(uint8_t*)0x7fff001fed52 = t486;
    *(uint8_t*)0x7fff001fed51 = t487;
    *(uint64_t*)0x7fff001fed50 = v8649;

    // 0x1423110ad: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t488;
    *(uint8_t*)0x7fff001fedde = t489;
    *(uint8_t*)0x7fff001feddd = t490;
    *(uint8_t*)0x7fff001feddc = t491;
    *(uint8_t*)0x7fff001feddb = t492;
    *(uint8_t*)0x7fff001fedda = t493;
    *(uint8_t*)0x7fff001fedd9 = t494;
    *(uint64_t*)0x7fff001fedd8 = v8721;

    // 0x1423110ea: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8797;

    // 0x142311106: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t495;
    *(uint8_t*)0x7fff001fedb6 = t496;
    *(uint8_t*)0x7fff001fedb5 = t497;
    *(uint8_t*)0x7fff001fedb4 = t498;
    *(uint8_t*)0x7fff001fedb3 = t499;
    *(uint8_t*)0x7fff001fedb2 = t500;
    *(uint8_t*)0x7fff001fedb1 = t501;
    *(uint64_t*)0x7fff001fedb0 = v8831;

    // 0x14231110a: pshufd xmm1, xmm0, 0xee
    *(bytes<0>*)<sym> = t502;

    // 0x142311119: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t503;
    *(uint8_t*)0x7fff001fed5e = t504;
    *(uint8_t*)0x7fff001fed5d = t505;
    *(uint8_t*)0x7fff001fed5c = t506;
    *(uint8_t*)0x7fff001fed5b = t507;
    *(uint8_t*)0x7fff001fed5a = t508;
    *(uint8_t*)0x7fff001fed59 = t509;
    *(uint64_t*)0x7fff001fed58 = v8859;

    // 0x142311125: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = v1231;
    *(uint8_t*)0x7fff001fedbe = v1229;
    *(uint8_t*)0x7fff001fedbd = v1227;
    *(uint8_t*)0x7fff001fedbc = v1225;
    *(uint8_t*)0x7fff001fedbb = v1223;
    *(uint8_t*)0x7fff001fedba = v1221;
    *(uint8_t*)0x7fff001fedb9 = v1219;
    *(uint64_t*)0x7fff001fedb8 = v8878;

    // 0x142311138: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t510;
    *(uint8_t*)0x7fff001fed6e = t511;
    *(uint8_t*)0x7fff001fed6d = t512;
    *(uint8_t*)0x7fff001fed6c = t513;
    *(uint8_t*)0x7fff001fed6b = t514;
    *(uint8_t*)0x7fff001fed6a = t515;
    *(uint8_t*)0x7fff001fed69 = t516;
    *(uint64_t*)0x7fff001fed68 = v8901;

    // 0x142311196: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9035;

    // 0x14231119d: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8951;

    // 0x1423111f7: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142311205: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x14231121c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9211;

    // 0x14231123b: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9230;

    // 0x142311272: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14231127b: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14231128a: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x142311298: mov qword ptr [r9], rcx
    *(uint8_t*)0x7fff001fee47 = 0xce;
    *(uint8_t*)0x7fff001fee46 = 0xb5;
    *(uint8_t*)0x7fff001fee45 = 0xcb;
    *(uint8_t*)0x7fff001fee44 = 0x99;
    *(uint8_t*)0x7fff001fee43 = 0xd7;
    *(uint8_t*)0x7fff001fee42 = 0xf5;
    *(uint8_t*)0x7fff001fee41 = 0x90;
    *(uint64_t*)0x7fff001fee40 = v9376;

    // 0x14231129b: mov qword ptr [r9 + 8], r12
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8560;

    // 0x1423112a6: mov qword ptr [r9 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t517;
    *(uint8_t*)0x7fff001fee76 = t518;
    *(uint8_t*)0x7fff001fee75 = t519;
    *(uint8_t*)0x7fff001fee74 = t520;
    *(uint8_t*)0x7fff001fee73 = t521;
    *(uint8_t*)0x7fff001fee72 = t522;
    *(uint8_t*)0x7fff001fee71 = t523;
    *(uint64_t*)0x7fff001fee70 = v9400;

    // 0x1423112ae: mov qword ptr [r9 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t524;
    *(uint8_t*)0x7fff001fee8e = t525;
    *(uint8_t*)0x7fff001fee8d = t526;
    *(uint8_t*)0x7fff001fee8c = t527;
    *(uint8_t*)0x7fff001fee8b = t528;
    *(uint8_t*)0x7fff001fee8a = t529;
    *(uint8_t*)0x7fff001fee89 = t530;
    *(uint64_t*)0x7fff001fee88 = v9413;

    // 0x1423112b9: mov qword ptr [r9 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t531;
    *(uint8_t*)0x7fff001fee96 = t532;
    *(uint8_t*)0x7fff001fee95 = t533;
    *(uint8_t*)0x7fff001fee94 = t534;
    *(uint8_t*)0x7fff001fee93 = t535;
    *(uint8_t*)0x7fff001fee92 = t536;
    *(uint8_t*)0x7fff001fee91 = t537;
    *(uint64_t*)0x7fff001fee90 = v9426;

    // 0x1423112c1: mov qword ptr [r9 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t538;
    *(uint8_t*)0x7fff001feece = t539;
    *(uint8_t*)0x7fff001feecd = t540;
    *(uint8_t*)0x7fff001feecc = t541;
    *(uint8_t*)0x7fff001feecb = t542;
    *(uint8_t*)0x7fff001feeca = t543;
    *(uint8_t*)0x7fff001feec9 = t544;
    *(uint64_t*)0x7fff001feec8 = v9439;

    // 0x1423112c8: mov qword ptr [r9 + 0xd8], r14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v9126;

    // 0x1423112cf: mov qword ptr [r9 + 0xe0], r11
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v9134;

    // 0x142311314: mov qword ptr [r9 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v9556;

    // 0x14231136e: mov qword ptr [r9 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9653;

    // 0x1423113c6: mov qword ptr [r9 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x7f;
    *(uint8_t*)0x7fff001fef3c = 0xff;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x1f;
    *(uint8_t*)0x7fff001fef39 = 0xf0;
    *(uint64_t*)0x7fff001fef38 = v9760;

    // 0x142311409: mov qword ptr [r9 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0xff;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0xff;
    *(uint8_t*)0x7fff001fef42 = 0xff;
    *(uint8_t*)0x7fff001fef41 = 0xff;
    *(uint64_t*)0x7fff001fef40 = v9824;

    // 0x1423114e9: mov qword ptr [r9 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xf0;
    *(uint64_t*)0x7fff001fef60 = v9938;

    // 0x14231150b: mov qword ptr [r9 + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = t545;
    *(uint8_t*)0x7fff001fef96 = t546;
    *(uint8_t*)0x7fff001fef95 = t547;
    *(uint8_t*)0x7fff001fef94 = t548;
    *(uint8_t*)0x7fff001fef93 = t549;
    *(uint8_t*)0x7fff001fef92 = t550;
    *(uint8_t*)0x7fff001fef91 = t551;
    *(uint64_t*)0x7fff001fef90 = v9964;

    // 0x142311533: mov qword ptr [r9 + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t552;
    *(uint8_t*)0x7fff001fef9e = t553;
    *(uint8_t*)0x7fff001fef9d = t554;
    *(uint8_t*)0x7fff001fef9c = t555;
    *(uint8_t*)0x7fff001fef9b = t556;
    *(uint8_t*)0x7fff001fef9a = t557;
    *(uint8_t*)0x7fff001fef99 = t558;
    *(uint64_t*)0x7fff001fef98 = v9988;

    // 0x14231153a: mov qword ptr [r9 + 0x160], r11
    *(uint8_t*)0x7fff001fefa7 = v1231;
    *(uint8_t*)0x7fff001fefa6 = v1229;
    *(uint8_t*)0x7fff001fefa5 = v1227;
    *(uint8_t*)0x7fff001fefa4 = v1225;
    *(uint8_t*)0x7fff001fefa3 = v1223;
    *(uint8_t*)0x7fff001fefa2 = v1221;
    *(uint8_t*)0x7fff001fefa1 = v1219;
    *(uint64_t*)0x7fff001fefa0 = v10153;

    // 0x142311541: mov qword ptr [r9 + 0x168], rax
    *(uint8_t*)0x7fff001fefaf = t559;
    *(uint8_t*)0x7fff001fefae = t560;
    *(uint8_t*)0x7fff001fefad = t561;
    *(uint8_t*)0x7fff001fefac = t562;
    *(uint8_t*)0x7fff001fefab = t563;
    *(uint8_t*)0x7fff001fefaa = t564;
    *(uint8_t*)0x7fff001fefa9 = t565;
    *(uint64_t*)0x7fff001fefa8 = v10161;

    // 0x142311596: mov qword ptr [r9 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10298;

    // 0x14231162f: mov qword ptr [r9 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10456;

    // 0x1423116a4: mov qword ptr [r9 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10576;

    // 0x1423116c4: mov qword ptr [r9 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v10609;

    // 0x1403d2d95: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x2d;
    *(uint64_t*)0x7fff001fee38 = 0x1403d2d9a;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t566;

    // 0x1403d2da2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x2d;
    *(uint64_t*)0x7fff001feff8 = 0x1403d2da6;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t567;
    *(uint8_t*)0x7fff001feff6 = t568;
    *(uint8_t*)0x7fff001feff5 = t569;
    *(uint8_t*)0x7fff001feff4 = t570;
    *(uint8_t*)0x7fff001feff3 = t571;
    *(uint8_t*)0x7fff001feff2 = t572;
    *(uint8_t*)0x7fff001feff1 = t573;
    *(uint64_t*)0x7fff001feff0 = v10820;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t574;
    *(uint8_t*)0x7fff001fefee = t575;
    *(uint8_t*)0x7fff001fefed = t576;
    *(uint8_t*)0x7fff001fefec = t577;
    *(uint8_t*)0x7fff001fefeb = t578;
    *(uint8_t*)0x7fff001fefea = t579;
    *(uint8_t*)0x7fff001fefe9 = t580;
    *(uint64_t*)0x7fff001fefe8 = v10828;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t581;
    *(uint8_t*)0x7fff001fefe6 = t582;
    *(uint8_t*)0x7fff001fefe5 = t583;
    *(uint8_t*)0x7fff001fefe4 = t584;
    *(uint8_t*)0x7fff001fefe3 = t585;
    *(uint8_t*)0x7fff001fefe2 = t586;
    *(uint8_t*)0x7fff001fefe1 = t587;
    *(uint64_t*)0x7fff001fefe0 = v10860;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t588;
    *(uint8_t*)0x7fff001fefde = t589;
    *(uint8_t*)0x7fff001fefdd = t590;
    *(uint8_t*)0x7fff001fefdc = t591;
    *(uint8_t*)0x7fff001fefdb = t592;
    *(uint8_t*)0x7fff001fefda = t593;
    *(uint8_t*)0x7fff001fefd9 = t594;
    *(uint64_t*)0x7fff001fefd8 = v10858;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x358368c77a1da18c: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
