# Devirtualized pseudocode — chain driver_140476c92

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140476c92` |
| seed | `0x73d99d45c9efc4bf` |
| insns_emulated | `3832` |
| expected_insns | `1154` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb15fc12df07688ba` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1072 |
| raw mem_writes | 6615 |
| stmts after lifting | 2539 |
| constant-only writes before fold | 1264 |
| constant-only writes after fold  | 1264 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 719 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.34 |

## Final register state (meta.final_regs)

```
   rax = 0xb15fc12df076744a
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb15fc12df07688bc
```

## CSE common sub-expressions

```
    t1 = (v2807 - v2792)
    t2 = (v3305 - v2792)
    t3 = (v3307 - v3191)
    t4 = (v3372 ^ v3370)
    t5 = (v3376 * v3370)
    t6 = (v3387 >> 0x3c)
    t7 = (v3396 >> 0x20)
    t8 = (v3398 >> (zext<64>(extract<7:0>(v3389)) & 0x3f))
    t9 = (v3414 ^ v3412)
   t10 = (v3416 * v3412)
   t11 = (v3427 >> 0x3c)
   t12 = (v3438 >> 0x20)
   t13 = (v3440 >> (zext<64>(extract<7:0>(v3429)) & 0x3f))
   t14 = (v3405 ^ v3383)
   t15 = (v3454 * v3370)
   t16 = (v3447 ^ v3423)
   t17 = (v3465 * v3412)
   t18 = (v3472 ^ v3461)
   t19 = (v3483 ^ v3476)
   t20 = (v3505 ^ v3492)
   t21 = (v3507 * v3492)
   t22 = (v3518 >> 0x3c)
   t23 = (v3527 >> 0x20)
   t24 = (v3529 >> (zext<64>(extract<7:0>(v3520)) & 0x3f))
   t25 = (v3536 ^ v3514)
   t26 = (v3543 * v3492)
   t27 = (v3550 ^ v3461)
   t28 = (v3572 ^ v3565)
   t29 = (v3574 | v3485)
   t30 = concat(extract<63:8>(v3514), ((v3617 == 1) ? 0x1 : 0x0))
   t31 = (v3623 ^ v3621)
   t32 = (v3625 * v3621)
   t33 = (v3636 >> 0x3c)
   t34 = (v3645 >> 0x20)
   t35 = (v3647 >> (zext<64>(extract<7:0>(v3638)) & 0x3f))
   t36 = (v3654 ^ v3632)
   t37 = (v3661 * v3621)
   t38 = concat(0x0, (0x1 & ((v3617 == 1) ? 0x1 : 0x0)))
   t39 = (v3668 ^ v3461)
   t40 = concat(0x0, ((v3696 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v3703)
   t42 = zext<?>(v3706)
   t43 = (v3729 ^ v3727)
   t44 = (v3731 * v3727)
   t45 = (v3742 >> 0x3c)
   t46 = (v3751 >> 0x20)
   t47 = (v3753 >> (zext<64>(extract<7:0>(v3744)) & 0x3f))
   t48 = (v3769 ^ v3767)
   t49 = (v3771 * v3767)
   t50 = (v3782 >> 0x3c)
   t51 = (v3791 >> 0x20)
   t52 = (v3793 >> (zext<64>(extract<7:0>(v3784)) & 0x3f))
   t53 = (v3760 ^ v3738)
   t54 = (v3807 * v3727)
   t55 = (v3800 ^ v3778)
   t56 = (v3818 * v3767)
   t57 = (v3814 ^ v3825)
   t58 = (v3838 ^ v3829)
   t59 = (v3862 ^ v3847)
   t60 = (v3864 * v3847)
   t61 = (v3875 >> 0x3c)
   t62 = (v3884 >> 0x20)
   t63 = (v3886 >> (zext<64>(extract<7:0>(v3877)) & 0x3f))
   t64 = (v3893 ^ v3871)
   t65 = (v3900 * v3847)
   t66 = (v3907 ^ v3836)
   t67 = (v3931 ^ v3911)
   t68 = (v3942 ^ v3940)
   t69 = (v3944 * v3940)
   t70 = (v3955 >> 0x3c)
   t71 = (v3964 >> 0x20)
   t72 = (v3966 >> (zext<64>(extract<7:0>(v3957)) & 0x3f))
   t73 = (v3933 | v3840)
   t74 = (v3973 ^ v3951)
   t75 = (v3987 * v3940)
   t76 = (v3994 ^ v3918)
   t77 = (v4005 ^ v3998)
   t78 = (v4007 | v3980)
   t79 = concat(0x0, ((v4037 == 1) ? 0x1 : 0x0))
   t80 = (v4129 | v4122)
   t81 = (v4143 * v4136)
   t82 = (v4149 + v4145)
   t83 = (v4151 * v2403)
   t84 = (v4180 & v4176)
   t85 = (0x8 + v4178)
   t86 = (v4189 & v4176)
   t87 = (v4198 >> 0x27)
   t88 = (v4215 + v4178)
   t89 = zext<?>(v4219)
   t90 = (v4220 << 0x27)
   t91 = (v4414 | v4191)
   t92 = (v4430 - v4421)
   t93 = (v4448 - v4421)
   t94 = (v4442 + v4421)
   t95 = (v4450 - v4442)
   t96 = (v5165 & v4321)
   t97 = (v5204 - v5184)
   t98 = (v5219 + v5211)
   t99 = concat(extract<63:8>(v5857), 0x0)
  t100 = (v6057 ^ v6053)
  t101 = (v6059 * v6053)
  t102 = (v6070 >> 0x3c)
  t103 = (v6079 >> 0x20)
  t104 = (v6081 >> (zext<64>(extract<7:0>(v6072)) & 0x3f))
  t105 = (v6097 ^ v6095)
  t106 = (v6101 * v6095)
  t107 = (v6112 >> 0x3c)
  t108 = (v6121 >> 0x20)
  t109 = (v6123 >> (zext<64>(extract<7:0>(v6114)) & 0x3f))
  t110 = (v6088 ^ v6066)
  t111 = (v6137 * v6053)
  t112 = (v6130 ^ v6108)
  t113 = (v6148 * v6095)
  t114 = (v6144 ^ v6155)
  t115 = (v6166 + v6159)
  t116 = (v6178 ^ v6176)
  t117 = (v6180 * v6176)
  t118 = (v6191 >> 0x3c)
  t119 = (v6200 >> 0x20)
  t120 = (v6202 >> (zext<64>(extract<7:0>(v6193)) & 0x3f))
  t121 = (v6209 ^ v6187)
  t122 = (v6216 * v6176)
  t123 = (v6223 ^ v6155)
  t124 = (v6234 ^ v6227)
  t125 = (v6245 ^ v6243)
  t126 = (v6247 * v6243)
  t127 = (v6258 >> 0x3c)
  t128 = (v6267 >> 0x20)
  t129 = (v6269 >> (zext<64>(extract<7:0>(v6260)) & 0x3f))
  t130 = (v6276 ^ v6254)
  t131 = (v6283 * v6243)
  t132 = (v6290 ^ v6155)
  t133 = (v6301 ^ v6294)
  t134 = (v6303 | v6236)
  t135 = concat(0x0, ((v6322 == 1) ? 0x1 : 0x0))
  t136 = (v6328 ^ v6326)
  t137 = (v6330 * v6326)
  t138 = (v6341 >> 0x3c)
  t139 = (v6350 >> 0x20)
  t140 = (v6352 >> (zext<64>(extract<7:0>(v6343)) & 0x3f))
  t141 = (v6359 ^ v6337)
  t142 = (v6366 * v6326)
  t143 = (v6373 ^ v6155)
  t144 = concat(0x0, ((v6399 == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v6403)
  t146 = (v6415 ^ v6411)
  t147 = (v6417 * v6411)
  t148 = (v6428 >> 0x3c)
  t149 = (v6437 >> 0x20)
  t150 = (v6439 >> (zext<64>(extract<7:0>(v6430)) & 0x3f))
  t151 = (v6404 * v6168)
  t152 = (v6446 ^ v6424)
  t153 = (v6457 * v6411)
  t154 = (v6470 ^ v6468)
  t155 = (v6472 * v6468)
  t156 = (v6483 >> 0x3c)
  t157 = (v6492 >> 0x20)
  t158 = (v6494 >> (zext<64>(extract<7:0>(v6485)) & 0x3f))
  t159 = (v6501 ^ v6479)
  t160 = (v6508 * v6468)
  t161 = (v6464 ^ v6515)
  t162 = (v6526 ^ v6519)
  t163 = (v6550 ^ v6548)
  t164 = (v6554 * v6548)
  t165 = (v6565 >> 0x3c)
  t166 = (v6574 >> 0x20)
  t167 = (v6576 >> (zext<64>(extract<7:0>(v6567)) & 0x3f))
  t168 = (v6583 ^ v6561)
  t169 = (v6590 * v6548)
  t170 = (v6597 ^ v6515)
  t171 = (v6608 ^ v6601)
  t172 = concat(0x0, ((v6622 == 1) ? 0x1 : 0x0))
  t173 = (v6639 ^ v6637)
  t174 = (v6641 * v6637)
  t175 = (v6652 >> 0x3c)
  t176 = (v6661 >> 0x20)
  t177 = (v6663 >> (zext<64>(extract<7:0>(v6654)) & 0x3f))
  t178 = (v6670 ^ v6648)
  t179 = (v6677 * v6637)
  t180 = (v6684 ^ v6515)
  t181 = (v6695 ^ v6688)
  t182 = (v6617 | v6535)
  t183 = (v6704 | v6697)
  t184 = concat(0x0, ((v6716 == 0) ? 0x1 : 0x0))
  t185 = zext<?>(v6724)
  t186 = (v6834 - v6453)
  t187 = (v6836 + 0xc1fe)
  t188 = (v6844 * v6732)
  t189 = (v6453 + v6856)
  t190 = (v6453 + v6852)
  t191 = (v6879 - v6871)
  t192 = (v6891 ^ v6889)
  t193 = (v6893 * v6889)
  t194 = (v6904 >> 0x3c)
  t195 = (v6913 >> 0x20)
  t196 = (v6917 >> (zext<64>(extract<7:0>(v6906)) & 0x3f))
  t197 = (v6931 + v6881)
  t198 = (v6924 ^ v6915)
  t199 = (v6941 * v6889)
  t200 = (v6948 ^ v3461)
  t201 = (v6871 + v6959)
  t202 = (v6971 - v6963)
  t203 = (v6952 - v6963)
  t204 = (v6985 - v6981)
  t205 = (v7001 + v6993)
  t206 = (v7003 * v3707)
  t207 = (v6981 + v7011)
  t208 = (v7017 - v6963)
  t209 = (v7019 - v7015)
  t210 = (v7039 ^ v7035)
  t211 = (v7041 * v7035)
  t212 = (v7052 >> 0x3c)
  t213 = (v7061 >> 0x20)
  t214 = (v7063 >> (zext<64>(extract<7:0>(v7054)) & 0x3f))
  t215 = (v7070 ^ v7048)
  t216 = (v7077 * v7035)
  t217 = (v7084 ^ v3836)
  t218 = (v7088 - v6963)
  t219 = (v7106 - v6981)
  t220 = (v7114 - v7011)
  t221 = (v7142 + v7134)
  t222 = (v6852 + v6858)
  t223 = (v7152 + v6959)
  t224 = (v7160 + v7015)
  t225 = (v7184 + v7176)
  t226 = (v7037 - v7219)
  t227 = (v6697 | v6528)
  t228 = concat(0x0, ((v7243 == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v7249)
  t230 = (v7257 * v7259)
  t231 = (v7259 * v7265)
  t232 = (v7273 | v7280)
  t233 = (v7289 | v7280)
  t234 = (v7298 + v7267)
  t235 = (v7267 - v7310)
  t236 = (v7333 + v7325)
  t237 = (v7325 - v7345)
  t238 = (v7379 + v7360)
  t239 = (v7381 * v7280)
  t240 = (v7280 | v7343)
  t241 = zext<?>(v7411)
  t242 = (v7428 * v7229)
  t243 = (v7430 + v7219)
  t244 = -(v7434)
  t245 = (v7438 * v7404)
  t246 = (v7452 * v2792)
  t247 = (v7454 - v7434)
  t248 = (v7434 + v7446)
  t249 = (v7458 - v7446)
  t250 = (v7446 + v7430)
  t251 = (v7490 - v7482)
  t252 = (v7282 | v7412)
  t253 = (v7590 * v7598)
  t254 = (v7679 - v7681)
  t255 = (v7683 - v7672)
  t256 = (v7699 + v7691)
  t257 = (v7775 * v7404)
  t258 = (v7291 | v7412)
  t259 = (v7901 >> 0x1a)
  t260 = (v7910 + v7719)
  t261 = (v7988 - v7783)
  t262 = (v8010 - v8012)
  t263 = (v8033 * v8014)
  t264 = (v7979 - v8012)
  t265 = (v8050 - v8035)
  t266 = (v8070 - v7389)
  t267 = (v8080 + v8072)
  t268 = (v8112 * v8094)
  t269 = (v8170 - v7903)
  t270 = (v8172 * v8180)
  t271 = (v8182 + v7903)
  t272 = -(v8213)
  t273 = (v8270 * v8272)
  t274 = (v8313 * v8180)
  t275 = (v8321 + v5165)
  t276 = (v8344 - v8346)
  t277 = (v8356 + v8348)
  t278 = (v8372 + v8366)
  t279 = -(v8401)
  t280 = (v8403 * v8180)
  t281 = (v8411 + v8401)
  t282 = (v8449 + v8447)
  t283 = (v8459 - v8447)
  t284 = (v8514 + v7088)
  t285 = (v8544 - v8540)
  t286 = (v8562 + v8560)
  t287 = (v8617 + v6858)
  t288 = (v8652 + v8644)
  t289 = (v7261 + v8615)
  t290 = (v8666 + v7310)
  t291 = (v8674 + v7345)
  t292 = (v8682 + v7389)
  t293 = (v8714 + v8706)
  t294 = (v8716 + v7200)
  t295 = extract<63:56>(v2048)
  t296 = extract<55:48>(v2048)
  t297 = extract<47:40>(v2048)
  t298 = extract<39:32>(v2048)
  t299 = extract<31:24>(v2048)
  t300 = extract<23:16>(v2048)
  t301 = extract<15:8>(v2048)
  t302 = extract<63:56>(v2050)
  t303 = extract<55:48>(v2050)
  t304 = extract<47:40>(v2050)
  t305 = extract<39:32>(v2050)
  t306 = extract<31:24>(v2050)
  t307 = extract<23:16>(v2050)
  t308 = extract<15:8>(v2050)
  t309 = extract<63:56>(v2054)
  t310 = extract<55:48>(v2054)
  t311 = extract<47:40>(v2054)
  t312 = extract<39:32>(v2054)
  t313 = extract<31:24>(v2054)
  t314 = extract<23:16>(v2054)
  t315 = extract<15:8>(v2054)
  t316 = extract<63:56>(v2058)
  t317 = extract<55:48>(v2058)
  t318 = extract<47:40>(v2058)
  t319 = extract<39:32>(v2058)
  t320 = extract<31:24>(v2058)
  t321 = extract<23:16>(v2058)
  t322 = extract<15:8>(v2058)
  t323 = extract<63:56>(v2056)
  t324 = extract<55:48>(v2056)
  t325 = extract<47:40>(v2056)
  t326 = extract<39:32>(v2056)
  t327 = extract<31:24>(v2056)
  t328 = extract<23:16>(v2056)
  t329 = extract<15:8>(v2056)
  t330 = extract<63:56>(v2051)
  t331 = extract<55:48>(v2051)
  t332 = extract<47:40>(v2051)
  t333 = extract<39:32>(v2051)
  t334 = extract<31:24>(v2051)
  t335 = extract<23:16>(v2051)
  t336 = extract<15:8>(v2051)
  t337 = extract<63:56>(v2053)
  t338 = extract<55:48>(v2053)
  t339 = extract<47:40>(v2053)
  t340 = extract<39:32>(v2053)
  t341 = extract<31:24>(v2053)
  t342 = extract<23:16>(v2053)
  t343 = extract<15:8>(v2053)
  t344 = extract<63:56>(v2055)
  t345 = extract<55:48>(v2055)
  t346 = extract<47:40>(v2055)
  t347 = extract<39:32>(v2055)
  t348 = extract<31:24>(v2055)
  t349 = extract<23:16>(v2055)
  t350 = extract<15:8>(v2055)
  t351 = extract<63:56>(v2057)
  t352 = extract<55:48>(v2057)
  t353 = extract<47:40>(v2057)
  t354 = extract<39:32>(v2057)
  t355 = extract<31:24>(v2057)
  t356 = extract<23:16>(v2057)
  t357 = extract<15:8>(v2057)
  t358 = extract<63:56>(v2403)
  t359 = extract<55:48>(v2403)
  t360 = extract<47:40>(v2403)
  t361 = extract<39:32>(v2403)
  t362 = extract<31:24>(v2403)
  t363 = extract<23:16>(v2403)
  t364 = extract<15:8>(v2403)
  t365 = extract<63:56>(v2059)
  t366 = extract<55:48>(v2059)
  t367 = extract<47:40>(v2059)
  t368 = extract<39:32>(v2059)
  t369 = extract<31:24>(v2059)
  t370 = extract<23:16>(v2059)
  t371 = extract<15:8>(v2059)
  t372 = extract<63:56>(v2049)
  t373 = extract<55:48>(v2049)
  t374 = extract<47:40>(v2049)
  t375 = extract<39:32>(v2049)
  t376 = extract<31:24>(v2049)
  t377 = extract<23:16>(v2049)
  t378 = extract<15:8>(v2049)
  t379 = extract<63:56>(v2792)
  t380 = extract<55:48>(v2792)
  t381 = extract<47:40>(v2792)
  t382 = extract<39:32>(v2792)
  t383 = extract<31:24>(v2792)
  t384 = extract<23:16>(v2792)
  t385 = extract<15:8>(v2792)
  t386 = extract<63:56>(v3191)
  t387 = extract<55:48>(v3191)
  t388 = extract<47:40>(v3191)
  t389 = extract<39:32>(v3191)
  t390 = extract<31:24>(v3191)
  t391 = extract<23:16>(v3191)
  t392 = extract<15:8>(v3191)
  t393 = extract<63:56>(v3323)
  t394 = extract<55:48>(v3323)
  t395 = extract<47:40>(v3323)
  t396 = extract<39:32>(v3323)
  t397 = extract<31:24>(v3323)
  t398 = extract<23:16>(v3323)
  t399 = extract<15:8>(v3323)
  t400 = extract<63:56>(v3374)
  t401 = extract<55:48>(v3374)
  t402 = extract<47:40>(v3374)
  t403 = extract<39:32>(v3374)
  t404 = extract<31:24>(v3374)
  t405 = extract<23:16>(v3374)
  t406 = extract<15:8>(v3374)
  t407 = extract<63:56>(v3461)
  t408 = extract<55:48>(v3461)
  t409 = extract<47:40>(v3461)
  t410 = extract<39:32>(v3461)
  t411 = extract<31:24>(v3461)
  t412 = extract<23:16>(v3461)
  t413 = extract<15:8>(v3461)
  t414 = (v3681 - v3688)
  t415 = (0x1 & ((v3617 == 1) ? 0x1 : 0x0))
  t416 = zext<?>(v3702)
  t417 = (extract<31:0>(v3700) & v3703)
  t418 = extract<63:56>(v3707)
  t419 = extract<55:48>(v3707)
  t420 = extract<47:40>(v3707)
  t421 = extract<39:32>(v3707)
  t422 = extract<31:24>(v3706)
  t423 = extract<23:16>(v3706)
  t424 = extract<15:8>(v3706)
  t425 = extract<63:56>(v3725)
  t426 = extract<55:48>(v3725)
  t427 = extract<47:40>(v3725)
  t428 = extract<39:32>(v3725)
  t429 = extract<31:24>(v3725)
  t430 = extract<23:16>(v3725)
  t431 = extract<15:8>(v3725)
  t432 = extract<63:56>(v3836)
  t433 = extract<55:48>(v3836)
  t434 = extract<47:40>(v3836)
  t435 = extract<39:32>(v3836)
  t436 = extract<31:24>(v3836)
  t437 = extract<23:16>(v3836)
  t438 = extract<15:8>(v3836)
  t439 = extract<63:56>(v4161)
  t440 = extract<55:48>(v4161)
  t441 = extract<47:40>(v4161)
  t442 = extract<39:32>(v4161)
  t443 = extract<31:24>(v4161)
  t444 = extract<23:16>(v4161)
  t445 = extract<15:8>(v4161)
  t446 = (v4191 - v4182)
  t447 = (extract<31:0>(v4200) + zext<?>(v4209))
  t448 = extract<63:56>(v4254)
  t449 = extract<55:48>(v4254)
  t450 = extract<47:40>(v4254)
  t451 = extract<39:32>(v4254)
  t452 = extract<31:24>(v4254)
  t453 = extract<23:16>(v4254)
  t454 = extract<15:8>(v4254)
  t455 = extract<63:56>(v4280)
  t456 = extract<55:48>(v4280)
  t457 = extract<47:40>(v4280)
  t458 = extract<39:32>(v4280)
  t459 = extract<31:24>(v4280)
  t460 = extract<23:16>(v4280)
  t461 = extract<15:8>(v4280)
  t462 = extract<63:56>(v4308)
  t463 = extract<55:48>(v4308)
  t464 = extract<47:40>(v4308)
  t465 = extract<39:32>(v4308)
  t466 = extract<31:24>(v4308)
  t467 = extract<23:16>(v4308)
  t468 = extract<15:8>(v4308)
  t469 = extract<63:56>(v4321)
  t470 = extract<55:48>(v4321)
  t471 = extract<47:40>(v4321)
  t472 = extract<39:32>(v4321)
  t473 = extract<31:24>(v4321)
  t474 = extract<23:16>(v4321)
  t475 = extract<15:8>(v4321)
  t476 = extract<63:56>(v4334)
  t477 = extract<55:48>(v4334)
  t478 = extract<47:40>(v4334)
  t479 = extract<39:32>(v4334)
  t480 = extract<31:24>(v4334)
  t481 = extract<23:16>(v4334)
  t482 = extract<15:8>(v4334)
  t483 = extract<63:56>(v4360)
  t484 = extract<55:48>(v4360)
  t485 = extract<47:40>(v4360)
  t486 = extract<39:32>(v4360)
  t487 = extract<31:24>(v4360)
  t488 = extract<23:16>(v4360)
  t489 = extract<15:8>(v4360)
  t490 = extract<63:56>(v4386)
  t491 = extract<55:48>(v4386)
  t492 = extract<47:40>(v4386)
  t493 = extract<39:32>(v4386)
  t494 = extract<31:24>(v4386)
  t495 = extract<23:16>(v4386)
  t496 = extract<15:8>(v4386)
  t497 = extract<63:56>(v5184)
  t498 = extract<55:48>(v5184)
  t499 = extract<47:40>(v5184)
  t500 = extract<39:32>(v5184)
  t501 = extract<31:24>(v5184)
  t502 = extract<23:16>(v5184)
  t503 = extract<15:8>(v5184)
  t504 = extract<63:56>(v5233)
  t505 = extract<55:48>(v5233)
  t506 = extract<47:40>(v5233)
  t507 = extract<39:32>(v5233)
  t508 = extract<31:24>(v5233)
  t509 = extract<23:16>(v5233)
  t510 = extract<15:8>(v5233)
  t511 = extract<63:56>(v5857)
  t512 = extract<55:48>(v5857)
  t513 = extract<47:40>(v5857)
  t514 = extract<39:32>(v5857)
  t515 = extract<31:24>(v5857)
  t516 = extract<23:16>(v5857)
  t517 = extract<15:8>(v5857)
  t518 = (v6377 - v6384)
  t519 = (extract<31:0>(v6401) & extract<31:0>(v6324))
  t520 = extract<63:56>(v6528)
  t521 = extract<55:48>(v6528)
  t522 = extract<47:40>(v6528)
  t523 = extract<39:32>(v6528)
  t524 = extract<31:24>(v6528)
  t525 = extract<23:16>(v6528)
  t526 = extract<15:8>(v6528)
  t527 = (extract<31:0>(v6720) & 0x1)
  t528 = extract<63:56>(v6725)
  t529 = extract<55:48>(v6725)
  t530 = extract<47:40>(v6725)
  t531 = extract<39:32>(v6725)
  t532 = extract<31:24>(v6724)
  t533 = extract<23:16>(v6724)
  t534 = extract<15:8>(v6724)
  t535 = extract<63:56>(v6858)
  t536 = extract<55:48>(v6858)
  t537 = extract<47:40>(v6858)
  t538 = extract<39:32>(v6858)
  t539 = extract<31:24>(v6858)
  t540 = extract<23:16>(v6858)
  t541 = extract<15:8>(v6858)
  t542 = extract<63:56>(v7088)
  t543 = extract<55:48>(v7088)
  t544 = extract<47:40>(v7088)
  t545 = extract<39:32>(v7088)
  t546 = extract<31:24>(v7088)
  t547 = extract<23:16>(v7088)
  t548 = extract<15:8>(v7088)
  t549 = extract<63:56>(v7200)
  t550 = extract<55:48>(v7200)
  t551 = extract<47:40>(v7200)
  t552 = extract<39:32>(v7200)
  t553 = extract<31:24>(v7200)
  t554 = extract<23:16>(v7200)
  t555 = extract<15:8>(v7200)
  t556 = (extract<31:0>(v7247) & extract<31:0>(v7245))
  t557 = extract<63:56>(v7310)
  t558 = extract<55:48>(v7310)
  t559 = extract<47:40>(v7310)
  t560 = extract<39:32>(v7310)
  t561 = extract<31:24>(v7310)
  t562 = extract<23:16>(v7310)
  t563 = extract<15:8>(v7310)
  t564 = extract<63:56>(v7345)
  t565 = extract<55:48>(v7345)
  t566 = extract<47:40>(v7345)
  t567 = extract<39:32>(v7345)
  t568 = extract<31:24>(v7345)
  t569 = extract<23:16>(v7345)
  t570 = extract<15:8>(v7345)
  t571 = extract<63:56>(v7360)
  t572 = extract<55:48>(v7360)
  t573 = extract<47:40>(v7360)
  t574 = extract<39:32>(v7360)
  t575 = extract<31:24>(v7360)
  t576 = extract<23:16>(v7360)
  t577 = extract<15:8>(v7360)
  t578 = extract<63:56>(v7389)
  t579 = extract<55:48>(v7389)
  t580 = extract<47:40>(v7389)
  t581 = extract<39:32>(v7389)
  t582 = extract<31:24>(v7389)
  t583 = extract<23:16>(v7389)
  t584 = extract<15:8>(v7389)
  t585 = (v7249 | 0x1)
  t586 = extract<63:56>(v7536)
  t587 = extract<55:48>(v7536)
  t588 = extract<47:40>(v7536)
  t589 = extract<39:32>(v7536)
  t590 = extract<31:24>(v7536)
  t591 = extract<23:16>(v7536)
  t592 = extract<15:8>(v7536)
  t593 = extract<63:56>(v7526)
  t594 = extract<55:48>(v7526)
  t595 = extract<47:40>(v7526)
  t596 = extract<39:32>(v7526)
  t597 = extract<31:24>(v7526)
  t598 = extract<23:16>(v7526)
  t599 = extract<15:8>(v7526)
  t600 = extract<63:56>(v7598)
  t601 = extract<55:48>(v7598)
  t602 = extract<47:40>(v7598)
  t603 = extract<39:32>(v7598)
  t604 = extract<31:24>(v7598)
  t605 = extract<23:16>(v7598)
  t606 = extract<15:8>(v7598)
  t607 = extract<63:56>(v7620)
  t608 = extract<55:48>(v7620)
  t609 = extract<47:40>(v7620)
  t610 = extract<39:32>(v7620)
  t611 = extract<31:24>(v7620)
  t612 = extract<23:16>(v7620)
  t613 = extract<15:8>(v7620)
  t614 = extract<63:56>(v8014)
  t615 = extract<55:48>(v8014)
  t616 = extract<47:40>(v8014)
  t617 = extract<39:32>(v8014)
  t618 = extract<31:24>(v8014)
  t619 = extract<23:16>(v8014)
  t620 = extract<15:8>(v8014)
  t621 = extract<63:56>(v8035)
  t622 = extract<55:48>(v8035)
  t623 = extract<47:40>(v8035)
  t624 = extract<39:32>(v8035)
  t625 = extract<31:24>(v8035)
  t626 = extract<23:16>(v8035)
  t627 = extract<15:8>(v8035)
  t628 = extract<63:56>(v8138)
  t629 = extract<55:48>(v8138)
  t630 = extract<47:40>(v8138)
  t631 = extract<39:32>(v8138)
  t632 = extract<31:24>(v8138)
  t633 = extract<23:16>(v8138)
  t634 = extract<15:8>(v8138)
  t635 = extract<63:56>(v7914)
  t636 = extract<55:48>(v7914)
  t637 = extract<47:40>(v7914)
  t638 = extract<39:32>(v7914)
  t639 = extract<31:24>(v7914)
  t640 = extract<23:16>(v7914)
  t641 = extract<15:8>(v7914)
  t642 = extract<63:56>(v8186)
  t643 = extract<55:48>(v8186)
  t644 = extract<47:40>(v8186)
  t645 = extract<39:32>(v8186)
  t646 = extract<31:24>(v8186)
  t647 = extract<23:16>(v8186)
  t648 = extract<15:8>(v8186)
  t649 = extract<63:56>(v8251)
  t650 = extract<55:48>(v8251)
  t651 = extract<47:40>(v8251)
  t652 = extract<39:32>(v8251)
  t653 = extract<31:24>(v8251)
  t654 = extract<23:16>(v8251)
  t655 = extract<15:8>(v8251)
  t656 = extract<63:56>(v8282)
  t657 = extract<55:48>(v8282)
  t658 = extract<47:40>(v8282)
  t659 = extract<39:32>(v8282)
  t660 = extract<31:24>(v8282)
  t661 = extract<23:16>(v8282)
  t662 = extract<15:8>(v8282)
  t663 = extract<63:56>(v8325)
  t664 = extract<55:48>(v8325)
  t665 = extract<47:40>(v8325)
  t666 = extract<39:32>(v8325)
  t667 = extract<31:24>(v8325)
  t668 = extract<23:16>(v8325)
  t669 = extract<15:8>(v8325)
  t670 = extract<63:56>(v8380)
  t671 = extract<55:48>(v8380)
  t672 = extract<47:40>(v8380)
  t673 = extract<39:32>(v8380)
  t674 = extract<31:24>(v8380)
  t675 = extract<23:16>(v8380)
  t676 = extract<15:8>(v8380)
  t677 = extract<63:56>(v8415)
  t678 = extract<55:48>(v8415)
  t679 = extract<47:40>(v8415)
  t680 = extract<39:32>(v8415)
  t681 = extract<31:24>(v8415)
  t682 = extract<23:16>(v8415)
  t683 = extract<15:8>(v8415)
  t684 = extract<63:56>(v8434)
  t685 = extract<55:48>(v8434)
  t686 = extract<47:40>(v8434)
  t687 = extract<39:32>(v8434)
  t688 = extract<31:24>(v8434)
  t689 = extract<23:16>(v8434)
  t690 = extract<15:8>(v8434)
  t691 = extract<63:56>(v8489)
  t692 = extract<55:48>(v8489)
  t693 = extract<47:40>(v8489)
  t694 = extract<39:32>(v8489)
  t695 = extract<31:24>(v8489)
  t696 = extract<23:16>(v8489)
  t697 = extract<15:8>(v8489)
  t698 = extract<63:56>(v8625)
  t699 = extract<55:48>(v8625)
  t700 = extract<47:40>(v8625)
  t701 = extract<39:32>(v8625)
  t702 = extract<31:24>(v8625)
  t703 = extract<23:16>(v8625)
  t704 = extract<15:8>(v8625)
  t705 = extract<7:0>(v8790)
  t706 = (0x2 * extract<7:0>(v8790))
  t707 = (0x3 * extract<7:0>(v8790))
  t708 = (0x4 * extract<7:0>(v8790))
  t709 = (0x5 * extract<7:0>(v8790))
  t710 = (0x6 * extract<7:0>(v8790))
  t711 = (0x7 * extract<7:0>(v8790))
  t712 = (0x8 * extract<7:0>(v8790))
  t713 = (0x9 * extract<7:0>(v8790))
  t714 = (0xa * extract<7:0>(v8790))
  t715 = (0xb * extract<7:0>(v8790))
  t716 = (0xc * extract<7:0>(v8790))
  t717 = (0xd * extract<7:0>(v8790))
  t718 = (0xe * extract<7:0>(v8790))
  t719 = (0xf * extract<7:0>(v8790))
  t720 = (0x10 * extract<7:0>(v8790))
  t721 = (0x11 * extract<7:0>(v8790))
  t722 = (0x12 * extract<7:0>(v8790))
  t723 = (0x13 * extract<7:0>(v8790))
  t724 = (0x14 * extract<7:0>(v8790))
  t725 = (0x15 * extract<7:0>(v8790))
  t726 = (0x16 * extract<7:0>(v8790))
  t727 = (0x17 * extract<7:0>(v8790))
  t728 = (0x18 * extract<7:0>(v8790))
  t729 = (0x19 * extract<7:0>(v8790))
  t730 = (0x1a * extract<7:0>(v8790))
  t731 = (0x1b * extract<7:0>(v8790))
  t732 = (0x1c * extract<7:0>(v8790))
  t733 = (0x1d * extract<7:0>(v8790))
  t734 = (0x1e * extract<7:0>(v8790))
  t735 = (0x1f * extract<7:0>(v8790))
  t736 = (0x20 * extract<7:0>(v8790))
  t737 = (0x21 * extract<7:0>(v8790))
  t738 = (0x22 * extract<7:0>(v8790))
  t739 = (0x23 * extract<7:0>(v8790))
  t740 = (0x24 * extract<7:0>(v8790))
  t741 = (0x25 * extract<7:0>(v8790))
  t742 = (0x26 * extract<7:0>(v8790))
  t743 = (0x27 * extract<7:0>(v8790))
  t744 = (0x28 * extract<7:0>(v8790))
  t745 = (0x29 * extract<7:0>(v8790))
  t746 = (0x2a * extract<7:0>(v8790))
  t747 = (0x2b * extract<7:0>(v8790))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140037d4c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a18099: mov rbp, rsp
    rbp = v2770;

    // 0x140a180a3: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x140a180a8: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140a180bb: sub r14, r11
    r14 = t1;

    // 0x140a180cf: mov rdx, rcx
    rdx = v2828;

    // 0x140a180d2: mov r8, rcx
    r8 = v2828;

    // 0x140a180d5: xor rdx, rax
    rdx = v2830;

    // 0x140a180dc: mov rcx, rdx
    rcx = v2843;

    // 0x140a180e3: mov rsi, rdx
    rsi = v2843;

    // 0x140a180f0: mov rdi, rsi
    rdi = v2872;

    // 0x140a180fd: mov rsi, r8
    rsi = v2834;

    // 0x140a18100: mov r10, r8
    r10 = v2834;

    // 0x140a18103: xor rsi, rdx
    rsi = v2881;

    // 0x140a1810a: mov rcx, rsi
    rcx = v2894;

    // 0x140a18111: mov r8, rsi
    r8 = v2894;

    // 0x140a18118: shr r8, cl
    r8 = v2909;

    // 0x140a18149: mov rdx, r10
    rdx = v2885;

    // 0x140a18153: xor rdx, rax
    rdx = v2974;

    // 0x140a1815a: mov rcx, rdx
    rcx = v2996;

    // 0x140a18161: mov r8, rdx
    r8 = v2996;

    // 0x140a18175: mov rax, rdi
    rax = v2923;

    // 0x140a18194: or rcx, rsi
    rcx = v2954;

    // 0x140a181a4: mov r8, r10
    r8 = v2885;

    // 0x140a181a7: xor r8, rsi
    r8 = v3090;

    // 0x140a181ae: mov rcx, r8
    rcx = v3101;

    // 0x140a181b5: mov r10, r8
    r10 = v3101;

    // 0x140a181d9: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140a181f3: imul r14, rax
    r14 = v2809;

    // 0x140a1820d: mov rdx, rax
    rdx = v3223;

    // 0x140a1823e: or r8, rdx
    r8 = v3225;

    // 0x140a1824c: sub rax, r11
    rax = t2;

    // 0x140a1824f: sub rax, r14
    rax = t3;

    // 0x140a18252: imul rax, r8
    rax = v3315;

    // 0x140a18270: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140a18282: mov r11, rax
    r11 = v3368;

    // 0x140a18285: mov r8, rax
    r8 = v3368;

    // 0x140a18288: xor r11, r10
    r11 = t4;

    // 0x140a1828b: imul r11, r10
    r11 = t5;

    // 0x140a1828f: mov rcx, r11
    rcx = v3383;

    // 0x140a18292: shr rcx, 0x3c
    rcx = t6;

    // 0x140a18296: mov rax, r11
    rax = v3383;

    // 0x140a18299: shr rax, 0x20
    rax = t7;

    // 0x140a1829d: shr rax, cl
    rax = t8;

    // 0x140a182aa: mov r15, r8
    r15 = v3374;

    // 0x140a182ad: xor r15, rbx
    r15 = t9;

    // 0x140a182b0: imul r15, rbx
    r15 = t10;

    // 0x140a182b4: mov rcx, r15
    rcx = v3423;

    // 0x140a182b7: shr rcx, 0x3c
    rcx = t11;

    // 0x140a182bb: mov rsi, r12
    rsi = v2673;

    // 0x140a182be: mov r12, r15
    r12 = v3423;

    // 0x140a182c1: shr r12, 0x20
    r12 = t12;

    // 0x140a182c5: shr r12, cl
    r12 = t13;

    // 0x140a182c8: xor rax, r11
    rax = t14;

    // 0x140a182cb: imul rax, r10
    rax = t15;

    // 0x140a182cf: xor r12, r15
    r12 = t16;

    // 0x140a182d2: imul r12, rbx
    r12 = t17;

    // 0x140a182d6: xor r12, rax
    r12 = t18;

    // 0x140a182e3: xor r10, r12
    r10 = t19;

    // 0x140a182f4: mov rbx, r8
    rbx = v3374;

    // 0x140a182f7: xor rbx, r11
    rbx = t20;

    // 0x140a182fa: imul rbx, r11
    rbx = t21;

    // 0x140a182fe: mov rcx, rbx
    rcx = v3514;

    // 0x140a18301: shr rcx, 0x3c
    rcx = t22;

    // 0x140a18305: mov r15, rbx
    r15 = v3514;

    // 0x140a18308: shr r15, 0x20
    r15 = t23;

    // 0x140a1830c: shr r15, cl
    r15 = t24;

    // 0x140a1830f: xor r15, rbx
    r15 = t25;

    // 0x140a18312: imul r15, r11
    r15 = t26;

    // 0x140a1831a: xor r15, rax
    r15 = t27;

    // 0x140a18327: xor rcx, r15
    rcx = t28;

    // 0x140a1833b: or rcx, r10
    rcx = t29;

    // 0x140a1833e: sete bl
    rbx = t30;

    // 0x140a1834b: mov r11, r8
    r11 = v3374;

    // 0x140a1834e: xor r11, r10
    r11 = t31;

    // 0x140a18351: imul r11, r10
    r11 = t32;

    // 0x140a18355: mov rcx, r11
    rcx = v3632;

    // 0x140a18358: shr rcx, 0x3c
    rcx = t33;

    // 0x140a1835c: mov r15, r11
    r15 = v3632;

    // 0x140a1835f: shr r15, 0x20
    r15 = t34;

    // 0x140a18363: shr r15, cl
    r15 = t35;

    // 0x140a18366: xor r15, r11
    r15 = t36;

    // 0x140a18369: imul r15, r10
    r15 = t37;

    // 0x140a1836f: and cl, bl
    rcx = t38;

    // 0x140a18371: xor r15, rax
    r15 = t39;

    // 0x140a18387: sete r8b
    r8 = t40;

    // 0x140a1838b: movzx ecx, cl
    rcx = t41;

    // 0x140a1838e: and r8d, ecx
    r8 = t42;

    // 0x140a18398: mov rdx, qword ptr [rsi + 8]
    rdx = v2048;

    // 0x140a183a6: mov r15, rdx
    r15 = v3725;

    // 0x140a183a9: xor r15, r11
    r15 = t43;

    // 0x140a183ac: imul r15, r11
    r15 = t44;

    // 0x140a183b0: mov rcx, r15
    rcx = v3738;

    // 0x140a183b3: shr rcx, 0x3c
    rcx = t45;

    // 0x140a183b7: mov r10, r15
    r10 = v3738;

    // 0x140a183ba: shr r10, 0x20
    r10 = t46;

    // 0x140a183be: shr r10, cl
    r10 = t47;

    // 0x140a183cb: mov r12, rdx
    r12 = v3725;

    // 0x140a183ce: xor r12, rbx
    r12 = t48;

    // 0x140a183d1: imul r12, rbx
    r12 = t49;

    // 0x140a183d5: mov rcx, r12
    rcx = v3778;

    // 0x140a183d8: shr rcx, 0x3c
    rcx = t50;

    // 0x140a183dc: mov rax, r12
    rax = v3778;

    // 0x140a183df: shr rax, 0x20
    rax = t51;

    // 0x140a183e3: shr rax, cl
    rax = t52;

    // 0x140a183e6: xor r10, r15
    r10 = t53;

    // 0x140a183e9: imul r10, r11
    r10 = t54;

    // 0x140a183ed: xor rax, r12
    rax = t55;

    // 0x140a183f0: imul rax, rbx
    rax = t56;

    // 0x140a183f4: xor r10, rax
    r10 = t57;

    // 0x140a183f7: mov r12, rax
    r12 = v3825;

    // 0x140a18404: xor r11, r10
    r11 = t58;

    // 0x140a18411: mov rax, rdx
    rax = v3725;

    // 0x140a1841b: mov rbx, rdx
    rbx = v3725;

    // 0x140a1841e: xor rbx, r10
    rbx = t59;

    // 0x140a18421: imul rbx, r10
    rbx = t60;

    // 0x140a18425: mov rcx, rbx
    rcx = v3871;

    // 0x140a18428: shr rcx, 0x3c
    rcx = t61;

    // 0x140a1842c: mov r15, rbx
    r15 = v3871;

    // 0x140a1842f: shr r15, 0x20
    r15 = t62;

    // 0x140a18433: shr r15, cl
    r15 = t63;

    // 0x140a18436: xor r15, rbx
    r15 = t64;

    // 0x140a18439: imul r15, r10
    r15 = t65;

    // 0x140a1843d: xor r15, r12
    r15 = t66;

    // 0x140a18440: mov rdx, r12
    rdx = v3836;

    // 0x140a18454: xor r10, r15
    r10 = t67;

    // 0x140a18461: mov r15, rax
    r15 = v3849;

    // 0x140a18464: xor r15, rbx
    r15 = t68;

    // 0x140a18467: imul r15, rbx
    r15 = t69;

    // 0x140a1846b: mov rcx, r15
    rcx = v3951;

    // 0x140a1846e: shr rcx, 0x3c
    rcx = t70;

    // 0x140a18472: mov r12, r15
    r12 = v3951;

    // 0x140a18475: shr r12, 0x20
    r12 = t71;

    // 0x140a18479: shr r12, cl
    r12 = t72;

    // 0x140a1847c: or r10, r11
    r10 = t73;

    // 0x140a1847f: xor r12, r15
    r12 = t74;

    // 0x140a18482: imul r12, rbx
    r12 = t75;

    // 0x140a18486: xor r12, rdx
    r12 = t76;

    // 0x140a18493: xor rcx, r12
    rcx = t77;

    // 0x140a18496: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3355;

    // 0x140a184a2: or rcx, r10
    rcx = t78;

    // 0x140a184a5: sete r11b
    r11 = t79;

    // 0x140a184a9: or r14, qword ptr [rbp - 0x68]
    r14 = v3594;

    // 0x140a184be: or r14, rax
    r14 = v4041;

    // 0x140a184c8: or rdi, r14
    rdi = v4072;

    // 0x140a184cb: or rdi, qword ptr [rbp - 0x28]
    rdi = v4090;

    // 0x140a184d9: or rdi, r11
    rdi = v4097;

    // 0x140a184dc: or r9, r8
    r9 = v3707;

    // 0x140a184df: or r9, rdi
    r9 = t80;

    // 0x140a184ec: imul rax, r9
    rax = t81;

    // 0x140a184fa: add rcx, rax
    rcx = t82;

    // 0x140a184fd: mov rdi, rsi
    rdi = v3436;

    // 0x140a18500: imul rcx, qword ptr [rsi + 0x150]
    rcx = t83;

    // 0x140a18519: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2792;

    // 0x140a1851d: mov rsi, rdx
    rsi = v4178;

    // 0x140a18520: and rsi, rax
    rsi = t84;

    // 0x140a18523: lea r10, [rdx + 8]
    r10 = t85;

    // 0x140a18527: and r10, rax
    r10 = t86;

    // 0x140a1852a: mov rax, rdx
    rax = v4178;

    // 0x140a1852d: shr rax, 0x27
    rax = t87;

    // 0x140a18534: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3191;

    // 0x140a18538: lea rsi, [rsi + rdx]
    rsi = t88;

    // 0x140a1853c: adc eax, 0
    rax = t89;

    // 0x140a1853f: mov r14, rdi
    r14 = v4159;

    // 0x140a18549: mov rdi, qword ptr [rdi]
    rdi = v2710;

    // 0x140a18553: mov rdi, qword ptr [r14 + 0x30]
    rdi = v2050;

    // 0x140a18569: mov rdi, qword ptr [r14 + 0x88]
    rdi = v2058;

    // 0x140a18577: mov r11, qword ptr [r14 + 0xa8]
    r11 = v2315;

    // 0x140a1857e: mov r9, qword ptr [r14 + 0xc0]
    r9 = v2390;

    // 0x140a18589: mov rdi, qword ptr [r14 + 0xe8]
    rdi = v2051;

    // 0x140a18597: mov rdx, qword ptr [r14 + 0xf8]
    rdx = v2053;

    // 0x140a185a5: mov rdi, qword ptr [r14 + 0x100]
    rdi = v2055;

    // 0x140a185c1: mov rdx, qword ptr [r14 + 0x120]
    rdx = v2057;

    // 0x140a185dd: mov rdx, qword ptr [r14 + 0x170]
    rdx = v2049;

    // 0x140a185e8: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3323;

    // 0x140a185f4: shl rax, 0x27
    rax = t90;

    // 0x140a185f8: or rax, r10
    rax = t91;

    // 0x140a18602: mov rdx, r12
    rdx = v4428;

    // 0x140a18605: sub rdx, rax
    rdx = t92;

    // 0x140a18608: mov r14, qword ptr [rbp - 0x38]
    r14 = v3173;

    // 0x140a1860c: imul rdx, r14
    rdx = v4432;

    // 0x140a18617: mov rsi, r15
    rsi = v4446;

    // 0x140a1861a: sub rsi, rax
    rsi = t93;

    // 0x140a1861d: lea r9, [rdx + rax]
    r9 = t94;

    // 0x140a18621: sub rsi, rdx
    rsi = t95;

    // 0x140a18631: mov rdi, r11
    rdi = v4293;

    // 0x140a1864c: imul r11, r14
    r11 = v4508;

    // 0x140a18650: mov rax, r15
    rax = v4446;

    // 0x140a18662: mov r8, qword ptr [rbp - 0x40]
    r8 = v3287;

    // 0x140a18666: imul r10, r8
    r10 = v4532;

    // 0x140a1866d: imul rsi, r8
    rsi = v4460;

    // 0x140a1867a: mov rbx, r10
    rbx = v4574;

    // 0x140a1867d: or rbx, r11
    rbx = v4576;

    // 0x140a18680: add r11, r10
    r11 = v4576;

    // 0x140a18690: add r10, rbx
    r10 = v4595;

    // 0x140a186bd: or r10, r15
    r10 = v4665;

    // 0x140a186ec: imul r9, r14
    r9 = v4720;

    // 0x140a186f6: mov r15, qword ptr [rbp - 0x48]
    r15 = v4293;

    // 0x140a18700: mov rbx, r8
    rbx = v4556;

    // 0x140a18703: imul rsi, r8
    rsi = v4734;

    // 0x140a18712: mov r10, rsi
    r10 = v4774;

    // 0x140a18715: or r10, r9
    r10 = v4776;

    // 0x140a18718: add r9, rsi
    r9 = v4776;

    // 0x140a18728: add rsi, r10
    rsi = v4795;

    // 0x140a18740: or rsi, r11
    rsi = v4859;

    // 0x140a1876f: mov r8, r14
    r8 = v4440;

    // 0x140a18772: imul rsi, r14
    rsi = v4905;

    // 0x140a18782: imul rcx, rbx
    rcx = v4921;

    // 0x140a18792: mov r14, qword ptr [rbp - 0x20]
    r14 = v4401;

    // 0x140a187c9: imul rcx, r8
    rcx = v5026;

    // 0x140a187cd: mov r10, r8
    r10 = v4907;

    // 0x140a187d6: imul rdx, rbx
    rdx = v5042;

    // 0x140a187da: mov r14, rbx
    r14 = v4760;

    // 0x140a18817: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3355;

    // 0x140a1881f: add rcx, r9
    rcx = v5121;

    // 0x140a1884a: and r8, qword ptr [rbp - 0xd8]
    r8 = t96;

    // 0x140a18865: sub rdx, r8
    rdx = t97;

    // 0x140a18872: add rsi, rdx
    rsi = t98;

    // 0x140a18879: add rsi, r8
    rsi = v5184;

    // 0x140a188ab: imul rdx, r10
    rdx = v5273;

    // 0x140a188b2: imul rcx, r14
    rcx = v5287;

    // 0x140a188b6: mov rax, r15
    rax = v4742;

    // 0x140a188f9: imul rdx, r10
    rdx = v5344;

    // 0x140a1891a: imul rdi, qword ptr [rbp - 0x30]
    rdi = v5384;

    // 0x140a1893c: imul rdx, qword ptr [rbp - 0x10]
    rdx = v5423;

    // 0x140a18951: mov r10, rax
    r10 = v5473;

    // 0x140a1895a: mov r8, qword ptr [rbp - 0x60]
    r8 = v2794;

    // 0x140a1895e: mov rcx, r8
    rcx = v5499;

    // 0x140a1896f: mov rax, rcx
    rax = v5503;

    // 0x140a18975: mov rsi, rax
    rsi = v5514;

    // 0x140a189aa: mov r8, rdx
    r8 = v5559;

    // 0x140a189ad: mov r10, rax
    r10 = v5558;

    // 0x140a189b0: add r10, rsi
    r10 = v5519;

    // 0x140a189e6: mov r11, r10
    r11 = v5567;

    // 0x140a189ed: mov r13, r10
    r13 = v5567;

    // 0x140a18a33: mov rax, r10
    rax = v5567;

    // 0x140a18a71: mov rcx, qword ptr [rcx + r9]
    rcx = v5233;

    // 0x140a18a7d: seta cl
    rcx = t99;

    // 0x140a18a80: or cl, r12b
    rcx = t99;

    // 0x140a18ab1: mov rax, qword ptr [rbp - 0x50]
    rax = v4295;

    // 0x140a18ac8: imul rdx, qword ptr [rbp - 0x10]
    rdx = v5963;

    // 0x140a18b06: add rax, rsi
    rax = v6024;

    // 0x140a18b09: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5523;

    // 0x140a18b1b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4386;

    // 0x140a18b1f: mov rdi, rsi
    rdi = v6055;

    // 0x140a18b22: xor rdi, rdx
    rdi = t100;

    // 0x140a18b25: imul rdi, rdx
    rdi = t101;

    // 0x140a18b29: mov rcx, rdi
    rcx = v6066;

    // 0x140a18b2c: shr rcx, 0x3c
    rcx = t102;

    // 0x140a18b30: mov rax, rdi
    rax = v6066;

    // 0x140a18b33: shr rax, 0x20
    rax = t103;

    // 0x140a18b37: shr rax, cl
    rax = t104;

    // 0x140a18b44: mov r9, rsi
    r9 = v6055;

    // 0x140a18b47: mov r10, rsi
    r10 = v6055;

    // 0x140a18b4a: xor r9, r8
    r9 = t105;

    // 0x140a18b4d: imul r9, r8
    r9 = t106;

    // 0x140a18b51: mov rcx, r9
    rcx = v6108;

    // 0x140a18b54: shr rcx, 0x3c
    rcx = t107;

    // 0x140a18b58: mov rsi, r9
    rsi = v6108;

    // 0x140a18b5b: shr rsi, 0x20
    rsi = t108;

    // 0x140a18b5f: shr rsi, cl
    rsi = t109;

    // 0x140a18b62: xor rax, rdi
    rax = t110;

    // 0x140a18b65: imul rax, rdx
    rax = t111;

    // 0x140a18b69: xor rsi, r9
    rsi = t112;

    // 0x140a18b6c: imul rsi, r8
    rsi = t113;

    // 0x140a18b70: xor rax, rsi
    rax = t114;

    // 0x140a18b7d: add rdx, rax
    rdx = t115;

    // 0x140a18b8a: mov rdi, r10
    rdi = v6099;

    // 0x140a18b8d: xor rdi, rax
    rdi = t116;

    // 0x140a18b90: imul rdi, rax
    rdi = t117;

    // 0x140a18b94: mov rcx, rdi
    rcx = v6187;

    // 0x140a18b97: shr rcx, 0x3c
    rcx = t118;

    // 0x140a18b9b: mov r8, rdi
    r8 = v6187;

    // 0x140a18b9e: shr r8, 0x20
    r8 = t119;

    // 0x140a18ba2: shr r8, cl
    r8 = t120;

    // 0x140a18ba5: xor r8, rdi
    r8 = t121;

    // 0x140a18ba8: imul r8, rax
    r8 = t122;

    // 0x140a18bac: xor r8, rsi
    r8 = t123;

    // 0x140a18bb9: xor rdi, r8
    rdi = t124;

    // 0x140a18bc6: mov r8, r10
    r8 = v6099;

    // 0x140a18bc9: xor r8, rax
    r8 = t125;

    // 0x140a18bcc: imul r8, rax
    r8 = t126;

    // 0x140a18bd0: mov rcx, r8
    rcx = v6254;

    // 0x140a18bd3: shr rcx, 0x3c
    rcx = t127;

    // 0x140a18bd7: mov r9, r8
    r9 = v6254;

    // 0x140a18bda: shr r9, 0x20
    r9 = t128;

    // 0x140a18bde: shr r9, cl
    r9 = t129;

    // 0x140a18be1: xor r9, r8
    r9 = t130;

    // 0x140a18be4: imul r9, rax
    r9 = t131;

    // 0x140a18be8: xor r9, rsi
    r9 = t132;

    // 0x140a18bf5: xor rcx, r9
    rcx = t133;

    // 0x140a18bfa: or rcx, rdi
    rcx = t134;

    // 0x140a18bfd: sete al
    rax = t135;

    // 0x140a18c0a: mov r8, r10
    r8 = v6099;

    // 0x140a18c0d: xor r8, rdi
    r8 = t136;

    // 0x140a18c10: imul r8, rdi
    r8 = t137;

    // 0x140a18c14: mov rcx, r8
    rcx = v6337;

    // 0x140a18c17: shr rcx, 0x3c
    rcx = t138;

    // 0x140a18c1b: mov r9, r8
    r9 = v6337;

    // 0x140a18c1e: shr r9, 0x20
    r9 = t139;

    // 0x140a18c22: shr r9, cl
    r9 = t140;

    // 0x140a18c25: xor r9, r8
    r9 = t141;

    // 0x140a18c28: imul r9, rdi
    r9 = t142;

    // 0x140a18c2c: xor r9, rsi
    r9 = t143;

    // 0x140a18c3f: sete r8b
    r8 = t144;

    // 0x140a18c43: and r8d, eax
    r8 = t145;

    // 0x140a18c50: mov r9, qword ptr [rbp - 0x58]
    r9 = v2792;

    // 0x140a18c54: mov rdi, r9
    rdi = v6413;

    // 0x140a18c57: xor rdi, rsi
    rdi = t146;

    // 0x140a18c5a: imul rdi, rsi
    rdi = t147;

    // 0x140a18c5e: mov rcx, rdi
    rcx = v6424;

    // 0x140a18c61: shr rcx, 0x3c
    rcx = t148;

    // 0x140a18c65: mov rax, rdi
    rax = v6424;

    // 0x140a18c68: shr rax, 0x20
    rax = t149;

    // 0x140a18c6c: shr rax, cl
    rax = t150;

    // 0x140a18c6f: imul r8, rdx
    r8 = t151;

    // 0x140a18c73: xor rax, rdi
    rax = t152;

    // 0x140a18c76: imul rax, rsi
    rax = t153;

    // 0x140a18c84: mov rdi, r9
    rdi = v6413;

    // 0x140a18c87: xor rdi, rdx
    rdi = t154;

    // 0x140a18c8a: imul rdi, rdx
    rdi = t155;

    // 0x140a18c8e: mov rcx, rdi
    rcx = v6479;

    // 0x140a18c91: shr rcx, 0x3c
    rcx = t156;

    // 0x140a18c95: mov rsi, rdi
    rsi = v6479;

    // 0x140a18c98: shr rsi, 0x20
    rsi = t157;

    // 0x140a18c9c: shr rsi, cl
    rsi = t158;

    // 0x140a18c9f: xor rsi, rdi
    rsi = t159;

    // 0x140a18ca2: imul rsi, rdx
    rsi = t160;

    // 0x140a18ca6: xor rax, rsi
    rax = t161;

    // 0x140a18cb3: xor rcx, rax
    rcx = t162;

    // 0x140a18cb6: mov r11, rcx
    r11 = v6528;

    // 0x140a18cca: mov rdi, r9
    rdi = v6413;

    // 0x140a18ccd: mov rdx, r9
    rdx = v6413;

    // 0x140a18cd0: xor rdi, rax
    rdi = t163;

    // 0x140a18cd3: imul rdi, rax
    rdi = t164;

    // 0x140a18cd7: mov rcx, rdi
    rcx = v6561;

    // 0x140a18cda: shr rcx, 0x3c
    rcx = t165;

    // 0x140a18cde: mov r9, rdi
    r9 = v6561;

    // 0x140a18ce1: shr r9, 0x20
    r9 = t166;

    // 0x140a18ce5: shr r9, cl
    r9 = t167;

    // 0x140a18ce8: xor r9, rdi
    r9 = t168;

    // 0x140a18ceb: imul r9, rax
    r9 = t169;

    // 0x140a18cef: xor r9, rsi
    r9 = t170;

    // 0x140a18cfe: xor rax, r9
    rax = t171;

    // 0x140a18d01: sete cl
    rcx = t172;

    // 0x140a18d12: mov r9, rdx
    r9 = v6552;

    // 0x140a18d15: xor r9, rdi
    r9 = t173;

    // 0x140a18d18: imul r9, rdi
    r9 = t174;

    // 0x140a18d1c: mov rcx, r9
    rcx = v6648;

    // 0x140a18d1f: shr rcx, 0x3c
    rcx = t175;

    // 0x140a18d23: mov r10, r9
    r10 = v6648;

    // 0x140a18d26: shr r10, 0x20
    r10 = t176;

    // 0x140a18d2a: shr r10, cl
    r10 = t177;

    // 0x140a18d2d: xor r10, r9
    r10 = t178;

    // 0x140a18d30: imul r10, rdi
    r10 = t179;

    // 0x140a18d34: xor r10, rsi
    r10 = t180;

    // 0x140a18d41: xor rsi, r10
    rsi = t181;

    // 0x140a18d44: or rax, r11
    rax = t182;

    // 0x140a18d47: or rax, rsi
    rax = t183;

    // 0x140a18d4f: setne al
    rax = t184;

    // 0x140a18d52: mov r9, qword ptr [rbp - 0x30]
    r9 = v3244;

    // 0x140a18d56: and eax, r9d
    rax = t185;

    // 0x140a18d59: mov rdx, rax
    rdx = v6725;

    // 0x140a18d6a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2885;

    // 0x140a18d71: xor rdi, rax
    rdi = v6745;

    // 0x140a18d78: mov rcx, rdi
    rcx = v6756;

    // 0x140a18d7f: mov r10, rdi
    r10 = v6756;

    // 0x140a18d89: mov r14, qword ptr [rbp - 0x38]
    r14 = v3173;

    // 0x140a18db3: sub rdi, r8
    rdi = t186;

    // 0x140a18db6: add rdi, 0xc1fe
    rdi = t187;

    // 0x140a18dbd: imul rdi, rdx
    rdi = t188;

    // 0x140a18dc1: mov rax, qword ptr [rbp - 0xe8]
    rax = v4241;

    // 0x140a18dc8: lea r13, [r8 + rax]
    r13 = t189;

    // 0x140a18dd0: add r8, rdi
    r8 = t190;

    // 0x140a18dd3: mov rax, r10
    rax = v6816;

    // 0x140a18dd6: sub rax, r8
    rax = t191;

    // 0x140a18de3: mov r9, qword ptr [rbp - 0x80]
    r9 = v3374;

    // 0x140a18de7: xor r9, r10
    r9 = t192;

    // 0x140a18dea: imul r9, r10
    r9 = t193;

    // 0x140a18dee: mov rcx, r9
    rcx = v6900;

    // 0x140a18df1: shr rcx, 0x3c
    rcx = t194;

    // 0x140a18df5: mov r11, r9
    r11 = v6900;

    // 0x140a18df8: mov rbx, r9
    rbx = v6900;

    // 0x140a18dfb: shr r11, 0x20
    r11 = t195;

    // 0x140a18dff: shr r11, cl
    r11 = t196;

    // 0x140a18e0c: add r9, rax
    r9 = t197;

    // 0x140a18e0f: xor r11, rbx
    r11 = t198;

    // 0x140a18e12: imul r11, r10
    r11 = t199;

    // 0x140a18e16: xor r11, qword ptr [rbp - 0x78]
    r11 = t200;

    // 0x140a18e1a: imul r9, r14
    r9 = v6933;

    // 0x140a18e1e: add r8, r9
    r8 = t201;

    // 0x140a18e2b: sub rdx, r8
    rdx = t202;

    // 0x140a18e2e: imul rdx, qword ptr [rbp - 0xc0]
    rdx = v6973;

    // 0x140a18e36: sub r11, r8
    r11 = t203;

    // 0x140a18e39: sub r11, rdx
    r11 = t204;

    // 0x140a18e46: add r10, r11
    r10 = t205;

    // 0x140a18e49: imul r10, qword ptr [rbp - 0xb8]
    r10 = t206;

    // 0x140a18e51: lea rbx, [rdx + r10]
    rbx = t207;

    // 0x140a18e5f: sub r15, r8
    r15 = t208;

    // 0x140a18e62: sub r15, rbx
    r15 = t209;

    // 0x140a18e6f: mov r14, qword ptr [rbp - 0x118]
    r14 = v3725;

    // 0x140a18e76: mov rax, r14
    rax = v7037;

    // 0x140a18e79: xor rax, r11
    rax = t210;

    // 0x140a18e7c: imul rax, r11
    rax = t211;

    // 0x140a18e80: mov rcx, rax
    rcx = v7048;

    // 0x140a18e83: shr rcx, 0x3c
    rcx = t212;

    // 0x140a18e87: mov r12, rax
    r12 = v7048;

    // 0x140a18e8a: shr r12, 0x20
    r12 = t213;

    // 0x140a18e8e: shr r12, cl
    r12 = t214;

    // 0x140a18e91: xor r12, rax
    r12 = t215;

    // 0x140a18e94: imul r12, r11
    r12 = t216;

    // 0x140a18e98: xor r12, qword ptr [rbp - 0x110]
    r12 = t217;

    // 0x140a18ea6: sub r12, r8
    r12 = t218;

    // 0x140a18ea9: sub r12, rdx
    r12 = t219;

    // 0x140a18eac: sub r12, r10
    r12 = t220;

    // 0x140a18eb7: sub r12, r15
    r12 = v7122;

    // 0x140a18ec4: add rax, r12
    rax = t221;

    // 0x140a18ec7: add rdi, r13
    rdi = t222;

    // 0x140a18eca: add rdi, r9
    rdi = t223;

    // 0x140a18ecd: add rdi, rbx
    rdi = t224;

    // 0x140a18ed0: add rdi, r15
    rdi = v7168;

    // 0x140a18edd: add rcx, rdi
    rcx = t225;

    // 0x140a18ee0: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4104;

    // 0x140a18eeb: add rcx, rax
    rcx = v7186;

    // 0x140a18ef2: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4360;

    // 0x140a18ef9: sub r14, rdi
    r14 = t226;

    // 0x140a18efc: mov r10, r14
    r10 = v7221;

    // 0x140a18f01: or rsi, qword ptr [rbp - 0xf8]
    rsi = t227;

    // 0x140a18f08: sete al
    rax = t228;

    // 0x140a18f0b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6624;

    // 0x140a18f0f: and ebx, eax
    rbx = t229;

    // 0x140a18f1b: mov r8, qword ptr [rbp - 0x18]
    r8 = v6725;

    // 0x140a18f1f: imul r14, r8
    r14 = t230;

    // 0x140a18f2d: imul r8, rax
    r8 = t231;

    // 0x140a18f31: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4072;

    // 0x140a18f38: or r12, r11
    r12 = v7271;

    // 0x140a18f3b: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3707;

    // 0x140a18f42: or r12, rdx
    r12 = t232;

    // 0x140a18f45: mov r15, qword ptr [rbp - 0xb0]
    r15 = v4041;

    // 0x140a18f4c: or r15, rdx
    r15 = t233;

    // 0x140a18f59: add rcx, r8
    rcx = t234;

    // 0x140a18f5c: mov rax, qword ptr [rbp - 0x38]
    rax = v6787;

    // 0x140a18f60: imul rcx, rax
    rcx = v7300;

    // 0x140a18f68: sub r8, rcx
    r8 = t235;

    // 0x140a18f75: add rsi, r8
    rsi = t236;

    // 0x140a18f78: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3594;

    // 0x140a18f7f: imul rsi, rcx
    rsi = v7335;

    // 0x140a18f87: sub r8, rsi
    r8 = t237;

    // 0x140a18f98: add rsi, r8
    rsi = t238;

    // 0x140a18f9b: imul rsi, rdx
    rsi = t239;

    // 0x140a18fa3: or rdx, rcx
    rdx = t240;

    // 0x140a18fa6: or ebx, eax
    rbx = t241;

    // 0x140a18fa8: mov r8, qword ptr [rbp - 0x68]
    r8 = v3274;

    // 0x140a18fac: or r8, rbx
    r8 = v7412;

    // 0x140a18faf: mov rax, r8
    rax = v7421;

    // 0x140a18fb2: imul rax, r10
    rax = t242;

    // 0x140a18fb6: lea rcx, [rax + rdi]
    rcx = t243;

    // 0x140a18fba: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5567;

    // 0x140a18fc1: sub rdi, rcx
    rdi = t244;

    // 0x140a18fc4: imul rdi, rdx
    rdi = t245;

    // 0x140a18fd6: imul rsi, qword ptr [rbp - 0x58]
    rsi = t246;

    // 0x140a18fdb: sub rsi, rcx
    rsi = t247;

    // 0x140a18fde: add rcx, rdi
    rcx = t248;

    // 0x140a18fe1: sub rsi, rdi
    rsi = t249;

    // 0x140a18fe4: add rdi, rax
    rdi = t250;

    // 0x140a18fe7: mov rax, r10
    rax = v7229;

    // 0x140a18fea: sub rax, rdi
    rax = t251;

    // 0x140a18ff5: add rcx, rsi
    rcx = v7466;

    // 0x140a18ff8: sub rax, rsi
    rax = v7492;

    // 0x140a18ffb: mov rsi, r11
    rsi = v7194;

    // 0x140a19002: add rax, rcx
    rax = v7504;

    // 0x140a19005: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4159;

    // 0x140a1900c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7200;

    // 0x140a19018: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3165;

    // 0x140a19028: mov rdi, qword ptr [rbp - 0x130]
    rdi = v4652;

    // 0x140a19032: mov rax, qword ptr [rbp - 0x140]
    rax = v4254;

    // 0x140a19039: sub rax, rdi
    rax = v7588;

    // 0x140a1903c: or r12, rbx
    r12 = t252;

    // 0x140a19046: imul rax, r12
    rax = t253;

    // 0x140a1904a: add rax, rdi
    rax = v7616;

    // 0x140a1905b: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4267;

    // 0x140a1906a: add rax, rcx
    rax = v7641;

    // 0x140a1907e: mov rax, qword ptr [rbp - 0x150]
    rax = v4280;

    // 0x140a19085: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4293;

    // 0x140a19089: sub rax, rdi
    rax = t254;

    // 0x140a1908c: sub rax, rcx
    rax = t255;

    // 0x140a19099: add rsi, rax
    rsi = t256;

    // 0x140a190ac: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2794;

    // 0x140a190b0: mov r10, qword ptr [rbp - 0x20]
    r10 = v4976;

    // 0x140a190b4: sub rcx, r10
    rcx = v7727;

    // 0x140a190c3: add r10, r8
    r10 = v7750;

    // 0x140a190c6: mov r12, qword ptr [rbp - 0x108]
    r12 = v5925;

    // 0x140a190cd: sub r12, r10
    r12 = v7773;

    // 0x140a190d0: imul r12, rdx
    r12 = t257;

    // 0x140a190d4: or r15, rbx
    r15 = t258;

    // 0x140a1912e: or r8, qword ptr [rbp - 0xa0]
    r8 = v7872;

    // 0x140a1913b: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4321;

    // 0x140a19142: shr r13, cl
    r13 = t259;

    // 0x140a19145: imul rsi, r8
    rsi = v7701;

    // 0x140a19149: add rsi, rax
    rsi = t260;

    // 0x140a19177: mov rcx, rax
    rcx = v7931;

    // 0x140a1917a: sub rcx, r10
    rcx = v7986;

    // 0x140a1917d: sub rcx, r12
    rcx = t261;

    // 0x140a19180: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4059;

    // 0x140a1918b: mov rax, qword ptr [rbp - 0x28]
    rax = v4386;

    // 0x140a1918f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5857;

    // 0x140a19193: sub rax, rdi
    rax = t262;

    // 0x140a1919a: mov rbx, r15
    rbx = v7787;

    // 0x140a1919d: imul rbx, rax
    rbx = t263;

    // 0x140a191a8: sub r11, rdi
    r11 = t264;

    // 0x140a191ab: sub r11, rbx
    r11 = t265;

    // 0x140a191b2: mov r15, qword ptr [rbp - 0x18]
    r15 = v7360;

    // 0x140a191b6: sub r15, qword ptr [rbp - 0x10]
    r15 = t266;

    // 0x140a191c4: add rax, r15
    rax = t267;

    // 0x140a191cb: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2792;

    // 0x140a191d7: add r9, rbx
    r9 = v8094;

    // 0x140a191e4: imul rdi, rbx
    rdi = t268;

    // 0x140a191f6: add rbx, rdi
    rbx = v8114;

    // 0x140a191f9: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4104;

    // 0x140a19204: add rbx, r9
    rbx = v8104;

    // 0x140a19207: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4159;

    // 0x140a19219: mov rdx, qword ptr [rbp - 0x158]
    rdx = v4308;

    // 0x140a19220: sub rdx, r13
    rdx = t269;

    // 0x140a19223: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v7598;

    // 0x140a1922a: imul rdx, rbx
    rdx = t270;

    // 0x140a1922e: add rdx, r13
    rdx = t271;

    // 0x140a19238: add r10, r12
    r10 = v7783;

    // 0x140a1923b: add r12, qword ptr [rbp - 0x68]
    r12 = v7783;

    // 0x140a1923f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7731;

    // 0x140a19243: sub rdx, r12
    rdx = t272;

    // 0x140a19246: add r10, rcx
    r10 = v8205;

    // 0x140a19249: sub rdx, rcx
    rdx = v8223;

    // 0x140a19250: add rdx, r10
    rdx = v8231;

    // 0x140a19264: mov rdx, qword ptr [rbp - 0x160]
    rdx = v4334;

    // 0x140a1926b: imul rcx, rdx
    rcx = t273;

    // 0x140a19273: add rcx, rdx
    rcx = v8272;

    // 0x140a1927d: mov rdx, qword ptr [rbp - 0x168]
    rdx = v4347;

    // 0x140a19298: imul rcx, rbx
    rcx = t274;

    // 0x140a1929c: add rcx, qword ptr [rbp - 0x138]
    rcx = t275;

    // 0x140a192aa: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4360;

    // 0x140a192b1: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7826;

    // 0x140a192b5: sub rdx, rsi
    rdx = t276;

    // 0x140a192c2: add rcx, rdx
    rcx = t277;

    // 0x140a192c5: imul rcx, r8
    rcx = v8358;

    // 0x140a192d6: add rdx, rcx
    rdx = t278;

    // 0x140a192e0: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4373;

    // 0x140a192e7: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5184;

    // 0x140a192ee: sub rcx, rdx
    rcx = t279;

    // 0x140a192f1: imul rcx, rbx
    rcx = t280;

    // 0x140a192f5: add rcx, rdx
    rcx = t281;

    // 0x140a192ff: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4161;

    // 0x140a1930d: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8035;

    // 0x140a19314: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5857;

    // 0x140a19318: add rcx, rsi
    rcx = t282;

    // 0x140a1931b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8014;

    // 0x140a1931f: sub rdx, rsi
    rdx = t283;

    // 0x140a19322: add rcx, r11
    rcx = v8451;

    // 0x140a19325: sub rdx, r11
    rdx = v8461;

    // 0x140a1932c: add rdx, rcx
    rdx = v8469;

    // 0x140a19336: mov r12, r9
    r12 = v8146;

    // 0x140a19339: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4241;

    // 0x140a19340: mov r8, qword ptr [rbp - 0x20]
    r8 = v7846;

    // 0x140a1935b: imul rcx, qword ptr [rbp - 0x38]
    rcx = v8532;

    // 0x140a19360: add rdx, qword ptr [rbp - 0x88]
    rdx = t284;

    // 0x140a19367: sub rdx, rcx
    rdx = t285;

    // 0x140a1936a: mov rsi, rdx
    rsi = v8552;

    // 0x140a19377: add rdx, rsi
    rdx = t286;

    // 0x140a1938e: add rsi, rdx
    rsi = v8582;

    // 0x140a193a2: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4295;

    // 0x140a193a9: add rcx, qword ptr [rbp - 0x70]
    rcx = t287;

    // 0x140a193b4: sub r15, rax
    r15 = v8072;

    // 0x140a193c1: add rcx, r15
    rcx = t288;

    // 0x140a193c8: add r14, rdx
    r14 = t289;

    // 0x140a193cb: add r14, qword ptr [rbp - 0x80]
    r14 = t290;

    // 0x140a193cf: add r14, qword ptr [rbp - 0x78]
    r14 = t291;

    // 0x140a193d3: add r14, qword ptr [rbp - 0x10]
    r14 = t292;

    // 0x140a193d7: add r14, rax
    r14 = v8690;

    // 0x140a193da: add r14, rcx
    r14 = v8698;

    // 0x140a193e7: add rax, r14
    rax = t293;

    // 0x140a193ea: add rax, qword ptr [rbp - 0x30]
    rax = t294;

    // 0x140a193f5: pop rbp
    rbp = v2057;

    // 0x14049865d: mov rsp, r12
    rsp = v8508;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7526;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7620;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7651;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8138;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7914;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8186;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8251;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8282;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8325;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8380;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8415;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8434;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8489;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14049866d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t295;
    *(uint8_t*)0x7fff001fee4e = t296;
    *(uint8_t*)0x7fff001fee4d = t297;
    *(uint8_t*)0x7fff001fee4c = t298;
    *(uint8_t*)0x7fff001fee4b = t299;
    *(uint8_t*)0x7fff001fee4a = t300;
    *(uint8_t*)0x7fff001fee49 = t301;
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
    *(uint8_t*)0x7fff001fee77 = t302;
    *(uint8_t*)0x7fff001fee76 = t303;
    *(uint8_t*)0x7fff001fee75 = t304;
    *(uint8_t*)0x7fff001fee74 = t305;
    *(uint8_t*)0x7fff001fee73 = t306;
    *(uint8_t*)0x7fff001fee72 = t307;
    *(uint8_t*)0x7fff001fee71 = t308;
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
    *(uint8_t*)0x7fff001fee97 = t309;
    *(uint8_t*)0x7fff001fee96 = t310;
    *(uint8_t*)0x7fff001fee95 = t311;
    *(uint8_t*)0x7fff001fee94 = t312;
    *(uint8_t*)0x7fff001fee93 = t313;
    *(uint8_t*)0x7fff001fee92 = t314;
    *(uint8_t*)0x7fff001fee91 = t315;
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
    *(uint8_t*)0x7fff001feecf = t316;
    *(uint8_t*)0x7fff001feece = t317;
    *(uint8_t*)0x7fff001feecd = t318;
    *(uint8_t*)0x7fff001feecc = t319;
    *(uint8_t*)0x7fff001feecb = t320;
    *(uint8_t*)0x7fff001feeca = t321;
    *(uint8_t*)0x7fff001feec9 = t322;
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
    *(uint8_t*)0x7fff001fee27 = t323;
    *(uint8_t*)0x7fff001fee26 = t324;
    *(uint8_t*)0x7fff001fee25 = t325;
    *(uint8_t*)0x7fff001fee24 = t326;
    *(uint8_t*)0x7fff001fee23 = t327;
    *(uint8_t*)0x7fff001fee22 = t328;
    *(uint8_t*)0x7fff001fee21 = t329;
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
    *(uint8_t*)0x7fff001fef2f = t330;
    *(uint8_t*)0x7fff001fef2e = t331;
    *(uint8_t*)0x7fff001fef2d = t332;
    *(uint8_t*)0x7fff001fef2c = t333;
    *(uint8_t*)0x7fff001fef2b = t334;
    *(uint8_t*)0x7fff001fef2a = t335;
    *(uint8_t*)0x7fff001fef29 = t336;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t337;
    *(uint8_t*)0x7fff001fef3e = t338;
    *(uint8_t*)0x7fff001fef3d = t339;
    *(uint8_t*)0x7fff001fef3c = t340;
    *(uint8_t*)0x7fff001fef3b = t341;
    *(uint8_t*)0x7fff001fef3a = t342;
    *(uint8_t*)0x7fff001fef39 = t343;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t344;
    *(uint8_t*)0x7fff001fef46 = t345;
    *(uint8_t*)0x7fff001fef45 = t346;
    *(uint8_t*)0x7fff001fef44 = t347;
    *(uint8_t*)0x7fff001fef43 = t348;
    *(uint8_t*)0x7fff001fef42 = t349;
    *(uint8_t*)0x7fff001fef41 = t350;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t351;
    *(uint8_t*)0x7fff001fef66 = t352;
    *(uint8_t*)0x7fff001fef65 = t353;
    *(uint8_t*)0x7fff001fef64 = t354;
    *(uint8_t*)0x7fff001fef63 = t355;
    *(uint8_t*)0x7fff001fef62 = t356;
    *(uint8_t*)0x7fff001fef61 = t357;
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
    *(uint8_t*)0x7fff001fef97 = t358;
    *(uint8_t*)0x7fff001fef96 = t359;
    *(uint8_t*)0x7fff001fef95 = t360;
    *(uint8_t*)0x7fff001fef94 = t361;
    *(uint8_t*)0x7fff001fef93 = t362;
    *(uint8_t*)0x7fff001fef92 = t363;
    *(uint8_t*)0x7fff001fef91 = t364;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t365;
    *(uint8_t*)0x7fff001fef9e = t366;
    *(uint8_t*)0x7fff001fef9d = t367;
    *(uint8_t*)0x7fff001fef9c = t368;
    *(uint8_t*)0x7fff001fef9b = t369;
    *(uint8_t*)0x7fff001fef9a = t370;
    *(uint8_t*)0x7fff001fef99 = t371;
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
    *(uint8_t*)0x7fff001fefb7 = t372;
    *(uint8_t*)0x7fff001fefb6 = t373;
    *(uint8_t*)0x7fff001fefb5 = t374;
    *(uint8_t*)0x7fff001fefb4 = t375;
    *(uint8_t*)0x7fff001fefb3 = t376;
    *(uint8_t*)0x7fff001fefb2 = t377;
    *(uint8_t*)0x7fff001fefb1 = t378;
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

    // 0x140476ca9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140037d5d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140037d6e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a18098: push rbp
    *(uint8_t*)0x7fff001fee37 = t351;
    *(uint8_t*)0x7fff001fee36 = t352;
    *(uint8_t*)0x7fff001fee35 = t353;
    *(uint8_t*)0x7fff001fee34 = t354;
    *(uint8_t*)0x7fff001fee33 = t355;
    *(uint8_t*)0x7fff001fee32 = t356;
    *(uint8_t*)0x7fff001fee31 = t357;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a180b0: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x140a180be: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t379;
    *(uint8_t*)0x7fff001fedde = t380;
    *(uint8_t*)0x7fff001feddd = t381;
    *(uint8_t*)0x7fff001feddc = t382;
    *(uint8_t*)0x7fff001feddb = t383;
    *(uint8_t*)0x7fff001fedda = t384;
    *(uint8_t*)0x7fff001fedd9 = t385;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x140a1813b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2961;

    // 0x140a1814c: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v2885;

    // 0x140a18178: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v2923;

    // 0x140a181d6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a181ef: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3173;

    // 0x140a181f7: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t386;
    *(uint8_t*)0x7fff001fede6 = t387;
    *(uint8_t*)0x7fff001fede5 = t388;
    *(uint8_t*)0x7fff001fede4 = t389;
    *(uint8_t*)0x7fff001fede3 = t390;
    *(uint8_t*)0x7fff001fede2 = t391;
    *(uint8_t*)0x7fff001fede1 = t392;
    *(uint64_t*)0x7fff001fede0 = v3191;

    // 0x140a18207: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x88ca2c94659975e;

    // 0x140a1821c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x57786e374aff018c;

    // 0x140a18222: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3244;

    // 0x140a18233: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x57786e374aff018b;

    // 0x140a1823a: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3274;

    // 0x140a18241: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3287;

    // 0x140a18256: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t393;
    *(uint8_t*)0x7fff001fee16 = t394;
    *(uint8_t*)0x7fff001fee15 = t395;
    *(uint8_t*)0x7fff001fee14 = t396;
    *(uint8_t*)0x7fff001fee13 = t397;
    *(uint8_t*)0x7fff001fee12 = t398;
    *(uint8_t*)0x7fff001fee11 = t399;
    *(uint64_t*)0x7fff001fee10 = v3323;

    // 0x140a18266: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa05fcd578d347d08;

    // 0x140a1826c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3355;

    // 0x140a182f0: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t400;
    *(uint8_t*)0x7fff001fedb6 = t401;
    *(uint8_t*)0x7fff001fedb5 = t402;
    *(uint8_t*)0x7fff001fedb4 = t403;
    *(uint8_t*)0x7fff001fedb3 = t404;
    *(uint8_t*)0x7fff001fedb2 = t405;
    *(uint8_t*)0x7fff001fedb1 = t406;
    *(uint64_t*)0x7fff001fedb0 = v3374;

    // 0x140a18316: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t407;
    *(uint8_t*)0x7fff001fedbe = t408;
    *(uint8_t*)0x7fff001fedbd = t409;
    *(uint8_t*)0x7fff001fedbc = t410;
    *(uint8_t*)0x7fff001fedbb = t411;
    *(uint8_t*)0x7fff001fedba = t412;
    *(uint8_t*)0x7fff001fedb9 = t413;
    *(uint64_t*)0x7fff001fedb8 = v3461;

    // 0x140a1832d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3225;

    // 0x140a18334: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3594;

    // 0x140a1837e: cmp r15, r10
    *(bytes<0>*)<sym> = t414;

    // 0x140a1838b: movzx ecx, cl
    *(bytes<0>*)<sym> = t415;
    *(bytes<0>*)<sym> = t416;

    // 0x140a1838e: and r8d, ecx
    *(bytes<0>*)<sym> = t417;

    // 0x140a18391: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t418;
    *(uint8_t*)0x7fff001fed7e = t419;
    *(uint8_t*)0x7fff001fed7d = t420;
    *(uint8_t*)0x7fff001fed7c = t421;
    *(uint8_t*)0x7fff001fed7b = t422;
    *(uint8_t*)0x7fff001fed7a = t423;
    *(uint8_t*)0x7fff001fed79 = t424;
    *(uint64_t*)0x7fff001fed78 = v3707;

    // 0x140a18414: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t425;
    *(uint8_t*)0x7fff001fed1e = t426;
    *(uint8_t*)0x7fff001fed1d = t427;
    *(uint8_t*)0x7fff001fed1c = t428;
    *(uint8_t*)0x7fff001fed1b = t429;
    *(uint8_t*)0x7fff001fed1a = t430;
    *(uint8_t*)0x7fff001fed19 = t431;
    *(uint64_t*)0x7fff001fed18 = v3725;

    // 0x140a18443: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = t432;
    *(uint8_t*)0x7fff001fed26 = t433;
    *(uint8_t*)0x7fff001fed25 = t434;
    *(uint8_t*)0x7fff001fed24 = t435;
    *(uint8_t*)0x7fff001fed23 = t436;
    *(uint8_t*)0x7fff001fed22 = t437;
    *(uint8_t*)0x7fff001fed21 = t438;
    *(uint64_t*)0x7fff001fed20 = v3836;

    // 0x140a184ad: mov qword ptr [rbp - 0xb0], r14
    *(uint64_t*)0x7fff001fed80 = v4041;

    // 0x140a184b7: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4059;

    // 0x140a184c1: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v4072;

    // 0x140a184d2: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4104;

    // 0x140a18508: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t439;
    *(uint8_t*)0x7fff001fecbe = t440;
    *(uint8_t*)0x7fff001fecbd = t441;
    *(uint8_t*)0x7fff001fecbc = t442;
    *(uint8_t*)0x7fff001fecbb = t443;
    *(uint8_t*)0x7fff001fecba = t444;
    *(uint8_t*)0x7fff001fecb9 = t445;
    *(uint64_t*)0x7fff001fecb8 = v4161;

    // 0x140a18531: cmp r10, rsi
    *(bytes<0>*)<sym> = t446;

    // 0x140a1853c: adc eax, 0
    *(bytes<0>*)<sym> = t447;

    // 0x140a18542: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v4159;

    // 0x140a1854c: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x7d;
    *(uint8_t*)0x7fff001fed4e = 0xa3;
    *(uint8_t*)0x7fff001fed4d = 0xe6;
    *(uint8_t*)0x7fff001fed4c = 0xb6;
    *(uint8_t*)0x7fff001fed4b = 0x8a;
    *(uint8_t*)0x7fff001fed4a = 0x33;
    *(uint8_t*)0x7fff001fed49 = 0xbf;
    *(uint64_t*)0x7fff001fed48 = v4241;

    // 0x140a18557: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t448;
    *(uint8_t*)0x7fff001fecf6 = t449;
    *(uint8_t*)0x7fff001fecf5 = t450;
    *(uint8_t*)0x7fff001fecf4 = t451;
    *(uint8_t*)0x7fff001fecf3 = t452;
    *(uint8_t*)0x7fff001fecf2 = t453;
    *(uint8_t*)0x7fff001fecf1 = t454;
    *(uint64_t*)0x7fff001fecf0 = v4254;

    // 0x140a18562: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v4267;

    // 0x140a18570: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t455;
    *(uint8_t*)0x7fff001fece6 = t456;
    *(uint8_t*)0x7fff001fece5 = t457;
    *(uint8_t*)0x7fff001fece4 = t458;
    *(uint8_t*)0x7fff001fece3 = t459;
    *(uint8_t*)0x7fff001fece2 = t460;
    *(uint8_t*)0x7fff001fece1 = t461;
    *(uint64_t*)0x7fff001fece0 = v4280;

    // 0x140a18585: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v4295;

    // 0x140a18590: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t462;
    *(uint8_t*)0x7fff001fecde = t463;
    *(uint8_t*)0x7fff001fecdd = t464;
    *(uint8_t*)0x7fff001fecdc = t465;
    *(uint8_t*)0x7fff001fecdb = t466;
    *(uint8_t*)0x7fff001fecda = t467;
    *(uint8_t*)0x7fff001fecd9 = t468;
    *(uint64_t*)0x7fff001fecd8 = v4308;

    // 0x140a1859e: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t469;
    *(uint8_t*)0x7fff001fed5e = t470;
    *(uint8_t*)0x7fff001fed5d = t471;
    *(uint8_t*)0x7fff001fed5c = t472;
    *(uint8_t*)0x7fff001fed5b = t473;
    *(uint8_t*)0x7fff001fed5a = t474;
    *(uint8_t*)0x7fff001fed59 = t475;
    *(uint64_t*)0x7fff001fed58 = v4321;

    // 0x140a185ac: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t476;
    *(uint8_t*)0x7fff001fecd6 = t477;
    *(uint8_t*)0x7fff001fecd5 = t478;
    *(uint8_t*)0x7fff001fecd4 = t479;
    *(uint8_t*)0x7fff001fecd3 = t480;
    *(uint8_t*)0x7fff001fecd2 = t481;
    *(uint8_t*)0x7fff001fecd1 = t482;
    *(uint64_t*)0x7fff001fecd0 = v4334;

    // 0x140a185ba: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4347;

    // 0x140a185c8: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t483;
    *(uint8_t*)0x7fff001fed6e = t484;
    *(uint8_t*)0x7fff001fed6d = t485;
    *(uint8_t*)0x7fff001fed6c = t486;
    *(uint8_t*)0x7fff001fed6b = t487;
    *(uint8_t*)0x7fff001fed6a = t488;
    *(uint8_t*)0x7fff001fed69 = t489;
    *(uint64_t*)0x7fff001fed68 = v4360;

    // 0x140a185d6: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4373;

    // 0x140a185e4: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t490;
    *(uint8_t*)0x7fff001fee0e = t491;
    *(uint8_t*)0x7fff001fee0d = t492;
    *(uint8_t*)0x7fff001fee0c = t493;
    *(uint8_t*)0x7fff001fee0b = t494;
    *(uint8_t*)0x7fff001fee0a = t495;
    *(uint8_t*)0x7fff001fee09 = t496;
    *(uint64_t*)0x7fff001fee08 = v4386;

    // 0x140a185f0: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4401;

    // 0x140a18634: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4293;

    // 0x140a18689: cmp r10, r11
    *(bytes<0>*)<sym> = 0xfffffffffffffc01;

    // 0x140a1869a: cmp r11, r10
    *(bytes<0>*)<sym> = v4587;

    // 0x140a186a5: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4652;

    // 0x140a186ca: mov qword ptr [rsi + rdx], r10
    *(uint64_t*)0x7fff001fed40 = v4681;

    // 0x140a18721: cmp rsi, r9
    *(bytes<0>*)<sym> = 0xffffffffe0000001;

    // 0x140a18732: cmp r9, rsi
    *(bytes<0>*)<sym> = v4787;

    // 0x140a1874d: mov qword ptr [rcx + rdx], rsi
    *(uint64_t*)0x7fff001fed40 = v4866;

    // 0x140a18799: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v4976;

    // 0x140a187a7: mov qword ptr [rcx + rdx], r14
    *(uint64_t*)0x7fff001fed40 = v4976;

    // 0x140a187e7: cmp r13, r9
    *(bytes<0>*)<sym> = 0xa05fcd578d347d07;

    // 0x140a187ea: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140a1882f: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x53;
    *(uint8_t*)0x7fff001fed0e = 0xe4;
    *(uint8_t*)0x7fff001fed0d = 0xc2;
    *(uint8_t*)0x7fff001fed0c = 0x15;
    *(uint8_t*)0x7fff001fed0b = 0x69;
    *(uint8_t*)0x7fff001fed0a = 0x4b;
    *(uint8_t*)0x7fff001fed09 = 0x35;
    *(uint64_t*)0x7fff001fed08 = v5145;

    // 0x140a18843: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x6e;
    *(uint8_t*)0x7fff001fecfe = 0x5c;
    *(uint8_t*)0x7fff001fecfd = 0xbf;
    *(uint8_t*)0x7fff001fecfc = 0x6e;
    *(uint8_t*)0x7fff001fecfb = 0x29;
    *(uint8_t*)0x7fff001fecfa = 0x52;
    *(uint8_t*)0x7fff001fecf9 = 0x59;
    *(uint64_t*)0x7fff001fecf8 = v5165;

    // 0x140a18851: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t497;
    *(uint8_t*)0x7fff001fed16 = t498;
    *(uint8_t*)0x7fff001fed15 = t499;
    *(uint8_t*)0x7fff001fed14 = t500;
    *(uint8_t*)0x7fff001fed13 = t501;
    *(uint8_t*)0x7fff001fed12 = t502;
    *(uint8_t*)0x7fff001fed11 = t503;
    *(uint64_t*)0x7fff001fed10 = v5184;

    // 0x140a18886: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fed47 = t504;
    *(uint8_t*)0x7fff001fed46 = t505;
    *(uint8_t*)0x7fff001fed45 = t506;
    *(uint8_t*)0x7fff001fed44 = t507;
    *(uint8_t*)0x7fff001fed43 = t508;
    *(uint8_t*)0x7fff001fed42 = t509;
    *(uint8_t*)0x7fff001fed41 = t510;
    *(uint64_t*)0x7fff001fed40 = v5233;

    // 0x140a18932: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x8c;
    *(uint8_t*)0x7fff001fed66 = 0xa9;
    *(uint8_t*)0x7fff001fed65 = 0xa5;
    *(uint8_t*)0x7fff001fed64 = 0xb0;
    *(uint8_t*)0x7fff001fed63 = 0xb7;
    *(uint8_t*)0x7fff001fed62 = 0xf2;
    *(uint8_t*)0x7fff001fed61 = 0x45;
    *(uint64_t*)0x7fff001fed60 = v3165;

    // 0x140a1897f: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v5523;

    // 0x140a189fd: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a18a05: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a18a2c: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5567;

    // 0x140a18a3a: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a18a48: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a18a57: test r13d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a18a64: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a18a75: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t511;
    *(uint8_t*)0x7fff001fedf6 = t512;
    *(uint8_t*)0x7fff001fedf5 = t513;
    *(uint8_t*)0x7fff001fedf4 = t514;
    *(uint8_t*)0x7fff001fedf3 = t515;
    *(uint8_t*)0x7fff001fedf2 = t516;
    *(uint8_t*)0x7fff001fedf1 = t517;
    *(uint64_t*)0x7fff001fedf0 = v5857;

    // 0x140a18aaa: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xb1;
    *(uint8_t*)0x7fff001fed2e = 0x5f;
    *(uint8_t*)0x7fff001fed2d = 0xc1;
    *(uint8_t*)0x7fff001fed2c = 0x2d;
    *(uint8_t*)0x7fff001fed2b = 0xf0;
    *(uint8_t*)0x7fff001fed2a = 0x76;
    *(uint8_t*)0x7fff001fed29 = 0x74;
    *(uint64_t*)0x7fff001fed28 = v5925;

    // 0x140a18b0d: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x7fff001ff00f = 0xb1;
    *(uint8_t*)0x7fff001ff00e = 0x5f;
    *(uint8_t*)0x7fff001ff00d = 0xc1;
    *(uint8_t*)0x7fff001ff00c = 0x2d;
    *(uint8_t*)0x7fff001ff00b = 0xf0;
    *(uint8_t*)0x7fff001ff00a = 0x76;
    *(uint8_t*)0x7fff001ff009 = 0x74;
    *(uint64_t*)0x7fff001ff008 = v6032;

    // 0x140a18c3c: cmp r9, rcx
    *(bytes<0>*)<sym> = t518;

    // 0x140a18c43: and r8d, eax
    *(bytes<0>*)<sym> = t519;

    // 0x140a18cb9: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t520;
    *(uint8_t*)0x7fff001fed3e = t521;
    *(uint8_t*)0x7fff001fed3d = t522;
    *(uint8_t*)0x7fff001fed3c = t523;
    *(uint8_t*)0x7fff001fed3b = t524;
    *(uint8_t*)0x7fff001fed3a = t525;
    *(uint8_t*)0x7fff001fed39 = t526;
    *(uint64_t*)0x7fff001fed38 = v6528;

    // 0x140a18d04: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6624;

    // 0x140a18d56: and eax, r9d
    *(bytes<0>*)<sym> = t527;

    // 0x140a18d5c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t528;
    *(uint8_t*)0x7fff001fee1e = t529;
    *(uint8_t*)0x7fff001fee1d = t530;
    *(uint8_t*)0x7fff001fee1c = t531;
    *(uint8_t*)0x7fff001fee1b = t532;
    *(uint8_t*)0x7fff001fee1a = t533;
    *(uint8_t*)0x7fff001fee19 = t534;
    *(uint64_t*)0x7fff001fee18 = v6725;

    // 0x140a18d90: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6787;

    // 0x140a18da2: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x5f;
    *(uint8_t*)0x7fff001feda6 = 0x50;
    *(uint8_t*)0x7fff001feda5 = 0x55;
    *(uint8_t*)0x7fff001feda4 = 0x39;
    *(uint8_t*)0x7fff001feda3 = 0x1f;
    *(uint8_t*)0x7fff001feda2 = 0xcb;
    *(uint8_t*)0x7fff001feda1 = 0x6f;
    *(uint64_t*)0x7fff001feda0 = v6816;

    // 0x140a18dcc: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t535;
    *(uint8_t*)0x7fff001fedc6 = t536;
    *(uint8_t*)0x7fff001fedc5 = t537;
    *(uint8_t*)0x7fff001fedc4 = t538;
    *(uint8_t*)0x7fff001fedc3 = t539;
    *(uint8_t*)0x7fff001fedc2 = t540;
    *(uint8_t*)0x7fff001fedc1 = t541;
    *(uint64_t*)0x7fff001fedc0 = v6858;

    // 0x140a18e9f: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t542;
    *(uint8_t*)0x7fff001fedae = t543;
    *(uint8_t*)0x7fff001fedad = t544;
    *(uint8_t*)0x7fff001fedac = t545;
    *(uint8_t*)0x7fff001fedab = t546;
    *(uint8_t*)0x7fff001fedaa = t547;
    *(uint8_t*)0x7fff001feda9 = t548;
    *(uint64_t*)0x7fff001feda8 = v7088;

    // 0x140a18eee: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t549;
    *(uint8_t*)0x7fff001fee06 = t550;
    *(uint8_t*)0x7fff001fee05 = t551;
    *(uint8_t*)0x7fff001fee04 = t552;
    *(uint8_t*)0x7fff001fee03 = t553;
    *(uint8_t*)0x7fff001fee02 = t554;
    *(uint8_t*)0x7fff001fee01 = t555;
    *(uint64_t*)0x7fff001fee00 = v7200;

    // 0x140a18f0f: and ebx, eax
    *(bytes<0>*)<sym> = t556;

    // 0x140a18f64: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t557;
    *(uint8_t*)0x7fff001fedb6 = t558;
    *(uint8_t*)0x7fff001fedb5 = t559;
    *(uint8_t*)0x7fff001fedb4 = t560;
    *(uint8_t*)0x7fff001fedb3 = t561;
    *(uint8_t*)0x7fff001fedb2 = t562;
    *(uint8_t*)0x7fff001fedb1 = t563;
    *(uint64_t*)0x7fff001fedb0 = v7310;

    // 0x140a18f83: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t564;
    *(uint8_t*)0x7fff001fedbe = t565;
    *(uint8_t*)0x7fff001fedbd = t566;
    *(uint8_t*)0x7fff001fedbc = t567;
    *(uint8_t*)0x7fff001fedbb = t568;
    *(uint8_t*)0x7fff001fedba = t569;
    *(uint8_t*)0x7fff001fedb9 = t570;
    *(uint64_t*)0x7fff001fedb8 = v7345;

    // 0x140a18f8a: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t571;
    *(uint8_t*)0x7fff001fee1e = t572;
    *(uint8_t*)0x7fff001fee1d = t573;
    *(uint8_t*)0x7fff001fee1c = t574;
    *(uint8_t*)0x7fff001fee1b = t575;
    *(uint8_t*)0x7fff001fee1a = t576;
    *(uint8_t*)0x7fff001fee19 = t577;
    *(uint64_t*)0x7fff001fee18 = v7360;

    // 0x140a18f9f: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t578;
    *(uint8_t*)0x7fff001fee26 = t579;
    *(uint8_t*)0x7fff001fee25 = t580;
    *(uint8_t*)0x7fff001fee24 = t581;
    *(uint8_t*)0x7fff001fee23 = t582;
    *(uint8_t*)0x7fff001fee22 = t583;
    *(uint8_t*)0x7fff001fee21 = t584;
    *(uint64_t*)0x7fff001fee20 = v7389;

    // 0x140a18fa6: or ebx, eax
    *(bytes<0>*)<sym> = t585;

    // 0x140a19010: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = t586;
    *(uint8_t*)0x7fff001fee46 = t587;
    *(uint8_t*)0x7fff001fee45 = t588;
    *(uint8_t*)0x7fff001fee44 = t589;
    *(uint8_t*)0x7fff001fee43 = t590;
    *(uint8_t*)0x7fff001fee42 = t591;
    *(uint8_t*)0x7fff001fee41 = t592;
    *(uint64_t*)0x7fff001fee40 = v7536;

    // 0x140a19014: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t593;
    *(uint8_t*)0x7fff001fee4e = t594;
    *(uint8_t*)0x7fff001fee4d = t595;
    *(uint8_t*)0x7fff001fee4c = t596;
    *(uint8_t*)0x7fff001fee4b = t597;
    *(uint8_t*)0x7fff001fee4a = t598;
    *(uint8_t*)0x7fff001fee49 = t599;
    *(uint64_t*)0x7fff001fee48 = v7526;

    // 0x140a1903f: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t600;
    *(uint8_t*)0x7fff001fed8e = t601;
    *(uint8_t*)0x7fff001fed8d = t602;
    *(uint8_t*)0x7fff001fed8c = t603;
    *(uint8_t*)0x7fff001fed8b = t604;
    *(uint8_t*)0x7fff001fed8a = t605;
    *(uint8_t*)0x7fff001fed89 = t606;
    *(uint64_t*)0x7fff001fed88 = v7598;

    // 0x140a1904d: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t607;
    *(uint8_t*)0x7fff001fee76 = t608;
    *(uint8_t*)0x7fff001fee75 = t609;
    *(uint8_t*)0x7fff001fee74 = t610;
    *(uint8_t*)0x7fff001fee73 = t611;
    *(uint8_t*)0x7fff001fee72 = t612;
    *(uint8_t*)0x7fff001fee71 = t613;
    *(uint64_t*)0x7fff001fee70 = v7620;

    // 0x140a1906d: mov qword ptr [r13 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7651;

    // 0x140a190b7: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7731;

    // 0x140a190bf: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7750;

    // 0x140a19108: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x36;
    *(uint8_t*)0x7fff001fedee = 0xb5;
    *(uint8_t*)0x7fff001feded = 0xe9;
    *(uint8_t*)0x7fff001fedec = 0x28;
    *(uint8_t*)0x7fff001fedeb = 0x95;
    *(uint8_t*)0x7fff001fedea = 0xef;
    *(uint8_t*)0x7fff001fede9 = 0x3;
    *(uint64_t*)0x7fff001fede8 = v7826;

    // 0x140a19119: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0xd;
    *(uint8_t*)0x7fff001fee16 = 0xbe;
    *(uint8_t*)0x7fff001fee15 = 0xc4;
    *(uint8_t*)0x7fff001fee14 = 0x3f;
    *(uint8_t*)0x7fff001fee13 = 0x43;
    *(uint8_t*)0x7fff001fee12 = 0x85;
    *(uint8_t*)0x7fff001fee11 = 0x78;
    *(uint64_t*)0x7fff001fee10 = v7846;

    // 0x140a19196: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t614;
    *(uint8_t*)0x7fff001fee0e = t615;
    *(uint8_t*)0x7fff001fee0d = t616;
    *(uint8_t*)0x7fff001fee0c = t617;
    *(uint8_t*)0x7fff001fee0b = t618;
    *(uint8_t*)0x7fff001fee0a = t619;
    *(uint8_t*)0x7fff001fee09 = t620;
    *(uint64_t*)0x7fff001fee08 = v8014;

    // 0x140a191a1: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t621;
    *(uint8_t*)0x7fff001fed86 = t622;
    *(uint8_t*)0x7fff001fed85 = t623;
    *(uint8_t*)0x7fff001fed84 = t624;
    *(uint8_t*)0x7fff001fed83 = t625;
    *(uint8_t*)0x7fff001fed82 = t626;
    *(uint8_t*)0x7fff001fed81 = t627;
    *(uint64_t*)0x7fff001fed80 = v8035;

    // 0x140a1920e: mov qword ptr [r9 + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t628;
    *(uint8_t*)0x7fff001fee96 = t629;
    *(uint8_t*)0x7fff001fee95 = t630;
    *(uint8_t*)0x7fff001fee94 = t631;
    *(uint8_t*)0x7fff001fee93 = t632;
    *(uint8_t*)0x7fff001fee92 = t633;
    *(uint8_t*)0x7fff001fee91 = t634;
    *(uint64_t*)0x7fff001fee90 = v8138;

    // 0x140a19212: mov qword ptr [r9 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t635;
    *(uint8_t*)0x7fff001feece = t636;
    *(uint8_t*)0x7fff001feecd = t637;
    *(uint8_t*)0x7fff001feecc = t638;
    *(uint8_t*)0x7fff001feecb = t639;
    *(uint8_t*)0x7fff001feeca = t640;
    *(uint8_t*)0x7fff001feec9 = t641;
    *(uint64_t*)0x7fff001feec8 = v7914;

    // 0x140a19231: mov qword ptr [r9 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t642;
    *(uint8_t*)0x7fff001fef2e = t643;
    *(uint8_t*)0x7fff001fef2d = t644;
    *(uint8_t*)0x7fff001fef2c = t645;
    *(uint8_t*)0x7fff001fef2b = t646;
    *(uint8_t*)0x7fff001fef2a = t647;
    *(uint8_t*)0x7fff001fef29 = t648;
    *(uint64_t*)0x7fff001fef28 = v8186;

    // 0x140a19253: mov qword ptr [r9 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t649;
    *(uint8_t*)0x7fff001fef36 = t650;
    *(uint8_t*)0x7fff001fef35 = t651;
    *(uint8_t*)0x7fff001fef34 = t652;
    *(uint8_t*)0x7fff001fef33 = t653;
    *(uint8_t*)0x7fff001fef32 = t654;
    *(uint8_t*)0x7fff001fef31 = t655;
    *(uint64_t*)0x7fff001fef30 = v8251;

    // 0x140a19276: mov qword ptr [r9 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t656;
    *(uint8_t*)0x7fff001fef46 = t657;
    *(uint8_t*)0x7fff001fef45 = t658;
    *(uint8_t*)0x7fff001fef44 = t659;
    *(uint8_t*)0x7fff001fef43 = t660;
    *(uint8_t*)0x7fff001fef42 = t661;
    *(uint8_t*)0x7fff001fef41 = t662;
    *(uint64_t*)0x7fff001fef40 = v8282;

    // 0x140a192a3: mov qword ptr [r9 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = t663;
    *(uint8_t*)0x7fff001fef4e = t664;
    *(uint8_t*)0x7fff001fef4d = t665;
    *(uint8_t*)0x7fff001fef4c = t666;
    *(uint8_t*)0x7fff001fef4b = t667;
    *(uint8_t*)0x7fff001fef4a = t668;
    *(uint8_t*)0x7fff001fef49 = t669;
    *(uint64_t*)0x7fff001fef48 = v8325;

    // 0x140a192d9: mov qword ptr [r9 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t670;
    *(uint8_t*)0x7fff001fef66 = t671;
    *(uint8_t*)0x7fff001fef65 = t672;
    *(uint8_t*)0x7fff001fef64 = t673;
    *(uint8_t*)0x7fff001fef63 = t674;
    *(uint8_t*)0x7fff001fef62 = t675;
    *(uint8_t*)0x7fff001fef61 = t676;
    *(uint64_t*)0x7fff001fef60 = v8380;

    // 0x140a192f8: mov qword ptr [r9 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = t677;
    *(uint8_t*)0x7fff001fef6e = t678;
    *(uint8_t*)0x7fff001fef6d = t679;
    *(uint8_t*)0x7fff001fef6c = t680;
    *(uint8_t*)0x7fff001fef6b = t681;
    *(uint8_t*)0x7fff001fef6a = t682;
    *(uint8_t*)0x7fff001fef69 = t683;
    *(uint64_t*)0x7fff001fef68 = v8415;

    // 0x140a19306: mov qword ptr [r9 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t684;
    *(uint8_t*)0x7fff001fef96 = t685;
    *(uint8_t*)0x7fff001fef95 = t686;
    *(uint8_t*)0x7fff001fef94 = t687;
    *(uint8_t*)0x7fff001fef93 = t688;
    *(uint8_t*)0x7fff001fef92 = t689;
    *(uint8_t*)0x7fff001fef91 = t690;
    *(uint64_t*)0x7fff001fef90 = v8434;

    // 0x140a1932f: mov qword ptr [r9 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t691;
    *(uint8_t*)0x7fff001fefb6 = t692;
    *(uint8_t*)0x7fff001fefb5 = t693;
    *(uint8_t*)0x7fff001fefb4 = t694;
    *(uint8_t*)0x7fff001fefb3 = t695;
    *(uint8_t*)0x7fff001fefb2 = t696;
    *(uint8_t*)0x7fff001fefb1 = t697;
    *(uint64_t*)0x7fff001fefb0 = v8489;

    // 0x140a19391: mov qword ptr [r9 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0xaa;
    *(uint8_t*)0x7fff001fefde = 0x89;
    *(uint8_t*)0x7fff001fefdd = 0x8b;
    *(uint8_t*)0x7fff001fefdc = 0x2;
    *(uint8_t*)0x7fff001fefdb = 0x67;
    *(uint8_t*)0x7fff001fefda = 0x3e;
    *(uint8_t*)0x7fff001fefd9 = 0xa7;
    *(uint64_t*)0x7fff001fefd8 = v8594;

    // 0x140a193ad: mov qword ptr [r9 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t698;
    *(uint8_t*)0x7fff001fefe6 = t699;
    *(uint8_t*)0x7fff001fefe5 = t700;
    *(uint8_t*)0x7fff001fefe4 = t701;
    *(uint8_t*)0x7fff001fefe3 = t702;
    *(uint8_t*)0x7fff001fefe2 = t703;
    *(uint8_t*)0x7fff001fefe1 = t704;
    *(uint64_t*)0x7fff001fefe0 = v8625;

    // 0x140498660: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x86;
    *(uint64_t*)0x7fff001fee38 = 0x140498665;

    // 0x14049866d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x86;
    *(uint64_t*)0x7fff001feff8 = 0x140498671;

    // 0xb15fc12df076744a: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t705;
    *(uint8_t*)0xb15fc12df076744a = t705;

    // 0xb15fc12df076744c: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t706;
    *(uint8_t*)0xb15fc12df076744a = t706;

    // 0xb15fc12df076744e: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t707;
    *(uint8_t*)0xb15fc12df076744a = t707;

    // 0xb15fc12df0767450: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t708;
    *(uint8_t*)0xb15fc12df076744a = t708;

    // 0xb15fc12df0767452: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t709;
    *(uint8_t*)0xb15fc12df076744a = t709;

    // 0xb15fc12df0767454: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t710;
    *(uint8_t*)0xb15fc12df076744a = t710;

    // 0xb15fc12df0767456: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t711;
    *(uint8_t*)0xb15fc12df076744a = t711;

    // 0xb15fc12df0767458: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t712;
    *(uint8_t*)0xb15fc12df076744a = t712;

    // 0xb15fc12df076745a: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t713;
    *(uint8_t*)0xb15fc12df076744a = t713;

    // 0xb15fc12df076745c: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t714;
    *(uint8_t*)0xb15fc12df076744a = t714;

    // 0xb15fc12df076745e: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t715;
    *(uint8_t*)0xb15fc12df076744a = t715;

    // 0xb15fc12df0767460: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t716;
    *(uint8_t*)0xb15fc12df076744a = t716;

    // 0xb15fc12df0767462: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t717;
    *(uint8_t*)0xb15fc12df076744a = t717;

    // 0xb15fc12df0767464: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t718;
    *(uint8_t*)0xb15fc12df076744a = t718;

    // 0xb15fc12df0767466: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t719;
    *(uint8_t*)0xb15fc12df076744a = t719;

    // 0xb15fc12df0767468: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t720;
    *(uint8_t*)0xb15fc12df076744a = t720;

    // 0xb15fc12df076746a: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t721;
    *(uint8_t*)0xb15fc12df076744a = t721;

    // 0xb15fc12df076746c: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t722;
    *(uint8_t*)0xb15fc12df076744a = t722;

    // 0xb15fc12df076746e: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t723;
    *(uint8_t*)0xb15fc12df076744a = t723;

    // 0xb15fc12df0767470: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t724;
    *(uint8_t*)0xb15fc12df076744a = t724;

    // 0xb15fc12df0767472: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t725;
    *(uint8_t*)0xb15fc12df076744a = t725;

    // 0xb15fc12df0767474: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t726;
    *(uint8_t*)0xb15fc12df076744a = t726;

    // 0xb15fc12df0767476: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t727;
    *(uint8_t*)0xb15fc12df076744a = t727;

    // 0xb15fc12df0767478: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t728;
    *(uint8_t*)0xb15fc12df076744a = t728;

    // 0xb15fc12df076747a: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t729;
    *(uint8_t*)0xb15fc12df076744a = t729;

    // 0xb15fc12df076747c: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t730;
    *(uint8_t*)0xb15fc12df076744a = t730;

    // 0xb15fc12df076747e: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t731;
    *(uint8_t*)0xb15fc12df076744a = t731;

    // 0xb15fc12df0767480: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t732;
    *(uint8_t*)0xb15fc12df076744a = t732;

    // 0xb15fc12df0767482: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t733;
    *(uint8_t*)0xb15fc12df076744a = t733;

    // 0xb15fc12df0767484: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t734;
    *(uint8_t*)0xb15fc12df076744a = t734;

    // 0xb15fc12df0767486: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t735;
    *(uint8_t*)0xb15fc12df076744a = t735;

    // 0xb15fc12df0767488: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t736;
    *(uint8_t*)0xb15fc12df076744a = t736;

    // 0xb15fc12df076748a: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t737;
    *(uint8_t*)0xb15fc12df076744a = t737;

    // 0xb15fc12df076748c: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t738;
    *(uint8_t*)0xb15fc12df076744a = t738;

    // 0xb15fc12df076748e: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t739;
    *(uint8_t*)0xb15fc12df076744a = t739;

    // 0xb15fc12df0767490: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t740;
    *(uint8_t*)0xb15fc12df076744a = t740;

    // 0xb15fc12df0767492: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t741;
    *(uint8_t*)0xb15fc12df076744a = t741;

    // 0xb15fc12df0767494: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t742;
    *(uint8_t*)0xb15fc12df076744a = t742;

    // 0xb15fc12df0767496: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t743;
    *(uint8_t*)0xb15fc12df076744a = t743;

    // 0xb15fc12df0767498: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t744;
    *(uint8_t*)0xb15fc12df076744a = t744;

    // 0xb15fc12df076749a: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t745;
    *(uint8_t*)0xb15fc12df076744a = t745;

    // 0xb15fc12df076749c: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t746;
    *(uint8_t*)0xb15fc12df076744a = t746;

    // 0xb15fc12df076749e: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = t747;
    *(uint8_t*)0xb15fc12df076744a = t747;
```
