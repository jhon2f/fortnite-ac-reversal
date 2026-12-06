# Devirtualized pseudocode — chain driver_1403d86c4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d86c4` |
| seed | `0x5f4184912c204d60` |
| insns_emulated | `3473` |
| expected_insns | `1045` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x127c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 987 |
| raw mem_writes | 5922 |
| stmts after lifting | 2261 |
| constant-only writes before fold | 1264 |
| constant-only writes after fold  | 1264 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 635 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x127e
```

## CSE common sub-expressions

```
    t1 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
    t2 = (v3297 - v3295)
    t3 = (v3118 + v3299)
    t4 = (v3321 - v3295)
    t5 = (v3344 + v3336)
    t6 = (v3356 + v3299)
    t7 = (v3401 + v3393)
    t8 = (v3941 ^ v3939)
    t9 = (v3943 * v3939)
   t10 = (v3954 >> 0x3c)
   t11 = (v3963 >> 0x20)
   t12 = (v3965 >> (zext<64>(extract<7:0>(v3956)) & 0x3f))
   t13 = (v3981 ^ v3979)
   t14 = (v3983 * v3979)
   t15 = (v3994 >> 0x3c)
   t16 = (v4003 >> 0x20)
   t17 = (v4005 >> (zext<64>(extract<7:0>(v3996)) & 0x3f))
   t18 = (v3972 ^ v3950)
   t19 = (v4019 * v3939)
   t20 = (v4012 ^ v3990)
   t21 = (v4032 * v3979)
   t22 = (v4045 ^ v4043)
   t23 = (v4047 * v4043)
   t24 = (v4058 >> 0x3c)
   t25 = (v4067 >> 0x20)
   t26 = (v4069 >> (zext<64>(extract<7:0>(v4060)) & 0x3f))
   t27 = (v4076 ^ v4054)
   t28 = (v4083 * v4043)
   t29 = (v4090 ^ v4039)
   t30 = (v4103 ^ v4101)
   t31 = (v4105 * v4101)
   t32 = (v4116 >> 0x3c)
   t33 = (v4125 >> 0x20)
   t34 = (v4127 >> (zext<64>(extract<7:0>(v4118)) & 0x3f))
   t35 = (v4141 ^ v4094)
   t36 = (v4134 ^ v4112)
   t37 = (v4150 * v4101)
   t38 = (v4157 ^ v4039)
   t39 = (v4168 ^ v4161)
   t40 = (v4030 ^ v4039)
   t41 = (v4195 + v4177)
   t42 = (v4170 | v4143)
   t43 = concat(0x0, ((v4217 == 1) ? 0x1 : 0x0))
   t44 = (v3295 ^ v4221)
   t45 = (v4223 * v4221)
   t46 = (v4234 >> 0x3c)
   t47 = (v4243 >> 0x20)
   t48 = (v4245 >> (zext<64>(extract<7:0>(v4236)) & 0x3f))
   t49 = (v4252 ^ v4230)
   t50 = (v4272 * v4221)
   t51 = (v4279 ^ v4039)
   t52 = concat(0x0, ((v4305 == 1) ? 0x1 : 0x0))
   t53 = (v4315 ^ v4311)
   t54 = (v4317 * v4311)
   t55 = (v4328 >> 0x3c)
   t56 = (v4337 >> 0x20)
   t57 = (v4339 >> (zext<64>(extract<7:0>(v4330)) & 0x3f))
   t58 = zext<?>(v4353)
   t59 = (v4346 ^ v4324)
   t60 = (v4372 * v4311)
   t61 = (v4385 ^ v4383)
   t62 = (v4387 * v4383)
   t63 = (v4398 >> 0x3c)
   t64 = (v4407 >> 0x20)
   t65 = (v4409 >> (zext<64>(extract<7:0>(v4400)) & 0x3f))
   t66 = (v4416 ^ v4394)
   t67 = (v4423 * v4383)
   t68 = (v4379 ^ v4430)
   t69 = (v4441 ^ v4434)
   t70 = (v4452 ^ v4450)
   t71 = (v4454 * v4450)
   t72 = (v4465 >> 0x3c)
   t73 = (v4474 >> 0x20)
   t74 = (v4476 >> (zext<64>(extract<7:0>(v4467)) & 0x3f))
   t75 = (v4483 ^ v4461)
   t76 = (v4490 * v4450)
   t77 = (v4497 ^ v4430)
   t78 = (v4510 ^ v4508)
   t79 = (v4512 * v4508)
   t80 = (v4523 >> 0x3c)
   t81 = (v4532 >> 0x20)
   t82 = (v4534 >> (zext<64>(extract<7:0>(v4525)) & 0x3f))
   t83 = (v4548 ^ v4501)
   t84 = (v4550 | v4443)
   t85 = (v4541 ^ v4519)
   t86 = (v4564 * v4508)
   t87 = (v4571 ^ v4430)
   t88 = (v4582 ^ v4575)
   t89 = (v4197 * v4354)
   t90 = (v4606 - v4591)
   t91 = (v4584 | v4557)
   t92 = concat(0x0, ((v4645 == 1) ? 0x1 : 0x0))
   t93 = (v4732 ^ v4730)
   t94 = (v4734 * v4730)
   t95 = (v4745 >> 0x3c)
   t96 = (v4754 >> 0x20)
   t97 = (v4756 >> (zext<64>(extract<7:0>(v4747)) & 0x3f))
   t98 = (v4763 ^ v4741)
   t99 = (v4792 * v4730)
  t100 = (v4799 ^ v4430)
  t101 = (v4829 - v4821)
  t102 = (v4839 + v4831)
  t103 = (v5074 - v4853)
  t104 = (v5301 - v4853)
  t105 = (v5319 + v5311)
  t106 = (v5331 ^ v5329)
  t107 = (v5333 * v5329)
  t108 = (v5344 >> 0x3c)
  t109 = (v5353 >> 0x20)
  t110 = (v5355 >> (zext<64>(extract<7:0>(v5346)) & 0x3f))
  t111 = (v5371 ^ v5369)
  t112 = (v5373 * v5369)
  t113 = (v5384 >> 0x3c)
  t114 = (v5393 >> 0x20)
  t115 = (v5395 >> (zext<64>(extract<7:0>(v5386)) & 0x3f))
  t116 = (v5362 ^ v5340)
  t117 = (v5409 * v5329)
  t118 = (v5402 ^ v5380)
  t119 = (v5420 * v5369)
  t120 = (v5427 ^ v5416)
  t121 = (v5438 ^ v5431)
  t122 = (v5449 ^ v5447)
  t123 = (v5451 * v5447)
  t124 = (v5462 >> 0x3c)
  t125 = (v5471 >> 0x20)
  t126 = (v5473 >> (zext<64>(extract<7:0>(v5464)) & 0x3f))
  t127 = (v5480 ^ v5458)
  t128 = (v5487 * v5447)
  t129 = (v5494 ^ v5416)
  t130 = (v5505 ^ v5498)
  t131 = (v5516 ^ v5514)
  t132 = (v5518 * v5514)
  t133 = (v5529 >> 0x3c)
  t134 = (v5538 >> 0x20)
  t135 = (v5540 >> (zext<64>(extract<7:0>(v5531)) & 0x3f))
  t136 = (v5507 | v5440)
  t137 = (v5547 ^ v5525)
  t138 = (v5561 * v5514)
  t139 = (v5568 ^ v5416)
  t140 = (v5579 ^ v5572)
  t141 = (v5613 - v5605)
  t142 = (v5581 | v5554)
  t143 = concat(0x0, ((v5645 == 1) ? 0x1 : 0x0))
  t144 = (v4313 ^ v5658)
  t145 = (v5660 * v5658)
  t146 = (v5671 >> 0x3c)
  t147 = (v5680 >> 0x20)
  t148 = (v5682 >> (zext<64>(extract<7:0>(v5673)) & 0x3f))
  t149 = (v5689 ^ v5667)
  t150 = (v5696 * v5658)
  t151 = (v5703 ^ v5416)
  t152 = (v5707 - v4853)
  t153 = (v5746 + v5738)
  t154 = (v5605 + v3126)
  t155 = (v5764 + v5789)
  t156 = (v5867 * v5869)
  t157 = (v5869 - v5875)
  t158 = (v5885 * v5877)
  t159 = (v5840 ^ v5891)
  t160 = (v5900 * v5893)
  t161 = (v5875 + v5887)
  t162 = (v5893 - v5906)
  t163 = (v5877 - v5926)
  t164 = (v5902 - v5906)
  t165 = (v5871 - v5906)
  t166 = (v5859 ^ v5891)
  t167 = (v5974 - v5906)
  t168 = (v6691 - v6704)
  t169 = (v6700 - v6704)
  t170 = (v6748 * v6704)
  t171 = concat(extract<63:8>(v6813), 0x1)
  t172 = zext<?>(v7262)
  t173 = -(v7263)
  t174 = (v7275 + v7263)
  t175 = (v7306 - v7304)
  t176 = (v7300 - v7333)
  t177 = (v7343 + v7335)
  t178 = (v7355 + v4803)
  t179 = (v7371 * v4354)
  t180 = (v7377 + v7373)
  t181 = (v7407 + v7399)
  t182 = (v7409 + 0x3063c)
  t183 = -(v7442)
  t184 = -(v7533)
  t185 = (v7708 * v7710)
  t186 = (v7718 - v7710)
  t187 = (v7885 + v7883)
  t188 = (v7876 - v7887)
  t189 = (v7905 + v7895)
  t190 = (v7915 + v7903)
  t191 = (v8001 * v4354)
  t192 = (v8017 + v8009)
  t193 = (v8039 + v8031)
  t194 = (v8061 + v8053)
  t195 = (v8003 + v7962)
  t196 = (v8123 + v8115)
  t197 = (v8125 + v5799)
  t198 = extract<63:56>(v2048)
  t199 = extract<55:48>(v2048)
  t200 = extract<47:40>(v2048)
  t201 = extract<39:32>(v2048)
  t202 = extract<31:24>(v2048)
  t203 = extract<23:16>(v2048)
  t204 = extract<15:8>(v2048)
  t205 = extract<63:56>(v2050)
  t206 = extract<55:48>(v2050)
  t207 = extract<47:40>(v2050)
  t208 = extract<39:32>(v2050)
  t209 = extract<31:24>(v2050)
  t210 = extract<23:16>(v2050)
  t211 = extract<15:8>(v2050)
  t212 = extract<63:56>(v2054)
  t213 = extract<55:48>(v2054)
  t214 = extract<47:40>(v2054)
  t215 = extract<39:32>(v2054)
  t216 = extract<31:24>(v2054)
  t217 = extract<23:16>(v2054)
  t218 = extract<15:8>(v2054)
  t219 = extract<63:56>(v2058)
  t220 = extract<55:48>(v2058)
  t221 = extract<47:40>(v2058)
  t222 = extract<39:32>(v2058)
  t223 = extract<31:24>(v2058)
  t224 = extract<23:16>(v2058)
  t225 = extract<15:8>(v2058)
  t226 = extract<63:56>(v2056)
  t227 = extract<55:48>(v2056)
  t228 = extract<47:40>(v2056)
  t229 = extract<39:32>(v2056)
  t230 = extract<31:24>(v2056)
  t231 = extract<23:16>(v2056)
  t232 = extract<15:8>(v2056)
  t233 = extract<63:56>(v2051)
  t234 = extract<55:48>(v2051)
  t235 = extract<47:40>(v2051)
  t236 = extract<39:32>(v2051)
  t237 = extract<31:24>(v2051)
  t238 = extract<23:16>(v2051)
  t239 = extract<15:8>(v2051)
  t240 = extract<63:56>(v2053)
  t241 = extract<55:48>(v2053)
  t242 = extract<47:40>(v2053)
  t243 = extract<39:32>(v2053)
  t244 = extract<31:24>(v2053)
  t245 = extract<23:16>(v2053)
  t246 = extract<15:8>(v2053)
  t247 = extract<63:56>(v2055)
  t248 = extract<55:48>(v2055)
  t249 = extract<47:40>(v2055)
  t250 = extract<39:32>(v2055)
  t251 = extract<31:24>(v2055)
  t252 = extract<23:16>(v2055)
  t253 = extract<15:8>(v2055)
  t254 = extract<63:56>(v2057)
  t255 = extract<55:48>(v2057)
  t256 = extract<47:40>(v2057)
  t257 = extract<39:32>(v2057)
  t258 = extract<31:24>(v2057)
  t259 = extract<23:16>(v2057)
  t260 = extract<15:8>(v2057)
  t261 = extract<63:56>(v2403)
  t262 = extract<55:48>(v2403)
  t263 = extract<47:40>(v2403)
  t264 = extract<39:32>(v2403)
  t265 = extract<31:24>(v2403)
  t266 = extract<23:16>(v2403)
  t267 = extract<15:8>(v2403)
  t268 = extract<63:56>(v2059)
  t269 = extract<55:48>(v2059)
  t270 = extract<47:40>(v2059)
  t271 = extract<39:32>(v2059)
  t272 = extract<31:24>(v2059)
  t273 = extract<23:16>(v2059)
  t274 = extract<15:8>(v2059)
  t275 = extract<63:56>(v2049)
  t276 = extract<55:48>(v2049)
  t277 = extract<47:40>(v2049)
  t278 = extract<39:32>(v2049)
  t279 = extract<31:24>(v2049)
  t280 = extract<23:16>(v2049)
  t281 = extract<15:8>(v2049)
  t282 = extract<63:56>(v3139)
  t283 = extract<55:48>(v3139)
  t284 = extract<47:40>(v3139)
  t285 = extract<39:32>(v3139)
  t286 = extract<31:24>(v3139)
  t287 = extract<23:16>(v3139)
  t288 = extract<15:8>(v3139)
  t289 = extract<63:56>(v3152)
  t290 = extract<55:48>(v3152)
  t291 = extract<47:40>(v3152)
  t292 = extract<39:32>(v3152)
  t293 = extract<31:24>(v3152)
  t294 = extract<23:16>(v3152)
  t295 = extract<15:8>(v3152)
  t296 = extract<63:56>(v3165)
  t297 = extract<55:48>(v3165)
  t298 = extract<47:40>(v3165)
  t299 = extract<39:32>(v3165)
  t300 = extract<31:24>(v3165)
  t301 = extract<23:16>(v3165)
  t302 = extract<15:8>(v3165)
  t303 = extract<63:56>(v3178)
  t304 = extract<55:48>(v3178)
  t305 = extract<47:40>(v3178)
  t306 = extract<39:32>(v3178)
  t307 = extract<31:24>(v3178)
  t308 = extract<23:16>(v3178)
  t309 = extract<15:8>(v3178)
  t310 = extract<63:56>(v3217)
  t311 = extract<55:48>(v3217)
  t312 = extract<47:40>(v3217)
  t313 = extract<39:32>(v3217)
  t314 = extract<31:24>(v3217)
  t315 = extract<23:16>(v3217)
  t316 = extract<15:8>(v3217)
  t317 = extract<63:56>(v3230)
  t318 = extract<55:48>(v3230)
  t319 = extract<47:40>(v3230)
  t320 = extract<39:32>(v3230)
  t321 = extract<31:24>(v3230)
  t322 = extract<23:16>(v3230)
  t323 = extract<15:8>(v3230)
  t324 = extract<63:56>(v3243)
  t325 = extract<55:48>(v3243)
  t326 = extract<47:40>(v3243)
  t327 = extract<39:32>(v3243)
  t328 = extract<31:24>(v3243)
  t329 = extract<23:16>(v3243)
  t330 = extract<15:8>(v3243)
  t331 = extract<63:56>(v3256)
  t332 = extract<55:48>(v3256)
  t333 = extract<47:40>(v3256)
  t334 = extract<39:32>(v3256)
  t335 = extract<31:24>(v3256)
  t336 = extract<23:16>(v3256)
  t337 = extract<15:8>(v3256)
  t338 = extract<63:56>(v3269)
  t339 = extract<55:48>(v3269)
  t340 = extract<47:40>(v3269)
  t341 = extract<39:32>(v3269)
  t342 = extract<31:24>(v3269)
  t343 = extract<23:16>(v3269)
  t344 = extract<15:8>(v3269)
  t345 = extract<63:56>(v3282)
  t346 = extract<55:48>(v3282)
  t347 = extract<47:40>(v3282)
  t348 = extract<39:32>(v3282)
  t349 = extract<31:24>(v3282)
  t350 = extract<23:16>(v3282)
  t351 = extract<15:8>(v3282)
  t352 = extract<63:56>(v4177)
  t353 = extract<55:48>(v4177)
  t354 = extract<47:40>(v4177)
  t355 = extract<39:32>(v4177)
  t356 = extract<31:24>(v4177)
  t357 = extract<23:16>(v4177)
  t358 = extract<15:8>(v4177)
  t359 = (v4283 - v4290)
  t360 = (extract<31:0>(v4309) & extract<31:0>(v4219))
  t361 = extract<63:56>(v4354)
  t362 = extract<55:48>(v4354)
  t363 = extract<47:40>(v4354)
  t364 = extract<39:32>(v4354)
  t365 = extract<31:24>(v4353)
  t366 = extract<23:16>(v4353)
  t367 = extract<15:8>(v4353)
  t368 = extract<63:56>(v4803)
  t369 = extract<55:48>(v4803)
  t370 = extract<47:40>(v4803)
  t371 = extract<39:32>(v4803)
  t372 = extract<31:24>(v4803)
  t373 = extract<23:16>(v4803)
  t374 = extract<15:8>(v4803)
  t375 = extract<63:56>(v5799)
  t376 = extract<55:48>(v5799)
  t377 = extract<47:40>(v5799)
  t378 = extract<39:32>(v5799)
  t379 = extract<31:24>(v5799)
  t380 = extract<23:16>(v5799)
  t381 = extract<15:8>(v5799)
  t382 = extract<63:56>(v7035)
  t383 = extract<55:48>(v7035)
  t384 = extract<47:40>(v7035)
  t385 = extract<39:32>(v7035)
  t386 = extract<31:24>(v7035)
  t387 = extract<23:16>(v7035)
  t388 = extract<15:8>(v7035)
  t389 = extract<63:56>(v6111)
  t390 = extract<55:48>(v6111)
  t391 = extract<47:40>(v6111)
  t392 = extract<39:32>(v6111)
  t393 = extract<31:24>(v6111)
  t394 = extract<23:16>(v6111)
  t395 = extract<15:8>(v6111)
  t396 = extract<63:56>(v6813)
  t397 = extract<55:48>(v6813)
  t398 = extract<47:40>(v6813)
  t399 = extract<39:32>(v6813)
  t400 = extract<31:24>(v6813)
  t401 = extract<23:16>(v6813)
  t402 = extract<15:8>(v6813)
  t403 = extract<63:56>(v7123)
  t404 = extract<55:48>(v7123)
  t405 = extract<47:40>(v7123)
  t406 = extract<39:32>(v7123)
  t407 = extract<31:24>(v7123)
  t408 = extract<23:16>(v7123)
  t409 = extract<15:8>(v7123)
  t410 = extract<63:56>(v7158)
  t411 = extract<55:48>(v7158)
  t412 = extract<47:40>(v7158)
  t413 = extract<39:32>(v7158)
  t414 = extract<31:24>(v7158)
  t415 = extract<23:16>(v7158)
  t416 = extract<15:8>(v7158)
  t417 = (extract<31:0>(v7260) * 0xb44b50ef)
  t418 = extract<63:56>(v7279)
  t419 = extract<55:48>(v7279)
  t420 = extract<47:40>(v7279)
  t421 = extract<39:32>(v7279)
  t422 = extract<31:24>(v7279)
  t423 = extract<23:16>(v7279)
  t424 = extract<15:8>(v7279)
  t425 = extract<63:56>(v7512)
  t426 = extract<55:48>(v7512)
  t427 = extract<47:40>(v7512)
  t428 = extract<39:32>(v7512)
  t429 = extract<31:24>(v7512)
  t430 = extract<23:16>(v7512)
  t431 = extract<15:8>(v7512)
  t432 = extract<63:56>(v7601)
  t433 = extract<55:48>(v7601)
  t434 = extract<47:40>(v7601)
  t435 = extract<39:32>(v7601)
  t436 = extract<31:24>(v7601)
  t437 = extract<23:16>(v7601)
  t438 = extract<15:8>(v7601)
  t439 = extract<63:56>(v7636)
  t440 = extract<55:48>(v7636)
  t441 = extract<47:40>(v7636)
  t442 = extract<39:32>(v7636)
  t443 = extract<31:24>(v7636)
  t444 = extract<23:16>(v7636)
  t445 = extract<15:8>(v7636)
  t446 = extract<63:56>(v7671)
  t447 = extract<55:48>(v7671)
  t448 = extract<47:40>(v7671)
  t449 = extract<39:32>(v7671)
  t450 = extract<31:24>(v7671)
  t451 = extract<23:16>(v7671)
  t452 = extract<15:8>(v7671)
  t453 = extract<63:56>(v7802)
  t454 = extract<55:48>(v7802)
  t455 = extract<47:40>(v7802)
  t456 = extract<39:32>(v7802)
  t457 = extract<31:24>(v7802)
  t458 = extract<23:16>(v7802)
  t459 = extract<15:8>(v7802)
  t460 = extract<63:56>(v7929)
  t461 = extract<55:48>(v7929)
  t462 = extract<47:40>(v7929)
  t463 = extract<39:32>(v7929)
  t464 = extract<31:24>(v7929)
  t465 = extract<23:16>(v7929)
  t466 = extract<15:8>(v7929)
  t467 = extract<7:0>(v8199)
  t468 = (0x2 * extract<7:0>(v8199))
  t469 = (0x3 * extract<7:0>(v8199))
  t470 = (0x4 * extract<7:0>(v8199))
  t471 = (0x5 * extract<7:0>(v8199))
  t472 = (0x6 * extract<7:0>(v8199))
  t473 = (0x7 * extract<7:0>(v8199))
  t474 = (0x8 * extract<7:0>(v8199))
  t475 = (0x9 * extract<7:0>(v8199))
  t476 = (0xa * extract<7:0>(v8199))
  t477 = (0xb * extract<7:0>(v8199))
  t478 = (0xc * extract<7:0>(v8199))
  t479 = (0xd * extract<7:0>(v8199))
  t480 = (0xe * extract<7:0>(v8199))
  t481 = (0xf * extract<7:0>(v8199))
  t482 = (0x10 * extract<7:0>(v8199))
  t483 = (0x11 * extract<7:0>(v8199))
  t484 = (0x12 * extract<7:0>(v8199))
  t485 = (0x13 * extract<7:0>(v8199))
  t486 = (0x14 * extract<7:0>(v8199))
  t487 = (0x15 * extract<7:0>(v8199))
  t488 = (0x16 * extract<7:0>(v8199))
  t489 = (0x17 * extract<7:0>(v8199))
  t490 = (0x18 * extract<7:0>(v8199))
  t491 = (0x19 * extract<7:0>(v8199))
  t492 = (0x1a * extract<7:0>(v8199))
  t493 = (0x1b * extract<7:0>(v8199))
  t494 = (0x1c * extract<7:0>(v8199))
  t495 = (0x1d * extract<7:0>(v8199))
  t496 = (0x1e * extract<7:0>(v8199))
  t497 = (0x1f * extract<7:0>(v8199))
  t498 = (0x20 * extract<7:0>(v8199))
  t499 = (0x21 * extract<7:0>(v8199))
  t500 = (0x22 * extract<7:0>(v8199))
  t501 = (0x23 * extract<7:0>(v8199))
  t502 = (0x24 * extract<7:0>(v8199))
  t503 = (0x25 * extract<7:0>(v8199))
  t504 = (0x26 * extract<7:0>(v8199))
  t505 = (0x27 * extract<7:0>(v8199))
  t506 = (0x28 * extract<7:0>(v8199))
  t507 = (0x29 * extract<7:0>(v8199))
  t508 = (0x2a * extract<7:0>(v8199))
  t509 = (0x2b * extract<7:0>(v8199))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142006e65: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e11cd9: mov rbp, rsp
    rbp = v2770;

    // 0x140e11ce8: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140e11cf0: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x140e11d8b: mov r9, r8
    r9 = v2940;

    // 0x140e11da5: add rdi, rsi
    rdi = v2858;

    // 0x140e11db5: mov r8, r10
    r8 = v2794;

    // 0x140e11dcd: mov r13, r9
    r13 = v2942;

    // 0x140e11de8: mov r15, r9
    r15 = v3040;

    // 0x140e11dfb: sub r8, rsi
    r8 = v3053;

    // 0x140e11e0e: add rdi, rsi
    rdi = v3079;

    // 0x140e11e15: add rdi, r9
    rdi = v3087;

    // 0x140e11e32: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x140e11e3a: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x140e11e43: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x140e11e4c: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x140e11e55: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x140e11e64: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140e11e73: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x140e11e7f: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x140e11e8e: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x140e11e9d: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x140e11eac: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x140e11ebb: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x140e11eca: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x140e11ed9: mov r14, qword ptr [rax + r14]
    r14 = t1;

    // 0x140e11edd: mov rax, r8
    rax = v3191;

    // 0x140e11ee0: sub rax, r14
    rax = t2;

    // 0x140e11ee3: add rsi, rax
    rsi = t3;

    // 0x140e11ef7: sub r8, r14
    r8 = t4;

    // 0x140e11efa: sub r8, rsi
    r8 = v3328;

    // 0x140e11f07: add r9, r8
    r9 = t5;

    // 0x140e11f17: add r8, rax
    r8 = t6;

    // 0x140e11f1a: sub r8, rsi
    r8 = v3363;

    // 0x140e11f1d: lea rax, [rsi + r14]
    rax = v3295;

    // 0x140e11f25: add rax, r9
    rax = v3379;

    // 0x140e11f28: sub r8, r9
    r8 = v3371;

    // 0x140e11f35: add r9, r8
    r9 = t7;

    // 0x140e11f40: add r9, rax
    r9 = v3385;

    // 0x140e11f6f: mov rcx, rax
    rcx = v3453;

    // 0x140e11f92: imul r8, rcx
    r8 = v3482;

    // 0x140e11fad: mov r8, rax
    r8 = v3453;

    // 0x140e11fc0: imul r11, rcx
    r11 = v3564;

    // 0x140e11fdb: mov r8, rax
    r8 = v3453;

    // 0x140e11fee: imul r11, rcx
    r11 = v3624;

    // 0x140e12009: mov r8, rax
    r8 = v3453;

    // 0x140e1201c: imul r15, rcx
    r15 = v3684;

    // 0x140e12033: mov r15, rax
    r15 = v3453;

    // 0x140e1204d: imul r12, rcx
    r12 = v3744;

    // 0x140e12064: mov r12, rax
    r12 = v3453;

    // 0x140e12077: imul r13, rcx
    r13 = v3793;

    // 0x140e1208e: mov r12, rax
    r12 = v3453;

    // 0x140e120a1: imul r13, rcx
    r13 = v3842;

    // 0x140e120cf: imul r12, rcx
    r12 = v3900;

    // 0x140e120ea: mov r12, r14
    r12 = v3295;

    // 0x140e120ed: xor r12, r8
    r12 = t8;

    // 0x140e120f0: imul r12, r8
    r12 = t9;

    // 0x140e120f4: mov rcx, r12
    rcx = v3950;

    // 0x140e120f7: shr rcx, 0x3c
    rcx = t10;

    // 0x140e120fb: mov rax, r12
    rax = v3950;

    // 0x140e120fe: shr rax, 0x20
    rax = t11;

    // 0x140e12102: shr rax, cl
    rax = t12;

    // 0x140e1210f: mov rdx, r14
    rdx = v3295;

    // 0x140e12112: xor rdx, r13
    rdx = t13;

    // 0x140e12115: imul rdx, r13
    rdx = t14;

    // 0x140e12119: mov rcx, rdx
    rcx = v3990;

    // 0x140e1211c: shr rcx, 0x3c
    rcx = t15;

    // 0x140e12120: mov rsi, rdx
    rsi = v3990;

    // 0x140e12123: shr rsi, 0x20
    rsi = t16;

    // 0x140e12127: shr rsi, cl
    rsi = t17;

    // 0x140e1212a: xor rax, r12
    rax = t18;

    // 0x140e1212d: imul rax, r8
    rax = t19;

    // 0x140e12131: mov r8, rax
    r8 = v4026;

    // 0x140e12134: xor rsi, rdx
    rsi = t20;

    // 0x140e12137: imul rsi, r13
    rsi = t21;

    // 0x140e12145: mov r12, r14
    r12 = v3295;

    // 0x140e12148: xor r12, rdx
    r12 = t22;

    // 0x140e1214b: imul r12, rdx
    r12 = t23;

    // 0x140e1214f: mov rcx, r12
    rcx = v4054;

    // 0x140e12152: shr rcx, 0x3c
    rcx = t24;

    // 0x140e12156: mov rax, r12
    rax = v4054;

    // 0x140e12159: shr rax, 0x20
    rax = t25;

    // 0x140e1215d: shr rax, cl
    rax = t26;

    // 0x140e12160: xor rax, r12
    rax = t27;

    // 0x140e12163: imul rax, rdx
    rax = t28;

    // 0x140e12167: xor rax, rsi
    rax = t29;

    // 0x140e12174: mov r12, r14
    r12 = v3295;

    // 0x140e12177: xor r12, rdx
    r12 = t30;

    // 0x140e1217a: imul r12, rdx
    r12 = t31;

    // 0x140e1217e: mov rcx, r12
    rcx = v4112;

    // 0x140e12181: shr rcx, 0x3c
    rcx = t32;

    // 0x140e12185: mov r13, r12
    r13 = v4112;

    // 0x140e12188: shr r13, 0x20
    r13 = t33;

    // 0x140e1218c: shr r13, cl
    r13 = t34;

    // 0x140e12199: xor rcx, rax
    rcx = t35;

    // 0x140e1219c: xor r13, r12
    r13 = t36;

    // 0x140e1219f: imul r13, rdx
    r13 = t37;

    // 0x140e121a3: xor r13, rsi
    r13 = t38;

    // 0x140e121b0: xor rdx, r13
    rdx = t39;

    // 0x140e121b3: xor r8, rsi
    r8 = t40;

    // 0x140e121c7: add rax, r8
    rax = t41;

    // 0x140e121cd: or rdx, rcx
    rdx = t42;

    // 0x140e121d0: sete r12b
    r12 = t43;

    // 0x140e121de: xor r14, rdx
    r14 = t44;

    // 0x140e121e1: imul r14, rdx
    r14 = t45;

    // 0x140e121e5: mov rcx, r14
    rcx = v4230;

    // 0x140e121e8: shr rcx, 0x3c
    rcx = t46;

    // 0x140e121ec: mov r13, r14
    r13 = v4230;

    // 0x140e121ef: shr r13, 0x20
    r13 = t47;

    // 0x140e121f3: shr r13, cl
    r13 = t48;

    // 0x140e12204: xor r13, r14
    r13 = t49;

    // 0x140e12207: imul r13, rdx
    r13 = t50;

    // 0x140e1220b: xor r13, rsi
    r13 = t51;

    // 0x140e1221d: sete dl
    rdx = t52;

    // 0x140e12220: mov r8, rdx
    r8 = v4307;

    // 0x140e1222d: mov r13, qword ptr [rbp - 0x30]
    r13 = v3165;

    // 0x140e12231: mov rsi, r13
    rsi = v4313;

    // 0x140e12234: xor rsi, rdx
    rsi = t53;

    // 0x140e12237: imul rsi, rdx
    rsi = t54;

    // 0x140e1223b: mov rcx, rsi
    rcx = v4324;

    // 0x140e1223e: shr rcx, 0x3c
    rcx = t55;

    // 0x140e12242: mov rdi, rsi
    rdi = v4324;

    // 0x140e12245: shr rdi, 0x20
    rdi = t56;

    // 0x140e12249: shr rdi, cl
    rdi = t57;

    // 0x140e1224c: and r8d, r12d
    r8 = t58;

    // 0x140e12253: xor rdi, rsi
    rdi = t59;

    // 0x140e12256: imul rdi, rdx
    rdi = t60;

    // 0x140e12264: mov r9, r13
    r9 = v4313;

    // 0x140e12267: xor r9, rsi
    r9 = t61;

    // 0x140e1226a: imul r9, rsi
    r9 = t62;

    // 0x140e1226e: mov rcx, r9
    rcx = v4394;

    // 0x140e12271: shr rcx, 0x3c
    rcx = t63;

    // 0x140e12275: mov rdx, r9
    rdx = v4394;

    // 0x140e12278: shr rdx, 0x20
    rdx = t64;

    // 0x140e1227c: shr rdx, cl
    rdx = t65;

    // 0x140e1227f: xor rdx, r9
    rdx = t66;

    // 0x140e12282: imul rdx, rsi
    rdx = t67;

    // 0x140e12286: xor rdi, rdx
    rdi = t68;

    // 0x140e12293: xor rsi, rdi
    rsi = t69;

    // 0x140e122a0: mov r14, r13
    r14 = v4313;

    // 0x140e122a3: xor r14, r9
    r14 = t70;

    // 0x140e122a6: imul r14, r9
    r14 = t71;

    // 0x140e122aa: mov rcx, r14
    rcx = v4461;

    // 0x140e122ad: shr rcx, 0x3c
    rcx = t72;

    // 0x140e122b1: mov rdi, r14
    rdi = v4461;

    // 0x140e122b4: shr rdi, 0x20
    rdi = t73;

    // 0x140e122b8: shr rdi, cl
    rdi = t74;

    // 0x140e122bb: xor rdi, r14
    rdi = t75;

    // 0x140e122be: imul rdi, r9
    rdi = t76;

    // 0x140e122c2: xor rdi, rdx
    rdi = t77;

    // 0x140e122cf: mov r14, r13
    r14 = v4313;

    // 0x140e122d2: xor r14, r9
    r14 = t78;

    // 0x140e122d5: imul r14, r9
    r14 = t79;

    // 0x140e122d9: mov rcx, r14
    rcx = v4519;

    // 0x140e122dc: shr rcx, 0x3c
    rcx = t80;

    // 0x140e122e0: mov r12, r14
    r12 = v4519;

    // 0x140e122e3: shr r12, 0x20
    r12 = t81;

    // 0x140e122e7: shr r12, cl
    r12 = t82;

    // 0x140e122f4: xor rcx, rdi
    rcx = t83;

    // 0x140e122f7: or rcx, rsi
    rcx = t84;

    // 0x140e122fa: xor r12, r14
    r12 = t85;

    // 0x140e122fd: imul r12, r9
    r12 = t86;

    // 0x140e12301: xor r12, rdx
    r12 = t87;

    // 0x140e1230e: xor rdi, r12
    rdi = t88;

    // 0x140e12311: imul rax, r8
    rax = t89;

    // 0x140e12315: mov r14, qword ptr [rbp - 0x48]
    r14 = v2829;

    // 0x140e12329: sub rsi, rax
    rsi = t90;

    // 0x140e1233b: or rdi, rcx
    rdi = t91;

    // 0x140e12348: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3524;

    // 0x140e12361: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3584;

    // 0x140e1237a: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3644;

    // 0x140e123b0: sete r9b
    r9 = t92;

    // 0x140e123be: mov r8, r13
    r8 = v4313;

    // 0x140e123c1: xor r8, rdi
    r8 = t93;

    // 0x140e123c4: imul r8, rdi
    r8 = t94;

    // 0x140e123c8: mov rcx, r8
    rcx = v4741;

    // 0x140e123cb: shr rcx, 0x3c
    rcx = t95;

    // 0x140e123cf: mov r10, r8
    r10 = v4741;

    // 0x140e123d2: shr r10, 0x20
    r10 = t96;

    // 0x140e123d6: shr r10, cl
    r10 = t97;

    // 0x140e123ee: xor r10, r8
    r10 = t98;

    // 0x140e123f1: imul r10, rdi
    r10 = t99;

    // 0x140e123f5: xor r10, rdx
    r10 = t100;

    // 0x140e123ff: add rsi, rax
    rsi = v4591;

    // 0x140e12402: mov rax, r10
    rax = v4803;

    // 0x140e12405: sub rax, rsi
    rax = t101;

    // 0x140e12412: add r14, rax
    r14 = t102;

    // 0x140e12419: add r14, rsi
    r14 = v4821;

    // 0x140e12426: mov rdi, r11
    rdi = v4772;

    // 0x140e12429: xor rdi, rax
    rdi = v4861;

    // 0x140e12430: mov rcx, rdi
    rcx = v4872;

    // 0x140e12437: mov rsi, rdi
    rsi = v4872;

    // 0x140e1244b: mov r9, r11
    r9 = v4772;

    // 0x140e1244e: xor r9, r8
    r9 = v4901;

    // 0x140e12455: mov rcx, r9
    rcx = v4912;

    // 0x140e1245c: mov r10, r9
    r10 = v4912;

    // 0x140e1248e: mov r8, r11
    r8 = v4772;

    // 0x140e12491: xor r8, rdi
    r8 = v4979;

    // 0x140e12498: mov rcx, r8
    rcx = v4990;

    // 0x140e1249f: mov r9, r8
    r9 = v4990;

    // 0x140e124c0: mov rdi, rcx
    rdi = v5039;

    // 0x140e124cd: mov r12, rbx
    r12 = v2796;

    // 0x140e124d0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2942;

    // 0x140e124e0: sub rbx, r14
    rbx = t103;

    // 0x140e12504: mov r8, r11
    r8 = v4772;

    // 0x140e1250e: xor r8, rdi
    r8 = v5117;

    // 0x140e12515: mov rcx, r8
    rcx = v5139;

    // 0x140e1251c: mov r9, r8
    r9 = v5139;

    // 0x140e12551: mov rdx, rcx
    rdx = v5212;

    // 0x140e12562: mov rdi, r11
    rdi = v4772;

    // 0x140e12565: xor rdi, rax
    rdi = v5232;

    // 0x140e1256c: mov rcx, rdi
    rcx = v5243;

    // 0x140e12573: mov r8, rdi
    r8 = v5243;

    // 0x140e1258e: mov rax, r8
    rax = v5283;

    // 0x140e12591: sub rax, r14
    rax = t104;

    // 0x140e12594: sub rax, rbx
    rax = v5303;

    // 0x140e125a1: add rsi, rax
    rsi = t105;

    // 0x140e125ae: mov r8, r13
    r8 = v4313;

    // 0x140e125b1: xor r8, rdi
    r8 = t106;

    // 0x140e125b4: imul r8, rdi
    r8 = t107;

    // 0x140e125b8: mov rcx, r8
    rcx = v5340;

    // 0x140e125bb: shr rcx, 0x3c
    rcx = t108;

    // 0x140e125bf: mov rax, r8
    rax = v5340;

    // 0x140e125c2: shr rax, 0x20
    rax = t109;

    // 0x140e125c6: shr rax, cl
    rax = t110;

    // 0x140e125d3: mov r10, r13
    r10 = v4313;

    // 0x140e125d6: xor r10, r9
    r10 = t111;

    // 0x140e125d9: imul r10, r9
    r10 = t112;

    // 0x140e125dd: mov rcx, r10
    rcx = v5380;

    // 0x140e125e0: shr rcx, 0x3c
    rcx = t113;

    // 0x140e125e4: mov r11, r10
    r11 = v5380;

    // 0x140e125e7: shr r11, 0x20
    r11 = t114;

    // 0x140e125eb: shr r11, cl
    r11 = t115;

    // 0x140e125ee: xor rax, r8
    rax = t116;

    // 0x140e125f1: imul rax, rdi
    rax = t117;

    // 0x140e125f5: xor r11, r10
    r11 = t118;

    // 0x140e125f8: imul r11, r9
    r11 = t119;

    // 0x140e125fc: xor r11, rax
    r11 = t120;

    // 0x140e12609: xor rdi, r11
    rdi = t121;

    // 0x140e12616: mov r9, r13
    r9 = v4313;

    // 0x140e12619: xor r9, r8
    r9 = t122;

    // 0x140e1261c: imul r9, r8
    r9 = t123;

    // 0x140e12620: mov rcx, r9
    rcx = v5458;

    // 0x140e12623: shr rcx, 0x3c
    rcx = t124;

    // 0x140e12627: mov r10, r9
    r10 = v5458;

    // 0x140e1262a: shr r10, 0x20
    r10 = t125;

    // 0x140e1262e: shr r10, cl
    r10 = t126;

    // 0x140e12631: xor r10, r9
    r10 = t127;

    // 0x140e12634: imul r10, r8
    r10 = t128;

    // 0x140e12638: xor r10, rax
    r10 = t129;

    // 0x140e12645: xor r8, r10
    r8 = t130;

    // 0x140e12652: mov r10, r13
    r10 = v4313;

    // 0x140e12655: xor r10, r9
    r10 = t131;

    // 0x140e12658: imul r10, r9
    r10 = t132;

    // 0x140e1265c: mov rcx, r10
    rcx = v5525;

    // 0x140e1265f: shr rcx, 0x3c
    rcx = t133;

    // 0x140e12663: mov r11, r10
    r11 = v5525;

    // 0x140e12666: shr r11, 0x20
    r11 = t134;

    // 0x140e1266a: shr r11, cl
    r11 = t135;

    // 0x140e1266d: or r8, rdi
    r8 = t136;

    // 0x140e12670: xor r11, r10
    r11 = t137;

    // 0x140e12673: imul r11, r9
    r11 = t138;

    // 0x140e12677: xor r11, rax
    r11 = t139;

    // 0x140e12684: xor rcx, r11
    rcx = t140;

    // 0x140e1268e: mov r10, qword ptr [rbp - 0x50]
    r10 = v3042;

    // 0x140e12699: add r11, r14
    r11 = v4853;

    // 0x140e126a6: sub rdi, r11
    rdi = t141;

    // 0x140e126b5: or rcx, r8
    rcx = t142;

    // 0x140e126bd: sete dl
    rdx = t143;

    // 0x140e126cd: xor r13, r8
    r13 = t144;

    // 0x140e126d0: imul r13, r8
    r13 = t145;

    // 0x140e126d4: mov rcx, r13
    rcx = v5667;

    // 0x140e126d7: shr rcx, 0x3c
    rcx = t146;

    // 0x140e126db: mov r10, r13
    r10 = v5667;

    // 0x140e126de: shr r10, 0x20
    r10 = t147;

    // 0x140e126e2: shr r10, cl
    r10 = t148;

    // 0x140e126e5: xor r10, r13
    r10 = t149;

    // 0x140e126e8: imul r10, r8
    r10 = t150;

    // 0x140e126ec: xor r10, rax
    r10 = t151;

    // 0x140e126ef: sub r10, r14
    r10 = t152;

    // 0x140e126f2: sub r10, rbx
    r10 = v5714;

    // 0x140e126f5: sub r10, rsi
    r10 = v5722;

    // 0x140e126f8: sub r10, rdi
    r10 = v5730;

    // 0x140e12705: add rax, r10
    rax = t153;

    // 0x140e12708: add r11, qword ptr [rbp - 0x78]
    r11 = t154;

    // 0x140e1270c: add r11, rdi
    r11 = v5756;

    // 0x140e12713: mov r10, rdx
    r10 = v5651;

    // 0x140e12724: add r11, rcx
    r11 = t155;

    // 0x140e12727: add r11, rax
    r11 = v5791;

    // 0x140e12773: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3139;

    // 0x140e12777: imul rdx, rcx
    rdx = t156;

    // 0x140e1277b: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3230;

    // 0x140e12782: sub rcx, rdi
    rcx = t157;

    // 0x140e12785: mov r8, qword ptr [rbp - 0x68]
    r8 = v4354;

    // 0x140e12789: imul r8, rcx
    r8 = t158;

    // 0x140e1278d: mov r9, qword ptr [rbp - 0x98]
    r9 = v3256;

    // 0x140e12794: xor rbx, r9
    rbx = t159;

    // 0x140e127a1: imul rsi, rbx
    rsi = t160;

    // 0x140e127a5: add rdi, r8
    rdi = t161;

    // 0x140e127a8: sub rbx, rdi
    rbx = t162;

    // 0x140e127b0: add r8, rbx
    r8 = v5887;

    // 0x140e127b3: sub rcx, r8
    rcx = t163;

    // 0x140e127b6: sub rsi, rdi
    rsi = t164;

    // 0x140e127b9: sub rsi, rbx
    rsi = v5942;

    // 0x140e127bc: sub rdx, rdi
    rdx = t165;

    // 0x140e127bf: sub rdx, rbx
    rdx = v5958;

    // 0x140e127c2: xor rax, r9
    rax = t166;

    // 0x140e127c5: sub rax, rdi
    rax = t167;

    // 0x140e127c8: sub rax, rbx
    rax = v5981;

    // 0x140e127cb: add rbx, rdi
    rbx = v5906;

    // 0x140e127d3: sub rdx, rsi
    rdx = v5966;

    // 0x140e127d6: sub rax, rsi
    rax = v5989;

    // 0x140e127d9: sub rcx, rsi
    rcx = v5934;

    // 0x140e127dc: add rbx, rsi
    rbx = v5997;

    // 0x140e127df: or r15, qword ptr [rbp - 0x48]
    r15 = v5212;

    // 0x140e127eb: sub rax, rdx
    rax = v6017;

    // 0x140e127ee: sub rcx, rdx
    rcx = v6025;

    // 0x140e127f1: add rbx, rdx
    rbx = v6033;

    // 0x140e127f9: sub rcx, rax
    rcx = v6071;

    // 0x140e127fc: add rbx, rax
    rbx = v6079;

    // 0x140e12803: add rbx, rcx
    rbx = v6099;

    // 0x140e1280b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3204;

    // 0x140e1280f: mov r11, rcx
    r11 = v6121;

    // 0x140e12815: mov r9, rcx
    r9 = v6121;

    // 0x140e12818: mov rdi, rcx
    rdi = v6121;

    // 0x140e12829: mov rdx, rcx
    rdx = v6150;

    // 0x140e12837: mov rax, r10
    rax = v6163;

    // 0x140e1284c: add rax, rsi
    rax = v6176;

    // 0x140e1284f: mov r15, rax
    r15 = v6191;

    // 0x140e12852: add rax, rdx
    rax = v6156;

    // 0x140e1289d: mov r8, rsi
    r8 = v6218;

    // 0x140e128a8: mov rax, rdi
    rax = v6134;

    // 0x140e12970: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3862;

    // 0x140e129ac: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3152;

    // 0x140e129b0: sub rax, rdx
    rax = t168;

    // 0x140e129b8: sub rcx, rdx
    rcx = t169;

    // 0x140e129bb: sub rcx, rax
    rcx = v6718;

    // 0x140e129be: mov r14, qword ptr [rbp - 0x40]
    r14 = v4774;

    // 0x140e129c6: add rcx, rax
    rcx = v6714;

    // 0x140e129d3: imul rax, rdx
    rax = t170;

    // 0x140e129d7: add rdx, rcx
    rdx = v6704;

    // 0x140e129da: sub rax, rcx
    rax = v6750;

    // 0x140e129dd: mov r10, qword ptr [rbp - 0x28]
    r10 = v6041;

    // 0x140e129e5: add rdx, rax
    rdx = v6754;

    // 0x140e129e8: add rax, rcx
    rax = v6740;

    // 0x140e129eb: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5651;

    // 0x140e129ef: or rsi, qword ptr [rbp - 0x18]
    rsi = v5623;

    // 0x140e129fa: add rax, rdx
    rax = v6776;

    // 0x140e12a0e: mov r13, qword ptr [rbp - 0x110]
    r13 = v2794;

    // 0x140e12a18: mov r8, qword ptr [rbp - 0x118]
    r8 = v2792;

    // 0x140e12a3f: or rcx, r14
    rcx = v6873;

    // 0x140e12a42: imul rcx, r8
    rcx = v6852;

    // 0x140e12a46: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4715;

    // 0x140e12a6b: mov rdi, r8
    rdi = v6852;

    // 0x140e12a71: sub rdi, r11
    rdi = v6944;

    // 0x140e12a77: add rcx, r11
    rcx = v6960;

    // 0x140e12a7e: add rcx, rdi
    rcx = v6968;

    // 0x140e12a81: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3165;

    // 0x140e12a85: sub rdx, r9
    rdx = v6988;

    // 0x140e12a8f: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5188;

    // 0x140e12aa7: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3920;

    // 0x140e12ab6: mov r15, qword ptr [rbp - 0x108]
    r15 = v2673;

    // 0x140e12abd: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5799;

    // 0x140e12ad0: setne al
    rax = t171;

    // 0x140e12ad3: or al, r8b
    rax = t171;

    // 0x140e12ad6: and al, r12b
    rax = t171;

    // 0x140e12adc: or rcx, rsi
    rcx = v7097;

    // 0x140e12adf: mov r11, rsi
    r11 = v6794;

    // 0x140e12ae6: imul rdx, rcx
    rdx = v6990;

    // 0x140e12aea: add rdx, r9
    rdx = v7119;

    // 0x140e12af1: mov rax, qword ptr [rbp - 0x128]
    rax = v3178;

    // 0x140e12af8: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4700;

    // 0x140e12aff: sub rax, rsi
    rax = v7142;

    // 0x140e12b02: imul rax, rcx
    rax = v7146;

    // 0x140e12b06: add rax, rsi
    rax = v7154;

    // 0x140e12b10: mov rdx, r15
    rdx = v7033;

    // 0x140e12b13: mov rax, r14
    rax = v6734;

    // 0x140e12b36: add rsi, r13
    rsi = v6830;

    // 0x140e12b39: mov rax, qword ptr [rbp - 0x138]
    rax = v2975;

    // 0x140e12b40: add rax, rdi
    rax = v7205;

    // 0x140e12b47: add rsi, rax
    rsi = v7197;

    // 0x140e12b4a: sub rdi, rax
    rdi = v7193;

    // 0x140e12b51: add rdi, rsi
    rdi = v7219;

    // 0x140e12b5b: mov rax, qword ptr [rbp - 0x70]
    rax = v3204;

    // 0x140e12b5f: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3217;

    // 0x140e12b66: imul esi, ebx, 0xb44b50ef
    rsi = t172;

    // 0x140e12b6c: sub rax, rsi
    rax = t173;

    // 0x140e12b6f: imul rax, rcx
    rax = v7267;

    // 0x140e12b73: add rax, rsi
    rax = t174;

    // 0x140e12b8b: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3282;

    // 0x140e12b92: mov r13, qword ptr [rbp - 0x10]
    r13 = v6919;

    // 0x140e12b96: sub r13, rsi
    r13 = t175;

    // 0x140e12b99: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4616;

    // 0x140e12ba5: lea r8, [rsi + r13]
    r8 = v7304;

    // 0x140e12ba9: sub rax, r8
    rax = t176;

    // 0x140e12bb6: add r13, rax
    r13 = t177;

    // 0x140e12bc7: add rsi, qword ptr [rbp - 0xe8]
    rsi = t178;

    // 0x140e12bd8: imul r9, qword ptr [rbp - 0x68]
    r9 = t179;

    // 0x140e12be7: add r11, r9
    r11 = t180;

    // 0x140e12bf6: sub r9, r11
    r9 = v7373;

    // 0x140e12c03: add rax, r9
    rax = t181;

    // 0x140e12c06: add rax, 0x3063c
    rax = t182;

    // 0x140e12c14: mov r15, r14
    r15 = v6734;

    // 0x140e12c17: mov rax, rbx
    rax = v7260;

    // 0x140e12c3a: add rbx, rax
    rbx = v7442;

    // 0x140e12c3d: mov rdi, r14
    rdi = v7456;

    // 0x140e12c40: sub rdi, rax
    rdi = t183;

    // 0x140e12c43: add rdi, qword ptr [rbp - 0xd0]
    rdi = v7470;

    // 0x140e12c4a: mov r15, qword ptr [rbp - 0x28]
    r15 = v6041;

    // 0x140e12c52: add rbx, rdi
    rbx = v7460;

    // 0x140e12c55: sub r14, rdi
    r14 = v7456;

    // 0x140e12c5d: add r14, rbx
    r14 = v7492;

    // 0x140e12c6a: mov r10, qword ptr [rbp - 0x140]
    r10 = v3243;

    // 0x140e12c71: mov rax, qword ptr [rbp - 0xf8]
    rax = v4668;

    // 0x140e12c78: sub rax, r10
    rax = t184;

    // 0x140e12c7f: sub rdi, r10
    rdi = t184;

    // 0x140e12c82: sub rdi, rax
    rdi = v7549;

    // 0x140e12c85: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5623;

    // 0x140e12c8d: add rdi, rax
    rdi = v7545;

    // 0x140e12c90: add r10, rdi
    r10 = v7533;

    // 0x140e12c96: mov r14, qword ptr [rbp - 0x38]
    r14 = v5651;

    // 0x140e12c9e: add rdi, r10
    rdi = v7579;

    // 0x140e12ca8: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3256;

    // 0x140e12caf: mov rax, qword ptr [rbp - 0x100]
    rax = v4651;

    // 0x140e12cb6: sub rdi, rax
    rdi = v7620;

    // 0x140e12cb9: imul rdi, rcx
    rdi = v7624;

    // 0x140e12cbd: add rdi, rax
    rdi = v7632;

    // 0x140e12cc7: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3269;

    // 0x140e12cce: mov rax, qword ptr [rbp - 0x58]
    rax = v4685;

    // 0x140e12cd2: sub rdi, rax
    rdi = v7655;

    // 0x140e12cd5: imul rdi, rcx
    rdi = v7659;

    // 0x140e12cd9: add rdi, rax
    rdi = v7667;

    // 0x140e12ce3: mov r12, rdx
    r12 = v7177;

    // 0x140e12ce6: add r8, r13
    r8 = v7333;

    // 0x140e12ce9: add r13, qword ptr [rbp - 0x10]
    r13 = v7318;

    // 0x140e12cf7: mov rax, qword ptr [rbp - 0xa0]
    rax = v3282;

    // 0x140e12cfe: imul rcx, rax
    rcx = t185;

    // 0x140e12d02: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3230;

    // 0x140e12d09: sub rdx, r13
    rdx = v7716;

    // 0x140e12d0c: sub rdx, rax
    rdx = t186;

    // 0x140e12d0f: sub rcx, r13
    rcx = v7712;

    // 0x140e12d16: add r8, rcx
    r8 = v7692;

    // 0x140e12d19: sub rdx, rcx
    rdx = v7726;

    // 0x140e12d1c: add rcx, r13
    rcx = v7700;

    // 0x140e12d23: add r8, rdx
    r8 = v7746;

    // 0x140e12d26: add rcx, rdx
    rcx = v7770;

    // 0x140e12d30: add rcx, r8
    rcx = v7774;

    // 0x140e12d3b: mov rax, qword ptr [rbp - 0x30]
    rax = v7020;

    // 0x140e12d3f: sub rax, rsi
    rax = v7821;

    // 0x140e12d4c: add rcx, rax
    rcx = v7831;

    // 0x140e12d59: add rdx, rsi
    rdx = v7841;

    // 0x140e12d60: add rdx, rcx
    rdx = v7843;

    // 0x140e12d7c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3126;

    // 0x140e12d80: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4177;

    // 0x140e12d87: add rcx, rdx
    rcx = t187;

    // 0x140e12d8a: sub rax, rcx
    rax = t188;

    // 0x140e12d8d: mov rsi, rcx
    rsi = v7887;

    // 0x140e12d9a: add rcx, rax
    rcx = t189;

    // 0x140e12da7: add rax, rsi
    rax = t190;

    // 0x140e12dae: add rax, rcx
    rax = v7917;

    // 0x140e12dcf: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3191;

    // 0x140e12de6: add rcx, rax
    rcx = v7974;

    // 0x140e12dfb: imul rax, qword ptr [rbp - 0x68]
    rax = t191;

    // 0x140e12e00: mov r8, qword ptr [rbp - 0x20]
    r8 = v7425;

    // 0x140e12e04: sub r9, r8
    r9 = v7399;

    // 0x140e12e11: add rcx, r9
    rcx = t192;

    // 0x140e12e18: sub r9, rcx
    r9 = v8009;

    // 0x140e12e25: add rdx, r9
    rdx = t193;

    // 0x140e12e2c: sub r9, rdx
    r9 = v8031;

    // 0x140e12e39: add rsi, r9
    rsi = t194;

    // 0x140e12e40: add rax, rdi
    rax = t195;

    // 0x140e12e43: add rax, r11
    rax = v8075;

    // 0x140e12e46: add rax, r8
    rax = v8083;

    // 0x140e12e49: add rax, rcx
    rax = v8091;

    // 0x140e12e4c: add rax, rdx
    rax = v8099;

    // 0x140e12e4f: add rax, rsi
    rax = v8107;

    // 0x140e12e5c: add rcx, rax
    rcx = t196;

    // 0x140e12e5f: add rcx, qword ptr [rbp - 0x50]
    rcx = t197;

    // 0x140e12e6a: pop rbp
    rbp = v2057;

    // 0x1403a44f0: mov rsp, r12
    rsp = v7690;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6111;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6813;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6980;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7123;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7158;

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
    rax = v7279;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7512;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7601;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7636;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7671;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7802;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a4500: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t198;
    *(uint8_t*)0x7fff001fee4e = t199;
    *(uint8_t*)0x7fff001fee4d = t200;
    *(uint8_t*)0x7fff001fee4c = t201;
    *(uint8_t*)0x7fff001fee4b = t202;
    *(uint8_t*)0x7fff001fee4a = t203;
    *(uint8_t*)0x7fff001fee49 = t204;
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
    *(uint8_t*)0x7fff001fee77 = t205;
    *(uint8_t*)0x7fff001fee76 = t206;
    *(uint8_t*)0x7fff001fee75 = t207;
    *(uint8_t*)0x7fff001fee74 = t208;
    *(uint8_t*)0x7fff001fee73 = t209;
    *(uint8_t*)0x7fff001fee72 = t210;
    *(uint8_t*)0x7fff001fee71 = t211;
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
    *(uint8_t*)0x7fff001fee97 = t212;
    *(uint8_t*)0x7fff001fee96 = t213;
    *(uint8_t*)0x7fff001fee95 = t214;
    *(uint8_t*)0x7fff001fee94 = t215;
    *(uint8_t*)0x7fff001fee93 = t216;
    *(uint8_t*)0x7fff001fee92 = t217;
    *(uint8_t*)0x7fff001fee91 = t218;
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
    *(uint8_t*)0x7fff001feecf = t219;
    *(uint8_t*)0x7fff001feece = t220;
    *(uint8_t*)0x7fff001feecd = t221;
    *(uint8_t*)0x7fff001feecc = t222;
    *(uint8_t*)0x7fff001feecb = t223;
    *(uint8_t*)0x7fff001feeca = t224;
    *(uint8_t*)0x7fff001feec9 = t225;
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
    *(uint8_t*)0x7fff001fee27 = t226;
    *(uint8_t*)0x7fff001fee26 = t227;
    *(uint8_t*)0x7fff001fee25 = t228;
    *(uint8_t*)0x7fff001fee24 = t229;
    *(uint8_t*)0x7fff001fee23 = t230;
    *(uint8_t*)0x7fff001fee22 = t231;
    *(uint8_t*)0x7fff001fee21 = t232;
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
    *(uint8_t*)0x7fff001fef2f = t233;
    *(uint8_t*)0x7fff001fef2e = t234;
    *(uint8_t*)0x7fff001fef2d = t235;
    *(uint8_t*)0x7fff001fef2c = t236;
    *(uint8_t*)0x7fff001fef2b = t237;
    *(uint8_t*)0x7fff001fef2a = t238;
    *(uint8_t*)0x7fff001fef29 = t239;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t240;
    *(uint8_t*)0x7fff001fef3e = t241;
    *(uint8_t*)0x7fff001fef3d = t242;
    *(uint8_t*)0x7fff001fef3c = t243;
    *(uint8_t*)0x7fff001fef3b = t244;
    *(uint8_t*)0x7fff001fef3a = t245;
    *(uint8_t*)0x7fff001fef39 = t246;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t247;
    *(uint8_t*)0x7fff001fef46 = t248;
    *(uint8_t*)0x7fff001fef45 = t249;
    *(uint8_t*)0x7fff001fef44 = t250;
    *(uint8_t*)0x7fff001fef43 = t251;
    *(uint8_t*)0x7fff001fef42 = t252;
    *(uint8_t*)0x7fff001fef41 = t253;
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
    *(uint8_t*)0x7fff001fef67 = t254;
    *(uint8_t*)0x7fff001fef66 = t255;
    *(uint8_t*)0x7fff001fef65 = t256;
    *(uint8_t*)0x7fff001fef64 = t257;
    *(uint8_t*)0x7fff001fef63 = t258;
    *(uint8_t*)0x7fff001fef62 = t259;
    *(uint8_t*)0x7fff001fef61 = t260;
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
    *(uint8_t*)0x7fff001fef97 = t261;
    *(uint8_t*)0x7fff001fef96 = t262;
    *(uint8_t*)0x7fff001fef95 = t263;
    *(uint8_t*)0x7fff001fef94 = t264;
    *(uint8_t*)0x7fff001fef93 = t265;
    *(uint8_t*)0x7fff001fef92 = t266;
    *(uint8_t*)0x7fff001fef91 = t267;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t268;
    *(uint8_t*)0x7fff001fef9e = t269;
    *(uint8_t*)0x7fff001fef9d = t270;
    *(uint8_t*)0x7fff001fef9c = t271;
    *(uint8_t*)0x7fff001fef9b = t272;
    *(uint8_t*)0x7fff001fef9a = t273;
    *(uint8_t*)0x7fff001fef99 = t274;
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
    *(uint8_t*)0x7fff001fefb7 = t275;
    *(uint8_t*)0x7fff001fefb6 = t276;
    *(uint8_t*)0x7fff001fefb5 = t277;
    *(uint8_t*)0x7fff001fefb4 = t278;
    *(uint8_t*)0x7fff001fefb3 = t279;
    *(uint8_t*)0x7fff001fefb2 = t280;
    *(uint8_t*)0x7fff001fefb1 = t281;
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

    // 0x1403d86db: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142006e76: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142006e87: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e11cd8: push rbp
    *(uint8_t*)0x7fff001fee37 = t254;
    *(uint8_t*)0x7fff001fee36 = t255;
    *(uint8_t*)0x7fff001fee35 = t256;
    *(uint8_t*)0x7fff001fee34 = t257;
    *(uint8_t*)0x7fff001fee33 = t258;
    *(uint8_t*)0x7fff001fee32 = t259;
    *(uint8_t*)0x7fff001fee31 = t260;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e11d02: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd975d5ad84969e69;

    // 0x140e11d15: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd975d5ad84969e6a;

    // 0x140e11d25: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x140e11d5e: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2829;

    // 0x140e11d6c: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xc3b0ca31887d1c17;

    // 0x140e11d73: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140e11d84: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xc3b0ca31887d1c18;

    // 0x140e11dbc: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x4a;
    *(uint8_t*)0x7fff001fecfe = 0xd2;
    *(uint8_t*)0x7fff001fecfd = 0x7e;
    *(uint8_t*)0x7fff001fecfc = 0x6e;
    *(uint8_t*)0x7fff001fecfb = 0x93;
    *(uint8_t*)0x7fff001fecfa = 0xbc;
    *(uint8_t*)0x7fff001fecf9 = 0x80;
    *(uint64_t*)0x7fff001fecf8 = v2975;

    // 0x140e11dd0: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2942;

    // 0x140e11de1: cmp rbx, r8
    *(bytes<0>*)<sym> = 0xa4117362bc03592a;

    // 0x140e11e36: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x6a;
    *(uint8_t*)0x7fff001fedbe = 0xe8;
    *(uint8_t*)0x7fff001fedbd = 0x96;
    *(uint8_t*)0x7fff001fedbc = 0xfa;
    *(uint8_t*)0x7fff001fedbb = 0x4b;
    *(uint8_t*)0x7fff001fedba = 0xc6;
    *(uint8_t*)0x7fff001fedb9 = 0x44;
    *(uint64_t*)0x7fff001fedb8 = v3126;

    // 0x140e11e3f: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t282;
    *(uint8_t*)0x7fff001fee0e = t283;
    *(uint8_t*)0x7fff001fee0d = t284;
    *(uint8_t*)0x7fff001fee0c = t285;
    *(uint8_t*)0x7fff001fee0b = t286;
    *(uint8_t*)0x7fff001fee0a = t287;
    *(uint8_t*)0x7fff001fee09 = t288;
    *(uint64_t*)0x7fff001fee08 = v3139;

    // 0x140e11e48: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t289;
    *(uint8_t*)0x7fff001fedd6 = t290;
    *(uint8_t*)0x7fff001fedd5 = t291;
    *(uint8_t*)0x7fff001fedd4 = t292;
    *(uint8_t*)0x7fff001fedd3 = t293;
    *(uint8_t*)0x7fff001fedd2 = t294;
    *(uint8_t*)0x7fff001fedd1 = t295;
    *(uint64_t*)0x7fff001fedd0 = v3152;

    // 0x140e11e51: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t296;
    *(uint8_t*)0x7fff001fee06 = t297;
    *(uint8_t*)0x7fff001fee05 = t298;
    *(uint8_t*)0x7fff001fee04 = t299;
    *(uint8_t*)0x7fff001fee03 = t300;
    *(uint8_t*)0x7fff001fee02 = t301;
    *(uint8_t*)0x7fff001fee01 = t302;
    *(uint64_t*)0x7fff001fee00 = v3165;

    // 0x140e11e5d: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t303;
    *(uint8_t*)0x7fff001fed0e = t304;
    *(uint8_t*)0x7fff001fed0d = t305;
    *(uint8_t*)0x7fff001fed0c = t306;
    *(uint8_t*)0x7fff001fed0b = t307;
    *(uint8_t*)0x7fff001fed0a = t308;
    *(uint8_t*)0x7fff001fed09 = t309;
    *(uint64_t*)0x7fff001fed08 = v3178;

    // 0x140e11e6c: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x3d;
    *(uint64_t*)0x7fff001fece0 = v3191;

    // 0x140e11e7b: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3204;

    // 0x140e11e87: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t310;
    *(uint8_t*)0x7fff001fed06 = t311;
    *(uint8_t*)0x7fff001fed05 = t312;
    *(uint8_t*)0x7fff001fed04 = t313;
    *(uint8_t*)0x7fff001fed03 = t314;
    *(uint8_t*)0x7fff001fed02 = t315;
    *(uint8_t*)0x7fff001fed01 = t316;
    *(uint64_t*)0x7fff001fed00 = v3217;

    // 0x140e11e96: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t317;
    *(uint8_t*)0x7fff001feda6 = t318;
    *(uint8_t*)0x7fff001feda5 = t319;
    *(uint8_t*)0x7fff001feda4 = t320;
    *(uint8_t*)0x7fff001feda3 = t321;
    *(uint8_t*)0x7fff001feda2 = t322;
    *(uint8_t*)0x7fff001feda1 = t323;
    *(uint64_t*)0x7fff001feda0 = v3230;

    // 0x140e11ea5: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t324;
    *(uint8_t*)0x7fff001fecf6 = t325;
    *(uint8_t*)0x7fff001fecf5 = t326;
    *(uint8_t*)0x7fff001fecf4 = t327;
    *(uint8_t*)0x7fff001fecf3 = t328;
    *(uint8_t*)0x7fff001fecf2 = t329;
    *(uint8_t*)0x7fff001fecf1 = t330;
    *(uint64_t*)0x7fff001fecf0 = v3243;

    // 0x140e11eb4: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t331;
    *(uint8_t*)0x7fff001fed9e = t332;
    *(uint8_t*)0x7fff001fed9d = t333;
    *(uint8_t*)0x7fff001fed9c = t334;
    *(uint8_t*)0x7fff001fed9b = t335;
    *(uint8_t*)0x7fff001fed9a = t336;
    *(uint8_t*)0x7fff001fed99 = t337;
    *(uint64_t*)0x7fff001fed98 = v3256;

    // 0x140e11ec3: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t338;
    *(uint8_t*)0x7fff001fecee = t339;
    *(uint8_t*)0x7fff001feced = t340;
    *(uint8_t*)0x7fff001fecec = t341;
    *(uint8_t*)0x7fff001feceb = t342;
    *(uint8_t*)0x7fff001fecea = t343;
    *(uint8_t*)0x7fff001fece9 = t344;
    *(uint64_t*)0x7fff001fece8 = v3269;

    // 0x140e11ed2: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t345;
    *(uint8_t*)0x7fff001fed96 = t346;
    *(uint8_t*)0x7fff001fed95 = t347;
    *(uint8_t*)0x7fff001fed94 = t348;
    *(uint8_t*)0x7fff001fed93 = t349;
    *(uint8_t*)0x7fff001fed92 = t350;
    *(uint8_t*)0x7fff001fed91 = t351;
    *(uint64_t*)0x7fff001fed90 = v3282;

    // 0x140e11f38: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3042;

    // 0x140e11f4d: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v2794;

    // 0x140e11f9c: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3524;

    // 0x140e11fca: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3584;

    // 0x140e11ff8: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3644;

    // 0x140e12039: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x140e120ab: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0xa4;
    *(uint8_t*)0x7fff001fed56 = 0x7;
    *(uint8_t*)0x7fff001fed55 = 0x3f;
    *(uint8_t*)0x7fff001fed54 = 0xae;
    *(uint8_t*)0x7fff001fed53 = 0xe;
    *(uint8_t*)0x7fff001fed52 = 0xfb;
    *(uint8_t*)0x7fff001fed51 = 0x73;
    *(uint64_t*)0x7fff001fed50 = v3862;

    // 0x140e120d9: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x96;
    *(uint8_t*)0x7fff001fed46 = 0x34;
    *(uint8_t*)0x7fff001fed45 = 0xb1;
    *(uint8_t*)0x7fff001fed44 = 0xc;
    *(uint8_t*)0x7fff001fed43 = 0x46;
    *(uint8_t*)0x7fff001fed42 = 0x96;
    *(uint8_t*)0x7fff001fed41 = 0x9d;
    *(uint64_t*)0x7fff001fed40 = v3920;

    // 0x140e121b6: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t352;
    *(uint8_t*)0x7fff001fed16 = t353;
    *(uint8_t*)0x7fff001fed15 = t354;
    *(uint8_t*)0x7fff001fed14 = t355;
    *(uint8_t*)0x7fff001fed13 = t356;
    *(uint8_t*)0x7fff001fed12 = t357;
    *(uint8_t*)0x7fff001fed11 = t358;
    *(uint64_t*)0x7fff001fed10 = v4177;

    // 0x140e12200: mov qword ptr [rcx + rdi], r9
    *(uint8_t*)0x7fff001ff00f = v1039;
    *(uint8_t*)0x7fff001ff00e = v1037;
    *(uint8_t*)0x7fff001ff00d = v1035;
    *(uint8_t*)0x7fff001ff00c = v1033;
    *(uint8_t*)0x7fff001ff00b = v1031;
    *(uint8_t*)0x7fff001ff00a = v1029;
    *(uint8_t*)0x7fff001ff009 = v1027;
    *(uint64_t*)0x7fff001ff008 = v3426;

    // 0x140e1221a: cmp r13, rcx
    *(bytes<0>*)<sym> = t359;

    // 0x140e1224c: and r8d, r12d
    *(bytes<0>*)<sym> = t360;

    // 0x140e1224f: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t361;
    *(uint8_t*)0x7fff001fedce = t362;
    *(uint8_t*)0x7fff001fedcd = t363;
    *(uint8_t*)0x7fff001fedcc = t364;
    *(uint8_t*)0x7fff001fedcb = t365;
    *(uint8_t*)0x7fff001fedca = t366;
    *(uint8_t*)0x7fff001fedc9 = t367;
    *(uint64_t*)0x7fff001fedc8 = v4354;

    // 0x140e12330: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4616;

    // 0x140e12350: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4651;

    // 0x140e12369: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4668;

    // 0x140e12382: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4685;

    // 0x140e12394: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4700;

    // 0x140e123a9: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4715;

    // 0x140e123ea: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4774;

    // 0x140e123f8: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t368;
    *(uint8_t*)0x7fff001fed4e = t369;
    *(uint8_t*)0x7fff001fed4d = t370;
    *(uint8_t*)0x7fff001fed4c = t371;
    *(uint8_t*)0x7fff001fed4b = t372;
    *(uint8_t*)0x7fff001fed4a = t373;
    *(uint8_t*)0x7fff001fed49 = t374;
    *(uint64_t*)0x7fff001fed48 = v4803;

    // 0x140e124c8: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xc;

    // 0x140e124ee: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x3f;
    *(uint8_t*)0x7fff001fed7e = 0x5c;
    *(uint8_t*)0x7fff001fed7d = 0xbd;
    *(uint8_t*)0x7fff001fed7c = 0x7f;
    *(uint8_t*)0x7fff001fed7b = 0xed;
    *(uint8_t*)0x7fff001fed7a = 0xaf;
    *(uint8_t*)0x7fff001fed79 = 0xdf;
    *(uint64_t*)0x7fff001fed78 = v5090;

    // 0x140e12507: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4772;

    // 0x140e1253d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x65;
    *(uint8_t*)0x7fff001fed86 = 0x8;
    *(uint8_t*)0x7fff001fed85 = 0xe6;
    *(uint8_t*)0x7fff001fed84 = 0x6b;
    *(uint8_t*)0x7fff001fed83 = 0xe2;
    *(uint8_t*)0x7fff001fed82 = 0xa0;
    *(uint8_t*)0x7fff001fed81 = 0xb4;
    *(uint64_t*)0x7fff001fed80 = v5188;

    // 0x140e12554: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5212;

    // 0x140e12587: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0xe1;
    *(uint8_t*)0x7fff001fed5e = 0xd4;
    *(uint8_t*)0x7fff001fed5d = 0x49;
    *(uint8_t*)0x7fff001fed5c = 0x84;
    *(uint8_t*)0x7fff001fed5b = 0xe7;
    *(uint8_t*)0x7fff001fed5a = 0x60;
    *(uint8_t*)0x7fff001fed59 = 0xfb;
    *(uint64_t*)0x7fff001fed58 = v5283;

    // 0x140e126ad: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5623;

    // 0x140e12716: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5651;

    // 0x140e1272a: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t375;
    *(uint8_t*)0x7fff001fede6 = t376;
    *(uint8_t*)0x7fff001fede5 = t377;
    *(uint8_t*)0x7fff001fede4 = t378;
    *(uint8_t*)0x7fff001fede3 = t379;
    *(uint8_t*)0x7fff001fede2 = t380;
    *(uint8_t*)0x7fff001fede1 = t381;
    *(uint64_t*)0x7fff001fede0 = v5799;

    // 0x140e12738: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x4b;
    *(uint8_t*)0x7fff001fedae = 0x28;
    *(uint8_t*)0x7fff001fedad = 0x24;
    *(uint8_t*)0x7fff001fedac = 0xf6;
    *(uint8_t*)0x7fff001fedab = 0x3c;
    *(uint8_t*)0x7fff001fedaa = 0xd;
    *(uint8_t*)0x7fff001feda9 = 0x34;
    *(uint64_t*)0x7fff001feda8 = v5063;

    // 0x140e127e3: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6041;

    // 0x140e12845: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6176;

    // 0x140e1288c: mov dword ptr [rbp - 0x7c], edx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x140e12897: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e128c7: cmp qword ptr [rbp - 0xa8], r15
    *(bytes<0>*)<sym> = v6176;

    // 0x140e128f3: cmp rsi, r15
    *(bytes<0>*)<sym> = v6218;

    // 0x140e1291d: cmp r14d, dword ptr [rbp - 0x7c]
    *(bytes<0>*)<sym> = 0x32efe44c;

    // 0x140e1294e: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e12963: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x58512d7;

    // 0x140e12a63: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6919;

    // 0x140e12ab2: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7020;

    // 0x140e12ac1: mov qword ptr [r15], rdi
    *(uint8_t*)0x7fff001fee47 = t382;
    *(uint8_t*)0x7fff001fee46 = t383;
    *(uint8_t*)0x7fff001fee45 = t384;
    *(uint8_t*)0x7fff001fee44 = t385;
    *(uint8_t*)0x7fff001fee43 = t386;
    *(uint8_t*)0x7fff001fee42 = t387;
    *(uint8_t*)0x7fff001fee41 = t388;
    *(uint64_t*)0x7fff001fee40 = v7035;

    // 0x140e12ac4: mov qword ptr [r15 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t389;
    *(uint8_t*)0x7fff001fee4e = t390;
    *(uint8_t*)0x7fff001fee4d = t391;
    *(uint8_t*)0x7fff001fee4c = t392;
    *(uint8_t*)0x7fff001fee4b = t393;
    *(uint8_t*)0x7fff001fee4a = t394;
    *(uint8_t*)0x7fff001fee49 = t395;
    *(uint64_t*)0x7fff001fee48 = v6111;

    // 0x140e12ac8: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t396;
    *(uint8_t*)0x7fff001fee76 = t397;
    *(uint8_t*)0x7fff001fee75 = t398;
    *(uint8_t*)0x7fff001fee74 = t399;
    *(uint8_t*)0x7fff001fee73 = t400;
    *(uint8_t*)0x7fff001fee72 = t401;
    *(uint8_t*)0x7fff001fee71 = t402;
    *(uint64_t*)0x7fff001fee70 = v6813;

    // 0x140e12acc: mov qword ptr [r15 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6980;

    // 0x140e12ae2: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6794;

    // 0x140e12aed: mov qword ptr [r15 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t403;
    *(uint8_t*)0x7fff001fee96 = t404;
    *(uint8_t*)0x7fff001fee95 = t405;
    *(uint8_t*)0x7fff001fee94 = t406;
    *(uint8_t*)0x7fff001fee93 = t407;
    *(uint8_t*)0x7fff001fee92 = t408;
    *(uint8_t*)0x7fff001fee91 = t409;
    *(uint64_t*)0x7fff001fee90 = v7123;

    // 0x140e12b09: mov qword ptr [r15 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t410;
    *(uint8_t*)0x7fff001feece = t411;
    *(uint8_t*)0x7fff001feecd = t412;
    *(uint8_t*)0x7fff001feecc = t413;
    *(uint8_t*)0x7fff001feecb = t414;
    *(uint8_t*)0x7fff001feeca = t415;
    *(uint8_t*)0x7fff001feec9 = t416;
    *(uint64_t*)0x7fff001feec8 = v7158;

    // 0x140e12b54: mov qword ptr [r15 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7239;

    // 0x140e12b66: imul esi, ebx, 0xb44b50ef
    *(bytes<0>*)<sym> = t417;

    // 0x140e12b76: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t418;
    *(uint8_t*)0x7fff001fef36 = t419;
    *(uint8_t*)0x7fff001fef35 = t420;
    *(uint8_t*)0x7fff001fef34 = t421;
    *(uint8_t*)0x7fff001fef33 = t422;
    *(uint8_t*)0x7fff001fef32 = t423;
    *(uint8_t*)0x7fff001fef31 = t424;
    *(uint64_t*)0x7fff001fef30 = v7279;

    // 0x140e12ba1: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7318;

    // 0x140e12c10: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7425;

    // 0x140e12c60: mov qword ptr [rdx + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = t425;
    *(uint8_t*)0x7fff001fef3e = t426;
    *(uint8_t*)0x7fff001fef3d = t427;
    *(uint8_t*)0x7fff001fef3c = t428;
    *(uint8_t*)0x7fff001fef3b = t429;
    *(uint8_t*)0x7fff001fef3a = t430;
    *(uint8_t*)0x7fff001fef39 = t431;
    *(uint64_t*)0x7fff001fef38 = v7512;

    // 0x140e12ca1: mov qword ptr [rdx + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t432;
    *(uint8_t*)0x7fff001fef66 = t433;
    *(uint8_t*)0x7fff001fef65 = t434;
    *(uint8_t*)0x7fff001fef64 = t435;
    *(uint8_t*)0x7fff001fef63 = t436;
    *(uint8_t*)0x7fff001fef62 = t437;
    *(uint8_t*)0x7fff001fef61 = t438;
    *(uint64_t*)0x7fff001fef60 = v7601;

    // 0x140e12cc0: mov qword ptr [rdx + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t439;
    *(uint8_t*)0x7fff001fef96 = t440;
    *(uint8_t*)0x7fff001fef95 = t441;
    *(uint8_t*)0x7fff001fef94 = t442;
    *(uint8_t*)0x7fff001fef93 = t443;
    *(uint8_t*)0x7fff001fef92 = t444;
    *(uint8_t*)0x7fff001fef91 = t445;
    *(uint64_t*)0x7fff001fef90 = v7636;

    // 0x140e12cdc: mov qword ptr [rdx + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t446;
    *(uint8_t*)0x7fff001fef9e = t447;
    *(uint8_t*)0x7fff001fef9d = t448;
    *(uint8_t*)0x7fff001fef9c = t449;
    *(uint8_t*)0x7fff001fef9b = t450;
    *(uint8_t*)0x7fff001fef9a = t451;
    *(uint8_t*)0x7fff001fef99 = t452;
    *(uint64_t*)0x7fff001fef98 = v7671;

    // 0x140e12d33: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t453;
    *(uint8_t*)0x7fff001fefb6 = t454;
    *(uint8_t*)0x7fff001fefb5 = t455;
    *(uint8_t*)0x7fff001fefb4 = t456;
    *(uint8_t*)0x7fff001fefb3 = t457;
    *(uint8_t*)0x7fff001fefb2 = t458;
    *(uint8_t*)0x7fff001fefb1 = t459;
    *(uint64_t*)0x7fff001fefb0 = v7802;

    // 0x140e12d63: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x2a;
    *(uint8_t*)0x7fff001fefde = 0x72;
    *(uint8_t*)0x7fff001fefdd = 0x59;
    *(uint8_t*)0x7fff001fefdc = 0x80;
    *(uint8_t*)0x7fff001fefdb = 0xc3;
    *(uint8_t*)0x7fff001fefda = 0x3e;
    *(uint8_t*)0x7fff001fefd9 = 0xce;
    *(uint64_t*)0x7fff001fefd8 = v7855;

    // 0x140e12db1: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t460;
    *(uint8_t*)0x7fff001fefe6 = t461;
    *(uint8_t*)0x7fff001fefe5 = t462;
    *(uint8_t*)0x7fff001fefe4 = t463;
    *(uint8_t*)0x7fff001fefe3 = t464;
    *(uint8_t*)0x7fff001fefe2 = t465;
    *(uint8_t*)0x7fff001fefe1 = t466;
    *(uint64_t*)0x7fff001fefe0 = v7929;

    // 0x140e12de9: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x46;
    *(uint8_t*)0x7fff001fefe9 = 0xfd;
    *(uint64_t*)0x7fff001fefe8 = v7982;

    // 0x1403a44f3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x44;
    *(uint64_t*)0x7fff001fee38 = 0x1403a44f8;

    // 0x1403a4500: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x45;
    *(uint64_t*)0x7fff001feff8 = 0x1403a4504;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;
```
