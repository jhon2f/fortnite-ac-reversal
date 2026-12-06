# Devirtualized pseudocode — chain driver_140451e22

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140451e22` |
| seed | `0x2de23e71fe749140` |
| insns_emulated | `2848` |
| expected_insns | `834` |
| halt_reason | `cpu_fault=3 (disasm='shufps xmm9, xmm5, 0xcc' va=0x14001aeb1)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14001aeb1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2602 |
| raw mem_writes | 2566 |
| stmts after lifting | 5168 |
| constant-only writes before fold | 3861 |
| constant-only writes after fold  | 3861 |
| byte-stores coalesced | 273 |
| stmts killed by DCE | 2989 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x4
   rcx = 0x2
   rdx = 0x0
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001feea0
   rip = 0x14001aeb1
```

## CSE common sub-expressions

```
    t1 = (v3051 ^ v3049)
    t2 = (v3055 * v3049)
    t3 = (v3066 >> 0x3c)
    t4 = (v3075 >> 0x20)
    t5 = (v3077 >> (zext<64>(extract<7:0>(v3068)) & 0x3f))
    t6 = (v3084 ^ v3062)
    t7 = (v3091 * v3049)
    t8 = (v3106 ^ v3104)
    t9 = (v3110 * v3104)
   t10 = (v3121 >> 0x3c)
   t11 = (v3130 >> 0x20)
   t12 = (v3132 >> (zext<64>(extract<7:0>(v3123)) & 0x3f))
   t13 = (v3139 ^ v3117)
   t14 = (v3146 * v3104)
   t15 = (v3153 ^ v3102)
   t16 = (v3166 ^ v3157)
   t17 = (v3177 ^ v3175)
   t18 = (v3192 * v3175)
   t19 = (v3203 >> 0x3c)
   t20 = (v3212 >> 0x20)
   t21 = (v3214 >> (zext<64>(extract<7:0>(v3205)) & 0x3f))
   t22 = (v3221 ^ v3199)
   t23 = (v3228 * v3175)
   t24 = (v3235 ^ v3164)
   t25 = (v3257 ^ v3239)
   t26 = (v3259 | v3168)
   t27 = concat(0x0, ((v3278 == 1) ? 0x1 : 0x0))
   t28 = (v3284 ^ v3282)
   t29 = (v3286 * v3282)
   t30 = (v3297 >> 0x3c)
   t31 = (v3306 >> 0x20)
   t32 = (v3308 >> (zext<64>(extract<7:0>(v3299)) & 0x3f))
   t33 = (v3315 ^ v3293)
   t34 = (v3322 * v3282)
   t35 = (v3329 ^ v3164)
   t36 = concat(0x0, ((v3355 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3403)
   t38 = (v3742 ^ v3740)
   t39 = (v3746 * v3740)
   t40 = (v3757 >> 0x3c)
   t41 = (v3766 >> 0x20)
   t42 = (v3768 >> (zext<64>(extract<7:0>(v3759)) & 0x3f))
   t43 = (v3784 ^ v3782)
   t44 = (v3786 * v3782)
   t45 = (v3797 >> 0x3c)
   t46 = (v3806 >> 0x20)
   t47 = (v3808 >> (zext<64>(extract<7:0>(v3799)) & 0x3f))
   t48 = (v3775 ^ v3753)
   t49 = (v3822 * v3740)
   t50 = (v3815 ^ v3793)
   t51 = (v3833 * v3782)
   t52 = (v3829 ^ v3840)
   t53 = (v3851 ^ v3844)
   t54 = (v3873 ^ v3860)
   t55 = (v3875 * v3860)
   t56 = (v3886 >> 0x3c)
   t57 = (v3895 >> 0x20)
   t58 = (v3897 >> (zext<64>(extract<7:0>(v3888)) & 0x3f))
   t59 = (v3904 ^ v3882)
   t60 = (v3911 * v3860)
   t61 = (v3918 ^ v3840)
   t62 = (v3940 ^ v3922)
   t63 = (v3951 ^ v3949)
   t64 = (v3953 * v3949)
   t65 = (v3964 >> 0x3c)
   t66 = (v3973 >> 0x20)
   t67 = (v3975 >> (zext<64>(extract<7:0>(v3966)) & 0x3f))
   t68 = (v3942 | v3853)
   t69 = (v3982 ^ v3960)
   t70 = (v3996 * v3949)
   t71 = (v4003 ^ v3840)
   t72 = (v4014 ^ v4007)
   t73 = (v4016 | v3989)
   t74 = concat(0x0, ((v4044 == 1) ? 0x1 : 0x0))
   t75 = (v4052 ^ v4050)
   t76 = (v4054 * v4050)
   t77 = (v4065 >> 0x3c)
   t78 = (v4074 >> 0x20)
   t79 = (v4076 >> (zext<64>(extract<7:0>(v4067)) & 0x3f))
   t80 = (v4083 ^ v4061)
   t81 = (v4110 * v4050)
   t82 = (v4125 ^ v4121)
   t83 = (v4127 * v4121)
   t84 = (v4138 >> 0x3c)
   t85 = (v4147 >> 0x20)
   t86 = (v4149 >> (zext<64>(extract<7:0>(v4140)) & 0x3f))
   t87 = (v4156 ^ v4134)
   t88 = (v4163 * v4121)
   t89 = (v4117 ^ v4170)
   t90 = concat(extract<63:8>(v4187), ((v4202 == 1) ? 0x1 : 0x0))
   t91 = (v4208 ^ v4206)
   t92 = (v4223 * v4206)
   t93 = (v4234 >> 0x3c)
   t94 = (v4243 >> 0x20)
   t95 = (v4245 >> (zext<64>(extract<7:0>(v4236)) & 0x3f))
   t96 = (v4252 ^ v4230)
   t97 = (v4259 * v4206)
   t98 = (v4266 ^ v4170)
   t99 = concat(0xc95951b46948ad, ((v4296 == 1) ? 0x1 : 0x0))
  t100 = (v4302 ^ v4300)
  t101 = (v4304 * v4300)
  t102 = (v4315 >> 0x3c)
  t103 = (v4324 >> 0x20)
  t104 = (v4326 >> (zext<64>(extract<7:0>(v4317)) & 0x3f))
  t105 = (v4333 ^ v4311)
  t106 = (v4340 * v4300)
  t107 = (v4347 ^ v4170)
  t108 = concat(0xc4bf8c0d5b9a0e, ((v4366 == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v4370)
  t110 = concat(extract<63:8>(v4371), (((v4296 == 1) ? 0x1 : 0x0) & ((v4202 == 1) ? 0x1 : 0x0)))
  t111 = concat(extract<63:8>(v4187), (((v4202 == 1) ? 0x1 : 0x0) & ((v4366 == 1) ? 0x1 : 0x0)))
  t112 = concat(extract<63:8>(v4187), ((((v4202 == 1) ? 0x1 : 0x0) & ((v4366 == 1) ? 0x1 : 0x0)) & ((v4296 == 1) ? 0x1 : 0x0)))
  t113 = zext<?>(v4413)
  t114 = concat(extract<63:8>(v4371), ((((v4296 == 1) ? 0x1 : 0x0) & ((v4202 == 1) ? 0x1 : 0x0)) & ((v4366 == 1) ? 0x1 : 0x0)))
  t115 = zext<?>(v4450)
  t116 = (v4586 | v4588)
  t117 = (v4615 * v4597)
  t118 = (v4621 + v4617)
  t119 = (v4623 * v2057)
  t120 = (v4849 ^ v4847)
  t121 = (v4851 * v4847)
  t122 = (v4862 >> 0x3c)
  t123 = (v4871 >> 0x20)
  t124 = (v4873 >> (zext<64>(extract<7:0>(v4864)) & 0x3f))
  t125 = (v4880 ^ v4858)
  t126 = (v4926 | v4588)
  t127 = (v4911 * v4847)
  t128 = (v5049 ^ v3164)
  t129 = (v5089 + v5053)
  t130 = (v5091 * v4588)
  t131 = (v5103 - v5099)
  t132 = (v5113 + v5099)
  t133 = (v5127 - v5119)
  t134 = (v5137 + v5129)
  t135 = (v5149 ^ v5147)
  t136 = (v5151 * v5147)
  t137 = (v5162 >> 0x3c)
  t138 = (v5171 >> 0x20)
  t139 = (v5173 >> (zext<64>(extract<7:0>(v5164)) & 0x3f))
  t140 = (v5180 ^ v5158)
  t141 = (v5199 * v5147)
  t142 = (v5206 ^ v3840)
  t143 = (v5228 - v5191)
  t144 = (v5242 - v5191)
  t145 = (v5262 ^ v5260)
  t146 = (v5264 * v5260)
  t147 = (v5275 >> 0x3c)
  t148 = (v5284 >> 0x20)
  t149 = (v5286 >> (zext<64>(extract<7:0>(v5277)) & 0x3f))
  t150 = (v5300 + v5252)
  t151 = (v5293 ^ v5271)
  t152 = (v5310 * v5260)
  t153 = (v5317 ^ v4170)
  t154 = (v5353 - v5191)
  t155 = (v5379 - v5345)
  t156 = (v5403 + v5395)
  t157 = (v5345 + v4648)
  t158 = (v5429 + v5421)
  t159 = (v5466 * v4661)
  t160 = (v4588 * v4661)
  t161 = (v5478 * v5476)
  t162 = (v5480 + v5468)
  t163 = (v5472 * v5464)
  t164 = (v5496 * v4661)
  t165 = (v5502 + v5498)
  t166 = (v5512 + v5504)
  t167 = (v4661 * v5476)
  t168 = (v5514 + v5492)
  t169 = (v5522 + v5492)
  t170 = (v5484 + v5542)
  t171 = (v5534 - v5542)
  t172 = (v5657 - v5659)
  t173 = (v5694 * v5696)
  t174 = (v5702 * v5696)
  t175 = (v5710 * v5708)
  t176 = (v5712 + v5698)
  t177 = (v5704 * v5692)
  t178 = (v5728 * v5696)
  t179 = (v5696 * v5708)
  t180 = (v5730 + v5724)
  t181 = (v5734 + v5724)
  t182 = -(v5870)
  t183 = zext<?>(v6063)
  t184 = zext<?>(v6070)
  t185 = zext<?>(v6073)
  t186 = zext<?>(v6081)
  t187 = concat(extract<63:16>(v6074), (extract<15:0>(v6073) + zext<?>(v6091)))
  t188 = zext<?>(v6105)
  t189 = zext<?>(v6113)
  t190 = (v6121 * v6114)
  t191 = (v6127 * v6114)
  t192 = (v6123 - v6061)
  t193 = (v6129 - v6061)
  t194 = (v6201 + v5053)
  t195 = (v6203 * v6211)
  t196 = (v5082 - v6213)
  t197 = (v6225 + v6217)
  t198 = -(v6277)
  t199 = (v6287 - v4648)
  t200 = (v6260 + v6289)
  t201 = (v6317 + v6309)
  t202 = (v6327 * v6211)
  t203 = (v6333 + v6329)
  t204 = (v6329 - v6343)
  t205 = (v6355 + v6347)
  t206 = (v6377 + v6369)
  t207 = (v6405 + v6397)
  t208 = (v6439 * v6419)
  t209 = (v6484 * v4597)
  t210 = (v6490 + v6486)
  t211 = (v6492 * v3108)
  t212 = (v6526 - v6519)
  t213 = (v6536 + v6528)
  t214 = (v6595 + v6587)
  t215 = (v6241 + v6605)
  t216 = (v6631 + v6623)
  t217 = (v6666 + v5210)
  t218 = (v6684 - v6680)
  t219 = (v6700 + v6692)
  t220 = (v6761 * v3404)
  t221 = (v6775 + v6767)
  t222 = (v6763 + v6680)
  t223 = (v6789 + v6343)
  t224 = (v6837 + v6829)
  t225 = (v6839 + v5445)
  t226 = (0x20 + v7685)
  t227 = extract<63:56>(v2048)
  t228 = extract<55:48>(v2048)
  t229 = extract<47:40>(v2048)
  t230 = extract<39:32>(v2048)
  t231 = extract<31:24>(v2048)
  t232 = extract<23:16>(v2048)
  t233 = extract<15:8>(v2048)
  t234 = extract<63:56>(v2050)
  t235 = extract<55:48>(v2050)
  t236 = extract<47:40>(v2050)
  t237 = extract<39:32>(v2050)
  t238 = extract<31:24>(v2050)
  t239 = extract<23:16>(v2050)
  t240 = extract<15:8>(v2050)
  t241 = extract<63:56>(v2054)
  t242 = extract<55:48>(v2054)
  t243 = extract<47:40>(v2054)
  t244 = extract<39:32>(v2054)
  t245 = extract<31:24>(v2054)
  t246 = extract<23:16>(v2054)
  t247 = extract<15:8>(v2054)
  t248 = extract<63:56>(v2058)
  t249 = extract<55:48>(v2058)
  t250 = extract<47:40>(v2058)
  t251 = extract<39:32>(v2058)
  t252 = extract<31:24>(v2058)
  t253 = extract<23:16>(v2058)
  t254 = extract<15:8>(v2058)
  t255 = extract<63:56>(v2056)
  t256 = extract<55:48>(v2056)
  t257 = extract<47:40>(v2056)
  t258 = extract<39:32>(v2056)
  t259 = extract<31:24>(v2056)
  t260 = extract<23:16>(v2056)
  t261 = extract<15:8>(v2056)
  t262 = extract<63:56>(v2051)
  t263 = extract<55:48>(v2051)
  t264 = extract<47:40>(v2051)
  t265 = extract<39:32>(v2051)
  t266 = extract<31:24>(v2051)
  t267 = extract<23:16>(v2051)
  t268 = extract<15:8>(v2051)
  t269 = extract<63:56>(v2053)
  t270 = extract<55:48>(v2053)
  t271 = extract<47:40>(v2053)
  t272 = extract<39:32>(v2053)
  t273 = extract<31:24>(v2053)
  t274 = extract<23:16>(v2053)
  t275 = extract<15:8>(v2053)
  t276 = extract<63:56>(v2055)
  t277 = extract<55:48>(v2055)
  t278 = extract<47:40>(v2055)
  t279 = extract<39:32>(v2055)
  t280 = extract<31:24>(v2055)
  t281 = extract<23:16>(v2055)
  t282 = extract<15:8>(v2055)
  t283 = extract<63:56>(v2057)
  t284 = extract<55:48>(v2057)
  t285 = extract<47:40>(v2057)
  t286 = extract<39:32>(v2057)
  t287 = extract<31:24>(v2057)
  t288 = extract<23:16>(v2057)
  t289 = extract<15:8>(v2057)
  t290 = extract<63:56>(v2403)
  t291 = extract<55:48>(v2403)
  t292 = extract<47:40>(v2403)
  t293 = extract<39:32>(v2403)
  t294 = extract<31:24>(v2403)
  t295 = extract<23:16>(v2403)
  t296 = extract<15:8>(v2403)
  t297 = extract<63:56>(v2059)
  t298 = extract<55:48>(v2059)
  t299 = extract<47:40>(v2059)
  t300 = extract<39:32>(v2059)
  t301 = extract<31:24>(v2059)
  t302 = extract<23:16>(v2059)
  t303 = extract<15:8>(v2059)
  t304 = extract<63:56>(v2049)
  t305 = extract<55:48>(v2049)
  t306 = extract<47:40>(v2049)
  t307 = extract<39:32>(v2049)
  t308 = extract<31:24>(v2049)
  t309 = extract<23:16>(v2049)
  t310 = extract<15:8>(v2049)
  t311 = extract<63:56>(v3108)
  t312 = extract<55:48>(v3108)
  t313 = extract<47:40>(v3108)
  t314 = extract<39:32>(v3108)
  t315 = extract<31:24>(v3108)
  t316 = extract<23:16>(v3108)
  t317 = extract<15:8>(v3108)
  t318 = extract<63:56>(v3164)
  t319 = extract<55:48>(v3164)
  t320 = extract<47:40>(v3164)
  t321 = extract<39:32>(v3164)
  t322 = extract<31:24>(v3164)
  t323 = extract<23:16>(v3164)
  t324 = extract<15:8>(v3164)
  t325 = (v3333 - v3340)
  t326 = (extract<31:0>(v3359) & extract<31:0>(v3280))
  t327 = extract<63:56>(v3404)
  t328 = extract<55:48>(v3404)
  t329 = extract<47:40>(v3404)
  t330 = extract<39:32>(v3404)
  t331 = extract<31:24>(v3403)
  t332 = extract<23:16>(v3403)
  t333 = extract<15:8>(v3403)
  t334 = extract<63:56>(v3744)
  t335 = extract<55:48>(v3744)
  t336 = extract<47:40>(v3744)
  t337 = extract<39:32>(v3744)
  t338 = extract<31:24>(v3744)
  t339 = extract<23:16>(v3744)
  t340 = extract<15:8>(v3744)
  t341 = extract<63:56>(v3840)
  t342 = extract<55:48>(v3840)
  t343 = extract<47:40>(v3840)
  t344 = extract<39:32>(v3840)
  t345 = extract<31:24>(v3840)
  t346 = extract<23:16>(v3840)
  t347 = extract<15:8>(v3840)
  t348 = (v4187 - v4194)
  t349 = extract<63:56>(v4123)
  t350 = extract<55:48>(v4123)
  t351 = extract<47:40>(v4123)
  t352 = extract<39:32>(v4123)
  t353 = extract<31:24>(v4123)
  t354 = extract<23:16>(v4123)
  t355 = extract<15:8>(v4123)
  t356 = extract<63:56>(v4170)
  t357 = extract<55:48>(v4170)
  t358 = extract<47:40>(v4170)
  t359 = extract<39:32>(v4170)
  t360 = extract<31:24>(v4170)
  t361 = extract<23:16>(v4170)
  t362 = extract<15:8>(v4170)
  t363 = (v4270 - v4288)
  t364 = (v4351 - v4358)
  t365 = extract<31:0>(v4298)
  t366 = ((((v4202 == 1) ? 0x1 : 0x0) & ((v4366 == 1) ? 0x1 : 0x0)) & ((v4296 == 1) ? 0x1 : 0x0))
  t367 = zext<?>(v4412)
  t368 = ((((v4296 == 1) ? 0x1 : 0x0) & ((v4202 == 1) ? 0x1 : 0x0)) & ((v4366 == 1) ? 0x1 : 0x0))
  t369 = zext<?>(v4449)
  t370 = extract<63:56>(v4597)
  t371 = extract<55:48>(v4597)
  t372 = extract<47:40>(v4597)
  t373 = extract<39:32>(v4597)
  t374 = extract<31:24>(v4597)
  t375 = extract<23:16>(v4597)
  t376 = extract<15:8>(v4597)
  t377 = extract<63:56>(v4633)
  t378 = extract<55:48>(v4633)
  t379 = extract<47:40>(v4633)
  t380 = extract<39:32>(v4633)
  t381 = extract<31:24>(v4633)
  t382 = extract<23:16>(v4633)
  t383 = extract<15:8>(v4633)
  t384 = extract<63:56>(v4676)
  t385 = extract<55:48>(v4676)
  t386 = extract<47:40>(v4676)
  t387 = extract<39:32>(v4676)
  t388 = extract<31:24>(v4676)
  t389 = extract<23:16>(v4676)
  t390 = extract<15:8>(v4676)
  t391 = extract<63:56>(v4689)
  t392 = extract<55:48>(v4689)
  t393 = extract<47:40>(v4689)
  t394 = extract<39:32>(v4689)
  t395 = extract<31:24>(v4689)
  t396 = extract<23:16>(v4689)
  t397 = extract<15:8>(v4689)
  t398 = extract<63:56>(v4702)
  t399 = extract<55:48>(v4702)
  t400 = extract<47:40>(v4702)
  t401 = extract<39:32>(v4702)
  t402 = extract<31:24>(v4702)
  t403 = extract<23:16>(v4702)
  t404 = extract<15:8>(v4702)
  t405 = extract<63:56>(v4715)
  t406 = extract<55:48>(v4715)
  t407 = extract<47:40>(v4715)
  t408 = extract<39:32>(v4715)
  t409 = extract<31:24>(v4715)
  t410 = extract<23:16>(v4715)
  t411 = extract<15:8>(v4715)
  t412 = extract<63:56>(v4728)
  t413 = extract<55:48>(v4728)
  t414 = extract<47:40>(v4728)
  t415 = extract<39:32>(v4728)
  t416 = extract<31:24>(v4728)
  t417 = extract<23:16>(v4728)
  t418 = extract<15:8>(v4728)
  t419 = extract<63:56>(v4940)
  t420 = extract<55:48>(v4940)
  t421 = extract<47:40>(v4940)
  t422 = extract<39:32>(v4940)
  t423 = extract<31:24>(v4940)
  t424 = extract<23:16>(v4940)
  t425 = extract<15:8>(v4940)
  t426 = extract<63:56>(v5053)
  t427 = extract<55:48>(v5053)
  t428 = extract<47:40>(v5053)
  t429 = extract<39:32>(v5053)
  t430 = extract<31:24>(v5053)
  t431 = extract<23:16>(v5053)
  t432 = extract<15:8>(v5053)
  t433 = extract<63:56>(v5210)
  t434 = extract<55:48>(v5210)
  t435 = extract<47:40>(v5210)
  t436 = extract<39:32>(v5210)
  t437 = extract<31:24>(v5210)
  t438 = extract<23:16>(v5210)
  t439 = extract<15:8>(v5210)
  t440 = extract<63:56>(v5321)
  t441 = extract<55:48>(v5321)
  t442 = extract<47:40>(v5321)
  t443 = extract<39:32>(v5321)
  t444 = extract<31:24>(v5321)
  t445 = extract<23:16>(v5321)
  t446 = extract<15:8>(v5321)
  t447 = extract<63:56>(v5445)
  t448 = extract<55:48>(v5445)
  t449 = extract<47:40>(v5445)
  t450 = extract<39:32>(v5445)
  t451 = extract<31:24>(v5445)
  t452 = extract<23:16>(v5445)
  t453 = extract<15:8>(v5445)
  t454 = extract<63:56>(v5566)
  t455 = extract<55:48>(v5566)
  t456 = extract<47:40>(v5566)
  t457 = extract<39:32>(v5566)
  t458 = extract<31:24>(v5566)
  t459 = extract<23:16>(v5566)
  t460 = extract<15:8>(v5566)
  t461 = extract<63:56>(v5673)
  t462 = extract<55:48>(v5673)
  t463 = extract<47:40>(v5673)
  t464 = extract<39:32>(v5673)
  t465 = extract<31:24>(v5673)
  t466 = extract<23:16>(v5673)
  t467 = extract<15:8>(v5673)
  t468 = extract<63:56>(v5778)
  t469 = extract<55:48>(v5778)
  t470 = extract<47:40>(v5778)
  t471 = extract<39:32>(v5778)
  t472 = extract<31:24>(v5778)
  t473 = extract<23:16>(v5778)
  t474 = extract<15:8>(v5778)
  t475 = extract<63:56>(v5912)
  t476 = extract<55:48>(v5912)
  t477 = extract<47:40>(v5912)
  t478 = extract<39:32>(v5912)
  t479 = extract<31:24>(v5912)
  t480 = extract<23:16>(v5912)
  t481 = extract<15:8>(v5912)
  t482 = extract<63:56>(v6046)
  t483 = extract<55:48>(v6046)
  t484 = extract<47:40>(v6046)
  t485 = extract<39:32>(v6046)
  t486 = extract<31:24>(v6046)
  t487 = extract<23:16>(v6046)
  t488 = extract<15:8>(v6046)
  t489 = (extract<31:0>(v6061) * 0xe9e9509)
  t490 = extract<31:0>((v6064 + v6068))
  t491 = (v6063 >> 0x12)
  t492 = (v6070 & 0x3ffff)
  t493 = (v6081 - 0x1000)
  t494 = (extract<31:0>(v6097) << 0x12)
  t495 = (v6105 | v6081)
  t496 = extract<63:56>(v6169)
  t497 = extract<55:48>(v6169)
  t498 = extract<47:40>(v6169)
  t499 = extract<39:32>(v6169)
  t500 = extract<31:24>(v6169)
  t501 = extract<23:16>(v6169)
  t502 = extract<15:8>(v6169)
  t503 = extract<63:56>(v6188)
  t504 = extract<55:48>(v6188)
  t505 = extract<47:40>(v6188)
  t506 = extract<39:32>(v6188)
  t507 = extract<31:24>(v6188)
  t508 = extract<23:16>(v6188)
  t509 = extract<15:8>(v6188)
  t510 = extract<63:56>(v6463)
  t511 = extract<55:48>(v6463)
  t512 = extract<47:40>(v6463)
  t513 = extract<39:32>(v6463)
  t514 = extract<31:24>(v6463)
  t515 = extract<23:16>(v6463)
  t516 = extract<15:8>(v6463)
  t517 = extract<63:56>(v6500)
  t518 = extract<55:48>(v6500)
  t519 = extract<47:40>(v6500)
  t520 = extract<39:32>(v6500)
  t521 = extract<31:24>(v6500)
  t522 = extract<23:16>(v6500)
  t523 = extract<15:8>(v6500)
  t524 = extract<63:56>(v6647)
  t525 = extract<55:48>(v6647)
  t526 = extract<47:40>(v6647)
  t527 = extract<39:32>(v6647)
  t528 = extract<31:24>(v6647)
  t529 = extract<23:16>(v6647)
  t530 = extract<15:8>(v6647)
  t531 = extract<63:56>(v6919)
  t532 = extract<55:48>(v6919)
  t533 = extract<47:40>(v6919)
  t534 = extract<39:32>(v6919)
  t535 = extract<31:24>(v6919)
  t536 = extract<23:16>(v6919)
  t537 = extract<15:8>(v6919)
  t538 = extract<63:56>(v6895)
  t539 = extract<55:48>(v6895)
  t540 = extract<47:40>(v6895)
  t541 = extract<39:32>(v6895)
  t542 = extract<31:24>(v6895)
  t543 = extract<23:16>(v6895)
  t544 = extract<15:8>(v6895)
  t545 = extract<63:56>(v6917)
  t546 = extract<55:48>(v6917)
  t547 = extract<47:40>(v6917)
  t548 = extract<39:32>(v6917)
  t549 = extract<31:24>(v6917)
  t550 = extract<23:16>(v6917)
  t551 = extract<15:8>(v6917)
  t552 = extract<63:56>(v6903)
  t553 = extract<55:48>(v6903)
  t554 = extract<47:40>(v6903)
  t555 = extract<39:32>(v6903)
  t556 = extract<31:24>(v6903)
  t557 = extract<23:16>(v6903)
  t558 = extract<15:8>(v6903)
  t559 = extract<63:56>(v6935)
  t560 = extract<55:48>(v6935)
  t561 = extract<47:40>(v6935)
  t562 = extract<39:32>(v6935)
  t563 = extract<31:24>(v6935)
  t564 = extract<23:16>(v6935)
  t565 = extract<15:8>(v6935)
  t566 = extract<63:56>(v6933)
  t567 = extract<55:48>(v6933)
  t568 = extract<47:40>(v6933)
  t569 = extract<39:32>(v6933)
  t570 = extract<31:24>(v6933)
  t571 = extract<23:16>(v6933)
  t572 = extract<15:8>(v6933)
  t573 = extract<63:56>(v7148)
  t574 = extract<55:48>(v7148)
  t575 = extract<47:40>(v7148)
  t576 = extract<39:32>(v7148)
  t577 = extract<31:24>(v7148)
  t578 = extract<23:16>(v7148)
  t579 = extract<15:8>(v7148)
  t580 = extract<63:56>(v7152)
  t581 = extract<55:48>(v7152)
  t582 = extract<47:40>(v7152)
  t583 = extract<39:32>(v7152)
  t584 = extract<31:24>(v7152)
  t585 = extract<23:16>(v7152)
  t586 = extract<15:8>(v7152)
  t587 = extract<63:56>(v6925)
  t588 = extract<55:48>(v6925)
  t589 = extract<47:40>(v6925)
  t590 = extract<39:32>(v6925)
  t591 = extract<31:24>(v6925)
  t592 = extract<23:16>(v6925)
  t593 = extract<15:8>(v6925)
  t594 = extract<63:56>(v7685)
  t595 = extract<55:48>(v7685)
  t596 = extract<47:40>(v7685)
  t597 = extract<39:32>(v7685)
  t598 = extract<31:24>(v7685)
  t599 = extract<23:16>(v7685)
  t600 = extract<15:8>(v7685)
  t601 = extract<63:56>(v7951)
  t602 = extract<55:48>(v7951)
  t603 = extract<47:40>(v7951)
  t604 = extract<39:32>(v7951)
  t605 = extract<31:24>(v7951)
  t606 = extract<23:16>(v7951)
  t607 = extract<15:8>(v7951)
  t608 = extract<63:56>(v8336)
  t609 = extract<55:48>(v8336)
  t610 = extract<47:40>(v8336)
  t611 = extract<39:32>(v8336)
  t612 = extract<31:24>(v8336)
  t613 = extract<23:16>(v8336)
  t614 = extract<15:8>(v8336)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141390605: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14060fdf6: mov rbp, rsp
    rbp = v2770;

    // 0x14060fe00: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x14060fe0c: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14060fe33: mov rsi, rdx
    rsi = v2833;

    // 0x14060fe36: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14060fe73: mov r9, rsi
    r9 = v2835;

    // 0x14060fe86: mov r8, r12
    r8 = v2673;

    // 0x14060fe9a: add r12, rcx
    r12 = v2905;

    // 0x14060fee6: mov rcx, qword ptr [r8 + 0x158]
    rcx = v2059;

    // 0x14060feed: mov r10, r8
    r10 = v2923;

    // 0x14060ff01: mov rsi, rcx
    rsi = v3032;

    // 0x14060ff04: mov rdi, rcx
    rdi = v3032;

    // 0x14060ff07: xor rsi, rdx
    rsi = t1;

    // 0x14060ff0a: imul rsi, rdx
    rsi = t2;

    // 0x14060ff0e: mov rcx, rsi
    rcx = v3062;

    // 0x14060ff11: shr rcx, 0x3c
    rcx = t3;

    // 0x14060ff15: mov r8, rsi
    r8 = v3062;

    // 0x14060ff18: shr r8, 0x20
    r8 = t4;

    // 0x14060ff1c: shr r8, cl
    r8 = t5;

    // 0x14060ff1f: xor r8, rsi
    r8 = t6;

    // 0x14060ff22: imul r8, rdx
    r8 = t7;

    // 0x14060ff26: mov rbx, r8
    rbx = v3098;

    // 0x14060ff33: mov rsi, rdi
    rsi = v3053;

    // 0x14060ff36: mov r8, rdi
    r8 = v3053;

    // 0x14060ff39: xor rsi, rdx
    rsi = t8;

    // 0x14060ff3c: imul rsi, rdx
    rsi = t9;

    // 0x14060ff40: mov rcx, rsi
    rcx = v3117;

    // 0x14060ff43: shr rcx, 0x3c
    rcx = t10;

    // 0x14060ff47: mov rdi, rsi
    rdi = v3117;

    // 0x14060ff4a: shr rdi, 0x20
    rdi = t11;

    // 0x14060ff4e: shr rdi, cl
    rdi = t12;

    // 0x14060ff51: xor rdi, rsi
    rdi = t13;

    // 0x14060ff54: imul rdi, rdx
    rdi = t14;

    // 0x14060ff58: xor rdi, rbx
    rdi = t15;

    // 0x14060ff5b: mov r14, rbx
    r14 = v3102;

    // 0x14060ff68: xor rsi, rdi
    rsi = t16;

    // 0x14060ff75: mov rdi, r8
    rdi = v3108;

    // 0x14060ff78: mov rbx, r8
    rbx = v3108;

    // 0x14060ff82: xor rdi, rdx
    rdi = t17;

    // 0x14060ff85: imul rdi, rdx
    rdi = t18;

    // 0x14060ff89: mov rcx, rdi
    rcx = v3199;

    // 0x14060ff8c: shr rcx, 0x3c
    rcx = t19;

    // 0x14060ff90: mov r8, rdi
    r8 = v3199;

    // 0x14060ff93: shr r8, 0x20
    r8 = t20;

    // 0x14060ff97: shr r8, cl
    r8 = t21;

    // 0x14060ff9a: xor r8, rdi
    r8 = t22;

    // 0x14060ff9d: imul r8, rdx
    r8 = t23;

    // 0x14060ffa1: xor r8, r14
    r8 = t24;

    // 0x14060ffb2: xor rcx, r8
    rcx = t25;

    // 0x14060ffb7: or rcx, rsi
    rcx = t26;

    // 0x14060ffba: sete dl
    rdx = t27;

    // 0x14060ffc7: mov rdi, rbx
    rdi = v3179;

    // 0x14060ffca: xor rdi, rsi
    rdi = t28;

    // 0x14060ffcd: imul rdi, rsi
    rdi = t29;

    // 0x14060ffd1: mov rcx, rdi
    rcx = v3293;

    // 0x14060ffd4: shr rcx, 0x3c
    rcx = t30;

    // 0x14060ffd8: mov r8, rdi
    r8 = v3293;

    // 0x14060ffdb: shr r8, 0x20
    r8 = t31;

    // 0x14060ffdf: shr r8, cl
    r8 = t32;

    // 0x14060ffe2: xor r8, rdi
    r8 = t33;

    // 0x14060ffe5: imul r8, rsi
    r8 = t34;

    // 0x14060ffe9: xor r8, r14
    r8 = t35;

    // 0x14060fffb: sete sil
    rsi = t36;

    // 0x14060ffff: mov rbx, rsi
    rbx = v3357;

    // 0x140610002: mov r15, qword ptr [r10 + 0xf0]
    r15 = v2406;

    // 0x140610013: mov r8, r15
    r8 = v3361;

    // 0x140610016: xor r8, rdi
    r8 = v3363;

    // 0x14061001d: mov rcx, r8
    rcx = v3374;

    // 0x140610024: mov rsi, r8
    rsi = v3374;

    // 0x14061002e: and ebx, edx
    rbx = t37;

    // 0x140610045: mov rdi, r15
    rdi = v3361;

    // 0x140610048: xor rdi, rdx
    rdi = v3433;

    // 0x14061004f: mov rcx, rdi
    rcx = v3444;

    // 0x140610056: mov r8, rdi
    r8 = v3444;

    // 0x14061005d: shr r8, cl
    r8 = v3459;

    // 0x14061006a: mov rbx, r8
    rbx = v3480;

    // 0x140610077: mov rdi, r15
    rdi = v3361;

    // 0x14061007a: xor rdi, rdx
    rdi = v3493;

    // 0x140610081: mov rcx, rdi
    rcx = v3504;

    // 0x140610088: mov r8, rdi
    r8 = v3504;

    // 0x1406100a9: mov r14, rbx
    r14 = v3491;

    // 0x1406100cc: mov rbx, r11
    rbx = v2805;

    // 0x1406100e5: mov rdi, r15
    rdi = v3361;

    // 0x1406100e8: xor rdi, rsi
    rdi = v3626;

    // 0x1406100ef: mov rcx, rdi
    rcx = v3637;

    // 0x1406100f6: mov r8, rdi
    r8 = v3637;

    // 0x14061012a: mov r11, r10
    r11 = v3034;

    // 0x140610131: mov rcx, qword ptr [r10 + 0x30]
    rcx = v2050;

    // 0x14061013f: mov rsi, rcx
    rsi = v3738;

    // 0x140610142: mov r14, rcx
    r14 = v3738;

    // 0x140610145: xor rsi, rax
    rsi = t38;

    // 0x140610148: imul rsi, rax
    rsi = t39;

    // 0x14061014c: mov rcx, rsi
    rcx = v3753;

    // 0x14061014f: shr rcx, 0x3c
    rcx = t40;

    // 0x140610153: mov rdx, rsi
    rdx = v3753;

    // 0x140610156: shr rdx, 0x20
    rdx = t41;

    // 0x14061015a: shr rdx, cl
    rdx = t42;

    // 0x140610167: mov r8, r14
    r8 = v3744;

    // 0x14061016a: xor r8, rdi
    r8 = t43;

    // 0x14061016d: imul r8, rdi
    r8 = t44;

    // 0x140610171: mov rcx, r8
    rcx = v3793;

    // 0x140610174: shr rcx, 0x3c
    rcx = t45;

    // 0x140610178: mov r10, r8
    r10 = v3793;

    // 0x14061017b: shr r10, 0x20
    r10 = t46;

    // 0x14061017f: shr r10, cl
    r10 = t47;

    // 0x140610182: xor rdx, rsi
    rdx = t48;

    // 0x140610185: imul rdx, rax
    rdx = t49;

    // 0x140610189: xor r10, r8
    r10 = t50;

    // 0x14061018c: imul r10, rdi
    r10 = t51;

    // 0x140610190: xor rdx, r10
    rdx = t52;

    // 0x14061019d: xor rax, rdx
    rax = t53;

    // 0x1406101b1: mov rsi, r14
    rsi = v3744;

    // 0x1406101b4: xor rsi, rdx
    rsi = t54;

    // 0x1406101b7: imul rsi, rdx
    rsi = t55;

    // 0x1406101bb: mov rcx, rsi
    rcx = v3882;

    // 0x1406101be: shr rcx, 0x3c
    rcx = t56;

    // 0x1406101c2: mov rdi, rsi
    rdi = v3882;

    // 0x1406101c5: shr rdi, 0x20
    rdi = t57;

    // 0x1406101c9: shr rdi, cl
    rdi = t58;

    // 0x1406101cc: xor rdi, rsi
    rdi = t59;

    // 0x1406101cf: imul rdi, rdx
    rdi = t60;

    // 0x1406101d3: xor rdi, r10
    rdi = t61;

    // 0x1406101e7: xor rdx, rdi
    rdx = t62;

    // 0x1406101f4: mov rdi, r14
    rdi = v3744;

    // 0x1406101f7: xor rdi, rsi
    rdi = t63;

    // 0x1406101fa: imul rdi, rsi
    rdi = t64;

    // 0x1406101fe: mov rcx, rdi
    rcx = v3960;

    // 0x140610201: shr rcx, 0x3c
    rcx = t65;

    // 0x140610205: mov r8, rdi
    r8 = v3960;

    // 0x140610208: shr r8, 0x20
    r8 = t66;

    // 0x14061020c: shr r8, cl
    r8 = t67;

    // 0x14061020f: or rdx, rax
    rdx = t68;

    // 0x140610212: xor r8, rdi
    r8 = t69;

    // 0x140610215: imul r8, rsi
    r8 = t70;

    // 0x140610219: xor r8, r10
    r8 = t71;

    // 0x140610226: xor rcx, r8
    rcx = t72;

    // 0x140610229: mov r14, rbx
    r14 = v3597;

    // 0x140610231: or rcx, rdx
    rcx = t73;

    // 0x140610234: sete dil
    rdi = t74;

    // 0x140610238: mov r13, qword ptr [r11 + 0x50]
    r13 = v2054;

    // 0x140610246: mov r8, r13
    r8 = v4048;

    // 0x140610249: xor r8, rdx
    r8 = t75;

    // 0x14061024c: imul r8, rdx
    r8 = t76;

    // 0x140610250: mov rcx, r8
    rcx = v4061;

    // 0x140610253: shr rcx, 0x3c
    rcx = t77;

    // 0x140610257: mov rsi, r8
    rsi = v4061;

    // 0x14061025a: shr rsi, 0x20
    rsi = t78;

    // 0x14061025e: shr rsi, cl
    rsi = t79;

    // 0x140610264: mov r11, r9
    r11 = v4090;

    // 0x14061026b: xor rsi, r8
    rsi = t80;

    // 0x14061026e: imul rsi, rdx
    rsi = t81;

    // 0x14061027c: mov r9, r13
    r9 = v4048;

    // 0x14061027f: mov rdi, r13
    rdi = v4048;

    // 0x140610282: xor rdi, rdx
    rdi = t82;

    // 0x140610285: imul rdi, rdx
    rdi = t83;

    // 0x140610289: mov rcx, rdi
    rcx = v4134;

    // 0x14061028c: shr rcx, 0x3c
    rcx = t84;

    // 0x140610290: mov rax, rdi
    rax = v4134;

    // 0x140610293: shr rax, 0x20
    rax = t85;

    // 0x140610297: shr rax, cl
    rax = t86;

    // 0x14061029a: xor rax, rdi
    rax = t87;

    // 0x14061029d: imul rax, rdx
    rax = t88;

    // 0x1406102a1: mov r10, qword ptr [rbp - 0x10]
    r10 = v3036;

    // 0x1406102ab: mov r13, r14
    r13 = v4023;

    // 0x1406102ae: xor rsi, rax
    rsi = t89;

    // 0x1406102be: sete sil
    rsi = t90;

    // 0x1406102cc: mov r8, r9
    r8 = v4123;

    // 0x1406102cf: mov r14, r9
    r14 = v4123;

    // 0x1406102d6: xor r8, rdi
    r8 = t91;

    // 0x1406102d9: imul r8, rdi
    r8 = t92;

    // 0x1406102dd: mov rcx, r8
    rcx = v4230;

    // 0x1406102e0: shr rcx, 0x3c
    rcx = t93;

    // 0x1406102e4: mov r9, r8
    r9 = v4230;

    // 0x1406102e7: shr r9, 0x20
    r9 = t94;

    // 0x1406102eb: shr r9, cl
    r9 = t95;

    // 0x1406102ee: xor r9, r8
    r9 = t96;

    // 0x1406102f1: imul r9, rdi
    r9 = t97;

    // 0x1406102f5: xor r9, rax
    r9 = t98;

    // 0x14061030c: sete dil
    rdi = t99;

    // 0x14061031a: mov r9, r14
    r9 = v4210;

    // 0x14061031d: xor r9, r8
    r9 = t100;

    // 0x140610320: imul r9, r8
    r9 = t101;

    // 0x140610324: mov rcx, r9
    rcx = v4311;

    // 0x140610327: shr rcx, 0x3c
    rcx = t102;

    // 0x14061032b: mov r14, r9
    r14 = v4311;

    // 0x14061032e: shr r14, 0x20
    r14 = t103;

    // 0x140610332: shr r14, cl
    r14 = t104;

    // 0x140610335: xor r14, r9
    r14 = t105;

    // 0x140610338: imul r14, r8
    r14 = t106;

    // 0x14061033c: xor r14, rax
    r14 = t107;

    // 0x14061034c: sete cl
    rcx = t108;

    // 0x14061034f: mov r8d, edi
    r8 = t109;

    // 0x140610352: and r8b, sil
    r8 = t110;

    // 0x140610355: and sil, cl
    rsi = t111;

    // 0x140610358: and sil, dil
    rsi = t112;

    // 0x14061036d: movzx esi, sil
    rsi = t113;

    // 0x140610374: or rsi, rdi
    rsi = v4405;

    // 0x140610381: imul rdi, rsi
    rdi = v4430;

    // 0x14061038f: imul r9, rsi
    r9 = v4436;

    // 0x140610393: and r8b, cl
    r8 = t114;

    // 0x140610396: movzx ecx, r8b
    rcx = t115;

    // 0x1406103b1: mov rdx, rax
    rdx = v4473;

    // 0x1406103b4: or rdx, rsi
    rdx = v4471;

    // 0x1406103b7: mov r10, rsi
    r10 = v4471;

    // 0x1406103ba: mov rax, qword ptr [rbp - 0x48]
    rax = v3707;

    // 0x1406103be: or rax, r11
    rax = v4097;

    // 0x1406103c5: or rdx, rcx
    rdx = v4453;

    // 0x1406103c8: or rdx, rax
    rdx = v4499;

    // 0x1406103fa: mov r8, qword ptr [rbp - 0x68]
    r8 = v3599;

    // 0x1406103fe: mov rcx, r8
    rcx = v4584;

    // 0x140610401: mov r9, qword ptr [rbp - 0x30]
    r9 = v3404;

    // 0x140610405: or rcx, r9
    rcx = t116;

    // 0x140610408: or rcx, rdx
    rcx = v4590;

    // 0x14061041c: imul rax, rcx
    rax = t117;

    // 0x14061042a: add rcx, rax
    rcx = t118;

    // 0x14061042d: mov rax, qword ptr [rbp - 0x38]
    rax = v3034;

    // 0x140610431: imul rcx, qword ptr [rax + 0x120]
    rcx = t119;

    // 0x140610440: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x140610447: mov r14, qword ptr [rax + 8]
    r14 = v2048;

    // 0x140610456: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x140610464: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x140610472: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x140610480: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x14061048e: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x1406104b1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2966;

    // 0x1406104d7: mov rax, qword ptr [rbp - 0x20]
    rax = v2792;

    // 0x140610509: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3108;

    // 0x140610510: xor rsi, r13
    rsi = t120;

    // 0x140610513: imul rsi, r13
    rsi = t121;

    // 0x140610517: mov rcx, rsi
    rcx = v4858;

    // 0x14061051a: shr rcx, 0x3c
    rcx = t122;

    // 0x14061051e: mov rax, rsi
    rax = v4858;

    // 0x140610521: shr rax, 0x20
    rax = t123;

    // 0x140610525: shr rax, cl
    rax = t124;

    // 0x140610534: xor rax, rsi
    rax = t125;

    // 0x140610537: mov r11, rax
    r11 = v4904;

    // 0x14061053e: mov rbx, r10
    rbx = v4495;

    // 0x140610541: or rbx, r8
    rbx = v4584;

    // 0x140610544: or rbx, r9
    rbx = t126;

    // 0x140610547: or rbx, qword ptr [rbp - 0x70]
    rbx = v4933;

    // 0x140610591: mov r12, r15
    r12 = v3361;

    // 0x14061059e: xor r12, rax
    r12 = v5011;

    // 0x1406105a5: mov rcx, r12
    rcx = v5020;

    // 0x1406105ac: mov r15, r12
    r15 = v5020;

    // 0x1406105b6: imul r11, r13
    r11 = t127;

    // 0x1406105ba: xor r11, qword ptr [rbp - 0x28]
    r11 = t128;

    // 0x1406105dd: add rax, r11
    rax = t129;

    // 0x1406105e0: imul rax, r9
    rax = t130;

    // 0x1406105ee: sub r13, rax
    r13 = t131;

    // 0x1406105f1: imul r13, r8
    r13 = v5105;

    // 0x1406105f5: mov rdi, r8
    rdi = v4584;

    // 0x1406105f8: add r13, rax
    r13 = t132;

    // 0x1406105fb: mov rcx, r15
    rcx = v5082;

    // 0x1406105fe: sub rcx, r13
    rcx = t133;

    // 0x14061060b: add rax, rcx
    rax = t134;

    // 0x140610618: mov r12, qword ptr [rbp - 0x88]
    r12 = v3744;

    // 0x14061061f: xor r12, rdx
    r12 = t135;

    // 0x140610622: imul r12, rdx
    r12 = t136;

    // 0x140610626: mov rcx, r12
    rcx = v5158;

    // 0x140610629: shr rcx, 0x3c
    rcx = t137;

    // 0x14061062d: mov r8, r12
    r8 = v5158;

    // 0x140610630: shr r8, 0x20
    r8 = t138;

    // 0x140610634: shr r8, cl
    r8 = t139;

    // 0x14061063c: add rax, r13
    rax = v5119;

    // 0x14061063f: xor r8, r12
    r8 = t140;

    // 0x140610642: imul r8, rdx
    r8 = t141;

    // 0x140610646: xor r8, qword ptr [rbp - 0xc8]
    r8 = t142;

    // 0x14061065b: sub rdx, rax
    rdx = t143;

    // 0x140610662: mov r12, r8
    r12 = v5210;

    // 0x140610665: sub r12, rax
    r12 = t144;

    // 0x140610668: sub r12, rdx
    r12 = v5244;

    // 0x140610675: mov r11, qword ptr [rbp - 0x78]
    r11 = v4123;

    // 0x140610679: xor r11, r13
    r11 = t145;

    // 0x14061067c: imul r11, r13
    r11 = t146;

    // 0x140610680: mov rcx, r11
    rcx = v5271;

    // 0x140610683: shr rcx, 0x3c
    rcx = t147;

    // 0x140610687: mov r8, r11
    r8 = v5271;

    // 0x14061068a: shr r8, 0x20
    r8 = t148;

    // 0x14061068e: shr r8, cl
    r8 = t149;

    // 0x14061069b: add rcx, r12
    rcx = t150;

    // 0x14061069e: xor r8, r11
    r8 = t151;

    // 0x1406106a1: imul r8, r13
    r8 = t152;

    // 0x1406106a5: xor r8, qword ptr [rbp - 0x100]
    r8 = t153;

    // 0x1406106b9: add r11, rax
    r11 = v5191;

    // 0x1406106bc: mov r12, r8
    r12 = v5321;

    // 0x1406106bf: sub r12, rax
    r12 = t154;

    // 0x1406106c2: sub r12, rdx
    r12 = v5355;

    // 0x1406106c5: sub r12, rcx
    r12 = v5363;

    // 0x1406106d2: sub rax, r11
    rax = t155;

    // 0x1406106d5: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4473;

    // 0x1406106e0: sub r12, rax
    r12 = v5371;

    // 0x1406106ed: add rdx, r12
    rdx = t156;

    // 0x1406106f0: add r11, qword ptr [rbp - 0x40]
    r11 = t157;

    // 0x1406106f4: add r11, rax
    r11 = v5413;

    // 0x140610701: add rcx, r11
    rcx = t158;

    // 0x140610704: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4453;

    // 0x14061070f: add rcx, rdx
    rcx = v5431;

    // 0x140610724: imul rdx, r14
    rdx = t159;

    // 0x140610728: imul r9, r14
    r9 = t160;

    // 0x140610736: mov r13, r9
    r13 = v5472;

    // 0x140610739: imul r13, r12
    r13 = t161;

    // 0x14061073d: add r13, rdx
    r13 = t162;

    // 0x140610740: imul r9, rax
    r9 = t163;

    // 0x140610749: imul rax, r14
    rax = t164;

    // 0x14061074d: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4800;

    // 0x140610754: add rdx, rax
    rdx = t165;

    // 0x140610761: add rax, rdx
    rax = t166;

    // 0x140610764: imul r14, r12
    r14 = t167;

    // 0x140610768: add rax, r9
    rax = t168;

    // 0x14061076b: add r14, r9
    r14 = t169;

    // 0x14061076e: imul rax, rdi
    rax = v5526;

    // 0x140610772: add r13, rax
    r13 = t170;

    // 0x140610775: sub r14, rax
    r14 = t171;

    // 0x140610780: add r14, r13
    r14 = v5546;

    // 0x140610783: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3034;

    // 0x140610797: mov rax, qword ptr [rbp - 0x58]
    rax = v2881;

    // 0x14061079b: or rax, r14
    rax = v5600;

    // 0x14061079e: or rax, qword ptr [rbp - 0x60]
    rax = v4495;

    // 0x1406107a2: mov r12, r8
    r12 = v5389;

    // 0x1406107a5: or rax, r8
    rax = v5389;

    // 0x1406107a8: or rax, r10
    rax = v5439;

    // 0x1406107ab: or rax, qword ptr [rbp - 0x70]
    rax = v4499;

    // 0x1406107b3: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3744;

    // 0x1406107ba: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4689;

    // 0x1406107c1: sub rcx, r13
    rcx = t172;

    // 0x1406107c8: add rcx, r13
    rcx = v5659;

    // 0x1406107dd: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4123;

    // 0x1406107e1: imul rax, rcx
    rax = t173;

    // 0x1406107e5: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4940;

    // 0x1406107ec: imul r11, rcx
    r11 = t174;

    // 0x1406107fa: mov rdx, r11
    rdx = v5704;

    // 0x1406107fd: imul rdx, r8
    rdx = t175;

    // 0x140610801: add rdx, rax
    rdx = t176;

    // 0x140610804: imul r11, r9
    r11 = t177;

    // 0x140610812: imul rax, rcx
    rax = t178;

    // 0x140610816: imul rcx, r8
    rcx = t179;

    // 0x14061081a: add rax, r11
    rax = t180;

    // 0x14061081d: add rcx, r11
    rcx = t181;

    // 0x140610824: add rdx, rax
    rdx = v5716;

    // 0x140610827: sub rcx, rax
    rcx = v5746;

    // 0x14061082e: add rcx, rdx
    rcx = v5758;

    // 0x140610835: mov rax, qword ptr [rbp - 0x118]
    rax = v4544;

    // 0x14061083c: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4741;

    // 0x140610847: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4565;

    // 0x14061084e: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4663;

    // 0x14061085c: add rdx, rcx
    rdx = v5809;

    // 0x14061085f: add rdx, r8
    rdx = v5801;

    // 0x140610874: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4891;

    // 0x14061088a: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4676;

    // 0x140610891: sub rax, rcx
    rax = t182;

    // 0x140610898: sub rdx, rcx
    rdx = t182;

    // 0x14061089b: sub rdx, rax
    rdx = v5884;

    // 0x1406108a2: add rdx, rax
    rdx = v5880;

    // 0x1406108a5: add rdx, rcx
    rdx = v5870;

    // 0x1406108bd: add rax, qword ptr [rbp - 0xb0]
    rax = v4956;

    // 0x1406108d2: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4988;

    // 0x1406108d9: add rdx, rbx
    rdx = v5947;

    // 0x1406108dc: add rsi, rbx
    rsi = v5947;

    // 0x1406108e3: add rax, rdx
    rax = v5969;

    // 0x1406108e6: sub rsi, rdx
    rsi = v5961;

    // 0x1406108ed: add rsi, rax
    rsi = v5973;

    // 0x1406108f7: mov rax, qword ptr [rbp - 0x90]
    rax = v3002;

    // 0x1406108fe: or rax, r14
    rax = v6012;

    // 0x140610901: or rax, r10
    rax = v6014;

    // 0x140610904: mov rcx, rax
    rcx = v6021;

    // 0x140610911: imul rax, rcx
    rax = v6030;

    // 0x140610922: imul rdx, r13
    rdx = v5659;

    // 0x14061092d: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4702;

    // 0x140610934: imul eax, ecx, 0xe9e9509
    rax = t183;

    // 0x14061093f: lea esi, [rax + rdx]
    rsi = t184;

    // 0x140610942: shr eax, 0x12
    rax = t185;

    // 0x140610945: and esi, 0x3ffff
    rsi = t186;

    // 0x14061094d: adc ax, 0
    rax = t187;

    // 0x140610951: shl eax, 0x12
    rax = t188;

    // 0x140610954: or eax, esi
    rax = t189;

    // 0x140610960: imul rdx, rax
    rdx = t190;

    // 0x14061096e: imul rsi, rax
    rsi = t191;

    // 0x140610972: sub rdx, rcx
    rdx = t192;

    // 0x140610979: sub rsi, rcx
    rsi = t193;

    // 0x14061097c: lea rax, [rdx + rcx]
    rax = v6061;

    // 0x140610980: sub rsi, rdx
    rsi = v6145;

    // 0x140610987: mov rcx, r10
    rcx = v5439;

    // 0x14061098a: add rsi, rax
    rsi = v6153;

    // 0x140610994: mov rax, qword ptr [rbp - 0x128]
    rax = v4633;

    // 0x1406109ac: add rdx, qword ptr [rbp - 0xc0]
    rdx = t194;

    // 0x1406109b3: mov r9, qword ptr [rbp - 0x30]
    r9 = v3404;

    // 0x1406109b7: imul rdx, r9
    rdx = t195;

    // 0x1406109bb: sub r15, rdx
    r15 = t196;

    // 0x1406109c8: add rax, r15
    rax = t197;

    // 0x1406109cb: mov r11, qword ptr [rbp - 0x48]
    r11 = v3707;

    // 0x1406109d3: add rax, rdx
    rax = v6213;

    // 0x1406109f1: mov r15, qword ptr [rbp - 0x60]
    r15 = v4495;

    // 0x1406109f5: or r15, qword ptr [rbp - 0x50]
    r15 = v4090;

    // 0x1406109f9: mov r8, rax
    r8 = v6241;

    // 0x1406109fc: neg r8
    r8 = t198;

    // 0x1406109ff: mov rsi, r8
    rsi = v6279;

    // 0x140610a02: sub rsi, qword ptr [rbp - 0x40]
    rsi = t199;

    // 0x140610a06: add rdx, rsi
    rdx = t200;

    // 0x140610a0d: sub r8, rdx
    r8 = v6279;

    // 0x140610a1a: add rdi, r8
    rdi = t201;

    // 0x140610a27: imul r10, r9
    r10 = t202;

    // 0x140610a35: add r8, r10
    r8 = t203;

    // 0x140610a38: imul r8, qword ptr [rbp - 0x68]
    r8 = v6335;

    // 0x140610a3d: sub r10, r8
    r10 = t204;

    // 0x140610a4a: add rbx, r10
    rbx = t205;

    // 0x140610a51: sub r10, rbx
    r10 = v6347;

    // 0x140610a5e: add r14, r10
    r14 = t206;

    // 0x140610a65: mov r9, r12
    r9 = v5623;

    // 0x140610a6c: sub r10, r14
    r10 = v6369;

    // 0x140610a79: add r15, r10
    r15 = t207;

    // 0x140610a80: mov r13, qword ptr [rbp - 0x138]
    r13 = v4715;

    // 0x140610a99: add r11, r13
    r11 = v6419;

    // 0x140610aa6: imul r12, r13
    r12 = t208;

    // 0x140610ab8: add r13, r12
    r13 = v6441;

    // 0x140610abf: add r13, r11
    r13 = v6431;

    // 0x140610ac2: mov r12, qword ptr [rbp - 0x38]
    r12 = v3034;

    // 0x140610ad8: imul r9, qword ptr [rbp - 0x148]
    r9 = t209;

    // 0x140610aea: add r11, r9
    r11 = t210;

    // 0x140610aed: imul r11, qword ptr [rbp - 0x98]
    r11 = t211;

    // 0x140610afd: mov r13, r12
    r13 = v6471;

    // 0x140610b0e: mov r12, qword ptr [rbp - 0x140]
    r12 = v4728;

    // 0x140610b15: sub r12, r9
    r12 = t212;

    // 0x140610b22: add r11, r12
    r11 = t213;

    // 0x140610b37: add r12, r11
    r12 = v6552;

    // 0x140610b41: sub rsi, rdx
    rsi = v6289;

    // 0x140610b44: sub rsi, rdi
    rsi = v6579;

    // 0x140610b51: add r9, rsi
    r9 = t214;

    // 0x140610b54: mov r11, qword ptr [rbp - 0x40]
    r11 = v4648;

    // 0x140610b58: add rax, r11
    rax = t215;

    // 0x140610b5b: add rax, rdx
    rax = v6607;

    // 0x140610b5e: add rax, rdi
    rax = v6615;

    // 0x140610b6b: add rdx, rax
    rdx = t216;

    // 0x140610b6e: mov r12, rcx
    r12 = v6167;

    // 0x140610b75: add rdx, r9
    rdx = v6633;

    // 0x140610b89: add rax, qword ptr [rbp - 0x10]
    rax = t217;

    // 0x140610b92: mov rsi, qword ptr [rbp - 0x150]
    rsi = v2837;

    // 0x140610b99: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5321;

    // 0x140610b9d: sub rcx, rax
    rcx = v6682;

    // 0x140610ba0: sub rcx, rsi
    rcx = t218;

    // 0x140610bad: add rdx, rcx
    rdx = t219;

    // 0x140610bb0: mov rdi, r11
    rdi = v6605;

    // 0x140610bb6: add rdi, rax
    rdi = v6712;

    // 0x140610bca: add rax, rdx
    rax = v6730;

    // 0x140610bde: imul rax, qword ptr [rbp - 0x30]
    rax = t220;

    // 0x140610be3: sub r10, r15
    r10 = v6397;

    // 0x140610bf0: add rdx, r10
    rdx = t221;

    // 0x140610bf7: add rax, rsi
    rax = t222;

    // 0x140610bfa: add rax, r8
    rax = t223;

    // 0x140610bfd: add rax, rbx
    rax = v6797;

    // 0x140610c00: add rax, r14
    rax = v6805;

    // 0x140610c03: add rax, r15
    rax = v6813;

    // 0x140610c06: add rax, rdx
    rax = v6821;

    // 0x140610c13: add rdx, rax
    rdx = t224;

    // 0x140610c16: add rdx, qword ptr [rbp - 0x20]
    rdx = t225;

    // 0x140610c1a: mov r12, r13
    r12 = v6515;

    // 0x140610c24: pop rbp
    rbp = v2057;

    // 0x14039fd09: mov rsp, r12
    rsp = v6855;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5566;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5673;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5778;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5912;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5993;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6046;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6169;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6188;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6463;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6500;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6560;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v6889;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v6939;

    // 0x14001ac30: mov rdi, rcx
    rdi = v6883;

    // 0x14001ac41: mov r15, rdx
    r15 = v7156;

    // 0x14001ac48: mov rcx, rdx
    rcx = v7156;

    // 0x14001ac4f: shr r15, cl
    r15 = v7162;

    // 0x14001ac89: mov rcx, r14
    rcx = v7227;

    // 0x14027c200: mov rax, rcx
    rax = v7229;

    // 0x14001acbb: sub rax, rdx
    rax = v7476;

    // 0x14001addb: mov rcx, r14
    rcx = v7227;

    // 0x14001adde: mov r8, rsi
    r8 = v7148;

    // 0x14001afa9: mov rdi, r9
    rdi = v7601;

    // 0x14001afac: mov rbx, rcx
    rbx = v7683;

    // 0x14001afc3: mov r10, rdx
    r10 = v7660;

    // 0x14001afca: mov r9, r10
    r9 = v7813;

    // 0x14001afd1: mov rcx, r10
    rcx = v7813;

    // 0x14001b007: add rcx, rdi
    rcx = v7803;

    // 0x14001b00e: lea rcx, [rax + rdi]
    rcx = v7803;

    // 0x14001b020: mov r13, r15
    r13 = v7907;

    // 0x14001b042: lea rcx, [r8 + 0x20]
    rcx = t226;

    // 0x14001b0af: mov rcx, r13
    rcx = v7913;

    // 0x14001b0ec: add r12, rbx
    r12 = v7805;

    // 0x14001b0ef: mov rdx, r12
    rdx = v8067;

    // 0x14001b0f2: mov r12, rcx
    r12 = v8050;

    // 0x14001b0fa: mov rcx, rsi
    rcx = v8079;

    // 0x14001b0fd: mov r8, r13
    r8 = v7913;

    // 0x14027bf40: mov rax, rcx
    rax = v8081;

    // 0x14027bff7: mov r9, r8
    r9 = v8163;

    // 0x14027c06f: mov r9, r8
    r9 = v8163;

    // 0x14001b105: mov rcx, qword ptr [rsp + 0x48]
    rcx = v7994;

    // 0x14001b10a: mov rdx, rsi
    rdx = v8079;

    // 0x14001b10d: mov r8, qword ptr [rsp + 0x28]
    r8 = v7685;

    // 0x14001b197: mov rsi, rdx
    rsi = v8334;

    // 0x14001b19a: mov r10, rcx
    r10 = v8332;

    // 0x14001b1b1: mov rdx, rcx
    rdx = v8332;

    // 0x14001b1b8: mov rbx, rdx
    rbx = v8464;

    // 0x14001b1bf: mov rcx, rdx
    rcx = v8464;

    // 0x14001b1f6: xchg rbx, r9
    rbx = v8295;
    r9 = v8504;

    // 0x14001b1fb: xchg rbx, r9
    rbx = v8554;
    r9 = v8557;

    // 0x14001b4e4: mov r9, rax
    r9 = v9720;

    // 0x14001b50d: mov r15, rsi
    r15 = v8454;

    // 0x14001b51a: mov rsi, rax
    rsi = v9817;

    // 0x14001b57b: mov rax, qword ptr [rsp + 0x50]
    rax = v9316;

    // 0x14001b586: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8561;

    // 0x14001b5c0: mov r15, qword ptr [rsp + 0x20]
    r15 = v8895;

    // 0x14001b5cb: mov rax, qword ptr [rsp + 0x60]
    rax = v9392;

    // 0x14001b5e7: mov r9, qword ptr [rsp + 0x48]
    r9 = v8988;

    // 0x14001b5f1: mov rax, qword ptr [rsp + 0x10]
    rax = v9474;

    // 0x14001b63c: mov rax, r15
    rax = v10103;

    // 0x14001b63f: mov r15, qword ptr [rsp + 0x40]
    r15 = v9064;

    // 0x14001b675: mov rdx, r9
    rdx = v10169;

    // 0x14001b678: mov r9, qword ptr [rsp + 8]
    r9 = v9146;

    // 0x14001b6cf: mov rax, qword ptr [rsp + 0x28]
    rax = v9234;

    // 0x14001b6fe: mov rdx, r9
    rdx = v10426;

    // 0x14001b701: mov r9, qword ptr [rsp + 0x50]
    r9 = v9316;

    // 0x14001b73e: mov rdx, rax
    rdx = v10569;

    // 0x14001b741: mov rax, qword ptr [rsp + 0x60]
    rax = v9392;

    // 0x14001b777: mov rdx, r9
    rdx = v10639;

    // 0x14001b77a: mov r9, qword ptr [rsp + 0x10]
    r9 = v9474;

    // 0x14001b7b8: mov rdx, rax
    rdx = v10757;

    // 0x14001b7bb: mov rax, qword ptr [rsp + 0x18]
    rax = v9562;

    // 0x14001b7e4: mov rdx, r9
    rdx = v10859;

    // 0x14001b7e7: mov r9, qword ptr [rsp + 0x70]
    r9 = v9644;

    // 0x14001b826: mov r15, qword ptr [rsp + 0x38]
    r15 = v9720;

    // 0x14001b85d: mov rdx, r9
    rdx = v11047;

    // 0x14001b860: mov rax, qword ptr [rsp + 0x58]
    rax = v9817;

    // 0x14001b8a1: mov rdx, r15
    rdx = v11163;

    // 0x14001b8a4: mov r15, qword ptr [rsp + 0x68]
    r15 = v9907;

    // 0x14001b8ce: mov r12, qword ptr [rsp + 0x78]
    r12 = v10027;

    // 0x14001b90c: mov rax, r15
    rax = v11385;

    // 0x14001b943: mov rdx, r12
    rdx = v11453;

    // 0x14001b946: mov r15, qword ptr [rsp + 0x30]
    r15 = v10233;

    // 0x14001b989: mov r9, qword ptr [rsp]
    r9 = v10138;

    // 0x14001b98d: mov rdx, qword ptr [rsp + 0x20]
    rdx = v10358;

    // 0x14001b9b9: mov r9, qword ptr [rsp + 0x48]
    r9 = v10451;

    // 0x14001b9f7: mov r12, qword ptr [rsp + 0x40]
    r12 = v10594;

    // 0x14001ba2e: mov rdx, r9
    rdx = v11859;

    // 0x14001ba31: mov r9, qword ptr [rsp + 8]
    r9 = v10664;

    // 0x14001ba70: mov rdx, r12
    rdx = v11975;

    // 0x14001ba73: mov r12, qword ptr [rsp + 0x28]
    r12 = v10782;

    // 0x14001ba9c: mov r15, qword ptr [rsp + 0x50]
    r15 = v10884;

    // 0x14001bada: mov rdx, r12
    rdx = v12195;

    // 0x14001badd: mov rbx, qword ptr [rsp + 0x60]
    rbx = v11002;

    // 0x14001bb1e: mov r12, r15
    r12 = v12263;

    // 0x14001bb21: mov r15, qword ptr [rsp + 0x10]
    r15 = v11072;

    // 0x14001bb7c: mov r9, rbx
    r9 = v12381;

    // 0x14001bb7f: mov rdx, qword ptr [rsp + 0x18]
    rdx = v11188;

    // 0x14001bbc2: mov rbx, r15
    rbx = v12499;

    // 0x14001bbc5: mov r9, qword ptr [rsp + 0x70]
    r9 = v11292;

    // 0x14001bc08: mov rbx, qword ptr [rsp + 0x38]
    rbx = v11410;

    // 0x14001bc43: mov rax, r9
    rax = v12762;

    // 0x14001bc46: mov r9, qword ptr [rsp + 0x58]
    r9 = v11478;

    // 0x14001bc5b: mov r12, rax
    r12 = v13023;

    // 0x14001bc86: mov rdx, rbx
    rdx = v12880;

    // 0x14001bc89: mov rax, qword ptr [rsp + 0x68]
    rax = v11594;

    // 0x14001bcc7: mov rdx, qword ptr [rsp + 0x78]
    rdx = v11698;

    // 0x14001bcdf: mov rbx, r9
    rbx = v13259;

    // 0x14001bd0f: mov r9, qword ptr [rsp]
    r9 = v11816;

    // 0x14001bd4d: mov rax, rdx
    rax = v13234;

    // 0x14001bd50: mov rdx, qword ptr [rsp + 0x30]
    rdx = v11884;

    // 0x14001bd8c: mov rcx, r9
    rcx = v13352;

    // 0x14001bd8f: mov r9, qword ptr [rsp + 0x20]
    r9 = v12000;

    // 0x14001bd9d: mov rax, rcx
    rax = v13604;

    // 0x14001bdcc: mov rax, qword ptr [rsp + 0x48]
    rax = v12102;

    // 0x14001be0a: mov rcx, r9
    rcx = v13588;

    // 0x14001be0d: mov rdx, qword ptr [rsp + 0x40]
    rdx = v12220;

    // 0x14001be1c: mov r9, rcx
    r9 = v13840;

    // 0x14001be55: mov rcx, rax
    rcx = v13706;

    // 0x14001be58: mov r12, qword ptr [rsp + 8]
    r12 = v12288;

    // 0x14001be67: mov rax, rcx
    rax = v13962;

    // 0x14001be72: mov r15, rax
    r15 = v13975;

    // 0x14001be9f: mov rax, qword ptr [rsp + 0x28]
    rax = v12406;

    // 0x14001beb3: mov r9, rdx
    r9 = v14093;

    // 0x14001bedd: mov rcx, r12
    rcx = v13946;

    // 0x14001bee0: mov r12, qword ptr [rsp + 0x50]
    r12 = v12524;

    // 0x14001bef0: mov rdx, rcx
    rdx = v14204;

    // 0x14001bf21: mov rcx, rax
    rcx = v14068;

    // 0x14001bf2f: mov rax, rcx
    rax = v14324;

    // 0x14001bf60: mov rbx, r12
    rbx = v14188;

    // 0x14001bf63: mov r15, qword ptr [rsp + 0x10]
    r15 = v12789;

    // 0x14001bfa3: mov rax, qword ptr [rsp + 0x60]
    rax = v12669;

    // 0x14001bfa8: mov r9, qword ptr [rsp + 0x18]
    r9 = v12905;

    // 0x14001bfe6: mov r12, qword ptr [rsp + 0x70]
    r12 = v13023;

    // 0x14001c029: mov rdx, qword ptr [rsp + 0x38]
    rdx = v13143;

    // 0x14001c059: mov r8, r12
    r8 = v14662;

    // 0x14001c05c: mov r15, qword ptr [rsp + 0x58]
    r15 = v13259;

    // 0x14001c075: mov rax, r8
    rax = v14879;

    // 0x14001c0be: mov r9, qword ptr [rsp + 0x68]
    r9 = v13377;

    // 0x14001c0ec: mov rdx, r15
    rdx = v14852;

    // 0x14001c0ef: mov r12, qword ptr [rsp + 0x78]
    r12 = v13495;

    // 0x14001c12d: mov r15, qword ptr [rsp]
    r15 = v13615;

    // 0x14001c166: mov rdx, qword ptr [rsp + 0x30]
    rdx = v13731;

    // 0x14001c1a2: mov r9, qword ptr [rsp + 0x20]
    r9 = v13851;

    // 0x14001c1ce: mov r15, qword ptr [rsp + 0x48]
    r15 = v13975;

    // 0x14001c20c: mov rdx, r9
    rdx = v15396;

    // 0x14001c20f: mov r9, qword ptr [rsp + 0x40]
    r9 = v14093;

    // 0x14001c244: mov rdx, r15
    rdx = v15464;

    // 0x14001c247: mov r15, qword ptr [rsp + 8]
    r15 = v14215;

    // 0x14001c284: mov rdx, r9
    rdx = v15582;

    // 0x14001c287: mov r9, qword ptr [rsp + 0x28]
    r9 = v14335;

    // 0x14001c2b0: mov rcx, r15
    rcx = v15684;

    // 0x14001c2b3: mov r15, qword ptr [rsp + 0x50]
    r15 = v14453;

    // 0x14001c2c3: mov rdx, rcx
    rdx = v15888;

    // 0x14001c2f3: mov rdx, r9
    rdx = v15802;

    // 0x14001c2f6: mov r9, qword ptr [rsp + 0x60]
    r9 = v14571;

    // 0x14001c32e: mov rdx, r15
    rdx = v15872;

    // 0x14001c370: mov rsi, qword ptr [rsp]
    rsi = v15421;

    // 0x14001c397: mov rdx, qword ptr [rsp + 0x90]
    rdx = v8454;

    // 0x14001c3a5: mov rcx, qword ptr [rsp + 0x30]
    rcx = v15489;

    // 0x14001c3ad: mov rax, qword ptr [rsp + 0x10]
    rax = v14687;

    // 0x14001c3b2: mov rbx, qword ptr [rsp + 0x70]
    rbx = v14879;

    // 0x14001c3c6: mov r15, qword ptr [rsp + 0x28]
    r15 = v16017;

    // 0x14001c3f3: mov rcx, qword ptr [rsp + 0x20]
    rcx = v15607;

    // 0x14001c3fb: mov rax, qword ptr [rsp + 0x18]
    rax = v14805;

    // 0x14001c406: mov rsi, qword ptr [rsp + 0x48]
    rsi = v15709;

    // 0x14001c40e: mov rcx, qword ptr [rsp + 0x40]
    rcx = v15827;

    // 0x14001c416: mov rcx, qword ptr [rsp + 8]
    rcx = v15899;

    // 0x14001c422: mov rcx, qword ptr [rsp + 0x50]
    rcx = v16117;

    // 0x14001c42a: mov r15, rdx
    r15 = v16272;

    // 0x14001c44a: mov rax, rbx
    rax = v16299;

    // 0x14001c48f: mov r9, qword ptr [rsp + 0x38]
    r9 = v15028;

    // 0x14001c494: mov rsi, qword ptr [rsp + 0x68]
    rsi = v15216;

    // 0x14001c4a1: mov rcx, qword ptr [rsp + 0x10]
    rcx = v16338;

    // 0x14001c4b1: rol r11d, cl
    r11 = 0x56a42849;

    // 0x14001c4ba: mov rdx, qword ptr [rsp + 0x18]
    rdx = v16502;

    // 0x14001c4f6: rol r10d, cl
    r10 = 0x1050d90d;

    // 0x14001c4f9: mov rcx, qword ptr [rsp]
    rcx = v15421;

    // 0x14001c505: mov rbx, rcx
    rbx = v16837;

    // 0x14001c538: mov rax, qword ptr [rsp + 0x98]
    rax = v8336;

    // 0x14001c566: rol r9d, cl
    r9 = 0x53461bd1;

    // 0x14001c571: mov rcx, rax
    rcx = v16924;

    // 0x14001c574: mov rdx, qword ptr [rsp + 0x80]
    rdx = v8561;

    // 0x14001c5ef: pop rbx
    rbx = v7805;

    // 0x14001c5f0: pop rbp
    rbp = v7807;

    // 0x14001c5f1: pop rdi
    rdi = v7803;

    // 0x14001c5f2: pop rsi
    rsi = v8079;

    // 0x14001c5f3: pop r12
    r12 = v8077;

    // 0x14001c5f5: pop r13
    r13 = v7913;

    // 0x14001c5f7: pop r14
    r14 = v7972;

    // 0x14001c5f9: pop r15
    r15 = v7907;

    // 0x14001b127: mov rax, qword ptr [rsp + 0x28]
    rax = v7685;

    // 0x14001b176: pop rbx
    rbx = v7150;

    // 0x14001b177: pop rbp
    rbp = v6925;

    // 0x14001b178: pop rdi
    rdi = v7152;

    // 0x14001b179: pop rsi
    rsi = v7148;

    // 0x14001b17a: pop r12
    r12 = v7185;

    // 0x14001b17c: pop r13
    r13 = v7220;

    // 0x14001b17e: pop r14
    r14 = v7227;

    // 0x14001b180: pop r15
    r15 = v7198;

    // 0x14001b182: ret
    rsp = 0x7fff001feea0;

    // 0x14001adfc: xor rcx, rax
    rcx = 0x2;

    // 0x14001ae17: xor rax, rdx
    rax = 0x4;

    // 0x14001ae24: imul r8, r15
    r8 = 0x21ad7d4647644a15;

    // 0x14001ae28: movdqa xmm0, xmmword ptr [rip + 0x2b64c0]
    zmm0 = 0x3000000020000000100000000;

    // 0x14001ae30: pcmpeqd xmm1, xmm1
    zmm1 = 0xffffffffffffffffffffffffffffffff;

    // 0x14001ae34: movdqa xmm2, xmmword ptr [rip + 0x2bf224]
    zmm2 = 0x18000000180000001800000018;

    // 0x14001ae3c: movaps xmm3, xmmword ptr [rip + 0x2bf22d]
    zmm3 = 0xff000000ff000000ff000000ff;

    // 0x14001ae43: movdqa xmm4, xmmword ptr [rip + 0x2bf235]
    zmm4 = 0x4000000040000000400000004;

    // 0x14001ae4b: mov rdx, r13
    rdx = v17232;

    // 0x14001ae4e: shr rdx, cl
    rdx = 0x0;

    // 0x14001ae68: pand xmm6, xmm2
    ftw = 0x5555;

    // 0x14001ae76: psrld xmm8, xmm7
    zmm8 = 0xffd00000ffd00000ffd00000ffd;

    // 0x14001ae8f: pshuflw xmm7, xmm6, 0xfe
    zmm7 = 0x80000000000000000;

    // 0x14001ae99: psrld xmm10, xmm7
    zmm10 = 0xffd8d430ffd8d430ffd8d430ffd8d43;

    // 0x14001ae9e: pshuflw xmm6, xmm6, 0x54
    zmm6 = 0x80000000000000008;

    // 0x14001aea7: punpcklqdq xmm9, xmm8
    zmm9 = 0xffd00000ffd0000000f0000000f;

    // 0x14001aeac: punpckhqdq xmm5, xmm10
    zmm5 = 0xffd8d430ffd8d43000ffd8d000ffd8d;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t227;
    *(uint8_t*)0x7fff001fee4e = t228;
    *(uint8_t*)0x7fff001fee4d = t229;
    *(uint8_t*)0x7fff001fee4c = t230;
    *(uint8_t*)0x7fff001fee4b = t231;
    *(uint8_t*)0x7fff001fee4a = t232;
    *(uint8_t*)0x7fff001fee49 = t233;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t234;
    *(uint8_t*)0x7fff001fee76 = t235;
    *(uint8_t*)0x7fff001fee75 = t236;
    *(uint8_t*)0x7fff001fee74 = t237;
    *(uint8_t*)0x7fff001fee73 = t238;
    *(uint8_t*)0x7fff001fee72 = t239;
    *(uint8_t*)0x7fff001fee71 = t240;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t241;
    *(uint8_t*)0x7fff001fee96 = t242;
    *(uint8_t*)0x7fff001fee95 = t243;
    *(uint8_t*)0x7fff001fee94 = t244;
    *(uint8_t*)0x7fff001fee93 = t245;
    *(uint8_t*)0x7fff001fee92 = t246;
    *(uint8_t*)0x7fff001fee91 = t247;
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
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t248;
    *(uint8_t*)0x7fff001feece = t249;
    *(uint8_t*)0x7fff001feecd = t250;
    *(uint8_t*)0x7fff001feecc = t251;
    *(uint8_t*)0x7fff001feecb = t252;
    *(uint8_t*)0x7fff001feeca = t253;
    *(uint8_t*)0x7fff001feec9 = t254;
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
    *(uint8_t*)0x7fff001fee27 = t255;
    *(uint8_t*)0x7fff001fee26 = t256;
    *(uint8_t*)0x7fff001fee25 = t257;
    *(uint8_t*)0x7fff001fee24 = t258;
    *(uint8_t*)0x7fff001fee23 = t259;
    *(uint8_t*)0x7fff001fee22 = t260;
    *(uint8_t*)0x7fff001fee21 = t261;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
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
    *(uint8_t*)0x7fff001fef2f = t262;
    *(uint8_t*)0x7fff001fef2e = t263;
    *(uint8_t*)0x7fff001fef2d = t264;
    *(uint8_t*)0x7fff001fef2c = t265;
    *(uint8_t*)0x7fff001fef2b = t266;
    *(uint8_t*)0x7fff001fef2a = t267;
    *(uint8_t*)0x7fff001fef29 = t268;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t269;
    *(uint8_t*)0x7fff001fef3e = t270;
    *(uint8_t*)0x7fff001fef3d = t271;
    *(uint8_t*)0x7fff001fef3c = t272;
    *(uint8_t*)0x7fff001fef3b = t273;
    *(uint8_t*)0x7fff001fef3a = t274;
    *(uint8_t*)0x7fff001fef39 = t275;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t276;
    *(uint8_t*)0x7fff001fef46 = t277;
    *(uint8_t*)0x7fff001fef45 = t278;
    *(uint8_t*)0x7fff001fef44 = t279;
    *(uint8_t*)0x7fff001fef43 = t280;
    *(uint8_t*)0x7fff001fef42 = t281;
    *(uint8_t*)0x7fff001fef41 = t282;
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
    *(uint8_t*)0x7fff001fef67 = t283;
    *(uint8_t*)0x7fff001fef66 = t284;
    *(uint8_t*)0x7fff001fef65 = t285;
    *(uint8_t*)0x7fff001fef64 = t286;
    *(uint8_t*)0x7fff001fef63 = t287;
    *(uint8_t*)0x7fff001fef62 = t288;
    *(uint8_t*)0x7fff001fef61 = t289;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t290;
    *(uint8_t*)0x7fff001fef96 = t291;
    *(uint8_t*)0x7fff001fef95 = t292;
    *(uint8_t*)0x7fff001fef94 = t293;
    *(uint8_t*)0x7fff001fef93 = t294;
    *(uint8_t*)0x7fff001fef92 = t295;
    *(uint8_t*)0x7fff001fef91 = t296;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t297;
    *(uint8_t*)0x7fff001fef9e = t298;
    *(uint8_t*)0x7fff001fef9d = t299;
    *(uint8_t*)0x7fff001fef9c = t300;
    *(uint8_t*)0x7fff001fef9b = t301;
    *(uint8_t*)0x7fff001fef9a = t302;
    *(uint8_t*)0x7fff001fef99 = t303;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t304;
    *(uint8_t*)0x7fff001fefb6 = t305;
    *(uint8_t*)0x7fff001fefb5 = t306;
    *(uint8_t*)0x7fff001fefb4 = t307;
    *(uint8_t*)0x7fff001fefb3 = t308;
    *(uint8_t*)0x7fff001fefb2 = t309;
    *(uint8_t*)0x7fff001fefb1 = t310;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140451e39: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141390616: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141390627: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14060fdf5: push rbp
    *(uint8_t*)0x7fff001fee37 = t283;
    *(uint8_t*)0x7fff001fee36 = t284;
    *(uint8_t*)0x7fff001fee35 = t285;
    *(uint8_t*)0x7fff001fee34 = t286;
    *(uint8_t*)0x7fff001fee33 = t287;
    *(uint8_t*)0x7fff001fee32 = t288;
    *(uint8_t*)0x7fff001fee31 = t289;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14060fe08: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x14060fe2d: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe62bed9acfdfac66;

    // 0x14060fe3e: mov qword ptr [rbp - 0x150], rdi
    *(uint64_t*)0x7fff001fece0 = v2837;

    // 0x14060fe51: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x12621a0329a957dc;

    // 0x14060fe61: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x12621a0329a957db;

    // 0x14060fe6c: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2881;

    // 0x14060feba: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2966;

    // 0x14060feca: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd980377c00537859;

    // 0x14060fed0: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3002;

    // 0x14060fee3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd980377c0053785a;

    // 0x14060fef3: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3036;

    // 0x14060ff7b: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t311;
    *(uint8_t*)0x7fff001fed9e = t312;
    *(uint8_t*)0x7fff001fed9d = t313;
    *(uint8_t*)0x7fff001fed9c = t314;
    *(uint8_t*)0x7fff001fed9b = t315;
    *(uint8_t*)0x7fff001fed9a = t316;
    *(uint8_t*)0x7fff001fed99 = t317;
    *(uint64_t*)0x7fff001fed98 = v3108;

    // 0x14060ffa4: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t318;
    *(uint8_t*)0x7fff001fee0e = t319;
    *(uint8_t*)0x7fff001fee0d = t320;
    *(uint8_t*)0x7fff001fee0c = t321;
    *(uint8_t*)0x7fff001fee0b = t322;
    *(uint8_t*)0x7fff001fee0a = t323;
    *(uint8_t*)0x7fff001fee09 = t324;
    *(uint64_t*)0x7fff001fee08 = v3164;

    // 0x14060fff8: cmp r8, rcx
    *(bytes<0>*)<sym> = t325;

    // 0x14061002e: and ebx, edx
    *(bytes<0>*)<sym> = t326;

    // 0x140610030: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t327;
    *(uint8_t*)0x7fff001fee06 = t328;
    *(uint8_t*)0x7fff001fee05 = t329;
    *(uint8_t*)0x7fff001fee04 = t330;
    *(uint8_t*)0x7fff001fee03 = t331;
    *(uint8_t*)0x7fff001fee02 = t332;
    *(uint8_t*)0x7fff001fee01 = t333;
    *(uint64_t*)0x7fff001fee00 = v3404;

    // 0x1406100ac: mov qword ptr [rbp - 0x130], rbx
    *(uint64_t*)0x7fff001fed00 = v3491;

    // 0x1406100d1: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3599;

    // 0x140610116: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf38bcfad4efd7eca;

    // 0x140610126: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3707;

    // 0x14061012d: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3034;

    // 0x1406101aa: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t334;
    *(uint8_t*)0x7fff001fedae = t335;
    *(uint8_t*)0x7fff001fedad = t336;
    *(uint8_t*)0x7fff001fedac = t337;
    *(uint8_t*)0x7fff001fedab = t338;
    *(uint8_t*)0x7fff001fedaa = t339;
    *(uint8_t*)0x7fff001feda9 = t340;
    *(uint64_t*)0x7fff001feda8 = v3744;

    // 0x1406101d6: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t341;
    *(uint8_t*)0x7fff001fed6e = t342;
    *(uint8_t*)0x7fff001fed6d = t343;
    *(uint8_t*)0x7fff001fed6c = t344;
    *(uint8_t*)0x7fff001fed6b = t345;
    *(uint8_t*)0x7fff001fed6a = t346;
    *(uint8_t*)0x7fff001fed69 = t347;
    *(uint64_t*)0x7fff001fed68 = v3840;

    // 0x140610267: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v4090;

    // 0x1406102bb: cmp rsi, rcx
    *(bytes<0>*)<sym> = t348;

    // 0x1406102d2: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t349;
    *(uint8_t*)0x7fff001fedbe = t350;
    *(uint8_t*)0x7fff001fedbd = t351;
    *(uint8_t*)0x7fff001fedbc = t352;
    *(uint8_t*)0x7fff001fedbb = t353;
    *(uint8_t*)0x7fff001fedba = t354;
    *(uint8_t*)0x7fff001fedb9 = t355;
    *(uint64_t*)0x7fff001fedb8 = v4123;

    // 0x1406102f8: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t356;
    *(uint8_t*)0x7fff001fed36 = t357;
    *(uint8_t*)0x7fff001fed35 = t358;
    *(uint8_t*)0x7fff001fed34 = t359;
    *(uint8_t*)0x7fff001fed33 = t360;
    *(uint8_t*)0x7fff001fed32 = t361;
    *(uint8_t*)0x7fff001fed31 = t362;
    *(uint64_t*)0x7fff001fed30 = v4170;

    // 0x140610309: cmp r9, rcx
    *(bytes<0>*)<sym> = t363;

    // 0x140610349: cmp r14, rcx
    *(bytes<0>*)<sym> = t364;

    // 0x14061034f: mov r8d, edi
    *(bytes<0>*)<sym> = t365;

    // 0x14061036d: movzx esi, sil
    *(bytes<0>*)<sym> = t366;
    *(bytes<0>*)<sym> = t367;

    // 0x140610396: movzx ecx, r8b
    *(bytes<0>*)<sym> = t368;
    *(bytes<0>*)<sym> = t369;

    // 0x14061039d: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v4453;

    // 0x1406103aa: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4473;

    // 0x1406103c1: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4499;

    // 0x1406103cb: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v4524;

    // 0x1406103df: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v4544;

    // 0x1406103f3: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v4565;

    // 0x14061040b: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t370;
    *(uint8_t*)0x7fff001fecee = t371;
    *(uint8_t*)0x7fff001feced = t372;
    *(uint8_t*)0x7fff001fecec = t373;
    *(uint8_t*)0x7fff001feceb = t374;
    *(uint8_t*)0x7fff001fecea = t375;
    *(uint8_t*)0x7fff001fece9 = t376;
    *(uint64_t*)0x7fff001fece8 = v4597;

    // 0x140610439: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t377;
    *(uint8_t*)0x7fff001fed0e = t378;
    *(uint8_t*)0x7fff001fed0d = t379;
    *(uint8_t*)0x7fff001fed0c = t380;
    *(uint8_t*)0x7fff001fed0b = t381;
    *(uint8_t*)0x7fff001fed0a = t382;
    *(uint8_t*)0x7fff001fed09 = t383;
    *(uint64_t*)0x7fff001fed08 = v4633;

    // 0x140610443: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4648;

    // 0x14061044f: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v4663;

    // 0x14061045d: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t384;
    *(uint8_t*)0x7fff001fed2e = t385;
    *(uint8_t*)0x7fff001fed2d = t386;
    *(uint8_t*)0x7fff001fed2c = t387;
    *(uint8_t*)0x7fff001fed2b = t388;
    *(uint8_t*)0x7fff001fed2a = t389;
    *(uint8_t*)0x7fff001fed29 = t390;
    *(uint64_t*)0x7fff001fed28 = v4676;

    // 0x14061046b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t391;
    *(uint8_t*)0x7fff001fed56 = t392;
    *(uint8_t*)0x7fff001fed55 = t393;
    *(uint8_t*)0x7fff001fed54 = t394;
    *(uint8_t*)0x7fff001fed53 = t395;
    *(uint8_t*)0x7fff001fed52 = t396;
    *(uint8_t*)0x7fff001fed51 = t397;
    *(uint64_t*)0x7fff001fed50 = v4689;

    // 0x140610479: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t398;
    *(uint8_t*)0x7fff001fed16 = t399;
    *(uint8_t*)0x7fff001fed15 = t400;
    *(uint8_t*)0x7fff001fed14 = t401;
    *(uint8_t*)0x7fff001fed13 = t402;
    *(uint8_t*)0x7fff001fed12 = t403;
    *(uint8_t*)0x7fff001fed11 = t404;
    *(uint64_t*)0x7fff001fed10 = v4702;

    // 0x140610487: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t405;
    *(uint8_t*)0x7fff001fecfe = t406;
    *(uint8_t*)0x7fff001fecfd = t407;
    *(uint8_t*)0x7fff001fecfc = t408;
    *(uint8_t*)0x7fff001fecfb = t409;
    *(uint8_t*)0x7fff001fecfa = t410;
    *(uint8_t*)0x7fff001fecf9 = t411;
    *(uint64_t*)0x7fff001fecf8 = v4715;

    // 0x140610495: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t412;
    *(uint8_t*)0x7fff001fecf6 = t413;
    *(uint8_t*)0x7fff001fecf5 = t414;
    *(uint8_t*)0x7fff001fecf4 = t415;
    *(uint8_t*)0x7fff001fecf3 = t416;
    *(uint8_t*)0x7fff001fecf2 = t417;
    *(uint8_t*)0x7fff001fecf1 = t418;
    *(uint64_t*)0x7fff001fecf0 = v4728;

    // 0x1406104a0: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v4741;

    // 0x1406104b5: mov qword ptr [rax + r12], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v4756;

    // 0x1406104c3: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v4185;

    // 0x1406104de: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v4800;

    // 0x140610530: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4891;

    // 0x14061053a: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4495;

    // 0x14061055c: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4956;

    // 0x140610563: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t419;
    *(uint8_t*)0x7fff001fed96 = t420;
    *(uint8_t*)0x7fff001fed95 = t421;
    *(uint8_t*)0x7fff001fed94 = t422;
    *(uint8_t*)0x7fff001fed93 = t423;
    *(uint8_t*)0x7fff001fed92 = t424;
    *(uint8_t*)0x7fff001fed91 = t425;
    *(uint64_t*)0x7fff001fed90 = v4940;

    // 0x14061057c: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4988;

    // 0x1406105be: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t426;
    *(uint8_t*)0x7fff001fed76 = t427;
    *(uint8_t*)0x7fff001fed75 = t428;
    *(uint8_t*)0x7fff001fed74 = t429;
    *(uint8_t*)0x7fff001fed73 = t430;
    *(uint8_t*)0x7fff001fed72 = t431;
    *(uint8_t*)0x7fff001fed71 = t432;
    *(uint64_t*)0x7fff001fed70 = v5053;

    // 0x14061064d: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t433;
    *(uint8_t*)0x7fff001fee26 = t434;
    *(uint8_t*)0x7fff001fee25 = t435;
    *(uint8_t*)0x7fff001fee24 = t436;
    *(uint8_t*)0x7fff001fee23 = t437;
    *(uint8_t*)0x7fff001fee22 = t438;
    *(uint8_t*)0x7fff001fee21 = t439;
    *(uint64_t*)0x7fff001fee20 = v5210;

    // 0x1406106ac: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t440;
    *(uint8_t*)0x7fff001fee0e = t441;
    *(uint8_t*)0x7fff001fee0d = t442;
    *(uint8_t*)0x7fff001fee0c = t443;
    *(uint8_t*)0x7fff001fee0b = t444;
    *(uint8_t*)0x7fff001fee0a = t445;
    *(uint8_t*)0x7fff001fee09 = t446;
    *(uint64_t*)0x7fff001fee08 = v5321;

    // 0x140610712: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t447;
    *(uint8_t*)0x7fff001fee16 = t448;
    *(uint8_t*)0x7fff001fee15 = t449;
    *(uint8_t*)0x7fff001fee14 = t450;
    *(uint8_t*)0x7fff001fee13 = t451;
    *(uint8_t*)0x7fff001fee12 = t452;
    *(uint8_t*)0x7fff001fee11 = t453;
    *(uint64_t*)0x7fff001fee10 = v5445;

    // 0x140610787: mov qword ptr [rdi], rcx
    *(uint8_t*)0x7fff001fee47 = t447;
    *(uint8_t*)0x7fff001fee46 = t448;
    *(uint8_t*)0x7fff001fee45 = t449;
    *(uint8_t*)0x7fff001fee44 = t450;
    *(uint8_t*)0x7fff001fee43 = t451;
    *(uint8_t*)0x7fff001fee42 = t452;
    *(uint8_t*)0x7fff001fee41 = t453;
    *(uint64_t*)0x7fff001fee40 = v5445;

    // 0x14061078a: mov qword ptr [rdi + 8], r14
    *(uint8_t*)0x7fff001fee4f = t454;
    *(uint8_t*)0x7fff001fee4e = t455;
    *(uint8_t*)0x7fff001fee4d = t456;
    *(uint8_t*)0x7fff001fee4c = t457;
    *(uint8_t*)0x7fff001fee4b = t458;
    *(uint8_t*)0x7fff001fee4a = t459;
    *(uint8_t*)0x7fff001fee49 = t460;
    *(uint64_t*)0x7fff001fee48 = v5566;

    // 0x1406107af: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5639;

    // 0x1406107cb: mov qword ptr [rdi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t461;
    *(uint8_t*)0x7fff001fee76 = t462;
    *(uint8_t*)0x7fff001fee75 = t463;
    *(uint8_t*)0x7fff001fee74 = t464;
    *(uint8_t*)0x7fff001fee73 = t465;
    *(uint8_t*)0x7fff001fee72 = t466;
    *(uint8_t*)0x7fff001fee71 = t467;
    *(uint64_t*)0x7fff001fee70 = v5673;

    // 0x140610831: mov qword ptr [rdi + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t468;
    *(uint8_t*)0x7fff001fee96 = t469;
    *(uint8_t*)0x7fff001fee95 = t470;
    *(uint8_t*)0x7fff001fee94 = t471;
    *(uint8_t*)0x7fff001fee93 = t472;
    *(uint8_t*)0x7fff001fee92 = t473;
    *(uint8_t*)0x7fff001fee91 = t474;
    *(uint64_t*)0x7fff001fee90 = v5778;

    // 0x140610862: mov qword ptr [rdi + 0x70], rdx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v5826;

    // 0x140610866: mov qword ptr [rdi + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v5813;

    // 0x1406108a8: mov qword ptr [rdi + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t475;
    *(uint8_t*)0x7fff001feece = t476;
    *(uint8_t*)0x7fff001feecd = t477;
    *(uint8_t*)0x7fff001feecc = t478;
    *(uint8_t*)0x7fff001feecb = t479;
    *(uint8_t*)0x7fff001feeca = t480;
    *(uint8_t*)0x7fff001feec9 = t481;
    *(uint64_t*)0x7fff001feec8 = v5912;

    // 0x1406108f0: mov qword ptr [rdi + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5993;

    // 0x140610926: mov qword ptr [rdi + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t482;
    *(uint8_t*)0x7fff001fef3e = t483;
    *(uint8_t*)0x7fff001fef3d = t484;
    *(uint8_t*)0x7fff001fef3c = t485;
    *(uint8_t*)0x7fff001fef3b = t486;
    *(uint8_t*)0x7fff001fef3a = t487;
    *(uint8_t*)0x7fff001fef39 = t488;
    *(uint64_t*)0x7fff001fef38 = v6046;

    // 0x140610934: imul eax, ecx, 0xe9e9509
    *(bytes<0>*)<sym> = t489;

    // 0x14061093f: lea esi, [rax + rdx]
    *(bytes<0>*)<sym> = t490;

    // 0x140610942: shr eax, 0x12
    *(bytes<0>*)<sym> = t491;

    // 0x140610945: and esi, 0x3ffff
    *(bytes<0>*)<sym> = t492;

    // 0x14061094b: cmp esi, edx
    *(bytes<0>*)<sym> = t493;

    // 0x140610951: shl eax, 0x12
    *(bytes<0>*)<sym> = t494;

    // 0x140610954: or eax, esi
    *(bytes<0>*)<sym> = t495;

    // 0x14061098d: mov qword ptr [rdi + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t496;
    *(uint8_t*)0x7fff001fef46 = t497;
    *(uint8_t*)0x7fff001fef45 = t498;
    *(uint8_t*)0x7fff001fef44 = t499;
    *(uint8_t*)0x7fff001fef43 = t500;
    *(uint8_t*)0x7fff001fef42 = t501;
    *(uint8_t*)0x7fff001fef41 = t502;
    *(uint64_t*)0x7fff001fef40 = v6169;

    // 0x14061099b: mov qword ptr [rdi + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t503;
    *(uint8_t*)0x7fff001fef66 = t504;
    *(uint8_t*)0x7fff001fef65 = t505;
    *(uint8_t*)0x7fff001fef64 = t506;
    *(uint8_t*)0x7fff001fef63 = t507;
    *(uint8_t*)0x7fff001fef62 = t508;
    *(uint8_t*)0x7fff001fef61 = t509;
    *(uint64_t*)0x7fff001fef60 = v6188;

    // 0x140610ac6: mov qword ptr [r12 + 0x150], r13
    *(uint8_t*)0x7fff001fef97 = t510;
    *(uint8_t*)0x7fff001fef96 = t511;
    *(uint8_t*)0x7fff001fef95 = t512;
    *(uint8_t*)0x7fff001fef94 = t513;
    *(uint8_t*)0x7fff001fef93 = t514;
    *(uint8_t*)0x7fff001fef92 = t515;
    *(uint8_t*)0x7fff001fef91 = t516;
    *(uint64_t*)0x7fff001fef90 = v6463;

    // 0x140610af5: mov qword ptr [r12 + 0x158], r11
    *(uint8_t*)0x7fff001fef9f = t517;
    *(uint8_t*)0x7fff001fef9e = t518;
    *(uint8_t*)0x7fff001fef9d = t519;
    *(uint8_t*)0x7fff001fef9c = t520;
    *(uint8_t*)0x7fff001fef9b = t521;
    *(uint8_t*)0x7fff001fef9a = t522;
    *(uint8_t*)0x7fff001fef99 = t523;
    *(uint64_t*)0x7fff001fef98 = v6500;

    // 0x140610b3a: mov qword ptr [r13 + 0x170], r12
    *(uint64_t*)0x7fff001fefb0 = v6560;

    // 0x140610b78: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t524;
    *(uint8_t*)0x7fff001fefde = t525;
    *(uint8_t*)0x7fff001fefdd = t526;
    *(uint8_t*)0x7fff001fefdc = t527;
    *(uint8_t*)0x7fff001fefdb = t528;
    *(uint8_t*)0x7fff001fefda = t529;
    *(uint8_t*)0x7fff001fefd9 = t530;
    *(uint64_t*)0x7fff001fefd8 = v6647;

    // 0x140610bcd: mov qword ptr [r13 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6742;

    // 0x14039fd0c: call 0x14038d18e
    *(uint64_t*)0x7fff001fee38 = 0x14039fd11;

    // 0x14039fd19: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xfd;
    *(uint64_t*)0x7fff001feff8 = 0x14039fd1d;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t531;
    *(uint8_t*)0x7fff001feff6 = t532;
    *(uint8_t*)0x7fff001feff5 = t533;
    *(uint8_t*)0x7fff001feff4 = t534;
    *(uint8_t*)0x7fff001feff3 = t535;
    *(uint8_t*)0x7fff001feff2 = t536;
    *(uint8_t*)0x7fff001feff1 = t537;
    *(uint64_t*)0x7fff001feff0 = v6919;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t538;
    *(uint8_t*)0x7fff001fefee = t539;
    *(uint8_t*)0x7fff001fefed = t540;
    *(uint8_t*)0x7fff001fefec = t541;
    *(uint8_t*)0x7fff001fefeb = t542;
    *(uint8_t*)0x7fff001fefea = t543;
    *(uint8_t*)0x7fff001fefe9 = t544;
    *(uint64_t*)0x7fff001fefe8 = v6895;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t545;
    *(uint8_t*)0x7fff001fefe6 = t546;
    *(uint8_t*)0x7fff001fefe5 = t547;
    *(uint8_t*)0x7fff001fefe4 = t548;
    *(uint8_t*)0x7fff001fefe3 = t549;
    *(uint8_t*)0x7fff001fefe2 = t550;
    *(uint8_t*)0x7fff001fefe1 = t551;
    *(uint64_t*)0x7fff001fefe0 = v6917;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6893;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t552;
    *(uint8_t*)0x7fff001fefd6 = t553;
    *(uint8_t*)0x7fff001fefd5 = t554;
    *(uint8_t*)0x7fff001fefd4 = t555;
    *(uint8_t*)0x7fff001fefd3 = t556;
    *(uint8_t*)0x7fff001fefd2 = t557;
    *(uint8_t*)0x7fff001fefd1 = t558;
    *(uint64_t*)0x7fff001fefd0 = v6903;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t559;
    *(uint8_t*)0x7fff001fefce = t560;
    *(uint8_t*)0x7fff001fefcd = t561;
    *(uint8_t*)0x7fff001fefcc = t562;
    *(uint8_t*)0x7fff001fefcb = t563;
    *(uint8_t*)0x7fff001fefca = t564;
    *(uint8_t*)0x7fff001fefc9 = t565;
    *(uint64_t*)0x7fff001fefc8 = v6935;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t566;
    *(uint8_t*)0x7fff001fefc6 = t567;
    *(uint8_t*)0x7fff001fefc5 = t568;
    *(uint8_t*)0x7fff001fefc4 = t569;
    *(uint8_t*)0x7fff001fefc3 = t570;
    *(uint8_t*)0x7fff001fefc2 = t571;
    *(uint8_t*)0x7fff001fefc1 = t572;
    *(uint64_t*)0x7fff001fefc0 = v6933;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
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

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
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

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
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

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0x8;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = 0xfffffffffffffd28;

    // 0x14027c238: movups xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14027c249: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0xfffffffffffffff8;

    // 0x14027c29f: movups xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14027c2a5: movups xmmword ptr [r9], xmm0
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14027c2a9: movups xmmword ptr [rcx + r8], xmm0
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14027c2b1: movups xmmword ptr [r9 + r8], xmm0
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x14001ad9f: movq qword ptr [rsp + rcx + 0x20], xmm1
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = 0x0;

    // 0x14001ade1: call r10
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xad;
    *(uint64_t*)0x7fff001fee98 = 0x14001ade4;

    // 0x14001af96: push r15
    *(uint8_t*)0x7fff001fee97 = 0xa1;
    *(uint8_t*)0x7fff001fee96 = 0x50;
    *(uint8_t*)0x7fff001fee95 = 0x7e;
    *(uint8_t*)0x7fff001fee94 = 0x99;
    *(uint8_t*)0x7fff001fee93 = 0x25;
    *(uint8_t*)0x7fff001fee92 = 0x62;
    *(uint8_t*)0x7fff001fee91 = 0x52;
    *(uint64_t*)0x7fff001fee90 = v7198;

    // 0x14001af98: push r14
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x7f;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x1f;
    *(uint8_t*)0x7fff001fee89 = 0xee;
    *(uint64_t*)0x7fff001fee88 = v7227;

    // 0x14001af9a: push r13
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v7220;

    // 0x14001af9c: push r12
    *(uint8_t*)0x7fff001fee7f = 0x21;
    *(uint8_t*)0x7fff001fee7e = 0xad;
    *(uint8_t*)0x7fff001fee7d = 0x7d;
    *(uint8_t*)0x7fff001fee7c = 0x46;
    *(uint8_t*)0x7fff001fee7b = 0x47;
    *(uint8_t*)0x7fff001fee7a = 0x64;
    *(uint8_t*)0x7fff001fee79 = 0x4a;
    *(uint64_t*)0x7fff001fee78 = v7185;

    // 0x14001af9e: push rsi
    *(uint8_t*)0x7fff001fee77 = t573;
    *(uint8_t*)0x7fff001fee76 = t574;
    *(uint8_t*)0x7fff001fee75 = t575;
    *(uint8_t*)0x7fff001fee74 = t576;
    *(uint8_t*)0x7fff001fee73 = t577;
    *(uint8_t*)0x7fff001fee72 = t578;
    *(uint8_t*)0x7fff001fee71 = t579;
    *(uint64_t*)0x7fff001fee70 = v7148;

    // 0x14001af9f: push rdi
    *(uint8_t*)0x7fff001fee6f = t580;
    *(uint8_t*)0x7fff001fee6e = t581;
    *(uint8_t*)0x7fff001fee6d = t582;
    *(uint8_t*)0x7fff001fee6c = t583;
    *(uint8_t*)0x7fff001fee6b = t584;
    *(uint8_t*)0x7fff001fee6a = t585;
    *(uint8_t*)0x7fff001fee69 = t586;
    *(uint64_t*)0x7fff001fee68 = v7152;

    // 0x14001afa0: push rbp
    *(uint8_t*)0x7fff001fee67 = t587;
    *(uint8_t*)0x7fff001fee66 = t588;
    *(uint8_t*)0x7fff001fee65 = t589;
    *(uint8_t*)0x7fff001fee64 = t590;
    *(uint8_t*)0x7fff001fee63 = t591;
    *(uint8_t*)0x7fff001fee62 = t592;
    *(uint8_t*)0x7fff001fee61 = t593;
    *(uint64_t*)0x7fff001fee60 = v6925;

    // 0x14001afa1: push rbx
    *(uint8_t*)0x7fff001fee5f = 0x24;
    *(uint8_t*)0x7fff001fee5e = 0xe9;
    *(uint8_t*)0x7fff001fee5d = 0x97;
    *(uint8_t*)0x7fff001fee5c = 0xcc;
    *(uint8_t*)0x7fff001fee5b = 0x9d;
    *(uint8_t*)0x7fff001fee5a = 0xc3;
    *(uint8_t*)0x7fff001fee59 = 0xd0;
    *(uint64_t*)0x7fff001fee58 = v7150;

    // 0x14001b00a: mov qword ptr [r8 + 0x18], rcx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint64_t*)0x18 = v7884;

    // 0x14001b026: cmp rcx, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x14001b029: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fedef = t594;
    *(uint8_t*)0x7fff001fedee = t595;
    *(uint8_t*)0x7fff001feded = t596;
    *(uint8_t*)0x7fff001fedec = t597;
    *(uint8_t*)0x7fff001fedeb = t598;
    *(uint8_t*)0x7fff001fedea = t599;
    *(uint8_t*)0x7fff001fede9 = t600;
    *(uint64_t*)0x7fff001fede8 = v7685;

    // 0x14001b02e: mov qword ptr [rsp + 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0xa9;
    *(uint8_t*)0x7fff001fedfe = 0xd2;
    *(uint8_t*)0x7fff001fedfd = 0x99;
    *(uint8_t*)0x7fff001fedfc = 0xf1;
    *(uint8_t*)0x7fff001fedfb = 0x19;
    *(uint8_t*)0x7fff001fedfa = 0xd3;
    *(uint8_t*)0x7fff001fedf9 = 0x25;
    *(uint64_t*)0x7fff001fedf8 = v7853;

    // 0x14001b046: mov qword ptr [rsp + 0x30], rcx
    *(uint8_t*)0x7fff001fedf7 = t601;
    *(uint8_t*)0x7fff001fedf6 = t602;
    *(uint8_t*)0x7fff001fedf5 = t603;
    *(uint8_t*)0x7fff001fedf4 = t604;
    *(uint8_t*)0x7fff001fedf3 = t605;
    *(uint8_t*)0x7fff001fedf2 = t606;
    *(uint8_t*)0x7fff001fedf1 = t607;
    *(uint64_t*)0x7fff001fedf0 = v7951;

    // 0x14001b084: mov qword ptr [rsp + 0x48], rdx
    *(uint8_t*)0x7fff001fee0f = 0x94;
    *(uint8_t*)0x7fff001fee0e = 0xae;
    *(uint8_t*)0x7fff001fee0d = 0x5b;
    *(uint8_t*)0x7fff001fee0c = 0xdb;
    *(uint8_t*)0x7fff001fee0b = 0xff;
    *(uint8_t*)0x7fff001fee0a = 0xc1;
    *(uint8_t*)0x7fff001fee09 = 0xc4;
    *(uint64_t*)0x7fff001fee08 = v7994;

    // 0x14001b0a1: mov qword ptr [rsp + 0x40], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0x40;
    *(uint8_t*)0x7fff001fee02 = 0x1;
    *(uint8_t*)0x7fff001fee01 = 0xb1;
    *(uint64_t*)0x7fff001fee00 = v8020;

    // 0x14001b0a6: mov qword ptr [rsp + 0x20], 0
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = 0x0;

    // 0x14001b0b5: test rax, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027bf43: cmp r8, 8
    *(bytes<0>*)<sym> = 0x38;

    // 0x14027bf49: cmp r8, 0x10
    *(bytes<0>*)<sym> = 0x30;

    // 0x14027bf60: cmp r8, 0x20
    *(bytes<0>*)<sym> = 0x20;

    // 0x14027bfda: test cl, 0xf
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c080: movaps xmmword ptr [rcx - 0x10], xmm0
    *(uint128_t*)0x7fff001fee10 = 0x80;
    *(uint128_t*)0x7fff001fee20 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14027c0a5: movaps xmmword ptr [rcx - 0x10], xmm0
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14001b112: call qword ptr [rsp + 0x40]
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x1;
    *(uint8_t*)0x7fff001fedb9 = 0xb1;
    *(uint64_t*)0x7fff001fedb8 = 0x14001b116;

    // 0x14001b184: push r15
    *(uint8_t*)0x7fff001fedb7 = 0x6c;
    *(uint8_t*)0x7fff001fedb6 = 0xde;
    *(uint8_t*)0x7fff001fedb5 = 0xda;
    *(uint8_t*)0x7fff001fedb4 = 0x71;
    *(uint8_t*)0x7fff001fedb3 = 0x68;
    *(uint8_t*)0x7fff001fedb2 = 0x42;
    *(uint8_t*)0x7fff001fedb1 = 0xa7;
    *(uint64_t*)0x7fff001fedb0 = v7907;

    // 0x14001b186: push r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7972;

    // 0x14001b188: push r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7913;

    // 0x14001b18a: push r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8077;

    // 0x14001b18c: push rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v8079;

    // 0x14001b18d: push rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7803;

    // 0x14001b18e: push rbp
    *(uint8_t*)0x7fff001fed87 = 0x6c;
    *(uint8_t*)0x7fff001fed86 = 0xde;
    *(uint8_t*)0x7fff001fed85 = 0xda;
    *(uint8_t*)0x7fff001fed84 = 0x71;
    *(uint8_t*)0x7fff001fed83 = 0x68;
    *(uint8_t*)0x7fff001fed82 = 0x42;
    *(uint8_t*)0x7fff001fed81 = 0xa7;
    *(uint64_t*)0x7fff001fed80 = v7807;

    // 0x14001b18f: push rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v7805;

    // 0x14001b1e5: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14001b221: test r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14001b22e: mov dword ptr [rcx + r11], eax
    *(uint8_t*)0x140377ca3 = 0xff;
    *(uint8_t*)0x140377ca2 = 0xff;
    *(uint8_t*)0x140377ca1 = 0xff;
    *(uint8_t*)0x140377ca0 = 0xff;
    *(uint32_t*)0x140377ca0 = 0xffffffff;

    // 0x14001b232: test eax, eax
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x14001b2b5: mov qword ptr [rsp + 0x98], r8
    *(uint8_t*)0x7fff001fed3f = t608;
    *(uint8_t*)0x7fff001fed3e = t609;
    *(uint8_t*)0x7fff001fed3d = t610;
    *(uint8_t*)0x7fff001fed3c = t611;
    *(uint8_t*)0x7fff001fed3b = t612;
    *(uint8_t*)0x7fff001fed3a = t613;
    *(uint8_t*)0x7fff001fed39 = t614;
    *(uint64_t*)0x7fff001fed38 = v8336;

    // 0x14001b2f5: mov dword ptr [rsp], eax
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x14001b325: mov dword ptr [rsp + 0x30], eax
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x14001b33e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fecc0 = v8895;

    // 0x14001b354: mov qword ptr [rsp + 0x80], rbx
    *(uint8_t*)0x7fff001fed27 = 0xab;
    *(uint8_t*)0x7fff001fed26 = 0x62;
    *(uint8_t*)0x7fff001fed25 = 0xd0;
    *(uint8_t*)0x7fff001fed24 = 0xdc;
    *(uint8_t*)0x7fff001fed23 = 0xd1;
    *(uint8_t*)0x7fff001fed22 = 0xc4;
    *(uint8_t*)0x7fff001fed21 = 0x91;
    *(uint64_t*)0x7fff001fed20 = v8561;

    // 0x14001b371: mov qword ptr [rsp + 0x48], rax
    *(uint64_t*)0x7fff001fece8 = v8988;

    // 0x14001b394: mov qword ptr [rsp + 0x40], rax
    *(uint64_t*)0x7fff001fece0 = v9064;

    // 0x14001b3be: mov qword ptr [rsp + 8], rax
    *(uint64_t*)0x7fff001feca8 = v9146;

    // 0x14001b3ed: mov qword ptr [rsp + 0x28], rax
    *(uint64_t*)0x7fff001fecc8 = v9234;

    // 0x14001b419: mov qword ptr [rsp + 0x50], rax
    *(uint64_t*)0x7fff001fecf0 = v9316;

    // 0x14001b43b: mov qword ptr [rsp + 0x60], rax
    *(uint64_t*)0x7fff001fed00 = v9392;

    // 0x14001b464: mov qword ptr [rsp + 0x10], rax
    *(uint64_t*)0x7fff001fecb0 = v9474;

    // 0x14001b495: mov qword ptr [rsp + 0x18], rax
    *(uint64_t*)0x7fff001fecb8 = v9562;

    // 0x14001b4c2: mov qword ptr [rsp + 0x70], rax
    *(uint64_t*)0x7fff001fed10 = v9644;

    // 0x14001b4e7: mov qword ptr [rsp + 0x38], rax
    *(uint64_t*)0x7fff001fecd8 = v9720;

    // 0x14001b510: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v8454;

    // 0x14001b51d: mov qword ptr [rsp + 0x58], rax
    *(uint64_t*)0x7fff001fecf8 = v9817;

    // 0x14001b54d: mov qword ptr [rsp + 0x68], r8
    *(uint64_t*)0x7fff001fed08 = v9907;

    // 0x14001b5a1: mov qword ptr [rsp + 0x78], rax
    *(uint64_t*)0x7fff001fed18 = v10027;

    // 0x14001b5de: mov qword ptr [rsp], rax
    *(uint64_t*)0x7fff001feca0 = v10138;

    // 0x14001b615: mov qword ptr [rsp + 0x30], rax
    *(uint64_t*)0x7fff001fecd0 = v10233;

    // 0x14001b654: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fecc0 = v10358;

    // 0x14001b68c: mov qword ptr [rsp + 0x48], rdx
    *(uint64_t*)0x7fff001fece8 = v10451;

    // 0x14001b6f3: mov qword ptr [rsp + 0x40], r15
    *(uint64_t*)0x7fff001fece0 = v10594;

    // 0x14001b716: mov qword ptr [rsp + 8], rdx
    *(uint64_t*)0x7fff001feca8 = v10664;

    // 0x14001b755: mov qword ptr [rsp + 0x28], rdx
    *(uint64_t*)0x7fff001fecc8 = v10782;

    // 0x14001b78e: mov qword ptr [rsp + 0x50], rdx
    *(uint64_t*)0x7fff001fecf0 = v10884;

    // 0x14001b7ce: mov qword ptr [rsp + 0x60], rdx
    *(uint64_t*)0x7fff001fed00 = v11002;

    // 0x14001b7fc: mov qword ptr [rsp + 0x10], rdx
    *(uint64_t*)0x7fff001fecb0 = v11072;

    // 0x14001b83b: mov qword ptr [rsp + 0x18], rax
    *(uint64_t*)0x7fff001fecb8 = v11188;

    // 0x14001b877: mov qword ptr [rsp + 0x70], rdx
    *(uint64_t*)0x7fff001fed10 = v11292;

    // 0x14001b8b9: mov qword ptr [rsp + 0x38], rdx
    *(uint64_t*)0x7fff001fecd8 = v11410;

    // 0x14001b8e3: mov qword ptr [rsp + 0x58], rax
    *(uint64_t*)0x7fff001fecf8 = v11478;

    // 0x14001b91f: mov qword ptr [rsp + 0x68], rax
    *(uint64_t*)0x7fff001fed08 = v11594;

    // 0x14001b95e: mov qword ptr [rsp + 0x78], rdx
    *(uint64_t*)0x7fff001fed18 = v11698;

    // 0x14001b9a4: mov qword ptr [rsp], r9
    *(uint64_t*)0x7fff001feca0 = v11816;

    // 0x14001b9d4: mov qword ptr [rsp + 0x30], r15
    *(uint64_t*)0x7fff001fecd0 = v11884;

    // 0x14001ba0b: mov qword ptr [rsp + 0x20], rdx
    *(uint64_t*)0x7fff001fecc0 = v12000;

    // 0x14001ba44: mov qword ptr [rsp + 0x48], rdx
    *(uint64_t*)0x7fff001fece8 = v12102;

    // 0x14001ba86: mov qword ptr [rsp + 0x40], rdx
    *(uint64_t*)0x7fff001fece0 = v12220;

    // 0x14001bab3: mov qword ptr [rsp + 8], r9
    *(uint64_t*)0x7fff001feca8 = v12288;

    // 0x14001baf0: mov qword ptr [rsp + 0x28], rdx
    *(uint64_t*)0x7fff001fecc8 = v12406;

    // 0x14001bb52: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fecf0 = v12524;

    // 0x14001bb95: mov qword ptr [rsp + 0x60], r9
    *(uint64_t*)0x7fff001fed00 = v12669;

    // 0x14001bbdd: mov qword ptr [rsp + 0x10], rbx
    *(uint64_t*)0x7fff001fecb0 = v12789;

    // 0x14001bc1b: mov qword ptr [rsp + 0x18], rdx
    *(uint64_t*)0x7fff001fecb8 = v12905;

    // 0x14001bc5e: mov qword ptr [rsp + 0x70], rax
    *(uint64_t*)0x7fff001fed10 = v13023;

    // 0x14001bc9d: mov qword ptr [rsp + 0x38], rdx
    *(uint64_t*)0x7fff001fecd8 = v13143;

    // 0x14001bce2: mov qword ptr [rsp + 0x58], r9
    *(uint64_t*)0x7fff001fecf8 = v13259;

    // 0x14001bd22: mov qword ptr [rsp + 0x68], rax
    *(uint64_t*)0x7fff001fed08 = v13377;

    // 0x14001bd64: mov qword ptr [rsp + 0x78], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x2;
    *(uint64_t*)0x7fff001fed18 = v13495;

    // 0x14001bda5: mov qword ptr [rsp], rax
    *(uint64_t*)0x7fff001feca0 = v13615;

    // 0x14001bde0: mov qword ptr [rsp + 0x30], rdx
    *(uint64_t*)0x7fff001fecd0 = v13731;

    // 0x14001be25: mov qword ptr [rsp + 0x20], r9
    *(uint64_t*)0x7fff001fecc0 = v13851;

    // 0x14001be75: mov qword ptr [rsp + 0x48], rax
    *(uint64_t*)0x7fff001fece8 = v13975;

    // 0x14001beb6: mov qword ptr [rsp + 0x40], rdx
    *(uint64_t*)0x7fff001fece0 = v14093;

    // 0x14001bef8: mov qword ptr [rsp + 8], rdx
    *(uint64_t*)0x7fff001feca8 = v14215;

    // 0x14001bf37: mov qword ptr [rsp + 0x28], rax
    *(uint64_t*)0x7fff001fecc8 = v14335;

    // 0x14001bf77: mov qword ptr [rsp + 0x50], rbx
    *(uint64_t*)0x7fff001fecf0 = v14453;

    // 0x14001bfbc: mov qword ptr [rsp + 0x60], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v14571;

    // 0x14001bffe: mov qword ptr [rsp + 0x10], r15
    *(uint64_t*)0x7fff001fecb0 = v14687;

    // 0x14001c041: mov qword ptr [rsp + 0x18], r9
    *(uint64_t*)0x7fff001fecb8 = v14805;

    // 0x14001c078: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x28;
    *(uint64_t*)0x7fff001fed10 = v14879;

    // 0x14001c0d5: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x80;
    *(uint64_t*)0x7fff001fecd8 = v15028;

    // 0x14001c103: mov qword ptr [rsp + 0x58], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x8;
    *(uint64_t*)0x7fff001fecf8 = v15098;

    // 0x14001c143: mov qword ptr [rsp + 0x68], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v15216;

    // 0x14001c1b9: mov qword ptr [rsp], r15
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v15421;

    // 0x14001c1e2: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0xa0;
    *(uint64_t*)0x7fff001fecd0 = v15489;

    // 0x14001c222: mov qword ptr [rsp + 0x20], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x2;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v15607;

    // 0x14001c25a: mov qword ptr [rsp + 0x48], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x64;
    *(uint64_t*)0x7fff001fece8 = v15709;

    // 0x14001c29b: mov qword ptr [rsp + 0x40], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v15827;

    // 0x14001c2ca: mov qword ptr [rsp + 8], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x4;
    *(uint8_t*)0x7fff001feca9 = 0x8;
    *(uint64_t*)0x7fff001feca8 = v15899;

    // 0x14001c30a: mov qword ptr [rsp + 0x28], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x88;
    *(uint64_t*)0x7fff001fecc8 = v16017;

    // 0x14001c340: mov qword ptr [rsp + 0x50], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x2;
    *(uint8_t*)0x7fff001fecf1 = 0x9c;
    *(uint64_t*)0x7fff001fecf0 = v16117;

    // 0x14001c35e: mov dword ptr [rsp + 0x8c], r13d
    *(uint8_t*)0x7fff001fed2f = 0x35;
    *(uint8_t*)0x7fff001fed2e = 0x1f;
    *(uint8_t*)0x7fff001fed2d = 0xe7;
    *(uint8_t*)0x7fff001fed2c = 0xbe;
    *(uint32_t*)0x7fff001fed2c = 0x351fe7be;

    // 0x14001c39f: mov dword ptr [rdx], r12d
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1;
    *(uint8_t*)0x7fff001fee11 = 0x8;
    *(uint32_t*)0x7fff001fee10 = 0x108e8;

    // 0x14001c3a2: mov dword ptr [rdx + 4], esi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x14001c3aa: mov dword ptr [rdx + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0xa0;
    *(uint32_t*)0x7fff001fee18 = 0xa000;

    // 0x14001c3d3: mov qword ptr [rsp + 0x10], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x80;
    *(uint64_t*)0x7fff001fecb0 = v16338;

    // 0x14001c3f8: mov dword ptr [rdx + 0xc], ecx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x2;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x80;
    *(uint32_t*)0x7fff001fee1c = 0x20080;

    // 0x14001c40b: mov dword ptr [rdx + 0x10], esi
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x64;
    *(uint32_t*)0x7fff001fee20 = 0x6400;

    // 0x14001c413: mov dword ptr [rdx + 0x14], ecx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x14001c41b: mov dword ptr [rdx + 0x18], ecx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x4;
    *(uint8_t*)0x7fff001fee29 = 0x8;
    *(uint32_t*)0x7fff001fee28 = 0x40800;

    // 0x14001c41e: mov dword ptr [rdx + 0x1c], r15d
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x88;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x8800;

    // 0x14001c427: mov dword ptr [rdx + 0x20], ecx
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x2;
    *(uint8_t*)0x7fff001fee31 = 0x9c;
    *(uint32_t*)0x7fff001fee30 = 0x29c10;

    // 0x14001c43f: mov qword ptr [rsp + 0x18], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x28;
    *(uint64_t*)0x7fff001fecb8 = v16502;

    // 0x14001c453: mov dword ptr [r15 + 0x24], r9d
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x8;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint32_t*)0x7fff001fee34 = 0x80000;

    // 0x14001c4a6: mov dword ptr [r15 + 0x28], ecx
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x80;
    *(uint32_t*)0x7fff001fee38 = 0x8080;

    // 0x14001c4bf: mov dword ptr [r15 + 0x2c], edx
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x28;
    *(uint8_t*)0x7fff001fee3c = 0x20;
    *(uint32_t*)0x7fff001fee3c = 0x2820;

    // 0x14001c4c3: mov dword ptr [r15 + 0x30], eax
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x10;
    *(uint8_t*)0x7fff001fee41 = 0x88;
    *(uint32_t*)0x7fff001fee40 = 0x1088c0;

    // 0x14001c4c7: mov dword ptr [r15 + 0x34], r9d
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint32_t*)0x7fff001fee44 = 0x0;

    // 0x14001c517: mov dword ptr [r15 + 0x38], r12d
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0xa;
    *(uint8_t*)0x7fff001fee49 = 0x40;
    *(uint32_t*)0x7fff001fee48 = 0xa40c0;

    // 0x14001c52e: mov dword ptr [r15 + 0x3c], ebx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x20;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x80;
    *(uint32_t*)0x7fff001fee4c = 0x200080;

    // 0x14001c569: mov dword ptr [rax], r8d
    *(uint8_t*)0x3 = 0xf;
    *(uint8_t*)0x2 = 0xfd;
    *(uint8_t*)0x1 = 0x8d;
    *(uint8_t*)0x0 = 0x43;
    *(uint32_t*)0x0 = 0xffd8d43;

    // 0x14001c586: movdqa xmmword ptr [rsp + 0xa0], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0xb4;
    *(uint8_t*)0x7fff001fed42 = 0xe3;
    *(uint8_t*)0x7fff001fed41 = 0x3c;
    *(uint128_t*)0x7fff001fed40 = 0xb4e33c7c;

    // 0x14001c58f: mov dword ptr [rsp + rax*4 + 0xa0], r9d
    *(uint8_t*)0x7fff001fed47 = 0x53;
    *(uint8_t*)0x7fff001fed46 = 0x46;
    *(uint8_t*)0x7fff001fed45 = 0x1b;
    *(uint8_t*)0x7fff001fed44 = 0xd1;
    *(uint32_t*)0x7fff001fed44 = 0x53461bd1;

    // 0x14001c5a7: movaps xmmword ptr [rsp + 0xb0], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed57 = 0x53;
    *(uint8_t*)0x7fff001fed56 = 0x46;
    *(uint8_t*)0x7fff001fed55 = 0x1b;
    *(uint8_t*)0x7fff001fed54 = 0xd1;
    *(uint8_t*)0x7fff001fed53 = 0xb4;
    *(uint8_t*)0x7fff001fed52 = 0xe3;
    *(uint8_t*)0x7fff001fed51 = 0x3c;
    *(uint128_t*)0x7fff001fed50 = 0x53461bd1b4e33c7c;

    // 0x14001c5af: mov dword ptr [rsp + rax*4 + 0xb0], r14d
    *(uint8_t*)0x7fff001fed5b = 0xf;
    *(uint8_t*)0x7fff001fed5a = 0x27;
    *(uint8_t*)0x7fff001fed59 = 0xa5;
    *(uint32_t*)0x7fff001fed58 = 0xf27a546;

    // 0x14001c5ca: movaps xmmword ptr [rsp + 0xc0], xmm0
    *(uint8_t*)0x7fff001fed6b = 0xf;
    *(uint8_t*)0x7fff001fed6a = 0x27;
    *(uint8_t*)0x7fff001fed69 = 0xa5;
    *(uint8_t*)0x7fff001fed67 = 0x53;
    *(uint8_t*)0x7fff001fed66 = 0x46;
    *(uint8_t*)0x7fff001fed65 = 0x1b;
    *(uint8_t*)0x7fff001fed64 = 0xd1;
    *(uint8_t*)0x7fff001fed63 = 0xb4;
    *(uint8_t*)0x7fff001fed62 = 0xe3;
    *(uint8_t*)0x7fff001fed61 = 0x3c;
    *(uint128_t*)0x7fff001fed60 = 0xf27a54653461bd1b4e33c7c;

    // 0x14001c5d2: mov dword ptr [rsp + rax*4 + 0xc0], r10d
    *(uint8_t*)0x7fff001fed6f = 0x10;
    *(uint8_t*)0x7fff001fed6e = 0x50;
    *(uint8_t*)0x7fff001fed6d = 0xd9;
    *(uint8_t*)0x7fff001fed6c = 0xd;
    *(uint32_t*)0x7fff001fed6c = 0x1050d90d;

    // 0x14001c5e3: movdqu xmmword ptr [rcx + 4], xmm1
    *(uint8_t*)0x13 = 0x10;
    *(uint8_t*)0x12 = 0x50;
    *(uint8_t*)0x11 = 0xd9;
    *(uint8_t*)0x10 = 0xd;
    *(uint8_t*)0xf = 0xf;
    *(uint8_t*)0xe = 0x27;
    *(uint8_t*)0xd = 0xa5;
    *(uint8_t*)0xc = 0x46;
    *(uint8_t*)0xb = 0x53;
    *(uint8_t*)0xa = 0x46;
    *(uint8_t*)0x9 = 0x1b;
    *(uint8_t*)0x8 = 0xd1;
    *(uint8_t*)0x7 = 0xb4;
    *(uint8_t*)0x6 = 0xe3;
    *(uint8_t*)0x5 = 0x3c;
    *(uint128_t*)0x4 = 0x1050d90d0f27a54653461bd1b4e33c7c;

    // 0x14001b11f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;
```
