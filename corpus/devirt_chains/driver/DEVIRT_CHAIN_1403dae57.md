# Devirtualized pseudocode — chain driver_1403dae57

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403dae57` |
| seed | `0x8084b4e9b97d8338` |
| insns_emulated | `3425` |
| expected_insns | `1017` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7d08dd05468975fe` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 945 |
| raw mem_writes | 6002 |
| stmts after lifting | 2339 |
| constant-only writes before fold | 1234 |
| constant-only writes after fold  | 1234 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 616 |
| CSE duplicate RHS avoided | 82 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.38 |

## Final register state (meta.final_regs)

```
   rax = 0x7d08dd05468963aa
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x7d08dd0546897600
```

## CSE common sub-expressions

```
    t1 = (v3202 ^ v3200)
    t2 = (v3204 * v3200)
    t3 = (v3215 >> 0x3c)
    t4 = (v3224 >> 0x20)
    t5 = (v3226 >> (zext<64>(extract<7:0>(v3217)) & 0x3f))
    t6 = (v3233 ^ v3211)
    t7 = (v3240 * v3200)
    t8 = (v3253 ^ v3251)
    t9 = (v3255 * v3251)
   t10 = (v3266 >> 0x3c)
   t11 = (v3275 >> 0x20)
   t12 = (v3277 >> (zext<64>(extract<7:0>(v3268)) & 0x3f))
   t13 = (v3284 ^ v3262)
   t14 = (v3291 * v3251)
   t15 = (v3298 ^ v3247)
   t16 = (v3309 ^ v3302)
   t17 = (v3331 ^ v3329)
   t18 = (v3344 * v3329)
   t19 = (v3355 >> 0x3c)
   t20 = (v3364 >> 0x20)
   t21 = (v3366 >> (zext<64>(extract<7:0>(v3357)) & 0x3f))
   t22 = (v3373 ^ v3351)
   t23 = (v3380 * v3329)
   t24 = (v3387 ^ v3247)
   t25 = (v3411 ^ v3409)
   t26 = (v3413 * v3409)
   t27 = (v3424 >> 0x3c)
   t28 = (v3433 >> 0x20)
   t29 = (v3435 >> (zext<64>(extract<7:0>(v3426)) & 0x3f))
   t30 = (v3449 ^ v3391)
   t31 = (v3442 ^ v3420)
   t32 = (v3469 * v3409)
   t33 = (v3476 ^ v3247)
   t34 = (v3487 ^ v3480)
   t35 = concat(0x0, ((v3501 == 1) ? 0x1 : 0x0))
   t36 = (v3877 ^ v3875)
   t37 = (v3879 * v3875)
   t38 = (v3890 >> 0x3c)
   t39 = (v3910 >> 0x20)
   t40 = (v3912 >> (zext<64>(extract<7:0>(v3892)) & 0x3f))
   t41 = (v3919 ^ v3886)
   t42 = (v3944 * v3875)
   t43 = (v3957 ^ v3955)
   t44 = (v3959 * v3955)
   t45 = (v3970 >> 0x3c)
   t46 = (v3979 >> 0x20)
   t47 = (v3981 >> (zext<64>(extract<7:0>(v3972)) & 0x3f))
   t48 = (v3988 ^ v3966)
   t49 = (v3995 * v3955)
   t50 = (v4002 ^ v3951)
   t51 = (v4028 ^ v4021)
   t52 = concat(0x0, ((v4042 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4057)
   t54 = (v4069 ^ v4067)
   t55 = (v4071 * v4067)
   t56 = (v4082 >> 0x3c)
   t57 = (v4091 >> 0x20)
   t58 = (v4093 >> (zext<64>(extract<7:0>(v4084)) & 0x3f))
   t59 = (v4100 ^ v4078)
   t60 = (v4107 * v4067)
   t61 = (v4114 ^ v3951)
   t62 = (v4125 ^ v4118)
   t63 = concat(0x0, ((v4139 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v4154)
   t65 = (v4166 ^ v4164)
   t66 = (v4168 * v4164)
   t67 = (v4179 >> 0x3c)
   t68 = (v4188 >> 0x20)
   t69 = (v4190 >> (zext<64>(extract<7:0>(v4181)) & 0x3f))
   t70 = (v4197 ^ v4175)
   t71 = (v4204 * v4164)
   t72 = (v4211 ^ v3951)
   t73 = (v4222 ^ v4215)
   t74 = concat(0x0, ((v4229 == 1) ? 0x1 : 0x0))
   t75 = concat(extract<63:8>(v4253), (((v4139 == 1) ? 0x1 : 0x0) & ((v4042 == 1) ? 0x1 : 0x0)))
   t76 = zext<?>(v4262)
   t77 = (v3873 ^ v4272)
   t78 = (v4276 * v4272)
   t79 = (v4287 >> 0x3c)
   t80 = (v4296 >> 0x20)
   t81 = (v4298 >> (zext<64>(extract<7:0>(v4289)) & 0x3f))
   t82 = zext<?>(v4313)
   t83 = (v4305 ^ v4283)
   t84 = (v4334 * v4272)
   t85 = (v4347 ^ v4345)
   t86 = (v4349 * v4345)
   t87 = (v4360 >> 0x3c)
   t88 = (v4369 >> 0x20)
   t89 = (v4371 >> (zext<64>(extract<7:0>(v4362)) & 0x3f))
   t90 = (v4378 ^ v4356)
   t91 = (v4385 * v4345)
   t92 = (v4392 ^ v4341)
   t93 = concat(0x0, ((v4429 == 1) ? 0x1 : 0x0))
   t94 = (v4442 ^ v4440)
   t95 = (v4455 * v4440)
   t96 = (v4466 >> 0x3c)
   t97 = (v4475 >> 0x20)
   t98 = (v4477 >> (zext<64>(extract<7:0>(v4468)) & 0x3f))
   t99 = (v4484 ^ v4462)
  t100 = (v4491 * v4440)
  t101 = (v4498 ^ v4341)
  t102 = concat(0x0, ((v4524 == 1) ? 0x1 : 0x0))
  t103 = (v4274 ^ v4535)
  t104 = (v4537 * v4535)
  t105 = (v4548 >> 0x3c)
  t106 = (v4557 >> 0x20)
  t107 = (v4559 >> (zext<64>(extract<7:0>(v4550)) & 0x3f))
  t108 = (v4566 ^ v4544)
  t109 = (v4573 * v4535)
  t110 = (v4580 ^ v4341)
  t111 = concat(0x0, ((v4599 == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v4612)
  t113 = concat(extract<63:8>(v4613), (((v4524 == 1) ? 0x1 : 0x0) & ((v4429 == 1) ? 0x1 : 0x0)))
  t114 = zext<?>(v4632)
  t115 = (v4706 | v3311)
  t116 = (v4708 | v3451)
  t117 = concat(0x0, ((v4727 == 0) ? 0x1 : 0x0))
  t118 = (v4781 * v4763)
  t119 = (v4787 + v4783)
  t120 = (v4789 * v2054)
  t121 = (v5042 - v4905)
  t122 = (v4866 - v5084)
  t123 = (v5124 + v5100)
  t124 = (v5507 ^ v5505)
  t125 = (v5509 * v5505)
  t126 = (v5520 >> 0x3c)
  t127 = (v5529 >> 0x20)
  t128 = (v5531 >> (zext<64>(extract<7:0>(v5522)) & 0x3f))
  t129 = (v5538 ^ v5516)
  t130 = (v5545 * v5505)
  t131 = (v5552 ^ v3247)
  t132 = (v5574 + v5556)
  t133 = (v5591 | v3311)
  t134 = concat(0x0, ((v5598 == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v5604)
  t136 = (v5576 * v5605)
  t137 = (v5698 - v5694)
  t138 = (v5681 - v5712)
  t139 = (v5728 + v5720)
  t140 = (v5742 ^ v5738)
  t141 = (v5744 * v5738)
  t142 = (v5755 >> 0x3c)
  t143 = (v5764 >> 0x20)
  t144 = (v5766 >> (zext<64>(extract<7:0>(v5757)) & 0x3f))
  t145 = (v5773 ^ v5751)
  t146 = (v5792 * v5738)
  t147 = (v5799 ^ v3951)
  t148 = (v5823 * v4763)
  t149 = (v5829 + v5825)
  t150 = (v5831 * v5740)
  t151 = (v5845 - v5784)
  t152 = (v5810 - v5784)
  t153 = (v5839 ^ v5877)
  t154 = (v5879 * v5877)
  t155 = (v5890 >> 0x3c)
  t156 = (v5899 >> 0x20)
  t157 = (v5901 >> (zext<64>(extract<7:0>(v5892)) & 0x3f))
  t158 = (v5915 + v5869)
  t159 = (v5908 ^ v5886)
  t160 = (v5925 * v5877)
  t161 = (v5932 ^ v4341)
  t162 = (v5970 - v5784)
  t163 = (v5996 - v5962)
  t164 = (v6020 + v6012)
  t165 = (v5962 + v4814)
  t166 = (v6046 + v6038)
  t167 = (v6081 - v6083)
  t168 = (v5067 - v6083)
  t169 = (v6247 | v4037)
  t170 = (v6249 | v4224)
  t171 = concat(extract<63:8>(v5841), ((v6274 == 0) ? 0x1 : 0x0))
  t172 = concat(extract<63:8>(v5841), (((v6274 == 0) ? 0x1 : 0x0) | 0x1))
  t173 = concat(extract<63:8>(v5841), ((((v6274 == 0) ? 0x1 : 0x0) | 0x1) & 0xd7))
  t174 = zext<?>(v6340)
  t175 = (v6239 * v6343)
  t176 = (v6317 + v6350)
  t177 = (v6397 - v6390)
  t178 = (v6407 + v6399)
  t179 = (v6409 * v6343)
  t180 = (v6419 + v6427)
  t181 = (v6450 * v6343)
  t182 = (v6456 + v6452)
  t183 = (v6458 * v4853)
  t184 = (v6506 * v5605)
  t185 = (v6514 + v5461)
  t186 = (v6518 - v6514)
  t187 = (v5470 - v6514)
  t188 = (v6630 - v6623)
  t189 = (v6640 + v6632)
  t190 = (v6642 * v6343)
  t191 = (v6656 + v6650)
  t192 = (v6685 * v6687)
  t193 = (v6704 * v6687)
  t194 = (v6717 * v6715)
  t195 = (v6719 + v6689)
  t196 = (v6711 * v6683)
  t197 = (v6735 * v6687)
  t198 = (v6687 * v6715)
  t199 = (v6737 + v6731)
  t200 = (v6741 + v6731)
  t201 = (v6815 - v6806)
  t202 = (v6825 + v6817)
  t203 = (v6897 + v5556)
  t204 = zext<?>(v6953)
  t205 = zext<?>(v6956)
  t206 = zext<?>(v6986)
  t207 = (v7017 + v5803)
  t208 = zext<?>(v7098)
  t209 = zext<?>(v7101)
  t210 = (v7025 >> 0x20)
  t211 = zext<?>(v7180)
  t212 = zext<?>(v7217)
  t213 = zext<?>(v7220)
  t214 = zext<?>(v7248)
  t215 = (v7361 + v5936)
  t216 = zext<?>(v7391)
  t217 = zext<?>(v7394)
  t218 = (v7369 >> 0x20)
  t219 = zext<?>(v7464)
  t220 = zext<?>(v7534)
  t221 = zext<?>(v7543)
  t222 = zext<?>(v7558)
  t223 = zext<?>(v7569)
  t224 = zext<?>(v7589)
  t225 = zext<?>(v7600)
  t226 = zext<?>(v7633)
  t227 = (v7685 >> 0x20)
  t228 = zext<?>(v7694)
  t229 = zext<?>(v7707)
  t230 = zext<?>(v7725)
  t231 = zext<?>(v7738)
  t232 = zext<?>(v7766)
  t233 = (v7907 * v7909)
  t234 = (v7915 + v7911)
  t235 = (v7909 * v7929)
  t236 = (v7929 + v7935)
  t237 = (v7963 + v7955)
  t238 = (v7985 + v7977)
  t239 = (v7931 + v2792)
  t240 = (v8039 + v8031)
  t241 = (v8041 + v6062)
  t242 = extract<63:56>(v2048)
  t243 = extract<55:48>(v2048)
  t244 = extract<47:40>(v2048)
  t245 = extract<39:32>(v2048)
  t246 = extract<31:24>(v2048)
  t247 = extract<23:16>(v2048)
  t248 = extract<15:8>(v2048)
  t249 = extract<63:56>(v2050)
  t250 = extract<55:48>(v2050)
  t251 = extract<47:40>(v2050)
  t252 = extract<39:32>(v2050)
  t253 = extract<31:24>(v2050)
  t254 = extract<23:16>(v2050)
  t255 = extract<15:8>(v2050)
  t256 = extract<63:56>(v2054)
  t257 = extract<55:48>(v2054)
  t258 = extract<47:40>(v2054)
  t259 = extract<39:32>(v2054)
  t260 = extract<31:24>(v2054)
  t261 = extract<23:16>(v2054)
  t262 = extract<15:8>(v2054)
  t263 = extract<63:56>(v2058)
  t264 = extract<55:48>(v2058)
  t265 = extract<47:40>(v2058)
  t266 = extract<39:32>(v2058)
  t267 = extract<31:24>(v2058)
  t268 = extract<23:16>(v2058)
  t269 = extract<15:8>(v2058)
  t270 = extract<63:56>(v2056)
  t271 = extract<55:48>(v2056)
  t272 = extract<47:40>(v2056)
  t273 = extract<39:32>(v2056)
  t274 = extract<31:24>(v2056)
  t275 = extract<23:16>(v2056)
  t276 = extract<15:8>(v2056)
  t277 = extract<63:56>(v2051)
  t278 = extract<55:48>(v2051)
  t279 = extract<47:40>(v2051)
  t280 = extract<39:32>(v2051)
  t281 = extract<31:24>(v2051)
  t282 = extract<23:16>(v2051)
  t283 = extract<15:8>(v2051)
  t284 = extract<63:56>(v2053)
  t285 = extract<55:48>(v2053)
  t286 = extract<47:40>(v2053)
  t287 = extract<39:32>(v2053)
  t288 = extract<31:24>(v2053)
  t289 = extract<23:16>(v2053)
  t290 = extract<15:8>(v2053)
  t291 = extract<63:56>(v2055)
  t292 = extract<55:48>(v2055)
  t293 = extract<47:40>(v2055)
  t294 = extract<39:32>(v2055)
  t295 = extract<31:24>(v2055)
  t296 = extract<23:16>(v2055)
  t297 = extract<15:8>(v2055)
  t298 = extract<63:56>(v2057)
  t299 = extract<55:48>(v2057)
  t300 = extract<47:40>(v2057)
  t301 = extract<39:32>(v2057)
  t302 = extract<31:24>(v2057)
  t303 = extract<23:16>(v2057)
  t304 = extract<15:8>(v2057)
  t305 = extract<63:56>(v2403)
  t306 = extract<55:48>(v2403)
  t307 = extract<47:40>(v2403)
  t308 = extract<39:32>(v2403)
  t309 = extract<31:24>(v2403)
  t310 = extract<23:16>(v2403)
  t311 = extract<15:8>(v2403)
  t312 = extract<63:56>(v2059)
  t313 = extract<55:48>(v2059)
  t314 = extract<47:40>(v2059)
  t315 = extract<39:32>(v2059)
  t316 = extract<31:24>(v2059)
  t317 = extract<23:16>(v2059)
  t318 = extract<15:8>(v2059)
  t319 = extract<63:56>(v2049)
  t320 = extract<55:48>(v2049)
  t321 = extract<47:40>(v2049)
  t322 = extract<39:32>(v2049)
  t323 = extract<31:24>(v2049)
  t324 = extract<23:16>(v2049)
  t325 = extract<15:8>(v2049)
  t326 = extract<63:56>(v3311)
  t327 = extract<55:48>(v3311)
  t328 = extract<47:40>(v3311)
  t329 = extract<39:32>(v3311)
  t330 = extract<31:24>(v3311)
  t331 = extract<23:16>(v3311)
  t332 = extract<15:8>(v3311)
  t333 = extract<63:56>(v3198)
  t334 = extract<55:48>(v3198)
  t335 = extract<47:40>(v3198)
  t336 = extract<39:32>(v3198)
  t337 = extract<31:24>(v3198)
  t338 = extract<23:16>(v3198)
  t339 = extract<15:8>(v3198)
  t340 = extract<63:56>(v3247)
  t341 = extract<55:48>(v3247)
  t342 = extract<47:40>(v3247)
  t343 = extract<39:32>(v3247)
  t344 = extract<31:24>(v3247)
  t345 = extract<23:16>(v3247)
  t346 = extract<15:8>(v3247)
  t347 = extract<63:56>(v3451)
  t348 = extract<55:48>(v3451)
  t349 = extract<47:40>(v3451)
  t350 = extract<39:32>(v3451)
  t351 = extract<31:24>(v3451)
  t352 = extract<23:16>(v3451)
  t353 = extract<15:8>(v3451)
  t354 = extract<63:56>(v3496)
  t355 = extract<55:48>(v3496)
  t356 = extract<47:40>(v3496)
  t357 = extract<39:32>(v3496)
  t358 = extract<31:24>(v3496)
  t359 = extract<23:16>(v3496)
  t360 = extract<15:8>(v3496)
  t361 = extract<63:56>(v4037)
  t362 = extract<55:48>(v4037)
  t363 = extract<47:40>(v4037)
  t364 = extract<39:32>(v4037)
  t365 = extract<31:24>(v4037)
  t366 = extract<23:16>(v4037)
  t367 = extract<15:8>(v4037)
  t368 = extract<31:0>(v4055)
  t369 = ((v4042 == 1) ? 0x1 : 0x0)
  t370 = extract<63:56>(v4134)
  t371 = extract<55:48>(v4134)
  t372 = extract<47:40>(v4134)
  t373 = extract<39:32>(v4134)
  t374 = extract<31:24>(v4134)
  t375 = extract<23:16>(v4134)
  t376 = extract<15:8>(v4134)
  t377 = extract<31:0>(v4152)
  t378 = ((v4139 == 1) ? 0x1 : 0x0)
  t379 = extract<63:56>(v4224)
  t380 = extract<55:48>(v4224)
  t381 = extract<47:40>(v4224)
  t382 = extract<39:32>(v4224)
  t383 = extract<31:24>(v4224)
  t384 = extract<23:16>(v4224)
  t385 = extract<15:8>(v4224)
  t386 = ((v4229 == 1) ? 0x1 : 0x0)
  t387 = extract<31:0>(v4244)
  t388 = (((v4139 == 1) ? 0x1 : 0x0) & ((v4042 == 1) ? 0x1 : 0x0))
  t389 = zext<?>(v4312)
  t390 = (v4407 - v4414)
  t391 = ((v4429 == 1) ? 0x1 : 0x0)
  t392 = extract<31:0>(v4431)
  t393 = extract<63:56>(v4274)
  t394 = extract<55:48>(v4274)
  t395 = extract<47:40>(v4274)
  t396 = extract<39:32>(v4274)
  t397 = extract<31:24>(v4274)
  t398 = extract<23:16>(v4274)
  t399 = extract<15:8>(v4274)
  t400 = (v4502 - v4509)
  t401 = ((v4524 == 1) ? 0x1 : 0x0)
  t402 = extract<31:0>(v4526)
  t403 = (v4584 - v4591)
  t404 = ((v4599 == 1) ? 0x1 : 0x0)
  t405 = extract<31:0>(v4603)
  t406 = (((v4524 == 1) ? 0x1 : 0x0) & ((v4429 == 1) ? 0x1 : 0x0))
  t407 = zext<?>(v4631)
  t408 = extract<63:56>(v4799)
  t409 = extract<55:48>(v4799)
  t410 = extract<47:40>(v4799)
  t411 = extract<39:32>(v4799)
  t412 = extract<31:24>(v4799)
  t413 = extract<23:16>(v4799)
  t414 = extract<15:8>(v4799)
  t415 = extract<63:56>(v4827)
  t416 = extract<55:48>(v4827)
  t417 = extract<47:40>(v4827)
  t418 = extract<39:32>(v4827)
  t419 = extract<31:24>(v4827)
  t420 = extract<23:16>(v4827)
  t421 = extract<15:8>(v4827)
  t422 = extract<63:56>(v4866)
  t423 = extract<55:48>(v4866)
  t424 = extract<47:40>(v4866)
  t425 = extract<39:32>(v4866)
  t426 = extract<31:24>(v4866)
  t427 = extract<23:16>(v4866)
  t428 = extract<15:8>(v4866)
  t429 = extract<63:56>(v4879)
  t430 = extract<55:48>(v4879)
  t431 = extract<47:40>(v4879)
  t432 = extract<39:32>(v4879)
  t433 = extract<31:24>(v4879)
  t434 = extract<23:16>(v4879)
  t435 = extract<15:8>(v4879)
  t436 = extract<63:56>(v4892)
  t437 = extract<55:48>(v4892)
  t438 = extract<47:40>(v4892)
  t439 = extract<39:32>(v4892)
  t440 = extract<31:24>(v4892)
  t441 = extract<23:16>(v4892)
  t442 = extract<15:8>(v4892)
  t443 = extract<63:56>(v4905)
  t444 = extract<55:48>(v4905)
  t445 = extract<47:40>(v4905)
  t446 = extract<39:32>(v4905)
  t447 = extract<31:24>(v4905)
  t448 = extract<23:16>(v4905)
  t449 = extract<15:8>(v4905)
  t450 = extract<63:56>(v5556)
  t451 = extract<55:48>(v5556)
  t452 = extract<47:40>(v5556)
  t453 = extract<39:32>(v5556)
  t454 = extract<31:24>(v5556)
  t455 = extract<23:16>(v5556)
  t456 = extract<15:8>(v5556)
  t457 = (extract<31:0>(v5602) & extract<31:0>(v5600))
  t458 = extract<63:56>(v5605)
  t459 = extract<55:48>(v5605)
  t460 = extract<47:40>(v5605)
  t461 = extract<39:32>(v5605)
  t462 = extract<31:24>(v5604)
  t463 = extract<23:16>(v5604)
  t464 = extract<15:8>(v5604)
  t465 = extract<63:56>(v5803)
  t466 = extract<55:48>(v5803)
  t467 = extract<47:40>(v5803)
  t468 = extract<39:32>(v5803)
  t469 = extract<31:24>(v5803)
  t470 = extract<23:16>(v5803)
  t471 = extract<15:8>(v5803)
  t472 = extract<63:56>(v5936)
  t473 = extract<55:48>(v5936)
  t474 = extract<47:40>(v5936)
  t475 = extract<39:32>(v5936)
  t476 = extract<31:24>(v5936)
  t477 = extract<23:16>(v5936)
  t478 = extract<15:8>(v5936)
  t479 = extract<63:56>(v6062)
  t480 = extract<55:48>(v6062)
  t481 = extract<47:40>(v6062)
  t482 = extract<39:32>(v6062)
  t483 = extract<31:24>(v6062)
  t484 = extract<23:16>(v6062)
  t485 = extract<15:8>(v6062)
  t486 = extract<63:56>(v6208)
  t487 = extract<55:48>(v6208)
  t488 = extract<47:40>(v6208)
  t489 = extract<39:32>(v6208)
  t490 = extract<31:24>(v6208)
  t491 = extract<23:16>(v6208)
  t492 = extract<15:8>(v6208)
  t493 = extract<63:56>(v5841)
  t494 = extract<55:48>(v5841)
  t495 = extract<47:40>(v5841)
  t496 = extract<39:32>(v5841)
  t497 = extract<31:24>(v5841)
  t498 = extract<23:16>(v5841)
  t499 = extract<15:8>(v5841)
  t500 = ((((v6274 == 0) ? 0x1 : 0x0) | 0x1) & 0xd7)
  t501 = zext<?>(v6339)
  t502 = extract<63:56>(v6354)
  t503 = extract<55:48>(v6354)
  t504 = extract<47:40>(v6354)
  t505 = extract<39:32>(v6354)
  t506 = extract<31:24>(v6354)
  t507 = extract<23:16>(v6354)
  t508 = extract<15:8>(v6354)
  t509 = extract<63:56>(v6375)
  t510 = extract<55:48>(v6375)
  t511 = extract<47:40>(v6375)
  t512 = extract<39:32>(v6375)
  t513 = extract<31:24>(v6375)
  t514 = extract<23:16>(v6375)
  t515 = extract<15:8>(v6375)
  t516 = extract<63:56>(v6431)
  t517 = extract<55:48>(v6431)
  t518 = extract<47:40>(v6431)
  t519 = extract<39:32>(v6431)
  t520 = extract<31:24>(v6431)
  t521 = extract<23:16>(v6431)
  t522 = extract<15:8>(v6431)
  t523 = extract<63:56>(v6466)
  t524 = extract<55:48>(v6466)
  t525 = extract<47:40>(v6466)
  t526 = extract<39:32>(v6466)
  t527 = extract<31:24>(v6466)
  t528 = extract<23:16>(v6466)
  t529 = extract<15:8>(v6466)
  t530 = extract<63:56>(v6602)
  t531 = extract<55:48>(v6602)
  t532 = extract<47:40>(v6602)
  t533 = extract<39:32>(v6602)
  t534 = extract<31:24>(v6602)
  t535 = extract<23:16>(v6602)
  t536 = extract<15:8>(v6602)
  t537 = extract<63:56>(v6664)
  t538 = extract<55:48>(v6664)
  t539 = extract<47:40>(v6664)
  t540 = extract<39:32>(v6664)
  t541 = extract<31:24>(v6664)
  t542 = extract<23:16>(v6664)
  t543 = extract<15:8>(v6664)
  t544 = extract<63:56>(v6785)
  t545 = extract<55:48>(v6785)
  t546 = extract<47:40>(v6785)
  t547 = extract<39:32>(v6785)
  t548 = extract<31:24>(v6785)
  t549 = extract<23:16>(v6785)
  t550 = extract<15:8>(v6785)
  t551 = extract<63:56>(v6905)
  t552 = extract<55:48>(v6905)
  t553 = extract<47:40>(v6905)
  t554 = extract<39:32>(v6905)
  t555 = extract<31:24>(v6905)
  t556 = extract<23:16>(v6905)
  t557 = extract<15:8>(v6905)
  t558 = (v6953 & extract<31:0>(v4244))
  t559 = extract<31:0>(v7025)
  t560 = (v7098 - 0x403d91b7)
  t561 = (extract<31:0>(v7173) - 0x1)
  t562 = (v7217 & extract<31:0>(v4603))
  t563 = extract<31:0>(v7369)
  t564 = (v7391 - 0x42fc60f7)
  t565 = (extract<31:0>(v7457) - 0x403d91b7)
  t566 = (0xc547d171 - extract<31:0>(v7532))
  t567 = (v7534 + 0x36de60d2)
  t568 = extract<31:0>(v7532)
  t569 = (0x7b7a42ab - v7558)
  t570 = (0xdd63ab44 - v7558)
  t571 = (0x496d798e - v7558)
  t572 = (v7589 + 0x3bdc1176)
  t573 = extract<31:24>(v7532)
  t574 = extract<23:16>(v7532)
  t575 = extract<15:8>(v7532)
  t576 = (0x4c4d0d8e - extract<31:0>(v7687))
  t577 = extract<31:0>(v7687)
  t578 = (0x9ee3c2e6 - v7707)
  t579 = (0x5772fa16 - v7707)
  t580 = (0xa76dec09 - v7707)
  t581 = extract<31:24>(v7687)
  t582 = extract<23:16>(v7687)
  t583 = extract<15:8>(v7687)
  t584 = extract<7:0>(v7687)
  t585 = extract<7:0>(v8115)
  t586 = (0x2 * extract<7:0>(v8115))
  t587 = (0x3 * extract<7:0>(v8115))
  t588 = (0x4 * extract<7:0>(v8115))
  t589 = (0x5 * extract<7:0>(v8115))
  t590 = (0x6 * extract<7:0>(v8115))
  t591 = (0x7 * extract<7:0>(v8115))
  t592 = (0x8 * extract<7:0>(v8115))
  t593 = (0x9 * extract<7:0>(v8115))
  t594 = (0xa * extract<7:0>(v8115))
  t595 = (0xb * extract<7:0>(v8115))
  t596 = (0xc * extract<7:0>(v8115))
  t597 = (0xd * extract<7:0>(v8115))
  t598 = (0xe * extract<7:0>(v8115))
  t599 = (0xf * extract<7:0>(v8115))
  t600 = (0x10 * extract<7:0>(v8115))
  t601 = (0x11 * extract<7:0>(v8115))
  t602 = (0x12 * extract<7:0>(v8115))
  t603 = (0x13 * extract<7:0>(v8115))
  t604 = (0x14 * extract<7:0>(v8115))
  t605 = (0x15 * extract<7:0>(v8115))
  t606 = (0x16 * extract<7:0>(v8115))
  t607 = (0x17 * extract<7:0>(v8115))
  t608 = (0x18 * extract<7:0>(v8115))
  t609 = (0x19 * extract<7:0>(v8115))
  t610 = (0x1a * extract<7:0>(v8115))
  t611 = (0x1b * extract<7:0>(v8115))
  t612 = (0x1c * extract<7:0>(v8115))
  t613 = (0x1d * extract<7:0>(v8115))
  t614 = (0x1e * extract<7:0>(v8115))
  t615 = (0x1f * extract<7:0>(v8115))
  t616 = (0x20 * extract<7:0>(v8115))
  t617 = (0x21 * extract<7:0>(v8115))
  t618 = (0x22 * extract<7:0>(v8115))
  t619 = (0x23 * extract<7:0>(v8115))
  t620 = (0x24 * extract<7:0>(v8115))
  t621 = (0x25 * extract<7:0>(v8115))
  t622 = (0x26 * extract<7:0>(v8115))
  t623 = (0x27 * extract<7:0>(v8115))
  t624 = (0x28 * extract<7:0>(v8115))
  t625 = (0x29 * extract<7:0>(v8115))
  t626 = (0x2a * extract<7:0>(v8115))
  t627 = (0x2b * extract<7:0>(v8115))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141509204: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1427832b0: mov rbp, rsp
    rbp = v2770;

    // 0x1427832ba: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1427832c2: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1427832ca: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14278336b: mov rdx, r15
    rdx = v2962;

    // 0x142783382: sub rcx, rdi
    rcx = v2996;

    // 0x142783388: add r11, rdi
    r11 = v3012;

    // 0x142783398: imul rcx, rax
    rcx = v3004;

    // 0x1427833e9: mov r13, rdi
    r13 = v3194;

    // 0x1427833ec: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1427833fe: mov r8, rax
    r8 = v3198;

    // 0x142783401: xor r8, rdi
    r8 = t1;

    // 0x142783404: imul r8, rdi
    r8 = t2;

    // 0x142783408: mov rcx, r8
    rcx = v3211;

    // 0x14278340b: shr rcx, 0x3c
    rcx = t3;

    // 0x14278340f: mov rdx, r8
    rdx = v3211;

    // 0x142783412: shr rdx, 0x20
    rdx = t4;

    // 0x142783416: shr rdx, cl
    rdx = t5;

    // 0x142783419: xor rdx, r8
    rdx = t6;

    // 0x14278341c: imul rdx, rdi
    rdx = t7;

    // 0x14278342a: mov r8, rax
    r8 = v3198;

    // 0x14278342d: xor r8, rdi
    r8 = t8;

    // 0x142783430: imul r8, rdi
    r8 = t9;

    // 0x142783434: mov rcx, r8
    rcx = v3262;

    // 0x142783437: shr rcx, 0x3c
    rcx = t10;

    // 0x14278343b: mov r9, r8
    r9 = v3262;

    // 0x14278343e: shr r9, 0x20
    r9 = t11;

    // 0x142783442: shr r9, cl
    r9 = t12;

    // 0x142783445: xor r9, r8
    r9 = t13;

    // 0x142783448: imul r9, rdi
    r9 = t14;

    // 0x14278344c: xor r9, rdx
    r9 = t15;

    // 0x142783459: xor rcx, r9
    rcx = t16;

    // 0x14278346a: mov r9, rax
    r9 = v3198;

    // 0x142783471: xor r9, r8
    r9 = t17;

    // 0x142783474: imul r9, r8
    r9 = t18;

    // 0x142783478: mov rcx, r9
    rcx = v3351;

    // 0x14278347b: shr rcx, 0x3c
    rcx = t19;

    // 0x14278347f: mov rdi, r9
    rdi = v3351;

    // 0x142783482: shr rdi, 0x20
    rdi = t20;

    // 0x142783486: shr rdi, cl
    rdi = t21;

    // 0x142783489: xor rdi, r9
    rdi = t22;

    // 0x14278348c: imul rdi, r8
    rdi = t23;

    // 0x142783490: xor rdi, rdx
    rdi = t24;

    // 0x1427834a4: mov r9, rax
    r9 = v3198;

    // 0x1427834a7: xor r9, r8
    r9 = t25;

    // 0x1427834aa: imul r9, r8
    r9 = t26;

    // 0x1427834ae: mov rcx, r9
    rcx = v3420;

    // 0x1427834b1: shr rcx, 0x3c
    rcx = t27;

    // 0x1427834b5: mov r10, r9
    r10 = v3420;

    // 0x1427834b8: shr r10, 0x20
    r10 = t28;

    // 0x1427834bc: shr r10, cl
    r10 = t29;

    // 0x1427834c9: xor rax, rdi
    rax = t30;

    // 0x1427834d0: xor r10, r9
    r10 = t31;

    // 0x1427834d3: imul r10, r8
    r10 = t32;

    // 0x1427834d7: xor r10, rdx
    r10 = t33;

    // 0x1427834e6: xor rcx, r10
    rcx = t34;

    // 0x1427834ed: sete al
    rax = t35;

    // 0x1427834fe: mov r10, rsi
    r10 = v2794;

    // 0x142783501: xor r10, r8
    r10 = v3527;

    // 0x142783508: mov rcx, r10
    rcx = v3538;

    // 0x14278350f: mov r9, r10
    r9 = v3538;

    // 0x142783523: mov r14, rsi
    r14 = v2794;

    // 0x142783526: xor r14, r11
    r14 = v3567;

    // 0x14278352d: mov rcx, r14
    rcx = v3578;

    // 0x142783534: mov rdx, r14
    rdx = v3578;

    // 0x14278354c: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2796;

    // 0x142783588: mov r10, rsi
    r10 = v2794;

    // 0x14278358b: xor r10, r9
    r10 = v3688;

    // 0x142783592: mov rcx, r10
    rcx = v3710;

    // 0x142783599: mov r11, r10
    r11 = v3710;

    // 0x1427835d5: mov r11, rsi
    r11 = v2794;

    // 0x1427835d8: xor r11, r10
    r11 = v3794;

    // 0x1427835df: mov rcx, r11
    rcx = v3805;

    // 0x1427835e6: mov r14, r11
    r14 = v3805;

    // 0x142783612: mov r14, qword ptr [r12 + 0x30]
    r14 = v2050;

    // 0x142783621: mov r10, r14
    r10 = v3873;

    // 0x142783624: xor r10, r9
    r10 = t36;

    // 0x142783627: imul r10, r9
    r10 = t37;

    // 0x14278362b: mov rcx, r10
    rcx = v3886;

    // 0x14278362e: shr rcx, 0x3c
    rcx = t38;

    // 0x142783639: mov r12, r10
    r12 = v3886;

    // 0x14278363c: shr r12, 0x20
    r12 = t39;

    // 0x142783640: shr r12, cl
    r12 = t40;

    // 0x14278364a: xor r12, r10
    r12 = t41;

    // 0x14278364d: imul r12, r9
    r12 = t42;

    // 0x14278365b: mov r9, r14
    r9 = v3873;

    // 0x14278365e: xor r9, r8
    r9 = t43;

    // 0x142783661: imul r9, r8
    r9 = t44;

    // 0x142783665: mov rcx, r9
    rcx = v3966;

    // 0x142783668: shr rcx, 0x3c
    rcx = t45;

    // 0x14278366c: mov r10, r9
    r10 = v3966;

    // 0x14278366f: shr r10, 0x20
    r10 = t46;

    // 0x142783673: shr r10, cl
    r10 = t47;

    // 0x142783676: xor r10, r9
    r10 = t48;

    // 0x142783679: imul r10, r8
    r10 = t49;

    // 0x14278367d: mov rax, qword ptr [rbp - 0x20]
    rax = v2922;

    // 0x142783689: xor r10, r12
    r10 = t50;

    // 0x142783698: xor rdx, r10
    rdx = t51;

    // 0x1427836a2: sete cl
    rcx = t52;

    // 0x1427836a5: mov edx, ecx
    rdx = t53;

    // 0x1427836b7: mov r10, r14
    r10 = v3873;

    // 0x1427836ba: xor r10, r9
    r10 = t54;

    // 0x1427836bd: imul r10, r9
    r10 = t55;

    // 0x1427836c1: mov rcx, r10
    rcx = v4078;

    // 0x1427836c4: shr rcx, 0x3c
    rcx = t56;

    // 0x1427836c8: mov r11, r10
    r11 = v4078;

    // 0x1427836cb: shr r11, 0x20
    r11 = t57;

    // 0x1427836cf: shr r11, cl
    r11 = t58;

    // 0x1427836d2: xor r11, r10
    r11 = t59;

    // 0x1427836d5: imul r11, r9
    r11 = t60;

    // 0x1427836d9: xor r11, r12
    r11 = t61;

    // 0x1427836e8: xor rsi, r11
    rsi = t62;

    // 0x1427836f2: sete cl
    rcx = t63;

    // 0x1427836f5: mov esi, ecx
    rsi = t64;

    // 0x142783707: mov r10, r14
    r10 = v3873;

    // 0x14278370a: xor r10, r9
    r10 = t65;

    // 0x14278370d: imul r10, r9
    r10 = t66;

    // 0x142783711: mov rcx, r10
    rcx = v4175;

    // 0x142783714: shr rcx, 0x3c
    rcx = t67;

    // 0x142783718: mov r11, r10
    r11 = v4175;

    // 0x14278371b: shr r11, 0x20
    r11 = t68;

    // 0x14278371f: shr r11, cl
    r11 = t69;

    // 0x142783722: xor r11, r10
    r11 = t70;

    // 0x142783725: imul r11, r9
    r11 = t71;

    // 0x142783729: xor r11, r12
    r11 = t72;

    // 0x142783736: xor rcx, r11
    rcx = t73;

    // 0x142783745: sete cl
    rcx = t74;

    // 0x14278374e: mov r9d, esi
    r9 = t64;

    // 0x142783751: and r9b, dl
    r9 = t75;

    // 0x142783754: mov r8d, ecx
    r8 = t76;

    // 0x142783764: mov rax, r14
    rax = v3873;

    // 0x142783767: xor r14, r10
    r14 = t77;

    // 0x14278376a: imul r14, r10
    r14 = t78;

    // 0x14278376e: mov rcx, r14
    rcx = v4283;

    // 0x142783771: shr rcx, 0x3c
    rcx = t79;

    // 0x142783775: mov r11, r14
    r11 = v4283;

    // 0x142783778: shr r11, 0x20
    r11 = t80;

    // 0x14278377c: shr r11, cl
    r11 = t81;

    // 0x14278377f: movzx ecx, r9b
    rcx = t82;

    // 0x14278378a: xor r11, r14
    r11 = t83;

    // 0x14278378d: imul r11, r10
    r11 = t84;

    // 0x14278379b: mov r10, rax
    r10 = v4274;

    // 0x14278379e: xor r10, r9
    r10 = t85;

    // 0x1427837a1: imul r10, r9
    r10 = t86;

    // 0x1427837a5: mov rcx, r10
    rcx = v4356;

    // 0x1427837a8: shr rcx, 0x3c
    rcx = t87;

    // 0x1427837ac: mov r14, r10
    r14 = v4356;

    // 0x1427837af: shr r14, 0x20
    r14 = t88;

    // 0x1427837b3: shr r14, cl
    r14 = t89;

    // 0x1427837b6: xor r14, r10
    r14 = t90;

    // 0x1427837b9: imul r14, r9
    r14 = t91;

    // 0x1427837c0: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2892;

    // 0x1427837ca: xor r14, r11
    r14 = t92;

    // 0x1427837dc: sete dil
    rdi = t93;

    // 0x1427837f0: mov r14, rax
    r14 = v4274;

    // 0x1427837fa: xor r14, r10
    r14 = t94;

    // 0x1427837fd: imul r14, r10
    r14 = t95;

    // 0x142783801: mov rcx, r14
    rcx = v4462;

    // 0x142783804: shr rcx, 0x3c
    rcx = t96;

    // 0x142783808: mov r13, r14
    r13 = v4462;

    // 0x14278380b: shr r13, 0x20
    r13 = t97;

    // 0x14278380f: shr r13, cl
    r13 = t98;

    // 0x142783812: xor r13, r14
    r13 = t99;

    // 0x142783815: imul r13, r10
    r13 = t100;

    // 0x142783819: xor r13, r11
    r13 = t101;

    // 0x14278382c: sete r10b
    r10 = t102;

    // 0x142783841: xor rax, rdx
    rax = t103;

    // 0x142783844: imul rax, rdx
    rax = t104;

    // 0x142783848: mov rcx, rax
    rcx = v4544;

    // 0x14278384b: shr rcx, 0x3c
    rcx = t105;

    // 0x14278384f: mov r13, rax
    r13 = v4544;

    // 0x142783852: shr r13, 0x20
    r13 = t106;

    // 0x142783856: shr r13, cl
    r13 = t107;

    // 0x142783859: xor r13, rax
    r13 = t108;

    // 0x14278385c: imul r13, rdx
    r13 = t109;

    // 0x142783860: xor r13, r11
    r13 = t110;

    // 0x142783875: sete al
    rax = t111;

    // 0x14278387e: mov ecx, r10d
    rcx = t112;

    // 0x142783881: and cl, dil
    rcx = t113;

    // 0x142783886: mov r14, rsi
    r14 = v4398;

    // 0x142783889: movzx ecx, cl
    rcx = t114;

    // 0x14278388e: mov rdi, rax
    rdi = v4635;

    // 0x1427838a5: or rax, rcx
    rax = v4668;

    // 0x1427838a8: or rax, qword ptr [rbp - 0x70]
    rax = v3644;

    // 0x1427838b3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3496;

    // 0x1427838b7: or rdx, qword ptr [rbp - 0x30]
    rdx = t115;

    // 0x1427838bd: or rdx, qword ptr [rbp - 0x58]
    rdx = t116;

    // 0x1427838c1: setne cl
    rcx = t117;

    // 0x1427838cb: or rcx, rax
    rcx = v4729;

    // 0x1427838ce: or rdi, r8
    rdi = v4316;

    // 0x1427838d1: or rdi, rcx
    rdi = v4742;

    // 0x1427838d4: or rdi, qword ptr [rbp - 0x18]
    rdi = v4756;

    // 0x1427838e9: imul rcx, rdi
    rcx = t118;

    // 0x1427838f7: add rsi, rcx
    rsi = t119;

    // 0x1427838fa: mov rax, qword ptr [rbp - 0xb0]
    rax = v2673;

    // 0x142783901: imul rsi, qword ptr [rax + 0x50]
    rsi = t120;

    // 0x14278390d: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x142783914: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x14278392a: mov r10, qword ptr [rax + 0xa8]
    r10 = v2315;

    // 0x142783938: mov rdx, qword ptr [rax + 0xf8]
    rdx = v2053;

    // 0x142783946: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x142783954: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x142783962: mov rdi, qword ptr [rax + 0x170]
    rdi = v2049;

    // 0x142783977: mov rax, qword ptr [rbp - 0x118]
    rax = v3054;

    // 0x14278398b: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2796;

    // 0x1427839a2: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2840;

    // 0x1427839bb: sub rcx, rsi
    rcx = v4964;

    // 0x1427839c5: add rax, rsi
    rax = v4980;

    // 0x1427839c8: mov r8, qword ptr [rbp - 0x80]
    r8 = v3037;

    // 0x1427839cc: imul rcx, r8
    rcx = v4972;

    // 0x1427839fb: mov r9, r15
    r9 = v2962;

    // 0x1427839fe: sub r9, rdi
    r9 = t121;

    // 0x142783a01: imul r9, r8
    r9 = v5044;

    // 0x142783a3f: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3196;

    // 0x142783a47: sub rdx, rax
    rdx = t122;

    // 0x142783a4a: sub rdx, rdi
    rdx = v5116;

    // 0x142783a4d: add rdx, rsi
    rdx = t123;

    // 0x142783a50: sub r15, rdi
    r15 = v5102;

    // 0x142783a53: add rdi, rax
    rdi = v5084;

    // 0x142783a56: mov r10, qword ptr [rbp - 0x20]
    r10 = v2922;

    // 0x142783a5e: sub r15, rdx
    r15 = v5140;

    // 0x142783a61: add rdi, rdx
    rdi = v5148;

    // 0x142783a68: add rdi, r15
    rdi = v5170;

    // 0x142783a6b: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2794;

    // 0x142783a72: mov rsi, rcx
    rsi = v5190;

    // 0x142783a83: mov rax, rsi
    rax = v5194;

    // 0x142783a89: mov r8, rax
    r8 = v5205;

    // 0x142783a9e: mov rdx, rcx
    rdx = v5190;

    // 0x142783aa9: mov r14, rdx
    r14 = v5226;

    // 0x142783abb: add rax, r8
    rax = v5210;

    // 0x142783aca: lea rsi, [rax + rcx]
    rsi = v5283;

    // 0x142783ad1: add rcx, rcx
    rcx = v5287;

    // 0x142783ad4: mov r8, rsi
    r8 = v5285;

    // 0x142783ad7: sub rsi, rcx
    rsi = v5285;

    // 0x142783add: mov rbx, rax
    rbx = v5267;

    // 0x142783af0: mov rdx, rax
    rdx = v5267;

    // 0x142783b16: mov rax, qword ptr [rbp - 0x50]
    rax = v4905;

    // 0x142783b30: mov r15, r13
    r15 = v5067;

    // 0x142783b36: mov rax, r15
    rax = v5470;

    // 0x142783b3d: add rax, rbx
    rax = v5461;

    // 0x142783b58: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3198;

    // 0x142783b5c: xor rdx, rax
    rdx = t124;

    // 0x142783b5f: imul rdx, rax
    rdx = t125;

    // 0x142783b63: mov rcx, rdx
    rcx = v5516;

    // 0x142783b66: shr rcx, 0x3c
    rcx = t126;

    // 0x142783b6a: mov rsi, rdx
    rsi = v5516;

    // 0x142783b6d: shr rsi, 0x20
    rsi = t127;

    // 0x142783b71: shr rsi, cl
    rsi = t128;

    // 0x142783b74: xor rsi, rdx
    rsi = t129;

    // 0x142783b77: imul rsi, rax
    rsi = t130;

    // 0x142783b7b: xor rsi, qword ptr [rbp - 0xa0]
    rsi = t131;

    // 0x142783b93: add rax, rsi
    rax = t132;

    // 0x142783b98: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3451;

    // 0x142783b9c: or rdx, qword ptr [rbp - 0x30]
    rdx = t133;

    // 0x142783ba0: sete cl
    rcx = t134;

    // 0x142783ba3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3514;

    // 0x142783ba7: and esi, ecx
    rsi = t135;

    // 0x142783bb7: mov r9, r14
    r9 = v5250;

    // 0x142783bba: xor r9, rdx
    r9 = v5623;

    // 0x142783bc1: mov rcx, r9
    rcx = v5634;

    // 0x142783bc8: mov rdi, r9
    rdi = v5634;

    // 0x142783be0: mov rcx, rdi
    rcx = v5674;

    // 0x142783bea: imul rax, rsi
    rax = t136;

    // 0x142783bf8: sub rdx, rax
    rdx = t137;

    // 0x142783c00: add rdx, rax
    rdx = v5694;

    // 0x142783c03: sub rcx, rdx
    rcx = t138;

    // 0x142783c10: add rsi, rcx
    rsi = t139;

    // 0x142783c1d: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4274;

    // 0x142783c24: mov rax, r8
    rax = v5740;

    // 0x142783c27: xor rax, r9
    rax = t140;

    // 0x142783c2a: imul rax, r9
    rax = t141;

    // 0x142783c2e: mov rcx, rax
    rcx = v5751;

    // 0x142783c31: shr rcx, 0x3c
    rcx = t142;

    // 0x142783c35: mov rdi, rax
    rdi = v5751;

    // 0x142783c38: shr rdi, 0x20
    rdi = t143;

    // 0x142783c3c: shr rdi, cl
    rdi = t144;

    // 0x142783c44: add rsi, rdx
    rsi = v5712;

    // 0x142783c47: xor rdi, rax
    rdi = t145;

    // 0x142783c4a: imul rdi, r9
    rdi = t146;

    // 0x142783c4e: xor rdi, r12
    rdi = t147;

    // 0x142783c51: mov r12, rdi
    r12 = v5803;

    // 0x142783c65: imul rax, qword ptr [rbp - 0xf8]
    rax = t148;

    // 0x142783c77: add rdx, rax
    rdx = t149;

    // 0x142783c7a: mov rax, r8
    rax = v5740;

    // 0x142783c7d: imul rdx, r8
    rdx = t150;

    // 0x142783c8b: sub r9, rsi
    r9 = t151;

    // 0x142783c8e: mov r14, qword ptr [rbp - 0x68]
    r14 = v4655;

    // 0x142783c96: sub r12, rsi
    r12 = t152;

    // 0x142783c99: sub r12, r9
    r12 = v5861;

    // 0x142783ca6: xor rax, rdi
    rax = t153;

    // 0x142783ca9: imul rax, rdi
    rax = t154;

    // 0x142783cad: mov rcx, rax
    rcx = v5886;

    // 0x142783cb0: shr rcx, 0x3c
    rcx = t155;

    // 0x142783cb4: mov r8, rax
    r8 = v5886;

    // 0x142783cb7: shr r8, 0x20
    r8 = t156;

    // 0x142783cbb: shr r8, cl
    r8 = t157;

    // 0x142783cc8: add rcx, r12
    rcx = t158;

    // 0x142783ccb: xor r8, rax
    r8 = t159;

    // 0x142783cce: imul r8, rdi
    r8 = t160;

    // 0x142783cd2: xor r8, r11
    r8 = t161;

    // 0x142783cdc: mov r11, qword ptr [rbp - 0x40]
    r11 = v4316;

    // 0x142783ce8: add rax, rsi
    rax = v5784;

    // 0x142783ceb: mov rdi, r8
    rdi = v5936;

    // 0x142783cee: sub rdi, rsi
    rdi = t162;

    // 0x142783cf1: sub rdi, r9
    rdi = v5972;

    // 0x142783cf4: sub rdi, rcx
    rdi = v5980;

    // 0x142783d01: sub rcx, rax
    rcx = t163;

    // 0x142783d04: mov r9, qword ptr [rbp - 0x28]
    r9 = v4668;

    // 0x142783d0c: sub rdi, rcx
    rdi = v5988;

    // 0x142783d19: add rsi, rdi
    rsi = t164;

    // 0x142783d1c: add rax, qword ptr [rbp - 0x10]
    rax = t165;

    // 0x142783d20: add rax, rcx
    rax = v6030;

    // 0x142783d2d: add r8, rax
    r8 = t166;

    // 0x142783d30: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4635;

    // 0x142783d38: add r8, rsi
    r8 = v6048;

    // 0x142783d3f: mov rax, qword ptr [rbp - 0x100]
    rax = v4827;

    // 0x142783d46: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4866;

    // 0x142783d4d: sub rax, rsi
    rax = t167;

    // 0x142783d50: mov r10, qword ptr [rbp - 0x18]
    r10 = v3926;

    // 0x142783d54: mov r12, qword ptr [rbp - 0x70]
    r12 = v3644;

    // 0x142783d58: or r10, r12
    r10 = v6095;

    // 0x142783d5b: mov rcx, r10
    rcx = v6097;

    // 0x142783d62: sub r13, rsi
    r13 = t168;

    // 0x142783d65: add rsi, rcx
    rsi = v6083;

    // 0x142783d68: sub r13, rcx
    r13 = v6110;

    // 0x142783d6b: sub rax, rcx
    rax = v6085;

    // 0x142783d6e: mov rcx, r14
    rcx = v5855;

    // 0x142783d71: or rcx, r11
    rcx = v5954;

    // 0x142783d7c: add rsi, r13
    rsi = v6118;

    // 0x142783d7f: sub rax, r13
    rax = v6134;

    // 0x142783d82: mov rcx, r9
    rcx = v6006;

    // 0x142783d85: or rcx, rdi
    rcx = v6056;

    // 0x142783d8c: mov r14, rcx
    r14 = v6184;

    // 0x142783d93: add rax, rsi
    rax = v6166;

    // 0x142783da0: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2796;

    // 0x142783daa: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4840;

    // 0x142783dc1: mov rdi, qword ptr [rbp - 0x150]
    rdi = v4134;

    // 0x142783dc8: or rdi, qword ptr [rbp - 0x160]
    rdi = t169;

    // 0x142783ddc: or rdi, qword ptr [rbp - 0x148]
    rdi = t170;

    // 0x142783de3: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2673;

    // 0x142783df5: mov r8, rdi
    r8 = v6276;

    // 0x142783df8: setne dl
    rdx = t171;

    // 0x142783e08: or dl, r9b
    rdx = t172;

    // 0x142783e0b: and dl, sil
    rdx = t173;

    // 0x142783e0e: movzx r9d, dl
    r9 = t174;

    // 0x142783e12: or r9, r14
    r9 = v6341;

    // 0x142783e15: imul rcx, r9
    rcx = t175;

    // 0x142783e19: add rdi, rcx
    rdi = t176;

    // 0x142783e1c: mov r14, r8
    r14 = v6311;

    // 0x142783e23: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4799;

    // 0x142783e3b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3198;

    // 0x142783e3f: sub rsi, rcx
    rsi = t177;

    // 0x142783e4c: add rdx, rsi
    rdx = t178;

    // 0x142783e5c: imul rdx, r9
    rdx = t179;

    // 0x142783e60: add rsi, rdx
    rsi = t180;

    // 0x142783e74: imul rcx, r9
    rcx = t181;

    // 0x142783e82: add rdx, rcx
    rdx = t182;

    // 0x142783e85: imul rdx, qword ptr [rbp - 0x110]
    rdx = t183;

    // 0x142783e9e: mov rax, qword ptr [rbp - 0xd8]
    rax = v2794;

    // 0x142783ea8: add rcx, qword ptr [rbp - 0x80]
    rcx = v5353;

    // 0x142783ebd: imul rdx, qword ptr [rbp - 0x78]
    rdx = t184;

    // 0x142783ec5: lea rcx, [rdx + rbx]
    rcx = t185;

    // 0x142783ec9: sub rax, rdx
    rax = t186;

    // 0x142783ecc: sub r15, rdx
    r15 = t187;

    // 0x142783ecf: mov rdx, rax
    rdx = v6528;

    // 0x142783ed6: add rcx, r10
    rcx = v6526;

    // 0x142783ed9: sub r15, r10
    r15 = v6536;

    // 0x142783edc: sub rdx, r10
    rdx = v6544;

    // 0x142783edf: mov r11, qword ptr [rbp - 0x68]
    r11 = v6144;

    // 0x142783ee7: add rcx, r15
    rcx = v6550;

    // 0x142783eea: sub rdx, r15
    rdx = v6566;

    // 0x142783eed: mov r10, qword ptr [rbp - 0x28]
    r10 = v6184;

    // 0x142783ef5: add rdx, rcx
    rdx = v6580;

    // 0x142783f0c: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4879;

    // 0x142783f13: sub rdx, rax
    rdx = t188;

    // 0x142783f20: add rcx, rdx
    rcx = t189;

    // 0x142783f23: imul rcx, r9
    rcx = t190;

    // 0x142783f34: add rdx, rcx
    rdx = t191;

    // 0x142783f4c: mov r9, qword ptr [rbp - 0x138]
    r9 = v4892;

    // 0x142783f53: imul rdx, r9
    rdx = t192;

    // 0x142783f57: mov r8, qword ptr [rbp - 0x140]
    r8 = v4729;

    // 0x142783f5e: or r8, r12
    r8 = v6693;

    // 0x142783f61: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3926;

    // 0x142783f65: or r8, rdi
    r8 = v6695;

    // 0x142783f68: imul r8, r9
    r8 = t193;

    // 0x142783f76: mov rax, r8
    rax = v6711;

    // 0x142783f79: imul rax, rsi
    rax = t194;

    // 0x142783f7d: add rax, rdx
    rax = t195;

    // 0x142783f80: imul r8, rcx
    r8 = t196;

    // 0x142783f8e: imul rcx, r9
    rcx = t197;

    // 0x142783f92: imul r9, rsi
    r9 = t198;

    // 0x142783f96: add rcx, r8
    rcx = t199;

    // 0x142783f99: add r9, r8
    r9 = t200;

    // 0x142783fa0: add rax, rcx
    rax = v6723;

    // 0x142783fa3: sub r9, rcx
    r9 = v6753;

    // 0x142783faa: add r9, rax
    r9 = v6765;

    // 0x142783fc1: mov r11, r13
    r11 = v6218;

    // 0x142783fc4: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4905;

    // 0x142783fc8: sub rdx, rax
    rdx = t201;

    // 0x142783fd5: add rcx, rdx
    rcx = t202;

    // 0x142783fd8: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4688;

    // 0x142783fdf: or rsi, qword ptr [rbp - 0x48]
    rsi = v4635;

    // 0x142783fe3: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4316;

    // 0x142783fe7: or rdx, rdi
    rdx = v6702;

    // 0x142783fea: or rdx, rsi
    rdx = v6837;

    // 0x142783ffe: add rcx, rdx
    rcx = v6860;

    // 0x142784012: mov r10, qword ptr [rbp - 0x10]
    r10 = v4814;

    // 0x142784019: add rcx, qword ptr [rbp - 0x90]
    rcx = t203;

    // 0x14278403c: mov edx, dword ptr [rbp - 0xc0]
    rdx = t204;

    // 0x142784042: and edx, dword ptr [rbp - 0xbc]
    rdx = t205;

    // 0x142784052: mov rax, qword ptr [rbp - 0x20]
    rax = v2922;

    // 0x142784058: mov ecx, dword ptr [rbp - 0xc4]
    rcx = t206;

    // 0x142784064: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2792;

    // 0x14278407b: add r14, qword ptr [rbp - 0x98]
    r14 = t207;

    // 0x1427840a8: mov rbx, r9
    rbx = v7055;

    // 0x1427840b9: mov r9d, r14d
    r9 = t208;

    // 0x1427840bc: sub r9d, r8d
    r9 = t209;

    // 0x1427840dc: shr r14, 0x20
    r14 = t210;

    // 0x1427840e0: sub r14d, edx
    r14 = t211;

    // 0x1427840e3: sub r14d, ebx
    r14 = t211;

    // 0x1427840f2: mov edx, dword ptr [rbp - 0xcc]
    rdx = t212;

    // 0x1427840f8: and edx, dword ptr [rbp - 0xc8]
    rdx = t213;

    // 0x1427840fe: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3196;

    // 0x142784106: mov rax, qword ptr [rbp - 0xe0]
    rax = v2892;

    // 0x14278410f: mov r12d, dword ptr [rbp - 0xd0]
    r12 = t214;

    // 0x142784126: mov rsi, r11
    rsi = v6813;

    // 0x14278417e: add r13, qword ptr [rbp - 0xa0]
    r13 = t215;

    // 0x142784185: mov rax, r15
    rax = v7037;

    // 0x14278418f: mov r10d, r13d
    r10 = t216;

    // 0x142784192: sub r10d, r8d
    r10 = t217;

    // 0x142784195: sub r10d, r15d
    r10 = t217;

    // 0x1427841a0: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7079;

    // 0x1427841a6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7110;

    // 0x1427841b3: shr r13, 0x20
    r13 = t218;

    // 0x1427841b7: sub r13d, ecx
    r13 = t219;

    // 0x1427841ba: sub r13d, edx
    r13 = t219;

    // 0x1427841bd: sub r13d, eax
    r13 = t219;

    // 0x1427841d1: mov rax, rsi
    rax = v7267;

    // 0x1427841ee: mov rax, qword ptr [rbp - 0x30]
    rax = v6905;

    // 0x1427841f2: sub ecx, eax
    rcx = t220;

    // 0x1427841f4: add ecx, 0x36de60d2
    rcx = t221;

    // 0x1427841fd: mov rbx, rdi
    rbx = v7232;

    // 0x142784200: add ecx, eax
    rcx = t222;

    // 0x142784202: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6934;

    // 0x142784206: sub edi, ecx
    rdi = t223;

    // 0x142784212: sub edx, ecx
    rdx = t224;

    // 0x142784216: sub eax, ecx
    rax = t225;

    // 0x142784218: add ecx, edi
    rcx = t222;

    // 0x14278421a: sub edx, edi
    rdx = t224;

    // 0x14278421c: sub eax, edi
    rax = t225;

    // 0x14278421e: add edx, 0x3bdc1176
    rdx = t226;

    // 0x14278422a: add ecx, edx
    rcx = t222;

    // 0x14278422c: sub eax, edx
    rax = t225;

    // 0x142784232: add eax, ecx
    rax = t222;

    // 0x142784234: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2673;

    // 0x142784241: mov rax, qword ptr [rbp - 0x30]
    rax = v6905;

    // 0x142784245: shr rax, 0x20
    rax = t227;

    // 0x142784249: sub r9d, eax
    r9 = t228;

    // 0x142784250: add r9d, eax
    r9 = t229;

    // 0x142784253: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6934;

    // 0x14278425b: sub edx, r9d
    rdx = t230;

    // 0x142784262: sub r11d, r9d
    r11 = t231;

    // 0x142784265: sub r11d, edx
    r11 = t231;

    // 0x142784270: sub esi, r9d
    rsi = t232;

    // 0x142784273: lea eax, [r9 + rdx]
    rax = t229;

    // 0x142784277: sub esi, edx
    rsi = t232;

    // 0x142784279: add eax, r11d
    rax = t229;

    // 0x14278427c: sub esi, r11d
    rsi = t232;

    // 0x142784283: add esi, eax
    rsi = t229;

    // 0x142784285: mov r12, rcx
    r12 = v7676;

    // 0x14278429b: mov rax, qword ptr [rbp - 0x20]
    rax = v7079;

    // 0x14278429f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7110;

    // 0x1427842b3: mov rax, qword ptr [rbp - 0x50]
    rax = v7125;

    // 0x1427842b7: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7158;

    // 0x1427842d2: mov rax, qword ptr [rbp - 0x78]
    rax = v5605;

    // 0x1427842d6: imul rdx, rax
    rdx = t233;

    // 0x1427842e4: add rcx, rdx
    rcx = t234;

    // 0x1427842f6: imul rax, rsi
    rax = t235;

    // 0x1427842fa: sub rdx, rcx
    rdx = v7911;

    // 0x1427842fd: add rsi, rdx
    rsi = t236;

    // 0x142784305: sub rdx, rsi
    rdx = v7935;

    // 0x142784312: add rdi, rdx
    rdi = t237;

    // 0x14278431a: sub rdx, rdi
    rdx = v7955;

    // 0x142784327: add r8, rdx
    r8 = t238;

    // 0x14278432f: add rax, qword ptr [rbp - 0xb8]
    rax = t239;

    // 0x142784336: add rax, rcx
    rax = v7999;

    // 0x142784339: add rax, rsi
    rax = v8007;

    // 0x14278433c: add rax, rdi
    rax = v8015;

    // 0x14278433f: add rax, r8
    rax = v8023;

    // 0x14278434c: add rcx, rax
    rcx = t240;

    // 0x14278434f: add rcx, qword ptr [rbp - 0x58]
    rcx = t241;

    // 0x14278435a: pop rbp
    rbp = v2057;

    // 0x140459e3d: mov rsp, r12
    rsp = v7813;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6208;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5841;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6354;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6375;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6431;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6602;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6664;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6785;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6874;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140459e4d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t242;
    *(uint8_t*)0x7fff001fee4e = t243;
    *(uint8_t*)0x7fff001fee4d = t244;
    *(uint8_t*)0x7fff001fee4c = t245;
    *(uint8_t*)0x7fff001fee4b = t246;
    *(uint8_t*)0x7fff001fee4a = t247;
    *(uint8_t*)0x7fff001fee49 = t248;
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
    *(uint8_t*)0x7fff001fee77 = t249;
    *(uint8_t*)0x7fff001fee76 = t250;
    *(uint8_t*)0x7fff001fee75 = t251;
    *(uint8_t*)0x7fff001fee74 = t252;
    *(uint8_t*)0x7fff001fee73 = t253;
    *(uint8_t*)0x7fff001fee72 = t254;
    *(uint8_t*)0x7fff001fee71 = t255;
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
    *(uint8_t*)0x7fff001fee97 = t256;
    *(uint8_t*)0x7fff001fee96 = t257;
    *(uint8_t*)0x7fff001fee95 = t258;
    *(uint8_t*)0x7fff001fee94 = t259;
    *(uint8_t*)0x7fff001fee93 = t260;
    *(uint8_t*)0x7fff001fee92 = t261;
    *(uint8_t*)0x7fff001fee91 = t262;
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
    *(uint8_t*)0x7fff001feecf = t263;
    *(uint8_t*)0x7fff001feece = t264;
    *(uint8_t*)0x7fff001feecd = t265;
    *(uint8_t*)0x7fff001feecc = t266;
    *(uint8_t*)0x7fff001feecb = t267;
    *(uint8_t*)0x7fff001feeca = t268;
    *(uint8_t*)0x7fff001feec9 = t269;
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
    *(uint8_t*)0x7fff001fee27 = t270;
    *(uint8_t*)0x7fff001fee26 = t271;
    *(uint8_t*)0x7fff001fee25 = t272;
    *(uint8_t*)0x7fff001fee24 = t273;
    *(uint8_t*)0x7fff001fee23 = t274;
    *(uint8_t*)0x7fff001fee22 = t275;
    *(uint8_t*)0x7fff001fee21 = t276;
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
    *(uint8_t*)0x7fff001fef2f = t277;
    *(uint8_t*)0x7fff001fef2e = t278;
    *(uint8_t*)0x7fff001fef2d = t279;
    *(uint8_t*)0x7fff001fef2c = t280;
    *(uint8_t*)0x7fff001fef2b = t281;
    *(uint8_t*)0x7fff001fef2a = t282;
    *(uint8_t*)0x7fff001fef29 = t283;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t284;
    *(uint8_t*)0x7fff001fef3e = t285;
    *(uint8_t*)0x7fff001fef3d = t286;
    *(uint8_t*)0x7fff001fef3c = t287;
    *(uint8_t*)0x7fff001fef3b = t288;
    *(uint8_t*)0x7fff001fef3a = t289;
    *(uint8_t*)0x7fff001fef39 = t290;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t291;
    *(uint8_t*)0x7fff001fef46 = t292;
    *(uint8_t*)0x7fff001fef45 = t293;
    *(uint8_t*)0x7fff001fef44 = t294;
    *(uint8_t*)0x7fff001fef43 = t295;
    *(uint8_t*)0x7fff001fef42 = t296;
    *(uint8_t*)0x7fff001fef41 = t297;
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
    *(uint8_t*)0x7fff001fef67 = t298;
    *(uint8_t*)0x7fff001fef66 = t299;
    *(uint8_t*)0x7fff001fef65 = t300;
    *(uint8_t*)0x7fff001fef64 = t301;
    *(uint8_t*)0x7fff001fef63 = t302;
    *(uint8_t*)0x7fff001fef62 = t303;
    *(uint8_t*)0x7fff001fef61 = t304;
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
    *(uint8_t*)0x7fff001fef97 = t305;
    *(uint8_t*)0x7fff001fef96 = t306;
    *(uint8_t*)0x7fff001fef95 = t307;
    *(uint8_t*)0x7fff001fef94 = t308;
    *(uint8_t*)0x7fff001fef93 = t309;
    *(uint8_t*)0x7fff001fef92 = t310;
    *(uint8_t*)0x7fff001fef91 = t311;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t312;
    *(uint8_t*)0x7fff001fef9e = t313;
    *(uint8_t*)0x7fff001fef9d = t314;
    *(uint8_t*)0x7fff001fef9c = t315;
    *(uint8_t*)0x7fff001fef9b = t316;
    *(uint8_t*)0x7fff001fef9a = t317;
    *(uint8_t*)0x7fff001fef99 = t318;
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
    *(uint8_t*)0x7fff001fefb7 = t319;
    *(uint8_t*)0x7fff001fefb6 = t320;
    *(uint8_t*)0x7fff001fefb5 = t321;
    *(uint8_t*)0x7fff001fefb4 = t322;
    *(uint8_t*)0x7fff001fefb3 = t323;
    *(uint8_t*)0x7fff001fefb2 = t324;
    *(uint8_t*)0x7fff001fefb1 = t325;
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

    // 0x1403dae6e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141509215: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141509226: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1427832af: push rbp
    *(uint8_t*)0x7fff001fee37 = t298;
    *(uint8_t*)0x7fff001fee36 = t299;
    *(uint8_t*)0x7fff001fee35 = t300;
    *(uint8_t*)0x7fff001fee34 = t301;
    *(uint8_t*)0x7fff001fee33 = t302;
    *(uint8_t*)0x7fff001fee32 = t303;
    *(uint8_t*)0x7fff001fee31 = t304;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1427832ec: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v2820;

    // 0x1427832fd: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v2840;

    // 0x142783326: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x71e2c82c459969d0;

    // 0x14278332d: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2892;

    // 0x142783340: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x9c6a44853e30a190;

    // 0x142783346: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2922;

    // 0x142783354: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x9c6a44853e30a18f;

    // 0x142783357: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x22;
    *(uint8_t*)0x7fff001fed8e = 0x8d;
    *(uint8_t*)0x7fff001fed8d = 0xb2;
    *(uint8_t*)0x7fff001fed8c = 0x8c;
    *(uint8_t*)0x7fff001fed8b = 0xa;
    *(uint8_t*)0x7fff001fed8a = 0xa1;
    *(uint8_t*)0x7fff001fed89 = 0xa;
    *(uint64_t*)0x7fff001fed88 = v2796;

    // 0x142783361: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14278336e: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x142783378: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v2977;

    // 0x142783394: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3037;

    // 0x14278339f: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x35;
    *(uint8_t*)0x7fff001fed1e = 0x30;
    *(uint8_t*)0x7fff001fed1d = 0x24;
    *(uint8_t*)0x7fff001fed1c = 0xdf;
    *(uint8_t*)0x7fff001fed1b = 0x67;
    *(uint8_t*)0x7fff001fed1a = 0x2c;
    *(uint8_t*)0x7fff001fed19 = 0x7;
    *(uint64_t*)0x7fff001fed18 = v3054;

    // 0x1427833c1: cmp edi, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427833cb: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427833e2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc915a64fdd0d4282;

    // 0x14278345c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t326;
    *(uint8_t*)0x7fff001fee06 = t327;
    *(uint8_t*)0x7fff001fee05 = t328;
    *(uint8_t*)0x7fff001fee04 = t329;
    *(uint8_t*)0x7fff001fee03 = t330;
    *(uint8_t*)0x7fff001fee02 = t331;
    *(uint8_t*)0x7fff001fee01 = t332;
    *(uint64_t*)0x7fff001fee00 = v3311;

    // 0x14278346d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t333;
    *(uint8_t*)0x7fff001fedfe = t334;
    *(uint8_t*)0x7fff001fedfd = t335;
    *(uint8_t*)0x7fff001fedfc = t336;
    *(uint8_t*)0x7fff001fedfb = t337;
    *(uint8_t*)0x7fff001fedfa = t338;
    *(uint8_t*)0x7fff001fedf9 = t339;
    *(uint64_t*)0x7fff001fedf8 = v3198;

    // 0x142783493: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t340;
    *(uint8_t*)0x7fff001fed96 = t341;
    *(uint8_t*)0x7fff001fed95 = t342;
    *(uint8_t*)0x7fff001fed94 = t343;
    *(uint8_t*)0x7fff001fed93 = t344;
    *(uint8_t*)0x7fff001fed92 = t345;
    *(uint8_t*)0x7fff001fed91 = t346;
    *(uint64_t*)0x7fff001fed90 = v3247;

    // 0x1427834cc: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t347;
    *(uint8_t*)0x7fff001fedde = t348;
    *(uint8_t*)0x7fff001feddd = t349;
    *(uint8_t*)0x7fff001feddc = t350;
    *(uint8_t*)0x7fff001feddb = t351;
    *(uint8_t*)0x7fff001fedda = t352;
    *(uint8_t*)0x7fff001fedd9 = t353;
    *(uint64_t*)0x7fff001fedd8 = v3451;

    // 0x1427834e9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t354;
    *(uint8_t*)0x7fff001fee26 = t355;
    *(uint8_t*)0x7fff001fee25 = t356;
    *(uint8_t*)0x7fff001fee24 = t357;
    *(uint8_t*)0x7fff001fee23 = t358;
    *(uint8_t*)0x7fff001fee22 = t359;
    *(uint8_t*)0x7fff001fee21 = t360;
    *(uint64_t*)0x7fff001fee20 = v3496;

    // 0x1427834f0: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3514;

    // 0x142783555: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v3196;

    // 0x14278355c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3644;

    // 0x142783570: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x929c8a5a347db3f9;

    // 0x142783581: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2794;

    // 0x1427835ad: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0xd9;
    *(uint8_t*)0x7fff001fed0e = 0x9d;
    *(uint8_t*)0x7fff001fed0d = 0x2b;
    *(uint8_t*)0x7fff001fed0c = 0xdb;
    *(uint8_t*)0x7fff001fed0b = 0x7e;
    *(uint8_t*)0x7fff001fed0a = 0x96;
    *(uint8_t*)0x7fff001fed09 = 0x11;
    *(uint64_t*)0x7fff001fed08 = v3625;

    // 0x1427835c4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x50f8410e7f5be5c7;

    // 0x142783604: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6c13546680852996;

    // 0x142783632: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x142783646: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3926;

    // 0x14278369b: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t361;
    *(uint8_t*)0x7fff001fecd6 = t362;
    *(uint8_t*)0x7fff001fecd5 = t363;
    *(uint8_t*)0x7fff001fecd4 = t364;
    *(uint8_t*)0x7fff001fecd3 = t365;
    *(uint8_t*)0x7fff001fecd2 = t366;
    *(uint8_t*)0x7fff001fecd1 = t367;
    *(uint64_t*)0x7fff001fecd0 = v4037;

    // 0x1427836a5: mov edx, ecx
    *(bytes<0>*)<sym> = t368;

    // 0x1427836a7: mov dword ptr [rbp - 0xc4], ecx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = t369;
    *(uint32_t*)0x7fff001fed6c = t368;

    // 0x1427836eb: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t370;
    *(uint8_t*)0x7fff001fece6 = t371;
    *(uint8_t*)0x7fff001fece5 = t372;
    *(uint8_t*)0x7fff001fece4 = t373;
    *(uint8_t*)0x7fff001fece3 = t374;
    *(uint8_t*)0x7fff001fece2 = t375;
    *(uint8_t*)0x7fff001fece1 = t376;
    *(uint64_t*)0x7fff001fece0 = v4134;

    // 0x1427836f5: mov esi, ecx
    *(bytes<0>*)<sym> = t377;

    // 0x1427836f7: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = t378;
    *(uint32_t*)0x7fff001fed70 = t377;

    // 0x142783739: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t379;
    *(uint8_t*)0x7fff001fecee = t380;
    *(uint8_t*)0x7fff001feced = t381;
    *(uint8_t*)0x7fff001fecec = t382;
    *(uint8_t*)0x7fff001feceb = t383;
    *(uint8_t*)0x7fff001fecea = t384;
    *(uint8_t*)0x7fff001fece9 = t385;
    *(uint64_t*)0x7fff001fece8 = v4224;

    // 0x142783748: mov dword ptr [rbp - 0xbc], ecx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = t386;
    *(uint32_t*)0x7fff001fed74 = t387;

    // 0x142783754: mov r8d, ecx
    *(bytes<0>*)<sym> = t387;

    // 0x14278377f: movzx ecx, r9b
    *(bytes<0>*)<sym> = t388;
    *(bytes<0>*)<sym> = t389;

    // 0x142783786: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v4316;

    // 0x1427837d9: cmp r14, rcx
    *(bytes<0>*)<sym> = t390;

    // 0x1427837e0: mov dword ptr [rbp - 0xd0], edi
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = t391;
    *(uint32_t*)0x7fff001fed60 = t392;

    // 0x1427837f3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t393;
    *(uint8_t*)0x7fff001fed4e = t394;
    *(uint8_t*)0x7fff001fed4d = t395;
    *(uint8_t*)0x7fff001fed4c = t396;
    *(uint8_t*)0x7fff001fed4b = t397;
    *(uint8_t*)0x7fff001fed4a = t398;
    *(uint8_t*)0x7fff001fed49 = t399;
    *(uint64_t*)0x7fff001fed48 = v4274;

    // 0x142783829: cmp r13, rcx
    *(bytes<0>*)<sym> = t400;

    // 0x142783830: mov dword ptr [rbp - 0xcc], r10d
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = t401;
    *(uint32_t*)0x7fff001fed64 = t402;

    // 0x14278386d: cmp r13, rcx
    *(bytes<0>*)<sym> = t403;

    // 0x142783878: mov dword ptr [rbp - 0xc8], eax
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = t404;
    *(uint32_t*)0x7fff001fed68 = t405;

    // 0x14278387e: mov ecx, r10d
    *(bytes<0>*)<sym> = t402;

    // 0x142783889: movzx ecx, cl
    *(bytes<0>*)<sym> = t406;
    *(bytes<0>*)<sym> = t407;

    // 0x142783891: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4635;

    // 0x142783899: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4655;

    // 0x1427838a1: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4668;

    // 0x1427838ac: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4688;

    // 0x1427838c4: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4729;

    // 0x1427838d8: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4763;

    // 0x142783906: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t408;
    *(uint8_t*)0x7fff001fed16 = t409;
    *(uint8_t*)0x7fff001fed15 = t410;
    *(uint8_t*)0x7fff001fed14 = t411;
    *(uint8_t*)0x7fff001fed13 = t412;
    *(uint8_t*)0x7fff001fed12 = t413;
    *(uint8_t*)0x7fff001fed11 = t414;
    *(uint64_t*)0x7fff001fed10 = v4799;

    // 0x142783910: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4814;

    // 0x142783918: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t415;
    *(uint8_t*)0x7fff001fed36 = t416;
    *(uint8_t*)0x7fff001fed35 = t417;
    *(uint8_t*)0x7fff001fed34 = t418;
    *(uint8_t*)0x7fff001fed33 = t419;
    *(uint8_t*)0x7fff001fed32 = t420;
    *(uint8_t*)0x7fff001fed31 = t421;
    *(uint64_t*)0x7fff001fed30 = v4827;

    // 0x142783923: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v4840;

    // 0x142783931: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v4853;

    // 0x14278393f: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t422;
    *(uint8_t*)0x7fff001fed46 = t423;
    *(uint8_t*)0x7fff001fed45 = t424;
    *(uint8_t*)0x7fff001fed44 = t425;
    *(uint8_t*)0x7fff001fed43 = t426;
    *(uint8_t*)0x7fff001fed42 = t427;
    *(uint8_t*)0x7fff001fed41 = t428;
    *(uint64_t*)0x7fff001fed40 = v4866;

    // 0x14278394d: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t429;
    *(uint8_t*)0x7fff001fed06 = t430;
    *(uint8_t*)0x7fff001fed05 = t431;
    *(uint8_t*)0x7fff001fed04 = t432;
    *(uint8_t*)0x7fff001fed03 = t433;
    *(uint8_t*)0x7fff001fed02 = t434;
    *(uint8_t*)0x7fff001fed01 = t435;
    *(uint64_t*)0x7fff001fed00 = v4879;

    // 0x14278395b: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t436;
    *(uint8_t*)0x7fff001fecfe = t437;
    *(uint8_t*)0x7fff001fecfd = t438;
    *(uint8_t*)0x7fff001fecfc = t439;
    *(uint8_t*)0x7fff001fecfb = t440;
    *(uint8_t*)0x7fff001fecfa = t441;
    *(uint8_t*)0x7fff001fecf9 = t442;
    *(uint64_t*)0x7fff001fecf8 = v4892;

    // 0x142783969: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t443;
    *(uint8_t*)0x7fff001fede6 = t444;
    *(uint8_t*)0x7fff001fede5 = t445;
    *(uint8_t*)0x7fff001fede4 = t446;
    *(uint8_t*)0x7fff001fede3 = t447;
    *(uint8_t*)0x7fff001fede2 = t448;
    *(uint8_t*)0x7fff001fede1 = t449;
    *(uint64_t*)0x7fff001fede0 = v4905;

    // 0x14278397e: mov dword ptr [rcx + rax], ebx
    *(uint32_t*)0x7fff001fecc0 = 0x2;

    // 0x1427839f7: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001fecc0 = v5021;

    // 0x142783b07: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x142783b0a: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x46;
    *(uint8_t*)0x7fff001fedb2 = 0x89;
    *(uint8_t*)0x7fff001fedb1 = 0x63;
    *(uint64_t*)0x7fff001fedb0 = v5353;

    // 0x142783b13: cmp r8, rdx
    *(bytes<0>*)<sym> = v5346;

    // 0x142783b1a: mov qword ptr [r9 + rax], r13
    *(uint8_t*)0x7fff001fecc7 = 0xa9;
    *(uint8_t*)0x7fff001fecc6 = 0xa;
    *(uint8_t*)0x7fff001fecc5 = 0xd1;
    *(uint8_t*)0x7fff001fecc4 = 0x57;
    *(uint8_t*)0x7fff001fecc3 = 0xf9;
    *(uint8_t*)0x7fff001fecc2 = 0x3f;
    *(uint8_t*)0x7fff001fecc1 = 0xc4;
    *(uint64_t*)0x7fff001fecc0 = v5067;

    // 0x142783b4a: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x7fff001ff00f = 0x7d;
    *(uint8_t*)0x7fff001ff00e = 0x8;
    *(uint8_t*)0x7fff001ff00d = 0xdd;
    *(uint8_t*)0x7fff001ff00c = 0x5;
    *(uint8_t*)0x7fff001ff00b = 0x46;
    *(uint8_t*)0x7fff001ff00a = 0x89;
    *(uint8_t*)0x7fff001ff009 = 0x63;
    *(uint64_t*)0x7fff001ff008 = v5484;

    // 0x142783b82: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t450;
    *(uint8_t*)0x7fff001feda6 = t451;
    *(uint8_t*)0x7fff001feda5 = t452;
    *(uint8_t*)0x7fff001feda4 = t453;
    *(uint8_t*)0x7fff001feda3 = t454;
    *(uint8_t*)0x7fff001feda2 = t455;
    *(uint8_t*)0x7fff001feda1 = t456;
    *(uint64_t*)0x7fff001feda0 = v5556;

    // 0x142783ba7: and esi, ecx
    *(bytes<0>*)<sym> = t457;

    // 0x142783ba9: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t458;
    *(uint8_t*)0x7fff001fedbe = t459;
    *(uint8_t*)0x7fff001fedbd = t460;
    *(uint8_t*)0x7fff001fedbc = t461;
    *(uint8_t*)0x7fff001fedbb = t462;
    *(uint8_t*)0x7fff001fedba = t463;
    *(uint8_t*)0x7fff001fedb9 = t464;
    *(uint64_t*)0x7fff001fedb8 = v5605;

    // 0x142783be3: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x55;
    *(uint8_t*)0x7fff001fedae = 0xbc;
    *(uint8_t*)0x7fff001fedad = 0xf5;
    *(uint8_t*)0x7fff001fedac = 0xd4;
    *(uint8_t*)0x7fff001fedab = 0x36;
    *(uint8_t*)0x7fff001fedaa = 0x3a;
    *(uint8_t*)0x7fff001feda9 = 0x52;
    *(uint64_t*)0x7fff001feda8 = v5674;

    // 0x142783c54: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t465;
    *(uint8_t*)0x7fff001fed9e = t466;
    *(uint8_t*)0x7fff001fed9d = t467;
    *(uint8_t*)0x7fff001fed9c = t468;
    *(uint8_t*)0x7fff001fed9b = t469;
    *(uint8_t*)0x7fff001fed9a = t470;
    *(uint8_t*)0x7fff001fed99 = t471;
    *(uint64_t*)0x7fff001fed98 = v5803;

    // 0x142783cd5: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t472;
    *(uint8_t*)0x7fff001fed96 = t473;
    *(uint8_t*)0x7fff001fed95 = t474;
    *(uint8_t*)0x7fff001fed94 = t475;
    *(uint8_t*)0x7fff001fed93 = t476;
    *(uint8_t*)0x7fff001fed92 = t477;
    *(uint8_t*)0x7fff001fed91 = t478;
    *(uint64_t*)0x7fff001fed90 = v5936;

    // 0x142783d3b: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t479;
    *(uint8_t*)0x7fff001fedde = t480;
    *(uint8_t*)0x7fff001feddd = t481;
    *(uint8_t*)0x7fff001feddc = t482;
    *(uint8_t*)0x7fff001feddb = t483;
    *(uint8_t*)0x7fff001fedda = t484;
    *(uint8_t*)0x7fff001fedd9 = t485;
    *(uint64_t*)0x7fff001fedd8 = v6062;

    // 0x142783d74: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6144;

    // 0x142783d8f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6184;

    // 0x142783dea: mov qword ptr [rdi], r8
    *(uint8_t*)0x7fff001fee47 = t479;
    *(uint8_t*)0x7fff001fee46 = t480;
    *(uint8_t*)0x7fff001fee45 = t481;
    *(uint8_t*)0x7fff001fee44 = t482;
    *(uint8_t*)0x7fff001fee43 = t483;
    *(uint8_t*)0x7fff001fee42 = t484;
    *(uint8_t*)0x7fff001fee41 = t485;
    *(uint64_t*)0x7fff001fee40 = v6062;

    // 0x142783ded: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t486;
    *(uint8_t*)0x7fff001fee4e = t487;
    *(uint8_t*)0x7fff001fee4d = t488;
    *(uint8_t*)0x7fff001fee4c = t489;
    *(uint8_t*)0x7fff001fee4b = t490;
    *(uint8_t*)0x7fff001fee4a = t491;
    *(uint8_t*)0x7fff001fee49 = t492;
    *(uint64_t*)0x7fff001fee48 = v6208;

    // 0x142783df1: mov qword ptr [rdi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t493;
    *(uint8_t*)0x7fff001fee76 = t494;
    *(uint8_t*)0x7fff001fee75 = t495;
    *(uint8_t*)0x7fff001fee74 = t496;
    *(uint8_t*)0x7fff001fee73 = t497;
    *(uint8_t*)0x7fff001fee72 = t498;
    *(uint8_t*)0x7fff001fee71 = t499;
    *(uint64_t*)0x7fff001fee70 = v5841;

    // 0x142783e0e: movzx r9d, dl
    *(bytes<0>*)<sym> = t500;
    *(bytes<0>*)<sym> = t501;

    // 0x142783e1f: mov qword ptr [r8 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t502;
    *(uint8_t*)0x7fff001fee8e = t503;
    *(uint8_t*)0x7fff001fee8d = t504;
    *(uint8_t*)0x7fff001fee8c = t505;
    *(uint8_t*)0x7fff001fee8b = t506;
    *(uint8_t*)0x7fff001fee8a = t507;
    *(uint8_t*)0x7fff001fee89 = t508;
    *(uint64_t*)0x7fff001fee88 = v6354;

    // 0x142783e2a: mov qword ptr [r8 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t509;
    *(uint8_t*)0x7fff001fee96 = t510;
    *(uint8_t*)0x7fff001fee95 = t511;
    *(uint8_t*)0x7fff001fee94 = t512;
    *(uint8_t*)0x7fff001fee93 = t513;
    *(uint8_t*)0x7fff001fee92 = t514;
    *(uint8_t*)0x7fff001fee91 = t515;
    *(uint64_t*)0x7fff001fee90 = v6375;

    // 0x142783e63: mov qword ptr [r8 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t516;
    *(uint8_t*)0x7fff001feece = t517;
    *(uint8_t*)0x7fff001feecd = t518;
    *(uint8_t*)0x7fff001feecc = t519;
    *(uint8_t*)0x7fff001feecb = t520;
    *(uint8_t*)0x7fff001feeca = t521;
    *(uint8_t*)0x7fff001feec9 = t522;
    *(uint64_t*)0x7fff001feec8 = v6431;

    // 0x142783e8d: mov qword ptr [r8 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t523;
    *(uint8_t*)0x7fff001feeee = t524;
    *(uint8_t*)0x7fff001feeed = t525;
    *(uint8_t*)0x7fff001feeec = t526;
    *(uint8_t*)0x7fff001feeeb = t527;
    *(uint8_t*)0x7fff001feeea = t528;
    *(uint8_t*)0x7fff001feee9 = t529;
    *(uint64_t*)0x7fff001feee8 = v6466;

    // 0x142783ef8: mov qword ptr [r8 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t530;
    *(uint8_t*)0x7fff001fef36 = t531;
    *(uint8_t*)0x7fff001fef35 = t532;
    *(uint8_t*)0x7fff001fef34 = t533;
    *(uint8_t*)0x7fff001fef33 = t534;
    *(uint8_t*)0x7fff001fef32 = t535;
    *(uint8_t*)0x7fff001fef31 = t536;
    *(uint64_t*)0x7fff001fef30 = v6602;

    // 0x142783f37: mov qword ptr [r8 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t537;
    *(uint8_t*)0x7fff001fef66 = t538;
    *(uint8_t*)0x7fff001fef65 = t539;
    *(uint8_t*)0x7fff001fef64 = t540;
    *(uint8_t*)0x7fff001fef63 = t541;
    *(uint8_t*)0x7fff001fef62 = t542;
    *(uint8_t*)0x7fff001fef61 = t543;
    *(uint64_t*)0x7fff001fef60 = v6664;

    // 0x142783fad: mov qword ptr [r14 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t544;
    *(uint8_t*)0x7fff001fef96 = t545;
    *(uint8_t*)0x7fff001fef95 = t546;
    *(uint8_t*)0x7fff001fef94 = t547;
    *(uint8_t*)0x7fff001fef93 = t548;
    *(uint8_t*)0x7fff001fef92 = t549;
    *(uint8_t*)0x7fff001fef91 = t550;
    *(uint64_t*)0x7fff001fef90 = v6785;

    // 0x142784001: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6874;

    // 0x142784020: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t551;
    *(uint8_t*)0x7fff001fee06 = t552;
    *(uint8_t*)0x7fff001fee05 = t553;
    *(uint8_t*)0x7fff001fee04 = t554;
    *(uint8_t*)0x7fff001fee03 = t555;
    *(uint8_t*)0x7fff001fee02 = t556;
    *(uint8_t*)0x7fff001fee01 = t557;
    *(uint64_t*)0x7fff001fee00 = v6905;

    // 0x142784038: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x9e;
    *(uint8_t*)0x7fff001fedfe = 0xe3;
    *(uint8_t*)0x7fff001fedfd = 0xc2;
    *(uint8_t*)0x7fff001fedfc = 0xe6;
    *(uint8_t*)0x7fff001fedfb = 0x7b;
    *(uint8_t*)0x7fff001fedfa = 0x7a;
    *(uint8_t*)0x7fff001fedf9 = 0x42;
    *(uint64_t*)0x7fff001fedf8 = v6934;

    // 0x14278403c: mov edx, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t377;

    // 0x142784042: and edx, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = t558;

    // 0x142784058: mov ecx, dword ptr [rbp - 0xc4]
    *(bytes<0>*)<sym> = t368;

    // 0x1427840b5: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x40;
    *(uint8_t*)0x7fff001fee12 = 0x3d;
    *(uint8_t*)0x7fff001fee11 = 0x91;
    *(uint64_t*)0x7fff001fee10 = v7079;

    // 0x1427840b9: mov r9d, r14d
    *(bytes<0>*)<sym> = t559;

    // 0x1427840bc: sub r9d, r8d
    *(bytes<0>*)<sym> = t560;

    // 0x1427840c3: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7110;

    // 0x1427840cb: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7125;

    // 0x1427840d8: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7158;

    // 0x1427840e0: sub r14d, edx
    *(bytes<0>*)<sym> = t561;

    // 0x1427840ef: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1427840f2: mov edx, dword ptr [rbp - 0xcc]
    *(bytes<0>*)<sym> = t402;

    // 0x1427840f8: and edx, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t562;

    // 0x14278410f: mov r12d, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t392;

    // 0x14278418f: mov r10d, r13d
    *(bytes<0>*)<sym> = t563;

    // 0x142784192: sub r10d, r8d
    *(bytes<0>*)<sym> = t564;

    // 0x1427841af: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7442;

    // 0x1427841b7: sub r13d, ecx
    *(bytes<0>*)<sym> = t565;

    // 0x1427841f2: sub ecx, eax
    *(bytes<0>*)<sym> = t566;

    // 0x1427841f4: add ecx, 0x36de60d2
    *(bytes<0>*)<sym> = t567;

    // 0x142784200: add ecx, eax
    *(bytes<0>*)<sym> = t568;

    // 0x142784206: sub edi, ecx
    *(bytes<0>*)<sym> = t569;

    // 0x142784212: sub edx, ecx
    *(bytes<0>*)<sym> = t570;

    // 0x142784216: sub eax, ecx
    *(bytes<0>*)<sym> = t571;

    // 0x14278421e: add edx, 0x3bdc1176
    *(bytes<0>*)<sym> = t572;

    // 0x14278423b: mov dword ptr [rcx + 0x198], eax
    *(uint8_t*)0x7fff001fefdb = t573;
    *(uint8_t*)0x7fff001fefda = t574;
    *(uint8_t*)0x7fff001fefd9 = t575;
    *(uint32_t*)0x7fff001fefd8 = v7558;

    // 0x142784249: sub r9d, eax
    *(bytes<0>*)<sym> = t576;

    // 0x142784250: add r9d, eax
    *(bytes<0>*)<sym> = t577;

    // 0x14278425b: sub edx, r9d
    *(bytes<0>*)<sym> = t578;

    // 0x142784262: sub r11d, r9d
    *(bytes<0>*)<sym> = t579;

    // 0x142784270: sub esi, r9d
    *(bytes<0>*)<sym> = t580;

    // 0x142784288: mov dword ptr [rcx + 0x19c], esi
    *(uint8_t*)0x7fff001fefdf = t581;
    *(uint8_t*)0x7fff001fefde = t582;
    *(uint8_t*)0x7fff001fefdd = t583;
    *(uint8_t*)0x7fff001fefdc = t584;
    *(uint32_t*)0x7fff001fefdc = v7707;

    // 0x142784294: mov dword ptr [rcx + 0x1a0], r10d
    *(uint8_t*)0x7fff001fefe3 = 0x42;
    *(uint8_t*)0x7fff001fefe2 = 0xfc;
    *(uint8_t*)0x7fff001fefe1 = 0x60;
    *(uint8_t*)0x7fff001fefe0 = 0xf7;
    *(uint32_t*)0x7fff001fefe0 = 0x42fc60f7;

    // 0x1427842ab: mov dword ptr [r12 + 0x1a4], r13d
    *(uint8_t*)0x7fff001fefe7 = 0x40;
    *(uint8_t*)0x7fff001fefe6 = 0x3d;
    *(uint8_t*)0x7fff001fefe5 = 0x91;
    *(uint8_t*)0x7fff001fefe4 = 0xb7;
    *(uint32_t*)0x7fff001fefe4 = 0x403d91b7;

    // 0x1427842c0: mov dword ptr [r12 + 0x1a8], r14d
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint8_t*)0x7fff001fefe8 = 0x1;
    *(uint32_t*)0x7fff001fefe8 = 0x1;

    // 0x140459e40: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x9e;
    *(uint64_t*)0x7fff001fee38 = 0x140459e45;

    // 0x140459e4d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x9e;
    *(uint64_t*)0x7fff001feff8 = 0x140459e51;

    // 0x7d08dd05468963aa: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t585;
    *(uint8_t*)0x7d08dd05468963aa = t585;

    // 0x7d08dd05468963ac: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t586;
    *(uint8_t*)0x7d08dd05468963aa = t586;

    // 0x7d08dd05468963ae: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t587;
    *(uint8_t*)0x7d08dd05468963aa = t587;

    // 0x7d08dd05468963b0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t588;
    *(uint8_t*)0x7d08dd05468963aa = t588;

    // 0x7d08dd05468963b2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t589;
    *(uint8_t*)0x7d08dd05468963aa = t589;

    // 0x7d08dd05468963b4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t590;
    *(uint8_t*)0x7d08dd05468963aa = t590;

    // 0x7d08dd05468963b6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t591;
    *(uint8_t*)0x7d08dd05468963aa = t591;

    // 0x7d08dd05468963b8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t592;
    *(uint8_t*)0x7d08dd05468963aa = t592;

    // 0x7d08dd05468963ba: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t593;
    *(uint8_t*)0x7d08dd05468963aa = t593;

    // 0x7d08dd05468963bc: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t594;
    *(uint8_t*)0x7d08dd05468963aa = t594;

    // 0x7d08dd05468963be: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t595;
    *(uint8_t*)0x7d08dd05468963aa = t595;

    // 0x7d08dd05468963c0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t596;
    *(uint8_t*)0x7d08dd05468963aa = t596;

    // 0x7d08dd05468963c2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t597;
    *(uint8_t*)0x7d08dd05468963aa = t597;

    // 0x7d08dd05468963c4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t598;
    *(uint8_t*)0x7d08dd05468963aa = t598;

    // 0x7d08dd05468963c6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t599;
    *(uint8_t*)0x7d08dd05468963aa = t599;

    // 0x7d08dd05468963c8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t600;
    *(uint8_t*)0x7d08dd05468963aa = t600;

    // 0x7d08dd05468963ca: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t601;
    *(uint8_t*)0x7d08dd05468963aa = t601;

    // 0x7d08dd05468963cc: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t602;
    *(uint8_t*)0x7d08dd05468963aa = t602;

    // 0x7d08dd05468963ce: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t603;
    *(uint8_t*)0x7d08dd05468963aa = t603;

    // 0x7d08dd05468963d0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t604;
    *(uint8_t*)0x7d08dd05468963aa = t604;

    // 0x7d08dd05468963d2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t605;
    *(uint8_t*)0x7d08dd05468963aa = t605;

    // 0x7d08dd05468963d4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t606;
    *(uint8_t*)0x7d08dd05468963aa = t606;

    // 0x7d08dd05468963d6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t607;
    *(uint8_t*)0x7d08dd05468963aa = t607;

    // 0x7d08dd05468963d8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t608;
    *(uint8_t*)0x7d08dd05468963aa = t608;

    // 0x7d08dd05468963da: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t609;
    *(uint8_t*)0x7d08dd05468963aa = t609;

    // 0x7d08dd05468963dc: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t610;
    *(uint8_t*)0x7d08dd05468963aa = t610;

    // 0x7d08dd05468963de: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t611;
    *(uint8_t*)0x7d08dd05468963aa = t611;

    // 0x7d08dd05468963e0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t612;
    *(uint8_t*)0x7d08dd05468963aa = t612;

    // 0x7d08dd05468963e2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t613;
    *(uint8_t*)0x7d08dd05468963aa = t613;

    // 0x7d08dd05468963e4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t614;
    *(uint8_t*)0x7d08dd05468963aa = t614;

    // 0x7d08dd05468963e6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t615;
    *(uint8_t*)0x7d08dd05468963aa = t615;

    // 0x7d08dd05468963e8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t616;
    *(uint8_t*)0x7d08dd05468963aa = t616;

    // 0x7d08dd05468963ea: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t617;
    *(uint8_t*)0x7d08dd05468963aa = t617;

    // 0x7d08dd05468963ec: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t618;
    *(uint8_t*)0x7d08dd05468963aa = t618;

    // 0x7d08dd05468963ee: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t619;
    *(uint8_t*)0x7d08dd05468963aa = t619;

    // 0x7d08dd05468963f0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t620;
    *(uint8_t*)0x7d08dd05468963aa = t620;

    // 0x7d08dd05468963f2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t621;
    *(uint8_t*)0x7d08dd05468963aa = t621;

    // 0x7d08dd05468963f4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t622;
    *(uint8_t*)0x7d08dd05468963aa = t622;

    // 0x7d08dd05468963f6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t623;
    *(uint8_t*)0x7d08dd05468963aa = t623;

    // 0x7d08dd05468963f8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t624;
    *(uint8_t*)0x7d08dd05468963aa = t624;

    // 0x7d08dd05468963fa: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t625;
    *(uint8_t*)0x7d08dd05468963aa = t625;

    // 0x7d08dd05468963fc: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t626;
    *(uint8_t*)0x7d08dd05468963aa = t626;

    // 0x7d08dd05468963fe: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t627;
    *(uint8_t*)0x7d08dd05468963aa = t627;
```
