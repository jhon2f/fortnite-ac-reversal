# Devirtualized pseudocode — chain driver_140470126

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140470126` |
| seed | `0x96c8348a40fbaafa` |
| insns_emulated | `3673` |
| expected_insns | `954` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x108bda169a4bc258` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 938 |
| raw mem_writes | 6439 |
| stmts after lifting | 2221 |
| constant-only writes before fold | 1060 |
| constant-only writes after fold  | 1060 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 538 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.29 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4fac64a9e4cd8f1c
   rdx = 0x0
   r12 = 0x60eb14fab7fa3bc7
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x108bda169a4bc25a
```

## CSE common sub-expressions

```
    t1 = (v2987 ^ v2985)
    t2 = (v2989 * v2985)
    t3 = (v3000 >> 0x3c)
    t4 = (v3009 >> 0x20)
    t5 = (v3011 >> (zext<64>(extract<7:0>(v3002)) & 0x3f))
    t6 = (v3018 ^ v2996)
    t7 = (v3034 ^ v3032)
    t8 = (v3036 * v3032)
    t9 = (v3047 >> 0x3c)
   t10 = (v3056 >> 0x20)
   t11 = (v3058 >> (zext<64>(extract<7:0>(v3049)) & 0x3f))
   t12 = (v3025 * v2985)
   t13 = (v3065 ^ v3043)
   t14 = (v3076 * v3032)
   t15 = (v3072 ^ v3083)
   t16 = (v3094 ^ v3087)
   t17 = concat(0x0, ((v3108 == 0) ? 0x1 : 0x0))
   t18 = (v3136 ^ v3123)
   t19 = (v3138 * v3123)
   t20 = (v3149 >> 0x3c)
   t21 = (v3158 >> 0x20)
   t22 = (v3160 >> (zext<64>(extract<7:0>(v3151)) & 0x3f))
   t23 = (v3167 ^ v3145)
   t24 = (v3174 * v3123)
   t25 = (v3181 ^ v3083)
   t26 = (v3203 ^ v3185)
   t27 = concat(0x0, ((v3217 == 0) ? 0x1 : 0x0))
   t28 = (v3234 ^ v3232)
   t29 = (v3236 * v3232)
   t30 = (v3247 >> 0x3c)
   t31 = (v3256 >> 0x20)
   t32 = (v3258 >> (zext<64>(extract<7:0>(v3249)) & 0x3f))
   t33 = (v3265 ^ v3243)
   t34 = (v3272 * v3232)
   t35 = (v3279 ^ v3083)
   t36 = (v3290 ^ v3283)
   t37 = concat(0x0, ((v3304 == 0) ? 0x1 : 0x0))
   t38 = (v3348 ^ v3346)
   t39 = (v3350 * v3346)
   t40 = (v3361 >> 0x3c)
   t41 = (v3370 >> 0x20)
   t42 = (v3372 >> (zext<64>(extract<7:0>(v3363)) & 0x3f))
   t43 = (v3388 ^ v3386)
   t44 = (v3390 * v3386)
   t45 = (v3401 >> 0x3c)
   t46 = (v3410 >> 0x20)
   t47 = (v3412 >> (zext<64>(extract<7:0>(v3403)) & 0x3f))
   t48 = (v3379 ^ v3357)
   t49 = (v3426 * v3346)
   t50 = (v3419 ^ v3397)
   t51 = (v3437 * v3386)
   t52 = (v3433 ^ v3444)
   t53 = (v3457 ^ v3448)
   t54 = (v3468 ^ v3466)
   t55 = (v3483 * v3466)
   t56 = (v3494 >> 0x3c)
   t57 = (v3503 >> 0x20)
   t58 = (v3505 >> (zext<64>(extract<7:0>(v3496)) & 0x3f))
   t59 = (v3512 ^ v3490)
   t60 = (v3519 * v3466)
   t61 = (v3526 ^ v3455)
   t62 = (v3548 ^ v3541)
   t63 = (v3550 | v3459)
   t64 = concat(extract<63:8>(v3459), ((v3577 == 1) ? 0x1 : 0x0))
   t65 = (v3583 ^ v3581)
   t66 = (v3585 * v3581)
   t67 = (v3596 >> 0x3c)
   t68 = (v3605 >> 0x20)
   t69 = (v3607 >> (zext<64>(extract<7:0>(v3598)) & 0x3f))
   t70 = (v3614 ^ v3592)
   t71 = (v3621 * v3581)
   t72 = concat(extract<63:8>(v3459), 0x0)
   t73 = (v3628 ^ v3455)
   t74 = concat(0x0, ((v3654 == 1) ? 0x1 : 0x0))
   t75 = (v3230 | v3689)
   t76 = (v3702 | v3317)
   t77 = (v3709 | v3121)
   t78 = (v3730 * v3723)
   t79 = (v3736 + v3732)
   t80 = (v3738 * v2055)
   t81 = (v3847 * v3930)
   t82 = (v4477 ^ v4475)
   t83 = (v4479 * v4475)
   t84 = (v4490 >> 0x3c)
   t85 = (v4499 >> 0x20)
   t86 = (v4501 >> (zext<64>(extract<7:0>(v4492)) & 0x3f))
   t87 = (v4508 ^ v4486)
   t88 = (v4546 * v4475)
   t89 = (v4559 ^ v4557)
   t90 = (v4561 * v4557)
   t91 = (v4572 >> 0x3c)
   t92 = (v4581 >> 0x20)
   t93 = (v4583 >> (zext<64>(extract<7:0>(v4574)) & 0x3f))
   t94 = (v4590 ^ v4568)
   t95 = (v4597 * v4557)
   t96 = (v4553 ^ v4604)
   t97 = (v4617 ^ v4615)
   t98 = (v4619 * v4615)
   t99 = (v4630 >> 0x3c)
  t100 = (v4639 >> 0x20)
  t101 = (v4641 >> (zext<64>(extract<7:0>(v4632)) & 0x3f))
  t102 = (v4655 ^ v4608)
  t103 = (v4648 ^ v4626)
  t104 = (v4677 * v4615)
  t105 = (v4684 ^ v4604)
  t106 = (v4695 ^ v4688)
  t107 = (v4755 | v4697)
  t108 = concat(extract<63:8>(v4697), ((v4762 == 1) ? 0x1 : 0x0))
  t109 = (v4768 ^ v4766)
  t110 = (v4770 * v4766)
  t111 = (v4781 >> 0x3c)
  t112 = (v4790 >> 0x20)
  t113 = (v4792 >> (zext<64>(extract<7:0>(v4783)) & 0x3f))
  t114 = (v4799 ^ v4777)
  t115 = (v4806 * v4766)
  t116 = concat(0x0, (0x1 & ((v4762 == 1) ? 0x1 : 0x0)))
  t117 = zext<?>(v4824)
  t118 = (v4813 ^ v4604)
  t119 = (v4834 ^ v4827)
  t120 = concat(0x0, ((v4848 == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v4855)
  t122 = (v3845 ^ v4858)
  t123 = (v4860 * v4858)
  t124 = (v4871 >> 0x3c)
  t125 = (v4880 >> 0x20)
  t126 = (v4882 >> (zext<64>(extract<7:0>(v4873)) & 0x3f))
  t127 = zext<?>(v4896)
  t128 = (v4889 ^ v4867)
  t129 = (v4915 * v4858)
  t130 = (v4922 ^ v4604)
  t131 = (v4967 - v4959)
  t132 = (v4977 + v4969)
  t133 = (v4987 | v3103)
  t134 = (v4979 * v4897)
  t135 = (v4959 + v4996)
  t136 = (v5045 - v5037)
  t137 = (v4989 | v3299)
  t138 = concat(0x0, ((v5084 == 1) ? 0x1 : 0x0))
  t139 = (v5097 ^ v5095)
  t140 = (v5099 * v5095)
  t141 = (v5110 >> 0x3c)
  t142 = (v5119 >> 0x20)
  t143 = (v5121 >> (zext<64>(extract<7:0>(v5112)) & 0x3f))
  t144 = (v5128 ^ v5106)
  t145 = (v5135 * v5095)
  t146 = (v5142 ^ v3083)
  t147 = (v5164 - v5037)
  t148 = (v5182 + v5174)
  t149 = (v5194 ^ v5192)
  t150 = (v5196 * v5192)
  t151 = (v5207 >> 0x3c)
  t152 = (v5216 >> 0x20)
  t153 = (v5218 >> (zext<64>(extract<7:0>(v5209)) & 0x3f))
  t154 = (v5249 - v5037)
  t155 = (v5225 ^ v5203)
  t156 = (v5267 * v5192)
  t157 = (v5274 ^ v3455)
  t158 = (v5296 - v5037)
  t159 = (v5349 + v5341)
  t160 = (v5359 + v4996)
  t161 = (v5391 + v5383)
  t162 = (v5430 * v5426)
  t163 = (v5488 * v5428)
  t164 = (v5494 * v5428)
  t165 = (v5490 + v5507)
  t166 = (v5480 - v5507)
  t167 = (v5501 - v5507)
  t168 = (v5519 * v5535)
  t169 = (v5511 + v5537)
  t170 = (v5527 - v5537)
  t171 = (v5618 * v5620)
  t172 = (v5628 * v5626)
  t173 = (v5634 * v5620)
  t174 = (v5630 + v5645)
  t175 = (v5535 | v5505)
  t176 = (v5647 * v5655)
  t177 = (v5622 + v5662)
  t178 = (v5641 - v5662)
  t179 = (v4843 | v4697)
  t180 = (v5734 | v4657)
  t181 = concat(extract<63:8>(v5383), ((v5766 == 0) ? 0x1 : 0x0))
  t182 = concat(extract<63:8>(v5383), (((v5766 == 0) ? 0x1 : 0x0) & 0xe8))
  t183 = zext<?>(v5785)
  t184 = (v5799 * v5726)
  t185 = (v5812 + v5806)
  t186 = (v5848 * v5841)
  t187 = (v5854 + v5850)
  t188 = (v5856 * v3815)
  t189 = zext<?>(v5883)
  t190 = zext<?>(v5891)
  t191 = zext<?>(v5906)
  t192 = zext<?>(v5909)
  t193 = zext<?>(v5917)
  t194 = (v5941 >> 0x16)
  t195 = zext<?>(v5950)
  t196 = zext<?>(v5953)
  t197 = zext<?>(v5961)
  t198 = zext<?>(v5964)
  t199 = concat(0x0, (((~(v5998) & ~(v6002)) == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v6016)
  t201 = zext<?>(v6032)
  t202 = zext<?>(v6041)
  t203 = (v6033 << 0x16)
  t204 = (v5881 >> 0x2c)
  t205 = zext<?>(v6079)
  t206 = concat(0x0, (((~(v6151) & ~(v6155)) == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v6159)
  t208 = zext<?>(v6168)
  t209 = concat(0x0, ((v6189 == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v6193)
  t211 = zext<?>(v6201)
  t212 = zext<?>(v6209)
  t213 = zext<?>(v6218)
  t214 = zext<?>(v6235)
  t215 = (v6244 & v6056)
  t216 = (v6236 << 0x2c)
  t217 = (v6246 | v6253)
  t218 = (v6267 * v6260)
  t219 = (v6260 - v6273)
  t220 = (v6269 - v6273)
  t221 = (v6287 - v6283)
  t222 = (v6295 * v4897)
  t223 = (v6303 + v6283)
  t224 = (v6273 + v6307)
  t225 = -(v6307)
  t226 = (v6789 & 0xffffffffffffff00)
  t227 = (v6805 * v6798)
  t228 = (v6811 * v6813)
  t229 = (v6813 * v6787)
  t230 = (v6819 + v6807)
  t231 = (v6859 * v6787)
  t232 = (v6843 + v6787)
  t233 = (v6861 + v6843)
  t234 = (v6875 * v6877)
  t235 = (v6835 + v6879)
  t236 = (v6865 - v6879)
  t237 = (v6867 - v6879)
  t238 = (v6999 * v3938)
  t239 = (v7005 * v7007)
  t240 = (v7015 * v7007)
  t241 = (v7009 + v7001)
  t242 = (v7022 - v7001)
  t243 = (v7069 + v4926)
  t244 = (v7077 * v7085)
  t245 = (v7102 - v7087)
  t246 = (v7118 + v7110)
  t247 = (v7149 - v7132)
  t248 = (v7142 - v7132)
  t249 = (v7179 + v7171)
  t250 = (v7197 + v7189)
  t251 = (v7230 + v7067)
  t252 = (v7268 + v7266)
  t253 = (v7290 + v5278)
  t254 = (v7326 + v7318)
  t255 = (v7430 * v7085)
  t256 = (v7424 - v7438)
  t257 = (v7450 + v7442)
  t258 = (v7472 + v7464)
  t259 = (v7496 + v7494)
  t260 = (v7510 + v7438)
  t261 = (v7550 + v7542)
  t262 = (v7552 + v6700)
  t263 = (v7734 * v7732)
  t264 = (v7740 >> 0x20)
  t265 = (v7749 >> 0x3c)
  t266 = (v7742 >> (zext<64>(extract<7:0>(v7751)) & 0x3f))
  t267 = (v7758 ^ v7736)
  t268 = (v7767 * v7732)
  t269 = (v7774 ^ v7728)
  t270 = (v7730 << 0x30)
  t271 = (v7785 | v7624)
  t272 = (v7799 * v7778)
  t273 = -(v7801)
  t274 = (v7817 * v7778)
  t275 = (v7823 ^ v7728)
  t276 = (v7825 ^ v7819)
  t277 = (v7839 * v7778)
  t278 = (v7845 - v7841)
  t279 = extract<63:56>(v2048)
  t280 = extract<55:48>(v2048)
  t281 = extract<47:40>(v2048)
  t282 = extract<39:32>(v2048)
  t283 = extract<31:24>(v2048)
  t284 = extract<23:16>(v2048)
  t285 = extract<15:8>(v2048)
  t286 = extract<63:56>(v2050)
  t287 = extract<55:48>(v2050)
  t288 = extract<47:40>(v2050)
  t289 = extract<39:32>(v2050)
  t290 = extract<31:24>(v2050)
  t291 = extract<23:16>(v2050)
  t292 = extract<15:8>(v2050)
  t293 = extract<63:56>(v2054)
  t294 = extract<55:48>(v2054)
  t295 = extract<47:40>(v2054)
  t296 = extract<39:32>(v2054)
  t297 = extract<31:24>(v2054)
  t298 = extract<23:16>(v2054)
  t299 = extract<15:8>(v2054)
  t300 = extract<63:56>(v2058)
  t301 = extract<55:48>(v2058)
  t302 = extract<47:40>(v2058)
  t303 = extract<39:32>(v2058)
  t304 = extract<31:24>(v2058)
  t305 = extract<23:16>(v2058)
  t306 = extract<15:8>(v2058)
  t307 = extract<63:56>(v2056)
  t308 = extract<55:48>(v2056)
  t309 = extract<47:40>(v2056)
  t310 = extract<39:32>(v2056)
  t311 = extract<31:24>(v2056)
  t312 = extract<23:16>(v2056)
  t313 = extract<15:8>(v2056)
  t314 = extract<63:56>(v2051)
  t315 = extract<55:48>(v2051)
  t316 = extract<47:40>(v2051)
  t317 = extract<39:32>(v2051)
  t318 = extract<31:24>(v2051)
  t319 = extract<23:16>(v2051)
  t320 = extract<15:8>(v2051)
  t321 = extract<63:56>(v2053)
  t322 = extract<55:48>(v2053)
  t323 = extract<47:40>(v2053)
  t324 = extract<39:32>(v2053)
  t325 = extract<31:24>(v2053)
  t326 = extract<23:16>(v2053)
  t327 = extract<15:8>(v2053)
  t328 = extract<63:56>(v2055)
  t329 = extract<55:48>(v2055)
  t330 = extract<47:40>(v2055)
  t331 = extract<39:32>(v2055)
  t332 = extract<31:24>(v2055)
  t333 = extract<23:16>(v2055)
  t334 = extract<15:8>(v2055)
  t335 = extract<63:56>(v2057)
  t336 = extract<55:48>(v2057)
  t337 = extract<47:40>(v2057)
  t338 = extract<39:32>(v2057)
  t339 = extract<31:24>(v2057)
  t340 = extract<23:16>(v2057)
  t341 = extract<15:8>(v2057)
  t342 = extract<63:56>(v2403)
  t343 = extract<55:48>(v2403)
  t344 = extract<47:40>(v2403)
  t345 = extract<39:32>(v2403)
  t346 = extract<31:24>(v2403)
  t347 = extract<23:16>(v2403)
  t348 = extract<15:8>(v2403)
  t349 = extract<63:56>(v2059)
  t350 = extract<55:48>(v2059)
  t351 = extract<47:40>(v2059)
  t352 = extract<39:32>(v2059)
  t353 = extract<31:24>(v2059)
  t354 = extract<23:16>(v2059)
  t355 = extract<15:8>(v2059)
  t356 = extract<63:56>(v2049)
  t357 = extract<55:48>(v2049)
  t358 = extract<47:40>(v2049)
  t359 = extract<39:32>(v2049)
  t360 = extract<31:24>(v2049)
  t361 = extract<23:16>(v2049)
  t362 = extract<15:8>(v2049)
  t363 = extract<63:56>(v3103)
  t364 = extract<55:48>(v3103)
  t365 = extract<47:40>(v3103)
  t366 = extract<39:32>(v3103)
  t367 = extract<31:24>(v3103)
  t368 = extract<23:16>(v3103)
  t369 = extract<15:8>(v3103)
  t370 = extract<63:56>(v2792)
  t371 = extract<55:48>(v2792)
  t372 = extract<47:40>(v2792)
  t373 = extract<39:32>(v2792)
  t374 = extract<31:24>(v2792)
  t375 = extract<23:16>(v2792)
  t376 = extract<15:8>(v2792)
  t377 = extract<63:56>(v3083)
  t378 = extract<55:48>(v3083)
  t379 = extract<47:40>(v3083)
  t380 = extract<39:32>(v3083)
  t381 = extract<31:24>(v3083)
  t382 = extract<23:16>(v3083)
  t383 = extract<15:8>(v3083)
  t384 = extract<63:56>(v3212)
  t385 = extract<55:48>(v3212)
  t386 = extract<47:40>(v3212)
  t387 = extract<39:32>(v3212)
  t388 = extract<31:24>(v3212)
  t389 = extract<23:16>(v3212)
  t390 = extract<15:8>(v3212)
  t391 = extract<63:56>(v3299)
  t392 = extract<55:48>(v3299)
  t393 = extract<47:40>(v3299)
  t394 = extract<39:32>(v3299)
  t395 = extract<31:24>(v3299)
  t396 = extract<23:16>(v3299)
  t397 = extract<15:8>(v3299)
  t398 = extract<63:56>(v3333)
  t399 = extract<55:48>(v3333)
  t400 = extract<47:40>(v3333)
  t401 = extract<39:32>(v3333)
  t402 = extract<31:24>(v3333)
  t403 = extract<23:16>(v3333)
  t404 = extract<15:8>(v3333)
  t405 = extract<63:56>(v3455)
  t406 = extract<55:48>(v3455)
  t407 = extract<47:40>(v3455)
  t408 = extract<39:32>(v3455)
  t409 = extract<31:24>(v3455)
  t410 = extract<23:16>(v3455)
  t411 = extract<15:8>(v3455)
  t412 = (v3639 - v3646)
  t413 = extract<63:56>(v3748)
  t414 = extract<55:48>(v3748)
  t415 = extract<47:40>(v3748)
  t416 = extract<39:32>(v3748)
  t417 = extract<31:24>(v3748)
  t418 = extract<23:16>(v3748)
  t419 = extract<15:8>(v3748)
  t420 = extract<63:56>(v3776)
  t421 = extract<55:48>(v3776)
  t422 = extract<47:40>(v3776)
  t423 = extract<39:32>(v3776)
  t424 = extract<31:24>(v3776)
  t425 = extract<23:16>(v3776)
  t426 = extract<15:8>(v3776)
  t427 = extract<63:56>(v3789)
  t428 = extract<55:48>(v3789)
  t429 = extract<47:40>(v3789)
  t430 = extract<39:32>(v3789)
  t431 = extract<31:24>(v3789)
  t432 = extract<23:16>(v3789)
  t433 = extract<15:8>(v3789)
  t434 = extract<63:56>(v3819)
  t435 = extract<55:48>(v3819)
  t436 = extract<47:40>(v3819)
  t437 = extract<39:32>(v3819)
  t438 = extract<31:24>(v3819)
  t439 = extract<23:16>(v3819)
  t440 = extract<15:8>(v3819)
  t441 = extract<63:56>(v3832)
  t442 = extract<55:48>(v3832)
  t443 = extract<47:40>(v3832)
  t444 = extract<39:32>(v3832)
  t445 = extract<31:24>(v3832)
  t446 = extract<23:16>(v3832)
  t447 = extract<15:8>(v3832)
  t448 = extract<63:56>(v3847)
  t449 = extract<55:48>(v3847)
  t450 = extract<47:40>(v3847)
  t451 = extract<39:32>(v3847)
  t452 = extract<31:24>(v3847)
  t453 = extract<23:16>(v3847)
  t454 = extract<15:8>(v3847)
  t455 = extract<63:56>(v3938)
  t456 = extract<55:48>(v3938)
  t457 = extract<47:40>(v3938)
  t458 = extract<39:32>(v3938)
  t459 = extract<31:24>(v3938)
  t460 = extract<23:16>(v3938)
  t461 = extract<15:8>(v3938)
  t462 = extract<63:56>(v4657)
  t463 = extract<55:48>(v4657)
  t464 = extract<47:40>(v4657)
  t465 = extract<39:32>(v4657)
  t466 = extract<31:24>(v4657)
  t467 = extract<23:16>(v4657)
  t468 = extract<15:8>(v4657)
  t469 = extract<63:56>(v4697)
  t470 = extract<55:48>(v4697)
  t471 = extract<47:40>(v4697)
  t472 = extract<39:32>(v4697)
  t473 = extract<31:24>(v4697)
  t474 = extract<23:16>(v4697)
  t475 = extract<15:8>(v4697)
  t476 = extract<31:0>(v4817)
  t477 = (0x1 & ((v4762 == 1) ? 0x1 : 0x0))
  t478 = zext<?>(v4854)
  t479 = (extract<31:0>(v4852) & v4855)
  t480 = extract<63:56>(v4897)
  t481 = extract<55:48>(v4897)
  t482 = extract<47:40>(v4897)
  t483 = extract<39:32>(v4897)
  t484 = extract<31:24>(v4896)
  t485 = extract<23:16>(v4896)
  t486 = extract<15:8>(v4896)
  t487 = extract<63:56>(v4926)
  t488 = extract<55:48>(v4926)
  t489 = extract<47:40>(v4926)
  t490 = extract<39:32>(v4926)
  t491 = extract<31:24>(v4926)
  t492 = extract<23:16>(v4926)
  t493 = extract<15:8>(v4926)
  t494 = extract<63:56>(v5146)
  t495 = extract<55:48>(v5146)
  t496 = extract<47:40>(v5146)
  t497 = extract<39:32>(v5146)
  t498 = extract<31:24>(v5146)
  t499 = extract<23:16>(v5146)
  t500 = extract<15:8>(v5146)
  t501 = extract<63:56>(v5278)
  t502 = extract<55:48>(v5278)
  t503 = extract<47:40>(v5278)
  t504 = extract<39:32>(v5278)
  t505 = extract<31:24>(v5278)
  t506 = extract<23:16>(v5278)
  t507 = extract<15:8>(v5278)
  t508 = extract<63:56>(v5407)
  t509 = extract<55:48>(v5407)
  t510 = extract<47:40>(v5407)
  t511 = extract<39:32>(v5407)
  t512 = extract<31:24>(v5407)
  t513 = extract<23:16>(v5407)
  t514 = extract<15:8>(v5407)
  t515 = extract<63:56>(v5599)
  t516 = extract<55:48>(v5599)
  t517 = extract<47:40>(v5599)
  t518 = extract<39:32>(v5599)
  t519 = extract<31:24>(v5599)
  t520 = extract<23:16>(v5599)
  t521 = extract<15:8>(v5599)
  t522 = extract<63:56>(v5655)
  t523 = extract<55:48>(v5655)
  t524 = extract<47:40>(v5655)
  t525 = extract<39:32>(v5655)
  t526 = extract<31:24>(v5655)
  t527 = extract<23:16>(v5655)
  t528 = extract<15:8>(v5655)
  t529 = (((v5766 == 0) ? 0x1 : 0x0) & 0xe8)
  t530 = zext<?>(v5784)
  t531 = extract<63:56>(v5820)
  t532 = extract<55:48>(v5820)
  t533 = extract<47:40>(v5820)
  t534 = extract<39:32>(v5820)
  t535 = extract<31:24>(v5820)
  t536 = extract<23:16>(v5820)
  t537 = extract<15:8>(v5820)
  t538 = extract<63:56>(v5864)
  t539 = extract<55:48>(v5864)
  t540 = extract<47:40>(v5864)
  t541 = extract<39:32>(v5864)
  t542 = extract<31:24>(v5864)
  t543 = extract<23:16>(v5864)
  t544 = extract<15:8>(v5864)
  t545 = extract<31:0>(v5881)
  t546 = (v5906 & 0x3fffff)
  t547 = (v5891 & 0x3fffff)
  t548 = extract<31:0>(v5943)
  t549 = (v5950 & 0x3fffff)
  t550 = -(v5917)
  t551 = (v5961 & 0x3fffff)
  t552 = -(extract<31:0>(v6004))
  t553 = (0x3fffff & v6032)
  t554 = extract<31:0>(v6063)
  t555 = (v6041 - v6016)
  t556 = (v5964 + extract<31:0>(v6004))
  t557 = -(v6159)
  t558 = (v6168 & 0x3fffff)
  t559 = (extract<31:0>(v6191) & extract<31:0>(v6004))
  t560 = (v6193 | extract<31:0>(v6157))
  t561 = (v6201 + v6079)
  t562 = (v6218 - v6209)
  t563 = extract<63:56>(v6700)
  t564 = extract<55:48>(v6700)
  t565 = extract<47:40>(v6700)
  t566 = extract<39:32>(v6700)
  t567 = extract<31:24>(v6700)
  t568 = extract<23:16>(v6700)
  t569 = extract<15:8>(v6700)
  t570 = extract<63:56>(v6713)
  t571 = extract<55:48>(v6713)
  t572 = extract<47:40>(v6713)
  t573 = extract<39:32>(v6713)
  t574 = extract<31:24>(v6713)
  t575 = extract<23:16>(v6713)
  t576 = extract<15:8>(v6713)
  t577 = extract<63:56>(v5699)
  t578 = extract<55:48>(v5699)
  t579 = extract<47:40>(v5699)
  t580 = extract<39:32>(v5699)
  t581 = extract<31:24>(v5699)
  t582 = extract<23:16>(v5699)
  t583 = extract<15:8>(v5699)
  t584 = extract<63:56>(v6737)
  t585 = extract<55:48>(v6737)
  t586 = extract<47:40>(v6737)
  t587 = extract<39:32>(v6737)
  t588 = extract<31:24>(v6737)
  t589 = extract<23:16>(v6737)
  t590 = extract<15:8>(v6737)
  t591 = extract<63:56>(v6750)
  t592 = extract<55:48>(v6750)
  t593 = extract<47:40>(v6750)
  t594 = extract<39:32>(v6750)
  t595 = extract<31:24>(v6750)
  t596 = extract<23:16>(v6750)
  t597 = extract<15:8>(v6750)
  t598 = extract<63:56>(v6335)
  t599 = extract<55:48>(v6335)
  t600 = extract<47:40>(v6335)
  t601 = extract<39:32>(v6335)
  t602 = extract<31:24>(v6335)
  t603 = extract<23:16>(v6335)
  t604 = extract<15:8>(v6335)
  t605 = extract<63:56>(v6967)
  t606 = extract<55:48>(v6967)
  t607 = extract<47:40>(v6967)
  t608 = extract<39:32>(v6967)
  t609 = extract<31:24>(v6967)
  t610 = extract<23:16>(v6967)
  t611 = extract<15:8>(v6967)
  t612 = extract<63:56>(v6986)
  t613 = extract<55:48>(v6986)
  t614 = extract<47:40>(v6986)
  t615 = extract<39:32>(v6986)
  t616 = extract<31:24>(v6986)
  t617 = extract<23:16>(v6986)
  t618 = extract<15:8>(v6986)
  t619 = extract<63:56>(v7046)
  t620 = extract<55:48>(v7046)
  t621 = extract<47:40>(v7046)
  t622 = extract<39:32>(v7046)
  t623 = extract<31:24>(v7046)
  t624 = extract<23:16>(v7046)
  t625 = extract<15:8>(v7046)
  t626 = extract<63:56>(v7211)
  t627 = extract<55:48>(v7211)
  t628 = extract<47:40>(v7211)
  t629 = extract<39:32>(v7211)
  t630 = extract<31:24>(v7211)
  t631 = extract<23:16>(v7211)
  t632 = extract<15:8>(v7211)
  t633 = extract<63:56>(v7606)
  t634 = extract<55:48>(v7606)
  t635 = extract<47:40>(v7606)
  t636 = extract<39:32>(v7606)
  t637 = extract<31:24>(v7606)
  t638 = extract<23:16>(v7606)
  t639 = extract<15:8>(v7606)
  t640 = extract<63:56>(v7614)
  t641 = extract<55:48>(v7614)
  t642 = extract<47:40>(v7614)
  t643 = extract<39:32>(v7614)
  t644 = extract<31:24>(v7614)
  t645 = extract<23:16>(v7614)
  t646 = extract<15:8>(v7614)
  t647 = extract<63:56>(v7646)
  t648 = extract<55:48>(v7646)
  t649 = extract<47:40>(v7646)
  t650 = extract<39:32>(v7646)
  t651 = extract<31:24>(v7646)
  t652 = extract<23:16>(v7646)
  t653 = extract<15:8>(v7646)
  t654 = extract<63:56>(v7644)
  t655 = extract<55:48>(v7644)
  t656 = extract<47:40>(v7644)
  t657 = extract<39:32>(v7644)
  t658 = extract<31:24>(v7644)
  t659 = extract<23:16>(v7644)
  t660 = extract<15:8>(v7644)
  t661 = extract<7:0>(v7792)
  t662 = (0x2 * extract<7:0>(v7792))
  t663 = (0x3 * extract<7:0>(v7792))
  t664 = (0x4 * extract<7:0>(v7792))
  t665 = (0x5 * extract<7:0>(v7792))
  t666 = (0x6 * extract<7:0>(v7792))
  t667 = (0x7 * extract<7:0>(v7792))
  t668 = (0x8 * extract<7:0>(v7792))
  t669 = (0x9 * extract<7:0>(v7792))
  t670 = (0xa * extract<7:0>(v7792))
  t671 = (0xb * extract<7:0>(v7792))
  t672 = (0xc * extract<7:0>(v7792))
  t673 = (0xd * extract<7:0>(v7792))
  t674 = (0xe * extract<7:0>(v7792))
  t675 = (0xf * extract<7:0>(v7792))
  t676 = (0x10 * extract<7:0>(v7792))
  t677 = (0x11 * extract<7:0>(v7792))
  t678 = (0x12 * extract<7:0>(v7792))
  t679 = (0x13 * extract<7:0>(v7792))
  t680 = (0x14 * extract<7:0>(v7792))
  t681 = (0x15 * extract<7:0>(v7792))
  t682 = (0x16 * extract<7:0>(v7792))
  t683 = (0x17 * extract<7:0>(v7792))
  t684 = (0x18 * extract<7:0>(v7792))
  t685 = (0x19 * extract<7:0>(v7792))
  t686 = (0x1a * extract<7:0>(v7792))
  t687 = (0x1b * extract<7:0>(v7792))
  t688 = (0x1c * extract<7:0>(v7792))
  t689 = (0x1d * extract<7:0>(v7792))
  t690 = (0x1e * extract<7:0>(v7792))
  t691 = (0x1f * extract<7:0>(v7792))
  t692 = (0x20 * extract<7:0>(v7792))
  t693 = (0x21 * extract<7:0>(v7792))
  t694 = (0x22 * extract<7:0>(v7792))
  t695 = (0x23 * extract<7:0>(v7792))
  t696 = (0x24 * extract<7:0>(v7792))
  t697 = (0x25 * extract<7:0>(v7792))
  t698 = (0x26 * extract<7:0>(v7792))
  t699 = (0x27 * extract<7:0>(v7792))
  t700 = (0x28 * extract<7:0>(v7792))
  t701 = (0x29 * extract<7:0>(v7792))
  t702 = (0x2a * extract<7:0>(v7792))
  t703 = (0x2b * extract<7:0>(v7792))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14291d8fb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14209ca42: mov rbp, rsp
    rbp = v2770;

    // 0x14209ca4c: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x14209ca54: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14209ca63: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14209cadd: mov rax, r13
    rax = v2926;

    // 0x14209caf7: add r8, rcx
    r8 = v2958;

    // 0x14209cb08: mov r10, rdi
    r10 = v2792;

    // 0x14209cb0b: xor r10, rdx
    r10 = t1;

    // 0x14209cb0e: imul r10, rdx
    r10 = t2;

    // 0x14209cb12: mov rcx, r10
    rcx = v2996;

    // 0x14209cb15: shr rcx, 0x3c
    rcx = t3;

    // 0x14209cb19: mov rax, r10
    rax = v2996;

    // 0x14209cb1c: shr rax, 0x20
    rax = t4;

    // 0x14209cb20: shr rax, cl
    rax = t5;

    // 0x14209cb23: xor rax, r10
    rax = t6;

    // 0x14209cb30: mov r11, rdi
    r11 = v2792;

    // 0x14209cb33: xor r11, r10
    r11 = t7;

    // 0x14209cb36: imul r11, r10
    r11 = t8;

    // 0x14209cb3a: mov rcx, r11
    rcx = v3043;

    // 0x14209cb3d: shr rcx, 0x3c
    rcx = t9;

    // 0x14209cb41: mov rsi, r11
    rsi = v3043;

    // 0x14209cb44: shr rsi, 0x20
    rsi = t10;

    // 0x14209cb48: shr rsi, cl
    rsi = t11;

    // 0x14209cb4b: imul rax, rdx
    rax = t12;

    // 0x14209cb4f: xor rsi, r11
    rsi = t13;

    // 0x14209cb52: imul rsi, r10
    rsi = t14;

    // 0x14209cb56: xor rax, rsi
    rax = t15;

    // 0x14209cb66: xor rcx, rax
    rcx = t16;

    // 0x14209cb6d: setne r11b
    r11 = t17;

    // 0x14209cb7f: mov rdx, rdi
    rdx = v2792;

    // 0x14209cb82: xor rdx, rax
    rdx = t18;

    // 0x14209cb85: imul rdx, rax
    rdx = t19;

    // 0x14209cb89: mov rcx, rdx
    rcx = v3145;

    // 0x14209cb8c: shr rcx, 0x3c
    rcx = t20;

    // 0x14209cb90: mov r10, rdx
    r10 = v3145;

    // 0x14209cb93: shr r10, 0x20
    r10 = t21;

    // 0x14209cb97: shr r10, cl
    r10 = t22;

    // 0x14209cb9a: xor r10, rdx
    r10 = t23;

    // 0x14209cb9d: imul r10, rax
    r10 = t24;

    // 0x14209cba1: xor r10, rsi
    r10 = t25;

    // 0x14209cbb5: xor rax, r10
    rax = t26;

    // 0x14209cbbc: setne r15b
    r15 = t27;

    // 0x14209cbca: mov rdx, rdi
    rdx = v2792;

    // 0x14209cbcd: xor rdx, rax
    rdx = t28;

    // 0x14209cbd0: imul rdx, rax
    rdx = t29;

    // 0x14209cbd4: mov rcx, rdx
    rcx = v3243;

    // 0x14209cbd7: shr rcx, 0x3c
    rcx = t30;

    // 0x14209cbdb: mov r10, rdx
    r10 = v3243;

    // 0x14209cbde: shr r10, 0x20
    r10 = t31;

    // 0x14209cbe2: shr r10, cl
    r10 = t32;

    // 0x14209cbe5: xor r10, rdx
    r10 = t33;

    // 0x14209cbe8: imul r10, rax
    r10 = t34;

    // 0x14209cbec: xor r10, rsi
    r10 = t35;

    // 0x14209cbfc: xor rax, r10
    rax = t36;

    // 0x14209cc03: setne r9b
    r9 = t37;

    // 0x14209cc14: mov r8, r14
    r8 = v2807;

    // 0x14209cc1a: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14209cc33: mov rdx, rsi
    rdx = v3333;

    // 0x14209cc36: xor rdx, r12
    rdx = t38;

    // 0x14209cc39: imul rdx, r12
    rdx = t39;

    // 0x14209cc3d: mov rcx, rdx
    rcx = v3357;

    // 0x14209cc40: shr rcx, 0x3c
    rcx = t40;

    // 0x14209cc44: mov r14, rdx
    r14 = v3357;

    // 0x14209cc47: shr r14, 0x20
    r14 = t41;

    // 0x14209cc4b: shr r14, cl
    r14 = t42;

    // 0x14209cc58: mov rax, rsi
    rax = v3333;

    // 0x14209cc5b: xor rax, rdi
    rax = t43;

    // 0x14209cc5e: imul rax, rdi
    rax = t44;

    // 0x14209cc62: mov rcx, rax
    rcx = v3397;

    // 0x14209cc65: shr rcx, 0x3c
    rcx = t45;

    // 0x14209cc69: mov r10, rax
    r10 = v3397;

    // 0x14209cc6c: shr r10, 0x20
    r10 = t46;

    // 0x14209cc70: shr r10, cl
    r10 = t47;

    // 0x14209cc73: xor r14, rdx
    r14 = t48;

    // 0x14209cc76: imul r14, r12
    r14 = t49;

    // 0x14209cc7a: xor r10, rax
    r10 = t50;

    // 0x14209cc7d: imul r10, rdi
    r10 = t51;

    // 0x14209cc81: xor r14, r10
    r14 = t52;

    // 0x14209cc84: mov rdi, r10
    rdi = v3444;

    // 0x14209cc91: xor rax, r14
    rax = t53;

    // 0x14209cc9e: mov r10, rsi
    r10 = v3333;

    // 0x14209cca1: mov r12, rsi
    r12 = v3333;

    // 0x14209ccab: xor r10, rdx
    r10 = t54;

    // 0x14209ccae: imul r10, rdx
    r10 = t55;

    // 0x14209ccb2: mov rcx, r10
    rcx = v3490;

    // 0x14209ccb5: shr rcx, 0x3c
    rcx = t56;

    // 0x14209ccb9: mov r14, r10
    r14 = v3490;

    // 0x14209ccbc: shr r14, 0x20
    r14 = t57;

    // 0x14209ccc0: shr r14, cl
    r14 = t58;

    // 0x14209ccc3: xor r14, r10
    r14 = t59;

    // 0x14209ccc6: imul r14, rdx
    r14 = t60;

    // 0x14209ccce: xor r14, rdi
    r14 = t61;

    // 0x14209ccdb: xor rcx, r14
    rcx = t62;

    // 0x14209cce8: or rcx, rax
    rcx = t63;

    // 0x14209cceb: sete al
    rax = t64;

    // 0x14209ccf8: mov r10, r12
    r10 = v3470;

    // 0x14209ccfb: xor r10, rdx
    r10 = t65;

    // 0x14209ccfe: imul r10, rdx
    r10 = t66;

    // 0x14209cd02: mov rcx, r10
    rcx = v3592;

    // 0x14209cd05: shr rcx, 0x3c
    rcx = t67;

    // 0x14209cd09: mov r14, r10
    r14 = v3592;

    // 0x14209cd0c: shr r14, 0x20
    r14 = t68;

    // 0x14209cd10: shr r14, cl
    r14 = t69;

    // 0x14209cd13: xor r14, r10
    r14 = t70;

    // 0x14209cd16: imul r14, rdx
    r14 = t71;

    // 0x14209cd1a: and al, bl
    rax = t72;

    // 0x14209cd1c: xor r14, rdi
    r14 = t73;

    // 0x14209cd31: sete cl
    rcx = t74;

    // 0x14209cd50: or r15, rax
    r15 = t75;

    // 0x14209cd53: or r15, r9
    r15 = t76;

    // 0x14209cd56: or r15, r11
    r15 = t77;

    // 0x14209cd59: or r15, rcx
    r15 = v3716;

    // 0x14209cd66: imul rax, r15
    rax = t78;

    // 0x14209cd74: add rcx, rax
    rcx = t79;

    // 0x14209cd77: mov rax, qword ptr [rbp - 0xa8]
    rax = v2673;

    // 0x14209cd7e: imul rcx, qword ptr [rax + 0x100]
    rcx = t80;

    // 0x14209cd8d: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x14209cd94: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x14209cd9c: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x14209cdaf: mov rdi, qword ptr [rax + 0xa8]
    rdi = v2315;

    // 0x14209cdb6: mov r15, qword ptr [rax + 0xf0]
    r15 = v2406;

    // 0x14209cdbd: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x14209cdcb: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x14209cdd9: mov r11, qword ptr [rax + 0x158]
    r11 = v2059;

    // 0x14209cde0: mov rdx, qword ptr [rax + 0x170]
    rdx = v2049;

    // 0x14209cdf8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2966;

    // 0x14209ce11: mov r12, r8
    r12 = v3329;

    // 0x14209ce27: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2911;

    // 0x14209ce2f: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2794;

    // 0x14209ce39: add rax, rcx
    rax = v3914;

    // 0x14209ce46: imul rdx, rcx
    rdx = t81;

    // 0x14209ce54: add rdx, qword ptr [rcx + rax]
    rdx = v3932;

    // 0x14209ce73: mov rcx, rdx
    rcx = v3968;

    // 0x14209ce76: mov r10, rdx
    r10 = v3968;

    // 0x14209ce94: add rax, rdx
    rax = v4002;

    // 0x14209cec9: add r8, rax
    r8 = v4073;

    // 0x14209cef3: mov rsi, r15
    rsi = v3817;

    // 0x14209cef6: xor rsi, rdx
    rsi = v4116;

    // 0x14209cefd: mov rcx, rsi
    rcx = v4127;

    // 0x14209cf04: mov rax, rsi
    rax = v4127;

    // 0x14209cf18: mov r9, r15
    r9 = v3817;

    // 0x14209cf1b: xor r9, rdi
    r9 = v4156;

    // 0x14209cf22: mov rcx, r9
    rcx = v4167;

    // 0x14209cf29: mov r10, r9
    r10 = v4167;

    // 0x14209cf5b: mov rdi, r15
    rdi = v3817;

    // 0x14209cf5e: xor rdi, rsi
    rdi = v4235;

    // 0x14209cf65: mov rcx, rdi
    rcx = v4246;

    // 0x14209cf6c: mov r9, rdi
    r9 = v4246;

    // 0x14209cf97: mov r9, r15
    r9 = v3817;

    // 0x14209cfa1: xor r9, rdi
    r9 = v4302;

    // 0x14209cfa8: mov rcx, r9
    rcx = v4324;

    // 0x14209cfaf: mov r10, r9
    r10 = v4324;

    // 0x14209cfe3: mov r9, r15
    r9 = v3817;

    // 0x14209cfe6: xor r9, rsi
    r9 = v4396;

    // 0x14209cfed: mov rcx, r9
    rcx = v4407;

    // 0x14209cff4: mov r10, r9
    r10 = v4407;

    // 0x14209d01a: mov r10, rcx
    r10 = v4471;

    // 0x14209d027: mov rsi, r11
    rsi = v3845;

    // 0x14209d02a: xor rsi, rax
    rsi = t82;

    // 0x14209d02d: imul rsi, rax
    rsi = t83;

    // 0x14209d031: mov rcx, rsi
    rcx = v4486;

    // 0x14209d034: shr rcx, 0x3c
    rcx = t84;

    // 0x14209d038: mov r9, rsi
    r9 = v4486;

    // 0x14209d03b: shr r9, 0x20
    r9 = t85;

    // 0x14209d03f: shr r9, cl
    r9 = t86;

    // 0x14209d05a: xor r9, rsi
    r9 = t87;

    // 0x14209d05d: imul r9, rax
    r9 = t88;

    // 0x14209d06b: mov rdi, r11
    rdi = v3845;

    // 0x14209d06e: xor rdi, rsi
    rdi = t89;

    // 0x14209d071: imul rdi, rsi
    rdi = t90;

    // 0x14209d075: mov rcx, rdi
    rcx = v4568;

    // 0x14209d078: shr rcx, 0x3c
    rcx = t91;

    // 0x14209d07c: mov rax, rdi
    rax = v4568;

    // 0x14209d07f: shr rax, 0x20
    rax = t92;

    // 0x14209d083: shr rax, cl
    rax = t93;

    // 0x14209d086: xor rax, rdi
    rax = t94;

    // 0x14209d089: imul rax, rsi
    rax = t95;

    // 0x14209d08d: xor r9, rax
    r9 = t96;

    // 0x14209d09a: mov rdi, r11
    rdi = v3845;

    // 0x14209d09d: xor rdi, rsi
    rdi = t97;

    // 0x14209d0a0: imul rdi, rsi
    rdi = t98;

    // 0x14209d0a4: mov rcx, rdi
    rcx = v4626;

    // 0x14209d0a7: shr rcx, 0x3c
    rcx = t99;

    // 0x14209d0ab: mov r8, rdi
    r8 = v4626;

    // 0x14209d0ae: shr r8, 0x20
    r8 = t100;

    // 0x14209d0b2: shr r8, cl
    r8 = t101;

    // 0x14209d0bf: xor rcx, r9
    rcx = t102;

    // 0x14209d0c2: mov r14, rcx
    r14 = v4657;

    // 0x14209d0cc: xor r8, rdi
    r8 = t103;

    // 0x14209d0cf: imul r8, rsi
    r8 = t104;

    // 0x14209d0d3: xor r8, rax
    r8 = t105;

    // 0x14209d0e0: xor rsi, r8
    rsi = t106;

    // 0x14209d106: sub rbx, rdx
    rbx = v4741;

    // 0x14209d109: imul rbx, rcx
    rbx = v4743;

    // 0x14209d10d: mov rcx, r14
    rcx = v4664;

    // 0x14209d110: or rcx, rsi
    rcx = t107;

    // 0x14209d113: sete sil
    rsi = t108;

    // 0x14209d121: mov r8, r11
    r8 = v3845;

    // 0x14209d124: xor r8, rdi
    r8 = t109;

    // 0x14209d127: imul r8, rdi
    r8 = t110;

    // 0x14209d12b: mov rcx, r8
    rcx = v4777;

    // 0x14209d12e: shr rcx, 0x3c
    rcx = t111;

    // 0x14209d132: mov r10, r8
    r10 = v4777;

    // 0x14209d135: shr r10, 0x20
    r10 = t112;

    // 0x14209d139: shr r10, cl
    r10 = t113;

    // 0x14209d13c: xor r10, r8
    r10 = t114;

    // 0x14209d13f: imul r10, rdi
    r10 = t115;

    // 0x14209d143: and r9b, sil
    r9 = t116;

    // 0x14209d146: mov esi, r9d
    rsi = t117;

    // 0x14209d149: xor r10, rax
    r10 = t118;

    // 0x14209d158: xor r14, r10
    r14 = t119;

    // 0x14209d15b: sete cl
    rcx = t120;

    // 0x14209d15e: mov r8, rcx
    r8 = v4850;

    // 0x14209d161: movzx esi, sil
    rsi = t121;

    // 0x14209d16f: xor r11, rdi
    r11 = t122;

    // 0x14209d172: imul r11, rdi
    r11 = t123;

    // 0x14209d176: mov rcx, r11
    rcx = v4867;

    // 0x14209d179: shr rcx, 0x3c
    rcx = t124;

    // 0x14209d17d: mov r10, r11
    r10 = v4867;

    // 0x14209d180: shr r10, 0x20
    r10 = t125;

    // 0x14209d184: shr r10, cl
    r10 = t126;

    // 0x14209d187: and r8d, esi
    r8 = t127;

    // 0x14209d18e: xor r10, r11
    r10 = t128;

    // 0x14209d191: imul r10, rdi
    r10 = t129;

    // 0x14209d195: xor r10, rax
    r10 = t130;

    // 0x14209d19f: mov rax, qword ptr [rbp - 0x30]
    rax = v3763;

    // 0x14209d1a3: lea r13, [rdx + rax]
    r13 = v4944;

    // 0x14209d1ae: add rdx, rbx
    rdx = v4751;

    // 0x14209d1b1: mov rcx, r10
    rcx = v4926;

    // 0x14209d1b4: sub rcx, rdx
    rcx = t131;

    // 0x14209d1c1: add rax, rcx
    rax = t132;

    // 0x14209d1c4: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3212;

    // 0x14209d1c8: or rdi, qword ptr [rbp - 0x28]
    rdi = t133;

    // 0x14209d1cc: imul rax, r8
    rax = t134;

    // 0x14209d1d0: mov rsi, r12
    rsi = v3879;

    // 0x14209d1e4: mov r9, qword ptr [rbp - 0x90]
    r9 = v2849;

    // 0x14209d1ee: add rdx, rax
    rdx = t135;

    // 0x14209d1fb: sub r11, rdx
    r11 = t136;

    // 0x14209d20b: or rdi, qword ptr [rbp - 0x50]
    rdi = t137;

    // 0x14209d20f: sete cl
    rcx = t138;

    // 0x14209d21f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2792;

    // 0x14209d223: xor rdi, rsi
    rdi = t139;

    // 0x14209d226: imul rdi, rsi
    rdi = t140;

    // 0x14209d22a: mov rcx, rdi
    rcx = v5106;

    // 0x14209d22d: shr rcx, 0x3c
    rcx = t141;

    // 0x14209d231: mov r8, rdi
    r8 = v5106;

    // 0x14209d234: shr r8, 0x20
    r8 = t142;

    // 0x14209d238: shr r8, cl
    r8 = t143;

    // 0x14209d23b: xor r8, rdi
    r8 = t144;

    // 0x14209d23e: imul r8, rsi
    r8 = t145;

    // 0x14209d242: xor r8, qword ptr [rbp - 0x70]
    r8 = t146;

    // 0x14209d24a: mov rcx, r8
    rcx = v5146;

    // 0x14209d24d: sub rcx, rdx
    rcx = t147;

    // 0x14209d250: sub rcx, r11
    rcx = v5166;

    // 0x14209d25d: add rdi, rcx
    rdi = t148;

    // 0x14209d26a: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3333;

    // 0x14209d271: xor r10, rsi
    r10 = t149;

    // 0x14209d274: imul r10, rsi
    r10 = t150;

    // 0x14209d278: mov rcx, r10
    rcx = v5203;

    // 0x14209d27b: shr rcx, 0x3c
    rcx = t151;

    // 0x14209d27f: mov r12, r10
    r12 = v5203;

    // 0x14209d282: shr r12, 0x20
    r12 = t152;

    // 0x14209d286: shr r12, cl
    r12 = t153;

    // 0x14209d2a2: sub r8, rdx
    r8 = t154;

    // 0x14209d2a5: sub r8, rcx
    r8 = v5251;

    // 0x14209d2a8: xor r12, r10
    r12 = t155;

    // 0x14209d2ab: imul r12, rsi
    r12 = t156;

    // 0x14209d2af: xor r12, qword ptr [rbp - 0x48]
    r12 = t157;

    // 0x14209d2b7: mov rsi, r12
    rsi = v5278;

    // 0x14209d2ba: sub rsi, rdx
    rsi = t158;

    // 0x14209d2bd: sub rsi, r11
    rsi = v5298;

    // 0x14209d2c0: sub rsi, rdi
    rsi = v5306;

    // 0x14209d2cb: mov r10, rdx
    r10 = v5322;

    // 0x14209d2d2: sub rsi, r8
    rsi = v5314;

    // 0x14209d2df: add rdx, rsi
    rdx = t159;

    // 0x14209d2e5: add rbx, rax
    rbx = t160;

    // 0x14209d2e8: add rbx, rcx
    rbx = v5367;

    // 0x14209d2eb: add rbx, r8
    rbx = v5375;

    // 0x14209d2f8: add rax, rbx
    rax = t161;

    // 0x14209d2fb: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3662;

    // 0x14209d306: add rax, rdx
    rax = v5393;

    // 0x14209d317: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3776;

    // 0x14209d31b: mov rax, rdi
    rax = v5428;

    // 0x14209d31e: imul rax, r11
    rax = t162;

    // 0x14209d322: mov r8, qword ptr [rbp - 0x98]
    r8 = v3879;

    // 0x14209d332: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3864;

    // 0x14209d339: mov rdx, r15
    rdx = v5455;

    // 0x14209d34d: add rdx, rax
    rdx = v5432;

    // 0x14209d350: add rcx, rax
    rcx = v5432;

    // 0x14209d35d: imul rax, rdi
    rax = t163;

    // 0x14209d364: imul r11, rdi
    r11 = t164;

    // 0x14209d368: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4723;

    // 0x14209d36c: imul rdx, rdi
    rdx = v5472;

    // 0x14209d370: add rax, rdx
    rax = t165;

    // 0x14209d373: sub rcx, rdx
    rcx = t166;

    // 0x14209d376: sub r11, rdx
    r11 = t167;

    // 0x14209d379: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4897;

    // 0x14209d37d: imul rcx, rdx
    rcx = t168;

    // 0x14209d381: add rax, rcx
    rax = t169;

    // 0x14209d384: sub r11, rcx
    r11 = t170;

    // 0x14209d387: mov rcx, rsi
    rcx = v5401;

    // 0x14209d38a: or rcx, r10
    rcx = v5328;

    // 0x14209d391: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5055;

    // 0x14209d395: or rsi, r9
    rsi = v5088;

    // 0x14209d398: or rsi, rcx
    rsi = v5559;

    // 0x14209d39f: mov r10, rsi
    r10 = v5586;

    // 0x14209d3a2: add r11, rax
    r11 = v5541;

    // 0x14209d3b3: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3789;

    // 0x14209d3b7: imul rax, rsi
    rax = t171;

    // 0x14209d3c5: mov rcx, rsi
    rcx = v5620;

    // 0x14209d3c8: imul rcx, r13
    rcx = t172;

    // 0x14209d3cf: imul r13, rsi
    r13 = t173;

    // 0x14209d3d3: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3802;

    // 0x14209d3da: add rcx, rsi
    rcx = t174;

    // 0x14209d3dd: or rdx, rdi
    rdx = t175;

    // 0x14209d3e0: imul rcx, rdx
    rcx = t176;

    // 0x14209d3e4: mov rdi, rdx
    rdi = v5655;

    // 0x14209d3eb: add rax, rcx
    rax = t177;

    // 0x14209d3ee: sub r13, rcx
    r13 = t178;

    // 0x14209d3f5: add r13, rax
    r13 = v5679;

    // 0x14209d415: or r14, qword ptr [rbp - 0xb8]
    r14 = t179;

    // 0x14209d42e: or r14, qword ptr [rbp - 0xc0]
    r14 = t180;

    // 0x14209d435: setne bl
    rbx = t181;

    // 0x14209d438: or bl, sil
    rbx = t181;

    // 0x14209d43b: and bl, dl
    rbx = t182;

    // 0x14209d43d: movzx edx, bl
    rdx = t183;

    // 0x14209d444: or rdx, r10
    rdx = v5786;

    // 0x14209d447: imul rdx, rcx
    rdx = t184;

    // 0x14209d458: add rcx, rdx
    rcx = t185;

    // 0x14209d45f: mov rax, r10
    rax = v5597;

    // 0x14209d462: or rax, rdi
    rax = v5666;

    // 0x14209d46f: imul rcx, rax
    rcx = t186;

    // 0x14209d47d: add rax, rcx
    rax = t187;

    // 0x14209d480: imul rax, qword ptr [rbp - 0x60]
    rax = t188;

    // 0x14209d48c: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3832;

    // 0x14209d493: or eax, r11d
    rax = t189;

    // 0x14209d496: lea r10d, [r15 + r11]
    r10 = t190;

    // 0x14209d49a: mov edx, r10d
    rdx = t190;

    // 0x14209d4a5: mov ebx, r11d
    rbx = t191;

    // 0x14209d4a8: and ebx, ecx
    rbx = t192;

    // 0x14209d4aa: and edx, ecx
    rdx = t193;

    // 0x14209d4af: mov r14, r15
    r14 = v5455;

    // 0x14209d4b6: mov r9, r11
    r9 = v5881;

    // 0x14209d4b9: shr r9, 0x16
    r9 = t194;

    // 0x14209d4bd: mov edi, r9d
    rdi = t195;

    // 0x14209d4c0: and edi, ecx
    rdi = t196;

    // 0x14209d4c2: lea esi, [r14 + r9]
    rsi = t197;

    // 0x14209d4c6: or r9d, r14d
    r9 = t198;

    // 0x14209d4d7: seta bl
    rbx = t199;

    // 0x14209d4da: add esi, r8d
    rsi = t197;

    // 0x14209d4dd: mov edx, esi
    rdx = t197;

    // 0x14209d4df: and edx, ecx
    rdx = t200;

    // 0x14209d4e4: sub esi, ebx
    rsi = t201;

    // 0x14209d4e6: and ecx, esi
    rcx = t202;

    // 0x14209d4e8: shl rsi, 0x16
    rsi = t203;

    // 0x14209d4ec: or r10, rsi
    r10 = v6049;

    // 0x14209d4ef: shr r11, 0x2c
    r11 = t204;

    // 0x14209d4fa: or esi, r11d
    rsi = t205;

    // 0x14209d51d: seta al
    rax = t206;

    // 0x14209d520: add r9d, ebx
    r9 = t207;

    // 0x14209d523: neg r9d
    r9 = t208;

    // 0x14209d52f: sete cl
    rcx = t209;

    // 0x14209d532: and ecx, ebx
    rcx = t210;

    // 0x14209d534: or ecx, eax
    rcx = t211;

    // 0x14209d536: add ecx, esi
    rcx = t212;

    // 0x14209d538: add r15d, r11d
    r15 = t213;

    // 0x14209d53b: add r15d, edi
    r15 = t213;

    // 0x14209d53e: sub r15d, ecx
    r15 = t214;

    // 0x14209d54b: and rax, r10
    rax = t215;

    // 0x14209d54e: shl r15, 0x2c
    r15 = t216;

    // 0x14209d552: or rax, r15
    rax = t217;

    // 0x14209d55f: imul r9, rax
    r9 = t218;

    // 0x14209d563: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3333;

    // 0x14209d56a: sub rax, rcx
    rax = t219;

    // 0x14209d56d: imul rax, qword ptr [rbp - 0x18]
    rax = v6275;

    // 0x14209d572: sub r9, rcx
    r9 = t220;

    // 0x14209d575: sub r9, rax
    r9 = t221;

    // 0x14209d578: imul r9, qword ptr [rbp - 0x10]
    r9 = t222;

    // 0x14209d57d: add r9, rax
    r9 = t223;

    // 0x14209d580: add rcx, r9
    rcx = t224;

    // 0x14209d583: neg r9
    r9 = t225;

    // 0x14209d58b: add r9, rcx
    r9 = v6315;

    // 0x14209d598: mov r14, qword ptr [rbp - 0x98]
    r14 = v3879;

    // 0x14209d5a2: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3817;

    // 0x14209d5a9: mov rcx, rsi
    rcx = v6354;

    // 0x14209d5bc: or r12, qword ptr [rbp - 0x100]
    r12 = v3689;

    // 0x14209d5c3: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3662;

    // 0x14209d5ca: mov r15, qword ptr [rbp - 0x90]
    r15 = v5088;

    // 0x14209d5d1: or rcx, r15
    rcx = v6385;

    // 0x14209d5d4: or r12, rcx
    r12 = v6376;

    // 0x14209d5d7: imul r12, rdx
    r12 = v6368;

    // 0x14209d5ed: mov r11, rsi
    r11 = v6354;

    // 0x14209d5fa: mov rsi, rbx
    rsi = v6423;

    // 0x14209d5fd: xor rsi, rdx
    rsi = v6427;

    // 0x14209d604: mov rcx, rsi
    rcx = v6438;

    // 0x14209d60b: mov rax, rsi
    rax = v6438;

    // 0x14209d622: mov r8, rbx
    r8 = v6423;

    // 0x14209d625: xor r8, rdi
    r8 = v6474;

    // 0x14209d62c: mov rcx, r8
    rcx = v6485;

    // 0x14209d633: mov rsi, r8
    rsi = v6485;

    // 0x14209d655: mov rdi, rbx
    rdi = v6423;

    // 0x14209d658: xor rdi, rdx
    rdi = v6536;

    // 0x14209d65f: mov rcx, rdi
    rcx = v6547;

    // 0x14209d666: mov r8, rdi
    r8 = v6547;

    // 0x14209d694: or rdx, rcx
    rdx = v6578;

    // 0x14209d6a1: xor rbx, rsi
    rbx = v6619;

    // 0x14209d6a8: mov rcx, rbx
    rcx = v6628;

    // 0x14209d6af: mov rdi, rbx
    rdi = v6628;

    // 0x14209d6d2: or rax, rdx
    rax = v6612;

    // 0x14209d6d5: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x14209d6dc: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5407;

    // 0x14209d6e4: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5599;

    // 0x14209d6f2: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5820;

    // 0x14209d6fb: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5864;

    // 0x14209d71b: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3819;

    // 0x14209d722: mov rax, rdi
    rax = v6787;

    // 0x14209d725: and rax, 0xffffffffffffff00
    rax = t226;

    // 0x14209d72b: or rsi, rax
    rsi = v6791;

    // 0x14209d738: imul rcx, rsi
    rcx = t227;

    // 0x14209d73c: mov rax, rsi
    rax = v6798;

    // 0x14209d749: imul rax, rdx
    rax = t228;

    // 0x14209d74d: imul rdx, rdi
    rdx = t229;

    // 0x14209d751: add rdx, rcx
    rdx = t230;

    // 0x14209d75c: add rax, rdx
    rax = v6815;

    // 0x14209d75f: sub rcx, rdx
    rcx = v6807;

    // 0x14209d762: add r11, rcx
    r11 = v6843;

    // 0x14209d76f: imul rdx, rdi
    rdx = t231;

    // 0x14209d773: lea rsi, [rcx + rdi]
    rsi = t232;

    // 0x14209d777: add rdx, rcx
    rdx = t233;

    // 0x14209d77a: mov rcx, r11
    rcx = v6851;

    // 0x14209d77d: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5655;

    // 0x14209d781: imul rcx, rdi
    rcx = t234;

    // 0x14209d785: add rax, rcx
    rax = t235;

    // 0x14209d788: sub rsi, rcx
    rsi = t236;

    // 0x14209d78b: sub rdx, rcx
    rdx = t237;

    // 0x14209d78e: mov rcx, rsi
    rcx = v6891;

    // 0x14209d791: mov r9, qword ptr [rbp - 0x28]
    r9 = v5055;

    // 0x14209d799: add rax, rcx
    rax = v6883;

    // 0x14209d79c: sub rdx, rcx
    rdx = v6899;

    // 0x14209d79f: sub rsi, rcx
    rsi = v6891;

    // 0x14209d7a2: mov r10, r15
    r10 = v6385;

    // 0x14209d7a9: add rax, rdx
    rax = v6915;

    // 0x14209d7ac: sub rsi, rdx
    rsi = v6931;

    // 0x14209d7af: mov r11, qword ptr [rbp - 0x48]
    r11 = v5559;

    // 0x14209d7b7: add rsi, rax
    rsi = v6945;

    // 0x14209d7c2: mov rax, qword ptr [rbp - 0x118]
    rax = v3748;

    // 0x14209d7d1: mov rsi, rdi
    rsi = v6877;

    // 0x14209d7d4: imul rsi, qword ptr [rbp - 0x80]
    rsi = t238;

    // 0x14209d7e3: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3847;

    // 0x14209d7ea: imul rax, rcx
    rax = t239;

    // 0x14209d7fb: imul rdx, rcx
    rdx = t240;

    // 0x14209d7ff: add rax, rsi
    rax = t241;

    // 0x14209d802: sub rdx, rsi
    rdx = t242;

    // 0x14209d80a: add rdx, rax
    rdx = v7026;

    // 0x14209d81f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3763;

    // 0x14209d826: add rax, qword ptr [rbp - 0xf8]
    rax = t243;

    // 0x14209d82d: mov r15, qword ptr [rbp - 0x10]
    r15 = v4897;

    // 0x14209d831: imul rax, r15
    rax = t244;

    // 0x14209d842: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2794;

    // 0x14209d84c: sub rcx, rax
    rcx = t245;

    // 0x14209d859: add rdx, rcx
    rdx = t246;

    // 0x14209d860: add rdx, rax
    rdx = v7087;

    // 0x14209d87a: sub rcx, rdx
    rcx = t247;

    // 0x14209d881: sub rax, rdx
    rax = t248;

    // 0x14209d884: sub rax, rcx
    rax = v7163;

    // 0x14209d891: add rsi, rax
    rsi = t249;

    // 0x14209d894: add rcx, rdx
    rcx = v7132;

    // 0x14209d8a1: add rax, rcx
    rax = t250;

    // 0x14209d8a8: add rax, rsi
    rax = v7199;

    // 0x14209d8b3: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5146;

    // 0x14209d8b7: add rsi, rdi
    rsi = t251;

    // 0x14209d8d7: sub rsi, rdx
    rsi = v7232;

    // 0x14209d8da: mov rdi, rsi
    rdi = v7258;

    // 0x14209d8e7: add rsi, rdi
    rsi = t252;

    // 0x14209d8ee: sub rcx, rdx
    rcx = v7240;

    // 0x14209d8f1: sub rcx, rsi
    rcx = v7282;

    // 0x14209d8fc: add rcx, qword ptr [rbp - 0x68]
    rcx = t253;

    // 0x14209d900: sub rcx, rax
    rcx = v7310;

    // 0x14209d90d: add rdi, rcx
    rdi = t254;

    // 0x14209d918: add rsi, rdx
    rsi = v7254;

    // 0x14209d91b: add rsi, rax
    rsi = v7306;

    // 0x14209d928: add rax, rsi
    rax = v7356;

    // 0x14209d92b: add rax, rdi
    rax = v7358;

    // 0x14209d959: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4723;

    // 0x14209d95d: imul rax, rcx
    rax = v7406;

    // 0x14209d972: imul rdi, rcx
    rdi = v7416;

    // 0x14209d983: imul rcx, r15
    rcx = t255;

    // 0x14209d987: sub rdi, rcx
    rdi = t256;

    // 0x14209d994: add rdx, rdi
    rdx = t257;

    // 0x14209d99b: sub rdi, rdx
    rdi = v7442;

    // 0x14209d9a8: add rsi, rdi
    rsi = t258;

    // 0x14209d9af: sub rdi, rsi
    rdi = v7464;

    // 0x14209d9b2: mov r9, rdi
    r9 = v7486;

    // 0x14209d9bf: add rdi, r9
    rdi = t259;

    // 0x14209d9c9: add rax, rcx
    rax = t260;

    // 0x14209d9cc: add rax, rdx
    rax = v7518;

    // 0x14209d9cf: add rax, rsi
    rax = v7526;

    // 0x14209d9d2: add rax, rdi
    rax = v7534;

    // 0x14209d9df: add rcx, rax
    rcx = t261;

    // 0x14209d9e2: add rcx, rbx
    rcx = t262;

    // 0x14209d9ec: pop rbp
    rbp = v2057;

    // 0x1403929c0: mov rsp, r12
    rsp = v6698;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6713;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5699;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6737;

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
    r9 = v6335;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6415;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6967;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6986;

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
    rdx = v7046;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7600;

    // 0x14014ff7b: mov rax, rcx
    rax = v7594;

    // 0x14014ff88: mov r10, rsi
    r10 = v7728;

    // 0x14014ff8b: imul r10, r8
    r10 = t263;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7736;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t264;

    // 0x14014ff96: mov rcx, r10
    rcx = v7736;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t265;

    // 0x14014ff9d: shr rbx, cl
    rbx = t266;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7650;

    // 0x14014ffa3: xor rbx, r10
    rbx = t267;

    // 0x14014ffa6: imul rbx, r8
    rbx = t268;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t269;

    // 0x14014ffad: shl rax, 0x30
    rax = t270;

    // 0x14014ffb1: or rax, r9
    rax = t271;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t272;

    // 0x14014ffc9: neg rcx
    rcx = t273;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t274;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t275;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t276;

    // 0x14014fff8: imul rdx, rbx
    rdx = t277;

    // 0x140150003: sub r9, rdx
    r9 = t278;

    // 0x140150006: mov rdx, rax
    rdx = v7792;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t279;
    *(uint8_t*)0x7fff001fee4e = t280;
    *(uint8_t*)0x7fff001fee4d = t281;
    *(uint8_t*)0x7fff001fee4c = t282;
    *(uint8_t*)0x7fff001fee4b = t283;
    *(uint8_t*)0x7fff001fee4a = t284;
    *(uint8_t*)0x7fff001fee49 = t285;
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
    *(uint8_t*)0x7fff001fee77 = t286;
    *(uint8_t*)0x7fff001fee76 = t287;
    *(uint8_t*)0x7fff001fee75 = t288;
    *(uint8_t*)0x7fff001fee74 = t289;
    *(uint8_t*)0x7fff001fee73 = t290;
    *(uint8_t*)0x7fff001fee72 = t291;
    *(uint8_t*)0x7fff001fee71 = t292;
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
    *(uint8_t*)0x7fff001fee97 = t293;
    *(uint8_t*)0x7fff001fee96 = t294;
    *(uint8_t*)0x7fff001fee95 = t295;
    *(uint8_t*)0x7fff001fee94 = t296;
    *(uint8_t*)0x7fff001fee93 = t297;
    *(uint8_t*)0x7fff001fee92 = t298;
    *(uint8_t*)0x7fff001fee91 = t299;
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
    *(uint8_t*)0x7fff001feecf = t300;
    *(uint8_t*)0x7fff001feece = t301;
    *(uint8_t*)0x7fff001feecd = t302;
    *(uint8_t*)0x7fff001feecc = t303;
    *(uint8_t*)0x7fff001feecb = t304;
    *(uint8_t*)0x7fff001feeca = t305;
    *(uint8_t*)0x7fff001feec9 = t306;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t307;
    *(uint8_t*)0x7fff001fee26 = t308;
    *(uint8_t*)0x7fff001fee25 = t309;
    *(uint8_t*)0x7fff001fee24 = t310;
    *(uint8_t*)0x7fff001fee23 = t311;
    *(uint8_t*)0x7fff001fee22 = t312;
    *(uint8_t*)0x7fff001fee21 = t313;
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
    *(uint8_t*)0x7fff001fef2f = t314;
    *(uint8_t*)0x7fff001fef2e = t315;
    *(uint8_t*)0x7fff001fef2d = t316;
    *(uint8_t*)0x7fff001fef2c = t317;
    *(uint8_t*)0x7fff001fef2b = t318;
    *(uint8_t*)0x7fff001fef2a = t319;
    *(uint8_t*)0x7fff001fef29 = t320;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t321;
    *(uint8_t*)0x7fff001fef3e = t322;
    *(uint8_t*)0x7fff001fef3d = t323;
    *(uint8_t*)0x7fff001fef3c = t324;
    *(uint8_t*)0x7fff001fef3b = t325;
    *(uint8_t*)0x7fff001fef3a = t326;
    *(uint8_t*)0x7fff001fef39 = t327;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t328;
    *(uint8_t*)0x7fff001fef46 = t329;
    *(uint8_t*)0x7fff001fef45 = t330;
    *(uint8_t*)0x7fff001fef44 = t331;
    *(uint8_t*)0x7fff001fef43 = t332;
    *(uint8_t*)0x7fff001fef42 = t333;
    *(uint8_t*)0x7fff001fef41 = t334;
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
    *(uint8_t*)0x7fff001fef67 = t335;
    *(uint8_t*)0x7fff001fef66 = t336;
    *(uint8_t*)0x7fff001fef65 = t337;
    *(uint8_t*)0x7fff001fef64 = t338;
    *(uint8_t*)0x7fff001fef63 = t339;
    *(uint8_t*)0x7fff001fef62 = t340;
    *(uint8_t*)0x7fff001fef61 = t341;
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
    *(uint8_t*)0x7fff001fef97 = t342;
    *(uint8_t*)0x7fff001fef96 = t343;
    *(uint8_t*)0x7fff001fef95 = t344;
    *(uint8_t*)0x7fff001fef94 = t345;
    *(uint8_t*)0x7fff001fef93 = t346;
    *(uint8_t*)0x7fff001fef92 = t347;
    *(uint8_t*)0x7fff001fef91 = t348;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t349;
    *(uint8_t*)0x7fff001fef9e = t350;
    *(uint8_t*)0x7fff001fef9d = t351;
    *(uint8_t*)0x7fff001fef9c = t352;
    *(uint8_t*)0x7fff001fef9b = t353;
    *(uint8_t*)0x7fff001fef9a = t354;
    *(uint8_t*)0x7fff001fef99 = t355;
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
    *(uint8_t*)0x7fff001fefb7 = t356;
    *(uint8_t*)0x7fff001fefb6 = t357;
    *(uint8_t*)0x7fff001fefb5 = t358;
    *(uint8_t*)0x7fff001fefb4 = t359;
    *(uint8_t*)0x7fff001fefb3 = t360;
    *(uint8_t*)0x7fff001fefb2 = t361;
    *(uint8_t*)0x7fff001fefb1 = t362;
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

    // 0x14047013d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14291d90c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14291d91d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14209ca41: push rbp
    *(uint8_t*)0x7fff001fee37 = t335;
    *(uint8_t*)0x7fff001fee36 = t336;
    *(uint8_t*)0x7fff001fee35 = t337;
    *(uint8_t*)0x7fff001fee34 = t338;
    *(uint8_t*)0x7fff001fee33 = t339;
    *(uint8_t*)0x7fff001fee32 = t340;
    *(uint8_t*)0x7fff001fee31 = t341;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14209ca5c: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v2794;

    // 0x14209ca82: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf15141b3f18e1ac9;

    // 0x14209ca95: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf15141b3f18e1aca;

    // 0x14209ca9b: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v2849;

    // 0x14209caae: cmp r14, rax
    *(bytes<0>*)<sym> = 0x19252d6789130670;

    // 0x14209cab4: mov dword ptr [rbp - 0x10], ebx
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x14209cac1: cmp r14, rax
    *(bytes<0>*)<sym> = 0x19252d678913066f;

    // 0x14209cacf: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2911;

    // 0x14209cafa: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v2966;

    // 0x14209cb69: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t363;
    *(uint8_t*)0x7fff001fee0e = t364;
    *(uint8_t*)0x7fff001fee0d = t365;
    *(uint8_t*)0x7fff001fee0c = t366;
    *(uint8_t*)0x7fff001fee0b = t367;
    *(uint8_t*)0x7fff001fee0a = t368;
    *(uint8_t*)0x7fff001fee09 = t369;
    *(uint64_t*)0x7fff001fee08 = v3103;

    // 0x14209cb7b: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t370;
    *(uint8_t*)0x7fff001fee16 = t371;
    *(uint8_t*)0x7fff001fee15 = t372;
    *(uint8_t*)0x7fff001fee14 = t373;
    *(uint8_t*)0x7fff001fee13 = t374;
    *(uint8_t*)0x7fff001fee12 = t375;
    *(uint8_t*)0x7fff001fee11 = t376;
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x14209cba4: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t377;
    *(uint8_t*)0x7fff001fedc6 = t378;
    *(uint8_t*)0x7fff001fedc5 = t379;
    *(uint8_t*)0x7fff001fedc4 = t380;
    *(uint8_t*)0x7fff001fedc3 = t381;
    *(uint8_t*)0x7fff001fedc2 = t382;
    *(uint8_t*)0x7fff001fedc1 = t383;
    *(uint64_t*)0x7fff001fedc0 = v3083;

    // 0x14209cbb8: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t384;
    *(uint8_t*)0x7fff001fedce = t385;
    *(uint8_t*)0x7fff001fedcd = t386;
    *(uint8_t*)0x7fff001fedcc = t387;
    *(uint8_t*)0x7fff001fedcb = t388;
    *(uint8_t*)0x7fff001fedca = t389;
    *(uint8_t*)0x7fff001fedc9 = t390;
    *(uint64_t*)0x7fff001fedc8 = v3212;

    // 0x14209cbff: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t391;
    *(uint8_t*)0x7fff001fede6 = t392;
    *(uint8_t*)0x7fff001fede5 = t393;
    *(uint8_t*)0x7fff001fede4 = t394;
    *(uint8_t*)0x7fff001fede3 = t395;
    *(uint8_t*)0x7fff001fede2 = t396;
    *(uint8_t*)0x7fff001fede1 = t397;
    *(uint64_t*)0x7fff001fede0 = v3299;

    // 0x14209cc11: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3ee2f01a113d535a;

    // 0x14209cc22: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x14209cca4: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t398;
    *(uint8_t*)0x7fff001fed96 = t399;
    *(uint8_t*)0x7fff001fed95 = t400;
    *(uint8_t*)0x7fff001fed94 = t401;
    *(uint8_t*)0x7fff001fed93 = t402;
    *(uint8_t*)0x7fff001fed92 = t403;
    *(uint8_t*)0x7fff001fed91 = t404;
    *(uint64_t*)0x7fff001fed90 = v3333;

    // 0x14209ccca: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t405;
    *(uint8_t*)0x7fff001fedee = t406;
    *(uint8_t*)0x7fff001feded = t407;
    *(uint8_t*)0x7fff001fedec = t408;
    *(uint8_t*)0x7fff001fedeb = t409;
    *(uint8_t*)0x7fff001fedea = t410;
    *(uint8_t*)0x7fff001fede9 = t411;
    *(uint64_t*)0x7fff001fede8 = v3455;

    // 0x14209cd29: cmp r14, rcx
    *(bytes<0>*)<sym> = t412;

    // 0x14209cd39: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3662;

    // 0x14209cd49: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3689;

    // 0x14209cd86: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t413;
    *(uint8_t*)0x7fff001fed1e = t414;
    *(uint8_t*)0x7fff001fed1d = t415;
    *(uint8_t*)0x7fff001fed1c = t416;
    *(uint8_t*)0x7fff001fed1b = t417;
    *(uint8_t*)0x7fff001fed1a = t418;
    *(uint8_t*)0x7fff001fed19 = t419;
    *(uint64_t*)0x7fff001fed18 = v3748;

    // 0x14209cd90: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x64;
    *(uint8_t*)0x7fff001fee06 = 0x37;
    *(uint8_t*)0x7fff001fee05 = 0x62;
    *(uint8_t*)0x7fff001fee04 = 0xad;
    *(uint8_t*)0x7fff001fee03 = 0x15;
    *(uint8_t*)0x7fff001fee02 = 0xd8;
    *(uint8_t*)0x7fff001fee01 = 0xda;
    *(uint64_t*)0x7fff001fee00 = v3763;

    // 0x14209cd98: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t420;
    *(uint8_t*)0x7fff001fedfe = t421;
    *(uint8_t*)0x7fff001fedfd = t422;
    *(uint8_t*)0x7fff001fedfc = t423;
    *(uint8_t*)0x7fff001fedfb = t424;
    *(uint8_t*)0x7fff001fedfa = t425;
    *(uint8_t*)0x7fff001fedf9 = t426;
    *(uint64_t*)0x7fff001fedf8 = v3776;

    // 0x14209cda0: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t427;
    *(uint8_t*)0x7fff001fedde = t428;
    *(uint8_t*)0x7fff001feddd = t429;
    *(uint8_t*)0x7fff001feddc = t430;
    *(uint8_t*)0x7fff001feddb = t431;
    *(uint8_t*)0x7fff001fedda = t432;
    *(uint8_t*)0x7fff001fedd9 = t433;
    *(uint64_t*)0x7fff001fedd8 = v3789;

    // 0x14209cda8: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v3802;

    // 0x14209cdc4: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t434;
    *(uint8_t*)0x7fff001fed2e = t435;
    *(uint8_t*)0x7fff001fed2d = t436;
    *(uint8_t*)0x7fff001fed2c = t437;
    *(uint8_t*)0x7fff001fed2b = t438;
    *(uint8_t*)0x7fff001fed2a = t439;
    *(uint8_t*)0x7fff001fed29 = t440;
    *(uint64_t*)0x7fff001fed28 = v3819;

    // 0x14209cdd2: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t441;
    *(uint8_t*)0x7fff001fed4e = t442;
    *(uint8_t*)0x7fff001fed4d = t443;
    *(uint8_t*)0x7fff001fed4c = t444;
    *(uint8_t*)0x7fff001fed4b = t445;
    *(uint8_t*)0x7fff001fed4a = t446;
    *(uint8_t*)0x7fff001fed49 = t447;
    *(uint64_t*)0x7fff001fed48 = v3832;

    // 0x14209cde7: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t448;
    *(uint8_t*)0x7fff001fed26 = t449;
    *(uint8_t*)0x7fff001fed25 = t450;
    *(uint8_t*)0x7fff001fed24 = t451;
    *(uint8_t*)0x7fff001fed23 = t452;
    *(uint8_t*)0x7fff001fed22 = t453;
    *(uint8_t*)0x7fff001fed21 = t454;
    *(uint64_t*)0x7fff001fed20 = v3847;

    // 0x14209ce00: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3864;

    // 0x14209ce58: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t455;
    *(uint8_t*)0x7fff001fedb6 = t456;
    *(uint8_t*)0x7fff001fedb5 = t457;
    *(uint8_t*)0x7fff001fedb4 = t458;
    *(uint8_t*)0x7fff001fedb3 = t459;
    *(uint8_t*)0x7fff001fedb2 = t460;
    *(uint8_t*)0x7fff001fedb1 = t461;
    *(uint64_t*)0x7fff001fedb0 = v3938;

    // 0x14209ce90: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3815;

    // 0x14209cea1: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x60;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x4;
    *(uint64_t*)0x7fff001ff058 = v3802;

    // 0x14209cf9a: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3817;

    // 0x14209d014: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc61429c0459d91e0;

    // 0x14209d04c: mov qword ptr [rcx + r8], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4108;

    // 0x14209d053: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4528;

    // 0x14209d0c5: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t462;
    *(uint8_t*)0x7fff001fed76 = t463;
    *(uint8_t*)0x7fff001fed75 = t464;
    *(uint8_t*)0x7fff001fed74 = t465;
    *(uint8_t*)0x7fff001fed73 = t466;
    *(uint8_t*)0x7fff001fed72 = t467;
    *(uint8_t*)0x7fff001fed71 = t468;
    *(uint64_t*)0x7fff001fed70 = v4657;

    // 0x14209d0e3: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t469;
    *(uint8_t*)0x7fff001fed7e = t470;
    *(uint8_t*)0x7fff001fed7d = t471;
    *(uint8_t*)0x7fff001fed7c = t472;
    *(uint8_t*)0x7fff001fed7b = t473;
    *(uint8_t*)0x7fff001fed7a = t474;
    *(uint8_t*)0x7fff001fed79 = t475;
    *(uint64_t*)0x7fff001fed78 = v4697;

    // 0x14209d0f8: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4723;

    // 0x14209d146: mov esi, r9d
    *(bytes<0>*)<sym> = t476;

    // 0x14209d161: movzx esi, sil
    *(bytes<0>*)<sym> = t477;
    *(bytes<0>*)<sym> = t478;

    // 0x14209d187: and r8d, esi
    *(bytes<0>*)<sym> = t479;

    // 0x14209d18a: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t480;
    *(uint8_t*)0x7fff001fee26 = t481;
    *(uint8_t*)0x7fff001fee25 = t482;
    *(uint8_t*)0x7fff001fee24 = t483;
    *(uint8_t*)0x7fff001fee23 = t484;
    *(uint8_t*)0x7fff001fee22 = t485;
    *(uint8_t*)0x7fff001fee21 = t486;
    *(uint64_t*)0x7fff001fee20 = v4897;

    // 0x14209d198: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t487;
    *(uint8_t*)0x7fff001fed3e = t488;
    *(uint8_t*)0x7fff001fed3d = t489;
    *(uint8_t*)0x7fff001fed3c = t490;
    *(uint8_t*)0x7fff001fed3b = t491;
    *(uint8_t*)0x7fff001fed3a = t492;
    *(uint8_t*)0x7fff001fed39 = t493;
    *(uint64_t*)0x7fff001fed38 = v4926;

    // 0x14209d1a7: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x64;
    *(uint8_t*)0x7fff001fed56 = 0x37;
    *(uint8_t*)0x7fff001fed55 = 0x62;
    *(uint8_t*)0x7fff001fed54 = 0xad;
    *(uint8_t*)0x7fff001fed53 = 0x15;
    *(uint8_t*)0x7fff001fed52 = 0xd8;
    *(uint8_t*)0x7fff001fed51 = 0xda;
    *(uint64_t*)0x7fff001fed50 = v4946;

    // 0x14209d1d3: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x30;
    *(uint8_t*)0x7fff001fed9e = 0xd6;
    *(uint8_t*)0x7fff001fed9d = 0xdf;
    *(uint8_t*)0x7fff001fed9c = 0xce;
    *(uint8_t*)0x7fff001fed9b = 0x10;
    *(uint8_t*)0x7fff001fed9a = 0xdb;
    *(uint8_t*)0x7fff001fed99 = 0x2;
    *(uint64_t*)0x7fff001fed98 = v3879;

    // 0x14209d1df: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xe8;

    // 0x14209d201: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5055;

    // 0x14209d246: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t494;
    *(uint8_t*)0x7fff001fedc6 = t495;
    *(uint8_t*)0x7fff001fedc5 = t496;
    *(uint8_t*)0x7fff001fedc4 = t497;
    *(uint8_t*)0x7fff001fedc3 = t498;
    *(uint8_t*)0x7fff001fedc2 = t499;
    *(uint8_t*)0x7fff001fedc1 = t500;
    *(uint64_t*)0x7fff001fedc0 = v5146;

    // 0x14209d28d: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5088;

    // 0x14209d2b3: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t501;
    *(uint8_t*)0x7fff001fedce = t502;
    *(uint8_t*)0x7fff001fedcd = t503;
    *(uint8_t*)0x7fff001fedcc = t504;
    *(uint8_t*)0x7fff001fedcb = t505;
    *(uint8_t*)0x7fff001fedca = t506;
    *(uint8_t*)0x7fff001fedc9 = t507;
    *(uint64_t*)0x7fff001fedc8 = v5278;

    // 0x14209d2ce: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5322;

    // 0x14209d309: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t508;
    *(uint8_t*)0x7fff001fedf6 = t509;
    *(uint8_t*)0x7fff001fedf5 = t510;
    *(uint8_t*)0x7fff001fedf4 = t511;
    *(uint8_t*)0x7fff001fedf3 = t512;
    *(uint8_t*)0x7fff001fedf2 = t513;
    *(uint8_t*)0x7fff001fedf1 = t514;
    *(uint64_t*)0x7fff001fedf0 = v5407;

    // 0x14209d38d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5559;

    // 0x14209d3a5: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t515;
    *(uint8_t*)0x7fff001fedfe = t516;
    *(uint8_t*)0x7fff001fedfd = t517;
    *(uint8_t*)0x7fff001fedfc = t518;
    *(uint8_t*)0x7fff001fedfb = t519;
    *(uint8_t*)0x7fff001fedfa = t520;
    *(uint8_t*)0x7fff001fedf9 = t521;
    *(uint64_t*)0x7fff001fedf8 = v5599;

    // 0x14209d3e7: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t522;
    *(uint8_t*)0x7fff001fedde = t523;
    *(uint8_t*)0x7fff001feddd = t524;
    *(uint8_t*)0x7fff001feddc = t525;
    *(uint8_t*)0x7fff001feddb = t526;
    *(uint8_t*)0x7fff001fedda = t527;
    *(uint8_t*)0x7fff001fedd9 = t528;
    *(uint64_t*)0x7fff001fedd8 = v5655;

    // 0x14209d43d: movzx edx, bl
    *(bytes<0>*)<sym> = t529;
    *(bytes<0>*)<sym> = t530;

    // 0x14209d440: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5597;

    // 0x14209d45b: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t531;
    *(uint8_t*)0x7fff001fedbe = t532;
    *(uint8_t*)0x7fff001fedbd = t533;
    *(uint8_t*)0x7fff001fedbc = t534;
    *(uint8_t*)0x7fff001fedbb = t535;
    *(uint8_t*)0x7fff001fedba = t536;
    *(uint8_t*)0x7fff001fedb9 = t537;
    *(uint64_t*)0x7fff001fedb8 = v5820;

    // 0x14209d485: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t538;
    *(uint8_t*)0x7fff001fedd6 = t539;
    *(uint8_t*)0x7fff001fedd5 = t540;
    *(uint8_t*)0x7fff001fedd4 = t541;
    *(uint8_t*)0x7fff001fedd3 = t542;
    *(uint8_t*)0x7fff001fedd2 = t543;
    *(uint8_t*)0x7fff001fedd1 = t544;
    *(uint64_t*)0x7fff001fedd0 = v5864;

    // 0x14209d493: or eax, r11d
    *(bytes<0>*)<sym> = t545;

    // 0x14209d496: lea r10d, [r15 + r11]
    *(bytes<0>*)<sym> = t545;

    // 0x14209d4a5: mov ebx, r11d
    *(bytes<0>*)<sym> = t545;

    // 0x14209d4a8: and ebx, ecx
    *(bytes<0>*)<sym> = t546;

    // 0x14209d4aa: and edx, ecx
    *(bytes<0>*)<sym> = t547;

    // 0x14209d4bd: mov edi, r9d
    *(bytes<0>*)<sym> = t548;

    // 0x14209d4c0: and edi, ecx
    *(bytes<0>*)<sym> = t549;

    // 0x14209d4c2: lea esi, [r14 + r9]
    *(bytes<0>*)<sym> = t548;

    // 0x14209d4c6: or r9d, r14d
    *(bytes<0>*)<sym> = t548;

    // 0x14209d4cc: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14209d4d4: cmp r10d, edx
    *(bytes<0>*)<sym> = t550;

    // 0x14209d4df: and edx, ecx
    *(bytes<0>*)<sym> = t551;

    // 0x14209d4e4: sub esi, ebx
    *(bytes<0>*)<sym> = t552;

    // 0x14209d4e6: and ecx, esi
    *(bytes<0>*)<sym> = t553;

    // 0x14209d4fa: or esi, r11d
    *(bytes<0>*)<sym> = t554;

    // 0x14209d4ff: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14209d509: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14209d51b: cmp ecx, edx
    *(bytes<0>*)<sym> = t555;

    // 0x14209d520: add r9d, ebx
    *(bytes<0>*)<sym> = t556;

    // 0x14209d523: neg r9d
    *(bytes<0>*)<sym> = t557;

    // 0x14209d528: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = t558;

    // 0x14209d532: and ecx, ebx
    *(bytes<0>*)<sym> = t559;

    // 0x14209d534: or ecx, eax
    *(bytes<0>*)<sym> = t560;

    // 0x14209d536: add ecx, esi
    *(bytes<0>*)<sym> = t561;

    // 0x14209d538: add r15d, r11d
    *(bytes<0>*)<sym> = t554;

    // 0x14209d53e: sub r15d, ecx
    *(bytes<0>*)<sym> = t562;

    // 0x14209d6e0: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t563;
    *(uint8_t*)0x7fff001fee46 = t564;
    *(uint8_t*)0x7fff001fee45 = t565;
    *(uint8_t*)0x7fff001fee44 = t566;
    *(uint8_t*)0x7fff001fee43 = t567;
    *(uint8_t*)0x7fff001fee42 = t568;
    *(uint8_t*)0x7fff001fee41 = t569;
    *(uint64_t*)0x7fff001fee40 = v6700;

    // 0x14209d6e8: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t570;
    *(uint8_t*)0x7fff001fee4e = t571;
    *(uint8_t*)0x7fff001fee4d = t572;
    *(uint8_t*)0x7fff001fee4c = t573;
    *(uint8_t*)0x7fff001fee4b = t574;
    *(uint8_t*)0x7fff001fee4a = t575;
    *(uint8_t*)0x7fff001fee49 = t576;
    *(uint64_t*)0x7fff001fee48 = v6713;

    // 0x14209d6ed: mov qword ptr [r12 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t577;
    *(uint8_t*)0x7fff001fee76 = t578;
    *(uint8_t*)0x7fff001fee75 = t579;
    *(uint8_t*)0x7fff001fee74 = t580;
    *(uint8_t*)0x7fff001fee73 = t581;
    *(uint8_t*)0x7fff001fee72 = t582;
    *(uint8_t*)0x7fff001fee71 = t583;
    *(uint64_t*)0x7fff001fee70 = v5699;

    // 0x14209d6f6: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t584;
    *(uint8_t*)0x7fff001fee8e = t585;
    *(uint8_t*)0x7fff001fee8d = t586;
    *(uint8_t*)0x7fff001fee8c = t587;
    *(uint8_t*)0x7fff001fee8b = t588;
    *(uint8_t*)0x7fff001fee8a = t589;
    *(uint8_t*)0x7fff001fee89 = t590;
    *(uint64_t*)0x7fff001fee88 = v6737;

    // 0x14209d6ff: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t591;
    *(uint8_t*)0x7fff001feeee = t592;
    *(uint8_t*)0x7fff001feeed = t593;
    *(uint8_t*)0x7fff001feeec = t594;
    *(uint8_t*)0x7fff001feeeb = t595;
    *(uint8_t*)0x7fff001feeea = t596;
    *(uint8_t*)0x7fff001feee9 = t597;
    *(uint64_t*)0x7fff001feee8 = v6750;

    // 0x14209d707: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t598;
    *(uint8_t*)0x7fff001fef2e = t599;
    *(uint8_t*)0x7fff001fef2d = t600;
    *(uint8_t*)0x7fff001fef2c = t601;
    *(uint8_t*)0x7fff001fef2b = t602;
    *(uint8_t*)0x7fff001fef2a = t603;
    *(uint8_t*)0x7fff001fef29 = t604;
    *(uint64_t*)0x7fff001fef28 = v6335;

    // 0x14209d70f: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6415;

    // 0x14209d7ba: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t605;
    *(uint8_t*)0x7fff001fef3e = t606;
    *(uint8_t*)0x7fff001fef3d = t607;
    *(uint8_t*)0x7fff001fef3c = t608;
    *(uint8_t*)0x7fff001fef3b = t609;
    *(uint8_t*)0x7fff001fef3a = t610;
    *(uint8_t*)0x7fff001fef39 = t611;
    *(uint64_t*)0x7fff001fef38 = v6967;

    // 0x14209d7c9: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t612;
    *(uint8_t*)0x7fff001fef46 = t613;
    *(uint8_t*)0x7fff001fef45 = t614;
    *(uint8_t*)0x7fff001fef44 = t615;
    *(uint8_t*)0x7fff001fef43 = t616;
    *(uint8_t*)0x7fff001fef42 = t617;
    *(uint8_t*)0x7fff001fef41 = t618;
    *(uint64_t*)0x7fff001fef40 = v6986;

    // 0x14209d80d: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t619;
    *(uint8_t*)0x7fff001fefb6 = t620;
    *(uint8_t*)0x7fff001fefb5 = t621;
    *(uint8_t*)0x7fff001fefb4 = t622;
    *(uint8_t*)0x7fff001fefb3 = t623;
    *(uint8_t*)0x7fff001fefb2 = t624;
    *(uint8_t*)0x7fff001fefb1 = t625;
    *(uint64_t*)0x7fff001fefb0 = v7046;

    // 0x14209d8ab: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t626;
    *(uint8_t*)0x7fff001fefde = t627;
    *(uint8_t*)0x7fff001fefdd = t628;
    *(uint8_t*)0x7fff001fefdc = t629;
    *(uint8_t*)0x7fff001fefdb = t630;
    *(uint8_t*)0x7fff001fefda = t631;
    *(uint8_t*)0x7fff001fefd9 = t632;
    *(uint64_t*)0x7fff001fefd8 = v7211;

    // 0x14209d92e: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7366;

    // 0x14209d947: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7387;

    // 0x1403929c3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x29;
    *(uint64_t*)0x7fff001fee38 = 0x1403929c8;

    // 0x1403929d0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x29;
    *(uint64_t*)0x7fff001feff8 = 0x1403929d4;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t633;
    *(uint8_t*)0x7fff001feff6 = t634;
    *(uint8_t*)0x7fff001feff5 = t635;
    *(uint8_t*)0x7fff001feff4 = t636;
    *(uint8_t*)0x7fff001feff3 = t637;
    *(uint8_t*)0x7fff001feff2 = t638;
    *(uint8_t*)0x7fff001feff1 = t639;
    *(uint64_t*)0x7fff001feff0 = v7606;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t640;
    *(uint8_t*)0x7fff001fefee = t641;
    *(uint8_t*)0x7fff001fefed = t642;
    *(uint8_t*)0x7fff001fefec = t643;
    *(uint8_t*)0x7fff001fefeb = t644;
    *(uint8_t*)0x7fff001fefea = t645;
    *(uint8_t*)0x7fff001fefe9 = t646;
    *(uint64_t*)0x7fff001fefe8 = v7614;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t647;
    *(uint8_t*)0x7fff001fefe6 = t648;
    *(uint8_t*)0x7fff001fefe5 = t649;
    *(uint8_t*)0x7fff001fefe4 = t650;
    *(uint8_t*)0x7fff001fefe3 = t651;
    *(uint8_t*)0x7fff001fefe2 = t652;
    *(uint8_t*)0x7fff001fefe1 = t653;
    *(uint64_t*)0x7fff001fefe0 = v7646;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t654;
    *(uint8_t*)0x7fff001fefde = t655;
    *(uint8_t*)0x7fff001fefdd = t656;
    *(uint8_t*)0x7fff001fefdc = t657;
    *(uint8_t*)0x7fff001fefdb = t658;
    *(uint8_t*)0x7fff001fefda = t659;
    *(uint8_t*)0x7fff001fefd9 = t660;
    *(uint64_t*)0x7fff001fefd8 = v7644;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x108bda169a4bade0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x108bda169a4bade2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x108bda169a4bade4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x108bda169a4bade6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x108bda169a4bade8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x108bda169a4badea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x108bda169a4badec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x108bda169a4badee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x108bda169a4badf0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x108bda169a4badf2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x108bda169a4badf4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x108bda169a4badf6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x108bda169a4badf8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x108bda169a4badfa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x108bda169a4badfc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x108bda169a4badfe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x108bda169a4bae00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x108bda169a4bae02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x108bda169a4bae04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x108bda169a4bae06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x108bda169a4bae08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x108bda169a4bae0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x108bda169a4bae0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x108bda169a4bae0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x108bda169a4bae10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x108bda169a4bae12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x108bda169a4bae14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x108bda169a4bae16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x108bda169a4bae18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x108bda169a4bae1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x108bda169a4bae1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x108bda169a4bae1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x108bda169a4bae20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x108bda169a4bae22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x108bda169a4bae24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x108bda169a4bae26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x108bda169a4bae28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x108bda169a4bae2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x108bda169a4bae2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x108bda169a4bae2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x108bda169a4bae30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x108bda169a4bae32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x108bda169a4bae34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;
```
