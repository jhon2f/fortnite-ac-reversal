# Devirtualized pseudocode — chain driver_1403a06d8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a06d8` |
| seed | `0xb1dc6536fabe2faf` |
| insns_emulated | `3253` |
| expected_insns | `817` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8962bfaf5bb99015` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 794 |
| raw mem_writes | 5692 |
| stmts after lifting | 1822 |
| constant-only writes before fold | 988 |
| constant-only writes after fold  | 988 |
| byte-stores coalesced | 89 |
| stmts killed by DCE | 460 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x8962bfaf5bb97d89
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x8962bfaf5bb99017
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v3185 ^ v3183)
    t3 = (v3189 * v3183)
    t4 = (v3200 >> 0x3c)
    t5 = (v3226 >> 0x24)
    t6 = zext<?>(v3237)
    t7 = (v3230 >> (zext<64>(extract<7:0>(v3202)) & 0x3f))
    t8 = (v3240 ^ v3196)
    t9 = (v3247 * v3183)
   t10 = (v3262 ^ v3260)
   t11 = (v3266 * v3260)
   t12 = (v3277 >> 0x3c)
   t13 = (v3286 >> 0x24)
   t14 = zext<?>(v3297)
   t15 = (v3290 >> (zext<64>(extract<7:0>(v3279)) & 0x3f))
   t16 = (v3300 ^ v3273)
   t17 = (v3316 ^ v3314)
   t18 = (v3318 * v3314)
   t19 = (v3329 >> 0x3c)
   t20 = (v3338 >> 0x24)
   t21 = zext<?>(v3349)
   t22 = (v3342 >> (zext<64>(extract<7:0>(v3331)) & 0x3f))
   t23 = (v3307 * v3260)
   t24 = (v3352 ^ v3325)
   t25 = (v3363 * v3314)
   t26 = (v3370 ^ v3359)
   t27 = (v3383 ^ v3381)
   t28 = (v3396 * v3381)
   t29 = (v3407 >> 0x3c)
   t30 = (v3416 >> 0x24)
   t31 = zext<?>(v3427)
   t32 = (v3420 >> (zext<64>(extract<7:0>(v3409)) & 0x3f))
   t33 = (v3437 ^ v3374)
   t34 = (v3430 ^ v3403)
   t35 = (v3446 * v3381)
   t36 = (v3453 ^ v3359)
   t37 = (v3464 ^ v3457)
   t38 = (v3258 ^ v3359)
   t39 = (v3491 + v3473)
   t40 = (v3466 | v3439)
   t41 = concat(0x0, ((v3513 == 1) ? 0x1 : 0x0))
   t42 = (v3519 ^ v3517)
   t43 = (v3521 * v3517)
   t44 = (v3532 >> 0x3c)
   t45 = (v3541 >> 0x24)
   t46 = zext<?>(v3552)
   t47 = (v3545 >> (zext<64>(extract<7:0>(v3534)) & 0x3f))
   t48 = (v3555 ^ v3528)
   t49 = (v3562 * v3517)
   t50 = (v3569 ^ v3359)
   t51 = concat(0x0, ((v3588 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v3594)
   t53 = (v3493 * v3595)
   t54 = (v4010 - v3823)
   t55 = (v4020 + v4012)
   t56 = (v4048 ^ v4046)
   t57 = (v4050 * v4046)
   t58 = (v4061 >> 0x3c)
   t59 = (v4087 >> 0x20)
   t60 = zext<?>(v4098)
   t61 = (v4091 >> (zext<64>(extract<7:0>(v4063)) & 0x3f))
   t62 = (v4101 ^ v4057)
   t63 = (v4117 ^ v4115)
   t64 = (v4119 * v4115)
   t65 = (v4130 >> 0x3c)
   t66 = (v4139 >> 0x20)
   t67 = zext<?>(v4150)
   t68 = (v4143 >> (zext<64>(extract<7:0>(v4132)) & 0x3f))
   t69 = (v4108 * v4046)
   t70 = (v4153 ^ v4126)
   t71 = (v4164 * v4115)
   t72 = (v4160 ^ v4171)
   t73 = (v4184 ^ v4182)
   t74 = (v4186 * v4182)
   t75 = (v4197 >> 0x3c)
   t76 = (v4206 >> 0x20)
   t77 = zext<?>(v4217)
   t78 = (v4210 >> (zext<64>(extract<7:0>(v4199)) & 0x3f))
   t79 = (v4227 ^ v4175)
   t80 = (v4220 ^ v4193)
   t81 = (v4236 * v4182)
   t82 = (v4243 ^ v4171)
   t83 = (v4254 ^ v4247)
   t84 = (v4283 - v4042)
   t85 = (v4256 | v4229)
   t86 = concat(extract<63:8>(v4247), ((v4302 == 1) ? 0x1 : 0x0))
   t87 = (v4308 ^ v4306)
   t88 = (v4310 * v4306)
   t89 = (v4321 >> 0x3c)
   t90 = (v4330 >> 0x20)
   t91 = zext<?>(v4341)
   t92 = (v4334 >> (zext<64>(extract<7:0>(v4323)) & 0x3f))
   t93 = (v4344 ^ v4317)
   t94 = (v4351 * v4306)
   t95 = concat(0x0, (0x1 & ((v4302 == 1) ? 0x1 : 0x0)))
   t96 = (v4358 ^ v4171)
   t97 = concat(0x0, ((v4384 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v4391)
   t99 = zext<?>(v4394)
  t100 = (v4417 ^ v4415)
  t101 = (v4419 * v4415)
  t102 = (v4430 >> 0x3c)
  t103 = (v4439 >> 0x20)
  t104 = zext<?>(v4450)
  t105 = (v4443 >> (zext<64>(extract<7:0>(v4432)) & 0x3f))
  t106 = (v4453 ^ v4426)
  t107 = (v4460 * v4415)
  t108 = (v4467 ^ v4171)
  t109 = (v4471 - v4042)
  t110 = (v4491 - v4293)
  t111 = (v4507 + v4499)
  t112 = (v4519 ^ v4517)
  t113 = (v4521 * v4517)
  t114 = (v4532 >> 0x3c)
  t115 = (v4569 >> 0x1a)
  t116 = zext<?>(v4580)
  t117 = (v4573 >> (zext<64>(extract<7:0>(v4534)) & 0x3f))
  t118 = (v4509 * v4402)
  t119 = (v4590 + v4293)
  t120 = (v4605 + v4478)
  t121 = (v4637 - v4629)
  t122 = (v4649 ^ v4647)
  t123 = (v4651 * v4647)
  t124 = (v4662 >> 0x3c)
  t125 = (v4671 >> 0x1a)
  t126 = zext<?>(v4682)
  t127 = (v4675 >> (zext<64>(extract<7:0>(v4664)) & 0x3f))
  t128 = (v4583 ^ v4528)
  t129 = (v4692 * v4517)
  t130 = (v4685 ^ v4658)
  t131 = (v4703 * v4647)
  t132 = (v4710 ^ v4699)
  t133 = (v4723 ^ v4721)
  t134 = (v4725 * v4721)
  t135 = (v4736 >> 0x3c)
  t136 = (v4745 >> 0x1a)
  t137 = zext<?>(v4756)
  t138 = (v4749 >> (zext<64>(extract<7:0>(v4738)) & 0x3f))
  t139 = (v4766 ^ v4714)
  t140 = (v4759 ^ v4732)
  t141 = (v4775 * v4721)
  t142 = (v4782 ^ v4699)
  t143 = (v4793 ^ v4786)
  t144 = concat(extract<63:8>(v4658), 0x0)
  t145 = (v4795 | v4768)
  t146 = concat(0x5a2db1, ((v4846 == 1) ? 0x1 : 0x0))
  t147 = (v4852 ^ v4850)
  t148 = (v4854 * v4850)
  t149 = (v4865 >> 0x3c)
  t150 = (v4874 >> 0x1a)
  t151 = zext<?>(v4885)
  t152 = (v4878 >> (zext<64>(extract<7:0>(v4867)) & 0x3f))
  t153 = (v4888 ^ v4861)
  t154 = (v4895 * v4850)
  t155 = (v4902 ^ v4699)
  t156 = concat(0x0, ((v4935 == 1) ? 0x1 : 0x0))
  t157 = (v4044 ^ v4941)
  t158 = (v4943 * v4941)
  t159 = (v4954 >> 0x3c)
  t160 = (v4963 >> 0x1a)
  t161 = zext<?>(v4974)
  t162 = (v4967 >> (zext<64>(extract<7:0>(v4956)) & 0x3f))
  t163 = (v4977 ^ v4950)
  t164 = (v5006 * v4941)
  t165 = (v5013 ^ v4699)
  t166 = (v5035 - v4042)
  t167 = (v5037 - v4293)
  t168 = (v5045 - v4590)
  t169 = (v5069 + v5061)
  t170 = (v5483 - v3473)
  t171 = (v5510 + v5502)
  t172 = (v5502 + v5081)
  t173 = (v5601 - v5603)
  t174 = (v5605 - v4293)
  t175 = (v5613 - v4590)
  t176 = (v5649 + v5641)
  t177 = (v5659 + v5468)
  t178 = (v5661 + v4605)
  t179 = (v5693 + v5685)
  t180 = (v5759 - v5350)
  t181 = (v5763 * v5796)
  t182 = (v5803 + v5761)
  t183 = (v5841 * v3595)
  t184 = (v5464 - v5853)
  t185 = -(v5877)
  t186 = (v5895 + v3165)
  t187 = (v5869 + v5911)
  t188 = (v5885 - v5911)
  t189 = (v5937 * v5923)
  t190 = (v5915 + v5944)
  t191 = (v5948 - v5944)
  t192 = (v5999 - v5734)
  t193 = (v6009 + v6001)
  t194 = (v6011 * v5796)
  t195 = (v6068 + v6060)
  t196 = (v6102 + v6094)
  t197 = (v6124 + v6132)
  t198 = (v6142 + v6144)
  t199 = (v6178 + v6170)
  t200 = (v6233 + v5017)
  t201 = (v6430 * v6432)
  t202 = (v6438 * v6432)
  t203 = (v6440 + v6444)
  t204 = (v6452 | v4265)
  t205 = (v6469 + v6461)
  t206 = (v6471 * v6454)
  t207 = (v6461 - v6479)
  t208 = (v6491 + v6483)
  t209 = (v6513 + v6505)
  t210 = (v6527 + v6444)
  t211 = (v6434 + v6219)
  t212 = (v6555 + v6479)
  t213 = (v6595 + v6587)
  t214 = (v6597 + v5709)
  t215 = extract<63:56>(v2048)
  t216 = extract<55:48>(v2048)
  t217 = extract<47:40>(v2048)
  t218 = extract<39:32>(v2048)
  t219 = extract<31:24>(v2048)
  t220 = extract<23:16>(v2048)
  t221 = extract<15:8>(v2048)
  t222 = extract<63:56>(v2050)
  t223 = extract<55:48>(v2050)
  t224 = extract<47:40>(v2050)
  t225 = extract<39:32>(v2050)
  t226 = extract<31:24>(v2050)
  t227 = extract<23:16>(v2050)
  t228 = extract<15:8>(v2050)
  t229 = extract<63:56>(v2054)
  t230 = extract<55:48>(v2054)
  t231 = extract<47:40>(v2054)
  t232 = extract<39:32>(v2054)
  t233 = extract<31:24>(v2054)
  t234 = extract<23:16>(v2054)
  t235 = extract<15:8>(v2054)
  t236 = extract<63:56>(v2058)
  t237 = extract<55:48>(v2058)
  t238 = extract<47:40>(v2058)
  t239 = extract<39:32>(v2058)
  t240 = extract<31:24>(v2058)
  t241 = extract<23:16>(v2058)
  t242 = extract<15:8>(v2058)
  t243 = extract<63:56>(v2056)
  t244 = extract<55:48>(v2056)
  t245 = extract<47:40>(v2056)
  t246 = extract<39:32>(v2056)
  t247 = extract<31:24>(v2056)
  t248 = extract<23:16>(v2056)
  t249 = extract<15:8>(v2056)
  t250 = extract<63:56>(v2051)
  t251 = extract<55:48>(v2051)
  t252 = extract<47:40>(v2051)
  t253 = extract<39:32>(v2051)
  t254 = extract<31:24>(v2051)
  t255 = extract<23:16>(v2051)
  t256 = extract<15:8>(v2051)
  t257 = extract<63:56>(v2053)
  t258 = extract<55:48>(v2053)
  t259 = extract<47:40>(v2053)
  t260 = extract<39:32>(v2053)
  t261 = extract<31:24>(v2053)
  t262 = extract<23:16>(v2053)
  t263 = extract<15:8>(v2053)
  t264 = extract<63:56>(v2055)
  t265 = extract<55:48>(v2055)
  t266 = extract<47:40>(v2055)
  t267 = extract<39:32>(v2055)
  t268 = extract<31:24>(v2055)
  t269 = extract<23:16>(v2055)
  t270 = extract<15:8>(v2055)
  t271 = extract<63:56>(v2057)
  t272 = extract<55:48>(v2057)
  t273 = extract<47:40>(v2057)
  t274 = extract<39:32>(v2057)
  t275 = extract<31:24>(v2057)
  t276 = extract<23:16>(v2057)
  t277 = extract<15:8>(v2057)
  t278 = extract<63:56>(v2403)
  t279 = extract<55:48>(v2403)
  t280 = extract<47:40>(v2403)
  t281 = extract<39:32>(v2403)
  t282 = extract<31:24>(v2403)
  t283 = extract<23:16>(v2403)
  t284 = extract<15:8>(v2403)
  t285 = extract<63:56>(v2059)
  t286 = extract<55:48>(v2059)
  t287 = extract<47:40>(v2059)
  t288 = extract<39:32>(v2059)
  t289 = extract<31:24>(v2059)
  t290 = extract<23:16>(v2059)
  t291 = extract<15:8>(v2059)
  t292 = extract<63:56>(v2049)
  t293 = extract<55:48>(v2049)
  t294 = extract<47:40>(v2049)
  t295 = extract<39:32>(v2049)
  t296 = extract<31:24>(v2049)
  t297 = extract<23:16>(v2049)
  t298 = extract<15:8>(v2049)
  t299 = extract<31:0>(v3202)
  t300 = extract<31:0>(v3279)
  t301 = extract<31:0>(v3331)
  t302 = extract<63:56>(v3264)
  t303 = extract<55:48>(v3264)
  t304 = extract<47:40>(v3264)
  t305 = extract<39:32>(v3264)
  t306 = extract<31:24>(v3264)
  t307 = extract<23:16>(v3264)
  t308 = extract<15:8>(v3264)
  t309 = extract<31:0>(v3409)
  t310 = extract<63:56>(v3473)
  t311 = extract<55:48>(v3473)
  t312 = extract<47:40>(v3473)
  t313 = extract<39:32>(v3473)
  t314 = extract<31:24>(v3473)
  t315 = extract<23:16>(v3473)
  t316 = extract<15:8>(v3473)
  t317 = extract<31:0>(v3534)
  t318 = (v3573 - v3580)
  t319 = (extract<31:0>(v3592) & extract<31:0>(v3515))
  t320 = extract<63:56>(v3595)
  t321 = extract<55:48>(v3595)
  t322 = extract<47:40>(v3595)
  t323 = extract<39:32>(v3595)
  t324 = extract<31:24>(v3594)
  t325 = extract<23:16>(v3594)
  t326 = extract<15:8>(v3594)
  t327 = extract<31:0>(v4063)
  t328 = extract<31:0>(v4132)
  t329 = extract<31:0>(v4199)
  t330 = extract<31:0>(v4323)
  t331 = (v4369 - v4376)
  t332 = (0x1 & ((v4302 == 1) ? 0x1 : 0x0))
  t333 = zext<?>(v4390)
  t334 = (extract<31:0>(v4388) & v4391)
  t335 = extract<63:56>(v4395)
  t336 = extract<55:48>(v4395)
  t337 = extract<47:40>(v4395)
  t338 = extract<39:32>(v4395)
  t339 = extract<31:24>(v4394)
  t340 = extract<23:16>(v4394)
  t341 = extract<15:8>(v4394)
  t342 = extract<31:0>(v4432)
  t343 = extract<63:56>(v4042)
  t344 = extract<55:48>(v4042)
  t345 = extract<47:40>(v4042)
  t346 = extract<39:32>(v4042)
  t347 = extract<31:24>(v4042)
  t348 = extract<23:16>(v4042)
  t349 = extract<15:8>(v4042)
  t350 = extract<31:0>(v4534)
  t351 = extract<63:56>(v4590)
  t352 = extract<55:48>(v4590)
  t353 = extract<47:40>(v4590)
  t354 = extract<39:32>(v4590)
  t355 = extract<31:24>(v4590)
  t356 = extract<23:16>(v4590)
  t357 = extract<15:8>(v4590)
  t358 = extract<63:56>(v4605)
  t359 = extract<55:48>(v4605)
  t360 = extract<47:40>(v4605)
  t361 = extract<39:32>(v4605)
  t362 = extract<31:24>(v4605)
  t363 = extract<23:16>(v4605)
  t364 = extract<15:8>(v4605)
  t365 = extract<63:56>(v4293)
  t366 = extract<55:48>(v4293)
  t367 = extract<47:40>(v4293)
  t368 = extract<39:32>(v4293)
  t369 = extract<31:24>(v4293)
  t370 = extract<23:16>(v4293)
  t371 = extract<15:8>(v4293)
  t372 = extract<31:0>(v4664)
  t373 = extract<31:0>(v4738)
  t374 = extract<31:0>(v4867)
  t375 = (v4913 - v4920)
  t376 = extract<31:0>(v4956)
  t377 = extract<63:56>(v5017)
  t378 = extract<55:48>(v5017)
  t379 = extract<47:40>(v5017)
  t380 = extract<39:32>(v5017)
  t381 = extract<31:24>(v5017)
  t382 = extract<23:16>(v5017)
  t383 = extract<15:8>(v5017)
  t384 = extract<63:56>(v5365)
  t385 = extract<55:48>(v5365)
  t386 = extract<47:40>(v5365)
  t387 = extract<39:32>(v5365)
  t388 = extract<31:24>(v5365)
  t389 = extract<23:16>(v5365)
  t390 = extract<15:8>(v5365)
  t391 = extract<63:56>(v5512)
  t392 = extract<55:48>(v5512)
  t393 = extract<47:40>(v5512)
  t394 = extract<39:32>(v5512)
  t395 = extract<31:24>(v5512)
  t396 = extract<23:16>(v5512)
  t397 = extract<15:8>(v5512)
  t398 = extract<63:56>(v5709)
  t399 = extract<55:48>(v5709)
  t400 = extract<47:40>(v5709)
  t401 = extract<39:32>(v5709)
  t402 = extract<31:24>(v5709)
  t403 = extract<23:16>(v5709)
  t404 = extract<15:8>(v5709)
  t405 = extract<63:56>(v5717)
  t406 = extract<55:48>(v5717)
  t407 = extract<47:40>(v5717)
  t408 = extract<39:32>(v5717)
  t409 = extract<31:24>(v5717)
  t410 = extract<23:16>(v5717)
  t411 = extract<15:8>(v5717)
  t412 = extract<63:56>(v5807)
  t413 = extract<55:48>(v5807)
  t414 = extract<47:40>(v5807)
  t415 = extract<39:32>(v5807)
  t416 = extract<31:24>(v5807)
  t417 = extract<23:16>(v5807)
  t418 = extract<15:8>(v5807)
  t419 = extract<63:56>(v5978)
  t420 = extract<55:48>(v5978)
  t421 = extract<47:40>(v5978)
  t422 = extract<39:32>(v5978)
  t423 = extract<31:24>(v5978)
  t424 = extract<23:16>(v5978)
  t425 = extract<15:8>(v5978)
  t426 = extract<63:56>(v6033)
  t427 = extract<55:48>(v6033)
  t428 = extract<47:40>(v6033)
  t429 = extract<39:32>(v6033)
  t430 = extract<31:24>(v6033)
  t431 = extract<23:16>(v6033)
  t432 = extract<15:8>(v6033)
  t433 = extract<63:56>(v6194)
  t434 = extract<55:48>(v6194)
  t435 = extract<47:40>(v6194)
  t436 = extract<39:32>(v6194)
  t437 = extract<31:24>(v6194)
  t438 = extract<23:16>(v6194)
  t439 = extract<15:8>(v6194)
  t440 = extract<7:0>(v6671)
  t441 = (0x2 * extract<7:0>(v6671))
  t442 = (0x3 * extract<7:0>(v6671))
  t443 = (0x4 * extract<7:0>(v6671))
  t444 = (0x5 * extract<7:0>(v6671))
  t445 = (0x6 * extract<7:0>(v6671))
  t446 = (0x7 * extract<7:0>(v6671))
  t447 = (0x8 * extract<7:0>(v6671))
  t448 = (0x9 * extract<7:0>(v6671))
  t449 = (0xa * extract<7:0>(v6671))
  t450 = (0xb * extract<7:0>(v6671))
  t451 = (0xc * extract<7:0>(v6671))
  t452 = (0xd * extract<7:0>(v6671))
  t453 = (0xe * extract<7:0>(v6671))
  t454 = (0xf * extract<7:0>(v6671))
  t455 = (0x10 * extract<7:0>(v6671))
  t456 = (0x11 * extract<7:0>(v6671))
  t457 = (0x12 * extract<7:0>(v6671))
  t458 = (0x13 * extract<7:0>(v6671))
  t459 = (0x14 * extract<7:0>(v6671))
  t460 = (0x15 * extract<7:0>(v6671))
  t461 = (0x16 * extract<7:0>(v6671))
  t462 = (0x17 * extract<7:0>(v6671))
  t463 = (0x18 * extract<7:0>(v6671))
  t464 = (0x19 * extract<7:0>(v6671))
  t465 = (0x1a * extract<7:0>(v6671))
  t466 = (0x1b * extract<7:0>(v6671))
  t467 = (0x1c * extract<7:0>(v6671))
  t468 = (0x1d * extract<7:0>(v6671))
  t469 = (0x1e * extract<7:0>(v6671))
  t470 = (0x1f * extract<7:0>(v6671))
  t471 = (0x20 * extract<7:0>(v6671))
  t472 = (0x21 * extract<7:0>(v6671))
  t473 = (0x22 * extract<7:0>(v6671))
  t474 = (0x23 * extract<7:0>(v6671))
  t475 = (0x24 * extract<7:0>(v6671))
  t476 = (0x25 * extract<7:0>(v6671))
  t477 = (0x26 * extract<7:0>(v6671))
  t478 = (0x27 * extract<7:0>(v6671))
  t479 = (0x28 * extract<7:0>(v6671))
  t480 = (0x29 * extract<7:0>(v6671))
  t481 = (0x2a * extract<7:0>(v6671))
  t482 = (0x2b * extract<7:0>(v6671))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d0e795: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ea3789: mov rbp, rsp
    rbp = v2796;

    // 0x140ea3793: mov r15, qword ptr [r12 + 0x1a8]
    r15 = v2757;

    // 0x140ea37b0: mov r8, r12
    r8 = v2673;

    // 0x140ea37d7: seta bl
    rbx = t1;

    // 0x140ea37f1: mov rsi, qword ptr [r8 + 0xf0]
    rsi = v2406;

    // 0x140ea37f8: mov r9, r8
    r9 = v2837;

    // 0x140ea3820: add rcx, rax
    rcx = v2829;

    // 0x140ea3849: mov rax, rsi
    rax = v2975;

    // 0x140ea384f: mov rdi, rax
    rdi = v2986;

    // 0x140ea3864: mov rax, rcx
    rax = v2968;

    // 0x140ea386a: add rax, rdi
    rax = v2991;

    // 0x140ea3879: lea rcx, [rax + r8]
    rcx = v3022;

    // 0x140ea388a: add rsi, rsi
    rsi = v3036;

    // 0x140ea388d: mov rdi, rcx
    rdi = v3032;

    // 0x140ea3890: sub rcx, rsi
    rcx = v3032;

    // 0x140ea3893: mov rsi, rax
    rsi = v3014;

    // 0x140ea38b8: mov r8, qword ptr [r9 + 8]
    r8 = v2048;

    // 0x140ea38bc: mov r13, r9
    r13 = v2896;

    // 0x140ea38e5: mov rdi, r8
    rdi = v3115;

    // 0x140ea38e8: mov r9, r8
    r9 = v3115;

    // 0x140ea38eb: xor rdi, rdx
    rdi = t2;

    // 0x140ea38ee: imul rdi, rdx
    rdi = t3;

    // 0x140ea38f2: mov rsi, rdi
    rsi = v3196;

    // 0x140ea38f5: shr rsi, 0x3c
    rsi = t4;

    // 0x140ea3900: mov r8, rdi
    r8 = v3196;

    // 0x140ea3905: shr r8, cl
    r8 = t5;

    // 0x140ea3908: mov ecx, esi
    rcx = t6;

    // 0x140ea390a: shr r8, cl
    r8 = t7;

    // 0x140ea390d: xor r8, rdi
    r8 = t8;

    // 0x140ea3910: imul r8, rdx
    r8 = t9;

    // 0x140ea3914: mov r11, r8
    r11 = v3254;

    // 0x140ea3921: mov r8, r9
    r8 = v3187;

    // 0x140ea3924: mov rbx, r9
    rbx = v3187;

    // 0x140ea3927: xor r8, rdi
    r8 = t10;

    // 0x140ea392a: imul r8, rdi
    r8 = t11;

    // 0x140ea392e: mov rsi, r8
    rsi = v3273;

    // 0x140ea3931: shr rsi, 0x3c
    rsi = t12;

    // 0x140ea3935: mov rdx, r8
    rdx = v3273;

    // 0x140ea393a: shr rdx, cl
    rdx = t13;

    // 0x140ea393d: mov ecx, esi
    rcx = t14;

    // 0x140ea393f: shr rdx, cl
    rdx = t15;

    // 0x140ea3942: xor rdx, r8
    rdx = t16;

    // 0x140ea394f: mov r10, rbx
    r10 = v3264;

    // 0x140ea3952: xor r10, r9
    r10 = t17;

    // 0x140ea3955: imul r10, r9
    r10 = t18;

    // 0x140ea3959: mov rsi, r10
    rsi = v3325;

    // 0x140ea395c: shr rsi, 0x3c
    rsi = t19;

    // 0x140ea3960: mov r8, r10
    r8 = v3325;

    // 0x140ea3965: shr r8, cl
    r8 = t20;

    // 0x140ea3968: mov ecx, esi
    rcx = t21;

    // 0x140ea396a: shr r8, cl
    r8 = t22;

    // 0x140ea396d: imul rdx, rdi
    rdx = t23;

    // 0x140ea3971: xor r8, r10
    r8 = t24;

    // 0x140ea3974: imul r8, r9
    r8 = t25;

    // 0x140ea3978: xor r8, rdx
    r8 = t26;

    // 0x140ea3985: mov r9, rbx
    r9 = v3264;

    // 0x140ea398f: xor r9, rdi
    r9 = t27;

    // 0x140ea3992: imul r9, rdi
    r9 = t28;

    // 0x140ea3996: mov rsi, r9
    rsi = v3403;

    // 0x140ea3999: shr rsi, 0x3c
    rsi = t29;

    // 0x140ea399d: mov r10, r9
    r10 = v3403;

    // 0x140ea39a2: shr r10, cl
    r10 = t30;

    // 0x140ea39a5: mov ecx, esi
    rcx = t31;

    // 0x140ea39a7: shr r10, cl
    r10 = t32;

    // 0x140ea39b4: xor rcx, r8
    rcx = t33;

    // 0x140ea39b7: xor r10, r9
    r10 = t34;

    // 0x140ea39ba: imul r10, rdi
    r10 = t35;

    // 0x140ea39be: xor r10, rdx
    r10 = t36;

    // 0x140ea39cb: xor rsi, r10
    rsi = t37;

    // 0x140ea39ce: xor r11, rdx
    r11 = t38;

    // 0x140ea39df: add r8, r11
    r8 = t39;

    // 0x140ea39e4: or rsi, rcx
    rsi = t40;

    // 0x140ea39e7: sete dil
    rdi = t41;

    // 0x140ea39f5: mov r10, rbx
    r10 = v3264;

    // 0x140ea39f8: xor r10, r9
    r10 = t42;

    // 0x140ea39fb: imul r10, r9
    r10 = t43;

    // 0x140ea39ff: mov rsi, r10
    rsi = v3528;

    // 0x140ea3a02: shr rsi, 0x3c
    rsi = t44;

    // 0x140ea3a06: mov r11, r10
    r11 = v3528;

    // 0x140ea3a0b: shr r11, cl
    r11 = t45;

    // 0x140ea3a0e: mov ecx, esi
    rcx = t46;

    // 0x140ea3a10: shr r11, cl
    r11 = t47;

    // 0x140ea3a13: xor r11, r10
    r11 = t48;

    // 0x140ea3a16: imul r11, r9
    r11 = t49;

    // 0x140ea3a1a: xor r11, rdx
    r11 = t50;

    // 0x140ea3a30: sete r14b
    r14 = t51;

    // 0x140ea3a34: and r14d, edi
    r14 = t52;

    // 0x140ea3a3b: mov rdx, qword ptr [r13 + 0x1a0]
    rdx = v2742;

    // 0x140ea3a50: mov r10, rdx
    r10 = v3613;

    // 0x140ea3a5a: mov rsi, r10
    rsi = v3637;

    // 0x140ea3a61: mov r9, r10
    r9 = v3637;

    // 0x140ea3a7f: mov r11, rdx
    r11 = v3613;

    // 0x140ea3a89: mov rsi, r11
    rsi = v3692;

    // 0x140ea3a90: mov rdi, r11
    rdi = v3692;

    // 0x140ea3abe: mov r11, rdx
    r11 = v3613;

    // 0x140ea3ac8: mov rsi, r11
    rsi = v3763;

    // 0x140ea3acf: mov rbx, r11
    rbx = v3763;

    // 0x140ea3af3: imul r8, r14
    r8 = t53;

    // 0x140ea3b09: mov r10, rdx
    r10 = v3613;

    // 0x140ea3b13: mov rsi, r10
    rsi = v3854;

    // 0x140ea3b1a: mov r11, r10
    r11 = v3854;

    // 0x140ea3b48: mov r10, rcx
    r10 = v3919;

    // 0x140ea3b63: mov rsi, rdx
    rsi = v3948;

    // 0x140ea3b6a: mov r11, rdx
    r11 = v3948;

    // 0x140ea3b88: mov rax, r11
    rax = v3992;

    // 0x140ea3b8b: sub rax, r8
    rax = t54;

    // 0x140ea3b98: add rcx, rax
    rcx = t55;

    // 0x140ea3b9f: add rcx, r8
    rcx = v3823;

    // 0x140ea3ba2: mov r10, rcx
    r10 = v4034;

    // 0x140ea3ba5: mov r8, qword ptr [r13 + 0x158]
    r8 = v2059;

    // 0x140ea3bb6: mov rdx, r8
    rdx = v4044;

    // 0x140ea3bb9: xor rdx, r9
    rdx = t56;

    // 0x140ea3bbc: imul rdx, r9
    rdx = t57;

    // 0x140ea3bc0: mov rsi, rdx
    rsi = v4057;

    // 0x140ea3bc3: shr rsi, 0x3c
    rsi = t58;

    // 0x140ea3bce: mov rdi, rdx
    rdi = v4057;

    // 0x140ea3bd3: shr rdi, cl
    rdi = t59;

    // 0x140ea3bd6: mov ecx, esi
    rcx = t60;

    // 0x140ea3bd8: shr rdi, cl
    rdi = t61;

    // 0x140ea3bdb: xor rdi, rdx
    rdi = t62;

    // 0x140ea3be8: mov rbx, r8
    rbx = v4044;

    // 0x140ea3beb: xor rbx, r11
    rbx = t63;

    // 0x140ea3bee: imul rbx, r11
    rbx = t64;

    // 0x140ea3bf2: mov rsi, rbx
    rsi = v4126;

    // 0x140ea3bf5: shr rsi, 0x3c
    rsi = t65;

    // 0x140ea3bf9: mov rdx, rbx
    rdx = v4126;

    // 0x140ea3bfe: shr rdx, cl
    rdx = t66;

    // 0x140ea3c01: mov ecx, esi
    rcx = t67;

    // 0x140ea3c03: shr rdx, cl
    rdx = t68;

    // 0x140ea3c06: imul rdi, r9
    rdi = t69;

    // 0x140ea3c0a: xor rdx, rbx
    rdx = t70;

    // 0x140ea3c0d: imul rdx, r11
    rdx = t71;

    // 0x140ea3c11: xor rdi, rdx
    rdi = t72;

    // 0x140ea3c1e: mov r11, r8
    r11 = v4044;

    // 0x140ea3c21: xor r11, r9
    r11 = t73;

    // 0x140ea3c24: imul r11, r9
    r11 = t74;

    // 0x140ea3c28: mov rsi, r11
    rsi = v4193;

    // 0x140ea3c2b: shr rsi, 0x3c
    rsi = t75;

    // 0x140ea3c2f: mov rbx, r11
    rbx = v4193;

    // 0x140ea3c34: shr rbx, cl
    rbx = t76;

    // 0x140ea3c37: mov ecx, esi
    rcx = t77;

    // 0x140ea3c39: shr rbx, cl
    rbx = t78;

    // 0x140ea3c46: xor rcx, rdi
    rcx = t79;

    // 0x140ea3c49: xor rbx, r11
    rbx = t80;

    // 0x140ea3c4c: imul rbx, r9
    rbx = t81;

    // 0x140ea3c50: xor rbx, rdx
    rbx = t82;

    // 0x140ea3c5d: xor rsi, rbx
    rsi = t83;

    // 0x140ea3c74: sub r13, r10
    r13 = t84;

    // 0x140ea3c77: imul r13, rdi
    r13 = v4285;

    // 0x140ea3c7b: or rsi, rcx
    rsi = t85;

    // 0x140ea3c7e: sete bl
    rbx = t86;

    // 0x140ea3c8b: mov r9, r8
    r9 = v4044;

    // 0x140ea3c8e: xor r9, rdi
    r9 = t87;

    // 0x140ea3c91: imul r9, rdi
    r9 = t88;

    // 0x140ea3c95: mov rsi, r9
    rsi = v4317;

    // 0x140ea3c98: shr rsi, 0x3c
    rsi = t89;

    // 0x140ea3c9c: mov r11, r9
    r11 = v4317;

    // 0x140ea3ca1: shr r11, cl
    r11 = t90;

    // 0x140ea3ca4: mov ecx, esi
    rcx = t91;

    // 0x140ea3ca6: shr r11, cl
    r11 = t92;

    // 0x140ea3ca9: xor r11, r9
    r11 = t93;

    // 0x140ea3cac: imul r11, rdi
    r11 = t94;

    // 0x140ea3cb0: and r12b, bl
    r12 = t95;

    // 0x140ea3cb3: xor r11, rdx
    r11 = t96;

    // 0x140ea3cc8: sete sil
    rsi = t97;

    // 0x140ea3ccc: movzx ecx, r12b
    rcx = t98;

    // 0x140ea3cd0: and esi, ecx
    rsi = t99;

    // 0x140ea3cd2: mov rbx, rsi
    rbx = v4395;

    // 0x140ea3ce3: mov r9, r8
    r9 = v4044;

    // 0x140ea3ce6: xor r9, rdi
    r9 = t100;

    // 0x140ea3ce9: imul r9, rdi
    r9 = t101;

    // 0x140ea3ced: mov rsi, r9
    rsi = v4426;

    // 0x140ea3cf0: shr rsi, 0x3c
    rsi = t102;

    // 0x140ea3cf4: mov r11, r9
    r11 = v4426;

    // 0x140ea3cf9: shr r11, cl
    r11 = t103;

    // 0x140ea3cfc: mov ecx, esi
    rcx = t104;

    // 0x140ea3cfe: shr r11, cl
    r11 = t105;

    // 0x140ea3d01: xor r11, r9
    r11 = t106;

    // 0x140ea3d04: imul r11, rdi
    r11 = t107;

    // 0x140ea3d08: xor r11, rdx
    r11 = t108;

    // 0x140ea3d0b: mov rax, r10
    rax = v4042;

    // 0x140ea3d12: sub r11, r10
    r11 = t109;

    // 0x140ea3d15: sub r11, r13
    r11 = t110;

    // 0x140ea3d22: add r14, r11
    r14 = t111;

    // 0x140ea3d2f: mov r9, r8
    r9 = v4044;

    // 0x140ea3d32: xor r9, rdi
    r9 = t112;

    // 0x140ea3d35: imul r9, rdi
    r9 = t113;

    // 0x140ea3d39: mov rsi, r9
    rsi = v4528;

    // 0x140ea3d3c: shr rsi, 0x3c
    rsi = t114;

    // 0x140ea3d52: mov rdx, r9
    rdx = v4528;

    // 0x140ea3d58: shr rdx, cl
    rdx = t115;

    // 0x140ea3d5b: mov ecx, esi
    rcx = t116;

    // 0x140ea3d5d: shr rdx, cl
    rdx = t117;

    // 0x140ea3d60: imul r14, rbx
    r14 = t118;

    // 0x140ea3d68: lea rcx, [r14 + r13]
    rcx = t119;

    // 0x140ea3d7a: add rcx, rax
    rcx = t120;

    // 0x140ea3d87: sub r12, rcx
    r12 = t121;

    // 0x140ea3d94: mov r14, r8
    r14 = v4044;

    // 0x140ea3d97: xor r14, rbx
    r14 = t122;

    // 0x140ea3d9a: imul r14, rbx
    r14 = t123;

    // 0x140ea3d9e: mov rsi, r14
    rsi = v4658;

    // 0x140ea3da1: shr rsi, 0x3c
    rsi = t124;

    // 0x140ea3da5: mov r11, r14
    r11 = v4658;

    // 0x140ea3dab: shr r11, cl
    r11 = t125;

    // 0x140ea3dae: mov ecx, esi
    rcx = t126;

    // 0x140ea3db0: shr r11, cl
    r11 = t127;

    // 0x140ea3db3: xor rdx, r9
    rdx = t128;

    // 0x140ea3db6: imul rdx, rdi
    rdx = t129;

    // 0x140ea3dba: xor r11, r14
    r11 = t130;

    // 0x140ea3dbd: imul r11, rbx
    r11 = t131;

    // 0x140ea3dc1: xor r11, rdx
    r11 = t132;

    // 0x140ea3dce: mov r9, r8
    r9 = v4044;

    // 0x140ea3dd1: xor r9, rdi
    r9 = t133;

    // 0x140ea3dd4: imul r9, rdi
    r9 = t134;

    // 0x140ea3dd8: mov rsi, r9
    rsi = v4732;

    // 0x140ea3ddb: shr rsi, 0x3c
    rsi = t135;

    // 0x140ea3ddf: mov rbx, r9
    rbx = v4732;

    // 0x140ea3de5: shr rbx, cl
    rbx = t136;

    // 0x140ea3de8: mov ecx, esi
    rcx = t137;

    // 0x140ea3dea: shr rbx, cl
    rbx = t138;

    // 0x140ea3df7: xor rcx, r11
    rcx = t139;

    // 0x140ea3dfa: xor rbx, r9
    rbx = t140;

    // 0x140ea3dfd: imul rbx, rdi
    rbx = t141;

    // 0x140ea3e01: xor rbx, rdx
    rbx = t142;

    // 0x140ea3e0e: xor rsi, rbx
    rsi = t143;

    // 0x140ea3e14: mov r14b, byte ptr [rbp - 0x18]
    r14 = t144;

    // 0x140ea3e2d: or rsi, rcx
    rsi = t145;

    // 0x140ea3e30: sete bl
    rbx = t146;

    // 0x140ea3e3d: mov r9, r8
    r9 = v4044;

    // 0x140ea3e40: xor r9, rdi
    r9 = t147;

    // 0x140ea3e43: imul r9, rdi
    r9 = t148;

    // 0x140ea3e47: mov rsi, r9
    rsi = v4861;

    // 0x140ea3e4a: shr rsi, 0x3c
    rsi = t149;

    // 0x140ea3e4e: mov r11, r9
    r11 = v4861;

    // 0x140ea3e54: shr r11, cl
    r11 = t150;

    // 0x140ea3e57: mov ecx, esi
    rcx = t151;

    // 0x140ea3e59: shr r11, cl
    r11 = t152;

    // 0x140ea3e5c: xor r11, r9
    r11 = t153;

    // 0x140ea3e5f: imul r11, rdi
    r11 = t154;

    // 0x140ea3e66: xor r11, rdx
    r11 = t155;

    // 0x140ea3e78: sete al
    rax = t156;

    // 0x140ea3e7b: mov r9, rax
    r9 = v4937;

    // 0x140ea3e88: xor r8, rdi
    r8 = t157;

    // 0x140ea3e8b: imul r8, rdi
    r8 = t158;

    // 0x140ea3e8f: mov rsi, r8
    rsi = v4950;

    // 0x140ea3e92: shr rsi, 0x3c
    rsi = t159;

    // 0x140ea3e96: mov rax, r8
    rax = v4950;

    // 0x140ea3e9c: shr rax, cl
    rax = t160;

    // 0x140ea3e9f: mov ecx, esi
    rcx = t161;

    // 0x140ea3ea1: shr rax, cl
    rax = t162;

    // 0x140ea3eaa: mov rbx, r9
    rbx = v4986;

    // 0x140ea3eb1: xor rax, r8
    rax = t163;

    // 0x140ea3eb4: imul rax, rdi
    rax = t164;

    // 0x140ea3eb8: xor rax, rdx
    rax = t165;

    // 0x140ea3ec2: mov rcx, rax
    rcx = v5017;

    // 0x140ea3ec5: sub rcx, qword ptr [rbp - 0x28]
    rcx = t166;

    // 0x140ea3ec9: sub rcx, r13
    rcx = t167;

    // 0x140ea3ecc: sub rcx, qword ptr [rbp - 0x10]
    rcx = t168;

    // 0x140ea3ed0: sub rcx, r12
    rcx = v5053;

    // 0x140ea3edd: add rax, rcx
    rax = t169;

    // 0x140ea3ee0: mov r13, qword ptr [rbp - 0x20]
    r13 = v3117;

    // 0x140ea3ee4: mov r12, qword ptr [r13 + 0x198]
    r12 = v2729;

    // 0x140ea3ef5: mov rdi, r12
    rdi = v5081;

    // 0x140ea3eff: mov rsi, rdi
    rsi = v5094;

    // 0x140ea3f06: mov r9, rdi
    r9 = v5094;

    // 0x140ea3f25: mov rdi, r12
    rdi = v5081;

    // 0x140ea3f2f: mov rsi, rdi
    rsi = v5149;

    // 0x140ea3f36: mov r8, rdi
    r8 = v5149;

    // 0x140ea3f65: mov r8, r12
    r8 = v5081;

    // 0x140ea3f6f: mov rsi, r8
    rsi = v5220;

    // 0x140ea3f76: mov r11, r8
    r11 = v5220;

    // 0x140ea3fb3: mov r8, r12
    r8 = v5081;

    // 0x140ea3fbd: mov rsi, r8
    rsi = v5315;

    // 0x140ea3fc4: mov r11, r8
    r11 = v5315;

    // 0x140ea3fd2: mov r15, qword ptr [r13]
    r15 = v2710;

    // 0x140ea3fd6: mov rbx, qword ptr [r13 + 0x88]
    rbx = v2058;

    // 0x140ea3fdd: mov rax, qword ptr [r13 + 0xc0]
    rax = v2390;

    // 0x140ea3feb: mov rax, qword ptr [r13 + 0x170]
    rax = v2049;

    // 0x140ea4000: mov rax, qword ptr [rbp - 0x58]
    rax = v3165;

    // 0x140ea4004: mov rsi, qword ptr [rbp - 8]
    rsi = v2936;

    // 0x140ea4057: mov r11, r15
    r11 = v5348;

    // 0x140ea405e: mov rdi, r15
    rdi = v5348;

    // 0x140ea4068: sub rdi, qword ptr [rbp - 0x50]
    rdi = t170;

    // 0x140ea4076: add rax, rdi
    rax = t171;

    // 0x140ea407d: mov r15, rdi
    r15 = v5502;

    // 0x140ea4080: add rdi, r12
    rdi = t172;

    // 0x140ea4094: mov rsi, r12
    rsi = v5550;

    // 0x140ea409b: mov rax, r12
    rax = v5550;

    // 0x140ea40b3: mov rcx, rax
    rcx = v5594;

    // 0x140ea40b6: mov r8, qword ptr [rbp - 0x28]
    r8 = v4042;

    // 0x140ea40ba: sub rcx, r8
    rcx = t173;

    // 0x140ea40bd: sub rcx, qword ptr [rbp - 0x90]
    rcx = t174;

    // 0x140ea40c4: sub rcx, qword ptr [rbp - 0x10]
    rcx = t175;

    // 0x140ea40c8: mov r9, qword ptr [rbp - 0x88]
    r9 = v4826;

    // 0x140ea40cf: sub rcx, r9
    rcx = v5621;

    // 0x140ea40d2: mov r10, qword ptr [rbp - 0x70]
    r10 = v5280;

    // 0x140ea40d6: sub rcx, r10
    rcx = v5631;

    // 0x140ea40e3: add rsi, rcx
    rsi = t176;

    // 0x140ea40e6: mov rcx, r8
    rcx = v5603;

    // 0x140ea40e9: add rcx, r11
    rcx = t177;

    // 0x140ea40ec: add rcx, qword ptr [rbp - 0xb0]
    rcx = t178;

    // 0x140ea40f3: add rcx, r9
    rcx = v5669;

    // 0x140ea40f6: add rcx, r10
    rcx = v5677;

    // 0x140ea4103: add r8, rcx
    r8 = t179;

    // 0x140ea4106: mov rcx, qword ptr [rbp - 8]
    rcx = v5436;

    // 0x140ea410e: add r8, rsi
    r8 = v5695;

    // 0x140ea4111: mov r12, r8
    r12 = v5709;

    // 0x140ea4122: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2818;

    // 0x140ea4136: or rsi, qword ptr [rbp - 0xd8]
    rsi = v2910;

    // 0x140ea413d: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3264;

    // 0x140ea4144: mov r11, rbx
    r11 = v5350;

    // 0x140ea4147: sub r9, rbx
    r9 = t180;

    // 0x140ea414a: mov r8, qword ptr [rbp - 0x38]
    r8 = v4395;

    // 0x140ea414e: or r8, qword ptr [rbp - 0x30]
    r8 = v5771;

    // 0x140ea4152: or rsi, rcx
    rsi = v5703;

    // 0x140ea4155: or rsi, r8
    rsi = v5773;

    // 0x140ea4158: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4986;

    // 0x140ea415c: or rsi, rbx
    rsi = v5787;

    // 0x140ea415f: imul r9, rsi
    r9 = t181;

    // 0x140ea4163: add r9, r11
    r9 = t182;

    // 0x140ea4166: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3117;

    // 0x140ea4171: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2894;

    // 0x140ea4178: sub r13, r12
    r13 = v5456;

    // 0x140ea417b: imul r13, qword ptr [rbp - 0x48]
    r13 = t183;

    // 0x140ea4180: lea r9, [r12 + r13]
    r9 = v5849;

    // 0x140ea4184: sub rdx, r9
    rdx = t184;

    // 0x140ea4187: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3919;

    // 0x140ea4192: add r9, rdx
    r9 = v5853;

    // 0x140ea4195: add rdx, r13
    rdx = v5849;

    // 0x140ea4198: neg rdx
    rdx = t185;

    // 0x140ea419b: mov r11, rdx
    r11 = v5885;

    // 0x140ea419e: sub r11, r12
    r11 = v5893;

    // 0x140ea41a1: add r11, qword ptr [rbp - 0x58]
    r11 = t186;

    // 0x140ea41a5: imul r11, qword ptr [rbp - 0x40]
    r11 = v5903;

    // 0x140ea41aa: add r9, r11
    r9 = t187;

    // 0x140ea41ad: sub rdx, r11
    rdx = t188;

    // 0x140ea41b4: mov r11, rbx
    r11 = v5794;

    // 0x140ea41b7: or r8, rbx
    r8 = v5773;

    // 0x140ea41ba: imul r8, rdx
    r8 = t189;

    // 0x140ea41be: add r14, rdx
    r14 = v5923;

    // 0x140ea41c1: add r9, r8
    r9 = t190;

    // 0x140ea41c4: sub r14, r8
    r14 = t191;

    // 0x140ea41c7: mov rbx, qword ptr [rbp - 8]
    rbx = v5436;

    // 0x140ea41cf: add r14, r9
    r14 = v5956;

    // 0x140ea41d2: mov r12, qword ptr [rbp - 0x20]
    r12 = v3117;

    // 0x140ea41de: mov r8, qword ptr [rbp - 0x80]
    r8 = v5365;

    // 0x140ea41e2: sub r8, r10
    r8 = t192;

    // 0x140ea41ef: add rdx, r8
    rdx = t193;

    // 0x140ea41f2: imul rdx, rsi
    rdx = t194;

    // 0x140ea4203: add rsi, rdx
    rsi = v6019;

    // 0x140ea420e: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5512;

    // 0x140ea4216: mov r8, rcx
    r8 = v5863;

    // 0x140ea4219: sub r15, rdx
    r15 = v5531;

    // 0x140ea4226: add rcx, r15
    rcx = t195;

    // 0x140ea4229: mov r10, qword ptr [rbp - 0x30]
    r10 = v4813;

    // 0x140ea4231: sub rdi, rdx
    rdi = v5533;

    // 0x140ea4234: mov r9, rdx
    r9 = v6054;

    // 0x140ea4237: sub rdi, rcx
    rdi = v6084;

    // 0x140ea4244: add rdx, rdi
    rdx = t196;

    // 0x140ea424b: sub r15, rcx
    r15 = v6060;

    // 0x140ea424e: sub r15, rdx
    r15 = v6116;

    // 0x140ea425b: add r15, rsi
    r15 = t197;

    // 0x140ea425e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3473;

    // 0x140ea4262: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5348;

    // 0x140ea4266: add rsi, rdi
    rsi = t198;

    // 0x140ea4269: add rsi, r9
    rsi = v6146;

    // 0x140ea426c: add rsi, rcx
    rsi = v6154;

    // 0x140ea426f: add rsi, rdx
    rsi = v6162;

    // 0x140ea427c: add rcx, rsi
    rcx = t199;

    // 0x140ea4283: mov r14, rbx
    r14 = v5972;

    // 0x140ea4286: add rcx, r15
    rcx = v6180;

    // 0x140ea429f: mov rbx, qword ptr [rbp - 0x98]
    rbx = v5352;

    // 0x140ea42aa: add rdx, rcx
    rdx = v6221;

    // 0x140ea42ba: add rsi, qword ptr [rbp - 0xa8]
    rsi = t200;

    // 0x140ea42d3: sub rcx, rsi
    rcx = v6215;

    // 0x140ea42d6: add rsi, rdx
    rsi = v6251;

    // 0x140ea42e3: add rdx, rsi
    rdx = v6275;

    // 0x140ea42ea: add rdx, rcx
    rdx = v6277;

    // 0x140ea42f5: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3992;

    // 0x140ea42fc: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5483;

    // 0x140ea4317: sub rax, rcx
    rax = v6334;

    // 0x140ea432a: add rsi, rcx
    rsi = v6360;

    // 0x140ea433e: add rax, rdx
    rax = v6378;

    // 0x140ea4368: mov rax, qword ptr [rbp - 0x48]
    rax = v3595;

    // 0x140ea436c: imul rcx, rax
    rcx = t201;

    // 0x140ea437a: imul rdx, rax
    rdx = t202;

    // 0x140ea4388: lea rsi, [rdx + rdi]
    rsi = t203;

    // 0x140ea4390: mov rax, qword ptr [rbp - 0x38]
    rax = v4395;

    // 0x140ea4394: or rax, qword ptr [rbp - 0x40]
    rax = t204;

    // 0x140ea4398: sub rdx, rsi
    rdx = v6440;

    // 0x140ea43a5: add r9, rdx
    r9 = t205;

    // 0x140ea43a8: imul r9, rax
    r9 = t206;

    // 0x140ea43ac: sub rdx, r9
    rdx = t207;

    // 0x140ea43b9: add rax, rdx
    rax = t208;

    // 0x140ea43c0: sub rdx, rax
    rdx = v6483;

    // 0x140ea43cd: add r8, rdx
    r8 = t209;

    // 0x140ea43d4: sub rdx, r8
    rdx = v6505;

    // 0x140ea43d7: add rdx, rdi
    rdx = t210;

    // 0x140ea43de: add rcx, rbx
    rcx = t211;

    // 0x140ea43e1: add rcx, rsi
    rcx = v6547;

    // 0x140ea43e4: add rcx, r9
    rcx = t212;

    // 0x140ea43e7: add rcx, rax
    rcx = v6563;

    // 0x140ea43ea: add rcx, r8
    rcx = v6571;

    // 0x140ea43ed: add rcx, rdx
    rcx = v6579;

    // 0x140ea43fa: add rax, rcx
    rax = t213;

    // 0x140ea43fd: add rax, qword ptr [rbp - 0x10]
    rax = t214;

    // 0x140ea4408: pop rbp
    rbp = v2057;

    // 0x14039ffcb: mov rsp, r12
    rsp = v5986;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5807;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5978;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdx = v6033;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039ffdb: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t215;
    *(uint8_t*)0x7fff001fee4e = t216;
    *(uint8_t*)0x7fff001fee4d = t217;
    *(uint8_t*)0x7fff001fee4c = t218;
    *(uint8_t*)0x7fff001fee4b = t219;
    *(uint8_t*)0x7fff001fee4a = t220;
    *(uint8_t*)0x7fff001fee49 = t221;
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
    *(uint8_t*)0x7fff001fee77 = t222;
    *(uint8_t*)0x7fff001fee76 = t223;
    *(uint8_t*)0x7fff001fee75 = t224;
    *(uint8_t*)0x7fff001fee74 = t225;
    *(uint8_t*)0x7fff001fee73 = t226;
    *(uint8_t*)0x7fff001fee72 = t227;
    *(uint8_t*)0x7fff001fee71 = t228;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t229;
    *(uint8_t*)0x7fff001fee96 = t230;
    *(uint8_t*)0x7fff001fee95 = t231;
    *(uint8_t*)0x7fff001fee94 = t232;
    *(uint8_t*)0x7fff001fee93 = t233;
    *(uint8_t*)0x7fff001fee92 = t234;
    *(uint8_t*)0x7fff001fee91 = t235;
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
    *(uint8_t*)0x7fff001feecf = t236;
    *(uint8_t*)0x7fff001feece = t237;
    *(uint8_t*)0x7fff001feecd = t238;
    *(uint8_t*)0x7fff001feecc = t239;
    *(uint8_t*)0x7fff001feecb = t240;
    *(uint8_t*)0x7fff001feeca = t241;
    *(uint8_t*)0x7fff001feec9 = t242;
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
    *(uint8_t*)0x7fff001fee27 = t243;
    *(uint8_t*)0x7fff001fee26 = t244;
    *(uint8_t*)0x7fff001fee25 = t245;
    *(uint8_t*)0x7fff001fee24 = t246;
    *(uint8_t*)0x7fff001fee23 = t247;
    *(uint8_t*)0x7fff001fee22 = t248;
    *(uint8_t*)0x7fff001fee21 = t249;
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
    *(uint8_t*)0x7fff001fef2f = t250;
    *(uint8_t*)0x7fff001fef2e = t251;
    *(uint8_t*)0x7fff001fef2d = t252;
    *(uint8_t*)0x7fff001fef2c = t253;
    *(uint8_t*)0x7fff001fef2b = t254;
    *(uint8_t*)0x7fff001fef2a = t255;
    *(uint8_t*)0x7fff001fef29 = t256;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t257;
    *(uint8_t*)0x7fff001fef3e = t258;
    *(uint8_t*)0x7fff001fef3d = t259;
    *(uint8_t*)0x7fff001fef3c = t260;
    *(uint8_t*)0x7fff001fef3b = t261;
    *(uint8_t*)0x7fff001fef3a = t262;
    *(uint8_t*)0x7fff001fef39 = t263;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t264;
    *(uint8_t*)0x7fff001fef46 = t265;
    *(uint8_t*)0x7fff001fef45 = t266;
    *(uint8_t*)0x7fff001fef44 = t267;
    *(uint8_t*)0x7fff001fef43 = t268;
    *(uint8_t*)0x7fff001fef42 = t269;
    *(uint8_t*)0x7fff001fef41 = t270;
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
    *(uint8_t*)0x7fff001fef67 = t271;
    *(uint8_t*)0x7fff001fef66 = t272;
    *(uint8_t*)0x7fff001fef65 = t273;
    *(uint8_t*)0x7fff001fef64 = t274;
    *(uint8_t*)0x7fff001fef63 = t275;
    *(uint8_t*)0x7fff001fef62 = t276;
    *(uint8_t*)0x7fff001fef61 = t277;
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
    *(uint8_t*)0x7fff001fef97 = t278;
    *(uint8_t*)0x7fff001fef96 = t279;
    *(uint8_t*)0x7fff001fef95 = t280;
    *(uint8_t*)0x7fff001fef94 = t281;
    *(uint8_t*)0x7fff001fef93 = t282;
    *(uint8_t*)0x7fff001fef92 = t283;
    *(uint8_t*)0x7fff001fef91 = t284;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t285;
    *(uint8_t*)0x7fff001fef9e = t286;
    *(uint8_t*)0x7fff001fef9d = t287;
    *(uint8_t*)0x7fff001fef9c = t288;
    *(uint8_t*)0x7fff001fef9b = t289;
    *(uint8_t*)0x7fff001fef9a = t290;
    *(uint8_t*)0x7fff001fef99 = t291;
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
    *(uint8_t*)0x7fff001fefb7 = t292;
    *(uint8_t*)0x7fff001fefb6 = t293;
    *(uint8_t*)0x7fff001fefb5 = t294;
    *(uint8_t*)0x7fff001fefb4 = t295;
    *(uint8_t*)0x7fff001fefb3 = t296;
    *(uint8_t*)0x7fff001fefb2 = t297;
    *(uint8_t*)0x7fff001fefb1 = t298;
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

    // 0x1403a06ef: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d0e7a6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d0e7b4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141d0e7c6: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141d0e7db: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x140ea3788: push rbp
    *(uint8_t*)0x7fff001fee37 = t271;
    *(uint8_t*)0x7fff001fee36 = t272;
    *(uint8_t*)0x7fff001fee35 = t273;
    *(uint8_t*)0x7fff001fee34 = t274;
    *(uint8_t*)0x7fff001fee33 = t275;
    *(uint8_t*)0x7fff001fee32 = t276;
    *(uint8_t*)0x7fff001fee31 = t277;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ea37d4: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xeeae862f628d94a8;

    // 0x140ea37ea: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x12eddb4dcf63d4e4;

    // 0x140ea3805: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x12eddb4dcf63d4e3;

    // 0x140ea3810: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2910;

    // 0x140ea3823: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2936;

    // 0x140ea3831: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2894;

    // 0x140ea38b5: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ea38c5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ea38d7: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x89;
    *(uint8_t*)0x7fff001fedde = 0x62;
    *(uint8_t*)0x7fff001feddd = 0xbf;
    *(uint8_t*)0x7fff001feddc = 0xaf;
    *(uint8_t*)0x7fff001feddb = 0x5b;
    *(uint8_t*)0x7fff001fedda = 0xb9;
    *(uint8_t*)0x7fff001fedd9 = 0x7d;
    *(uint64_t*)0x7fff001fedd8 = v3165;

    // 0x140ea3908: mov ecx, esi
    *(bytes<0>*)<sym> = t299;

    // 0x140ea393d: mov ecx, esi
    *(bytes<0>*)<sym> = t300;

    // 0x140ea3968: mov ecx, esi
    *(bytes<0>*)<sym> = t301;

    // 0x140ea3988: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t302;
    *(uint8_t*)0x7fff001fed6e = t303;
    *(uint8_t*)0x7fff001fed6d = t304;
    *(uint8_t*)0x7fff001fed6c = t305;
    *(uint8_t*)0x7fff001fed6b = t306;
    *(uint8_t*)0x7fff001fed6a = t307;
    *(uint8_t*)0x7fff001fed69 = t308;
    *(uint64_t*)0x7fff001fed68 = v3264;

    // 0x140ea39a5: mov ecx, esi
    *(bytes<0>*)<sym> = t309;

    // 0x140ea39d1: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t310;
    *(uint8_t*)0x7fff001fede6 = t311;
    *(uint8_t*)0x7fff001fede5 = t312;
    *(uint8_t*)0x7fff001fede4 = t313;
    *(uint8_t*)0x7fff001fede3 = t314;
    *(uint8_t*)0x7fff001fede2 = t315;
    *(uint8_t*)0x7fff001fede1 = t316;
    *(uint64_t*)0x7fff001fede0 = v3473;

    // 0x140ea3a0e: mov ecx, esi
    *(bytes<0>*)<sym> = t317;

    // 0x140ea3a27: cmp r11, rcx
    *(bytes<0>*)<sym> = t318;

    // 0x140ea3a34: and r14d, edi
    *(bytes<0>*)<sym> = t319;

    // 0x140ea3a37: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t320;
    *(uint8_t*)0x7fff001fedee = t321;
    *(uint8_t*)0x7fff001feded = t322;
    *(uint8_t*)0x7fff001fedec = t323;
    *(uint8_t*)0x7fff001fedeb = t324;
    *(uint8_t*)0x7fff001fedea = t325;
    *(uint8_t*)0x7fff001fede9 = t326;
    *(uint64_t*)0x7fff001fede8 = v3595;

    // 0x140ea3a42: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xee;
    *(uint64_t*)0x7fff001fee10 = v3117;

    // 0x140ea3b3b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8c4616631ef3343d;

    // 0x140ea3b4b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3919;

    // 0x140ea3b81: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0xad;
    *(uint8_t*)0x7fff001fed76 = 0x74;
    *(uint8_t*)0x7fff001fed75 = 0xd5;
    *(uint8_t*)0x7fff001fed74 = 0xda;
    *(uint8_t*)0x7fff001fed73 = 0x96;
    *(uint8_t*)0x7fff001fed72 = 0xf8;
    *(uint8_t*)0x7fff001fed71 = 0x88;
    *(uint64_t*)0x7fff001fed70 = v3992;

    // 0x140ea3bd6: mov ecx, esi
    *(bytes<0>*)<sym> = t327;

    // 0x140ea3c01: mov ecx, esi
    *(bytes<0>*)<sym> = t328;

    // 0x140ea3c37: mov ecx, esi
    *(bytes<0>*)<sym> = t329;

    // 0x140ea3c66: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4265;

    // 0x140ea3ca4: mov ecx, esi
    *(bytes<0>*)<sym> = t330;

    // 0x140ea3cc0: cmp r11, rcx
    *(bytes<0>*)<sym> = t331;

    // 0x140ea3ccc: movzx ecx, r12b
    *(bytes<0>*)<sym> = t332;
    *(bytes<0>*)<sym> = t333;

    // 0x140ea3cd0: and esi, ecx
    *(bytes<0>*)<sym> = t334;

    // 0x140ea3cd5: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t335;
    *(uint8_t*)0x7fff001fedfe = t336;
    *(uint8_t*)0x7fff001fedfd = t337;
    *(uint8_t*)0x7fff001fedfc = t338;
    *(uint8_t*)0x7fff001fedfb = t339;
    *(uint8_t*)0x7fff001fedfa = t340;
    *(uint8_t*)0x7fff001fedf9 = t341;
    *(uint64_t*)0x7fff001fedf8 = v4395;

    // 0x140ea3cfc: mov ecx, esi
    *(bytes<0>*)<sym> = t342;

    // 0x140ea3d0e: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t343;
    *(uint8_t*)0x7fff001fee0e = t344;
    *(uint8_t*)0x7fff001fee0d = t345;
    *(uint8_t*)0x7fff001fee0c = t346;
    *(uint8_t*)0x7fff001fee0b = t347;
    *(uint8_t*)0x7fff001fee0a = t348;
    *(uint8_t*)0x7fff001fee09 = t349;
    *(uint64_t*)0x7fff001fee08 = v4042;

    // 0x140ea3d43: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0xbb;
    *(uint8_t*)0x7fff001fed96 = 0x5c;
    *(uint8_t*)0x7fff001fed95 = 0x3;
    *(uint8_t*)0x7fff001fed94 = 0x40;
    *(uint8_t*)0x7fff001fed93 = 0x5a;
    *(uint8_t*)0x7fff001fed92 = 0x2d;
    *(uint8_t*)0x7fff001fed91 = 0xb1;
    *(uint64_t*)0x7fff001fed90 = v2818;

    // 0x140ea3d5b: mov ecx, esi
    *(bytes<0>*)<sym> = t350;

    // 0x140ea3d64: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t351;
    *(uint8_t*)0x7fff001fee26 = t352;
    *(uint8_t*)0x7fff001fee25 = t353;
    *(uint8_t*)0x7fff001fee24 = t354;
    *(uint8_t*)0x7fff001fee23 = t355;
    *(uint8_t*)0x7fff001fee22 = t356;
    *(uint8_t*)0x7fff001fee21 = t357;
    *(uint64_t*)0x7fff001fee20 = v4590;

    // 0x140ea3d6c: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t358;
    *(uint8_t*)0x7fff001fed86 = t359;
    *(uint8_t*)0x7fff001fed85 = t360;
    *(uint8_t*)0x7fff001fed84 = t361;
    *(uint8_t*)0x7fff001fed83 = t362;
    *(uint8_t*)0x7fff001fed82 = t363;
    *(uint8_t*)0x7fff001fed81 = t364;
    *(uint64_t*)0x7fff001fed80 = v4605;

    // 0x140ea3d73: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t365;
    *(uint8_t*)0x7fff001feda6 = t366;
    *(uint8_t*)0x7fff001feda5 = t367;
    *(uint8_t*)0x7fff001feda4 = t368;
    *(uint8_t*)0x7fff001feda3 = t369;
    *(uint8_t*)0x7fff001feda2 = t370;
    *(uint8_t*)0x7fff001feda1 = t371;
    *(uint64_t*)0x7fff001feda0 = v4293;

    // 0x140ea3dae: mov ecx, esi
    *(bytes<0>*)<sym> = t372;

    // 0x140ea3de8: mov ecx, esi
    *(bytes<0>*)<sym> = t373;

    // 0x140ea3e1e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4813;

    // 0x140ea3e26: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4826;

    // 0x140ea3e57: mov ecx, esi
    *(bytes<0>*)<sym> = t374;

    // 0x140ea3e75: cmp r11, rcx
    *(bytes<0>*)<sym> = t375;

    // 0x140ea3e9f: mov ecx, esi
    *(bytes<0>*)<sym> = t376;

    // 0x140ea3ead: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4986;

    // 0x140ea3ebb: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t377;
    *(uint8_t*)0x7fff001fed8e = t378;
    *(uint8_t*)0x7fff001fed8d = t379;
    *(uint8_t*)0x7fff001fed8c = t380;
    *(uint8_t*)0x7fff001fed8b = t381;
    *(uint8_t*)0x7fff001fed8a = t382;
    *(uint8_t*)0x7fff001fed89 = t383;
    *(uint64_t*)0x7fff001fed88 = v5017;

    // 0x140ea3f9f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5280;

    // 0x140ea3fe4: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v5352;

    // 0x140ea3ff2: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t384;
    *(uint8_t*)0x7fff001fedb6 = t385;
    *(uint8_t*)0x7fff001fedb5 = t386;
    *(uint8_t*)0x7fff001fedb4 = t387;
    *(uint8_t*)0x7fff001fedb3 = t388;
    *(uint8_t*)0x7fff001fedb2 = t389;
    *(uint8_t*)0x7fff001fedb1 = t390;
    *(uint64_t*)0x7fff001fedb0 = v5365;

    // 0x140ea4008: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x7fff001ff00f = 0x89;
    *(uint8_t*)0x7fff001ff00e = 0x62;
    *(uint8_t*)0x7fff001ff00d = 0xbf;
    *(uint8_t*)0x7fff001ff00c = 0xaf;
    *(uint8_t*)0x7fff001ff00b = 0x5b;
    *(uint8_t*)0x7fff001ff00a = 0xb9;
    *(uint8_t*)0x7fff001ff009 = 0x7d;
    *(uint64_t*)0x7fff001ff008 = v5380;

    // 0x140ea4023: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x202a175750e71df3;

    // 0x140ea4033: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5436;

    // 0x140ea405a: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x55;
    *(uint8_t*)0x7fff001fedd6 = 0x5c;
    *(uint8_t*)0x7fff001fedd5 = 0xd4;
    *(uint8_t*)0x7fff001fedd4 = 0x41;
    *(uint8_t*)0x7fff001fedd3 = 0xd0;
    *(uint8_t*)0x7fff001fedd2 = 0x6e;
    *(uint8_t*)0x7fff001fedd1 = 0xfa;
    *(uint64_t*)0x7fff001fedd0 = v5348;

    // 0x140ea4064: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0xaa;
    *(uint8_t*)0x7fff001fee1e = 0xa3;
    *(uint8_t*)0x7fff001fee1d = 0x2b;
    *(uint8_t*)0x7fff001fee1c = 0xbe;
    *(uint8_t*)0x7fff001fee1b = 0x2f;
    *(uint8_t*)0x7fff001fee1a = 0x91;
    *(uint8_t*)0x7fff001fee19 = 0x5;
    *(uint64_t*)0x7fff001fee18 = v5483;

    // 0x140ea4079: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t391;
    *(uint8_t*)0x7fff001fedce = t392;
    *(uint8_t*)0x7fff001fedcd = t393;
    *(uint8_t*)0x7fff001fedcc = t394;
    *(uint8_t*)0x7fff001fedcb = t395;
    *(uint8_t*)0x7fff001fedca = t396;
    *(uint8_t*)0x7fff001fedc9 = t397;
    *(uint64_t*)0x7fff001fedc8 = v5512;

    // 0x140ea4114: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t398;
    *(uint8_t*)0x7fff001fee26 = t399;
    *(uint8_t*)0x7fff001fee25 = t400;
    *(uint8_t*)0x7fff001fee24 = t401;
    *(uint8_t*)0x7fff001fee23 = t402;
    *(uint8_t*)0x7fff001fee22 = t403;
    *(uint8_t*)0x7fff001fee21 = t404;
    *(uint64_t*)0x7fff001fee20 = v5709;

    // 0x140ea416a: mov qword ptr [rcx], r12
    *(uint8_t*)0x7fff001fee47 = t405;
    *(uint8_t*)0x7fff001fee46 = t406;
    *(uint8_t*)0x7fff001fee45 = t407;
    *(uint8_t*)0x7fff001fee44 = t408;
    *(uint8_t*)0x7fff001fee43 = t409;
    *(uint8_t*)0x7fff001fee42 = t410;
    *(uint8_t*)0x7fff001fee41 = t411;
    *(uint64_t*)0x7fff001fee40 = v5717;

    // 0x140ea416d: mov qword ptr [rcx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t412;
    *(uint8_t*)0x7fff001fee4e = t413;
    *(uint8_t*)0x7fff001fee4d = t414;
    *(uint8_t*)0x7fff001fee4c = t415;
    *(uint8_t*)0x7fff001fee4b = t416;
    *(uint8_t*)0x7fff001fee4a = t417;
    *(uint8_t*)0x7fff001fee49 = t418;
    *(uint64_t*)0x7fff001fee48 = v5807;

    // 0x140ea41d6: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t419;
    *(uint8_t*)0x7fff001fef36 = t420;
    *(uint8_t*)0x7fff001fef35 = t421;
    *(uint8_t*)0x7fff001fef34 = t422;
    *(uint8_t*)0x7fff001fef33 = t423;
    *(uint8_t*)0x7fff001fef32 = t424;
    *(uint8_t*)0x7fff001fef31 = t425;
    *(uint64_t*)0x7fff001fef30 = v5978;

    // 0x140ea4206: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t426;
    *(uint8_t*)0x7fff001fefb6 = t427;
    *(uint8_t*)0x7fff001fefb5 = t428;
    *(uint8_t*)0x7fff001fefb4 = t429;
    *(uint8_t*)0x7fff001fefb3 = t430;
    *(uint8_t*)0x7fff001fefb2 = t431;
    *(uint8_t*)0x7fff001fefb1 = t432;
    *(uint64_t*)0x7fff001fefb0 = v6033;

    // 0x140ea4289: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t433;
    *(uint8_t*)0x7fff001fefde = t434;
    *(uint8_t*)0x7fff001fefdd = t435;
    *(uint8_t*)0x7fff001fefdc = t436;
    *(uint8_t*)0x7fff001fefdb = t437;
    *(uint8_t*)0x7fff001fefda = t438;
    *(uint8_t*)0x7fff001fefd9 = t439;
    *(uint64_t*)0x7fff001fefd8 = v6194;

    // 0x140ea42ed: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x9c;
    *(uint8_t*)0x7fff001fefe6 = 0xb2;
    *(uint8_t*)0x7fff001fefe5 = 0x9b;
    *(uint8_t*)0x7fff001fefe4 = 0x11;
    *(uint8_t*)0x7fff001fefe3 = 0xf6;
    *(uint8_t*)0x7fff001fefe2 = 0x30;
    *(uint8_t*)0x7fff001fefe1 = 0x99;
    *(uint64_t*)0x7fff001fefe0 = v6289;

    // 0x140ea4341: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xa0;
    *(uint8_t*)0x7fff001fefee = 0x8e;
    *(uint8_t*)0x7fff001fefed = 0x8d;
    *(uint8_t*)0x7fff001fefec = 0x6;
    *(uint8_t*)0x7fff001fefeb = 0x4c;
    *(uint8_t*)0x7fff001fefea = 0x45;
    *(uint8_t*)0x7fff001fefe9 = 0xa9;
    *(uint64_t*)0x7fff001fefe8 = v6390;

    // 0x140ea4356: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0x76;
    *(uint8_t*)0x7fff001feff6 = 0xad;
    *(uint8_t*)0x7fff001feff5 = 0xaf;
    *(uint8_t*)0x7fff001feff4 = 0xe1;
    *(uint8_t*)0x7fff001feff3 = 0xf5;
    *(uint8_t*)0x7fff001feff2 = 0xe7;
    *(uint8_t*)0x7fff001feff1 = 0xa7;
    *(uint64_t*)0x7fff001feff0 = v6411;

    // 0x14039ffce: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xff;
    *(uint64_t*)0x7fff001fee38 = 0x14039ffd3;

    // 0x14039ffdb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xff;
    *(uint64_t*)0x7fff001feff8 = 0x14039ffdf;

    // 0x8962bfaf5bb97d89: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t440;
    *(uint8_t*)0x8962bfaf5bb97d89 = t440;

    // 0x8962bfaf5bb97d8b: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t441;
    *(uint8_t*)0x8962bfaf5bb97d89 = t441;

    // 0x8962bfaf5bb97d8d: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t442;
    *(uint8_t*)0x8962bfaf5bb97d89 = t442;

    // 0x8962bfaf5bb97d8f: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t443;
    *(uint8_t*)0x8962bfaf5bb97d89 = t443;

    // 0x8962bfaf5bb97d91: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t444;
    *(uint8_t*)0x8962bfaf5bb97d89 = t444;

    // 0x8962bfaf5bb97d93: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t445;
    *(uint8_t*)0x8962bfaf5bb97d89 = t445;

    // 0x8962bfaf5bb97d95: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t446;
    *(uint8_t*)0x8962bfaf5bb97d89 = t446;

    // 0x8962bfaf5bb97d97: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t447;
    *(uint8_t*)0x8962bfaf5bb97d89 = t447;

    // 0x8962bfaf5bb97d99: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t448;
    *(uint8_t*)0x8962bfaf5bb97d89 = t448;

    // 0x8962bfaf5bb97d9b: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t449;
    *(uint8_t*)0x8962bfaf5bb97d89 = t449;

    // 0x8962bfaf5bb97d9d: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t450;
    *(uint8_t*)0x8962bfaf5bb97d89 = t450;

    // 0x8962bfaf5bb97d9f: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t451;
    *(uint8_t*)0x8962bfaf5bb97d89 = t451;

    // 0x8962bfaf5bb97da1: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t452;
    *(uint8_t*)0x8962bfaf5bb97d89 = t452;

    // 0x8962bfaf5bb97da3: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t453;
    *(uint8_t*)0x8962bfaf5bb97d89 = t453;

    // 0x8962bfaf5bb97da5: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t454;
    *(uint8_t*)0x8962bfaf5bb97d89 = t454;

    // 0x8962bfaf5bb97da7: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t455;
    *(uint8_t*)0x8962bfaf5bb97d89 = t455;

    // 0x8962bfaf5bb97da9: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t456;
    *(uint8_t*)0x8962bfaf5bb97d89 = t456;

    // 0x8962bfaf5bb97dab: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t457;
    *(uint8_t*)0x8962bfaf5bb97d89 = t457;

    // 0x8962bfaf5bb97dad: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t458;
    *(uint8_t*)0x8962bfaf5bb97d89 = t458;

    // 0x8962bfaf5bb97daf: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t459;
    *(uint8_t*)0x8962bfaf5bb97d89 = t459;

    // 0x8962bfaf5bb97db1: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t460;
    *(uint8_t*)0x8962bfaf5bb97d89 = t460;

    // 0x8962bfaf5bb97db3: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t461;
    *(uint8_t*)0x8962bfaf5bb97d89 = t461;

    // 0x8962bfaf5bb97db5: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t462;
    *(uint8_t*)0x8962bfaf5bb97d89 = t462;

    // 0x8962bfaf5bb97db7: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t463;
    *(uint8_t*)0x8962bfaf5bb97d89 = t463;

    // 0x8962bfaf5bb97db9: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t464;
    *(uint8_t*)0x8962bfaf5bb97d89 = t464;

    // 0x8962bfaf5bb97dbb: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t465;
    *(uint8_t*)0x8962bfaf5bb97d89 = t465;

    // 0x8962bfaf5bb97dbd: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t466;
    *(uint8_t*)0x8962bfaf5bb97d89 = t466;

    // 0x8962bfaf5bb97dbf: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t467;
    *(uint8_t*)0x8962bfaf5bb97d89 = t467;

    // 0x8962bfaf5bb97dc1: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t468;
    *(uint8_t*)0x8962bfaf5bb97d89 = t468;

    // 0x8962bfaf5bb97dc3: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t469;
    *(uint8_t*)0x8962bfaf5bb97d89 = t469;

    // 0x8962bfaf5bb97dc5: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t470;
    *(uint8_t*)0x8962bfaf5bb97d89 = t470;

    // 0x8962bfaf5bb97dc7: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t471;
    *(uint8_t*)0x8962bfaf5bb97d89 = t471;

    // 0x8962bfaf5bb97dc9: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t472;
    *(uint8_t*)0x8962bfaf5bb97d89 = t472;

    // 0x8962bfaf5bb97dcb: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t473;
    *(uint8_t*)0x8962bfaf5bb97d89 = t473;

    // 0x8962bfaf5bb97dcd: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t474;
    *(uint8_t*)0x8962bfaf5bb97d89 = t474;

    // 0x8962bfaf5bb97dcf: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t475;
    *(uint8_t*)0x8962bfaf5bb97d89 = t475;

    // 0x8962bfaf5bb97dd1: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t476;
    *(uint8_t*)0x8962bfaf5bb97d89 = t476;

    // 0x8962bfaf5bb97dd3: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t477;
    *(uint8_t*)0x8962bfaf5bb97d89 = t477;

    // 0x8962bfaf5bb97dd5: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t478;
    *(uint8_t*)0x8962bfaf5bb97d89 = t478;

    // 0x8962bfaf5bb97dd7: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t479;
    *(uint8_t*)0x8962bfaf5bb97d89 = t479;

    // 0x8962bfaf5bb97dd9: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t480;
    *(uint8_t*)0x8962bfaf5bb97d89 = t480;

    // 0x8962bfaf5bb97ddb: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t481;
    *(uint8_t*)0x8962bfaf5bb97d89 = t481;

    // 0x8962bfaf5bb97ddd: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = t482;
    *(uint8_t*)0x8962bfaf5bb97d89 = t482;
```
