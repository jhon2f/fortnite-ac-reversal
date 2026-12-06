# Devirtualized pseudocode — chain driver_140484684

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140484684` |
| seed | `0x3c395a597d977610` |
| insns_emulated | `4000` |
| expected_insns | `4133` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x142908682` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3399 |
| raw mem_writes | 3197 |
| stmts after lifting | 6596 |
| constant-only writes before fold | 5193 |
| constant-only writes after fold  | 5193 |
| byte-stores coalesced | 357 |
| stmts killed by DCE | 3767 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x8a18794230589d74
   rcx = 0xe16d7e1052cf233d
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fea40
   rip = 0x142908685
```

## CSE common sub-expressions

```
    t1 = (v2881 & v2879)
    t2 = (v2928 >> 0x16)
    t3 = (v2943 & v2879)
    t4 = (v2930 >> 0x2c)
    t5 = (v3099 ^ v3086)
    t6 = (v3101 * v2822)
    t7 = (v3125 & v3123)
    t8 = (v3217 & v3123)
    t9 = (v3119 >> 0x25)
   t10 = zext<?>(v3356)
   t11 = (v3357 << 0x25)
   t12 = (v3365 | v3219)
   t13 = (v3381 ^ v3379)
   t14 = (v3383 * v3379)
   t15 = (v3394 >> 0x3c)
   t16 = (v3403 >> 0x20)
   t17 = (v3405 >> (zext<64>(extract<7:0>(v3396)) & 0x3f))
   t18 = (v3421 ^ v3419)
   t19 = (v3423 * v3419)
   t20 = (v3434 >> 0x3c)
   t21 = (v3443 >> 0x20)
   t22 = (v3445 >> (zext<64>(extract<7:0>(v3436)) & 0x3f))
   t23 = (v3412 ^ v3390)
   t24 = (v3459 * v3379)
   t25 = (v3452 ^ v3430)
   t26 = (v3470 * v3419)
   t27 = (v3477 ^ v3466)
   t28 = concat(extract<63:8>(v3430), ((v3496 == 1) ? 0x1 : 0x0))
   t29 = (v3506 ^ v3504)
   t30 = (v3508 * v3504)
   t31 = (v3519 >> 0x3c)
   t32 = (v3528 >> 0x20)
   t33 = (v3530 >> (zext<64>(extract<7:0>(v3521)) & 0x3f))
   t34 = (v3537 ^ v3515)
   t35 = (v3544 * v3504)
   t36 = (v3551 ^ v3466)
   t37 = concat(0x0, ((v3577 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3581)
   t39 = (v3372 ^ v3591)
   t40 = (v3593 * v3591)
   t41 = (v3604 >> 0x3c)
   t42 = (v3613 >> 0x20)
   t43 = (v3615 >> (zext<64>(extract<7:0>(v3606)) & 0x3f))
   t44 = (v3622 ^ v3600)
   t45 = (v3629 * v3591)
   t46 = (v3636 ^ v3466)
   t47 = concat(extract<63:8>(v3647), (((v3577 == 1) ? 0x1 : 0x0) & ((v3496 == 1) ? 0x1 : 0x0)))
   t48 = concat(0x0, ((v3664 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3678)
   t50 = zext<?>(v3681)
   t51 = (v3689 * v3086)
   t52 = (v3697 & v3705)
   t53 = (v3691 >> 0x25)
   t54 = zext<?>(v3729)
   t55 = (v3730 << 0x25)
   t56 = (v3738 | v3707)
   t57 = (v3754 ^ v3752)
   t58 = (v3756 * v3752)
   t59 = (v3767 >> 0x3c)
   t60 = (v3776 >> 0x20)
   t61 = (v3778 >> (zext<64>(extract<7:0>(v3769)) & 0x3f))
   t62 = (v3785 ^ v3763)
   t63 = (v3792 * v3752)
   t64 = (v3805 ^ v3803)
   t65 = (v3807 * v3803)
   t66 = (v3818 >> 0x3c)
   t67 = (v3827 >> 0x20)
   t68 = (v3829 >> (zext<64>(extract<7:0>(v3820)) & 0x3f))
   t69 = (v3836 ^ v3814)
   t70 = (v3843 * v3803)
   t71 = (v3799 ^ v3850)
   t72 = concat(0x0, ((v3876 == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v3880)
   t74 = (v3892 ^ v3890)
   t75 = (v3894 * v3890)
   t76 = (v3905 >> 0x3c)
   t77 = (v3914 >> 0x20)
   t78 = (v3916 >> (zext<64>(extract<7:0>(v3907)) & 0x3f))
   t79 = (v3923 ^ v3901)
   t80 = (v3930 * v3890)
   t81 = (v3937 ^ v3850)
   t82 = concat(0x0, ((v3956 == 1) ? 0x1 : 0x0))
   t83 = (v3745 ^ v3964)
   t84 = (v3966 * v3964)
   t85 = (v3977 >> 0x3c)
   t86 = (v3986 >> 0x20)
   t87 = (v3988 >> (zext<64>(extract<7:0>(v3979)) & 0x3f))
   t88 = (v3995 ^ v3973)
   t89 = (v4002 * v3964)
   t90 = (v4009 ^ v3850)
   t91 = zext<?>(v4020)
   t92 = concat(extract<63:8>(v4021), (((v3956 == 1) ? 0x1 : 0x0) & ((v3876 == 1) ? 0x1 : 0x0)))
   t93 = concat(0x0, ((v4038 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v4052)
   t95 = zext<?>(v4055)
   t96 = zext<?>(v4063)
   t97 = (v4075 * v4064)
   t98 = concat(extract<63:8>(v3682), 0x1)
   t99 = (v4164 - v4083)
  t100 = (v4083 + v4188)
  t101 = (v4496 * v4087)
  t102 = (v4512 - v4498)
  t103 = (v4528 + v4498)
  t104 = (v4592 * v4087)
  t105 = (v4600 - v4608)
  t106 = (v4620 + v4608)
  t107 = zext<?>(v4726)
  t108 = concat(extract<63:8>(v4727), 0x1)
  t109 = (v9421 * v4064)
  t110 = (v9493 - v9429)
  t111 = (v9509 - v9429)
  t112 = (v9525 + v9429)
  t113 = (v20972 * v20980)
  t114 = (v21286 * v20980)
  t115 = (v21292 + v21288)
  t116 = (v21294 + v21167)
  t117 = (v21355 + v21347)
  t118 = (v21347 + v21670)
  t119 = (v21711 + v21703)
  t120 = (v21874 + v21866)
  t121 = (v22165 + v21347)
  t122 = (v22204 + v22196)
  t123 = (v22245 + v22237)
  t124 = (v22255 + v4290)
  t125 = (v22289 + v22325)
  t126 = zext<?>(v22382)
  t127 = concat(extract<63:8>(v22383), (((v3577 == 1) ? 0x1 : 0x0) & v3674))
  t128 = concat(extract<63:8>(v22383), ((((v3577 == 1) ? 0x1 : 0x0) & v3674) & ((v3496 == 1) ? 0x1 : 0x0)))
  t129 = (v22399 & 0xffffffffffffff00)
  t130 = zext<?>(v22409)
  t131 = (v22401 | v22410)
  t132 = (v22423 * v22430)
  t133 = (v22436 * v22444)
  t134 = (v22430 * v22458)
  t135 = (v22460 - v22450)
  t136 = (v22458 - v22450)
  t137 = (v22675 - v22677)
  t138 = (v22689 * v22679)
  t139 = (v22677 + v22707)
  t140 = (v22778 - v22713)
  t141 = (v22784 - v22713)
  t142 = (v22816 - v22713)
  t143 = (v22792 - v22713)
  t144 = (v22711 - v22862)
  t145 = (v23006 - v23004)
  t146 = (v23079 * v23081)
  t147 = (v23081 - v3067)
  t148 = (v23087 + v23095)
  t149 = (v23083 + v3048)
  t150 = (v23105 - v3012)
  t151 = (v23125 * v23097)
  t152 = (v23113 - v23132)
  t153 = (v23097 - v23132)
  t154 = (v23132 + v4188)
  t155 = (v23077 + v23004)
  t156 = (v23236 & v23238)
  t157 = (v23207 & v23238)
  t158 = (v23196 >> 0x25)
  t159 = zext<?>(v23270)
  t160 = zext<?>(v23286)
  t161 = zext<?>(v23310)
  t162 = (v23311 << 0x25)
  t163 = (v23333 - v23326)
  t164 = (v23357 * v23335)
  t165 = (v23364 + v23326)
  t166 = zext<?>(v23376)
  t167 = concat(extract<63:8>(v23377), (((v4038 == 1) ? 0x1 : 0x0) & ((v3956 == 1) ? 0x1 : 0x0)))
  t168 = concat(extract<63:8>(v23377), ((((v4038 == 1) ? 0x1 : 0x0) & ((v3956 == 1) ? 0x1 : 0x0)) & v3887))
  t169 = zext<?>(v23400)
  t170 = concat(extract<63:8>(v23401), (((((v4038 == 1) ? 0x1 : 0x0) & ((v3956 == 1) ? 0x1 : 0x0)) & v3887) & v22408))
  t171 = concat(extract<63:8>(v23403), (v22408 + ((((v4038 == 1) ? 0x1 : 0x0) & ((v3956 == 1) ? 0x1 : 0x0)) & v3887)))
  t172 = zext<?>(v23420)
  t173 = concat(extract<63:8>(v23421), ((v22408 + ((((v4038 == 1) ? 0x1 : 0x0) & ((v3956 == 1) ? 0x1 : 0x0)) & v3887)) - (((((v4038 == 1) ? 0x1 : 0x0) & ((v3956 == 1) ? 0x1 : 0x0)) & v3887) & v22408)))
  t174 = concat(extract<63:8>(v23377), (((~(v23433) & ~(v23437)) == 1) ? 0x1 : 0x0))
  t175 = concat(extract<63:8>(v23421), (((v22408 + ((((v4038 == 1) ? 0x1 : 0x0) & ((v3956 == 1) ? 0x1 : 0x0)) & v3887)) - (((((v4038 == 1) ? 0x1 : 0x0) & ((v3956 == 1) ? 0x1 : 0x0)) & v3887) & v22408)) & 0x7))
  t176 = zext<?>(v23456)
  t177 = concat(extract<63:8>(v23457), ((((~(v23433) & ~(v23437)) == 1) ? 0x1 : 0x0) - zext<?>(v23450)))
  t178 = zext<?>(v23467)
  t179 = concat(extract<63:8>(v23468), (extract<7:0>((v23459 * 0x8)) | (((v22408 + ((((v4038 == 1) ? 0x1 : 0x0) & ((v3956 == 1) ? 0x1 : 0x0)) & v3887)) - (((((v4038 == 1) ? 0x1 : 0x0) & ((v3956 == 1) ? 0x1 : 0x0)) & v3887) & v22408)) & 0x7)))
  t180 = concat(extract<63:8>(v23377), (((~(v23479) & ~(v23483)) == 1) ? 0x1 : 0x0))
  t181 = concat(extract<63:8>(v23468), ((extract<7:0>((v23459 * 0x8)) | (((v22408 + ((((v4038 == 1) ? 0x1 : 0x0) & ((v3956 == 1) ? 0x1 : 0x0)) & v3887)) - (((((v4038 == 1) ? 0x1 : 0x0) & ((v3956 == 1) ? 0x1 : 0x0)) & v3887) & v22408)) & 0x7)) & 0x3f))
  t182 = concat(extract<63:8>(v23377), ((((~(v23479) & ~(v23483)) == 1) ? 0x1 : 0x0) << 0x6))
  t183 = concat(extract<63:8>(v23468), (((extract<7:0>((v23459 * 0x8)) | (((v22408 + ((((v4038 == 1) ? 0x1 : 0x0) & ((v3956 == 1) ? 0x1 : 0x0)) & v3887)) - (((((v4038 == 1) ? 0x1 : 0x0) & ((v3956 == 1) ? 0x1 : 0x0)) & v3887) & v22408)) & 0x7)) & 0x3f) - ((((~(v23479) & ~(v23483)) == 1) ? 0x1 : 0x0) << 0x6)))
  t184 = zext<?>(v23519)
  t185 = (v23545 * v23538)
  t186 = (v23553 * v23547)
  t187 = (v23547 * v23559)
  t188 = (v23561 + v23551)
  t189 = (v23555 - v23551)
  t190 = (v23622 + v23614)
  t191 = (v23646 + v23638)
  t192 = (v23660 + v23614)
  t193 = (v23614 + v23658)
  t194 = (v23959 * v23939)
  t195 = extract<63:56>(v2048)
  t196 = extract<55:48>(v2048)
  t197 = extract<47:40>(v2048)
  t198 = extract<39:32>(v2048)
  t199 = extract<31:24>(v2048)
  t200 = extract<23:16>(v2048)
  t201 = extract<15:8>(v2048)
  t202 = extract<63:56>(v2050)
  t203 = extract<55:48>(v2050)
  t204 = extract<47:40>(v2050)
  t205 = extract<39:32>(v2050)
  t206 = extract<31:24>(v2050)
  t207 = extract<23:16>(v2050)
  t208 = extract<15:8>(v2050)
  t209 = extract<63:56>(v2054)
  t210 = extract<55:48>(v2054)
  t211 = extract<47:40>(v2054)
  t212 = extract<39:32>(v2054)
  t213 = extract<31:24>(v2054)
  t214 = extract<23:16>(v2054)
  t215 = extract<15:8>(v2054)
  t216 = extract<63:56>(v2058)
  t217 = extract<55:48>(v2058)
  t218 = extract<47:40>(v2058)
  t219 = extract<39:32>(v2058)
  t220 = extract<31:24>(v2058)
  t221 = extract<23:16>(v2058)
  t222 = extract<15:8>(v2058)
  t223 = extract<63:56>(v2056)
  t224 = extract<55:48>(v2056)
  t225 = extract<47:40>(v2056)
  t226 = extract<39:32>(v2056)
  t227 = extract<31:24>(v2056)
  t228 = extract<23:16>(v2056)
  t229 = extract<15:8>(v2056)
  t230 = extract<63:56>(v2051)
  t231 = extract<55:48>(v2051)
  t232 = extract<47:40>(v2051)
  t233 = extract<39:32>(v2051)
  t234 = extract<31:24>(v2051)
  t235 = extract<23:16>(v2051)
  t236 = extract<15:8>(v2051)
  t237 = extract<63:56>(v2053)
  t238 = extract<55:48>(v2053)
  t239 = extract<47:40>(v2053)
  t240 = extract<39:32>(v2053)
  t241 = extract<31:24>(v2053)
  t242 = extract<23:16>(v2053)
  t243 = extract<15:8>(v2053)
  t244 = extract<63:56>(v2055)
  t245 = extract<55:48>(v2055)
  t246 = extract<47:40>(v2055)
  t247 = extract<39:32>(v2055)
  t248 = extract<31:24>(v2055)
  t249 = extract<23:16>(v2055)
  t250 = extract<15:8>(v2055)
  t251 = extract<63:56>(v2057)
  t252 = extract<55:48>(v2057)
  t253 = extract<47:40>(v2057)
  t254 = extract<39:32>(v2057)
  t255 = extract<31:24>(v2057)
  t256 = extract<23:16>(v2057)
  t257 = extract<15:8>(v2057)
  t258 = extract<63:56>(v2403)
  t259 = extract<55:48>(v2403)
  t260 = extract<47:40>(v2403)
  t261 = extract<39:32>(v2403)
  t262 = extract<31:24>(v2403)
  t263 = extract<23:16>(v2403)
  t264 = extract<15:8>(v2403)
  t265 = extract<63:56>(v2059)
  t266 = extract<55:48>(v2059)
  t267 = extract<47:40>(v2059)
  t268 = extract<39:32>(v2059)
  t269 = extract<31:24>(v2059)
  t270 = extract<23:16>(v2059)
  t271 = extract<15:8>(v2059)
  t272 = extract<63:56>(v2049)
  t273 = extract<55:48>(v2049)
  t274 = extract<47:40>(v2049)
  t275 = extract<39:32>(v2049)
  t276 = extract<31:24>(v2049)
  t277 = extract<23:16>(v2049)
  t278 = extract<15:8>(v2049)
  t279 = extract<63:56>(v2792)
  t280 = extract<55:48>(v2792)
  t281 = extract<47:40>(v2792)
  t282 = extract<39:32>(v2792)
  t283 = extract<31:24>(v2792)
  t284 = extract<23:16>(v2792)
  t285 = extract<15:8>(v2792)
  t286 = extract<63:56>(v3086)
  t287 = extract<55:48>(v3086)
  t288 = extract<47:40>(v3086)
  t289 = extract<39:32>(v3086)
  t290 = extract<31:24>(v3086)
  t291 = extract<23:16>(v3086)
  t292 = extract<15:8>(v3086)
  t293 = extract<63:56>(v3101)
  t294 = extract<55:48>(v3101)
  t295 = extract<47:40>(v3101)
  t296 = extract<39:32>(v3101)
  t297 = extract<31:24>(v3101)
  t298 = extract<23:16>(v3101)
  t299 = extract<15:8>(v3101)
  t300 = extract<31:0>(v3226)
  t301 = (v3481 - v3488)
  t302 = ((v3496 == 1) ? 0x1 : 0x0)
  t303 = (v3555 - v3562)
  t304 = extract<31:0>(v3579)
  t305 = ((v3577 == 1) ? 0x1 : 0x0)
  t306 = (v3640 - v3656)
  t307 = ((v3664 == 1) ? 0x1 : 0x0)
  t308 = extract<31:0>(v3668)
  t309 = (((v3577 == 1) ? 0x1 : 0x0) & ((v3496 == 1) ? 0x1 : 0x0))
  t310 = zext<?>(v3677)
  t311 = (v3678 & extract<31:0>(v3668))
  t312 = (extract<31:0>(v3714) + zext<?>(v3723))
  t313 = (v3854 - v3861)
  t314 = extract<31:0>(v3878)
  t315 = ((v3876 == 1) ? 0x1 : 0x0)
  t316 = (v3941 - v3948)
  t317 = ((v3956 == 1) ? 0x1 : 0x0)
  t318 = extract<31:0>(v3958)
  t319 = (v4013 - v4030)
  t320 = ((v4038 == 1) ? 0x1 : 0x0)
  t321 = extract<31:0>(v4042)
  t322 = (((v3956 == 1) ? 0x1 : 0x0) & ((v3876 == 1) ? 0x1 : 0x0))
  t323 = zext<?>(v4051)
  t324 = (v4052 & extract<31:0>(v4042))
  t325 = (v4055 | v3681)
  t326 = extract<63:56>(v4064)
  t327 = extract<55:48>(v4064)
  t328 = extract<47:40>(v4064)
  t329 = extract<39:32>(v4064)
  t330 = extract<31:24>(v4063)
  t331 = extract<23:16>(v4063)
  t332 = extract<15:8>(v4063)
  t333 = extract<63:56>(v4303)
  t334 = extract<55:48>(v4303)
  t335 = extract<47:40>(v4303)
  t336 = extract<39:32>(v4303)
  t337 = extract<31:24>(v4303)
  t338 = extract<23:16>(v4303)
  t339 = extract<15:8>(v4303)
  t340 = extract<63:56>(v4316)
  t341 = extract<55:48>(v4316)
  t342 = extract<47:40>(v4316)
  t343 = extract<39:32>(v4316)
  t344 = extract<31:24>(v4316)
  t345 = extract<23:16>(v4316)
  t346 = extract<15:8>(v4316)
  t347 = extract<63:56>(v4342)
  t348 = extract<55:48>(v4342)
  t349 = extract<47:40>(v4342)
  t350 = extract<39:32>(v4342)
  t351 = extract<31:24>(v4342)
  t352 = extract<23:16>(v4342)
  t353 = extract<15:8>(v4342)
  t354 = extract<63:56>(v4355)
  t355 = extract<55:48>(v4355)
  t356 = extract<47:40>(v4355)
  t357 = extract<39:32>(v4355)
  t358 = extract<31:24>(v4355)
  t359 = extract<23:16>(v4355)
  t360 = extract<15:8>(v4355)
  t361 = extract<63:56>(v4394)
  t362 = extract<55:48>(v4394)
  t363 = extract<47:40>(v4394)
  t364 = extract<39:32>(v4394)
  t365 = extract<31:24>(v4394)
  t366 = extract<23:16>(v4394)
  t367 = extract<15:8>(v4394)
  t368 = extract<63:56>(v4433)
  t369 = extract<55:48>(v4433)
  t370 = extract<47:40>(v4433)
  t371 = extract<39:32>(v4433)
  t372 = extract<31:24>(v4433)
  t373 = extract<23:16>(v4433)
  t374 = extract<15:8>(v4433)
  t375 = extract<31:0>(v4112)
  t376 = extract<63:56>(v20982)
  t377 = extract<55:48>(v20982)
  t378 = extract<47:40>(v20982)
  t379 = extract<39:32>(v20982)
  t380 = extract<31:24>(v20982)
  t381 = extract<23:16>(v20982)
  t382 = extract<15:8>(v20982)
  t383 = extract<63:56>(v22335)
  t384 = extract<55:48>(v22335)
  t385 = extract<47:40>(v22335)
  t386 = extract<39:32>(v22335)
  t387 = extract<31:24>(v22335)
  t388 = extract<23:16>(v22335)
  t389 = extract<15:8>(v22335)
  t390 = ((((v3577 == 1) ? 0x1 : 0x0) & v3674) & ((v3496 == 1) ? 0x1 : 0x0))
  t391 = zext<?>(v22408)
  t392 = extract<63:56>(v22410)
  t393 = extract<55:48>(v22410)
  t394 = extract<47:40>(v22410)
  t395 = extract<39:32>(v22410)
  t396 = extract<31:24>(v22409)
  t397 = extract<23:16>(v22409)
  t398 = extract<15:8>(v22409)
  t399 = extract<63:56>(v22689)
  t400 = extract<55:48>(v22689)
  t401 = extract<47:40>(v22689)
  t402 = extract<39:32>(v22689)
  t403 = extract<63:56>(v22972)
  t404 = extract<55:48>(v22972)
  t405 = extract<47:40>(v22972)
  t406 = extract<39:32>(v22972)
  t407 = extract<31:24>(v22972)
  t408 = extract<23:16>(v22972)
  t409 = extract<15:8>(v22972)
  t410 = extract<63:56>(v23217)
  t411 = extract<55:48>(v23217)
  t412 = extract<47:40>(v23217)
  t413 = extract<39:32>(v23217)
  t414 = extract<31:24>(v23217)
  t415 = extract<23:16>(v23217)
  t416 = extract<15:8>(v23217)
  t417 = extract<31:0>(v23261)
  t418 = (v23247 - v23240)
  t419 = (extract<31:0>(v23261) + zext<?>(v23280))
  t420 = (v23286 - (v23270 + zext<?>(v23304)))
  t421 = (((v4038 == 1) ? 0x1 : 0x0) & ((v3956 == 1) ? 0x1 : 0x0))
  t422 = extract<31:0>(v23379)
  t423 = extract<31:0>(v23393)
  t424 = extract<31:0>(v23412)
  t425 = (((((v4038 == 1) ? 0x1 : 0x0) & ((v3956 == 1) ? 0x1 : 0x0)) & v3887) - (v22408 + ((((v4038 == 1) ? 0x1 : 0x0) & ((v3956 == 1) ? 0x1 : 0x0)) & v3887)))
  t426 = ((v22408 + ((((v4038 == 1) ? 0x1 : 0x0) & ((v3956 == 1) ? 0x1 : 0x0)) & v3887)) - (((v22408 + ((((v4038 == 1) ? 0x1 : 0x0) & ((v3956 == 1) ? 0x1 : 0x0)) & v3887)) - (((((v4038 == 1) ? 0x1 : 0x0) & ((v3956 == 1) ? 0x1 : 0x0)) & v3887) & v22408)) & 0x7))
  t427 = extract<31:0>(v23439)
  t428 = extract<31:0>((v23459 * 0x8))
  t429 = (((((~(v23433) & ~(v23437)) == 1) ? 0x1 : 0x0) - zext<?>(v23450)) - (((~(v23433) & ~(v23437)) == 1) ? 0x1 : 0x0))
  t430 = (((extract<7:0>((v23459 * 0x8)) | (((v22408 + ((((v4038 == 1) ? 0x1 : 0x0) & ((v3956 == 1) ? 0x1 : 0x0)) & v3887)) - (((((v4038 == 1) ? 0x1 : 0x0) & ((v3956 == 1) ? 0x1 : 0x0)) & v3887) & v22408)) & 0x7)) & 0x3f) - ((((~(v23479) & ~(v23483)) == 1) ? 0x1 : 0x0) << 0x6))
  t431 = zext<?>(v23518)
  t432 = extract<63:56>(v24142)
  t433 = extract<55:48>(v24142)
  t434 = extract<47:40>(v24142)
  t435 = extract<39:32>(v24142)
  t436 = extract<31:24>(v24142)
  t437 = extract<23:16>(v24142)
  t438 = extract<15:8>(v24142)
  t439 = extract<63:56>(v22553)
  t440 = extract<55:48>(v22553)
  t441 = extract<47:40>(v22553)
  t442 = extract<39:32>(v22553)
  t443 = extract<31:24>(v22553)
  t444 = extract<23:16>(v22553)
  t445 = extract<15:8>(v22553)
  t446 = extract<63:56>(v24166)
  t447 = extract<55:48>(v24166)
  t448 = extract<47:40>(v24166)
  t449 = extract<39:32>(v24166)
  t450 = extract<31:24>(v24166)
  t451 = extract<23:16>(v24166)
  t452 = extract<15:8>(v24166)
  t453 = extract<63:56>(v24179)
  t454 = extract<55:48>(v24179)
  t455 = extract<47:40>(v24179)
  t456 = extract<39:32>(v24179)
  t457 = extract<31:24>(v24179)
  t458 = extract<23:16>(v24179)
  t459 = extract<15:8>(v24179)
  t460 = extract<63:56>(v23184)
  t461 = extract<55:48>(v23184)
  t462 = extract<47:40>(v23184)
  t463 = extract<39:32>(v23184)
  t464 = extract<31:24>(v23184)
  t465 = extract<23:16>(v23184)
  t466 = extract<15:8>(v23184)
  t467 = extract<63:56>(v23368)
  t468 = extract<55:48>(v23368)
  t469 = extract<47:40>(v23368)
  t470 = extract<39:32>(v23368)
  t471 = extract<31:24>(v23368)
  t472 = extract<23:16>(v23368)
  t473 = extract<15:8>(v23368)
  t474 = extract<63:56>(v23817)
  t475 = extract<55:48>(v23817)
  t476 = extract<47:40>(v23817)
  t477 = extract<39:32>(v23817)
  t478 = extract<31:24>(v23817)
  t479 = extract<23:16>(v23817)
  t480 = extract<15:8>(v23817)
  t481 = extract<63:56>(v24005)
  t482 = extract<55:48>(v24005)
  t483 = extract<47:40>(v24005)
  t484 = extract<39:32>(v24005)
  t485 = extract<31:24>(v24005)
  t486 = extract<23:16>(v24005)
  t487 = extract<15:8>(v24005)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411ce9a9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14290483f: mov rbp, rsp
    rbp = v2770;

    // 0x142904842: sub rsp, 0x3f0
    rsp = 0x7fff001fea40;

    // 0x142904849: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14290484e: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14290485d: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x142904865: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1429048b5: mov rax, rcx
    rax = v2792;

    // 0x1429048b8: and rax, r8
    rax = t1;

    // 0x1429048bb: mov rsi, rdx
    rsi = v2807;

    // 0x1429048c1: mov rdi, rdx
    rdi = v2807;

    // 0x1429048c4: mov r15, rdx
    r15 = v2807;

    // 0x1429048d5: mov rdx, rcx
    rdx = v2792;

    // 0x1429048d8: mov r10, rcx
    r10 = v2792;

    // 0x1429048e2: shr rdx, 0x16
    rdx = t2;

    // 0x1429048e6: and rdx, r8
    rdx = t3;

    // 0x1429048e9: mov r9, rsi
    r9 = v2892;

    // 0x1429048ec: shr r10, 0x2c
    r10 = t4;

    // 0x1429048f4: mov rbx, rsi
    rbx = v2892;

    // 0x142904903: mov r11, rdi
    r11 = v2921;

    // 0x14290490a: mov rcx, r15
    rcx = v2901;

    // 0x142904922: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142904960: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14290496f: mov r8, r14
    r8 = v2871;

    // 0x142904972: xor r8, rax
    r8 = t5;

    // 0x14290497c: imul r8, qword ptr [rbp - 0x10]
    r8 = t6;

    // 0x14290498b: mov r14, r8
    r14 = v3119;

    // 0x14290498e: and r14, rdi
    r14 = t7;

    // 0x142904991: mov rsi, r11
    rsi = v2986;

    // 0x142904998: add rsi, rbx
    rsi = v2972;

    // 0x14290499b: mov rax, r9
    rax = v2976;

    // 0x1429049a2: add rax, rsi
    rax = v3143;

    // 0x1429049b3: mov r12, rsi
    r12 = v3143;

    // 0x1429049c6: mov rsi, rax
    rsi = v3160;

    // 0x1429049cc: lea r15, [r8 + rax]
    r15 = v3119;

    // 0x1429049d0: and r15, rdi
    r15 = t8;

    // 0x1429049d3: shr r8, 0x25
    r8 = t9;

    // 0x1429049d7: mov rdi, r13
    rdi = v3201;

    // 0x1429049ee: add r10, rdx
    r10 = v2980;

    // 0x1429049f1: add r10, r9
    r10 = v3242;

    // 0x1429049f4: add rcx, r11
    rcx = v3249;

    // 0x1429049f7: add rcx, r10
    rcx = v3281;

    // 0x142904a11: adc r8d, edi
    r8 = t10;

    // 0x142904a14: shl r8, 0x25
    r8 = t11;

    // 0x142904a18: or r8, r15
    r8 = t12;

    // 0x142904a25: mov r11, r8
    r11 = v3372;

    // 0x142904a28: xor r11, r10
    r11 = t13;

    // 0x142904a2b: imul r11, r10
    r11 = t14;

    // 0x142904a2f: mov rcx, r11
    rcx = v3390;

    // 0x142904a32: shr rcx, 0x3c
    rcx = t15;

    // 0x142904a36: mov r9, r11
    r9 = v3390;

    // 0x142904a39: shr r9, 0x20
    r9 = t16;

    // 0x142904a3d: shr r9, cl
    r9 = t17;

    // 0x142904a4a: mov rbx, r8
    rbx = v3372;

    // 0x142904a4d: xor rbx, rax
    rbx = t18;

    // 0x142904a50: imul rbx, rax
    rbx = t19;

    // 0x142904a54: mov rcx, rbx
    rcx = v3430;

    // 0x142904a57: shr rcx, 0x3c
    rcx = t20;

    // 0x142904a5b: mov r14, rbx
    r14 = v3430;

    // 0x142904a5e: shr r14, 0x20
    r14 = t21;

    // 0x142904a62: shr r14, cl
    r14 = t22;

    // 0x142904a65: xor r9, r11
    r9 = t23;

    // 0x142904a68: imul r9, r10
    r9 = t24;

    // 0x142904a6c: xor r14, rbx
    r14 = t25;

    // 0x142904a6f: imul r14, rax
    r14 = t26;

    // 0x142904a73: xor r14, r9
    r14 = t27;

    // 0x142904a83: sete bl
    rbx = t28;

    // 0x142904a93: mov r10, r8
    r10 = v3372;

    // 0x142904a96: xor r10, rax
    r10 = t29;

    // 0x142904a99: imul r10, rax
    r10 = t30;

    // 0x142904a9d: mov rcx, r10
    rcx = v3515;

    // 0x142904aa0: shr rcx, 0x3c
    rcx = t31;

    // 0x142904aa4: mov r11, r10
    r11 = v3515;

    // 0x142904aa7: shr r11, 0x20
    r11 = t32;

    // 0x142904aab: shr r11, cl
    r11 = t33;

    // 0x142904aae: xor r11, r10
    r11 = t34;

    // 0x142904ab1: imul r11, rax
    r11 = t35;

    // 0x142904ab5: xor r11, r9
    r11 = t36;

    // 0x142904ac7: sete cl
    rcx = t37;

    // 0x142904aca: mov r11d, ecx
    r11 = t38;

    // 0x142904add: xor r8, rax
    r8 = t39;

    // 0x142904ae0: imul r8, rax
    r8 = t40;

    // 0x142904ae4: mov rcx, r8
    rcx = v3600;

    // 0x142904ae7: shr rcx, 0x3c
    rcx = t41;

    // 0x142904aeb: mov r10, r8
    r10 = v3600;

    // 0x142904aee: shr r10, 0x20
    r10 = t42;

    // 0x142904af2: shr r10, cl
    r10 = t43;

    // 0x142904af5: xor r10, r8
    r10 = t44;

    // 0x142904af8: imul r10, rax
    r10 = t45;

    // 0x142904afc: xor r10, r9
    r10 = t46;

    // 0x142904aff: mov eax, r11d
    rax = t38;

    // 0x142904b02: and al, bl
    rax = t47;

    // 0x142904b16: sete cl
    rcx = t48;

    // 0x142904b1f: movzx ebx, al
    rbx = t49;

    // 0x142904b22: and ebx, ecx
    rbx = t50;

    // 0x142904b24: mov r10, qword ptr [rbp - 0x10]
    r10 = v2822;

    // 0x142904b28: imul r10, qword ptr [rbp - 0x268]
    r10 = t51;

    // 0x142904b30: mov rax, qword ptr [rbp - 0x320]
    rax = v3160;

    // 0x142904b37: add rax, r10
    rax = v3691;

    // 0x142904b44: and rax, rcx
    rax = t52;

    // 0x142904b47: shr r10, 0x25
    r10 = t53;

    // 0x142904b4e: adc r10d, edi
    r10 = t54;

    // 0x142904b51: shl r10, 0x25
    r10 = t55;

    // 0x142904b55: or r10, rax
    r10 = t56;

    // 0x142904b62: mov rsi, r10
    rsi = v3745;

    // 0x142904b65: xor rsi, rax
    rsi = t57;

    // 0x142904b68: imul rsi, rax
    rsi = t58;

    // 0x142904b6c: mov rcx, rsi
    rcx = v3763;

    // 0x142904b6f: shr rcx, 0x3c
    rcx = t59;

    // 0x142904b73: mov rdi, rsi
    rdi = v3763;

    // 0x142904b76: shr rdi, 0x20
    rdi = t60;

    // 0x142904b7a: shr rdi, cl
    rdi = t61;

    // 0x142904b7d: xor rdi, rsi
    rdi = t62;

    // 0x142904b80: imul rdi, rax
    rdi = t63;

    // 0x142904b8e: mov r8, r10
    r8 = v3745;

    // 0x142904b91: xor r8, rax
    r8 = t64;

    // 0x142904b94: imul r8, rax
    r8 = t65;

    // 0x142904b98: mov rcx, r8
    rcx = v3814;

    // 0x142904b9b: shr rcx, 0x3c
    rcx = t66;

    // 0x142904b9f: mov rsi, r8
    rsi = v3814;

    // 0x142904ba2: shr rsi, 0x20
    rsi = t67;

    // 0x142904ba6: shr rsi, cl
    rsi = t68;

    // 0x142904ba9: xor rsi, r8
    rsi = t69;

    // 0x142904bac: imul rsi, rax
    rsi = t70;

    // 0x142904bb0: xor rdi, rsi
    rdi = t71;

    // 0x142904bc2: sete cl
    rcx = t72;

    // 0x142904bc5: mov r9d, ecx
    r9 = t73;

    // 0x142904bd8: mov rdi, r10
    rdi = v3745;

    // 0x142904bdb: xor rdi, rax
    rdi = t74;

    // 0x142904bde: imul rdi, rax
    rdi = t75;

    // 0x142904be2: mov rcx, rdi
    rcx = v3901;

    // 0x142904be5: shr rcx, 0x3c
    rcx = t76;

    // 0x142904be9: mov r8, rdi
    r8 = v3901;

    // 0x142904bec: shr r8, 0x20
    r8 = t77;

    // 0x142904bf0: shr r8, cl
    r8 = t78;

    // 0x142904bf3: xor r8, rdi
    r8 = t79;

    // 0x142904bf6: imul r8, rax
    r8 = t80;

    // 0x142904bfa: xor r8, rsi
    r8 = t81;

    // 0x142904c0a: sete dl
    rdx = t82;

    // 0x142904c1a: xor r10, rax
    r10 = t83;

    // 0x142904c1d: imul r10, rax
    r10 = t84;

    // 0x142904c21: mov rcx, r10
    rcx = v3973;

    // 0x142904c24: shr rcx, 0x3c
    rcx = t85;

    // 0x142904c28: mov rdi, r10
    rdi = v3973;

    // 0x142904c2b: shr rdi, 0x20
    rdi = t86;

    // 0x142904c2f: shr rdi, cl
    rdi = t87;

    // 0x142904c32: xor rdi, r10
    rdi = t88;

    // 0x142904c35: imul rdi, rax
    rdi = t89;

    // 0x142904c39: xor rdi, rsi
    rdi = t90;

    // 0x142904c3c: mov eax, edx
    rax = t91;

    // 0x142904c3e: and al, r9b
    rax = t92;

    // 0x142904c53: sete cl
    rcx = t93;

    // 0x142904c5c: movzx eax, al
    rax = t94;

    // 0x142904c5f: and eax, ecx
    rax = t95;

    // 0x142904c61: or eax, ebx
    rax = t96;

    // 0x142904c63: mov rsi, qword ptr [rbp - 0x300]
    rsi = v3048;

    // 0x142904c6a: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3027;

    // 0x142904c74: imul rcx, rax
    rcx = t97;

    // 0x142904c78: mov r8, rax
    r8 = v4064;

    // 0x142904c8c: mov r14, qword ptr [rbp - 0xe0]
    r14 = v2809;

    // 0x142904c96: setb bl
    rbx = t98;

    // 0x142904cae: mov rax, rdx
    rax = v4135;

    // 0x142904cb8: mov rdx, r11
    rdx = v4139;

    // 0x142904cbb: mov r9, qword ptr [rbp - 0x170]
    r9 = v3012;

    // 0x142904ccf: sub rdx, rcx
    rdx = t99;

    // 0x142904cd6: mov r10, rax
    r10 = v4137;

    // 0x142904cf1: add rcx, rax
    rcx = t100;

    // 0x142904d2e: movq xmm1, rax
    zmm1 = 0x0;

    // 0x142904d33: punpcklqdq xmm0, xmm1
    zmm0 = 0x0;

    // 0x142904d37: mov rax, qword ptr [rbp - 0x270]
    rax = v2673;

    // 0x142904d3e: mov rsi, qword ptr [rax]
    rsi = v2710;

    // 0x142904d48: mov rsi, qword ptr [rax + 8]
    rsi = v2048;

    // 0x142904d53: mov rsi, qword ptr [rax + 0x30]
    rsi = v2050;

    // 0x142904d69: mov rsi, qword ptr [rax + 0x88]
    rsi = v2058;

    // 0x142904d77: mov rsi, qword ptr [rax + 0xe8]
    rsi = v2051;

    // 0x142904da1: mov rsi, qword ptr [rax + 0x158]
    rsi = v2059;

    // 0x142904dcb: mov rsi, qword ptr [rax + 0x170]
    rsi = v2049;

    // 0x142904deb: mov rdi, qword ptr [rbp - 0x258]
    rdi = v2794;

    // 0x142904e0d: imul rdx, r8
    rdx = t101;

    // 0x142904e11: mov rsi, r11
    rsi = v4139;

    // 0x142904e1a: sub rcx, rdx
    rcx = t102;

    // 0x142904e20: add rax, rdx
    rax = t103;

    // 0x142904e27: add rax, rcx
    rax = v4536;

    // 0x142904e59: mov rdx, r15
    rdx = v4478;

    // 0x142904e62: imul rdx, r8
    rdx = t104;

    // 0x142904e66: sub rcx, rdx
    rcx = t105;

    // 0x142904e6c: add rax, rdx
    rax = t106;

    // 0x142904e73: mov rdi, r10
    rdi = v4184;

    // 0x142904e7d: add rax, rcx
    rax = v4628;

    // 0x142904eb4: mov rsi, rdx
    rsi = v4702;

    // 0x142904eb7: mov rcx, r11
    rcx = v4139;

    // 0x142904eca: mov ecx, ebx
    rcx = t107;

    // 0x142904ecc: or cl, sil
    rcx = t108;

    // 0x142904ecf: mov rbx, rsi
    rbx = v4704;

    // 0x142904edc: imul rdx, rcx
    rdx = v4718;

    // 0x142904ee0: mov rsi, rcx
    rsi = v4749;

    // 0x142904f04: mov rcx, r11
    rcx = v4139;

    // 0x142904f17: imul rdx, rsi
    rdx = v4801;

    // 0x142904f39: mov rdx, r11
    rdx = v4139;

    // 0x142904f4c: imul rax, rsi
    rax = v4846;

    // 0x142904f60: mov rdx, r11
    rdx = v4139;

    // 0x142904f73: imul r10, rsi
    r10 = v4887;

    // 0x142904f8b: mov rdx, r11
    rdx = v4139;

    // 0x142904f9e: imul r15, rsi
    r15 = v4939;

    // 0x142904fa2: mov r10, rsi
    r10 = v4755;

    // 0x142904fe0: mov rdx, r9
    rdx = v4143;

    // 0x142905026: sub rdx, rsi
    rdx = v5050;

    // 0x142905029: add rsi, r11
    rsi = v4139;

    // 0x14290503b: mov rcx, r11
    rcx = v4139;

    // 0x14290503e: mov rdx, qword ptr [rbp - 0x180]
    rdx = v2807;

    // 0x142905045: sub rcx, rdx
    rcx = v5145;

    // 0x142905048: imul rcx, r10
    rcx = v5149;

    // 0x14290505d: mov rbx, rdx
    rbx = v5147;

    // 0x14290506a: mov rsi, rdx
    rsi = v5147;

    // 0x14290506d: mov r9, rdx
    r9 = v5147;

    // 0x142905077: mov r15, rbx
    r15 = v5176;

    // 0x142905099: or rbx, rcx
    rbx = v5185;

    // 0x1429050a3: mov rax, r11
    rax = v4139;

    // 0x1429050b0: imul rax, r10
    rax = v5276;

    // 0x1429050dc: or rsi, rax
    rsi = v5336;

    // 0x142905106: imul r11, r10
    r11 = v5435;

    // 0x14290526d: mov rax, qword ptr [rbp - 0xc8]
    rax = v5572;

    // 0x1429052d0: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5925;

    // 0x142905300: mov rax, qword ptr [rbp - 0x180]
    rax = v2807;

    // 0x14290531c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5196;

    // 0x14290532f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4899;

    // 0x14290533a: or rsi, rax
    rsi = v6242;

    // 0x14290533d: mov r9, rsi
    r9 = v6282;

    // 0x142905347: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5176;

    // 0x14290534f: mov rax, rcx
    rax = v6304;

    // 0x142905355: mov rsi, rcx
    rsi = v6313;

    // 0x14290537c: add r15, rcx
    r15 = v6324;

    // 0x14290537f: mov rcx, rdx
    rcx = v6273;

    // 0x14290539a: imul rsi, qword ptr [rbp - 0x1c8]
    rsi = v6390;

    // 0x1429053eb: mov rdx, rcx
    rdx = v6351;

    // 0x1429053f3: mov r14, rcx
    r14 = v6514;

    // 0x14290540c: mov r8, rax
    r8 = v6552;

    // 0x142905419: mov r13, rdx
    r13 = v6512;

    // 0x14290548f: mov r10, r13
    r10 = v6574;

    // 0x14290549d: mov r13, r8
    r13 = v6805;

    // 0x1429054ab: mov rax, r15
    rax = v6343;

    // 0x1429054f8: mov rax, qword ptr [rbp - 0x1a0]
    rax = v6552;

    // 0x142905566: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4953;

    // 0x14290558c: mov r8, qword ptr [rbp - 0x180]
    r8 = v2807;

    // 0x1429055a8: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5196;

    // 0x1429055b3: or rdx, rax
    rdx = v7165;

    // 0x1429055b6: mov rdi, rdx
    rdi = v7197;

    // 0x1429055c0: mov rdx, rcx
    rdx = v7100;

    // 0x1429055c3: mov r9, qword ptr [rbp - 0x10]
    r9 = v4767;

    // 0x1429055de: imul rcx, qword ptr [rbp - 0x1c8]
    rcx = v7250;

    // 0x14290562d: mov rbx, rax
    rbx = v7363;

    // 0x142905695: mov rax, qword ptr [rbp - 0x38]
    rax = v5111;

    // 0x142905699: mov rsi, qword ptr [rbp - 0x108]
    rsi = v5130;

    // 0x1429056ab: mov rax, qword ptr [rbp - 0x80]
    rax = v5080;

    // 0x1429056af: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5157;

    // 0x142905703: mov r12, qword ptr [rbp - 0xd8]
    r12 = v7217;

    // 0x142905717: mov rax, qword ptr [rbp - 0x10]
    rax = v4767;

    // 0x14290574a: mov rax, qword ptr [rbp - 0x248]
    rax = v7363;

    // 0x14290578b: mov rax, qword ptr [rbp - 0xb8]
    rax = v5256;

    // 0x142905792: mov r15, qword ptr [rbp - 0xf8]
    r15 = v5295;

    // 0x1429057d7: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5366;

    // 0x1429057db: mov r9, qword ptr [rbp - 0x58]
    r9 = v5443;

    // 0x1429057f0: mov rcx, qword ptr [rbp - 0x108]
    rcx = v7706;

    // 0x1429057f7: mov rsi, qword ptr [rbp - 0x100]
    rsi = v7728;

    // 0x142905820: mov rax, qword ptr [rbp - 0x180]
    rax = v2807;

    // 0x14290583c: mov rax, qword ptr [rbp - 0x28]
    rax = v5196;

    // 0x142905851: add rdi, rax
    rdi = v8121;

    // 0x142905872: mov rax, qword ptr [rbp - 0x2f0]
    rax = v4329;

    // 0x142905883: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7549;

    // 0x142905892: mov r10, r8
    r10 = v8167;

    // 0x142905895: mov r12, rsi
    r12 = v8171;

    // 0x1429058a4: mov rax, qword ptr [rbp - 0x2e0]
    rax = v5050;

    // 0x1429058ab: sub rax, rdi
    rax = v8210;

    // 0x1429058ae: add rdi, rcx
    rdi = v8119;

    // 0x142905910: mov r9, r8
    r9 = v8352;

    // 0x14290594b: mov r15, r10
    r15 = v8192;

    // 0x1429059d8: mov rcx, r12
    rcx = v8194;

    // 0x1429059f3: mov r12, rax
    r12 = v8713;

    // 0x142905a40: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8352;

    // 0x142905add: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7549;

    // 0x142905ae1: mov rax, rdx
    rax = v9047;

    // 0x142905aee: mov r13, rdx
    r13 = v9047;

    // 0x142905b09: add r9, rdx
    r9 = v9073;

    // 0x142905b22: mov r10, r9
    r10 = v9081;

    // 0x142905b47: mov rcx, r10
    rcx = v9111;

    // 0x142905b5a: mov rax, qword ptr [rbp - 0xb0]
    rax = v6282;

    // 0x142905b61: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6398;

    // 0x142905b9a: mov rax, qword ptr [rbp - 0x88]
    rax = v7197;

    // 0x142905ba1: mov rcx, qword ptr [rbp - 0x198]
    rcx = v7258;

    // 0x142905bcd: mov r11, qword ptr [rbp - 0x130]
    r11 = v4704;

    // 0x142905bda: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8220;

    // 0x142905bde: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8239;

    // 0x142905bfa: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2809;

    // 0x142905c11: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3027;

    // 0x142905c1b: imul rdx, qword ptr [rbp - 0x208]
    rdx = t109;

    // 0x142905c23: mov r10, qword ptr [rbp - 0x180]
    r10 = v2807;

    // 0x142905c3f: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5196;

    // 0x142905c48: mov r8, rcx
    r8 = v9411;

    // 0x142905c4b: mov r9, qword ptr [rbp - 0x170]
    r9 = v3012;

    // 0x142905c5c: add r8, rdi
    r8 = v9478;

    // 0x142905c5f: sub r8, rdx
    r8 = t110;

    // 0x142905c69: sub rcx, rdx
    rcx = t111;

    // 0x142905c6f: add rax, rdx
    rax = t112;

    // 0x142905c72: mov r9, qword ptr [rbp - 0x1d0]
    r9 = v4184;

    // 0x142905c7d: sub rcx, r8
    rcx = v9517;

    // 0x142905c80: add rax, r8
    rax = v9533;

    // 0x142905c87: add rax, rcx
    rax = v9555;

    // 0x142905ca4: mov rdi, qword ptr [rbp - 0x258]
    rdi = v2794;

    // 0x142905cd2: add rdx, rsi
    rdx = v9631;

    // 0x142905cf7: mov rax, qword ptr [rbp - 0x2d0]
    rax = v5021;

    // 0x142905d15: mov rax, rcx
    rax = v9696;

    // 0x142905d27: mov rcx, rbx
    rcx = v9454;

    // 0x142905d31: mov rsi, rcx
    rsi = v9748;

    // 0x142905d3e: add rdi, rsi
    rdi = v9759;

    // 0x142905d50: add rdi, rcx
    rdi = v9757;

    // 0x142905d6c: mov rcx, rax
    rcx = v9813;

    // 0x142905d72: lea rdi, [rdx + rax]
    rdi = v9775;

    // 0x142905d8a: mov r11, qword ptr [rbp - 0x250]
    r11 = v5247;

    // 0x142905d97: mov rdx, rcx
    rdx = v9880;

    // 0x142905da0: mov rsi, rcx
    rsi = v9891;

    // 0x142905da3: mov r8, qword ptr [rbp - 0x200]
    r8 = v4823;

    // 0x142905dae: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7217;

    // 0x142905dba: mov rcx, rsi
    rcx = v9898;

    // 0x142905e18: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6574;

    // 0x142905e1f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4767;

    // 0x142905e2e: mov rdx, rcx
    rdx = v10081;

    // 0x142905e55: mov r15, qword ptr [rbp - 0x40]
    r15 = v8442;

    // 0x142905e59: mov rcx, r15
    rcx = v10169;

    // 0x142905e67: mov r10, qword ptr [rbp - 0x30]
    r10 = v6343;

    // 0x142905eda: mov rcx, qword ptr [rbp - 0x80]
    rcx = v9828;

    // 0x142905eec: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5404;

    // 0x142905ef5: mov rcx, r11
    rcx = v9876;

    // 0x142905f1e: mov r12, qword ptr [rbp - 0x20]
    r12 = v6574;

    // 0x142905f22: mov rcx, rdx
    rcx = v10432;

    // 0x142905f3c: mov rax, qword ptr [rbp - 0xd8]
    rax = v7217;

    // 0x142905f43: mov r11, qword ptr [rbp - 0x38]
    r11 = v7549;

    // 0x142905f60: mov rdx, rcx
    rdx = v10557;

    // 0x142905f66: mov rcx, rax
    rcx = v10523;

    // 0x142905f7f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6343;

    // 0x142905fbd: mov r12, r11
    r12 = v10525;

    // 0x142905fef: mov r14, rdx
    r14 = v10840;

    // 0x142906010: mov rax, qword ptr [rbp - 0x200]
    rax = v4823;

    // 0x142906021: mov rax, qword ptr [rbp - 0x80]
    rax = v10411;

    // 0x14290603c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v10470;

    // 0x142906052: mov rdx, qword ptr [rbp - 0x90]
    rdx = v10537;

    // 0x142906068: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v10674;

    // 0x1429060bb: mov rax, qword ptr [rbp - 0x230]
    rax = v9887;

    // 0x1429060c9: mov rax, qword ptr [rbp - 0x228]
    rax = v10081;

    // 0x1429060d8: mov rax, qword ptr [rbp - 0x58]
    rax = v9898;

    // 0x14290616c: mov rax, qword ptr [rbp - 0x250]
    rax = v5247;

    // 0x142906179: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4767;

    // 0x142906180: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7217;

    // 0x142906193: mov r15, rbx
    r15 = v11448;

    // 0x142906196: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6574;

    // 0x1429061a3: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v8682;

    // 0x1429061c9: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8442;

    // 0x1429061eb: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6343;

    // 0x142906290: mov r14, qword ptr [rbp - 0x28]
    r14 = v11616;

    // 0x1429062cf: mov r9, qword ptr [rbp - 0x10]
    r9 = v11502;

    // 0x142906320: mov r9, qword ptr [rbp - 0x40]
    r9 = v11542;

    // 0x142906339: mov r11, qword ptr [rbp - 0x20]
    r11 = v11521;

    // 0x142906340: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11616;

    // 0x14290637a: mov r12, qword ptr [rbp - 0x10]
    r12 = v12075;

    // 0x1429063a5: mov r15, qword ptr [rbp - 0x38]
    r15 = v11679;

    // 0x142906491: mov rsi, qword ptr [rbp - 0x238]
    rsi = v11362;

    // 0x1429064cd: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v10840;

    // 0x1429064f3: mov rsi, qword ptr [rbp - 0x248]
    rsi = v7363;

    // 0x1429064fa: mov r9, qword ptr [rbp - 0xd0]
    r9 = v6514;

    // 0x14290650b: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5717;

    // 0x142906515: mov rax, qword ptr [rbp - 0x2c0]
    rax = v7396;

    // 0x142906553: mov r13, qword ptr [rbp - 0xb8]
    r13 = v8352;

    // 0x14290657a: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v10949;

    // 0x14290658e: mov rbx, rdi
    rbx = v13104;

    // 0x1429065b6: mov r10, qword ptr [rbp - 0x90]
    r10 = v10981;

    // 0x1429065c4: mov r12, rdx
    r12 = v13175;

    // 0x1429065cd: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5572;

    // 0x1429065fb: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v11013;

    // 0x142906616: mov r11, rcx
    r11 = v13263;

    // 0x142906620: mov rax, qword ptr [rbp - 0x2c8]
    rax = v5608;

    // 0x14290662a: mov rsi, r10
    rsi = v13165;

    // 0x14290663a: mov r8, rbx
    r8 = v13106;

    // 0x14290664b: mov rdi, r12
    rdi = v13177;

    // 0x14290669a: mov r10, qword ptr [rbp - 0x330]
    r10 = v11043;

    // 0x1429066ac: mov r9, qword ptr [rbp - 0xd0]
    r9 = v12922;

    // 0x1429066c0: mov r15, r8
    r15 = v13352;

    // 0x1429066d3: mov r12, rdx
    r12 = v13218;

    // 0x1429066d6: mov rsi, rdi
    rsi = v13368;

    // 0x1429066df: mov rdi, qword ptr [rbp - 0x30]
    rdi = v13301;

    // 0x142906724: mov rdx, qword ptr [rbp - 0x190]
    rdx = v11075;

    // 0x14290674b: mov rdx, r10
    rdx = v13718;

    // 0x14290674e: mov rax, qword ptr [rbp - 0xc0]
    rax = v12961;

    // 0x142906758: mov r10, r14
    r10 = v13083;

    // 0x14290675b: mov rbx, r15
    rbx = v13525;

    // 0x14290676d: mov r8, r12
    r8 = v13560;

    // 0x14290677c: mov r15, rsi
    r15 = v13562;

    // 0x14290678c: mov r9, rdi
    r9 = v13574;

    // 0x142906794: mov rsi, rax
    rsi = v13840;

    // 0x142906797: mov rax, qword ptr [rbp - 0x28]
    rax = v13486;

    // 0x1429067b0: mov r13, rdi
    r13 = v13883;

    // 0x1429067d8: mov rcx, qword ptr [rbp - 0x160]
    rcx = v11121;

    // 0x1429067fe: mov rdx, qword ptr [rbp - 0x190]
    rdx = v11075;

    // 0x142906808: mov rax, qword ptr [rbp - 0xb8]
    rax = v13047;

    // 0x142906849: mov r14, qword ptr [rbp - 0x28]
    r14 = v13486;

    // 0x142906850: mov r8, qword ptr [rbp - 0x118]
    r8 = v13599;

    // 0x14290685d: mov r15, qword ptr [rbp - 0xc8]
    r15 = v13705;

    // 0x142906876: mov r13, qword ptr [rbp - 0x1a0]
    r13 = v6552;

    // 0x14290687d: mov rdi, qword ptr [rbp - 0x2b8]
    rdi = v8390;

    // 0x1429068c1: mov r10, qword ptr [rbp - 0x50]
    r10 = v13562;

    // 0x1429068cb: mov rbx, qword ptr [rbp - 0x30]
    rbx = v13301;

    // 0x1429068d1: mov r12, qword ptr [rbp - 0x128]
    r12 = v13391;

    // 0x1429068ed: mov rsi, r15
    rsi = v14137;

    // 0x1429068f0: mov r8, qword ptr [rbp - 0x188]
    r8 = v13883;

    // 0x142906972: mov rcx, qword ptr [rbp - 0x160]
    rcx = v11121;

    // 0x142906a0e: mov rax, r8
    rax = v14749;

    // 0x142906a38: mov rax, qword ptr [rbp - 0x110]
    rax = v5925;

    // 0x142906a3f: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v6805;

    // 0x142906a6c: mov rsi, qword ptr [rbp - 0x100]
    rsi = v7728;

    // 0x142906a76: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v5894;

    // 0x142906a84: mov rdx, qword ptr [rbp - 0x240]
    rdx = v13333;

    // 0x142906a94: mov rax, rdx
    rax = v14896;

    // 0x142906a9a: mov r13, qword ptr [rbp - 0x248]
    r13 = v7363;

    // 0x142906aa1: mov r11, qword ptr [rbp - 0x88]
    r11 = v13737;

    // 0x142906ace: mov r13, qword ptr [rbp - 0x2c8]
    r13 = v5608;

    // 0x142906ad5: mov r10, qword ptr [rbp - 0x20]
    r10 = v13525;

    // 0x142906b43: mov rax, qword ptr [rbp - 0x1e8]
    rax = v13370;

    // 0x142906b79: mov r10, qword ptr [rbp - 0x50]
    r10 = v13562;

    // 0x142906b99: mov rdx, qword ptr [rbp - 0x2c0]
    rdx = v7396;

    // 0x142906c06: mov rax, qword ptr [rbp - 0x30]
    rax = v13301;

    // 0x142906c2c: mov rax, qword ptr [rbp - 0xc0]
    rax = v13862;

    // 0x142906c65: mov rdx, qword ptr [rbp - 0x100]
    rdx = v7728;

    // 0x142906c72: mov r9, qword ptr [rbp - 0x1c0]
    r9 = v5894;

    // 0x142906caa: mov r11, qword ptr [rbp - 0x30]
    r11 = v15388;

    // 0x142906ccb: mov rdx, qword ptr [rbp - 0x28]
    rdx = v13486;

    // 0x142906cec: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v6552;

    // 0x142906d3a: mov rbx, qword ptr [rbp - 0x28]
    rbx = v15639;

    // 0x142906d55: mov rax, qword ptr [rbp - 0xc8]
    rax = v13705;

    // 0x142906d75: mov rsi, qword ptr [rbp - 0x2b8]
    rsi = v8390;

    // 0x142906dc0: mov rax, qword ptr [rbp - 0x88]
    rax = v14943;

    // 0x142906dca: mov r14, qword ptr [rbp - 0x20]
    r14 = v14992;

    // 0x142906ddf: mov rsi, qword ptr [rbp - 0x50]
    rsi = v15185;

    // 0x142906e23: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v8713;

    // 0x142906e4a: mov r12, qword ptr [rbp - 0x30]
    r12 = v15388;

    // 0x142906e57: mov r13, qword ptr [rbp - 0x28]
    r13 = v15639;

    // 0x142906e65: mov r9, qword ptr [rbp - 0xc8]
    r9 = v15831;

    // 0x142906e99: mov r8, rdx
    r8 = v16270;

    // 0x142906f84: mov r12, qword ptr [rbp - 0xf0]
    r12 = v14786;

    // 0x142906f97: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v10840;

    // 0x142907059: mov rsi, rax
    rsi = v16811;

    // 0x142907156: mov rdx, qword ptr [rbp - 0x10]
    rdx = v17090;

    // 0x1429072e9: mov rcx, qword ptr [rbp - 0x28]
    rcx = v17621;

    // 0x1429073a6: mov rbx, rax
    rbx = v18286;

    // 0x1429073b4: mov rax, qword ptr [rbp - 0x10]
    rax = v17880;

    // 0x1429073bc: mov r10, rbx
    r10 = v18288;

    // 0x142907447: mov rsi, qword ptr [rbp - 0x38]
    rsi = v18331;

    // 0x142907451: mov rdi, rsi
    rdi = v18549;

    // 0x142907464: mov rax, qword ptr [rbp - 0x10]
    rax = v17880;

    // 0x1429075ae: mov r15, r8
    r15 = v19078;

    // 0x1429075c3: mov r12, rdx
    r12 = v19114;

    // 0x1429075e5: mov r13, r9
    r13 = v19129;

    // 0x142907670: mov rcx, qword ptr [rbp - 0x340]
    rcx = v9380;

    // 0x142907694: mov r11, qword ptr [rbp - 0xe0]
    r11 = v2809;

    // 0x14290769e: mov r9, qword ptr [rbp - 0x2d8]
    r9 = v4145;

    // 0x1429076b5: imul r8, qword ptr [rbp - 0x1c8]
    r8 = v19473;

    // 0x142907744: mov r8, qword ptr [rbp - 0x130]
    r8 = v4704;

    // 0x142907776: mov r9, qword ptr [rbp - 0x168]
    r9 = v9792;

    // 0x14290777d: mov r10, qword ptr [rbp - 0x80]
    r10 = v10918;

    // 0x1429077cd: mov rdx, qword ptr [rbp - 0x2d0]
    rdx = v5021;

    // 0x1429077f1: mov rdi, r11
    rdi = v19452;

    // 0x142907804: mov rax, r9
    rax = v19907;

    // 0x14290781d: sub r9, r13
    r9 = v19907;

    // 0x142907820: add r13, rsi
    r13 = v19950;

    // 0x14290782b: mov r14, r8
    r14 = v19708;

    // 0x142907834: mov r11, rdi
    r11 = v19991;

    // 0x142907867: mov r9, r8
    r9 = v20074;

    // 0x1429078a8: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3027;

    // 0x1429078e9: mov r8, rdx
    r8 = v20257;

    // 0x1429078f0: mov rsi, rdx
    rsi = v20257;

    // 0x142907900: mov rcx, rdx
    rcx = v20257;

    // 0x14290793d: mov r12, r8
    r12 = v20339;

    // 0x142907947: mov rcx, r12
    rcx = v20387;

    // 0x14290794e: mov rdi, r12
    rdi = v20387;

    // 0x14290796f: mov r12, r8
    r12 = v20339;

    // 0x142907979: mov rcx, r12
    rcx = v20452;

    // 0x142907980: mov r14, r12
    r14 = v20452;

    // 0x14290799e: mov r10, r8
    r10 = v20339;

    // 0x1429079a8: mov rcx, r10
    rcx = v20510;

    // 0x1429079af: mov r11, r10
    r11 = v20510;

    // 0x1429079e1: mov rcx, r8
    rcx = v20575;

    // 0x1429079e8: mov r14, r8
    r14 = v20575;

    // 0x142907a34: mov rcx, rax
    rcx = v20688;

    // 0x142907a3b: add r15, qword ptr [rbp - 0x2e0]
    r15 = v5050;

    // 0x142907a42: mov rax, qword ptr [rbp - 0x178]
    rax = v3027;

    // 0x142907a61: add rdx, qword ptr [rbp - 0x350]
    rdx = v9696;

    // 0x142907a68: mov r10, rdx
    r10 = v20739;

    // 0x142907a75: mov r8, qword ptr [rbp - 0x2e8]
    r8 = v4663;

    // 0x142907a7c: mov rax, r8
    rax = v20751;

    // 0x142907a7f: xor rax, rdi
    rax = v20749;

    // 0x142907a86: mov rcx, rax
    rcx = v20762;

    // 0x142907a8d: mov rsi, rax
    rsi = v20762;

    // 0x142907aa4: mov rdx, r8
    rdx = v20751;

    // 0x142907aa7: mov r9, r8
    r9 = v20751;

    // 0x142907aaa: xor rdx, rax
    rdx = v20798;

    // 0x142907ab1: mov rcx, rdx
    rcx = v20811;

    // 0x142907ab8: mov r8, rdx
    r8 = v20811;

    // 0x142907ada: mov rdx, r9
    rdx = v20802;

    // 0x142907add: xor rdx, rax
    rdx = v20862;

    // 0x142907ae4: mov rcx, rdx
    rcx = v20873;

    // 0x142907aeb: mov rdi, rdx
    rdi = v20873;

    // 0x142907af2: shr rdi, cl
    rdi = v20888;

    // 0x142907b19: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4704;

    // 0x142907b47: mov r10, qword ptr [rbp - 0x208]
    r10 = v4064;

    // 0x142907b4e: imul rdx, r10
    rdx = t113;

    // 0x142907b69: mov rdx, r9
    rdx = v20802;

    // 0x142907b6c: xor rdx, rax
    rdx = v21013;

    // 0x142907b73: mov rcx, rdx
    rcx = v21024;

    // 0x142907b7a: mov r8, rdx
    r8 = v21024;

    // 0x142907b9b: mov rax, qword ptr [rbp - 0x30]
    rax = v19991;

    // 0x142907bb1: mov r15, rax
    r15 = v21089;

    // 0x142907bc2: mov rdx, r9
    rdx = v20802;

    // 0x142907bc5: xor rdx, rax
    rdx = v21109;

    // 0x142907bcc: mov rcx, rdx
    rcx = v21120;

    // 0x142907bd3: mov rdi, rdx
    rdi = v21120;

    // 0x142907bda: shr rdi, cl
    rdi = v21135;

    // 0x142907be7: mov rbx, rdi
    rbx = v21160;

    // 0x142907bfb: mov r11, qword ptr [rbp - 0xd8]
    r11 = v7217;

    // 0x142907c02: mov rax, r11
    rax = v21182;

    // 0x142907c05: xor rax, rsi
    rax = v21180;

    // 0x142907c0c: mov rcx, rax
    rcx = v21193;

    // 0x142907c13: mov rdx, rax
    rdx = v21193;

    // 0x142907c2a: mov r8, r11
    r8 = v21182;

    // 0x142907c2d: xor r8, rdi
    r8 = v21229;

    // 0x142907c34: mov rcx, r8
    rcx = v21240;

    // 0x142907c3b: mov rax, r8
    rax = v21240;

    // 0x142907c61: imul r14, r10
    r14 = t114;

    // 0x142907c6f: add rsi, r14
    rsi = t115;

    // 0x142907c72: add rsi, rbx
    rsi = t116;

    // 0x142907c7d: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2809;

    // 0x142907c84: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v4184;

    // 0x142907c92: sub r14, rsi
    r14 = v21288;

    // 0x142907c9f: add rsi, r14
    rsi = t117;

    // 0x142907ca6: mov r10, rsi
    r10 = v21365;

    // 0x142907cd5: mov rsi, r11
    rsi = v21182;

    // 0x142907cd8: xor rsi, rdx
    rsi = v21404;

    // 0x142907cdf: mov rcx, rsi
    rcx = v21415;

    // 0x142907ce6: mov rdi, rsi
    rdi = v21415;

    // 0x142907d25: mov rsi, r11
    rsi = v21182;

    // 0x142907d28: xor rsi, rbx
    rsi = v21500;

    // 0x142907d2f: mov rcx, rsi
    rcx = v21511;

    // 0x142907d36: mov rdi, rsi
    rdi = v21511;

    // 0x142907d3d: shr rdi, cl
    rdi = v21526;

    // 0x142907d7b: xor r11, rsi
    r11 = v21612;

    // 0x142907d82: mov rcx, r11
    rcx = v21621;

    // 0x142907d89: mov rdi, r11
    rdi = v21621;

    // 0x142907d90: shr rdi, cl
    rdi = v21636;

    // 0x142907d93: mov rcx, qword ptr [rbp - 0x20]
    rcx = v19974;

    // 0x142907dac: lea rax, [r14 + rdi]
    rax = t118;

    // 0x142907db0: mov r9, r10
    r9 = v21369;

    // 0x142907dba: sub rax, r10
    rax = v21688;

    // 0x142907dc7: add r10, rax
    r10 = t119;

    // 0x142907dd4: mov r13, qword ptr [rbp - 0x358]
    r13 = v9775;

    // 0x142907ddb: mov rdi, r13
    rdi = v21723;

    // 0x142907de5: mov rcx, rdi
    rcx = v21734;

    // 0x142907dec: mov rdx, rdi
    rdx = v21734;

    // 0x142907e00: mov r12, r13
    r12 = v21723;

    // 0x142907e0a: mov rcx, r12
    rcx = v21774;

    // 0x142907e11: mov r15, r12
    r15 = v21774;

    // 0x142907e37: mov rax, qword ptr [rbp - 0xe0]
    rax = v2809;

    // 0x142907e40: mov rbx, qword ptr [rbp - 0x130]
    rbx = v4704;

    // 0x142907e4d: mov rsi, r14
    rsi = v21347;

    // 0x142907e50: sub rsi, r12
    rsi = v21864;

    // 0x142907e5d: add rdi, rsi
    rdi = t120;

    // 0x142907e8d: mov rax, r13
    rax = v21723;

    // 0x142907e97: mov rcx, rax
    rcx = v21935;

    // 0x142907e9e: mov r15, rax
    r15 = v21935;

    // 0x142907ed4: mov r15, r13
    r15 = v21723;

    // 0x142907ede: mov rcx, r15
    rcx = v22021;

    // 0x142907ee5: mov r8, r15
    r8 = v22021;

    // 0x142907eff: mov r9, rbx
    r9 = v21853;

    // 0x142907f2a: mov r8, r13
    r8 = v21723;

    // 0x142907f34: mov rcx, r8
    rcx = v22125;

    // 0x142907f37: mov rbx, r8
    rbx = v22125;

    // 0x142907f4f: add r8, r14
    r8 = t121;

    // 0x142907f52: sub r8, qword ptr [rbp - 0xc0]
    r8 = v22172;

    // 0x142907f59: sub r8, r10
    r8 = v22180;

    // 0x142907f5c: sub r8, rdi
    r8 = v22188;

    // 0x142907f69: add rax, r8
    rax = t122;

    // 0x142907f77: mov r11, rcx
    r11 = v22216;

    // 0x142907f7a: sub rsi, rdi
    rsi = v21866;

    // 0x142907f7d: sub rsi, rax
    rsi = v22229;

    // 0x142907f8a: add rcx, rsi
    rcx = t123;

    // 0x142907f8d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v20982;

    // 0x142907f91: add rdx, qword ptr [rbp - 0x328]
    rdx = t124;

    // 0x142907f98: add rdx, qword ptr [rbp - 0x40]
    rdx = v22257;

    // 0x142907f9c: add rdx, r12
    rdx = v22265;

    // 0x142907f9f: add rdx, rdi
    rdx = v22273;

    // 0x142907fa2: add rdx, rax
    rdx = v22281;

    // 0x142907fa5: mov rax, qword ptr [rbp - 0x50]
    rax = v20688;

    // 0x142907fb3: mov r9, rax
    r9 = v22306;

    // 0x142907fc4: add rdx, rax
    rdx = t125;

    // 0x142907fc7: add rdx, rcx
    rdx = v22327;

    // 0x142907fce: mov rax, qword ptr [rbp - 0xe0]
    rax = v2809;

    // 0x142907fdd: mov rax, qword ptr [rbp - 0x2f8]
    rax = v4558;

    // 0x142907fe7: mov ecx, dword ptr [rbp - 0x1e0]
    rcx = t126;

    // 0x142907fed: and cl, byte ptr [rbp - 0x1dc]
    rcx = t127;

    // 0x142907ff3: and cl, byte ptr [rbp - 0x41]
    rcx = t128;

    // 0x142907ff6: mov rsi, qword ptr [rbp - 0x398]
    rsi = v3101;

    // 0x142907ffd: and rsi, 0xffffffffffffff00
    rsi = t129;

    // 0x142908004: movzx ecx, cl
    rcx = t130;

    // 0x14290800e: or rsi, rcx
    rsi = t131;

    // 0x14290801b: imul rsi, r14
    rsi = t132;

    // 0x14290801f: sub rsi, rax
    rsi = v22432;

    // 0x142908022: mov rcx, qword ptr [rbp - 0x208]
    rcx = v4064;

    // 0x142908029: imul rsi, rcx
    rsi = t133;

    // 0x14290802d: add rsi, rax
    rsi = v22446;

    // 0x142908030: mov rdi, qword ptr [rbp - 0x368]
    rdi = v4303;

    // 0x142908037: imul r14, rdi
    r14 = t134;

    // 0x14290803b: sub r14, rsi
    r14 = t135;

    // 0x14290803e: mov r8, qword ptr [rbp - 0x28]
    r8 = v21089;

    // 0x142908046: mov r12, qword ptr [rbp - 0x38]
    r12 = v21884;

    // 0x14290804a: mov rbx, qword ptr [rbp - 0x30]
    rbx = v21329;

    // 0x14290804e: or r12, rbx
    r12 = v22480;

    // 0x142908051: mov rax, r9
    rax = v22312;

    // 0x142908054: or rax, r11
    rax = v22227;

    // 0x14290805e: mov r13, qword ptr [rbp - 0x20]
    r13 = v21827;

    // 0x142908062: or r12, r13
    r12 = v22509;

    // 0x142908065: or rax, r12
    rax = v22511;

    // 0x142908068: sub rdi, rsi
    rdi = t136;

    // 0x14290806b: sub rdi, r14
    rdi = v22525;

    // 0x142908072: add r14, rsi
    r14 = v22450;

    // 0x142908075: add r14, rdi
    r14 = v22545;

    // 0x142908078: mov rsi, qword ptr [rbp - 0x100]
    rsi = v19573;

    // 0x14290808c: mov rax, qword ptr [rbp - 0xd0]
    rax = v19616;

    // 0x142908098: mov rax, rsi
    rax = v22589;

    // 0x14290809b: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v19118;

    // 0x1429080b8: mov rax, qword ptr [rbp - 0x110]
    rax = v19129;

    // 0x1429080c4: mov rdi, rax
    rdi = v22646;

    // 0x1429080ca: mov rax, rsi
    rax = v22656;

    // 0x1429080cd: mov r10, rsi
    r10 = v22656;

    // 0x1429080d0: sub rax, rdi
    rax = v22663;

    // 0x1429080d3: mov rdi, qword ptr [rbp - 0x260]
    rdi = v4316;

    // 0x1429080da: mov r9, qword ptr [rbp - 0x370]
    r9 = v4394;

    // 0x1429080e1: sub rdi, r9
    rdi = t137;

    // 0x1429080e4: mov rsi, rcx
    rsi = v22444;

    // 0x1429080e7: or rsi, r8
    rsi = v22687;

    // 0x1429080f1: imul rsi, rdi
    rsi = t138;

    // 0x1429080f5: mov rcx, rdi
    rcx = v22679;

    // 0x1429080f8: add r9, rsi
    r9 = t139;

    // 0x14290811b: or rax, rdi
    rax = v22762;

    // 0x142908141: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v20940;

    // 0x14290814b: sub r8, r9
    r8 = t140;

    // 0x142908152: sub r15, r9
    r15 = t141;

    // 0x142908163: sub rax, r9
    rax = t142;

    // 0x142908166: sub rdi, r9
    rdi = t143;

    // 0x142908169: lea r10, [r9 + r8]
    r10 = v22713;

    // 0x14290816d: sub r15, r8
    r15 = v22806;

    // 0x142908170: sub rax, r8
    rax = v22820;

    // 0x142908173: sub rdi, r8
    rdi = v22828;

    // 0x142908176: add r8, rsi
    r8 = v22707;

    // 0x142908179: sub rcx, r8
    rcx = t144;

    // 0x14290817c: mov rdx, r13
    rdx = v22509;

    // 0x142908183: add r10, r15
    r10 = v22836;

    // 0x142908186: sub rax, r15
    rax = v22846;

    // 0x142908189: sub rdi, r15
    rdi = v22854;

    // 0x14290818c: sub rcx, r15
    rcx = v22870;

    // 0x14290818f: mov r8, qword ptr [rbp - 0x38]
    r8 = v21884;

    // 0x142908197: add r10, rax
    r10 = v22884;

    // 0x14290819a: sub rdi, rax
    rdi = v22900;

    // 0x14290819d: sub rcx, rax
    rcx = v22908;

    // 0x1429081a4: add r10, rdi
    r10 = v22922;

    // 0x1429081a7: sub rcx, rdi
    rcx = v22938;

    // 0x1429081aa: mov r13, qword ptr [rbp - 0x40]
    r13 = v22306;

    // 0x1429081b2: add rcx, r10
    rcx = v22950;

    // 0x1429081bc: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v21471;

    // 0x1429081ca: mov rax, qword ptr [rbp - 0xe0]
    rax = v2809;

    // 0x1429081d3: mov rcx, qword ptr [rbp - 0x268]
    rcx = v3086;

    // 0x1429081da: mov r10, qword ptr [rbp - 0x2f0]
    r10 = v4329;

    // 0x1429081e1: sub r10, rcx
    r10 = t145;

    // 0x1429081e4: mov rsi, r11
    rsi = v22227;

    // 0x1429081e7: or rsi, r8
    rsi = v22916;

    // 0x142908202: or rsi, r13
    rsi = v22966;

    // 0x142908209: or rax, rsi
    rax = v23064;

    // 0x14290820c: imul rax, r10
    rax = v23008;

    // 0x142908210: mov r10, rax
    r10 = v23073;

    // 0x14290821d: mov rdi, qword ptr [rbp - 0x3a0]
    rdi = v2792;

    // 0x142908224: imul rax, rdi
    rax = t146;

    // 0x142908228: sub rdi, qword ptr [rbp - 0x310]
    rdi = t147;

    // 0x142908239: add rdi, r8
    rdi = t148;

    // 0x14290823c: add rax, qword ptr [rbp - 0x300]
    rax = t149;

    // 0x142908243: sub rax, qword ptr [rbp - 0x170]
    rax = t150;

    // 0x14290824a: mov r9, qword ptr [rbp - 0xd8]
    r9 = v22689;

    // 0x142908251: mov rbx, r9
    rbx = v23121;

    // 0x142908254: or rbx, qword ptr [rbp - 0x30]
    rbx = v23123;

    // 0x142908258: imul rbx, rdi
    rbx = t151;

    // 0x14290825c: sub rax, rbx
    rax = t152;

    // 0x142908263: sub rdi, rbx
    rdi = t153;

    // 0x142908266: sub rdi, rax
    rdi = v23148;

    // 0x14290826d: add rbx, qword ptr [rbp - 0x388]
    rbx = t154;

    // 0x142908274: add rbx, rax
    rbx = v23168;

    // 0x142908277: add rbx, rdi
    rbx = v23176;

    // 0x14290827a: mov rax, qword ptr [rbp - 0x2f8]
    rax = v4558;

    // 0x142908281: mov r8, rax
    r8 = v23192;

    // 0x142908284: mov r15, qword ptr [rbp - 0x380]
    r15 = v4342;

    // 0x14290828b: or r8, r15
    r8 = v23196;

    // 0x14290828e: lea rsi, [rax + r15]
    rsi = v23196;

    // 0x142908292: mov rdi, rsi
    rdi = v23205;

    // 0x142908298: add r10, rcx
    r10 = t155;

    // 0x1429082a2: mov rcx, r15
    rcx = v23196;

    // 0x1429082af: and rcx, r8
    rcx = t156;

    // 0x1429082b2: and rdi, r8
    rdi = t157;

    // 0x1429082b9: shr r15, 0x25
    r15 = t158;

    // 0x1429082c0: or r10d, r15d
    r10 = t159;

    // 0x1429082c6: adc eax, r15d
    rax = t160;

    // 0x1429082cf: sbb eax, r10d
    rax = t161;

    // 0x1429082d2: shl rax, 0x25
    rax = t162;

    // 0x1429082d6: or rax, rsi
    rax = v23319;

    // 0x1429082d9: mov rsi, qword ptr [rbp - 0x390]
    rsi = v4355;

    // 0x1429082e0: sub rsi, rax
    rsi = t163;

    // 0x1429082e3: or r12, r11
    r12 = v22227;

    // 0x1429082e6: or r12, r13
    r12 = v22966;

    // 0x1429082e9: or r12, r9
    r12 = v23121;

    // 0x1429082ec: imul r12, rsi
    r12 = t164;

    // 0x1429082f0: add r12, rax
    r12 = t165;

    // 0x1429082f3: mov eax, dword ptr [rbp - 0x154]
    rax = t166;

    // 0x1429082f9: and al, byte ptr [rbp - 0x74]
    rax = t167;

    // 0x142908302: and al, byte ptr [rbp - 0x1d8]
    rax = t168;

    // 0x142908308: mov esi, eax
    rsi = t169;

    // 0x14290830a: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v22410;

    // 0x142908311: and sil, cl
    rsi = t170;

    // 0x142908314: add cl, al
    rcx = t171;

    // 0x142908316: mov edi, ecx
    rdi = t172;

    // 0x142908318: sub dil, sil
    rdi = t173;

    // 0x14290831d: seta al
    rax = t174;

    // 0x142908320: and dil, 7
    rdi = t175;

    // 0x142908327: mov edx, eax
    rdx = t176;

    // 0x142908329: sbb dl, 0
    rdx = t177;

    // 0x14290832c: lea esi, [rdx*8]
    rsi = t178;

    // 0x142908333: or sil, dil
    rsi = t179;

    // 0x142908338: seta al
    rax = t180;

    // 0x14290834c: and sil, 0x3f
    rsi = t181;

    // 0x142908350: shl al, 6
    rax = t182;

    // 0x142908353: sub sil, al
    rsi = t183;

    // 0x142908356: movzx eax, sil
    rax = t184;

    // 0x14290835a: or rax, rdx
    rax = v23520;

    // 0x14290835d: mov rdx, qword ptr [rbp - 0x3a8]
    rdx = v3313;

    // 0x142908368: or rdx, rax
    rdx = v23522;

    // 0x14290836b: mov rsi, qword ptr [rbp - 0x208]
    rsi = v4064;

    // 0x142908372: imul rsi, rdx
    rsi = t185;

    // 0x142908376: mov rdi, rdx
    rdi = v23538;

    // 0x142908383: imul rdx, rsi
    rdx = t186;

    // 0x142908391: imul rsi, rax
    rsi = t187;

    // 0x142908395: add rsi, rdi
    rsi = t188;

    // 0x142908398: sub rdx, rdi
    rdx = t189;

    // 0x14290839e: mov rcx, qword ptr [rbp - 0x180]
    rcx = v2807;

    // 0x1429083a9: add rax, rdx
    rax = v23573;

    // 0x1429083b1: add rsi, rax
    rsi = v23565;

    // 0x1429083b4: sub rdx, rax
    rdx = v23573;

    // 0x1429083c1: add rax, rdx
    rax = t190;

    // 0x1429083c9: mov r10, rdx
    r10 = v23614;

    // 0x1429083cc: sub r10, rax
    r10 = v23636;

    // 0x1429083d9: add rdi, r10
    rdi = t191;

    // 0x1429083e6: mov r8, qword ptr [rbp - 0x80]
    r8 = v20193;

    // 0x1429083ee: add r10, rdx
    r10 = t192;

    // 0x1429083f1: lea r15, [rdx + r8]
    r15 = t193;

    // 0x1429083f5: add rdx, rcx
    rdx = v23614;

    // 0x1429083f8: add rsi, rax
    rsi = v23606;

    // 0x1429083fb: sub r10, rax
    r10 = v23664;

    // 0x1429083fe: sub r15, rax
    r15 = v23672;

    // 0x142908401: sub rdx, rax
    rdx = v23674;

    // 0x142908404: mov rax, qword ptr [rbp - 0x20]
    rax = v21827;

    // 0x14290840c: add rsi, rdi
    rsi = v23682;

    // 0x14290840f: sub r10, rdi
    r10 = v23690;

    // 0x142908412: sub r15, rdi
    r15 = v23698;

    // 0x142908415: sub rdx, rdi
    rdx = v23706;

    // 0x142908418: mov r9, qword ptr [rbp - 0x38]
    r9 = v21884;

    // 0x142908420: add rsi, r10
    rsi = v23720;

    // 0x142908423: sub r15, r10
    r15 = v23736;

    // 0x142908426: sub rdx, r10
    rdx = v23744;

    // 0x142908434: add rsi, r15
    rsi = v23758;

    // 0x142908437: sub rdx, r15
    rdx = v23774;

    // 0x14290843e: add rdx, rsi
    rdx = v23797;

    // 0x142908441: mov rdi, rax
    rdi = v23714;

    // 0x142908444: mov r15, rax
    r15 = v23714;

    // 0x142908447: mov r8, qword ptr [rbp - 0x308]
    r8 = v4368;

    // 0x14290846e: add rax, r8
    rax = v23829;

    // 0x14290848d: add rdi, rsi
    rdi = v23843;

    // 0x142908494: add rax, rdi
    rax = v23875;

    // 0x142908497: sub rsi, rdi
    rsi = v23843;

    // 0x14290849a: mov rdi, r8
    rdi = v23863;

    // 0x14290849d: add rdi, rsi
    rdi = v23887;

    // 0x1429084a4: add rax, rdi
    rax = v23905;

    // 0x1429084a7: sub rsi, rdi
    rsi = v23887;

    // 0x1429084ae: add rsi, rax
    rsi = v23909;

    // 0x1429084b1: mov rax, r15
    rax = v23827;

    // 0x1429084b4: mov rcx, qword ptr [rbp - 0x268]
    rcx = v3086;

    // 0x1429084cd: add r10, rcx
    r10 = v23939;

    // 0x1429084da: imul r15, rcx
    r15 = t194;

    // 0x1429084ec: add r15, rdi
    r15 = v23961;

    // 0x1429084f3: mov r13, r9
    r13 = v23752;

    // 0x1429084f6: add r10, r15
    r10 = v23951;

    // 0x1429084f9: sub rdi, r15
    rdi = v23967;

    // 0x142908504: add rdi, r10
    rdi = v23985;

    // 0x142908507: mov r9, qword ptr [rbp - 0x200]
    r9 = v4823;

    // 0x14290850e: mov r11, qword ptr [rbp - 0x250]
    r11 = v5247;

    // 0x142908515: add r11, r9
    r11 = v24013;

    // 0x142908518: mov rax, qword ptr [rbp - 0x378]
    rax = v5386;

    // 0x14290851f: add rax, rax
    rax = v24025;

    // 0x142908522: mov r15, r11
    r15 = v24017;

    // 0x142908525: sub r15, rax
    r15 = v24035;

    // 0x142908532: add r10, r10
    r10 = v24047;

    // 0x14290853b: lea rcx, [r15 + r8]
    rcx = v24062;

    // 0x14290853f: mov rax, rcx
    rax = v24064;

    // 0x142908542: sub rax, r10
    rax = v24066;

    // 0x14290856a: mov r9, qword ptr [rbp - 0x90]
    r9 = v20955;

    // 0x142908571: mov r15, qword ptr [r9 + rcx]
    r15 = 0xd3c0ca519066f4fb;

    // 0x142908575: mov rcx, qword ptr [rbp - 0x270]
    rcx = v2673;

    // 0x14290857c: mov r9, qword ptr [rbp - 0x10]
    r9 = v22335;

    // 0x142908587: mov r9, qword ptr [rbp - 0x260]
    r9 = v22972;

    // 0x142908592: mov r9, qword ptr [rbp - 0x170]
    r9 = v23217;

    // 0x1429085b6: mov r12, rcx
    r12 = v24140;

    // 0x1429085d0: shl r10, 0x2a
    r10 = 0x0;

    // 0x1429085d4: or rax, r10
    rax = v24259;

    // 0x1429085e5: mov rdx, qword ptr [rbp - 0x318]
    rdx = v4381;

    // 0x1429085ec: sub rcx, rdx
    rcx = v24282;

    // 0x1429085ef: mov r11, qword ptr [rbp - 0x30]
    r11 = v21329;

    // 0x1429085f7: add rcx, rdx
    rcx = v24286;

    // 0x142908608: sub rdx, rcx
    rdx = v24312;

    // 0x142908610: add rdx, rcx
    rdx = v24302;

    // 0x14290861d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v20193;

    // 0x142908625: sub rax, rdx
    rax = v24340;

    // 0x14290863a: mov r13, rcx
    r13 = v24338;

    // 0x14290863d: sub r13, rdx
    r13 = v24362;

    // 0x142908640: sub rsi, rdx
    rsi = v24358;

    // 0x142908647: sub r13, rax
    r13 = v24364;

    // 0x14290864a: sub rsi, rax
    rsi = v24372;

    // 0x14290864d: imul r13, qword ptr [rbp - 0xc0]
    r13 = 0x0;

    // 0x142908655: add rcx, r13
    rcx = v24398;

    // 0x142908658: sub rsi, r13
    rsi = v24390;

    // 0x142908660: add rsi, rcx
    rsi = v24402;

    // 0x142908663: mov rcx, qword ptr [rbp - 0x3b0]
    rcx = v4420;

    // 0x14290866a: sub rcx, qword ptr [rbp - 0x3c0]
    rcx = 0xe16d7e1052cf233d;

    // 0x142908671: movabs rax, 0x8a18794230589d74
    rax = 0x8a18794230589d74;

    // 0x14290867b: mov r8, qword ptr [rbp - 0x3b8]
    r8 = v4407;

    // 0x142908682: sbb r8, rax
    r8 = 0x75e786bdcfa7628b;

    // 0x14048468c: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x46;
    *(uint64_t*)0x7fff001fee38 = 0x140484691;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t195;
    *(uint8_t*)0x7fff001fee4e = t196;
    *(uint8_t*)0x7fff001fee4d = t197;
    *(uint8_t*)0x7fff001fee4c = t198;
    *(uint8_t*)0x7fff001fee4b = t199;
    *(uint8_t*)0x7fff001fee4a = t200;
    *(uint8_t*)0x7fff001fee49 = t201;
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
    *(uint8_t*)0x7fff001fee77 = t202;
    *(uint8_t*)0x7fff001fee76 = t203;
    *(uint8_t*)0x7fff001fee75 = t204;
    *(uint8_t*)0x7fff001fee74 = t205;
    *(uint8_t*)0x7fff001fee73 = t206;
    *(uint8_t*)0x7fff001fee72 = t207;
    *(uint8_t*)0x7fff001fee71 = t208;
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
    *(uint8_t*)0x7fff001fee97 = t209;
    *(uint8_t*)0x7fff001fee96 = t210;
    *(uint8_t*)0x7fff001fee95 = t211;
    *(uint8_t*)0x7fff001fee94 = t212;
    *(uint8_t*)0x7fff001fee93 = t213;
    *(uint8_t*)0x7fff001fee92 = t214;
    *(uint8_t*)0x7fff001fee91 = t215;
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
    *(uint8_t*)0x7fff001feecf = t216;
    *(uint8_t*)0x7fff001feece = t217;
    *(uint8_t*)0x7fff001feecd = t218;
    *(uint8_t*)0x7fff001feecc = t219;
    *(uint8_t*)0x7fff001feecb = t220;
    *(uint8_t*)0x7fff001feeca = t221;
    *(uint8_t*)0x7fff001feec9 = t222;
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
    *(uint8_t*)0x7fff001fee27 = t223;
    *(uint8_t*)0x7fff001fee26 = t224;
    *(uint8_t*)0x7fff001fee25 = t225;
    *(uint8_t*)0x7fff001fee24 = t226;
    *(uint8_t*)0x7fff001fee23 = t227;
    *(uint8_t*)0x7fff001fee22 = t228;
    *(uint8_t*)0x7fff001fee21 = t229;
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
    *(uint8_t*)0x7fff001fef2f = t230;
    *(uint8_t*)0x7fff001fef2e = t231;
    *(uint8_t*)0x7fff001fef2d = t232;
    *(uint8_t*)0x7fff001fef2c = t233;
    *(uint8_t*)0x7fff001fef2b = t234;
    *(uint8_t*)0x7fff001fef2a = t235;
    *(uint8_t*)0x7fff001fef29 = t236;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t237;
    *(uint8_t*)0x7fff001fef3e = t238;
    *(uint8_t*)0x7fff001fef3d = t239;
    *(uint8_t*)0x7fff001fef3c = t240;
    *(uint8_t*)0x7fff001fef3b = t241;
    *(uint8_t*)0x7fff001fef3a = t242;
    *(uint8_t*)0x7fff001fef39 = t243;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t244;
    *(uint8_t*)0x7fff001fef46 = t245;
    *(uint8_t*)0x7fff001fef45 = t246;
    *(uint8_t*)0x7fff001fef44 = t247;
    *(uint8_t*)0x7fff001fef43 = t248;
    *(uint8_t*)0x7fff001fef42 = t249;
    *(uint8_t*)0x7fff001fef41 = t250;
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
    *(uint8_t*)0x7fff001fef67 = t251;
    *(uint8_t*)0x7fff001fef66 = t252;
    *(uint8_t*)0x7fff001fef65 = t253;
    *(uint8_t*)0x7fff001fef64 = t254;
    *(uint8_t*)0x7fff001fef63 = t255;
    *(uint8_t*)0x7fff001fef62 = t256;
    *(uint8_t*)0x7fff001fef61 = t257;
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
    *(uint8_t*)0x7fff001fef97 = t258;
    *(uint8_t*)0x7fff001fef96 = t259;
    *(uint8_t*)0x7fff001fef95 = t260;
    *(uint8_t*)0x7fff001fef94 = t261;
    *(uint8_t*)0x7fff001fef93 = t262;
    *(uint8_t*)0x7fff001fef92 = t263;
    *(uint8_t*)0x7fff001fef91 = t264;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t265;
    *(uint8_t*)0x7fff001fef9e = t266;
    *(uint8_t*)0x7fff001fef9d = t267;
    *(uint8_t*)0x7fff001fef9c = t268;
    *(uint8_t*)0x7fff001fef9b = t269;
    *(uint8_t*)0x7fff001fef9a = t270;
    *(uint8_t*)0x7fff001fef99 = t271;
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
    *(uint8_t*)0x7fff001fefb7 = t272;
    *(uint8_t*)0x7fff001fefb6 = t273;
    *(uint8_t*)0x7fff001fefb5 = t274;
    *(uint8_t*)0x7fff001fefb4 = t275;
    *(uint8_t*)0x7fff001fefb3 = t276;
    *(uint8_t*)0x7fff001fefb2 = t277;
    *(uint8_t*)0x7fff001fefb1 = t278;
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

    // 0x14048469b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411ce9ba: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411ce9cb: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x23;
    *(uint8_t*)0x7fff001fefde = 0x7e;
    *(uint8_t*)0x7fff001fefdd = 0xe4;
    *(uint8_t*)0x7fff001fefdc = 0x1c;
    *(uint8_t*)0x7fff001fefdb = 0x5b;
    *(uint8_t*)0x7fff001fefda = 0xf;
    *(uint8_t*)0x7fff001fefd9 = 0x1d;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14290483e: push rbp
    *(uint8_t*)0x7fff001fee37 = t251;
    *(uint8_t*)0x7fff001fee36 = t252;
    *(uint8_t*)0x7fff001fee35 = t253;
    *(uint8_t*)0x7fff001fee34 = t254;
    *(uint8_t*)0x7fff001fee33 = t255;
    *(uint8_t*)0x7fff001fee32 = t256;
    *(uint8_t*)0x7fff001fee31 = t257;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142904856: mov qword ptr [rbp - 0x258], rsi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x1;
    *(uint8_t*)0x7fff001febdb = 0x40;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x3d;
    *(uint64_t*)0x7fff001febd8 = v2794;

    // 0x142904887: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2822;

    // 0x142904898: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x23;
    *(uint8_t*)0x7fff001fed56 = 0x7e;
    *(uint8_t*)0x7fff001fed55 = 0xe4;
    *(uint8_t*)0x7fff001fed54 = 0x1c;
    *(uint8_t*)0x7fff001fed53 = 0x5b;
    *(uint8_t*)0x7fff001fed52 = 0xf;
    *(uint8_t*)0x7fff001fed51 = 0x1d;
    *(uint64_t*)0x7fff001fed50 = v2809;

    // 0x1429048c7: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v2807;

    // 0x1429048db: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea97 = t279;
    *(uint8_t*)0x7fff001fea96 = t280;
    *(uint8_t*)0x7fff001fea95 = t281;
    *(uint8_t*)0x7fff001fea94 = t282;
    *(uint8_t*)0x7fff001fea93 = t283;
    *(uint8_t*)0x7fff001fea92 = t284;
    *(uint8_t*)0x7fff001fea91 = t285;
    *(uint64_t*)0x7fff001fea90 = v2792;

    // 0x14290492a: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v3012;

    // 0x14290493b: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0xff;
    *(uint8_t*)0x7fff001fecbe = 0xff;
    *(uint8_t*)0x7fff001fecbd = 0xff;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint64_t*)0x7fff001fecb8 = v3027;

    // 0x14290494f: mov qword ptr [rbp - 0x300], rdi
    *(uint8_t*)0x7fff001feb37 = 0xff;
    *(uint8_t*)0x7fff001feb36 = 0xff;
    *(uint8_t*)0x7fff001feb35 = 0xff;
    *(uint8_t*)0x7fff001feb34 = 0xff;
    *(uint8_t*)0x7fff001feb33 = 0xff;
    *(uint8_t*)0x7fff001feb32 = 0xff;
    *(uint8_t*)0x7fff001feb31 = 0xff;
    *(uint64_t*)0x7fff001feb30 = v3048;

    // 0x142904959: mov qword ptr [rbp - 0x310], rsi
    *(uint8_t*)0x7fff001feb27 = 0x48;
    *(uint8_t*)0x7fff001feb26 = 0xa;
    *(uint8_t*)0x7fff001feb25 = 0xca;
    *(uint8_t*)0x7fff001feb24 = 0xc8;
    *(uint8_t*)0x7fff001feb23 = 0x26;
    *(uint8_t*)0x7fff001feb22 = 0xb9;
    *(uint8_t*)0x7fff001feb21 = 0x82;
    *(uint64_t*)0x7fff001feb20 = v3067;

    // 0x142904968: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = t286;
    *(uint8_t*)0x7fff001febce = t287;
    *(uint8_t*)0x7fff001febcd = t288;
    *(uint8_t*)0x7fff001febcc = t289;
    *(uint8_t*)0x7fff001febcb = t290;
    *(uint8_t*)0x7fff001febca = t291;
    *(uint8_t*)0x7fff001febc9 = t292;
    *(uint64_t*)0x7fff001febc8 = v3086;

    // 0x142904975: mov qword ptr [rbp - 0x398], r8
    *(uint8_t*)0x7fff001fea9f = t293;
    *(uint8_t*)0x7fff001fea9e = t294;
    *(uint8_t*)0x7fff001fea9d = t295;
    *(uint8_t*)0x7fff001fea9c = t296;
    *(uint8_t*)0x7fff001fea9b = t297;
    *(uint8_t*)0x7fff001fea9a = t298;
    *(uint8_t*)0x7fff001fea99 = t299;
    *(uint64_t*)0x7fff001fea98 = v3101;

    // 0x1429049a5: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v3160;

    // 0x1429049ac: mov qword ptr [rbp - 0x270], r12
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x7f;
    *(uint8_t*)0x7fff001febc4 = 0xff;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x1f;
    *(uint8_t*)0x7fff001febc1 = 0xee;
    *(uint64_t*)0x7fff001febc0 = v2673;

    // 0x1429049e8: cmp rbx, r12
    *(bytes<0>*)<sym> = v2972;

    // 0x1429049fa: cmp r13, r12
    *(bytes<0>*)<sym> = v3201;

    // 0x142904a00: mov qword ptr [rbp - 0x3a8], rcx
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v3313;

    // 0x142904a0e: cmp r15, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x142904a11: adc r8d, edi
    *(bytes<0>*)<sym> = t300;

    // 0x142904a80: cmp r14, rax
    *(bytes<0>*)<sym> = t301;

    // 0x142904a86: mov byte ptr [rbp - 0x41], bl
    *(uint8_t*)0x7fff001fedef = t302;
    *(uint8_t*)0x7fff001fedef = t302;

    // 0x142904ac4: cmp r11, rax
    *(bytes<0>*)<sym> = t303;

    // 0x142904aca: mov r11d, ecx
    *(bytes<0>*)<sym> = t304;

    // 0x142904acd: mov dword ptr [rbp - 0x1e0], ecx
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = t305;
    *(uint32_t*)0x7fff001fec50 = t304;

    // 0x142904b0e: cmp r10, rcx
    *(bytes<0>*)<sym> = t306;

    // 0x142904b19: mov dword ptr [rbp - 0x1dc], ecx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = t307;
    *(uint32_t*)0x7fff001fec54 = t308;

    // 0x142904b1f: movzx ebx, al
    *(bytes<0>*)<sym> = t309;
    *(bytes<0>*)<sym> = t310;

    // 0x142904b22: and ebx, ecx
    *(bytes<0>*)<sym> = t311;

    // 0x142904b4b: cmp rax, rsi
    *(bytes<0>*)<sym> = v3707;

    // 0x142904b4e: adc r10d, edi
    *(bytes<0>*)<sym> = t312;

    // 0x142904bbf: cmp rdi, rax
    *(bytes<0>*)<sym> = t313;

    // 0x142904bc5: mov r9d, ecx
    *(bytes<0>*)<sym> = t314;

    // 0x142904bc8: mov dword ptr [rbp - 0x1d8], ecx
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = t315;
    *(uint32_t*)0x7fff001fec58 = t314;

    // 0x142904c07: cmp r8, rax
    *(bytes<0>*)<sym> = t316;

    // 0x142904c0d: mov byte ptr [rbp - 0x74], dl
    *(uint8_t*)0x7fff001fedbc = t317;
    *(uint8_t*)0x7fff001fedbc = t317;

    // 0x142904c3c: mov eax, edx
    *(bytes<0>*)<sym> = t318;

    // 0x142904c4b: cmp rdi, rcx
    *(bytes<0>*)<sym> = t319;

    // 0x142904c56: mov dword ptr [rbp - 0x154], ecx
    *(uint8_t*)0x7fff001fecdc = t320;
    *(uint32_t*)0x7fff001fecdc = t321;

    // 0x142904c5c: movzx eax, al
    *(bytes<0>*)<sym> = t322;
    *(bytes<0>*)<sym> = t323;

    // 0x142904c5f: and eax, ecx
    *(bytes<0>*)<sym> = t324;

    // 0x142904c61: or eax, ebx
    *(bytes<0>*)<sym> = t325;

    // 0x142904c7b: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = t326;
    *(uint8_t*)0x7fff001fec2e = t327;
    *(uint8_t*)0x7fff001fec2d = t328;
    *(uint8_t*)0x7fff001fec2c = t329;
    *(uint8_t*)0x7fff001fec2b = t330;
    *(uint8_t*)0x7fff001fec2a = t331;
    *(uint8_t*)0x7fff001fec29 = t332;
    *(uint64_t*)0x7fff001fec28 = v4064;

    // 0x142904c93: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf0bd0a65e707e1ff;

    // 0x142904c99: mov byte ptr [rbp - 0x73], bl
    *(uint8_t*)0x7fff001fedbd = 0x1;

    // 0x142904ca8: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf0bd0a65e707e200;

    // 0x142904cc5: mov qword ptr [rbp - 0x2d8], rdx
    *(uint8_t*)0x7fff001feb5f = 0xff;
    *(uint8_t*)0x7fff001feb5e = 0xff;
    *(uint8_t*)0x7fff001feb5d = 0xff;
    *(uint8_t*)0x7fff001feb5c = 0xff;
    *(uint8_t*)0x7fff001feb5b = 0xff;
    *(uint8_t*)0x7fff001feb5a = 0xff;
    *(uint8_t*)0x7fff001feb59 = 0xfc;
    *(uint64_t*)0x7fff001feb58 = v4145;

    // 0x142904cea: mov qword ptr [rbp - 0x388], rax
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x7f;
    *(uint8_t*)0x7fff001feaac = 0xff;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x1f;
    *(uint8_t*)0x7fff001feaa9 = 0xf0;
    *(uint64_t*)0x7fff001feaa8 = v4188;

    // 0x142904d01: mov qword ptr [rbp - 0x3c0], rdi
    *(uint8_t*)0x7fff001fea77 = 0x1e;
    *(uint8_t*)0x7fff001fea76 = 0x92;
    *(uint8_t*)0x7fff001fea75 = 0x81;
    *(uint8_t*)0x7fff001fea74 = 0xef;
    *(uint8_t*)0x7fff001fea73 = 0xad;
    *(uint8_t*)0x7fff001fea72 = 0x30;
    *(uint8_t*)0x7fff001fea71 = 0xdc;
    *(uint64_t*)0x7fff001fea70 = v4217;

    // 0x142904d17: mov qword ptr [rbp - 0x3c8], rsi
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v4244;

    // 0x142904d22: mov qword ptr [rbp - 0x3d0], rax
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v4263;

    // 0x142904d41: mov qword ptr [rbp - 0x328], rsi
    *(uint8_t*)0x7fff001feb0f = 0x6a;
    *(uint8_t*)0x7fff001feb0e = 0xac;
    *(uint8_t*)0x7fff001feb0d = 0xc8;
    *(uint8_t*)0x7fff001feb0c = 0x1f;
    *(uint8_t*)0x7fff001feb0b = 0xef;
    *(uint8_t*)0x7fff001feb0a = 0x28;
    *(uint8_t*)0x7fff001feb09 = 0x25;
    *(uint64_t*)0x7fff001feb08 = v4290;

    // 0x142904d4c: mov qword ptr [rbp - 0x368], rsi
    *(uint8_t*)0x7fff001feacf = t333;
    *(uint8_t*)0x7fff001feace = t334;
    *(uint8_t*)0x7fff001feacd = t335;
    *(uint8_t*)0x7fff001feacc = t336;
    *(uint8_t*)0x7fff001feacb = t337;
    *(uint8_t*)0x7fff001feaca = t338;
    *(uint8_t*)0x7fff001feac9 = t339;
    *(uint64_t*)0x7fff001feac8 = v4303;

    // 0x142904d57: mov qword ptr [rbp - 0x260], rsi
    *(uint8_t*)0x7fff001febd7 = t340;
    *(uint8_t*)0x7fff001febd6 = t341;
    *(uint8_t*)0x7fff001febd5 = t342;
    *(uint8_t*)0x7fff001febd4 = t343;
    *(uint8_t*)0x7fff001febd3 = t344;
    *(uint8_t*)0x7fff001febd2 = t345;
    *(uint8_t*)0x7fff001febd1 = t346;
    *(uint64_t*)0x7fff001febd0 = v4316;

    // 0x142904d62: mov qword ptr [rbp - 0x2f0], rsi
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x60;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x4;
    *(uint64_t*)0x7fff001feb40 = v4329;

    // 0x142904d70: mov qword ptr [rbp - 0x380], rsi
    *(uint8_t*)0x7fff001feab7 = t347;
    *(uint8_t*)0x7fff001feab6 = t348;
    *(uint8_t*)0x7fff001feab5 = t349;
    *(uint8_t*)0x7fff001feab4 = t350;
    *(uint8_t*)0x7fff001feab3 = t351;
    *(uint8_t*)0x7fff001feab2 = t352;
    *(uint8_t*)0x7fff001feab1 = t353;
    *(uint64_t*)0x7fff001feab0 = v4342;

    // 0x142904d7e: mov qword ptr [rbp - 0x390], rsi
    *(uint8_t*)0x7fff001feaa7 = t354;
    *(uint8_t*)0x7fff001feaa6 = t355;
    *(uint8_t*)0x7fff001feaa5 = t356;
    *(uint8_t*)0x7fff001feaa4 = t357;
    *(uint8_t*)0x7fff001feaa3 = t358;
    *(uint8_t*)0x7fff001feaa2 = t359;
    *(uint8_t*)0x7fff001feaa1 = t360;
    *(uint64_t*)0x7fff001feaa0 = v4355;

    // 0x142904d8c: mov qword ptr [rbp - 0x308], rsi
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v4368;

    // 0x142904d9a: mov qword ptr [rbp - 0x318], rsi
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v4381;

    // 0x142904da8: mov qword ptr [rbp - 0x370], rsi
    *(uint8_t*)0x7fff001feac7 = t361;
    *(uint8_t*)0x7fff001feac6 = t362;
    *(uint8_t*)0x7fff001feac5 = t363;
    *(uint8_t*)0x7fff001feac4 = t364;
    *(uint8_t*)0x7fff001feac3 = t365;
    *(uint8_t*)0x7fff001feac2 = t366;
    *(uint8_t*)0x7fff001feac1 = t367;
    *(uint64_t*)0x7fff001feac0 = v4394;

    // 0x142904db6: mov qword ptr [rbp - 0x3b8], rsi
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v4407;

    // 0x142904dc4: mov qword ptr [rbp - 0x3b0], rsi
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v4420;

    // 0x142904dd2: mov qword ptr [rbp - 0x3d8], rsi
    *(uint8_t*)0x7fff001fea5f = t368;
    *(uint8_t*)0x7fff001fea5e = t369;
    *(uint8_t*)0x7fff001fea5d = t370;
    *(uint8_t*)0x7fff001fea5c = t371;
    *(uint8_t*)0x7fff001fea5b = t372;
    *(uint8_t*)0x7fff001fea5a = t373;
    *(uint8_t*)0x7fff001fea59 = t374;
    *(uint64_t*)0x7fff001fea58 = v4433;

    // 0x142904dd9: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint8_t*)0x7fff001fea48 = 0x0;
    *(uint128_t*)0x7fff001fea40 = 0x0;

    // 0x142904e38: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v4558;

    // 0x142904e76: mov qword ptr [rbp - 0x1d0], r10
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v4184;

    // 0x142904e8e: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v4663;

    // 0x142904eae: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdb36f5bb160728d6;

    // 0x142904eca: mov ecx, ebx
    *(bytes<0>*)<sym> = t375;

    // 0x142904ed2: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4704;

    // 0x142904ef3: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4767;

    // 0x142904f7a: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4899;

    // 0x142904fa8: mov qword ptr [rbp - 0xd8], r15
    *(uint64_t*)0x7fff001fed58 = v4953;

    // 0x142904fd9: mov qword ptr [rbp - 0x360], rcx
    *(uint8_t*)0x7fff001fead7 = 0x37;
    *(uint8_t*)0x7fff001fead6 = 0x7b;
    *(uint8_t*)0x7fff001fead5 = 0xe8;
    *(uint8_t*)0x7fff001fead4 = 0x2c;
    *(uint8_t*)0x7fff001fead3 = 0xfb;
    *(uint8_t*)0x7fff001fead2 = 0x9;
    *(uint8_t*)0x7fff001fead1 = 0xf9;
    *(uint64_t*)0x7fff001fead0 = v5001;

    // 0x142904fe6: mov qword ptr [rbp - 0x2d0], rdx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x3;
    *(uint64_t*)0x7fff001feb60 = v5021;

    // 0x142904ffd: mov qword ptr [rbp - 0x2e0], rdx
    *(uint8_t*)0x7fff001feb57 = 0x81;
    *(uint8_t*)0x7fff001feb56 = 0xbd;
    *(uint8_t*)0x7fff001feb55 = 0x37;
    *(uint8_t*)0x7fff001feb54 = 0xa0;
    *(uint8_t*)0x7fff001feb53 = 0x7;
    *(uint8_t*)0x7fff001feb52 = 0x76;
    *(uint8_t*)0x7fff001feb51 = 0x62;
    *(uint64_t*)0x7fff001feb50 = v5050;

    // 0x14290501e: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v5080;

    // 0x14290502c: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v5111;

    // 0x142905034: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v5130;

    // 0x14290504c: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v5157;

    // 0x142905074: cmp rcx, rbx
    *(bytes<0>*)<sym> = v5185;

    // 0x14290507a: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v5176;

    // 0x142905080: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5196;

    // 0x14290509c: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v5256;

    // 0x1429050a9: mov qword ptr [rbp - 0x1c8], r10
    *(uint64_t*)0x7fff001fec68 = v4951;

    // 0x1429050b4: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v5295;

    // 0x1429050d2: cmp rax, r15
    *(bytes<0>*)<sym> = v5336;

    // 0x1429050df: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v5366;

    // 0x1429050e9: mov qword ptr [rbp - 0x378], rax
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v5386;

    // 0x1429050f4: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v5404;

    // 0x14290510a: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v5443;

    // 0x14290511d: mov dword ptr [rbp - 0x240], eax
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x14290515b: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v5572;

    // 0x142905164: mov dword ptr [rbp - 0x2a0], edi
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint8_t*)0x7fff001feb90 = 0x0;
    *(uint32_t*)0x7fff001feb90 = 0x0;

    // 0x142905173: mov qword ptr [rbp - 0x2c8], rdi
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v5608;

    // 0x1429051a7: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429051b1: cmp r15w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429051bc: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v5717;

    // 0x1429051d9: cmp r10w, r15w
    *(bytes<0>*)<sym> = 0x1e71;

    // 0x1429051f1: cmp cx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290521d: mov qword ptr [rbp - 0x250], r12
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v5247;

    // 0x14290522a: mov qword ptr [rbp - 0x1c0], rdi
    *(uint64_t*)0x7fff001fec70 = v5894;

    // 0x142905231: mov qword ptr [rbp - 0x200], r8
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v4823;

    // 0x14290523e: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v5925;

    // 0x14290525a: mov dword ptr [rbp - 0x29c], ecx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint32_t*)0x7fff001feb94 = 0x0;

    // 0x142905265: cmp word ptr [rbp - 0x20], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142905278: test r8d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142905289: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142905294: test ebx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429052ae: test r9d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429052bb: cmp r15w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429052cc: cmp r10w, si
    *(bytes<0>*)<sym> = 0x7bfb;

    // 0x1429052da: mov dword ptr [rbp - 0x298], ecx
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint8_t*)0x7fff001feb98 = 0x0;
    *(uint32_t*)0x7fff001feb98 = 0x0;

    // 0x142905318: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x142905340: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v6282;

    // 0x1429053a2: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v6398;

    // 0x1429053f6: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v6514;

    // 0x142905400: mov dword ptr [rbp - 0x1d4], eax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x14290540f: mov qword ptr [rbp - 0x1a0], rax
    *(uint64_t*)0x7fff001fec90 = v6552;

    // 0x142905438: cmp r11w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x142905441: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290545e: cmp si, bx
    *(bytes<0>*)<sym> = 0x2f93;

    // 0x142905471: cmp r10w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x142905492: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v6574;

    // 0x1429054a0: mov qword ptr [rbp - 0x1a8], r8
    *(uint64_t*)0x7fff001fec88 = v6805;

    // 0x1429054a7: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v6343;

    // 0x1429054b2: mov qword ptr [rbp - 0x1b8], rax
    *(uint64_t*)0x7fff001fec78 = v6838;

    // 0x1429054c0: mov dword ptr [rbp - 0x294], r8d
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint32_t*)0x7fff001feb9c = 0x0;

    // 0x1429054cb: mov qword ptr [rbp - 0x338], r15
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v6872;

    // 0x1429054ec: cmp word ptr [rbp - 0x1d4], r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142905503: test r15d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142905517: cmp r14w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142905524: test r9d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142905541: cmp si, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142905558: cmp r12w, r14w
    *(bytes<0>*)<sym> = 0x431a;

    // 0x142905589: mov dword ptr [rbp - 0x50], edx
    *(uint32_t*)0x7fff001fede0 = 0x618d2f93;

    // 0x1429055a4: cmp rax, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429055b9: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v7197;

    // 0x1429055e6: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint64_t*)0x7fff001fec98 = v7258;

    // 0x142905630: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v7363;

    // 0x142905637: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v7217;

    // 0x142905645: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v7396;

    // 0x14290566b: cmp r15w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x142905688: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142905691: cmp r14w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429056a3: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7549;

    // 0x1429056b6: mov qword ptr [rsi + r8], rax
    *(uint8_t*)0x7fff001fec17 = 0xd3;
    *(uint8_t*)0x7fff001fec16 = 0xc0;
    *(uint8_t*)0x7fff001fec15 = 0xca;
    *(uint8_t*)0x7fff001fec14 = 0x51;
    *(uint64_t*)0x7fff001fec10 = v7564;

    // 0x1429056d3: cmp cx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142905710: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v7706;

    // 0x142905720: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v7728;

    // 0x14290572a: mov dword ptr [rbp - 0x288], eax
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint8_t*)0x7fff001feba8 = 0x0;
    *(uint32_t*)0x7fff001feba8 = 0x0;

    // 0x142905736: mov dword ptr [rbp - 0x290], ecx
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint8_t*)0x7fff001feba0 = 0x0;
    *(uint32_t*)0x7fff001feba0 = 0x0;

    // 0x14290573e: cmp word ptr [rbp - 0x48], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142905755: test r12d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290576b: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142905772: test r15d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142905783: cmp r8w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429057a6: test edx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429057bf: test r11d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429057cc: cmp word ptr [rbp - 0x168], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290581d: mov dword ptr [rbp - 0x80], edx
    *(uint32_t*)0x7fff001fedb0 = 0x2c2dad82;

    // 0x142905838: cmp rdi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429058b1: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint64_t*)0x7fff001fedc8 = v8220;

    // 0x1429058bd: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8239;

    // 0x1429058cb: mov dword ptr [rbp - 0x27c], eax
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint32_t*)0x7fff001febb4 = 0x0;

    // 0x142905913: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v8352;

    // 0x14290591d: mov dword ptr [rbp - 0x284], ecx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint32_t*)0x7fff001febac = 0x0;

    // 0x14290592c: mov qword ptr [rbp - 0x2b8], rcx
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x5f;
    *(uint64_t*)0x7fff001feb78 = v8390;

    // 0x14290595f: cmp ax, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290597a: cmp edi, esi
    *(bytes<0>*)<sym> = 0xffffbd00;

    // 0x14290597f: mov dword ptr [rbp - 0x1f0], eax
    *(uint32_t*)0x7fff001fec40 = 0x1;

    // 0x142905987: cmp dx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429059a1: mov dword ptr [rbp - 0x168], ecx
    *(uint32_t*)0x7fff001fecc8 = 0x5f56;

    // 0x1429059b3: cmp r13w, di
    *(bytes<0>*)<sym> = 0x4000;

    // 0x1429059e2: mov qword ptr [rbp - 0x1f8], r9
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint64_t*)0x7fff001fec38 = v8682;

    // 0x1429059e9: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v8442;

    // 0x1429059f6: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v8713;

    // 0x142905a00: mov dword ptr [rbp - 0x280], ecx
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint8_t*)0x7fff001febb0 = 0x0;
    *(uint32_t*)0x7fff001febb0 = 0x0;

    // 0x142905a0c: mov dword ptr [rbp - 0x28c], eax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x1;
    *(uint32_t*)0x7fff001feba4 = 0x1;

    // 0x142905a37: cmp word ptr [rbp - 0x58], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142905a4b: test r12d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142905a64: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xffffdf57;

    // 0x142905a6b: test ebx, 0x7fff
    *(bytes<0>*)<sym> = 0x5f57;

    // 0x142905a7e: cmp word ptr [rbp - 0x168], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142905a8f: test r14d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142905aa8: test r10d, 0x7fff
    *(bytes<0>*)<sym> = 0x67df;

    // 0x142905ab5: cmp r15w, cx
    *(bytes<0>*)<sym> = 0x67df;

    // 0x142905b2d: cmp cx, ax
    *(bytes<0>*)<sym> = 0x29;

    // 0x142905b53: cmp ax, dx
    *(bytes<0>*)<sym> = 0x1c6;

    // 0x142905b89: mov dword ptr [rbp - 0x2a8], edx
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x2;
    *(uint8_t*)0x7fff001feb88 = 0x65;
    *(uint32_t*)0x7fff001feb88 = 0x265;

    // 0x142905b93: cmp dx, si
    *(bytes<0>*)<sym> = 0x265;

    // 0x142905bb2: mov dword ptr [rbp - 0x2a4], eax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x1;
    *(uint32_t*)0x7fff001feb8c = 0x1;

    // 0x142905bc1: mov dword ptr [rbp - 0x2ac], r9d
    *(uint8_t*)0x7fff001feb87 = 0x66;
    *(uint8_t*)0x7fff001feb86 = 0x57;
    *(uint8_t*)0x7fff001feb85 = 0x18;
    *(uint8_t*)0x7fff001feb84 = 0x29;
    *(uint32_t*)0x7fff001feb84 = 0x66571829;

    // 0x142905be9: mov qword ptr [rbp - 0x340], r10
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v9380;

    // 0x142905c3b: cmp rsi, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x142905cdf: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x1;
    *(uint8_t*)0x7fff001fea43 = 0x40;
    *(uint8_t*)0x7fff001fea42 = 0x14;
    *(uint8_t*)0x7fff001fea41 = 0xff;
    *(uint64_t*)0x7fff001fea40 = v9643;

    // 0x142905cf0: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0xf3;
    *(uint8_t*)0x7fff001feaee = 0xa7;
    *(uint8_t*)0x7fff001feaed = 0x7e;
    *(uint8_t*)0x7fff001feaec = 0x68;
    *(uint8_t*)0x7fff001feaeb = 0xbf;
    *(uint8_t*)0x7fff001feaea = 0xde;
    *(uint8_t*)0x7fff001feae9 = 0x6e;
    *(uint64_t*)0x7fff001feae8 = v9666;

    // 0x142905d0e: mov qword ptr [rbp - 0x350], rcx
    *(uint8_t*)0x7fff001feae7 = 0x82;
    *(uint8_t*)0x7fff001feae6 = 0x45;
    *(uint8_t*)0x7fff001feae5 = 0x57;
    *(uint8_t*)0x7fff001feae4 = 0xa0;
    *(uint8_t*)0x7fff001feae3 = 0x8;
    *(uint8_t*)0x7fff001feae2 = 0x9a;
    *(uint8_t*)0x7fff001feae1 = 0x65;
    *(uint64_t*)0x7fff001feae0 = v9696;

    // 0x142905d23: cmp rdi, 0x24
    *(bytes<0>*)<sym> = 0x0;

    // 0x142905d45: mov qword ptr [rbp - 0x358], rdx
    *(uint8_t*)0x7fff001feadf = 0xd3;
    *(uint8_t*)0x7fff001feade = 0xc0;
    *(uint8_t*)0x7fff001feadd = 0xca;
    *(uint8_t*)0x7fff001feadc = 0x51;
    *(uint8_t*)0x7fff001feadb = 0xf9;
    *(uint8_t*)0x7fff001feada = 0xb3;
    *(uint8_t*)0x7fff001fead9 = 0xdf;
    *(uint64_t*)0x7fff001fead8 = v9775;

    // 0x142905d53: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xec;
    *(uint64_t*)0x7fff001fecc8 = v9792;

    // 0x142905d79: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v9828;

    // 0x142905d85: cmp rdi, rcx
    *(bytes<0>*)<sym> = v9828;

    // 0x142905dbd: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9898;

    // 0x142905dd1: mov qword ptr [rbp - 0x230], rdx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v9887;

    // 0x142905e31: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v10081;

    // 0x142905e60: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v10173;

    // 0x142905ee8: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v10411;

    // 0x142905f10: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v10470;

    // 0x142905f50: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v10537;

    // 0x142905f9d: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v10674;

    // 0x142905ff2: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x2f;
    *(uint8_t*)0x7fff001fec42 = 0xab;
    *(uint8_t*)0x7fff001fec41 = 0x3d;
    *(uint64_t*)0x7fff001fec40 = v10840;

    // 0x14290602d: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v10918;

    // 0x142906045: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10949;

    // 0x14290605b: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v10981;

    // 0x142906071: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11013;

    // 0x14290607e: mov qword ptr [rbp - 0x330], r9
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v11043;

    // 0x142906088: mov dword ptr [rbp - 0x278], r11d
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x0;
    *(uint32_t*)0x7fff001febb8 = 0x0;

    // 0x142906092: mov qword ptr [rbp - 0x190], r13
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v11075;

    // 0x1429060a9: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v11121;

    // 0x1429060b5: mov dword ptr [rbp - 0x198], ecx
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x3d;
    *(uint32_t*)0x7fff001fec98 = 0x3d00;

    // 0x142906145: mov dword ptr [rbp - 0x274], ebx
    *(uint8_t*)0x7fff001febbf = 0xac;
    *(uint8_t*)0x7fff001febbe = 0x72;
    *(uint8_t*)0x7fff001febbd = 0x7b;
    *(uint8_t*)0x7fff001febbc = 0xb2;
    *(uint32_t*)0x7fff001febbc = 0xac727bb2;

    // 0x14290614f: mov byte ptr [rbp - 0x11], al
    *(uint8_t*)0x7fff001fee1f = 0x2;

    // 0x14290615a: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0xac;
    *(uint8_t*)0x7fff001febfa = 0x72;
    *(uint8_t*)0x7fff001febf9 = 0x7b;
    *(uint64_t*)0x7fff001febf8 = v11362;

    // 0x142906166: mov dword ptr [rbp - 0x230], eax
    *(uint8_t*)0x7fff001fec03 = 0xac;
    *(uint8_t*)0x7fff001fec02 = 0x72;
    *(uint8_t*)0x7fff001fec01 = 0x7b;
    *(uint32_t*)0x7fff001fec00 = 0xac727b04;

    // 0x14290619d: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429061af: mov byte ptr [rbp - 0x72], bl
    *(uint8_t*)0x7fff001fedbe = 0x0;

    // 0x1429061be: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v11502;

    // 0x1429061c5: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v11521;

    // 0x1429061d0: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v11542;

    // 0x1429061d8: cmp r11b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429061e4: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429061f2: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v11588;

    // 0x1429061f9: cmp byte ptr [rbp - 0x28], r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906200: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v11616;

    // 0x142906207: cmp r10b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290622e: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906235: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906265: cmp byte ptr [rbp - 0x228], sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906277: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429062b3: cmp byte ptr [rbp - 0x60], dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429062c1: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429062e9: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v11679;

    // 0x142906311: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v12075;

    // 0x142906315: cmp byte ptr [rbp - 0x50], dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906358: mov byte ptr [rbp - 0x71], r14b
    *(uint8_t*)0x7fff001fedbf = 0x0;

    // 0x1429063d9: cmp r11b, r14b
    *(bytes<0>*)<sym> = 0x2;

    // 0x1429063ed: cmp r11b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290644a: cmp al, r10b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x14290645a: cmp cl, dil
    *(bytes<0>*)<sym> = 0xfc;

    // 0x1429064a0: cmp dil, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x1429064b1: test cl, 5
    *(bytes<0>*)<sym> = 0x4;

    // 0x1429064bb: cmp bl, al
    *(bytes<0>*)<sym> = 0xfc;

    // 0x1429064c3: cmp al, dl
    *(bytes<0>*)<sym> = 0x4;

    // 0x142906504: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v12922;

    // 0x142906521: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v12961;

    // 0x142906534: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x14;

    // 0x14290653f: mov dword ptr [rbp - 0x94], ebx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x1d;
    *(uint8_t*)0x7fff001fed9c = 0x28;
    *(uint32_t*)0x7fff001fed9c = 0x1d28;

    // 0x142906547: mov dword ptr [rbp - 0xf0], edx
    *(uint32_t*)0x7fff001fed40 = 0x5d28;

    // 0x14290655d: mov qword ptr [rbp - 0xb8], r13
    *(uint64_t*)0x7fff001fed78 = v13047;

    // 0x14290656d: cmp word ptr [rbp - 0x240], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906587: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906593: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429065a6: cmp word ptr [rbp - 0x140], r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429065bd: cmp r10w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429065ed: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x142906606: cmp cx, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906612: cmp cx, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290661c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v13301;

    // 0x142906633: mov qword ptr [rbp - 0x240], rdi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v13333;

    // 0x142906651: mov qword ptr [rbp - 0x1e8], r10
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v13370;

    // 0x142906666: mov dword ptr [rbp - 0x148], ecx
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x14290666e: mov dword ptr [rbp - 0x98], ebx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x142906688: cmp word ptr [rbp - 0x27c], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429066a1: cmp r10w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429066a8: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v13486;

    // 0x1429066e3: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint64_t*)0x7fff001fed08 = v13391;

    // 0x1429066fc: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint64_t*)0x7fff001fed18 = v13599;

    // 0x14290670a: mov dword ptr [rbp - 0x144], eax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint32_t*)0x7fff001fecec = 0x0;

    // 0x142906713: mov dword ptr [rbp - 0xe4], r8d
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x14290672b: cmp dx, word ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290673a: cmp dx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906740: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v13705;

    // 0x14290675e: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v13525;

    // 0x142906770: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v13560;

    // 0x14290677f: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v13562;

    // 0x1429067a0: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v13862;

    // 0x1429067b3: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint64_t*)0x7fff001feca8 = v13883;

    // 0x1429067c1: mov dword ptr [rbp - 0x13c], ecx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint32_t*)0x7fff001fecf4 = 0x0;

    // 0x1429067c9: mov dword ptr [rbp - 0x150], eax
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint8_t*)0x7fff001fece0 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x1429067df: cmp cx, word ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0xc300;

    // 0x1429067ee: cmp cx, word ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906812: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v13737;

    // 0x142906899: mov dword ptr [rbp - 0x134], ecx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x1429068a1: mov dword ptr [rbp - 0x14c], eax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x1429068ad: mov dword ptr [rbp - 0x140], eax
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint8_t*)0x7fff001fecf0 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x142906918: mov dword ptr [rbp - 0x190], eax
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x5f;
    *(uint32_t*)0x7fff001feca0 = 0x5f56;

    // 0x142906927: cmp ax, word ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906932: mov dword ptr [rbp - 0x6c], r15d
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x14290698f: mov dword ptr [rbp - 0x118], ecx
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x14290699e: mov dword ptr [rbp - 0x188], edx
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x1429069a7: mov dword ptr [rbp - 0x138], r9d
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x1429069b3: mov dword ptr [rbp - 0x70], edx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1429069bc: mov dword ptr [rbp - 0xb8], ecx
    *(uint32_t*)0x7fff001fed78 = 0x5f56;

    // 0x1429069ce: cmp bx, ax
    *(bytes<0>*)<sym> = 0xe028;

    // 0x1429069df: mov dword ptr [rbp - 0x160], ecx
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0xbe;
    *(uint32_t*)0x7fff001fecd0 = 0xbeac;

    // 0x1429069ec: mov dword ptr [rbp - 0x128], ecx
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x32;
    *(uint32_t*)0x7fff001fed08 = 0x3288;

    // 0x1429069fa: cmp si, bx
    *(bytes<0>*)<sym> = 0x4000;

    // 0x142906a00: mov dword ptr [rbp - 0xa0], edx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x1;
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x142906a1f: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x43;
    *(uint8_t*)0x7fff001fed42 = 0x4d;
    *(uint8_t*)0x7fff001fed41 = 0x5d;
    *(uint64_t*)0x7fff001fed40 = v14786;

    // 0x142906a32: mov dword ptr [rbp - 0x1b0], edx
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x142906a5c: mov dword ptr [rbp - 0x1f8], ebx
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x39;
    *(uint32_t*)0x7fff001fec38 = 0x3923;

    // 0x142906a65: mov dword ptr [rbp - 0x120], r8d
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x6;
    *(uint32_t*)0x7fff001fed10 = 0x69a;

    // 0x142906a8d: cmp word ptr [rbp - 0x2a0], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906aab: test r13d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906ac7: cmp r8w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906adc: test r13d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906aed: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v14992;

    // 0x142906af1: cmp r8w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906af8: test dword ptr [rbp - 0x9c], 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906b35: cmp word ptr [rbp - 0x1d4], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906b4c: test eax, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906b64: cmp r13w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906b6b: test dword ptr [rbp - 0x98], 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906b83: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v15185;

    // 0x142906b91: cmp ax, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906ba5: test edx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906bb9: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v14943;

    // 0x142906bef: cmp ax, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906bf8: test dword ptr [rbp - 0xe4], 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906c0f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v15388;

    // 0x142906c1a: cmp word ptr [rbp - 0x284], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906c36: test eax, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906c45: mov dword ptr [rbp - 0x90], r8d
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x142906c50: cmp r13w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906c58: test dword ptr [rbp - 0x150], 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906cd4: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v15639;

    // 0x142906ce5: cmp bx, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906cf8: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906d07: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x142906d0a: cmp bx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906d14: test dword ptr [rbp - 0x14c], 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906d51: mov dword ptr [rbp - 0x48], r13d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x142906d61: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v15831;

    // 0x142906d6b: cmp ax, word ptr [rbp - 0x190]
    *(bytes<0>*)<sym> = 0xa0aa;

    // 0x142906d86: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x5f56;

    // 0x142906d96: mov dword ptr [rbp - 0xd0], r8d
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x142906d9d: cmp ax, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906da8: test dword ptr [rbp - 0x138], 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906e8e: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x142906ea3: cmp r15w, word ptr [rbp - 0x190]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906ebb: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142906f2e: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v16518;

    // 0x142906f37: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x142906f4a: test ecx, 0x7fff
    *(bytes<0>*)<sym> = 0x4d77;

    // 0x142906f5c: cmp word ptr [rbp - 0x120], bx
    *(bytes<0>*)<sym> = 0xcd77;

    // 0x142906f6b: cmp bx, r15w
    *(bytes<0>*)<sym> = 0xd9cd;

    // 0x142907003: cmp word ptr [rbp - 0x198], r8w
    *(bytes<0>*)<sym> = 0xf3cc;

    // 0x142907011: cmp r9w, r8w
    *(bytes<0>*)<sym> = 0xe800;

    // 0x142907033: cmp r13d, esi
    *(bytes<0>*)<sym> = 0xffffb134;

    // 0x142907042: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v16942;

    // 0x142907055: cmp ax, r13w
    *(bytes<0>*)<sym> = 0x3fc0;

    // 0x14290709b: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v17090;

    // 0x1429070a3: cmp word ptr [rbp - 0xb8], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429070b2: test r14d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429070c5: test dword ptr [rbp - 0x20], 0x7fff
    *(bytes<0>*)<sym> = 0x5f57;

    // 0x1429070d7: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0xffffdf57;

    // 0x1429070e1: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429070ed: test ebx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142907109: cmp r13w, r12w
    *(bytes<0>*)<sym> = 0xcd77;

    // 0x142907115: test edi, 0x7fff
    *(bytes<0>*)<sym> = 0x4d77;

    // 0x1429071b0: cmp eax, edi
    *(bytes<0>*)<sym> = 0x251c;

    // 0x142907202: cmp si, r11w
    *(bytes<0>*)<sym> = 0xc3f;

    // 0x14290720a: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v17621;

    // 0x14290721d: mov dword ptr [rbp - 0x40], r8d
    *(uint32_t*)0x7fff001fedf0 = 0x72ee;

    // 0x142907232: mov dword ptr [rbp - 0x38], r12d
    *(uint32_t*)0x7fff001fedf8 = 0x53c1;

    // 0x142907238: cmp r12w, r11w
    *(bytes<0>*)<sym> = 0x4000;

    // 0x14290724d: cmp ax, r15w
    *(bytes<0>*)<sym> = 0x19e0;

    // 0x142907262: test r9d, 0x7fff
    *(bytes<0>*)<sym> = 0x72ed;

    // 0x142907274: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xfffff2ed;

    // 0x1429072bc: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v17880;

    // 0x1429072d5: mov dword ptr [rbp - 0x30], esi
    *(uint32_t*)0x7fff001fee00 = 0x5528;

    // 0x1429072df: cmp dword ptr [rbp - 0x40], 0x2915
    *(bytes<0>*)<sym> = 0x49d9;

    // 0x1429072f5: cmp r11w, r9w
    *(bytes<0>*)<sym> = 0xb627;

    // 0x1429072fe: cmp si, r9w
    *(bytes<0>*)<sym> = 0xee5f;

    // 0x142907306: test edx, 0x7fff
    *(bytes<0>*)<sym> = 0x6e5f;

    // 0x142907359: mov dword ptr [rbp - 0x28], r8d
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x14290739f: cmp bx, r10w
    *(bytes<0>*)<sym> = 0x4ab6;

    // 0x1429073ac: cmp di, r10w
    *(bytes<0>*)<sym> = 0x5d80;

    // 0x1429073ce: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v18331;

    // 0x1429073f5: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x277aa51;

    // 0x142907402: cmp r12w, r9w
    *(bytes<0>*)<sym> = 0x1000;

    // 0x142907430: cmp di, si
    *(bytes<0>*)<sym> = 0x2ea0;

    // 0x14290743a: cmp r8w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x142907456: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290745d: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x13;

    // 0x142907480: cmp cx, word ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x1;

    // 0x142907488: cmp di, cx
    *(bytes<0>*)<sym> = 0xffff;

    // 0x142907511: test r10d, 0x7fff
    *(bytes<0>*)<sym> = 0x251a;

    // 0x142907528: cmp r13w, di
    *(bytes<0>*)<sym> = 0xdae6;

    // 0x142907533: cmp bx, di
    *(bytes<0>*)<sym> = 0xf5ef;

    // 0x14290753e: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x75ef;

    // 0x1429075ab: cmp r8d, eax
    *(bytes<0>*)<sym> = 0xe07;

    // 0x1429075e8: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v19129;

    // 0x1429075fb: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x1;

    // 0x14290760e: cmp r10b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142907625: test edi, 0x7fff
    *(bytes<0>*)<sym> = 0x51a5;

    // 0x142907632: cmp eax, r8d
    *(bytes<0>*)<sym> = 0xffffd1a5;

    // 0x14290763c: cmp r9b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142907646: cmp r9b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290767d: cmp sil, 5
    *(bytes<0>*)<sym> = 0xfe;

    // 0x1429076e4: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v19540;

    // 0x1429076eb: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1;
    *(uint8_t*)0x7fff001fed39 = 0xa9;
    *(uint64_t*)0x7fff001fed38 = v19118;

    // 0x1429076fb: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0xd4;
    *(uint8_t*)0x7fff001fed31 = 0xf1;
    *(uint64_t*)0x7fff001fed30 = v19573;

    // 0x14290770e: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v19616;

    // 0x14290772a: mov dword ptr [rbp - 0xa8], r14d
    *(uint8_t*)0x7fff001fed8b = 0xa8;
    *(uint8_t*)0x7fff001fed8a = 0xd2;
    *(uint8_t*)0x7fff001fed89 = 0xac;
    *(uint32_t*)0x7fff001fed88 = 0xa8d2ac22;

    // 0x14290775c: cmp cx, 1
    *(bytes<0>*)<sym> = 0x71d4;

    // 0x14290776f: cmp cx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290779b: cmp dx, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142907827: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v19974;

    // 0x142907837: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v19991;

    // 0x142907855: cmp si, dx
    *(bytes<0>*)<sym> = 0x1;

    // 0x142907877: cmp dx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x142907891: cmp ax, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429078a4: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x22;
    *(uint8_t*)0x7fff001fedb2 = 0xac;
    *(uint8_t*)0x7fff001fedb1 = 0xf1;
    *(uint64_t*)0x7fff001fedb0 = v20193;

    // 0x142907909: cmp rcx, rsi
    *(bytes<0>*)<sym> = v20291;

    // 0x142907910: cmp r9d, 1
    *(bytes<0>*)<sym> = 0x22acf1d5;

    // 0x142907a37: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v20688;

    // 0x142907b24: mov qword ptr [rbp - 0x1c8], r15
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v20940;

    // 0x142907b2f: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v20955;

    // 0x142907b52: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t376;
    *(uint8_t*)0x7fff001fee26 = t377;
    *(uint8_t*)0x7fff001fee25 = t378;
    *(uint8_t*)0x7fff001fee24 = t379;
    *(uint8_t*)0x7fff001fee23 = t380;
    *(uint8_t*)0x7fff001fee22 = t381;
    *(uint8_t*)0x7fff001fee21 = t382;
    *(uint64_t*)0x7fff001fee20 = v20982;

    // 0x142907b98: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb3559b8415c1aa53;

    // 0x142907bb4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v21089;

    // 0x142907bea: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x59;
    *(uint8_t*)0x7fff001fed7e = 0x4d;
    *(uint8_t*)0x7fff001fed7d = 0xe7;
    *(uint8_t*)0x7fff001fed7c = 0x72;
    *(uint8_t*)0x7fff001fed7b = 0x83;
    *(uint8_t*)0x7fff001fed7a = 0x4e;
    *(uint8_t*)0x7fff001fed79 = 0x3c;
    *(uint64_t*)0x7fff001fed78 = v21160;

    // 0x142907c79: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v21310;

    // 0x142907c8e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v21329;

    // 0x142907cb9: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x92;
    *(uint8_t*)0x7fff001fec76 = 0x4c;
    *(uint8_t*)0x7fff001fec75 = 0x2e;
    *(uint8_t*)0x7fff001fec74 = 0xb4;
    *(uint8_t*)0x7fff001fec73 = 0x2d;
    *(uint8_t*)0x7fff001fec72 = 0xe;
    *(uint8_t*)0x7fff001fec71 = 0x77;
    *(uint64_t*)0x7fff001fec70 = v21380;

    // 0x142907d09: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x1a;
    *(uint8_t*)0x7fff001fec86 = 0x35;
    *(uint8_t*)0x7fff001fec85 = 0x46;
    *(uint8_t*)0x7fff001fec84 = 0x3e;
    *(uint8_t*)0x7fff001fec83 = 0x6d;
    *(uint8_t*)0x7fff001fec82 = 0x1f;
    *(uint8_t*)0x7fff001fec81 = 0xd4;
    *(uint64_t*)0x7fff001fec80 = v21471;

    // 0x142907d15: mov dword ptr [rbp - 0x178], ecx
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x142907d61: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x6a;
    *(uint8_t*)0x7fff001fec8e = 0xd0;
    *(uint8_t*)0x7fff001fec8d = 0xe8;
    *(uint8_t*)0x7fff001fec8c = 0x25;
    *(uint8_t*)0x7fff001fec8b = 0xde;
    *(uint8_t*)0x7fff001fec8a = 0x8a;
    *(uint8_t*)0x7fff001fec89 = 0xd8;
    *(uint64_t*)0x7fff001fec88 = v21583;

    // 0x142907d6e: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x142907d97: mov dword ptr [rcx + r13], r12d
    *(uint8_t*)0x7fff001fec13 = 0x90;
    *(uint8_t*)0x7fff001fec12 = 0x66;
    *(uint8_t*)0x7fff001fec11 = 0xf4;
    *(uint32_t*)0x7fff001fec10 = 0x9066f4fb;

    // 0x142907da5: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0xae;
    *(uint8_t*)0x7fff001fed6e = 0x75;
    *(uint8_t*)0x7fff001fed6d = 0xb7;
    *(uint8_t*)0x7fff001fed6c = 0x7d;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0x7;
    *(uint8_t*)0x7fff001fed69 = 0xdf;
    *(uint64_t*)0x7fff001fed68 = v21670;

    // 0x142907db3: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v21369;

    // 0x142907e2f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v21827;

    // 0x142907e63: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v21884;

    // 0x142907e78: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x94fe9d159e5c5b8f;

    // 0x142907ebe: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe96438aba1030d3;

    // 0x142907ec7: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x142907f11: cmp r8, rax
    *(bytes<0>*)<sym> = 0x120e21444b548f79;

    // 0x142907f1a: mov dword ptr [rbp - 0x88], ecx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x142907fb6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v22306;

    // 0x142907fca: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t383;
    *(uint8_t*)0x7fff001fee26 = t384;
    *(uint8_t*)0x7fff001fee25 = t385;
    *(uint8_t*)0x7fff001fee24 = t386;
    *(uint8_t*)0x7fff001fee23 = t387;
    *(uint8_t*)0x7fff001fee22 = t388;
    *(uint8_t*)0x7fff001fee21 = t389;
    *(uint64_t*)0x7fff001fee20 = v22335;

    // 0x142907fe7: mov ecx, dword ptr [rbp - 0x1e0]
    *(bytes<0>*)<sym> = t304;

    // 0x142908004: movzx ecx, cl
    *(bytes<0>*)<sym> = t390;
    *(bytes<0>*)<sym> = t391;

    // 0x142908007: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t392;
    *(uint8_t*)0x7fff001fec96 = t393;
    *(uint8_t*)0x7fff001fec95 = t394;
    *(uint8_t*)0x7fff001fec94 = t395;
    *(uint8_t*)0x7fff001fec93 = t396;
    *(uint8_t*)0x7fff001fec92 = t397;
    *(uint8_t*)0x7fff001fec91 = t398;
    *(uint64_t*)0x7fff001fec90 = v22410;

    // 0x142908057: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v22491;

    // 0x1429080ea: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t399;
    *(uint8_t*)0x7fff001fed5e = t400;
    *(uint8_t*)0x7fff001fed5d = t401;
    *(uint8_t*)0x7fff001fed5c = t402;
    *(uint8_t*)0x7fff001fed5b = t330;
    *(uint8_t*)0x7fff001fed5a = t331;
    *(uint8_t*)0x7fff001fed59 = t332;
    *(uint64_t*)0x7fff001fed58 = v22689;

    // 0x1429080fd: test r10, r10
    *(bytes<0>*)<sym> = v22665;

    // 0x142908104: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429081b5: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = t403;
    *(uint8_t*)0x7fff001febd6 = t404;
    *(uint8_t*)0x7fff001febd5 = t405;
    *(uint8_t*)0x7fff001febd4 = t406;
    *(uint8_t*)0x7fff001febd3 = t407;
    *(uint8_t*)0x7fff001febd2 = t408;
    *(uint8_t*)0x7fff001febd1 = t409;
    *(uint64_t*)0x7fff001febd0 = v22972;

    // 0x14290829b: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = t410;
    *(uint8_t*)0x7fff001fecc6 = t411;
    *(uint8_t*)0x7fff001fecc5 = t412;
    *(uint8_t*)0x7fff001fecc4 = t413;
    *(uint8_t*)0x7fff001fecc3 = t414;
    *(uint8_t*)0x7fff001fecc2 = t415;
    *(uint8_t*)0x7fff001fecc1 = t416;
    *(uint64_t*)0x7fff001fecc0 = v23217;

    // 0x1429082c0: or r10d, r15d
    *(bytes<0>*)<sym> = t417;

    // 0x1429082c3: cmp rdi, rcx
    *(bytes<0>*)<sym> = t418;

    // 0x1429082c6: adc eax, r15d
    *(bytes<0>*)<sym> = t419;

    // 0x1429082cc: cmp rdi, rsi
    *(bytes<0>*)<sym> = v23247;

    // 0x1429082cf: sbb eax, r10d
    *(bytes<0>*)<sym> = t420;

    // 0x1429082f3: mov eax, dword ptr [rbp - 0x154]
    *(bytes<0>*)<sym> = t321;

    // 0x1429082fc: mov dword ptr [rbp - 0x154], eax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = t421;
    *(uint32_t*)0x7fff001fecdc = t422;

    // 0x142908308: mov esi, eax
    *(bytes<0>*)<sym> = t423;

    // 0x142908316: mov edi, ecx
    *(bytes<0>*)<sym> = t424;

    // 0x14290831b: cmp al, cl
    *(bytes<0>*)<sym> = t425;

    // 0x142908324: cmp cl, dil
    *(bytes<0>*)<sym> = t426;

    // 0x142908327: mov edx, eax
    *(bytes<0>*)<sym> = t427;

    // 0x14290832c: lea esi, [rdx*8]
    *(bytes<0>*)<sym> = t428;

    // 0x142908336: cmp dl, al
    *(bytes<0>*)<sym> = t429;

    // 0x142908356: movzx eax, sil
    *(bytes<0>*)<sym> = t430;
    *(bytes<0>*)<sym> = t431;

    // 0x142908429: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v22227;

    // 0x142908548: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x142908552: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142908559: cmp r11, r9
    *(bytes<0>*)<sym> = v24017;

    // 0x142908560: cmp r11, r15
    *(bytes<0>*)<sym> = v24017;

    // 0x142908580: mov qword ptr [rcx], r9
    *(uint8_t*)0x7fff001fee47 = t432;
    *(uint8_t*)0x7fff001fee46 = t433;
    *(uint8_t*)0x7fff001fee45 = t434;
    *(uint8_t*)0x7fff001fee44 = t435;
    *(uint8_t*)0x7fff001fee43 = t436;
    *(uint8_t*)0x7fff001fee42 = t437;
    *(uint8_t*)0x7fff001fee41 = t438;
    *(uint64_t*)0x7fff001fee40 = v24142;

    // 0x142908583: mov qword ptr [rcx + 8], r14
    *(uint8_t*)0x7fff001fee4f = t439;
    *(uint8_t*)0x7fff001fee4e = t440;
    *(uint8_t*)0x7fff001fee4d = t441;
    *(uint8_t*)0x7fff001fee4c = t442;
    *(uint8_t*)0x7fff001fee4b = t443;
    *(uint8_t*)0x7fff001fee4a = t444;
    *(uint8_t*)0x7fff001fee49 = t445;
    *(uint64_t*)0x7fff001fee48 = v22553;

    // 0x14290858e: mov qword ptr [rcx + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t446;
    *(uint8_t*)0x7fff001fee76 = t447;
    *(uint8_t*)0x7fff001fee75 = t448;
    *(uint8_t*)0x7fff001fee74 = t449;
    *(uint8_t*)0x7fff001fee73 = t450;
    *(uint8_t*)0x7fff001fee72 = t451;
    *(uint8_t*)0x7fff001fee71 = t452;
    *(uint64_t*)0x7fff001fee70 = v24166;

    // 0x142908599: mov qword ptr [rcx + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t453;
    *(uint8_t*)0x7fff001fee8e = t454;
    *(uint8_t*)0x7fff001fee8d = t455;
    *(uint8_t*)0x7fff001fee8c = t456;
    *(uint8_t*)0x7fff001fee8b = t457;
    *(uint8_t*)0x7fff001fee8a = t458;
    *(uint8_t*)0x7fff001fee89 = t459;
    *(uint64_t*)0x7fff001fee88 = v24179;

    // 0x14290859d: mov qword ptr [rcx + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t460;
    *(uint8_t*)0x7fff001fee96 = t461;
    *(uint8_t*)0x7fff001fee95 = t462;
    *(uint8_t*)0x7fff001fee94 = t463;
    *(uint8_t*)0x7fff001fee93 = t464;
    *(uint8_t*)0x7fff001fee92 = t465;
    *(uint8_t*)0x7fff001fee91 = t466;
    *(uint64_t*)0x7fff001fee90 = v23184;

    // 0x1429085a1: mov qword ptr [rcx + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t467;
    *(uint8_t*)0x7fff001fef2e = t468;
    *(uint8_t*)0x7fff001fef2d = t469;
    *(uint8_t*)0x7fff001fef2c = t470;
    *(uint8_t*)0x7fff001fef2b = t471;
    *(uint8_t*)0x7fff001fef2a = t472;
    *(uint8_t*)0x7fff001fef29 = t473;
    *(uint64_t*)0x7fff001fef28 = v23368;

    // 0x1429085a8: mov qword ptr [rcx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t474;
    *(uint8_t*)0x7fff001fef36 = t475;
    *(uint8_t*)0x7fff001fef35 = t476;
    *(uint8_t*)0x7fff001fef34 = t477;
    *(uint8_t*)0x7fff001fef33 = t478;
    *(uint8_t*)0x7fff001fef32 = t479;
    *(uint8_t*)0x7fff001fef31 = t480;
    *(uint64_t*)0x7fff001fef30 = v23817;

    // 0x1429085af: mov qword ptr [rcx + 0x108], rsi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v23929;

    // 0x1429085bc: mov qword ptr [rcx + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t481;
    *(uint8_t*)0x7fff001fef66 = t482;
    *(uint8_t*)0x7fff001fef65 = t483;
    *(uint8_t*)0x7fff001fef64 = t484;
    *(uint8_t*)0x7fff001fef63 = t485;
    *(uint8_t*)0x7fff001fef62 = t486;
    *(uint8_t*)0x7fff001fef61 = t487;
    *(uint64_t*)0x7fff001fef60 = v24005;
```
