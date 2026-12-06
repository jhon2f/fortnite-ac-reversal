# Devirtualized pseudocode — chain driver_1403bdde0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bdde0` |
| seed | `0x349003c584071ae6` |
| insns_emulated | `2765` |
| expected_insns | `1125` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14042139e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2442 |
| raw mem_writes | 2746 |
| stmts after lifting | 5186 |
| constant-only writes before fold | 3164 |
| constant-only writes after fold  | 3164 |
| byte-stores coalesced | 279 |
| stmts killed by DCE | 2200 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff160
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2867 & v2865)
    t2 = (0x8 + v2863)
    t3 = (v2887 & v2865)
    t4 = (v2896 >> 0x27)
    t5 = zext<?>(v2924)
    t6 = (v2925 << 0x27)
    t7 = (v2889 - v2953)
    t8 = (v2955 + v2946)
    t9 = (v3106 - v3094)
   t10 = (v3118 * v3066)
   t11 = -(v3135)
   t12 = (v3137 & v2865)
   t13 = -(v3120)
   t14 = (v3169 >> 0x27)
   t15 = (v3154 & v2865)
   t16 = zext<?>(v3193)
   t17 = zext<?>(v3210)
   t18 = zext<?>(v3219)
   t19 = (v3220 << 0x27)
   t20 = (v3228 | v3178)
   t21 = (v3235 ^ v3242)
   t22 = (v3246 * v3242)
   t23 = (v3257 >> 0x3c)
   t24 = (v3266 >> 0x20)
   t25 = (v3268 >> (zext<64>(extract<7:0>(v3259)) & 0x3f))
   t26 = (v3275 ^ v3253)
   t27 = (v3291 ^ v3289)
   t28 = (v3295 * v3289)
   t29 = (v3306 >> 0x3c)
   t30 = (v3315 >> 0x20)
   t31 = (v3317 >> (zext<64>(extract<7:0>(v3308)) & 0x3f))
   t32 = (v3282 * v3242)
   t33 = (v3324 ^ v3302)
   t34 = (v3335 * v3289)
   t35 = (v3331 ^ v3342)
   t36 = (v3355 ^ v3346)
   t37 = concat(0x0, ((v3369 == 1) ? 0x1 : 0x0))
   t38 = (v3386 ^ v3384)
   t39 = (v3401 * v3384)
   t40 = (v3412 >> 0x3c)
   t41 = (v3421 >> 0x20)
   t42 = (v3423 >> (zext<64>(extract<7:0>(v3414)) & 0x3f))
   t43 = (v3430 ^ v3408)
   t44 = (v3437 * v3384)
   t45 = (v3444 ^ v3353)
   t46 = (v3468 ^ v3448)
   t47 = concat(0x0, ((v3482 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v3486)
   t49 = (v3491 ^ v3489)
   t50 = (v3493 * v3489)
   t51 = (v3504 >> 0x3c)
   t52 = (v3513 >> 0x20)
   t53 = (v3515 >> (zext<64>(extract<7:0>(v3506)) & 0x3f))
   t54 = zext<?>(v3529)
   t55 = (v3522 ^ v3500)
   t56 = (v3544 * v3489)
   t57 = (v3551 ^ v3455)
   t58 = (v3562 ^ v3555)
   t59 = concat(0x0, ((v3569 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v3588)
   t61 = (v3108 * v3589)
   t62 = (v3596 + v3098)
   t63 = (v3687 * v3589)
   t64 = (v3695 + v3098)
   t65 = -(v2863)
   t66 = -(v3774)
   t67 = (v3795 & v3646)
   t68 = zext<?>(v3825)
   t69 = zext<?>(v3834)
   t70 = (v3787 & v3646)
   t71 = zext<?>(v3858)
   t72 = (v3859 << 0x27)
   t73 = (v3867 | v3843)
   t74 = (v3883 ^ v3881)
   t75 = (v3887 * v3881)
   t76 = (v3898 >> 0x3c)
   t77 = (v3907 >> 0x20)
   t78 = (v3909 >> (zext<64>(extract<7:0>(v3900)) & 0x3f))
   t79 = (v3916 ^ v3894)
   t80 = (v3932 ^ v3930)
   t81 = (v3934 * v3930)
   t82 = (v3945 >> 0x3c)
   t83 = (v3954 >> 0x20)
   t84 = (v3956 >> (zext<64>(extract<7:0>(v3947)) & 0x3f))
   t85 = (v3923 * v3881)
   t86 = (v3963 ^ v3941)
   t87 = (v3974 * v3930)
   t88 = (v3970 ^ v3981)
   t89 = (v3992 ^ v3985)
   t90 = concat(0x0, ((v4006 == 1) ? 0x1 : 0x0))
   t91 = (v4030 ^ v4017)
   t92 = (v4032 * v4017)
   t93 = (v4043 >> 0x3c)
   t94 = (v4052 >> 0x20)
   t95 = (v4054 >> (zext<64>(extract<7:0>(v4045)) & 0x3f))
   t96 = (v4061 ^ v4039)
   t97 = (v4068 * v4017)
   t98 = (v4075 ^ v3981)
   t99 = (v4097 ^ v4079)
  t100 = concat(0x0, ((v4111 == 1) ? 0x1 : 0x0))
  t101 = (v3885 ^ v4122)
  t102 = (v4124 * v4122)
  t103 = (v4135 >> 0x3c)
  t104 = (v4144 >> 0x20)
  t105 = (v4146 >> (zext<64>(extract<7:0>(v4137)) & 0x3f))
  t106 = (v4153 ^ v4131)
  t107 = (v4160 * v4122)
  t108 = (v4167 ^ v3981)
  t109 = (v4178 ^ v4171)
  t110 = concat(0x0, ((v4192 == 1) ? 0x1 : 0x0))
  t111 = (v3564 | v3477)
  t112 = (v4203 | v3364)
  t113 = (v4210 | v4001)
  t114 = (v4217 | v4106)
  t115 = (v4224 | v4187)
  t116 = concat(0x0, ((v4243 == 0) ? 0x1 : 0x0))
  t117 = (v3758 * v4245)
  t118 = (v4271 + v4279)
  t119 = (v4651 * v4283)
  t120 = (v4675 + v4683)
  t121 = zext<?>(v4727)
  t122 = zext<?>(v4730)
  t123 = zext<?>(v4738)
  t124 = zext<?>(v4747)
  t125 = zext<?>(v4752)
  t126 = zext<?>(v4760)
  t127 = zext<?>(v4769)
  t128 = zext<?>(v4772)
  t129 = zext<?>(v4781)
  t130 = (v4789 >> 0x18)
  t131 = (v4798 >> 0x17)
  t132 = zext<?>(v4809)
  t133 = concat(0x0, ((v4826 == 1) ? 0x1 : 0x0))
  t134 = concat(0x0, (((~(v4843) & ~(v4847)) == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v4851)
  t136 = zext<?>(v4862)
  t137 = zext<?>(v4867)
  t138 = zext<?>(v4876)
  t139 = (v4877 << 0x18)
  t140 = (v4782 | v4887)
  t141 = zext<?>(v4903)
  t142 = zext<?>(v4911)
  t143 = (v4800 >> 0x30)
  t144 = (v4919 >> 0x2f)
  t145 = zext<?>(v4935)
  t146 = concat(0x0, ((v4952 == 1) ? 0x1 : 0x0))
  t147 = concat(0x0, ((v4972 == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v4976)
  t149 = zext<?>(v4984)
  t150 = zext<?>(v4999)
  t151 = concat(0x0, ((v5005 == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v5009)
  t153 = concat(0x0, (((~(v5026) & ~(v5030)) == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v5049)
  t155 = zext<?>(v5057)
  t156 = zext<?>(v5065)
  t157 = zext<?>(v5074)
  t158 = zext<?>(v5083)
  t159 = (v5084 << 0x30)
  t160 = (v4894 & v5099)
  t161 = (v5101 | v5092)
  t162 = (v5126 - v5108)
  t163 = (v5163 + 0x18)
  t164 = (v5165 & v5173)
  t165 = zext<?>(v5192)
  t166 = (v5193 << 0x27)
  t167 = (v5201 | v5175)
  t168 = (v3094 - v5208)
  t169 = (v5208 - v5034)
  t170 = (v5215 * v4245)
  t171 = (v5231 + v5223)
  t172 = (v5650 | v4245)
  t173 = (v5657 * v5341)
  t174 = (v5686 + v5664)
  t175 = (v6275 ^ v6271)
  t176 = (v6277 * v6271)
  t177 = (v6288 >> 0x3c)
  t178 = (v6297 >> 0x20)
  t179 = (v6299 >> (zext<64>(extract<7:0>(v6290)) & 0x3f))
  t180 = (v6306 ^ v6284)
  t181 = (v6321 * v6271)
  t182 = (v6334 ^ v6332)
  t183 = (v6336 * v6332)
  t184 = (v6347 >> 0x3c)
  t185 = (v6356 >> 0x20)
  t186 = (v6358 >> (zext<64>(extract<7:0>(v6349)) & 0x3f))
  t187 = (v6365 ^ v6343)
  t188 = (v6372 * v6332)
  t189 = (v6379 ^ v6328)
  t190 = (v6390 ^ v6383)
  t191 = (v6401 ^ v6399)
  t192 = (v6403 * v6399)
  t193 = (v6414 >> 0x3c)
  t194 = (v6423 >> 0x20)
  t195 = (v6425 >> (zext<64>(extract<7:0>(v6416)) & 0x3f))
  t196 = (v6432 ^ v6410)
  t197 = (v6439 * v6399)
  t198 = (v6446 ^ v6328)
  t199 = (v6457 ^ v6450)
  t200 = (v6459 | v6392)
  t201 = concat(0x0, ((v6505 == 1) ? 0x1 : 0x0))
  t202 = (v6511 ^ v6509)
  t203 = (v6513 * v6509)
  t204 = (v6524 >> 0x3c)
  t205 = (v6533 >> 0x20)
  t206 = (v6535 >> (zext<64>(extract<7:0>(v6526)) & 0x3f))
  t207 = (v6542 ^ v6520)
  t208 = (v6564 * v6509)
  t209 = (v6571 ^ v6328)
  t210 = concat(0x0, ((v6599 == 1) ? 0x1 : 0x0))
  t211 = (v6629 ^ v6627)
  t212 = (v6631 * v6627)
  t213 = (v6642 >> 0x3c)
  t214 = (v6651 >> 0x20)
  t215 = (v6653 >> (zext<64>(extract<7:0>(v6644)) & 0x3f))
  t216 = (v6660 ^ v6638)
  t217 = (v6667 * v6627)
  t218 = (v6674 ^ v6328)
  t219 = (v6704 - v6696)
  t220 = (v6714 + v6706)
  t221 = (v6735 ^ v6733)
  t222 = (v6737 * v6733)
  t223 = (v6748 >> 0x3c)
  t224 = (v6757 >> 0x20)
  t225 = (v6759 >> (zext<64>(extract<7:0>(v6750)) & 0x3f))
  t226 = (v6766 ^ v6744)
  t227 = (v6773 * v6733)
  t228 = (v6780 ^ v3353)
  t229 = zext<?>(v6824)
  t230 = zext<?>(v6834)
  t231 = zext<?>(v6842)
  t232 = zext<?>(v6845)
  t233 = zext<?>(v6866)
  t234 = zext<?>(v6869)
  t235 = (v6897 ^ v6895)
  t236 = (v6899 * v6895)
  t237 = (v6910 >> 0x3c)
  t238 = (v6919 >> 0x20)
  t239 = (v6921 >> (zext<64>(extract<7:0>(v6912)) & 0x3f))
  t240 = (v6928 ^ v6906)
  t241 = (v6935 * v6895)
  t242 = (v6942 ^ v3981)
  t243 = (v6959 - v6957)
  t244 = (v6980 + v6972)
  t245 = (v6972 + v7011)
  t246 = (v7035 + v7027)
  t247 = zext<?>(v7065)
  t248 = (v7011 + v6784)
  t249 = (v7157 + v7175)
  t250 = (v7220 + v7212)
  t251 = (v7468 - v7410)
  t252 = (v7491 + v7410)
  t253 = (v7419 - v7495)
  t254 = (v7505 + v7497)
  t255 = (v7481 - v7523)
  t256 = (v7541 * v2988)
  t257 = (v7543 - v7495)
  t258 = zext<?>(v7710)
  t259 = (v7713 - v7711)
  t260 = (v7723 * v7725)
  t261 = (v7784 + v7711)
  t262 = (v7539 * v7901)
  t263 = (v7974 - v7739)
  t264 = (v8021 - v8023)
  t265 = (v8033 + v8023)
  t266 = (v8058 * v8056)
  t267 = (v8089 - v8091)
  t268 = -(v8091)
  t269 = (v8091 + v8101)
  t270 = (v8107 - v8101)
  t271 = (v8093 - v8101)
  t272 = (v8190 - v8188)
  t273 = (v8200 + v8192)
  t274 = (v8234 + v6784)
  t275 = (v8260 + v7175)
  t276 = (v8290 + v8282)
  t277 = (v10934 - v10927)
  t278 = (v10944 + v10936)
  t279 = (v10985 + v10979)
  t280 = concat(extract<63:8>(v10993), 0x1)
  t281 = zext<?>(v11883)
  t282 = zext<?>(v12094)
  t283 = zext<?>(v12155)
  t284 = zext<?>(v12486)
  t285 = zext<?>(v12577)
  t286 = (v13871 * v13752)
  t287 = zext<?>(v13896)
  t288 = zext<?>(v13899)
  t289 = zext<?>(v13907)
  t290 = zext<?>(v13910)
  t291 = (v13938 >> 0x1b)
  t292 = zext<?>(v13947)
  t293 = zext<?>(v13950)
  t294 = zext<?>(v13983)
  t295 = zext<?>(v13992)
  t296 = (v13984 << 0x1b)
  t297 = (v13911 | v14000)
  t298 = (v13879 >> 0x36)
  t299 = zext<?>(v14028)
  t300 = (v14092 & v14007)
  t301 = (v14084 << 0x36)
  t302 = (v14094 | v14101)
  t303 = (v14117 ^ v14115)
  t304 = (v14119 * v14115)
  t305 = (v14130 >> 0x3c)
  t306 = (v14139 >> 0x20)
  t307 = (v14141 >> (zext<64>(extract<7:0>(v14132)) & 0x3f))
  t308 = (v14148 ^ v14126)
  t309 = (v14164 ^ v14162)
  t310 = (v14166 * v14162)
  t311 = (v14177 >> 0x3c)
  t312 = (v14186 >> 0x20)
  t313 = (v14188 >> (zext<64>(extract<7:0>(v14179)) & 0x3f))
  t314 = (v14155 * v14115)
  t315 = (v14195 ^ v14173)
  t316 = (v14206 * v14162)
  t317 = (v14213 ^ v14202)
  t318 = (v14224 ^ v14217)
  t319 = concat(0x0, ((v14238 == 0) ? 0x1 : 0x0))
  t320 = (v14255 ^ v14253)
  t321 = (v14257 * v14253)
  t322 = (v14268 >> 0x3c)
  t323 = (v14277 >> 0x20)
  t324 = (v14279 >> (zext<64>(extract<7:0>(v14270)) & 0x3f))
  t325 = (v14286 ^ v14264)
  t326 = (v14293 * v14253)
  t327 = (v14300 ^ v14202)
  t328 = (v14311 ^ v14304)
  t329 = concat(0x0, ((v14325 == 0) ? 0x1 : 0x0))
  t330 = (v14320 | v14233)
  t331 = concat(0x0, ((v14352 == 1) ? 0x1 : 0x0))
  t332 = (v14358 ^ v14356)
  t333 = (v14360 * v14356)
  t334 = (v14371 >> 0x3c)
  t335 = (v14380 >> 0x20)
  t336 = (v14382 >> (zext<64>(extract<7:0>(v14373)) & 0x3f))
  t337 = (v14389 ^ v14367)
  t338 = (v14396 * v14356)
  t339 = (v14403 ^ v14202)
  t340 = concat(0x0, ((v14429 == 0) ? 0x1 : 0x0))
  t341 = concat(0x0, ((v14429 == 1) ? 0x1 : 0x0))
  t342 = zext<?>(v14448)
  t343 = (v13852 * v14449)
  t344 = (v14485 - v14456)
  t345 = (v14456 + v13832)
  t346 = (v14541 * v14460)
  t347 = (v13832 + v14549)
  t348 = (v14477 - v14549)
  t349 = (v14108 ^ v15018)
  t350 = (v15020 * v15018)
  t351 = (v15031 >> 0x3c)
  t352 = (v15040 >> 0x20)
  t353 = (v15042 >> (zext<64>(extract<7:0>(v15033)) & 0x3f))
  t354 = (v15049 ^ v15027)
  t355 = (v15056 * v15018)
  t356 = (v15063 ^ v14202)
  t357 = (v15124 + v15076)
  t358 = (v15770 + v15067)
  t359 = (v16019 | v14327)
  t360 = (v16028 | v14431)
  t361 = (v16021 | v16030)
  t362 = (v16048 * v15993)
  t363 = -(v16097)
  t364 = (v16195 + v16172)
  t365 = (v16233 + v16225)
  t366 = (v16461 | v16526)
  t367 = (v16528 | v16030)
  t368 = concat(0x0, (((v14429 == 0) ? 0x1 : 0x0) | ((v14325 == 0) ? 0x1 : 0x0)))
  t369 = concat(0x0, (((v14238 == 0) ? 0x1 : 0x0) | 0x1))
  t370 = concat(0x0, ((((v14238 == 0) ? 0x1 : 0x0) | 0x1) | (((v14429 == 0) ? 0x1 : 0x0) | ((v14325 == 0) ? 0x1 : 0x0))))
  t371 = concat(0x0, (((((v14238 == 0) ? 0x1 : 0x0) | 0x1) | (((v14429 == 0) ? 0x1 : 0x0) | ((v14325 == 0) ? 0x1 : 0x0))) & 0xf7))
  t372 = zext<?>(v16666)
  t373 = extract<63:56>(v2048)
  t374 = extract<55:48>(v2048)
  t375 = extract<47:40>(v2048)
  t376 = extract<39:32>(v2048)
  t377 = extract<31:24>(v2048)
  t378 = extract<23:16>(v2048)
  t379 = extract<15:8>(v2048)
  t380 = extract<63:56>(v2050)
  t381 = extract<55:48>(v2050)
  t382 = extract<47:40>(v2050)
  t383 = extract<39:32>(v2050)
  t384 = extract<31:24>(v2050)
  t385 = extract<23:16>(v2050)
  t386 = extract<15:8>(v2050)
  t387 = extract<63:56>(v2054)
  t388 = extract<55:48>(v2054)
  t389 = extract<47:40>(v2054)
  t390 = extract<39:32>(v2054)
  t391 = extract<31:24>(v2054)
  t392 = extract<23:16>(v2054)
  t393 = extract<15:8>(v2054)
  t394 = extract<63:56>(v2058)
  t395 = extract<55:48>(v2058)
  t396 = extract<47:40>(v2058)
  t397 = extract<39:32>(v2058)
  t398 = extract<31:24>(v2058)
  t399 = extract<23:16>(v2058)
  t400 = extract<15:8>(v2058)
  t401 = extract<63:56>(v2056)
  t402 = extract<55:48>(v2056)
  t403 = extract<47:40>(v2056)
  t404 = extract<39:32>(v2056)
  t405 = extract<31:24>(v2056)
  t406 = extract<23:16>(v2056)
  t407 = extract<15:8>(v2056)
  t408 = extract<63:56>(v2051)
  t409 = extract<55:48>(v2051)
  t410 = extract<47:40>(v2051)
  t411 = extract<39:32>(v2051)
  t412 = extract<31:24>(v2051)
  t413 = extract<23:16>(v2051)
  t414 = extract<15:8>(v2051)
  t415 = extract<63:56>(v2053)
  t416 = extract<55:48>(v2053)
  t417 = extract<47:40>(v2053)
  t418 = extract<39:32>(v2053)
  t419 = extract<31:24>(v2053)
  t420 = extract<23:16>(v2053)
  t421 = extract<15:8>(v2053)
  t422 = extract<63:56>(v2055)
  t423 = extract<55:48>(v2055)
  t424 = extract<47:40>(v2055)
  t425 = extract<39:32>(v2055)
  t426 = extract<31:24>(v2055)
  t427 = extract<23:16>(v2055)
  t428 = extract<15:8>(v2055)
  t429 = extract<63:56>(v2057)
  t430 = extract<55:48>(v2057)
  t431 = extract<47:40>(v2057)
  t432 = extract<39:32>(v2057)
  t433 = extract<31:24>(v2057)
  t434 = extract<23:16>(v2057)
  t435 = extract<15:8>(v2057)
  t436 = extract<63:56>(v2403)
  t437 = extract<55:48>(v2403)
  t438 = extract<47:40>(v2403)
  t439 = extract<39:32>(v2403)
  t440 = extract<31:24>(v2403)
  t441 = extract<23:16>(v2403)
  t442 = extract<15:8>(v2403)
  t443 = extract<63:56>(v2059)
  t444 = extract<55:48>(v2059)
  t445 = extract<47:40>(v2059)
  t446 = extract<39:32>(v2059)
  t447 = extract<31:24>(v2059)
  t448 = extract<23:16>(v2059)
  t449 = extract<15:8>(v2059)
  t450 = extract<63:56>(v2049)
  t451 = extract<55:48>(v2049)
  t452 = extract<47:40>(v2049)
  t453 = extract<39:32>(v2049)
  t454 = extract<31:24>(v2049)
  t455 = extract<23:16>(v2049)
  t456 = extract<15:8>(v2049)
  t457 = extract<63:56>(v2805)
  t458 = extract<55:48>(v2805)
  t459 = extract<47:40>(v2805)
  t460 = extract<39:32>(v2805)
  t461 = extract<31:24>(v2805)
  t462 = extract<23:16>(v2805)
  t463 = extract<15:8>(v2805)
  t464 = extract<63:56>(v2869)
  t465 = extract<55:48>(v2869)
  t466 = extract<47:40>(v2869)
  t467 = extract<39:32>(v2869)
  t468 = extract<31:24>(v2869)
  t469 = extract<23:16>(v2869)
  t470 = extract<15:8>(v2869)
  t471 = extract<63:56>(v2898)
  t472 = extract<55:48>(v2898)
  t473 = extract<47:40>(v2898)
  t474 = extract<39:32>(v2898)
  t475 = extract<31:24>(v2898)
  t476 = extract<23:16>(v2898)
  t477 = extract<15:8>(v2898)
  t478 = (v2889 - v2869)
  t479 = (extract<31:0>(v2898) + zext<?>(v2918))
  t480 = extract<63:56>(v2933)
  t481 = extract<55:48>(v2933)
  t482 = extract<47:40>(v2933)
  t483 = extract<39:32>(v2933)
  t484 = extract<31:24>(v2933)
  t485 = extract<23:16>(v2933)
  t486 = extract<15:8>(v2933)
  t487 = extract<63:56>(v2988)
  t488 = extract<55:48>(v2988)
  t489 = extract<47:40>(v2988)
  t490 = extract<39:32>(v2988)
  t491 = extract<31:24>(v2988)
  t492 = extract<23:16>(v2988)
  t493 = extract<15:8>(v2988)
  t494 = extract<63:56>(v3040)
  t495 = extract<55:48>(v3040)
  t496 = extract<47:40>(v3040)
  t497 = extract<39:32>(v3040)
  t498 = extract<31:24>(v3040)
  t499 = extract<23:16>(v3040)
  t500 = extract<15:8>(v3040)
  t501 = extract<63:56>(v3053)
  t502 = extract<55:48>(v3053)
  t503 = extract<47:40>(v3053)
  t504 = extract<39:32>(v3053)
  t505 = extract<31:24>(v3053)
  t506 = extract<23:16>(v3053)
  t507 = extract<15:8>(v3053)
  t508 = extract<63:56>(v3066)
  t509 = extract<55:48>(v3066)
  t510 = extract<47:40>(v3066)
  t511 = extract<39:32>(v3066)
  t512 = extract<31:24>(v3066)
  t513 = extract<23:16>(v3066)
  t514 = extract<15:8>(v3066)
  t515 = extract<63:56>(v3079)
  t516 = extract<55:48>(v3079)
  t517 = extract<47:40>(v3079)
  t518 = extract<39:32>(v3079)
  t519 = extract<31:24>(v3079)
  t520 = extract<23:16>(v3079)
  t521 = extract<15:8>(v3079)
  t522 = extract<63:56>(v3120)
  t523 = extract<55:48>(v3120)
  t524 = extract<47:40>(v3120)
  t525 = extract<39:32>(v3120)
  t526 = extract<31:24>(v3120)
  t527 = extract<23:16>(v3120)
  t528 = extract<15:8>(v3120)
  t529 = (v3178 - v3145)
  t530 = zext<?>(v3187)
  t531 = (v3145 - 0x1)
  t532 = ((v3193 + 0xffffffff) + zext<?>(v3204))
  t533 = (v3210 - extract<31:0>(v3171))
  t534 = extract<63:56>(v3364)
  t535 = extract<55:48>(v3364)
  t536 = extract<47:40>(v3364)
  t537 = extract<39:32>(v3364)
  t538 = extract<31:24>(v3364)
  t539 = extract<23:16>(v3364)
  t540 = extract<15:8>(v3364)
  t541 = extract<63:56>(v3293)
  t542 = extract<55:48>(v3293)
  t543 = extract<47:40>(v3293)
  t544 = extract<39:32>(v3293)
  t545 = extract<31:24>(v3293)
  t546 = extract<23:16>(v3293)
  t547 = extract<15:8>(v3293)
  t548 = extract<63:56>(v3353)
  t549 = extract<55:48>(v3353)
  t550 = extract<47:40>(v3353)
  t551 = extract<39:32>(v3353)
  t552 = extract<31:24>(v3353)
  t553 = extract<23:16>(v3353)
  t554 = extract<15:8>(v3353)
  t555 = extract<31:0>(v3484)
  t556 = (v3486 & extract<31:0>(v3382))
  t557 = extract<31:24>(v3529)
  t558 = extract<23:16>(v3529)
  t559 = extract<15:8>(v3529)
  t560 = (v3529 & extract<31:0>(v3573))
  t561 = extract<63:56>(v2863)
  t562 = extract<55:48>(v2863)
  t563 = extract<47:40>(v2863)
  t564 = extract<39:32>(v2863)
  t565 = extract<31:24>(v2863)
  t566 = extract<23:16>(v2863)
  t567 = extract<15:8>(v2863)
  t568 = (v3803 - 0x1)
  t569 = (0xffffffff + zext<?>(v3819))
  t570 = (v3825 - extract<31:0>(v2898))
  t571 = (v3843 - v3803)
  t572 = (v3834 + zext<?>(v3852))
  t573 = extract<31:0>(v4008)
  t574 = extract<63:56>(v3885)
  t575 = extract<55:48>(v3885)
  t576 = extract<47:40>(v3885)
  t577 = extract<39:32>(v3885)
  t578 = extract<31:24>(v3885)
  t579 = extract<23:16>(v3885)
  t580 = extract<15:8>(v3885)
  t581 = extract<63:56>(v3981)
  t582 = extract<55:48>(v3981)
  t583 = extract<47:40>(v3981)
  t584 = extract<39:32>(v3981)
  t585 = extract<31:24>(v3981)
  t586 = extract<23:16>(v3981)
  t587 = extract<15:8>(v3981)
  t588 = ((v4111 == 1) ? 0x1 : 0x0)
  t589 = extract<31:0>(v4113)
  t590 = extract<31:0>(v4194)
  t591 = extract<31:0>(v4725)
  t592 = (v4727 & 0x209422)
  t593 = (v4730 + v4730)
  t594 = extract<31:0>((v4725 + v4723))
  t595 = (v4747 & 0xffffff)
  t596 = -(v4738)
  t597 = extract<31:0>((v4725 + v4761))
  t598 = (v4769 + 0x209422)
  t599 = (v4772 & 0xffffff)
  t600 = (extract<31:0>(v4802) & 0x218cb8)
  t601 = (v4752 - 0x209422)
  t602 = (v4781 - v4752)
  t603 = (extract<31:0>(v4791) + extract<31:0>(v4832))
  t604 = extract<31:0>((v4852 + v4860))
  t605 = (v4862 - v4809)
  t606 = (v4867 - extract<31:0>(v4849))
  t607 = (v4862 & 0xffffff)
  t608 = (v4876 & 0xffffff)
  t609 = (extract<31:0>(v4928) & 0x7e0a)
  t610 = (v4903 - 0x10c65c)
  t611 = (v4851 & 0xffffff)
  t612 = (extract<31:0>(v4974) & extract<31:0>(v4832))
  t613 = (v4976 | extract<31:0>(v4958))
  t614 = (v4809 | extract<31:0>(v4849))
  t615 = (extract<31:0>(v5007) & extract<31:0>(v4849))
  t616 = (v4911 - v4903)
  t617 = (extract<31:0>(v5047) | v5009)
  t618 = (v5049 | v4935)
  t619 = (v4984 + extract<31:0>(v4921))
  t620 = (v5065 - v5057)
  t621 = (v5074 + 0x3f05)
  t622 = extract<63:56>(v5108)
  t623 = extract<55:48>(v5108)
  t624 = extract<47:40>(v5108)
  t625 = extract<39:32>(v5108)
  t626 = extract<31:24>(v5108)
  t627 = extract<23:16>(v5108)
  t628 = extract<15:8>(v5108)
  t629 = extract<63:56>(v5142)
  t630 = extract<55:48>(v5142)
  t631 = extract<47:40>(v5142)
  t632 = extract<39:32>(v5142)
  t633 = extract<31:24>(v5142)
  t634 = extract<23:16>(v5142)
  t635 = extract<15:8>(v5142)
  t636 = (v5175 - v2869)
  t637 = (extract<31:0>(v5190) + zext<?>(v5184))
  t638 = (v6584 - v6591)
  t639 = extract<63:56>(v6678)
  t640 = extract<55:48>(v6678)
  t641 = extract<47:40>(v6678)
  t642 = extract<39:32>(v6678)
  t643 = extract<31:24>(v6678)
  t644 = extract<23:16>(v6678)
  t645 = extract<15:8>(v6678)
  t646 = (extract<31:0>(v6802) & v6824)
  t647 = (v6834 & v6842)
  t648 = extract<63:56>(v6846)
  t649 = extract<55:48>(v6846)
  t650 = extract<47:40>(v6846)
  t651 = extract<39:32>(v6846)
  t652 = extract<31:24>(v6845)
  t653 = extract<23:16>(v6845)
  t654 = extract<15:8>(v6845)
  t655 = (v6842 & v6866)
  t656 = extract<63:56>(v6784)
  t657 = extract<55:48>(v6784)
  t658 = extract<47:40>(v6784)
  t659 = extract<39:32>(v6784)
  t660 = extract<31:24>(v6784)
  t661 = extract<23:16>(v6784)
  t662 = extract<15:8>(v6784)
  t663 = (v6845 & v6866)
  t664 = extract<63:56>(v7175)
  t665 = extract<55:48>(v7175)
  t666 = extract<47:40>(v7175)
  t667 = extract<39:32>(v7175)
  t668 = extract<31:24>(v7175)
  t669 = extract<23:16>(v7175)
  t670 = extract<15:8>(v7175)
  t671 = extract<63:56>(v7678)
  t672 = extract<55:48>(v7678)
  t673 = extract<47:40>(v7678)
  t674 = extract<39:32>(v7678)
  t675 = extract<31:24>(v7678)
  t676 = extract<23:16>(v7678)
  t677 = extract<15:8>(v7678)
  t678 = extract<31:0>(v2863)
  t679 = extract<63:56>(v7788)
  t680 = extract<55:48>(v7788)
  t681 = extract<47:40>(v7788)
  t682 = extract<39:32>(v7788)
  t683 = extract<31:24>(v7788)
  t684 = extract<23:16>(v7788)
  t685 = extract<15:8>(v7788)
  t686 = extract<63:56>(v7911)
  t687 = extract<55:48>(v7911)
  t688 = extract<47:40>(v7911)
  t689 = extract<39:32>(v7911)
  t690 = extract<31:24>(v7911)
  t691 = extract<23:16>(v7911)
  t692 = extract<15:8>(v7911)
  t693 = extract<63:56>(v8002)
  t694 = extract<55:48>(v8002)
  t695 = extract<47:40>(v8002)
  t696 = extract<39:32>(v8002)
  t697 = extract<31:24>(v8002)
  t698 = extract<23:16>(v8002)
  t699 = extract<15:8>(v8002)
  t700 = extract<63:56>(v8037)
  t701 = extract<55:48>(v8037)
  t702 = extract<47:40>(v8037)
  t703 = extract<39:32>(v8037)
  t704 = extract<31:24>(v8037)
  t705 = extract<23:16>(v8037)
  t706 = extract<15:8>(v8037)
  t707 = extract<63:56>(v8068)
  t708 = extract<55:48>(v8068)
  t709 = extract<47:40>(v8068)
  t710 = extract<39:32>(v8068)
  t711 = extract<31:24>(v8068)
  t712 = extract<23:16>(v8068)
  t713 = extract<15:8>(v8068)
  t714 = extract<63:56>(v8167)
  t715 = extract<55:48>(v8167)
  t716 = extract<47:40>(v8167)
  t717 = extract<39:32>(v8167)
  t718 = extract<31:24>(v8167)
  t719 = extract<23:16>(v8167)
  t720 = extract<15:8>(v8167)
  t721 = extract<63:56>(v8529)
  t722 = extract<55:48>(v8529)
  t723 = extract<47:40>(v8529)
  t724 = extract<39:32>(v8529)
  t725 = extract<31:24>(v8529)
  t726 = extract<23:16>(v8529)
  t727 = extract<15:8>(v8529)
  t728 = extract<63:56>(v8569)
  t729 = extract<55:48>(v8569)
  t730 = extract<47:40>(v8569)
  t731 = extract<39:32>(v8569)
  t732 = extract<31:24>(v8569)
  t733 = extract<23:16>(v8569)
  t734 = extract<15:8>(v8569)
  t735 = extract<63:56>(v8743)
  t736 = extract<55:48>(v8743)
  t737 = extract<47:40>(v8743)
  t738 = extract<39:32>(v8743)
  t739 = extract<31:24>(v8743)
  t740 = extract<23:16>(v8743)
  t741 = extract<15:8>(v8743)
  t742 = extract<63:56>(v8756)
  t743 = extract<55:48>(v8756)
  t744 = extract<47:40>(v8756)
  t745 = extract<39:32>(v8756)
  t746 = extract<31:24>(v8756)
  t747 = extract<23:16>(v8756)
  t748 = extract<15:8>(v8756)
  t749 = extract<63:56>(v8808)
  t750 = extract<55:48>(v8808)
  t751 = extract<47:40>(v8808)
  t752 = extract<39:32>(v8808)
  t753 = extract<31:24>(v8808)
  t754 = extract<23:16>(v8808)
  t755 = extract<15:8>(v8808)
  t756 = extract<63:56>(v8821)
  t757 = extract<55:48>(v8821)
  t758 = extract<47:40>(v8821)
  t759 = extract<39:32>(v8821)
  t760 = extract<31:24>(v8821)
  t761 = extract<23:16>(v8821)
  t762 = extract<15:8>(v8821)
  t763 = extract<63:56>(v8834)
  t764 = extract<55:48>(v8834)
  t765 = extract<47:40>(v8834)
  t766 = extract<39:32>(v8834)
  t767 = extract<31:24>(v8834)
  t768 = extract<23:16>(v8834)
  t769 = extract<15:8>(v8834)
  t770 = extract<63:56>(v8847)
  t771 = extract<55:48>(v8847)
  t772 = extract<47:40>(v8847)
  t773 = extract<39:32>(v8847)
  t774 = extract<31:24>(v8847)
  t775 = extract<23:16>(v8847)
  t776 = extract<15:8>(v8847)
  t777 = extract<63:56>(v10993)
  t778 = extract<55:48>(v10993)
  t779 = extract<47:40>(v10993)
  t780 = extract<39:32>(v10993)
  t781 = extract<31:24>(v10993)
  t782 = extract<23:16>(v10993)
  t783 = extract<15:8>(v10993)
  t784 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v8176, v8177, v8178, v8179, v8180, v8181, v8182, v8183)
  t785 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v8011, v8012, v8013, v8014, v8015, v8016, v8017, v8018)
  t786 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v11282, v11283, v11284, v11285, v11286, v11287, v11288, v11289)
  t787 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v7797, v7798, v7799, v7800, v7801, v7802, v7803, v7804)
  t788 = concat(v11036, v11037, v11038, v11039, v11040, v11041, v11042, v11043, v11025, v11026, v11027, v11028, v11029, v11030, v11031, v11032)
  t789 = extract<63:56>(v11793)
  t790 = extract<55:48>(v11793)
  t791 = extract<47:40>(v11793)
  t792 = extract<39:32>(v11793)
  t793 = extract<31:24>(v11793)
  t794 = extract<23:16>(v11793)
  t795 = extract<15:8>(v11793)
  t796 = extract<63:56>(v13627)
  t797 = extract<55:48>(v13627)
  t798 = extract<47:40>(v13627)
  t799 = extract<39:32>(v13627)
  t800 = extract<31:24>(v13627)
  t801 = extract<23:16>(v13627)
  t802 = extract<15:8>(v13627)
  t803 = extract<63:56>(v13642)
  t804 = extract<55:48>(v13642)
  t805 = extract<47:40>(v13642)
  t806 = extract<39:32>(v13642)
  t807 = extract<31:24>(v13642)
  t808 = extract<23:16>(v13642)
  t809 = extract<15:8>(v13642)
  t810 = extract<63:56>(v13672)
  t811 = extract<55:48>(v13672)
  t812 = extract<47:40>(v13672)
  t813 = extract<39:32>(v13672)
  t814 = extract<31:24>(v13672)
  t815 = extract<23:16>(v13672)
  t816 = extract<15:8>(v13672)
  t817 = extract<63:56>(v13700)
  t818 = extract<55:48>(v13700)
  t819 = extract<47:40>(v13700)
  t820 = extract<39:32>(v13700)
  t821 = extract<31:24>(v13700)
  t822 = extract<23:16>(v13700)
  t823 = extract<15:8>(v13700)
  t824 = extract<63:56>(v13752)
  t825 = extract<55:48>(v13752)
  t826 = extract<47:40>(v13752)
  t827 = extract<39:32>(v13752)
  t828 = extract<31:24>(v13752)
  t829 = extract<23:16>(v13752)
  t830 = extract<15:8>(v13752)
  t831 = extract<31:0>(v13879)
  t832 = (v13896 & 0x7ffffff)
  t833 = (v13907 & 0x7ffffff)
  t834 = extract<31:0>(v13940)
  t835 = (v13947 & 0x7ffffff)
  t836 = (0x7ffffff & v13983)
  t837 = extract<31:0>(v14021)
  t838 = (v14407 - v14414)
  t839 = (extract<31:0>(v14446) & extract<31:0>(v14354))
  t840 = extract<63:56>(v14449)
  t841 = extract<55:48>(v14449)
  t842 = extract<47:40>(v14449)
  t843 = extract<39:32>(v14449)
  t844 = extract<31:24>(v14448)
  t845 = extract<23:16>(v14448)
  t846 = extract<15:8>(v14448)
  t847 = extract<63:56>(v16030)
  t848 = extract<55:48>(v16030)
  t849 = extract<47:40>(v16030)
  t850 = extract<39:32>(v16030)
  t851 = extract<31:24>(v16030)
  t852 = extract<23:16>(v16030)
  t853 = extract<15:8>(v16030)
  t854 = extract<63:56>(v16265)
  t855 = extract<55:48>(v16265)
  t856 = extract<47:40>(v16265)
  t857 = extract<39:32>(v16265)
  t858 = extract<31:24>(v16265)
  t859 = extract<23:16>(v16265)
  t860 = extract<15:8>(v16265)
  t861 = extract<63:56>(v16299)
  t862 = extract<55:48>(v16299)
  t863 = extract<47:40>(v16299)
  t864 = extract<39:32>(v16299)
  t865 = extract<31:24>(v16299)
  t866 = extract<23:16>(v16299)
  t867 = extract<15:8>(v16299)
  t868 = extract<63:56>(v16513)
  t869 = extract<55:48>(v16513)
  t870 = extract<47:40>(v16513)
  t871 = extract<39:32>(v16513)
  t872 = extract<31:24>(v16513)
  t873 = extract<23:16>(v16513)
  t874 = extract<15:8>(v16513)
  t875 = (((((v14238 == 0) ? 0x1 : 0x0) | 0x1) | (((v14429 == 0) ? 0x1 : 0x0) | ((v14325 == 0) ? 0x1 : 0x0))) & 0xf7)
  t876 = zext<?>(v16665)
  t877 = extract<63:56>(v16837)
  t878 = extract<55:48>(v16837)
  t879 = extract<47:40>(v16837)
  t880 = extract<39:32>(v16837)
  t881 = extract<31:24>(v16837)
  t882 = extract<23:16>(v16837)
  t883 = extract<15:8>(v16837)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14019ab06: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1413e4d9c: mov rbp, rsp
    rbp = v2770;

    // 0x1413e4da6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1413e4db1: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1413e4dbd: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1413e4ddb: mov rsi, rcx
    rsi = v2848;

    // 0x1413e4de2: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x1413e4df4: mov rdx, r11
    rdx = v2863;

    // 0x1413e4df7: and rdx, r10
    rdx = t1;

    // 0x1413e4dfe: lea rax, [r11 + 8]
    rax = t2;

    // 0x1413e4e02: and rax, r10
    rax = t3;

    // 0x1413e4e05: mov rcx, r11
    rcx = v2863;

    // 0x1413e4e08: shr rcx, 0x27
    rcx = t4;

    // 0x1413e4e13: adc ecx, 0
    rcx = t5;

    // 0x1413e4e16: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1413e4e22: shl rcx, 0x27
    rcx = t6;

    // 0x1413e4e2d: sub rax, rdx
    rax = t7;

    // 0x1413e4e30: add rax, rcx
    rax = t8;

    // 0x1413e4e40: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1413e4e4f: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1413e4e5b: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1413e4e67: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1413e4e73: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1413e4e82: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1413e4e91: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1413e4ea0: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1413e4eba: mov r9, r13
    r9 = v3094;

    // 0x1413e4ec0: mov rdx, r11
    rdx = v2863;

    // 0x1413e4ec3: sub rdx, r13
    rdx = t9;

    // 0x1413e4ed4: imul r8, rsi
    r8 = t10;

    // 0x1413e4edc: mov rax, r8
    rax = v3120;

    // 0x1413e4edf: neg rax
    rax = t11;

    // 0x1413e4ee2: and rax, r10
    rax = t12;

    // 0x1413e4ee5: mov rcx, rdi
    rcx = v3092;

    // 0x1413e4ee8: sub rcx, r8
    rcx = t13;

    // 0x1413e4eef: mov rsi, r8
    rsi = v3120;

    // 0x1413e4ef2: shr rsi, 0x27
    rsi = t14;

    // 0x1413e4ef6: and rcx, r10
    rcx = t15;

    // 0x1413e4efc: adc edi, 0
    rdi = t16;

    // 0x1413e4f03: adc edi, -1
    rdi = t17;

    // 0x1413e4f06: sub edi, esi
    rdi = t18;

    // 0x1413e4f08: shl rdi, 0x27
    rdi = t19;

    // 0x1413e4f0c: or rdi, rcx
    rdi = t20;

    // 0x1413e4f19: mov r10, rdi
    r10 = v3235;

    // 0x1413e4f1c: xor rdi, rax
    rdi = t21;

    // 0x1413e4f1f: imul rdi, rax
    rdi = t22;

    // 0x1413e4f23: mov rcx, rdi
    rcx = v3253;

    // 0x1413e4f26: shr rcx, 0x3c
    rcx = t23;

    // 0x1413e4f2a: mov rsi, rdi
    rsi = v3253;

    // 0x1413e4f2d: shr rsi, 0x20
    rsi = t24;

    // 0x1413e4f31: shr rsi, cl
    rsi = t25;

    // 0x1413e4f34: xor rsi, rdi
    rsi = t26;

    // 0x1413e4f41: mov r8, r10
    r8 = v3244;

    // 0x1413e4f44: mov rbx, r10
    rbx = v3244;

    // 0x1413e4f47: xor r8, rdi
    r8 = t27;

    // 0x1413e4f4a: imul r8, rdi
    r8 = t28;

    // 0x1413e4f4e: mov rcx, r8
    rcx = v3302;

    // 0x1413e4f51: shr rcx, 0x3c
    rcx = t29;

    // 0x1413e4f55: mov r10, r8
    r10 = v3302;

    // 0x1413e4f58: shr r10, 0x20
    r10 = t30;

    // 0x1413e4f5c: shr r10, cl
    r10 = t31;

    // 0x1413e4f5f: imul rsi, rax
    rsi = t32;

    // 0x1413e4f63: xor r10, r8
    r10 = t33;

    // 0x1413e4f66: imul r10, rdi
    r10 = t34;

    // 0x1413e4f6a: xor rsi, r10
    rsi = t35;

    // 0x1413e4f6d: mov r14, r10
    r14 = v3342;

    // 0x1413e4f7c: xor rcx, rsi
    rcx = t36;

    // 0x1413e4f83: sete al
    rax = t37;

    // 0x1413e4f90: mov rdi, rbx
    rdi = v3293;

    // 0x1413e4f93: mov r15, rbx
    r15 = v3293;

    // 0x1413e4f9d: xor rdi, rsi
    rdi = t38;

    // 0x1413e4fa0: imul rdi, rsi
    rdi = t39;

    // 0x1413e4fa4: mov rcx, rdi
    rcx = v3408;

    // 0x1413e4fa7: shr rcx, 0x3c
    rcx = t40;

    // 0x1413e4fab: mov r10, rdi
    r10 = v3408;

    // 0x1413e4fae: shr r10, 0x20
    r10 = t41;

    // 0x1413e4fb2: shr r10, cl
    r10 = t42;

    // 0x1413e4fb5: xor r10, rdi
    r10 = t43;

    // 0x1413e4fb8: imul r10, rsi
    r10 = t44;

    // 0x1413e4fbc: xor r10, r14
    r10 = t45;

    // 0x1413e4fbf: mov rsi, r14
    rsi = v3353;

    // 0x1413e4fd2: xor rbx, r10
    rbx = t46;

    // 0x1413e4fd5: sete cl
    rcx = t47;

    // 0x1413e4fd8: mov r14d, ecx
    r14 = t48;

    // 0x1413e4fe5: mov rdi, r15
    rdi = v3388;

    // 0x1413e4fe8: xor rdi, r8
    rdi = t49;

    // 0x1413e4feb: imul rdi, r8
    rdi = t50;

    // 0x1413e4fef: mov rcx, rdi
    rcx = v3500;

    // 0x1413e4ff2: shr rcx, 0x3c
    rcx = t51;

    // 0x1413e4ff6: mov r10, rdi
    r10 = v3500;

    // 0x1413e4ff9: shr r10, 0x20
    r10 = t52;

    // 0x1413e4ffd: shr r10, cl
    r10 = t53;

    // 0x1413e5000: and r14d, eax
    r14 = t54;

    // 0x1413e5007: xor r10, rdi
    r10 = t55;

    // 0x1413e500a: imul r10, r8
    r10 = t56;

    // 0x1413e500e: xor r10, rsi
    r10 = t57;

    // 0x1413e501b: xor rax, r10
    rax = t58;

    // 0x1413e5023: sete sil
    rsi = t59;

    // 0x1413e502b: mov ecx, r14d
    rcx = t54;

    // 0x1413e502e: and ecx, esi
    rcx = t60;

    // 0x1413e5030: imul rdx, rcx
    rdx = t61;

    // 0x1413e5034: add rdx, r9
    rdx = t62;

    // 0x1413e5037: mov r8, qword ptr [rbp - 0x10]
    r8 = v2848;

    // 0x1413e5051: mov rdi, rdx
    rdi = v3616;

    // 0x1413e5074: or rdi, rdx
    rdi = v3648;

    // 0x1413e5077: mov rdx, rdi
    rdx = v3678;

    // 0x1413e507d: imul rdx, rcx
    rdx = t63;

    // 0x1413e5081: add rdx, r9
    rdx = t64;

    // 0x1413e5099: mov rcx, r13
    rcx = v3094;

    // 0x1413e50bc: mov rcx, r8
    rcx = v3770;

    // 0x1413e50bf: mov rdx, r11
    rdx = v2863;

    // 0x1413e50c9: sub rcx, r11
    rcx = t65;

    // 0x1413e50cc: neg rdx
    rdx = t66;

    // 0x1413e50cf: and rdx, r14
    rdx = t67;

    // 0x1413e50da: adc r8d, -1
    r8 = t68;

    // 0x1413e50de: sub r8d, dword ptr [rbp - 0x38]
    r8 = t69;

    // 0x1413e50e2: and rcx, r14
    rcx = t70;

    // 0x1413e50e8: adc r8d, 0
    r8 = t71;

    // 0x1413e50ec: shl r8, 0x27
    r8 = t72;

    // 0x1413e50f0: or r8, rcx
    r8 = t73;

    // 0x1413e50fd: mov r10, r8
    r10 = v3874;

    // 0x1413e5100: mov r14, r8
    r14 = v3874;

    // 0x1413e5103: xor r10, rdx
    r10 = t74;

    // 0x1413e5106: imul r10, rdx
    r10 = t75;

    // 0x1413e510a: mov rcx, r10
    rcx = v3894;

    // 0x1413e510d: shr rcx, 0x3c
    rcx = t76;

    // 0x1413e5111: mov r9, r10
    r9 = v3894;

    // 0x1413e5114: shr r9, 0x20
    r9 = t77;

    // 0x1413e5118: shr r9, cl
    r9 = t78;

    // 0x1413e511b: xor r9, r10
    r9 = t79;

    // 0x1413e5128: mov r11, r8
    r11 = v3874;

    // 0x1413e512b: xor r11, r10
    r11 = t80;

    // 0x1413e512e: imul r11, r10
    r11 = t81;

    // 0x1413e5132: mov rcx, r11
    rcx = v3941;

    // 0x1413e5135: shr rcx, 0x3c
    rcx = t82;

    // 0x1413e5139: mov r8, r11
    r8 = v3941;

    // 0x1413e513c: shr r8, 0x20
    r8 = t83;

    // 0x1413e5140: shr r8, cl
    r8 = t84;

    // 0x1413e5143: imul r9, rdx
    r9 = t85;

    // 0x1413e5147: xor r8, r11
    r8 = t86;

    // 0x1413e514a: imul r8, r10
    r8 = t87;

    // 0x1413e514e: xor r9, r8
    r9 = t88;

    // 0x1413e515d: xor rdx, r9
    rdx = t89;

    // 0x1413e5160: sete cl
    rcx = t90;

    // 0x1413e5174: mov r10, r14
    r10 = v3885;

    // 0x1413e5177: xor r10, r9
    r10 = t91;

    // 0x1413e517a: imul r10, r9
    r10 = t92;

    // 0x1413e517e: mov rcx, r10
    rcx = v4039;

    // 0x1413e5181: shr rcx, 0x3c
    rcx = t93;

    // 0x1413e5185: mov r11, r10
    r11 = v4039;

    // 0x1413e5188: shr r11, 0x20
    r11 = t94;

    // 0x1413e518c: shr r11, cl
    r11 = t95;

    // 0x1413e518f: xor r11, r10
    r11 = t96;

    // 0x1413e5192: imul r11, r9
    r11 = t97;

    // 0x1413e5196: xor r11, r8
    r11 = t98;

    // 0x1413e51ac: xor r9, r11
    r9 = t99;

    // 0x1413e51af: sete cl
    rcx = t100;

    // 0x1413e51c2: xor r14, r10
    r14 = t101;

    // 0x1413e51c5: imul r14, r10
    r14 = t102;

    // 0x1413e51c9: mov rcx, r14
    rcx = v4131;

    // 0x1413e51cc: shr rcx, 0x3c
    rcx = t103;

    // 0x1413e51d0: mov r11, r14
    r11 = v4131;

    // 0x1413e51d3: shr r11, 0x20
    r11 = t104;

    // 0x1413e51d7: shr r11, cl
    r11 = t105;

    // 0x1413e51da: xor r11, r14
    r11 = t106;

    // 0x1413e51dd: imul r11, r10
    r11 = t107;

    // 0x1413e51e1: xor r11, r8
    r11 = t108;

    // 0x1413e51f1: xor rcx, r11
    rcx = t109;

    // 0x1413e51f4: sete r8b
    r8 = t110;

    // 0x1413e51ff: or rax, rbx
    rax = t111;

    // 0x1413e5202: or rax, qword ptr [rbp - 0x20]
    rax = t112;

    // 0x1413e5206: or rax, rdx
    rax = t113;

    // 0x1413e5209: or rax, r9
    rax = t114;

    // 0x1413e520e: or rax, rcx
    rax = t115;

    // 0x1413e5211: setne dl
    rdx = t116;

    // 0x1413e5214: mov r11, qword ptr [rbp - 8]
    r11 = v3001;

    // 0x1413e5218: mov rax, r11
    rax = v4247;

    // 0x1413e5235: imul rsi, rdx
    rsi = t117;

    // 0x1413e5239: mov rbx, rdx
    rbx = v4245;

    // 0x1413e5240: add r12, rsi
    r12 = t118;

    // 0x1413e524d: mov r9, qword ptr [rbp - 0x40]
    r9 = v3027;

    // 0x1413e5251: mov rdx, r9
    rdx = v4306;

    // 0x1413e5254: xor rdx, rax
    rdx = v4304;

    // 0x1413e525b: mov rcx, rdx
    rcx = v4317;

    // 0x1413e5262: mov rsi, rdx
    rsi = v4317;

    // 0x1413e526f: mov r10, rsi
    r10 = v4346;

    // 0x1413e527c: mov r8, r9
    r8 = v4306;

    // 0x1413e527f: xor r8, rsi
    r8 = v4355;

    // 0x1413e5286: mov rcx, r8
    rcx = v4366;

    // 0x1413e528d: mov rdx, r8
    rdx = v4366;

    // 0x1413e52af: mov rsi, r9
    rsi = v4306;

    // 0x1413e52b2: xor rsi, rax
    rsi = v4417;

    // 0x1413e52b9: mov rcx, rsi
    rcx = v4428;

    // 0x1413e52c0: mov r8, rsi
    r8 = v4428;

    // 0x1413e52f5: mov r14, qword ptr [rbp - 0x10]
    r14 = v2848;

    // 0x1413e531a: or rdx, rcx
    rdx = v4459;

    // 0x1413e532a: mov r8, r9
    r8 = v4306;

    // 0x1413e532d: xor r8, rdx
    r8 = v4545;

    // 0x1413e5334: mov rcx, r8
    rcx = v4556;

    // 0x1413e533b: mov r9, r8
    r9 = v4556;

    // 0x1413e536d: mov rax, qword ptr [rbp - 0x30]
    rax = v3729;

    // 0x1413e5374: imul rax, rcx
    rax = v4637;

    // 0x1413e5378: mov rcx, r13
    rcx = v3094;

    // 0x1413e5387: imul rcx, rbx
    rcx = t119;

    // 0x1413e538b: add rsi, rcx
    rsi = t120;

    // 0x1413e5398: add r15, rsi
    r15 = v4703;

    // 0x1413e53a0: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2988;

    // 0x1413e53a7: mov ecx, edi
    rcx = t121;

    // 0x1413e53a9: and ecx, eax
    rcx = t122;

    // 0x1413e53ab: add ecx, ecx
    rcx = t123;

    // 0x1413e53ad: lea ebx, [rdi + rax]
    rbx = t124;

    // 0x1413e53b5: and ebx, edx
    rbx = t125;

    // 0x1413e53b7: neg ecx
    rcx = t126;

    // 0x1413e53b9: lea r11d, [rdi + rcx]
    r11 = t127;

    // 0x1413e53bd: add r11d, 0x209422
    r11 = t128;

    // 0x1413e53c4: and r11d, edx
    r11 = t129;

    // 0x1413e53c7: mov rsi, rdi
    rsi = v4725;

    // 0x1413e53ca: shr rsi, 0x18
    rsi = t130;

    // 0x1413e53ce: mov rdx, rdi
    rdx = v4725;

    // 0x1413e53d1: mov r10, rdi
    r10 = v4725;

    // 0x1413e53d4: shr rdx, 0x17
    rdx = t131;

    // 0x1413e53d8: and edx, 0x218cb8
    rdx = t132;

    // 0x1413e53e3: setb r8b
    r8 = t133;

    // 0x1413e53ec: seta dil
    rdi = t134;

    // 0x1413e53f0: add esi, r8d
    rsi = t135;

    // 0x1413e53f8: lea ecx, [rsi + rax]
    rcx = t136;

    // 0x1413e53fb: mov ebx, ecx
    rbx = t136;

    // 0x1413e53fd: sub ecx, edx
    rcx = t137;

    // 0x1413e53ff: sub ecx, edi
    rcx = t138;

    // 0x1413e5401: mov r9d, ecx
    r9 = t138;

    // 0x1413e5404: shl rcx, 0x18
    rcx = t139;

    // 0x1413e5408: or r11, rcx
    r11 = t140;

    // 0x1413e5410: and ebx, ecx
    rbx = t141;

    // 0x1413e5412: and r9d, ecx
    r9 = t142;

    // 0x1413e5415: mov rcx, r10
    rcx = v4800;

    // 0x1413e5418: shr r10, 0x30
    r10 = t143;

    // 0x1413e541c: shr rcx, 0x2f
    rcx = t144;

    // 0x1413e5420: and ecx, 0x7e0a
    rcx = t145;

    // 0x1413e542b: setb r14b
    r14 = t146;

    // 0x1413e5437: sete al
    rax = t147;

    // 0x1413e543a: and eax, r8d
    rax = t148;

    // 0x1413e543d: or eax, r14d
    rax = t149;

    // 0x1413e5442: or edx, edi
    rdx = t150;

    // 0x1413e5444: sete sil
    rsi = t151;

    // 0x1413e5448: and esi, edi
    rsi = t152;

    // 0x1413e544f: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3616;

    // 0x1413e5461: seta dl
    rdx = t153;

    // 0x1413e5464: or edx, esi
    rdx = t154;

    // 0x1413e5466: or edx, ecx
    rdx = t155;

    // 0x1413e5468: add eax, r10d
    rax = t156;

    // 0x1413e546b: sub eax, edx
    rax = t157;

    // 0x1413e546d: add eax, 0x3f05
    rax = t158;

    // 0x1413e5472: shl rax, 0x30
    rax = t159;

    // 0x1413e5480: and r11, rcx
    r11 = t160;

    // 0x1413e5483: or r11, rax
    r11 = t161;

    // 0x1413e548d: mov rax, qword ptr [rbp - 0x28]
    rax = v3120;

    // 0x1413e5491: sub rax, r11
    rax = t162;

    // 0x1413e5494: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2848;

    // 0x1413e549c: add rax, r11
    rax = v5108;

    // 0x1413e54ad: mov rax, qword ptr [rbp - 0xc0]
    rax = v2863;

    // 0x1413e54b4: add rax, 0x18
    rax = t163;

    // 0x1413e54c2: and rax, rcx
    rax = t164;

    // 0x1413e54c9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2898;

    // 0x1413e54cd: adc ecx, 0
    rcx = t165;

    // 0x1413e54d0: shl rcx, 0x27
    rcx = t166;

    // 0x1413e54d4: or rcx, rax
    rcx = t167;

    // 0x1413e54d7: sub r13, rcx
    r13 = t168;

    // 0x1413e54da: sub rcx, r8
    rcx = t169;

    // 0x1413e54dd: imul r13, qword ptr [rbp - 0x20]
    r13 = t170;

    // 0x1413e54e2: add r13, rcx
    r13 = t171;

    // 0x1413e54e9: mov rsi, qword ptr [r13 + r8]
    rsi = v5032;

    // 0x1413e54f8: mov r13, qword ptr [rbp - 0x18]
    r13 = v2818;

    // 0x1413e54ff: mov rax, qword ptr [rbp - 0x30]
    rax = v3729;

    // 0x1413e5503: mov rcx, rax
    rcx = v5260;

    // 0x1413e5530: mov r10, rsi
    r10 = v5247;

    // 0x1413e5533: xor r10, r9
    r10 = v5299;

    // 0x1413e553a: mov rcx, r10
    rcx = v5310;

    // 0x1413e5541: mov r8, r10
    r8 = v5310;

    // 0x1413e5569: mov r11, rsi
    r11 = v5247;

    // 0x1413e556c: mov rbx, rsi
    rbx = v5247;

    // 0x1413e556f: xor r11, r10
    r11 = v5360;

    // 0x1413e5576: mov rcx, r11
    rcx = v5373;

    // 0x1413e557d: mov rax, r11
    rax = v5373;

    // 0x1413e558e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4617;

    // 0x1413e5595: imul r14, rdi
    r14 = v5274;

    // 0x1413e55bf: mov r10, rbx
    r10 = v5364;

    // 0x1413e55c6: xor r10, r8
    r10 = v5452;

    // 0x1413e55cd: mov rcx, r10
    rcx = v5474;

    // 0x1413e55d4: mov r11, r10
    r11 = v5474;

    // 0x1413e55e8: mov r9, rax
    r9 = v5409;

    // 0x1413e5617: mov r10, rbx
    r10 = v5364;

    // 0x1413e561a: xor r10, rax
    r10 = v5560;

    // 0x1413e5621: mov rcx, r10
    rcx = v5571;

    // 0x1413e5628: mov r11, r10
    r11 = v5571;

    // 0x1413e5662: or rcx, qword ptr [rbp - 0x20]
    rcx = t172;

    // 0x1413e5666: imul rcx, r12
    rcx = t173;

    // 0x1413e567d: add rsi, rcx
    rsi = t174;

    // 0x1413e5680: mov rax, r15
    rax = v5253;

    // 0x1413e568a: mov r15, qword ptr [rbp - 0x10]
    r15 = v2848;

    // 0x1413e5692: add rax, rsi
    rax = v5712;

    // 0x1413e56b3: mov r9, r13
    r9 = v5251;

    // 0x1413e56db: add r13, rdx
    r13 = v5793;

    // 0x1413e56e8: mov rax, qword ptr [rbp - 0x60]
    rax = v2971;

    // 0x1413e56ec: mov r8, rax
    r8 = v5815;

    // 0x1413e56f6: mov rcx, r8
    rcx = v5826;

    // 0x1413e56fd: mov rdx, r8
    rdx = v5826;

    // 0x1413e5711: mov r11, rax
    r11 = v5815;

    // 0x1413e571b: mov rcx, r11
    rcx = v5866;

    // 0x1413e5722: mov rbx, r11
    rbx = v5866;

    // 0x1413e5754: mov r10, rax
    r10 = v5815;

    // 0x1413e575e: mov rcx, r10
    rcx = v5945;

    // 0x1413e5765: mov r11, r10
    r11 = v5945;

    // 0x1413e5790: mov r11, rax
    r11 = v5815;

    // 0x1413e579a: mov rcx, r11
    rcx = v6012;

    // 0x1413e57a1: mov rbx, r11
    rbx = v6012;

    // 0x1413e57db: mov rcx, rax
    rcx = v6093;

    // 0x1413e57e2: mov r10, rax
    r10 = v6093;

    // 0x1413e580d: mov r10, rax
    r10 = v6154;

    // 0x1413e581e: mov r8, qword ptr [rbp - 0x40]
    r8 = v3027;

    // 0x1413e5822: xor r8, rdx
    r8 = v6174;

    // 0x1413e5829: mov rcx, r8
    rcx = v6185;

    // 0x1413e5830: mov rax, r8
    rax = v6185;

    // 0x1413e5850: mov rcx, rax
    rcx = v6225;

    // 0x1413e5853: sub rcx, rsi
    rcx = v6247;

    // 0x1413e5863: imul rdx, rdi
    rdx = v6259;

    // 0x1413e5871: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3120;

    // 0x1413e5875: mov r10, rdi
    r10 = v6273;

    // 0x1413e5878: xor r10, r8
    r10 = t175;

    // 0x1413e587b: imul r10, r8
    r10 = t176;

    // 0x1413e587f: mov rcx, r10
    rcx = v6284;

    // 0x1413e5882: shr rcx, 0x3c
    rcx = t177;

    // 0x1413e5886: mov r12, r10
    r12 = v6284;

    // 0x1413e5889: shr r12, 0x20
    r12 = t178;

    // 0x1413e588d: shr r12, cl
    r12 = t179;

    // 0x1413e5890: add rdx, rsi
    rdx = v6267;

    // 0x1413e5893: xor r12, r10
    r12 = t180;

    // 0x1413e5896: imul r12, r8
    r12 = t181;

    // 0x1413e58a4: mov r8, rdi
    r8 = v6273;

    // 0x1413e58a7: xor r8, rsi
    r8 = t182;

    // 0x1413e58aa: imul r8, rsi
    r8 = t183;

    // 0x1413e58ae: mov rcx, r8
    rcx = v6343;

    // 0x1413e58b1: shr rcx, 0x3c
    rcx = t184;

    // 0x1413e58b5: mov r10, r8
    r10 = v6343;

    // 0x1413e58b8: shr r10, 0x20
    r10 = t185;

    // 0x1413e58bc: shr r10, cl
    r10 = t186;

    // 0x1413e58bf: xor r10, r8
    r10 = t187;

    // 0x1413e58c2: imul r10, rsi
    r10 = t188;

    // 0x1413e58c6: xor r10, r12
    r10 = t189;

    // 0x1413e58d3: xor rsi, r10
    rsi = t190;

    // 0x1413e58e0: mov r10, rdi
    r10 = v6273;

    // 0x1413e58e3: xor r10, r8
    r10 = t191;

    // 0x1413e58e6: imul r10, r8
    r10 = t192;

    // 0x1413e58ea: mov rcx, r10
    rcx = v6410;

    // 0x1413e58ed: shr rcx, 0x3c
    rcx = t193;

    // 0x1413e58f1: mov r11, r10
    r11 = v6410;

    // 0x1413e58f4: shr r11, 0x20
    r11 = t194;

    // 0x1413e58f8: shr r11, cl
    r11 = t195;

    // 0x1413e58fb: xor r11, r10
    r11 = t196;

    // 0x1413e58fe: imul r11, r8
    r11 = t197;

    // 0x1413e5902: xor r11, r12
    r11 = t198;

    // 0x1413e590f: xor rcx, r11
    rcx = t199;

    // 0x1413e592d: or rcx, rsi
    rcx = t200;

    // 0x1413e5930: sete bl
    rbx = t201;

    // 0x1413e593d: mov r8, rdi
    r8 = v6273;

    // 0x1413e5940: xor r8, rsi
    r8 = t202;

    // 0x1413e5943: imul r8, rsi
    r8 = t203;

    // 0x1413e5947: mov rcx, r8
    rcx = v6520;

    // 0x1413e594a: shr rcx, 0x3c
    rcx = t204;

    // 0x1413e594e: mov r11, r8
    r11 = v6520;

    // 0x1413e5951: shr r11, 0x20
    r11 = t205;

    // 0x1413e5955: shr r11, cl
    r11 = t206;

    // 0x1413e5962: mov rax, qword ptr [rbp - 8]
    rax = v5726;

    // 0x1413e596a: xor r11, r8
    r11 = t207;

    // 0x1413e596d: imul r11, rsi
    r11 = t208;

    // 0x1413e5976: xor r11, r12
    r11 = t209;

    // 0x1413e598b: sete cl
    rcx = t210;

    // 0x1413e5993: mov r10, rcx
    r10 = v6607;

    // 0x1413e59a4: mov rsi, rdi
    rsi = v6273;

    // 0x1413e59a7: xor rsi, rax
    rsi = t211;

    // 0x1413e59aa: imul rsi, rax
    rsi = t212;

    // 0x1413e59ae: mov rcx, rsi
    rcx = v6638;

    // 0x1413e59b1: shr rcx, 0x3c
    rcx = t213;

    // 0x1413e59b5: mov rdi, rsi
    rdi = v6638;

    // 0x1413e59b8: shr rdi, 0x20
    rdi = t214;

    // 0x1413e59bc: shr rdi, cl
    rdi = t215;

    // 0x1413e59bf: xor rdi, rsi
    rdi = t216;

    // 0x1413e59c2: imul rdi, rax
    rdi = t217;

    // 0x1413e59c6: xor rdi, r12
    rdi = t218;

    // 0x1413e59cd: add r14, rdx
    r14 = v6313;

    // 0x1413e59d0: mov rax, rdi
    rax = v6678;

    // 0x1413e59d3: sub rax, r14
    rax = t219;

    // 0x1413e59e0: add r12, rax
    r12 = t220;

    // 0x1413e59e3: mov esi, dword ptr [rbp - 0x78]
    rsi = t54;

    // 0x1413e59f3: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3293;

    // 0x1413e59fa: xor rdx, rax
    rdx = t221;

    // 0x1413e59fd: imul rdx, rax
    rdx = t222;

    // 0x1413e5a01: mov rcx, rdx
    rcx = v6744;

    // 0x1413e5a04: shr rcx, 0x3c
    rcx = t223;

    // 0x1413e5a08: mov r13, rdx
    r13 = v6744;

    // 0x1413e5a0b: shr r13, 0x20
    r13 = t224;

    // 0x1413e5a0f: shr r13, cl
    r13 = t225;

    // 0x1413e5a12: xor r13, rdx
    r13 = t226;

    // 0x1413e5a15: imul r13, rax
    r13 = t227;

    // 0x1413e5a19: xor r13, qword ptr [rbp - 0x80]
    r13 = t228;

    // 0x1413e5a29: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3573;

    // 0x1413e5a35: mov edx, dword ptr [rbp - 0x70]
    rdx = t229;

    // 0x1413e5a3a: and ecx, edx
    rcx = t230;

    // 0x1413e5a3c: mov edx, dword ptr [rbp - 0xac]
    rdx = t231;

    // 0x1413e5a42: and ecx, edx
    rcx = t232;

    // 0x1413e5a48: mov ecx, edx
    rcx = t231;

    // 0x1413e5a4a: mov r9d, dword ptr [rbp - 0xa8]
    r9 = t233;

    // 0x1413e5a51: and ecx, r9d
    rcx = t234;

    // 0x1413e5a64: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3885;

    // 0x1413e5a68: xor rdx, rax
    rdx = t235;

    // 0x1413e5a6b: imul rdx, rax
    rdx = t236;

    // 0x1413e5a6f: mov rcx, rdx
    rcx = v6906;

    // 0x1413e5a72: shr rcx, 0x3c
    rcx = t237;

    // 0x1413e5a76: mov rdi, rdx
    rdi = v6906;

    // 0x1413e5a79: shr rdi, 0x20
    rdi = t238;

    // 0x1413e5a7d: shr rdi, cl
    rdi = t239;

    // 0x1413e5a80: xor rdi, rdx
    rdi = t240;

    // 0x1413e5a83: imul rdi, rax
    rdi = t241;

    // 0x1413e5a87: xor rdi, qword ptr [rbp - 0xf0]
    rdi = t242;

    // 0x1413e5a92: lea rsi, [r14 + r12]
    rsi = v6696;

    // 0x1413e5a96: mov r11, r13
    r11 = v6784;

    // 0x1413e5a9d: sub r11, rsi
    r11 = t243;

    // 0x1413e5aaa: add r8, r11
    r8 = t244;

    // 0x1413e5aad: mov rax, qword ptr [rbp - 0x18]
    rax = v2818;

    // 0x1413e5ac8: add r11, rdi
    r11 = t245;

    // 0x1413e5acb: sub r11, r8
    r11 = v7019;

    // 0x1413e5ad8: add r10, r11
    r10 = t246;

    // 0x1413e5aed: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6846;

    // 0x1413e5af1: and ebx, r9d
    rbx = t247;

    // 0x1413e5afe: mov rax, qword ptr [rbp - 0x38]
    rax = v5364;

    // 0x1413e5b02: xor rax, r11
    rax = v7073;

    // 0x1413e5b09: mov rcx, rax
    rcx = v7084;

    // 0x1413e5b10: mov r9, rax
    r9 = v7084;

    // 0x1413e5b35: sub r9, r12
    r9 = v7149;

    // 0x1413e5b38: add rdi, r13
    rdi = t248;

    // 0x1413e5b44: mov r12, qword ptr [rbp - 0x28]
    r12 = v6877;

    // 0x1413e5b4c: add r9, rdi
    r9 = t249;

    // 0x1413e5b4f: sub r9, r8
    r9 = v7196;

    // 0x1413e5b52: sub r9, r10
    r9 = v7204;

    // 0x1413e5b5f: add rax, r9
    rax = t250;

    // 0x1413e5b69: add rsi, r8
    rsi = v7230;

    // 0x1413e5b6c: add rsi, r10
    rsi = v7238;

    // 0x1413e5b80: add rcx, rax
    rcx = v7256;

    // 0x1413e5b83: mov r11, rcx
    r11 = v7268;

    // 0x1413e5b8a: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3027;

    // 0x1413e5b9a: mov rax, rcx
    rax = v7289;

    // 0x1413e5b9d: mov rsi, rcx
    rsi = v7289;

    // 0x1413e5baf: mov rdx, rax
    rdx = v7330;

    // 0x1413e5bb6: or r9, rdx
    r9 = v7295;

    // 0x1413e5bb9: mov rdx, rsi
    rdx = v7304;

    // 0x1413e5be0: or r9, rsi
    r9 = v7396;

    // 0x1413e5bfb: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6154;

    // 0x1413e5c0d: add rax, r15
    rax = v7434;

    // 0x1413e5c10: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4617;

    // 0x1413e5c17: imul rax, r10
    rax = v7436;

    // 0x1413e5c1f: or r10, rcx
    r10 = v7444;

    // 0x1413e5c22: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2805;

    // 0x1413e5c2d: sub rcx, r9
    rcx = t251;

    // 0x1413e5c30: mov rax, rcx
    rax = v7481;

    // 0x1413e5c33: imul rax, r10
    rax = v7489;

    // 0x1413e5c37: lea rdx, [rax + r9]
    rdx = t252;

    // 0x1413e5c3b: sub rdi, rdx
    rdi = t253;

    // 0x1413e5c48: add rsi, rdi
    rsi = t254;

    // 0x1413e5c4b: mov rdi, rsi
    rdi = v7507;

    // 0x1413e5c4e: mov r8, qword ptr [rbp - 0x58]
    r8 = v6468;

    // 0x1413e5c56: add rax, rdi
    rax = v7491;

    // 0x1413e5c59: sub rcx, rax
    rcx = t255;

    // 0x1413e5c6a: imul rax, qword ptr [rbp - 0x90]
    rax = t256;

    // 0x1413e5c72: sub rax, rdx
    rax = t257;

    // 0x1413e5c75: add rdx, rdi
    rdx = v7495;

    // 0x1413e5c78: sub rsi, rdi
    rsi = v7507;

    // 0x1413e5c7b: sub rax, rdi
    rax = v7547;

    // 0x1413e5c7e: mov rdi, rcx
    rdi = v7531;

    // 0x1413e5c81: mov r13, qword ptr [rbp - 8]
    r13 = v6607;

    // 0x1413e5c89: sub rsi, rdi
    rsi = v7563;

    // 0x1413e5c91: sub rax, rdi
    rax = v7571;

    // 0x1413e5c94: add rdi, rsi
    rdi = v7595;

    // 0x1413e5c97: sub rax, rsi
    rax = v7599;

    // 0x1413e5c9a: add rdx, rdi
    rdx = v7555;

    // 0x1413e5c9d: sub rcx, rdi
    rcx = v7531;

    // 0x1413e5ca0: mov rdi, r12
    rdi = v7190;

    // 0x1413e5ca7: add rdx, rax
    rdx = v7623;

    // 0x1413e5caa: sub rcx, rax
    rcx = v7631;

    // 0x1413e5cad: mov rsi, rbx
    rsi = v7113;

    // 0x1413e5cb8: add rcx, rdx
    rcx = v7645;

    // 0x1413e5cbb: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2673;

    // 0x1413e5ccb: mov ecx, dword ptr [rbp - 0xc0]
    rcx = t258;

    // 0x1413e5cd1: mov rax, qword ptr [rbp - 0x110]
    rax = v2933;

    // 0x1413e5cd8: sub rax, rcx
    rax = t259;

    // 0x1413e5ce5: mov r14, qword ptr [rbp - 0x100]
    r14 = v3040;

    // 0x1413e5cec: imul rbx, r14
    rbx = t260;

    // 0x1413e5cf0: sub r14, qword ptr [rbp - 0x40]
    r14 = v7725;

    // 0x1413e5cf4: imul r14, r10
    r14 = v7731;

    // 0x1413e5cf8: mov r11, r8
    r11 = v7517;

    // 0x1413e5cfb: or r10, r8
    r10 = v7461;

    // 0x1413e5cfe: or r10, r13
    r10 = v7745;

    // 0x1413e5d01: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6804;

    // 0x1413e5d05: or r10, rdx
    r10 = v7752;

    // 0x1413e5d08: or rsi, rdi
    rsi = v7639;

    // 0x1413e5d0b: mov r13, rsi
    r13 = v7768;

    // 0x1413e5d0e: or r13, r10
    r13 = v7761;

    // 0x1413e5d11: imul rax, r13
    rax = v7715;

    // 0x1413e5d15: add rax, rcx
    rax = t261;

    // 0x1413e5d2c: mov r12, qword ptr [rbp - 0x50]
    r12 = v3014;

    // 0x1413e5d30: add rdi, r12
    rdi = v7813;

    // 0x1413e5d61: mov rax, r11
    rax = v7743;

    // 0x1413e5d64: or rax, qword ptr [rbp - 8]
    rax = v6607;

    // 0x1413e5d68: or rax, rdx
    rax = v7759;

    // 0x1413e5d6b: or rax, rsi
    rax = v7768;

    // 0x1413e5d6e: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2988;

    // 0x1413e5d75: imul r9, rcx
    r9 = t262;

    // 0x1413e5d7d: add r9, rcx
    r9 = v7901;

    // 0x1413e5d80: mov r11, qword ptr [rbp - 0xc8]
    r11 = v2673;

    // 0x1413e5d8e: mov r9, qword ptr [rbp - 0x40]
    r9 = v3027;

    // 0x1413e5d92: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3616;

    // 0x1413e5d99: sub rcx, r9
    rcx = v7934;

    // 0x1413e5d9c: or rsi, rdx
    rsi = v7759;

    // 0x1413e5da3: add rsi, r9
    rsi = v7932;

    // 0x1413e5dad: sub rbx, r9
    rbx = v7727;

    // 0x1413e5db0: sub rbx, r14
    rbx = t263;

    // 0x1413e5db7: add rbx, r14
    rbx = v7739;

    // 0x1413e5dba: add rbx, r9
    rbx = v7994;

    // 0x1413e5dc4: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3053;

    // 0x1413e5dcb: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7410;

    // 0x1413e5dcf: sub rcx, rdx
    rcx = t264;

    // 0x1413e5dd2: imul rcx, r13
    rcx = v8025;

    // 0x1413e5dd6: add rcx, rdx
    rcx = t265;

    // 0x1413e5de0: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3066;

    // 0x1413e5df1: imul rsi, rcx
    rsi = t266;

    // 0x1413e5df9: add rsi, rcx
    rsi = v8056;

    // 0x1413e5e03: mov r14, r11
    r14 = v7919;

    // 0x1413e5e06: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3079;

    // 0x1413e5e0d: mov rax, qword ptr [rbp - 0xf8]
    rax = v5108;

    // 0x1413e5e14: sub rcx, rax
    rcx = t267;

    // 0x1413e5e17: imul r10, rcx
    r10 = v8093;

    // 0x1413e5e1b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5364;

    // 0x1413e5e1f: sub rdx, rax
    rdx = t268;

    // 0x1413e5e22: add rax, r10
    rax = t269;

    // 0x1413e5e25: sub rdx, r10
    rdx = t270;

    // 0x1413e5e28: sub rcx, r10
    rcx = t271;

    // 0x1413e5e2b: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6877;

    // 0x1413e5e33: add rax, rdx
    rax = v8115;

    // 0x1413e5e36: sub rcx, rdx
    rcx = v8131;

    // 0x1413e5e39: mov r13, qword ptr [rbp - 0x48]
    r13 = v7113;

    // 0x1413e5e41: add rcx, rax
    rcx = v8145;

    // 0x1413e5e4b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6225;

    // 0x1413e5e4f: lea rax, [rdx + r8]
    rax = v8186;

    // 0x1413e5e53: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6678;

    // 0x1413e5e57: sub rsi, rax
    rsi = t272;

    // 0x1413e5e64: add rcx, rsi
    rcx = t273;

    // 0x1413e5e67: mov r9, qword ptr [rbp - 8]
    r9 = v6607;

    // 0x1413e5e6f: add r8, rcx
    r8 = v8212;

    // 0x1413e5e72: sub r12, r8
    r12 = v7823;

    // 0x1413e5e82: add rsi, qword ptr [rbp - 0x80]
    rsi = t274;

    // 0x1413e5e86: mov r11, qword ptr [rbp - 0x88]
    r11 = v7131;

    // 0x1413e5e90: sub r11, rcx
    r11 = v8252;

    // 0x1413e5e93: add r11, qword ptr [rbp - 0x78]
    r11 = t275;

    // 0x1413e5e97: mov r10, qword ptr [rbp - 0x10]
    r10 = v6804;

    // 0x1413e5e9f: sub r11, rsi
    r11 = v8268;

    // 0x1413e5eac: add rax, r11
    rax = t276;

    // 0x1413e5eaf: mov rcx, rdx
    rcx = v8186;

    // 0x1413e5eb9: add rcx, r8
    rcx = v8302;

    // 0x1413e5ebc: add rcx, rsi
    rcx = v8310;

    // 0x1413e5ebf: mov rdx, rcx
    rdx = v8318;

    // 0x1413e5ed3: add rcx, rax
    rcx = v8330;

    // 0x1413e5edd: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7863;

    // 0x1413e5ee1: sub r15, rsi
    r15 = v7845;

    // 0x1413e5ef5: sub r15, rax
    r15 = v8363;

    // 0x1413e5f09: sub r15, rcx
    r15 = v8385;

    // 0x1413e5f0c: mov r8, rcx
    r8 = v8403;

    // 0x1413e5f20: sub r15, rcx
    r15 = v8407;

    // 0x1413e5f38: add rdi, rsi
    rdi = v8453;

    // 0x1413e5f3b: add rdi, rax
    rdi = v8461;

    // 0x1413e5f3e: add rdi, r8
    rdi = v8469;

    // 0x1413e5f41: add rdi, rcx
    rdi = v8477;

    // 0x1413e5f44: add rdi, rdx
    rdi = v8485;

    // 0x1413e5f58: mov r12, r14
    r12 = v8087;

    // 0x1413e5f62: pop rbp
    rbp = v2057;

    // 0x140aeb027: mov rbp, rsp
    rbp = v8534;

    // 0x140aeb031: mov rax, qword ptr [r12]
    rax = v7276;

    // 0x140aeb039: mov rax, qword ptr [r12 + 8]
    rax = v7678;

    // 0x140aeb045: mov r11, qword ptr [r12 + 0x198]
    r11 = v8342;

    // 0x140aeb085: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140aeb0b0: mov rsi, rdi
    rsi = v8674;

    // 0x140aeb0ca: add rax, r8
    rax = v8706;

    // 0x140aeb0ec: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x140aeb0f8: mov rsi, qword ptr [r12 + 0x88]
    rsi = v7911;

    // 0x140aeb107: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140aeb131: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x140aeb140: mov rsi, qword ptr [r12 + 0x120]
    rsi = v8037;

    // 0x140aeb14f: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x140aeb15e: mov rsi, qword ptr [r12 + 0x158]
    rsi = v8068;

    // 0x140aeb188: mov rax, rdi
    rax = v8674;

    // 0x140aeb1a2: add r10, rsi
    r10 = v8906;

    // 0x140aeb1b2: mov rax, rdi
    rax = v8674;

    // 0x140aeb1cc: add rsi, r8
    rsi = v8955;

    // 0x140aeb1dc: mov rax, rdi
    rax = v8674;

    // 0x140aeb1f6: add r8, r9
    r8 = v9004;

    // 0x140aeb206: mov rax, rdi
    rax = v8674;

    // 0x140aeb220: add r14, r9
    r14 = v9053;

    // 0x140aeb230: mov rax, rdi
    rax = v8674;

    // 0x140aeb24a: add rbx, r9
    rbx = v9102;

    // 0x140aeb25e: mov rax, rdi
    rax = v8674;

    // 0x140aeb278: add rbx, r9
    rbx = v9162;

    // 0x140aeb28c: mov rax, rdi
    rax = v8674;

    // 0x140aeb2a6: add rbx, r9
    rbx = v9222;

    // 0x140aeb2b7: mov r9, r11
    r9 = v8582;

    // 0x140aeb2c1: mov rax, rdi
    rax = v8674;

    // 0x140aeb2db: add r13, r11
    r13 = v9295;

    // 0x140aeb302: add r11, rax
    r11 = v9342;

    // 0x140aeb313: mov r11, r15
    r11 = v8741;

    // 0x140aeb31d: mov rcx, r11
    rcx = v9380;

    // 0x140aeb32b: mov r12, r11
    r12 = v9380;

    // 0x140aeb33f: mov rdi, r15
    rdi = v8741;

    // 0x140aeb349: mov rcx, r15
    rcx = v9431;

    // 0x140aeb350: mov rdx, r15
    rdx = v9431;

    // 0x140aeb357: shr rdx, cl
    rdx = v9446;

    // 0x140aeb372: mov rbx, rdi
    rbx = v9422;

    // 0x140aeb37c: mov rcx, rbx
    rcx = v9493;

    // 0x140aeb383: mov rax, rbx
    rax = v9493;

    // 0x140aeb3a1: mov rbx, rdi
    rbx = v9422;

    // 0x140aeb3af: mov rcx, rbx
    rcx = v9562;

    // 0x140aeb3b6: mov r15, rbx
    r15 = v9562;

    // 0x140aeb406: mov rax, rdi
    rax = v9422;

    // 0x140aeb410: mov rcx, rax
    rcx = v9671;

    // 0x140aeb417: mov r15, rax
    r15 = v9671;

    // 0x140aeb48a: mov rdi, rax
    rdi = v9770;

    // 0x140aeb49b: mov r10, rdx
    r10 = v9764;

    // 0x140aeb49e: xor r10, r8
    r10 = v9790;

    // 0x140aeb4a5: mov rcx, r10
    rcx = v9801;

    // 0x140aeb4ac: mov rsi, r10
    rsi = v9801;

    // 0x140aeb4b3: shr rsi, cl
    rsi = v9816;

    // 0x140aeb4c0: mov r11, rdx
    r11 = v9764;

    // 0x140aeb4c3: mov r15, rdx
    r15 = v9764;

    // 0x140aeb4c6: xor r11, rax
    r11 = v9830;

    // 0x140aeb4cd: mov rcx, r11
    rcx = v9843;

    // 0x140aeb4d4: mov rdx, r11
    rdx = v9843;

    // 0x140aeb506: mov rsi, r15
    rsi = v9834;

    // 0x140aeb509: xor rsi, rax
    rsi = v9910;

    // 0x140aeb510: mov rcx, rsi
    rcx = v9921;

    // 0x140aeb517: mov r10, rsi
    r10 = v9921;

    // 0x140aeb53c: mov rbx, qword ptr [rbp - 0x50]
    rbx = v8582;

    // 0x140aeb555: sub r14, r9
    r14 = v10005;

    // 0x140aeb558: imul r14, rax
    r14 = v10007;

    // 0x140aeb57a: mov r10, r15
    r10 = v9834;

    // 0x140aeb57d: xor r10, r8
    r10 = v10039;

    // 0x140aeb584: mov rcx, r10
    rcx = v10061;

    // 0x140aeb58b: mov r11, r10
    r11 = v10061;

    // 0x140aeb5d3: mov r8, r15
    r8 = v9834;

    // 0x140aeb5d6: xor r8, rax
    r8 = v10161;

    // 0x140aeb5dd: mov rcx, r8
    rcx = v10172;

    // 0x140aeb5e4: mov r10, r8
    r10 = v10172;

    // 0x140aeb5ff: add r14, r9
    r14 = v10015;

    // 0x140aeb602: mov rax, r10
    rax = v10212;

    // 0x140aeb626: sub rdi, r10
    rdi = v10264;

    // 0x140aeb633: mov r8, qword ptr [rbp - 0x40]
    r8 = v9422;

    // 0x140aeb637: mov r15, r8
    r15 = v10282;

    // 0x140aeb641: mov rcx, r15
    rcx = v10293;

    // 0x140aeb648: mov rax, r15
    rax = v10293;

    // 0x140aeb65c: mov rdx, r8
    rdx = v10282;

    // 0x140aeb666: mov rcx, rdx
    rcx = v10333;

    // 0x140aeb66d: mov rsi, rdx
    rsi = v10333;

    // 0x140aeb6b7: mov r11, r8
    r11 = v10282;

    // 0x140aeb6ba: mov rdx, r8
    rdx = v10282;

    // 0x140aeb6c4: mov rcx, rdx
    rcx = v10455;

    // 0x140aeb6cb: mov r9, rdx
    r9 = v10455;

    // 0x140aeb6fa: mov rdx, r8
    rdx = v10282;

    // 0x140aeb704: mov rcx, rdx
    rcx = v10527;

    // 0x140aeb70b: mov r9, rdx
    r9 = v10527;

    // 0x140aeb736: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9110;

    // 0x140aeb74f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9170;

    // 0x140aeb765: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9230;

    // 0x140aeb787: mov rax, qword ptr [rbp - 0x68]
    rax = v8769;

    // 0x140aeb7a0: lea r15, [rax + rbx]
    r15 = v10652;

    // 0x140aeb7ab: mov rdi, r15
    rdi = v10689;

    // 0x140aeb7ae: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8556;

    // 0x140aeb7bf: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9350;

    // 0x140aeb7c3: add rdi, qword ptr [rax + rcx]
    rdi = v10701;

    // 0x140aeb7dc: mov rcx, r11
    rcx = v10741;

    // 0x140aeb7e3: mov r9, r11
    r9 = v10741;

    // 0x140aeb7f7: mov rcx, r9
    rcx = v10781;

    // 0x140aeb7fd: sub rcx, r10
    rcx = v10790;

    // 0x140aeb800: mov rax, qword ptr [rbp - 0x18]
    rax = v10406;

    // 0x140aeb804: sub rcx, rax
    rcx = v10798;

    // 0x140aeb817: add r14, r10
    r14 = v10826;

    // 0x140aeb81a: add r14, rax
    r14 = v10834;

    // 0x140aeb841: mov rdx, rcx
    rdx = v10880;

    // 0x140aeb848: add r10, rsi
    r10 = v10852;

    // 0x140aeb859: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8582;

    // 0x140aeb860: mov rax, qword ptr [rbp - 0xd8]
    rax = v8569;

    // 0x140aeb867: sub rax, rdi
    rax = t277;

    // 0x140aeb874: add r8, rax
    r8 = t278;

    // 0x140aeb877: mov rsi, rdx
    rsi = v10891;

    // 0x140aeb87a: or rsi, qword ptr [rbp - 0x58]
    rsi = v10393;

    // 0x140aeb87e: mov r11, rsi
    r11 = v10956;

    // 0x140aeb881: or r11, qword ptr [rbp - 0x60]
    r11 = v9987;

    // 0x140aeb885: or r11, qword ptr [rbp - 0x10]
    r11 = v10965;

    // 0x140aeb889: imul r11, r8
    r11 = v10946;

    // 0x140aeb89a: add r8, r11
    r8 = t279;

    // 0x140aeb89d: mov r11, qword ptr [rbp - 0x40]
    r11 = v9422;

    // 0x140aeb8a1: mov r14, qword ptr [rbp - 0x78]
    r14 = v10605;

    // 0x140aeb8a5: sub r11, r14
    r11 = v11001;

    // 0x140aeb8a8: mov rax, qword ptr [rbp - 0x90]
    rax = v10119;

    // 0x140aeb8b6: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8519;

    // 0x140aeb8c6: mov r10, rcx
    r10 = v10925;

    // 0x140aeb8cc: setne r8b
    r8 = t280;

    // 0x140aeb8d3: or r8b, al
    r8 = t280;

    // 0x140aeb8e0: or rsi, r8
    rsi = v11077;

    // 0x140aeb8e3: mov rax, r11
    rax = v11005;

    // 0x140aeb8ea: add rax, r14
    rax = v11003;

    // 0x140aeb8f1: mov rax, qword ptr [rbp - 0xc8]
    rax = v8743;

    // 0x140aeb8f8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10637;

    // 0x140aeb8fc: sub rax, rcx
    rax = v11111;

    // 0x140aeb903: add rax, rcx
    rax = v11113;

    // 0x140aeb90a: mov rax, qword ptr [rbp - 0xd0]
    rax = v8756;

    // 0x140aeb911: mov rcx, qword ptr [rbp - 0x88]
    rcx = v10588;

    // 0x140aeb918: sub rax, rcx
    rax = v11146;

    // 0x140aeb91f: add rax, rcx
    rax = v11148;

    // 0x140aeb933: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v8795;

    // 0x140aeb93a: sub rcx, rdi
    rcx = v11185;

    // 0x140aeb942: mov rax, qword ptr [rbp - 0xe8]
    rax = v8782;

    // 0x140aeb949: sbb rax, r11
    rax = v11197;

    // 0x140aeb95a: mov r13, r10
    r13 = v11048;

    // 0x140aeb961: or r12, r8
    r12 = v11077;

    // 0x140aeb96c: add r12, rdi
    r12 = v11183;

    // 0x140aeb980: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v8808;

    // 0x140aeb987: mov rax, qword ptr [rbp - 0x30]
    rax = v10622;

    // 0x140aeb98b: sub rdi, rax
    rdi = v11292;

    // 0x140aeb992: add rdi, rax
    rdi = v11294;

    // 0x140aeb99c: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v8821;

    // 0x140aeb9a3: mov rax, qword ptr [rbp - 0xb0]
    rax = v9749;

    // 0x140aeb9aa: sub rdi, rax
    rdi = v11327;

    // 0x140aeb9b1: add rdi, rax
    rdi = v11329;

    // 0x140aeb9bb: mov rdi, qword ptr [rbp - 0x100]
    rdi = v8834;

    // 0x140aeb9c2: mov rax, qword ptr [rbp - 0xb8]
    rax = v9734;

    // 0x140aeb9c9: sub rdi, rax
    rdi = v11362;

    // 0x140aeb9d0: add rdi, rax
    rdi = v11364;

    // 0x140aeb9da: mov rdi, qword ptr [rbp - 0x108]
    rdi = v8847;

    // 0x140aeb9e1: mov rax, qword ptr [rbp - 0xa0]
    rax = v9834;

    // 0x140aeb9e8: sub rdi, rax
    rdi = v11397;

    // 0x140aeb9ef: add rdi, rax
    rdi = v11399;

    // 0x140aeba07: mov r11, qword ptr [rbp - 0x60]
    r11 = v9987;

    // 0x140aeba0b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10143;

    // 0x140aeba0f: or r11, rcx
    r11 = v11442;

    // 0x140aeba12: imul rsi, r11
    rsi = v11434;

    // 0x140aeba2a: mov r14, qword ptr [rbp - 0x58]
    r14 = v10393;

    // 0x140aeba35: sub r9, rdi
    r9 = v11489;

    // 0x140aeba45: mov r10, qword ptr [rbp - 0x70]
    r10 = v8556;

    // 0x140aeba49: mov r15, qword ptr [rbp - 0x68]
    r15 = v8769;

    // 0x140aeba50: add rbx, r10
    rbx = v11519;

    // 0x140aeba56: add rbx, rdi
    rbx = v11535;

    // 0x140aeba59: mov r12, qword ptr [rbp - 0x18]
    r12 = v10880;

    // 0x140aeba61: add rbx, r8
    rbx = v11543;

    // 0x140aebab6: mov rdi, r10
    rdi = v11519;

    // 0x140aebabc: add rdi, rsi
    rdi = v11634;

    // 0x140aebad0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9770;

    // 0x140aebaf0: add rdi, rsi
    rdi = v11675;

    // 0x140aebaf3: imul rdi, r11
    rdi = v11677;

    // 0x140aebb0b: sub rsi, r8
    rsi = v11689;

    // 0x140aebb1f: add rax, r15
    rax = v11517;

    // 0x140aebb25: add rax, r8
    rax = v11741;

    // 0x140aebb36: add rcx, r9
    rcx = v11765;

    // 0x140aebb3c: mov r12, rdx
    r12 = v11022;

    // 0x140aebb46: pop rbp
    rbp = v8529;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v11599;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v11642;

    // 0x14038d65a: mov rsp, r12
    rsp = v11783;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t281;
    zmm0 = t282;
    zmm0 = t283;
    zmm0 = t284;
    zmm0 = t285;

    // 0x14038d691: mov r12, rsp
    r12 = v12600;

    // 0x142bb436e: mov rbp, rsp
    rbp = v12692;

    // 0x142bb4388: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v12653;

    // 0x142bb43f7: or rsi, rbx
    rsi = v12816;

    // 0x142bb4426: mov r11, r15
    r11 = v12716;

    // 0x142bb4429: xor r11, r10
    r11 = v12886;

    // 0x142bb4430: mov rcx, r11
    rcx = v12897;

    // 0x142bb4437: mov rax, r11
    rax = v12897;

    // 0x142bb4441: imul r8, rsi
    r8 = v12878;

    // 0x142bb4459: mov r11, r15
    r11 = v12716;

    // 0x142bb445c: xor r11, r9
    r11 = v12949;

    // 0x142bb4463: mov rcx, r11
    rcx = v12960;

    // 0x142bb446a: mov r10, r11
    r10 = v12960;

    // 0x142bb447e: mov rdx, rax
    rdx = v12945;

    // 0x142bb448b: mov r14, r15
    r14 = v12716;

    // 0x142bb448e: xor r14, r11
    r14 = v13009;

    // 0x142bb4495: mov rcx, r14
    rcx = v13020;

    // 0x142bb449c: mov r9, r14
    r9 = v13020;

    // 0x142bb44b3: mov rsi, rax
    rsi = v13051;

    // 0x142bb44c7: mov rdi, rdx
    rdi = v13007;

    // 0x142bb44db: mov r11, r15
    r11 = v12716;

    // 0x142bb44de: xor r11, r10
    r11 = v13102;

    // 0x142bb44e5: mov rcx, r11
    rcx = v13113;

    // 0x142bb44ec: mov r14, r11
    r14 = v13113;

    // 0x142bb4521: mov rdi, rax
    rdi = v13182;

    // 0x142bb4532: mov r14, r15
    r14 = v12716;

    // 0x142bb4535: mov r10, r15
    r10 = v12716;

    // 0x142bb4538: xor r10, r9
    r10 = v13202;

    // 0x142bb453f: mov rcx, r10
    rcx = v13215;

    // 0x142bb4546: mov rax, r10
    rax = v13215;

    // 0x142bb455d: xor r15, r11
    r15 = v13251;

    // 0x142bb4564: mov rcx, r15
    rcx = v13260;

    // 0x142bb456b: mov r10, r15
    r10 = v13260;

    // 0x142bb458d: mov r11, r14
    r11 = v13204;

    // 0x142bb4594: xor r11, r9
    r11 = v13311;

    // 0x142bb459b: mov rcx, r11
    rcx = v13333;

    // 0x142bb45a2: mov r15, r11
    r15 = v13333;

    // 0x142bb45e1: mov r11, r14
    r11 = v13204;

    // 0x142bb45e4: xor r11, r10
    r11 = v13416;

    // 0x142bb45eb: mov rcx, r11
    rcx = v13427;

    // 0x142bb45f2: mov r15, r11
    r15 = v13427;

    // 0x142bb4627: mov rcx, rsi
    rcx = v13058;

    // 0x142bb462a: or rcx, rdi
    rcx = v13189;

    // 0x142bb462d: or rcx, rdx
    rcx = v13144;

    // 0x142bb4639: or rdx, rax
    rdx = v13537;

    // 0x142bb464d: imul rcx, rdx
    rcx = v13557;

    // 0x142bb465e: mov rdi, rax
    rdi = v13565;

    // 0x142bb466b: imul rcx, rdx
    rcx = v13575;

    // 0x142bb467c: mov r9, rax
    r9 = v13583;

    // 0x142bb4689: imul rcx, rdx
    rcx = v13593;

    // 0x142bb469a: mov rsi, rax
    rsi = v13601;

    // 0x142bb46a7: imul rcx, rdx
    rcx = v13611;

    // 0x142bb46b8: imul rdi, qword ptr [r12 + 0x30]
    rdi = v7788;

    // 0x142bb46c2: imul r9, qword ptr [r12 + 0xe8]
    r9 = v2051;

    // 0x142bb46e2: imul rax, qword ptr [r12 + 0x170]
    rax = v8167;

    // 0x142bb46f2: mov rax, qword ptr [r12]
    rax = v12632;

    // 0x142bb46fd: mov rax, qword ptr [r12 + 8]
    rax = v10993;

    // 0x142bb472d: mov r11, qword ptr [r12 + 0x100]
    r11 = v8002;

    // 0x142bb478d: mov r14, qword ptr [rbp - 0xa0]
    r14 = v12718;

    // 0x142bb47cb: imul rax, r11
    rax = t286;

    // 0x142bb47db: mov r12d, eax
    r12 = t287;

    // 0x142bb47de: and r12d, ebx
    r12 = t288;

    // 0x142bb47e1: lea r11d, [rsi + rax]
    r11 = t289;

    // 0x142bb47e5: and r11d, ebx
    r11 = t290;

    // 0x142bb47e8: mov r10, rsi
    r10 = v13819;

    // 0x142bb47f6: mov rcx, rax
    rcx = v13879;

    // 0x142bb47f9: shr rcx, 0x1b
    rcx = t291;

    // 0x142bb47fd: mov edx, ecx
    rdx = t292;

    // 0x142bb47ff: and edx, ebx
    rdx = t293;

    // 0x142bb480e: add ecx, r10d
    rcx = t294;

    // 0x142bb4811: and ebx, ecx
    rbx = t295;

    // 0x142bb4813: shl rcx, 0x1b
    rcx = t296;

    // 0x142bb4817: or r11, rcx
    r11 = t297;

    // 0x142bb481e: shr rax, 0x36
    rax = t298;

    // 0x142bb4822: add eax, esi
    rax = t299;

    // 0x142bb483c: add edx, eax
    rdx = t299;

    // 0x142bb4848: and r10, r11
    r10 = t300;

    // 0x142bb484b: shl rdx, 0x36
    rdx = t301;

    // 0x142bb484f: or r10, rdx
    r10 = t302;

    // 0x142bb485c: mov rax, r10
    rax = v14108;

    // 0x142bb485f: xor rax, rbx
    rax = t303;

    // 0x142bb4862: imul rax, rbx
    rax = t304;

    // 0x142bb4866: mov rcx, rax
    rcx = v14126;

    // 0x142bb4869: shr rcx, 0x3c
    rcx = t305;

    // 0x142bb486d: mov r11, rax
    r11 = v14126;

    // 0x142bb4870: shr r11, 0x20
    r11 = t306;

    // 0x142bb4874: shr r11, cl
    r11 = t307;

    // 0x142bb4877: xor r11, rax
    r11 = t308;

    // 0x142bb4884: mov rdx, r10
    rdx = v14108;

    // 0x142bb4887: xor rdx, rax
    rdx = t309;

    // 0x142bb488a: imul rdx, rax
    rdx = t310;

    // 0x142bb488e: mov rcx, rdx
    rcx = v14173;

    // 0x142bb4891: shr rcx, 0x3c
    rcx = t311;

    // 0x142bb4895: mov r12, rdx
    r12 = v14173;

    // 0x142bb4898: shr r12, 0x20
    r12 = t312;

    // 0x142bb489c: shr r12, cl
    r12 = t313;

    // 0x142bb489f: imul r11, rbx
    r11 = t314;

    // 0x142bb48a3: xor r12, rdx
    r12 = t315;

    // 0x142bb48a6: imul r12, rax
    r12 = t316;

    // 0x142bb48aa: xor r12, r11
    r12 = t317;

    // 0x142bb48b9: xor r15, r12
    r15 = t318;

    // 0x142bb48bc: setne al
    rax = t319;

    // 0x142bb48cd: mov rdx, r10
    rdx = v14108;

    // 0x142bb48d0: xor rdx, rax
    rdx = t320;

    // 0x142bb48d3: imul rdx, rax
    rdx = t321;

    // 0x142bb48d7: mov rcx, rdx
    rcx = v14264;

    // 0x142bb48da: shr rcx, 0x3c
    rcx = t322;

    // 0x142bb48de: mov rbx, rdx
    rbx = v14264;

    // 0x142bb48e1: shr rbx, 0x20
    rbx = t323;

    // 0x142bb48e5: shr rbx, cl
    rbx = t324;

    // 0x142bb48e8: xor rbx, rdx
    rbx = t325;

    // 0x142bb48eb: imul rbx, rax
    rbx = t326;

    // 0x142bb48ef: xor rbx, r11
    rbx = t327;

    // 0x142bb48fe: xor rax, rbx
    rax = t328;

    // 0x142bb4901: setne cl
    rcx = t329;

    // 0x142bb490a: or rax, r15
    rax = t330;

    // 0x142bb490d: sete bl
    rbx = t331;

    // 0x142bb491a: mov rdx, r10
    rdx = v14108;

    // 0x142bb491d: xor rdx, rax
    rdx = t332;

    // 0x142bb4920: imul rdx, rax
    rdx = t333;

    // 0x142bb4924: mov rcx, rdx
    rcx = v14367;

    // 0x142bb4927: shr rcx, 0x3c
    rcx = t334;

    // 0x142bb492b: mov r15, rdx
    r15 = v14367;

    // 0x142bb492e: shr r15, 0x20
    r15 = t335;

    // 0x142bb4932: shr r15, cl
    r15 = t336;

    // 0x142bb4935: xor r15, rdx
    r15 = t337;

    // 0x142bb4938: imul r15, rax
    r15 = t338;

    // 0x142bb493c: xor r15, r11
    r15 = t339;

    // 0x142bb494e: setne cl
    rcx = t340;

    // 0x142bb495a: sete al
    rax = t341;

    // 0x142bb495d: and eax, ebx
    rax = t342;

    // 0x142bb495f: imul r9, rax
    r9 = t343;

    // 0x142bb4963: mov r15, rax
    r15 = v14449;

    // 0x142bb4971: mov rax, rbx
    rax = v14473;

    // 0x142bb4977: mov rcx, rax
    rcx = v14477;

    // 0x142bb497a: sub rcx, r9
    rcx = t344;

    // 0x142bb497d: add r9, r8
    r9 = t345;

    // 0x142bb4980: mov rsi, qword ptr [rbp - 0x28]
    rsi = v12829;

    // 0x142bb4984: imul rcx, rsi
    rcx = v14487;

    // 0x142bb49b0: imul rdx, r15
    rdx = t346;

    // 0x142bb49b4: add r8, rdx
    r8 = t347;

    // 0x142bb49b7: sub rax, rdx
    rax = t348;

    // 0x142bb49ba: imul rax, rsi
    rax = v14561;

    // 0x142bb49d1: mov r12, qword ptr [rbp - 0x58]
    r12 = v13204;

    // 0x142bb49e3: mov r9, qword ptr [rbp - 0x68]
    r9 = v13778;

    // 0x142bb49e7: mov rdi, r9
    rdi = v14613;

    // 0x142bb49ea: xor rdi, rsi
    rdi = v14611;

    // 0x142bb49f1: mov rcx, rdi
    rcx = v14624;

    // 0x142bb49f8: mov rdx, rdi
    rdx = v14624;

    // 0x142bb4a0c: mov r8, r9
    r8 = v14613;

    // 0x142bb4a0f: mov rbx, r9
    rbx = v14613;

    // 0x142bb4a12: xor r8, rax
    r8 = v14653;

    // 0x142bb4a19: mov rcx, r8
    rcx = v14666;

    // 0x142bb4a20: mov r9, r8
    r9 = v14666;

    // 0x142bb4a52: mov rdi, rbx
    rdi = v14657;

    // 0x142bb4a55: xor rdi, rax
    rdi = v14734;

    // 0x142bb4a5c: mov rcx, rdi
    rcx = v14745;

    // 0x142bb4a63: mov r8, rdi
    r8 = v14745;

    // 0x142bb4a8e: mov r8, rbx
    r8 = v14657;

    // 0x142bb4a91: xor r8, rdi
    r8 = v14801;

    // 0x142bb4a98: mov rcx, r8
    rcx = v14812;

    // 0x142bb4a9f: mov r9, r8
    r9 = v14812;

    // 0x142bb4ad3: mov r8, rbx
    r8 = v14657;

    // 0x142bb4ad6: xor r8, rax
    r8 = v14884;

    // 0x142bb4add: mov rcx, r8
    rcx = v14895;

    // 0x142bb4ae4: mov r9, r8
    r9 = v14895;

    // 0x142bb4b13: mov r15, r14
    r15 = v13823;

    // 0x142bb4b2b: sub r13, rcx
    r13 = v14996;

    // 0x142bb4b32: add r13, rcx
    r13 = v14968;

    // 0x142bb4b3f: xor r10, rax
    r10 = t349;

    // 0x142bb4b42: imul r10, rax
    r10 = t350;

    // 0x142bb4b46: mov rcx, r10
    rcx = v15027;

    // 0x142bb4b49: shr rcx, 0x3c
    rcx = t351;

    // 0x142bb4b4d: mov rbx, r10
    rbx = v15027;

    // 0x142bb4b50: shr rbx, 0x20
    rbx = t352;

    // 0x142bb4b54: shr rbx, cl
    rbx = t353;

    // 0x142bb4b57: xor rbx, r10
    rbx = t354;

    // 0x142bb4b5a: imul rbx, rax
    rbx = t355;

    // 0x142bb4b5e: xor rbx, r11
    rbx = t356;

    // 0x142bb4b61: mov rax, rbx
    rax = v15067;

    // 0x142bb4b64: sub rax, r13
    rax = v15074;

    // 0x142bb4b71: mov r8, r12
    r8 = v14598;

    // 0x142bb4b74: xor r8, rdx
    r8 = v15084;

    // 0x142bb4b7b: mov rcx, r8
    rcx = v15095;

    // 0x142bb4b82: mov rdi, r8
    rdi = v15095;

    // 0x142bb4b96: add r11, rax
    r11 = t357;

    // 0x142bb4baa: mov r8, r12
    r8 = v14598;

    // 0x142bb4bad: xor r8, rax
    r8 = v15145;

    // 0x142bb4bb4: mov rcx, r8
    rcx = v15156;

    // 0x142bb4bbb: mov rdx, r8
    rdx = v15156;

    // 0x142bb4bd9: mov r8, r12
    r8 = v14598;

    // 0x142bb4bdc: xor r8, rax
    r8 = v15203;

    // 0x142bb4be3: mov rcx, r8
    rcx = v15214;

    // 0x142bb4bea: mov r9, r8
    r9 = v15214;

    // 0x142bb4c25: mov r8, r12
    r8 = v14598;

    // 0x142bb4c28: xor r8, rax
    r8 = v15286;

    // 0x142bb4c2f: mov rcx, r8
    rcx = v15297;

    // 0x142bb4c36: mov r9, r8
    r9 = v15297;

    // 0x142bb4c57: mov r10, r15
    r10 = v14974;

    // 0x142bb4c63: mov r15, qword ptr [rbp - 0x10]
    r15 = v14449;

    // 0x142bb4c71: mov r14, r15
    r14 = v15372;

    // 0x142bb4c85: mov rsi, rax
    rsi = v15407;

    // 0x142bb4c96: mov rdi, r12
    rdi = v14598;

    // 0x142bb4c99: xor rdi, rax
    rdi = v15427;

    // 0x142bb4ca0: mov rcx, rdi
    rcx = v15438;

    // 0x142bb4ca7: mov r8, rdi
    r8 = v15438;

    // 0x142bb4cbb: sub r8, r13
    r8 = v15478;

    // 0x142bb4cbe: sub r8, r11
    r8 = v15485;

    // 0x142bb4cce: mov rdi, qword ptr [rbp - 0x18]
    rdi = v12771;

    // 0x142bb4cd7: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v13144;

    // 0x142bb4cde: or rcx, qword ptr [rbp - 0xb8]
    rcx = v13051;

    // 0x142bb4ce5: mov r10, rdx
    r10 = v15503;

    // 0x142bb4cf0: add r8, r13
    r8 = v15010;

    // 0x142bb4cfd: sub r15, r8
    r15 = v15547;

    // 0x142bb4d0d: or rcx, qword ptr [rbp - 0x38]
    rcx = v13182;

    // 0x142bb4d14: mov r9, rax
    r9 = v15588;

    // 0x142bb4d21: mov rax, r12
    rax = v14598;

    // 0x142bb4d24: xor rax, rsi
    rax = v15592;

    // 0x142bb4d2b: mov rcx, rax
    rcx = v15603;

    // 0x142bb4d32: mov rdx, rax
    rdx = v15603;

    // 0x142bb4d3f: mov rdi, r9
    rdi = v15632;

    // 0x142bb4d54: sub rdx, r13
    rdx = v15652;

    // 0x142bb4d57: sub rdx, r11
    rdx = v15670;

    // 0x142bb4d5a: sub rdx, r10
    rdx = v15678;

    // 0x142bb4d5d: sub rdx, r15
    rdx = v15686;

    // 0x142bb4d77: mov r9, r12
    r9 = v14598;

    // 0x142bb4d7a: xor r9, rdx
    r9 = v15712;

    // 0x142bb4d81: mov rcx, r9
    rcx = v15723;

    // 0x142bb4d88: mov rax, r9
    rax = v15723;

    // 0x142bb4da7: add rcx, rbx
    rcx = t358;

    // 0x142bb4db8: sub r9, rcx
    r9 = v15784;

    // 0x142bb4dbb: mov rdx, qword ptr [rbp - 0x20]
    rdx = v15557;

    // 0x142bb4dc3: add r9, rcx
    r9 = v15780;

    // 0x142bb4dd9: mov rcx, qword ptr [rbp - 0x40]
    rcx = v13726;

    // 0x142bb4ddd: add r14, rcx
    r14 = v15825;

    // 0x142bb4de0: sub rcx, r9
    rcx = v15825;

    // 0x142bb4dea: sub rax, r13
    rax = v15763;

    // 0x142bb4ded: sub rax, r11
    rax = v15862;

    // 0x142bb4df0: sub rax, r10
    rax = v15870;

    // 0x142bb4df3: mov r10, rdi
    r10 = v15639;

    // 0x142bb4dfa: sub rax, r15
    rax = v15878;

    // 0x142bb4dfd: sub rax, rsi
    rax = v15892;

    // 0x142bb4e0d: add r8, qword ptr [rbp - 0x90]
    r8 = v13687;

    // 0x142bb4e14: add r8, r15
    r8 = v15918;

    // 0x142bb4e17: add r8, rsi
    r8 = v15926;

    // 0x142bb4e27: mov r15, qword ptr [rbp - 0x88]
    r15 = v13494;

    // 0x142bb4e32: add rax, rcx
    rax = v15944;

    // 0x142bb4e43: mov rax, qword ptr [rbp - 0xc0]
    rax = v14573;

    // 0x142bb4e5c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v13700;

    // 0x142bb4e60: add rsi, rbx
    rsi = v15991;

    // 0x142bb4e63: mov r8, rdx
    r8 = v15794;

    // 0x142bb4e66: or r8, qword ptr [rbp - 0x98]
    r8 = v12816;

    // 0x142bb4e6d: mov r12, qword ptr [rbp - 0x60]
    r12 = v15407;

    // 0x142bb4e71: or r8, r12
    r8 = v16003;

    // 0x142bb4e74: mov r11, r8
    r11 = v16012;

    // 0x142bb4e77: or r11, qword ptr [rbp - 0x78]
    r11 = t359;

    // 0x142bb4e7b: mov rax, qword ptr [rbp - 0x80]
    rax = v14240;

    // 0x142bb4e7f: or rax, qword ptr [rbp - 0x70]
    rax = t360;

    // 0x142bb4e87: or r11, rax
    r11 = t361;

    // 0x142bb4e94: mov r9, qword ptr [rbp - 0x58]
    r9 = v13204;

    // 0x142bb4e98: mov r13, r9
    r13 = v16057;

    // 0x142bb4e9b: xor r13, rax
    r13 = v16055;

    // 0x142bb4ea2: mov rcx, r13
    rcx = v16068;

    // 0x142bb4ea9: mov rdx, r13
    rdx = v16068;

    // 0x142bb4eb3: imul r11, rsi
    r11 = t362;

    // 0x142bb4ec8: mov rax, r9
    rax = v16057;

    // 0x142bb4ecb: xor rax, rsi
    rax = v16112;

    // 0x142bb4ed2: mov rcx, rax
    rcx = v16123;

    // 0x142bb4ed9: mov r13, rax
    r13 = v16123;

    // 0x142bb4f15: sub rbx, r11
    rbx = t363;

    // 0x142bb4f18: add rdx, rbx
    rdx = v16195;

    // 0x142bb4f1b: add rbx, rax
    rbx = t364;

    // 0x142bb4f1e: mov rsi, r10
    rsi = v15886;

    // 0x142bb4f25: sub rbx, rdx
    rbx = v16211;

    // 0x142bb4f32: add rax, rbx
    rax = t365;

    // 0x142bb4f35: add r11, rdi
    r11 = v16097;

    // 0x142bb4f38: add r11, rdx
    r11 = v16243;

    // 0x142bb4f3f: mov rdx, r15
    rdx = v15952;

    // 0x142bb4f42: add r11, rax
    r11 = v16251;

    // 0x142bb4f45: mov r15, qword ptr [rbp - 0xd8]
    r15 = v12609;

    // 0x142bb4f4c: mov rax, qword ptr [rbp - 0x18]
    rax = v15958;

    // 0x142bb4f57: mov rax, qword ptr [rbp - 0x50]
    rax = v13627;

    // 0x142bb4f5f: mov rax, qword ptr [rbp - 0x38]
    rax = v15652;

    // 0x142bb4f63: sub rax, qword ptr [rbp - 0x30]
    rax = v16312;

    // 0x142bb4f94: add rcx, r9
    rcx = v16346;

    // 0x142bb4f97: mov rax, qword ptr [rbp - 0x10]
    rax = v15372;

    // 0x142bb4fa3: sub r9, rcx
    r9 = v16342;

    // 0x142bb4fb0: add r10, r9
    r10 = v16381;

    // 0x142bb4fb7: sub r9, r10
    r9 = v16373;

    // 0x142bb4fc4: add r11, r9
    r11 = v16403;

    // 0x142bb4fd9: sub r9, r11
    r9 = v16395;

    // 0x142bb4fe6: add r13, r9
    r13 = v16440;

    // 0x142bb4fed: or rsi, rdx
    rsi = v16263;

    // 0x142bb4ff0: or r8, rsi
    r8 = v16012;

    // 0x142bb4ff3: or rcx, r8
    rcx = v16461;

    // 0x142bb4ff6: or rcx, rax
    rcx = v16468;

    // 0x142bb5003: imul rax, rcx
    rax = v16482;

    // 0x142bb5020: mov rax, qword ptr [rbp - 0xf8]
    rax = v13642;

    // 0x142bb502e: mov r12, qword ptr [rbp - 0x78]
    r12 = v14327;

    // 0x142bb5032: or r8, r12
    r8 = t366;

    // 0x142bb5035: or r8, qword ptr [rbp - 0x48]
    r8 = t367;

    // 0x142bb5039: mov rax, qword ptr [rbp - 0x58]
    rax = v13204;

    // 0x142bb503d: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v14509;

    // 0x142bb5044: sub rax, rdx
    rax = v16542;

    // 0x142bb504b: add r8, rdx
    r8 = v16544;

    // 0x142bb505f: imul rax, rcx
    rax = v16577;

    // 0x142bb507f: mov rax, qword ptr [rbp - 0x20]
    rax = v15557;

    // 0x142bb5083: or rax, qword ptr [rbp - 0x60]
    rax = v15407;

    // 0x142bb5087: or rax, rsi
    rax = v16454;

    // 0x142bb508a: mov rsi, qword ptr [rbp - 0x70]
    rsi = v14431;

    // 0x142bb508e: or sil, r12b
    rsi = t368;

    // 0x142bb5091: mov r12, qword ptr [rbp - 0x98]
    r12 = v12816;

    // 0x142bb509b: mov r8, qword ptr [rbp - 0x80]
    r8 = v14240;

    // 0x142bb509f: or r8b, r12b
    r8 = t369;

    // 0x142bb50a2: or r8b, sil
    r8 = t370;

    // 0x142bb50a5: and r8b, dil
    r8 = t371;

    // 0x142bb50a8: movzx edx, r8b
    rdx = t372;

    // 0x142bb50ac: or rdx, rax
    rdx = v16667;

    // 0x142bb50af: or rax, qword ptr [rbp - 0x28]
    rax = v14978;

    // 0x142bb50b3: or rax, qword ptr [rbp - 0x10]
    rax = v15372;

    // 0x142bb50b7: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v13752;

    // 0x142bb50be: mov r8, qword ptr [rbp - 0x108]
    r8 = v13804;

    // 0x142bb50c5: sub rsi, r8
    rsi = v16690;

    // 0x142bb50cc: add rax, r8
    rax = v16692;

    // 0x142bb50cf: mov r12, r15
    r12 = v16273;

    // 0x142bb50d9: mov rax, qword ptr [rbp - 0x110]
    rax = v13765;

    // 0x142bb50e0: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v13819;

    // 0x142bb50e7: sub rax, rsi
    rax = v16727;

    // 0x142bb50ee: add rdx, rsi
    rdx = v16729;

    // 0x142bb50f8: mov rax, qword ptr [rbp - 0x118]
    rax = v13657;

    // 0x142bb5110: imul rax, rcx
    rax = v16775;

    // 0x142bb5137: imul rax, qword ptr [rbp - 0x128]
    rax = v16806;

    // 0x142bb515b: mov rax, qword ptr [rbp - 0x120]
    rax = v13672;

    // 0x142bb5169: mov rcx, qword ptr [rbp - 0x40]
    rcx = v15843;

    // 0x142bb516d: sub rcx, rbx
    rcx = v16850;

    // 0x142bb517d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v15800;

    // 0x142bb5181: add rcx, qword ptr [rbp - 0x90]
    rcx = v13687;

    // 0x142bb5188: add rcx, rbx
    rcx = v16872;

    // 0x142bb518b: mov rdx, rcx
    rdx = v16880;

    // 0x142bb519b: mov rdx, qword ptr [rbp - 0x88]
    rdx = v13494;

    // 0x142bb51a6: add rcx, rax
    rcx = v16892;

    // 0x142bb51b0: sub r9, r13
    r9 = v16432;

    // 0x142bb51bd: add rax, r9
    rax = v16933;

    // 0x142bb51c4: add r14, qword ptr [rbp - 0x50]
    r14 = v15827;

    // 0x142bb51c8: add r14, r10
    r14 = v16947;

    // 0x142bb51cb: add r14, r11
    r14 = v16955;

    // 0x142bb51ce: add r14, r13
    r14 = v16963;

    // 0x142bb51d1: add r14, rax
    r14 = v16971;

    // 0x142bb51ec: pop rbp
    rbp = v11793;

    // 0x14042138e: mov rsp, r12
    rsp = v16714;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v16265;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v16299;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v16498;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v16513;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v16558;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v16593;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v16706;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v16743;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v16762;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v16791;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v16822;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v16837;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042139e: ret
    rsp = 0x7fff001ff160;

    // 0x1403bdde8: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xdd;
    *(uint64_t*)0x7fff001fee38 = 0x1403bdded;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t373;
    *(uint8_t*)0x7fff001fee4e = t374;
    *(uint8_t*)0x7fff001fee4d = t375;
    *(uint8_t*)0x7fff001fee4c = t376;
    *(uint8_t*)0x7fff001fee4b = t377;
    *(uint8_t*)0x7fff001fee4a = t378;
    *(uint8_t*)0x7fff001fee49 = t379;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t380;
    *(uint8_t*)0x7fff001fee76 = t381;
    *(uint8_t*)0x7fff001fee75 = t382;
    *(uint8_t*)0x7fff001fee74 = t383;
    *(uint8_t*)0x7fff001fee73 = t384;
    *(uint8_t*)0x7fff001fee72 = t385;
    *(uint8_t*)0x7fff001fee71 = t386;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t387;
    *(uint8_t*)0x7fff001fee96 = t388;
    *(uint8_t*)0x7fff001fee95 = t389;
    *(uint8_t*)0x7fff001fee94 = t390;
    *(uint8_t*)0x7fff001fee93 = t391;
    *(uint8_t*)0x7fff001fee92 = t392;
    *(uint8_t*)0x7fff001fee91 = t393;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t394;
    *(uint8_t*)0x7fff001feece = t395;
    *(uint8_t*)0x7fff001feecd = t396;
    *(uint8_t*)0x7fff001feecc = t397;
    *(uint8_t*)0x7fff001feecb = t398;
    *(uint8_t*)0x7fff001feeca = t399;
    *(uint8_t*)0x7fff001feec9 = t400;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t401;
    *(uint8_t*)0x7fff001fee26 = t402;
    *(uint8_t*)0x7fff001fee25 = t403;
    *(uint8_t*)0x7fff001fee24 = t404;
    *(uint8_t*)0x7fff001fee23 = t405;
    *(uint8_t*)0x7fff001fee22 = t406;
    *(uint8_t*)0x7fff001fee21 = t407;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t408;
    *(uint8_t*)0x7fff001fef2e = t409;
    *(uint8_t*)0x7fff001fef2d = t410;
    *(uint8_t*)0x7fff001fef2c = t411;
    *(uint8_t*)0x7fff001fef2b = t412;
    *(uint8_t*)0x7fff001fef2a = t413;
    *(uint8_t*)0x7fff001fef29 = t414;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t415;
    *(uint8_t*)0x7fff001fef3e = t416;
    *(uint8_t*)0x7fff001fef3d = t417;
    *(uint8_t*)0x7fff001fef3c = t418;
    *(uint8_t*)0x7fff001fef3b = t419;
    *(uint8_t*)0x7fff001fef3a = t420;
    *(uint8_t*)0x7fff001fef39 = t421;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t422;
    *(uint8_t*)0x7fff001fef46 = t423;
    *(uint8_t*)0x7fff001fef45 = t424;
    *(uint8_t*)0x7fff001fef44 = t425;
    *(uint8_t*)0x7fff001fef43 = t426;
    *(uint8_t*)0x7fff001fef42 = t427;
    *(uint8_t*)0x7fff001fef41 = t428;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t429;
    *(uint8_t*)0x7fff001fef66 = t430;
    *(uint8_t*)0x7fff001fef65 = t431;
    *(uint8_t*)0x7fff001fef64 = t432;
    *(uint8_t*)0x7fff001fef63 = t433;
    *(uint8_t*)0x7fff001fef62 = t434;
    *(uint8_t*)0x7fff001fef61 = t435;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t436;
    *(uint8_t*)0x7fff001fef96 = t437;
    *(uint8_t*)0x7fff001fef95 = t438;
    *(uint8_t*)0x7fff001fef94 = t439;
    *(uint8_t*)0x7fff001fef93 = t440;
    *(uint8_t*)0x7fff001fef92 = t441;
    *(uint8_t*)0x7fff001fef91 = t442;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t443;
    *(uint8_t*)0x7fff001fef9e = t444;
    *(uint8_t*)0x7fff001fef9d = t445;
    *(uint8_t*)0x7fff001fef9c = t446;
    *(uint8_t*)0x7fff001fef9b = t447;
    *(uint8_t*)0x7fff001fef9a = t448;
    *(uint8_t*)0x7fff001fef99 = t449;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t450;
    *(uint8_t*)0x7fff001fefb6 = t451;
    *(uint8_t*)0x7fff001fefb5 = t452;
    *(uint8_t*)0x7fff001fefb4 = t453;
    *(uint8_t*)0x7fff001fefb3 = t454;
    *(uint8_t*)0x7fff001fefb2 = t455;
    *(uint8_t*)0x7fff001fefb1 = t456;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403bddf7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14019ab17: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14019ab28: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1413e4d9b: push rbp
    *(uint8_t*)0x7fff001fee37 = t429;
    *(uint8_t*)0x7fff001fee36 = t430;
    *(uint8_t*)0x7fff001fee35 = t431;
    *(uint8_t*)0x7fff001fee34 = t432;
    *(uint8_t*)0x7fff001fee33 = t433;
    *(uint8_t*)0x7fff001fee32 = t434;
    *(uint8_t*)0x7fff001fee31 = t435;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413e4daa: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x1413e4db6: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t457;
    *(uint8_t*)0x7fff001fed2e = t458;
    *(uint8_t*)0x7fff001fed2d = t459;
    *(uint8_t*)0x7fff001fed2c = t460;
    *(uint8_t*)0x7fff001fed2b = t461;
    *(uint8_t*)0x7fff001fed2a = t462;
    *(uint8_t*)0x7fff001fed29 = t463;
    *(uint64_t*)0x7fff001fed28 = v2805;

    // 0x1413e4dc5: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2818;

    // 0x1413e4dd5: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xd51577d4e55f5a02;

    // 0x1413e4dde: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2848;

    // 0x1413e4dfa: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t464;
    *(uint8_t*)0x7fff001fedde = t465;
    *(uint8_t*)0x7fff001feddd = t466;
    *(uint8_t*)0x7fff001feddc = t467;
    *(uint8_t*)0x7fff001feddb = t468;
    *(uint8_t*)0x7fff001fedda = t469;
    *(uint8_t*)0x7fff001fedd9 = t470;
    *(uint64_t*)0x7fff001fedd8 = v2869;

    // 0x1413e4e0c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t471;
    *(uint8_t*)0x7fff001fedfe = t472;
    *(uint8_t*)0x7fff001fedfd = t473;
    *(uint8_t*)0x7fff001fedfc = t474;
    *(uint8_t*)0x7fff001fedfb = t475;
    *(uint8_t*)0x7fff001fedfa = t476;
    *(uint8_t*)0x7fff001fedf9 = t477;
    *(uint64_t*)0x7fff001fedf8 = v2898;

    // 0x1413e4e10: cmp rax, rdx
    *(bytes<0>*)<sym> = t478;

    // 0x1413e4e13: adc ecx, 0
    *(bytes<0>*)<sym> = t479;

    // 0x1413e4e1b: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t480;
    *(uint8_t*)0x7fff001fed26 = t481;
    *(uint8_t*)0x7fff001fed25 = t482;
    *(uint8_t*)0x7fff001fed24 = t483;
    *(uint8_t*)0x7fff001fed23 = t484;
    *(uint8_t*)0x7fff001fed22 = t485;
    *(uint8_t*)0x7fff001fed21 = t486;
    *(uint64_t*)0x7fff001fed20 = v2933;

    // 0x1413e4e38: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2971;

    // 0x1413e4e48: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t487;
    *(uint8_t*)0x7fff001feda6 = t488;
    *(uint8_t*)0x7fff001feda5 = t489;
    *(uint8_t*)0x7fff001feda4 = t490;
    *(uint8_t*)0x7fff001feda3 = t491;
    *(uint8_t*)0x7fff001feda2 = t492;
    *(uint8_t*)0x7fff001feda1 = t493;
    *(uint64_t*)0x7fff001feda0 = v2988;

    // 0x1413e4e57: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3001;

    // 0x1413e4e63: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3014;

    // 0x1413e4e6f: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3027;

    // 0x1413e4e7b: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t494;
    *(uint8_t*)0x7fff001fed36 = t495;
    *(uint8_t*)0x7fff001fed35 = t496;
    *(uint8_t*)0x7fff001fed34 = t497;
    *(uint8_t*)0x7fff001fed33 = t498;
    *(uint8_t*)0x7fff001fed32 = t499;
    *(uint8_t*)0x7fff001fed31 = t500;
    *(uint64_t*)0x7fff001fed30 = v3040;

    // 0x1413e4e8a: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t501;
    *(uint8_t*)0x7fff001fed16 = t502;
    *(uint8_t*)0x7fff001fed15 = t503;
    *(uint8_t*)0x7fff001fed14 = t504;
    *(uint8_t*)0x7fff001fed13 = t505;
    *(uint8_t*)0x7fff001fed12 = t506;
    *(uint8_t*)0x7fff001fed11 = t507;
    *(uint64_t*)0x7fff001fed10 = v3053;

    // 0x1413e4e99: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t508;
    *(uint8_t*)0x7fff001fed1e = t509;
    *(uint8_t*)0x7fff001fed1d = t510;
    *(uint8_t*)0x7fff001fed1c = t511;
    *(uint8_t*)0x7fff001fed1b = t512;
    *(uint8_t*)0x7fff001fed1a = t513;
    *(uint8_t*)0x7fff001fed19 = t514;
    *(uint64_t*)0x7fff001fed18 = v3066;

    // 0x1413e4ea8: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t515;
    *(uint8_t*)0x7fff001fed0e = t516;
    *(uint8_t*)0x7fff001fed0d = t517;
    *(uint8_t*)0x7fff001fed0c = t518;
    *(uint8_t*)0x7fff001fed0b = t519;
    *(uint8_t*)0x7fff001fed0a = t520;
    *(uint8_t*)0x7fff001fed09 = t521;
    *(uint64_t*)0x7fff001fed08 = v3079;

    // 0x1413e4ed8: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t522;
    *(uint8_t*)0x7fff001fee0e = t523;
    *(uint8_t*)0x7fff001fee0d = t524;
    *(uint8_t*)0x7fff001fee0c = t525;
    *(uint8_t*)0x7fff001fee0b = t526;
    *(uint8_t*)0x7fff001fee0a = t527;
    *(uint8_t*)0x7fff001fee09 = t528;
    *(uint64_t*)0x7fff001fee08 = v3120;

    // 0x1413e4ef9: cmp rcx, rax
    *(bytes<0>*)<sym> = t529;

    // 0x1413e4efc: adc edi, 0
    *(bytes<0>*)<sym> = t530;

    // 0x1413e4eff: cmp rax, 1
    *(bytes<0>*)<sym> = t531;

    // 0x1413e4f03: adc edi, -1
    *(bytes<0>*)<sym> = t532;

    // 0x1413e4f06: sub edi, esi
    *(bytes<0>*)<sym> = t533;

    // 0x1413e4f7f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t534;
    *(uint8_t*)0x7fff001fee16 = t535;
    *(uint8_t*)0x7fff001fee15 = t536;
    *(uint8_t*)0x7fff001fee14 = t537;
    *(uint8_t*)0x7fff001fee13 = t538;
    *(uint8_t*)0x7fff001fee12 = t539;
    *(uint8_t*)0x7fff001fee11 = t540;
    *(uint64_t*)0x7fff001fee10 = v3364;

    // 0x1413e4f96: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t541;
    *(uint8_t*)0x7fff001fedae = t542;
    *(uint8_t*)0x7fff001fedad = t543;
    *(uint8_t*)0x7fff001fedac = t544;
    *(uint8_t*)0x7fff001fedab = t545;
    *(uint8_t*)0x7fff001fedaa = t546;
    *(uint8_t*)0x7fff001feda9 = t547;
    *(uint64_t*)0x7fff001feda8 = v3293;

    // 0x1413e4fc2: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t548;
    *(uint8_t*)0x7fff001fedb6 = t549;
    *(uint8_t*)0x7fff001fedb5 = t550;
    *(uint8_t*)0x7fff001fedb4 = t551;
    *(uint8_t*)0x7fff001fedb3 = t552;
    *(uint8_t*)0x7fff001fedb2 = t553;
    *(uint8_t*)0x7fff001fedb1 = t554;
    *(uint64_t*)0x7fff001fedb0 = v3353;

    // 0x1413e4fd8: mov r14d, ecx
    *(bytes<0>*)<sym> = t555;

    // 0x1413e5000: and r14d, eax
    *(bytes<0>*)<sym> = t556;

    // 0x1413e5003: mov dword ptr [rbp - 0x78], r14d
    *(uint8_t*)0x7fff001fedbb = t557;
    *(uint8_t*)0x7fff001fedba = t558;
    *(uint8_t*)0x7fff001fedb9 = t559;
    *(uint32_t*)0x7fff001fedb8 = v3529;

    // 0x1413e5027: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3573;

    // 0x1413e502e: and ecx, esi
    *(bytes<0>*)<sym> = t560;

    // 0x1413e504a: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v3616;

    // 0x1413e5069: cmp rdx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413e5084: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1413e50a0: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3729;

    // 0x1413e50c2: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t561;
    *(uint8_t*)0x7fff001fed76 = t562;
    *(uint8_t*)0x7fff001fed75 = t563;
    *(uint8_t*)0x7fff001fed74 = t564;
    *(uint8_t*)0x7fff001fed73 = t565;
    *(uint8_t*)0x7fff001fed72 = t566;
    *(uint8_t*)0x7fff001fed71 = t567;
    *(uint64_t*)0x7fff001fed70 = v2863;

    // 0x1413e50d6: cmp rdx, 1
    *(bytes<0>*)<sym> = t568;

    // 0x1413e50da: adc r8d, -1
    *(bytes<0>*)<sym> = t569;

    // 0x1413e50de: sub r8d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t570;

    // 0x1413e50e5: cmp rcx, rdx
    *(bytes<0>*)<sym> = t571;

    // 0x1413e50e8: adc r8d, 0
    *(bytes<0>*)<sym> = t572;

    // 0x1413e5163: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = t573;

    // 0x1413e5170: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t574;
    *(uint8_t*)0x7fff001fedce = t575;
    *(uint8_t*)0x7fff001fedcd = t576;
    *(uint8_t*)0x7fff001fedcc = t577;
    *(uint8_t*)0x7fff001fedcb = t578;
    *(uint8_t*)0x7fff001fedca = t579;
    *(uint8_t*)0x7fff001fedc9 = t580;
    *(uint64_t*)0x7fff001fedc8 = v3885;

    // 0x1413e5199: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t581;
    *(uint8_t*)0x7fff001fed46 = t582;
    *(uint8_t*)0x7fff001fed45 = t583;
    *(uint8_t*)0x7fff001fed44 = t584;
    *(uint8_t*)0x7fff001fed43 = t585;
    *(uint8_t*)0x7fff001fed42 = t586;
    *(uint8_t*)0x7fff001fed41 = t587;
    *(uint64_t*)0x7fff001fed40 = v3981;

    // 0x1413e51b2: mov dword ptr [rbp - 0xac], ecx
    *(uint8_t*)0x7fff001fed84 = t588;
    *(uint32_t*)0x7fff001fed84 = t589;

    // 0x1413e51f8: mov dword ptr [rbp - 0xa8], r8d
    *(uint32_t*)0x7fff001fed88 = t590;

    // 0x1413e523c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4245;

    // 0x1413e52e1: mov qword ptr [rbp - 0xe8], r10
    *(uint64_t*)0x7fff001fed48 = v4395;

    // 0x1413e5359: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413e5366: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4617;

    // 0x1413e53a7: mov ecx, edi
    *(bytes<0>*)<sym> = t591;

    // 0x1413e53a9: and ecx, eax
    *(bytes<0>*)<sym> = t592;

    // 0x1413e53ab: add ecx, ecx
    *(bytes<0>*)<sym> = t593;

    // 0x1413e53ad: lea ebx, [rdi + rax]
    *(bytes<0>*)<sym> = t594;

    // 0x1413e53b5: and ebx, edx
    *(bytes<0>*)<sym> = t595;

    // 0x1413e53b7: neg ecx
    *(bytes<0>*)<sym> = t596;

    // 0x1413e53b9: lea r11d, [rdi + rcx]
    *(bytes<0>*)<sym> = t597;

    // 0x1413e53bd: add r11d, 0x209422
    *(bytes<0>*)<sym> = t598;

    // 0x1413e53c4: and r11d, edx
    *(bytes<0>*)<sym> = t599;

    // 0x1413e53d8: and edx, 0x218cb8
    *(bytes<0>*)<sym> = t600;

    // 0x1413e53e1: cmp ebx, eax
    *(bytes<0>*)<sym> = t601;

    // 0x1413e53e9: cmp r11d, ebx
    *(bytes<0>*)<sym> = t602;

    // 0x1413e53f0: add esi, r8d
    *(bytes<0>*)<sym> = t603;

    // 0x1413e53f8: lea ecx, [rsi + rax]
    *(bytes<0>*)<sym> = t604;

    // 0x1413e53fd: sub ecx, edx
    *(bytes<0>*)<sym> = t605;

    // 0x1413e53ff: sub ecx, edi
    *(bytes<0>*)<sym> = t606;

    // 0x1413e5410: and ebx, ecx
    *(bytes<0>*)<sym> = t607;

    // 0x1413e5412: and r9d, ecx
    *(bytes<0>*)<sym> = t608;

    // 0x1413e5420: and ecx, 0x7e0a
    *(bytes<0>*)<sym> = t609;

    // 0x1413e5429: cmp ebx, eax
    *(bytes<0>*)<sym> = t610;

    // 0x1413e5431: test esi, 0xffffff
    *(bytes<0>*)<sym> = t611;

    // 0x1413e543a: and eax, r8d
    *(bytes<0>*)<sym> = t612;

    // 0x1413e543d: or eax, r14d
    *(bytes<0>*)<sym> = t613;

    // 0x1413e5442: or edx, edi
    *(bytes<0>*)<sym> = t614;

    // 0x1413e5448: and esi, edi
    *(bytes<0>*)<sym> = t615;

    // 0x1413e544c: cmp r9d, ebx
    *(bytes<0>*)<sym> = t616;

    // 0x1413e545d: mov qword ptr [r12 + r8], rdi
    *(uint64_t*)0x7fff001fed98 = v5032;

    // 0x1413e5464: or edx, esi
    *(bytes<0>*)<sym> = t617;

    // 0x1413e5466: or edx, ecx
    *(bytes<0>*)<sym> = t618;

    // 0x1413e5468: add eax, r10d
    *(bytes<0>*)<sym> = t619;

    // 0x1413e546b: sub eax, edx
    *(bytes<0>*)<sym> = t620;

    // 0x1413e546d: add eax, 0x3f05
    *(bytes<0>*)<sym> = t621;

    // 0x1413e5486: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t622;
    *(uint8_t*)0x7fff001fed3e = t623;
    *(uint8_t*)0x7fff001fed3d = t624;
    *(uint8_t*)0x7fff001fed3c = t625;
    *(uint8_t*)0x7fff001fed3b = t626;
    *(uint8_t*)0x7fff001fed3a = t627;
    *(uint8_t*)0x7fff001fed39 = t628;
    *(uint64_t*)0x7fff001fed38 = v5108;

    // 0x1413e54a9: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x7fff001fed07 = t629;
    *(uint8_t*)0x7fff001fed06 = t630;
    *(uint8_t*)0x7fff001fed05 = t631;
    *(uint8_t*)0x7fff001fed04 = t632;
    *(uint8_t*)0x7fff001fed03 = t633;
    *(uint8_t*)0x7fff001fed02 = t634;
    *(uint8_t*)0x7fff001fed01 = t635;
    *(uint64_t*)0x7fff001fed00 = v5142;

    // 0x1413e54c5: cmp rax, qword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t636;

    // 0x1413e54cd: adc ecx, 0
    *(bytes<0>*)<sym> = t637;

    // 0x1413e55a8: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413e55af: mov dword ptr [rbp - 0x9c], esi
    *(uint32_t*)0x7fff001fed94 = 0x1;

    // 0x1413e55c2: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v5364;

    // 0x1413e55eb: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v5409;

    // 0x1413e55ff: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413e5606: mov dword ptr [rbp - 0xa4], r8d
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x1413e564c: cmp r11, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413e5657: mov dword ptr [rbp - 0xa0], eax
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x1413e5695: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5726;

    // 0x1413e5800: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe15b66d1b2eb4036;

    // 0x1413e5810: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6154;

    // 0x1413e5848: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6225;

    // 0x1413e5918: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6468;

    // 0x1413e5966: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x1d;
    *(uint8_t*)0x7fff001fed01 = 0xc4;
    *(uint64_t*)0x7fff001fed00 = v5805;

    // 0x1413e5983: cmp r11, rcx
    *(bytes<0>*)<sym> = t638;

    // 0x1413e5996: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6607;

    // 0x1413e59c9: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t639;
    *(uint8_t*)0x7fff001fedd6 = t640;
    *(uint8_t*)0x7fff001fedd5 = t641;
    *(uint8_t*)0x7fff001fedd4 = t642;
    *(uint8_t*)0x7fff001fedd3 = t643;
    *(uint8_t*)0x7fff001fedd2 = t644;
    *(uint8_t*)0x7fff001fedd1 = t645;
    *(uint64_t*)0x7fff001fedd0 = v6678;

    // 0x1413e5a31: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v6804;

    // 0x1413e5a35: mov edx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t573;

    // 0x1413e5a3a: and ecx, edx
    *(bytes<0>*)<sym> = t646;

    // 0x1413e5a3c: mov edx, dword ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = t589;

    // 0x1413e5a42: and ecx, edx
    *(bytes<0>*)<sym> = t647;

    // 0x1413e5a44: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t648;
    *(uint8_t*)0x7fff001fedee = t649;
    *(uint8_t*)0x7fff001feded = t650;
    *(uint8_t*)0x7fff001fedec = t651;
    *(uint8_t*)0x7fff001fedeb = t652;
    *(uint8_t*)0x7fff001fedea = t653;
    *(uint8_t*)0x7fff001fede9 = t654;
    *(uint64_t*)0x7fff001fede8 = v6846;

    // 0x1413e5a4a: mov r9d, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t590;

    // 0x1413e5a51: and ecx, r9d
    *(bytes<0>*)<sym> = t655;

    // 0x1413e5a56: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6877;

    // 0x1413e5a99: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t656;
    *(uint8_t*)0x7fff001fedb6 = t657;
    *(uint8_t*)0x7fff001fedb5 = t658;
    *(uint8_t*)0x7fff001fedb4 = t659;
    *(uint8_t*)0x7fff001fedb3 = t660;
    *(uint8_t*)0x7fff001fedb2 = t661;
    *(uint8_t*)0x7fff001fedb1 = t662;
    *(uint64_t*)0x7fff001fedb0 = v6784;

    // 0x1413e5af1: and ebx, r9d
    *(bytes<0>*)<sym> = t663;

    // 0x1413e5b2b: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v7131;

    // 0x1413e5b40: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t664;
    *(uint8_t*)0x7fff001fedbe = t665;
    *(uint8_t*)0x7fff001fedbd = t666;
    *(uint8_t*)0x7fff001fedbc = t667;
    *(uint8_t*)0x7fff001fedbb = t668;
    *(uint8_t*)0x7fff001fedba = t669;
    *(uint8_t*)0x7fff001fedb9 = t670;
    *(uint64_t*)0x7fff001fedb8 = v7175;

    // 0x1413e5b86: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v7268;

    // 0x1413e5ba6: cmp r9d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413e5bc2: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413e5c1b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7446;

    // 0x1413e5c29: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v7410;

    // 0x1413e5cb0: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v7113;

    // 0x1413e5cc2: mov qword ptr [r12], r11
    *(uint64_t*)0x7fff001fee40 = v7276;

    // 0x1413e5cc6: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t671;
    *(uint8_t*)0x7fff001fee4e = t672;
    *(uint8_t*)0x7fff001fee4d = t673;
    *(uint8_t*)0x7fff001fee4c = t674;
    *(uint8_t*)0x7fff001fee4b = t675;
    *(uint8_t*)0x7fff001fee4a = t676;
    *(uint8_t*)0x7fff001fee49 = t677;
    *(uint64_t*)0x7fff001fee48 = v7678;

    // 0x1413e5ccb: mov ecx, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t678;

    // 0x1413e5d18: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t679;
    *(uint8_t*)0x7fff001fee76 = t680;
    *(uint8_t*)0x7fff001fee75 = t681;
    *(uint8_t*)0x7fff001fee74 = t682;
    *(uint8_t*)0x7fff001fee73 = t683;
    *(uint8_t*)0x7fff001fee72 = t684;
    *(uint8_t*)0x7fff001fee71 = t685;
    *(uint64_t*)0x7fff001fee70 = v7788;

    // 0x1413e5d5d: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v7863;

    // 0x1413e5d87: mov qword ptr [r11 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t686;
    *(uint8_t*)0x7fff001feece = t687;
    *(uint8_t*)0x7fff001feecd = t688;
    *(uint8_t*)0x7fff001feecc = t689;
    *(uint8_t*)0x7fff001feecb = t690;
    *(uint8_t*)0x7fff001feeca = t691;
    *(uint8_t*)0x7fff001feec9 = t692;
    *(uint64_t*)0x7fff001feec8 = v7911;

    // 0x1413e5da6: mov qword ptr [r11 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v7955;

    // 0x1413e5dbd: mov qword ptr [r11 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t693;
    *(uint8_t*)0x7fff001fef46 = t694;
    *(uint8_t*)0x7fff001fef45 = t695;
    *(uint8_t*)0x7fff001fef44 = t696;
    *(uint8_t*)0x7fff001fef43 = t697;
    *(uint8_t*)0x7fff001fef42 = t698;
    *(uint8_t*)0x7fff001fef41 = t699;
    *(uint64_t*)0x7fff001fef40 = v8002;

    // 0x1413e5dd9: mov qword ptr [r11 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t700;
    *(uint8_t*)0x7fff001fef66 = t701;
    *(uint8_t*)0x7fff001fef65 = t702;
    *(uint8_t*)0x7fff001fef64 = t703;
    *(uint8_t*)0x7fff001fef63 = t704;
    *(uint8_t*)0x7fff001fef62 = t705;
    *(uint8_t*)0x7fff001fef61 = t706;
    *(uint64_t*)0x7fff001fef60 = v8037;

    // 0x1413e5dfc: mov qword ptr [r11 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t707;
    *(uint8_t*)0x7fff001fef9e = t708;
    *(uint8_t*)0x7fff001fef9d = t709;
    *(uint8_t*)0x7fff001fef9c = t710;
    *(uint8_t*)0x7fff001fef9b = t711;
    *(uint8_t*)0x7fff001fef9a = t712;
    *(uint8_t*)0x7fff001fef99 = t713;
    *(uint64_t*)0x7fff001fef98 = v8068;

    // 0x1413e5e44: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t714;
    *(uint8_t*)0x7fff001fefb6 = t715;
    *(uint8_t*)0x7fff001fefb5 = t716;
    *(uint8_t*)0x7fff001fefb4 = t717;
    *(uint8_t*)0x7fff001fefb3 = t718;
    *(uint8_t*)0x7fff001fefb2 = t719;
    *(uint8_t*)0x7fff001fefb1 = t720;
    *(uint64_t*)0x7fff001fefb0 = v8167;

    // 0x1413e5ed6: mov qword ptr [r14 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8342;

    // 0x140aeb026: push rbp
    *(uint8_t*)0x7fff001fee37 = t721;
    *(uint8_t*)0x7fff001fee36 = t722;
    *(uint8_t*)0x7fff001fee35 = t723;
    *(uint8_t*)0x7fff001fee34 = t724;
    *(uint8_t*)0x7fff001fee33 = t725;
    *(uint8_t*)0x7fff001fee32 = t726;
    *(uint8_t*)0x7fff001fee31 = t727;
    *(uint64_t*)0x7fff001fee30 = v8529;

    // 0x140aeb035: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xe2;
    *(uint8_t*)0x7fff001fedc6 = 0xe6;
    *(uint8_t*)0x7fff001fedc5 = 0x51;
    *(uint8_t*)0x7fff001fedc4 = 0x3d;
    *(uint8_t*)0x7fff001fedc3 = 0xfd;
    *(uint8_t*)0x7fff001fedc2 = 0xd7;
    *(uint8_t*)0x7fff001fedc1 = 0x7f;
    *(uint64_t*)0x7fff001fedc0 = v8556;

    // 0x140aeb03e: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t728;
    *(uint8_t*)0x7fff001fed5e = t729;
    *(uint8_t*)0x7fff001fed5d = t730;
    *(uint8_t*)0x7fff001fed5c = t731;
    *(uint8_t*)0x7fff001fed5b = t732;
    *(uint8_t*)0x7fff001fed5a = t733;
    *(uint8_t*)0x7fff001fed59 = t734;
    *(uint64_t*)0x7fff001fed58 = v8569;

    // 0x140aeb066: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf06333f49f7eb474;

    // 0x140aeb06d: mov dword ptr [rbp - 8], edi
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x140aeb07c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5ea2892c896fb160;

    // 0x140aeb082: mov dword ptr [rbp - 0x10], edx
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x140aeb097: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x5ea2892c896fb15f;

    // 0x140aeb09d: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140aeb0f1: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t735;
    *(uint8_t*)0x7fff001fed6e = t736;
    *(uint8_t*)0x7fff001fed6d = t737;
    *(uint8_t*)0x7fff001fed6c = t738;
    *(uint8_t*)0x7fff001fed6b = t739;
    *(uint8_t*)0x7fff001fed6a = t740;
    *(uint8_t*)0x7fff001fed69 = t741;
    *(uint64_t*)0x7fff001fed68 = v8743;

    // 0x140aeb100: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t742;
    *(uint8_t*)0x7fff001fed66 = t743;
    *(uint8_t*)0x7fff001fed65 = t744;
    *(uint8_t*)0x7fff001fed64 = t745;
    *(uint8_t*)0x7fff001fed63 = t746;
    *(uint8_t*)0x7fff001fed62 = t747;
    *(uint8_t*)0x7fff001fed61 = t748;
    *(uint64_t*)0x7fff001fed60 = v8756;

    // 0x140aeb10f: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v8769;

    // 0x140aeb11b: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8782;

    // 0x140aeb12a: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8795;

    // 0x140aeb139: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t749;
    *(uint8_t*)0x7fff001fed46 = t750;
    *(uint8_t*)0x7fff001fed45 = t751;
    *(uint8_t*)0x7fff001fed44 = t752;
    *(uint8_t*)0x7fff001fed43 = t753;
    *(uint8_t*)0x7fff001fed42 = t754;
    *(uint8_t*)0x7fff001fed41 = t755;
    *(uint64_t*)0x7fff001fed40 = v8808;

    // 0x140aeb148: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t756;
    *(uint8_t*)0x7fff001fed3e = t757;
    *(uint8_t*)0x7fff001fed3d = t758;
    *(uint8_t*)0x7fff001fed3c = t759;
    *(uint8_t*)0x7fff001fed3b = t760;
    *(uint8_t*)0x7fff001fed3a = t761;
    *(uint8_t*)0x7fff001fed39 = t762;
    *(uint64_t*)0x7fff001fed38 = v8821;

    // 0x140aeb157: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t763;
    *(uint8_t*)0x7fff001fed36 = t764;
    *(uint8_t*)0x7fff001fed35 = t765;
    *(uint8_t*)0x7fff001fed34 = t766;
    *(uint8_t*)0x7fff001fed33 = t767;
    *(uint8_t*)0x7fff001fed32 = t768;
    *(uint8_t*)0x7fff001fed31 = t769;
    *(uint64_t*)0x7fff001fed30 = v8834;

    // 0x140aeb166: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t770;
    *(uint8_t*)0x7fff001fed2e = t771;
    *(uint8_t*)0x7fff001fed2d = t772;
    *(uint8_t*)0x7fff001fed2c = t773;
    *(uint8_t*)0x7fff001fed2b = t774;
    *(uint8_t*)0x7fff001fed2a = t775;
    *(uint8_t*)0x7fff001fed29 = t776;
    *(uint64_t*)0x7fff001fed28 = v8847;

    // 0x140aeb177: mov qword ptr [rsi + rax], r8
    *(uint64_t*)0x7fff001ff0f8 = v8733;

    // 0x140aeb24d: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v9110;

    // 0x140aeb27b: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v9170;

    // 0x140aeb2a9: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v9230;

    // 0x140aeb2ba: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0xc5;
    *(uint8_t*)0x7fff001fede6 = 0x59;
    *(uint8_t*)0x7fff001fede5 = 0xb9;
    *(uint8_t*)0x7fff001fede4 = 0x2a;
    *(uint8_t*)0x7fff001fede3 = 0xc;
    *(uint8_t*)0x7fff001fede2 = 0xeb;
    *(uint8_t*)0x7fff001fede1 = 0x15;
    *(uint64_t*)0x7fff001fede0 = v8582;

    // 0x140aeb305: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v9350;

    // 0x140aeb324: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v8519;

    // 0x140aeb3a4: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x60;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x4;
    *(uint64_t*)0x7fff001fedf0 = v9422;

    // 0x140aeb445: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc549209286cb9432;

    // 0x140aeb456: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9734;

    // 0x140aeb46b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9749;

    // 0x140aeb48d: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9770;

    // 0x140aeb547: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9987;

    // 0x140aeb55f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xf7;
    *(uint8_t*)0x7fff001fed9e = 0x94;
    *(uint8_t*)0x7fff001fed9d = 0xf7;
    *(uint8_t*)0x7fff001fed9c = 0xbf;
    *(uint8_t*)0x7fff001fed9b = 0xdf;
    *(uint8_t*)0x7fff001fed9a = 0xf6;
    *(uint8_t*)0x7fff001fed99 = 0x77;
    *(uint64_t*)0x7fff001fed98 = v10019;

    // 0x140aeb573: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9834;

    // 0x140aeb5b0: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xb9;
    *(uint8_t*)0x7fff001feda6 = 0x41;
    *(uint8_t*)0x7fff001feda5 = 0x6d;
    *(uint8_t*)0x7fff001feda4 = 0x8f;
    *(uint8_t*)0x7fff001feda3 = 0xfe;
    *(uint8_t*)0x7fff001feda2 = 0x68;
    *(uint8_t*)0x7fff001feda1 = 0x41;
    *(uint64_t*)0x7fff001feda0 = v10119;

    // 0x140aeb5c5: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10143;

    // 0x140aeb5f8: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x46;
    *(uint8_t*)0x7fff001fed8e = 0xfb;
    *(uint8_t*)0x7fff001fed8d = 0x19;
    *(uint8_t*)0x7fff001fed8c = 0x46;
    *(uint8_t*)0x7fff001fed8b = 0xb3;
    *(uint8_t*)0x7fff001fed8a = 0x77;
    *(uint8_t*)0x7fff001fed89 = 0x45;
    *(uint64_t*)0x7fff001fed88 = v10212;

    // 0x140aeb68d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10393;

    // 0x140aeb695: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v10406;

    // 0x140aeb6a6: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x4058502c4952ec9f;

    // 0x140aeb6a9: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140aeb6e9: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc7138abaf4a9dbbd;

    // 0x140aeb6ec: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140aeb729: cmp r9, rax
    *(bytes<0>*)<sym> = 0x4315e5e72e963c3;

    // 0x140aeb73e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10588;

    // 0x140aeb757: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10605;

    // 0x140aeb76d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10622;

    // 0x140aeb77f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10637;

    // 0x140aeb7a4: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x40;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x3d;
    *(uint64_t*)0x7fff001fee08 = v10676;

    // 0x140aeb7c7: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x1d;
    *(uint8_t*)0x7fff001fee16 = 0x19;
    *(uint8_t*)0x7fff001fee15 = 0xae;
    *(uint8_t*)0x7fff001fee14 = 0xc0;
    *(uint8_t*)0x7fff001fee13 = 0xc2;
    *(uint8_t*)0x7fff001fee12 = 0x28;
    *(uint8_t*)0x7fff001fee11 = 0x42;
    *(uint64_t*)0x7fff001fee10 = v10713;

    // 0x140aeb844: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10880;

    // 0x140aeb84b: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x15;
    *(uint8_t*)0x7fff001fedfe = 0xba;
    *(uint8_t*)0x7fff001fedfd = 0xa1;
    *(uint8_t*)0x7fff001fedfc = 0x67;
    *(uint8_t*)0x7fff001fedfb = 0x39;
    *(uint8_t*)0x7fff001fedfa = 0xd5;
    *(uint8_t*)0x7fff001fedf9 = 0x99;
    *(uint64_t*)0x7fff001fedf8 = v10904;

    // 0x140aeb8bd: mov qword ptr [rdx], r10
    *(uint8_t*)0x7fff001fee47 = 0x15;
    *(uint8_t*)0x7fff001fee46 = 0xba;
    *(uint8_t*)0x7fff001fee45 = 0xa1;
    *(uint8_t*)0x7fff001fee44 = 0x67;
    *(uint8_t*)0x7fff001fee43 = 0x39;
    *(uint8_t*)0x7fff001fee42 = 0xd5;
    *(uint8_t*)0x7fff001fee41 = 0x99;
    *(uint64_t*)0x7fff001fee40 = v10904;

    // 0x140aeb8c0: mov qword ptr [rdx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t777;
    *(uint8_t*)0x7fff001fee4e = t778;
    *(uint8_t*)0x7fff001fee4d = t779;
    *(uint8_t*)0x7fff001fee4c = t780;
    *(uint8_t*)0x7fff001fee4b = t781;
    *(uint8_t*)0x7fff001fee4a = t782;
    *(uint8_t*)0x7fff001fee49 = t783;
    *(uint64_t*)0x7fff001fee48 = v10993;

    // 0x140aeb8ed: mov qword ptr [rdx + 0x48], rax
    *(uint64_t*)0x7fff001fee88 = v11092;

    // 0x140aeb906: mov qword ptr [rdx + 0x50], rax
    *(uint64_t*)0x7fff001fee90 = v11127;

    // 0x140aeb922: mov qword ptr [rdx + 0x88], rax
    *(uint64_t*)0x7fff001feec8 = v11162;

    // 0x140aeb972: mov qword ptr [rdx + 0xd8], r12
    *(uint64_t*)0x7fff001fef18 = v11254;

    // 0x140aeb979: mov qword ptr [rdx + 0xe0], rax
    *(uint64_t*)0x7fff001fef20 = v11262;

    // 0x140aeb995: mov qword ptr [rdx + 0xf8], rdi
    *(uint64_t*)0x7fff001fef38 = v11308;

    // 0x140aeb9b4: mov qword ptr [rdx + 0x120], rdi
    *(uint64_t*)0x7fff001fef60 = v11343;

    // 0x140aeb9d3: mov qword ptr [rdx + 0x150], rdi
    *(uint64_t*)0x7fff001fef90 = v11378;

    // 0x140aeb9f2: mov qword ptr [rdx + 0x158], rdi
    *(uint64_t*)0x7fff001fef98 = v11413;

    // 0x140aeba79: mov qword ptr [rdx + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v11569;

    // 0x140aeba9a: mov qword ptr [rdx + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v11599;

    // 0x140aebabf: mov qword ptr [rdx + 0x1a8], rdi
    *(uint64_t*)0x7fff001fefe8 = v11642;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v11797;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint128_t*)0x7fff001ff128 = 0x0;
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint8_t*)0x7fff001ff120 = 0x0;
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint128_t*)0x7fff001ff118 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t784;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff117 = v2644;
    *(uint8_t*)0x7fff001ff116 = v2645;
    *(uint8_t*)0x7fff001ff115 = v2646;
    *(uint8_t*)0x7fff001ff114 = v2647;
    *(uint8_t*)0x7fff001ff113 = v2648;
    *(uint8_t*)0x7fff001ff112 = v2649;
    *(uint8_t*)0x7fff001ff111 = v2650;
    *(uint8_t*)0x7fff001ff110 = v2651;
    *(uint8_t*)0x7fff001ff10f = v8176;
    *(uint8_t*)0x7fff001ff10e = v8177;
    *(uint8_t*)0x7fff001ff10d = v8178;
    *(uint8_t*)0x7fff001ff10c = v8179;
    *(uint8_t*)0x7fff001ff10b = v8180;
    *(uint8_t*)0x7fff001ff10a = v8181;
    *(uint8_t*)0x7fff001ff109 = v8182;
    *(uint128_t*)0x7fff001ff108 = v11883;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint8_t*)0x7fff001ff100 = 0x0;
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x0;
    *(uint128_t*)0x7fff001ff0e8 = 0x0;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint8_t*)0x7fff001ff0e0 = 0x0;
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint128_t*)0x7fff001ff0d8 = 0x0;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint8_t*)0x7fff001ff0d0 = 0x0;
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t785;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0a7 = v2494;
    *(uint8_t*)0x7fff001ff0a6 = v2495;
    *(uint8_t*)0x7fff001ff0a5 = v2496;
    *(uint8_t*)0x7fff001ff0a4 = v2497;
    *(uint8_t*)0x7fff001ff0a3 = v2498;
    *(uint8_t*)0x7fff001ff0a2 = v2499;
    *(uint8_t*)0x7fff001ff0a1 = v2500;
    *(uint8_t*)0x7fff001ff0a0 = v2501;
    *(uint8_t*)0x7fff001ff09f = v8011;
    *(uint8_t*)0x7fff001ff09e = v8012;
    *(uint8_t*)0x7fff001ff09d = v8013;
    *(uint8_t*)0x7fff001ff09c = v8014;
    *(uint8_t*)0x7fff001ff09b = v8015;
    *(uint8_t*)0x7fff001ff09a = v8016;
    *(uint8_t*)0x7fff001ff099 = v8017;
    *(uint128_t*)0x7fff001ff098 = v12094;
    *(uint128_t*)0x7fff001ff088 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t786;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff087 = v2450;
    *(uint8_t*)0x7fff001ff086 = v2451;
    *(uint8_t*)0x7fff001ff085 = v2452;
    *(uint8_t*)0x7fff001ff084 = v2453;
    *(uint8_t*)0x7fff001ff083 = v2454;
    *(uint8_t*)0x7fff001ff082 = v2455;
    *(uint8_t*)0x7fff001ff081 = v2456;
    *(uint8_t*)0x7fff001ff07f = v11282;
    *(uint8_t*)0x7fff001ff07e = v11283;
    *(uint8_t*)0x7fff001ff07d = v11284;
    *(uint8_t*)0x7fff001ff07c = v11285;
    *(uint8_t*)0x7fff001ff07b = v11286;
    *(uint8_t*)0x7fff001ff07a = v11287;
    *(uint8_t*)0x7fff001ff079 = v11288;
    *(uint128_t*)0x7fff001ff078 = v12155;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x1;
    *(uint8_t*)0x7fff001ff05b = 0x40;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x3d;
    *(uint128_t*)0x7fff001ff058 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x7f;
    *(uint8_t*)0x7fff001ff044 = 0xff;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x1f;
    *(uint8_t*)0x7fff001ff041 = 0xf0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x2;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t787;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2143;
    *(uint8_t*)0x7fff001fefd6 = v2144;
    *(uint8_t*)0x7fff001fefd5 = v2145;
    *(uint8_t*)0x7fff001fefd4 = v2146;
    *(uint8_t*)0x7fff001fefd3 = v2147;
    *(uint8_t*)0x7fff001fefd2 = v2148;
    *(uint8_t*)0x7fff001fefd1 = v2149;
    *(uint8_t*)0x7fff001fefd0 = v2150;
    *(uint8_t*)0x7fff001fefcf = v7797;
    *(uint8_t*)0x7fff001fefce = v7798;
    *(uint8_t*)0x7fff001fefcd = v7799;
    *(uint8_t*)0x7fff001fefcc = v7800;
    *(uint8_t*)0x7fff001fefcb = v7801;
    *(uint8_t*)0x7fff001fefca = v7802;
    *(uint8_t*)0x7fff001fefc9 = v7803;
    *(uint128_t*)0x7fff001fefc8 = v12486;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t788;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v11036;
    *(uint8_t*)0x7fff001fefa6 = v11037;
    *(uint8_t*)0x7fff001fefa5 = v11038;
    *(uint8_t*)0x7fff001fefa4 = v11039;
    *(uint8_t*)0x7fff001fefa3 = v11040;
    *(uint8_t*)0x7fff001fefa2 = v11041;
    *(uint8_t*)0x7fff001fefa1 = v11042;
    *(uint8_t*)0x7fff001fef9f = v11025;
    *(uint8_t*)0x7fff001fef9e = v11026;
    *(uint8_t*)0x7fff001fef9d = v11027;
    *(uint8_t*)0x7fff001fef9c = v11028;
    *(uint8_t*)0x7fff001fef9b = v11029;
    *(uint8_t*)0x7fff001fef9a = v11030;
    *(uint8_t*)0x7fff001fef99 = v11031;
    *(uint128_t*)0x7fff001fef98 = v12577;

    // 0x14020c812: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fef98 = v12632;

    // 0x14020c823: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff13f = 0xd;
    *(uint8_t*)0x7fff001ff13e = 0xc4;
    *(uint8_t*)0x7fff001ff13d = 0x18;
    *(uint8_t*)0x7fff001ff13c = 0x3a;
    *(uint8_t*)0x7fff001ff13b = 0x24;
    *(uint8_t*)0x7fff001ff13a = 0x5c;
    *(uint8_t*)0x7fff001ff139 = 0x2d;
    *(uint64_t*)0x7fff001ff138 = v12653;

    // 0x142bb436d: push rbp
    *(uint8_t*)0x7fff001fef87 = t789;
    *(uint8_t*)0x7fff001fef86 = t790;
    *(uint8_t*)0x7fff001fef85 = t791;
    *(uint8_t*)0x7fff001fef84 = t792;
    *(uint8_t*)0x7fff001fef83 = t793;
    *(uint8_t*)0x7fff001fef82 = t794;
    *(uint8_t*)0x7fff001fef81 = t795;
    *(uint64_t*)0x7fff001fef80 = v11793;

    // 0x142bb4390: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = 0xd;
    *(uint8_t*)0x7fff001feee6 = 0xc4;
    *(uint8_t*)0x7fff001feee5 = 0x18;
    *(uint8_t*)0x7fff001feee4 = 0x3a;
    *(uint8_t*)0x7fff001feee3 = 0x24;
    *(uint8_t*)0x7fff001feee2 = 0x5c;
    *(uint8_t*)0x7fff001feee1 = 0x2d;
    *(uint64_t*)0x7fff001feee0 = v12718;

    // 0x142bb43ae: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xc00acda088208a61;

    // 0x142bb43c1: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xc00acda088208a62;

    // 0x142bb43d3: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xff307eecfbb1014a;

    // 0x142bb43da: mov dword ptr [rbp - 0x20], esi
    *(uint32_t*)0x7fff001fef60 = 0x0;

    // 0x142bb43e9: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xff307eecfbb10149;

    // 0x142bb43f0: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v12816;

    // 0x142bb43fa: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fef58 = v12829;

    // 0x142bb43fe: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fef68 = v12771;

    // 0x142bb44b6: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v13051;

    // 0x142bb44ca: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001feedf = 0x61;
    *(uint8_t*)0x7fff001feede = 0x1d;
    *(uint8_t*)0x7fff001feedd = 0xbd;
    *(uint8_t*)0x7fff001feedc = 0x77;
    *(uint8_t*)0x7fff001feedb = 0xcd;
    *(uint8_t*)0x7fff001feeda = 0x86;
    *(uint8_t*)0x7fff001feed9 = 0x5c;
    *(uint64_t*)0x7fff001feed8 = v13007;

    // 0x142bb4503: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v13144;

    // 0x142bb4524: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fef48 = v13182;

    // 0x142bb4590: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v13204;

    // 0x142bb45c3: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fef50 = v13289;

    // 0x142bb4620: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v13494;

    // 0x142bb463c: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v13539;

    // 0x142bb46be: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fef37 = t796;
    *(uint8_t*)0x7fff001fef36 = t797;
    *(uint8_t*)0x7fff001fef35 = t798;
    *(uint8_t*)0x7fff001fef34 = t799;
    *(uint8_t*)0x7fff001fef33 = t800;
    *(uint8_t*)0x7fff001fef32 = t801;
    *(uint8_t*)0x7fff001fef31 = t802;
    *(uint64_t*)0x7fff001fef30 = v13627;

    // 0x142bb46cb: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fee8f = t803;
    *(uint8_t*)0x7fff001fee8e = t804;
    *(uint8_t*)0x7fff001fee8d = t805;
    *(uint8_t*)0x7fff001fee8c = t806;
    *(uint8_t*)0x7fff001fee8b = t807;
    *(uint8_t*)0x7fff001fee8a = t808;
    *(uint8_t*)0x7fff001fee89 = t809;
    *(uint64_t*)0x7fff001fee88 = v13642;

    // 0x142bb46db: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v13657;

    // 0x142bb46eb: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fee67 = t810;
    *(uint8_t*)0x7fff001fee66 = t811;
    *(uint8_t*)0x7fff001fee65 = t812;
    *(uint8_t*)0x7fff001fee64 = t813;
    *(uint8_t*)0x7fff001fee63 = t814;
    *(uint8_t*)0x7fff001fee62 = t815;
    *(uint8_t*)0x7fff001fee61 = t816;
    *(uint64_t*)0x7fff001fee60 = v13672;

    // 0x142bb46f6: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feef7 = 0x3a;
    *(uint8_t*)0x7fff001feef6 = 0x97;
    *(uint8_t*)0x7fff001feef5 = 0x4e;
    *(uint8_t*)0x7fff001feef4 = 0xae;
    *(uint8_t*)0x7fff001feef3 = 0x47;
    *(uint8_t*)0x7fff001feef2 = 0xa0;
    *(uint8_t*)0x7fff001feef1 = 0xe1;
    *(uint64_t*)0x7fff001feef0 = v13687;

    // 0x142bb4702: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fef3f = t817;
    *(uint8_t*)0x7fff001fef3e = t818;
    *(uint8_t*)0x7fff001fef3d = t819;
    *(uint8_t*)0x7fff001fef3c = t820;
    *(uint8_t*)0x7fff001fef3b = t821;
    *(uint8_t*)0x7fff001fef3a = t822;
    *(uint8_t*)0x7fff001fef39 = t823;
    *(uint64_t*)0x7fff001fef38 = v13700;

    // 0x142bb470b: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v13713;

    // 0x142bb471a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fef40 = v13726;

    // 0x142bb4726: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v13739;

    // 0x142bb4735: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fee9f = t824;
    *(uint8_t*)0x7fff001fee9e = t825;
    *(uint8_t*)0x7fff001fee9d = t826;
    *(uint8_t*)0x7fff001fee9c = t827;
    *(uint8_t*)0x7fff001fee9b = t828;
    *(uint8_t*)0x7fff001fee9a = t829;
    *(uint8_t*)0x7fff001fee99 = t830;
    *(uint64_t*)0x7fff001fee98 = v13752;

    // 0x142bb4744: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v13765;

    // 0x142bb4753: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v13778;

    // 0x142bb475f: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v13791;

    // 0x142bb476e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v13804;

    // 0x142bb47d4: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x7f;
    *(uint8_t*)0x7fff001feeac = 0xff;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x1f;
    *(uint8_t*)0x7fff001feea9 = 0xef;
    *(uint64_t*)0x7fff001feea8 = v12609;

    // 0x142bb47db: mov r12d, eax
    *(bytes<0>*)<sym> = t831;

    // 0x142bb47de: and r12d, ebx
    *(bytes<0>*)<sym> = t832;

    // 0x142bb47e1: lea r11d, [rsi + rax]
    *(bytes<0>*)<sym> = t831;

    // 0x142bb47e5: and r11d, ebx
    *(bytes<0>*)<sym> = t833;

    // 0x142bb47eb: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v13819;

    // 0x142bb47fd: mov edx, ecx
    *(bytes<0>*)<sym> = t834;

    // 0x142bb47ff: and edx, ebx
    *(bytes<0>*)<sym> = t835;

    // 0x142bb4804: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bb480e: add ecx, r10d
    *(bytes<0>*)<sym> = t834;

    // 0x142bb4811: and ebx, ecx
    *(bytes<0>*)<sym> = t836;

    // 0x142bb4822: add eax, esi
    *(bytes<0>*)<sym> = t837;

    // 0x142bb4826: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bb482d: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bb48bf: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint64_t*)0x7fff001fef00 = v14240;

    // 0x142bb4904: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v14327;

    // 0x142bb494b: cmp r15, rax
    *(bytes<0>*)<sym> = t838;

    // 0x142bb4951: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v14431;

    // 0x142bb495d: and eax, ebx
    *(bytes<0>*)<sym> = t839;

    // 0x142bb4966: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fef77 = t840;
    *(uint8_t*)0x7fff001fef76 = t841;
    *(uint8_t*)0x7fff001fef75 = t842;
    *(uint8_t*)0x7fff001fef74 = t843;
    *(uint8_t*)0x7fff001fef73 = t844;
    *(uint8_t*)0x7fff001fef72 = t845;
    *(uint8_t*)0x7fff001fef71 = t846;
    *(uint64_t*)0x7fff001fef70 = v14449;

    // 0x142bb498c: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v14509;

    // 0x142bb49c2: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v14573;

    // 0x142bb49d5: mov qword ptr [rdi + rbx], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v14598;

    // 0x142bb4b04: cmp r9, rax
    *(bytes<0>*)<sym> = 0x8f2992dc34be056d;

    // 0x142bb4b1d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v14978;

    // 0x142bb4c60: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fef7f = 0xf6;

    // 0x142bb4c74: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v15372;

    // 0x142bb4c88: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v15407;

    // 0x142bb4d03: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v15557;

    // 0x142bb4d50: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fef4f = 0x84;
    *(uint8_t*)0x7fff001fef4e = 0x77;
    *(uint8_t*)0x7fff001fef4d = 0x16;
    *(uint8_t*)0x7fff001fef4c = 0xe6;
    *(uint8_t*)0x7fff001fef4b = 0x81;
    *(uint8_t*)0x7fff001fef4a = 0x4f;
    *(uint8_t*)0x7fff001fef49 = 0x5f;
    *(uint64_t*)0x7fff001fef48 = v15652;

    // 0x142bb4dc6: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v15800;

    // 0x142bb4de6: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fef47 = 0x43;
    *(uint8_t*)0x7fff001fef46 = 0x5d;
    *(uint8_t*)0x7fff001fef45 = 0x4;
    *(uint8_t*)0x7fff001fef44 = 0x6b;
    *(uint8_t*)0x7fff001fef43 = 0xc2;
    *(uint8_t*)0x7fff001fef42 = 0xaa;
    *(uint8_t*)0x7fff001fef41 = 0x7a;
    *(uint64_t*)0x7fff001fef40 = v15843;

    // 0x142bb4e35: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fef6f = 0x3;
    *(uint8_t*)0x7fff001fef6e = 0x2d;
    *(uint8_t*)0x7fff001fef6d = 0x22;
    *(uint8_t*)0x7fff001fef6c = 0xcc;
    *(uint8_t*)0x7fff001fef6b = 0x82;
    *(uint8_t*)0x7fff001fef6a = 0xdf;
    *(uint8_t*)0x7fff001fef69 = 0x98;
    *(uint64_t*)0x7fff001fef68 = v15958;

    // 0x142bb4e83: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fef3f = t847;
    *(uint8_t*)0x7fff001fef3e = t848;
    *(uint8_t*)0x7fff001fef3d = t849;
    *(uint8_t*)0x7fff001fef3c = t850;
    *(uint8_t*)0x7fff001fef3b = t851;
    *(uint8_t*)0x7fff001fef3a = t852;
    *(uint8_t*)0x7fff001fef39 = t853;
    *(uint64_t*)0x7fff001fef38 = v16030;

    // 0x142bb4f50: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fef9f = 0x3;
    *(uint8_t*)0x7fff001fef9e = 0x2d;
    *(uint8_t*)0x7fff001fef9d = 0x22;
    *(uint8_t*)0x7fff001fef9c = 0xcc;
    *(uint8_t*)0x7fff001fef9b = 0x82;
    *(uint8_t*)0x7fff001fef9a = 0xdf;
    *(uint8_t*)0x7fff001fef99 = 0x98;
    *(uint64_t*)0x7fff001fef98 = v16275;

    // 0x142bb4f53: mov qword ptr [r15 + 8], r11
    *(uint8_t*)0x7fff001fefa7 = t854;
    *(uint8_t*)0x7fff001fefa6 = t855;
    *(uint8_t*)0x7fff001fefa5 = t856;
    *(uint8_t*)0x7fff001fefa4 = t857;
    *(uint8_t*)0x7fff001fefa3 = t858;
    *(uint8_t*)0x7fff001fefa2 = t859;
    *(uint8_t*)0x7fff001fefa1 = t860;
    *(uint64_t*)0x7fff001fefa0 = v16265;

    // 0x142bb4f5b: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fefcf = t861;
    *(uint8_t*)0x7fff001fefce = t862;
    *(uint8_t*)0x7fff001fefcd = t863;
    *(uint8_t*)0x7fff001fefcc = t864;
    *(uint8_t*)0x7fff001fefcb = t865;
    *(uint8_t*)0x7fff001fefca = t866;
    *(uint8_t*)0x7fff001fefc9 = t867;
    *(uint64_t*)0x7fff001fefc8 = v16299;

    // 0x142bb4f9f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v16358;

    // 0x142bb501c: mov qword ptr [r15 + 0x48], r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v16498;

    // 0x142bb5027: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001ff087 = t868;
    *(uint8_t*)0x7fff001ff086 = t869;
    *(uint8_t*)0x7fff001ff085 = t870;
    *(uint8_t*)0x7fff001ff084 = t871;
    *(uint8_t*)0x7fff001ff083 = t872;
    *(uint8_t*)0x7fff001ff082 = t873;
    *(uint8_t*)0x7fff001ff081 = t874;
    *(uint64_t*)0x7fff001ff080 = v16513;

    // 0x142bb504e: mov qword ptr [r15 + 0xf0], r8
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint64_t*)0x7fff001ff088 = v16558;

    // 0x142bb5078: mov qword ptr [r15 + 0xf8], r8
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint64_t*)0x7fff001ff090 = v16593;

    // 0x142bb50a8: movzx edx, r8b
    *(bytes<0>*)<sym> = t875;
    *(bytes<0>*)<sym> = t876;

    // 0x142bb50d2: mov qword ptr [r15 + 0x100], rax
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint64_t*)0x7fff001ff098 = v16706;

    // 0x142bb50f1: mov qword ptr [r15 + 0x120], rdx
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint64_t*)0x7fff001ff0b8 = v16743;

    // 0x142bb50ff: mov qword ptr [r15 + 0x128], rax
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint64_t*)0x7fff001ff0c0 = v16762;

    // 0x142bb5126: mov qword ptr [r15 + 0x150], rcx
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint64_t*)0x7fff001ff0e8 = v16791;

    // 0x142bb5154: mov qword ptr [r15 + 0x158], rcx
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint64_t*)0x7fff001ff0f0 = v16822;

    // 0x142bb5162: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001ff10f = t877;
    *(uint8_t*)0x7fff001ff10e = t878;
    *(uint8_t*)0x7fff001ff10d = t879;
    *(uint8_t*)0x7fff001ff10c = t880;
    *(uint8_t*)0x7fff001ff10b = t881;
    *(uint8_t*)0x7fff001ff10a = t882;
    *(uint8_t*)0x7fff001ff109 = t883;
    *(uint64_t*)0x7fff001ff108 = v16837;

    // 0x142bb51a9: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001ff137 = 0xb7;
    *(uint8_t*)0x7fff001ff136 = 0x7e;
    *(uint8_t*)0x7fff001ff135 = 0xef;
    *(uint8_t*)0x7fff001ff134 = 0x6;
    *(uint8_t*)0x7fff001ff133 = 0xb2;
    *(uint8_t*)0x7fff001ff132 = 0x84;
    *(uint8_t*)0x7fff001ff131 = 0x69;
    *(uint64_t*)0x7fff001ff130 = v16906;

    // 0x140421391: call 0x14038d18e
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x40;
    *(uint8_t*)0x7fff001fef92 = 0x42;
    *(uint8_t*)0x7fff001fef91 = 0x13;
    *(uint64_t*)0x7fff001fef90 = 0x140421396;
```
