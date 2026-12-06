# Devirtualized pseudocode — chain driver_1403b8006

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b8006` |
| seed | `0x68d786b4b7dce5da` |
| insns_emulated | `3359` |
| expected_insns | `1216` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x11a4e30ae0391933` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1142 |
| raw mem_writes | 5513 |
| stmts after lifting | 2577 |
| constant-only writes before fold | 1328 |
| constant-only writes after fold  | 1328 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 724 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.78 |

## Final register state (meta.final_regs)

```
   rax = 0x11a4e30ae03908f1
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x11a4e30ae0391935
```

## CSE common sub-expressions

```
    t1 = (v3190 * v3087)
    t2 = (v3207 >> 0x25)
    t3 = zext<?>(v3216)
    t4 = (v3236 & v3227)
    t5 = concat(0x0, (((~(v3260) & ~(v3264)) == 1) ? 0x1 : 0x0))
    t6 = zext<?>(v3292)
    t7 = zext<?>(v3308)
    t8 = zext<?>(v3316)
    t9 = (v3333 * v3087)
   t10 = (v3335 >> 0x3f)
   t11 = zext<?>(v3346)
   t12 = concat(extract<63:8>(v3347), extract<7:0>(v3339))
   t13 = concat(0x0, extract<7:0>(v3316))
   t14 = (v3293 << 0x25)
   t15 = (v3365 | v3251)
   t16 = (v3381 ^ v3379)
   t17 = (v3383 * v3379)
   t18 = (v3394 >> 0x3c)
   t19 = (v3403 >> 0x20)
   t20 = (v3405 >> (zext<64>(extract<7:0>(v3396)) & 0x3f))
   t21 = concat(0x0, (extract<7:0>(v3316) & extract<7:0>(v3339)))
   t22 = concat(0x0, ((extract<7:0>(v3316) & extract<7:0>(v3339)) ^ extract<7:0>(v3316)))
   t23 = (v3412 ^ v3390)
   t24 = (v3433 * v3379)
   t25 = (v3446 ^ v3444)
   t26 = (v3448 * v3444)
   t27 = (v3459 >> 0x3c)
   t28 = (v3468 >> 0x20)
   t29 = (v3470 >> (zext<64>(extract<7:0>(v3461)) & 0x3f))
   t30 = (v3477 ^ v3455)
   t31 = (v3484 * v3444)
   t32 = (v3491 ^ v3440)
   t33 = (v3504 ^ v3502)
   t34 = (v3506 * v3502)
   t35 = (v3517 >> 0x3c)
   t36 = (v3526 >> 0x20)
   t37 = (v3528 >> (zext<64>(extract<7:0>(v3519)) & 0x3f))
   t38 = (v3542 ^ v3495)
   t39 = (v3535 ^ v3513)
   t40 = (v3551 * v3502)
   t41 = (v3558 ^ v3440)
   t42 = (v3372 ^ v3569)
   t43 = (v3571 * v3569)
   t44 = (v3582 >> 0x3c)
   t45 = (v3591 >> 0x20)
   t46 = (v3593 >> (zext<64>(extract<7:0>(v3584)) & 0x3f))
   t47 = (v3607 ^ v3562)
   t48 = (v3609 | v3544)
   t49 = (v3600 ^ v3578)
   t50 = (v3623 * v3569)
   t51 = (v3630 ^ v3440)
   t52 = (v3641 ^ v3634)
   t53 = (v3643 | v3616)
   t54 = concat(extract<63:8>(v3616), ((v3655 == 0) ? 0x1 : 0x0))
   t55 = (v3668 - v3089)
   t56 = (v3678 - v3661)
   t57 = (v3688 + v3680)
   t58 = concat(0x0, ~(((extract<7:0>(v3316) & extract<7:0>(v3339)) ^ extract<7:0>(v3316))))
   t59 = concat(extract<63:8>(v3616), (((v3655 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3316) & extract<7:0>(v3339)) ^ extract<7:0>(v3316)))))
   t60 = concat(0x0, (((v3655 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3316) & extract<7:0>(v3339)) ^ extract<7:0>(v3316)))))
   t61 = concat(0x0, ((((v3655 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3316) & extract<7:0>(v3339)) ^ extract<7:0>(v3316)))) & extract<7:0>(v3339)))
   t62 = concat(0x0, (((((v3655 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3316) & extract<7:0>(v3339)) ^ extract<7:0>(v3316)))) & extract<7:0>(v3339)) ^ (((v3655 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3316) & extract<7:0>(v3339)) ^ extract<7:0>(v3316))))))
   t63 = zext<?>(v3729)
   t64 = (v3730 * v3132)
   t65 = (v3743 + v3151)
   t66 = (v3786 & v3794)
   t67 = zext<?>(v3818)
   t68 = zext<?>(v3829)
   t69 = zext<?>(v3837)
   t70 = concat(0x0, extract<7:0>(v3837))
   t71 = concat(0x0, (extract<7:0>(v3837) & extract<7:0>(v3877)))
   t72 = concat(0x0, ((extract<7:0>(v3837) & extract<7:0>(v3877)) ^ extract<7:0>(v3837)))
   t73 = (v3819 << 0x25)
   t74 = (v3907 | v3803)
   t75 = (v3923 ^ v3921)
   t76 = (v3925 * v3921)
   t77 = (v3936 >> 0x3c)
   t78 = (v3945 >> 0x20)
   t79 = (v3947 >> (zext<64>(extract<7:0>(v3938)) & 0x3f))
   t80 = (v3954 ^ v3932)
   t81 = (v3970 ^ v3968)
   t82 = (v3972 * v3968)
   t83 = (v3983 >> 0x3c)
   t84 = (v3992 >> 0x20)
   t85 = (v3994 >> (zext<64>(extract<7:0>(v3985)) & 0x3f))
   t86 = (v3961 * v3921)
   t87 = (v4001 ^ v3979)
   t88 = (v4012 * v3968)
   t89 = (v4019 ^ v4008)
   t90 = (v4032 ^ v4030)
   t91 = (v4034 * v4030)
   t92 = (v4045 >> 0x3c)
   t93 = (v4054 >> 0x20)
   t94 = (v4056 >> (zext<64>(extract<7:0>(v4047)) & 0x3f))
   t95 = (v4070 ^ v4023)
   t96 = (v4063 ^ v4041)
   t97 = (v4079 * v4030)
   t98 = (v4086 ^ v4008)
   t99 = (v4097 ^ v4090)
  t100 = (v4099 | v4072)
  t101 = (v3914 ^ v4113)
  t102 = (v4115 * v4113)
  t103 = (v4126 >> 0x3c)
  t104 = (v4135 >> 0x20)
  t105 = (v4137 >> (zext<64>(extract<7:0>(v4128)) & 0x3f))
  t106 = (v4144 ^ v4122)
  t107 = (v4151 * v4113)
  t108 = (v4158 ^ v4008)
  t109 = (v4169 ^ v4162)
  t110 = (v4171 | v4106)
  t111 = concat(0x0, ~(((extract<7:0>(v3837) & extract<7:0>(v3877)) ^ extract<7:0>(v3837))))
  t112 = concat(extract<63:8>(v4008), ((v4183 == 0) ? 0x1 : 0x0))
  t113 = concat(extract<63:8>(v4008), (((v4183 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3837) & extract<7:0>(v3877)) ^ extract<7:0>(v3837)))))
  t114 = concat(0x0, (((v4183 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3837) & extract<7:0>(v3877)) ^ extract<7:0>(v3837)))))
  t115 = concat(0x0, ((((v4183 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3837) & extract<7:0>(v3877)) ^ extract<7:0>(v3837)))) & extract<7:0>(v3877)))
  t116 = (v4212 + v4214)
  t117 = (v4226 - v4228)
  t118 = (v3661 + v4230)
  t119 = (v4246 + v4238)
  t120 = concat(0x0, (((((v4183 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3837) & extract<7:0>(v3877)) ^ extract<7:0>(v3837)))) & extract<7:0>(v3877)) ^ (((v4183 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3837) & extract<7:0>(v3877)) ^ extract<7:0>(v3837))))))
  t121 = concat(0x0, ~((((((v4183 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3837) & extract<7:0>(v3877)) ^ extract<7:0>(v3837)))) & extract<7:0>(v3877)) ^ (((v4183 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3837) & extract<7:0>(v3877)) ^ extract<7:0>(v3837)))))))
  t122 = zext<?>(v4277)
  t123 = zext<?>(v4280)
  t124 = (v4281 | v3730)
  t125 = (v3690 * v4299)
  t126 = (v4248 + v4306)
  t127 = (v4329 * v4299)
  t128 = (v4331 + v3151)
  t129 = (v4365 - v4358)
  t130 = (v4375 + v4367)
  t131 = (v4358 + v4230)
  t132 = (v4393 + v4385)
  t133 = (v4377 * v4299)
  t134 = (v4395 + v4403)
  t135 = (v4435 - v4428)
  t136 = (v4445 + v4437)
  t137 = (v4428 + v4230)
  t138 = (v4463 + v4455)
  t139 = (v4447 * v4299)
  t140 = (v4465 + v4473)
  t141 = (v4224 + v4487)
  t142 = (v4524 - v4515)
  t143 = (v4534 + v4526)
  t144 = (v4515 + v4230)
  t145 = (v4552 + v4544)
  t146 = (v4536 * v4299)
  t147 = (v4554 + v4562)
  t148 = (v4618 * v4299)
  t149 = (v4646 + v4654)
  t150 = (v4687 * v4299)
  t151 = (v4705 + v4713)
  t152 = (v3670 - v4727)
  t153 = (v4742 + v4734)
  t154 = (v4727 + v4230)
  t155 = (v4760 + v4752)
  t156 = (v4744 * v4299)
  t157 = (v4762 + v4770)
  t158 = (v4821 * v4299)
  t159 = (v4854 + v4829)
  t160 = (v5335 ^ v5331)
  t161 = (v5337 * v5331)
  t162 = (v5348 >> 0x3c)
  t163 = (v5357 >> 0x20)
  t164 = (v5359 >> (zext<64>(extract<7:0>(v5350)) & 0x3f))
  t165 = (v5375 ^ v5373)
  t166 = (v5377 * v5373)
  t167 = (v5388 >> 0x3c)
  t168 = (v5397 >> 0x20)
  t169 = (v5399 >> (zext<64>(extract<7:0>(v5390)) & 0x3f))
  t170 = (v5366 ^ v5344)
  t171 = (v5413 * v5331)
  t172 = (v5406 ^ v5384)
  t173 = (v5424 * v5373)
  t174 = (v5437 ^ v5435)
  t175 = (v5439 * v5435)
  t176 = (v5450 >> 0x3c)
  t177 = (v5459 >> 0x20)
  t178 = (v5461 >> (zext<64>(extract<7:0>(v5452)) & 0x3f))
  t179 = (v5468 ^ v5446)
  t180 = (v5475 * v5435)
  t181 = (v5431 ^ v5420)
  t182 = (v5527 + v5509)
  t183 = (v5482 ^ v5420)
  t184 = (v5544 ^ v5537)
  t185 = concat(0x0, ((v5558 == 0) ? 0x1 : 0x0))
  t186 = (v5575 ^ v5573)
  t187 = (v5577 * v5573)
  t188 = (v5588 >> 0x3c)
  t189 = (v5597 >> 0x20)
  t190 = (v5599 >> (zext<64>(extract<7:0>(v5590)) & 0x3f))
  t191 = (v5606 ^ v5584)
  t192 = (v5632 * v5573)
  t193 = (v5639 ^ v5420)
  t194 = (v5650 ^ v5643)
  t195 = concat(0x0, ((v5664 == 0) ? 0x1 : 0x0))
  t196 = (v5659 | v5553)
  t197 = concat(0x0, ((v5691 == 1) ? 0x1 : 0x0))
  t198 = (v5697 ^ v5695)
  t199 = (v5699 * v5695)
  t200 = (v5710 >> 0x3c)
  t201 = (v5719 >> 0x20)
  t202 = (v5721 >> (zext<64>(extract<7:0>(v5712)) & 0x3f))
  t203 = (v5728 ^ v5706)
  t204 = (v5735 * v5695)
  t205 = (v5742 ^ v5420)
  t206 = concat(0x0, ((v5768 == 0) ? 0x1 : 0x0))
  t207 = concat(0x0, ((v5768 == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v5787)
  t209 = (v5529 * v5795)
  t210 = (v6025 - v6001)
  t211 = (v6267 - v6259)
  t212 = (v6277 + v6269)
  t213 = zext<?>(v6476)
  t214 = -(v6498)
  t215 = (v6508 - v6485)
  t216 = concat(v6108, v6109, v6110, v6111, v6121, v6122, v6123, v6124)
  t217 = (v6779 - v6485)
  t218 = (v6797 + v6789)
  t219 = concat(extract<63:8>(v6811), 0x0)
  t220 = (v6835 + v6843)
  t221 = (v6259 + v2983)
  t222 = (v6939 - v6937)
  t223 = (v6949 * v6941)
  t224 = (v6937 + v6951)
  t225 = -(v6955)
  t226 = (v6989 >> 0x3e)
  t227 = (v6991 - v6955)
  t228 = (v7045 - v7037)
  t229 = (v7149 + v6929)
  t230 = (v7151 + 0x57ed6)
  t231 = (v7204 - v7202)
  t232 = (v7218 * v7202)
  t233 = (v7806 | v5666)
  t234 = (v7813 | v5770)
  t235 = (v7852 * v7850)
  t236 = (v7858 + v7854)
  t237 = (v7860 * v3022)
  t238 = (v7885 >> 0x25)
  t239 = zext<?>(v7896)
  t240 = zext<?>(v7899)
  t241 = (0xffffffffffffffff + v7883)
  t242 = (v7907 & v7300)
  t243 = concat(0x0, ((v7931 == 0) ? 0x1 : 0x0))
  t244 = zext<?>(v7935)
  t245 = (v7944 & v7300)
  t246 = zext<?>(v7961)
  t247 = zext<?>(v7970)
  t248 = (v7971 << 0x25)
  t249 = (v7979 | v7946)
  t250 = (v7995 | v4281)
  t251 = (v8020 - v7986)
  t252 = (v8022 * v8002)
  t253 = (v8030 + v7986)
  t254 = (v8063 * v8071)
  t255 = (v8073 + v8061)
  t256 = (v8146 - v8077)
  t257 = -(v8077)
  t258 = (v8152 - v8077)
  t259 = (v8219 + v8211)
  t260 = (v8398 * v8071)
  t261 = (v8404 + v8400)
  t262 = (v8431 + v8439)
  t263 = (v8457 * v8451)
  t264 = (v8487 + v8479)
  t265 = (v8544 * v8514)
  t266 = (v8605 - v8607)
  t267 = (v8609 * v8002)
  t268 = (v8617 + v8607)
  t269 = (v8652 + v5509)
  t270 = (v8872 * v5788)
  t271 = (v8878 + v8886)
  t272 = (v8902 + v8894)
  t273 = (v8916 + v8886)
  t274 = (v8874 + v3048)
  t275 = (v8992 + v8984)
  t276 = (v8994 + v7159)
  t277 = extract<63:56>(v2048)
  t278 = extract<55:48>(v2048)
  t279 = extract<47:40>(v2048)
  t280 = extract<39:32>(v2048)
  t281 = extract<31:24>(v2048)
  t282 = extract<23:16>(v2048)
  t283 = extract<15:8>(v2048)
  t284 = extract<63:56>(v2050)
  t285 = extract<55:48>(v2050)
  t286 = extract<47:40>(v2050)
  t287 = extract<39:32>(v2050)
  t288 = extract<31:24>(v2050)
  t289 = extract<23:16>(v2050)
  t290 = extract<15:8>(v2050)
  t291 = extract<63:56>(v2054)
  t292 = extract<55:48>(v2054)
  t293 = extract<47:40>(v2054)
  t294 = extract<39:32>(v2054)
  t295 = extract<31:24>(v2054)
  t296 = extract<23:16>(v2054)
  t297 = extract<15:8>(v2054)
  t298 = extract<63:56>(v2058)
  t299 = extract<55:48>(v2058)
  t300 = extract<47:40>(v2058)
  t301 = extract<39:32>(v2058)
  t302 = extract<31:24>(v2058)
  t303 = extract<23:16>(v2058)
  t304 = extract<15:8>(v2058)
  t305 = extract<63:56>(v2056)
  t306 = extract<55:48>(v2056)
  t307 = extract<47:40>(v2056)
  t308 = extract<39:32>(v2056)
  t309 = extract<31:24>(v2056)
  t310 = extract<23:16>(v2056)
  t311 = extract<15:8>(v2056)
  t312 = extract<63:56>(v2051)
  t313 = extract<55:48>(v2051)
  t314 = extract<47:40>(v2051)
  t315 = extract<39:32>(v2051)
  t316 = extract<31:24>(v2051)
  t317 = extract<23:16>(v2051)
  t318 = extract<15:8>(v2051)
  t319 = extract<63:56>(v2053)
  t320 = extract<55:48>(v2053)
  t321 = extract<47:40>(v2053)
  t322 = extract<39:32>(v2053)
  t323 = extract<31:24>(v2053)
  t324 = extract<23:16>(v2053)
  t325 = extract<15:8>(v2053)
  t326 = extract<63:56>(v2055)
  t327 = extract<55:48>(v2055)
  t328 = extract<47:40>(v2055)
  t329 = extract<39:32>(v2055)
  t330 = extract<31:24>(v2055)
  t331 = extract<23:16>(v2055)
  t332 = extract<15:8>(v2055)
  t333 = extract<63:56>(v2057)
  t334 = extract<55:48>(v2057)
  t335 = extract<47:40>(v2057)
  t336 = extract<39:32>(v2057)
  t337 = extract<31:24>(v2057)
  t338 = extract<23:16>(v2057)
  t339 = extract<15:8>(v2057)
  t340 = extract<63:56>(v2403)
  t341 = extract<55:48>(v2403)
  t342 = extract<47:40>(v2403)
  t343 = extract<39:32>(v2403)
  t344 = extract<31:24>(v2403)
  t345 = extract<23:16>(v2403)
  t346 = extract<15:8>(v2403)
  t347 = extract<63:56>(v2059)
  t348 = extract<55:48>(v2059)
  t349 = extract<47:40>(v2059)
  t350 = extract<39:32>(v2059)
  t351 = extract<31:24>(v2059)
  t352 = extract<23:16>(v2059)
  t353 = extract<15:8>(v2059)
  t354 = extract<63:56>(v2049)
  t355 = extract<55:48>(v2049)
  t356 = extract<47:40>(v2049)
  t357 = extract<39:32>(v2049)
  t358 = extract<31:24>(v2049)
  t359 = extract<23:16>(v2049)
  t360 = extract<15:8>(v2049)
  t361 = extract<63:56>(v2996)
  t362 = extract<55:48>(v2996)
  t363 = extract<47:40>(v2996)
  t364 = extract<39:32>(v2996)
  t365 = extract<31:24>(v2996)
  t366 = extract<23:16>(v2996)
  t367 = extract<15:8>(v2996)
  t368 = extract<63:56>(v3009)
  t369 = extract<55:48>(v3009)
  t370 = extract<47:40>(v3009)
  t371 = extract<39:32>(v3009)
  t372 = extract<31:24>(v3009)
  t373 = extract<23:16>(v3009)
  t374 = extract<15:8>(v3009)
  t375 = extract<63:56>(v3022)
  t376 = extract<55:48>(v3022)
  t377 = extract<47:40>(v3022)
  t378 = extract<39:32>(v3022)
  t379 = extract<31:24>(v3022)
  t380 = extract<23:16>(v3022)
  t381 = extract<15:8>(v3022)
  t382 = extract<63:56>(v3061)
  t383 = extract<55:48>(v3061)
  t384 = extract<47:40>(v3061)
  t385 = extract<39:32>(v3061)
  t386 = extract<31:24>(v3061)
  t387 = extract<23:16>(v3061)
  t388 = extract<15:8>(v3061)
  t389 = extract<63:56>(v3089)
  t390 = extract<55:48>(v3089)
  t391 = extract<47:40>(v3089)
  t392 = extract<39:32>(v3089)
  t393 = extract<31:24>(v3089)
  t394 = extract<23:16>(v3089)
  t395 = extract<15:8>(v3089)
  t396 = extract<63:56>(v3102)
  t397 = extract<55:48>(v3102)
  t398 = extract<47:40>(v3102)
  t399 = extract<39:32>(v3102)
  t400 = extract<31:24>(v3102)
  t401 = extract<23:16>(v3102)
  t402 = extract<15:8>(v3102)
  t403 = extract<63:56>(v3115)
  t404 = extract<55:48>(v3115)
  t405 = extract<47:40>(v3115)
  t406 = extract<39:32>(v3115)
  t407 = extract<31:24>(v3115)
  t408 = extract<23:16>(v3115)
  t409 = extract<15:8>(v3115)
  t410 = extract<63:56>(v3087)
  t411 = extract<55:48>(v3087)
  t412 = extract<47:40>(v3087)
  t413 = extract<39:32>(v3087)
  t414 = extract<31:24>(v3087)
  t415 = extract<23:16>(v3087)
  t416 = extract<15:8>(v3087)
  t417 = extract<31:0>(v3209)
  t418 = -(v3251)
  t419 = extract<63:56>(v3251)
  t420 = extract<55:48>(v3251)
  t421 = extract<47:40>(v3251)
  t422 = extract<39:32>(v3251)
  t423 = extract<31:24>(v3251)
  t424 = extract<23:16>(v3251)
  t425 = extract<15:8>(v3251)
  t426 = extract<31:0>((v3217 + v3279))
  t427 = (v3292 >> 0x1a)
  t428 = (v3308 & 0x1)
  t429 = extract<31:0>(v3339)
  t430 = (((((v3655 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3316) & extract<7:0>(v3339)) ^ extract<7:0>(v3316)))) & extract<7:0>(v3339)) ^ (((v3655 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3316) & extract<7:0>(v3339)) ^ extract<7:0>(v3316)))))
  t431 = zext<?>(v3728)
  t432 = extract<63:56>(v3730)
  t433 = extract<55:48>(v3730)
  t434 = extract<47:40>(v3730)
  t435 = extract<39:32>(v3730)
  t436 = extract<31:24>(v3729)
  t437 = extract<23:16>(v3729)
  t438 = extract<15:8>(v3729)
  t439 = (v3216 + concat(v3286, v3287, v3288, v3289))
  t440 = (v3818 >> 0x1a)
  t441 = (v3829 & 0x1)
  t442 = ~((((((v4183 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3837) & extract<7:0>(v3877)) ^ extract<7:0>(v3837)))) & extract<7:0>(v3877)) ^ (((v4183 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3837) & extract<7:0>(v3877)) ^ extract<7:0>(v3837))))))
  t443 = zext<?>(v4276)
  t444 = (v4277 & 0x1)
  t445 = extract<63:56>(v4281)
  t446 = extract<55:48>(v4281)
  t447 = extract<47:40>(v4281)
  t448 = extract<39:32>(v4281)
  t449 = extract<31:24>(v4280)
  t450 = extract<23:16>(v4280)
  t451 = extract<15:8>(v4280)
  t452 = extract<63:56>(v4310)
  t453 = extract<55:48>(v4310)
  t454 = extract<47:40>(v4310)
  t455 = extract<39:32>(v4310)
  t456 = extract<31:24>(v4310)
  t457 = extract<23:16>(v4310)
  t458 = extract<15:8>(v4310)
  t459 = extract<63:56>(v4335)
  t460 = extract<55:48>(v4335)
  t461 = extract<47:40>(v4335)
  t462 = extract<39:32>(v4335)
  t463 = extract<31:24>(v4335)
  t464 = extract<23:16>(v4335)
  t465 = extract<15:8>(v4335)
  t466 = extract<63:56>(v4407)
  t467 = extract<55:48>(v4407)
  t468 = extract<47:40>(v4407)
  t469 = extract<39:32>(v4407)
  t470 = extract<31:24>(v4407)
  t471 = extract<23:16>(v4407)
  t472 = extract<15:8>(v4407)
  t473 = extract<63:56>(v4494)
  t474 = extract<55:48>(v4494)
  t475 = extract<47:40>(v4494)
  t476 = extract<39:32>(v4494)
  t477 = extract<31:24>(v4494)
  t478 = extract<23:16>(v4494)
  t479 = extract<15:8>(v4494)
  t480 = extract<63:56>(v4566)
  t481 = extract<55:48>(v4566)
  t482 = extract<47:40>(v4566)
  t483 = extract<39:32>(v4566)
  t484 = extract<31:24>(v4566)
  t485 = extract<23:16>(v4566)
  t486 = extract<15:8>(v4566)
  t487 = extract<63:56>(v5509)
  t488 = extract<55:48>(v5509)
  t489 = extract<47:40>(v5509)
  t490 = extract<39:32>(v5509)
  t491 = extract<31:24>(v5509)
  t492 = extract<23:16>(v5509)
  t493 = extract<15:8>(v5509)
  t494 = (v5746 - v5753)
  t495 = (extract<31:0>(v5785) & extract<31:0>(v5693))
  t496 = extract<63:56>(v5788)
  t497 = extract<55:48>(v5788)
  t498 = extract<47:40>(v5788)
  t499 = extract<39:32>(v5788)
  t500 = extract<31:24>(v5787)
  t501 = extract<23:16>(v5787)
  t502 = extract<15:8>(v5787)
  t503 = extract<63:56>(v6103)
  t504 = extract<55:48>(v6103)
  t505 = extract<47:40>(v6103)
  t506 = extract<39:32>(v6103)
  t507 = extract<31:24>(v6103)
  t508 = extract<23:16>(v6103)
  t509 = extract<15:8>(v6103)
  t510 = zext<?>(v4271)
  t511 = extract<63:56>(v6485)
  t512 = extract<55:48>(v6485)
  t513 = extract<47:40>(v6485)
  t514 = extract<39:32>(v6485)
  t515 = extract<31:24>(v6485)
  t516 = extract<23:16>(v6485)
  t517 = extract<15:8>(v6485)
  t518 = extract<63:56>(v7159)
  t519 = extract<55:48>(v7159)
  t520 = extract<47:40>(v7159)
  t521 = extract<39:32>(v7159)
  t522 = extract<31:24>(v7159)
  t523 = extract<23:16>(v7159)
  t524 = extract<15:8>(v7159)
  t525 = extract<63:56>(v7141)
  t526 = extract<55:48>(v7141)
  t527 = extract<47:40>(v7141)
  t528 = extract<39:32>(v7141)
  t529 = extract<31:24>(v7141)
  t530 = extract<23:16>(v7141)
  t531 = extract<15:8>(v7141)
  t532 = extract<63:56>(v7288)
  t533 = extract<55:48>(v7288)
  t534 = extract<47:40>(v7288)
  t535 = extract<39:32>(v7288)
  t536 = extract<31:24>(v7288)
  t537 = extract<23:16>(v7288)
  t538 = extract<15:8>(v7288)
  t539 = extract<63:56>(v7868)
  t540 = extract<55:48>(v7868)
  t541 = extract<47:40>(v7868)
  t542 = extract<39:32>(v7868)
  t543 = extract<31:24>(v7868)
  t544 = extract<23:16>(v7868)
  t545 = extract<15:8>(v7868)
  t546 = extract<31:0>(v7887)
  t547 = (v7896 | 0x7ff)
  t548 = (v7911 - v7300)
  t549 = (extract<31:0>(v7933) + extract<31:0>(v7887))
  t550 = (v7911 - v7946)
  t551 = (v7935 - (v7899 + zext<?>(v7955)))
  t552 = (v7961 + 0x7ff)
  t553 = extract<63:56>(v8002)
  t554 = extract<55:48>(v8002)
  t555 = extract<47:40>(v8002)
  t556 = extract<39:32>(v8002)
  t557 = extract<31:24>(v8002)
  t558 = extract<23:16>(v8002)
  t559 = extract<15:8>(v8002)
  t560 = extract<63:56>(v8034)
  t561 = extract<55:48>(v8034)
  t562 = extract<47:40>(v8034)
  t563 = extract<39:32>(v8034)
  t564 = extract<31:24>(v8034)
  t565 = extract<23:16>(v8034)
  t566 = extract<15:8>(v8034)
  t567 = extract<63:56>(v8379)
  t568 = extract<55:48>(v8379)
  t569 = extract<47:40>(v8379)
  t570 = extract<39:32>(v8379)
  t571 = extract<31:24>(v8379)
  t572 = extract<23:16>(v8379)
  t573 = extract<15:8>(v8379)
  t574 = extract<63:56>(v8586)
  t575 = extract<55:48>(v8586)
  t576 = extract<47:40>(v8586)
  t577 = extract<39:32>(v8586)
  t578 = extract<31:24>(v8586)
  t579 = extract<23:16>(v8586)
  t580 = extract<15:8>(v8586)
  t581 = extract<63:56>(v8621)
  t582 = extract<55:48>(v8621)
  t583 = extract<47:40>(v8621)
  t584 = extract<39:32>(v8621)
  t585 = extract<31:24>(v8621)
  t586 = extract<23:16>(v8621)
  t587 = extract<15:8>(v8621)
  t588 = extract<63:56>(v8853)
  t589 = extract<55:48>(v8853)
  t590 = extract<47:40>(v8853)
  t591 = extract<39:32>(v8853)
  t592 = extract<31:24>(v8853)
  t593 = extract<23:16>(v8853)
  t594 = extract<15:8>(v8853)
  t595 = extract<7:0>(v9068)
  t596 = (0x2 * extract<7:0>(v9068))
  t597 = (0x3 * extract<7:0>(v9068))
  t598 = (0x4 * extract<7:0>(v9068))
  t599 = (0x5 * extract<7:0>(v9068))
  t600 = (0x6 * extract<7:0>(v9068))
  t601 = (0x7 * extract<7:0>(v9068))
  t602 = (0x8 * extract<7:0>(v9068))
  t603 = (0x9 * extract<7:0>(v9068))
  t604 = (0xa * extract<7:0>(v9068))
  t605 = (0xb * extract<7:0>(v9068))
  t606 = (0xc * extract<7:0>(v9068))
  t607 = (0xd * extract<7:0>(v9068))
  t608 = (0xe * extract<7:0>(v9068))
  t609 = (0xf * extract<7:0>(v9068))
  t610 = (0x10 * extract<7:0>(v9068))
  t611 = (0x11 * extract<7:0>(v9068))
  t612 = (0x12 * extract<7:0>(v9068))
  t613 = (0x13 * extract<7:0>(v9068))
  t614 = (0x14 * extract<7:0>(v9068))
  t615 = (0x15 * extract<7:0>(v9068))
  t616 = (0x16 * extract<7:0>(v9068))
  t617 = (0x17 * extract<7:0>(v9068))
  t618 = (0x18 * extract<7:0>(v9068))
  t619 = (0x19 * extract<7:0>(v9068))
  t620 = (0x1a * extract<7:0>(v9068))
  t621 = (0x1b * extract<7:0>(v9068))
  t622 = (0x1c * extract<7:0>(v9068))
  t623 = (0x1d * extract<7:0>(v9068))
  t624 = (0x1e * extract<7:0>(v9068))
  t625 = (0x1f * extract<7:0>(v9068))
  t626 = (0x20 * extract<7:0>(v9068))
  t627 = (0x21 * extract<7:0>(v9068))
  t628 = (0x22 * extract<7:0>(v9068))
  t629 = (0x23 * extract<7:0>(v9068))
  t630 = (0x24 * extract<7:0>(v9068))
  t631 = (0x25 * extract<7:0>(v9068))
  t632 = (0x26 * extract<7:0>(v9068))
  t633 = (0x27 * extract<7:0>(v9068))
  t634 = (0x28 * extract<7:0>(v9068))
  t635 = (0x29 * extract<7:0>(v9068))
  t636 = (0x2a * extract<7:0>(v9068))
  t637 = (0x2b * extract<7:0>(v9068))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14171f9b0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141108579: mov rbp, rsp
    rbp = v2770;

    // 0x14110858f: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1411085b8: mov rax, rsi
    rax = v2822;

    // 0x1411085fb: mov rcx, rsi
    rcx = v2822;

    // 0x141108608: mov rdi, rsi
    rdi = v2822;

    // 0x141108623: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14110862e: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14110863a: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141108646: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141108652: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14110865e: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14110866d: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14110867c: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14110868b: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141108693: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14110869f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1411086ab: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1411086d3: mov rax, rcx
    rax = v3128;

    // 0x1411086e8: imul r13, rdx
    r13 = t1;

    // 0x1411086f3: mov r8, r13
    r8 = v3192;

    // 0x1411086f6: shr r8, 0x25
    r8 = t2;

    // 0x1411086fa: add r8d, eax
    r8 = t3;

    // 0x1411086fd: mov rax, rcx
    rax = v3128;

    // 0x141108700: mov rsi, r9
    rsi = v2913;

    // 0x141108706: lea rdi, [rcx + r13]
    rdi = v3192;

    // 0x14110870a: mov r9, rcx
    r9 = v3128;

    // 0x141108711: and rdi, rsi
    rdi = t4;

    // 0x141108723: seta al
    rax = t5;

    // 0x14110872a: lea esi, [r8 + rax]
    rsi = t6;

    // 0x141108735: mov r12d, esi
    r12 = t6;

    // 0x141108738: shr r12d, 0x1a
    r12 = t7;

    // 0x14110873c: and r12d, 1
    r12 = t8;

    // 0x141108752: imul r10, rdx
    r10 = t9;

    // 0x141108756: shr r10, 0x3f
    r10 = t10;

    // 0x14110875a: mov r15d, r10d
    r15 = t11;

    // 0x14110875d: xor r15b, r9b
    r15 = t12;

    // 0x141108763: xor bl, r12b
    rbx = t13;

    // 0x141108766: shl rsi, 0x25
    rsi = t14;

    // 0x14110876a: or rsi, rdi
    rsi = t15;

    // 0x141108777: mov r11, rsi
    r11 = v3372;

    // 0x14110877a: xor r11, rax
    r11 = t16;

    // 0x14110877d: imul r11, rax
    r11 = t17;

    // 0x141108781: mov rcx, r11
    rcx = v3390;

    // 0x141108784: shr rcx, 0x3c
    rcx = t18;

    // 0x141108788: mov r14, r11
    r14 = v3390;

    // 0x14110878b: shr r14, 0x20
    r14 = t19;

    // 0x14110878f: shr r14, cl
    r14 = t20;

    // 0x141108792: and bl, r15b
    rbx = t21;

    // 0x141108795: xor bl, r12b
    rbx = t22;

    // 0x141108798: xor r14, r11
    r14 = t23;

    // 0x14110879b: imul r14, rax
    r14 = t24;

    // 0x1411087a9: mov r12, rsi
    r12 = v3372;

    // 0x1411087ac: xor r12, r11
    r12 = t25;

    // 0x1411087af: imul r12, r11
    r12 = t26;

    // 0x1411087b3: mov rcx, r12
    rcx = v3455;

    // 0x1411087b6: shr rcx, 0x3c
    rcx = t27;

    // 0x1411087ba: mov rax, r12
    rax = v3455;

    // 0x1411087bd: shr rax, 0x20
    rax = t28;

    // 0x1411087c1: shr rax, cl
    rax = t29;

    // 0x1411087c4: xor rax, r12
    rax = t30;

    // 0x1411087c7: imul rax, r11
    rax = t31;

    // 0x1411087cb: xor rax, r14
    rax = t32;

    // 0x1411087d8: mov rdx, rsi
    rdx = v3372;

    // 0x1411087db: xor rdx, r11
    rdx = t33;

    // 0x1411087de: imul rdx, r11
    rdx = t34;

    // 0x1411087e2: mov rcx, rdx
    rcx = v3513;

    // 0x1411087e5: shr rcx, 0x3c
    rcx = t35;

    // 0x1411087e9: mov r12, rdx
    r12 = v3513;

    // 0x1411087ec: shr r12, 0x20
    r12 = t36;

    // 0x1411087f0: shr r12, cl
    r12 = t37;

    // 0x1411087fd: xor rdi, rax
    rdi = t38;

    // 0x141108800: xor r12, rdx
    r12 = t39;

    // 0x141108803: imul r12, r11
    r12 = t40;

    // 0x141108807: xor r12, r14
    r12 = t41;

    // 0x141108814: xor rsi, rax
    rsi = t42;

    // 0x141108817: imul rsi, rax
    rsi = t43;

    // 0x14110881b: mov rcx, rsi
    rcx = v3578;

    // 0x14110881e: shr rcx, 0x3c
    rcx = t44;

    // 0x141108822: mov rdx, rsi
    rdx = v3578;

    // 0x141108825: shr rdx, 0x20
    rdx = t45;

    // 0x141108829: shr rdx, cl
    rdx = t46;

    // 0x141108836: xor rcx, r12
    rcx = t47;

    // 0x141108839: or rcx, rdi
    rcx = t48;

    // 0x14110883c: xor rdx, rsi
    rdx = t49;

    // 0x14110883f: imul rdx, rax
    rdx = t50;

    // 0x141108843: xor rdx, r14
    rdx = t51;

    // 0x141108850: xor rax, rdx
    rax = t52;

    // 0x141108853: or rax, rcx
    rax = t53;

    // 0x141108856: setne cl
    rcx = t54;

    // 0x14110886e: sub r14, qword ptr [rbp - 0x10]
    r14 = t55;

    // 0x141108872: mov rax, r14
    rax = v3670;

    // 0x141108875: sub rax, r12
    rax = t56;

    // 0x141108882: add r11, rax
    r11 = t57;

    // 0x141108885: not bl
    rbx = t58;

    // 0x141108887: and cl, bl
    rcx = t59;

    // 0x141108889: xor r9b, cl
    r9 = t60;

    // 0x14110888c: and r9b, r15b
    r9 = t61;

    // 0x14110888f: xor r9b, cl
    r9 = t62;

    // 0x141108892: movzx eax, r9b
    rax = t63;

    // 0x14110889a: imul rax, qword ptr [rbp - 8]
    rax = t64;

    // 0x14110889f: add rax, qword ptr [rbp - 0x18]
    rax = t65;

    // 0x1411088af: mov rax, qword ptr [rbp - 0x50]
    rax = v3128;

    // 0x1411088b3: add rax, rcx
    rax = v3761;

    // 0x1411088b6: mov rdx, rcx
    rdx = v3761;

    // 0x1411088bd: add r13, rax
    r13 = v3192;

    // 0x1411088cd: and r13, rcx
    r13 = t66;

    // 0x1411088d7: adc r8d, dword ptr [rbp - 0x20]
    r8 = t67;

    // 0x1411088db: mov ecx, r8d
    rcx = t67;

    // 0x1411088de: shr ecx, 0x1a
    rcx = t68;

    // 0x1411088e1: and ecx, 1
    rcx = t69;

    // 0x1411088e7: mov r15, qword ptr [rbp - 0x38]
    r15 = v3172;

    // 0x1411088f7: xor r10b, r15b
    r10 = v3339;

    // 0x1411088fd: xor al, cl
    rax = t70;

    // 0x1411088ff: and al, r10b
    rax = t71;

    // 0x141108902: xor al, cl
    rax = t72;

    // 0x141108904: shl r8, 0x25
    r8 = t73;

    // 0x141108908: or r8, r13
    r8 = t74;

    // 0x141108915: mov rdi, r8
    rdi = v3914;

    // 0x141108918: xor rdi, rsi
    rdi = t75;

    // 0x14110891b: imul rdi, rsi
    rdi = t76;

    // 0x14110891f: mov rcx, rdi
    rcx = v3932;

    // 0x141108922: shr rcx, 0x3c
    rcx = t77;

    // 0x141108926: mov rdx, rdi
    rdx = v3932;

    // 0x141108929: shr rdx, 0x20
    rdx = t78;

    // 0x14110892d: shr rdx, cl
    rdx = t79;

    // 0x141108930: xor rdx, rdi
    rdx = t80;

    // 0x14110893d: mov rbx, r8
    rbx = v3914;

    // 0x141108940: xor rbx, r9
    rbx = t81;

    // 0x141108943: imul rbx, r9
    rbx = t82;

    // 0x141108947: mov rcx, rbx
    rcx = v3979;

    // 0x14110894a: shr rcx, 0x3c
    rcx = t83;

    // 0x14110894e: mov rdi, rbx
    rdi = v3979;

    // 0x141108951: shr rdi, 0x20
    rdi = t84;

    // 0x141108955: shr rdi, cl
    rdi = t85;

    // 0x141108958: imul rdx, rsi
    rdx = t86;

    // 0x14110895c: xor rdi, rbx
    rdi = t87;

    // 0x14110895f: imul rdi, r9
    rdi = t88;

    // 0x141108963: xor rdi, rdx
    rdi = t89;

    // 0x141108970: mov r9, r8
    r9 = v3914;

    // 0x141108973: xor r9, rsi
    r9 = t90;

    // 0x141108976: imul r9, rsi
    r9 = t91;

    // 0x14110897a: mov rcx, r9
    rcx = v4041;

    // 0x14110897d: shr rcx, 0x3c
    rcx = t92;

    // 0x141108981: mov rbx, r9
    rbx = v4041;

    // 0x141108984: shr rbx, 0x20
    rbx = t93;

    // 0x141108988: shr rbx, cl
    rbx = t94;

    // 0x141108995: xor rcx, rdi
    rcx = t95;

    // 0x141108998: xor rbx, r9
    rbx = t96;

    // 0x14110899b: imul rbx, rsi
    rbx = t97;

    // 0x14110899f: xor rbx, rdx
    rbx = t98;

    // 0x1411089ac: xor rsi, rbx
    rsi = t99;

    // 0x1411089af: or rsi, rcx
    rsi = t100;

    // 0x1411089bc: xor r8, rdi
    r8 = t101;

    // 0x1411089bf: imul r8, rdi
    r8 = t102;

    // 0x1411089c3: mov rcx, r8
    rcx = v4122;

    // 0x1411089c6: shr rcx, 0x3c
    rcx = t103;

    // 0x1411089ca: mov r9, r8
    r9 = v4122;

    // 0x1411089cd: shr r9, 0x20
    r9 = t104;

    // 0x1411089d1: shr r9, cl
    r9 = t105;

    // 0x1411089d4: xor r9, r8
    r9 = t106;

    // 0x1411089d7: imul r9, rdi
    r9 = t107;

    // 0x1411089db: xor r9, rdx
    r9 = t108;

    // 0x1411089e8: xor rcx, r9
    rcx = t109;

    // 0x1411089eb: or rcx, rsi
    rcx = t110;

    // 0x1411089ee: not al
    rax = t111;

    // 0x1411089f0: setne dl
    rdx = t112;

    // 0x1411089f3: and dl, al
    rdx = t113;

    // 0x1411089f5: xor r15b, dl
    r15 = t114;

    // 0x1411089f8: and r15b, r10b
    r15 = t115;

    // 0x1411089fb: mov rax, r15
    rax = v4203;

    // 0x141108a08: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3089;

    // 0x141108a0c: add rcx, rsi
    rcx = t116;

    // 0x141108a0f: mov rdi, rcx
    rdi = v4216;

    // 0x141108a12: mov rcx, rsi
    rcx = v4214;

    // 0x141108a19: sub rcx, r15
    rcx = t117;

    // 0x141108a1c: add r12, rcx
    r12 = t118;

    // 0x141108a29: add rsi, r12
    rsi = t119;

    // 0x141108a2c: xor al, dl
    rax = t120;

    // 0x141108a32: not al
    rax = t121;

    // 0x141108a34: movzx eax, al
    rax = t122;

    // 0x141108a37: and eax, 1
    rax = t123;

    // 0x141108a41: or rax, qword ptr [rbp - 0x60]
    rax = t124;

    // 0x141108a45: imul r11, rax
    r11 = t125;

    // 0x141108a49: add rsi, r11
    rsi = t126;

    // 0x141108a53: mov rdx, qword ptr [rbp - 8]
    rdx = v3132;

    // 0x141108a57: imul rdx, rax
    rdx = t127;

    // 0x141108a5b: add rdx, qword ptr [rbp - 0x18]
    rdx = t128;

    // 0x141108a6d: mov r8, qword ptr [rbp - 0x40]
    r8 = v2805;

    // 0x141108a74: mov rsi, r14
    rsi = v3670;

    // 0x141108a77: sub rsi, rdx
    rsi = t129;

    // 0x141108a84: add r9, rsi
    r9 = t130;

    // 0x141108a87: add rdx, rcx
    rdx = t131;

    // 0x141108a94: add rsi, rdx
    rsi = t132;

    // 0x141108a97: imul r9, rax
    r9 = t133;

    // 0x141108a9b: add rsi, r9
    rsi = t134;

    // 0x141108aaf: mov rsi, r14
    rsi = v3670;

    // 0x141108ab2: sub rsi, rdx
    rsi = t135;

    // 0x141108abf: add r9, rsi
    r9 = t136;

    // 0x141108ac2: add rdx, rcx
    rdx = t137;

    // 0x141108acf: add r13, rdx
    r13 = t138;

    // 0x141108ad2: imul r9, rax
    r9 = t139;

    // 0x141108ad6: add r13, r9
    r13 = t140;

    // 0x141108ae6: add rdi, rdx
    rdi = t141;

    // 0x141108afa: mov rbx, r8
    rbx = v4356;

    // 0x141108afd: mov rsi, r14
    rsi = v3670;

    // 0x141108b00: sub rsi, rdx
    rsi = t142;

    // 0x141108b0d: add r10, rsi
    r10 = t143;

    // 0x141108b10: add rdx, rcx
    rdx = t144;

    // 0x141108b1d: add rsi, rdx
    rsi = t145;

    // 0x141108b20: imul r10, rax
    r10 = t146;

    // 0x141108b24: add rsi, r10
    rsi = t147;

    // 0x141108b38: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3048;

    // 0x141108b49: mov rsi, r8
    rsi = v4598;

    // 0x141108b5c: mov rsi, rdi
    rsi = v4594;

    // 0x141108b72: imul r10, rax
    r10 = t148;

    // 0x141108b76: add r11, r10
    r11 = t149;

    // 0x141108b79: mov r15, r11
    r15 = v4658;

    // 0x141108ba9: imul r10, rax
    r10 = t150;

    // 0x141108bad: add r9, r10
    r9 = t151;

    // 0x141108bbd: sub r14, rdx
    r14 = t152;

    // 0x141108bca: add rsi, r14
    rsi = t153;

    // 0x141108bcd: add rdx, rcx
    rdx = t154;

    // 0x141108bda: add rdi, rdx
    rdi = t155;

    // 0x141108bdd: imul rsi, rax
    rsi = t156;

    // 0x141108be1: add rdi, rsi
    rdi = t157;

    // 0x141108bf1: mov r11, qword ptr [rbp - 0x28]
    r11 = v3035;

    // 0x141108c13: imul rsi, rax
    rsi = t158;

    // 0x141108c24: mov r12, rbx
    r12 = v4522;

    // 0x141108c37: add r10, rsi
    r10 = t159;

    // 0x141108c3d: mov rbx, rax
    rbx = v4870;

    // 0x141108c40: mov r11, qword ptr [rbp - 0x30]
    r11 = v2896;

    // 0x141108c48: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3074;

    // 0x141108c4f: mov rsi, r14
    rsi = v4886;

    // 0x141108c60: mov rax, rsi
    rax = v4890;

    // 0x141108c66: mov rcx, rax
    rcx = v4901;

    // 0x141108c69: add rbx, r10
    rbx = v4878;

    // 0x141108c75: mov rax, r11
    rax = v4880;

    // 0x141108c78: mov r8, qword ptr [rbp - 0x88]
    r8 = v4310;

    // 0x141108c83: mov rdx, qword ptr [rbp - 8]
    rdx = v4335;

    // 0x141108c8f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4407;

    // 0x141108ca3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4566;

    // 0x141108cdb: mov r9, rax
    r9 = v4937;

    // 0x141108cf8: add rax, rcx
    rax = v4906;

    // 0x141108d07: mov rbx, rax
    rbx = v5091;

    // 0x141108d0d: add rbx, rbx
    rbx = v5111;

    // 0x141108d10: lea rcx, [rax + rsi]
    rcx = v5107;

    // 0x141108d14: mov r10, rcx
    r10 = v5126;

    // 0x141108d17: sub rcx, rbx
    rcx = v5126;

    // 0x141108d20: mov rbx, rax
    rbx = v5091;

    // 0x141108d4f: mov rax, qword ptr [rbp - 0x50]
    rax = v3128;

    // 0x141108d84: mov r14, rbx
    r14 = v5276;

    // 0x141108da5: mov r15, qword ptr [rbp - 0x58]
    r15 = v3102;

    // 0x141108da9: mov rsi, r15
    rsi = v5333;

    // 0x141108dac: xor rsi, rdx
    rsi = t160;

    // 0x141108daf: imul rsi, rdx
    rsi = t161;

    // 0x141108db3: mov rcx, rsi
    rcx = v5344;

    // 0x141108db6: shr rcx, 0x3c
    rcx = t162;

    // 0x141108dba: mov rax, rsi
    rax = v5344;

    // 0x141108dbd: shr rax, 0x20
    rax = t163;

    // 0x141108dc1: shr rax, cl
    rax = t164;

    // 0x141108dce: mov r10, r15
    r10 = v5333;

    // 0x141108dd1: xor r10, rdi
    r10 = t165;

    // 0x141108dd4: imul r10, rdi
    r10 = t166;

    // 0x141108dd8: mov rcx, r10
    rcx = v5384;

    // 0x141108ddb: shr rcx, 0x3c
    rcx = t167;

    // 0x141108ddf: mov rbx, r10
    rbx = v5384;

    // 0x141108de2: shr rbx, 0x20
    rbx = t168;

    // 0x141108de6: shr rbx, cl
    rbx = t169;

    // 0x141108de9: xor rax, rsi
    rax = t170;

    // 0x141108dec: imul rax, rdx
    rax = t171;

    // 0x141108df0: xor rbx, r10
    rbx = t172;

    // 0x141108df3: imul rbx, rdi
    rbx = t173;

    // 0x141108e01: mov rsi, r15
    rsi = v5333;

    // 0x141108e04: xor rsi, rdx
    rsi = t174;

    // 0x141108e07: imul rsi, rdx
    rsi = t175;

    // 0x141108e0b: mov rcx, rsi
    rcx = v5446;

    // 0x141108e0e: shr rcx, 0x3c
    rcx = t176;

    // 0x141108e12: mov r10, rsi
    r10 = v5446;

    // 0x141108e15: shr r10, 0x20
    r10 = t177;

    // 0x141108e19: shr r10, cl
    r10 = t178;

    // 0x141108e1c: xor r10, rsi
    r10 = t179;

    // 0x141108e1f: imul r10, rdx
    r10 = t180;

    // 0x141108e27: add r8, r14
    r8 = v5308;

    // 0x141108e31: xor rbx, rax
    rbx = t181;

    // 0x141108e45: add rdi, rbx
    rdi = t182;

    // 0x141108e48: xor r10, rax
    r10 = t183;

    // 0x141108e57: xor rsi, r10
    rsi = t184;

    // 0x141108e5a: setne cl
    rcx = t185;

    // 0x141108e6e: mov r10, r15
    r10 = v5333;

    // 0x141108e71: xor r10, rdx
    r10 = t186;

    // 0x141108e74: imul r10, rdx
    r10 = t187;

    // 0x141108e78: mov rcx, r10
    rcx = v5584;

    // 0x141108e7b: shr rcx, 0x3c
    rcx = t188;

    // 0x141108e7f: mov rbx, r10
    rbx = v5584;

    // 0x141108e82: shr rbx, 0x20
    rbx = t189;

    // 0x141108e86: shr rbx, cl
    rbx = t190;

    // 0x141108e8d: mov rcx, qword ptr [rbp - 8]
    rcx = v4947;

    // 0x141108e95: mov r8, qword ptr [rbp - 0x10]
    r8 = v4964;

    // 0x141108e9d: xor rbx, r10
    rbx = t191;

    // 0x141108ea0: imul rbx, rdx
    rbx = t192;

    // 0x141108ea4: xor rbx, rax
    rbx = t193;

    // 0x141108eb3: xor rcx, rbx
    rcx = t194;

    // 0x141108eb6: setne dl
    rdx = t195;

    // 0x141108ec2: or rcx, rsi
    rcx = t196;

    // 0x141108ec5: sete dl
    rdx = t197;

    // 0x141108ed2: mov r10, r15
    r10 = v5333;

    // 0x141108ed5: xor r10, rsi
    r10 = t198;

    // 0x141108ed8: imul r10, rsi
    r10 = t199;

    // 0x141108edc: mov rcx, r10
    rcx = v5706;

    // 0x141108edf: shr rcx, 0x3c
    rcx = t200;

    // 0x141108ee3: mov r8, r10
    r8 = v5706;

    // 0x141108ee6: shr r8, 0x20
    r8 = t201;

    // 0x141108eea: shr r8, cl
    r8 = t202;

    // 0x141108eed: xor r8, r10
    r8 = t203;

    // 0x141108ef0: imul r8, rsi
    r8 = t204;

    // 0x141108ef4: xor r8, rax
    r8 = t205;

    // 0x141108f06: setne cl
    rcx = t206;

    // 0x141108f15: sete al
    rax = t207;

    // 0x141108f18: and eax, edx
    rax = t208;

    // 0x141108f1a: mov r10, rax
    r10 = v5788;

    // 0x141108f3d: mov rsi, rcx
    rsi = v5810;

    // 0x141108f40: mov r15, rcx
    r15 = v5810;

    // 0x141108f43: xor rsi, rax
    rsi = v5814;

    // 0x141108f4a: mov rcx, rsi
    rcx = v5827;

    // 0x141108f51: mov rdx, rsi
    rdx = v5827;

    // 0x141108f68: mov rbx, r15
    rbx = v5818;

    // 0x141108f6b: xor rbx, r8
    rbx = v5863;

    // 0x141108f72: mov rcx, rbx
    rcx = v5874;

    // 0x141108f79: mov rsi, rbx
    rsi = v5874;

    // 0x141108f9b: mov r8, r15
    r8 = v5818;

    // 0x141108f9e: xor r8, rax
    r8 = v5925;

    // 0x141108fa5: mov rcx, r8
    rcx = v5936;

    // 0x141108fac: mov rbx, r8
    rbx = v5936;

    // 0x141108fda: imul rdi, r10
    rdi = t209;

    // 0x141108ff2: sub r10, rdi
    r10 = t210;

    // 0x141109009: mov rbx, r15
    rbx = v5818;

    // 0x14110900c: mov r13, r15
    r13 = v5818;

    // 0x141109013: xor rbx, r8
    rbx = v6048;

    // 0x14110901a: mov rcx, rbx
    rcx = v6072;

    // 0x141109021: mov r15, rbx
    r15 = v6072;

    // 0x14110902b: mov rcx, r14
    rcx = v5613;

    // 0x14110902e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4494;

    // 0x141109032: mov r14, qword ptr [rbp - 0x28]
    r14 = v4979;

    // 0x14110903a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4996;

    // 0x141109042: mov r14, rcx
    r14 = v6101;

    // 0x14110906c: mov r15, rcx
    r15 = v6170;

    // 0x14110907d: mov r8, r13
    r8 = v6052;

    // 0x141109080: xor r8, rax
    r8 = v6190;

    // 0x141109087: mov rcx, r8
    rcx = v6201;

    // 0x14110908e: mov rsi, r8
    rsi = v6201;

    // 0x1411090a9: add r10, rdi
    r10 = v6001;

    // 0x1411090ac: mov rax, rsi
    rax = v6241;

    // 0x1411090af: sub rax, r10
    rax = t211;

    // 0x1411090bc: add r8, rax
    r8 = t212;

    // 0x1411090c9: mov rax, qword ptr [rbp - 0x48]
    rax = v3761;

    // 0x1411090cd: mov r9, rax
    r9 = v6289;

    // 0x1411090d0: xor r9, rdi
    r9 = v6287;

    // 0x1411090d7: mov rcx, r9
    rcx = v6300;

    // 0x1411090de: mov rdx, r9
    rdx = v6300;

    // 0x1411090e5: shr rdx, cl
    rdx = v6315;

    // 0x1411090f2: mov rbx, rax
    rbx = v6289;

    // 0x1411090f5: xor rbx, r11
    rbx = v6329;

    // 0x1411090fc: mov rcx, rbx
    rcx = v6340;

    // 0x141109103: mov rsi, rbx
    rsi = v6340;

    // 0x141109135: mov rdi, rax
    rdi = v6289;

    // 0x141109138: mov r13, rax
    r13 = v6289;

    // 0x14110913b: xor rdi, rdx
    rdi = v6407;

    // 0x141109142: mov rcx, rdi
    rcx = v6420;

    // 0x141109149: mov r9, rdi
    r9 = v6420;

    // 0x141109150: shr r9, cl
    r9 = v6435;

    // 0x14110916a: movzx eax, byte ptr [rbp - 0x38]
    rax = t213;

    // 0x14110916e: mov r12, r8
    r12 = v6279;

    // 0x141109175: lea rdx, [r10 + r12]
    rdx = v6259;

    // 0x141109180: mov r15, rdx
    r15 = v6485;

    // 0x141109183: neg r15
    r15 = t214;

    // 0x141109190: sub rdi, rdx
    rdi = t215;

    // 0x141109193: mov r9, qword ptr [rbp - 0x30]
    r9 = v2896;

    // 0x1411091a5: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5028;

    // 0x1411091a9: mov rcx, qword ptr [rcx + r14]
    rcx = t216;

    // 0x1411091b1: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5043;

    // 0x1411091b8: mov rcx, qword ptr [rcx + r14]
    rcx = t216;

    // 0x1411091c0: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5058;

    // 0x1411091c4: mov rax, qword ptr [rcx + r14]
    rax = t216;

    // 0x1411091d9: mov rdx, r13
    rdx = v6411;

    // 0x1411091dc: xor rdx, r14
    rdx = v6596;

    // 0x1411091e3: mov rcx, rdx
    rcx = v6607;

    // 0x1411091ea: mov rax, rdx
    rax = v6607;

    // 0x1411091fe: mov r11, qword ptr [rbp - 0x78]
    r11 = v4908;

    // 0x141109202: mov r13, qword ptr [rbp - 0xd8]
    r13 = v5490;

    // 0x141109214: mov r11, r9
    r11 = v6518;

    // 0x14110922f: mov r13, rdx
    r13 = v6697;

    // 0x14110923c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3761;

    // 0x141109240: xor rdx, rax
    rdx = v6701;

    // 0x141109247: mov rcx, rdx
    rcx = v6712;

    // 0x14110924e: mov r9, rdx
    r9 = v6712;

    // 0x14110926c: mov rcx, r9
    rcx = v6761;

    // 0x14110926f: sub rcx, qword ptr [rbp - 0xd0]
    rcx = t217;

    // 0x141109276: sub rcx, rdi
    rcx = v6781;

    // 0x141109283: add rax, rcx
    rax = t218;

    // 0x141109286: mov r9, qword ptr [rbp - 0x20]
    r9 = v6170;

    // 0x14110928d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3730;

    // 0x141109293: mov rbx, rdx
    rbx = v6813;

    // 0x141109296: and cl, r11b
    rcx = t219;

    // 0x1411092a1: sub r15, rdx
    r15 = v6500;

    // 0x1411092ae: add r15, rsi
    r15 = t220;

    // 0x1411092b1: sub r8, r12
    r8 = v6279;

    // 0x1411092b4: sub r8, rdi
    r8 = v6853;

    // 0x1411092b7: sub r8, rax
    r8 = v6861;

    // 0x1411092ba: add r10, qword ptr [rbp - 0xc8]
    r10 = t221;

    // 0x1411092c1: add r10, r12
    r10 = v6877;

    // 0x1411092c4: add r10, rdx
    r10 = v6885;

    // 0x1411092ce: mov r14, rax
    r14 = v6901;

    // 0x1411092d1: sub r8, r15
    r8 = v6869;

    // 0x1411092d4: add r10, r15
    r10 = v6893;

    // 0x1411092db: add r10, r8
    r10 = v6917;

    // 0x1411092de: mov rax, qword ptr [rbp - 0xc0]
    rax = v3022;

    // 0x1411092e5: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2996;

    // 0x1411092ec: sub rdi, rax
    rdi = t222;

    // 0x1411092ef: mov rdx, qword ptr [rbp - 8]
    rdx = v5788;

    // 0x1411092f3: imul rdx, rdi
    rdx = t223;

    // 0x1411092f7: add rax, rdx
    rax = t224;

    // 0x1411092fa: mov r8, qword ptr [rbp - 0x50]
    r8 = v3128;

    // 0x1411092fe: sub r8, rax
    r8 = t225;

    // 0x141109301: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2805;

    // 0x14110930a: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6551;

    // 0x14110930e: shr rsi, cl
    rsi = t226;

    // 0x141109311: mov rcx, r9
    rcx = v6807;

    // 0x141109314: mov r15, qword ptr [rbp - 0x58]
    r15 = v6007;

    // 0x141109318: or rcx, r15
    rcx = v7000;

    // 0x14110931f: sub rsi, rax
    rsi = t227;

    // 0x141109322: add rax, rcx
    rax = v6955;

    // 0x141109325: sub rsi, rcx
    rsi = v7013;

    // 0x141109328: add rcx, rdx
    rcx = v6951;

    // 0x14110932b: mov rdx, rdi
    rdx = v6941;

    // 0x14110932e: sub rdx, rcx
    rdx = t228;

    // 0x141109331: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6520;

    // 0x141109339: add rax, rsi
    rax = v7021;

    // 0x14110933c: sub rdx, rsi
    rdx = v7047;

    // 0x14110933f: mov rcx, r14
    rcx = v6907;

    // 0x141109346: or rcx, r13
    rcx = v6743;

    // 0x141109354: or rcx, rbx
    rcx = v6820;

    // 0x14110935f: add rdx, rax
    rdx = v7061;

    // 0x14110936c: add rax, r10
    rax = t229;

    // 0x14110936f: add rax, 0x57ed6
    rax = t230;

    // 0x141109379: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x141109389: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3009;

    // 0x141109390: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6581;

    // 0x141109394: sub rdx, rcx
    rdx = t231;

    // 0x1411093a5: imul rax, rcx
    rax = t232;

    // 0x1411093a9: sub rax, rdx
    rax = v7220;

    // 0x1411093b0: add rax, rdx
    rax = v7214;

    // 0x1411093b3: add rcx, rax
    rcx = v7202;

    // 0x1411093b6: mov rdx, rcx
    rdx = v7244;

    // 0x1411093b9: mov rcx, r14
    rcx = v6907;

    // 0x1411093bc: mov r13, r14
    r13 = v6907;

    // 0x1411093c3: or rcx, rbx
    rcx = v6820;

    // 0x1411093cd: add rax, rdx
    rax = v7252;

    // 0x1411093d0: mov rbx, qword ptr [rbp - 0x120]
    rbx = v2822;

    // 0x1411093ec: mov r14, qword ptr [rbp - 0x128]
    r14 = v2935;

    // 0x141109418: mov r10, qword ptr [rbp - 0x10]
    r10 = v5818;

    // 0x14110941c: mov r9, r10
    r9 = v7351;

    // 0x14110941f: xor r9, rsi
    r9 = v7349;

    // 0x141109426: mov rcx, r9
    rcx = v7362;

    // 0x14110942d: mov rdi, r9
    rdi = v7362;

    // 0x141109444: xor r10, r9
    r10 = v7398;

    // 0x14110944b: mov rcx, r10
    rcx = v7407;

    // 0x141109452: mov r11, r10
    r11 = v7407;

    // 0x141109459: shr r11, cl
    r11 = v7422;

    // 0x141109484: mov r10, qword ptr [rbp - 0x130]
    r10 = v2792;

    // 0x14110948e: mov rdi, r15
    rdi = v7000;

    // 0x141109495: mov rcx, rsi
    rcx = v7469;

    // 0x14110949b: mov r11, rbx
    r11 = v7296;

    // 0x1411094c4: lea rsi, [rdi + r10]
    rsi = v7477;

    // 0x1411094cb: mov r9, rcx
    r9 = v7558;

    // 0x1411094ce: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6170;

    // 0x1411094ea: add rdi, r9
    rdi = v7570;

    // 0x1411094ed: sub r11, rdi
    r11 = v7582;

    // 0x1411094f3: mov rax, r14
    rax = v7597;

    // 0x1411094fd: mov rax, r10
    rax = v7477;

    // 0x14110950e: sub rax, rdi
    rax = v7661;

    // 0x141109511: sub rdx, rdi
    rdx = v7479;

    // 0x141109514: mov rdi, r11
    rdi = v7649;

    // 0x141109517: mov r11, qword ptr [rbp - 0x28]
    r11 = v6520;

    // 0x14110951f: add r9, rdi
    r9 = v7685;

    // 0x141109522: sub rax, rdi
    rax = v7665;

    // 0x141109525: sub rdx, rdi
    rdx = v7673;

    // 0x141109528: add rsi, r9
    rsi = v7556;

    // 0x14110952b: sub rcx, r9
    rcx = v7558;

    // 0x141109533: add rsi, rax
    rsi = v7713;

    // 0x141109536: sub rdx, rax
    rdx = v7705;

    // 0x141109539: sub rcx, rax
    rcx = v7721;

    // 0x141109540: add rsi, rdx
    rsi = v7733;

    // 0x141109543: sub rcx, rdx
    rcx = v7749;

    // 0x141109546: mov r13, qword ptr [rbp - 0x48]
    r13 = v6820;

    // 0x14110954e: add rcx, rsi
    rcx = v7761;

    // 0x141109556: mov r10, r15
    r10 = v7000;

    // 0x141109559: mov rax, qword ptr [rbp - 0xf8]
    rax = v5560;

    // 0x141109560: or rax, r15
    rax = v7804;

    // 0x141109563: or rax, qword ptr [rbp - 0xf0]
    rax = t233;

    // 0x14110956a: or rax, qword ptr [rbp - 0xe8]
    rax = t234;

    // 0x141109571: or rax, rbx
    rax = v7820;

    // 0x141109574: mov r14, rbx
    r14 = v7568;

    // 0x141109577: or rax, qword ptr [rbp - 0x98]
    rax = v7827;

    // 0x14110957e: or rax, r11
    rax = v7836;

    // 0x141109581: mov rcx, rax
    rcx = v7843;

    // 0x14110958e: imul rax, rcx
    rax = t235;

    // 0x14110959c: add rcx, rax
    rcx = t236;

    // 0x14110959f: imul rcx, qword ptr [rbp - 0xc0]
    rcx = t237;

    // 0x1411095ac: mov rax, qword ptr [rbp - 0x38]
    rax = v6551;

    // 0x1411095b0: mov rcx, rax
    rcx = v7883;

    // 0x1411095b3: shr rcx, 0x25
    rcx = t238;

    // 0x1411095bc: mov esi, ecx
    rsi = t239;

    // 0x1411095be: or esi, edx
    rsi = t240;

    // 0x1411095c0: lea rdi, [rax - 1]
    rdi = t241;

    // 0x1411095c4: mov r9, rax
    r9 = v7883;

    // 0x1411095c7: and rdi, r8
    rdi = t242;

    // 0x1411095cf: setne al
    rax = t243;

    // 0x1411095d2: add eax, ecx
    rax = t244;

    // 0x1411095d4: mov rcx, r9
    rcx = v7909;

    // 0x1411095d7: and rcx, r8
    rcx = t245;

    // 0x1411095dd: sbb eax, esi
    rax = t246;

    // 0x1411095df: add eax, edx
    rax = t247;

    // 0x1411095e1: shl rax, 0x25
    rax = t248;

    // 0x1411095e5: or rax, rcx
    rax = t249;

    // 0x1411095e8: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2866;

    // 0x1411095ef: or rdx, qword ptr [rbp - 0x60]
    rdx = v7993;

    // 0x1411095f3: or rdx, qword ptr [rbp - 0x90]
    rdx = t250;

    // 0x141109601: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3061;

    // 0x141109608: sub rcx, rax
    rcx = t251;

    // 0x14110960b: imul rcx, rdx
    rcx = t252;

    // 0x14110960f: add rcx, rax
    rcx = t253;

    // 0x141109624: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3074;

    // 0x14110962f: mov rax, qword ptr [rbp - 0x100]
    rax = v5276;

    // 0x141109639: mov r15, qword ptr [rbp - 8]
    r15 = v5788;

    // 0x14110963d: imul rcx, r15
    rcx = t254;

    // 0x141109641: add rcx, rax
    rcx = t255;

    // 0x141109644: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5818;

    // 0x141109648: mov rax, rbx
    rax = v8085;

    // 0x141109652: and rdx, r8
    rdx = v7300;

    // 0x141109655: mov rsi, rbx
    rsi = v8085;

    // 0x141109685: sub rax, rcx
    rax = t256;

    // 0x141109688: mov rdx, rax
    rdx = v8159;

    // 0x14110968f: sub rbx, rcx
    rbx = t257;

    // 0x141109692: sub rbx, rdx
    rbx = v8173;

    // 0x141109695: mov rdi, rbx
    rdi = v8181;

    // 0x14110969c: sub rsi, rcx
    rsi = t258;

    // 0x14110969f: sub rsi, rdx
    rsi = v8195;

    // 0x1411096a2: sub rsi, rdi
    rsi = v8203;

    // 0x1411096af: add r8, rsi
    r8 = t259;

    // 0x1411096c0: sub rsi, rcx
    rsi = t257;

    // 0x1411096c3: add rcx, rdx
    rcx = v8077;

    // 0x1411096c6: mov r10, r11
    r10 = v7683;

    // 0x1411096cd: sub rsi, rdx
    rsi = v8235;

    // 0x1411096d0: sub rsi, rdi
    rsi = v8257;

    // 0x1411096d7: add rdi, rdx
    rdi = v8169;

    // 0x1411096da: sub rax, rdi
    rax = v8159;

    // 0x1411096dd: sub rsi, r8
    rsi = v8265;

    // 0x1411096e0: sub rax, r8
    rax = v8283;

    // 0x1411096e3: add rcx, r9
    rcx = v8243;

    // 0x1411096e6: mov rdi, rbx
    rdi = v8181;

    // 0x1411096e9: sub rdi, r9
    rdi = v8315;

    // 0x1411096ec: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6743;

    // 0x1411096f4: add rcx, rsi
    rcx = v8307;

    // 0x1411096f7: sub rax, rsi
    rax = v8299;

    // 0x1411096fa: sub rdi, rsi
    rdi = v8317;

    // 0x141109702: add rcx, rax
    rcx = v8331;

    // 0x141109705: sub rdi, rax
    rdi = v8347;

    // 0x14110970c: add rdi, rcx
    rdi = v8359;

    // 0x141109721: imul rax, r15
    rax = t260;

    // 0x14110972f: add rcx, rax
    rcx = t261;

    // 0x141109732: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6007;

    // 0x14110973e: sub rax, rcx
    rax = v8400;

    // 0x14110974b: lea r13, [rax + rcx]
    r13 = t262;

    // 0x141109753: mov r8, r14
    r8 = v7834;

    // 0x141109756: mov r15, r14
    r15 = v7834;

    // 0x141109759: mov r14, qword ptr [rbp - 0x140]
    r14 = v3087;

    // 0x14110976e: imul rdi, r14
    rdi = t263;

    // 0x141109780: add rdi, r9
    rdi = v8459;

    // 0x141109783: mov r11, rdi
    r11 = v8469;

    // 0x141109786: sub rax, r13
    rax = v8431;

    // 0x141109793: add rdi, rax
    rdi = t264;

    // 0x14110979a: mov rcx, rdx
    rcx = v8325;

    // 0x14110979d: or r10, rdx
    r10 = v8325;

    // 0x1411097b2: add r8, r14
    r8 = v8451;

    // 0x1411097b5: add r8, r10
    r8 = v8520;

    // 0x1411097b8: sub r9, r10
    r9 = v8465;

    // 0x1411097bb: mov r10, r14
    r10 = v8451;

    // 0x1411097be: imul r10, r11
    r10 = t265;

    // 0x1411097c2: add r10, r9
    r10 = v8546;

    // 0x1411097c5: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6907;

    // 0x1411097cd: add r8, r9
    r8 = v8528;

    // 0x1411097d0: sub r10, r9
    r10 = v8550;

    // 0x1411097d3: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6820;

    // 0x1411097db: add r10, r8
    r10 = v8564;

    // 0x1411097e6: mov r8, qword ptr [rbp - 0x148]
    r8 = v3115;

    // 0x1411097ed: mov r9, qword ptr [rbp - 0x80]
    r9 = v6566;

    // 0x1411097f1: sub r8, r9
    r8 = t266;

    // 0x1411097f4: imul r8, qword ptr [rbp - 0xb0]
    r8 = t267;

    // 0x1411097fc: add r8, r9
    r8 = t268;

    // 0x141109811: mov r11, qword ptr [rbp - 0xc8]
    r11 = v2983;

    // 0x14110982d: sub r11, r10
    r11 = v8642;

    // 0x141109844: mov r14, r15
    r14 = v8449;

    // 0x14110984b: sub r11, r14
    r11 = v8660;

    // 0x141109863: sub r11, r15
    r11 = v8692;

    // 0x141109869: sub rbx, r14
    rbx = v8678;

    // 0x14110986c: add r14, r10
    r14 = v8646;

    // 0x14110986f: sub rbx, r15
    rbx = v8738;

    // 0x141109872: add r14, r15
    r14 = v8718;

    // 0x141109875: mov r15, rdx
    r15 = v8558;

    // 0x14110987c: sub rbx, r11
    rbx = v8754;

    // 0x14110987f: add r14, r11
    r14 = v8772;

    // 0x14110988c: add r9, r14
    r9 = v8792;

    // 0x14110988f: mov r10, rsi
    r10 = v8580;

    // 0x141109896: add r9, rbx
    r9 = v8794;

    // 0x1411098c5: add r8, qword ptr [rbp - 0x88]
    r8 = t269;

    // 0x1411098de: imul r8, qword ptr [rbp - 8]
    r8 = t270;

    // 0x1411098e3: sub rax, rdi
    rax = v8479;

    // 0x1411098f0: lea r9, [rax + rdx]
    r9 = t271;

    // 0x1411098f8: sub rax, r9
    rax = v8878;

    // 0x141109905: add rsi, rax
    rsi = t272;

    // 0x14110990c: sub rax, rsi
    rax = v8894;

    // 0x14110990f: add rax, rdx
    rax = t273;

    // 0x141109916: add r8, qword ptr [rbp - 0xa8]
    r8 = t274;

    // 0x14110991d: add r8, qword ptr [rbp - 0x40]
    r8 = v8936;

    // 0x141109921: add r8, r13
    r8 = v8944;

    // 0x141109924: add r8, rdi
    r8 = v8952;

    // 0x141109927: add r8, r9
    r8 = v8960;

    // 0x14110992a: add r8, rsi
    r8 = v8968;

    // 0x14110992d: add r8, rax
    r8 = v8976;

    // 0x14110993a: add rax, r8
    rax = t275;

    // 0x14110993d: add rax, qword ptr [rbp - 0x50]
    rax = t276;

    // 0x141109948: pop rbp
    rbp = v2057;

    // 0x14044379a: mov rsp, r12
    rsp = v7178;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7141;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7288;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7783;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7868;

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
    r9 = v8034;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8379;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8586;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8621;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404437aa: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t277;
    *(uint8_t*)0x7fff001fee4e = t278;
    *(uint8_t*)0x7fff001fee4d = t279;
    *(uint8_t*)0x7fff001fee4c = t280;
    *(uint8_t*)0x7fff001fee4b = t281;
    *(uint8_t*)0x7fff001fee4a = t282;
    *(uint8_t*)0x7fff001fee49 = t283;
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
    *(uint8_t*)0x7fff001fee77 = t284;
    *(uint8_t*)0x7fff001fee76 = t285;
    *(uint8_t*)0x7fff001fee75 = t286;
    *(uint8_t*)0x7fff001fee74 = t287;
    *(uint8_t*)0x7fff001fee73 = t288;
    *(uint8_t*)0x7fff001fee72 = t289;
    *(uint8_t*)0x7fff001fee71 = t290;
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
    *(uint8_t*)0x7fff001fee97 = t291;
    *(uint8_t*)0x7fff001fee96 = t292;
    *(uint8_t*)0x7fff001fee95 = t293;
    *(uint8_t*)0x7fff001fee94 = t294;
    *(uint8_t*)0x7fff001fee93 = t295;
    *(uint8_t*)0x7fff001fee92 = t296;
    *(uint8_t*)0x7fff001fee91 = t297;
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
    *(uint8_t*)0x7fff001feecf = t298;
    *(uint8_t*)0x7fff001feece = t299;
    *(uint8_t*)0x7fff001feecd = t300;
    *(uint8_t*)0x7fff001feecc = t301;
    *(uint8_t*)0x7fff001feecb = t302;
    *(uint8_t*)0x7fff001feeca = t303;
    *(uint8_t*)0x7fff001feec9 = t304;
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
    *(uint8_t*)0x7fff001fee27 = t305;
    *(uint8_t*)0x7fff001fee26 = t306;
    *(uint8_t*)0x7fff001fee25 = t307;
    *(uint8_t*)0x7fff001fee24 = t308;
    *(uint8_t*)0x7fff001fee23 = t309;
    *(uint8_t*)0x7fff001fee22 = t310;
    *(uint8_t*)0x7fff001fee21 = t311;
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
    *(uint8_t*)0x7fff001fef2f = t312;
    *(uint8_t*)0x7fff001fef2e = t313;
    *(uint8_t*)0x7fff001fef2d = t314;
    *(uint8_t*)0x7fff001fef2c = t315;
    *(uint8_t*)0x7fff001fef2b = t316;
    *(uint8_t*)0x7fff001fef2a = t317;
    *(uint8_t*)0x7fff001fef29 = t318;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t319;
    *(uint8_t*)0x7fff001fef3e = t320;
    *(uint8_t*)0x7fff001fef3d = t321;
    *(uint8_t*)0x7fff001fef3c = t322;
    *(uint8_t*)0x7fff001fef3b = t323;
    *(uint8_t*)0x7fff001fef3a = t324;
    *(uint8_t*)0x7fff001fef39 = t325;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t326;
    *(uint8_t*)0x7fff001fef46 = t327;
    *(uint8_t*)0x7fff001fef45 = t328;
    *(uint8_t*)0x7fff001fef44 = t329;
    *(uint8_t*)0x7fff001fef43 = t330;
    *(uint8_t*)0x7fff001fef42 = t331;
    *(uint8_t*)0x7fff001fef41 = t332;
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
    *(uint8_t*)0x7fff001fef67 = t333;
    *(uint8_t*)0x7fff001fef66 = t334;
    *(uint8_t*)0x7fff001fef65 = t335;
    *(uint8_t*)0x7fff001fef64 = t336;
    *(uint8_t*)0x7fff001fef63 = t337;
    *(uint8_t*)0x7fff001fef62 = t338;
    *(uint8_t*)0x7fff001fef61 = t339;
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
    *(uint8_t*)0x7fff001fef97 = t340;
    *(uint8_t*)0x7fff001fef96 = t341;
    *(uint8_t*)0x7fff001fef95 = t342;
    *(uint8_t*)0x7fff001fef94 = t343;
    *(uint8_t*)0x7fff001fef93 = t344;
    *(uint8_t*)0x7fff001fef92 = t345;
    *(uint8_t*)0x7fff001fef91 = t346;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t347;
    *(uint8_t*)0x7fff001fef9e = t348;
    *(uint8_t*)0x7fff001fef9d = t349;
    *(uint8_t*)0x7fff001fef9c = t350;
    *(uint8_t*)0x7fff001fef9b = t351;
    *(uint8_t*)0x7fff001fef9a = t352;
    *(uint8_t*)0x7fff001fef99 = t353;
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
    *(uint8_t*)0x7fff001fefb7 = t354;
    *(uint8_t*)0x7fff001fefb6 = t355;
    *(uint8_t*)0x7fff001fefb5 = t356;
    *(uint8_t*)0x7fff001fefb4 = t357;
    *(uint8_t*)0x7fff001fefb3 = t358;
    *(uint8_t*)0x7fff001fefb2 = t359;
    *(uint8_t*)0x7fff001fefb1 = t360;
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

    // 0x1403b801d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14171f9c1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14171f9d2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141108578: push rbp
    *(uint8_t*)0x7fff001fee37 = t333;
    *(uint8_t*)0x7fff001fee36 = t334;
    *(uint8_t*)0x7fff001fee35 = t335;
    *(uint8_t*)0x7fff001fee34 = t336;
    *(uint8_t*)0x7fff001fee33 = t337;
    *(uint8_t*)0x7fff001fee32 = t338;
    *(uint8_t*)0x7fff001fee31 = t339;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141108588: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v2792;

    // 0x141108597: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x1411085ad: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0xad;
    *(uint8_t*)0x7fff001fed16 = 0x72;
    *(uint8_t*)0x7fff001fed15 = 0x31;
    *(uint8_t*)0x7fff001fed14 = 0x34;
    *(uint8_t*)0x7fff001fed13 = 0xb6;
    *(uint8_t*)0x7fff001fed12 = 0x5a;
    *(uint8_t*)0x7fff001fed11 = 0x9c;
    *(uint64_t*)0x7fff001fed10 = v2822;

    // 0x1411085ca: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xcc6a14e259253243;

    // 0x1411085d0: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v2866;

    // 0x1411085e3: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xcc6a14e259253244;

    // 0x1411085e9: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2896;

    // 0x14110860f: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x5;
    *(uint8_t*)0x7fff001fed0a = 0x6b;
    *(uint8_t*)0x7fff001fed09 = 0x91;
    *(uint64_t*)0x7fff001fed08 = v2935;

    // 0x141108616: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x8;

    // 0x141108627: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x68;
    *(uint8_t*)0x7fff001fed6e = 0xa2;
    *(uint8_t*)0x7fff001fed6d = 0x6e;
    *(uint8_t*)0x7fff001fed6c = 0x9e;
    *(uint8_t*)0x7fff001fed6b = 0x4d;
    *(uint8_t*)0x7fff001fed6a = 0x77;
    *(uint8_t*)0x7fff001fed69 = 0x9a;
    *(uint64_t*)0x7fff001fed68 = v2983;

    // 0x141108633: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t361;
    *(uint8_t*)0x7fff001fed9e = t362;
    *(uint8_t*)0x7fff001fed9d = t363;
    *(uint8_t*)0x7fff001fed9c = t364;
    *(uint8_t*)0x7fff001fed9b = t365;
    *(uint8_t*)0x7fff001fed9a = t366;
    *(uint8_t*)0x7fff001fed99 = t367;
    *(uint64_t*)0x7fff001fed98 = v2996;

    // 0x14110863f: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t368;
    *(uint8_t*)0x7fff001fed1e = t369;
    *(uint8_t*)0x7fff001fed1d = t370;
    *(uint8_t*)0x7fff001fed1c = t371;
    *(uint8_t*)0x7fff001fed1b = t372;
    *(uint8_t*)0x7fff001fed1a = t373;
    *(uint8_t*)0x7fff001fed19 = t374;
    *(uint64_t*)0x7fff001fed18 = v3009;

    // 0x14110864b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t375;
    *(uint8_t*)0x7fff001fed76 = t376;
    *(uint8_t*)0x7fff001fed75 = t377;
    *(uint8_t*)0x7fff001fed74 = t378;
    *(uint8_t*)0x7fff001fed73 = t379;
    *(uint8_t*)0x7fff001fed72 = t380;
    *(uint8_t*)0x7fff001fed71 = t381;
    *(uint64_t*)0x7fff001fed70 = v3022;

    // 0x14110865a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3035;

    // 0x141108666: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3048;

    // 0x141108675: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t382;
    *(uint8_t*)0x7fff001fecfe = t383;
    *(uint8_t*)0x7fff001fecfd = t384;
    *(uint8_t*)0x7fff001fecfc = t385;
    *(uint8_t*)0x7fff001fecfb = t386;
    *(uint8_t*)0x7fff001fecfa = t387;
    *(uint8_t*)0x7fff001fecf9 = t388;
    *(uint64_t*)0x7fff001fecf8 = v3061;

    // 0x141108684: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3074;

    // 0x14110869b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t389;
    *(uint8_t*)0x7fff001fee26 = t390;
    *(uint8_t*)0x7fff001fee25 = t391;
    *(uint8_t*)0x7fff001fee24 = t392;
    *(uint8_t*)0x7fff001fee23 = t393;
    *(uint8_t*)0x7fff001fee22 = t394;
    *(uint8_t*)0x7fff001fee21 = t395;
    *(uint64_t*)0x7fff001fee20 = v3089;

    // 0x1411086a7: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t396;
    *(uint8_t*)0x7fff001fedde = t397;
    *(uint8_t*)0x7fff001feddd = t398;
    *(uint8_t*)0x7fff001feddc = t399;
    *(uint8_t*)0x7fff001feddb = t400;
    *(uint8_t*)0x7fff001fedda = t401;
    *(uint8_t*)0x7fff001fedd9 = t402;
    *(uint64_t*)0x7fff001fedd8 = v3102;

    // 0x1411086b3: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t403;
    *(uint8_t*)0x7fff001fecee = t404;
    *(uint8_t*)0x7fff001feced = t405;
    *(uint8_t*)0x7fff001fecec = t406;
    *(uint8_t*)0x7fff001feceb = t407;
    *(uint8_t*)0x7fff001fecea = t408;
    *(uint8_t*)0x7fff001fece9 = t409;
    *(uint64_t*)0x7fff001fece8 = v3115;

    // 0x1411086c8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3132;

    // 0x1411086cf: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3151;

    // 0x1411086da: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3172;

    // 0x1411086ec: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t410;
    *(uint8_t*)0x7fff001fecf6 = t411;
    *(uint8_t*)0x7fff001fecf5 = t412;
    *(uint8_t*)0x7fff001fecf4 = t413;
    *(uint8_t*)0x7fff001fecf3 = t414;
    *(uint8_t*)0x7fff001fecf2 = t415;
    *(uint8_t*)0x7fff001fecf1 = t416;
    *(uint64_t*)0x7fff001fecf0 = v3087;

    // 0x1411086fa: add r8d, eax
    *(bytes<0>*)<sym> = t417;

    // 0x14110870d: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3128;

    // 0x141108714: cmp rax, rdi
    *(bytes<0>*)<sym> = t418;

    // 0x141108717: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t419;
    *(uint8_t*)0x7fff001feda6 = t420;
    *(uint8_t*)0x7fff001feda5 = t421;
    *(uint8_t*)0x7fff001feda4 = t422;
    *(uint8_t*)0x7fff001feda3 = t423;
    *(uint8_t*)0x7fff001feda2 = t424;
    *(uint8_t*)0x7fff001feda1 = t425;
    *(uint64_t*)0x7fff001feda0 = v3251;

    // 0x141108726: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3279;

    // 0x14110872a: lea esi, [r8 + rax]
    *(bytes<0>*)<sym> = t426;

    // 0x14110872e: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x141108738: shr r12d, 0x1a
    *(bytes<0>*)<sym> = t427;

    // 0x14110873c: and r12d, 1
    *(bytes<0>*)<sym> = t428;

    // 0x14110875a: mov r15d, r10d
    *(bytes<0>*)<sym> = t429;

    // 0x141108892: movzx eax, r9b
    *(bytes<0>*)<sym> = t430;
    *(bytes<0>*)<sym> = t431;

    // 0x141108896: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t432;
    *(uint8_t*)0x7fff001fedd6 = t433;
    *(uint8_t*)0x7fff001fedd5 = t434;
    *(uint8_t*)0x7fff001fedd4 = t435;
    *(uint8_t*)0x7fff001fedd3 = t436;
    *(uint8_t*)0x7fff001fedd2 = t437;
    *(uint8_t*)0x7fff001fedd1 = t438;
    *(uint64_t*)0x7fff001fedd0 = v3730;

    // 0x1411088b9: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3761;

    // 0x1411088d0: cmp r13, qword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411088d7: adc r8d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t439;

    // 0x1411088de: shr ecx, 0x1a
    *(bytes<0>*)<sym> = t440;

    // 0x1411088e1: and ecx, 1
    *(bytes<0>*)<sym> = t441;

    // 0x1411088e4: cmp rax, rdx
    *(bytes<0>*)<sym> = v3796;

    // 0x141108a2e: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4256;

    // 0x141108a34: movzx eax, al
    *(bytes<0>*)<sym> = t442;
    *(bytes<0>*)<sym> = t443;

    // 0x141108a37: and eax, 1
    *(bytes<0>*)<sym> = t444;

    // 0x141108a3a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t445;
    *(uint8_t*)0x7fff001feda6 = t446;
    *(uint8_t*)0x7fff001feda5 = t447;
    *(uint8_t*)0x7fff001feda4 = t448;
    *(uint8_t*)0x7fff001feda3 = t449;
    *(uint8_t*)0x7fff001feda2 = t450;
    *(uint8_t*)0x7fff001feda1 = t451;
    *(uint64_t*)0x7fff001feda0 = v4281;

    // 0x141108a4c: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t452;
    *(uint8_t*)0x7fff001fedae = t453;
    *(uint8_t*)0x7fff001fedad = t454;
    *(uint8_t*)0x7fff001fedac = t455;
    *(uint8_t*)0x7fff001fedab = t456;
    *(uint8_t*)0x7fff001fedaa = t457;
    *(uint8_t*)0x7fff001feda9 = t458;
    *(uint64_t*)0x7fff001feda8 = v4310;

    // 0x141108a5f: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t459;
    *(uint8_t*)0x7fff001fee2e = t460;
    *(uint8_t*)0x7fff001fee2d = t461;
    *(uint8_t*)0x7fff001fee2c = t462;
    *(uint8_t*)0x7fff001fee2b = t463;
    *(uint8_t*)0x7fff001fee2a = t464;
    *(uint8_t*)0x7fff001fee29 = t465;
    *(uint64_t*)0x7fff001fee28 = v4335;

    // 0x141108a9e: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t466;
    *(uint8_t*)0x7fff001fee26 = t467;
    *(uint8_t*)0x7fff001fee25 = t468;
    *(uint8_t*)0x7fff001fee24 = t469;
    *(uint8_t*)0x7fff001fee23 = t470;
    *(uint8_t*)0x7fff001fee22 = t471;
    *(uint8_t*)0x7fff001fee21 = t472;
    *(uint64_t*)0x7fff001fee20 = v4407;

    // 0x141108ae9: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t473;
    *(uint8_t*)0x7fff001fee16 = t474;
    *(uint8_t*)0x7fff001fee15 = t475;
    *(uint8_t*)0x7fff001fee14 = t476;
    *(uint8_t*)0x7fff001fee13 = t477;
    *(uint8_t*)0x7fff001fee12 = t478;
    *(uint8_t*)0x7fff001fee11 = t479;
    *(uint64_t*)0x7fff001fee10 = v4494;

    // 0x141108b27: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t480;
    *(uint8_t*)0x7fff001fee1e = t481;
    *(uint8_t*)0x7fff001fee1d = t482;
    *(uint8_t*)0x7fff001fee1c = t483;
    *(uint8_t*)0x7fff001fee1b = t484;
    *(uint8_t*)0x7fff001fee1a = t485;
    *(uint8_t*)0x7fff001fee19 = t486;
    *(uint64_t*)0x7fff001fee18 = v4566;

    // 0x141108c6c: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v4908;

    // 0x141108c8b: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v4947;

    // 0x141108c97: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4964;

    // 0x141108c9f: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v4979;

    // 0x141108cab: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4996;

    // 0x141108cc4: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v5028;

    // 0x141108ccc: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5043;

    // 0x141108cd7: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v5058;

    // 0x141108d44: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141108d4c: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141108d57: mov qword ptr [r8 + rsi], rax
    *(uint64_t*)0x7fff001fedc8 = v5230;

    // 0x141108d87: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x11;
    *(uint8_t*)0x7fff001fed36 = 0xa4;
    *(uint8_t*)0x7fff001fed35 = 0xe3;
    *(uint8_t*)0x7fff001fed34 = 0xa;
    *(uint8_t*)0x7fff001fed33 = 0xe0;
    *(uint8_t*)0x7fff001fed32 = 0x39;
    *(uint8_t*)0x7fff001fed31 = 0x8;
    *(uint64_t*)0x7fff001fed30 = v5276;

    // 0x141108e2a: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x11;
    *(uint8_t*)0x7fff001fed5e = 0xa4;
    *(uint8_t*)0x7fff001fed5d = 0xe3;
    *(uint8_t*)0x7fff001fed5c = 0xa;
    *(uint8_t*)0x7fff001fed5b = 0xe0;
    *(uint8_t*)0x7fff001fed5a = 0x39;
    *(uint8_t*)0x7fff001fed59 = 0x8;
    *(uint64_t*)0x7fff001fed58 = v5490;

    // 0x141108e34: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t487;
    *(uint8_t*)0x7fff001fedae = t488;
    *(uint8_t*)0x7fff001fedad = t489;
    *(uint8_t*)0x7fff001fedac = t490;
    *(uint8_t*)0x7fff001fedab = t491;
    *(uint8_t*)0x7fff001fedaa = t492;
    *(uint8_t*)0x7fff001feda9 = t493;
    *(uint64_t*)0x7fff001feda8 = v5509;

    // 0x141108e5d: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5560;

    // 0x141108e99: mov qword ptr [r8 + r14], rcx
    *(uint64_t*)0x7fff001fedc8 = v5617;

    // 0x141108eb9: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5666;

    // 0x141108f03: cmp r8, rax
    *(bytes<0>*)<sym> = t494;

    // 0x141108f09: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5770;

    // 0x141108f18: and eax, edx
    *(bytes<0>*)<sym> = t495;

    // 0x141108f1d: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t496;
    *(uint8_t*)0x7fff001fee2e = t497;
    *(uint8_t*)0x7fff001fee2d = t498;
    *(uint8_t*)0x7fff001fee2c = t499;
    *(uint8_t*)0x7fff001fee2b = t500;
    *(uint8_t*)0x7fff001fee2a = t501;
    *(uint8_t*)0x7fff001fee29 = t502;
    *(uint64_t*)0x7fff001fee28 = v5788;

    // 0x141108fe4: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6007;

    // 0x14110900f: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5818;

    // 0x141109036: mov qword ptr [r14 + rcx], rsi
    *(uint8_t*)0x7fff001fedcf = t503;
    *(uint8_t*)0x7fff001fedce = t504;
    *(uint8_t*)0x7fff001fedcd = t505;
    *(uint8_t*)0x7fff001fedcc = t506;
    *(uint8_t*)0x7fff001fedcb = t507;
    *(uint8_t*)0x7fff001fedca = t508;
    *(uint8_t*)0x7fff001fedc9 = t509;
    *(uint64_t*)0x7fff001fedc8 = v6103;

    // 0x14110903e: mov dword ptr [rsi + rcx], r11d
    *(uint8_t*)0x7fff001fedcb = 0xcb;
    *(uint8_t*)0x7fff001fedca = 0xec;
    *(uint8_t*)0x7fff001fedc9 = 0x7c;
    *(uint32_t*)0x7fff001fedc8 = 0xcbec7c52;

    // 0x14110905c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd71e2f4b070093d5;

    // 0x14110906f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6170;

    // 0x1411090a2: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0xaf;
    *(uint8_t*)0x7fff001fed2e = 0xe7;
    *(uint8_t*)0x7fff001fed2d = 0x2a;
    *(uint8_t*)0x7fff001fed2c = 0x34;
    *(uint8_t*)0x7fff001fed2b = 0xee;
    *(uint8_t*)0x7fff001fed2a = 0xd6;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v6241;

    // 0x14110916a: movzx eax, byte ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t510;

    // 0x141109179: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t511;
    *(uint8_t*)0x7fff001fed66 = t512;
    *(uint8_t*)0x7fff001fed65 = t513;
    *(uint8_t*)0x7fff001fed64 = t514;
    *(uint8_t*)0x7fff001fed63 = t515;
    *(uint8_t*)0x7fff001fed62 = t516;
    *(uint8_t*)0x7fff001fed61 = t517;
    *(uint64_t*)0x7fff001fed60 = v6485;

    // 0x14110919a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6520;

    // 0x1411091ad: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = v6108;
    *(uint8_t*)0x7fff001fedfe = v6109;
    *(uint8_t*)0x7fff001fedfd = v6110;
    *(uint8_t*)0x7fff001fedfc = v6111;
    *(uint8_t*)0x7fff001fedfb = v6121;
    *(uint8_t*)0x7fff001fedfa = v6122;
    *(uint8_t*)0x7fff001fedf9 = v6123;
    *(uint64_t*)0x7fff001fedf8 = v6551;

    // 0x1411091bc: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = v6108;
    *(uint8_t*)0x7fff001fedb6 = v6109;
    *(uint8_t*)0x7fff001fedb5 = v6110;
    *(uint8_t*)0x7fff001fedb4 = v6111;
    *(uint8_t*)0x7fff001fedb3 = v6121;
    *(uint8_t*)0x7fff001fedb2 = v6122;
    *(uint8_t*)0x7fff001fedb1 = v6123;
    *(uint64_t*)0x7fff001fedb0 = v6566;

    // 0x1411091c8: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = v6108;
    *(uint8_t*)0x7fff001fedc6 = v6109;
    *(uint8_t*)0x7fff001fedc5 = v6110;
    *(uint8_t*)0x7fff001fedc4 = v6111;
    *(uint8_t*)0x7fff001fedc3 = v6121;
    *(uint8_t*)0x7fff001fedc2 = v6122;
    *(uint8_t*)0x7fff001fedc1 = v6123;
    *(uint64_t*)0x7fff001fedc0 = v6581;

    // 0x141109209: mov qword ptr [rcx + r11], r13
    *(uint8_t*)0x7fff001ff00f = 0x11;
    *(uint8_t*)0x7fff001ff00e = 0xa4;
    *(uint8_t*)0x7fff001ff00d = 0xe3;
    *(uint8_t*)0x7fff001ff00c = 0xa;
    *(uint8_t*)0x7fff001ff00b = 0xe0;
    *(uint8_t*)0x7fff001ff00a = 0x39;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v6640;

    // 0x141109229: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x6246cea75975c4e2;

    // 0x141109268: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0xbf;
    *(uint8_t*)0x7fff001fedbe = 0x54;
    *(uint8_t*)0x7fff001fedbd = 0x9c;
    *(uint8_t*)0x7fff001fedbc = 0xe6;
    *(uint8_t*)0x7fff001fedbb = 0x7;
    *(uint8_t*)0x7fff001fedba = 0xba;
    *(uint8_t*)0x7fff001fedb9 = 0x34;
    *(uint64_t*)0x7fff001fedb8 = v6761;

    // 0x141109342: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6743;

    // 0x141109349: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7090;

    // 0x141109350: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6820;

    // 0x141109357: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7119;

    // 0x141109375: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t518;
    *(uint8_t*)0x7fff001fede6 = t519;
    *(uint8_t*)0x7fff001fede5 = t520;
    *(uint8_t*)0x7fff001fede4 = t521;
    *(uint8_t*)0x7fff001fede3 = t522;
    *(uint8_t*)0x7fff001fede2 = t523;
    *(uint8_t*)0x7fff001fede1 = t524;
    *(uint64_t*)0x7fff001fede0 = v7159;

    // 0x141109380: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t518;
    *(uint8_t*)0x7fff001fee46 = t519;
    *(uint8_t*)0x7fff001fee45 = t520;
    *(uint8_t*)0x7fff001fee44 = t521;
    *(uint8_t*)0x7fff001fee43 = t522;
    *(uint8_t*)0x7fff001fee42 = t523;
    *(uint8_t*)0x7fff001fee41 = t524;
    *(uint64_t*)0x7fff001fee40 = v7159;

    // 0x141109384: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t525;
    *(uint8_t*)0x7fff001fee4e = t526;
    *(uint8_t*)0x7fff001fee4d = t527;
    *(uint8_t*)0x7fff001fee4c = t528;
    *(uint8_t*)0x7fff001fee4b = t529;
    *(uint8_t*)0x7fff001fee4a = t530;
    *(uint8_t*)0x7fff001fee49 = t531;
    *(uint64_t*)0x7fff001fee48 = v7141;

    // 0x1411093bf: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6907;

    // 0x1411093e8: cmp rcx, 0x20
    *(bytes<0>*)<sym> = 0x14b65a9c00;

    // 0x1411094a9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfffffff4b65a9c00;

    // 0x1411094dd: cmp r11, 0x10
    *(bytes<0>*)<sym> = 0x14b65a9c00;

    // 0x1411094e5: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t532;
    *(uint8_t*)0x7fff001fee76 = t533;
    *(uint8_t*)0x7fff001fee75 = t534;
    *(uint8_t*)0x7fff001fee74 = t535;
    *(uint8_t*)0x7fff001fee73 = t536;
    *(uint8_t*)0x7fff001fee72 = t537;
    *(uint8_t*)0x7fff001fee71 = t538;
    *(uint64_t*)0x7fff001fee70 = v7288;

    // 0x141109551: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7783;

    // 0x1411095a7: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t539;
    *(uint8_t*)0x7fff001fee96 = t540;
    *(uint8_t*)0x7fff001fee95 = t541;
    *(uint8_t*)0x7fff001fee94 = t542;
    *(uint8_t*)0x7fff001fee93 = t543;
    *(uint8_t*)0x7fff001fee92 = t544;
    *(uint8_t*)0x7fff001fee91 = t545;
    *(uint64_t*)0x7fff001fee90 = v7868;

    // 0x1411095bc: mov esi, ecx
    *(bytes<0>*)<sym> = t546;

    // 0x1411095be: or esi, edx
    *(bytes<0>*)<sym> = t547;

    // 0x1411095cc: cmp rdi, r8
    *(bytes<0>*)<sym> = t548;

    // 0x1411095d2: add eax, ecx
    *(bytes<0>*)<sym> = t549;

    // 0x1411095da: cmp rdi, rcx
    *(bytes<0>*)<sym> = t550;

    // 0x1411095dd: sbb eax, esi
    *(bytes<0>*)<sym> = t551;

    // 0x1411095df: add eax, edx
    *(bytes<0>*)<sym> = t552;

    // 0x1411095fa: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t553;
    *(uint8_t*)0x7fff001fed86 = t554;
    *(uint8_t*)0x7fff001fed85 = t555;
    *(uint8_t*)0x7fff001fed84 = t556;
    *(uint8_t*)0x7fff001fed83 = t557;
    *(uint8_t*)0x7fff001fed82 = t558;
    *(uint8_t*)0x7fff001fed81 = t559;
    *(uint64_t*)0x7fff001fed80 = v8002;

    // 0x141109612: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t560;
    *(uint8_t*)0x7fff001fef2e = t561;
    *(uint8_t*)0x7fff001fef2d = t562;
    *(uint8_t*)0x7fff001fef2c = t563;
    *(uint8_t*)0x7fff001fef2b = t564;
    *(uint8_t*)0x7fff001fef2a = t565;
    *(uint8_t*)0x7fff001fef29 = t566;
    *(uint64_t*)0x7fff001fef28 = v8034;

    // 0x14110965c: cmp rdx, rax
    *(bytes<0>*)<sym> = v8098;

    // 0x14110970f: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t567;
    *(uint8_t*)0x7fff001fef36 = t568;
    *(uint8_t*)0x7fff001fef35 = t569;
    *(uint8_t*)0x7fff001fef34 = t570;
    *(uint8_t*)0x7fff001fef33 = t571;
    *(uint8_t*)0x7fff001fef32 = t572;
    *(uint8_t*)0x7fff001fef31 = t573;
    *(uint64_t*)0x7fff001fef30 = v8379;

    // 0x14110973a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8416;

    // 0x1411097de: mov qword ptr [r12 + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t574;
    *(uint8_t*)0x7fff001fef46 = t575;
    *(uint8_t*)0x7fff001fef45 = t576;
    *(uint8_t*)0x7fff001fef44 = t577;
    *(uint8_t*)0x7fff001fef43 = t578;
    *(uint8_t*)0x7fff001fef42 = t579;
    *(uint8_t*)0x7fff001fef41 = t580;
    *(uint64_t*)0x7fff001fef40 = v8586;

    // 0x1411097ff: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t581;
    *(uint8_t*)0x7fff001fefb6 = t582;
    *(uint8_t*)0x7fff001fefb5 = t583;
    *(uint8_t*)0x7fff001fefb4 = t584;
    *(uint8_t*)0x7fff001fefb3 = t585;
    *(uint8_t*)0x7fff001fefb2 = t586;
    *(uint8_t*)0x7fff001fefb1 = t587;
    *(uint64_t*)0x7fff001fefb0 = v8621;

    // 0x141109899: mov qword ptr [r12 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = 0xf;
    *(uint8_t*)0x7fff001fefde = 0x56;
    *(uint8_t*)0x7fff001fefdd = 0x99;
    *(uint8_t*)0x7fff001fefdc = 0x96;
    *(uint8_t*)0x7fff001fefdb = 0x88;
    *(uint8_t*)0x7fff001fefda = 0xef;
    *(uint8_t*)0x7fff001fefd9 = 0xb4;
    *(uint64_t*)0x7fff001fefd8 = v8808;

    // 0x1411098ab: mov qword ptr [r12 + 0x1a0], r9
    *(uint8_t*)0x7fff001fefe7 = 0xea;
    *(uint8_t*)0x7fff001fefe6 = 0x5b;
    *(uint8_t*)0x7fff001fefe5 = 0x84;
    *(uint8_t*)0x7fff001fefe4 = 0x20;
    *(uint8_t*)0x7fff001fefe3 = 0x8d;
    *(uint8_t*)0x7fff001fefe2 = 0x12;
    *(uint8_t*)0x7fff001fefe1 = 0xaf;
    *(uint64_t*)0x7fff001fefe0 = v8827;

    // 0x1411098bd: mov qword ptr [r12 + 0x1a8], r9
    *(uint8_t*)0x7fff001fefef = 0x64;
    *(uint8_t*)0x7fff001fefee = 0xbe;
    *(uint8_t*)0x7fff001fefed = 0xe0;
    *(uint8_t*)0x7fff001fefec = 0x1d;
    *(uint8_t*)0x7fff001fefeb = 0xc9;
    *(uint8_t*)0x7fff001fefea = 0x36;
    *(uint8_t*)0x7fff001fefe9 = 0x43;
    *(uint64_t*)0x7fff001fefe8 = v8840;

    // 0x1411098cc: mov qword ptr [r12 + 0x1b0], r8
    *(uint8_t*)0x7fff001feff7 = t588;
    *(uint8_t*)0x7fff001feff6 = t589;
    *(uint8_t*)0x7fff001feff5 = t590;
    *(uint8_t*)0x7fff001feff4 = t591;
    *(uint8_t*)0x7fff001feff3 = t592;
    *(uint8_t*)0x7fff001feff2 = t593;
    *(uint8_t*)0x7fff001feff1 = t594;
    *(uint64_t*)0x7fff001feff0 = v8853;

    // 0x14044379d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x37;
    *(uint64_t*)0x7fff001fee38 = 0x1404437a2;

    // 0x1404437aa: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x37;
    *(uint64_t*)0x7fff001feff8 = 0x1404437ae;

    // 0x11a4e30ae03908f1: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t595;
    *(uint8_t*)0x11a4e30ae03908f1 = t595;

    // 0x11a4e30ae03908f3: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t596;
    *(uint8_t*)0x11a4e30ae03908f1 = t596;

    // 0x11a4e30ae03908f5: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t597;
    *(uint8_t*)0x11a4e30ae03908f1 = t597;

    // 0x11a4e30ae03908f7: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t598;
    *(uint8_t*)0x11a4e30ae03908f1 = t598;

    // 0x11a4e30ae03908f9: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t599;
    *(uint8_t*)0x11a4e30ae03908f1 = t599;

    // 0x11a4e30ae03908fb: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t600;
    *(uint8_t*)0x11a4e30ae03908f1 = t600;

    // 0x11a4e30ae03908fd: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t601;
    *(uint8_t*)0x11a4e30ae03908f1 = t601;

    // 0x11a4e30ae03908ff: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t602;
    *(uint8_t*)0x11a4e30ae03908f1 = t602;

    // 0x11a4e30ae0390901: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t603;
    *(uint8_t*)0x11a4e30ae03908f1 = t603;

    // 0x11a4e30ae0390903: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t604;
    *(uint8_t*)0x11a4e30ae03908f1 = t604;

    // 0x11a4e30ae0390905: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t605;
    *(uint8_t*)0x11a4e30ae03908f1 = t605;

    // 0x11a4e30ae0390907: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t606;
    *(uint8_t*)0x11a4e30ae03908f1 = t606;

    // 0x11a4e30ae0390909: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t607;
    *(uint8_t*)0x11a4e30ae03908f1 = t607;

    // 0x11a4e30ae039090b: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t608;
    *(uint8_t*)0x11a4e30ae03908f1 = t608;

    // 0x11a4e30ae039090d: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t609;
    *(uint8_t*)0x11a4e30ae03908f1 = t609;

    // 0x11a4e30ae039090f: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t610;
    *(uint8_t*)0x11a4e30ae03908f1 = t610;

    // 0x11a4e30ae0390911: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t611;
    *(uint8_t*)0x11a4e30ae03908f1 = t611;

    // 0x11a4e30ae0390913: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t612;
    *(uint8_t*)0x11a4e30ae03908f1 = t612;

    // 0x11a4e30ae0390915: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t613;
    *(uint8_t*)0x11a4e30ae03908f1 = t613;

    // 0x11a4e30ae0390917: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t614;
    *(uint8_t*)0x11a4e30ae03908f1 = t614;

    // 0x11a4e30ae0390919: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t615;
    *(uint8_t*)0x11a4e30ae03908f1 = t615;

    // 0x11a4e30ae039091b: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t616;
    *(uint8_t*)0x11a4e30ae03908f1 = t616;

    // 0x11a4e30ae039091d: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t617;
    *(uint8_t*)0x11a4e30ae03908f1 = t617;

    // 0x11a4e30ae039091f: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t618;
    *(uint8_t*)0x11a4e30ae03908f1 = t618;

    // 0x11a4e30ae0390921: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t619;
    *(uint8_t*)0x11a4e30ae03908f1 = t619;

    // 0x11a4e30ae0390923: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t620;
    *(uint8_t*)0x11a4e30ae03908f1 = t620;

    // 0x11a4e30ae0390925: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t621;
    *(uint8_t*)0x11a4e30ae03908f1 = t621;

    // 0x11a4e30ae0390927: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t622;
    *(uint8_t*)0x11a4e30ae03908f1 = t622;

    // 0x11a4e30ae0390929: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t623;
    *(uint8_t*)0x11a4e30ae03908f1 = t623;

    // 0x11a4e30ae039092b: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t624;
    *(uint8_t*)0x11a4e30ae03908f1 = t624;

    // 0x11a4e30ae039092d: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t625;
    *(uint8_t*)0x11a4e30ae03908f1 = t625;

    // 0x11a4e30ae039092f: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t626;
    *(uint8_t*)0x11a4e30ae03908f1 = t626;

    // 0x11a4e30ae0390931: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t627;
    *(uint8_t*)0x11a4e30ae03908f1 = t627;

    // 0x11a4e30ae0390933: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t628;
    *(uint8_t*)0x11a4e30ae03908f1 = t628;

    // 0x11a4e30ae0390935: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t629;
    *(uint8_t*)0x11a4e30ae03908f1 = t629;

    // 0x11a4e30ae0390937: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t630;
    *(uint8_t*)0x11a4e30ae03908f1 = t630;

    // 0x11a4e30ae0390939: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t631;
    *(uint8_t*)0x11a4e30ae03908f1 = t631;

    // 0x11a4e30ae039093b: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t632;
    *(uint8_t*)0x11a4e30ae03908f1 = t632;

    // 0x11a4e30ae039093d: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t633;
    *(uint8_t*)0x11a4e30ae03908f1 = t633;

    // 0x11a4e30ae039093f: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t634;
    *(uint8_t*)0x11a4e30ae03908f1 = t634;

    // 0x11a4e30ae0390941: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t635;
    *(uint8_t*)0x11a4e30ae03908f1 = t635;

    // 0x11a4e30ae0390943: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t636;
    *(uint8_t*)0x11a4e30ae03908f1 = t636;

    // 0x11a4e30ae0390945: add byte ptr [rax], al
    *(uint8_t*)0x11a4e30ae03908f1 = t637;
    *(uint8_t*)0x11a4e30ae03908f1 = t637;
```
