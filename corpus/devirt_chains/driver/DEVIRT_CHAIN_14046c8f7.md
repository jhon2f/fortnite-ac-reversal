# Devirtualized pseudocode — chain driver_14046c8f7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046c8f7` |
| seed | `0xef10a66cdf41876f` |
| insns_emulated | `4000` |
| expected_insns | `993` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf29b21948cf8b8b1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1887 |
| raw mem_writes | 5625 |
| stmts after lifting | 7512 |
| constant-only writes before fold | 5972 |
| constant-only writes after fold  | 5972 |
| byte-stores coalesced | 181 |
| stmts killed by DCE | 5308 |
| CSE duplicate RHS avoided | 27 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x2ac0ecab0fc00dca
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf29b21948cf8b8b3
```

## CSE common sub-expressions

```
    t1 = (v2905 ^ v2903)
    t2 = (v2907 * v2903)
    t3 = (v2918 >> 0x3c)
    t4 = (v2927 >> 0x20)
    t5 = (v2929 >> (zext<64>(extract<7:0>(v2920)) & 0x3f))
    t6 = (v2936 ^ v2914)
    t7 = (v2952 ^ v2950)
    t8 = (v2954 * v2950)
    t9 = (v2965 >> 0x3c)
   t10 = (v2974 >> 0x20)
   t11 = (v2976 >> (zext<64>(extract<7:0>(v2967)) & 0x3f))
   t12 = (v2943 * v2903)
   t13 = (v2983 ^ v2961)
   t14 = (v2994 * v2950)
   t15 = (v2990 ^ v3001)
   t16 = (v3014 ^ v3012)
   t17 = (v3016 * v3012)
   t18 = (v3027 >> 0x3c)
   t19 = (v3036 >> 0x20)
   t20 = (v3038 >> (zext<64>(extract<7:0>(v3029)) & 0x3f))
   t21 = (v3052 ^ v3005)
   t22 = (v3045 ^ v3023)
   t23 = (v3061 * v3012)
   t24 = (v3068 ^ v3001)
   t25 = (v3079 ^ v3072)
   t26 = (v3081 | v3054)
   t27 = (v3097 ^ v3095)
   t28 = (v3099 * v3095)
   t29 = (v3110 >> 0x3c)
   t30 = (v3119 >> 0x20)
   t31 = (v3121 >> (zext<64>(extract<7:0>(v3112)) & 0x3f))
   t32 = (v3128 ^ v3106)
   t33 = (v3135 * v3095)
   t34 = (v3142 ^ v3001)
   t35 = (v3185 + v2055)
   t36 = (v3212 ^ v3166)
   t37 = (v3214 | v3088)
   t38 = (v3430 >> 0x2c)
   t39 = (v3439 >> 0x16)
   t40 = zext<?>(v3450)
   t41 = concat(0x0, ((v3471 == 0) ? 0x1 : 0x0))
   t42 = zext<?>(v3475)
   t43 = zext<?>(v3486)
   t44 = concat(0x0, ((v3514 == 0) ? 0x1 : 0x0))
   t45 = concat(0x0, ((v3514 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3520)
   t47 = zext<?>(v3528)
   t48 = zext<?>(v3538)
   t49 = zext<?>(v3560)
   t50 = concat(0x0, ((v3577 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v3585)
   t52 = zext<?>(v3588)
   t53 = concat(0x0, ((v3609 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v3613)
   t55 = zext<?>(v3621)
   t56 = zext<?>(v3630)
   t57 = zext<?>(v3639)
   t58 = zext<?>(v3647)
   t59 = (v3655 >> 0x3f)
   t60 = zext<?>(v3664)
   t61 = concat(extract<63:8>(v3665), (extract<7:0>(v3657) & extract<7:0>(v3647)))
   t62 = concat(extract<63:8>(v3665), ((extract<7:0>(v3657) & extract<7:0>(v3647)) ^ extract<7:0>(v3647)))
   t63 = concat(extract<63:8>(v3665), (((extract<7:0>(v3657) & extract<7:0>(v3647)) ^ extract<7:0>(v3647)) ^ 0x1))
   t64 = concat(extract<63:8>(v3665), ((((extract<7:0>(v3657) & extract<7:0>(v3647)) ^ extract<7:0>(v3647)) ^ 0x1) & ((v3255 == 0) ? 0x1 : 0x0)))
   t65 = concat(extract<63:8>(v3657), (extract<7:0>(v3657) & ((((extract<7:0>(v3657) & extract<7:0>(v3647)) ^ extract<7:0>(v3647)) ^ 0x1) & ((v3255 == 0) ? 0x1 : 0x0))))
   t66 = concat(extract<63:8>(v3657), ((extract<7:0>(v3657) & ((((extract<7:0>(v3657) & extract<7:0>(v3647)) ^ extract<7:0>(v3647)) ^ 0x1) & ((v3255 == 0) ? 0x1 : 0x0))) ^ ((((extract<7:0>(v3657) & extract<7:0>(v3647)) ^ extract<7:0>(v3647)) ^ 0x1) & ((v3255 == 0) ? 0x1 : 0x0))))
   t67 = zext<?>(v3710)
   t68 = (v3713 * v3711)
   t69 = (v3721 - v3715)
   t70 = (v3737 + v3715)
   t71 = (v3853 * v3719)
   t72 = (v3861 - v3857)
   t73 = (v3857 + v3821)
   t74 = (v3921 * v3855)
   t75 = (v3929 - v3923)
   t76 = (v3945 + v3923)
   t77 = (v4021 * v3927)
   t78 = (v4061 - v4023)
   t79 = (v4077 + v4023)
   t80 = (v4522 * v4514)
   t81 = (v4514 - v4524)
   t82 = (v4670 - v4524)
   t83 = (v4672 - v4497)
   t84 = (v4688 + v4696)
   t85 = (v4708 + v4524)
   t86 = (v4815 * v4805)
   t87 = (v4805 - v4817)
   t88 = (v2855 - v4817)
   t89 = (v4845 - v4788)
   t90 = (v4861 + v4803)
   t91 = (v4877 + v4817)
   t92 = (v5374 * v4813)
   t93 = (v5461 - v5386)
   t94 = (v5445 - v5386)
   t95 = (v5506 + v5496)
   t96 = (v5898 - v5386)
   t97 = (v5992 + v5929)
   t98 = (v6254 - v6246)
   t99 = (v6410 - v5386)
  t100 = (v6457 + v6449)
  t101 = (v6246 + v3268)
  t102 = (v6483 + v6475)
  t103 = (v6573 * v6559)
  t104 = (v6597 - v6591)
  t105 = (v6559 - v6591)
  t106 = (v6716 - v6718)
  t107 = (v6720 * v6749)
  t108 = (v6756 + v6718)
  t109 = (v6785 * v6749)
  t110 = zext<?>(v6883)
  t111 = zext<?>(v6891)
  t112 = zext<?>(v6915)
  t113 = (v6932 >> 0x16)
  t114 = zext<?>(v6959)
  t115 = zext<?>(v6962)
  t116 = concat(0x0, (((~(v6979) & ~(v6983)) == 1) ? 0x1 : 0x0))
  t117 = concat(0x0, (((~(v6996) & ~(v7000)) == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v7004)
  t119 = zext<?>(v7015)
  t120 = zext<?>(v7023)
  t121 = zext<?>(v7032)
  t122 = zext<?>(v7041)
  t123 = (v7033 << 0x16)
  t124 = (v6881 >> 0x2c)
  t125 = zext<?>(v7079)
  t126 = concat(0x0, (((~(v7096) & ~(v7100)) == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v7104)
  t128 = concat(0x0, ((v7125 == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v7129)
  t130 = zext<?>(v7137)
  t131 = concat(0x0, (((~(v7154) & ~(v7158)) == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v7185)
  t133 = zext<?>(v7194)
  t134 = concat(0x0, ((v7215 == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v7219)
  t136 = zext<?>(v7227)
  t137 = zext<?>(v7235)
  t138 = zext<?>(v7244)
  t139 = zext<?>(v7253)
  t140 = zext<?>(v7262)
  t141 = (v7271 & v7056)
  t142 = (v7263 << 0x2c)
  t143 = (v7273 | v7280)
  t144 = (v7294 - v7287)
  t145 = (v7296 * v6749)
  t146 = (v7304 + v7287)
  t147 = (v6749 * v3193)
  t148 = (v7318 + v3813)
  t149 = concat(extract<63:8>(v7316), 0x1)
  t150 = zext<?>(v7467)
  t151 = (v7475 * v7341)
  t152 = (v7628 * v3927)
  t153 = -(v7636)
  t154 = (v7648 + v7640)
  t155 = (v7670 + v7662)
  t156 = (v7692 + v7684)
  t157 = (v7714 + v7706)
  t158 = (v7736 + v7728)
  t159 = (v7750 + v7636)
  t160 = (v7798 + v7358)
  t161 = (v7814 + v7806)
  t162 = (v10437 ^ v10435)
  t163 = (v10439 * v10435)
  t164 = (v10450 >> 0x3c)
  t165 = (v10459 >> 0x20)
  t166 = (v10461 >> (zext<64>(extract<7:0>(v10452)) & 0x3f))
  t167 = (v10468 ^ v10446)
  t168 = (v10485 * v10435)
  t169 = (v10498 ^ v10496)
  t170 = (v10500 * v10496)
  t171 = (v10511 >> 0x3c)
  t172 = (v10520 >> 0x20)
  t173 = (v10522 >> (zext<64>(extract<7:0>(v10513)) & 0x3f))
  t174 = (v10529 ^ v10507)
  t175 = (v10536 * v10496)
  t176 = (v10543 ^ v10492)
  t177 = (v10554 ^ v10547)
  t178 = (v10565 ^ v10563)
  t179 = (v10567 * v10563)
  t180 = (v10578 >> 0x3c)
  t181 = (v10587 >> 0x20)
  t182 = (v10589 >> (zext<64>(extract<7:0>(v10580)) & 0x3f))
  t183 = (v10596 ^ v10574)
  t184 = (v10603 * v10563)
  t185 = (v10610 ^ v10492)
  t186 = (v10621 ^ v10614)
  t187 = (v10623 | v10556)
  t188 = concat(0x1e397, ((v10687 == 1) ? 0x1 : 0x0))
  t189 = (v10693 ^ v10691)
  t190 = (v10695 * v10691)
  t191 = (v10706 >> 0x3c)
  t192 = (v10715 >> 0x20)
  t193 = (v10717 >> (zext<64>(extract<7:0>(v10708)) & 0x3f))
  t194 = (v10724 ^ v10702)
  t195 = (v10738 * v10691)
  t196 = (v10745 ^ v10492)
  t197 = concat(0x0, ((v10771 == 1) ? 0x1 : 0x0))
  t198 = (v10777 ^ v10775)
  t199 = (v10779 * v10775)
  t200 = (v10790 >> 0x3c)
  t201 = (v10799 >> 0x20)
  t202 = (v10801 >> (zext<64>(extract<7:0>(v10792)) & 0x3f))
  t203 = (v10808 ^ v10786)
  t204 = (v10824 * v10775)
  t205 = (v10831 ^ v10492)
  t206 = (v10835 - v9985)
  t207 = (v10842 - v10216)
  t208 = (v10874 + v10866)
  t209 = (v10647 + v9316)
  t210 = (v10900 + v10892)
  t211 = zext<?>(v10982)
  t212 = -(v10983)
  t213 = (v11007 + v10983)
  t214 = -(v11013)
  t215 = (v11059 * v11061)
  t216 = (v11063 - v11013)
  t217 = (v11061 - v11013)
  t218 = (v11013 + v11055)
  t219 = (v11067 - v11055)
  t220 = (v11075 - v11055)
  t221 = (v11182 >> 0x3a)
  t222 = (v9420 - v11184)
  t223 = (v11252 - v11184)
  t224 = (v11254 - v11199)
  t225 = (v11199 + v11184)
  t226 = (v11278 + v11270)
  t227 = (v11403 - v11184)
  t228 = (v11427 + v11184)
  t229 = zext<?>(v11454)
  t230 = zext<?>(v11462)
  t231 = zext<?>(v11475)
  t232 = zext<?>(v11480)
  t233 = zext<?>(v11488)
  t234 = (v11514 >> 0x18)
  t235 = zext<?>(v11523)
  t236 = zext<?>(v11526)
  t237 = zext<?>(v11534)
  t238 = zext<?>(v11537)
  t239 = concat(0x0, (((~(v11571) & ~(v11575)) == 1) ? 0x1 : 0x0))
  t240 = zext<?>(v11589)
  t241 = zext<?>(v11605)
  t242 = zext<?>(v11614)
  t243 = (v11606 << 0x18)
  t244 = (v11452 >> 0x30)
  t245 = zext<?>(v11652)
  t246 = concat(0x0, (((~(v11741) & ~(v11745)) == 1) ? 0x1 : 0x0))
  t247 = zext<?>(v11749)
  t248 = zext<?>(v11758)
  t249 = concat(0x0, ((v11779 == 1) ? 0x1 : 0x0))
  t250 = zext<?>(v11783)
  t251 = zext<?>(v11791)
  t252 = zext<?>(v11799)
  t253 = zext<?>(v11808)
  t254 = zext<?>(v11813)
  t255 = zext<?>(v11830)
  t256 = (v11629 & v11839)
  t257 = (v11831 << 0x30)
  t258 = (v11841 | v11848)
  t259 = (v11862 - v11855)
  t260 = (v11874 + v11855)
  t261 = (v12845 * v12847)
  t262 = (v12853 - v12841)
  t263 = (v12861 - v12841)
  t264 = (v12936 + v9316)
  t265 = (v12956 + v12954)
  t266 = (v13185 + v12669)
  t267 = extract<63:56>(v2048)
  t268 = extract<55:48>(v2048)
  t269 = extract<47:40>(v2048)
  t270 = extract<39:32>(v2048)
  t271 = extract<31:24>(v2048)
  t272 = extract<23:16>(v2048)
  t273 = extract<15:8>(v2048)
  t274 = extract<63:56>(v2050)
  t275 = extract<55:48>(v2050)
  t276 = extract<47:40>(v2050)
  t277 = extract<39:32>(v2050)
  t278 = extract<31:24>(v2050)
  t279 = extract<23:16>(v2050)
  t280 = extract<15:8>(v2050)
  t281 = extract<63:56>(v2054)
  t282 = extract<55:48>(v2054)
  t283 = extract<47:40>(v2054)
  t284 = extract<39:32>(v2054)
  t285 = extract<31:24>(v2054)
  t286 = extract<23:16>(v2054)
  t287 = extract<15:8>(v2054)
  t288 = extract<63:56>(v2058)
  t289 = extract<55:48>(v2058)
  t290 = extract<47:40>(v2058)
  t291 = extract<39:32>(v2058)
  t292 = extract<31:24>(v2058)
  t293 = extract<23:16>(v2058)
  t294 = extract<15:8>(v2058)
  t295 = extract<63:56>(v2056)
  t296 = extract<55:48>(v2056)
  t297 = extract<47:40>(v2056)
  t298 = extract<39:32>(v2056)
  t299 = extract<31:24>(v2056)
  t300 = extract<23:16>(v2056)
  t301 = extract<15:8>(v2056)
  t302 = extract<63:56>(v2051)
  t303 = extract<55:48>(v2051)
  t304 = extract<47:40>(v2051)
  t305 = extract<39:32>(v2051)
  t306 = extract<31:24>(v2051)
  t307 = extract<23:16>(v2051)
  t308 = extract<15:8>(v2051)
  t309 = extract<63:56>(v2053)
  t310 = extract<55:48>(v2053)
  t311 = extract<47:40>(v2053)
  t312 = extract<39:32>(v2053)
  t313 = extract<31:24>(v2053)
  t314 = extract<23:16>(v2053)
  t315 = extract<15:8>(v2053)
  t316 = extract<63:56>(v2055)
  t317 = extract<55:48>(v2055)
  t318 = extract<47:40>(v2055)
  t319 = extract<39:32>(v2055)
  t320 = extract<31:24>(v2055)
  t321 = extract<23:16>(v2055)
  t322 = extract<15:8>(v2055)
  t323 = extract<63:56>(v2057)
  t324 = extract<55:48>(v2057)
  t325 = extract<47:40>(v2057)
  t326 = extract<39:32>(v2057)
  t327 = extract<31:24>(v2057)
  t328 = extract<23:16>(v2057)
  t329 = extract<15:8>(v2057)
  t330 = extract<63:56>(v2403)
  t331 = extract<55:48>(v2403)
  t332 = extract<47:40>(v2403)
  t333 = extract<39:32>(v2403)
  t334 = extract<31:24>(v2403)
  t335 = extract<23:16>(v2403)
  t336 = extract<15:8>(v2403)
  t337 = extract<63:56>(v2059)
  t338 = extract<55:48>(v2059)
  t339 = extract<47:40>(v2059)
  t340 = extract<39:32>(v2059)
  t341 = extract<31:24>(v2059)
  t342 = extract<23:16>(v2059)
  t343 = extract<15:8>(v2059)
  t344 = extract<63:56>(v2049)
  t345 = extract<55:48>(v2049)
  t346 = extract<47:40>(v2049)
  t347 = extract<39:32>(v2049)
  t348 = extract<31:24>(v2049)
  t349 = extract<23:16>(v2049)
  t350 = extract<15:8>(v2049)
  t351 = extract<63:56>(v3193)
  t352 = extract<55:48>(v3193)
  t353 = extract<47:40>(v3193)
  t354 = extract<39:32>(v3193)
  t355 = extract<31:24>(v3193)
  t356 = extract<23:16>(v3193)
  t357 = extract<15:8>(v3193)
  t358 = extract<63:56>(v3281)
  t359 = extract<55:48>(v3281)
  t360 = extract<47:40>(v3281)
  t361 = extract<39:32>(v3281)
  t362 = extract<31:24>(v3281)
  t363 = extract<23:16>(v3281)
  t364 = extract<15:8>(v3281)
  t365 = extract<63:56>(v3294)
  t366 = extract<55:48>(v3294)
  t367 = extract<47:40>(v3294)
  t368 = extract<39:32>(v3294)
  t369 = extract<31:24>(v3294)
  t370 = extract<23:16>(v3294)
  t371 = extract<15:8>(v3294)
  t372 = extract<63:56>(v3320)
  t373 = extract<55:48>(v3320)
  t374 = extract<47:40>(v3320)
  t375 = extract<39:32>(v3320)
  t376 = extract<31:24>(v3320)
  t377 = extract<23:16>(v3320)
  t378 = extract<15:8>(v3320)
  t379 = extract<63:56>(v3346)
  t380 = extract<55:48>(v3346)
  t381 = extract<47:40>(v3346)
  t382 = extract<39:32>(v3346)
  t383 = extract<31:24>(v3346)
  t384 = extract<23:16>(v3346)
  t385 = extract<15:8>(v3346)
  t386 = extract<63:56>(v3359)
  t387 = extract<55:48>(v3359)
  t388 = extract<47:40>(v3359)
  t389 = extract<39:32>(v3359)
  t390 = extract<31:24>(v3359)
  t391 = extract<23:16>(v3359)
  t392 = extract<15:8>(v3359)
  t393 = extract<63:56>(v3372)
  t394 = extract<55:48>(v3372)
  t395 = extract<47:40>(v3372)
  t396 = extract<39:32>(v3372)
  t397 = extract<31:24>(v3372)
  t398 = extract<23:16>(v3372)
  t399 = extract<15:8>(v3372)
  t400 = extract<63:56>(v3385)
  t401 = extract<55:48>(v3385)
  t402 = extract<47:40>(v3385)
  t403 = extract<39:32>(v3385)
  t404 = extract<31:24>(v3385)
  t405 = extract<23:16>(v3385)
  t406 = extract<15:8>(v3385)
  t407 = extract<63:56>(v3398)
  t408 = extract<55:48>(v3398)
  t409 = extract<47:40>(v3398)
  t410 = extract<39:32>(v3398)
  t411 = extract<31:24>(v3398)
  t412 = extract<23:16>(v3398)
  t413 = extract<15:8>(v3398)
  t414 = -(extract<31:0>(v2792))
  t415 = (v3450 & 0x3fffff)
  t416 = (extract<31:0>(v3441) + extract<31:0>(v3473))
  t417 = -(v3475)
  t418 = (v3486 & 0x3fffff)
  t419 = (extract<31:0>(v3518) & extract<31:0>(v3473))
  t420 = (v3520 | extract<31:0>(v3516))
  t421 = (0x3 - extract<31:0>(v3448))
  t422 = extract<63:56>(v3448)
  t423 = extract<55:48>(v3448)
  t424 = extract<47:40>(v3448)
  t425 = extract<39:32>(v3448)
  t426 = extract<31:24>(v3448)
  t427 = extract<23:16>(v3448)
  t428 = extract<15:8>(v3448)
  t429 = (v3538 & 0x3fffff)
  t430 = (v3560 - 0x3)
  t431 = extract<31:0>(v3583)
  t432 = (v3585 - v3475)
  t433 = (v3588 & 0x3fffff)
  t434 = (extract<31:0>(v3611) & extract<31:0>(v3583))
  t435 = (v3528 + extract<31:0>(v3432))
  t436 = (v3613 - v3621)
  t437 = (v3630 >> 0x13)
  t438 = (v3639 & 0x1)
  t439 = extract<31:0>(v3657)
  t440 = ((extract<7:0>(v3657) & ((((extract<7:0>(v3657) & extract<7:0>(v3647)) ^ extract<7:0>(v3647)) ^ 0x1) & ((v3255 == 0) ? 0x1 : 0x0))) ^ ((((extract<7:0>(v3657) & extract<7:0>(v3647)) ^ extract<7:0>(v3647)) ^ 0x1) & ((v3255 == 0) ? 0x1 : 0x0)))
  t441 = zext<?>(v3709)
  t442 = extract<63:56>(v3927)
  t443 = extract<55:48>(v3927)
  t444 = extract<47:40>(v3927)
  t445 = extract<39:32>(v3927)
  t446 = extract<31:24>(v3710)
  t447 = extract<23:16>(v3710)
  t448 = extract<15:8>(v3710)
  t449 = extract<63:56>(v4738)
  t450 = extract<55:48>(v4738)
  t451 = extract<47:40>(v4738)
  t452 = extract<39:32>(v4738)
  t453 = extract<31:24>(v4738)
  t454 = extract<23:16>(v4738)
  t455 = extract<15:8>(v4738)
  t456 = extract<63:56>(v4905)
  t457 = extract<55:48>(v4905)
  t458 = extract<47:40>(v4905)
  t459 = extract<39:32>(v4905)
  t460 = extract<31:24>(v4905)
  t461 = extract<23:16>(v4905)
  t462 = extract<15:8>(v4905)
  t463 = extract<63:56>(v6510)
  t464 = extract<55:48>(v6510)
  t465 = extract<47:40>(v6510)
  t466 = extract<39:32>(v6510)
  t467 = extract<31:24>(v6510)
  t468 = extract<23:16>(v6510)
  t469 = extract<15:8>(v6510)
  t470 = extract<63:56>(v6573)
  t471 = extract<55:48>(v6573)
  t472 = extract<47:40>(v6573)
  t473 = extract<39:32>(v6573)
  t474 = extract<63:56>(v6697)
  t475 = extract<55:48>(v6697)
  t476 = extract<47:40>(v6697)
  t477 = extract<39:32>(v6697)
  t478 = extract<31:24>(v6697)
  t479 = extract<23:16>(v6697)
  t480 = extract<15:8>(v6697)
  t481 = extract<63:56>(v6760)
  t482 = extract<55:48>(v6760)
  t483 = extract<47:40>(v6760)
  t484 = extract<39:32>(v6760)
  t485 = extract<31:24>(v6760)
  t486 = extract<23:16>(v6760)
  t487 = extract<15:8>(v6760)
  t488 = extract<31:0>(v6881)
  t489 = (v6891 & 0x3fffff)
  t490 = extract<31:0>(v6934)
  t491 = -(v6915)
  t492 = (v6959 + extract<31:0>(v6985))
  t493 = (v7004 & 0x3fffff)
  t494 = (v7004 - v6962)
  t495 = (v7023 - extract<31:0>(v7002))
  t496 = (0x3fffff & v7032)
  t497 = extract<31:0>(v7063)
  t498 = -(v7015)
  t499 = (extract<31:0>(v6934) + extract<31:0>(v6985))
  t500 = (v7104 & 0x3fffff)
  t501 = (extract<31:0>(v7127) & extract<31:0>(v6985))
  t502 = (v7129 | extract<31:0>(v7102))
  t503 = (v7041 - v7015)
  t504 = (v6962 + extract<31:0>(v7002))
  t505 = -(v7185)
  t506 = (v7194 & 0x3fffff)
  t507 = (extract<31:0>(v7217) & extract<31:0>(v7002))
  t508 = (v7219 | extract<31:0>(v7166))
  t509 = (v7227 + v7079)
  t510 = (v7244 + v7137)
  t511 = (v7253 - v7235)
  t512 = extract<63:56>(v7358)
  t513 = extract<55:48>(v7358)
  t514 = extract<47:40>(v7358)
  t515 = extract<39:32>(v7358)
  t516 = extract<31:24>(v7358)
  t517 = extract<23:16>(v7358)
  t518 = extract<15:8>(v7358)
  t519 = extract<63:56>(v7371)
  t520 = extract<55:48>(v7371)
  t521 = extract<47:40>(v7371)
  t522 = extract<39:32>(v7371)
  t523 = extract<31:24>(v7371)
  t524 = extract<23:16>(v7371)
  t525 = extract<15:8>(v7371)
  t526 = extract<63:56>(v7384)
  t527 = extract<55:48>(v7384)
  t528 = extract<47:40>(v7384)
  t529 = extract<39:32>(v7384)
  t530 = extract<31:24>(v7384)
  t531 = extract<23:16>(v7384)
  t532 = extract<15:8>(v7384)
  t533 = extract<63:56>(v6797)
  t534 = extract<55:48>(v6797)
  t535 = extract<47:40>(v6797)
  t536 = extract<39:32>(v6797)
  t537 = extract<31:24>(v6797)
  t538 = extract<23:16>(v6797)
  t539 = extract<15:8>(v6797)
  t540 = extract<63:56>(v7316)
  t541 = extract<55:48>(v7316)
  t542 = extract<47:40>(v7316)
  t543 = extract<39:32>(v7316)
  t544 = extract<31:24>(v7316)
  t545 = extract<23:16>(v7316)
  t546 = extract<15:8>(v7316)
  t547 = extract<63:56>(v7322)
  t548 = extract<55:48>(v7322)
  t549 = extract<47:40>(v7322)
  t550 = extract<39:32>(v7322)
  t551 = extract<31:24>(v7322)
  t552 = extract<23:16>(v7322)
  t553 = extract<15:8>(v7322)
  t554 = (0x1 & concat(v6585, v6586, v6587, v6588))
  t555 = extract<63:56>(v7486)
  t556 = extract<55:48>(v7486)
  t557 = extract<47:40>(v7486)
  t558 = extract<39:32>(v7486)
  t559 = extract<31:24>(v7486)
  t560 = extract<23:16>(v7486)
  t561 = extract<15:8>(v7486)
  t562 = extract<63:56>(v7832)
  t563 = extract<55:48>(v7832)
  t564 = extract<47:40>(v7832)
  t565 = extract<39:32>(v7832)
  t566 = extract<31:24>(v7832)
  t567 = extract<23:16>(v7832)
  t568 = extract<15:8>(v7832)
  t569 = extract<63:56>(v9316)
  t570 = extract<55:48>(v9316)
  t571 = extract<47:40>(v9316)
  t572 = extract<39:32>(v9316)
  t573 = extract<31:24>(v9316)
  t574 = extract<23:16>(v9316)
  t575 = extract<15:8>(v9316)
  t576 = extract<63:56>(v9329)
  t577 = extract<55:48>(v9329)
  t578 = extract<47:40>(v9329)
  t579 = extract<39:32>(v9329)
  t580 = extract<31:24>(v9329)
  t581 = extract<23:16>(v9329)
  t582 = extract<15:8>(v9329)
  t583 = extract<63:56>(v9342)
  t584 = extract<55:48>(v9342)
  t585 = extract<47:40>(v9342)
  t586 = extract<39:32>(v9342)
  t587 = extract<31:24>(v9342)
  t588 = extract<23:16>(v9342)
  t589 = extract<15:8>(v9342)
  t590 = extract<63:56>(v9368)
  t591 = extract<55:48>(v9368)
  t592 = extract<47:40>(v9368)
  t593 = extract<39:32>(v9368)
  t594 = extract<31:24>(v9368)
  t595 = extract<23:16>(v9368)
  t596 = extract<15:8>(v9368)
  t597 = extract<63:56>(v9381)
  t598 = extract<55:48>(v9381)
  t599 = extract<47:40>(v9381)
  t600 = extract<39:32>(v9381)
  t601 = extract<31:24>(v9381)
  t602 = extract<23:16>(v9381)
  t603 = extract<15:8>(v9381)
  t604 = extract<63:56>(v9394)
  t605 = extract<55:48>(v9394)
  t606 = extract<47:40>(v9394)
  t607 = extract<39:32>(v9394)
  t608 = extract<31:24>(v9394)
  t609 = extract<23:16>(v9394)
  t610 = extract<15:8>(v9394)
  t611 = extract<63:56>(v9407)
  t612 = extract<55:48>(v9407)
  t613 = extract<47:40>(v9407)
  t614 = extract<39:32>(v9407)
  t615 = extract<31:24>(v9407)
  t616 = extract<23:16>(v9407)
  t617 = extract<15:8>(v9407)
  t618 = extract<63:56>(v9422)
  t619 = extract<55:48>(v9422)
  t620 = extract<47:40>(v9422)
  t621 = extract<39:32>(v9422)
  t622 = extract<31:24>(v9422)
  t623 = extract<23:16>(v9422)
  t624 = extract<15:8>(v9422)
  t625 = (v10749 - v10756)
  t626 = extract<63:56>(v10914)
  t627 = extract<55:48>(v10914)
  t628 = extract<47:40>(v10914)
  t629 = extract<39:32>(v10914)
  t630 = extract<31:24>(v10914)
  t631 = extract<23:16>(v10914)
  t632 = extract<15:8>(v10914)
  t633 = (0x54563a51 & extract<31:0>(v10980))
  t634 = extract<63:56>(v11144)
  t635 = extract<55:48>(v11144)
  t636 = extract<47:40>(v11144)
  t637 = extract<39:32>(v11144)
  t638 = extract<31:24>(v11144)
  t639 = extract<23:16>(v11144)
  t640 = extract<15:8>(v11144)
  t641 = extract<63:56>(v11282)
  t642 = extract<55:48>(v11282)
  t643 = extract<47:40>(v11282)
  t644 = extract<39:32>(v11282)
  t645 = extract<31:24>(v11282)
  t646 = extract<23:16>(v11282)
  t647 = extract<15:8>(v11282)
  t648 = extract<63:56>(v11431)
  t649 = extract<55:48>(v11431)
  t650 = extract<47:40>(v11431)
  t651 = extract<39:32>(v11431)
  t652 = extract<31:24>(v11431)
  t653 = extract<23:16>(v11431)
  t654 = extract<15:8>(v11431)
  t655 = extract<31:0>(v11452)
  t656 = (v11475 & 0xffffff)
  t657 = (v11462 & 0xffffff)
  t658 = extract<31:0>(v11516)
  t659 = (v11523 & 0xffffff)
  t660 = -(v11488)
  t661 = (v11534 & 0xffffff)
  t662 = -(extract<31:0>(v11577))
  t663 = (0xffffff & v11605)
  t664 = extract<31:0>(v11643)
  t665 = (v11614 - v11589)
  t666 = (v11537 + extract<31:0>(v11577))
  t667 = -(v11749)
  t668 = (v11758 & 0xffffff)
  t669 = (extract<31:0>(v11781) & extract<31:0>(v11577))
  t670 = (v11783 | extract<31:0>(v11747))
  t671 = (v11791 + v11652)
  t672 = (v11799 * 0x1e35c75)
  t673 = (v11813 + v11808)
  t674 = extract<63:56>(v11878)
  t675 = extract<55:48>(v11878)
  t676 = extract<47:40>(v11878)
  t677 = extract<39:32>(v11878)
  t678 = extract<31:24>(v11878)
  t679 = extract<23:16>(v11878)
  t680 = extract<15:8>(v11878)
  t681 = extract<63:56>(v12004)
  t682 = extract<55:48>(v12004)
  t683 = extract<47:40>(v12004)
  t684 = extract<39:32>(v12004)
  t685 = extract<31:24>(v12004)
  t686 = extract<23:16>(v12004)
  t687 = extract<15:8>(v12004)
  t688 = extract<63:56>(v12669)
  t689 = extract<55:48>(v12669)
  t690 = extract<47:40>(v12669)
  t691 = extract<39:32>(v12669)
  t692 = extract<31:24>(v12669)
  t693 = extract<23:16>(v12669)
  t694 = extract<15:8>(v12669)
  t695 = extract<63:56>(v12682)
  t696 = extract<55:48>(v12682)
  t697 = extract<47:40>(v12682)
  t698 = extract<39:32>(v12682)
  t699 = extract<31:24>(v12682)
  t700 = extract<23:16>(v12682)
  t701 = extract<15:8>(v12682)
  t702 = extract<63:56>(v12695)
  t703 = extract<55:48>(v12695)
  t704 = extract<47:40>(v12695)
  t705 = extract<39:32>(v12695)
  t706 = extract<31:24>(v12695)
  t707 = extract<23:16>(v12695)
  t708 = extract<15:8>(v12695)
  t709 = extract<63:56>(v12721)
  t710 = extract<55:48>(v12721)
  t711 = extract<47:40>(v12721)
  t712 = extract<39:32>(v12721)
  t713 = extract<31:24>(v12721)
  t714 = extract<23:16>(v12721)
  t715 = extract<15:8>(v12721)
  t716 = extract<63:56>(v12734)
  t717 = extract<55:48>(v12734)
  t718 = extract<47:40>(v12734)
  t719 = extract<39:32>(v12734)
  t720 = extract<31:24>(v12734)
  t721 = extract<23:16>(v12734)
  t722 = extract<15:8>(v12734)
  t723 = extract<63:56>(v12758)
  t724 = extract<55:48>(v12758)
  t725 = extract<47:40>(v12758)
  t726 = extract<39:32>(v12758)
  t727 = extract<31:24>(v12758)
  t728 = extract<23:16>(v12758)
  t729 = extract<15:8>(v12758)
  t730 = extract<63:56>(v12970)
  t731 = extract<55:48>(v12970)
  t732 = extract<47:40>(v12970)
  t733 = extract<39:32>(v12970)
  t734 = extract<31:24>(v12970)
  t735 = extract<23:16>(v12970)
  t736 = extract<15:8>(v12970)
  t737 = extract<63:56>(v13265)
  t738 = extract<55:48>(v13265)
  t739 = extract<47:40>(v13265)
  t740 = extract<39:32>(v13265)
  t741 = extract<31:24>(v13265)
  t742 = extract<23:16>(v13265)
  t743 = extract<15:8>(v13265)
  t744 = extract<63:56>(v13241)
  t745 = extract<55:48>(v13241)
  t746 = extract<47:40>(v13241)
  t747 = extract<39:32>(v13241)
  t748 = extract<31:24>(v13241)
  t749 = extract<23:16>(v13241)
  t750 = extract<15:8>(v13241)
  t751 = extract<63:56>(v13281)
  t752 = extract<55:48>(v13281)
  t753 = extract<47:40>(v13281)
  t754 = extract<39:32>(v13281)
  t755 = extract<31:24>(v13281)
  t756 = extract<23:16>(v13281)
  t757 = extract<15:8>(v13281)
  t758 = extract<63:56>(v13279)
  t759 = extract<55:48>(v13279)
  t760 = extract<47:40>(v13279)
  t761 = extract<39:32>(v13279)
  t762 = extract<31:24>(v13279)
  t763 = extract<23:16>(v13279)
  t764 = extract<15:8>(v13279)
  t765 = (v13377 - 0xfffffffffffffffd)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141dd9456: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14152c1cd: mov rbp, rsp
    rbp = v2770;

    // 0x14152c1d7: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x14152c1df: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14152c21c: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14152c224: mov r9, r12
    r9 = v2673;

    // 0x14152c231: mov rcx, r12
    rcx = v2855;

    // 0x14152c24b: add rax, rdx
    rax = v2887;

    // 0x14152c258: mov rsi, r13
    rsi = v2792;

    // 0x14152c25b: xor rsi, r10
    rsi = t1;

    // 0x14152c25e: imul rsi, r10
    rsi = t2;

    // 0x14152c262: mov rcx, rsi
    rcx = v2914;

    // 0x14152c265: shr rcx, 0x3c
    rcx = t3;

    // 0x14152c269: mov rdx, rsi
    rdx = v2914;

    // 0x14152c26c: shr rdx, 0x20
    rdx = t4;

    // 0x14152c270: shr rdx, cl
    rdx = t5;

    // 0x14152c273: xor rdx, rsi
    rdx = t6;

    // 0x14152c280: mov rbx, r13
    rbx = v2792;

    // 0x14152c283: xor rbx, r11
    rbx = t7;

    // 0x14152c286: imul rbx, r11
    rbx = t8;

    // 0x14152c28a: mov rcx, rbx
    rcx = v2961;

    // 0x14152c28d: shr rcx, 0x3c
    rcx = t9;

    // 0x14152c291: mov rsi, rbx
    rsi = v2961;

    // 0x14152c294: shr rsi, 0x20
    rsi = t10;

    // 0x14152c298: shr rsi, cl
    rsi = t11;

    // 0x14152c29b: imul rdx, r10
    rdx = t12;

    // 0x14152c29f: xor rsi, rbx
    rsi = t13;

    // 0x14152c2a2: imul rsi, r11
    rsi = t14;

    // 0x14152c2a6: xor rdx, rsi
    rdx = t15;

    // 0x14152c2b3: mov r11, r13
    r11 = v2792;

    // 0x14152c2b6: xor r11, r10
    r11 = t16;

    // 0x14152c2b9: imul r11, r10
    r11 = t17;

    // 0x14152c2bd: mov rcx, r11
    rcx = v3023;

    // 0x14152c2c0: shr rcx, 0x3c
    rcx = t18;

    // 0x14152c2c4: mov rbx, r11
    rbx = v3023;

    // 0x14152c2c7: shr rbx, 0x20
    rbx = t19;

    // 0x14152c2cb: shr rbx, cl
    rbx = t20;

    // 0x14152c2d8: xor rcx, rdx
    rcx = t21;

    // 0x14152c2db: xor rbx, r11
    rbx = t22;

    // 0x14152c2de: imul rbx, r10
    rbx = t23;

    // 0x14152c2e2: xor rbx, rsi
    rbx = t24;

    // 0x14152c2ef: xor rdx, rbx
    rdx = t25;

    // 0x14152c2f2: or rdx, rcx
    rdx = t26;

    // 0x14152c2ff: mov r11, r13
    r11 = v2792;

    // 0x14152c302: xor r11, r10
    r11 = t27;

    // 0x14152c305: imul r11, r10
    r11 = t28;

    // 0x14152c309: mov rcx, r11
    rcx = v3106;

    // 0x14152c30c: shr rcx, 0x3c
    rcx = t29;

    // 0x14152c310: mov r14, r11
    r14 = v3106;

    // 0x14152c313: shr r14, 0x20
    r14 = t30;

    // 0x14152c317: shr r14, cl
    r14 = t31;

    // 0x14152c31a: xor r14, r11
    r14 = t32;

    // 0x14152c31d: imul r14, r10
    r14 = t33;

    // 0x14152c332: xor r14, rsi
    r14 = t34;

    // 0x14152c342: mov rcx, r11
    rcx = v3175;

    // 0x14152c348: add rcx, qword ptr [r9 + 0x100]
    rcx = t35;

    // 0x14152c360: xor r10, r14
    r10 = t36;

    // 0x14152c387: or r10, rdx
    r10 = t37;

    // 0x14152c391: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x14152c39b: mov rcx, qword ptr [r9 + 8]
    rcx = v2048;

    // 0x14152c3a3: mov rcx, qword ptr [r9 + 0x30]
    rcx = v2050;

    // 0x14152c3b3: mov rcx, qword ptr [r9 + 0x50]
    rcx = v2054;

    // 0x14152c3be: mov rcx, qword ptr [r9 + 0xc0]
    rcx = v2390;

    // 0x14152c3c9: mov rcx, qword ptr [r9 + 0xe8]
    rcx = v2051;

    // 0x14152c3d7: mov rcx, qword ptr [r9 + 0xf8]
    rcx = v2053;

    // 0x14152c3e5: mov rcx, qword ptr [r9 + 0x120]
    rcx = v2057;

    // 0x14152c3f3: mov rcx, qword ptr [r9 + 0x158]
    rcx = v2059;

    // 0x14152c3fe: mov rcx, qword ptr [r9 + 0x170]
    rcx = v2049;

    // 0x14152c425: mov rsi, r13
    rsi = v2792;

    // 0x14152c428: shr rsi, 0x2c
    rsi = t38;

    // 0x14152c42c: mov r10, r13
    r10 = v2792;

    // 0x14152c42f: shr r10, 0x16
    r10 = t39;

    // 0x14152c433: mov r9, r13
    r9 = v2792;

    // 0x14152c436: neg r13d
    r13 = t40;

    // 0x14152c442: setne cl
    rcx = t41;

    // 0x14152c445: add r10d, ecx
    r10 = t42;

    // 0x14152c448: mov eax, r10d
    rax = t42;

    // 0x14152c44b: neg eax
    rax = t43;

    // 0x14152c457: setne dl
    rdx = t44;

    // 0x14152c45a: sete r13b
    r13 = t45;

    // 0x14152c45e: and r13d, ecx
    r13 = t46;

    // 0x14152c461: or r13d, edx
    r13 = t47;

    // 0x14152c469: sub eax, r9d
    rax = t48;

    // 0x14152c475: and eax, ecx
    rax = t49;

    // 0x14152c47c: setb cl
    rcx = t50;

    // 0x14152c47f: mov eax, ecx
    rax = t51;

    // 0x14152c481: sub eax, r10d
    rax = t52;

    // 0x14152c48b: sete dl
    rdx = t53;

    // 0x14152c48e: and edx, ecx
    rdx = t54;

    // 0x14152c490: add r13d, esi
    r13 = t55;

    // 0x14152c493: sub edx, r13d
    rdx = t56;

    // 0x14152c496: shr edx, 0x13
    rdx = t57;

    // 0x14152c499: and edx, 1
    rdx = t58;

    // 0x14152c49c: mov rax, r9
    rax = v3448;

    // 0x14152c49f: shr rax, 0x3f
    rax = t59;

    // 0x14152c4a3: mov ecx, eax
    rcx = t60;

    // 0x14152c4a5: and cl, dl
    rcx = t61;

    // 0x14152c4a7: xor cl, dl
    rcx = t62;

    // 0x14152c4a9: xor cl, 1
    rcx = t63;

    // 0x14152c4ac: and cl, byte ptr [rbp - 0x10]
    rcx = t64;

    // 0x14152c4af: and al, cl
    rax = t65;

    // 0x14152c4b1: xor al, cl
    rax = t66;

    // 0x14152c4b3: movzx ecx, al
    rcx = t67;

    // 0x14152c4ba: imul rax, rcx
    rax = t68;

    // 0x14152c4be: mov rdx, rcx
    rdx = v3711;

    // 0x14152c4c4: sub r15, rax
    r15 = t69;

    // 0x14152c4ca: add r14, rax
    r14 = t70;

    // 0x14152c4cd: mov r10, qword ptr [rbp - 0x18]
    r10 = v2836;

    // 0x14152c4d5: add r14, r15
    r14 = v3745;

    // 0x14152c4e2: mov r15, qword ptr [rbp - 0x20]
    r15 = v2794;

    // 0x14152c511: mov r13, r8
    r13 = v2849;

    // 0x14152c517: mov r9, rax
    r9 = v3813;

    // 0x14152c53f: mov rsi, rdx
    rsi = v3719;

    // 0x14152c542: imul rax, rdx
    rax = t71;

    // 0x14152c549: sub r11, rax
    r11 = t72;

    // 0x14152c550: add rax, r9
    rax = t73;

    // 0x14152c564: mov rbx, r15
    rbx = v3769;

    // 0x14152c578: imul rdx, rsi
    rdx = t74;

    // 0x14152c57c: mov r9, rsi
    r9 = v3855;

    // 0x14152c582: sub rcx, rdx
    rcx = t75;

    // 0x14152c588: add rax, rdx
    rax = t76;

    // 0x14152c58f: add rax, rcx
    rax = v3953;

    // 0x14152c59c: mov rax, qword ptr [rcx + rax]
    rax = v3845;

    // 0x14152c5bb: mov r11, r14
    r11 = v3997;

    // 0x14152c5be: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3333;

    // 0x14152c5d6: imul rdx, r9
    rdx = t77;

    // 0x14152c5da: mov r15, r9
    r15 = v3927;

    // 0x14152c5f2: sub rcx, rdx
    rcx = t78;

    // 0x14152c5f8: add rax, rdx
    rax = t79;

    // 0x14152c5ff: add rax, rcx
    rax = v4085;

    // 0x14152c60c: mov rax, qword ptr [rcx + rax]
    rax = v3845;

    // 0x14152c624: mov rcx, r12
    rcx = v2855;

    // 0x14152c655: mov r8, rbx
    r8 = v3909;

    // 0x14152c66e: imul rcx, rdx
    rcx = v4141;

    // 0x14152c672: mov rdx, r13
    rdx = v3811;

    // 0x14152c6af: mov rsi, r9
    rsi = v4236;

    // 0x14152c6b2: xor rsi, rdx
    rsi = v4274;

    // 0x14152c6b9: mov rcx, rsi
    rcx = v4285;

    // 0x14152c6c0: mov rbx, rsi
    rbx = v4285;

    // 0x14152c6e8: mov rdx, r9
    rdx = v4236;

    // 0x14152c6eb: xor rdx, rax
    rdx = v4335;

    // 0x14152c6f2: mov rcx, rdx
    rcx = v4346;

    // 0x14152c6f9: mov rsi, rdx
    rsi = v4346;

    // 0x14152c71a: mov r10, rax
    r10 = v4395;

    // 0x14152c72e: mov rdx, r9
    rdx = v4236;

    // 0x14152c731: xor rdx, rax
    rdx = v4415;

    // 0x14152c738: mov rcx, rdx
    rcx = v4426;

    // 0x14152c73f: mov rsi, rdx
    rsi = v4426;

    // 0x14152c760: mov rcx, rax
    rcx = v4475;

    // 0x14152c787: mov rax, r15
    rax = v4027;

    // 0x14152c78a: imul rax, r11
    rax = t80;

    // 0x14152c7a2: mov r15, r9
    r15 = v4236;

    // 0x14152c7a5: xor r15, rsi
    r15 = v4544;

    // 0x14152c7ac: mov rcx, r15
    rcx = v4555;

    // 0x14152c7b3: mov r10, r15
    r10 = v4555;

    // 0x14152c7f0: sub r11, rax
    r11 = t81;

    // 0x14152c7f3: add r11, r14
    r11 = v4648;

    // 0x14152c7f6: mov r14, qword ptr [rbp - 0x18]
    r14 = v2836;

    // 0x14152c7fe: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4042;

    // 0x14152c802: sub rcx, rax
    rcx = t82;

    // 0x14152c805: sub rcx, rdx
    rcx = t83;

    // 0x14152c808: sub rcx, r11
    rcx = v4680;

    // 0x14152c815: add rcx, rsi
    rcx = t84;

    // 0x14152c818: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3333;

    // 0x14152c81f: add rdx, rax
    rdx = t85;

    // 0x14152c822: add rdx, r11
    rdx = v4716;

    // 0x14152c825: mov r13, qword ptr [rbp - 0x28]
    r13 = v4177;

    // 0x14152c82d: add rdx, rcx
    rdx = v4724;

    // 0x14152c83e: mov r11, qword ptr [rbp - 0x20]
    r11 = v2794;

    // 0x14152c873: mov r15, qword ptr [rbp - 0x60]
    r15 = v3927;

    // 0x14152c877: mov rdx, r15
    rdx = v4813;

    // 0x14152c87a: imul rdx, rdi
    rdx = t86;

    // 0x14152c882: sub rdi, rdx
    rdi = t87;

    // 0x14152c885: add rdi, rcx
    rdi = v4825;

    // 0x14152c88c: sub r12, rdx
    r12 = t88;

    // 0x14152c88f: sub r12, r10
    r12 = t89;

    // 0x14152c892: sub r12, rdi
    r12 = v4853;

    // 0x14152c895: add r12, rax
    r12 = t90;

    // 0x14152c89c: add r10, rdx
    r10 = t91;

    // 0x14152c89f: add r10, rdi
    r10 = v4885;

    // 0x14152c8a6: add r10, r12
    r10 = v4893;

    // 0x14152c8b7: mov r12, r11
    r12 = v4759;

    // 0x14152c8ee: mov r13, r14
    r13 = v4664;

    // 0x14152c8f1: add rcx, rdx
    rcx = v4972;

    // 0x14152c905: mov r10, qword ptr [rbp - 0x88]
    r10 = v3413;

    // 0x14152c90c: mov rsi, r10
    rsi = v5007;

    // 0x14152c90f: xor rsi, rax
    rsi = v5005;

    // 0x14152c916: mov rcx, rsi
    rcx = v5018;

    // 0x14152c91d: mov rdx, rsi
    rdx = v5018;

    // 0x14152c931: mov r8, r10
    r8 = v5007;

    // 0x14152c934: mov r14, r10
    r14 = v5007;

    // 0x14152c937: xor r8, rdi
    r8 = v5047;

    // 0x14152c93e: mov rcx, r8
    rcx = v5060;

    // 0x14152c945: mov r10, r8
    r10 = v5060;

    // 0x14152c977: mov rdi, r14
    rdi = v5051;

    // 0x14152c97a: xor rdi, rax
    rdi = v5128;

    // 0x14152c981: mov rcx, rdi
    rcx = v5139;

    // 0x14152c988: mov r8, rdi
    r8 = v5139;

    // 0x14152c9b3: mov r8, r14
    r8 = v5051;

    // 0x14152c9b6: xor r8, rax
    r8 = v5195;

    // 0x14152c9bd: mov rcx, r8
    rcx = v5206;

    // 0x14152c9c4: mov r10, r8
    r10 = v5206;

    // 0x14152c9f7: mov r8, r14
    r8 = v5051;

    // 0x14152c9fa: xor r8, rdi
    r8 = v5278;

    // 0x14152ca01: mov rcx, r8
    rcx = v5289;

    // 0x14152ca08: mov r10, r8
    r10 = v5289;

    // 0x14152ca48: sub r11, rsi
    r11 = v5372;

    // 0x14152ca4b: imul r11, r15
    r11 = t92;

    // 0x14152ca4f: add r11, rsi
    r11 = v5382;

    // 0x14152ca5c: mov rdx, r9
    rdx = v4236;

    // 0x14152ca5f: xor rdx, rax
    rdx = v5394;

    // 0x14152ca66: mov rcx, rdx
    rcx = v5405;

    // 0x14152ca6d: mov rsi, rdx
    rsi = v5405;

    // 0x14152ca91: sub rcx, r11
    rcx = t93;

    // 0x14152ca9f: sub rsi, r11
    rsi = t94;

    // 0x14152caa2: sub rsi, rcx
    rsi = v5488;

    // 0x14152caa5: mov r8, rcx
    r8 = v5484;

    // 0x14152cab2: add rax, rsi
    rax = t95;

    // 0x14152cab5: mov r14, rax
    r14 = v5508;

    // 0x14152cac2: mov rdi, r9
    rdi = v4236;

    // 0x14152cac5: xor rdi, rsi
    rdi = v5518;

    // 0x14152cacc: mov rcx, rdi
    rcx = v5529;

    // 0x14152cad3: mov rax, rdi
    rax = v5529;

    // 0x14152cae7: mov rbx, r9
    rbx = v4236;

    // 0x14152caea: xor rbx, r10
    rbx = v5558;

    // 0x14152caf1: mov rcx, rbx
    rcx = v5569;

    // 0x14152caf8: mov rdx, rbx
    rdx = v5569;

    // 0x14152cb2a: mov rdi, r9
    rdi = v4236;

    // 0x14152cb2d: xor rdi, rax
    rdi = v5636;

    // 0x14152cb34: mov rcx, rdi
    rcx = v5647;

    // 0x14152cb3b: mov r10, rdi
    r10 = v5647;

    // 0x14152cb5c: mov r15, qword ptr [rbp - 0x10]
    r15 = v4626;

    // 0x14152cb6b: mov r15, r14
    r15 = v5723;

    // 0x14152cb7e: mov rdi, r9
    rdi = v4236;

    // 0x14152cb81: xor rdi, rsi
    rdi = v5738;

    // 0x14152cb88: mov rcx, rdi
    rcx = v5749;

    // 0x14152cb8f: mov r10, rdi
    r10 = v5749;

    // 0x14152cbc4: xor r9, rsi
    r9 = v5822;

    // 0x14152cbcb: mov rcx, r9
    rcx = v5831;

    // 0x14152cbd2: mov rdi, r9
    rdi = v5831;

    // 0x14152cbf3: mov rax, rdi
    rax = v5880;

    // 0x14152cbf6: sub rax, r11
    rax = t96;

    // 0x14152cbf9: mov rdi, r8
    rdi = v5504;

    // 0x14152cc03: sub rax, r8
    rax = v5900;

    // 0x14152cc06: sub rax, r15
    rax = v5921;

    // 0x14152cc09: mov r13, r15
    r13 = v5727;

    // 0x14152cc1d: mov r15, qword ptr [rbp - 0x40]
    r15 = v3307;

    // 0x14152cc21: mov r9, r15
    r9 = v5952;

    // 0x14152cc2b: mov rcx, r9
    rcx = v5963;

    // 0x14152cc32: mov rdx, r9
    rdx = v5963;

    // 0x14152cc46: add r8, rax
    r8 = t97;

    // 0x14152cc5a: mov r9, r15
    r9 = v5952;

    // 0x14152cc64: mov rcx, r9
    rcx = v6024;

    // 0x14152cc6b: mov rax, r9
    rax = v6024;

    // 0x14152cc89: mov r9, r15
    r9 = v5952;

    // 0x14152cc93: mov rcx, r9
    rcx = v6082;

    // 0x14152cc9a: mov rbx, r9
    rbx = v6082;

    // 0x14152ccd5: mov rsi, r15
    rsi = v5952;

    // 0x14152ccdf: mov rcx, rsi
    rcx = v6165;

    // 0x14152cce6: mov r9, rsi
    r9 = v6165;

    // 0x14152cd0b: mov r9, qword ptr [rbp - 0x28]
    r9 = v4177;

    // 0x14152cd19: add rsi, r11
    rsi = v5386;

    // 0x14152cd1c: add rsi, r8
    rsi = v6238;

    // 0x14152cd29: sub rdi, rsi
    rdi = t98;

    // 0x14152cd45: mov r9, rcx
    r9 = v6292;

    // 0x14152cd59: or rcx, r9
    rcx = v6314;

    // 0x14152cd66: imul r10, rcx
    r10 = v6328;

    // 0x14152cd81: mov r12, r15
    r12 = v5952;

    // 0x14152cd8b: mov rcx, r12
    rcx = v6355;

    // 0x14152cd92: mov r13, r12
    r13 = v6355;

    // 0x14152cd9c: imul rax, r15
    rax = v5952;

    // 0x14152cdae: sub r13, r11
    r13 = t99;

    // 0x14152cdb1: sub r13, qword ptr [rbp - 0x98]
    r13 = v6417;

    // 0x14152cdb8: sub r13, qword ptr [rbp - 0xa0]
    r13 = v6425;

    // 0x14152cdbf: sub r13, r8
    r13 = v6433;

    // 0x14152cdc2: sub r13, rdi
    r13 = v6441;

    // 0x14152cdcf: add rcx, r13
    rcx = t100;

    // 0x14152cdd2: add rsi, qword ptr [rbp - 0x90]
    rsi = t101;

    // 0x14152cdd9: add rsi, rdi
    rsi = v6467;

    // 0x14152cde6: add rax, rsi
    rax = t102;

    // 0x14152cde9: mov r11, r9
    r11 = v6299;

    // 0x14152cdf4: add rax, rcx
    rax = v6485;

    // 0x14152ce01: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4107;

    // 0x14152ce08: mov rax, r9
    rax = v6544;

    // 0x14152ce10: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3281;

    // 0x14152ce14: sub rdx, rax
    rdx = v6557;

    // 0x14152ce17: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3927;

    // 0x14152ce1b: mov rcx, rdi
    rcx = v6567;

    // 0x14152ce1e: mov r8, qword ptr [rbp - 0x30]
    r8 = v5471;

    // 0x14152ce22: or rcx, r8
    rcx = v6569;

    // 0x14152ce29: imul rcx, rdx
    rcx = t103;

    // 0x14152ce2d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3385;

    // 0x14152ce31: sub rsi, rax
    rsi = v6595;

    // 0x14152ce34: add rax, rcx
    rax = v6591;

    // 0x14152ce37: sub rsi, rcx
    rsi = t104;

    // 0x14152ce3a: sub rdx, rcx
    rdx = t105;

    // 0x14152ce3d: mov r10, qword ptr [rbp - 0x10]
    r10 = v5705;

    // 0x14152ce45: add rax, rsi
    rax = v6605;

    // 0x14152ce48: sub rdx, rsi
    rdx = v6621;

    // 0x14152ce4b: mov rsi, r11
    rsi = v6493;

    // 0x14152ce4e: or rsi, qword ptr [rbp - 0x18]
    rsi = v6264;

    // 0x14152ce52: mov rcx, rsi
    rcx = v6653;

    // 0x14152ce5c: or rcx, r14
    rcx = v5862;

    // 0x14152ce63: mov r11, rcx
    r11 = v6673;

    // 0x14152ce6a: add rdx, rax
    rdx = v6635;

    // 0x14152ce71: mov rax, qword ptr [rbp - 0x80]
    rax = v3294;

    // 0x14152ce75: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3359;

    // 0x14152ce7c: sub rax, rcx
    rax = t106;

    // 0x14152ce7f: or rsi, r8
    rsi = v6571;

    // 0x14152ce82: or rsi, rdi
    rsi = v6567;

    // 0x14152ce85: or rsi, r10
    rsi = v6735;

    // 0x14152ce88: or rsi, r14
    rsi = v6742;

    // 0x14152ce8b: imul rax, rsi
    rax = t107;

    // 0x14152ce8f: add rax, rcx
    rax = t108;

    // 0x14152ce96: mov rax, qword ptr [rbp - 0xf8]
    rax = v3320;

    // 0x14152ce9d: mov r15, rax
    r15 = v6779;

    // 0x14152cea0: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3975;

    // 0x14152cea7: sub r15, rcx
    r15 = v6781;

    // 0x14152ceaa: imul r15, rsi
    r15 = t109;

    // 0x14152ceae: add r15, rcx
    r15 = v6793;

    // 0x14152ceb1: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3413;

    // 0x14152ceb8: sub rax, rdi
    rax = v6779;

    // 0x14152cebb: mov rcx, rax
    rcx = v6807;

    // 0x14152cebe: mov rax, r10
    rax = v6629;

    // 0x14152cec1: or rax, r8
    rax = v6571;

    // 0x14152cec8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3448;

    // 0x14152cecc: sub rdx, rdi
    rdx = v6830;

    // 0x14152cecf: sub rdx, rax
    rdx = v6832;

    // 0x14152ced6: add rdx, rax
    rdx = v6826;

    // 0x14152ced9: add rdx, rdi
    rdx = v6805;

    // 0x14152cee3: mov r10, qword ptr [rbp - 0x108]
    r10 = v3372;

    // 0x14152ceea: or eax, r10d
    rax = t110;

    // 0x14152ceed: lea ecx, [r9 + r10]
    rcx = t111;

    // 0x14152cef1: mov edx, ecx
    rdx = t111;

    // 0x14152cf00: and edx, eax
    rdx = t112;

    // 0x14152cf09: mov r11, r10
    r11 = v6881;

    // 0x14152cf0c: shr r11, 0x16
    r11 = t113;

    // 0x14152cf10: mov rbx, r9
    rbx = v6544;

    // 0x14152cf1d: lea eax, [rbx + r11]
    rax = t114;

    // 0x14152cf21: or ebx, r11d
    rbx = t115;

    // 0x14152cf2a: seta r12b
    r12 = t116;

    // 0x14152cf33: seta r14b
    r14 = t117;

    // 0x14152cf37: add eax, r12d
    rax = t118;

    // 0x14152cf3a: mov edx, eax
    rdx = t118;

    // 0x14152cf3c: and edx, edi
    rdx = t119;

    // 0x14152cf3e: sub eax, ebx
    rax = t120;

    // 0x14152cf40: sub eax, r14d
    rax = t121;

    // 0x14152cf43: and edi, eax
    rdi = t122;

    // 0x14152cf45: shl rax, 0x16
    rax = t123;

    // 0x14152cf49: or rcx, rax
    rcx = v7049;

    // 0x14152cf4c: shr r10, 0x2c
    r10 = t124;

    // 0x14152cf57: or r8d, r10d
    r8 = t125;

    // 0x14152cf5f: seta al
    rax = t126;

    // 0x14152cf62: add r11d, r12d
    r11 = t127;

    // 0x14152cf6f: sete r13b
    r13 = t128;

    // 0x14152cf73: and r13d, r12d
    r13 = t129;

    // 0x14152cf76: or r13d, eax
    r13 = t130;

    // 0x14152cf87: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4738;

    // 0x14152cf8b: mov r11, qword ptr [rdx + rdi]
    r11 = v3845;

    // 0x14152cf8f: seta al
    rax = t131;

    // 0x14152cf9c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4905;

    // 0x14152cfa0: mov r12, qword ptr [rbp - 0xc0]
    r12 = v4986;

    // 0x14152cfab: add ebx, r14d
    rbx = t132;

    // 0x14152cfae: neg ebx
    rbx = t133;

    // 0x14152cfb8: sete dl
    rdx = t134;

    // 0x14152cfbb: and edx, r14d
    rdx = t135;

    // 0x14152cfbe: or edx, eax
    rdx = t136;

    // 0x14152cfc0: add edx, r8d
    rdx = t137;

    // 0x14152cfc3: add r9d, r10d
    r9 = t138;

    // 0x14152cfc6: add r9d, r13d
    r9 = t139;

    // 0x14152cfc9: sub r9d, edx
    r9 = t140;

    // 0x14152cfd6: and rax, rcx
    rax = t141;

    // 0x14152cfd9: shl r9, 0x2c
    r9 = t142;

    // 0x14152cfdd: or rax, r9
    rax = t143;

    // 0x14152cfe0: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3346;

    // 0x14152cfe7: sub rcx, rax
    rcx = t144;

    // 0x14152cfea: imul rcx, rsi
    rcx = t145;

    // 0x14152cfee: add rcx, rax
    rcx = t146;

    // 0x14152cff1: mov rax, rcx
    rax = v7308;

    // 0x14152cff4: imul rsi, qword ptr [rbp - 0x128]
    rsi = t147;

    // 0x14152cffc: add rsi, qword ptr [rbp - 0x100]
    rsi = t148;

    // 0x14152d003: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4604;

    // 0x14152d011: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3398;

    // 0x14152d018: sub rcx, r11
    rcx = v7339;

    // 0x14152d022: mov r12, qword ptr [rbp - 0x120]
    r12 = v2851;

    // 0x14152d029: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6510;

    // 0x14152d031: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6697;

    // 0x14152d03a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6760;

    // 0x14152d043: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6384;

    // 0x14152d051: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6860;

    // 0x14152d06d: setne al
    rax = t149;

    // 0x14152d070: or al, byte ptr [rbp - 1]
    rax = t149;

    // 0x14152d076: and eax, dword ptr [rbp - 0x48]
    rax = t150;

    // 0x14152d079: or rax, qword ptr [rbp - 0x58]
    rax = v7468;

    // 0x14152d07d: imul rax, rcx
    rax = t151;

    // 0x14152d081: add rax, r11
    rax = v7482;

    // 0x14152d096: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5471;

    // 0x14152d0a8: add rcx, rax
    rcx = v7513;

    // 0x14152d0b2: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5862;

    // 0x14152d0bd: sub rax, rcx
    rax = v7509;

    // 0x14152d0ca: add rdx, rax
    rdx = v7545;

    // 0x14152d0db: add rax, qword ptr [rbp - 0x90]
    rax = v3268;

    // 0x14152d0e2: add rax, rcx
    rax = v7561;

    // 0x14152d0f2: mov r10, qword ptr [rbp - 0x18]
    r10 = v6264;

    // 0x14152d0fa: add rcx, rdx
    rcx = v7579;

    // 0x14152d10f: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5350;

    // 0x14152d132: add rcx, rdx
    rcx = v7626;

    // 0x14152d135: imul rcx, qword ptr [rbp - 0x60]
    rcx = t152;

    // 0x14152d13a: sub rdx, rcx
    rdx = t153;

    // 0x14152d147: add rsi, rdx
    rsi = t154;

    // 0x14152d14e: sub rdx, rsi
    rdx = v7640;

    // 0x14152d15b: add rdi, rdx
    rdi = t155;

    // 0x14152d163: sub rdx, rdi
    rdx = v7662;

    // 0x14152d170: add r8, rdx
    r8 = t156;

    // 0x14152d177: sub rdx, r8
    rdx = v7684;

    // 0x14152d184: add r9, rdx
    r9 = t157;

    // 0x14152d18b: sub rdx, r9
    rdx = v7706;

    // 0x14152d198: add r10, rdx
    r10 = t158;

    // 0x14152d1a0: add rax, qword ptr [rbp - 0x68]
    rax = v3333;

    // 0x14152d1a4: add rax, rcx
    rax = t159;

    // 0x14152d1a7: add rax, rsi
    rax = v7758;

    // 0x14152d1aa: add rax, rdi
    rax = v7766;

    // 0x14152d1ad: add rax, r8
    rax = v7774;

    // 0x14152d1b0: add rax, r9
    rax = v7782;

    // 0x14152d1b3: add rax, r10
    rax = v7790;

    // 0x14152d1b6: add rax, rbx
    rax = t160;

    // 0x14152d1c3: add rcx, rax
    rcx = t161;

    // 0x14152d1cd: pop rbp
    rbp = v2057;

    // 0x141404bdc: mov rbp, rsp
    rbp = v7837;

    // 0x141404be6: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141404c22: add rax, rdx
    rax = v7890;

    // 0x141404c4c: mov rsi, rax
    rsi = v7900;

    // 0x141404c53: mov rcx, rax
    rcx = v7900;

    // 0x141404c95: mov r8, rax
    r8 = v7900;

    // 0x141404c9c: mov r15, qword ptr [r12 + 0x198]
    r15 = v7593;

    // 0x141404d35: mov r9, r12
    r9 = v7356;

    // 0x141404d3f: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141404d82: mov rcx, r11
    rcx = v8359;

    // 0x141404d88: mov rsi, rcx
    rsi = v8372;

    // 0x141404da4: imul rdi, rsi
    rdi = v8392;

    // 0x141404dbb: mov rbx, qword ptr [r9 + 0xc0]
    rbx = v2390;

    // 0x141404dc5: mov r9, r11
    r9 = v8359;

    // 0x141404dd8: mov r9, rbx
    r9 = v8440;

    // 0x141404de5: mov r10, rax
    r10 = v8322;

    // 0x141404dee: imul r11, rsi
    r11 = v8501;

    // 0x141404df2: imul rdi, rsi
    rdi = v8462;

    // 0x141404e26: imul rsi, r12
    rsi = v8544;

    // 0x141404e3a: imul r9, r13
    r9 = v8583;

    // 0x141404e55: mov r14, r8
    r14 = v8620;

    // 0x141404e86: imul r10, r12
    r10 = v8663;

    // 0x141404eae: imul r8, r13
    r8 = v8713;

    // 0x141404ed3: add r10, rsi
    r10 = v8770;

    // 0x141404f0b: imul rsi, r12
    rsi = v8840;

    // 0x141404f42: mov r14, rsi
    r14 = v8905;

    // 0x141404f45: imul rax, r13
    rax = v8879;

    // 0x141404f49: mov r15, qword ptr [rbp - 0x98]
    r15 = v7356;

    // 0x141404f50: mov rcx, qword ptr [r15 + 0x88]
    rcx = v7421;

    // 0x141404f61: mov r10, rcx
    r10 = v8921;

    // 0x141404f64: mov rbx, rcx
    rbx = v8921;

    // 0x141404f67: xor r10, r8
    r10 = v8923;

    // 0x141404f6e: mov rcx, r10
    rcx = v8936;

    // 0x141404f75: mov rsi, r10
    rsi = v8936;

    // 0x141404f9a: mov r8, rbx
    r8 = v8927;

    // 0x141404f9d: xor r8, rax
    r8 = v8995;

    // 0x141404fa4: mov rcx, r8
    rcx = v9006;

    // 0x141404fab: mov r10, r8
    r10 = v9006;

    // 0x141404fd6: mov r14, rbx
    r14 = v8927;

    // 0x141404fd9: xor r14, r10
    r14 = v9063;

    // 0x141404fe0: mov rcx, r14
    rcx = v9074;

    // 0x141404fe7: mov r8, r14
    r8 = v9074;

    // 0x141405005: mov r14, rbx
    r14 = v8927;

    // 0x141405008: xor r14, r10
    r14 = v9121;

    // 0x14140500f: mov rcx, r14
    rcx = v9132;

    // 0x141405016: mov r12, r14
    r12 = v9132;

    // 0x14140506f: mov r10, rbx
    r10 = v8927;

    // 0x141405072: xor r10, r8
    r10 = v9246;

    // 0x141405079: mov rcx, r10
    rcx = v9257;

    // 0x141405080: mov r14, r10
    r14 = v9257;

    // 0x1414050a1: mov rcx, r15
    rcx = v8919;

    // 0x1414050a4: mov rsi, qword ptr [r15]
    rsi = v7358;

    // 0x1414050ae: mov rsi, qword ptr [r15 + 8]
    rsi = v7371;

    // 0x1414050b6: mov rsi, qword ptr [r15 + 0x30]
    rsi = v7384;

    // 0x1414050be: mov rsi, qword ptr [r15 + 0x48]
    rsi = v7397;

    // 0x1414050c6: mov rsi, qword ptr [r15 + 0x50]
    rsi = v6797;

    // 0x1414050d1: mov rsi, qword ptr [r15 + 0xe8]
    rsi = v7316;

    // 0x1414050dc: mov rsi, qword ptr [r15 + 0xf8]
    rsi = v2053;

    // 0x1414050ea: mov rsi, qword ptr [r15 + 0x100]
    rsi = v7322;

    // 0x1414050f5: mov r15, qword ptr [r15 + 0x158]
    r15 = v2059;

    // 0x1414050fc: mov rsi, qword ptr [rcx + 0x170]
    rsi = v7486;

    // 0x14140510a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8272;

    // 0x14140514e: mov r10, rcx
    r10 = v9484;

    // 0x141405162: mov r8, rbx
    r8 = v8927;

    // 0x141405165: xor r8, rsi
    r8 = v9504;

    // 0x14140516c: mov rcx, r8
    rcx = v9515;

    // 0x141405173: mov rdx, r8
    rdx = v9515;

    // 0x141405187: mov r12, rbx
    r12 = v8927;

    // 0x14140518a: xor r12, r11
    r12 = v9544;

    // 0x141405191: mov rcx, r12
    rcx = v9555;

    // 0x141405198: mov rdi, r12
    rdi = v9555;

    // 0x1414051c0: mov r14, rcx
    r14 = v9615;

    // 0x1414051d1: mov rsi, rbx
    rsi = v8927;

    // 0x1414051d4: xor rsi, rdx
    rsi = v9635;

    // 0x1414051db: mov rcx, rsi
    rcx = v9646;

    // 0x1414051e2: mov r8, rsi
    r8 = v9646;

    // 0x141405203: mov r12, rcx
    r12 = v9695;

    // 0x141405217: mov rsi, rbx
    rsi = v8927;

    // 0x141405221: xor rsi, rdx
    rsi = v9715;

    // 0x141405228: mov rcx, rsi
    rcx = v9737;

    // 0x14140522f: mov r8, rsi
    r8 = v9737;

    // 0x141405250: mov r8, rcx
    r8 = v9786;

    // 0x14140525e: mov r11, qword ptr [rbp - 0x70]
    r11 = v8091;

    // 0x141405265: mov r13, qword ptr [rbp - 0x20]
    r13 = v8341;

    // 0x14140527d: sub rdx, rax
    rdx = v9834;

    // 0x141405280: imul rdx, rcx
    rdx = v9836;

    // 0x141405284: mov rcx, r12
    rcx = v9702;

    // 0x141405293: mov r10, rsi
    r10 = v9871;

    // 0x1414052a0: mov r8, rbx
    r8 = v8927;

    // 0x1414052a3: xor r8, rsi
    r8 = v9875;

    // 0x1414052aa: mov rcx, r8
    rcx = v9886;

    // 0x1414052b1: mov r12, r8
    r12 = v9886;

    // 0x1414052bb: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9199;

    // 0x1414052d4: add rdx, rax
    rdx = v9844;

    // 0x1414052eb: add rdi, rdx
    rdi = v9955;

    // 0x1414052f8: mov r10, rcx
    r10 = v9917;

    // 0x1414052fb: mov rsi, rcx
    rsi = v9917;

    // 0x1414052fe: xor rsi, rdx
    rsi = v9993;

    // 0x141405305: mov rcx, rsi
    rcx = v10006;

    // 0x14140530c: mov rax, rsi
    rax = v10006;

    // 0x141405323: mov r9, r10
    r9 = v9995;

    // 0x141405326: xor r9, r8
    r9 = v10042;

    // 0x14140532d: mov rcx, r9
    rcx = v10053;

    // 0x141405334: mov rsi, r9
    rsi = v10053;

    // 0x141405356: mov r8, r10
    r8 = v9995;

    // 0x141405359: xor r8, rdx
    r8 = v10104;

    // 0x141405360: mov rcx, r8
    rcx = v10115;

    // 0x141405367: mov r9, r8
    r9 = v10115;

    // 0x141405398: mov r12, r11
    r12 = v9810;

    // 0x14140539b: mov r8, qword ptr [rbp - 0x10]
    r8 = v8307;

    // 0x1414053b9: imul r11, rsi
    r11 = v10195;

    // 0x1414053d0: mov r9, r10
    r9 = v9995;

    // 0x1414053d3: mov r8, r10
    r8 = v9995;

    // 0x1414053da: xor r9, rsi
    r9 = v10236;

    // 0x1414053e1: mov rcx, r9
    rcx = v10260;

    // 0x1414053e8: mov rbx, r9
    rbx = v10260;

    // 0x14140540f: mov r10, rsi
    r10 = v10324;

    // 0x14140541c: mov r9, r8
    r9 = v10240;

    // 0x14140541f: xor r9, rsi
    r9 = v10328;

    // 0x141405426: mov rcx, r9
    rcx = v10339;

    // 0x14140542d: mov rbx, r9
    rbx = v10339;

    // 0x141405452: mov rax, rbx
    rax = v10399;

    // 0x141405465: mov r9, r15
    r9 = v9420;

    // 0x141405468: xor r9, rdx
    r9 = t162;

    // 0x14140546b: imul r9, rdx
    r9 = t163;

    // 0x14140546f: mov rcx, r9
    rcx = v10446;

    // 0x141405472: shr rcx, 0x3c
    rcx = t164;

    // 0x141405476: mov r13, r9
    r13 = v10446;

    // 0x141405479: shr r13, 0x20
    r13 = t165;

    // 0x14140547d: shr r13, cl
    r13 = t166;

    // 0x14140548d: xor r13, r9
    r13 = t167;

    // 0x141405490: imul r13, rdx
    r13 = t168;

    // 0x14140549e: mov rdx, r15
    rdx = v9420;

    // 0x1414054a1: xor rdx, rax
    rdx = t169;

    // 0x1414054a4: imul rdx, rax
    rdx = t170;

    // 0x1414054a8: mov rcx, rdx
    rcx = v10507;

    // 0x1414054ab: shr rcx, 0x3c
    rcx = t171;

    // 0x1414054af: mov rbx, rdx
    rbx = v10507;

    // 0x1414054b2: shr rbx, 0x20
    rbx = t172;

    // 0x1414054b6: shr rbx, cl
    rbx = t173;

    // 0x1414054b9: xor rbx, rdx
    rbx = t174;

    // 0x1414054bc: imul rbx, rax
    rbx = t175;

    // 0x1414054c0: xor rbx, r13
    rbx = t176;

    // 0x1414054cd: xor r9, rbx
    r9 = t177;

    // 0x1414054da: mov rdx, r15
    rdx = v9420;

    // 0x1414054dd: xor rdx, rax
    rdx = t178;

    // 0x1414054e0: imul rdx, rax
    rdx = t179;

    // 0x1414054e4: mov rcx, rdx
    rcx = v10574;

    // 0x1414054e7: shr rcx, 0x3c
    rcx = t180;

    // 0x1414054eb: mov rbx, rdx
    rbx = v10574;

    // 0x1414054ee: shr rbx, 0x20
    rbx = t181;

    // 0x1414054f2: shr rbx, cl
    rbx = t182;

    // 0x1414054f5: xor rbx, rdx
    rbx = t183;

    // 0x1414054f8: imul rbx, rax
    rbx = t184;

    // 0x1414054fc: xor rbx, r13
    rbx = t185;

    // 0x141405509: xor rcx, rbx
    rcx = t186;

    // 0x141405513: mov r8, qword ptr [rbp - 8]
    r8 = v8620;

    // 0x14140551a: lea rax, [r11 + rsi]
    rax = v10216;

    // 0x14140553a: or rcx, r9
    rcx = t187;

    // 0x14140553d: sete bl
    rbx = t188;

    // 0x14140554a: mov r14, r15
    r14 = v9420;

    // 0x14140554d: xor r14, r9
    r14 = t189;

    // 0x141405550: imul r14, r9
    r14 = t190;

    // 0x141405554: mov rcx, r14
    rcx = v10702;

    // 0x141405557: shr rcx, 0x3c
    rcx = t191;

    // 0x14140555b: mov r10, r14
    r10 = v10702;

    // 0x14140555e: shr r10, 0x20
    r10 = t192;

    // 0x141405562: shr r10, cl
    r10 = t193;

    // 0x141405568: xor r10, r14
    r10 = t194;

    // 0x14140556b: imul r10, r9
    r10 = t195;

    // 0x14140556f: xor r10, r13
    r10 = t196;

    // 0x141405582: sete r8b
    r8 = t197;

    // 0x141405590: mov r10, r15
    r10 = v9420;

    // 0x141405593: xor r10, r9
    r10 = t198;

    // 0x141405596: imul r10, r9
    r10 = t199;

    // 0x14140559a: mov rcx, r10
    rcx = v10786;

    // 0x14140559d: shr rcx, 0x3c
    rcx = t200;

    // 0x1414055a1: mov r14, r10
    r14 = v10786;

    // 0x1414055a4: shr r14, 0x20
    r14 = t201;

    // 0x1414055a8: shr r14, cl
    r14 = t202;

    // 0x1414055b1: xor r14, r10
    r14 = t203;

    // 0x1414055b4: imul r14, r9
    r14 = t204;

    // 0x1414055b8: xor r14, r13
    r14 = t205;

    // 0x1414055bb: sub r14, rdi
    r14 = t206;

    // 0x1414055be: sub r14, r11
    r14 = t207;

    // 0x1414055c1: sub r14, rsi
    r14 = v10850;

    // 0x1414055c4: sub r14, rdx
    r14 = v10858;

    // 0x1414055d1: add rcx, r14
    rcx = t208;

    // 0x1414055d4: add rax, qword ptr [rbp - 0xa0]
    rax = t209;

    // 0x1414055db: add rax, rdx
    rax = v10884;

    // 0x1414055e8: add rdx, rax
    rdx = t210;

    // 0x1414055ef: add rdx, rcx
    rdx = v10902;

    // 0x14140560b: mov r14, r12
    r14 = v10182;

    // 0x141405614: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v9467;

    // 0x14140561b: mov rax, rbx
    rax = v10969;

    // 0x141405621: mov r10, qword ptr [rbp - 0xd8]
    r10 = v9368;

    // 0x141405628: and edx, r10d
    rdx = t211;

    // 0x14140562b: sub rax, rdx
    rax = t212;

    // 0x14140562e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9919;

    // 0x141405632: or rcx, qword ptr [rbp - 0x90]
    rcx = v9816;

    // 0x141405639: imul rax, rcx
    rax = v10990;

    // 0x14140563d: mov r11, rcx
    r11 = v11000;

    // 0x141405640: add rax, rdx
    rax = t213;

    // 0x141405643: mov r12, qword ptr [rbp - 0x10]
    r12 = v10370;

    // 0x141405647: mov rdx, r12
    rdx = v11021;

    // 0x14140564a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v10203;

    // 0x141405651: or rdx, rdi
    rdx = v11025;

    // 0x141405658: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9995;

    // 0x14140565c: sub rcx, rax
    rcx = t214;

    // 0x14140565f: imul rcx, rdx
    rcx = v11047;

    // 0x14140566d: mov rsi, qword ptr [rbp - 0x40]
    rsi = v9329;

    // 0x141405671: imul rdx, rsi
    rdx = t215;

    // 0x141405675: sub rdx, rax
    rdx = t216;

    // 0x141405678: sub rsi, rax
    rsi = t217;

    // 0x14140567b: add rax, rcx
    rax = t218;

    // 0x14140567e: sub rdx, rcx
    rdx = t219;

    // 0x141405681: sub rsi, rcx
    rsi = t220;

    // 0x141405684: mov r9, qword ptr [rbp - 0x80]
    r9 = v10665;

    // 0x14140568c: add rax, rdx
    rax = v11083;

    // 0x14140568f: sub rsi, rdx
    rsi = v11099;

    // 0x14140569d: add rsi, rax
    rsi = v11113;

    // 0x1414056a7: mov r13, r14
    r13 = v10952;

    // 0x1414056b0: mov rax, r10
    rax = v10980;

    // 0x1414056b3: shr rax, cl
    rax = t221;

    // 0x1414056b6: sub r15, rax
    r15 = t222;

    // 0x1414056b9: imul r15, r11
    r15 = v11191;

    // 0x1414056bd: mov r14, r11
    r14 = v11011;

    // 0x1414056c4: or r8, r9
    r8 = v11107;

    // 0x1414056ce: mov r11, r8
    r11 = v11216;

    // 0x1414056d1: or r11, rdi
    r11 = v11025;

    // 0x1414056d4: mov rcx, r11
    rcx = v11236;

    // 0x1414056d7: or rcx, r12
    rcx = v11243;

    // 0x1414056da: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9342;

    // 0x1414056de: sub rdx, rax
    rdx = t223;

    // 0x1414056e1: sub rdx, r15
    rdx = t224;

    // 0x1414056e4: add r15, rax
    r15 = t225;

    // 0x1414056e7: imul rdx, rcx
    rdx = v11262;

    // 0x1414056eb: add rdx, r15
    rdx = t226;

    // 0x1414056f2: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v9786;

    // 0x141405705: mov r8, qword ptr [rbp - 0x50]
    r8 = v9355;

    // 0x141405709: mov r9, qword ptr [rbp - 0xe0]
    r9 = v9452;

    // 0x141405710: sub r8, r9
    r8 = v11314;

    // 0x14140572c: or rdx, rcx
    rdx = v11245;

    // 0x141405733: mov rcx, r8
    rcx = v11318;

    // 0x141405736: imul rcx, rdx
    rcx = v11378;

    // 0x14140573a: add rcx, r9
    rcx = v11380;

    // 0x141405741: mov rcx, r10
    rcx = v10980;

    // 0x141405744: sub rcx, rax
    rcx = t227;

    // 0x14140574a: or r11, r12
    r11 = v11413;

    // 0x14140574d: imul r11, rcx
    r11 = v11405;

    // 0x141405751: add r11, rax
    r11 = t228;

    // 0x14140575a: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v9394;

    // 0x141405761: or ecx, edi
    rcx = t229;

    // 0x141405763: lea eax, [rbx + rdi]
    rax = t230;

    // 0x141405766: mov r10d, eax
    r10 = t230;

    // 0x14140576b: mov ecx, edi
    rcx = t231;

    // 0x141405772: and ecx, edx
    rcx = t232;

    // 0x141405774: and r10d, edx
    r10 = t233;

    // 0x14140577f: mov r11, rbx
    r11 = v10969;

    // 0x141405786: mov rdx, rdi
    rdx = v11452;

    // 0x141405789: shr rdx, 0x18
    rdx = t234;

    // 0x14140578d: mov esi, edx
    rsi = t235;

    // 0x14140578f: and esi, r9d
    rsi = t236;

    // 0x141405792: lea r14d, [r11 + rdx]
    r14 = t237;

    // 0x141405796: or edx, r11d
    rdx = t238;

    // 0x1414057a9: seta r8b
    r8 = t239;

    // 0x1414057ad: add r14d, r13d
    r14 = t237;

    // 0x1414057b0: mov r10d, r14d
    r10 = t237;

    // 0x1414057b3: and r10d, r9d
    r10 = t240;

    // 0x1414057b9: sub r14d, r8d
    r14 = t241;

    // 0x1414057bc: and r9d, r14d
    r9 = t242;

    // 0x1414057bf: shl r14, 0x18
    r14 = t243;

    // 0x1414057c3: or rax, r14
    rax = v11622;

    // 0x1414057ca: shr rdi, 0x30
    rdi = t244;

    // 0x1414057d0: or ecx, edi
    rcx = t245;

    // 0x1414057e6: mov r15, qword ptr [rbp - 0x110]
    r15 = v8782;

    // 0x1414057ed: mov r12, qword ptr [rbp - 0x108]
    r12 = v8965;

    // 0x141405814: seta r11b
    r11 = t246;

    // 0x141405818: add edx, r8d
    rdx = t247;

    // 0x14140581b: neg edx
    rdx = t248;

    // 0x141405826: sete r10b
    r10 = t249;

    // 0x14140582a: and r10d, r8d
    r10 = t250;

    // 0x14140582d: or r10d, r11d
    r10 = t251;

    // 0x141405830: add r10d, ecx
    r10 = t252;

    // 0x141405833: imul r10d, dword ptr [rbp - 0x64]
    r10 = t253;

    // 0x141405838: add ebx, edi
    rbx = t254;

    // 0x14140583a: add ebx, esi
    rbx = t254;

    // 0x14140583c: add ebx, r10d
    rbx = t255;

    // 0x141405849: and rax, rcx
    rax = t256;

    // 0x14140584c: shl rbx, 0x30
    rbx = t257;

    // 0x141405850: or rax, rbx
    rax = t258;

    // 0x141405853: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9381;

    // 0x141405857: sub rcx, rax
    rcx = t259;

    // 0x14140585a: mov rsi, qword ptr [rbp - 0x30]
    rsi = v11360;

    // 0x14140585e: imul rcx, rsi
    rcx = v11864;

    // 0x141405862: add rcx, rax
    rcx = t260;

    // 0x141405877: mov rcx, qword ptr [rbp - 0x128]
    rcx = v7859;

    // 0x14140587e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8272;

    // 0x141405882: sub rdx, rcx
    rdx = v11908;

    // 0x141405885: imul rdx, qword ptr [rbp - 0x78]
    rdx = v11910;

    // 0x14140588a: sub rax, rcx
    rax = v11899;

    // 0x14140589d: imul r9, qword ptr [rbp - 8]
    r9 = v11940;

    // 0x1414058a5: add rcx, r9
    rcx = v11952;

    // 0x1414058b3: add r9, rcx
    r9 = v11960;

    // 0x1414058b6: mov rax, qword ptr [rbp - 0x60]
    rax = v9407;

    // 0x1414058ba: mov rcx, qword ptr [rbp - 0x100]
    rcx = v9437;

    // 0x1414058c1: sub rax, rcx
    rax = v11988;

    // 0x1414058c4: imul rax, rsi
    rax = v11992;

    // 0x1414058c8: add rax, rcx
    rax = v12000;

    // 0x1414058d5: mov r15, qword ptr [rbp - 0xf0]
    r15 = v8927;

    // 0x141405905: mov rbx, r15
    rbx = v12025;

    // 0x141405912: mov r8, r15
    r8 = v12025;

    // 0x14140594c: mov r10, r15
    r10 = v12025;

    // 0x141405953: mov rdx, r15
    rdx = v12025;

    // 0x1414059ad: mov r12, qword ptr [rbp - 0x18]
    r12 = v9995;

    // 0x1414059b4: imul r12, qword ptr [rbp - 0x78]
    r12 = v12380;

    // 0x141405a13: mov r15, qword ptr [rbp - 0x28]
    r15 = v12218;

    // 0x141405a4f: mov r11, qword ptr [rbp - 0x98]
    r11 = v7356;

    // 0x141405a56: mov r14, qword ptr [rbp - 0xc8]
    r14 = v10914;

    // 0x141405a60: mov rdi, qword ptr [rbp - 0x40]
    rdi = v11144;

    // 0x141405a68: mov rdi, qword ptr [rbp - 0x48]
    rdi = v11282;

    // 0x141405a70: mov rdi, qword ptr [rbp - 0x50]
    rdi = v11384;

    // 0x141405a78: mov rdi, qword ptr [rbp - 0x38]
    rdi = v11431;

    // 0x141405a80: mov rdi, qword ptr [rbp - 0x58]
    rdi = v11878;

    // 0x141405a92: mov rdi, qword ptr [rbp - 0x60]
    rdi = v12004;

    // 0x141405ab8: sub rax, r12
    rax = v12803;

    // 0x141405abe: imul rax, qword ptr [rbp - 8]
    rax = v12833;

    // 0x141405acd: mov rsi, qword ptr [rbp - 0x120]
    rsi = v9422;

    // 0x141405ad4: imul rcx, rsi
    rcx = t261;

    // 0x141405ad8: sub rcx, r12
    rcx = v12849;

    // 0x141405adb: sub rsi, r12
    rsi = v12847;

    // 0x141405ade: lea rdx, [r12 + rax]
    rdx = v12841;

    // 0x141405ae2: sub rcx, rax
    rcx = t262;

    // 0x141405ae5: sub rsi, rax
    rsi = t263;

    // 0x141405ae8: mov r10, qword ptr [rbp - 0x80]
    r10 = v10665;

    // 0x141405af0: add rdx, rcx
    rdx = v12869;

    // 0x141405af3: sub rsi, rcx
    rsi = v12879;

    // 0x141405af6: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v10817;

    // 0x141405b01: add rsi, rdx
    rsi = v12893;

    // 0x141405b15: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v10399;

    // 0x141405b1f: add rcx, qword ptr [rbp - 0xa0]
    rcx = t264;

    // 0x141405b26: mov rdx, rcx
    rdx = v12946;

    // 0x141405b33: add rcx, rdx
    rcx = t265;

    // 0x141405b3a: add rcx, rax
    rcx = v12958;

    // 0x141405b4e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v9484;

    // 0x141405b71: add rcx, rdx
    rcx = v13003;

    // 0x141405b74: imul rcx, qword ptr [rbp - 0x90]
    rcx = v13005;

    // 0x141405b91: sub rdx, rsi
    rdx = v13017;

    // 0x141405ba1: imul rdi, qword ptr [rbp - 0x88]
    rdi = v13049;

    // 0x141405bbe: sub rdx, r8
    rdx = v13061;

    // 0x141405bd2: sub rdx, r9
    rdx = v13083;

    // 0x141405be6: add rax, qword ptr [rbp - 0x130]
    rax = v8440;

    // 0x141405bf0: add rax, rsi
    rax = v13135;

    // 0x141405bf6: add rax, r8
    rax = v13151;

    // 0x141405bf9: add rax, r9
    rax = v13159;

    // 0x141405bfc: add rax, r10
    rax = v13167;

    // 0x141405c0c: add rcx, r14
    rcx = t266;

    // 0x141405c0f: mov r12, r11
    r12 = v12667;

    // 0x141405c19: pop rbp
    rbp = v7832;

    // 0x14041045b: mov rsp, r12
    rsp = v13201;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12682;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12695;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12708;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12721;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7421;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12734;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11980;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v12758;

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
    rdx = v12915;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140146aa3: mov rsi, rdx
    rsi = v13285;

    // 0x140146aa6: mov rdi, rcx
    rdi = v13229;

    // 0x140146ab7: mov r15, rdx
    r15 = v13381;

    // 0x140146abe: mov rcx, rdx
    rcx = v13381;

    // 0x140146ac5: mov r14, r15
    r14 = v13387;

    // 0x140146adc: xor r14, rsi
    r14 = 0xa1740a92de55a956;

    // 0x140146ae9: xor r15, rsi
    r15 = 0xa1740a92de55a956;

    // 0x140146b20: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x140146b3f: xor r8, rax
    r8 = 0xaea0bb21c0d344dd;

    // 0x140146b4c: and r9, rcx
    r9 = 0x0;

    // 0x140146b4f: shr rcx, 0x30
    rcx = 0x0;

    // 0x140146b5d: imul rax, r14
    rax = 0x2ac0ecab0fc00dca;

    // 0x140146b68: sub r10, rax
    r10 = 0xf29b21948cf8a9d1;

    // 0x140146b6b: call r10
    rsp = 0x7fff001fef98;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t267;
    *(uint8_t*)0x7fff001fee4e = t268;
    *(uint8_t*)0x7fff001fee4d = t269;
    *(uint8_t*)0x7fff001fee4c = t270;
    *(uint8_t*)0x7fff001fee4b = t271;
    *(uint8_t*)0x7fff001fee4a = t272;
    *(uint8_t*)0x7fff001fee49 = t273;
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
    *(uint8_t*)0x7fff001fee77 = t274;
    *(uint8_t*)0x7fff001fee76 = t275;
    *(uint8_t*)0x7fff001fee75 = t276;
    *(uint8_t*)0x7fff001fee74 = t277;
    *(uint8_t*)0x7fff001fee73 = t278;
    *(uint8_t*)0x7fff001fee72 = t279;
    *(uint8_t*)0x7fff001fee71 = t280;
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
    *(uint8_t*)0x7fff001fee97 = t281;
    *(uint8_t*)0x7fff001fee96 = t282;
    *(uint8_t*)0x7fff001fee95 = t283;
    *(uint8_t*)0x7fff001fee94 = t284;
    *(uint8_t*)0x7fff001fee93 = t285;
    *(uint8_t*)0x7fff001fee92 = t286;
    *(uint8_t*)0x7fff001fee91 = t287;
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
    *(uint8_t*)0x7fff001feecf = t288;
    *(uint8_t*)0x7fff001feece = t289;
    *(uint8_t*)0x7fff001feecd = t290;
    *(uint8_t*)0x7fff001feecc = t291;
    *(uint8_t*)0x7fff001feecb = t292;
    *(uint8_t*)0x7fff001feeca = t293;
    *(uint8_t*)0x7fff001feec9 = t294;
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
    *(uint8_t*)0x7fff001fee27 = t295;
    *(uint8_t*)0x7fff001fee26 = t296;
    *(uint8_t*)0x7fff001fee25 = t297;
    *(uint8_t*)0x7fff001fee24 = t298;
    *(uint8_t*)0x7fff001fee23 = t299;
    *(uint8_t*)0x7fff001fee22 = t300;
    *(uint8_t*)0x7fff001fee21 = t301;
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
    *(uint8_t*)0x7fff001fef2f = t302;
    *(uint8_t*)0x7fff001fef2e = t303;
    *(uint8_t*)0x7fff001fef2d = t304;
    *(uint8_t*)0x7fff001fef2c = t305;
    *(uint8_t*)0x7fff001fef2b = t306;
    *(uint8_t*)0x7fff001fef2a = t307;
    *(uint8_t*)0x7fff001fef29 = t308;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t309;
    *(uint8_t*)0x7fff001fef3e = t310;
    *(uint8_t*)0x7fff001fef3d = t311;
    *(uint8_t*)0x7fff001fef3c = t312;
    *(uint8_t*)0x7fff001fef3b = t313;
    *(uint8_t*)0x7fff001fef3a = t314;
    *(uint8_t*)0x7fff001fef39 = t315;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t316;
    *(uint8_t*)0x7fff001fef46 = t317;
    *(uint8_t*)0x7fff001fef45 = t318;
    *(uint8_t*)0x7fff001fef44 = t319;
    *(uint8_t*)0x7fff001fef43 = t320;
    *(uint8_t*)0x7fff001fef42 = t321;
    *(uint8_t*)0x7fff001fef41 = t322;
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
    *(uint8_t*)0x7fff001fef67 = t323;
    *(uint8_t*)0x7fff001fef66 = t324;
    *(uint8_t*)0x7fff001fef65 = t325;
    *(uint8_t*)0x7fff001fef64 = t326;
    *(uint8_t*)0x7fff001fef63 = t327;
    *(uint8_t*)0x7fff001fef62 = t328;
    *(uint8_t*)0x7fff001fef61 = t329;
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
    *(uint8_t*)0x7fff001fef97 = t330;
    *(uint8_t*)0x7fff001fef96 = t331;
    *(uint8_t*)0x7fff001fef95 = t332;
    *(uint8_t*)0x7fff001fef94 = t333;
    *(uint8_t*)0x7fff001fef93 = t334;
    *(uint8_t*)0x7fff001fef92 = t335;
    *(uint8_t*)0x7fff001fef91 = t336;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t337;
    *(uint8_t*)0x7fff001fef9e = t338;
    *(uint8_t*)0x7fff001fef9d = t339;
    *(uint8_t*)0x7fff001fef9c = t340;
    *(uint8_t*)0x7fff001fef9b = t341;
    *(uint8_t*)0x7fff001fef9a = t342;
    *(uint8_t*)0x7fff001fef99 = t343;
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
    *(uint8_t*)0x7fff001fefb7 = t344;
    *(uint8_t*)0x7fff001fefb6 = t345;
    *(uint8_t*)0x7fff001fefb5 = t346;
    *(uint8_t*)0x7fff001fefb4 = t347;
    *(uint8_t*)0x7fff001fefb3 = t348;
    *(uint8_t*)0x7fff001fefb2 = t349;
    *(uint8_t*)0x7fff001fefb1 = t350;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14046c90e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141dd9467: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141dd9478: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14152c1cc: push rbp
    *(uint8_t*)0x7fff001fee37 = t323;
    *(uint8_t*)0x7fff001fee36 = t324;
    *(uint8_t*)0x7fff001fee35 = t325;
    *(uint8_t*)0x7fff001fee34 = t326;
    *(uint8_t*)0x7fff001fee33 = t327;
    *(uint8_t*)0x7fff001fee32 = t328;
    *(uint8_t*)0x7fff001fee31 = t329;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14152c1fe: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd7ca2331475e6673;

    // 0x14152c211: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd7ca2331475e6674;

    // 0x14152c218: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2836;

    // 0x14152c32b: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x14152c34f: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t351;
    *(uint8_t*)0x7fff001fed0e = t352;
    *(uint8_t*)0x7fff001fed0d = t353;
    *(uint8_t*)0x7fff001fed0c = t354;
    *(uint8_t*)0x7fff001fed0b = t355;
    *(uint8_t*)0x7fff001fed0a = t356;
    *(uint8_t*)0x7fff001fed09 = t357;
    *(uint64_t*)0x7fff001fed08 = v3193;

    // 0x14152c38a: mov qword ptr [rbp - 0x120], r9
    *(uint64_t*)0x7fff001fed10 = v2851;

    // 0x14152c394: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3268;

    // 0x14152c39f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t358;
    *(uint8_t*)0x7fff001fedbe = t359;
    *(uint8_t*)0x7fff001fedbd = t360;
    *(uint8_t*)0x7fff001fedbc = t361;
    *(uint8_t*)0x7fff001fedbb = t362;
    *(uint8_t*)0x7fff001fedba = t363;
    *(uint8_t*)0x7fff001fedb9 = t364;
    *(uint64_t*)0x7fff001fedb8 = v3281;

    // 0x14152c3a7: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t365;
    *(uint8_t*)0x7fff001fedb6 = t366;
    *(uint8_t*)0x7fff001fedb5 = t367;
    *(uint8_t*)0x7fff001fedb4 = t368;
    *(uint8_t*)0x7fff001fedb3 = t369;
    *(uint8_t*)0x7fff001fedb2 = t370;
    *(uint8_t*)0x7fff001fedb1 = t371;
    *(uint64_t*)0x7fff001fedb0 = v3294;

    // 0x14152c3af: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3307;

    // 0x14152c3b7: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t372;
    *(uint8_t*)0x7fff001fed3e = t373;
    *(uint8_t*)0x7fff001fed3d = t374;
    *(uint8_t*)0x7fff001fed3c = t375;
    *(uint8_t*)0x7fff001fed3b = t376;
    *(uint8_t*)0x7fff001fed3a = t377;
    *(uint8_t*)0x7fff001fed39 = t378;
    *(uint64_t*)0x7fff001fed38 = v3320;

    // 0x14152c3c5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v3333;

    // 0x14152c3d0: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t379;
    *(uint8_t*)0x7fff001fed26 = t380;
    *(uint8_t*)0x7fff001fed25 = t381;
    *(uint8_t*)0x7fff001fed24 = t382;
    *(uint8_t*)0x7fff001fed23 = t383;
    *(uint8_t*)0x7fff001fed22 = t384;
    *(uint8_t*)0x7fff001fed21 = t385;
    *(uint64_t*)0x7fff001fed20 = v3346;

    // 0x14152c3de: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t386;
    *(uint8_t*)0x7fff001fed46 = t387;
    *(uint8_t*)0x7fff001fed45 = t388;
    *(uint8_t*)0x7fff001fed44 = t389;
    *(uint8_t*)0x7fff001fed43 = t390;
    *(uint8_t*)0x7fff001fed42 = t391;
    *(uint8_t*)0x7fff001fed41 = t392;
    *(uint64_t*)0x7fff001fed40 = v3359;

    // 0x14152c3ec: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t393;
    *(uint8_t*)0x7fff001fed2e = t394;
    *(uint8_t*)0x7fff001fed2d = t395;
    *(uint8_t*)0x7fff001fed2c = t396;
    *(uint8_t*)0x7fff001fed2b = t397;
    *(uint8_t*)0x7fff001fed2a = t398;
    *(uint8_t*)0x7fff001fed29 = t399;
    *(uint64_t*)0x7fff001fed28 = v3372;

    // 0x14152c3fa: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t400;
    *(uint8_t*)0x7fff001fedde = t401;
    *(uint8_t*)0x7fff001feddd = t402;
    *(uint8_t*)0x7fff001feddc = t403;
    *(uint8_t*)0x7fff001feddb = t404;
    *(uint8_t*)0x7fff001fedda = t405;
    *(uint8_t*)0x7fff001fedd9 = t406;
    *(uint64_t*)0x7fff001fedd8 = v3385;

    // 0x14152c405: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t407;
    *(uint8_t*)0x7fff001fed1e = t408;
    *(uint8_t*)0x7fff001fed1d = t409;
    *(uint8_t*)0x7fff001fed1c = t410;
    *(uint8_t*)0x7fff001fed1b = t411;
    *(uint8_t*)0x7fff001fed1a = t412;
    *(uint8_t*)0x7fff001fed19 = t413;
    *(uint64_t*)0x7fff001fed18 = v3398;

    // 0x14152c41a: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3413;

    // 0x14152c436: neg r13d
    *(bytes<0>*)<sym> = t414;

    // 0x14152c43b: test r13d, 0x3fffff
    *(bytes<0>*)<sym> = t415;

    // 0x14152c445: add r10d, ecx
    *(bytes<0>*)<sym> = t416;

    // 0x14152c44b: neg eax
    *(bytes<0>*)<sym> = t417;

    // 0x14152c452: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t418;

    // 0x14152c45e: and r13d, ecx
    *(bytes<0>*)<sym> = t419;

    // 0x14152c461: or r13d, edx
    *(bytes<0>*)<sym> = t420;

    // 0x14152c469: sub eax, r9d
    *(bytes<0>*)<sym> = t421;

    // 0x14152c46c: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t422;
    *(uint8_t*)0x7fff001fedc6 = t423;
    *(uint8_t*)0x7fff001fedc5 = t424;
    *(uint8_t*)0x7fff001fedc4 = t425;
    *(uint8_t*)0x7fff001fedc3 = t426;
    *(uint8_t*)0x7fff001fedc2 = t427;
    *(uint8_t*)0x7fff001fedc1 = t428;
    *(uint64_t*)0x7fff001fedc0 = v3448;

    // 0x14152c475: and eax, ecx
    *(bytes<0>*)<sym> = t429;

    // 0x14152c479: cmp eax, 3
    *(bytes<0>*)<sym> = t430;

    // 0x14152c47f: mov eax, ecx
    *(bytes<0>*)<sym> = t431;

    // 0x14152c481: sub eax, r10d
    *(bytes<0>*)<sym> = t432;

    // 0x14152c486: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t433;

    // 0x14152c48e: and edx, ecx
    *(bytes<0>*)<sym> = t434;

    // 0x14152c490: add r13d, esi
    *(bytes<0>*)<sym> = t435;

    // 0x14152c493: sub edx, r13d
    *(bytes<0>*)<sym> = t436;

    // 0x14152c496: shr edx, 0x13
    *(bytes<0>*)<sym> = t437;

    // 0x14152c499: and edx, 1
    *(bytes<0>*)<sym> = t438;

    // 0x14152c4a3: mov ecx, eax
    *(bytes<0>*)<sym> = t439;

    // 0x14152c4b3: movzx ecx, al
    *(bytes<0>*)<sym> = t440;
    *(bytes<0>*)<sym> = t441;

    // 0x14152c500: mov qword ptr [rax + r14], rcx
    *(uint64_t*)0x7fff001fed00 = v3780;

    // 0x14152c51a: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v3813;

    // 0x14152c553: mov qword ptr [r11 + rax], rcx
    *(uint64_t*)0x7fff001fed00 = v3845;

    // 0x14152c5a0: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3975;

    // 0x14152c5dd: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t442;
    *(uint8_t*)0x7fff001fedd6 = t443;
    *(uint8_t*)0x7fff001fedd5 = t444;
    *(uint8_t*)0x7fff001fedd4 = t445;
    *(uint8_t*)0x7fff001fedd3 = t446;
    *(uint8_t*)0x7fff001fedd2 = t447;
    *(uint8_t*)0x7fff001fedd1 = t448;
    *(uint64_t*)0x7fff001fedd0 = v3927;

    // 0x14152c5eb: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4042;

    // 0x14152c610: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v4107;

    // 0x14152c641: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x5c04297c34c243e7;

    // 0x14152c652: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x5c04297c34c243e8;

    // 0x14152c661: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4177;

    // 0x14152c675: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v3811;

    // 0x14152c691: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4238;

    // 0x14152c71d: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4395;

    // 0x14152c763: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4475;

    // 0x14152c7d4: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4604;

    // 0x14152c7ec: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4626;

    // 0x14152c830: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t449;
    *(uint8_t*)0x7fff001fede6 = t450;
    *(uint8_t*)0x7fff001fede5 = t451;
    *(uint8_t*)0x7fff001fede4 = t452;
    *(uint8_t*)0x7fff001fede3 = t453;
    *(uint8_t*)0x7fff001fede2 = t454;
    *(uint8_t*)0x7fff001fede1 = t455;
    *(uint64_t*)0x7fff001fede0 = v4738;

    // 0x14152c8a9: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t456;
    *(uint8_t*)0x7fff001fedfe = t457;
    *(uint8_t*)0x7fff001fedfd = t458;
    *(uint8_t*)0x7fff001fedfc = t459;
    *(uint8_t*)0x7fff001fedfb = t460;
    *(uint8_t*)0x7fff001fedfa = t461;
    *(uint8_t*)0x7fff001fedf9 = t462;
    *(uint64_t*)0x7fff001fedf8 = v4905;

    // 0x14152c8f4: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4986;

    // 0x14152ca26: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4f476101f2c58aa0;

    // 0x14152ca33: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v5350;

    // 0x14152ca97: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5471;

    // 0x14152cb63: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v5705;

    // 0x14152cbb3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8e84ba3f28da228;

    // 0x14152cbec: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v5880;

    // 0x14152cbfc: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v5504;

    // 0x14152cc0c: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v5727;

    // 0x14152cd2f: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v6264;

    // 0x14152cda0: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6384;

    // 0x14152cdec: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v6299;

    // 0x14152cdf7: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t463;
    *(uint8_t*)0x7fff001fedf6 = t464;
    *(uint8_t*)0x7fff001fedf5 = t465;
    *(uint8_t*)0x7fff001fedf4 = t466;
    *(uint8_t*)0x7fff001fedf3 = t467;
    *(uint8_t*)0x7fff001fedf2 = t468;
    *(uint8_t*)0x7fff001fedf1 = t469;
    *(uint64_t*)0x7fff001fedf0 = v6510;

    // 0x14152ce25: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t470;
    *(uint8_t*)0x7fff001fedee = t471;
    *(uint8_t*)0x7fff001feded = t472;
    *(uint8_t*)0x7fff001fedec = t473;
    *(uint8_t*)0x7fff001fedeb = t446;
    *(uint8_t*)0x7fff001fedea = t447;
    *(uint8_t*)0x7fff001fede9 = t448;
    *(uint64_t*)0x7fff001fede8 = v6573;

    // 0x14152ce55: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v5862;

    // 0x14152ce66: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6673;

    // 0x14152ce6d: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t474;
    *(uint8_t*)0x7fff001fedbe = t475;
    *(uint8_t*)0x7fff001fedbd = t476;
    *(uint8_t*)0x7fff001fedbc = t477;
    *(uint8_t*)0x7fff001fedbb = t478;
    *(uint8_t*)0x7fff001fedba = t479;
    *(uint8_t*)0x7fff001fedb9 = t480;
    *(uint64_t*)0x7fff001fedb8 = v6697;

    // 0x14152ce92: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t481;
    *(uint8_t*)0x7fff001fedb6 = t482;
    *(uint8_t*)0x7fff001fedb5 = t483;
    *(uint8_t*)0x7fff001fedb4 = t484;
    *(uint8_t*)0x7fff001fedb3 = t485;
    *(uint8_t*)0x7fff001fedb2 = t486;
    *(uint8_t*)0x7fff001fedb1 = t487;
    *(uint64_t*)0x7fff001fedb0 = v6760;

    // 0x14152cedc: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v6860;

    // 0x14152ceea: or eax, r10d
    *(bytes<0>*)<sym> = t488;

    // 0x14152ceed: lea ecx, [r9 + r10]
    *(bytes<0>*)<sym> = t488;

    // 0x14152cf00: and edx, eax
    *(bytes<0>*)<sym> = t489;

    // 0x14152cf1d: lea eax, [rbx + r11]
    *(bytes<0>*)<sym> = t490;

    // 0x14152cf21: or ebx, r11d
    *(bytes<0>*)<sym> = t490;

    // 0x14152cf27: cmp r14d, edx
    *(bytes<0>*)<sym> = t491;

    // 0x14152cf31: cmp ecx, edx
    *(bytes<0>*)<sym> = t491;

    // 0x14152cf37: add eax, r12d
    *(bytes<0>*)<sym> = t492;

    // 0x14152cf3c: and edx, edi
    *(bytes<0>*)<sym> = t493;

    // 0x14152cf3e: sub eax, ebx
    *(bytes<0>*)<sym> = t494;

    // 0x14152cf40: sub eax, r14d
    *(bytes<0>*)<sym> = t495;

    // 0x14152cf43: and edi, eax
    *(bytes<0>*)<sym> = t496;

    // 0x14152cf57: or r8d, r10d
    *(bytes<0>*)<sym> = t497;

    // 0x14152cf5c: cmp r13d, edx
    *(bytes<0>*)<sym> = t498;

    // 0x14152cf62: add r11d, r12d
    *(bytes<0>*)<sym> = t499;

    // 0x14152cf68: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = t500;

    // 0x14152cf73: and r13d, r12d
    *(bytes<0>*)<sym> = t501;

    // 0x14152cf76: or r13d, eax
    *(bytes<0>*)<sym> = t502;

    // 0x14152cf7b: cmp edi, edx
    *(bytes<0>*)<sym> = t503;

    // 0x14152cfa7: mov qword ptr [rdx + rdi], r12
    *(uint64_t*)0x7fff001fed00 = v7172;

    // 0x14152cfab: add ebx, r14d
    *(bytes<0>*)<sym> = t504;

    // 0x14152cfae: neg ebx
    *(bytes<0>*)<sym> = t505;

    // 0x14152cfb2: test ebx, 0x3fffff
    *(bytes<0>*)<sym> = t506;

    // 0x14152cfbb: and edx, r14d
    *(bytes<0>*)<sym> = t507;

    // 0x14152cfbe: or edx, eax
    *(bytes<0>*)<sym> = t508;

    // 0x14152cfc0: add edx, r8d
    *(bytes<0>*)<sym> = t509;

    // 0x14152cfc3: add r9d, r10d
    *(bytes<0>*)<sym> = t497;

    // 0x14152cfc6: add r9d, r13d
    *(bytes<0>*)<sym> = t510;

    // 0x14152cfc9: sub r9d, edx
    *(bytes<0>*)<sym> = t511;

    // 0x14152d02d: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t512;
    *(uint8_t*)0x7fff001fee46 = t513;
    *(uint8_t*)0x7fff001fee45 = t514;
    *(uint8_t*)0x7fff001fee44 = t515;
    *(uint8_t*)0x7fff001fee43 = t516;
    *(uint8_t*)0x7fff001fee42 = t517;
    *(uint8_t*)0x7fff001fee41 = t518;
    *(uint64_t*)0x7fff001fee40 = v7358;

    // 0x14152d035: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t519;
    *(uint8_t*)0x7fff001fee4e = t520;
    *(uint8_t*)0x7fff001fee4d = t521;
    *(uint8_t*)0x7fff001fee4c = t522;
    *(uint8_t*)0x7fff001fee4b = t523;
    *(uint8_t*)0x7fff001fee4a = t524;
    *(uint8_t*)0x7fff001fee49 = t525;
    *(uint64_t*)0x7fff001fee48 = v7371;

    // 0x14152d03e: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t526;
    *(uint8_t*)0x7fff001fee76 = t527;
    *(uint8_t*)0x7fff001fee75 = t528;
    *(uint8_t*)0x7fff001fee74 = t529;
    *(uint8_t*)0x7fff001fee73 = t530;
    *(uint8_t*)0x7fff001fee72 = t531;
    *(uint8_t*)0x7fff001fee71 = t532;
    *(uint64_t*)0x7fff001fee70 = v7384;

    // 0x14152d047: mov qword ptr [r12 + 0x48], rdx
    *(uint64_t*)0x7fff001fee88 = v7397;

    // 0x14152d04c: mov qword ptr [r12 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t533;
    *(uint8_t*)0x7fff001fee96 = t534;
    *(uint8_t*)0x7fff001fee95 = t535;
    *(uint8_t*)0x7fff001fee94 = t536;
    *(uint8_t*)0x7fff001fee93 = t537;
    *(uint8_t*)0x7fff001fee92 = t538;
    *(uint8_t*)0x7fff001fee91 = t539;
    *(uint64_t*)0x7fff001fee90 = v6797;

    // 0x14152d055: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7421;

    // 0x14152d05d: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t540;
    *(uint8_t*)0x7fff001fef2e = t541;
    *(uint8_t*)0x7fff001fef2d = t542;
    *(uint8_t*)0x7fff001fef2c = t543;
    *(uint8_t*)0x7fff001fef2b = t544;
    *(uint8_t*)0x7fff001fef2a = t545;
    *(uint8_t*)0x7fff001fef29 = t546;
    *(uint64_t*)0x7fff001fef28 = v7316;

    // 0x14152d065: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t547;
    *(uint8_t*)0x7fff001fef46 = t548;
    *(uint8_t*)0x7fff001fef45 = t549;
    *(uint8_t*)0x7fff001fef44 = t550;
    *(uint8_t*)0x7fff001fef43 = t551;
    *(uint8_t*)0x7fff001fef42 = t552;
    *(uint8_t*)0x7fff001fef41 = t553;
    *(uint64_t*)0x7fff001fef40 = v7322;

    // 0x14152d076: and eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t554;

    // 0x14152d084: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t555;
    *(uint8_t*)0x7fff001fefb6 = t556;
    *(uint8_t*)0x7fff001fefb5 = t557;
    *(uint8_t*)0x7fff001fefb4 = t558;
    *(uint8_t*)0x7fff001fefb3 = t559;
    *(uint8_t*)0x7fff001fefb2 = t560;
    *(uint8_t*)0x7fff001fefb1 = t561;
    *(uint64_t*)0x7fff001fefb0 = v7486;

    // 0x14152d0fd: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7593;

    // 0x141404bdb: push rbp
    *(uint8_t*)0x7fff001fee37 = t562;
    *(uint8_t*)0x7fff001fee36 = t563;
    *(uint8_t*)0x7fff001fee35 = t564;
    *(uint8_t*)0x7fff001fee34 = t565;
    *(uint8_t*)0x7fff001fee33 = t566;
    *(uint8_t*)0x7fff001fee32 = t567;
    *(uint8_t*)0x7fff001fee31 = t568;
    *(uint64_t*)0x7fff001fee30 = v7832;

    // 0x141404bee: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7859;

    // 0x141404c62: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141404c6a: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141404cb8: mov dword ptr [rbp - 0x64], r11d
    *(uint8_t*)0x7fff001fedcf = 0x1;
    *(uint8_t*)0x7fff001fedce = 0xe3;
    *(uint8_t*)0x7fff001fedcd = 0x5c;
    *(uint8_t*)0x7fff001fedcc = 0x75;
    *(uint32_t*)0x7fff001fedcc = 0x1e35c75;

    // 0x141404cc8: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141404cd2: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141404ce4: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141404d1d: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v8272;

    // 0x141404d2e: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc0d89715faffe18;

    // 0x141404d38: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v7356;

    // 0x141404d54: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x40eb3b20f39d52f6;

    // 0x141404d65: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x40eb3b20f39d52f5;

    // 0x141404ddb: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v8440;

    // 0x141404e4e: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xe2c3519a8e319384;

    // 0x141404e58: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v8620;

    // 0x141404e8a: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v8341;

    // 0x141404eb2: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v8307;

    // 0x141404ed6: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0xd6;
    *(uint8_t*)0x7fff001fed26 = 0x25;
    *(uint8_t*)0x7fff001fed25 = 0x68;
    *(uint8_t*)0x7fff001fed24 = 0xe1;
    *(uint8_t*)0x7fff001fed23 = 0x3d;
    *(uint8_t*)0x7fff001fed22 = 0xb8;
    *(uint8_t*)0x7fff001fed21 = 0x9e;
    *(uint64_t*)0x7fff001fed20 = v8782;

    // 0x141404ef7: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0xa4;
    *(uint8_t*)0x7fff001fedc6 = 0x4c;
    *(uint8_t*)0x7fff001fedc5 = 0xf4;
    *(uint8_t*)0x7fff001fedc4 = 0xc0;
    *(uint8_t*)0x7fff001fedc3 = 0x1;
    *(uint8_t*)0x7fff001fedc2 = 0xe3;
    *(uint8_t*)0x7fff001fedc1 = 0x97;
    *(uint64_t*)0x7fff001fedc0 = v8091;

    // 0x141404f82: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0x6a;
    *(uint64_t*)0x7fff001fed28 = v8965;

    // 0x14140504f: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v9199;

    // 0x14140509e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe22cdffd8d91cb4c;

    // 0x1414050a7: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t569;
    *(uint8_t*)0x7fff001fed96 = t570;
    *(uint8_t*)0x7fff001fed95 = t571;
    *(uint8_t*)0x7fff001fed94 = t572;
    *(uint8_t*)0x7fff001fed93 = t573;
    *(uint8_t*)0x7fff001fed92 = t574;
    *(uint8_t*)0x7fff001fed91 = t575;
    *(uint64_t*)0x7fff001fed90 = v9316;

    // 0x1414050b2: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t576;
    *(uint8_t*)0x7fff001fedf6 = t577;
    *(uint8_t*)0x7fff001fedf5 = t578;
    *(uint8_t*)0x7fff001fedf4 = t579;
    *(uint8_t*)0x7fff001fedf3 = t580;
    *(uint8_t*)0x7fff001fedf2 = t581;
    *(uint8_t*)0x7fff001fedf1 = t582;
    *(uint64_t*)0x7fff001fedf0 = v9329;

    // 0x1414050ba: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t583;
    *(uint8_t*)0x7fff001fedee = t584;
    *(uint8_t*)0x7fff001feded = t585;
    *(uint8_t*)0x7fff001fedec = t586;
    *(uint8_t*)0x7fff001fedeb = t587;
    *(uint8_t*)0x7fff001fedea = t588;
    *(uint8_t*)0x7fff001fede9 = t589;
    *(uint64_t*)0x7fff001fede8 = v9342;

    // 0x1414050c2: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v9355;

    // 0x1414050ca: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t590;
    *(uint8_t*)0x7fff001fed5e = t591;
    *(uint8_t*)0x7fff001fed5d = t592;
    *(uint8_t*)0x7fff001fed5c = t593;
    *(uint8_t*)0x7fff001fed5b = t594;
    *(uint8_t*)0x7fff001fed5a = t595;
    *(uint8_t*)0x7fff001fed59 = t596;
    *(uint64_t*)0x7fff001fed58 = v9368;

    // 0x1414050d8: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t597;
    *(uint8_t*)0x7fff001fedde = t598;
    *(uint8_t*)0x7fff001feddd = t599;
    *(uint8_t*)0x7fff001feddc = t600;
    *(uint8_t*)0x7fff001feddb = t601;
    *(uint8_t*)0x7fff001fedda = t602;
    *(uint8_t*)0x7fff001fedd9 = t603;
    *(uint64_t*)0x7fff001fedd8 = v9381;

    // 0x1414050e3: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t604;
    *(uint8_t*)0x7fff001fed4e = t605;
    *(uint8_t*)0x7fff001fed4d = t606;
    *(uint8_t*)0x7fff001fed4c = t607;
    *(uint8_t*)0x7fff001fed4b = t608;
    *(uint8_t*)0x7fff001fed4a = t609;
    *(uint8_t*)0x7fff001fed49 = t610;
    *(uint64_t*)0x7fff001fed48 = v9394;

    // 0x1414050f1: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t611;
    *(uint8_t*)0x7fff001fedd6 = t612;
    *(uint8_t*)0x7fff001fedd5 = t613;
    *(uint8_t*)0x7fff001fedd4 = t614;
    *(uint8_t*)0x7fff001fedd3 = t615;
    *(uint8_t*)0x7fff001fedd2 = t616;
    *(uint8_t*)0x7fff001fedd1 = t617;
    *(uint64_t*)0x7fff001fedd0 = v9407;

    // 0x141405103: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t618;
    *(uint8_t*)0x7fff001fed16 = t619;
    *(uint8_t*)0x7fff001fed15 = t620;
    *(uint8_t*)0x7fff001fed14 = t621;
    *(uint8_t*)0x7fff001fed13 = t622;
    *(uint8_t*)0x7fff001fed12 = t623;
    *(uint8_t*)0x7fff001fed11 = t624;
    *(uint64_t*)0x7fff001fed10 = v9422;

    // 0x141405112: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9437;

    // 0x141405127: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9452;

    // 0x14140513c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9467;

    // 0x141405151: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v9484;

    // 0x1414051c3: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v9615;

    // 0x141405206: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xd3;
    *(uint8_t*)0x7fff001fed7e = 0xcf;
    *(uint8_t*)0x7fff001fed7d = 0x1f;
    *(uint8_t*)0x7fff001fed7c = 0xa5;
    *(uint8_t*)0x7fff001fed7b = 0x18;
    *(uint8_t*)0x7fff001fed7a = 0x98;
    *(uint8_t*)0x7fff001fed79 = 0x67;
    *(uint64_t*)0x7fff001fed78 = v9695;

    // 0x14140521a: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8927;

    // 0x141405253: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x47;
    *(uint8_t*)0x7fff001fed86 = 0x14;
    *(uint8_t*)0x7fff001fed85 = 0xaa;
    *(uint8_t*)0x7fff001fed84 = 0xc3;
    *(uint8_t*)0x7fff001fed83 = 0x45;
    *(uint8_t*)0x7fff001fed82 = 0x7f;
    *(uint8_t*)0x7fff001fed81 = 0x61;
    *(uint64_t*)0x7fff001fed80 = v9786;

    // 0x14140526c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9816;

    // 0x1414052c6: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9919;

    // 0x1414053b2: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10203;

    // 0x1414053d6: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9995;

    // 0x141405408: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xeecb2e49f57cd427;

    // 0x14140543d: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10370;

    // 0x14140544b: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x54;
    *(uint8_t*)0x7fff001fed3e = 0x7e;
    *(uint8_t*)0x7fff001fed3d = 0x72;
    *(uint8_t*)0x7fff001fed3c = 0xf1;
    *(uint8_t*)0x7fff001fed3b = 0xa1;
    *(uint8_t*)0x7fff001fed3a = 0x6e;
    *(uint8_t*)0x7fff001fed39 = 0x37;
    *(uint64_t*)0x7fff001fed38 = v10399;

    // 0x141405532: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10665;

    // 0x14140557f: cmp r10, rcx
    *(bytes<0>*)<sym> = t625;

    // 0x1414055f2: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t626;
    *(uint8_t*)0x7fff001fed6e = t627;
    *(uint8_t*)0x7fff001fed6d = t628;
    *(uint8_t*)0x7fff001fed6c = t629;
    *(uint8_t*)0x7fff001fed6b = t630;
    *(uint8_t*)0x7fff001fed6a = t631;
    *(uint8_t*)0x7fff001fed69 = t632;
    *(uint64_t*)0x7fff001fed68 = v10914;

    // 0x141405628: and edx, r10d
    *(bytes<0>*)<sym> = t633;

    // 0x141405654: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v11027;

    // 0x141405692: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10817;

    // 0x1414056a0: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t634;
    *(uint8_t*)0x7fff001fedf6 = t635;
    *(uint8_t*)0x7fff001fedf5 = t636;
    *(uint8_t*)0x7fff001fedf4 = t637;
    *(uint8_t*)0x7fff001fedf3 = t638;
    *(uint8_t*)0x7fff001fedf2 = t639;
    *(uint8_t*)0x7fff001fedf1 = t640;
    *(uint64_t*)0x7fff001fedf0 = v11144;

    // 0x1414056c0: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11011;

    // 0x1414056c7: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11216;

    // 0x1414056ee: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t641;
    *(uint8_t*)0x7fff001fedee = t642;
    *(uint8_t*)0x7fff001feded = t643;
    *(uint8_t*)0x7fff001fedec = t644;
    *(uint8_t*)0x7fff001fedeb = t645;
    *(uint8_t*)0x7fff001fedea = t646;
    *(uint8_t*)0x7fff001fede9 = t647;
    *(uint64_t*)0x7fff001fede8 = v11282;

    // 0x14140572f: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11360;

    // 0x14140573d: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x60;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x4;
    *(uint64_t*)0x7fff001fede0 = v11384;

    // 0x141405754: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t648;
    *(uint8_t*)0x7fff001fedfe = t649;
    *(uint8_t*)0x7fff001fedfd = t650;
    *(uint8_t*)0x7fff001fedfc = t651;
    *(uint8_t*)0x7fff001fedfb = t652;
    *(uint8_t*)0x7fff001fedfa = t653;
    *(uint8_t*)0x7fff001fedf9 = t654;
    *(uint64_t*)0x7fff001fedf8 = v11431;

    // 0x141405761: or ecx, edi
    *(bytes<0>*)<sym> = t655;

    // 0x141405763: lea eax, [rbx + rdi]
    *(bytes<0>*)<sym> = t655;

    // 0x14140576b: mov ecx, edi
    *(bytes<0>*)<sym> = t655;

    // 0x141405772: and ecx, edx
    *(bytes<0>*)<sym> = t656;

    // 0x141405774: and r10d, edx
    *(bytes<0>*)<sym> = t657;

    // 0x14140578d: mov esi, edx
    *(bytes<0>*)<sym> = t658;

    // 0x14140578f: and esi, r9d
    *(bytes<0>*)<sym> = t659;

    // 0x141405792: lea r14d, [r11 + rdx]
    *(bytes<0>*)<sym> = t658;

    // 0x141405796: or edx, r11d
    *(bytes<0>*)<sym> = t658;

    // 0x14140579c: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414057a6: cmp eax, r10d
    *(bytes<0>*)<sym> = t660;

    // 0x1414057b3: and r10d, r9d
    *(bytes<0>*)<sym> = t661;

    // 0x1414057b9: sub r14d, r8d
    *(bytes<0>*)<sym> = t662;

    // 0x1414057bc: and r9d, r14d
    *(bytes<0>*)<sym> = t663;

    // 0x1414057d0: or ecx, edi
    *(bytes<0>*)<sym> = t664;

    // 0x1414057d5: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414057f4: mov qword ptr [rsi + r15], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0x6a;
    *(uint64_t*)0x7fff001ff008 = v11681;

    // 0x1414057fd: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141405811: cmp r9d, r10d
    *(bytes<0>*)<sym> = t665;

    // 0x141405818: add edx, r8d
    *(bytes<0>*)<sym> = t666;

    // 0x14140581b: neg edx
    *(bytes<0>*)<sym> = t667;

    // 0x141405820: test edx, 0xffffff
    *(bytes<0>*)<sym> = t668;

    // 0x14140582a: and r10d, r8d
    *(bytes<0>*)<sym> = t669;

    // 0x14140582d: or r10d, r11d
    *(bytes<0>*)<sym> = t670;

    // 0x141405830: add r10d, ecx
    *(bytes<0>*)<sym> = t671;

    // 0x141405833: imul r10d, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t672;

    // 0x141405838: add ebx, edi
    *(bytes<0>*)<sym> = t664;

    // 0x14140583c: add ebx, r10d
    *(bytes<0>*)<sym> = t673;

    // 0x141405865: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t674;
    *(uint8_t*)0x7fff001fedde = t675;
    *(uint8_t*)0x7fff001feddd = t676;
    *(uint8_t*)0x7fff001feddc = t677;
    *(uint8_t*)0x7fff001feddb = t678;
    *(uint8_t*)0x7fff001fedda = t679;
    *(uint8_t*)0x7fff001fedd9 = t680;
    *(uint64_t*)0x7fff001fedd8 = v11878;

    // 0x1414058cb: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t681;
    *(uint8_t*)0x7fff001fedd6 = t682;
    *(uint8_t*)0x7fff001fedd5 = t683;
    *(uint8_t*)0x7fff001fedd4 = t684;
    *(uint8_t*)0x7fff001fedd3 = t685;
    *(uint8_t*)0x7fff001fedd2 = t686;
    *(uint8_t*)0x7fff001fedd1 = t687;
    *(uint64_t*)0x7fff001fedd0 = v12004;

    // 0x141405924: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140592b: cmp r10d, edi
    *(bytes<0>*)<sym> = 0xf1e256;

    // 0x14140595a: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12218;

    // 0x14140596b: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141405978: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141405988: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0xef2a66;

    // 0x1414059e6: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414059ee: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141405a20: test ebx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141405a2f: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141405a3e: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141405a4c: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141405a5d: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = t688;
    *(uint8_t*)0x7fff001fee46 = t689;
    *(uint8_t*)0x7fff001fee45 = t690;
    *(uint8_t*)0x7fff001fee44 = t691;
    *(uint8_t*)0x7fff001fee43 = t692;
    *(uint8_t*)0x7fff001fee42 = t693;
    *(uint8_t*)0x7fff001fee41 = t694;
    *(uint64_t*)0x7fff001fee40 = v12669;

    // 0x141405a64: mov qword ptr [r11 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t695;
    *(uint8_t*)0x7fff001fee4e = t696;
    *(uint8_t*)0x7fff001fee4d = t697;
    *(uint8_t*)0x7fff001fee4c = t698;
    *(uint8_t*)0x7fff001fee4b = t699;
    *(uint8_t*)0x7fff001fee4a = t700;
    *(uint8_t*)0x7fff001fee49 = t701;
    *(uint64_t*)0x7fff001fee48 = v12682;

    // 0x141405a6c: mov qword ptr [r11 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t702;
    *(uint8_t*)0x7fff001fee76 = t703;
    *(uint8_t*)0x7fff001fee75 = t704;
    *(uint8_t*)0x7fff001fee74 = t705;
    *(uint8_t*)0x7fff001fee73 = t706;
    *(uint8_t*)0x7fff001fee72 = t707;
    *(uint8_t*)0x7fff001fee71 = t708;
    *(uint64_t*)0x7fff001fee70 = v12695;

    // 0x141405a74: mov qword ptr [r11 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v12708;

    // 0x141405a7c: mov qword ptr [r11 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t709;
    *(uint8_t*)0x7fff001fee96 = t710;
    *(uint8_t*)0x7fff001fee95 = t711;
    *(uint8_t*)0x7fff001fee94 = t712;
    *(uint8_t*)0x7fff001fee93 = t713;
    *(uint8_t*)0x7fff001fee92 = t714;
    *(uint8_t*)0x7fff001fee91 = t715;
    *(uint64_t*)0x7fff001fee90 = v12721;

    // 0x141405a84: mov qword ptr [r11 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t716;
    *(uint8_t*)0x7fff001fef2e = t717;
    *(uint8_t*)0x7fff001fef2d = t718;
    *(uint8_t*)0x7fff001fef2c = t719;
    *(uint8_t*)0x7fff001fef2b = t720;
    *(uint8_t*)0x7fff001fef2a = t721;
    *(uint8_t*)0x7fff001fef29 = t722;
    *(uint64_t*)0x7fff001fef28 = v12734;

    // 0x141405a8b: mov qword ptr [r11 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0xe2;
    *(uint8_t*)0x7fff001fef36 = 0xa1;
    *(uint8_t*)0x7fff001fef35 = 0x53;
    *(uint8_t*)0x7fff001fef34 = 0xc5;
    *(uint8_t*)0x7fff001fef33 = 0x22;
    *(uint8_t*)0x7fff001fef32 = 0x74;
    *(uint8_t*)0x7fff001fef31 = 0xfd;
    *(uint64_t*)0x7fff001fef30 = v11980;

    // 0x141405a96: mov qword ptr [r11 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t723;
    *(uint8_t*)0x7fff001fef46 = t724;
    *(uint8_t*)0x7fff001fef45 = t725;
    *(uint8_t*)0x7fff001fef44 = t726;
    *(uint8_t*)0x7fff001fef43 = t727;
    *(uint8_t*)0x7fff001fef42 = t728;
    *(uint8_t*)0x7fff001fef41 = t729;
    *(uint64_t*)0x7fff001fef40 = v12758;

    // 0x141405b04: mov qword ptr [r11 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0xe2;
    *(uint8_t*)0x7fff001fefb6 = 0xa1;
    *(uint8_t*)0x7fff001fefb5 = 0x53;
    *(uint8_t*)0x7fff001fefb4 = 0xc5;
    *(uint8_t*)0x7fff001fefb3 = 0x22;
    *(uint8_t*)0x7fff001fefb2 = 0x74;
    *(uint8_t*)0x7fff001fefb1 = 0xfd;
    *(uint64_t*)0x7fff001fefb0 = v12915;

    // 0x141405b3d: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t730;
    *(uint8_t*)0x7fff001fefde = t731;
    *(uint8_t*)0x7fff001fefdd = t732;
    *(uint8_t*)0x7fff001fefdc = t733;
    *(uint8_t*)0x7fff001fefdb = t734;
    *(uint8_t*)0x7fff001fefda = t735;
    *(uint8_t*)0x7fff001fefd9 = t736;
    *(uint64_t*)0x7fff001fefd8 = v12970;

    // 0x14041045e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x4;
    *(uint64_t*)0x7fff001fee38 = 0x140410463;

    // 0x14041046b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x4;
    *(uint64_t*)0x7fff001feff8 = 0x14041046f;

    // 0x140146a98: push r15
    *(uint8_t*)0x7fff001feff7 = t737;
    *(uint8_t*)0x7fff001feff6 = t738;
    *(uint8_t*)0x7fff001feff5 = t739;
    *(uint8_t*)0x7fff001feff4 = t740;
    *(uint8_t*)0x7fff001feff3 = t741;
    *(uint8_t*)0x7fff001feff2 = t742;
    *(uint8_t*)0x7fff001feff1 = t743;
    *(uint64_t*)0x7fff001feff0 = v13265;

    // 0x140146a9a: push r14
    *(uint8_t*)0x7fff001fefef = t744;
    *(uint8_t*)0x7fff001fefee = t745;
    *(uint8_t*)0x7fff001fefed = t746;
    *(uint8_t*)0x7fff001fefec = t747;
    *(uint8_t*)0x7fff001fefeb = t748;
    *(uint8_t*)0x7fff001fefea = t749;
    *(uint8_t*)0x7fff001fefe9 = t750;
    *(uint64_t*)0x7fff001fefe8 = v13241;

    // 0x140146a9c: push rsi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v13249;

    // 0x140146a9d: push rdi
    *(uint8_t*)0x7fff001fefdf = t751;
    *(uint8_t*)0x7fff001fefde = t752;
    *(uint8_t*)0x7fff001fefdd = t753;
    *(uint8_t*)0x7fff001fefdc = t754;
    *(uint8_t*)0x7fff001fefdb = t755;
    *(uint8_t*)0x7fff001fefda = t756;
    *(uint8_t*)0x7fff001fefd9 = t757;
    *(uint64_t*)0x7fff001fefd8 = v13281;

    // 0x140146a9e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t758;
    *(uint8_t*)0x7fff001fefd6 = t759;
    *(uint8_t*)0x7fff001fefd5 = t760;
    *(uint8_t*)0x7fff001fefd4 = t761;
    *(uint8_t*)0x7fff001fefd3 = t762;
    *(uint8_t*)0x7fff001fefd2 = t763;
    *(uint8_t*)0x7fff001fefd1 = t764;
    *(uint64_t*)0x7fff001fefd0 = v13279;

    // 0x140146acb: cmp rdi, -3
    *(bytes<0>*)<sym> = t765;

    // 0x140146b6b: call r10
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x14;
    *(uint8_t*)0x7fff001fef99 = 0x6b;
    *(uint64_t*)0x7fff001fef98 = 0x140146b6e;

    // 0xf29b21948cf8b8b1: add byte ptr [rax], al
    *(uint8_t*)0x2ac0ecab0fc00dca = 0x2a;
```
