# Devirtualized pseudocode — chain bdll_1803f477b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f477b` |
| seed | `0x70eb5bf116c8e6d9` |
| insns_emulated | `3524` |
| expected_insns | `813` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x53a4eff2cd5b2280` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 810 |
| raw mem_writes | 6362 |
| stmts after lifting | 2046 |
| constant-only writes before fold | 954 |
| constant-only writes after fold  | 954 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 416 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x53a4eff2cd5b2282
```

## CSE common sub-expressions

```
    t1 = (v2844 - v2842)
    t2 = (v2856 + v2846)
    t3 = (v2871 + v2863)
    t4 = (v2931 + v2846)
    t5 = (v2938 - v2881)
    t6 = (v2954 + v2946)
    t7 = (v2964 + v2881)
    t8 = (v2968 + v2782)
    t9 = (v3242 + 0xffffffffffffff88)
   t10 = -(v2968)
   t11 = (v3430 ^ v3428)
   t12 = (v3434 * v3428)
   t13 = (v3445 >> 0x3c)
   t14 = (v3454 >> 0x20)
   t15 = (v3456 >> (zext<64>(extract<7:0>(v3447)) & 0x3f))
   t16 = (v3463 ^ v3441)
   t17 = (v3479 ^ v3477)
   t18 = (v3481 * v3477)
   t19 = (v3492 >> 0x3c)
   t20 = (v3501 >> 0x20)
   t21 = (v3503 >> (zext<64>(extract<7:0>(v3494)) & 0x3f))
   t22 = (v3470 * v3428)
   t23 = (v3510 ^ v3488)
   t24 = (v3521 * v3477)
   t25 = (v3528 ^ v3517)
   t26 = (v3541 ^ v3539)
   t27 = (v3556 * v3539)
   t28 = (v3567 >> 0x3c)
   t29 = (v3576 >> 0x20)
   t30 = (v3578 >> (zext<64>(extract<7:0>(v3569)) & 0x3f))
   t31 = (v3592 ^ v3532)
   t32 = (v3585 ^ v3563)
   t33 = (v3601 * v3539)
   t34 = (v3608 ^ v3517)
   t35 = (v3619 ^ v3612)
   t36 = (v3630 ^ v3628)
   t37 = (v3632 * v3628)
   t38 = (v3643 >> 0x3c)
   t39 = (v3652 >> 0x20)
   t40 = (v3654 >> (zext<64>(extract<7:0>(v3645)) & 0x3f))
   t41 = (v3661 ^ v3639)
   t42 = (v3668 * v3628)
   t43 = (v3675 ^ v3517)
   t44 = (v3686 ^ v3679)
   t45 = (v3708 * v3695)
   t46 = (v3716 ^ v3714)
   t47 = (v3720 * v3714)
   t48 = (v3731 >> 0x3c)
   t49 = (v3740 >> 0x20)
   t50 = (v3742 >> (zext<64>(extract<7:0>(v3733)) & 0x3f))
   t51 = (v3749 ^ v3727)
   t52 = (v3767 ^ v3763)
   t53 = (v3771 * v3763)
   t54 = (v3782 >> 0x3c)
   t55 = (v3791 >> 0x20)
   t56 = (v3793 >> (zext<64>(extract<7:0>(v3784)) & 0x3f))
   t57 = (v3756 * v3714)
   t58 = (v3800 ^ v3778)
   t59 = (v3811 * v3763)
   t60 = (v3807 ^ v3818)
   t61 = (v3831 ^ v3829)
   t62 = (v3844 * v3829)
   t63 = (v3855 >> 0x3c)
   t64 = (v3864 >> 0x20)
   t65 = (v3866 >> (zext<64>(extract<7:0>(v3857)) & 0x3f))
   t66 = (v3880 ^ v3822)
   t67 = (v3873 ^ v3851)
   t68 = (v3889 * v3829)
   t69 = (v3896 ^ v3818)
   t70 = (v3907 ^ v3900)
   t71 = (v3909 | v3882)
   t72 = (v3925 ^ v3923)
   t73 = (v3927 * v3923)
   t74 = (v3938 >> 0x3c)
   t75 = (v3947 >> 0x20)
   t76 = (v3949 >> (zext<64>(extract<7:0>(v3940)) & 0x3f))
   t77 = (v3956 ^ v3934)
   t78 = (v3963 * v3923)
   t79 = (v3970 ^ v3818)
   t80 = (v3981 ^ v3974)
   t81 = (v3983 | v3916)
   t82 = concat(0x0, ((v4024 == 1) ? 0x1 : 0x0))
   t83 = (v3621 | v3594)
   t84 = (v4030 | v3688)
   t85 = concat(0x0, ((v4142 == 1) ? 0x1 : 0x0))
   t86 = concat(0x0, ((v4142 == 0) ? 0x1 : 0x0))
   t87 = zext<?>(v4167)
   t88 = zext<?>(v4170)
   t89 = (v4185 * v4178)
   t90 = (v4191 + v4187)
   t91 = (v4205 - v4218)
   t92 = (v4236 ^ v4234)
   t93 = (v4238 * v4234)
   t94 = (v4249 >> 0x3c)
   t95 = (v4258 >> 0x20)
   t96 = (v4260 >> (zext<64>(extract<7:0>(v4251)) & 0x3f))
   t97 = (v4267 ^ v4245)
   t98 = (v4283 ^ v4281)
   t99 = (v4285 * v4281)
  t100 = (v4296 >> 0x3c)
  t101 = (v4305 >> 0x20)
  t102 = (v4307 >> (zext<64>(extract<7:0>(v4298)) & 0x3f))
  t103 = (v4274 * v4234)
  t104 = (v4314 ^ v4292)
  t105 = (v4325 * v4281)
  t106 = (v4332 ^ v4321)
  t107 = (v4345 ^ v4343)
  t108 = (v4347 * v4343)
  t109 = (v4358 >> 0x3c)
  t110 = (v4367 >> 0x20)
  t111 = (v4369 >> (zext<64>(extract<7:0>(v4360)) & 0x3f))
  t112 = (v4383 + v4336)
  t113 = (v4376 ^ v4354)
  t114 = (v4393 * v4343)
  t115 = (v4400 ^ v4321)
  t116 = (v4411 ^ v4404)
  t117 = (v4422 ^ v4420)
  t118 = (v4424 * v4420)
  t119 = (v4435 >> 0x3c)
  t120 = (v4444 >> 0x20)
  t121 = (v4446 >> (zext<64>(extract<7:0>(v4437)) & 0x3f))
  t122 = (v4453 ^ v4431)
  t123 = (v4460 * v4420)
  t124 = (v4467 ^ v4321)
  t125 = (v4478 ^ v4471)
  t126 = (v4480 | v4413)
  t127 = concat(0x0, ((v4524 == 1) ? 0x1 : 0x0))
  t128 = (v4232 ^ v4528)
  t129 = (v4530 * v4528)
  t130 = (v4541 >> 0x3c)
  t131 = (v4550 >> 0x20)
  t132 = (v4552 >> (zext<64>(extract<7:0>(v4543)) & 0x3f))
  t133 = (v4559 ^ v4537)
  t134 = (v4566 * v4528)
  t135 = (v4573 ^ v4321)
  t136 = concat(0x0, ((v4599 == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v4792)
  t138 = (v4385 * v4793)
  t139 = (v4833 - v4829)
  t140 = (v4835 + 0x96cc)
  t141 = (v4822 - v4829)
  t142 = (v4855 - v4851)
  t143 = (v4871 + v4863)
  t144 = (v4895 ^ v4893)
  t145 = (v4897 * v4893)
  t146 = (v4908 >> 0x3c)
  t147 = (v4917 >> 0x20)
  t148 = (v4921 >> (zext<64>(extract<7:0>(v4910)) & 0x3f))
  t149 = zext<?>(v4937)
  t150 = (v4928 ^ v4919)
  t151 = (v4956 * v4893)
  t152 = (v4963 ^ v3517)
  t153 = (v4967 - v4829)
  t154 = (v4982 + v4974)
  t155 = (v4885 + v4829)
  t156 = (v5007 - v5003)
  t157 = (v4984 - v4885)
  t158 = (v5021 - v5017)
  t159 = (v5029 * v4938)
  t160 = (v5017 + v5037)
  t161 = (v5003 + v5041)
  t162 = (v5051 - v5043)
  t163 = (v5065 ^ v5061)
  t164 = (v5067 * v5061)
  t165 = (v5078 >> 0x3c)
  t166 = (v5087 >> 0x20)
  t167 = (v5089 >> (zext<64>(extract<7:0>(v5080)) & 0x3f))
  t168 = (v5096 ^ v5074)
  t169 = (v5103 * v5061)
  t170 = (v5110 ^ v3818)
  t171 = (v5114 - v5005)
  t172 = (v5151 - v4885)
  t173 = (v5153 - v5017)
  t174 = (v5161 - v5037)
  t175 = (v5189 + v5181)
  t176 = (v5199 + v5005)
  t177 = (v4885 + v5201)
  t178 = (v5220 + v5041)
  t179 = (v5244 + v5236)
  t180 = (v5300 | v4627)
  t181 = (v4627 + v5063)
  t182 = (v5311 - v5304)
  t183 = zext<?>(v5325)
  t184 = (v5326 + v5315)
  t185 = zext<?>(v5341)
  t186 = (v5339 - v5342)
  t187 = (v5290 ^ v4681)
  t188 = (v5368 - v5386)
  t189 = (v5386 + v5396)
  t190 = (v5419 - v5400)
  t191 = (v5396 + v5429)
  t192 = -(v5433)
  t193 = (v5449 * v4938)
  t194 = (v5457 & v5455)
  t195 = (v5313 & v5455)
  t196 = (v5323 & v5455)
  t197 = (v5349 & v5455)
  t198 = (v5302 >> 0x25)
  t199 = (v5298 >> 0x25)
  t200 = zext<?>(v5501)
  t201 = zext<?>(v5504)
  t202 = concat(0x0, (((~(v5521) & ~(v5525)) == 1) ? 0x1 : 0x0))
  t203 = concat(0x0, (((~(v5538) & ~(v5542)) == 1) ? 0x1 : 0x0))
  t204 = (v5351 & v5455)
  t205 = zext<?>(v5561)
  t206 = zext<?>(v5570)
  t207 = zext<?>(v5589)
  t208 = zext<?>(v5598)
  t209 = (v5599 << 0x25)
  t210 = (v5546 - v5614)
  t211 = (v5616 + v5607)
  t212 = (v5624 - v5429)
  t213 = (v5429 + v5614)
  t214 = (v5632 - v5451)
  t215 = (v5441 - v5451)
  t216 = (v5640 + v5451)
  t217 = (v5719 - v5721)
  t218 = concat(extract<63:8>(v5700), 0x1)
  t219 = concat(extract<63:8>(v5700), 0x0)
  t220 = (v5826 * v5723)
  t221 = (v5833 + v5721)
  t222 = (v5845 * v5717)
  t223 = (v5851 - v5837)
  t224 = (v5847 - v5837)
  t225 = (v5932 - v5579)
  t226 = (v5958 + v5579)
  t227 = (v5981 - v5983)
  t228 = (v5993 + v5983)
  t229 = (v6025 * v6027)
  t230 = (v6029 - v6018)
  t231 = (v6033 + v6041)
  t232 = (v6043 * v4793)
  t233 = (v6045 + v6018)
  t234 = (v6051 - v6049)
  t235 = (v6053 + v6041)
  t236 = (v6169 & v6167)
  t237 = (v6041 - v6063)
  t238 = (v6171 + v6178)
  t239 = (v6186 - v6018)
  t240 = (v6194 - v6045)
  t241 = (v6202 + v6210)
  t242 = (v6033 + v6178)
  t243 = (v6222 - v6045)
  t244 = (v6178 + v6053)
  t245 = (v6063 + v6049)
  t246 = (v6230 - v6256)
  t247 = (v6238 - v6256)
  t248 = (v6246 + v6256)
  t249 = (v6260 * v5824)
  t250 = (v6268 - v6284)
  t251 = (v6276 + v6284)
  t252 = (v6304 + v6296)
  t253 = (v6254 | v5824)
  t254 = (v6407 - v6409)
  t255 = (v6411 * v6419)
  t256 = (v6426 + v6409)
  t257 = (v6167 & v6480)
  t258 = (v6480 - v6489)
  t259 = (v6496 * v6419)
  t260 = (v6504 + v6489)
  t261 = (v6550 - v5005)
  t262 = (v6566 * v6391)
  t263 = (v6558 - v6568)
  t264 = (v6580 + v6572)
  t265 = (v6596 - v6568)
  t266 = (v6616 + v6614)
  t267 = (v6568 + v5201)
  t268 = (v6642 + v6634)
  t269 = (v6720 * v6391)
  t270 = (v6712 - v6722)
  t271 = (v6734 + v6726)
  t272 = (v6758 + v6756)
  t273 = (v6788 + v6722)
  t274 = (v6820 + v6812)
  t275 = (v6822 + v5258)
  t276 = (v7014 * v7012)
  t277 = (v7020 >> 0x20)
  t278 = (v7029 >> 0x3c)
  t279 = (v7022 >> (zext<64>(extract<7:0>(v7031)) & 0x3f))
  t280 = (v7038 ^ v7016)
  t281 = (v7047 * v7012)
  t282 = (v7054 ^ v7010)
  t283 = (v7065 * v7058)
  t284 = -(v7067)
  t285 = (v7083 * v7058)
  t286 = -(v7085)
  t287 = (v7101 * v7058)
  t288 = -(v7103)
  t289 = (v7119 * v7058)
  t290 = (v7125 ^ v7010)
  t291 = (v7127 ^ v7121)
  t292 = (v7141 * v7058)
  t293 = (v7147 - v7143)
  t294 = extract<63:56>(v2059)
  t295 = extract<55:48>(v2059)
  t296 = extract<47:40>(v2059)
  t297 = extract<39:32>(v2059)
  t298 = extract<31:24>(v2059)
  t299 = extract<23:16>(v2059)
  t300 = extract<15:8>(v2059)
  t301 = extract<63:56>(v2050)
  t302 = extract<55:48>(v2050)
  t303 = extract<47:40>(v2050)
  t304 = extract<39:32>(v2050)
  t305 = extract<31:24>(v2050)
  t306 = extract<23:16>(v2050)
  t307 = extract<15:8>(v2050)
  t308 = extract<63:56>(v2056)
  t309 = extract<55:48>(v2056)
  t310 = extract<47:40>(v2056)
  t311 = extract<39:32>(v2056)
  t312 = extract<31:24>(v2056)
  t313 = extract<23:16>(v2056)
  t314 = extract<15:8>(v2056)
  t315 = extract<63:56>(v2048)
  t316 = extract<55:48>(v2048)
  t317 = extract<47:40>(v2048)
  t318 = extract<39:32>(v2048)
  t319 = extract<31:24>(v2048)
  t320 = extract<23:16>(v2048)
  t321 = extract<15:8>(v2048)
  t322 = extract<63:56>(v2049)
  t323 = extract<55:48>(v2049)
  t324 = extract<47:40>(v2049)
  t325 = extract<39:32>(v2049)
  t326 = extract<31:24>(v2049)
  t327 = extract<23:16>(v2049)
  t328 = extract<15:8>(v2049)
  t329 = extract<63:56>(v2055)
  t330 = extract<55:48>(v2055)
  t331 = extract<47:40>(v2055)
  t332 = extract<39:32>(v2055)
  t333 = extract<31:24>(v2055)
  t334 = extract<23:16>(v2055)
  t335 = extract<15:8>(v2055)
  t336 = extract<63:56>(v2054)
  t337 = extract<55:48>(v2054)
  t338 = extract<47:40>(v2054)
  t339 = extract<39:32>(v2054)
  t340 = extract<31:24>(v2054)
  t341 = extract<23:16>(v2054)
  t342 = extract<15:8>(v2054)
  t343 = extract<63:56>(v2051)
  t344 = extract<55:48>(v2051)
  t345 = extract<47:40>(v2051)
  t346 = extract<39:32>(v2051)
  t347 = extract<31:24>(v2051)
  t348 = extract<23:16>(v2051)
  t349 = extract<15:8>(v2051)
  t350 = extract<63:56>(v2247)
  t351 = extract<55:48>(v2247)
  t352 = extract<47:40>(v2247)
  t353 = extract<39:32>(v2247)
  t354 = extract<31:24>(v2247)
  t355 = extract<23:16>(v2247)
  t356 = extract<15:8>(v2247)
  t357 = extract<63:56>(v2058)
  t358 = extract<55:48>(v2058)
  t359 = extract<47:40>(v2058)
  t360 = extract<39:32>(v2058)
  t361 = extract<31:24>(v2058)
  t362 = extract<23:16>(v2058)
  t363 = extract<15:8>(v2058)
  t364 = extract<63:56>(v2053)
  t365 = extract<55:48>(v2053)
  t366 = extract<47:40>(v2053)
  t367 = extract<39:32>(v2053)
  t368 = extract<31:24>(v2053)
  t369 = extract<23:16>(v2053)
  t370 = extract<15:8>(v2053)
  t371 = extract<63:56>(v2057)
  t372 = extract<55:48>(v2057)
  t373 = extract<47:40>(v2057)
  t374 = extract<39:32>(v2057)
  t375 = extract<31:24>(v2057)
  t376 = extract<23:16>(v2057)
  t377 = extract<15:8>(v2057)
  t378 = extract<63:56>(v2792)
  t379 = extract<55:48>(v2792)
  t380 = extract<47:40>(v2792)
  t381 = extract<39:32>(v2792)
  t382 = extract<31:24>(v2792)
  t383 = extract<23:16>(v2792)
  t384 = extract<15:8>(v2792)
  t385 = extract<63:56>(v3244)
  t386 = extract<55:48>(v3244)
  t387 = extract<47:40>(v3244)
  t388 = extract<39:32>(v3244)
  t389 = extract<31:24>(v3244)
  t390 = extract<23:16>(v3244)
  t391 = extract<15:8>(v3244)
  t392 = extract<63:56>(v3432)
  t393 = extract<55:48>(v3432)
  t394 = extract<47:40>(v3432)
  t395 = extract<39:32>(v3432)
  t396 = extract<31:24>(v3432)
  t397 = extract<23:16>(v3432)
  t398 = extract<15:8>(v3432)
  t399 = extract<63:56>(v3695)
  t400 = extract<55:48>(v3695)
  t401 = extract<47:40>(v3695)
  t402 = extract<39:32>(v3695)
  t403 = extract<31:24>(v3695)
  t404 = extract<23:16>(v3695)
  t405 = extract<15:8>(v3695)
  t406 = extract<63:56>(v3769)
  t407 = extract<55:48>(v3769)
  t408 = extract<47:40>(v3769)
  t409 = extract<39:32>(v3769)
  t410 = extract<31:24>(v3769)
  t411 = extract<23:16>(v3769)
  t412 = extract<15:8>(v3769)
  t413 = ((v4142 == 0) ? 0x1 : 0x0)
  t414 = zext<?>(v4166)
  t415 = (v4167 & 0x1)
  t416 = extract<63:56>(v4205)
  t417 = extract<55:48>(v4205)
  t418 = extract<47:40>(v4205)
  t419 = extract<39:32>(v4205)
  t420 = extract<31:24>(v4205)
  t421 = extract<23:16>(v4205)
  t422 = extract<15:8>(v4205)
  t423 = (v4577 - v4584)
  t424 = extract<63:56>(v4642)
  t425 = extract<55:48>(v4642)
  t426 = extract<47:40>(v4642)
  t427 = extract<39:32>(v4642)
  t428 = extract<31:24>(v4642)
  t429 = extract<23:16>(v4642)
  t430 = extract<15:8>(v4642)
  t431 = extract<63:56>(v4655)
  t432 = extract<55:48>(v4655)
  t433 = extract<47:40>(v4655)
  t434 = extract<39:32>(v4655)
  t435 = extract<31:24>(v4655)
  t436 = extract<23:16>(v4655)
  t437 = extract<15:8>(v4655)
  t438 = extract<63:56>(v4681)
  t439 = extract<55:48>(v4681)
  t440 = extract<47:40>(v4681)
  t441 = extract<39:32>(v4681)
  t442 = extract<31:24>(v4681)
  t443 = extract<23:16>(v4681)
  t444 = extract<15:8>(v4681)
  t445 = extract<63:56>(v4694)
  t446 = extract<55:48>(v4694)
  t447 = extract<47:40>(v4694)
  t448 = extract<39:32>(v4694)
  t449 = extract<31:24>(v4694)
  t450 = extract<23:16>(v4694)
  t451 = extract<15:8>(v4694)
  t452 = extract<63:56>(v4707)
  t453 = extract<55:48>(v4707)
  t454 = extract<47:40>(v4707)
  t455 = extract<39:32>(v4707)
  t456 = extract<31:24>(v4707)
  t457 = extract<23:16>(v4707)
  t458 = extract<15:8>(v4707)
  t459 = (extract<31:0>(v4737) & extract<31:0>(v4526))
  t460 = extract<63:56>(v4793)
  t461 = extract<55:48>(v4793)
  t462 = extract<47:40>(v4793)
  t463 = extract<39:32>(v4793)
  t464 = extract<31:24>(v4792)
  t465 = extract<23:16>(v4792)
  t466 = extract<15:8>(v4792)
  t467 = (extract<31:0>(v4935) & 0x1)
  t468 = extract<63:56>(v4938)
  t469 = extract<55:48>(v4938)
  t470 = extract<47:40>(v4938)
  t471 = extract<39:32>(v4938)
  t472 = extract<31:24>(v4937)
  t473 = extract<23:16>(v4937)
  t474 = extract<15:8>(v4937)
  t475 = extract<63:56>(v4984)
  t476 = extract<55:48>(v4984)
  t477 = extract<47:40>(v4984)
  t478 = extract<39:32>(v4984)
  t479 = extract<31:24>(v4984)
  t480 = extract<23:16>(v4984)
  t481 = extract<15:8>(v4984)
  t482 = extract<63:56>(v5005)
  t483 = extract<55:48>(v5005)
  t484 = extract<47:40>(v5005)
  t485 = extract<39:32>(v5005)
  t486 = extract<31:24>(v5005)
  t487 = extract<23:16>(v5005)
  t488 = extract<15:8>(v5005)
  t489 = extract<63:56>(v5132)
  t490 = extract<55:48>(v5132)
  t491 = extract<47:40>(v5132)
  t492 = extract<39:32>(v5132)
  t493 = extract<31:24>(v5132)
  t494 = extract<23:16>(v5132)
  t495 = extract<15:8>(v5132)
  t496 = extract<63:56>(v5201)
  t497 = extract<55:48>(v5201)
  t498 = extract<47:40>(v5201)
  t499 = extract<39:32>(v5201)
  t500 = extract<31:24>(v5201)
  t501 = extract<23:16>(v5201)
  t502 = extract<15:8>(v5201)
  t503 = extract<63:56>(v5258)
  t504 = extract<55:48>(v5258)
  t505 = extract<47:40>(v5258)
  t506 = extract<39:32>(v5258)
  t507 = extract<31:24>(v5258)
  t508 = extract<23:16>(v5258)
  t509 = extract<15:8>(v5258)
  t510 = extract<31:0>((0x1 + v5298))
  t511 = extract<63:56>(v5326)
  t512 = extract<55:48>(v5326)
  t513 = extract<47:40>(v5326)
  t514 = extract<39:32>(v5326)
  t515 = extract<31:24>((0x1 + v5298))
  t516 = extract<23:16>((0x1 + v5298))
  t517 = extract<15:8>((0x1 + v5298))
  t518 = (extract<31:0>(v5315) & v5325)
  t519 = extract<63:56>(v5368)
  t520 = extract<55:48>(v5368)
  t521 = extract<47:40>(v5368)
  t522 = extract<39:32>(v5368)
  t523 = extract<31:24>(v5368)
  t524 = extract<23:16>(v5368)
  t525 = extract<15:8>(v5368)
  t526 = extract<63:56>(v5400)
  t527 = extract<55:48>(v5400)
  t528 = extract<47:40>(v5400)
  t529 = extract<39:32>(v5400)
  t530 = extract<31:24>(v5400)
  t531 = extract<23:16>(v5400)
  t532 = extract<15:8>(v5400)
  t533 = extract<31:0>(v5494)
  t534 = (v5501 | extract<31:0>(v5487))
  t535 = (v5459 - v5466)
  t536 = (v5473 - v5466)
  t537 = (v5480 - v5546)
  t538 = ((extract<31:0>(v5544) + v5504) + zext<?>(v5555))
  t539 = (extract<31:0>(v5494) + extract<31:0>(v5487))
  t540 = (v5480 - v5579)
  t541 = ((v5570 + extract<31:0>(v5527)) + zext<?>(v5583))
  t542 = (v5589 - v5561)
  t543 = extract<63:56>(v5760)
  t544 = extract<55:48>(v5760)
  t545 = extract<47:40>(v5760)
  t546 = extract<39:32>(v5760)
  t547 = extract<31:24>(v5760)
  t548 = extract<23:16>(v5760)
  t549 = extract<15:8>(v5760)
  t550 = extract<63:56>(v5700)
  t551 = extract<55:48>(v5700)
  t552 = extract<47:40>(v5700)
  t553 = extract<39:32>(v5700)
  t554 = extract<31:24>(v5700)
  t555 = extract<23:16>(v5700)
  t556 = extract<15:8>(v5700)
  t557 = extract<63:56>(v5893)
  t558 = extract<55:48>(v5893)
  t559 = extract<47:40>(v5893)
  t560 = extract<39:32>(v5893)
  t561 = extract<31:24>(v5893)
  t562 = extract<23:16>(v5893)
  t563 = extract<15:8>(v5893)
  t564 = extract<63:56>(v5962)
  t565 = extract<55:48>(v5962)
  t566 = extract<47:40>(v5962)
  t567 = extract<39:32>(v5962)
  t568 = extract<31:24>(v5962)
  t569 = extract<23:16>(v5962)
  t570 = extract<15:8>(v5962)
  t571 = extract<63:56>(v5997)
  t572 = extract<55:48>(v5997)
  t573 = extract<47:40>(v5997)
  t574 = extract<39:32>(v5997)
  t575 = extract<31:24>(v5997)
  t576 = extract<23:16>(v5997)
  t577 = extract<15:8>(v5997)
  t578 = extract<63:56>(v6320)
  t579 = extract<55:48>(v6320)
  t580 = extract<47:40>(v6320)
  t581 = extract<39:32>(v6320)
  t582 = extract<31:24>(v6320)
  t583 = extract<23:16>(v6320)
  t584 = extract<15:8>(v6320)
  t585 = extract<63:56>(v6430)
  t586 = extract<55:48>(v6430)
  t587 = extract<47:40>(v6430)
  t588 = extract<39:32>(v6430)
  t589 = extract<31:24>(v6430)
  t590 = extract<23:16>(v6430)
  t591 = extract<15:8>(v6430)
  t592 = extract<63:56>(v6508)
  t593 = extract<55:48>(v6508)
  t594 = extract<47:40>(v6508)
  t595 = extract<39:32>(v6508)
  t596 = extract<31:24>(v6508)
  t597 = extract<23:16>(v6508)
  t598 = extract<15:8>(v6508)
  t599 = extract<63:56>(v6658)
  t600 = extract<55:48>(v6658)
  t601 = extract<47:40>(v6658)
  t602 = extract<39:32>(v6658)
  t603 = extract<31:24>(v6658)
  t604 = extract<23:16>(v6658)
  t605 = extract<15:8>(v6658)
  t606 = extract<63:56>(v6886)
  t607 = extract<55:48>(v6886)
  t608 = extract<47:40>(v6886)
  t609 = extract<39:32>(v6886)
  t610 = extract<31:24>(v6886)
  t611 = extract<23:16>(v6886)
  t612 = extract<15:8>(v6886)
  t613 = extract<63:56>(v6890)
  t614 = extract<55:48>(v6890)
  t615 = extract<47:40>(v6890)
  t616 = extract<39:32>(v6890)
  t617 = extract<31:24>(v6890)
  t618 = extract<23:16>(v6890)
  t619 = extract<15:8>(v6890)
  t620 = extract<63:56>(v6906)
  t621 = extract<55:48>(v6906)
  t622 = extract<47:40>(v6906)
  t623 = extract<39:32>(v6906)
  t624 = extract<31:24>(v6906)
  t625 = extract<23:16>(v6906)
  t626 = extract<15:8>(v6906)
  t627 = extract<63:56>(v6864)
  t628 = extract<55:48>(v6864)
  t629 = extract<47:40>(v6864)
  t630 = extract<39:32>(v6864)
  t631 = extract<31:24>(v6864)
  t632 = extract<23:16>(v6864)
  t633 = extract<15:8>(v6864)
  t634 = extract<63:56>(v6898)
  t635 = extract<55:48>(v6898)
  t636 = extract<47:40>(v6898)
  t637 = extract<39:32>(v6898)
  t638 = extract<31:24>(v6898)
  t639 = extract<23:16>(v6898)
  t640 = extract<15:8>(v6898)
  t641 = extract<7:0>(v7143)
  t642 = (0x2 * extract<7:0>(v7143))
  t643 = (0x3 * extract<7:0>(v7143))
  t644 = (0x4 * extract<7:0>(v7143))
  t645 = (0x5 * extract<7:0>(v7143))
  t646 = (0x6 * extract<7:0>(v7143))
  t647 = (0x7 * extract<7:0>(v7143))
  t648 = (0x8 * extract<7:0>(v7143))
  t649 = (0x9 * extract<7:0>(v7143))
  t650 = (0xa * extract<7:0>(v7143))
  t651 = (0xb * extract<7:0>(v7143))
  t652 = (0xc * extract<7:0>(v7143))
  t653 = (0xd * extract<7:0>(v7143))
  t654 = (0xe * extract<7:0>(v7143))
  t655 = (0xf * extract<7:0>(v7143))
  t656 = (0x10 * extract<7:0>(v7143))
  t657 = (0x11 * extract<7:0>(v7143))
  t658 = (0x12 * extract<7:0>(v7143))
  t659 = (0x13 * extract<7:0>(v7143))
  t660 = (0x14 * extract<7:0>(v7143))
  t661 = (0x15 * extract<7:0>(v7143))
  t662 = (0x16 * extract<7:0>(v7143))
  t663 = (0x17 * extract<7:0>(v7143))
  t664 = (0x18 * extract<7:0>(v7143))
  t665 = (0x19 * extract<7:0>(v7143))
  t666 = (0x1a * extract<7:0>(v7143))
  t667 = (0x1b * extract<7:0>(v7143))
  t668 = (0x1c * extract<7:0>(v7143))
  t669 = (0x1d * extract<7:0>(v7143))
  t670 = (0x1e * extract<7:0>(v7143))
  t671 = (0x1f * extract<7:0>(v7143))
  t672 = (0x20 * extract<7:0>(v7143))
  t673 = (0x21 * extract<7:0>(v7143))
  t674 = (0x22 * extract<7:0>(v7143))
  t675 = (0x23 * extract<7:0>(v7143))
  t676 = (0x24 * extract<7:0>(v7143))
  t677 = (0x25 * extract<7:0>(v7143))
  t678 = (0x26 * extract<7:0>(v7143))
  t679 = (0x27 * extract<7:0>(v7143))
  t680 = (0x28 * extract<7:0>(v7143))
  t681 = (0x29 * extract<7:0>(v7143))
  t682 = (0x2a * extract<7:0>(v7143))
  t683 = (0x2b * extract<7:0>(v7143))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1810cedf2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18054bfe2: mov rbp, rsp
    rbp = v2770;

    // 0x18054bfec: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18054bffb: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2411;

    // 0x18054c003: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x18054c032: mov rax, rcx
    rax = v2792;

    // 0x18054c035: sub rax, rsi
    rax = t1;

    // 0x18054c045: add rcx, rax
    rcx = t2;

    // 0x18054c052: add rsi, rcx
    rsi = t3;

    // 0x18054c055: imul rsi, rdx
    rsi = v2873;

    // 0x18054c08e: add rcx, rax
    rcx = t4;

    // 0x18054c091: sub rcx, rsi
    rcx = t5;

    // 0x18054c09e: add r15, rcx
    r15 = t6;

    // 0x18054c0a1: imul r15, rdi
    r15 = v2956;

    // 0x18054c0a5: add r15, rsi
    r15 = t7;

    // 0x18054c0d5: mov r8, rbx
    r8 = v2805;

    // 0x18054c0d8: xor r8, rdi
    r8 = v3009;

    // 0x18054c0df: mov rcx, r8
    rcx = v3020;

    // 0x18054c0e6: mov rsi, r8
    rsi = v3020;

    // 0x18054c0fa: mov r10, rbx
    r10 = v2805;

    // 0x18054c0fd: mov r14, rbx
    r14 = v2805;

    // 0x18054c100: xor r10, r9
    r10 = v3049;

    // 0x18054c107: mov rcx, r10
    rcx = v3062;

    // 0x18054c10e: mov rbx, r10
    rbx = v3062;

    // 0x18054c136: mov r10, rcx
    r10 = v3122;

    // 0x18054c151: mov rdi, r14
    rdi = v3053;

    // 0x18054c154: xor rdi, rsi
    rdi = v3142;

    // 0x18054c15b: mov rcx, rdi
    rcx = v3164;

    // 0x18054c162: mov r8, rdi
    r8 = v3164;

    // 0x18054c18e: lea rcx, [r15 + rbp]
    rcx = t8;

    // 0x18054c192: add rcx, -0x78
    rcx = t9;

    // 0x18054c19a: neg r15
    r15 = t10;

    // 0x18054c1ae: mov rcx, r10
    rcx = v3129;

    // 0x18054c1c2: mov r8, r14
    r8 = v3053;

    // 0x18054c1c5: xor r8, rdi
    r8 = v3317;

    // 0x18054c1cc: mov rcx, r8
    rcx = v3328;

    // 0x18054c1d3: mov r9, r8
    r9 = v3328;

    // 0x18054c210: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x18054c21f: mov rsi, rcx
    rsi = v3426;

    // 0x18054c222: mov r9, rcx
    r9 = v3426;

    // 0x18054c225: xor rsi, rdx
    rsi = t11;

    // 0x18054c228: imul rsi, rdx
    rsi = t12;

    // 0x18054c22c: mov rcx, rsi
    rcx = v3441;

    // 0x18054c22f: shr rcx, 0x3c
    rcx = t13;

    // 0x18054c233: mov r13, rsi
    r13 = v3441;

    // 0x18054c236: shr r13, 0x20
    r13 = t14;

    // 0x18054c23a: shr r13, cl
    r13 = t15;

    // 0x18054c23d: xor r13, rsi
    r13 = t16;

    // 0x18054c24a: mov r8, r9
    r8 = v3432;

    // 0x18054c24d: xor r8, rdi
    r8 = t17;

    // 0x18054c250: imul r8, rdi
    r8 = t18;

    // 0x18054c254: mov rcx, r8
    rcx = v3488;

    // 0x18054c257: shr rcx, 0x3c
    rcx = t19;

    // 0x18054c25b: mov rsi, r8
    rsi = v3488;

    // 0x18054c25e: shr rsi, 0x20
    rsi = t20;

    // 0x18054c262: shr rsi, cl
    rsi = t21;

    // 0x18054c265: imul r13, rdx
    r13 = t22;

    // 0x18054c269: xor rsi, r8
    rsi = t23;

    // 0x18054c26c: imul rsi, rdi
    rsi = t24;

    // 0x18054c270: xor rsi, r13
    rsi = t25;

    // 0x18054c27d: mov rdi, r9
    rdi = v3432;

    // 0x18054c280: mov r10, r9
    r10 = v3432;

    // 0x18054c287: xor rdi, rdx
    rdi = t26;

    // 0x18054c28a: imul rdi, rdx
    rdi = t27;

    // 0x18054c28e: mov rcx, rdi
    rcx = v3563;

    // 0x18054c291: shr rcx, 0x3c
    rcx = t28;

    // 0x18054c295: mov r9, rdi
    r9 = v3563;

    // 0x18054c298: shr r9, 0x20
    r9 = t29;

    // 0x18054c29c: shr r9, cl
    r9 = t30;

    // 0x18054c2a9: xor r8, rsi
    r8 = t31;

    // 0x18054c2ac: xor r9, rdi
    r9 = t32;

    // 0x18054c2af: imul r9, rdx
    r9 = t33;

    // 0x18054c2b3: xor r9, r13
    r9 = t34;

    // 0x18054c2c0: xor rsi, r9
    rsi = t35;

    // 0x18054c2cd: mov rdi, r10
    rdi = v3543;

    // 0x18054c2d0: xor rdi, rdx
    rdi = t36;

    // 0x18054c2d3: imul rdi, rdx
    rdi = t37;

    // 0x18054c2d7: mov rcx, rdi
    rcx = v3639;

    // 0x18054c2da: shr rcx, 0x3c
    rcx = t38;

    // 0x18054c2de: mov r9, rdi
    r9 = v3639;

    // 0x18054c2e1: shr r9, 0x20
    r9 = t39;

    // 0x18054c2e5: shr r9, cl
    r9 = t40;

    // 0x18054c2e8: xor r9, rdi
    r9 = t41;

    // 0x18054c2eb: imul r9, rdx
    r9 = t42;

    // 0x18054c2ef: xor r9, r13
    r9 = t43;

    // 0x18054c2fc: xor r14, r9
    r14 = t44;

    // 0x18054c2ff: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18054c318: imul rdx, rcx
    rdx = t45;

    // 0x18054c326: mov r9, rdx
    r9 = v3710;

    // 0x18054c329: mov r10, rdx
    r10 = v3710;

    // 0x18054c32c: xor r9, rdi
    r9 = t46;

    // 0x18054c32f: imul r9, rdi
    r9 = t47;

    // 0x18054c333: mov rcx, r9
    rcx = v3727;

    // 0x18054c336: shr rcx, 0x3c
    rcx = t48;

    // 0x18054c33a: mov rdx, r9
    rdx = v3727;

    // 0x18054c33d: shr rdx, 0x20
    rdx = t49;

    // 0x18054c341: shr rdx, cl
    rdx = t50;

    // 0x18054c344: xor rdx, r9
    rdx = t51;

    // 0x18054c351: mov r15, r12
    r15 = v2673;

    // 0x18054c354: mov r12, r10
    r12 = v3718;

    // 0x18054c357: mov rbx, r10
    rbx = v3718;

    // 0x18054c35a: xor r12, r9
    r12 = t52;

    // 0x18054c35d: imul r12, r9
    r12 = t53;

    // 0x18054c361: mov rcx, r12
    rcx = v3778;

    // 0x18054c364: shr rcx, 0x3c
    rcx = t54;

    // 0x18054c368: mov r10, r12
    r10 = v3778;

    // 0x18054c36b: shr r10, 0x20
    r10 = t55;

    // 0x18054c36f: shr r10, cl
    r10 = t56;

    // 0x18054c372: imul rdx, rdi
    rdx = t57;

    // 0x18054c376: xor r10, r12
    r10 = t58;

    // 0x18054c379: imul r10, r9
    r10 = t59;

    // 0x18054c37d: xor rdx, r10
    rdx = t60;

    // 0x18054c38a: mov r9, rbx
    r9 = v3769;

    // 0x18054c394: xor r9, rdi
    r9 = t61;

    // 0x18054c397: imul r9, rdi
    r9 = t62;

    // 0x18054c39b: mov rcx, r9
    rcx = v3851;

    // 0x18054c39e: shr rcx, 0x3c
    rcx = t63;

    // 0x18054c3a2: mov r12, r9
    r12 = v3851;

    // 0x18054c3a5: shr r12, 0x20
    r12 = t64;

    // 0x18054c3a9: shr r12, cl
    r12 = t65;

    // 0x18054c3b6: xor rcx, rdx
    rcx = t66;

    // 0x18054c3b9: xor r12, r9
    r12 = t67;

    // 0x18054c3bc: imul r12, rdi
    r12 = t68;

    // 0x18054c3c0: xor r12, r10
    r12 = t69;

    // 0x18054c3cd: xor rdx, r12
    rdx = t70;

    // 0x18054c3d0: or rdx, rcx
    rdx = t71;

    // 0x18054c3dd: mov r9, rbx
    r9 = v3769;

    // 0x18054c3e0: xor r9, rdi
    r9 = t72;

    // 0x18054c3e3: imul r9, rdi
    r9 = t73;

    // 0x18054c3e7: mov rcx, r9
    rcx = v3934;

    // 0x18054c3ea: shr rcx, 0x3c
    rcx = t74;

    // 0x18054c3ee: mov r12, r9
    r12 = v3934;

    // 0x18054c3f1: shr r12, 0x20
    r12 = t75;

    // 0x18054c3f5: shr r12, cl
    r12 = t76;

    // 0x18054c3f8: xor r12, r9
    r12 = t77;

    // 0x18054c3fb: imul r12, rdi
    r12 = t78;

    // 0x18054c3ff: xor r12, r10
    r12 = t79;

    // 0x18054c40c: xor rcx, r12
    rcx = t80;

    // 0x18054c40f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2916;

    // 0x18054c420: or rcx, rdx
    rcx = t81;

    // 0x18054c428: sete cl
    rcx = t82;

    // 0x18054c42b: or rsi, r8
    rsi = t83;

    // 0x18054c434: mov r11, qword ptr [rbp - 0x68]
    r11 = v3408;

    // 0x18054c438: or r11, qword ptr [rbp - 0x70]
    r11 = v3288;

    // 0x18054c44b: mov r8, rcx
    r8 = v4037;

    // 0x18054c44e: or r8, rdx
    r8 = v4075;

    // 0x18054c467: or rsi, r14
    rsi = t84;

    // 0x18054c46a: sete dl
    rdx = t85;

    // 0x18054c471: setne dl
    rdx = t86;

    // 0x18054c474: or dl, byte ptr [rbp - 1]
    rdx = t86;

    // 0x18054c477: movzx edx, dl
    rdx = t87;

    // 0x18054c47a: and edx, ecx
    rdx = t88;

    // 0x18054c47c: or rdx, r8
    rdx = v4171;

    // 0x18054c489: imul rcx, rdx
    rcx = t89;

    // 0x18054c497: add rdx, rcx
    rdx = t90;

    // 0x18054c49a: mov r11, rdx
    r11 = v4193;

    // 0x18054c49d: mov r12, r15
    r12 = v3765;

    // 0x18054c4a0: mov rbx, qword ptr [r15 + 0xa0]
    rbx = v2055;

    // 0x18054c4b2: sub rbx, rcx
    rbx = t91;

    // 0x18054c4b9: mov rax, qword ptr [r15 + 0xb8]
    rax = v2054;

    // 0x18054c4ca: mov rsi, rax
    rsi = v4232;

    // 0x18054c4cd: xor rsi, rdx
    rsi = t92;

    // 0x18054c4d0: imul rsi, rdx
    rsi = t93;

    // 0x18054c4d4: mov rcx, rsi
    rcx = v4245;

    // 0x18054c4d7: shr rcx, 0x3c
    rcx = t94;

    // 0x18054c4db: mov r8, rsi
    r8 = v4245;

    // 0x18054c4de: shr r8, 0x20
    r8 = t95;

    // 0x18054c4e2: shr r8, cl
    r8 = t96;

    // 0x18054c4e5: xor r8, rsi
    r8 = t97;

    // 0x18054c4f2: mov r14, rax
    r14 = v4232;

    // 0x18054c4f5: xor r14, rdi
    r14 = t98;

    // 0x18054c4f8: imul r14, rdi
    r14 = t99;

    // 0x18054c4fc: mov rcx, r14
    rcx = v4292;

    // 0x18054c4ff: shr rcx, 0x3c
    rcx = t100;

    // 0x18054c503: mov rsi, r14
    rsi = v4292;

    // 0x18054c506: shr rsi, 0x20
    rsi = t101;

    // 0x18054c50a: shr rsi, cl
    rsi = t102;

    // 0x18054c50d: imul r8, rdx
    r8 = t103;

    // 0x18054c511: xor rsi, r14
    rsi = t104;

    // 0x18054c514: imul rsi, rdi
    rsi = t105;

    // 0x18054c518: xor rsi, r8
    rsi = t106;

    // 0x18054c525: mov rdi, rax
    rdi = v4232;

    // 0x18054c528: xor rdi, rdx
    rdi = t107;

    // 0x18054c52b: imul rdi, rdx
    rdi = t108;

    // 0x18054c52f: mov rcx, rdi
    rcx = v4354;

    // 0x18054c532: shr rcx, 0x3c
    rcx = t109;

    // 0x18054c536: mov r14, rdi
    r14 = v4354;

    // 0x18054c539: shr r14, 0x20
    r14 = t110;

    // 0x18054c53d: shr r14, cl
    r14 = t111;

    // 0x18054c54a: add r15, rsi
    r15 = t112;

    // 0x18054c54d: xor r14, rdi
    r14 = t113;

    // 0x18054c550: imul r14, rdx
    r14 = t114;

    // 0x18054c554: xor r14, r8
    r14 = t115;

    // 0x18054c561: xor rsi, r14
    rsi = t116;

    // 0x18054c56e: mov rdi, rax
    rdi = v4232;

    // 0x18054c571: xor rdi, rdx
    rdi = t117;

    // 0x18054c574: imul rdi, rdx
    rdi = t118;

    // 0x18054c578: mov rcx, rdi
    rcx = v4431;

    // 0x18054c57b: shr rcx, 0x3c
    rcx = t119;

    // 0x18054c57f: mov r14, rdi
    r14 = v4431;

    // 0x18054c582: shr r14, 0x20
    r14 = t120;

    // 0x18054c586: shr r14, cl
    r14 = t121;

    // 0x18054c589: xor r14, rdi
    r14 = t122;

    // 0x18054c58c: imul r14, rdx
    r14 = t123;

    // 0x18054c590: xor r14, r8
    r14 = t124;

    // 0x18054c59d: xor rcx, r14
    rcx = t125;

    // 0x18054c5be: mov r11, qword ptr [rbp - 0x98]
    r11 = v3053;

    // 0x18054c5cc: or rcx, rsi
    rcx = t126;

    // 0x18054c5cf: sete r14b
    r14 = t127;

    // 0x18054c5dd: xor rax, rsi
    rax = t128;

    // 0x18054c5e0: imul rax, rsi
    rax = t129;

    // 0x18054c5e4: mov rcx, rax
    rcx = v4537;

    // 0x18054c5e7: shr rcx, 0x3c
    rcx = t130;

    // 0x18054c5eb: mov rdi, rax
    rdi = v4537;

    // 0x18054c5ee: shr rdi, 0x20
    rdi = t131;

    // 0x18054c5f2: shr rdi, cl
    rdi = t132;

    // 0x18054c5f5: xor rdi, rax
    rdi = t133;

    // 0x18054c5f8: imul rdi, rsi
    rdi = t134;

    // 0x18054c5fc: xor rdi, r8
    rdi = t135;

    // 0x18054c60e: mov rax, r12
    rax = v4203;

    // 0x18054c618: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18054c623: mov r12, qword ptr [r12 + 0x38]
    r12 = v2050;

    // 0x18054c628: mov rcx, qword ptr [rax + 0x50]
    rcx = v2234;

    // 0x18054c633: mov rcx, qword ptr [rax + 0x78]
    rcx = v2048;

    // 0x18054c63b: mov rcx, qword ptr [rax + 0xc8]
    rcx = v2051;

    // 0x18054c657: mov rcx, qword ptr [rax + 0x120]
    rcx = v2058;

    // 0x18054c662: mov rcx, qword ptr [rax + 0x138]
    rcx = v2053;

    // 0x18054c670: mov rcx, qword ptr [rax + 0x178]
    rcx = v2057;

    // 0x18054c67e: mov rax, qword ptr [rbp - 0x40]
    rax = v3244;

    // 0x18054c682: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3271;

    // 0x18054c691: sete dl
    rdx = t136;

    // 0x18054c69e: mov rsi, r11
    rsi = v4506;

    // 0x18054c6a1: xor rsi, rax
    rsi = v4739;

    // 0x18054c6a8: mov rcx, rsi
    rcx = v4750;

    // 0x18054c6af: mov r8, rsi
    r8 = v4750;

    // 0x18054c6c1: and edx, r14d
    rdx = t137;

    // 0x18054c6d6: imul r15, rdx
    r15 = t138;

    // 0x18054c6e4: sub rax, r15
    rax = t139;

    // 0x18054c6e7: add rax, 0x96cc
    rax = t140;

    // 0x18054c6ed: imul rax, qword ptr [rbp - 0x70]
    rax = v4843;

    // 0x18054c6f2: sub r8, r15
    r8 = t141;

    // 0x18054c6f5: sub r8, rax
    r8 = t142;

    // 0x18054c702: add rbx, r8
    rbx = t143;

    // 0x18054c70a: add rbx, rax
    rbx = v4851;

    // 0x18054c717: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3432;

    // 0x18054c71b: xor rdi, rax
    rdi = t144;

    // 0x18054c71e: imul rdi, rax
    rdi = t145;

    // 0x18054c722: mov rcx, rdi
    rcx = v4904;

    // 0x18054c725: shr rcx, 0x3c
    rcx = t146;

    // 0x18054c729: mov rdx, rdi
    rdx = v4904;

    // 0x18054c72c: mov r8, rdi
    r8 = v4904;

    // 0x18054c72f: shr rdx, 0x20
    rdx = t147;

    // 0x18054c733: shr rdx, cl
    rdx = t148;

    // 0x18054c736: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4144;

    // 0x18054c73a: and edi, dword ptr [rbp - 0x10]
    rdi = t149;

    // 0x18054c741: xor rdx, r8
    rdx = t150;

    // 0x18054c744: imul rdx, rax
    rdx = t151;

    // 0x18054c748: xor rdx, r13
    rdx = t152;

    // 0x18054c74b: sub rdx, r15
    rdx = t153;

    // 0x18054c758: add r9, rdx
    r9 = t154;

    // 0x18054c75f: lea rcx, [rbx + r15]
    rcx = t155;

    // 0x18054c763: mov r8, r15
    r8 = v4829;

    // 0x18054c770: sub rsi, rcx
    rsi = t156;

    // 0x18054c773: imul rsi, qword ptr [rbp - 0x48]
    rsi = v5009;

    // 0x18054c778: sub r9, rbx
    r9 = t157;

    // 0x18054c77b: sub r9, rsi
    r9 = t158;

    // 0x18054c77e: imul r9, rdi
    r9 = t159;

    // 0x18054c782: lea rax, [rsi + r9]
    rax = t160;

    // 0x18054c786: add rcx, rax
    rcx = t161;

    // 0x18054c793: sub rdx, rcx
    rdx = t162;

    // 0x18054c7a0: mov r13, qword ptr [rbp - 0x90]
    r13 = v3769;

    // 0x18054c7a7: mov r15, r13
    r15 = v5063;

    // 0x18054c7aa: xor r15, r14
    r15 = t163;

    // 0x18054c7ad: imul r15, r14
    r15 = t164;

    // 0x18054c7b1: mov rcx, r15
    rcx = v5074;

    // 0x18054c7b4: shr rcx, 0x3c
    rcx = t165;

    // 0x18054c7b8: mov rdi, r15
    rdi = v5074;

    // 0x18054c7bb: shr rdi, 0x20
    rdi = t166;

    // 0x18054c7bf: shr rdi, cl
    rdi = t167;

    // 0x18054c7c2: xor rdi, r15
    rdi = t168;

    // 0x18054c7c5: imul rdi, r14
    rdi = t169;

    // 0x18054c7c9: xor rdi, r10
    rdi = t170;

    // 0x18054c7d3: sub rdi, r8
    rdi = t171;

    // 0x18054c7da: mov rcx, rdi
    rcx = v5132;

    // 0x18054c7dd: sub rcx, rbx
    rcx = t172;

    // 0x18054c7e0: sub rcx, rsi
    rcx = t173;

    // 0x18054c7e3: sub rcx, r9
    rcx = t174;

    // 0x18054c7eb: sub rcx, rdx
    rcx = v5169;

    // 0x18054c7f8: add rsi, rcx
    rsi = t175;

    // 0x18054c7fb: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4614;

    // 0x18054c802: add rcx, r8
    rcx = t176;

    // 0x18054c809: add rbx, rcx
    rbx = t177;

    // 0x18054c80c: add rbx, rax
    rbx = t178;

    // 0x18054c80f: add rbx, rdx
    rbx = v5228;

    // 0x18054c81c: add rax, rbx
    rax = t179;

    // 0x18054c824: add rax, rsi
    rax = v5246;

    // 0x18054c835: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2807;

    // 0x18054c849: mov r10, r13
    r10 = v5063;

    // 0x18054c84c: mov rax, r13
    rax = v5063;

    // 0x18054c84f: mov r8, r12
    r8 = v4627;

    // 0x18054c852: or rax, r12
    rax = t180;

    // 0x18054c855: lea rdx, [r12 + r13]
    rdx = t181;

    // 0x18054c859: mov r13, rdx
    r13 = v5311;

    // 0x18054c85c: sub rdx, rax
    rdx = t182;

    // 0x18054c85f: mov r14, rdx
    r14 = v5315;

    // 0x18054c862: lea eax, [r10 + 1]
    rax = t183;

    // 0x18054c86d: lea r15, [rax + rdx]
    r15 = t184;

    // 0x18054c871: and edx, eax
    rdx = t185;

    // 0x18054c873: mov r11, r15
    r11 = v5339;

    // 0x18054c876: sub r15, rdx
    r15 = t186;

    // 0x18054c880: xor r9, qword ptr [rbp - 0x80]
    r9 = t187;

    // 0x18054c888: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4642;

    // 0x18054c88c: sub r9, rcx
    r9 = t188;

    // 0x18054c88f: imul r9, qword ptr [rbp - 0xa0]
    r9 = v5388;

    // 0x18054c897: add rcx, r9
    rcx = t189;

    // 0x18054c89e: mov rax, qword ptr [rbp - 0xa8]
    rax = v4694;

    // 0x18054c8a5: sub rax, rcx
    rax = t190;

    // 0x18054c8a8: imul rax, qword ptr [rbp - 0x48]
    rax = v5421;

    // 0x18054c8ad: add r9, rax
    r9 = t191;

    // 0x18054c8b0: neg r9
    r9 = t192;

    // 0x18054c8b3: mov rdi, r9
    rdi = v5441;

    // 0x18054c8b6: imul rdi, qword ptr [rbp - 0x20]
    rdi = t193;

    // 0x18054c8c5: mov rcx, r8
    rcx = v5302;

    // 0x18054c8c8: and rcx, rbx
    rcx = t194;

    // 0x18054c8cb: and r13, rbx
    r13 = t195;

    // 0x18054c8ce: and r14, rbx
    r14 = t196;

    // 0x18054c8d1: and r11, rbx
    r11 = t197;

    // 0x18054c8d4: shr r8, 0x25
    r8 = t198;

    // 0x18054c8d8: shr r10, 0x25
    r10 = t199;

    // 0x18054c8dc: mov edx, r10d
    rdx = t200;

    // 0x18054c8df: or edx, r8d
    rdx = t201;

    // 0x18054c8e7: seta sil
    rsi = t202;

    // 0x18054c8f0: seta cl
    rcx = t203;

    // 0x18054c8f3: and r15, rbx
    r15 = t204;

    // 0x18054c8f9: adc ecx, edx
    rcx = t205;

    // 0x18054c8fb: add r10d, r8d
    r10 = t206;

    // 0x18054c8fe: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5326;

    // 0x18054c908: adc r10d, esi
    r10 = t207;

    // 0x18054c90b: sub r10d, ecx
    r10 = t208;

    // 0x18054c90e: shl r10, 0x25
    r10 = t209;

    // 0x18054c912: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5400;

    // 0x18054c916: sub r15, rcx
    r15 = t210;

    // 0x18054c919: add r15, r10
    r15 = t211;

    // 0x18054c91c: sub r15, rax
    r15 = t212;

    // 0x18054c91f: add rax, rcx
    rax = t213;

    // 0x18054c922: sub r15, rdi
    r15 = t214;

    // 0x18054c925: sub r9, rdi
    r9 = t215;

    // 0x18054c928: add rax, rdi
    rax = t216;

    // 0x18054c92b: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4075;

    // 0x18054c933: sub r9, r15
    r9 = v5656;

    // 0x18054c936: add rax, r15
    rax = v5664;

    // 0x18054c939: mov r10, qword ptr [rbp - 0x60]
    r10 = v4037;

    // 0x18054c941: add rax, r9
    rax = v5686;

    // 0x18054c944: mov r8, qword ptr [rbp - 0x118]
    r8 = v3384;

    // 0x18054c952: mov r9, qword ptr [rbp - 0x100]
    r9 = v3695;

    // 0x18054c959: mov rdx, r9
    rdx = v5717;

    // 0x18054c95c: mov r15, qword ptr [rbp - 0xc0]
    r15 = v4668;

    // 0x18054c963: sub rdx, r15
    rdx = t217;

    // 0x18054c97c: mov r8, qword ptr [rbp - 0x88]
    r8 = v4203;

    // 0x18054c983: mov r11, qword ptr [rbp - 0x10]
    r11 = v5258;

    // 0x18054c98e: mov r11, r8
    r11 = v5758;

    // 0x18054c991: setne al
    rax = t218;

    // 0x18054c994: or al, bl
    rax = t218;

    // 0x18054c996: and al, cl
    rax = t219;

    // 0x18054c9a5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4938;

    // 0x18054c9a9: or eax, ecx
    rax = t149;

    // 0x18054c9ab: imul rax, rdx
    rax = t220;

    // 0x18054c9af: add rax, r15
    rax = t221;

    // 0x18054c9bc: imul rdx, r9
    rdx = t222;

    // 0x18054c9c0: mov r8, qword ptr [rbp - 0x90]
    r8 = v3769;

    // 0x18054c9c7: sub r8, rax
    r8 = t223;

    // 0x18054c9ce: sub rdx, rax
    rdx = t224;

    // 0x18054c9d1: sub rdx, r8
    rdx = v5865;

    // 0x18054c9d4: add r8, rax
    r8 = v5837;

    // 0x18054c9db: add r8, rdx
    r8 = v5881;

    // 0x18054c9e5: mov rax, qword ptr [rbp - 0xd8]
    rax = v4487;

    // 0x18054c9f7: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4655;

    // 0x18054c9fe: sub rdx, r14
    rdx = t225;

    // 0x18054ca08: or rax, r10
    rax = v5944;

    // 0x18054ca0b: imul rdx, rax
    rdx = v5934;

    // 0x18054ca0f: add rdx, r14
    rdx = t226;

    // 0x18054ca19: mov rdx, qword ptr [rbp - 0x130]
    rdx = v2792;

    // 0x18054ca20: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4205;

    // 0x18054ca27: sub rdx, rsi
    rdx = t227;

    // 0x18054ca2a: imul rdx, rax
    rdx = v5985;

    // 0x18054ca2e: add rdx, rsi
    rdx = t228;

    // 0x18054ca50: mov r12, qword ptr [rbp - 0x80]
    r12 = v4681;

    // 0x18054ca54: imul r11, r12
    r11 = t229;

    // 0x18054ca58: sub r11, r13
    r11 = t230;

    // 0x18054ca65: lea r15, [r11 + rax]
    r15 = t231;

    // 0x18054ca69: imul r15, qword ptr [rbp - 0xc8]
    r15 = t232;

    // 0x18054ca71: lea r10, [r15 + r13]
    r10 = t233;

    // 0x18054ca75: mov rbx, r12
    rbx = v6027;

    // 0x18054ca78: sub rbx, r10
    rbx = t234;

    // 0x18054ca7b: lea r9, [rbx + rax]
    r9 = t235;

    // 0x18054ca7f: imul r9, qword ptr [rbp - 0xa0]
    r9 = v6061;

    // 0x18054ca87: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4724;

    // 0x18054cacb: mov rdi, r12
    rdi = v6027;

    // 0x18054cace: and rdi, rdx
    rdi = t236;

    // 0x18054cad1: sub rax, r9
    rax = t237;

    // 0x18054cad4: add rdi, rax
    rdi = t238;

    // 0x18054cad7: sub rdi, r13
    rdi = t239;

    // 0x18054cada: sub rdi, r15
    rdi = t240;

    // 0x18054cae1: add rdi, rsi
    rdi = t241;

    // 0x18054cae4: mov rsi, rdi
    rsi = v6212;

    // 0x18054cae7: add r11, rax
    r11 = t242;

    // 0x18054caea: sub r11, r15
    r11 = t243;

    // 0x18054caed: add rax, rbx
    rax = t244;

    // 0x18054caf0: add r9, r10
    r9 = t245;

    // 0x18054caf3: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4108;

    // 0x18054caf7: imul rsi, rdi
    rsi = v6220;

    // 0x18054cafb: sub r11, rsi
    r11 = t246;

    // 0x18054cafe: sub rax, rsi
    rax = t247;

    // 0x18054cb01: add r9, rsi
    r9 = t248;

    // 0x18054cb04: imul r11, rcx
    r11 = t249;

    // 0x18054cb08: sub rax, r11
    rax = t250;

    // 0x18054cb0b: add r9, r11
    r9 = t251;

    // 0x18054cb18: add rsi, r9
    rsi = t252;

    // 0x18054cb1b: mov r10, qword ptr [rbp - 0x110]
    r10 = v4090;

    // 0x18054cb26: add rsi, rax
    rsi = v6306;

    // 0x18054cb29: mov r12, qword ptr [rbp - 0x88]
    r12 = v4203;

    // 0x18054cb42: mov r8, qword ptr [rbp - 0x70]
    r8 = v3288;

    // 0x18054cb46: imul rax, r8
    rax = v6341;

    // 0x18054cb54: imul r8, rsi
    r8 = v6349;

    // 0x18054cb6a: sub r8, rsi
    r8 = v6351;

    // 0x18054cb7a: imul r9, rdi
    r9 = v6379;

    // 0x18054cb7e: mov r15, rcx
    r15 = v5824;

    // 0x18054cb81: or rdi, rcx
    rdi = t253;

    // 0x18054cb84: or rdi, qword ptr [rbp - 0x18]
    rdi = v6393;

    // 0x18054cb88: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4694;

    // 0x18054cb8f: mov r11, qword ptr [rbp - 0x28]
    r11 = v5368;

    // 0x18054cb93: sub rcx, r11
    rcx = t254;

    // 0x18054cb96: or rdi, r10
    rdi = v6400;

    // 0x18054cb99: imul rcx, rdi
    rcx = t255;

    // 0x18054cb9d: add rcx, r11
    rcx = t256;

    // 0x18054cba8: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3053;

    // 0x18054cbc1: add r11, rcx
    r11 = v6449;

    // 0x18054cbcc: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4707;

    // 0x18054cbd3: and rdx, rcx
    rdx = t257;

    // 0x18054cbd6: or rdx, r14
    rdx = v6482;

    // 0x18054cbd9: sub rcx, rdx
    rcx = t258;

    // 0x18054cbdc: imul rcx, rdi
    rcx = t259;

    // 0x18054cbe0: add rcx, rdx
    rcx = t260;

    // 0x18054cbf9: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4629;

    // 0x18054cc00: mov rdx, rdi
    rdx = v6536;

    // 0x18054cc03: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4614;

    // 0x18054cc10: sub rdx, qword ptr [rbp - 0xe8]
    rdx = t261;

    // 0x18054cc17: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4984;

    // 0x18054cc1b: imul rbx, r15
    rbx = t262;

    // 0x18054cc1f: sub rdx, rbx
    rdx = t263;

    // 0x18054cc2c: add rcx, rdx
    rcx = t264;

    // 0x18054cc2f: mov r10, qword ptr [rbp - 0x58]
    r10 = v4075;

    // 0x18054cc37: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5132;

    // 0x18054cc3b: sub rdx, rbx
    rdx = t265;

    // 0x18054cc3e: sub rdx, rcx
    rdx = v6598;

    // 0x18054cc41: mov r14, rdx
    r14 = v6606;

    // 0x18054cc4e: add rdx, r14
    rdx = t266;

    // 0x18054cc51: add rbx, qword ptr [rbp - 0x30]
    rbx = t267;

    // 0x18054cc55: add rbx, rcx
    rbx = v6626;

    // 0x18054cc62: add rcx, rbx
    rcx = t268;

    // 0x18054cc65: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4037;

    // 0x18054cc6d: add rcx, rdx
    rcx = v6644;

    // 0x18054cc78: mov rdx, r11
    rdx = v6540;

    // 0x18054cc7e: mov r11, rdi
    r11 = v6536;

    // 0x18054cc96: mov rdi, r8
    rdi = v6369;

    // 0x18054cc9c: mov rcx, rdi
    rcx = v6712;

    // 0x18054cc9f: imul rcx, r15
    rcx = t269;

    // 0x18054cca3: sub rdi, rcx
    rdi = t270;

    // 0x18054ccb0: add rdx, rdi
    rdx = t271;

    // 0x18054ccb7: sub rdi, rdx
    rdi = v6726;

    // 0x18054ccba: mov r8, rdi
    r8 = v6748;

    // 0x18054ccc7: add rdi, r8
    rdi = t272;

    // 0x18054ccd1: add rax, rsi
    rax = v6772;

    // 0x18054ccd7: add rax, rcx
    rax = t273;

    // 0x18054ccda: add rax, rdx
    rax = v6796;

    // 0x18054ccdd: add rax, rdi
    rax = v6804;

    // 0x18054ccea: add rcx, rax
    rcx = t274;

    // 0x18054cced: add rcx, qword ptr [rbp - 0x10]
    rcx = t275;

    // 0x18054ccf8: pop rbp
    rbp = v2057;

    // 0x1803d8e07: mov rsp, r12
    rsp = v6328;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5700;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5893;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v5912;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5962;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5997;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6320;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6430;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6461;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6508;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v6878;

    // 0x180198970: mov r8, rcx
    r8 = v6878;

    // 0x180198973: imul r8, rax
    r8 = t276;

    // 0x180198977: mov r14, r8
    r14 = v7016;

    // 0x18019897a: shr r14, 0x20
    r14 = t277;

    // 0x18019897e: mov rcx, r8
    rcx = v7016;

    // 0x180198981: shr rcx, 0x3c
    rcx = t278;

    // 0x180198985: shr r14, cl
    r14 = t279;

    // 0x180198988: mov rsi, rdx
    rsi = v6880;

    // 0x18019898b: xor r14, r8
    r14 = t280;

    // 0x18019898e: imul r14, rax
    r14 = t281;

    // 0x180198992: xor r14, rdi
    r14 = t282;

    // 0x18019899f: imul rax, r14
    rax = t283;

    // 0x1801989aa: neg rax
    rax = t284;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t285;

    // 0x1801989c6: neg rax
    rax = t286;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t287;

    // 0x1801989e2: neg rax
    rax = t288;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t289;

    // 0x180198a01: xor r8, rdi
    r8 = t290;

    // 0x180198a04: xor r8, rax
    r8 = t291;

    // 0x180198a11: imul rax, r14
    rax = t292;

    // 0x180198a1c: sub r9, rax
    r9 = t293;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t294;
    *(uint8_t*)0x7fff001fee4e = t295;
    *(uint8_t*)0x7fff001fee4d = t296;
    *(uint8_t*)0x7fff001fee4c = t297;
    *(uint8_t*)0x7fff001fee4b = t298;
    *(uint8_t*)0x7fff001fee4a = t299;
    *(uint8_t*)0x7fff001fee49 = t300;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t301;
    *(uint8_t*)0x7fff001fee7e = t302;
    *(uint8_t*)0x7fff001fee7d = t303;
    *(uint8_t*)0x7fff001fee7c = t304;
    *(uint8_t*)0x7fff001fee7b = t305;
    *(uint8_t*)0x7fff001fee7a = t306;
    *(uint8_t*)0x7fff001fee79 = t307;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t308;
    *(uint8_t*)0x7fff001fee26 = t309;
    *(uint8_t*)0x7fff001fee25 = t310;
    *(uint8_t*)0x7fff001fee24 = t311;
    *(uint8_t*)0x7fff001fee23 = t312;
    *(uint8_t*)0x7fff001fee22 = t313;
    *(uint8_t*)0x7fff001fee21 = t314;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t315;
    *(uint8_t*)0x7fff001feebe = t316;
    *(uint8_t*)0x7fff001feebd = t317;
    *(uint8_t*)0x7fff001feebc = t318;
    *(uint8_t*)0x7fff001feebb = t319;
    *(uint8_t*)0x7fff001feeba = t320;
    *(uint8_t*)0x7fff001feeb9 = t321;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t322;
    *(uint8_t*)0x7fff001feec6 = t323;
    *(uint8_t*)0x7fff001feec5 = t324;
    *(uint8_t*)0x7fff001feec4 = t325;
    *(uint8_t*)0x7fff001feec3 = t326;
    *(uint8_t*)0x7fff001feec2 = t327;
    *(uint8_t*)0x7fff001feec1 = t328;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t329;
    *(uint8_t*)0x7fff001feee6 = t330;
    *(uint8_t*)0x7fff001feee5 = t331;
    *(uint8_t*)0x7fff001feee4 = t332;
    *(uint8_t*)0x7fff001feee3 = t333;
    *(uint8_t*)0x7fff001feee2 = t334;
    *(uint8_t*)0x7fff001feee1 = t335;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t336;
    *(uint8_t*)0x7fff001feefe = t337;
    *(uint8_t*)0x7fff001feefd = t338;
    *(uint8_t*)0x7fff001feefc = t339;
    *(uint8_t*)0x7fff001feefb = t340;
    *(uint8_t*)0x7fff001feefa = t341;
    *(uint8_t*)0x7fff001feef9 = t342;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t343;
    *(uint8_t*)0x7fff001fef0e = t344;
    *(uint8_t*)0x7fff001fef0d = t345;
    *(uint8_t*)0x7fff001fef0c = t346;
    *(uint8_t*)0x7fff001fef0b = t347;
    *(uint8_t*)0x7fff001fef0a = t348;
    *(uint8_t*)0x7fff001fef09 = t349;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t350;
    *(uint8_t*)0x7fff001fef36 = t351;
    *(uint8_t*)0x7fff001fef35 = t352;
    *(uint8_t*)0x7fff001fef34 = t353;
    *(uint8_t*)0x7fff001fef33 = t354;
    *(uint8_t*)0x7fff001fef32 = t355;
    *(uint8_t*)0x7fff001fef31 = t356;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t357;
    *(uint8_t*)0x7fff001fef66 = t358;
    *(uint8_t*)0x7fff001fef65 = t359;
    *(uint8_t*)0x7fff001fef64 = t360;
    *(uint8_t*)0x7fff001fef63 = t361;
    *(uint8_t*)0x7fff001fef62 = t362;
    *(uint8_t*)0x7fff001fef61 = t363;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t364;
    *(uint8_t*)0x7fff001fef7e = t365;
    *(uint8_t*)0x7fff001fef7d = t366;
    *(uint8_t*)0x7fff001fef7c = t367;
    *(uint8_t*)0x7fff001fef7b = t368;
    *(uint8_t*)0x7fff001fef7a = t369;
    *(uint8_t*)0x7fff001fef79 = t370;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t371;
    *(uint8_t*)0x7fff001fefbe = t372;
    *(uint8_t*)0x7fff001fefbd = t373;
    *(uint8_t*)0x7fff001fefbc = t374;
    *(uint8_t*)0x7fff001fefbb = t375;
    *(uint8_t*)0x7fff001fefba = t376;
    *(uint8_t*)0x7fff001fefb9 = t377;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f4792: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1810cee03: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1810cee14: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18054bfe1: push rbp
    *(uint8_t*)0x7fff001fee37 = t371;
    *(uint8_t*)0x7fff001fee36 = t372;
    *(uint8_t*)0x7fff001fee35 = t373;
    *(uint8_t*)0x7fff001fee34 = t374;
    *(uint8_t*)0x7fff001fee33 = t375;
    *(uint8_t*)0x7fff001fee32 = t376;
    *(uint8_t*)0x7fff001fee31 = t377;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18054bff4: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t378;
    *(uint8_t*)0x7fff001fed06 = t379;
    *(uint8_t*)0x7fff001fed05 = t380;
    *(uint8_t*)0x7fff001fed04 = t381;
    *(uint8_t*)0x7fff001fed03 = t382;
    *(uint8_t*)0x7fff001fed02 = t383;
    *(uint8_t*)0x7fff001fed01 = t384;
    *(uint64_t*)0x7fff001fed00 = v2792;

    // 0x18054c015: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4f70820ac44860ff;

    // 0x18054c018: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18054c028: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4f70820ac4486100;

    // 0x18054c063: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x29021c18eb56e05b;

    // 0x18054c066: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18054c076: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x29021c18eb56e05c;

    // 0x18054c07d: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2916;

    // 0x18054c0b2: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe50f81612feabd13;

    // 0x18054c0b5: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18054c0c5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe50f81612feabd14;

    // 0x18054c139: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xd8;
    *(uint8_t*)0x7fff001fed0e = 0x3e;
    *(uint8_t*)0x7fff001fed0d = 0x1c;
    *(uint8_t*)0x7fff001fed0c = 0xca;
    *(uint8_t*)0x7fff001fed0b = 0x4c;
    *(uint8_t*)0x7fff001fed0a = 0xbe;
    *(uint8_t*)0x7fff001fed09 = 0x62;
    *(uint64_t*)0x7fff001fed08 = v3122;

    // 0x18054c14a: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3053;

    // 0x18054c176: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v3109;

    // 0x18054c187: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x92;
    *(uint8_t*)0x7fff001fed16 = 0x1c;
    *(uint8_t*)0x7fff001fed15 = 0x9f;
    *(uint8_t*)0x7fff001fed14 = 0x93;
    *(uint8_t*)0x7fff001fed13 = 0x14;
    *(uint8_t*)0x7fff001fed12 = 0xf5;
    *(uint8_t*)0x7fff001fed11 = 0xca;
    *(uint64_t*)0x7fff001fed10 = v3224;

    // 0x18054c196: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t385;
    *(uint8_t*)0x7fff001fedf6 = t386;
    *(uint8_t*)0x7fff001fedf5 = t387;
    *(uint8_t*)0x7fff001fedf4 = t388;
    *(uint8_t*)0x7fff001fedf3 = t389;
    *(uint8_t*)0x7fff001fedf2 = t390;
    *(uint8_t*)0x7fff001fedf1 = t391;
    *(uint64_t*)0x7fff001fedf0 = v3244;

    // 0x18054c1a1: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3271;

    // 0x18054c1aa: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3288;

    // 0x18054c1f7: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x47;
    *(uint8_t*)0x7fff001fed1e = 0x2;
    *(uint8_t*)0x7fff001fed1d = 0x2;
    *(uint8_t*)0x7fff001fed1c = 0x8c;
    *(uint8_t*)0x7fff001fed1b = 0x6d;
    *(uint8_t*)0x7fff001fed1a = 0x47;
    *(uint8_t*)0x7fff001fed19 = 0xa3;
    *(uint64_t*)0x7fff001fed18 = v3384;

    // 0x18054c20c: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3408;

    // 0x18054c283: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t392;
    *(uint8_t*)0x7fff001fee0e = t393;
    *(uint8_t*)0x7fff001fee0d = t394;
    *(uint8_t*)0x7fff001fee0c = t395;
    *(uint8_t*)0x7fff001fee0b = t396;
    *(uint8_t*)0x7fff001fee0a = t397;
    *(uint8_t*)0x7fff001fee09 = t398;
    *(uint64_t*)0x7fff001fee08 = v3432;

    // 0x18054c307: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t399;
    *(uint8_t*)0x7fff001fed36 = t400;
    *(uint8_t*)0x7fff001fed35 = t401;
    *(uint8_t*)0x7fff001fed34 = t402;
    *(uint8_t*)0x7fff001fed33 = t403;
    *(uint8_t*)0x7fff001fed32 = t404;
    *(uint8_t*)0x7fff001fed31 = t405;
    *(uint64_t*)0x7fff001fed30 = v3695;

    // 0x18054c38d: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t406;
    *(uint8_t*)0x7fff001feda6 = t407;
    *(uint8_t*)0x7fff001feda5 = t408;
    *(uint8_t*)0x7fff001feda4 = t409;
    *(uint8_t*)0x7fff001feda3 = t410;
    *(uint8_t*)0x7fff001feda2 = t411;
    *(uint8_t*)0x7fff001feda1 = t412;
    *(uint64_t*)0x7fff001feda0 = v3769;

    // 0x18054c413: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x85;
    *(uint8_t*)0x7fff001fede6 = 0x25;
    *(uint8_t*)0x7fff001fede5 = 0xc6;
    *(uint8_t*)0x7fff001fede4 = 0x87;
    *(uint8_t*)0x7fff001fede3 = 0xf9;
    *(uint8_t*)0x7fff001fede2 = 0x32;
    *(uint8_t*)0x7fff001fede1 = 0x2c;
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x18054c430: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4037;

    // 0x18054c43c: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4057;

    // 0x18054c447: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4075;

    // 0x18054c451: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4090;

    // 0x18054c45c: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4108;

    // 0x18054c46d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4144;

    // 0x18054c477: movzx edx, dl
    *(bytes<0>*)<sym> = t413;
    *(bytes<0>*)<sym> = t414;

    // 0x18054c47a: and edx, ecx
    *(bytes<0>*)<sym> = t415;

    // 0x18054c4a7: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t416;
    *(uint8_t*)0x7fff001fed46 = t417;
    *(uint8_t*)0x7fff001fed45 = t418;
    *(uint8_t*)0x7fff001fed44 = t419;
    *(uint8_t*)0x7fff001fed43 = t420;
    *(uint8_t*)0x7fff001fed42 = t421;
    *(uint8_t*)0x7fff001fed41 = t422;
    *(uint64_t*)0x7fff001fed40 = v4205;

    // 0x18054c5a9: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4487;

    // 0x18054c60b: cmp rdi, rax
    *(bytes<0>*)<sym> = t423;

    // 0x18054c611: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v4203;

    // 0x18054c61c: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x8a;
    *(uint8_t*)0x7fff001fed86 = 0x47;
    *(uint8_t*)0x7fff001fed85 = 0x68;
    *(uint8_t*)0x7fff001fed84 = 0x1f;
    *(uint8_t*)0x7fff001fed83 = 0x62;
    *(uint8_t*)0x7fff001fed82 = 0xe4;
    *(uint8_t*)0x7fff001fed81 = 0x4e;
    *(uint64_t*)0x7fff001fed80 = v4614;

    // 0x18054c62c: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v4629;

    // 0x18054c637: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t424;
    *(uint8_t*)0x7fff001fee1e = t425;
    *(uint8_t*)0x7fff001fee1d = t426;
    *(uint8_t*)0x7fff001fee1c = t427;
    *(uint8_t*)0x7fff001fee1b = t428;
    *(uint8_t*)0x7fff001fee1a = t429;
    *(uint8_t*)0x7fff001fee19 = t430;
    *(uint64_t*)0x7fff001fee18 = v4642;

    // 0x18054c642: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t431;
    *(uint8_t*)0x7fff001fed66 = t432;
    *(uint8_t*)0x7fff001fed65 = t433;
    *(uint8_t*)0x7fff001fed64 = t434;
    *(uint8_t*)0x7fff001fed63 = t435;
    *(uint8_t*)0x7fff001fed62 = t436;
    *(uint8_t*)0x7fff001fed61 = t437;
    *(uint64_t*)0x7fff001fed60 = v4655;

    // 0x18054c650: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v4668;

    // 0x18054c65e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t438;
    *(uint8_t*)0x7fff001fedb6 = t439;
    *(uint8_t*)0x7fff001fedb5 = t440;
    *(uint8_t*)0x7fff001fedb4 = t441;
    *(uint8_t*)0x7fff001fedb3 = t442;
    *(uint8_t*)0x7fff001fedb2 = t443;
    *(uint8_t*)0x7fff001fedb1 = t444;
    *(uint64_t*)0x7fff001fedb0 = v4681;

    // 0x18054c669: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t445;
    *(uint8_t*)0x7fff001fed8e = t446;
    *(uint8_t*)0x7fff001fed8d = t447;
    *(uint8_t*)0x7fff001fed8c = t448;
    *(uint8_t*)0x7fff001fed8b = t449;
    *(uint8_t*)0x7fff001fed8a = t450;
    *(uint8_t*)0x7fff001fed89 = t451;
    *(uint64_t*)0x7fff001fed88 = v4694;

    // 0x18054c677: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t452;
    *(uint8_t*)0x7fff001fed3e = t453;
    *(uint8_t*)0x7fff001fed3d = t454;
    *(uint8_t*)0x7fff001fed3c = t455;
    *(uint8_t*)0x7fff001fed3b = t456;
    *(uint8_t*)0x7fff001fed3a = t457;
    *(uint8_t*)0x7fff001fed39 = t458;
    *(uint64_t*)0x7fff001fed38 = v4707;

    // 0x18054c68a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4724;

    // 0x18054c6bd: mov qword ptr [rbx + rcx], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4508;

    // 0x18054c6c1: and edx, r14d
    *(bytes<0>*)<sym> = t459;

    // 0x18054c6c4: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t460;
    *(uint8_t*)0x7fff001fed6e = t461;
    *(uint8_t*)0x7fff001fed6d = t462;
    *(uint8_t*)0x7fff001fed6c = t463;
    *(uint8_t*)0x7fff001fed6b = t464;
    *(uint8_t*)0x7fff001fed6a = t465;
    *(uint8_t*)0x7fff001fed69 = t466;
    *(uint64_t*)0x7fff001fed68 = v4793;

    // 0x18054c73a: and edi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t467;

    // 0x18054c73d: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t468;
    *(uint8_t*)0x7fff001fee16 = t469;
    *(uint8_t*)0x7fff001fee15 = t470;
    *(uint8_t*)0x7fff001fee14 = t471;
    *(uint8_t*)0x7fff001fee13 = t472;
    *(uint8_t*)0x7fff001fee12 = t473;
    *(uint8_t*)0x7fff001fee11 = t474;
    *(uint64_t*)0x7fff001fee10 = v4938;

    // 0x18054c75b: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t475;
    *(uint8_t*)0x7fff001fedf6 = t476;
    *(uint8_t*)0x7fff001fedf5 = t477;
    *(uint8_t*)0x7fff001fedf4 = t478;
    *(uint8_t*)0x7fff001fedf3 = t479;
    *(uint8_t*)0x7fff001fedf2 = t480;
    *(uint8_t*)0x7fff001fedf1 = t481;
    *(uint64_t*)0x7fff001fedf0 = v4984;

    // 0x18054c7cc: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t482;
    *(uint8_t*)0x7fff001fed4e = t483;
    *(uint8_t*)0x7fff001fed4d = t484;
    *(uint8_t*)0x7fff001fed4c = t485;
    *(uint8_t*)0x7fff001fed4b = t486;
    *(uint8_t*)0x7fff001fed4a = t487;
    *(uint8_t*)0x7fff001fed49 = t488;
    *(uint64_t*)0x7fff001fed48 = v5005;

    // 0x18054c7d6: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t489;
    *(uint8_t*)0x7fff001fedfe = t490;
    *(uint8_t*)0x7fff001fedfd = t491;
    *(uint8_t*)0x7fff001fedfc = t492;
    *(uint8_t*)0x7fff001fedfb = t493;
    *(uint8_t*)0x7fff001fedfa = t494;
    *(uint8_t*)0x7fff001fedf9 = t495;
    *(uint64_t*)0x7fff001fedf8 = v5132;

    // 0x18054c805: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t496;
    *(uint8_t*)0x7fff001fee06 = t497;
    *(uint8_t*)0x7fff001fee05 = t498;
    *(uint8_t*)0x7fff001fee04 = t499;
    *(uint8_t*)0x7fff001fee03 = t500;
    *(uint8_t*)0x7fff001fee02 = t501;
    *(uint8_t*)0x7fff001fee01 = t502;
    *(uint64_t*)0x7fff001fee00 = v5201;

    // 0x18054c827: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t503;
    *(uint8_t*)0x7fff001fee26 = t504;
    *(uint8_t*)0x7fff001fee25 = t505;
    *(uint8_t*)0x7fff001fee24 = t506;
    *(uint8_t*)0x7fff001fee23 = t507;
    *(uint8_t*)0x7fff001fee22 = t508;
    *(uint8_t*)0x7fff001fee21 = t509;
    *(uint64_t*)0x7fff001fee20 = v5258;

    // 0x18054c862: lea eax, [r10 + 1]
    *(bytes<0>*)<sym> = t510;

    // 0x18054c866: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t511;
    *(uint8_t*)0x7fff001fed7e = t512;
    *(uint8_t*)0x7fff001fed7d = t513;
    *(uint8_t*)0x7fff001fed7c = t514;
    *(uint8_t*)0x7fff001fed7b = t515;
    *(uint8_t*)0x7fff001fed7a = t516;
    *(uint8_t*)0x7fff001fed79 = t517;
    *(uint64_t*)0x7fff001fed78 = v5326;

    // 0x18054c871: and edx, eax
    *(bytes<0>*)<sym> = t518;

    // 0x18054c884: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t519;
    *(uint8_t*)0x7fff001fee0e = t520;
    *(uint8_t*)0x7fff001fee0d = t521;
    *(uint8_t*)0x7fff001fee0c = t522;
    *(uint8_t*)0x7fff001fee0b = t523;
    *(uint8_t*)0x7fff001fee0a = t524;
    *(uint8_t*)0x7fff001fee09 = t525;
    *(uint64_t*)0x7fff001fee08 = v5368;

    // 0x18054c89a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t526;
    *(uint8_t*)0x7fff001fee1e = t527;
    *(uint8_t*)0x7fff001fee1d = t528;
    *(uint8_t*)0x7fff001fee1c = t529;
    *(uint8_t*)0x7fff001fee1b = t530;
    *(uint8_t*)0x7fff001fee1a = t531;
    *(uint8_t*)0x7fff001fee19 = t532;
    *(uint64_t*)0x7fff001fee18 = v5400;

    // 0x18054c8dc: mov edx, r10d
    *(bytes<0>*)<sym> = t533;

    // 0x18054c8df: or edx, r8d
    *(bytes<0>*)<sym> = t534;

    // 0x18054c8e4: cmp rcx, r13
    *(bytes<0>*)<sym> = t535;

    // 0x18054c8ed: cmp r14, r13
    *(bytes<0>*)<sym> = t536;

    // 0x18054c8f6: cmp r11, r15
    *(bytes<0>*)<sym> = t537;

    // 0x18054c8f9: adc ecx, edx
    *(bytes<0>*)<sym> = t538;

    // 0x18054c8fb: add r10d, r8d
    *(bytes<0>*)<sym> = t539;

    // 0x18054c905: cmp r11, r14
    *(bytes<0>*)<sym> = t540;

    // 0x18054c908: adc r10d, esi
    *(bytes<0>*)<sym> = t541;

    // 0x18054c90b: sub r10d, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x18054c987: mov qword ptr [r8], r11
    *(uint8_t*)0x7fff001fee47 = t543;
    *(uint8_t*)0x7fff001fee46 = t544;
    *(uint8_t*)0x7fff001fee45 = t545;
    *(uint8_t*)0x7fff001fee44 = t546;
    *(uint8_t*)0x7fff001fee43 = t547;
    *(uint8_t*)0x7fff001fee42 = t548;
    *(uint8_t*)0x7fff001fee41 = t549;
    *(uint64_t*)0x7fff001fee40 = v5760;

    // 0x18054c98a: mov qword ptr [r8 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t550;
    *(uint8_t*)0x7fff001feebe = t551;
    *(uint8_t*)0x7fff001feebd = t552;
    *(uint8_t*)0x7fff001feebc = t553;
    *(uint8_t*)0x7fff001feebb = t554;
    *(uint8_t*)0x7fff001feeba = t555;
    *(uint8_t*)0x7fff001feeb9 = t556;
    *(uint64_t*)0x7fff001feeb8 = v5700;

    // 0x18054c99b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5802;

    // 0x18054c9de: mov qword ptr [r11 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t557;
    *(uint8_t*)0x7fff001feec6 = t558;
    *(uint8_t*)0x7fff001feec5 = t559;
    *(uint8_t*)0x7fff001feec4 = t560;
    *(uint8_t*)0x7fff001feec3 = t561;
    *(uint8_t*)0x7fff001feec2 = t562;
    *(uint8_t*)0x7fff001feec1 = t563;
    *(uint64_t*)0x7fff001feec0 = v5893;

    // 0x18054c9ec: mov qword ptr [r11 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v5912;

    // 0x18054ca12: mov qword ptr [r11 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t564;
    *(uint8_t*)0x7fff001fef0e = t565;
    *(uint8_t*)0x7fff001fef0d = t566;
    *(uint8_t*)0x7fff001fef0c = t567;
    *(uint8_t*)0x7fff001fef0b = t568;
    *(uint8_t*)0x7fff001fef0a = t569;
    *(uint8_t*)0x7fff001fef09 = t570;
    *(uint64_t*)0x7fff001fef08 = v5962;

    // 0x18054ca31: mov qword ptr [r11 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t571;
    *(uint8_t*)0x7fff001fef36 = t572;
    *(uint8_t*)0x7fff001fef35 = t573;
    *(uint8_t*)0x7fff001fef34 = t574;
    *(uint8_t*)0x7fff001fef33 = t575;
    *(uint8_t*)0x7fff001fef32 = t576;
    *(uint8_t*)0x7fff001fef31 = t577;
    *(uint64_t*)0x7fff001fef30 = v5997;

    // 0x18054caaa: cmp dil, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x18054cab6: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18054cb30: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t578;
    *(uint8_t*)0x7fff001fef66 = t579;
    *(uint8_t*)0x7fff001fef65 = t580;
    *(uint8_t*)0x7fff001fef64 = t581;
    *(uint8_t*)0x7fff001fef63 = t582;
    *(uint8_t*)0x7fff001fef62 = t583;
    *(uint8_t*)0x7fff001fef61 = t584;
    *(uint64_t*)0x7fff001fef60 = v6320;

    // 0x18054cba0: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t585;
    *(uint8_t*)0x7fff001fef7e = t586;
    *(uint8_t*)0x7fff001fef7d = t587;
    *(uint8_t*)0x7fff001fef7c = t588;
    *(uint8_t*)0x7fff001fef7b = t589;
    *(uint8_t*)0x7fff001fef7a = t590;
    *(uint8_t*)0x7fff001fef79 = t591;
    *(uint64_t*)0x7fff001fef78 = v6430;

    // 0x18054cbc4: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6461;

    // 0x18054cbe3: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t592;
    *(uint8_t*)0x7fff001fefbe = t593;
    *(uint8_t*)0x7fff001fefbd = t594;
    *(uint8_t*)0x7fff001fefbc = t595;
    *(uint8_t*)0x7fff001fefbb = t596;
    *(uint8_t*)0x7fff001fefba = t597;
    *(uint8_t*)0x7fff001fefb9 = t598;
    *(uint64_t*)0x7fff001fefb8 = v6508;

    // 0x18054cc70: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t599;
    *(uint8_t*)0x7fff001fefde = t600;
    *(uint8_t*)0x7fff001fefdd = t601;
    *(uint8_t*)0x7fff001fefdc = t602;
    *(uint8_t*)0x7fff001fefdb = t603;
    *(uint8_t*)0x7fff001fefda = t604;
    *(uint8_t*)0x7fff001fefd9 = t605;
    *(uint64_t*)0x7fff001fefd8 = v6658;

    // 0x18054cc8e: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6691;

    // 0x1803d8e0a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x8e;
    *(uint64_t*)0x7fff001fee38 = 0x1803d8e0f;

    // 0x1803d8e17: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x8e;
    *(uint64_t*)0x7fff001feff8 = 0x1803d8e1c;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t606;
    *(uint8_t*)0x7fff001feff6 = t607;
    *(uint8_t*)0x7fff001feff5 = t608;
    *(uint8_t*)0x7fff001feff4 = t609;
    *(uint8_t*)0x7fff001feff3 = t610;
    *(uint8_t*)0x7fff001feff2 = t611;
    *(uint8_t*)0x7fff001feff1 = t612;
    *(uint64_t*)0x7fff001feff0 = v6886;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t613;
    *(uint8_t*)0x7fff001fefee = t614;
    *(uint8_t*)0x7fff001fefed = t615;
    *(uint8_t*)0x7fff001fefec = t616;
    *(uint8_t*)0x7fff001fefeb = t617;
    *(uint8_t*)0x7fff001fefea = t618;
    *(uint8_t*)0x7fff001fefe9 = t619;
    *(uint64_t*)0x7fff001fefe8 = v6890;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t620;
    *(uint8_t*)0x7fff001fefe6 = t621;
    *(uint8_t*)0x7fff001fefe5 = t622;
    *(uint8_t*)0x7fff001fefe4 = t623;
    *(uint8_t*)0x7fff001fefe3 = t624;
    *(uint8_t*)0x7fff001fefe2 = t625;
    *(uint8_t*)0x7fff001fefe1 = t626;
    *(uint64_t*)0x7fff001fefe0 = v6906;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t627;
    *(uint8_t*)0x7fff001fefde = t628;
    *(uint8_t*)0x7fff001fefdd = t629;
    *(uint8_t*)0x7fff001fefdc = t630;
    *(uint8_t*)0x7fff001fefdb = t631;
    *(uint8_t*)0x7fff001fefda = t632;
    *(uint8_t*)0x7fff001fefd9 = t633;
    *(uint64_t*)0x7fff001fefd8 = v6864;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t634;
    *(uint8_t*)0x7fff001fefd6 = t635;
    *(uint8_t*)0x7fff001fefd5 = t636;
    *(uint8_t*)0x7fff001fefd4 = t637;
    *(uint8_t*)0x7fff001fefd3 = t638;
    *(uint8_t*)0x7fff001fefd2 = t639;
    *(uint8_t*)0x7fff001fefd1 = t640;
    *(uint64_t*)0x7fff001fefd0 = v6898;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x53a4eff2cd5b0e26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x53a4eff2cd5b0e28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x53a4eff2cd5b0e2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x53a4eff2cd5b0e2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x53a4eff2cd5b0e2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x53a4eff2cd5b0e30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x53a4eff2cd5b0e32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x53a4eff2cd5b0e34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x53a4eff2cd5b0e36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x53a4eff2cd5b0e38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x53a4eff2cd5b0e3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x53a4eff2cd5b0e3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x53a4eff2cd5b0e3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x53a4eff2cd5b0e40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x53a4eff2cd5b0e42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x53a4eff2cd5b0e44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x53a4eff2cd5b0e46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x53a4eff2cd5b0e48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x53a4eff2cd5b0e4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x53a4eff2cd5b0e4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x53a4eff2cd5b0e4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x53a4eff2cd5b0e50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x53a4eff2cd5b0e52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x53a4eff2cd5b0e54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x53a4eff2cd5b0e56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x53a4eff2cd5b0e58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x53a4eff2cd5b0e5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x53a4eff2cd5b0e5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x53a4eff2cd5b0e5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x53a4eff2cd5b0e60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x53a4eff2cd5b0e62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x53a4eff2cd5b0e64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x53a4eff2cd5b0e66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x53a4eff2cd5b0e68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x53a4eff2cd5b0e6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x53a4eff2cd5b0e6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x53a4eff2cd5b0e6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x53a4eff2cd5b0e70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x53a4eff2cd5b0e72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x53a4eff2cd5b0e74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x53a4eff2cd5b0e76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x53a4eff2cd5b0e78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x53a4eff2cd5b0e7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;
```
