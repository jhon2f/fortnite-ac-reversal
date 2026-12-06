# Devirtualized pseudocode — chain driver_1404787a8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404787a8` |
| seed | `0xd8bc948f83645c54` |
| insns_emulated | `3660` |
| expected_insns | `944` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a84` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 937 |
| raw mem_writes | 6362 |
| stmts after lifting | 2149 |
| constant-only writes before fold | 1076 |
| constant-only writes after fold  | 1076 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 501 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a86
```

## CSE common sub-expressions

```
    t1 = (v3856 + v3229)
    t2 = (v3871 - v3863)
    t3 = (v3881 + v3873)
    t4 = concat(extract<63:8>(v3873), 0x1)
    t5 = (v3904 + v3863)
    t6 = (v3943 ^ v3939)
    t7 = (v3945 * v3939)
    t8 = (v3956 >> 0x3c)
    t9 = (v3965 >> 0x20)
   t10 = (v3967 >> (zext<64>(extract<7:0>(v3958)) & 0x3f))
   t11 = (v3974 ^ v3952)
   t12 = (v3990 ^ v3988)
   t13 = (v3992 * v3988)
   t14 = (v4003 >> 0x3c)
   t15 = (v4012 >> 0x20)
   t16 = (v4014 >> (zext<64>(extract<7:0>(v4005)) & 0x3f))
   t17 = (v3981 * v3939)
   t18 = (v4021 ^ v3999)
   t19 = (v4032 * v3988)
   t20 = (v4045 ^ v4043)
   t21 = (v4047 * v4043)
   t22 = (v4058 >> 0x3c)
   t23 = (v4067 >> 0x20)
   t24 = (v4069 >> (zext<64>(extract<7:0>(v4060)) & 0x3f))
   t25 = (v4076 ^ v4054)
   t26 = (v4083 * v4043)
   t27 = (v4090 ^ v4039)
   t28 = (v4101 ^ v4094)
   t29 = (v4125 ^ v4123)
   t30 = (v4127 * v4123)
   t31 = (v4138 >> 0x3c)
   t32 = (v4147 >> 0x20)
   t33 = (v4149 >> (zext<64>(extract<7:0>(v4140)) & 0x3f))
   t34 = (v4156 ^ v4134)
   t35 = (v4163 * v4123)
   t36 = (v4170 ^ v4039)
   t37 = (v4181 ^ v4174)
   t38 = (v4028 ^ v4039)
   t39 = (v4219 + v4201)
   t40 = (v4183 | v4110)
   t41 = concat(0x0, ((v4241 == 1) ? 0x1 : 0x0))
   t42 = (v3941 ^ v4245)
   t43 = (v4247 * v4245)
   t44 = (v4258 >> 0x3c)
   t45 = (v4267 >> 0x20)
   t46 = (v4269 >> (zext<64>(extract<7:0>(v4260)) & 0x3f))
   t47 = (v4276 ^ v4254)
   t48 = (v4283 * v4245)
   t49 = (v4290 ^ v4039)
   t50 = (v4301 ^ v4294)
   t51 = concat(0x0, ((v4308 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v4325)
   t53 = (v4348 ^ v4346)
   t54 = (v4350 * v4346)
   t55 = (v4361 >> 0x3c)
   t56 = (v4370 >> 0x20)
   t57 = (v4372 >> (zext<64>(extract<7:0>(v4363)) & 0x3f))
   t58 = (v4388 ^ v4386)
   t59 = (v4390 * v4386)
   t60 = (v4401 >> 0x3c)
   t61 = (v4410 >> 0x20)
   t62 = (v4412 >> (zext<64>(extract<7:0>(v4403)) & 0x3f))
   t63 = (v4379 ^ v4357)
   t64 = (v4426 * v4346)
   t65 = (v4419 ^ v4397)
   t66 = (v4437 * v4386)
   t67 = (v4444 ^ v4433)
   t68 = (v4455 ^ v4448)
   t69 = (v4479 ^ v4477)
   t70 = (v4481 * v4477)
   t71 = (v4492 >> 0x3c)
   t72 = (v4501 >> 0x20)
   t73 = (v4503 >> (zext<64>(extract<7:0>(v4494)) & 0x3f))
   t74 = (v4510 ^ v4488)
   t75 = (v4517 * v4477)
   t76 = (v4524 ^ v4433)
   t77 = (v4535 ^ v4528)
   t78 = (v4221 * v4333)
   t79 = (v4592 - v4555)
   t80 = (v4606 | v4537)
   t81 = concat(extract<63:8>(v4537), ((v4613 == 1) ? 0x1 : 0x0))
   t82 = (v4619 ^ v4617)
   t83 = (v4621 * v4617)
   t84 = (v4632 >> 0x3c)
   t85 = (v4641 >> 0x20)
   t86 = (v4643 >> (zext<64>(extract<7:0>(v4634)) & 0x3f))
   t87 = (v4650 ^ v4628)
   t88 = (v4657 * v4617)
   t89 = (v4664 ^ v4433)
   t90 = (v4682 ^ v4675)
   t91 = concat(0x0, ((v4689 == 1) ? 0x1 : 0x0))
   t92 = (v3096 ^ v4728)
   t93 = (v4730 * v4728)
   t94 = (v4741 >> 0x3c)
   t95 = (v4750 >> 0x20)
   t96 = (v4752 >> (zext<64>(extract<7:0>(v4743)) & 0x3f))
   t97 = (v4759 ^ v4737)
   t98 = (v4766 * v4728)
   t99 = (v4773 ^ v4433)
  t100 = (v4803 - v4795)
  t101 = (v4813 + v4805)
  t102 = (v5035 - v4869)
  t103 = (v5262 - v4869)
  t104 = (v5280 + v5272)
  t105 = (v5303 * v3229)
  t106 = (v5311 ^ v5309)
  t107 = (v5313 * v5309)
  t108 = (v5324 >> 0x3c)
  t109 = (v5333 >> 0x20)
  t110 = (v5335 >> (zext<64>(extract<7:0>(v5326)) & 0x3f))
  t111 = (v5342 ^ v5320)
  t112 = (v5358 ^ v5356)
  t113 = (v5360 * v5356)
  t114 = (v5371 >> 0x3c)
  t115 = (v5380 >> 0x20)
  t116 = (v5382 >> (zext<64>(extract<7:0>(v5373)) & 0x3f))
  t117 = (v5349 * v5309)
  t118 = (v5389 ^ v5367)
  t119 = (v5400 * v5356)
  t120 = (v5407 ^ v5396)
  t121 = (v5420 ^ v5418)
  t122 = (v5422 * v5418)
  t123 = (v5433 >> 0x3c)
  t124 = (v5442 >> 0x20)
  t125 = (v5444 >> (zext<64>(extract<7:0>(v5435)) & 0x3f))
  t126 = (v5458 ^ v5411)
  t127 = (v5451 ^ v5429)
  t128 = (v5467 * v5418)
  t129 = (v5474 ^ v5396)
  t130 = (v5485 ^ v5478)
  t131 = (v5519 - v5511)
  t132 = (v5487 | v5460)
  t133 = concat(extract<63:8>(v5546), ((v5551 == 1) ? 0x1 : 0x0))
  t134 = concat(extract<63:8>(v5546), 0x0)
  t135 = (v5564 ^ v5562)
  t136 = (v5566 * v5562)
  t137 = (v5577 >> 0x3c)
  t138 = (v5586 >> 0x20)
  t139 = (v5588 >> (zext<64>(extract<7:0>(v5579)) & 0x3f))
  t140 = (v5595 ^ v5573)
  t141 = (v5602 * v5562)
  t142 = (v5609 ^ v5396)
  t143 = concat(0x0, ((v5628 == 1) ? 0x1 : 0x0))
  t144 = (v5647 ^ v5645)
  t145 = (v5649 * v5645)
  t146 = (v5660 >> 0x3c)
  t147 = (v5669 >> 0x20)
  t148 = (v5671 >> (zext<64>(extract<7:0>(v5662)) & 0x3f))
  t149 = (v5678 ^ v5656)
  t150 = (v5685 * v5645)
  t151 = (v5692 ^ v5396)
  t152 = (v5696 - v4869)
  t153 = (v5735 + v5727)
  t154 = (v5745 + v3136)
  t155 = (v5755 + v5778)
  t156 = (v5844 * v5846)
  t157 = (v5852 * v4326)
  t158 = (v5848 - v5864)
  t159 = -(v5864)
  t160 = (v5938 - v5864)
  t161 = (v6033 | v4103)
  t162 = (v6044 - v6042)
  t163 = (v6035 | v4183)
  t164 = concat(0x0, ((v6072 == 0) ? 0x1 : 0x0))
  t165 = (v6076 | v4457)
  t166 = (v6078 | v4537)
  t167 = concat(extract<63:8>(v4869), ((v6090 == 0) ? 0x1 : 0x0))
  t168 = concat(extract<63:8>(v4869), (((v6090 == 0) ? 0x1 : 0x0) | 0x1))
  t169 = concat(extract<63:8>(v4869), ((((v6090 == 0) ? 0x1 : 0x0) | 0x1) & 0x23))
  t170 = zext<?>(v6109)
  t171 = concat(extract<63:8>(v6112), (v6108 & ((v6072 == 0) ? 0x1 : 0x0)))
  t172 = zext<?>(v6122)
  t173 = (v6125 * v6046)
  t174 = (v6138 - v6042)
  t175 = (v6042 + v6132)
  t176 = (v6145 - v6132)
  t177 = (v6169 + v6161)
  t178 = concat(extract<63:8>(v6185), 0x1)
  t179 = (v6384 * v6377)
  t180 = (v6390 + v6386)
  t181 = (v6392 * v6193)
  t182 = (v6530 * v6520)
  t183 = (v6574 & v6572)
  t184 = (v6562 & v6572)
  t185 = (v6590 >> 0x28)
  t186 = zext<?>(v6608)
  t187 = zext<?>(v6624)
  t188 = zext<?>(v6648)
  t189 = (v6649 << 0x28)
  t190 = -(v6541)
  t191 = (v6664 + v6657)
  t192 = (v6688 * v6551)
  t193 = (v6690 - v6541)
  t194 = (v6821 * v6863)
  t195 = (v6829 - v6865)
  t196 = (v6837 - v6865)
  t197 = (v6847 - v6865)
  t198 = (v6855 - v6865)
  t199 = (v6865 + v6745)
  t200 = (v7001 + v6993)
  t201 = (v6686 * v6551)
  t202 = (v7067 * v7065)
  t203 = (v7096 * v7098)
  t204 = (v7104 * v7098)
  t205 = (v7112 * v6863)
  t206 = (v7106 - v7124)
  t207 = -(v7146)
  t208 = (v5305 - v7124)
  t209 = (v7229 - v7231)
  t210 = (v7253 - v7245)
  t211 = (v7263 + v7255)
  t212 = (v7277 - v7245)
  t213 = (v7295 + v7287)
  t214 = (v7245 + v3136)
  t215 = (v7321 + v7313)
  t216 = (v7356 * v6863)
  t217 = (v7368 * v6863)
  t218 = (v7374 + v7370)
  t219 = (v7396 + v7388)
  t220 = (v7418 + v7410)
  t221 = (v7440 + v7432)
  t222 = (v7462 + v7454)
  t223 = (v7364 + v3201)
  t224 = (v7524 + v7516)
  t225 = (v7526 + v5788)
  t226 = (v7710 * v7708)
  t227 = (v7716 >> 0x20)
  t228 = (v7725 >> 0x3c)
  t229 = (v7718 >> (zext<64>(extract<7:0>(v7727)) & 0x3f))
  t230 = (v7734 ^ v7712)
  t231 = (v7743 * v7708)
  t232 = (v7750 ^ v7704)
  t233 = (v7706 << 0x30)
  t234 = (v7761 | v7600)
  t235 = (v7775 * v7754)
  t236 = -(v7777)
  t237 = (v7793 * v7754)
  t238 = (v7799 ^ v7704)
  t239 = (v7801 ^ v7795)
  t240 = (v7815 * v7754)
  t241 = (v7821 - v7817)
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
  t326 = extract<63:56>(v3149)
  t327 = extract<55:48>(v3149)
  t328 = extract<47:40>(v3149)
  t329 = extract<39:32>(v3149)
  t330 = extract<31:24>(v3149)
  t331 = extract<23:16>(v3149)
  t332 = extract<15:8>(v3149)
  t333 = extract<63:56>(v3162)
  t334 = extract<55:48>(v3162)
  t335 = extract<47:40>(v3162)
  t336 = extract<39:32>(v3162)
  t337 = extract<31:24>(v3162)
  t338 = extract<23:16>(v3162)
  t339 = extract<15:8>(v3162)
  t340 = extract<63:56>(v3188)
  t341 = extract<55:48>(v3188)
  t342 = extract<47:40>(v3188)
  t343 = extract<39:32>(v3188)
  t344 = extract<31:24>(v3188)
  t345 = extract<23:16>(v3188)
  t346 = extract<15:8>(v3188)
  t347 = extract<63:56>(v3203)
  t348 = extract<55:48>(v3203)
  t349 = extract<47:40>(v3203)
  t350 = extract<39:32>(v3203)
  t351 = extract<31:24>(v3203)
  t352 = extract<23:16>(v3203)
  t353 = extract<15:8>(v3203)
  t354 = extract<63:56>(v3216)
  t355 = extract<55:48>(v3216)
  t356 = extract<47:40>(v3216)
  t357 = extract<39:32>(v3216)
  t358 = extract<31:24>(v3216)
  t359 = extract<23:16>(v3216)
  t360 = extract<15:8>(v3216)
  t361 = extract<63:56>(v3229)
  t362 = extract<55:48>(v3229)
  t363 = extract<47:40>(v3229)
  t364 = extract<39:32>(v3229)
  t365 = extract<31:24>(v3229)
  t366 = extract<23:16>(v3229)
  t367 = extract<15:8>(v3229)
  t368 = extract<63:56>(v3242)
  t369 = extract<55:48>(v3242)
  t370 = extract<47:40>(v3242)
  t371 = extract<39:32>(v3242)
  t372 = extract<31:24>(v3242)
  t373 = extract<23:16>(v3242)
  t374 = extract<15:8>(v3242)
  t375 = extract<63:56>(v3255)
  t376 = extract<55:48>(v3255)
  t377 = extract<47:40>(v3255)
  t378 = extract<39:32>(v3255)
  t379 = extract<31:24>(v3255)
  t380 = extract<23:16>(v3255)
  t381 = extract<15:8>(v3255)
  t382 = extract<63:56>(v4103)
  t383 = extract<55:48>(v4103)
  t384 = extract<47:40>(v4103)
  t385 = extract<39:32>(v4103)
  t386 = extract<31:24>(v4103)
  t387 = extract<23:16>(v4103)
  t388 = extract<15:8>(v4103)
  t389 = extract<63:56>(v4183)
  t390 = extract<55:48>(v4183)
  t391 = extract<47:40>(v4183)
  t392 = extract<39:32>(v4183)
  t393 = extract<31:24>(v4183)
  t394 = extract<23:16>(v4183)
  t395 = extract<15:8>(v4183)
  t396 = extract<63:56>(v4201)
  t397 = extract<55:48>(v4201)
  t398 = extract<47:40>(v4201)
  t399 = extract<39:32>(v4201)
  t400 = extract<31:24>(v4201)
  t401 = extract<23:16>(v4201)
  t402 = extract<15:8>(v4201)
  t403 = extract<63:56>(v4303)
  t404 = extract<55:48>(v4303)
  t405 = extract<47:40>(v4303)
  t406 = extract<39:32>(v4303)
  t407 = extract<31:24>(v4303)
  t408 = extract<23:16>(v4303)
  t409 = extract<15:8>(v4303)
  t410 = (extract<31:0>(v4323) & extract<31:0>(v4243))
  t411 = extract<63:56>(v4326)
  t412 = extract<55:48>(v4326)
  t413 = extract<47:40>(v4326)
  t414 = extract<39:32>(v4326)
  t415 = extract<31:24>(v4325)
  t416 = extract<23:16>(v4325)
  t417 = extract<15:8>(v4325)
  t418 = extract<63:56>(v4457)
  t419 = extract<55:48>(v4457)
  t420 = extract<47:40>(v4457)
  t421 = extract<39:32>(v4457)
  t422 = extract<31:24>(v4457)
  t423 = extract<23:16>(v4457)
  t424 = extract<15:8>(v4457)
  t425 = extract<63:56>(v4537)
  t426 = extract<55:48>(v4537)
  t427 = extract<47:40>(v4537)
  t428 = extract<39:32>(v4537)
  t429 = extract<31:24>(v4537)
  t430 = extract<23:16>(v4537)
  t431 = extract<15:8>(v4537)
  t432 = extract<63:56>(v4684)
  t433 = extract<55:48>(v4684)
  t434 = extract<47:40>(v4684)
  t435 = extract<39:32>(v4684)
  t436 = extract<31:24>(v4684)
  t437 = extract<23:16>(v4684)
  t438 = extract<15:8>(v4684)
  t439 = extract<63:56>(v4777)
  t440 = extract<55:48>(v4777)
  t441 = extract<47:40>(v4777)
  t442 = extract<39:32>(v4777)
  t443 = extract<31:24>(v4777)
  t444 = extract<23:16>(v4777)
  t445 = extract<15:8>(v4777)
  t446 = (v5613 - v5620)
  t447 = extract<63:56>(v5788)
  t448 = extract<55:48>(v5788)
  t449 = extract<47:40>(v5788)
  t450 = extract<39:32>(v5788)
  t451 = extract<31:24>(v5788)
  t452 = extract<23:16>(v5788)
  t453 = extract<15:8>(v5788)
  t454 = ((((v6090 == 0) ? 0x1 : 0x0) | 0x1) & 0x23)
  t455 = zext<?>(v6108)
  t456 = (v6108 & ((v6072 == 0) ? 0x1 : 0x0))
  t457 = zext<?>(v6121)
  t458 = extract<63:56>(v6247)
  t459 = extract<55:48>(v6247)
  t460 = extract<47:40>(v6247)
  t461 = extract<39:32>(v6247)
  t462 = extract<31:24>(v6247)
  t463 = extract<23:16>(v6247)
  t464 = extract<15:8>(v6247)
  t465 = extract<63:56>(v6025)
  t466 = extract<55:48>(v6025)
  t467 = extract<47:40>(v6025)
  t468 = extract<39:32>(v6025)
  t469 = extract<31:24>(v6025)
  t470 = extract<23:16>(v6025)
  t471 = extract<15:8>(v6025)
  t472 = extract<63:56>(v6185)
  t473 = extract<55:48>(v6185)
  t474 = extract<47:40>(v6185)
  t475 = extract<39:32>(v6185)
  t476 = extract<31:24>(v6185)
  t477 = extract<23:16>(v6185)
  t478 = extract<15:8>(v6185)
  t479 = extract<63:56>(v6400)
  t480 = extract<55:48>(v6400)
  t481 = extract<47:40>(v6400)
  t482 = extract<39:32>(v6400)
  t483 = extract<31:24>(v6400)
  t484 = extract<23:16>(v6400)
  t485 = extract<15:8>(v6400)
  t486 = extract<31:0>(v6592)
  t487 = (v6583 - v6576)
  t488 = (extract<31:0>(v6592) + zext<?>(v6618))
  t489 = (v6624 - (v6608 + zext<?>(v6642)))
  t490 = extract<63:56>(v6722)
  t491 = extract<55:48>(v6722)
  t492 = extract<47:40>(v6722)
  t493 = extract<39:32>(v6722)
  t494 = extract<31:24>(v6722)
  t495 = extract<23:16>(v6722)
  t496 = extract<15:8>(v6722)
  t497 = extract<63:56>(v7017)
  t498 = extract<55:48>(v7017)
  t499 = extract<47:40>(v7017)
  t500 = extract<39:32>(v7017)
  t501 = extract<31:24>(v7017)
  t502 = extract<23:16>(v7017)
  t503 = extract<15:8>(v7017)
  t504 = extract<63:56>(v7046)
  t505 = extract<55:48>(v7046)
  t506 = extract<47:40>(v7046)
  t507 = extract<39:32>(v7046)
  t508 = extract<31:24>(v7046)
  t509 = extract<23:16>(v7046)
  t510 = extract<15:8>(v7046)
  t511 = extract<63:56>(v7077)
  t512 = extract<55:48>(v7077)
  t513 = extract<47:40>(v7077)
  t514 = extract<39:32>(v7077)
  t515 = extract<31:24>(v7077)
  t516 = extract<23:16>(v7077)
  t517 = extract<15:8>(v7077)
  t518 = extract<63:56>(v7210)
  t519 = extract<55:48>(v7210)
  t520 = extract<47:40>(v7210)
  t521 = extract<39:32>(v7210)
  t522 = extract<31:24>(v7210)
  t523 = extract<23:16>(v7210)
  t524 = extract<15:8>(v7210)
  t525 = extract<63:56>(v7337)
  t526 = extract<55:48>(v7337)
  t527 = extract<47:40>(v7337)
  t528 = extract<39:32>(v7337)
  t529 = extract<31:24>(v7337)
  t530 = extract<23:16>(v7337)
  t531 = extract<15:8>(v7337)
  t532 = extract<63:56>(v7582)
  t533 = extract<55:48>(v7582)
  t534 = extract<47:40>(v7582)
  t535 = extract<39:32>(v7582)
  t536 = extract<31:24>(v7582)
  t537 = extract<23:16>(v7582)
  t538 = extract<15:8>(v7582)
  t539 = extract<63:56>(v7590)
  t540 = extract<55:48>(v7590)
  t541 = extract<47:40>(v7590)
  t542 = extract<39:32>(v7590)
  t543 = extract<31:24>(v7590)
  t544 = extract<23:16>(v7590)
  t545 = extract<15:8>(v7590)
  t546 = extract<63:56>(v7622)
  t547 = extract<55:48>(v7622)
  t548 = extract<47:40>(v7622)
  t549 = extract<39:32>(v7622)
  t550 = extract<31:24>(v7622)
  t551 = extract<23:16>(v7622)
  t552 = extract<15:8>(v7622)
  t553 = extract<63:56>(v7620)
  t554 = extract<55:48>(v7620)
  t555 = extract<47:40>(v7620)
  t556 = extract<39:32>(v7620)
  t557 = extract<31:24>(v7620)
  t558 = extract<23:16>(v7620)
  t559 = extract<15:8>(v7620)
  t560 = extract<7:0>(v7768)
  t561 = (0x2 * extract<7:0>(v7768))
  t562 = (0x3 * extract<7:0>(v7768))
  t563 = (0x4 * extract<7:0>(v7768))
  t564 = (0x5 * extract<7:0>(v7768))
  t565 = (0x6 * extract<7:0>(v7768))
  t566 = (0x7 * extract<7:0>(v7768))
  t567 = (0x8 * extract<7:0>(v7768))
  t568 = (0x9 * extract<7:0>(v7768))
  t569 = (0xa * extract<7:0>(v7768))
  t570 = (0xb * extract<7:0>(v7768))
  t571 = (0xc * extract<7:0>(v7768))
  t572 = (0xd * extract<7:0>(v7768))
  t573 = (0xe * extract<7:0>(v7768))
  t574 = (0xf * extract<7:0>(v7768))
  t575 = (0x10 * extract<7:0>(v7768))
  t576 = (0x11 * extract<7:0>(v7768))
  t577 = (0x12 * extract<7:0>(v7768))
  t578 = (0x13 * extract<7:0>(v7768))
  t579 = (0x14 * extract<7:0>(v7768))
  t580 = (0x15 * extract<7:0>(v7768))
  t581 = (0x16 * extract<7:0>(v7768))
  t582 = (0x17 * extract<7:0>(v7768))
  t583 = (0x18 * extract<7:0>(v7768))
  t584 = (0x19 * extract<7:0>(v7768))
  t585 = (0x1a * extract<7:0>(v7768))
  t586 = (0x1b * extract<7:0>(v7768))
  t587 = (0x1c * extract<7:0>(v7768))
  t588 = (0x1d * extract<7:0>(v7768))
  t589 = (0x1e * extract<7:0>(v7768))
  t590 = (0x1f * extract<7:0>(v7768))
  t591 = (0x20 * extract<7:0>(v7768))
  t592 = (0x21 * extract<7:0>(v7768))
  t593 = (0x22 * extract<7:0>(v7768))
  t594 = (0x23 * extract<7:0>(v7768))
  t595 = (0x24 * extract<7:0>(v7768))
  t596 = (0x25 * extract<7:0>(v7768))
  t597 = (0x26 * extract<7:0>(v7768))
  t598 = (0x27 * extract<7:0>(v7768))
  t599 = (0x28 * extract<7:0>(v7768))
  t600 = (0x29 * extract<7:0>(v7768))
  t601 = (0x2a * extract<7:0>(v7768))
  t602 = (0x2b * extract<7:0>(v7768))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400a75d3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b5cfe1: mov rbp, rsp
    rbp = v2770;

    // 0x141b5cfeb: mov r13, r12
    r13 = v2673;

    // 0x141b5cfee: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x141b5cff6: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141b5d02f: mov rax, rdi
    rax = v2838;

    // 0x141b5d039: mov rcx, rdi
    rcx = v2842;

    // 0x141b5d03c: mov r15, rdi
    r15 = v2842;

    // 0x141b5d046: mov r8, rcx
    r8 = v2848;

    // 0x141b5d096: add rdi, rsi
    rdi = v2800;

    // 0x141b5d099: mov rsi, rdx
    rsi = v2926;

    // 0x141b5d0d4: sub rsi, r8
    rsi = v3004;

    // 0x141b5d0e7: add rdi, r8
    rdi = v3030;

    // 0x141b5d0ea: mov rsi, qword ptr [r13 + 0xf0]
    rsi = v2406;

    // 0x141b5d0f9: add rdi, r9
    rdi = v3038;

    // 0x141b5d106: sub r8, rsi
    r8 = v3071;

    // 0x141b5d10d: mov rdx, qword ptr [r13 + 0x158]
    rdx = v2059;

    // 0x141b5d114: mov r9, rdx
    r9 = v3096;

    // 0x141b5d117: sub r9, rsi
    r9 = v3098;

    // 0x141b5d11a: sub r9, r8
    r9 = v3100;

    // 0x141b5d11d: add r8, rsi
    r8 = v3046;

    // 0x141b5d124: add r9, r8
    r9 = v3116;

    // 0x141b5d127: mov rsi, qword ptr [r13]
    rsi = v2710;

    // 0x141b5d132: mov rsi, qword ptr [r13 + 8]
    rsi = v2048;

    // 0x141b5d13a: mov rsi, qword ptr [r13 + 0x30]
    rsi = v2050;

    // 0x141b5d150: mov rsi, qword ptr [r13 + 0x88]
    rsi = v2058;

    // 0x141b5d15b: mov rsi, qword ptr [r13 + 0xc0]
    rsi = v2390;

    // 0x141b5d162: mov r8, qword ptr [r13 + 0xe8]
    r8 = v2051;

    // 0x141b5d170: mov r8, qword ptr [r13 + 0xf8]
    r8 = v2053;

    // 0x141b5d17e: mov r8, qword ptr [r13 + 0x100]
    r8 = v2055;

    // 0x141b5d189: mov r8, qword ptr [r13 + 0x150]
    r8 = v2403;

    // 0x141b5d197: mov r8, qword ptr [r13 + 0x170]
    r8 = v2049;

    // 0x141b5d1c0: mov rdi, r15
    rdi = v2846;

    // 0x141b5d1c6: mov rbx, rdi
    rbx = v3292;

    // 0x141b5d1d9: mov rbx, r9
    rbx = v3312;

    // 0x141b5d1f0: sub r14, rbx
    r14 = v3335;

    // 0x141b5d200: sub r9, rbx
    r9 = v3312;

    // 0x141b5d206: add r8, rbx
    r8 = v3369;

    // 0x141b5d20d: sub r9, r15
    r9 = v3361;

    // 0x141b5d210: add r8, r15
    r8 = v3377;

    // 0x141b5d217: add r8, r9
    r8 = v3397;

    // 0x141b5d249: mov rdi, r9
    rdi = v3451;

    // 0x141b5d260: sub r14, rdi
    r14 = v3474;

    // 0x141b5d270: sub r9, rdi
    r9 = v3451;

    // 0x141b5d27d: add r8, rdi
    r8 = v3508;

    // 0x141b5d284: sub r9, r15
    r9 = v3500;

    // 0x141b5d287: add r8, r15
    r8 = v3527;

    // 0x141b5d28e: add r8, r9
    r8 = v3547;

    // 0x141b5d2c7: mov rbx, rax
    rbx = v2840;

    // 0x141b5d2ca: add rdi, r8
    rdi = v3584;

    // 0x141b5d2fe: sub rcx, r8
    rcx = v3663;

    // 0x141b5d312: add rdi, r8
    rdi = v3689;

    // 0x141b5d31d: add rdi, r9
    rdi = v3697;

    // 0x141b5d35e: sub r8, r9
    r8 = v3777;

    // 0x141b5d371: add rcx, r9
    rcx = v3803;

    // 0x141b5d385: add r8, r14
    r8 = v3821;

    // 0x141b5d3a3: add rcx, qword ptr [rbp - 0x38]
    rcx = t1;

    // 0x141b5d3ae: sub rax, rcx
    rax = t2;

    // 0x141b5d3bb: add rdi, rax
    rdi = t3;

    // 0x141b5d3be: mov al, byte ptr [rbp - 1]
    rax = t4;

    // 0x141b5d3c1: or al, r11b
    rax = t4;

    // 0x141b5d3c4: mov r12, r11
    r12 = v2922;

    // 0x141b5d3ca: imul rdi, rax
    rdi = v3883;

    // 0x141b5d3ce: add rdi, rcx
    rdi = t5;

    // 0x141b5d3fe: mov r14, qword ptr [rbp - 0x20]
    r14 = v3188;

    // 0x141b5d402: mov rdi, r14
    rdi = v3941;

    // 0x141b5d405: xor rdi, rax
    rdi = t6;

    // 0x141b5d408: imul rdi, rax
    rdi = t7;

    // 0x141b5d40c: mov rcx, rdi
    rcx = v3952;

    // 0x141b5d40f: shr rcx, 0x3c
    rcx = t8;

    // 0x141b5d413: mov rsi, rdi
    rsi = v3952;

    // 0x141b5d416: shr rsi, 0x20
    rsi = t9;

    // 0x141b5d41a: shr rsi, cl
    rsi = t10;

    // 0x141b5d41d: xor rsi, rdi
    rsi = t11;

    // 0x141b5d42a: mov r9, r14
    r9 = v3941;

    // 0x141b5d42d: xor r9, r8
    r9 = t12;

    // 0x141b5d430: imul r9, r8
    r9 = t13;

    // 0x141b5d434: mov rcx, r9
    rcx = v3999;

    // 0x141b5d437: shr rcx, 0x3c
    rcx = t14;

    // 0x141b5d43b: mov rdi, r9
    rdi = v3999;

    // 0x141b5d43e: shr rdi, 0x20
    rdi = t15;

    // 0x141b5d442: shr rdi, cl
    rdi = t16;

    // 0x141b5d445: imul rsi, rax
    rsi = t17;

    // 0x141b5d449: xor rdi, r9
    rdi = t18;

    // 0x141b5d44c: imul rdi, r8
    rdi = t19;

    // 0x141b5d45a: mov r8, r14
    r8 = v3941;

    // 0x141b5d45d: xor r8, rax
    r8 = t20;

    // 0x141b5d460: imul r8, rax
    r8 = t21;

    // 0x141b5d464: mov rcx, r8
    rcx = v4054;

    // 0x141b5d467: shr rcx, 0x3c
    rcx = t22;

    // 0x141b5d46b: mov r9, r8
    r9 = v4054;

    // 0x141b5d46e: shr r9, 0x20
    r9 = t23;

    // 0x141b5d472: shr r9, cl
    r9 = t24;

    // 0x141b5d475: xor r9, r8
    r9 = t25;

    // 0x141b5d478: imul r9, rax
    r9 = t26;

    // 0x141b5d47c: xor r9, rdi
    r9 = t27;

    // 0x141b5d489: xor rax, r9
    rax = t28;

    // 0x141b5d48c: mov r11, rax
    r11 = v4103;

    // 0x141b5d4a0: mov r8, r14
    r8 = v3941;

    // 0x141b5d4a3: xor r8, rax
    r8 = t29;

    // 0x141b5d4a6: imul r8, rax
    r8 = t30;

    // 0x141b5d4aa: mov rcx, r8
    rcx = v4134;

    // 0x141b5d4ad: shr rcx, 0x3c
    rcx = t31;

    // 0x141b5d4b1: mov r9, r8
    r9 = v4134;

    // 0x141b5d4b4: shr r9, 0x20
    r9 = t32;

    // 0x141b5d4b8: shr r9, cl
    r9 = t33;

    // 0x141b5d4bb: xor r9, r8
    r9 = t34;

    // 0x141b5d4be: imul r9, rax
    r9 = t35;

    // 0x141b5d4c2: xor r9, rdi
    r9 = t36;

    // 0x141b5d4cf: xor rcx, r9
    rcx = t37;

    // 0x141b5d4d9: xor rsi, rdi
    rsi = t38;

    // 0x141b5d4ed: add rax, rsi
    rax = t39;

    // 0x141b5d4f3: or rcx, r11
    rcx = t40;

    // 0x141b5d4f6: sete r8b
    r8 = t41;

    // 0x141b5d504: xor r14, r9
    r14 = t42;

    // 0x141b5d507: imul r14, r9
    r14 = t43;

    // 0x141b5d50b: mov rcx, r14
    rcx = v4254;

    // 0x141b5d50e: shr rcx, 0x3c
    rcx = t44;

    // 0x141b5d512: mov r15, r14
    r15 = v4254;

    // 0x141b5d515: shr r15, 0x20
    r15 = t45;

    // 0x141b5d519: shr r15, cl
    r15 = t46;

    // 0x141b5d51c: xor r15, r14
    r15 = t47;

    // 0x141b5d51f: imul r15, r9
    r15 = t48;

    // 0x141b5d523: xor r15, rdi
    r15 = t49;

    // 0x141b5d530: xor rcx, r15
    rcx = t50;

    // 0x141b5d53f: sete cl
    rcx = t51;

    // 0x141b5d542: and ecx, r8d
    rcx = t52;

    // 0x141b5d545: mov r11, rcx
    r11 = v4326;

    // 0x141b5d556: mov r8, rdx
    r8 = v3096;

    // 0x141b5d559: xor r8, rdi
    r8 = t53;

    // 0x141b5d55c: imul r8, rdi
    r8 = t54;

    // 0x141b5d560: mov rcx, r8
    rcx = v4357;

    // 0x141b5d563: shr rcx, 0x3c
    rcx = t55;

    // 0x141b5d567: mov r9, r8
    r9 = v4357;

    // 0x141b5d56a: shr r9, 0x20
    r9 = t56;

    // 0x141b5d56e: shr r9, cl
    r9 = t57;

    // 0x141b5d57b: mov rsi, rdx
    rsi = v3096;

    // 0x141b5d57e: xor rsi, r14
    rsi = t58;

    // 0x141b5d581: imul rsi, r14
    rsi = t59;

    // 0x141b5d585: mov rcx, rsi
    rcx = v4397;

    // 0x141b5d588: shr rcx, 0x3c
    rcx = t60;

    // 0x141b5d58c: mov r15, rsi
    r15 = v4397;

    // 0x141b5d58f: shr r15, 0x20
    r15 = t61;

    // 0x141b5d593: shr r15, cl
    r15 = t62;

    // 0x141b5d596: xor r9, r8
    r9 = t63;

    // 0x141b5d599: imul r9, rdi
    r9 = t64;

    // 0x141b5d59d: xor r15, rsi
    r15 = t65;

    // 0x141b5d5a0: imul r15, r14
    r15 = t66;

    // 0x141b5d5a4: xor r15, r9
    r15 = t67;

    // 0x141b5d5b1: xor rcx, r15
    rcx = t68;

    // 0x141b5d5b4: mov r14, rcx
    r14 = v4457;

    // 0x141b5d5c8: mov rdi, rdx
    rdi = v3096;

    // 0x141b5d5cb: xor rdi, rsi
    rdi = t69;

    // 0x141b5d5ce: imul rdi, rsi
    rdi = t70;

    // 0x141b5d5d2: mov rcx, rdi
    rcx = v4488;

    // 0x141b5d5d5: shr rcx, 0x3c
    rcx = t71;

    // 0x141b5d5d9: mov r8, rdi
    r8 = v4488;

    // 0x141b5d5dc: shr r8, 0x20
    r8 = t72;

    // 0x141b5d5e0: shr r8, cl
    r8 = t73;

    // 0x141b5d5e3: xor r8, rdi
    r8 = t74;

    // 0x141b5d5e6: imul r8, rsi
    r8 = t75;

    // 0x141b5d5ea: xor r8, r9
    r8 = t76;

    // 0x141b5d5f7: xor rsi, r8
    rsi = t77;

    // 0x141b5d601: imul rax, r11
    rax = t78;

    // 0x141b5d621: sub rdi, rax
    rdi = t79;

    // 0x141b5d628: mov rcx, r14
    rcx = v4464;

    // 0x141b5d62b: or rcx, rsi
    rcx = t80;

    // 0x141b5d62e: sete sil
    rsi = t81;

    // 0x141b5d63c: mov r14, rdx
    r14 = v3096;

    // 0x141b5d63f: xor r14, r8
    r14 = t82;

    // 0x141b5d642: imul r14, r8
    r14 = t83;

    // 0x141b5d646: mov rcx, r14
    rcx = v4628;

    // 0x141b5d649: shr rcx, 0x3c
    rcx = t84;

    // 0x141b5d64d: mov r15, r14
    r15 = v4628;

    // 0x141b5d650: shr r15, 0x20
    r15 = t85;

    // 0x141b5d654: shr r15, cl
    r15 = t86;

    // 0x141b5d657: xor r15, r14
    r15 = t87;

    // 0x141b5d65a: imul r15, r8
    r15 = t88;

    // 0x141b5d661: xor r15, r9
    r15 = t89;

    // 0x141b5d66e: xor rsi, r15
    rsi = t90;

    // 0x141b5d67d: sete sil
    rsi = t91;

    // 0x141b5d686: mov r11, rsi
    r11 = v4708;

    // 0x141b5d697: xor rdx, rsi
    rdx = t92;

    // 0x141b5d69a: imul rdx, rsi
    rdx = t93;

    // 0x141b5d69e: mov rcx, rdx
    rcx = v4737;

    // 0x141b5d6a1: shr rcx, 0x3c
    rcx = t94;

    // 0x141b5d6a5: mov r8, rdx
    r8 = v4737;

    // 0x141b5d6a8: shr r8, 0x20
    r8 = t95;

    // 0x141b5d6ac: shr r8, cl
    r8 = t96;

    // 0x141b5d6af: xor r8, rdx
    r8 = t97;

    // 0x141b5d6b2: imul r8, rsi
    r8 = t98;

    // 0x141b5d6b6: xor r8, r9
    r8 = t99;

    // 0x141b5d6c0: add rdi, rax
    rdi = v4555;

    // 0x141b5d6c3: mov rax, r8
    rax = v4777;

    // 0x141b5d6c6: sub rax, rdi
    rax = t100;

    // 0x141b5d6d3: add r8, rax
    r8 = t101;

    // 0x141b5d6e0: mov r9, qword ptr [rbp - 0x58]
    r9 = v3419;

    // 0x141b5d6e4: mov rsi, r9
    rsi = v4825;

    // 0x141b5d6e7: xor rsi, rdx
    rsi = v4823;

    // 0x141b5d6ee: mov rcx, rsi
    rcx = v4836;

    // 0x141b5d6f5: mov rax, rsi
    rax = v4836;

    // 0x141b5d703: add r8, rdi
    r8 = v4795;

    // 0x141b5d717: mov rdi, r9
    rdi = v4825;

    // 0x141b5d71a: mov rbx, r9
    rbx = v4825;

    // 0x141b5d71d: xor rdi, rsi
    rdi = v4888;

    // 0x141b5d724: mov rcx, rdi
    rcx = v4901;

    // 0x141b5d72b: mov rdx, rdi
    rdx = v4901;

    // 0x141b5d749: mov rdi, r9
    rdi = v4825;

    // 0x141b5d74c: xor rdi, rsi
    rdi = v4948;

    // 0x141b5d753: mov rcx, rdi
    rcx = v4959;

    // 0x141b5d75a: mov r9, rdi
    r9 = v4959;

    // 0x141b5d78b: mov rsi, r12
    rsi = v3900;

    // 0x141b5d79b: sub rdi, r8
    rdi = t102;

    // 0x141b5d7c3: mov r9, rbx
    r9 = v4892;

    // 0x141b5d7c6: xor r9, rsi
    r9 = v5089;

    // 0x141b5d7cd: mov rcx, r9
    rcx = v5100;

    // 0x141b5d7d4: mov r11, r9
    r11 = v5100;

    // 0x141b5d80a: mov r11, rsi
    r11 = v5173;

    // 0x141b5d81b: mov rsi, rbx
    rsi = v4892;

    // 0x141b5d81e: xor rsi, rdx
    rsi = v5193;

    // 0x141b5d825: mov rcx, rsi
    rcx = v5204;

    // 0x141b5d82c: mov r9, rsi
    r9 = v5204;

    // 0x141b5d847: mov rax, r9
    rax = v5244;

    // 0x141b5d84a: sub rax, r8
    rax = t103;

    // 0x141b5d84d: sub rax, rdi
    rax = v5264;

    // 0x141b5d85a: add rsi, rax
    rsi = t104;

    // 0x141b5d86f: imul r12, qword ptr [rbp - 0x38]
    r12 = t105;

    // 0x141b5d87e: mov r14, r12
    r14 = v5305;

    // 0x141b5d881: xor r14, rdx
    r14 = t106;

    // 0x141b5d884: imul r14, rdx
    r14 = t107;

    // 0x141b5d888: mov rcx, r14
    rcx = v5320;

    // 0x141b5d88b: shr rcx, 0x3c
    rcx = t108;

    // 0x141b5d88f: mov rax, r14
    rax = v5320;

    // 0x141b5d892: shr rax, 0x20
    rax = t109;

    // 0x141b5d896: shr rax, cl
    rax = t110;

    // 0x141b5d899: xor rax, r14
    rax = t111;

    // 0x141b5d8a6: mov r9, r12
    r9 = v5305;

    // 0x141b5d8a9: xor r9, r13
    r9 = t112;

    // 0x141b5d8ac: imul r9, r13
    r9 = t113;

    // 0x141b5d8b0: mov rcx, r9
    rcx = v5367;

    // 0x141b5d8b3: shr rcx, 0x3c
    rcx = t114;

    // 0x141b5d8b7: mov r14, r9
    r14 = v5367;

    // 0x141b5d8ba: shr r14, 0x20
    r14 = t115;

    // 0x141b5d8be: shr r14, cl
    r14 = t116;

    // 0x141b5d8c1: imul rax, rdx
    rax = t117;

    // 0x141b5d8c5: xor r14, r9
    r14 = t118;

    // 0x141b5d8c8: imul r14, r13
    r14 = t119;

    // 0x141b5d8cc: xor r14, rax
    r14 = t120;

    // 0x141b5d8d9: mov r9, r12
    r9 = v5305;

    // 0x141b5d8dc: xor r9, rdx
    r9 = t121;

    // 0x141b5d8df: imul r9, rdx
    r9 = t122;

    // 0x141b5d8e3: mov rcx, r9
    rcx = v5429;

    // 0x141b5d8e6: shr rcx, 0x3c
    rcx = t123;

    // 0x141b5d8ea: mov r13, r9
    r13 = v5429;

    // 0x141b5d8ed: shr r13, 0x20
    r13 = t124;

    // 0x141b5d8f1: shr r13, cl
    r13 = t125;

    // 0x141b5d8fe: xor rcx, r14
    rcx = t126;

    // 0x141b5d901: xor r13, r9
    r13 = t127;

    // 0x141b5d904: imul r13, rdx
    r13 = t128;

    // 0x141b5d908: xor r13, rax
    r13 = t129;

    // 0x141b5d915: xor r9, r13
    r9 = t130;

    // 0x141b5d91f: mov r11, qword ptr [rbp - 0x18]
    r11 = v2993;

    // 0x141b5d92a: add r14, r8
    r14 = v4869;

    // 0x141b5d937: sub rdx, r14
    rdx = t131;

    // 0x141b5d946: or r9, rcx
    r9 = t132;

    // 0x141b5d949: sete r9b
    r9 = t133;

    // 0x141b5d94d: and r9b, r11b
    r9 = t134;

    // 0x141b5d95a: mov r15, r12
    r15 = v5305;

    // 0x141b5d95d: xor r15, r13
    r15 = t135;

    // 0x141b5d960: imul r15, r13
    r15 = t136;

    // 0x141b5d964: mov rcx, r15
    rcx = v5573;

    // 0x141b5d967: shr rcx, 0x3c
    rcx = t137;

    // 0x141b5d96b: mov r11, r15
    r11 = v5573;

    // 0x141b5d96e: shr r11, 0x20
    r11 = t138;

    // 0x141b5d972: shr r11, cl
    r11 = t139;

    // 0x141b5d975: xor r11, r15
    r11 = t140;

    // 0x141b5d978: imul r11, r13
    r11 = t141;

    // 0x141b5d97c: xor r11, rax
    r11 = t142;

    // 0x141b5d992: sete r11b
    r11 = t143;

    // 0x141b5d99d: mov r13, r11
    r13 = v5636;

    // 0x141b5d9aa: mov r11, r12
    r11 = v5305;

    // 0x141b5d9ad: xor r11, r9
    r11 = t144;

    // 0x141b5d9b0: imul r11, r9
    r11 = t145;

    // 0x141b5d9b4: mov rcx, r11
    rcx = v5656;

    // 0x141b5d9b7: shr rcx, 0x3c
    rcx = t146;

    // 0x141b5d9bb: mov r15, r11
    r15 = v5656;

    // 0x141b5d9be: shr r15, 0x20
    r15 = t147;

    // 0x141b5d9c2: shr r15, cl
    r15 = t148;

    // 0x141b5d9c5: xor r15, r11
    r15 = t149;

    // 0x141b5d9c8: imul r15, r9
    r15 = t150;

    // 0x141b5d9cc: xor r15, rax
    r15 = t151;

    // 0x141b5d9cf: sub r15, r8
    r15 = t152;

    // 0x141b5d9d2: sub r15, rdi
    r15 = v5703;

    // 0x141b5d9d5: sub r15, rsi
    r15 = v5711;

    // 0x141b5d9d8: sub r15, rdx
    r15 = v5719;

    // 0x141b5d9e5: add rcx, r15
    rcx = t153;

    // 0x141b5d9e8: mov rax, r14
    rax = v5511;

    // 0x141b5d9eb: add rax, qword ptr [rbp - 0x88]
    rax = t154;

    // 0x141b5d9f2: add rax, rdx
    rax = v5747;

    // 0x141b5da0a: add rax, r14
    rax = t155;

    // 0x141b5da0d: add rax, rcx
    rax = v5780;

    // 0x141b5da21: mov rdi, rbx
    rdi = v4892;

    // 0x141b5da31: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3149;

    // 0x141b5da35: imul rdx, rsi
    rdx = t156;

    // 0x141b5da39: sub rsi, rdi
    rsi = v5846;

    // 0x141b5da3c: imul rsi, qword ptr [rbp - 0x30]
    rsi = t157;

    // 0x141b5da41: add rsi, rdi
    rsi = v5860;

    // 0x141b5da44: mov rax, qword ptr [rbp - 0x68]
    rax = v4708;

    // 0x141b5da48: or rax, qword ptr [rbp - 0x70]
    rax = v4574;

    // 0x141b5da50: sub rdx, rsi
    rdx = t158;

    // 0x141b5da5c: mov rdi, rbx
    rdi = v4892;

    // 0x141b5da66: sub rdi, rsi
    rdi = t159;

    // 0x141b5da69: mov r15, qword ptr [rbp - 0x20]
    r15 = v3188;

    // 0x141b5da6d: sub r15, rsi
    r15 = t160;

    // 0x141b5da70: add rsi, rdx
    rsi = v5864;

    // 0x141b5da73: sub rdi, rdx
    rdi = v5930;

    // 0x141b5da76: sub r15, rdx
    r15 = v5940;

    // 0x141b5da79: mov r10, qword ptr [rbp - 0x28]
    r10 = v5173;

    // 0x141b5da7d: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5045;

    // 0x141b5da81: or r10, rbx
    r10 = v5974;

    // 0x141b5da8c: add rsi, rdi
    rsi = v5948;

    // 0x141b5da8f: sub r15, rdi
    r15 = v5964;

    // 0x141b5da92: or r13, qword ptr [rbp - 0x60]
    r13 = v5529;

    // 0x141b5da9a: add r15, rsi
    r15 = v5998;

    // 0x141b5da9d: mov rax, qword ptr [rbp - 0xc8]
    rax = v4303;

    // 0x141b5daa4: or rax, qword ptr [rbp - 0xd0]
    rax = t161;

    // 0x141b5daab: mov r9, qword ptr [rbp - 0x100]
    r9 = v3162;

    // 0x141b5dab2: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3242;

    // 0x141b5dab9: sub r11, r9
    r11 = t162;

    // 0x141b5dac7: or rax, qword ptr [rbp - 0xd8]
    rax = t163;

    // 0x141b5dace: setne dil
    rdi = t164;

    // 0x141b5dad2: mov rax, qword ptr [rbp - 0xb0]
    rax = v4684;

    // 0x141b5dad9: or rax, qword ptr [rbp - 0xb8]
    rax = t165;

    // 0x141b5dae0: or rax, qword ptr [rbp - 0xc0]
    rax = t166;

    // 0x141b5dae7: setne r8b
    r8 = t167;

    // 0x141b5daeb: or r8b, dl
    r8 = t168;

    // 0x141b5daee: and r8b, sil
    r8 = t169;

    // 0x141b5daf1: movzx esi, r8b
    rsi = t170;

    // 0x141b5daf5: mov r8d, esi
    r8 = t170;

    // 0x141b5daf8: and r8b, dil
    r8 = t171;

    // 0x141b5dafb: movzx edi, r8b
    rdi = t172;

    // 0x141b5daff: or rdi, r10
    rdi = v6123;

    // 0x141b5db02: imul rdi, r11
    rdi = t173;

    // 0x141b5db14: sub r8, r9
    r8 = t174;

    // 0x141b5db17: add r9, rdi
    r9 = t175;

    // 0x141b5db1a: sub r8, rdi
    r8 = t176;

    // 0x141b5db27: add rdi, r8
    rdi = t177;

    // 0x141b5db2a: mov r10, r13
    r10 = v6014;

    // 0x141b5db31: add rdi, r9
    rdi = v6153;

    // 0x141b5db34: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2794;

    // 0x141b5db38: mov r8, qword ptr [rbp - 0x108]
    r8 = v3175;

    // 0x141b5db42: mov r11, qword ptr [rbp - 0x118]
    r11 = v2926;

    // 0x141b5db4c: mov r9, r8
    r9 = v6207;

    // 0x141b5db63: mov rax, qword ptr [rbp - 0x98]
    rax = v5149;

    // 0x141b5db71: mov rax, qword ptr [rbp - 0x48]
    rax = v2792;

    // 0x141b5db75: mov r13, qword ptr [rbp - 0x18]
    r13 = v5788;

    // 0x141b5db84: setne dil
    rdi = t178;

    // 0x141b5db88: or dil, r9b
    rdi = t178;

    // 0x141b5db8b: and dil, cl
    rdi = t178;

    // 0x141b5db92: or rdi, r10
    rdi = v6298;

    // 0x141b5db95: imul rdi, r8
    rdi = v6219;

    // 0x141b5db99: mov r9, r11
    r9 = v6205;

    // 0x141b5dbb3: mov rcx, rax
    rcx = v6245;

    // 0x141b5dbb6: or rsi, rbx
    rsi = v6110;

    // 0x141b5dbb9: or rsi, r10
    rsi = v6352;

    // 0x141b5dbc3: or rsi, qword ptr [rbp - 0x28]
    rsi = v6359;

    // 0x141b5dbd1: imul rdi, rsi
    rdi = t179;

    // 0x141b5dbdf: add rsi, rdi
    rsi = t180;

    // 0x141b5dbe2: imul rsi, rdx
    rsi = t181;

    // 0x141b5dbe6: mov rax, qword ptr [rbp - 0x58]
    rax = v3419;

    // 0x141b5dbea: mov rdi, rax
    rdi = v6404;

    // 0x141b5dc06: and r9, r11
    r9 = v6426;

    // 0x141b5dc26: mov rbx, rcx
    rbx = v6350;

    // 0x141b5dc31: or r15, r11
    r15 = v6460;

    // 0x141b5dc34: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3203;

    // 0x141b5dc3b: sub rdx, r15
    rdx = v6518;

    // 0x141b5dc3e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5874;

    // 0x141b5dc42: or rdi, qword ptr [rbp - 0x30]
    rdi = v4326;

    // 0x141b5dc46: imul rdi, rdx
    rdi = t182;

    // 0x141b5dc4a: add rdi, r15
    rdi = v6537;

    // 0x141b5dc4d: mov rsi, rax
    rsi = v6404;

    // 0x141b5dc50: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3216;

    // 0x141b5dc57: or rsi, rdx
    rsi = v6551;

    // 0x141b5dc5a: lea r8, [rax + rdx]
    r8 = v6551;

    // 0x141b5dc5e: mov r9, r8
    r9 = v6560;

    // 0x141b5dc6e: mov r11, rdx
    r11 = v6551;

    // 0x141b5dc71: and r11, rsi
    r11 = t183;

    // 0x141b5dc74: and r9, rsi
    r9 = t184;

    // 0x141b5dc77: mov r15, rdx
    r15 = v6551;

    // 0x141b5dc7a: shr r15, 0x28
    r15 = t185;

    // 0x141b5dc85: or r13d, r15d
    r13 = t186;

    // 0x141b5dc8b: adc eax, r15d
    rax = t187;

    // 0x141b5dc94: sbb eax, r13d
    rax = t188;

    // 0x141b5dc97: shl rax, 0x28
    rax = t189;

    // 0x141b5dc9b: sub r8, rdi
    r8 = t190;

    // 0x141b5dc9e: add r8, rax
    r8 = t191;

    // 0x141b5dca1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5976;

    // 0x141b5dcb7: imul r9, rdx
    r9 = t192;

    // 0x141b5dcbb: sub r9, rdi
    r9 = t193;

    // 0x141b5dcbe: add rdi, r8
    rdi = v6541;

    // 0x141b5dcc1: sub r9, r8
    r9 = v6694;

    // 0x141b5dcc8: add r9, rdi
    r9 = v6702;

    // 0x141b5dcdc: mov rax, qword ptr [rbp - 0x40]
    rax = v2796;

    // 0x141b5dce7: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3918;

    // 0x141b5dcf9: or r8, r9
    r8 = v6776;

    // 0x141b5dd14: mov r9, qword ptr [rbp - 0x80]
    r9 = v3046;

    // 0x141b5dd45: add r8, r9
    r8 = v6813;

    // 0x141b5dd4b: add rbx, r9
    rbx = v6813;

    // 0x141b5dd4e: mov r11, qword ptr [rbp - 0x140]
    r11 = v3071;

    // 0x141b5dd55: add r11, r9
    r11 = v6813;

    // 0x141b5dd58: add r13, r9
    r13 = v6813;

    // 0x141b5dd5b: mov r15, qword ptr [rbp - 0x30]
    r15 = v4326;

    // 0x141b5dd5f: imul r8, r15
    r8 = t194;

    // 0x141b5dd63: sub r10, r8
    r10 = t195;

    // 0x141b5dd66: sub rbx, r8
    rbx = t196;

    // 0x141b5dd69: sub r11, r8
    r11 = t197;

    // 0x141b5dd6c: mov r9, r11
    r9 = v6885;

    // 0x141b5dd6f: sub r13, r8
    r13 = t198;

    // 0x141b5dd72: add r8, rdi
    r8 = t199;

    // 0x141b5dd75: mov r11, qword ptr [rbp - 0x70]
    r11 = v4574;

    // 0x141b5dd7d: sub rbx, r10
    rbx = v6877;

    // 0x141b5dd80: sub r9, r10
    r9 = v6893;

    // 0x141b5dd83: sub r13, r10
    r13 = v6895;

    // 0x141b5dd86: add r8, r10
    r8 = v6903;

    // 0x141b5dd89: mov r10, qword ptr [rbp - 0x68]
    r10 = v4708;

    // 0x141b5dd91: mov rdi, r9
    rdi = v6925;

    // 0x141b5dd94: sub rdi, rbx
    rdi = v6955;

    // 0x141b5dd97: sub r13, rbx
    r13 = v6933;

    // 0x141b5dd9a: add r8, rbx
    r8 = v6941;

    // 0x141b5dda1: sub r13, rdi
    r13 = v6965;

    // 0x141b5dda4: add r8, rdi
    r8 = v6973;

    // 0x141b5ddb1: add rdi, r8
    rdi = t200;

    // 0x141b5ddb4: mov r9, qword ptr [rbp - 0x90]
    r9 = v6179;

    // 0x141b5ddbf: add rdi, r13
    rdi = v7003;

    // 0x141b5ddc2: mov r13, qword ptr [rbp - 0x48]
    r13 = v2792;

    // 0x141b5ddcd: imul rsi, rdx
    rsi = t201;

    // 0x141b5ddd5: add rsi, rdx
    rsi = v6551;

    // 0x141b5dddf: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3229;

    // 0x141b5dded: imul rax, rsi
    rax = t202;

    // 0x141b5ddf5: add rax, rsi
    rax = v7065;

    // 0x141b5de09: mov r8, qword ptr [rbp - 0x148]
    r8 = v3255;

    // 0x141b5de10: imul rsi, r8
    rsi = t203;

    // 0x141b5de1e: imul rdi, r8
    rdi = t204;

    // 0x141b5de22: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3569;

    // 0x141b5de29: sub rsi, rdx
    rsi = v7100;

    // 0x141b5de2c: imul rsi, r15
    rsi = t205;

    // 0x141b5de30: add rdx, rsi
    rdx = v7120;

    // 0x141b5de33: sub rdi, rdx
    rdi = t206;

    // 0x141b5de36: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5874;

    // 0x141b5de3e: add rsi, rdi
    rsi = v7120;

    // 0x141b5de41: neg rsi
    rsi = t207;

    // 0x141b5de48: sub r12, rdx
    r12 = t208;

    // 0x141b5de4b: add rdx, rdi
    rdx = v7124;

    // 0x141b5de4e: sub r12, rdi
    r12 = v7166;

    // 0x141b5de51: add rdx, rsi
    rdx = v7174;

    // 0x141b5de54: sub r12, rsi
    r12 = v7182;

    // 0x141b5de5b: add r12, rdx
    r12 = v7190;

    // 0x141b5de6f: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4201;

    // 0x141b5de76: sub rcx, rdx
    rcx = t209;

    // 0x141b5de7d: add rcx, rdx
    rcx = v7231;

    // 0x141b5de80: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4777;

    // 0x141b5de87: sub rsi, rcx
    rsi = t210;

    // 0x141b5de94: add rdx, rsi
    rdx = t211;

    // 0x141b5de9b: mov rax, qword ptr [rbp - 0xe0]
    rax = v5244;

    // 0x141b5dea2: sub rax, rcx
    rax = t212;

    // 0x141b5dea5: sub rax, rdx
    rax = v7279;

    // 0x141b5deb2: add rsi, rax
    rsi = t213;

    // 0x141b5deb5: add rcx, qword ptr [rbp - 0x88]
    rcx = t214;

    // 0x141b5debc: add rcx, rdx
    rcx = v7305;

    // 0x141b5dec9: add rdx, rcx
    rdx = t215;

    // 0x141b5decc: mov r9, qword ptr [rbp - 0x28]
    r9 = v5173;

    // 0x141b5ded4: add rdx, rsi
    rdx = v7323;

    // 0x141b5dee5: imul r14, r15
    r14 = t216;

    // 0x141b5def3: imul rdx, r15
    rdx = t217;

    // 0x141b5df01: add rcx, rdx
    rcx = t218;

    // 0x141b5df08: sub rdx, rcx
    rdx = v7370;

    // 0x141b5df15: add rsi, rdx
    rsi = t219;

    // 0x141b5df1d: sub rdx, rsi
    rdx = v7388;

    // 0x141b5df2a: add rdi, rdx
    rdi = t220;

    // 0x141b5df31: sub rdx, rdi
    rdx = v7410;

    // 0x141b5df3e: add r8, rdx
    r8 = t221;

    // 0x141b5df46: sub rdx, r8
    rdx = v7432;

    // 0x141b5df53: add r9, rdx
    r9 = t222;

    // 0x141b5df5e: add r14, qword ptr [rbp - 0x138]
    r14 = t223;

    // 0x141b5df65: add r14, rcx
    r14 = v7476;

    // 0x141b5df68: add r14, rsi
    r14 = v7484;

    // 0x141b5df6b: add r14, rdi
    r14 = v7492;

    // 0x141b5df6e: add r14, r8
    r14 = v7500;

    // 0x141b5df71: add r14, r9
    r14 = v7508;

    // 0x141b5df7e: add rcx, r14
    rcx = t224;

    // 0x141b5df81: add rcx, qword ptr [rbp - 0x18]
    rcx = t225;

    // 0x141b5df85: mov r12, r13
    r12 = v7025;

    // 0x141b5df8f: pop rbp
    rbp = v2057;

    // 0x1403e9d67: mov rsp, r12
    rsp = v7542;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6025;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6185;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6331;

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
    r9 = v6722;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7017;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7046;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7077;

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
    rdx = v7210;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7576;

    // 0x14014ff7b: mov rax, rcx
    rax = v7570;

    // 0x14014ff88: mov r10, rsi
    r10 = v7704;

    // 0x14014ff8b: imul r10, r8
    r10 = t226;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7712;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t227;

    // 0x14014ff96: mov rcx, r10
    rcx = v7712;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t228;

    // 0x14014ff9d: shr rbx, cl
    rbx = t229;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7626;

    // 0x14014ffa3: xor rbx, r10
    rbx = t230;

    // 0x14014ffa6: imul rbx, r8
    rbx = t231;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t232;

    // 0x14014ffad: shl rax, 0x30
    rax = t233;

    // 0x14014ffb1: or rax, r9
    rax = t234;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t235;

    // 0x14014ffc9: neg rcx
    rcx = t236;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t237;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t238;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t239;

    // 0x14014fff8: imul rdx, rbx
    rdx = t240;

    // 0x140150003: sub r9, rdx
    r9 = t241;

    // 0x140150006: mov rdx, rax
    rdx = v7768;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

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

    // 0x1404787bf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400a75e4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400a75f5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b5cfe0: push rbp
    *(uint8_t*)0x7fff001fee37 = t298;
    *(uint8_t*)0x7fff001fee36 = t299;
    *(uint8_t*)0x7fff001fee35 = t300;
    *(uint8_t*)0x7fff001fee34 = t301;
    *(uint8_t*)0x7fff001fee33 = t302;
    *(uint8_t*)0x7fff001fee32 = t303;
    *(uint8_t*)0x7fff001fee31 = t304;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b5d015: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf396326a579f5851;

    // 0x141b5d018: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141b5d028: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf396326a579f5852;

    // 0x141b5d042: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x141b5d067: cmp r10, r8
    *(bytes<0>*)<sym> = 0xaddd6803e373a645;

    // 0x141b5d06a: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x141b5d07b: cmp r10, r8
    *(bytes<0>*)<sym> = 0xaddd6803e373a646;

    // 0x141b5d08f: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x1f;
    *(uint8_t*)0x7fff001fed1e = 0x2c;
    *(uint8_t*)0x7fff001fed1d = 0xbd;
    *(uint8_t*)0x7fff001fed1c = 0xcf;
    *(uint8_t*)0x7fff001fed1b = 0x94;
    *(uint8_t*)0x7fff001fed1a = 0xa6;
    *(uint8_t*)0x7fff001fed19 = 0x35;
    *(uint64_t*)0x7fff001fed18 = v2926;

    // 0x141b5d0bd: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x61eb033a02b1fdf2;

    // 0x141b5d0f1: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3046;

    // 0x141b5d0ff: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3071;

    // 0x141b5d12b: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0xe0;
    *(uint8_t*)0x7fff001fedae = 0x6c;
    *(uint8_t*)0x7fff001fedad = 0x38;
    *(uint8_t*)0x7fff001fedac = 0xbb;
    *(uint8_t*)0x7fff001fedab = 0xb2;
    *(uint8_t*)0x7fff001fedaa = 0xf4;
    *(uint8_t*)0x7fff001feda9 = 0xfb;
    *(uint64_t*)0x7fff001feda8 = v3136;

    // 0x141b5d136: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t326;
    *(uint8_t*)0x7fff001fee26 = t327;
    *(uint8_t*)0x7fff001fee25 = t328;
    *(uint8_t*)0x7fff001fee24 = t329;
    *(uint8_t*)0x7fff001fee23 = t330;
    *(uint8_t*)0x7fff001fee22 = t331;
    *(uint8_t*)0x7fff001fee21 = t332;
    *(uint64_t*)0x7fff001fee20 = v3149;

    // 0x141b5d13e: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t333;
    *(uint8_t*)0x7fff001fed36 = t334;
    *(uint8_t*)0x7fff001fed35 = t335;
    *(uint8_t*)0x7fff001fed34 = t336;
    *(uint8_t*)0x7fff001fed33 = t337;
    *(uint8_t*)0x7fff001fed32 = t338;
    *(uint8_t*)0x7fff001fed31 = t339;
    *(uint64_t*)0x7fff001fed30 = v3162;

    // 0x141b5d149: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v3175;

    // 0x141b5d157: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t340;
    *(uint8_t*)0x7fff001fee16 = t341;
    *(uint8_t*)0x7fff001fee15 = t342;
    *(uint8_t*)0x7fff001fee14 = t343;
    *(uint8_t*)0x7fff001fee13 = t344;
    *(uint8_t*)0x7fff001fee12 = t345;
    *(uint8_t*)0x7fff001fee11 = t346;
    *(uint64_t*)0x7fff001fee10 = v3188;

    // 0x141b5d169: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t347;
    *(uint8_t*)0x7fff001fed16 = t348;
    *(uint8_t*)0x7fff001fed15 = t349;
    *(uint8_t*)0x7fff001fed14 = t350;
    *(uint8_t*)0x7fff001fed13 = t351;
    *(uint8_t*)0x7fff001fed12 = t352;
    *(uint8_t*)0x7fff001fed11 = t353;
    *(uint64_t*)0x7fff001fed10 = v3203;

    // 0x141b5d177: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t354;
    *(uint8_t*)0x7fff001fed0e = t355;
    *(uint8_t*)0x7fff001fed0d = t356;
    *(uint8_t*)0x7fff001fed0c = t357;
    *(uint8_t*)0x7fff001fed0b = t358;
    *(uint8_t*)0x7fff001fed0a = t359;
    *(uint8_t*)0x7fff001fed09 = t360;
    *(uint64_t*)0x7fff001fed08 = v3216;

    // 0x141b5d185: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t361;
    *(uint8_t*)0x7fff001fedfe = t362;
    *(uint8_t*)0x7fff001fedfd = t363;
    *(uint8_t*)0x7fff001fedfc = t364;
    *(uint8_t*)0x7fff001fedfb = t365;
    *(uint8_t*)0x7fff001fedfa = t366;
    *(uint8_t*)0x7fff001fedf9 = t367;
    *(uint64_t*)0x7fff001fedf8 = v3229;

    // 0x141b5d190: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t368;
    *(uint8_t*)0x7fff001fed46 = t369;
    *(uint8_t*)0x7fff001fed45 = t370;
    *(uint8_t*)0x7fff001fed44 = t371;
    *(uint8_t*)0x7fff001fed43 = t372;
    *(uint8_t*)0x7fff001fed42 = t373;
    *(uint8_t*)0x7fff001fed41 = t374;
    *(uint64_t*)0x7fff001fed40 = v3242;

    // 0x141b5d19e: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t375;
    *(uint8_t*)0x7fff001fecee = t376;
    *(uint8_t*)0x7fff001feced = t377;
    *(uint8_t*)0x7fff001fecec = t378;
    *(uint8_t*)0x7fff001feceb = t379;
    *(uint8_t*)0x7fff001fecea = t380;
    *(uint8_t*)0x7fff001fece9 = t381;
    *(uint64_t*)0x7fff001fece8 = v3255;

    // 0x141b5d1af: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint64_t*)0x7fff001ff048 = v3128;

    // 0x141b5d228: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3419;

    // 0x141b5d276: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v3201;

    // 0x141b5d29f: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3569;

    // 0x141b5d319: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v2993;

    // 0x141b5d392: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v3833;

    // 0x141b5d3e0: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3918;

    // 0x141b5d3f1: mov byte ptr [rax + rdi], cl
    *(uint8_t*)0x7fff001fece0 = 0x0;

    // 0x141b5d48f: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t382;
    *(uint8_t*)0x7fff001fed66 = t383;
    *(uint8_t*)0x7fff001fed65 = t384;
    *(uint8_t*)0x7fff001fed64 = t385;
    *(uint8_t*)0x7fff001fed63 = t386;
    *(uint8_t*)0x7fff001fed62 = t387;
    *(uint8_t*)0x7fff001fed61 = t388;
    *(uint64_t*)0x7fff001fed60 = v4103;

    // 0x141b5d4d2: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t389;
    *(uint8_t*)0x7fff001fed5e = t390;
    *(uint8_t*)0x7fff001fed5d = t391;
    *(uint8_t*)0x7fff001fed5c = t392;
    *(uint8_t*)0x7fff001fed5b = t393;
    *(uint8_t*)0x7fff001fed5a = t394;
    *(uint8_t*)0x7fff001fed59 = t395;
    *(uint64_t*)0x7fff001fed58 = v4183;

    // 0x141b5d4dc: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t396;
    *(uint8_t*)0x7fff001fed26 = t397;
    *(uint8_t*)0x7fff001fed25 = t398;
    *(uint8_t*)0x7fff001fed24 = t399;
    *(uint8_t*)0x7fff001fed23 = t400;
    *(uint8_t*)0x7fff001fed22 = t401;
    *(uint8_t*)0x7fff001fed21 = t402;
    *(uint64_t*)0x7fff001fed20 = v4201;

    // 0x141b5d533: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t403;
    *(uint8_t*)0x7fff001fed6e = t404;
    *(uint8_t*)0x7fff001fed6d = t405;
    *(uint8_t*)0x7fff001fed6c = t406;
    *(uint8_t*)0x7fff001fed6b = t407;
    *(uint8_t*)0x7fff001fed6a = t408;
    *(uint8_t*)0x7fff001fed69 = t409;
    *(uint64_t*)0x7fff001fed68 = v4303;

    // 0x141b5d542: and ecx, r8d
    *(bytes<0>*)<sym> = t410;

    // 0x141b5d548: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t411;
    *(uint8_t*)0x7fff001fee06 = t412;
    *(uint8_t*)0x7fff001fee05 = t413;
    *(uint8_t*)0x7fff001fee04 = t414;
    *(uint8_t*)0x7fff001fee03 = t415;
    *(uint8_t*)0x7fff001fee02 = t416;
    *(uint8_t*)0x7fff001fee01 = t417;
    *(uint64_t*)0x7fff001fee00 = v4326;

    // 0x141b5d5b7: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t418;
    *(uint8_t*)0x7fff001fed7e = t419;
    *(uint8_t*)0x7fff001fed7d = t420;
    *(uint8_t*)0x7fff001fed7c = t421;
    *(uint8_t*)0x7fff001fed7b = t422;
    *(uint8_t*)0x7fff001fed7a = t423;
    *(uint8_t*)0x7fff001fed79 = t424;
    *(uint64_t*)0x7fff001fed78 = v4457;

    // 0x141b5d5fa: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t425;
    *(uint8_t*)0x7fff001fed76 = t426;
    *(uint8_t*)0x7fff001fed75 = t427;
    *(uint8_t*)0x7fff001fed74 = t428;
    *(uint8_t*)0x7fff001fed73 = t429;
    *(uint8_t*)0x7fff001fed72 = t430;
    *(uint8_t*)0x7fff001fed71 = t431;
    *(uint64_t*)0x7fff001fed70 = v4537;

    // 0x141b5d60b: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x22;

    // 0x141b5d613: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4574;

    // 0x141b5d671: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t432;
    *(uint8_t*)0x7fff001fed86 = t433;
    *(uint8_t*)0x7fff001fed85 = t434;
    *(uint8_t*)0x7fff001fed84 = t435;
    *(uint8_t*)0x7fff001fed83 = t436;
    *(uint8_t*)0x7fff001fed82 = t437;
    *(uint8_t*)0x7fff001fed81 = t438;
    *(uint64_t*)0x7fff001fed80 = v4684;

    // 0x141b5d689: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4708;

    // 0x141b5d6b9: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t439;
    *(uint8_t*)0x7fff001fed4e = t440;
    *(uint8_t*)0x7fff001fed4d = t441;
    *(uint8_t*)0x7fff001fed4c = t442;
    *(uint8_t*)0x7fff001fed4b = t443;
    *(uint8_t*)0x7fff001fed4a = t444;
    *(uint8_t*)0x7fff001fed49 = t445;
    *(uint64_t*)0x7fff001fed48 = v4777;

    // 0x141b5d7a1: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5045;

    // 0x141b5d7ac: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0xf6;
    *(uint8_t*)0x7fff001fed96 = 0xfe;
    *(uint8_t*)0x7fff001fed95 = 0x5e;
    *(uint8_t*)0x7fff001fed94 = 0xbf;
    *(uint8_t*)0x7fff001fed93 = 0x6f;
    *(uint8_t*)0x7fff001fed92 = 0xbf;
    *(uint8_t*)0x7fff001fed91 = 0xf9;
    *(uint64_t*)0x7fff001fed90 = v5062;

    // 0x141b5d7f5: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xc6;
    *(uint8_t*)0x7fff001fed9e = 0x7e;
    *(uint8_t*)0x7fff001fed9d = 0xd;
    *(uint8_t*)0x7fff001fed9c = 0x52;
    *(uint8_t*)0x7fff001fed9b = 0x28;
    *(uint8_t*)0x7fff001fed9a = 0x33;
    *(uint8_t*)0x7fff001fed99 = 0x60;
    *(uint64_t*)0x7fff001fed98 = v5149;

    // 0x141b5d80d: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5173;

    // 0x141b5d840: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0xc6;
    *(uint8_t*)0x7fff001fed56 = 0xae;
    *(uint8_t*)0x7fff001fed55 = 0xf1;
    *(uint8_t*)0x7fff001fed54 = 0xe2;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0xb2;
    *(uint8_t*)0x7fff001fed51 = 0xf8;
    *(uint64_t*)0x7fff001fed50 = v5244;

    // 0x141b5d867: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x141b5d93e: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5529;

    // 0x141b5d989: cmp r11, rcx
    *(bytes<0>*)<sym> = t446;

    // 0x141b5d9f9: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5643;

    // 0x141b5da10: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t447;
    *(uint8_t*)0x7fff001fee1e = t448;
    *(uint8_t*)0x7fff001fee1d = t449;
    *(uint8_t*)0x7fff001fee1c = t450;
    *(uint8_t*)0x7fff001fee1b = t451;
    *(uint8_t*)0x7fff001fee1a = t452;
    *(uint8_t*)0x7fff001fee19 = t453;
    *(uint64_t*)0x7fff001fee18 = v5788;

    // 0x141b5da14: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x19;
    *(uint8_t*)0x7fff001fedf6 = 0xfc;
    *(uint8_t*)0x7fff001fedf5 = 0xd3;
    *(uint8_t*)0x7fff001fedf4 = 0x2f;
    *(uint8_t*)0x7fff001fedf3 = 0xa2;
    *(uint8_t*)0x7fff001fedf2 = 0xa5;
    *(uint8_t*)0x7fff001fedf1 = 0x10;
    *(uint64_t*)0x7fff001fedf0 = v2796;

    // 0x141b5da4c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5874;

    // 0x141b5da88: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5976;

    // 0x141b5daf1: movzx esi, r8b
    *(bytes<0>*)<sym> = t454;
    *(bytes<0>*)<sym> = t455;

    // 0x141b5dafb: movzx edi, r8b
    *(bytes<0>*)<sym> = t456;
    *(bytes<0>*)<sym> = t457;

    // 0x141b5db79: mov qword ptr [rax], r13
    *(uint8_t*)0x7fff001fee47 = t458;
    *(uint8_t*)0x7fff001fee46 = t459;
    *(uint8_t*)0x7fff001fee45 = t460;
    *(uint8_t*)0x7fff001fee44 = t461;
    *(uint8_t*)0x7fff001fee43 = t462;
    *(uint8_t*)0x7fff001fee42 = t463;
    *(uint8_t*)0x7fff001fee41 = t464;
    *(uint64_t*)0x7fff001fee40 = v6247;

    // 0x141b5db7c: mov qword ptr [rax + 8], r15
    *(uint8_t*)0x7fff001fee4f = t465;
    *(uint8_t*)0x7fff001fee4e = t466;
    *(uint8_t*)0x7fff001fee4d = t467;
    *(uint8_t*)0x7fff001fee4c = t468;
    *(uint8_t*)0x7fff001fee4b = t469;
    *(uint8_t*)0x7fff001fee4a = t470;
    *(uint8_t*)0x7fff001fee49 = t471;
    *(uint64_t*)0x7fff001fee48 = v6025;

    // 0x141b5db80: mov qword ptr [rax + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t472;
    *(uint8_t*)0x7fff001fee76 = t473;
    *(uint8_t*)0x7fff001fee75 = t474;
    *(uint8_t*)0x7fff001fee74 = t475;
    *(uint8_t*)0x7fff001fee73 = t476;
    *(uint8_t*)0x7fff001fee72 = t477;
    *(uint8_t*)0x7fff001fee71 = t478;
    *(uint64_t*)0x7fff001fee70 = v6185;

    // 0x141b5dbaf: mov qword ptr [rax + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6331;

    // 0x141b5dbbc: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6179;

    // 0x141b5dc0c: cmp r9, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b5dc19: cmp r9, r11
    *(bytes<0>*)<sym> = v6428;

    // 0x141b5dc1f: mov qword ptr [rcx + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t479;
    *(uint8_t*)0x7fff001feeee = t480;
    *(uint8_t*)0x7fff001feeed = t481;
    *(uint8_t*)0x7fff001feeec = t482;
    *(uint8_t*)0x7fff001feeeb = t483;
    *(uint8_t*)0x7fff001feeea = t484;
    *(uint8_t*)0x7fff001feee9 = t485;
    *(uint64_t*)0x7fff001feee8 = v6400;

    // 0x141b5dc85: or r13d, r15d
    *(bytes<0>*)<sym> = t486;

    // 0x141b5dc88: cmp r9, r11
    *(bytes<0>*)<sym> = t487;

    // 0x141b5dc8b: adc eax, r15d
    *(bytes<0>*)<sym> = t488;

    // 0x141b5dc91: cmp r9, r8
    *(bytes<0>*)<sym> = v6583;

    // 0x141b5dc94: sbb eax, r13d
    *(bytes<0>*)<sym> = t489;

    // 0x141b5dccb: mov qword ptr [rbx + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t490;
    *(uint8_t*)0x7fff001fef2e = t491;
    *(uint8_t*)0x7fff001fef2d = t492;
    *(uint8_t*)0x7fff001fef2c = t493;
    *(uint8_t*)0x7fff001fef2b = t494;
    *(uint8_t*)0x7fff001fef2a = t495;
    *(uint8_t*)0x7fff001fef29 = t496;
    *(uint64_t*)0x7fff001fef28 = v6722;

    // 0x141b5ddc6: mov qword ptr [r13 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t497;
    *(uint8_t*)0x7fff001fef36 = t498;
    *(uint8_t*)0x7fff001fef35 = t499;
    *(uint8_t*)0x7fff001fef34 = t500;
    *(uint8_t*)0x7fff001fef33 = t501;
    *(uint8_t*)0x7fff001fef32 = t502;
    *(uint8_t*)0x7fff001fef31 = t503;
    *(uint64_t*)0x7fff001fef30 = v7017;

    // 0x141b5ddd8: mov qword ptr [r13 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t504;
    *(uint8_t*)0x7fff001fef3e = t505;
    *(uint8_t*)0x7fff001fef3d = t506;
    *(uint8_t*)0x7fff001fef3c = t507;
    *(uint8_t*)0x7fff001fef3b = t508;
    *(uint8_t*)0x7fff001fef3a = t509;
    *(uint8_t*)0x7fff001fef39 = t510;
    *(uint64_t*)0x7fff001fef38 = v7046;

    // 0x141b5ddf8: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t511;
    *(uint8_t*)0x7fff001fef46 = t512;
    *(uint8_t*)0x7fff001fef45 = t513;
    *(uint8_t*)0x7fff001fef44 = t514;
    *(uint8_t*)0x7fff001fef43 = t515;
    *(uint8_t*)0x7fff001fef42 = t516;
    *(uint8_t*)0x7fff001fef41 = t517;
    *(uint64_t*)0x7fff001fef40 = v7077;

    // 0x141b5de5e: mov qword ptr [r13 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t518;
    *(uint8_t*)0x7fff001fefb6 = t519;
    *(uint8_t*)0x7fff001fefb5 = t520;
    *(uint8_t*)0x7fff001fefb4 = t521;
    *(uint8_t*)0x7fff001fefb3 = t522;
    *(uint8_t*)0x7fff001fefb2 = t523;
    *(uint8_t*)0x7fff001fefb1 = t524;
    *(uint64_t*)0x7fff001fefb0 = v7210;

    // 0x141b5ded7: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t525;
    *(uint8_t*)0x7fff001fefde = t526;
    *(uint8_t*)0x7fff001fefdd = t527;
    *(uint8_t*)0x7fff001fefdc = t528;
    *(uint8_t*)0x7fff001fefdb = t529;
    *(uint8_t*)0x7fff001fefda = t530;
    *(uint8_t*)0x7fff001fefd9 = t531;
    *(uint64_t*)0x7fff001fefd8 = v7337;

    // 0x1403e9d6a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x9d;
    *(uint64_t*)0x7fff001fee38 = 0x1403e9d6f;

    // 0x1403e9d77: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x9d;
    *(uint64_t*)0x7fff001feff8 = 0x1403e9d7b;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t532;
    *(uint8_t*)0x7fff001feff6 = t533;
    *(uint8_t*)0x7fff001feff5 = t534;
    *(uint8_t*)0x7fff001feff4 = t535;
    *(uint8_t*)0x7fff001feff3 = t536;
    *(uint8_t*)0x7fff001feff2 = t537;
    *(uint8_t*)0x7fff001feff1 = t538;
    *(uint64_t*)0x7fff001feff0 = v7582;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t539;
    *(uint8_t*)0x7fff001fefee = t540;
    *(uint8_t*)0x7fff001fefed = t541;
    *(uint8_t*)0x7fff001fefec = t542;
    *(uint8_t*)0x7fff001fefeb = t543;
    *(uint8_t*)0x7fff001fefea = t544;
    *(uint8_t*)0x7fff001fefe9 = t545;
    *(uint64_t*)0x7fff001fefe8 = v7590;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t546;
    *(uint8_t*)0x7fff001fefe6 = t547;
    *(uint8_t*)0x7fff001fefe5 = t548;
    *(uint8_t*)0x7fff001fefe4 = t549;
    *(uint8_t*)0x7fff001fefe3 = t550;
    *(uint8_t*)0x7fff001fefe2 = t551;
    *(uint8_t*)0x7fff001fefe1 = t552;
    *(uint64_t*)0x7fff001fefe0 = v7622;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t553;
    *(uint8_t*)0x7fff001fefde = t554;
    *(uint8_t*)0x7fff001fefdd = t555;
    *(uint8_t*)0x7fff001fefdc = t556;
    *(uint8_t*)0x7fff001fefdb = t557;
    *(uint8_t*)0x7fff001fefda = t558;
    *(uint8_t*)0x7fff001fefd9 = t559;
    *(uint64_t*)0x7fff001fefd8 = v7620;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;
```
