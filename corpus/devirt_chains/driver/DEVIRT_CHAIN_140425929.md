# Devirtualized pseudocode — chain driver_140425929

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140425929` |
| seed | `0x4f6f0c8b8d447696` |
| insns_emulated | `3526` |
| expected_insns | `841` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x108bda169a4bc214` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 845 |
| raw mem_writes | 6227 |
| stmts after lifting | 1984 |
| constant-only writes before fold | 980 |
| constant-only writes after fold  | 980 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 441 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4fac64a9e4cd8f1c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x108bda169a4bc216
```

## CSE common sub-expressions

```
    t1 = (v3537 ^ v3535)
    t2 = (v3541 * v3535)
    t3 = (v3552 >> 0x3c)
    t4 = (v3561 >> 0x20)
    t5 = (v3563 >> (zext<64>(extract<7:0>(v3554)) & 0x3f))
    t6 = (v3579 ^ v3577)
    t7 = (v3581 * v3577)
    t8 = (v3592 >> 0x3c)
    t9 = (v3601 >> 0x20)
   t10 = (v3603 >> (zext<64>(extract<7:0>(v3594)) & 0x3f))
   t11 = (v3570 ^ v3548)
   t12 = (v3617 * v3535)
   t13 = (v3610 ^ v3588)
   t14 = (v3628 * v3577)
   t15 = (v3624 ^ v3635)
   t16 = (v3646 + v3639)
   t17 = (v3658 ^ v3656)
   t18 = (v3660 * v3656)
   t19 = (v3671 >> 0x3c)
   t20 = (v3680 >> 0x20)
   t21 = (v3682 >> (zext<64>(extract<7:0>(v3673)) & 0x3f))
   t22 = (v3689 ^ v3667)
   t23 = (v3696 * v3656)
   t24 = (v3703 ^ v3635)
   t25 = (v3714 ^ v3707)
   t26 = (v3725 ^ v3723)
   t27 = (v3727 * v3723)
   t28 = (v3738 >> 0x3c)
   t29 = (v3747 >> 0x20)
   t30 = (v3749 >> (zext<64>(extract<7:0>(v3740)) & 0x3f))
   t31 = (v3756 ^ v3734)
   t32 = (v3763 * v3723)
   t33 = (v3770 ^ v3635)
   t34 = (v3781 ^ v3774)
   t35 = (v3783 | v3716)
   t36 = concat(0x0, ((v3802 == 1) ? 0x1 : 0x0))
   t37 = (v3808 ^ v3806)
   t38 = (v3810 * v3806)
   t39 = (v3821 >> 0x3c)
   t40 = (v3830 >> 0x20)
   t41 = (v3832 >> (zext<64>(extract<7:0>(v3823)) & 0x3f))
   t42 = (v3839 ^ v3817)
   t43 = (v3846 * v3806)
   t44 = (v3853 ^ v3635)
   t45 = concat(0x0, ((v3872 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3878)
   t47 = (v3899 ^ v3897)
   t48 = (v3901 * v3897)
   t49 = (v3912 >> 0x3c)
   t50 = (v3921 >> 0x20)
   t51 = (v3923 >> (zext<64>(extract<7:0>(v3914)) & 0x3f))
   t52 = (v3939 ^ v3937)
   t53 = (v3941 * v3937)
   t54 = (v3952 >> 0x3c)
   t55 = (v3961 >> 0x20)
   t56 = (v3963 >> (zext<64>(extract<7:0>(v3954)) & 0x3f))
   t57 = (v3930 ^ v3908)
   t58 = (v3977 * v3897)
   t59 = (v3970 ^ v3948)
   t60 = (v3988 * v3937)
   t61 = (v3995 ^ v3984)
   t62 = (v4006 ^ v3999)
   t63 = (v4017 ^ v4015)
   t64 = (v4019 * v4015)
   t65 = (v4030 >> 0x3c)
   t66 = (v4039 >> 0x20)
   t67 = (v4041 >> (zext<64>(extract<7:0>(v4032)) & 0x3f))
   t68 = (v4048 ^ v4026)
   t69 = (v4055 * v4015)
   t70 = (v4062 ^ v3984)
   t71 = (v4073 ^ v4066)
   t72 = (v3648 * v3879)
   t73 = (v4075 | v4008)
   t74 = concat(0x0, ((v4098 == 1) ? 0x1 : 0x0))
   t75 = (v4104 ^ v4102)
   t76 = (v4119 * v4102)
   t77 = (v4130 >> 0x3c)
   t78 = (v4139 >> 0x20)
   t79 = (v4141 >> (zext<64>(extract<7:0>(v4132)) & 0x3f))
   t80 = (v4148 ^ v4126)
   t81 = (v4155 * v4102)
   t82 = (v4162 ^ v3984)
   t83 = concat(0x0, ((v4181 == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v4271)
   t85 = (v4294 ^ v4292)
   t86 = (v4296 * v4292)
   t87 = (v4307 >> 0x3c)
   t88 = (v4316 >> 0x20)
   t89 = (v4318 >> (zext<64>(extract<7:0>(v4309)) & 0x3f))
   t90 = (v4325 ^ v4303)
   t91 = (v4332 * v4292)
   t92 = (v4339 ^ v3984)
   t93 = (v4361 - v4082)
   t94 = (v4371 + v4363)
   t95 = (v4373 * v4279)
   t96 = (v4389 ^ v4385)
   t97 = (v4391 * v4385)
   t98 = (v4402 >> 0x3c)
   t99 = (v4411 >> 0x20)
  t100 = (v4413 >> (zext<64>(extract<7:0>(v4404)) & 0x3f))
  t101 = (v4381 + v4082)
  t102 = (v4420 ^ v4398)
  t103 = (v4435 * v4385)
  t104 = (v4448 ^ v4446)
  t105 = (v4450 * v4446)
  t106 = (v4461 >> 0x3c)
  t107 = (v4470 >> 0x20)
  t108 = (v4472 >> (zext<64>(extract<7:0>(v4463)) & 0x3f))
  t109 = (v4479 ^ v4457)
  t110 = (v4486 * v4446)
  t111 = (v4521 - v4427)
  t112 = (v4493 ^ v4442)
  t113 = (v4553 ^ v4546)
  t114 = concat(0x0, ((v4567 == 1) ? 0x1 : 0x0))
  t115 = (v4226 ^ v4582)
  t116 = (v4584 * v4582)
  t117 = (v4595 >> 0x3c)
  t118 = (v4604 >> 0x20)
  t119 = (v4606 >> (zext<64>(extract<7:0>(v4597)) & 0x3f))
  t120 = (v4613 ^ v4591)
  t121 = (v4620 * v4582)
  t122 = zext<?>(v4631)
  t123 = (v4627 ^ v4442)
  t124 = (v4648 ^ v4641)
  t125 = concat(0x0, ((v4662 == 1) ? 0x1 : 0x0))
  t126 = (v4679 ^ v4677)
  t127 = (v4692 * v4677)
  t128 = (v4703 >> 0x3c)
  t129 = (v4712 >> 0x20)
  t130 = (v4714 >> (zext<64>(extract<7:0>(v4705)) & 0x3f))
  t131 = (v4721 ^ v4699)
  t132 = (v4760 * v4677)
  t133 = (v4767 ^ v4442)
  t134 = (v4778 ^ v4771)
  t135 = concat(0x0, ((v4785 == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v4802)
  t137 = zext<?>(v4810)
  t138 = (v4387 ^ v4831)
  t139 = (v4833 * v4831)
  t140 = (v4844 >> 0x3c)
  t141 = (v4853 >> 0x20)
  t142 = (v4855 >> (zext<64>(extract<7:0>(v4846)) & 0x3f))
  t143 = (v4862 ^ v4840)
  t144 = (v4869 * v4831)
  t145 = (v4876 ^ v4442)
  t146 = (v4880 - v4427)
  t147 = (v4887 - v4895)
  t148 = (v4947 + v4897)
  t149 = (v4949 * v4818)
  t150 = (v4988 - v4427)
  t151 = (v4999 - v4895)
  t152 = (v5007 - v4995)
  t153 = (v5023 + v5015)
  t154 = (v4895 + v4995)
  t155 = (v5037 + v4427)
  t156 = (v5039 + v5033)
  t157 = (v5051 ^ v5049)
  t158 = (v5053 * v5049)
  t159 = (v5064 >> 0x3c)
  t160 = (v5073 >> 0x20)
  t161 = (v5075 >> (zext<64>(extract<7:0>(v5066)) & 0x3f))
  t162 = (v5089 - v5041)
  t163 = (v5082 ^ v5060)
  t164 = (v5099 * v5049)
  t165 = (v5112 ^ v5110)
  t166 = (v5114 * v5110)
  t167 = (v5125 >> 0x3c)
  t168 = (v5134 >> 0x20)
  t169 = (v5136 >> (zext<64>(extract<7:0>(v5127)) & 0x3f))
  t170 = (v5143 ^ v5121)
  t171 = (v5150 * v5110)
  t172 = (v5106 ^ v5157)
  t173 = (v5168 ^ v5161)
  t174 = (v5179 ^ v5177)
  t175 = (v5181 * v5177)
  t176 = (v5192 >> 0x3c)
  t177 = (v5201 >> 0x20)
  t178 = (v5203 >> (zext<64>(extract<7:0>(v5194)) & 0x3f))
  t179 = (v5210 ^ v5188)
  t180 = (v5217 * v5177)
  t181 = (v5224 ^ v5157)
  t182 = (v5237 ^ v5235)
  t183 = (v5239 * v5235)
  t184 = (v5250 >> 0x3c)
  t185 = (v5259 >> 0x20)
  t186 = (v5261 >> (zext<64>(extract<7:0>(v5252)) & 0x3f))
  t187 = (v5275 ^ v5228)
  t188 = (v5277 | v5170)
  t189 = (v5268 ^ v5246)
  t190 = (v5291 * v5235)
  t191 = (v5298 ^ v5157)
  t192 = (v5309 ^ v5302)
  t193 = (v5311 | v5284)
  t194 = concat(0x0, ((v5349 == 1) ? 0x1 : 0x0))
  t195 = (v5362 ^ v5360)
  t196 = (v5364 * v5360)
  t197 = (v5375 >> 0x3c)
  t198 = (v5384 >> 0x20)
  t199 = (v5386 >> (zext<64>(extract<7:0>(v5377)) & 0x3f))
  t200 = (v5393 ^ v5371)
  t201 = (v5400 * v5360)
  t202 = (v5407 ^ v5157)
  t203 = (v5429 - v4427)
  t204 = (v5431 - v4531)
  t205 = (v5439 - v4995)
  t206 = (v5447 - v5033)
  t207 = (v5471 + v5463)
  t208 = (v4427 + v4185)
  t209 = (v5481 + v5037)
  t210 = (v5489 + v5033)
  t211 = (v5513 + v5505)
  t212 = (v5561 * v4198)
  t213 = (v5575 * v5573)
  t214 = (v5577 + v5563)
  t215 = (v5569 * v5559)
  t216 = (v5619 * v4198)
  t217 = (v5621 + v5589)
  t218 = (v4198 * v5573)
  t219 = (v5641 + v5589)
  t220 = (v5655 | v5657)
  t221 = (v5633 * v5659)
  t222 = (v5581 + v5666)
  t223 = (v5645 - v5666)
  t224 = (v5707 | v4562)
  t225 = (v5718 - v5716)
  t226 = (v5709 | v4780)
  t227 = concat(extract<63:8>(v5728), ((v5733 == 0) ? 0x1 : 0x0))
  t228 = concat(extract<63:8>(v5589), 0x0)
  t229 = zext<?>(v5798)
  t230 = (v5835 >> 0x24)
  t231 = (v5833 + v5844)
  t232 = (v5846 & v5848)
  t233 = zext<?>(v5865)
  t234 = (v5866 << 0x24)
  t235 = (v5887 | v5850)
  t236 = (v5903 * v5894)
  t237 = (v5909 * v5894)
  t238 = (v5917 * v5911)
  t239 = (v5919 + v5905)
  t240 = (v5894 * v5915)
  t241 = (v5931 + v5833)
  t242 = (v5911 * v5901)
  t243 = (v5943 + v5935)
  t244 = (v5957 | v5657)
  t245 = (v5959 | v5966)
  t246 = (v5975 | v5653)
  t247 = (v5947 * v5995)
  t248 = (v6002 + v5923)
  t249 = (v6258 * v5659)
  t250 = -(v6266)
  t251 = (v6300 & v6092)
  t252 = (0x1 + v6298)
  t253 = (v6309 & v6092)
  t254 = (v6318 >> 0x24)
  t255 = zext<?>(v6337)
  t256 = (v6338 << 0x24)
  t257 = (v6357 | v6311)
  t258 = (v6373 * v6364)
  t259 = (v6379 * v6381)
  t260 = (v6387 * v6381)
  t261 = (v6381 * v6364)
  t262 = (v6399 * v6393)
  t263 = (v6401 + v6375)
  t264 = (v6364 * v6397)
  t265 = (v6413 + v6320)
  t266 = (v6393 * v6371)
  t267 = (v6425 + v6417)
  t268 = (v6429 * v5995)
  t269 = (v6437 + v6405)
  t270 = (v6497 + v4343)
  t271 = (v6499 * v6516)
  t272 = (v6522 - v6518)
  t273 = (v6509 - v6518)
  t274 = (v6538 - v6534)
  t275 = (v6548 - v6546)
  t276 = (v6564 + v6556)
  t277 = (v6518 + v6546)
  t278 = (v6574 + v6534)
  t279 = (v6590 + v6582)
  t280 = (v6625 + v5411)
  t281 = (v6678 + v6389)
  t282 = (v6680 * v6516)
  t283 = (v6389 - v6688)
  t284 = (v6700 + v6692)
  t285 = (v6692 - v6710)
  t286 = (v6722 + v6714)
  t287 = (v6724 * v4811)
  t288 = (v6714 - v6732)
  t289 = (v6744 + v6736)
  t290 = (v6736 - v6754)
  t291 = (v6766 + v6758)
  t292 = (v6383 + v6639)
  t293 = (v6780 + v6688)
  t294 = (v6788 + v6710)
  t295 = (v6796 + v6732)
  t296 = (v6804 + v6754)
  t297 = (v6828 + v6820)
  t298 = (v6830 + v5540)
  t299 = (v7008 << 0x30)
  t300 = extract<63:56>(v2048)
  t301 = extract<55:48>(v2048)
  t302 = extract<47:40>(v2048)
  t303 = extract<39:32>(v2048)
  t304 = extract<31:24>(v2048)
  t305 = extract<23:16>(v2048)
  t306 = extract<15:8>(v2048)
  t307 = extract<63:56>(v2050)
  t308 = extract<55:48>(v2050)
  t309 = extract<47:40>(v2050)
  t310 = extract<39:32>(v2050)
  t311 = extract<31:24>(v2050)
  t312 = extract<23:16>(v2050)
  t313 = extract<15:8>(v2050)
  t314 = extract<63:56>(v2054)
  t315 = extract<55:48>(v2054)
  t316 = extract<47:40>(v2054)
  t317 = extract<39:32>(v2054)
  t318 = extract<31:24>(v2054)
  t319 = extract<23:16>(v2054)
  t320 = extract<15:8>(v2054)
  t321 = extract<63:56>(v2058)
  t322 = extract<55:48>(v2058)
  t323 = extract<47:40>(v2058)
  t324 = extract<39:32>(v2058)
  t325 = extract<31:24>(v2058)
  t326 = extract<23:16>(v2058)
  t327 = extract<15:8>(v2058)
  t328 = extract<63:56>(v2056)
  t329 = extract<55:48>(v2056)
  t330 = extract<47:40>(v2056)
  t331 = extract<39:32>(v2056)
  t332 = extract<31:24>(v2056)
  t333 = extract<23:16>(v2056)
  t334 = extract<15:8>(v2056)
  t335 = extract<63:56>(v2051)
  t336 = extract<55:48>(v2051)
  t337 = extract<47:40>(v2051)
  t338 = extract<39:32>(v2051)
  t339 = extract<31:24>(v2051)
  t340 = extract<23:16>(v2051)
  t341 = extract<15:8>(v2051)
  t342 = extract<63:56>(v2053)
  t343 = extract<55:48>(v2053)
  t344 = extract<47:40>(v2053)
  t345 = extract<39:32>(v2053)
  t346 = extract<31:24>(v2053)
  t347 = extract<23:16>(v2053)
  t348 = extract<15:8>(v2053)
  t349 = extract<63:56>(v2055)
  t350 = extract<55:48>(v2055)
  t351 = extract<47:40>(v2055)
  t352 = extract<39:32>(v2055)
  t353 = extract<31:24>(v2055)
  t354 = extract<23:16>(v2055)
  t355 = extract<15:8>(v2055)
  t356 = extract<63:56>(v2057)
  t357 = extract<55:48>(v2057)
  t358 = extract<47:40>(v2057)
  t359 = extract<39:32>(v2057)
  t360 = extract<31:24>(v2057)
  t361 = extract<23:16>(v2057)
  t362 = extract<15:8>(v2057)
  t363 = extract<63:56>(v2403)
  t364 = extract<55:48>(v2403)
  t365 = extract<47:40>(v2403)
  t366 = extract<39:32>(v2403)
  t367 = extract<31:24>(v2403)
  t368 = extract<23:16>(v2403)
  t369 = extract<15:8>(v2403)
  t370 = extract<63:56>(v2059)
  t371 = extract<55:48>(v2059)
  t372 = extract<47:40>(v2059)
  t373 = extract<39:32>(v2059)
  t374 = extract<31:24>(v2059)
  t375 = extract<23:16>(v2059)
  t376 = extract<15:8>(v2059)
  t377 = extract<63:56>(v2049)
  t378 = extract<55:48>(v2049)
  t379 = extract<47:40>(v2049)
  t380 = extract<39:32>(v2049)
  t381 = extract<31:24>(v2049)
  t382 = extract<23:16>(v2049)
  t383 = extract<15:8>(v2049)
  t384 = (v3857 - v3864)
  t385 = (extract<31:0>(v3876) & extract<31:0>(v3804))
  t386 = extract<63:56>(v3879)
  t387 = extract<55:48>(v3879)
  t388 = extract<47:40>(v3879)
  t389 = extract<39:32>(v3879)
  t390 = extract<31:24>(v3878)
  t391 = extract<23:16>(v3878)
  t392 = extract<15:8>(v3878)
  t393 = extract<63:56>(v3539)
  t394 = extract<55:48>(v3539)
  t395 = extract<47:40>(v3539)
  t396 = extract<39:32>(v3539)
  t397 = extract<31:24>(v3539)
  t398 = extract<23:16>(v3539)
  t399 = extract<15:8>(v3539)
  t400 = (v4166 - v4173)
  t401 = extract<63:56>(v4200)
  t402 = extract<55:48>(v4200)
  t403 = extract<47:40>(v4200)
  t404 = extract<39:32>(v4200)
  t405 = extract<31:24>(v4200)
  t406 = extract<23:16>(v4200)
  t407 = extract<15:8>(v4200)
  t408 = extract<63:56>(v4228)
  t409 = extract<55:48>(v4228)
  t410 = extract<47:40>(v4228)
  t411 = extract<39:32>(v4228)
  t412 = extract<31:24>(v4228)
  t413 = extract<23:16>(v4228)
  t414 = extract<15:8>(v4228)
  t415 = extract<63:56>(v4241)
  t416 = extract<55:48>(v4241)
  t417 = extract<47:40>(v4241)
  t418 = extract<39:32>(v4241)
  t419 = extract<31:24>(v4241)
  t420 = extract<23:16>(v4241)
  t421 = extract<15:8>(v4241)
  t422 = (extract<31:0>(v4269) & extract<31:0>(v4100))
  t423 = extract<63:56>(v4272)
  t424 = extract<55:48>(v4272)
  t425 = extract<47:40>(v4272)
  t426 = extract<39:32>(v4272)
  t427 = extract<31:24>(v4271)
  t428 = extract<23:16>(v4271)
  t429 = extract<15:8>(v4271)
  t430 = extract<63:56>(v4343)
  t431 = extract<55:48>(v4343)
  t432 = extract<47:40>(v4343)
  t433 = extract<39:32>(v4343)
  t434 = extract<31:24>(v4343)
  t435 = extract<23:16>(v4343)
  t436 = extract<15:8>(v4343)
  t437 = extract<63:56>(v4531)
  t438 = extract<55:48>(v4531)
  t439 = extract<47:40>(v4531)
  t440 = extract<39:32>(v4531)
  t441 = extract<31:24>(v4531)
  t442 = extract<23:16>(v4531)
  t443 = extract<15:8>(v4531)
  t444 = extract<63:56>(v4562)
  t445 = extract<55:48>(v4562)
  t446 = extract<47:40>(v4562)
  t447 = extract<39:32>(v4562)
  t448 = extract<31:24>(v4562)
  t449 = extract<23:16>(v4562)
  t450 = extract<15:8>(v4562)
  t451 = (extract<31:0>(v4580) & 0x1)
  t452 = extract<63:56>(v4657)
  t453 = extract<55:48>(v4657)
  t454 = extract<47:40>(v4657)
  t455 = extract<39:32>(v4657)
  t456 = extract<31:24>(v4657)
  t457 = extract<23:16>(v4657)
  t458 = extract<15:8>(v4657)
  t459 = extract<63:56>(v4387)
  t460 = extract<55:48>(v4387)
  t461 = extract<47:40>(v4387)
  t462 = extract<39:32>(v4387)
  t463 = extract<31:24>(v4387)
  t464 = extract<23:16>(v4387)
  t465 = extract<15:8>(v4387)
  t466 = extract<63:56>(v4780)
  t467 = extract<55:48>(v4780)
  t468 = extract<47:40>(v4780)
  t469 = extract<39:32>(v4780)
  t470 = extract<31:24>(v4780)
  t471 = extract<23:16>(v4780)
  t472 = extract<15:8>(v4780)
  t473 = (extract<31:0>(v4800) & extract<31:0>(v4675))
  t474 = (v4802 & v4631)
  t475 = extract<63:56>(v4811)
  t476 = extract<55:48>(v4811)
  t477 = extract<47:40>(v4811)
  t478 = extract<39:32>(v4811)
  t479 = extract<31:24>(v4810)
  t480 = extract<23:16>(v4810)
  t481 = extract<15:8>(v4810)
  t482 = extract<63:56>(v5411)
  t483 = extract<55:48>(v5411)
  t484 = extract<47:40>(v5411)
  t485 = extract<39:32>(v5411)
  t486 = extract<31:24>(v5411)
  t487 = extract<23:16>(v5411)
  t488 = extract<15:8>(v5411)
  t489 = extract<63:56>(v5540)
  t490 = extract<55:48>(v5540)
  t491 = extract<47:40>(v5540)
  t492 = extract<39:32>(v5540)
  t493 = extract<31:24>(v5540)
  t494 = extract<23:16>(v5540)
  t495 = extract<15:8>(v5540)
  t496 = extract<63:56>(v5699)
  t497 = extract<55:48>(v5699)
  t498 = extract<47:40>(v5699)
  t499 = extract<39:32>(v5699)
  t500 = extract<31:24>(v5699)
  t501 = extract<23:16>(v5699)
  t502 = extract<15:8>(v5699)
  t503 = ((v5733 == 0) ? 0x1 : 0x0)
  t504 = zext<?>(v5797)
  t505 = (v5850 - v5844)
  t506 = (extract<31:0>(v5837) + zext<?>(v5859))
  t507 = extract<63:56>(v6006)
  t508 = extract<55:48>(v6006)
  t509 = extract<47:40>(v6006)
  t510 = extract<39:32>(v6006)
  t511 = extract<31:24>(v6006)
  t512 = extract<23:16>(v6006)
  t513 = extract<15:8>(v6006)
  t514 = (v6311 - v6302)
  t515 = (extract<31:0>(v6322) + zext<?>(v6331))
  t516 = extract<63:56>(v6290)
  t517 = extract<55:48>(v6290)
  t518 = extract<47:40>(v6290)
  t519 = extract<39:32>(v6290)
  t520 = extract<31:24>(v6290)
  t521 = extract<23:16>(v6290)
  t522 = extract<15:8>(v6290)
  t523 = extract<63:56>(v6441)
  t524 = extract<55:48>(v6441)
  t525 = extract<47:40>(v6441)
  t526 = extract<39:32>(v6441)
  t527 = extract<31:24>(v6441)
  t528 = extract<23:16>(v6441)
  t529 = extract<15:8>(v6441)
  t530 = extract<63:56>(v6606)
  t531 = extract<55:48>(v6606)
  t532 = extract<47:40>(v6606)
  t533 = extract<39:32>(v6606)
  t534 = extract<31:24>(v6606)
  t535 = extract<23:16>(v6606)
  t536 = extract<15:8>(v6606)
  t537 = extract<63:56>(v6884)
  t538 = extract<55:48>(v6884)
  t539 = extract<47:40>(v6884)
  t540 = extract<39:32>(v6884)
  t541 = extract<31:24>(v6884)
  t542 = extract<23:16>(v6884)
  t543 = extract<15:8>(v6884)
  t544 = extract<63:56>(v6892)
  t545 = extract<55:48>(v6892)
  t546 = extract<47:40>(v6892)
  t547 = extract<39:32>(v6892)
  t548 = extract<31:24>(v6892)
  t549 = extract<23:16>(v6892)
  t550 = extract<15:8>(v6892)
  t551 = extract<63:56>(v6924)
  t552 = extract<55:48>(v6924)
  t553 = extract<47:40>(v6924)
  t554 = extract<39:32>(v6924)
  t555 = extract<31:24>(v6924)
  t556 = extract<23:16>(v6924)
  t557 = extract<15:8>(v6924)
  t558 = extract<63:56>(v6922)
  t559 = extract<55:48>(v6922)
  t560 = extract<47:40>(v6922)
  t561 = extract<39:32>(v6922)
  t562 = extract<31:24>(v6922)
  t563 = extract<23:16>(v6922)
  t564 = extract<15:8>(v6922)
  t565 = extract<7:0>(v7070)
  t566 = (0x2 * extract<7:0>(v7070))
  t567 = (0x3 * extract<7:0>(v7070))
  t568 = (0x4 * extract<7:0>(v7070))
  t569 = (0x5 * extract<7:0>(v7070))
  t570 = (0x6 * extract<7:0>(v7070))
  t571 = (0x7 * extract<7:0>(v7070))
  t572 = (0x8 * extract<7:0>(v7070))
  t573 = (0x9 * extract<7:0>(v7070))
  t574 = (0xa * extract<7:0>(v7070))
  t575 = (0xb * extract<7:0>(v7070))
  t576 = (0xc * extract<7:0>(v7070))
  t577 = (0xd * extract<7:0>(v7070))
  t578 = (0xe * extract<7:0>(v7070))
  t579 = (0xf * extract<7:0>(v7070))
  t580 = (0x10 * extract<7:0>(v7070))
  t581 = (0x11 * extract<7:0>(v7070))
  t582 = (0x12 * extract<7:0>(v7070))
  t583 = (0x13 * extract<7:0>(v7070))
  t584 = (0x14 * extract<7:0>(v7070))
  t585 = (0x15 * extract<7:0>(v7070))
  t586 = (0x16 * extract<7:0>(v7070))
  t587 = (0x17 * extract<7:0>(v7070))
  t588 = (0x18 * extract<7:0>(v7070))
  t589 = (0x19 * extract<7:0>(v7070))
  t590 = (0x1a * extract<7:0>(v7070))
  t591 = (0x1b * extract<7:0>(v7070))
  t592 = (0x1c * extract<7:0>(v7070))
  t593 = (0x1d * extract<7:0>(v7070))
  t594 = (0x1e * extract<7:0>(v7070))
  t595 = (0x1f * extract<7:0>(v7070))
  t596 = (0x20 * extract<7:0>(v7070))
  t597 = (0x21 * extract<7:0>(v7070))
  t598 = (0x22 * extract<7:0>(v7070))
  t599 = (0x23 * extract<7:0>(v7070))
  t600 = (0x24 * extract<7:0>(v7070))
  t601 = (0x25 * extract<7:0>(v7070))
  t602 = (0x26 * extract<7:0>(v7070))
  t603 = (0x27 * extract<7:0>(v7070))
  t604 = (0x28 * extract<7:0>(v7070))
  t605 = (0x29 * extract<7:0>(v7070))
  t606 = (0x2a * extract<7:0>(v7070))
  t607 = (0x2b * extract<7:0>(v7070))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400d4ad8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14059271f: mov rbp, rsp
    rbp = v2770;

    // 0x140592729: mov r13, r12
    r13 = v2673;

    // 0x14059272c: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14059273b: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14059274a: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140592786: mov rdi, rcx
    rdi = v2859;

    // 0x140592789: mov r15, rcx
    r15 = v2859;

    // 0x14059278c: xor rdi, rdx
    rdi = v2861;

    // 0x140592793: mov rcx, rdi
    rcx = v2874;

    // 0x14059279a: mov r12, rdi
    r12 = v2874;

    // 0x1405927ae: mov r9, r15
    r9 = v2865;

    // 0x1405927b1: xor r9, r8
    r9 = v2903;

    // 0x1405927b8: mov rcx, r9
    rcx = v2914;

    // 0x1405927bf: mov rbx, r9
    rbx = v2914;

    // 0x1405927e7: mov r9, rcx
    r9 = v2974;

    // 0x1405927ff: mov rdi, r15
    rdi = v2865;

    // 0x140592802: xor rdi, rdx
    rdi = v2994;

    // 0x140592809: mov rcx, rdi
    rcx = v3016;

    // 0x140592810: mov r8, rdi
    r8 = v3016;

    // 0x14059283a: or rcx, r9
    rcx = v2981;

    // 0x14059284a: mov r8, r15
    r8 = v2865;

    // 0x14059284d: xor r8, rdi
    r8 = v3099;

    // 0x140592854: mov rcx, r8
    rcx = v3110;

    // 0x14059285b: mov r9, r8
    r9 = v3110;

    // 0x14059288d: imul r11, rcx
    r11 = v2851;

    // 0x140592891: mov r8, rcx
    r8 = v3181;

    // 0x1405928fe: mov r9, r10
    r9 = v2820;

    // 0x140592909: mov rcx, qword ptr [r13 + 0xa8]
    rcx = v2315;

    // 0x140592931: mov rcx, rdi
    rcx = v3328;

    // 0x140592937: mov r10, r15
    r10 = v3360;

    // 0x140592944: imul rsi, r8
    rsi = v3285;

    // 0x140592948: mov rax, r15
    rax = v3360;

    // 0x140592955: imul rdx, r8
    rdx = v3348;

    // 0x1405929a3: mov rax, qword ptr [r13 + 0x158]
    rax = v2059;

    // 0x1405929b4: mov rbx, rax
    rbx = v3533;

    // 0x1405929b7: mov r13, rax
    r13 = v3533;

    // 0x1405929ba: xor rbx, r8
    rbx = t1;

    // 0x1405929bd: imul rbx, r8
    rbx = t2;

    // 0x1405929c1: mov rcx, rbx
    rcx = v3548;

    // 0x1405929c4: shr rcx, 0x3c
    rcx = t3;

    // 0x1405929c8: mov r9, rbx
    r9 = v3548;

    // 0x1405929cb: shr r9, 0x20
    r9 = t4;

    // 0x1405929cf: shr r9, cl
    r9 = t5;

    // 0x1405929dc: mov rdx, rax
    rdx = v3533;

    // 0x1405929df: xor rdx, r14
    rdx = t6;

    // 0x1405929e2: imul rdx, r14
    rdx = t7;

    // 0x1405929e6: mov rcx, rdx
    rcx = v3588;

    // 0x1405929e9: shr rcx, 0x3c
    rcx = t8;

    // 0x1405929ed: mov rax, rdx
    rax = v3588;

    // 0x1405929f0: shr rax, 0x20
    rax = t9;

    // 0x1405929f4: shr rax, cl
    rax = t10;

    // 0x1405929f7: xor r9, rbx
    r9 = t11;

    // 0x1405929fa: imul r9, r8
    r9 = t12;

    // 0x1405929fe: xor rax, rdx
    rax = t13;

    // 0x140592a01: imul rax, r14
    rax = t14;

    // 0x140592a05: xor r9, rax
    r9 = t15;

    // 0x140592a12: add r8, r9
    r8 = t16;

    // 0x140592a1f: mov r9, r13
    r9 = v3539;

    // 0x140592a22: xor r9, rdx
    r9 = t17;

    // 0x140592a25: imul r9, rdx
    r9 = t18;

    // 0x140592a29: mov rcx, r9
    rcx = v3667;

    // 0x140592a2c: shr rcx, 0x3c
    rcx = t19;

    // 0x140592a30: mov rbx, r9
    rbx = v3667;

    // 0x140592a33: shr rbx, 0x20
    rbx = t20;

    // 0x140592a37: shr rbx, cl
    rbx = t21;

    // 0x140592a3a: xor rbx, r9
    rbx = t22;

    // 0x140592a3d: imul rbx, rdx
    rbx = t23;

    // 0x140592a41: xor rbx, rax
    rbx = t24;

    // 0x140592a4e: xor rdx, rbx
    rdx = t25;

    // 0x140592a5b: mov rbx, r13
    rbx = v3539;

    // 0x140592a5e: xor rbx, r9
    rbx = t26;

    // 0x140592a61: imul rbx, r9
    rbx = t27;

    // 0x140592a65: mov rcx, rbx
    rcx = v3734;

    // 0x140592a68: shr rcx, 0x3c
    rcx = t28;

    // 0x140592a6c: mov r14, rbx
    r14 = v3734;

    // 0x140592a6f: shr r14, 0x20
    r14 = t29;

    // 0x140592a73: shr r14, cl
    r14 = t30;

    // 0x140592a76: xor r14, rbx
    r14 = t31;

    // 0x140592a79: imul r14, r9
    r14 = t32;

    // 0x140592a7d: xor r14, rax
    r14 = t33;

    // 0x140592a8a: xor rcx, r14
    rcx = t34;

    // 0x140592a8f: or rcx, rdx
    rcx = t35;

    // 0x140592a92: sete bl
    rbx = t36;

    // 0x140592a9f: mov r9, r13
    r9 = v3539;

    // 0x140592aa2: xor r9, rdx
    r9 = t37;

    // 0x140592aa5: imul r9, rdx
    r9 = t38;

    // 0x140592aa9: mov rcx, r9
    rcx = v3817;

    // 0x140592aac: shr rcx, 0x3c
    rcx = t39;

    // 0x140592ab0: mov r14, r9
    r14 = v3817;

    // 0x140592ab3: shr r14, 0x20
    r14 = t40;

    // 0x140592ab7: shr r14, cl
    r14 = t41;

    // 0x140592aba: xor r14, r9
    r14 = t42;

    // 0x140592abd: imul r14, rdx
    r14 = t43;

    // 0x140592ac1: xor r14, rax
    r14 = t44;

    // 0x140592ad6: sete dil
    rdi = t45;

    // 0x140592ada: and edi, ebx
    rdi = t46;

    // 0x140592aea: mov r9, r13
    r9 = v3539;

    // 0x140592aed: xor r9, rsi
    r9 = t47;

    // 0x140592af0: imul r9, rsi
    r9 = t48;

    // 0x140592af4: mov rcx, r9
    rcx = v3908;

    // 0x140592af7: shr rcx, 0x3c
    rcx = t49;

    // 0x140592afb: mov rbx, r9
    rbx = v3908;

    // 0x140592afe: shr rbx, 0x20
    rbx = t50;

    // 0x140592b02: shr rbx, cl
    rbx = t51;

    // 0x140592b0f: mov rax, r13
    rax = v3539;

    // 0x140592b12: xor rax, rdx
    rax = t52;

    // 0x140592b15: imul rax, rdx
    rax = t53;

    // 0x140592b19: mov rcx, rax
    rcx = v3948;

    // 0x140592b1c: shr rcx, 0x3c
    rcx = t54;

    // 0x140592b20: mov r14, rax
    r14 = v3948;

    // 0x140592b23: shr r14, 0x20
    r14 = t55;

    // 0x140592b27: shr r14, cl
    r14 = t56;

    // 0x140592b2a: xor rbx, r9
    rbx = t57;

    // 0x140592b2d: imul rbx, rsi
    rbx = t58;

    // 0x140592b31: xor r14, rax
    r14 = t59;

    // 0x140592b34: imul r14, rdx
    r14 = t60;

    // 0x140592b38: xor r14, rbx
    r14 = t61;

    // 0x140592b45: xor rax, r14
    rax = t62;

    // 0x140592b52: mov rsi, r13
    rsi = v3539;

    // 0x140592b55: xor rsi, rdx
    rsi = t63;

    // 0x140592b58: imul rsi, rdx
    rsi = t64;

    // 0x140592b5c: mov rcx, rsi
    rcx = v4026;

    // 0x140592b5f: shr rcx, 0x3c
    rcx = t65;

    // 0x140592b63: mov r9, rsi
    r9 = v4026;

    // 0x140592b66: shr r9, 0x20
    r9 = t66;

    // 0x140592b6a: shr r9, cl
    r9 = t67;

    // 0x140592b6d: xor r9, rsi
    r9 = t68;

    // 0x140592b70: imul r9, rdx
    r9 = t69;

    // 0x140592b74: xor r9, rbx
    r9 = t70;

    // 0x140592b81: xor rcx, r9
    rcx = t71;

    // 0x140592b84: imul r8, rdi
    r8 = t72;

    // 0x140592b8a: or rcx, rax
    rcx = t73;

    // 0x140592b8d: sete dl
    rdx = t74;

    // 0x140592b9a: mov rsi, r13
    rsi = v3539;

    // 0x140592b9d: mov rdi, r13
    rdi = v3539;

    // 0x140592ba7: xor rsi, rax
    rsi = t75;

    // 0x140592baa: imul rsi, rax
    rsi = t76;

    // 0x140592bae: mov rcx, rsi
    rcx = v4126;

    // 0x140592bb1: shr rcx, 0x3c
    rcx = t77;

    // 0x140592bb5: mov r9, rsi
    r9 = v4126;

    // 0x140592bb8: shr r9, 0x20
    r9 = t78;

    // 0x140592bbc: shr r9, cl
    r9 = t79;

    // 0x140592bbf: xor r9, rsi
    r9 = t80;

    // 0x140592bc2: imul r9, rax
    r9 = t81;

    // 0x140592bc6: xor r9, rbx
    r9 = t82;

    // 0x140592bd6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2792;

    // 0x140592bda: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x140592be1: mov r13, qword ptr [rcx + 8]
    r13 = v2048;

    // 0x140592be5: mov rax, qword ptr [rcx + 0x30]
    rax = v2050;

    // 0x140592bfb: mov r14, qword ptr [rcx + 0x50]
    r14 = v2054;

    // 0x140592bff: mov rax, qword ptr [rcx + 0xe8]
    rax = v2051;

    // 0x140592c0d: mov rax, qword ptr [rcx + 0x170]
    rax = v2049;

    // 0x140592c28: sete al
    rax = t83;

    // 0x140592c2b: and eax, edx
    rax = t84;

    // 0x140592c2d: mov rsi, rax
    rsi = v4272;

    // 0x140592c3e: mov rdx, rdi
    rdx = v4106;

    // 0x140592c41: xor rdx, rax
    rdx = t85;

    // 0x140592c44: imul rdx, rax
    rdx = t86;

    // 0x140592c48: mov rcx, rdx
    rcx = v4303;

    // 0x140592c4b: shr rcx, 0x3c
    rcx = t87;

    // 0x140592c4f: mov rdi, rdx
    rdi = v4303;

    // 0x140592c52: shr rdi, 0x20
    rdi = t88;

    // 0x140592c56: shr rdi, cl
    rdi = t89;

    // 0x140592c59: xor rdi, rdx
    rdi = t90;

    // 0x140592c5c: imul rdi, rax
    rdi = t91;

    // 0x140592c60: xor rdi, rbx
    rdi = t92;

    // 0x140592c6a: mov rax, rdi
    rax = v4343;

    // 0x140592c6d: sub rax, r8
    rax = t93;

    // 0x140592c7a: add r9, rax
    r9 = t94;

    // 0x140592c7d: imul r9, rsi
    r9 = t95;

    // 0x140592c8b: mov r11, r14
    r11 = v4226;

    // 0x140592c8e: mov rdi, r14
    rdi = v4226;

    // 0x140592c91: xor rdi, rax
    rdi = t96;

    // 0x140592c94: imul rdi, rax
    rdi = t97;

    // 0x140592c98: mov rcx, rdi
    rcx = v4398;

    // 0x140592c9b: shr rcx, 0x3c
    rcx = t98;

    // 0x140592c9f: mov rsi, rdi
    rsi = v4398;

    // 0x140592ca2: shr rsi, 0x20
    rsi = t99;

    // 0x140592ca6: shr rsi, cl
    rsi = t100;

    // 0x140592ca9: add r9, r8
    r9 = t101;

    // 0x140592cac: xor rsi, rdi
    rsi = t102;

    // 0x140592caf: imul rsi, rax
    rsi = t103;

    // 0x140592cbd: mov rdi, r14
    rdi = v4226;

    // 0x140592cc0: xor rdi, rax
    rdi = t104;

    // 0x140592cc3: imul rdi, rax
    rdi = t105;

    // 0x140592cc7: mov rcx, rdi
    rcx = v4457;

    // 0x140592cca: shr rcx, 0x3c
    rcx = t106;

    // 0x140592cce: mov rbx, rdi
    rbx = v4457;

    // 0x140592cd1: shr rbx, 0x20
    rbx = t107;

    // 0x140592cd5: shr rbx, cl
    rbx = t108;

    // 0x140592cd8: xor rbx, rdi
    rbx = t109;

    // 0x140592cdb: imul rbx, rax
    rbx = t110;

    // 0x140592cdf: mov rax, qword ptr [rbp - 0x50]
    rax = v2820;

    // 0x140592cf9: sub rcx, r9
    rcx = t111;

    // 0x140592cfc: imul rcx, rax
    rcx = v4523;

    // 0x140592d04: xor rbx, rsi
    rbx = t112;

    // 0x140592d14: xor rax, rbx
    rax = t113;

    // 0x140592d1e: sete r8b
    r8 = t114;

    // 0x140592d2c: xor r14, rdi
    r14 = t115;

    // 0x140592d2f: imul r14, rdi
    r14 = t116;

    // 0x140592d33: mov rcx, r14
    rcx = v4591;

    // 0x140592d36: shr rcx, 0x3c
    rcx = t117;

    // 0x140592d3a: mov rbx, r14
    rbx = v4591;

    // 0x140592d3d: shr rbx, 0x20
    rbx = t118;

    // 0x140592d41: shr rbx, cl
    rbx = t119;

    // 0x140592d44: xor rbx, r14
    rbx = t120;

    // 0x140592d47: imul rbx, rdi
    rbx = t121;

    // 0x140592d4b: and r8d, edx
    r8 = t122;

    // 0x140592d51: xor rbx, rsi
    rbx = t123;

    // 0x140592d60: xor rax, rbx
    rax = t124;

    // 0x140592d6a: sete dil
    rdi = t125;

    // 0x140592d78: mov rdx, r11
    rdx = v4387;

    // 0x140592d82: xor rdx, rbx
    rdx = t126;

    // 0x140592d85: imul rdx, rbx
    rdx = t127;

    // 0x140592d89: mov rcx, rdx
    rcx = v4699;

    // 0x140592d8c: shr rcx, 0x3c
    rcx = t128;

    // 0x140592d90: mov rax, rdx
    rax = v4699;

    // 0x140592d93: shr rax, 0x20
    rax = t129;

    // 0x140592d97: shr rax, cl
    rax = t130;

    // 0x140592d9a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3411;

    // 0x140592d9e: mov r10, qword ptr [rbp - 0x40]
    r10 = v3476;

    // 0x140592daa: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3434;

    // 0x140592dae: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3514;

    // 0x140592db9: xor rax, rdx
    rax = t131;

    // 0x140592dbc: imul rax, rbx
    rax = t132;

    // 0x140592dc0: xor rax, rsi
    rax = t133;

    // 0x140592dcd: xor rcx, rax
    rcx = t134;

    // 0x140592dd9: sete al
    rax = t135;

    // 0x140592ddc: and eax, edi
    rax = t136;

    // 0x140592dde: and eax, r8d
    rax = t137;

    // 0x140592de1: mov r8, rax
    r8 = v4811;

    // 0x140592df2: xor r11, rdx
    r11 = t138;

    // 0x140592df5: imul r11, rdx
    r11 = t139;

    // 0x140592df9: mov rcx, r11
    rcx = v4840;

    // 0x140592dfc: shr rcx, 0x3c
    rcx = t140;

    // 0x140592e00: mov rax, r11
    rax = v4840;

    // 0x140592e03: shr rax, 0x20
    rax = t141;

    // 0x140592e07: shr rax, cl
    rax = t142;

    // 0x140592e0a: xor rax, r11
    rax = t143;

    // 0x140592e0d: imul rax, rdx
    rax = t144;

    // 0x140592e11: xor rax, rsi
    rax = t145;

    // 0x140592e14: sub rax, r9
    rax = t146;

    // 0x140592e17: mov r11, qword ptr [rbp - 0x10]
    r11 = v4531;

    // 0x140592e1b: sub rax, r11
    rax = t147;

    // 0x140592e28: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2865;

    // 0x140592e2c: xor rdi, rdx
    rdi = v4905;

    // 0x140592e33: mov rcx, rdi
    rcx = v4916;

    // 0x140592e3a: mov rsi, rdi
    rsi = v4916;

    // 0x140592e3d: mov r10, rdi
    r10 = v4916;

    // 0x140592e51: add rdi, rax
    rdi = t148;

    // 0x140592e54: mov rax, qword ptr [rbp - 0x20]
    rax = v3192;

    // 0x140592e69: imul rdi, r8
    rdi = t149;

    // 0x140592e6d: sub rsi, r9
    rsi = t150;

    // 0x140592e70: sub rsi, r11
    rsi = t151;

    // 0x140592e73: sub rsi, rdi
    rsi = t152;

    // 0x140592e80: add r10, rsi
    r10 = t153;

    // 0x140592e83: imul r10, rax
    r10 = v5025;

    // 0x140592e87: lea r14, [r11 + rdi]
    r14 = t154;

    // 0x140592e8b: lea rax, [r14 + r9]
    rax = t155;

    // 0x140592e8f: add rax, r10
    rax = t156;

    // 0x140592e9c: mov r11, r13
    r11 = v4198;

    // 0x140592e9f: xor r11, r8
    r11 = t157;

    // 0x140592ea2: imul r11, r8
    r11 = t158;

    // 0x140592ea6: mov rcx, r11
    rcx = v5060;

    // 0x140592ea9: shr rcx, 0x3c
    rcx = t159;

    // 0x140592ead: mov rbx, r11
    rbx = v5060;

    // 0x140592eb0: shr rbx, 0x20
    rbx = t160;

    // 0x140592eb4: shr rbx, cl
    rbx = t161;

    // 0x140592ec1: sub rsi, rax
    rsi = t162;

    // 0x140592ec4: xor rbx, r11
    rbx = t163;

    // 0x140592ec7: imul rbx, r8
    rbx = t164;

    // 0x140592ed5: mov r11, r13
    r11 = v4198;

    // 0x140592ed8: xor r11, r8
    r11 = t165;

    // 0x140592edb: imul r11, r8
    r11 = t166;

    // 0x140592edf: mov rcx, r11
    rcx = v5121;

    // 0x140592ee2: shr rcx, 0x3c
    rcx = t167;

    // 0x140592ee6: mov rax, r11
    rax = v5121;

    // 0x140592ee9: shr rax, 0x20
    rax = t168;

    // 0x140592eed: shr rax, cl
    rax = t169;

    // 0x140592ef0: xor rax, r11
    rax = t170;

    // 0x140592ef3: imul rax, r8
    rax = t171;

    // 0x140592ef7: xor rbx, rax
    rbx = t172;

    // 0x140592f04: xor r11, rbx
    r11 = t173;

    // 0x140592f11: mov r15, r13
    r15 = v4198;

    // 0x140592f14: xor r15, r8
    r15 = t174;

    // 0x140592f17: imul r15, r8
    r15 = t175;

    // 0x140592f1b: mov rcx, r15
    rcx = v5188;

    // 0x140592f1e: shr rcx, 0x3c
    rcx = t176;

    // 0x140592f22: mov rbx, r15
    rbx = v5188;

    // 0x140592f25: shr rbx, 0x20
    rbx = t177;

    // 0x140592f29: shr rbx, cl
    rbx = t178;

    // 0x140592f2c: xor rbx, r15
    rbx = t179;

    // 0x140592f2f: imul rbx, r8
    rbx = t180;

    // 0x140592f33: xor rbx, rax
    rbx = t181;

    // 0x140592f40: mov r12, r13
    r12 = v4198;

    // 0x140592f43: xor r12, r8
    r12 = t182;

    // 0x140592f46: imul r12, r8
    r12 = t183;

    // 0x140592f4a: mov rcx, r12
    rcx = v5246;

    // 0x140592f4d: shr rcx, 0x3c
    rcx = t184;

    // 0x140592f51: mov r15, r12
    r15 = v5246;

    // 0x140592f54: shr r15, 0x20
    r15 = t185;

    // 0x140592f58: shr r15, cl
    r15 = t186;

    // 0x140592f65: xor rcx, rbx
    rcx = t187;

    // 0x140592f68: or rcx, r11
    rcx = t188;

    // 0x140592f6b: xor r15, r12
    r15 = t189;

    // 0x140592f6e: imul r15, r8
    r15 = t190;

    // 0x140592f72: xor r15, rax
    r15 = t191;

    // 0x140592f7f: xor r8, r15
    r8 = t192;

    // 0x140592f82: mov r12, qword ptr [rbp - 0x50]
    r12 = v2820;

    // 0x140592f89: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3211;

    // 0x140592f99: or r8, rcx
    r8 = t193;

    // 0x140592f9c: sete r11b
    r11 = t194;

    // 0x140592fad: mov r15, r13
    r15 = v4198;

    // 0x140592fb0: xor r15, r8
    r15 = t195;

    // 0x140592fb3: imul r15, r8
    r15 = t196;

    // 0x140592fb7: mov rcx, r15
    rcx = v5371;

    // 0x140592fba: shr rcx, 0x3c
    rcx = t197;

    // 0x140592fbe: mov r11, r15
    r11 = v5371;

    // 0x140592fc1: shr r11, 0x20
    r11 = t198;

    // 0x140592fc5: shr r11, cl
    r11 = t199;

    // 0x140592fc8: xor r11, r15
    r11 = t200;

    // 0x140592fcb: imul r11, r8
    r11 = t201;

    // 0x140592fcf: xor r11, rax
    r11 = t202;

    // 0x140592fd6: mov rax, r11
    rax = v5411;

    // 0x140592fd9: sub rax, r9
    rax = t203;

    // 0x140592fdc: sub rax, qword ptr [rbp - 0x10]
    rax = t204;

    // 0x140592fe0: sub rax, rdi
    rax = t205;

    // 0x140592fe3: sub rax, r10
    rax = t206;

    // 0x140592fe6: sub rax, rsi
    rax = v5455;

    // 0x140592ff3: add rcx, rax
    rcx = t207;

    // 0x140592ff6: add r9, qword ptr [rbp - 0x80]
    r9 = t208;

    // 0x140592ffa: add r9, r14
    r9 = t209;

    // 0x140592ffd: add r9, r10
    r9 = t210;

    // 0x140593000: add r9, rsi
    r9 = v5497;

    // 0x14059300d: add r14, r9
    r14 = t211;

    // 0x140593010: mov r9, rdx
    r9 = v5353;

    // 0x14059301b: add r14, rcx
    r14 = v5515;

    // 0x140593030: imul rdi, r13
    rdi = t212;

    // 0x140593034: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4508;

    // 0x140593038: imul rdx, r13
    rdx = v4198;

    // 0x140593046: mov rax, rdx
    rax = v5569;

    // 0x140593049: imul rax, rsi
    rax = t213;

    // 0x14059304d: add rax, rdi
    rax = t214;

    // 0x140593050: imul rdx, rcx
    rdx = t215;

    // 0x14059305d: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4254;

    // 0x140593068: imul rcx, r13
    rcx = t216;

    // 0x14059306c: add rcx, rdx
    rcx = t217;

    // 0x14059306f: add rcx, rdi
    rcx = v5625;

    // 0x140593072: imul r13, rsi
    r13 = t218;

    // 0x140593076: add r13, rdx
    r13 = t219;

    // 0x140593079: mov r10, qword ptr [rbp - 0x20]
    r10 = v4959;

    // 0x14059307d: mov r12, r10
    r12 = v5653;

    // 0x140593080: mov r8, qword ptr [rbp - 0x18]
    r8 = v4811;

    // 0x140593084: or r12, r8
    r12 = t220;

    // 0x140593087: imul rcx, r12
    rcx = t221;

    // 0x14059308b: add rax, rcx
    rax = t222;

    // 0x14059308e: sub r13, rcx
    r13 = t223;

    // 0x140593091: mov rsi, rbx
    rsi = v5331;

    // 0x140593094: or rsi, r9
    rsi = v5523;

    // 0x14059309b: add r13, rax
    r13 = v5670;

    // 0x14059309e: mov rax, qword ptr [rbp - 0x90]
    rax = v4657;

    // 0x1405930a5: or rax, qword ptr [rbp - 0xa0]
    rax = t224;

    // 0x1405930ac: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4213;

    // 0x1405930b3: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4200;

    // 0x1405930ba: sub r9, rdi
    r9 = t225;

    // 0x1405930bd: or rax, qword ptr [rbp - 0x30]
    rax = t226;

    // 0x1405930c1: setne al
    rax = t227;

    // 0x1405930c4: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3159;

    // 0x1405930cb: or rcx, qword ptr [rbp - 0xe8]
    rcx = v3065;

    // 0x1405930d2: mov dl, byte ptr [rbp - 1]
    rdx = t228;

    // 0x1405930d5: or al, dl
    rax = t227;

    // 0x1405930d7: or rcx, qword ptr [rbp - 0xf0]
    rcx = v2974;

    // 0x1405930de: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2792;

    // 0x1405930e9: mov r14, rbx
    r14 = v5762;

    // 0x1405930f1: movzx edx, al
    rdx = t229;

    // 0x1405930f9: or rbx, rsi
    rbx = v5688;

    // 0x1405930fc: mov rax, r9
    rax = v5720;

    // 0x140593103: add rax, rdi
    rax = v5716;

    // 0x140593106: mov r9, rax
    r9 = v5823;

    // 0x140593109: mov rax, qword ptr [rbp - 0x98]
    rax = v4387;

    // 0x140593110: mov rcx, rax
    rcx = v5833;

    // 0x140593113: shr rcx, 0x24
    rcx = t230;

    // 0x14059311c: lea rdi, [rax + rdx]
    rdi = t231;

    // 0x14059312a: and rdi, r11
    rdi = t232;

    // 0x140593130: adc ecx, 0
    rcx = t233;

    // 0x140593137: mov r11, r14
    r11 = v5786;

    // 0x14059313a: shl rcx, 0x24
    rcx = t234;

    // 0x14059313e: or rcx, rdi
    rcx = t235;

    // 0x14059314f: imul rdi, rcx
    rdi = t236;

    // 0x140593153: mov r9, qword ptr [rbp - 0x78]
    r9 = v3879;

    // 0x140593157: imul r9, rcx
    r9 = t237;

    // 0x140593169: imul r15, r9
    r15 = t238;

    // 0x14059316d: add r15, rdi
    r15 = t239;

    // 0x140593170: imul rcx, r14
    rcx = t240;

    // 0x140593174: add rcx, rax
    rcx = t241;

    // 0x140593177: imul r9, rdx
    r9 = t242;

    // 0x14059317b: add r9, rcx
    r9 = t243;

    // 0x14059317e: mov rax, qword ptr [rbp - 0x48]
    rax = v4508;

    // 0x140593182: mov rcx, rax
    rcx = v5955;

    // 0x140593185: or rcx, r8
    rcx = t244;

    // 0x140593188: mov r13, qword ptr [rbp - 0x68]
    r13 = v4272;

    // 0x14059318c: or rcx, r13
    rcx = t245;

    // 0x14059318f: or rcx, rsi
    rcx = v5968;

    // 0x140593192: mov r8, rsi
    r8 = v5688;

    // 0x140593199: or rcx, r10
    rcx = t246;

    // 0x14059319c: imul r9, rcx
    r9 = t247;

    // 0x1405931a0: add r9, r15
    r9 = t248;

    // 0x1405931a7: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4254;

    // 0x1405931ab: mov rdx, rsi
    rdx = v6025;

    // 0x1405931cb: and r14, r10
    r14 = v6049;

    // 0x1405931db: mov rdx, rsi
    rdx = v6025;

    // 0x1405931e1: mov rsi, r10
    rsi = v6049;

    // 0x1405931f1: or r15, rdx
    r15 = v6085;

    // 0x1405931f4: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4228;

    // 0x1405931fb: sub rdx, r15
    rdx = v6132;

    // 0x140593202: add rdx, r15
    rdx = v6125;

    // 0x14059320c: mov r9, r13
    r9 = v5966;

    // 0x14059320f: mov r14, qword ptr [rbp - 0xf8]
    r14 = v2807;

    // 0x140593236: add rdi, r14
    rdi = v6167;

    // 0x140593247: add r9, rdx
    r9 = v6181;

    // 0x14059324e: add rdi, r9
    rdi = v6207;

    // 0x140593251: sub rdx, r9
    rdx = v6181;

    // 0x140593254: mov r9, rdx
    r9 = v6219;

    // 0x140593257: sub r9, r14
    r9 = v6227;

    // 0x140593264: mov r13, qword ptr [rbp - 0x50]
    r13 = v2820;

    // 0x140593278: add r15, r9
    r15 = v6250;

    // 0x14059327b: imul r15, r12
    r15 = t249;

    // 0x14059327f: add rdi, r15
    rdi = v6266;

    // 0x140593282: sub rdx, r15
    rdx = t250;

    // 0x140593289: add rdx, rdi
    rdx = v6270;

    // 0x14059328c: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3539;

    // 0x140593293: mov rdi, r10
    rdi = v6298;

    // 0x140593296: and rdi, rsi
    rdi = t251;

    // 0x140593299: lea r9, [r10 + 1]
    r9 = t252;

    // 0x14059329d: and r9, rsi
    r9 = t253;

    // 0x1405932a0: mov rsi, r10
    rsi = v6298;

    // 0x1405932a3: mov rax, r10
    rax = v6298;

    // 0x1405932a6: shr rsi, 0x24
    rsi = t254;

    // 0x1405932ad: adc esi, 0
    rsi = t255;

    // 0x1405932b7: shl rsi, 0x24
    rsi = t256;

    // 0x1405932bb: or rsi, r9
    rsi = t257;

    // 0x1405932cc: imul r9, rsi
    r9 = t258;

    // 0x1405932da: mov r14, qword ptr [rbp - 0x78]
    r14 = v3879;

    // 0x1405932de: imul rdi, r14
    rdi = t259;

    // 0x1405932ec: imul r10, r14
    r10 = t260;

    // 0x1405932f0: imul r14, rsi
    r14 = t261;

    // 0x140593302: imul r12, r14
    r12 = t262;

    // 0x140593306: add r12, r9
    r12 = t263;

    // 0x140593309: imul rsi, r15
    rsi = t264;

    // 0x14059330d: add rsi, rax
    rsi = t265;

    // 0x140593310: imul r14, rdx
    r14 = t266;

    // 0x140593314: add r14, rsi
    r14 = t267;

    // 0x140593317: imul r14, rcx
    r14 = t268;

    // 0x14059331b: add r14, r12
    r14 = t269;

    // 0x140593325: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4241;

    // 0x14059332c: mov rax, qword ptr [rbp - 0x40]
    rax = v4732;

    // 0x140593330: sub rcx, rax
    rcx = v6460;

    // 0x140593337: add rcx, rax
    rcx = v6462;

    // 0x140593341: mov r12, r11
    r12 = v5885;

    // 0x14059334e: add rax, qword ptr [rbp - 0xd0]
    rax = t270;

    // 0x140593362: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4272;

    // 0x140593366: imul rax, rbx
    rax = t271;

    // 0x140593374: sub rdx, rax
    rdx = t272;

    // 0x140593377: mov r14, qword ptr [rbp - 0x48]
    r14 = v4508;

    // 0x14059337b: imul rdx, r14
    rdx = v6524;

    // 0x14059337f: sub rcx, rax
    rcx = t273;

    // 0x140593382: mov r9, qword ptr [rbp - 0x80]
    r9 = v4185;

    // 0x140593386: sub rcx, rdx
    rcx = t274;

    // 0x140593389: sub rcx, r9
    rcx = t275;

    // 0x140593396: add rsi, rcx
    rsi = t276;

    // 0x140593399: add rax, r9
    rax = t277;

    // 0x14059339c: add rax, rdx
    rax = t278;

    // 0x1405933a9: add rcx, rax
    rcx = t279;

    // 0x1405933ac: mov r8, qword ptr [rbp - 0x28]
    r8 = v5688;

    // 0x1405933b4: add rcx, rsi
    rcx = v6592;

    // 0x1405933c8: add rax, qword ptr [rbp - 0x38]
    rax = t280;

    // 0x1405933d1: mov r11, qword ptr [rbp - 0x88]
    r11 = v2794;

    // 0x1405933e8: add rcx, rax
    rcx = v6651;

    // 0x1405933fd: add rax, r10
    rax = t281;

    // 0x140593400: imul rax, rbx
    rax = t282;

    // 0x140593404: sub r10, rax
    r10 = t283;

    // 0x140593411: add rcx, r10
    rcx = t284;

    // 0x140593414: imul rcx, r14
    rcx = v6702;

    // 0x140593418: sub r10, rcx
    r10 = t285;

    // 0x140593425: add rdx, r10
    rdx = t286;

    // 0x140593428: imul rdx, qword ptr [rbp - 0x18]
    rdx = t287;

    // 0x14059342d: sub r10, rdx
    r10 = t288;

    // 0x14059343a: add rsi, r10
    rsi = t289;

    // 0x14059343d: imul rsi, qword ptr [rbp - 0x20]
    rsi = v6746;

    // 0x140593442: sub r10, rsi
    r10 = t290;

    // 0x14059344f: add r9, r10
    r9 = t291;

    // 0x140593456: add rdi, r11
    rdi = t292;

    // 0x140593459: add rdi, rax
    rdi = t293;

    // 0x14059345c: add rdi, rcx
    rdi = t294;

    // 0x14059345f: add rdi, rdx
    rdi = t295;

    // 0x140593462: add rdi, rsi
    rdi = t296;

    // 0x140593465: add rdi, r9
    rdi = v6812;

    // 0x140593472: add rax, rdi
    rax = t297;

    // 0x140593475: add rax, qword ptr [rbp - 0x10]
    rax = t298;

    // 0x140593480: pop rbp
    rbp = v2057;

    // 0x14040968f: mov rsp, r12
    rsp = v6495;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5699;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5831;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6006;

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
    r9 = v6146;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6290;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6441;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6476;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v6878;

    // 0x14014ff7b: mov rax, rcx
    rax = v6872;

    // 0x14014ff88: mov r10, rsi
    r10 = v7006;

    // 0x14014ff8b: imul r10, r8
    r10 = 0x5b8c3fb556333400;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7014;

    // 0x14014ff96: mov rcx, r10
    rcx = v7014;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v6928;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x31d37f35acaf3399;

    // 0x14014ffad: shl rax, 0x30
    rax = t299;

    // 0x14014ffb1: or rax, r9
    rax = v7063;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffeb: xor rcx, rdx
    rcx = 0x4fac64a9e4cd8f1c;

    // 0x140150003: sub r9, rdx
    r9 = 0x108bda169a4bade0;

    // 0x140150006: mov rdx, rax
    rdx = v7070;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t300;
    *(uint8_t*)0x7fff001fee4e = t301;
    *(uint8_t*)0x7fff001fee4d = t302;
    *(uint8_t*)0x7fff001fee4c = t303;
    *(uint8_t*)0x7fff001fee4b = t304;
    *(uint8_t*)0x7fff001fee4a = t305;
    *(uint8_t*)0x7fff001fee49 = t306;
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
    *(uint8_t*)0x7fff001fee77 = t307;
    *(uint8_t*)0x7fff001fee76 = t308;
    *(uint8_t*)0x7fff001fee75 = t309;
    *(uint8_t*)0x7fff001fee74 = t310;
    *(uint8_t*)0x7fff001fee73 = t311;
    *(uint8_t*)0x7fff001fee72 = t312;
    *(uint8_t*)0x7fff001fee71 = t313;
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
    *(uint8_t*)0x7fff001fee97 = t314;
    *(uint8_t*)0x7fff001fee96 = t315;
    *(uint8_t*)0x7fff001fee95 = t316;
    *(uint8_t*)0x7fff001fee94 = t317;
    *(uint8_t*)0x7fff001fee93 = t318;
    *(uint8_t*)0x7fff001fee92 = t319;
    *(uint8_t*)0x7fff001fee91 = t320;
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
    *(uint8_t*)0x7fff001feecf = t321;
    *(uint8_t*)0x7fff001feece = t322;
    *(uint8_t*)0x7fff001feecd = t323;
    *(uint8_t*)0x7fff001feecc = t324;
    *(uint8_t*)0x7fff001feecb = t325;
    *(uint8_t*)0x7fff001feeca = t326;
    *(uint8_t*)0x7fff001feec9 = t327;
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
    *(uint8_t*)0x7fff001fee27 = t328;
    *(uint8_t*)0x7fff001fee26 = t329;
    *(uint8_t*)0x7fff001fee25 = t330;
    *(uint8_t*)0x7fff001fee24 = t331;
    *(uint8_t*)0x7fff001fee23 = t332;
    *(uint8_t*)0x7fff001fee22 = t333;
    *(uint8_t*)0x7fff001fee21 = t334;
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
    *(uint8_t*)0x7fff001fef2f = t335;
    *(uint8_t*)0x7fff001fef2e = t336;
    *(uint8_t*)0x7fff001fef2d = t337;
    *(uint8_t*)0x7fff001fef2c = t338;
    *(uint8_t*)0x7fff001fef2b = t339;
    *(uint8_t*)0x7fff001fef2a = t340;
    *(uint8_t*)0x7fff001fef29 = t341;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t342;
    *(uint8_t*)0x7fff001fef3e = t343;
    *(uint8_t*)0x7fff001fef3d = t344;
    *(uint8_t*)0x7fff001fef3c = t345;
    *(uint8_t*)0x7fff001fef3b = t346;
    *(uint8_t*)0x7fff001fef3a = t347;
    *(uint8_t*)0x7fff001fef39 = t348;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t349;
    *(uint8_t*)0x7fff001fef46 = t350;
    *(uint8_t*)0x7fff001fef45 = t351;
    *(uint8_t*)0x7fff001fef44 = t352;
    *(uint8_t*)0x7fff001fef43 = t353;
    *(uint8_t*)0x7fff001fef42 = t354;
    *(uint8_t*)0x7fff001fef41 = t355;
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
    *(uint8_t*)0x7fff001fef67 = t356;
    *(uint8_t*)0x7fff001fef66 = t357;
    *(uint8_t*)0x7fff001fef65 = t358;
    *(uint8_t*)0x7fff001fef64 = t359;
    *(uint8_t*)0x7fff001fef63 = t360;
    *(uint8_t*)0x7fff001fef62 = t361;
    *(uint8_t*)0x7fff001fef61 = t362;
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
    *(uint8_t*)0x7fff001fef97 = t363;
    *(uint8_t*)0x7fff001fef96 = t364;
    *(uint8_t*)0x7fff001fef95 = t365;
    *(uint8_t*)0x7fff001fef94 = t366;
    *(uint8_t*)0x7fff001fef93 = t367;
    *(uint8_t*)0x7fff001fef92 = t368;
    *(uint8_t*)0x7fff001fef91 = t369;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t370;
    *(uint8_t*)0x7fff001fef9e = t371;
    *(uint8_t*)0x7fff001fef9d = t372;
    *(uint8_t*)0x7fff001fef9c = t373;
    *(uint8_t*)0x7fff001fef9b = t374;
    *(uint8_t*)0x7fff001fef9a = t375;
    *(uint8_t*)0x7fff001fef99 = t376;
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
    *(uint8_t*)0x7fff001fefb7 = t377;
    *(uint8_t*)0x7fff001fefb6 = t378;
    *(uint8_t*)0x7fff001fefb5 = t379;
    *(uint8_t*)0x7fff001fefb4 = t380;
    *(uint8_t*)0x7fff001fefb3 = t381;
    *(uint8_t*)0x7fff001fefb2 = t382;
    *(uint8_t*)0x7fff001fefb1 = t383;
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

    // 0x140425940: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400d4ae9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400d4afa: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14059271e: push rbp
    *(uint8_t*)0x7fff001fee37 = t356;
    *(uint8_t*)0x7fff001fee36 = t357;
    *(uint8_t*)0x7fff001fee35 = t358;
    *(uint8_t*)0x7fff001fee34 = t359;
    *(uint8_t*)0x7fff001fee33 = t360;
    *(uint8_t*)0x7fff001fee32 = t361;
    *(uint8_t*)0x7fff001fee31 = t362;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140592734: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x140592743: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v2807;

    // 0x1405927ea: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2974;

    // 0x1405927fb: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v2865;

    // 0x140592831: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3065;

    // 0x14059287c: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3159;

    // 0x1405928a1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbe8700344e24aa14;

    // 0x1405928a8: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v3211;

    // 0x1405928b8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x257a3effa97e5852;

    // 0x1405928be: mov dword ptr [rbp - 0x28], edx
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x1405928cb: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x257a3effa97e5851;

    // 0x1405928d1: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140592901: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x86;
    *(uint8_t*)0x7fff001fede6 = 0xaa;
    *(uint8_t*)0x7fff001fede5 = 0xb;
    *(uint8_t*)0x7fff001fede4 = 0xa8;
    *(uint8_t*)0x7fff001fede3 = 0xc8;
    *(uint8_t*)0x7fff001fede2 = 0x2d;
    *(uint8_t*)0x7fff001fede1 = 0x4d;
    *(uint64_t*)0x7fff001fede0 = v2820;

    // 0x140592905: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x140592940: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3192;

    // 0x140592951: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3411;

    // 0x14059295c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3434;

    // 0x140592973: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3476;

    // 0x14059299c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x14;
    *(uint8_t*)0x7fff001fed89 = 0xff;
    *(uint64_t*)0x7fff001fed88 = v3514;

    // 0x140592ace: cmp r14, rax
    *(bytes<0>*)<sym> = t384;

    // 0x140592ada: and edi, ebx
    *(bytes<0>*)<sym> = t385;

    // 0x140592adc: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t386;
    *(uint8_t*)0x7fff001fedbe = t387;
    *(uint8_t*)0x7fff001fedbd = t388;
    *(uint8_t*)0x7fff001fedbc = t389;
    *(uint8_t*)0x7fff001fedbb = t390;
    *(uint8_t*)0x7fff001fedba = t391;
    *(uint8_t*)0x7fff001fedb9 = t392;
    *(uint64_t*)0x7fff001fedb8 = v3879;

    // 0x140592ba0: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t393;
    *(uint8_t*)0x7fff001fed6e = t394;
    *(uint8_t*)0x7fff001fed6d = t395;
    *(uint8_t*)0x7fff001fed6c = t396;
    *(uint8_t*)0x7fff001fed6b = t397;
    *(uint8_t*)0x7fff001fed6a = t398;
    *(uint8_t*)0x7fff001fed69 = t399;
    *(uint64_t*)0x7fff001fed68 = v3539;

    // 0x140592bd3: cmp r9, rax
    *(bytes<0>*)<sym> = t400;

    // 0x140592bdd: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x82;
    *(uint8_t*)0x7fff001fedb6 = 0x1b;
    *(uint8_t*)0x7fff001fedb5 = 0xfb;
    *(uint8_t*)0x7fff001fedb4 = 0x20;
    *(uint8_t*)0x7fff001fedb3 = 0x39;
    *(uint8_t*)0x7fff001fedb2 = 0xe2;
    *(uint8_t*)0x7fff001fedb1 = 0x72;
    *(uint64_t*)0x7fff001fedb0 = v4185;

    // 0x140592be9: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t401;
    *(uint8_t*)0x7fff001fed7e = t402;
    *(uint8_t*)0x7fff001fed7d = t403;
    *(uint8_t*)0x7fff001fed7c = t404;
    *(uint8_t*)0x7fff001fed7b = t405;
    *(uint8_t*)0x7fff001fed7a = t406;
    *(uint8_t*)0x7fff001fed79 = t407;
    *(uint64_t*)0x7fff001fed78 = v4200;

    // 0x140592bf4: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v4213;

    // 0x140592c06: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t408;
    *(uint8_t*)0x7fff001fed76 = t409;
    *(uint8_t*)0x7fff001fed75 = t410;
    *(uint8_t*)0x7fff001fed74 = t411;
    *(uint8_t*)0x7fff001fed73 = t412;
    *(uint8_t*)0x7fff001fed72 = t413;
    *(uint8_t*)0x7fff001fed71 = t414;
    *(uint64_t*)0x7fff001fed70 = v4228;

    // 0x140592c14: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t415;
    *(uint8_t*)0x7fff001fed5e = t416;
    *(uint8_t*)0x7fff001fed5d = t417;
    *(uint8_t*)0x7fff001fed5c = t418;
    *(uint8_t*)0x7fff001fed5b = t419;
    *(uint8_t*)0x7fff001fed5a = t420;
    *(uint8_t*)0x7fff001fed59 = t421;
    *(uint64_t*)0x7fff001fed58 = v4241;

    // 0x140592c1f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4254;

    // 0x140592c2b: and eax, edx
    *(bytes<0>*)<sym> = t422;

    // 0x140592c30: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t423;
    *(uint8_t*)0x7fff001fedce = t424;
    *(uint8_t*)0x7fff001fedcd = t425;
    *(uint8_t*)0x7fff001fedcc = t426;
    *(uint8_t*)0x7fff001fedcb = t427;
    *(uint8_t*)0x7fff001fedca = t428;
    *(uint8_t*)0x7fff001fedc9 = t429;
    *(uint64_t*)0x7fff001fedc8 = v4272;

    // 0x140592c63: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t430;
    *(uint8_t*)0x7fff001fed66 = t431;
    *(uint8_t*)0x7fff001fed65 = t432;
    *(uint8_t*)0x7fff001fed64 = t433;
    *(uint8_t*)0x7fff001fed63 = t434;
    *(uint8_t*)0x7fff001fed62 = t435;
    *(uint8_t*)0x7fff001fed61 = t436;
    *(uint64_t*)0x7fff001fed60 = v4343;

    // 0x140592ceb: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4508;

    // 0x140592d00: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t437;
    *(uint8_t*)0x7fff001fee26 = t438;
    *(uint8_t*)0x7fff001fee25 = t439;
    *(uint8_t*)0x7fff001fee24 = t440;
    *(uint8_t*)0x7fff001fee23 = t441;
    *(uint8_t*)0x7fff001fee22 = t442;
    *(uint8_t*)0x7fff001fee21 = t443;
    *(uint64_t*)0x7fff001fee20 = v4531;

    // 0x140592d17: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t444;
    *(uint8_t*)0x7fff001fed96 = t445;
    *(uint8_t*)0x7fff001fed95 = t446;
    *(uint8_t*)0x7fff001fed94 = t447;
    *(uint8_t*)0x7fff001fed93 = t448;
    *(uint8_t*)0x7fff001fed92 = t449;
    *(uint8_t*)0x7fff001fed91 = t450;
    *(uint64_t*)0x7fff001fed90 = v4562;

    // 0x140592d4b: and r8d, edx
    *(bytes<0>*)<sym> = t451;

    // 0x140592d63: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t452;
    *(uint8_t*)0x7fff001feda6 = t453;
    *(uint8_t*)0x7fff001feda5 = t454;
    *(uint8_t*)0x7fff001feda4 = t455;
    *(uint8_t*)0x7fff001feda3 = t456;
    *(uint8_t*)0x7fff001feda2 = t457;
    *(uint8_t*)0x7fff001feda1 = t458;
    *(uint64_t*)0x7fff001feda0 = v4657;

    // 0x140592d7b: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t459;
    *(uint8_t*)0x7fff001fed9e = t460;
    *(uint8_t*)0x7fff001fed9d = t461;
    *(uint8_t*)0x7fff001fed9c = t462;
    *(uint8_t*)0x7fff001fed9b = t463;
    *(uint8_t*)0x7fff001fed9a = t464;
    *(uint8_t*)0x7fff001fed99 = t465;
    *(uint64_t*)0x7fff001fed98 = v4387;

    // 0x140592da6: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4732;

    // 0x140592db5: mov qword ptr [r15 + rcx], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4747;

    // 0x140592dd0: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t466;
    *(uint8_t*)0x7fff001fee06 = t467;
    *(uint8_t*)0x7fff001fee05 = t468;
    *(uint8_t*)0x7fff001fee04 = t469;
    *(uint8_t*)0x7fff001fee03 = t470;
    *(uint8_t*)0x7fff001fee02 = t471;
    *(uint8_t*)0x7fff001fee01 = t472;
    *(uint64_t*)0x7fff001fee00 = v4780;

    // 0x140592ddc: and eax, edi
    *(bytes<0>*)<sym> = t473;

    // 0x140592dde: and eax, r8d
    *(bytes<0>*)<sym> = t474;

    // 0x140592de4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t475;
    *(uint8_t*)0x7fff001fee1e = t476;
    *(uint8_t*)0x7fff001fee1d = t477;
    *(uint8_t*)0x7fff001fee1c = t478;
    *(uint8_t*)0x7fff001fee1b = t479;
    *(uint8_t*)0x7fff001fee1a = t480;
    *(uint8_t*)0x7fff001fee19 = t481;
    *(uint64_t*)0x7fff001fee18 = v4811;

    // 0x140592e5b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4959;

    // 0x140592fd2: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t482;
    *(uint8_t*)0x7fff001fedfe = t483;
    *(uint8_t*)0x7fff001fedfd = t484;
    *(uint8_t*)0x7fff001fedfc = t485;
    *(uint8_t*)0x7fff001fedfb = t486;
    *(uint8_t*)0x7fff001fedfa = t487;
    *(uint8_t*)0x7fff001fedf9 = t488;
    *(uint64_t*)0x7fff001fedf8 = v5411;

    // 0x140593013: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5353;

    // 0x14059301e: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t489;
    *(uint8_t*)0x7fff001fee26 = t490;
    *(uint8_t*)0x7fff001fee25 = t491;
    *(uint8_t*)0x7fff001fee24 = t492;
    *(uint8_t*)0x7fff001fee23 = t493;
    *(uint8_t*)0x7fff001fee22 = t494;
    *(uint8_t*)0x7fff001fee21 = t495;
    *(uint64_t*)0x7fff001fee20 = v5540;

    // 0x1405930e2: mov qword ptr [rbx], r14
    *(uint8_t*)0x7fff001fee47 = t489;
    *(uint8_t*)0x7fff001fee46 = t490;
    *(uint8_t*)0x7fff001fee45 = t491;
    *(uint8_t*)0x7fff001fee44 = t492;
    *(uint8_t*)0x7fff001fee43 = t493;
    *(uint8_t*)0x7fff001fee42 = t494;
    *(uint8_t*)0x7fff001fee41 = t495;
    *(uint64_t*)0x7fff001fee40 = v5540;

    // 0x1405930e5: mov qword ptr [rbx + 8], r13
    *(uint8_t*)0x7fff001fee4f = t496;
    *(uint8_t*)0x7fff001fee4e = t497;
    *(uint8_t*)0x7fff001fee4d = t498;
    *(uint8_t*)0x7fff001fee4c = t499;
    *(uint8_t*)0x7fff001fee4b = t500;
    *(uint8_t*)0x7fff001fee4a = t501;
    *(uint8_t*)0x7fff001fee49 = t502;
    *(uint64_t*)0x7fff001fee48 = v5699;

    // 0x1405930f1: movzx edx, al
    *(bytes<0>*)<sym> = t503;
    *(bytes<0>*)<sym> = t504;

    // 0x14059312d: cmp rdi, rdx
    *(bytes<0>*)<sym> = t505;

    // 0x140593130: adc ecx, 0
    *(bytes<0>*)<sym> = t506;

    // 0x140593133: mov qword ptr [r14 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v5831;

    // 0x140593195: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5688;

    // 0x1405931a3: mov qword ptr [r11 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t507;
    *(uint8_t*)0x7fff001fee96 = t508;
    *(uint8_t*)0x7fff001fee95 = t509;
    *(uint8_t*)0x7fff001fee94 = t510;
    *(uint8_t*)0x7fff001fee93 = t511;
    *(uint8_t*)0x7fff001fee92 = t512;
    *(uint8_t*)0x7fff001fee91 = t513;
    *(uint64_t*)0x7fff001fee90 = v6006;

    // 0x1405931d1: cmp r14, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405931e4: cmp r14, rdx
    *(bytes<0>*)<sym> = v6051;

    // 0x140593205: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v6146;

    // 0x1405932aa: cmp r9, rdi
    *(bytes<0>*)<sym> = t514;

    // 0x1405932ad: adc esi, 0
    *(bytes<0>*)<sym> = t515;

    // 0x1405932b0: mov qword ptr [r11 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t516;
    *(uint8_t*)0x7fff001fef36 = t517;
    *(uint8_t*)0x7fff001fef35 = t518;
    *(uint8_t*)0x7fff001fef34 = t519;
    *(uint8_t*)0x7fff001fef33 = t520;
    *(uint8_t*)0x7fff001fef32 = t521;
    *(uint8_t*)0x7fff001fef31 = t522;
    *(uint64_t*)0x7fff001fef30 = v6290;

    // 0x14059331e: mov qword ptr [r11 + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t523;
    *(uint8_t*)0x7fff001fef9e = t524;
    *(uint8_t*)0x7fff001fef9d = t525;
    *(uint8_t*)0x7fff001fef9c = t526;
    *(uint8_t*)0x7fff001fef9b = t527;
    *(uint8_t*)0x7fff001fef9a = t528;
    *(uint8_t*)0x7fff001fef99 = t529;
    *(uint64_t*)0x7fff001fef98 = v6441;

    // 0x14059333a: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6476;

    // 0x1405933b7: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t530;
    *(uint8_t*)0x7fff001fefde = t531;
    *(uint8_t*)0x7fff001fefdd = t532;
    *(uint8_t*)0x7fff001fefdc = t533;
    *(uint8_t*)0x7fff001fefdb = t534;
    *(uint8_t*)0x7fff001fefda = t535;
    *(uint8_t*)0x7fff001fefd9 = t536;
    *(uint64_t*)0x7fff001fefd8 = v6606;

    // 0x1405933eb: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6659;

    // 0x140409692: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x96;
    *(uint64_t*)0x7fff001fee38 = 0x140409697;

    // 0x14040969f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x96;
    *(uint64_t*)0x7fff001feff8 = 0x1404096a3;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t537;
    *(uint8_t*)0x7fff001feff6 = t538;
    *(uint8_t*)0x7fff001feff5 = t539;
    *(uint8_t*)0x7fff001feff4 = t540;
    *(uint8_t*)0x7fff001feff3 = t541;
    *(uint8_t*)0x7fff001feff2 = t542;
    *(uint8_t*)0x7fff001feff1 = t543;
    *(uint64_t*)0x7fff001feff0 = v6884;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t544;
    *(uint8_t*)0x7fff001fefee = t545;
    *(uint8_t*)0x7fff001fefed = t546;
    *(uint8_t*)0x7fff001fefec = t547;
    *(uint8_t*)0x7fff001fefeb = t548;
    *(uint8_t*)0x7fff001fefea = t549;
    *(uint8_t*)0x7fff001fefe9 = t550;
    *(uint64_t*)0x7fff001fefe8 = v6892;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t551;
    *(uint8_t*)0x7fff001fefe6 = t552;
    *(uint8_t*)0x7fff001fefe5 = t553;
    *(uint8_t*)0x7fff001fefe4 = t554;
    *(uint8_t*)0x7fff001fefe3 = t555;
    *(uint8_t*)0x7fff001fefe2 = t556;
    *(uint8_t*)0x7fff001fefe1 = t557;
    *(uint64_t*)0x7fff001fefe0 = v6924;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t558;
    *(uint8_t*)0x7fff001fefde = t559;
    *(uint8_t*)0x7fff001fefdd = t560;
    *(uint8_t*)0x7fff001fefdc = t561;
    *(uint8_t*)0x7fff001fefdb = t562;
    *(uint8_t*)0x7fff001fefda = t563;
    *(uint8_t*)0x7fff001fefd9 = t564;
    *(uint64_t*)0x7fff001fefd8 = v6922;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x108bda169a4bade0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x108bda169a4bade2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x108bda169a4bade4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x108bda169a4bade6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x108bda169a4bade8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x108bda169a4badea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x108bda169a4badec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x108bda169a4badee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x108bda169a4badf0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x108bda169a4badf2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x108bda169a4badf4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x108bda169a4badf6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x108bda169a4badf8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x108bda169a4badfa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x108bda169a4badfc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x108bda169a4badfe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x108bda169a4bae00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x108bda169a4bae02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x108bda169a4bae04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x108bda169a4bae06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x108bda169a4bae08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x108bda169a4bae0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x108bda169a4bae0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x108bda169a4bae0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x108bda169a4bae10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x108bda169a4bae12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x108bda169a4bae14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x108bda169a4bae16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x108bda169a4bae18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x108bda169a4bae1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x108bda169a4bae1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x108bda169a4bae1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x108bda169a4bae20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x108bda169a4bae22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x108bda169a4bae24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x108bda169a4bae26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x108bda169a4bae28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x108bda169a4bae2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x108bda169a4bae2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x108bda169a4bae2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x108bda169a4bae30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x108bda169a4bae32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x108bda169a4bae34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;
```
