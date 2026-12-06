# Devirtualized pseudocode — chain driver_1403f6e4e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f6e4e` |
| seed | `0xc962f709ac4f667` |
| insns_emulated | `3377` |
| expected_insns | `823` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1378` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 780 |
| raw mem_writes | 6068 |
| stmts after lifting | 1948 |
| constant-only writes before fold | 988 |
| constant-only writes after fold  | 988 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 437 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.69 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x137a
```

## CSE common sub-expressions

```
    t1 = (v2857 - v2880)
    t2 = (v3391 ^ v3389)
    t3 = (v3393 * v3389)
    t4 = (v3404 >> 0x3c)
    t5 = (v3413 >> 0x20)
    t6 = (v3415 >> (zext<64>(extract<7:0>(v3406)) & 0x3f))
    t7 = (v3422 ^ v3400)
    t8 = (v3438 ^ v3436)
    t9 = (v3440 * v3436)
   t10 = (v3451 >> 0x3c)
   t11 = (v3460 >> 0x20)
   t12 = (v3462 >> (zext<64>(extract<7:0>(v3453)) & 0x3f))
   t13 = (v3429 * v3389)
   t14 = (v3469 ^ v3447)
   t15 = (v3480 * v3436)
   t16 = (v3476 ^ v3487)
   t17 = (v3500 ^ v3498)
   t18 = (v3504 * v3498)
   t19 = (v3515 >> 0x3c)
   t20 = (v3524 >> 0x20)
   t21 = (v3526 >> (zext<64>(extract<7:0>(v3517)) & 0x3f))
   t22 = (v3540 + v3491)
   t23 = (v3533 ^ v3511)
   t24 = (v3550 * v3498)
   t25 = (v3557 ^ v3487)
   t26 = (v3568 ^ v3561)
   t27 = (v3579 ^ v3577)
   t28 = (v3592 * v3577)
   t29 = (v3603 >> 0x3c)
   t30 = (v3612 >> 0x20)
   t31 = (v3614 >> (zext<64>(extract<7:0>(v3605)) & 0x3f))
   t32 = (v3621 ^ v3599)
   t33 = (v3628 * v3577)
   t34 = (v3635 ^ v3487)
   t35 = (v3646 ^ v3639)
   t36 = (v3648 | v3570)
   t37 = concat(0x0, ((v3667 == 1) ? 0x1 : 0x0))
   t38 = (v3673 ^ v3671)
   t39 = (v3675 * v3671)
   t40 = (v3686 >> 0x3c)
   t41 = (v3695 >> 0x20)
   t42 = (v3697 >> (zext<64>(extract<7:0>(v3688)) & 0x3f))
   t43 = (v3704 ^ v3682)
   t44 = (v3711 * v3671)
   t45 = (v3718 ^ v3487)
   t46 = concat(0x0, ((v3737 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3743)
   t48 = (v3766 ^ v3764)
   t49 = (v3768 * v3764)
   t50 = (v3779 >> 0x3c)
   t51 = (v3788 >> 0x20)
   t52 = (v3790 >> (zext<64>(extract<7:0>(v3781)) & 0x3f))
   t53 = (v3797 ^ v3775)
   t54 = (v3813 ^ v3811)
   t55 = (v3815 * v3811)
   t56 = (v3826 >> 0x3c)
   t57 = (v3835 >> 0x20)
   t58 = (v3837 >> (zext<64>(extract<7:0>(v3828)) & 0x3f))
   t59 = (v3804 * v3764)
   t60 = (v3844 ^ v3822)
   t61 = (v3855 * v3811)
   t62 = (v3851 ^ v3862)
   t63 = (v3875 ^ v3873)
   t64 = (v3877 * v3873)
   t65 = (v3888 >> 0x3c)
   t66 = (v3897 >> 0x20)
   t67 = (v3899 >> (zext<64>(extract<7:0>(v3890)) & 0x3f))
   t68 = (v3913 ^ v3866)
   t69 = (v3906 ^ v3884)
   t70 = (v3922 * v3873)
   t71 = (v3929 ^ v3862)
   t72 = (v3940 ^ v3933)
   t73 = (v3542 * v3751)
   t74 = (v3973 - v3949)
   t75 = (v3942 | v3915)
   t76 = concat(extract<63:8>(v3933), ((v3992 == 1) ? 0x1 : 0x0))
   t77 = (v4009 ^ v4007)
   t78 = (v4022 * v4007)
   t79 = (v4033 >> 0x3c)
   t80 = (v4042 >> 0x20)
   t81 = (v4044 >> (zext<64>(extract<7:0>(v4035)) & 0x3f))
   t82 = (v4051 ^ v4029)
   t83 = (v4058 * v4007)
   t84 = concat(0x0, (0x1 & ((v3992 == 1) ? 0x1 : 0x0)))
   t85 = (v4065 ^ v3862)
   t86 = (v4083 ^ v4076)
   t87 = concat(0x0, ((v4097 == 1) ? 0x1 : 0x0))
   t88 = (v4116 ^ v4114)
   t89 = (v4118 * v4114)
   t90 = (v4129 >> 0x3c)
   t91 = (v4138 >> 0x20)
   t92 = (v4140 >> (zext<64>(extract<7:0>(v4131)) & 0x3f))
   t93 = zext<?>(v4155)
   t94 = zext<?>(v4158)
   t95 = (v4147 ^ v4125)
   t96 = (v4177 * v4114)
   t97 = (v4184 ^ v3862)
   t98 = (v3983 + v3949)
   t99 = (v4188 - v4195)
  t100 = (v4211 + v4203)
  t101 = (v4213 * v4159)
  t102 = (v4221 + v4195)
  t103 = (v4374 - v4225)
  t104 = (v4718 - v4225)
  t105 = (v4720 - v4397)
  t106 = (v4736 + v4728)
  t107 = (v4948 + v4225)
  t108 = (v4958 - v4950)
  t109 = (v5164 - v4225)
  t110 = (v5166 - v4397)
  t111 = (v5182 - v4981)
  t112 = (v5198 + v5190)
  t113 = (v4950 + v2805)
  t114 = (v5208 + v4981)
  t115 = zext<?>(v5251)
  t116 = zext<?>(v5254)
  t117 = zext<?>(v5264)
  t118 = zext<?>(v5267)
  t119 = zext<?>(v5275)
  t120 = zext<?>(v5284)
  t121 = zext<?>(v5293)
  t122 = zext<?>(v5301)
  t123 = zext<?>(v5310)
  t124 = zext<?>(v5313)
  t125 = zext<?>(v5322)
  t126 = (v5330 >> 0x1e)
  t127 = zext<?>(v5339)
  t128 = zext<?>(v5342)
  t129 = (v5350 >> 0x1d)
  t130 = zext<?>(v5361)
  t131 = concat(0x0, (((~(v5378) & ~(v5382)) == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v5394)
  t133 = zext<?>(v5405)
  t134 = zext<?>(v5414)
  t135 = (v5415 << 0x1e)
  t136 = (v5323 | v5425)
  t137 = zext<?>(v5439)
  t138 = zext<?>(v5447)
  t139 = (v5455 >> 0x3c)
  t140 = (v5464 >> 0x3b)
  t141 = concat(extract<63:8>(v5466), (extract<7:0>(v5466) & 0x3))
  t142 = concat(extract<63:8>(v5440), (((~(v5482) & ~(v5486)) == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v5490)
  t144 = zext<?>(v5498)
  t145 = concat(extract<63:8>(v5499), ((v5512 == 1) ? 0x1 : 0x0))
  t146 = concat(0x0, ((((~(v5378) & ~(v5382)) == 1) ? 0x1 : 0x0) & ((v5512 == 1) ? 0x1 : 0x0)))
  t147 = concat(0x0, (((((~(v5378) & ~(v5382)) == 1) ? 0x1 : 0x0) & ((v5512 == 1) ? 0x1 : 0x0)) | (((~(v5482) & ~(v5486)) == 1) ? 0x1 : 0x0)))
  t148 = concat(0x0, ((((((~(v5378) & ~(v5382)) == 1) ? 0x1 : 0x0) & ((v5512 == 1) ? 0x1 : 0x0)) | (((~(v5482) & ~(v5486)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5466) & 0x3)))
  t149 = concat(extract<63:8>(v5457), (extract<7:0>(v5457) + zext<?>(v5540)))
  t150 = concat(extract<63:8>(v5457), ((extract<7:0>(v5457) + zext<?>(v5540)) - ((((((~(v5378) & ~(v5382)) == 1) ? 0x1 : 0x0) & ((v5512 == 1) ? 0x1 : 0x0)) | (((~(v5482) & ~(v5486)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5466) & 0x3))))
  t151 = (v5579 & v5432)
  t152 = concat(extract<63:8>(v5457), (((extract<7:0>(v5457) + zext<?>(v5540)) - ((((((~(v5378) & ~(v5382)) == 1) ? 0x1 : 0x0) & ((v5512 == 1) ? 0x1 : 0x0)) | (((~(v5482) & ~(v5486)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5466) & 0x3))) + 0x9))
  t153 = zext<?>(v5597)
  t154 = (v5598 << 0x3c)
  t155 = (v5581 | v5600)
  t156 = zext<?>(v5614)
  t157 = zext<?>(v5617)
  t158 = zext<?>(v5625)
  t159 = (v5634 + v5352)
  t160 = (v5636 - v5626)
  t161 = (v5656 | v3955)
  t162 = (v5658 | v5676)
  t163 = (v5698 - v5607)
  t164 = (v5719 * v5678)
  t165 = (v5729 & v5725)
  t166 = (v5646 & v5725)
  t167 = (v5745 >> 0x22)
  t168 = (v5727 >> 0x21)
  t169 = zext<?>(v5761)
  t170 = zext<?>(v5777)
  t171 = (v5648 & v5725)
  t172 = zext<?>(v5801)
  t173 = zext<?>(v5810)
  t174 = (v5811 << 0x22)
  t175 = (v5721 + v5607)
  t176 = (v5786 - v5826)
  t177 = (v5828 + v5819)
  t178 = (v5844 * v5696)
  t179 = (v5846 - v5826)
  t180 = (v5864 - v5826)
  t181 = (v5826 + v5852)
  t182 = (v5856 - v5852)
  t183 = (v5866 - v5852)
  t184 = (v5852 + v5721)
  t185 = (v5700 - v5898)
  t186 = (v5929 + v5957)
  t187 = (v5947 - v5957)
  t188 = (v6004 - v6002)
  t189 = (v6006 - v5995)
  t190 = (v6024 + v6022)
  t191 = (v5676 | v3955)
  t192 = (v6034 | v5850)
  t193 = (v6048 | v4159)
  t194 = (v6055 | v6080)
  t195 = (v6026 * v6087)
  t196 = (v6072 + v6105)
  t197 = (v6284 | v5850)
  t198 = (v6286 * v6276)
  t199 = -(v6293)
  t200 = (v6297 - v6251)
  t201 = (v6305 + v6274)
  t202 = (v6327 - v6293)
  t203 = (v6293 + v6251)
  t204 = (v6359 + v6351)
  t205 = (v6361 + v6369)
  t206 = (v6381 - v6383)
  t207 = (v6404 | v3987)
  t208 = (0xa0746 + (v6413 + v6415))
  t209 = concat(0x7fff001fee, ((v6411 == 0) ? 0x1 : 0x0))
  t210 = concat(0x7fff001fee, (((v6411 == 0) ? 0x1 : 0x0) & 0xfc))
  t211 = zext<?>(v6513)
  t212 = (v6514 | v6516)
  t213 = (v6518 | v6505)
  t214 = (v6525 * v6385)
  t215 = (v6532 + v6383)
  t216 = (v6555 - v6557)
  t217 = (v6559 * v6087)
  t218 = (v6567 + v6557)
  t219 = (v6590 - v6592)
  t220 = (v6602 * v6594)
  t221 = (v6608 - v6592)
  t222 = (v6592 + v6604)
  t223 = (v6610 - v6604)
  t224 = (v6594 - v6604)
  t225 = (v6618 + v6642)
  t226 = (v6634 - v6642)
  t227 = (v6662 + v6646)
  t228 = (v6771 * v6773)
  t229 = (v6781 * v6773)
  t230 = (v6793 + v6789)
  t231 = (v6789 - v6803)
  t232 = (v6815 + v6807)
  t233 = (v6837 + v6829)
  t234 = (v6829 - v6847)
  t235 = (v6851 + v6859)
  t236 = (v6775 + v2940)
  t237 = (v6873 + v6803)
  t238 = (v6889 + v6847)
  t239 = (v6913 + v6905)
  t240 = (v6915 + v6417)
  t241 = extract<63:56>(v2048)
  t242 = extract<55:48>(v2048)
  t243 = extract<47:40>(v2048)
  t244 = extract<39:32>(v2048)
  t245 = extract<31:24>(v2048)
  t246 = extract<23:16>(v2048)
  t247 = extract<15:8>(v2048)
  t248 = extract<63:56>(v2050)
  t249 = extract<55:48>(v2050)
  t250 = extract<47:40>(v2050)
  t251 = extract<39:32>(v2050)
  t252 = extract<31:24>(v2050)
  t253 = extract<23:16>(v2050)
  t254 = extract<15:8>(v2050)
  t255 = extract<63:56>(v2054)
  t256 = extract<55:48>(v2054)
  t257 = extract<47:40>(v2054)
  t258 = extract<39:32>(v2054)
  t259 = extract<31:24>(v2054)
  t260 = extract<23:16>(v2054)
  t261 = extract<15:8>(v2054)
  t262 = extract<63:56>(v2058)
  t263 = extract<55:48>(v2058)
  t264 = extract<47:40>(v2058)
  t265 = extract<39:32>(v2058)
  t266 = extract<31:24>(v2058)
  t267 = extract<23:16>(v2058)
  t268 = extract<15:8>(v2058)
  t269 = extract<63:56>(v2056)
  t270 = extract<55:48>(v2056)
  t271 = extract<47:40>(v2056)
  t272 = extract<39:32>(v2056)
  t273 = extract<31:24>(v2056)
  t274 = extract<23:16>(v2056)
  t275 = extract<15:8>(v2056)
  t276 = extract<63:56>(v2051)
  t277 = extract<55:48>(v2051)
  t278 = extract<47:40>(v2051)
  t279 = extract<39:32>(v2051)
  t280 = extract<31:24>(v2051)
  t281 = extract<23:16>(v2051)
  t282 = extract<15:8>(v2051)
  t283 = extract<63:56>(v2053)
  t284 = extract<55:48>(v2053)
  t285 = extract<47:40>(v2053)
  t286 = extract<39:32>(v2053)
  t287 = extract<31:24>(v2053)
  t288 = extract<23:16>(v2053)
  t289 = extract<15:8>(v2053)
  t290 = extract<63:56>(v2055)
  t291 = extract<55:48>(v2055)
  t292 = extract<47:40>(v2055)
  t293 = extract<39:32>(v2055)
  t294 = extract<31:24>(v2055)
  t295 = extract<23:16>(v2055)
  t296 = extract<15:8>(v2055)
  t297 = extract<63:56>(v2057)
  t298 = extract<55:48>(v2057)
  t299 = extract<47:40>(v2057)
  t300 = extract<39:32>(v2057)
  t301 = extract<31:24>(v2057)
  t302 = extract<23:16>(v2057)
  t303 = extract<15:8>(v2057)
  t304 = extract<63:56>(v2403)
  t305 = extract<55:48>(v2403)
  t306 = extract<47:40>(v2403)
  t307 = extract<39:32>(v2403)
  t308 = extract<31:24>(v2403)
  t309 = extract<23:16>(v2403)
  t310 = extract<15:8>(v2403)
  t311 = extract<63:56>(v2059)
  t312 = extract<55:48>(v2059)
  t313 = extract<47:40>(v2059)
  t314 = extract<39:32>(v2059)
  t315 = extract<31:24>(v2059)
  t316 = extract<23:16>(v2059)
  t317 = extract<15:8>(v2059)
  t318 = extract<63:56>(v2049)
  t319 = extract<55:48>(v2049)
  t320 = extract<47:40>(v2049)
  t321 = extract<39:32>(v2049)
  t322 = extract<31:24>(v2049)
  t323 = extract<23:16>(v2049)
  t324 = extract<15:8>(v2049)
  t325 = extract<63:56>(v2818)
  t326 = extract<55:48>(v2818)
  t327 = extract<47:40>(v2818)
  t328 = extract<39:32>(v2818)
  t329 = extract<31:24>(v2818)
  t330 = extract<23:16>(v2818)
  t331 = extract<15:8>(v2818)
  t332 = extract<63:56>(v2831)
  t333 = extract<55:48>(v2831)
  t334 = extract<47:40>(v2831)
  t335 = extract<39:32>(v2831)
  t336 = extract<31:24>(v2831)
  t337 = extract<23:16>(v2831)
  t338 = extract<15:8>(v2831)
  t339 = extract<63:56>(v2942)
  t340 = extract<55:48>(v2942)
  t341 = extract<47:40>(v2942)
  t342 = extract<39:32>(v2942)
  t343 = extract<31:24>(v2942)
  t344 = extract<23:16>(v2942)
  t345 = extract<15:8>(v2942)
  t346 = extract<63:56>(v2968)
  t347 = extract<55:48>(v2968)
  t348 = extract<47:40>(v2968)
  t349 = extract<39:32>(v2968)
  t350 = extract<31:24>(v2968)
  t351 = extract<23:16>(v2968)
  t352 = extract<15:8>(v2968)
  t353 = extract<63:56>(v2981)
  t354 = extract<55:48>(v2981)
  t355 = extract<47:40>(v2981)
  t356 = extract<39:32>(v2981)
  t357 = extract<31:24>(v2981)
  t358 = extract<23:16>(v2981)
  t359 = extract<15:8>(v2981)
  t360 = extract<63:56>(v2994)
  t361 = extract<55:48>(v2994)
  t362 = extract<47:40>(v2994)
  t363 = extract<39:32>(v2994)
  t364 = extract<31:24>(v2994)
  t365 = extract<23:16>(v2994)
  t366 = extract<15:8>(v2994)
  t367 = extract<63:56>(v3502)
  t368 = extract<55:48>(v3502)
  t369 = extract<47:40>(v3502)
  t370 = extract<39:32>(v3502)
  t371 = extract<31:24>(v3502)
  t372 = extract<23:16>(v3502)
  t373 = extract<15:8>(v3502)
  t374 = (v3722 - v3729)
  t375 = (extract<31:0>(v3741) & extract<31:0>(v3669))
  t376 = extract<63:56>(v3744)
  t377 = extract<55:48>(v3744)
  t378 = extract<47:40>(v3744)
  t379 = extract<39:32>(v3744)
  t380 = extract<31:24>(v3743)
  t381 = extract<23:16>(v3743)
  t382 = extract<15:8>(v3743)
  t383 = extract<63:56>(v3987)
  t384 = extract<55:48>(v3987)
  t385 = extract<47:40>(v3987)
  t386 = extract<39:32>(v3987)
  t387 = extract<31:24>(v3987)
  t388 = extract<23:16>(v3987)
  t389 = extract<15:8>(v3987)
  t390 = extract<63:56>(v3007)
  t391 = extract<55:48>(v3007)
  t392 = extract<47:40>(v3007)
  t393 = extract<39:32>(v3007)
  t394 = extract<31:24>(v3007)
  t395 = extract<23:16>(v3007)
  t396 = extract<15:8>(v3007)
  t397 = extract<63:56>(v4092)
  t398 = extract<55:48>(v4092)
  t399 = extract<47:40>(v4092)
  t400 = extract<39:32>(v4092)
  t401 = extract<31:24>(v4092)
  t402 = extract<23:16>(v4092)
  t403 = extract<15:8>(v4092)
  t404 = (0x1 & ((v3992 == 1) ? 0x1 : 0x0))
  t405 = zext<?>(v4154)
  t406 = (extract<31:0>(v4112) & v4155)
  t407 = extract<63:56>(v4159)
  t408 = extract<55:48>(v4159)
  t409 = extract<47:40>(v4159)
  t410 = extract<39:32>(v4159)
  t411 = extract<31:24>(v4158)
  t412 = extract<23:16>(v4158)
  t413 = extract<15:8>(v4158)
  t414 = extract<63:56>(v5228)
  t415 = extract<55:48>(v5228)
  t416 = extract<47:40>(v5228)
  t417 = extract<39:32>(v5228)
  t418 = extract<31:24>(v5228)
  t419 = extract<23:16>(v5228)
  t420 = extract<15:8>(v5228)
  t421 = extract<31:0>(v5249)
  t422 = (v5251 & 0x3fffffff)
  t423 = (v5264 & 0xbe2b8f1)
  t424 = (v5267 + v5267)
  t425 = (0xbe2b8f1 + extract<31:0>(v5249))
  t426 = (v5284 & 0x3fffffff)
  t427 = -(v5275)
  t428 = extract<31:0>((v5249 + v5302))
  t429 = (v5310 + 0xbe2b8f1)
  t430 = (v5313 & 0x3fffffff)
  t431 = extract<31:0>(v5332)
  t432 = (v5339 & 0x3fffffff)
  t433 = (extract<31:0>(v5354) & 0x22dfd6d6)
  t434 = (v5322 - v5293)
  t435 = (v5293 - v5254)
  t436 = ((extract<31:0>(v5332) + 0x316feb6b) + zext<?>(v5388))
  t437 = (v5394 - v5361)
  t438 = (v5405 - extract<31:0>(v5384))
  t439 = (v5414 & 0x3fffffff)
  t440 = (v5394 & 0x3fffffff)
  t441 = (v5439 - v5447)
  t442 = (v5361 | extract<31:0>(v5384))
  t443 = -(v5490)
  t444 = (v5498 & 0x3fffffff)
  t445 = (v5447 - v5342)
  t446 = (((extract<7:0>(v5457) + zext<?>(v5540)) - ((((((~(v5378) & ~(v5382)) == 1) ? 0x1 : 0x0) & ((v5512 == 1) ? 0x1 : 0x0)) | (((~(v5482) & ~(v5486)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5466) & 0x3))) + 0x9)
  t447 = zext<?>(v5596)
  t448 = extract<31:0>(v5352)
  t449 = (v5614 & 0x2e570d44)
  t450 = (v5617 + v5617)
  t451 = extract<63:56>(v5658)
  t452 = extract<55:48>(v5658)
  t453 = extract<47:40>(v5658)
  t454 = extract<39:32>(v5658)
  t455 = extract<31:24>(v5658)
  t456 = extract<23:16>(v5658)
  t457 = extract<15:8>(v5658)
  t458 = extract<63:56>(v5678)
  t459 = extract<55:48>(v5678)
  t460 = extract<47:40>(v5678)
  t461 = extract<39:32>(v5678)
  t462 = extract<31:24>(v5678)
  t463 = extract<23:16>(v5678)
  t464 = extract<15:8>(v5678)
  t465 = extract<63:56>(v5607)
  t466 = extract<55:48>(v5607)
  t467 = extract<47:40>(v5607)
  t468 = extract<39:32>(v5607)
  t469 = extract<31:24>(v5607)
  t470 = extract<23:16>(v5607)
  t471 = extract<15:8>(v5607)
  t472 = (extract<31:0>(v5754) & 0x6366409)
  t473 = (v5738 - v5731)
  t474 = (extract<31:0>(v5747) + zext<?>(v5771))
  t475 = (v5738 - v5786)
  t476 = (v5777 - (v5761 + zext<?>(v5795)))
  t477 = (v5801 + 0x231b3204)
  t478 = extract<63:56>(v6087)
  t479 = extract<55:48>(v6087)
  t480 = extract<47:40>(v6087)
  t481 = extract<39:32>(v6087)
  t482 = extract<31:24>(v6087)
  t483 = extract<23:16>(v6087)
  t484 = extract<15:8>(v6087)
  t485 = extract<63:56>(v6417)
  t486 = extract<55:48>(v6417)
  t487 = extract<47:40>(v6417)
  t488 = extract<39:32>(v6417)
  t489 = extract<31:24>(v6417)
  t490 = extract<23:16>(v6417)
  t491 = extract<15:8>(v6417)
  t492 = extract<63:56>(v5983)
  t493 = extract<55:48>(v5983)
  t494 = extract<47:40>(v5983)
  t495 = extract<39:32>(v5983)
  t496 = extract<31:24>(v5983)
  t497 = extract<23:16>(v5983)
  t498 = extract<15:8>(v5983)
  t499 = extract<63:56>(v6109)
  t500 = extract<55:48>(v6109)
  t501 = extract<47:40>(v6109)
  t502 = extract<39:32>(v6109)
  t503 = extract<31:24>(v6109)
  t504 = extract<23:16>(v6109)
  t505 = extract<15:8>(v6109)
  t506 = extract<63:56>(v6245)
  t507 = extract<55:48>(v6245)
  t508 = extract<47:40>(v6245)
  t509 = extract<39:32>(v6245)
  t510 = extract<31:24>(v6245)
  t511 = extract<23:16>(v6245)
  t512 = extract<15:8>(v6245)
  t513 = extract<63:56>(v6373)
  t514 = extract<55:48>(v6373)
  t515 = extract<47:40>(v6373)
  t516 = extract<39:32>(v6373)
  t517 = extract<31:24>(v6373)
  t518 = extract<23:16>(v6373)
  t519 = extract<15:8>(v6373)
  t520 = (((v6411 == 0) ? 0x1 : 0x0) & 0xfc)
  t521 = zext<?>(v6512)
  t522 = extract<63:56>(v6536)
  t523 = extract<55:48>(v6536)
  t524 = extract<47:40>(v6536)
  t525 = extract<39:32>(v6536)
  t526 = extract<31:24>(v6536)
  t527 = extract<23:16>(v6536)
  t528 = extract<15:8>(v6536)
  t529 = extract<63:56>(v6571)
  t530 = extract<55:48>(v6571)
  t531 = extract<47:40>(v6571)
  t532 = extract<39:32>(v6571)
  t533 = extract<31:24>(v6571)
  t534 = extract<23:16>(v6571)
  t535 = extract<15:8>(v6571)
  t536 = extract<63:56>(v6666)
  t537 = extract<55:48>(v6666)
  t538 = extract<47:40>(v6666)
  t539 = extract<39:32>(v6666)
  t540 = extract<31:24>(v6666)
  t541 = extract<23:16>(v6666)
  t542 = extract<15:8>(v6666)
  t543 = extract<7:0>(v6991)
  t544 = (0x2 * extract<7:0>(v6991))
  t545 = (0x3 * extract<7:0>(v6991))
  t546 = (0x4 * extract<7:0>(v6991))
  t547 = (0x5 * extract<7:0>(v6991))
  t548 = (0x6 * extract<7:0>(v6991))
  t549 = (0x7 * extract<7:0>(v6991))
  t550 = (0x8 * extract<7:0>(v6991))
  t551 = (0x9 * extract<7:0>(v6991))
  t552 = (0xa * extract<7:0>(v6991))
  t553 = (0xb * extract<7:0>(v6991))
  t554 = (0xc * extract<7:0>(v6991))
  t555 = (0xd * extract<7:0>(v6991))
  t556 = (0xe * extract<7:0>(v6991))
  t557 = (0xf * extract<7:0>(v6991))
  t558 = (0x10 * extract<7:0>(v6991))
  t559 = (0x11 * extract<7:0>(v6991))
  t560 = (0x12 * extract<7:0>(v6991))
  t561 = (0x13 * extract<7:0>(v6991))
  t562 = (0x14 * extract<7:0>(v6991))
  t563 = (0x15 * extract<7:0>(v6991))
  t564 = (0x16 * extract<7:0>(v6991))
  t565 = (0x17 * extract<7:0>(v6991))
  t566 = (0x18 * extract<7:0>(v6991))
  t567 = (0x19 * extract<7:0>(v6991))
  t568 = (0x1a * extract<7:0>(v6991))
  t569 = (0x1b * extract<7:0>(v6991))
  t570 = (0x1c * extract<7:0>(v6991))
  t571 = (0x1d * extract<7:0>(v6991))
  t572 = (0x1e * extract<7:0>(v6991))
  t573 = (0x1f * extract<7:0>(v6991))
  t574 = (0x20 * extract<7:0>(v6991))
  t575 = (0x21 * extract<7:0>(v6991))
  t576 = (0x22 * extract<7:0>(v6991))
  t577 = (0x23 * extract<7:0>(v6991))
  t578 = (0x24 * extract<7:0>(v6991))
  t579 = (0x25 * extract<7:0>(v6991))
  t580 = (0x26 * extract<7:0>(v6991))
  t581 = (0x27 * extract<7:0>(v6991))
  t582 = (0x28 * extract<7:0>(v6991))
  t583 = (0x29 * extract<7:0>(v6991))
  t584 = (0x2a * extract<7:0>(v6991))
  t585 = (0x2b * extract<7:0>(v6991))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1429ee656: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14114e88a: mov rbp, rsp
    rbp = v2783;

    // 0x14114e894: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14114e89c: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14114e8a8: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14114e8bd: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14114e8c2: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x14114e8e3: sub rcx, rsi
    rcx = t1;

    // 0x14114e8e6: imul rcx, rdx
    rcx = v2882;

    // 0x14114e8ea: mov r15, rdx
    r15 = v2878;

    // 0x14114e91b: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x14114e923: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14114e92b: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14114e933: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x14114e942: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x14114e951: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x14114e960: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x14114e96f: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x14114e97b: mov r14, qword ptr [r12 + 0x170]
    r14 = v2049;

    // 0x14114e983: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x14114e9a1: mov r8, r9
    r8 = v2938;

    // 0x14114e9bb: imul r11, r10
    r11 = v3068;

    // 0x14114ea0d: imul rcx, r9
    rcx = v3156;

    // 0x14114ea3b: imul rsi, r15
    rsi = v3195;

    // 0x14114ea70: imul rsi, r9
    rsi = v3281;

    // 0x14114ea77: mov r8, rdi
    r8 = v2940;

    // 0x14114eaa7: imul rdi, r15
    rdi = v3332;

    // 0x14114eabc: mov rsi, rbx
    rsi = v2936;

    // 0x14114eabf: xor rsi, rax
    rsi = t2;

    // 0x14114eac2: imul rsi, rax
    rsi = t3;

    // 0x14114eac6: mov rcx, rsi
    rcx = v3400;

    // 0x14114eac9: shr rcx, 0x3c
    rcx = t4;

    // 0x14114eacd: mov rdi, rsi
    rdi = v3400;

    // 0x14114ead0: shr rdi, 0x20
    rdi = t5;

    // 0x14114ead4: shr rdi, cl
    rdi = t6;

    // 0x14114ead7: xor rdi, rsi
    rdi = t7;

    // 0x14114eae4: mov r11, rbx
    r11 = v2936;

    // 0x14114eae7: xor r11, r8
    r11 = t8;

    // 0x14114eaea: imul r11, r8
    r11 = t9;

    // 0x14114eaee: mov rcx, r11
    rcx = v3447;

    // 0x14114eaf1: shr rcx, 0x3c
    rcx = t10;

    // 0x14114eaf5: mov rsi, r11
    rsi = v3447;

    // 0x14114eaf8: shr rsi, 0x20
    rsi = t11;

    // 0x14114eafc: shr rsi, cl
    rsi = t12;

    // 0x14114eaff: imul rdi, rax
    rdi = t13;

    // 0x14114eb03: xor rsi, r11
    rsi = t14;

    // 0x14114eb06: imul rsi, r8
    rsi = t15;

    // 0x14114eb0a: xor rdi, rsi
    rdi = t16;

    // 0x14114eb17: mov r11, rbx
    r11 = v2936;

    // 0x14114eb1a: mov r15, rbx
    r15 = v2936;

    // 0x14114eb1d: xor r11, r8
    r11 = t17;

    // 0x14114eb20: imul r11, r8
    r11 = t18;

    // 0x14114eb24: mov rcx, r11
    rcx = v3511;

    // 0x14114eb27: shr rcx, 0x3c
    rcx = t19;

    // 0x14114eb2b: mov rbx, r11
    rbx = v3511;

    // 0x14114eb2e: shr rbx, 0x20
    rbx = t20;

    // 0x14114eb32: shr rbx, cl
    rbx = t21;

    // 0x14114eb3f: add rax, rdi
    rax = t22;

    // 0x14114eb42: xor rbx, r11
    rbx = t23;

    // 0x14114eb45: imul rbx, r8
    rbx = t24;

    // 0x14114eb49: xor rbx, rsi
    rbx = t25;

    // 0x14114eb56: xor r8, rbx
    r8 = t26;

    // 0x14114eb63: mov r11, r15
    r11 = v3502;

    // 0x14114eb6d: xor r11, rdi
    r11 = t27;

    // 0x14114eb70: imul r11, rdi
    r11 = t28;

    // 0x14114eb74: mov rcx, r11
    rcx = v3599;

    // 0x14114eb77: shr rcx, 0x3c
    rcx = t29;

    // 0x14114eb7b: mov rbx, r11
    rbx = v3599;

    // 0x14114eb7e: shr rbx, 0x20
    rbx = t30;

    // 0x14114eb82: shr rbx, cl
    rbx = t31;

    // 0x14114eb85: xor rbx, r11
    rbx = t32;

    // 0x14114eb88: imul rbx, rdi
    rbx = t33;

    // 0x14114eb8c: xor rbx, rsi
    rbx = t34;

    // 0x14114eb99: xor rcx, rbx
    rcx = t35;

    // 0x14114eb9e: or rcx, r8
    rcx = t36;

    // 0x14114eba1: sete dil
    rdi = t37;

    // 0x14114ebaf: mov r11, r15
    r11 = v3502;

    // 0x14114ebb2: xor r11, r8
    r11 = t38;

    // 0x14114ebb5: imul r11, r8
    r11 = t39;

    // 0x14114ebb9: mov rcx, r11
    rcx = v3682;

    // 0x14114ebbc: shr rcx, 0x3c
    rcx = t40;

    // 0x14114ebc0: mov rbx, r11
    rbx = v3682;

    // 0x14114ebc3: shr rbx, 0x20
    rbx = t41;

    // 0x14114ebc7: shr rbx, cl
    rbx = t42;

    // 0x14114ebca: xor rbx, r11
    rbx = t43;

    // 0x14114ebcd: imul rbx, r8
    rbx = t44;

    // 0x14114ebd1: xor rbx, rsi
    rbx = t45;

    // 0x14114ebe6: sete cl
    rcx = t46;

    // 0x14114ebe9: and ecx, edi
    rcx = t47;

    // 0x14114ebeb: mov rdx, rcx
    rdx = v3744;

    // 0x14114ebfc: mov rsi, r14
    rsi = v3007;

    // 0x14114ebff: xor rsi, r8
    rsi = t48;

    // 0x14114ec02: imul rsi, r8
    rsi = t49;

    // 0x14114ec06: mov rcx, rsi
    rcx = v3775;

    // 0x14114ec09: shr rcx, 0x3c
    rcx = t50;

    // 0x14114ec0d: mov rdi, rsi
    rdi = v3775;

    // 0x14114ec10: shr rdi, 0x20
    rdi = t51;

    // 0x14114ec14: shr rdi, cl
    rdi = t52;

    // 0x14114ec17: xor rdi, rsi
    rdi = t53;

    // 0x14114ec24: mov rbx, r14
    rbx = v3007;

    // 0x14114ec27: xor rbx, r11
    rbx = t54;

    // 0x14114ec2a: imul rbx, r11
    rbx = t55;

    // 0x14114ec2e: mov rcx, rbx
    rcx = v3822;

    // 0x14114ec31: shr rcx, 0x3c
    rcx = t56;

    // 0x14114ec35: mov rsi, rbx
    rsi = v3822;

    // 0x14114ec38: shr rsi, 0x20
    rsi = t57;

    // 0x14114ec3c: shr rsi, cl
    rsi = t58;

    // 0x14114ec3f: imul rdi, r8
    rdi = t59;

    // 0x14114ec43: xor rsi, rbx
    rsi = t60;

    // 0x14114ec46: imul rsi, r11
    rsi = t61;

    // 0x14114ec4a: xor rdi, rsi
    rdi = t62;

    // 0x14114ec57: mov r11, r14
    r11 = v3007;

    // 0x14114ec5a: xor r11, r8
    r11 = t63;

    // 0x14114ec5d: imul r11, r8
    r11 = t64;

    // 0x14114ec61: mov rcx, r11
    rcx = v3884;

    // 0x14114ec64: shr rcx, 0x3c
    rcx = t65;

    // 0x14114ec68: mov rbx, r11
    rbx = v3884;

    // 0x14114ec6b: shr rbx, 0x20
    rbx = t66;

    // 0x14114ec6f: shr rbx, cl
    rbx = t67;

    // 0x14114ec7c: xor rcx, rdi
    rcx = t68;

    // 0x14114ec7f: xor rbx, r11
    rbx = t69;

    // 0x14114ec82: imul rbx, r8
    rbx = t70;

    // 0x14114ec86: xor rbx, rsi
    rbx = t71;

    // 0x14114ec93: xor r8, rbx
    r8 = t72;

    // 0x14114ec96: imul rax, rdx
    rax = t73;

    // 0x14114ecae: sub rdi, rax
    rdi = t74;

    // 0x14114ecb1: imul rdi, rdx
    rdi = v3975;

    // 0x14114ecb5: or r8, rcx
    r8 = t75;

    // 0x14114ecbf: sete bl
    rbx = t76;

    // 0x14114eccc: mov r11, r14
    r11 = v3007;

    // 0x14114ecd6: xor r11, r8
    r11 = t77;

    // 0x14114ecd9: imul r11, r8
    r11 = t78;

    // 0x14114ecdd: mov rcx, r11
    rcx = v4029;

    // 0x14114ece0: shr rcx, 0x3c
    rcx = t79;

    // 0x14114ece4: mov r15, r11
    r15 = v4029;

    // 0x14114ece7: shr r15, 0x20
    r15 = t80;

    // 0x14114eceb: shr r15, cl
    r15 = t81;

    // 0x14114ecee: xor r15, r11
    r15 = t82;

    // 0x14114ecf1: imul r15, r8
    r15 = t83;

    // 0x14114ecf5: and r10b, bl
    r10 = t84;

    // 0x14114ecf8: xor r15, rsi
    r15 = t85;

    // 0x14114ed08: xor rcx, r15
    rcx = t86;

    // 0x14114ed12: sete r8b
    r8 = t87;

    // 0x14114ed16: mov r15, r8
    r15 = v4110;

    // 0x14114ed23: mov r11, r14
    r11 = v3007;

    // 0x14114ed26: xor r11, r8
    r11 = t88;

    // 0x14114ed29: imul r11, r8
    r11 = t89;

    // 0x14114ed2d: mov rcx, r11
    rcx = v4125;

    // 0x14114ed30: shr rcx, 0x3c
    rcx = t90;

    // 0x14114ed34: mov rbx, r11
    rbx = v4125;

    // 0x14114ed37: shr rbx, 0x20
    rbx = t91;

    // 0x14114ed3b: shr rbx, cl
    rbx = t92;

    // 0x14114ed3e: movzx ecx, r10b
    rcx = t93;

    // 0x14114ed42: and r15d, ecx
    r15 = t94;

    // 0x14114ed49: xor rbx, r11
    rbx = t95;

    // 0x14114ed4c: imul rbx, r8
    rbx = t96;

    // 0x14114ed50: xor rbx, rsi
    rbx = t97;

    // 0x14114ed53: add rdi, rax
    rdi = t98;

    // 0x14114ed56: sub rbx, rdi
    rbx = t99;

    // 0x14114ed63: add r8, rbx
    r8 = t100;

    // 0x14114ed66: imul r8, r15
    r8 = t101;

    // 0x14114ed6a: add r8, rdi
    r8 = t102;

    // 0x14114ed77: mov r10, qword ptr [rbp - 0x58]
    r10 = v2844;

    // 0x14114ed7b: mov rax, r10
    rax = v4235;

    // 0x14114ed85: mov rcx, rax
    rcx = v4246;

    // 0x14114ed8c: mov rsi, rax
    rsi = v4246;

    // 0x14114eda3: mov r11, r10
    r11 = v4235;

    // 0x14114eda6: mov rbx, r10
    rbx = v4235;

    // 0x14114edb0: mov rcx, r11
    rcx = v4295;

    // 0x14114edb7: mov rax, r11
    rax = v4295;

    // 0x14114eddb: mov r14, r13
    r14 = v2859;

    // 0x14114edec: sub r10, r8
    r10 = t103;

    // 0x14114edf6: imul r10, rcx
    r10 = v4376;

    // 0x14114ee20: mov rdi, rbx
    rdi = v4286;

    // 0x14114ee23: mov r11, rbx
    r11 = v4286;

    // 0x14114ee2d: mov rcx, r11
    rcx = v4450;

    // 0x14114ee34: mov rbx, r11
    rbx = v4450;

    // 0x14114ee6b: mov rbx, rdi
    rbx = v4439;

    // 0x14114ee75: mov rcx, rbx
    rcx = v4537;

    // 0x14114ee7c: mov r15, rbx
    r15 = v4537;

    // 0x14114eec8: mov rsi, rdi
    rsi = v4439;

    // 0x14114eed2: mov rcx, rsi
    rcx = v4649;

    // 0x14114eee0: mov rdi, rsi
    rdi = v4649;

    // 0x14114eefb: mov rax, rdi
    rax = v4700;

    // 0x14114eefe: sub rax, r8
    rax = t104;

    // 0x14114ef01: sub rax, r10
    rax = t105;

    // 0x14114ef0e: add rdi, rax
    rdi = t106;

    // 0x14114ef1b: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3022;

    // 0x14114ef1f: mov rax, rbx
    rax = v4748;

    // 0x14114ef22: xor rax, r9
    rax = v4746;

    // 0x14114ef29: mov rcx, rax
    rcx = v4759;

    // 0x14114ef30: mov rdx, rax
    rdx = v4759;

    // 0x14114ef47: mov r15, rbx
    r15 = v4748;

    // 0x14114ef4a: xor r15, r11
    r15 = v4795;

    // 0x14114ef51: mov rcx, r15
    rcx = v4806;

    // 0x14114ef58: mov rsi, r15
    rsi = v4806;

    // 0x14114ef7a: mov r11, rbx
    r11 = v4748;

    // 0x14114ef7d: xor r11, r9
    r11 = v4857;

    // 0x14114ef84: mov rcx, r11
    rcx = v4868;

    // 0x14114ef8b: mov r15, r11
    r15 = v4868;

    // 0x14114efc0: mov rax, qword ptr [rbp - 0x18]
    rax = v2894;

    // 0x14114efc7: lea r15, [r10 + rdi]
    r15 = v4397;

    // 0x14114efcb: add r15, r8
    r15 = t107;

    // 0x14114efd8: sub rdx, r15
    rdx = t108;

    // 0x14114efe3: imul rdx, r11
    rdx = v4960;

    // 0x14114effb: mov rax, rbx
    rax = v4748;

    // 0x14114effe: xor rax, r11
    rax = v5001;

    // 0x14114f005: mov rcx, rax
    rcx = v5012;

    // 0x14114f00c: mov r14, rax
    r14 = v5012;

    // 0x14114f03b: mov r11, rcx
    r11 = v5075;

    // 0x14114f04c: mov r9, rbx
    r9 = v4748;

    // 0x14114f04f: xor r9, rax
    r9 = v5095;

    // 0x14114f056: mov rcx, r9
    rcx = v5106;

    // 0x14114f05d: mov rbx, r9
    rbx = v5106;

    // 0x14114f075: mov rax, rbx
    rax = v5146;

    // 0x14114f078: sub rax, r8
    rax = t109;

    // 0x14114f07b: sub rax, r10
    rax = t110;

    // 0x14114f07e: sub rax, rdi
    rax = v5174;

    // 0x14114f081: sub rax, rdx
    rax = t111;

    // 0x14114f08e: add rcx, rax
    rcx = t112;

    // 0x14114f091: add r15, qword ptr [rbp - 0x68]
    r15 = t113;

    // 0x14114f095: add r15, rdx
    r15 = t114;

    // 0x14114f09c: add r15, rcx
    r15 = v5216;

    // 0x14114f0ab: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2994;

    // 0x14114f0af: mov r9d, edi
    r9 = t115;

    // 0x14114f0b2: and r9d, edx
    r9 = t116;

    // 0x14114f0bb: mov eax, edi
    rax = t117;

    // 0x14114f0bd: and eax, r14d
    rax = t118;

    // 0x14114f0c0: add eax, eax
    rax = t119;

    // 0x14114f0c2: add r14d, edi
    r14 = t120;

    // 0x14114f0c5: and r14d, edx
    r14 = t121;

    // 0x14114f0c8: neg eax
    rax = t122;

    // 0x14114f0ca: lea ecx, [rdi + rax]
    rcx = t123;

    // 0x14114f0cd: add ecx, 0xbe2b8f1
    rcx = t124;

    // 0x14114f0d3: and ecx, edx
    rcx = t125;

    // 0x14114f0d5: mov rax, rdi
    rax = v5249;

    // 0x14114f0d8: shr rax, 0x1e
    rax = t126;

    // 0x14114f0dc: mov esi, eax
    rsi = t127;

    // 0x14114f0de: and esi, edx
    rsi = t128;

    // 0x14114f0e0: mov r8, rdi
    r8 = v5249;

    // 0x14114f0e3: mov r11, rdi
    r11 = v5249;

    // 0x14114f0e6: shr r8, 0x1d
    r8 = t129;

    // 0x14114f0ea: and r8d, 0x22dfd6d6
    r8 = t130;

    // 0x14114f0f6: seta dil
    rdi = t131;

    // 0x14114f0fd: adc eax, 0x316feb6b
    rax = t132;

    // 0x14114f102: mov r9d, eax
    r9 = t132;

    // 0x14114f105: sub r9d, r8d
    r9 = t133;

    // 0x14114f108: sub r9d, edi
    r9 = t134;

    // 0x14114f10b: mov r10d, r9d
    r10 = t134;

    // 0x14114f10e: shl r9, 0x1e
    r9 = t135;

    // 0x14114f112: or rcx, r9
    rcx = t136;

    // 0x14114f115: and r10d, edx
    r10 = t137;

    // 0x14114f118: and eax, edx
    rax = t138;

    // 0x14114f11a: mov rdx, r11
    rdx = v5352;

    // 0x14114f11d: shr rdx, 0x3c
    rdx = t139;

    // 0x14114f121: mov r9, r11
    r9 = v5352;

    // 0x14114f124: shr r9, 0x3b
    r9 = t140;

    // 0x14114f128: and r9b, 3
    r9 = t141;

    // 0x14114f12f: seta r10b
    r10 = t142;

    // 0x14114f133: or r8d, edi
    r8 = t143;

    // 0x14114f136: neg r8d
    r8 = t144;

    // 0x14114f140: sete r8b
    r8 = t145;

    // 0x14114f144: and dil, r8b
    rdi = t146;

    // 0x14114f147: or dil, r10b
    rdi = t147;

    // 0x14114f14a: add dil, r9b
    rdi = t148;

    // 0x14114f14f: adc dl, 0
    rdx = t149;

    // 0x14114f15c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3234;

    // 0x14114f160: mov r8, qword ptr [rbp - 0x28]
    r8 = v3370;

    // 0x14114f168: sub dl, dil
    rdx = t150;

    // 0x14114f175: and r9, rcx
    r9 = t151;

    // 0x14114f178: add dl, 9
    rdx = t152;

    // 0x14114f17b: movzx eax, dl
    rax = t153;

    // 0x14114f17e: shl rax, 0x3c
    rax = t154;

    // 0x14114f182: or r9, rax
    r9 = t155;

    // 0x14114f185: mov ecx, r11d
    rcx = t156;

    // 0x14114f188: and ecx, 0x2e570d44
    rcx = t157;

    // 0x14114f18e: add ecx, ecx
    rcx = t158;

    // 0x14114f19a: add rsi, r11
    rsi = t159;

    // 0x14114f19d: mov rbx, r11
    rbx = v5352;

    // 0x14114f1a0: mov rdx, rsi
    rdx = v5636;

    // 0x14114f1a3: sub rsi, rcx
    rsi = t160;

    // 0x14114f1a6: mov r12, qword ptr [rbp - 0x50]
    r12 = v4159;

    // 0x14114f1aa: or r12, qword ptr [rbp - 0x48]
    r12 = t161;

    // 0x14114f1b2: mov r15, qword ptr [rbp - 0x30]
    r15 = v3744;

    // 0x14114f1b6: or r12, r15
    r12 = t162;

    // 0x14114f1bd: mov r11, qword ptr [rbp - 0xd8]
    r11 = v2818;

    // 0x14114f1c4: mov rdi, r11
    rdi = v5696;

    // 0x14114f1c7: sub rdi, r9
    rdi = t163;

    // 0x14114f1ce: mov rcx, rdi
    rcx = v5700;

    // 0x14114f1d1: imul rcx, r12
    rcx = t164;

    // 0x14114f1df: mov rax, rbx
    rax = v5644;

    // 0x14114f1e2: mov r8, rbx
    r8 = v5644;

    // 0x14114f1e5: and r8, r10
    r8 = t165;

    // 0x14114f1e8: and rdx, r10
    rdx = t166;

    // 0x14114f1eb: mov r14, rbx
    r14 = v5644;

    // 0x14114f1ee: shr r14, 0x22
    r14 = t167;

    // 0x14114f1f2: shr rax, 0x21
    rax = t168;

    // 0x14114f1f6: and eax, 0x6366409
    rax = t169;

    // 0x14114f1fe: adc r14d, 0
    r14 = t170;

    // 0x14114f202: and rsi, r10
    rsi = t171;

    // 0x14114f208: sbb r14d, eax
    r14 = t172;

    // 0x14114f20b: add r14d, 0x231b3204
    r14 = t173;

    // 0x14114f212: shl r14, 0x22
    r14 = t174;

    // 0x14114f216: lea rdx, [rcx + r9]
    rdx = t175;

    // 0x14114f21a: sub rsi, rdx
    rsi = t176;

    // 0x14114f21d: add rsi, r14
    rsi = t177;

    // 0x14114f22a: imul rax, r11
    rax = t178;

    // 0x14114f22e: mov r14, qword ptr [rbp - 0x40]
    r14 = v4384;

    // 0x14114f232: imul rsi, r14
    rsi = v5836;

    // 0x14114f236: sub rax, rdx
    rax = t179;

    // 0x14114f239: mov r8, qword ptr [rbp - 0xe0]
    r8 = v2981;

    // 0x14114f240: sub r8, rdx
    r8 = t180;

    // 0x14114f243: add rdx, rsi
    rdx = t181;

    // 0x14114f246: sub rax, rsi
    rax = t182;

    // 0x14114f249: sub r8, rsi
    r8 = t183;

    // 0x14114f24c: add rsi, rcx
    rsi = t184;

    // 0x14114f24f: sub rdi, rsi
    rdi = t185;

    // 0x14114f25a: add rdx, rax
    rdx = v5874;

    // 0x14114f25d: mov rcx, r8
    rcx = v5890;

    // 0x14114f260: sub rcx, rax
    rcx = v5937;

    // 0x14114f263: sub rdi, rax
    rdi = v5906;

    // 0x14114f266: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4968;

    // 0x14114f26a: imul rcx, rsi
    rcx = v5939;

    // 0x14114f26e: add rdx, rcx
    rdx = t186;

    // 0x14114f271: sub rdi, rcx
    rdi = t187;

    // 0x14114f274: mov r11, qword ptr [rbp - 0x18]
    r11 = v5075;

    // 0x14114f27c: add rdi, rdx
    rdi = v5961;

    // 0x14114f289: mov r10, qword ptr [rbp - 0x80]
    r10 = v2859;

    // 0x14114f290: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2938;

    // 0x14114f297: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2831;

    // 0x14114f29e: sub rcx, r8
    rcx = t188;

    // 0x14114f2a1: sub rcx, rax
    rcx = t189;

    // 0x14114f2a4: mov rdx, rcx
    rdx = v6014;

    // 0x14114f2b1: add rcx, rdx
    rcx = t190;

    // 0x14114f2b4: or r15, qword ptr [rbp - 0x48]
    r15 = t191;

    // 0x14114f2b8: or r15, r14
    r15 = t192;

    // 0x14114f2bb: or r15, r13
    r15 = v6041;

    // 0x14114f2be: or r15, qword ptr [rbp - 0x50]
    r15 = t193;

    // 0x14114f2d2: or r11, rsi
    r11 = v5955;

    // 0x14114f2d5: or r15, r11
    r15 = t194;

    // 0x14114f2dc: imul rcx, r15
    rcx = t195;

    // 0x14114f2e0: add r12, rcx
    r12 = t196;

    // 0x14114f2e3: mov r15, qword ptr [rbp - 0x90]
    r15 = v4600;

    // 0x14114f2ea: mov rax, r15
    rax = v6117;

    // 0x14114f2ed: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4424;

    // 0x14114f2f7: mov r13, qword ptr [rbp - 0x98]
    r13 = v4513;

    // 0x14114f2fe: mov rcx, r13
    rcx = v6130;

    // 0x14114f304: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3097;

    // 0x14114f30b: or rcx, r9
    rcx = v6134;

    // 0x14114f31b: imul rax, rcx
    rax = v6157;

    // 0x14114f32c: imul rbx, r8
    rbx = v6002;

    // 0x14114f333: mov rdx, r15
    rdx = v6177;

    // 0x14114f33d: mov rcx, r9
    rcx = v6141;

    // 0x14114f34f: or rax, r11
    rax = v6080;

    // 0x14114f35c: imul rcx, rax
    rcx = v6229;

    // 0x14114f36d: imul r8, qword ptr [rbp - 0x100]
    r8 = v2942;

    // 0x14114f38c: mov rax, qword ptr [rbp - 0x108]
    rax = v2955;

    // 0x14114f3a7: mov r10, qword ptr [rbp - 0x10]
    r10 = v5678;

    // 0x14114f3ab: or r10, r14
    r10 = t197;

    // 0x14114f3ae: imul r10, rax
    r10 = t198;

    // 0x14114f3b2: sub r9, r10
    r9 = t199;

    // 0x14114f3b5: sub r9, rcx
    r9 = t200;

    // 0x14114f3b8: add r9, r13
    r9 = t201;

    // 0x14114f3bb: mov r14, qword ptr [rbp - 0x70]
    r14 = v4631;

    // 0x14114f3c3: sub rax, r9
    rax = v6276;

    // 0x14114f3c6: sub rax, r10
    rax = t202;

    // 0x14114f3c9: add r10, rcx
    r10 = t203;

    // 0x14114f3cc: add r10, r9
    r10 = v6343;

    // 0x14114f3d9: add r9, r10
    r9 = t204;

    // 0x14114f3dc: imul rax, r11
    rax = v6335;

    // 0x14114f3e0: add r9, rax
    r9 = t205;

    // 0x14114f3e3: mov r10, qword ptr [rbp - 0x118]
    r10 = v2968;

    // 0x14114f3ea: mov r13, qword ptr [rbp - 0x110]
    r13 = v3009;

    // 0x14114f3f1: sub r10, r13
    r10 = t206;

    // 0x14114f3fc: mov rax, qword ptr [rbp - 0xb8]
    rax = v4092;

    // 0x14114f403: or rax, qword ptr [rbp - 0xc8]
    rax = t207;

    // 0x14114f414: mov rax, qword ptr [rbp - 0x88]
    rax = v5228;

    // 0x14114f41b: lea r15, [rsi + rax + 0xa0746]
    r15 = t208;

    // 0x14114f423: mov rax, qword ptr [rbp - 0xa8]
    rax = v2673;

    // 0x14114f44a: mov r8, rax
    r8 = v6419;

    // 0x14114f44d: setne al
    rax = t209;

    // 0x14114f450: or al, dl
    rax = t209;

    // 0x14114f452: and al, cl
    rax = t210;

    // 0x14114f454: or r11, r14
    r11 = v6080;

    // 0x14114f457: movzx eax, al
    rax = t211;

    // 0x14114f45a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4384;

    // 0x14114f45e: or rax, rdi
    rax = t212;

    // 0x14114f461: or rax, r11
    rax = t213;

    // 0x14114f464: imul rax, r10
    rax = t214;

    // 0x14114f468: add rax, r13
    rax = t215;

    // 0x14114f472: mov rax, qword ptr [rbp - 0x60]
    rax = v2994;

    // 0x14114f476: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5607;

    // 0x14114f47a: sub rax, rcx
    rax = t216;

    // 0x14114f47d: imul rax, qword ptr [rbp - 0x30]
    rax = t217;

    // 0x14114f482: add rax, rcx
    rax = t218;

    // 0x14114f48c: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3007;

    // 0x14114f493: mov rax, qword ptr [rbp - 0xe8]
    rax = v3502;

    // 0x14114f49a: sub rsi, rax
    rsi = t219;

    // 0x14114f49d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5678;

    // 0x14114f4a1: imul rcx, rsi
    rcx = t220;

    // 0x14114f4a5: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2844;

    // 0x14114f4a9: sub rdx, rax
    rdx = t221;

    // 0x14114f4ac: add rax, rcx
    rax = t222;

    // 0x14114f4af: sub rdx, rcx
    rdx = t223;

    // 0x14114f4b2: sub rsi, rcx
    rsi = t224;

    // 0x14114f4b5: imul rdx, rdi
    rdx = v6626;

    // 0x14114f4b9: add rax, rdx
    rax = t225;

    // 0x14114f4bc: sub rsi, rdx
    rsi = t226;

    // 0x14114f4bf: imul rsi, r11
    rsi = v6654;

    // 0x14114f4c3: add rsi, rax
    rsi = t227;

    // 0x14114f4cd: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2805;

    // 0x14114f4d1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4700;

    // 0x14114f4f5: mov r9, qword ptr [rbp - 0x18]
    r9 = v5075;

    // 0x14114f4fd: add rdx, rax
    rdx = v6709;

    // 0x14114f529: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5658;

    // 0x14114f52d: imul rax, rdx
    rax = t228;

    // 0x14114f542: imul rcx, rdx
    rcx = t229;

    // 0x14114f550: add rdx, rcx
    rdx = t230;

    // 0x14114f553: imul rdx, rdi
    rdx = v6795;

    // 0x14114f557: sub rcx, rdx
    rcx = t231;

    // 0x14114f564: add rsi, rcx
    rsi = t232;

    // 0x14114f56b: sub rcx, rsi
    rcx = v6807;

    // 0x14114f578: add rdi, rcx
    rdi = t233;

    // 0x14114f57b: imul rdi, qword ptr [rbp - 0x38]
    rdi = v6839;

    // 0x14114f580: sub rcx, rdi
    rcx = t234;

    // 0x14114f58d: add rcx, r10
    rcx = t235;

    // 0x14114f594: add rax, qword ptr [rbp - 0x120]
    rax = t236;

    // 0x14114f59b: add rax, rdx
    rax = t237;

    // 0x14114f59e: add rax, rsi
    rax = v6881;

    // 0x14114f5a1: add rax, rdi
    rax = t238;

    // 0x14114f5a4: add rax, rcx
    rax = v6897;

    // 0x14114f5b1: add rdx, rax
    rdx = t239;

    // 0x14114f5b4: add rdx, r15
    rdx = t240;

    // 0x14114f5b7: mov r12, r8
    r12 = v6487;

    // 0x14114f5c1: pop rbp
    rbp = v2057;

    // 0x140391a9e: mov rsp, r12
    rsp = v6931;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5983;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6109;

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
    r9 = v6245;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6373;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6536;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6571;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6666;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140391aae: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t241;
    *(uint8_t*)0x7fff001fee4e = t242;
    *(uint8_t*)0x7fff001fee4d = t243;
    *(uint8_t*)0x7fff001fee4c = t244;
    *(uint8_t*)0x7fff001fee4b = t245;
    *(uint8_t*)0x7fff001fee4a = t246;
    *(uint8_t*)0x7fff001fee49 = t247;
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
    *(uint8_t*)0x7fff001fee77 = t248;
    *(uint8_t*)0x7fff001fee76 = t249;
    *(uint8_t*)0x7fff001fee75 = t250;
    *(uint8_t*)0x7fff001fee74 = t251;
    *(uint8_t*)0x7fff001fee73 = t252;
    *(uint8_t*)0x7fff001fee72 = t253;
    *(uint8_t*)0x7fff001fee71 = t254;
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
    *(uint8_t*)0x7fff001fee97 = t255;
    *(uint8_t*)0x7fff001fee96 = t256;
    *(uint8_t*)0x7fff001fee95 = t257;
    *(uint8_t*)0x7fff001fee94 = t258;
    *(uint8_t*)0x7fff001fee93 = t259;
    *(uint8_t*)0x7fff001fee92 = t260;
    *(uint8_t*)0x7fff001fee91 = t261;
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
    *(uint8_t*)0x7fff001feecf = t262;
    *(uint8_t*)0x7fff001feece = t263;
    *(uint8_t*)0x7fff001feecd = t264;
    *(uint8_t*)0x7fff001feecc = t265;
    *(uint8_t*)0x7fff001feecb = t266;
    *(uint8_t*)0x7fff001feeca = t267;
    *(uint8_t*)0x7fff001feec9 = t268;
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
    *(uint8_t*)0x7fff001fee27 = t269;
    *(uint8_t*)0x7fff001fee26 = t270;
    *(uint8_t*)0x7fff001fee25 = t271;
    *(uint8_t*)0x7fff001fee24 = t272;
    *(uint8_t*)0x7fff001fee23 = t273;
    *(uint8_t*)0x7fff001fee22 = t274;
    *(uint8_t*)0x7fff001fee21 = t275;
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
    *(uint8_t*)0x7fff001fef2f = t276;
    *(uint8_t*)0x7fff001fef2e = t277;
    *(uint8_t*)0x7fff001fef2d = t278;
    *(uint8_t*)0x7fff001fef2c = t279;
    *(uint8_t*)0x7fff001fef2b = t280;
    *(uint8_t*)0x7fff001fef2a = t281;
    *(uint8_t*)0x7fff001fef29 = t282;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t283;
    *(uint8_t*)0x7fff001fef3e = t284;
    *(uint8_t*)0x7fff001fef3d = t285;
    *(uint8_t*)0x7fff001fef3c = t286;
    *(uint8_t*)0x7fff001fef3b = t287;
    *(uint8_t*)0x7fff001fef3a = t288;
    *(uint8_t*)0x7fff001fef39 = t289;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t290;
    *(uint8_t*)0x7fff001fef46 = t291;
    *(uint8_t*)0x7fff001fef45 = t292;
    *(uint8_t*)0x7fff001fef44 = t293;
    *(uint8_t*)0x7fff001fef43 = t294;
    *(uint8_t*)0x7fff001fef42 = t295;
    *(uint8_t*)0x7fff001fef41 = t296;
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
    *(uint8_t*)0x7fff001fef67 = t297;
    *(uint8_t*)0x7fff001fef66 = t298;
    *(uint8_t*)0x7fff001fef65 = t299;
    *(uint8_t*)0x7fff001fef64 = t300;
    *(uint8_t*)0x7fff001fef63 = t301;
    *(uint8_t*)0x7fff001fef62 = t302;
    *(uint8_t*)0x7fff001fef61 = t303;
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
    *(uint8_t*)0x7fff001fef97 = t304;
    *(uint8_t*)0x7fff001fef96 = t305;
    *(uint8_t*)0x7fff001fef95 = t306;
    *(uint8_t*)0x7fff001fef94 = t307;
    *(uint8_t*)0x7fff001fef93 = t308;
    *(uint8_t*)0x7fff001fef92 = t309;
    *(uint8_t*)0x7fff001fef91 = t310;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t311;
    *(uint8_t*)0x7fff001fef9e = t312;
    *(uint8_t*)0x7fff001fef9d = t313;
    *(uint8_t*)0x7fff001fef9c = t314;
    *(uint8_t*)0x7fff001fef9b = t315;
    *(uint8_t*)0x7fff001fef9a = t316;
    *(uint8_t*)0x7fff001fef99 = t317;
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
    *(uint8_t*)0x7fff001fefb7 = t318;
    *(uint8_t*)0x7fff001fefb6 = t319;
    *(uint8_t*)0x7fff001fefb5 = t320;
    *(uint8_t*)0x7fff001fefb4 = t321;
    *(uint8_t*)0x7fff001fefb3 = t322;
    *(uint8_t*)0x7fff001fefb2 = t323;
    *(uint8_t*)0x7fff001fefb1 = t324;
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

    // 0x1403f6e65: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429ee667: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429ee675: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1429ee68a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14114e889: push rbp
    *(uint8_t*)0x7fff001fee37 = t297;
    *(uint8_t*)0x7fff001fee36 = t298;
    *(uint8_t*)0x7fff001fee35 = t299;
    *(uint8_t*)0x7fff001fee34 = t300;
    *(uint8_t*)0x7fff001fee33 = t301;
    *(uint8_t*)0x7fff001fee32 = t302;
    *(uint8_t*)0x7fff001fee31 = t303;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14114e898: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xc0;
    *(uint8_t*)0x7fff001fedce = 0xc2;
    *(uint8_t*)0x7fff001fedcd = 0x75;
    *(uint8_t*)0x7fff001fedcc = 0xf7;
    *(uint8_t*)0x7fff001fedcb = 0x95;
    *(uint8_t*)0x7fff001fedca = 0x2b;
    *(uint8_t*)0x7fff001fedc9 = 0x8d;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x14114e8a1: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t325;
    *(uint8_t*)0x7fff001fed5e = t326;
    *(uint8_t*)0x7fff001fed5d = t327;
    *(uint8_t*)0x7fff001fed5c = t328;
    *(uint8_t*)0x7fff001fed5b = t329;
    *(uint8_t*)0x7fff001fed5a = t330;
    *(uint8_t*)0x7fff001fed59 = t331;
    *(uint64_t*)0x7fff001fed58 = v2818;

    // 0x14114e8ad: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t332;
    *(uint8_t*)0x7fff001fed3e = t333;
    *(uint8_t*)0x7fff001fed3d = t334;
    *(uint8_t*)0x7fff001fed3c = t335;
    *(uint8_t*)0x7fff001fed3b = t336;
    *(uint8_t*)0x7fff001fed3a = t337;
    *(uint8_t*)0x7fff001fed39 = t338;
    *(uint64_t*)0x7fff001fed38 = v2831;

    // 0x14114e8b9: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v2844;

    // 0x14114e8d6: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2ded76233cf6f414;

    // 0x14114e904: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xb68e3aabae6c771b;

    // 0x14114e907: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14114e918: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xb68e3aabae6c771c;

    // 0x14114e93b: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t339;
    *(uint8_t*)0x7fff001fed36 = t340;
    *(uint8_t*)0x7fff001fed35 = t341;
    *(uint8_t*)0x7fff001fed34 = t342;
    *(uint8_t*)0x7fff001fed33 = t343;
    *(uint8_t*)0x7fff001fed32 = t344;
    *(uint8_t*)0x7fff001fed31 = t345;
    *(uint64_t*)0x7fff001fed30 = v2942;

    // 0x14114e94a: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2955;

    // 0x14114e959: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t346;
    *(uint8_t*)0x7fff001fed1e = t347;
    *(uint8_t*)0x7fff001fed1d = t348;
    *(uint8_t*)0x7fff001fed1c = t349;
    *(uint8_t*)0x7fff001fed1b = t350;
    *(uint8_t*)0x7fff001fed1a = t351;
    *(uint8_t*)0x7fff001fed19 = t352;
    *(uint64_t*)0x7fff001fed18 = v2968;

    // 0x14114e968: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t353;
    *(uint8_t*)0x7fff001fed56 = t354;
    *(uint8_t*)0x7fff001fed55 = t355;
    *(uint8_t*)0x7fff001fed54 = t356;
    *(uint8_t*)0x7fff001fed53 = t357;
    *(uint8_t*)0x7fff001fed52 = t358;
    *(uint8_t*)0x7fff001fed51 = t359;
    *(uint64_t*)0x7fff001fed50 = v2981;

    // 0x14114e977: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t360;
    *(uint8_t*)0x7fff001fedd6 = t361;
    *(uint8_t*)0x7fff001fedd5 = t362;
    *(uint8_t*)0x7fff001fedd4 = t363;
    *(uint8_t*)0x7fff001fedd3 = t364;
    *(uint8_t*)0x7fff001fedd2 = t365;
    *(uint8_t*)0x7fff001fedd1 = t366;
    *(uint64_t*)0x7fff001fedd0 = v2994;

    // 0x14114e98b: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x7a;
    *(uint8_t*)0x7fff001fed26 = 0x23;
    *(uint8_t*)0x7fff001fed25 = 0x67;
    *(uint8_t*)0x7fff001fed24 = 0x3f;
    *(uint8_t*)0x7fff001fed23 = 0xe2;
    *(uint8_t*)0x7fff001fed22 = 0xde;
    *(uint8_t*)0x7fff001fed21 = 0xd1;
    *(uint64_t*)0x7fff001fed20 = v3009;

    // 0x14114e996: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3022;

    // 0x14114e9a4: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v2938;

    // 0x14114e9cb: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x56b0be97eb9618f1;

    // 0x14114e9d2: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3097;

    // 0x14114e9e6: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x56b0be97eb9618f2;

    // 0x14114ea37: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2894;

    // 0x14114ea42: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3234;

    // 0x14114ea7a: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v2940;

    // 0x14114eaae: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3370;

    // 0x14114eb66: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t367;
    *(uint8_t*)0x7fff001fed4e = t368;
    *(uint8_t*)0x7fff001fed4d = t369;
    *(uint8_t*)0x7fff001fed4c = t370;
    *(uint8_t*)0x7fff001fed4b = t371;
    *(uint8_t*)0x7fff001fed4a = t372;
    *(uint8_t*)0x7fff001fed49 = t373;
    *(uint64_t*)0x7fff001fed48 = v3502;

    // 0x14114ebde: cmp rbx, rcx
    *(bytes<0>*)<sym> = t374;

    // 0x14114ebe9: and ecx, edi
    *(bytes<0>*)<sym> = t375;

    // 0x14114ebee: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t376;
    *(uint8_t*)0x7fff001fee06 = t377;
    *(uint8_t*)0x7fff001fee05 = t378;
    *(uint8_t*)0x7fff001fee04 = t379;
    *(uint8_t*)0x7fff001fee03 = t380;
    *(uint8_t*)0x7fff001fee02 = t381;
    *(uint8_t*)0x7fff001fee01 = t382;
    *(uint64_t*)0x7fff001fee00 = v3744;

    // 0x14114eca0: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3955;

    // 0x14114ecb8: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t383;
    *(uint8_t*)0x7fff001fed6e = t384;
    *(uint8_t*)0x7fff001fed6d = t385;
    *(uint8_t*)0x7fff001fed6c = t386;
    *(uint8_t*)0x7fff001fed6b = t387;
    *(uint8_t*)0x7fff001fed6a = t388;
    *(uint8_t*)0x7fff001fed69 = t389;
    *(uint64_t*)0x7fff001fed68 = v3987;

    // 0x14114eccf: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t390;
    *(uint8_t*)0x7fff001fed76 = t391;
    *(uint8_t*)0x7fff001fed75 = t392;
    *(uint8_t*)0x7fff001fed74 = t393;
    *(uint8_t*)0x7fff001fed73 = t394;
    *(uint8_t*)0x7fff001fed72 = t395;
    *(uint8_t*)0x7fff001fed71 = t396;
    *(uint64_t*)0x7fff001fed70 = v3007;

    // 0x14114ed0b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t397;
    *(uint8_t*)0x7fff001fed7e = t398;
    *(uint8_t*)0x7fff001fed7d = t399;
    *(uint8_t*)0x7fff001fed7c = t400;
    *(uint8_t*)0x7fff001fed7b = t401;
    *(uint8_t*)0x7fff001fed7a = t402;
    *(uint8_t*)0x7fff001fed79 = t403;
    *(uint64_t*)0x7fff001fed78 = v4092;

    // 0x14114ed3e: movzx ecx, r10b
    *(bytes<0>*)<sym> = t404;
    *(bytes<0>*)<sym> = t405;

    // 0x14114ed42: and r15d, ecx
    *(bytes<0>*)<sym> = t406;

    // 0x14114ed45: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t407;
    *(uint8_t*)0x7fff001fede6 = t408;
    *(uint8_t*)0x7fff001fede5 = t409;
    *(uint8_t*)0x7fff001fede4 = t410;
    *(uint8_t*)0x7fff001fede3 = t411;
    *(uint8_t*)0x7fff001fede2 = t412;
    *(uint8_t*)0x7fff001fede1 = t413;
    *(uint64_t*)0x7fff001fede0 = v4159;

    // 0x14114edd2: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xfc;

    // 0x14114edde: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0xc7;
    *(uint8_t*)0x7fff001fedb6 = 0x14;
    *(uint8_t*)0x7fff001fedb5 = 0xc0;
    *(uint8_t*)0x7fff001fedb4 = 0x38;
    *(uint8_t*)0x7fff001fedb3 = 0xbc;
    *(uint8_t*)0x7fff001fedb2 = 0x33;
    *(uint8_t*)0x7fff001fedb1 = 0xd2;
    *(uint64_t*)0x7fff001fedb0 = v2859;

    // 0x14114edf2: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4384;

    // 0x14114ee0f: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4424;

    // 0x14114ee5a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4513;

    // 0x14114eea4: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4600;

    // 0x14114eed9: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x14114eef4: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0xfe;
    *(uint8_t*)0x7fff001fed86 = 0xc1;
    *(uint8_t*)0x7fff001fed85 = 0xdd;
    *(uint8_t*)0x7fff001fed84 = 0xc;
    *(uint8_t*)0x7fff001fed83 = 0x10;
    *(uint8_t*)0x7fff001fed82 = 0x64;
    *(uint8_t*)0x7fff001fed81 = 0x8b;
    *(uint64_t*)0x7fff001fed80 = v4700;

    // 0x14114efdf: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4968;

    // 0x14114f02a: cmp r14, rax
    *(bytes<0>*)<sym> = 0xdbf1b6905d81530b;

    // 0x14114f03e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5075;

    // 0x14114f071: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x85;
    *(uint8_t*)0x7fff001fee16 = 0xd1;
    *(uint8_t*)0x7fff001fee15 = 0xe0;
    *(uint8_t*)0x7fff001fee14 = 0x24;
    *(uint8_t*)0x7fff001fee13 = 0x9e;
    *(uint8_t*)0x7fff001fee12 = 0x4d;
    *(uint8_t*)0x7fff001fee11 = 0x65;
    *(uint64_t*)0x7fff001fee10 = v5146;

    // 0x14114f09f: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t414;
    *(uint8_t*)0x7fff001fedae = t415;
    *(uint8_t*)0x7fff001fedad = t416;
    *(uint8_t*)0x7fff001fedac = t417;
    *(uint8_t*)0x7fff001fedab = t418;
    *(uint8_t*)0x7fff001fedaa = t419;
    *(uint8_t*)0x7fff001feda9 = t420;
    *(uint64_t*)0x7fff001feda8 = v5228;

    // 0x14114f0af: mov r9d, edi
    *(bytes<0>*)<sym> = t421;

    // 0x14114f0b2: and r9d, edx
    *(bytes<0>*)<sym> = t422;

    // 0x14114f0bb: mov eax, edi
    *(bytes<0>*)<sym> = t421;

    // 0x14114f0bd: and eax, r14d
    *(bytes<0>*)<sym> = t423;

    // 0x14114f0c0: add eax, eax
    *(bytes<0>*)<sym> = t424;

    // 0x14114f0c2: add r14d, edi
    *(bytes<0>*)<sym> = t425;

    // 0x14114f0c5: and r14d, edx
    *(bytes<0>*)<sym> = t426;

    // 0x14114f0c8: neg eax
    *(bytes<0>*)<sym> = t427;

    // 0x14114f0ca: lea ecx, [rdi + rax]
    *(bytes<0>*)<sym> = t428;

    // 0x14114f0cd: add ecx, 0xbe2b8f1
    *(bytes<0>*)<sym> = t429;

    // 0x14114f0d3: and ecx, edx
    *(bytes<0>*)<sym> = t430;

    // 0x14114f0dc: mov esi, eax
    *(bytes<0>*)<sym> = t431;

    // 0x14114f0de: and esi, edx
    *(bytes<0>*)<sym> = t432;

    // 0x14114f0ea: and r8d, 0x22dfd6d6
    *(bytes<0>*)<sym> = t433;

    // 0x14114f0f3: cmp ecx, r14d
    *(bytes<0>*)<sym> = t434;

    // 0x14114f0fa: cmp r14d, r9d
    *(bytes<0>*)<sym> = t435;

    // 0x14114f0fd: adc eax, 0x316feb6b
    *(bytes<0>*)<sym> = t436;

    // 0x14114f105: sub r9d, r8d
    *(bytes<0>*)<sym> = t437;

    // 0x14114f108: sub r9d, edi
    *(bytes<0>*)<sym> = t438;

    // 0x14114f115: and r10d, edx
    *(bytes<0>*)<sym> = t439;

    // 0x14114f118: and eax, edx
    *(bytes<0>*)<sym> = t440;

    // 0x14114f12c: cmp r10d, eax
    *(bytes<0>*)<sym> = t441;

    // 0x14114f133: or r8d, edi
    *(bytes<0>*)<sym> = t442;

    // 0x14114f136: neg r8d
    *(bytes<0>*)<sym> = t443;

    // 0x14114f139: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t444;

    // 0x14114f14d: cmp eax, esi
    *(bytes<0>*)<sym> = t445;

    // 0x14114f164: mov qword ptr [rax + rsi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v5558;

    // 0x14114f17b: movzx eax, dl
    *(bytes<0>*)<sym> = t446;
    *(bytes<0>*)<sym> = t447;

    // 0x14114f185: mov ecx, r11d
    *(bytes<0>*)<sym> = t448;

    // 0x14114f188: and ecx, 0x2e570d44
    *(bytes<0>*)<sym> = t449;

    // 0x14114f18e: add ecx, ecx
    *(bytes<0>*)<sym> = t450;

    // 0x14114f1ae: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t451;
    *(uint8_t*)0x7fff001fee0e = t452;
    *(uint8_t*)0x7fff001fee0d = t453;
    *(uint8_t*)0x7fff001fee0c = t454;
    *(uint8_t*)0x7fff001fee0b = t455;
    *(uint8_t*)0x7fff001fee0a = t456;
    *(uint8_t*)0x7fff001fee09 = t457;
    *(uint64_t*)0x7fff001fee08 = v5658;

    // 0x14114f1b9: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t458;
    *(uint8_t*)0x7fff001fee26 = t459;
    *(uint8_t*)0x7fff001fee25 = t460;
    *(uint8_t*)0x7fff001fee24 = t461;
    *(uint8_t*)0x7fff001fee23 = t462;
    *(uint8_t*)0x7fff001fee22 = t463;
    *(uint8_t*)0x7fff001fee21 = t464;
    *(uint64_t*)0x7fff001fee20 = v5678;

    // 0x14114f1ca: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t465;
    *(uint8_t*)0x7fff001fedbe = t466;
    *(uint8_t*)0x7fff001fedbd = t467;
    *(uint8_t*)0x7fff001fedbc = t468;
    *(uint8_t*)0x7fff001fedbb = t469;
    *(uint8_t*)0x7fff001fedba = t470;
    *(uint8_t*)0x7fff001fedb9 = t471;
    *(uint64_t*)0x7fff001fedb8 = v5607;

    // 0x14114f1f6: and eax, 0x6366409
    *(bytes<0>*)<sym> = t472;

    // 0x14114f1fb: cmp rdx, r8
    *(bytes<0>*)<sym> = t473;

    // 0x14114f1fe: adc r14d, 0
    *(bytes<0>*)<sym> = t474;

    // 0x14114f205: cmp rdx, rsi
    *(bytes<0>*)<sym> = t475;

    // 0x14114f208: sbb r14d, eax
    *(bytes<0>*)<sym> = t476;

    // 0x14114f20b: add r14d, 0x231b3204
    *(bytes<0>*)<sym> = t477;

    // 0x14114f252: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4631;

    // 0x14114f2d8: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t478;
    *(uint8_t*)0x7fff001fee06 = t479;
    *(uint8_t*)0x7fff001fee05 = t480;
    *(uint8_t*)0x7fff001fee04 = t481;
    *(uint8_t*)0x7fff001fee03 = t482;
    *(uint8_t*)0x7fff001fee02 = t483;
    *(uint8_t*)0x7fff001fee01 = t484;
    *(uint64_t*)0x7fff001fee00 = v6087;

    // 0x14114f42a: mov qword ptr [rax], r15
    *(uint8_t*)0x7fff001fee47 = t485;
    *(uint8_t*)0x7fff001fee46 = t486;
    *(uint8_t*)0x7fff001fee45 = t487;
    *(uint8_t*)0x7fff001fee44 = t488;
    *(uint8_t*)0x7fff001fee43 = t489;
    *(uint8_t*)0x7fff001fee42 = t490;
    *(uint8_t*)0x7fff001fee41 = t491;
    *(uint64_t*)0x7fff001fee40 = v6417;

    // 0x14114f42d: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t492;
    *(uint8_t*)0x7fff001fee4e = t493;
    *(uint8_t*)0x7fff001fee4d = t494;
    *(uint8_t*)0x7fff001fee4c = t495;
    *(uint8_t*)0x7fff001fee4b = t496;
    *(uint8_t*)0x7fff001fee4a = t497;
    *(uint8_t*)0x7fff001fee49 = t498;
    *(uint64_t*)0x7fff001fee48 = v5983;

    // 0x14114f431: mov qword ptr [rax + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t499;
    *(uint8_t*)0x7fff001fee76 = t500;
    *(uint8_t*)0x7fff001fee75 = t501;
    *(uint8_t*)0x7fff001fee74 = t502;
    *(uint8_t*)0x7fff001fee73 = t503;
    *(uint8_t*)0x7fff001fee72 = t504;
    *(uint8_t*)0x7fff001fee71 = t505;
    *(uint64_t*)0x7fff001fee70 = v6109;

    // 0x14114f435: mov qword ptr [rax + 0xa8], rbx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6173;

    // 0x14114f43c: mov qword ptr [rax + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t506;
    *(uint8_t*)0x7fff001fef2e = t507;
    *(uint8_t*)0x7fff001fef2d = t508;
    *(uint8_t*)0x7fff001fef2c = t509;
    *(uint8_t*)0x7fff001fef2b = t510;
    *(uint8_t*)0x7fff001fef2a = t511;
    *(uint8_t*)0x7fff001fef29 = t512;
    *(uint64_t*)0x7fff001fef28 = v6245;

    // 0x14114f443: mov qword ptr [rax + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t513;
    *(uint8_t*)0x7fff001fef36 = t514;
    *(uint8_t*)0x7fff001fef35 = t515;
    *(uint8_t*)0x7fff001fef34 = t516;
    *(uint8_t*)0x7fff001fef33 = t517;
    *(uint8_t*)0x7fff001fef32 = t518;
    *(uint8_t*)0x7fff001fef31 = t519;
    *(uint64_t*)0x7fff001fef30 = v6373;

    // 0x14114f457: movzx eax, al
    *(bytes<0>*)<sym> = t520;
    *(bytes<0>*)<sym> = t521;

    // 0x14114f46b: mov qword ptr [r8 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t522;
    *(uint8_t*)0x7fff001fef46 = t523;
    *(uint8_t*)0x7fff001fef45 = t524;
    *(uint8_t*)0x7fff001fef44 = t525;
    *(uint8_t*)0x7fff001fef43 = t526;
    *(uint8_t*)0x7fff001fef42 = t527;
    *(uint8_t*)0x7fff001fef41 = t528;
    *(uint64_t*)0x7fff001fef40 = v6536;

    // 0x14114f485: mov qword ptr [r8 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t529;
    *(uint8_t*)0x7fff001fef9e = t530;
    *(uint8_t*)0x7fff001fef9d = t531;
    *(uint8_t*)0x7fff001fef9c = t532;
    *(uint8_t*)0x7fff001fef9b = t533;
    *(uint8_t*)0x7fff001fef9a = t534;
    *(uint8_t*)0x7fff001fef99 = t535;
    *(uint64_t*)0x7fff001fef98 = v6571;

    // 0x14114f4c6: mov qword ptr [r8 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t536;
    *(uint8_t*)0x7fff001fefb6 = t537;
    *(uint8_t*)0x7fff001fefb5 = t538;
    *(uint8_t*)0x7fff001fefb4 = t539;
    *(uint8_t*)0x7fff001fefb3 = t540;
    *(uint8_t*)0x7fff001fefb2 = t541;
    *(uint8_t*)0x7fff001fefb1 = t542;
    *(uint64_t*)0x7fff001fefb0 = v6666;

    // 0x14114f500: mov qword ptr [r8 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x58;
    *(uint8_t*)0x7fff001fefde = 0xe5;
    *(uint8_t*)0x7fff001fefdd = 0xb0;
    *(uint8_t*)0x7fff001fefdc = 0xc6;
    *(uint8_t*)0x7fff001fefdb = 0xf8;
    *(uint8_t*)0x7fff001fefda = 0x23;
    *(uint8_t*)0x7fff001fefd9 = 0xf9;
    *(uint64_t*)0x7fff001fefd8 = v6723;

    // 0x14114f518: mov qword ptr [r8 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x81;
    *(uint8_t*)0x7fff001fefe6 = 0xd0;
    *(uint8_t*)0x7fff001fefe5 = 0x43;
    *(uint8_t*)0x7fff001fefe4 = 0x8f;
    *(uint8_t*)0x7fff001fefe3 = 0x3e;
    *(uint8_t*)0x7fff001fefe2 = 0xc0;
    *(uint8_t*)0x7fff001fefe1 = 0x1;
    *(uint64_t*)0x7fff001fefe0 = v6752;

    // 0x140391aa1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x1a;
    *(uint64_t*)0x7fff001fee38 = 0x140391aa6;

    // 0x140391aae: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x1a;
    *(uint64_t*)0x7fff001feff8 = 0x140391ab2;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;
```
