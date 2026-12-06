# Devirtualized pseudocode — chain driver_14039f13b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039f13b` |
| seed | `0x1958d6f551bbf832` |
| insns_emulated | `3182` |
| expected_insns | `754` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x127c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 724 |
| raw mem_writes | 5691 |
| stmts after lifting | 1767 |
| constant-only writes before fold | 929 |
| constant-only writes after fold  | 929 |
| byte-stores coalesced | 88 |
| stmts killed by DCE | 423 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x14032bfa8
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x127e
```

## CSE common sub-expressions

```
    t1 = (v3057 >> 0x22)
    t2 = (v3042 & v3044)
    t3 = zext<?>(v3174)
    t4 = (v3187 >> 0x1d)
    t5 = zext<?>(v3223)
    t6 = zext<?>(v3231)
    t7 = (v3239 >> 0x1e)
    t8 = zext<?>(v3266)
    t9 = concat(0x0, (((~(v3284) & ~(v3288)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3309)
   t11 = zext<?>(v3320)
   t12 = zext<?>(v3346)
   t13 = (v3336 << 0x1e)
   t14 = (v3354 | v3232)
   t15 = (v3155 >> 0x3c)
   t16 = concat(0x3fffff, (((~(v3414) & ~(v3418)) == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v3422)
   t18 = concat(0x0, ((v3436 == 1) ? 0x1 : 0x0))
   t19 = concat(0x0, ((((~(v3284) & ~(v3288)) == 1) ? 0x1 : 0x0) & ((v3436 == 1) ? 0x1 : 0x0)))
   t20 = concat(0x0, (((((~(v3284) & ~(v3288)) == 1) ? 0x1 : 0x0) & ((v3436 == 1) ? 0x1 : 0x0)) | (((~(v3414) & ~(v3418)) == 1) ? 0x1 : 0x0)))
   t21 = concat(extract<63:8>(v3347), 0x0)
   t22 = concat(extract<63:8>(v3511), (extract<7:0>(v3511) + (((((~(v3284) & ~(v3288)) == 1) ? 0x1 : 0x0) & ((v3436 == 1) ? 0x1 : 0x0)) | (((~(v3414) & ~(v3418)) == 1) ? 0x1 : 0x0))))
   t23 = (v3535 & v3361)
   t24 = zext<?>(v3560)
   t25 = (v3561 << 0x3c)
   t26 = (v3537 | v3563)
   t27 = (v3599 - v3570)
   t28 = (v3615 + v3607)
   t29 = (v4170 ^ v4168)
   t30 = (v4172 * v4168)
   t31 = (v4183 >> 0x3c)
   t32 = (v4192 >> 0x20)
   t33 = (v4194 >> (zext<64>(extract<7:0>(v4185)) & 0x3f))
   t34 = (v4210 ^ v4208)
   t35 = (v4212 * v4208)
   t36 = (v4223 >> 0x3c)
   t37 = (v4232 >> 0x20)
   t38 = (v4234 >> (zext<64>(extract<7:0>(v4225)) & 0x3f))
   t39 = (v4201 ^ v4179)
   t40 = (v4248 * v4168)
   t41 = (v4241 ^ v4219)
   t42 = (v4259 * v4208)
   t43 = (v4266 ^ v4255)
   t44 = (v4277 ^ v4270)
   t45 = (v4288 ^ v4286)
   t46 = (v4290 * v4286)
   t47 = (v4301 >> 0x3c)
   t48 = (v4310 >> 0x20)
   t49 = (v4312 >> (zext<64>(extract<7:0>(v4303)) & 0x3f))
   t50 = (v4319 ^ v4297)
   t51 = (v4326 * v4286)
   t52 = (v4333 ^ v4255)
   t53 = (v4344 ^ v4337)
   t54 = (v4346 | v4279)
   t55 = concat(extract<63:8>(v4279), ((v4392 == 1) ? 0x1 : 0x0))
   t56 = (v4409 ^ v4407)
   t57 = (v4411 * v4407)
   t58 = (v4422 >> 0x3c)
   t59 = (v4431 >> 0x20)
   t60 = (v4433 >> (zext<64>(extract<7:0>(v4424)) & 0x3f))
   t61 = (v4440 ^ v4418)
   t62 = (v4447 * v4407)
   t63 = concat(0x0, (0x1 & ((v4392 == 1) ? 0x1 : 0x0)))
   t64 = (v4454 ^ v4255)
   t65 = (v4472 ^ v4465)
   t66 = concat(0x0, ((v4479 == 1) ? 0x1 : 0x0))
   t67 = zext<?>(v4497)
   t68 = zext<?>(v4500)
   t69 = (v3678 ^ v4521)
   t70 = (v4523 * v4521)
   t71 = (v4534 >> 0x3c)
   t72 = (v4543 >> 0x20)
   t73 = (v4545 >> (zext<64>(extract<7:0>(v4536)) & 0x3f))
   t74 = (v4552 ^ v4530)
   t75 = (v4559 * v4521)
   t76 = (v4566 ^ v4255)
   t77 = (v4570 - v4577)
   t78 = (v4593 + v4585)
   t79 = (v4595 * v4508)
   t80 = (v4609 ^ v4607)
   t81 = (v4611 * v4607)
   t82 = (v4622 >> 0x3c)
   t83 = (v4631 >> 0x20)
   t84 = (v4633 >> (zext<64>(extract<7:0>(v4624)) & 0x3f))
   t85 = (v4603 + v4577)
   t86 = (v4640 ^ v4618)
   t87 = (v4655 * v4607)
   t88 = (v4668 ^ v4666)
   t89 = (v4670 * v4666)
   t90 = (v4681 >> 0x3c)
   t91 = (v4690 >> 0x20)
   t92 = (v4692 >> (zext<64>(extract<7:0>(v4683)) & 0x3f))
   t93 = (v4699 ^ v4677)
   t94 = (v4706 * v4666)
   t95 = (v4662 ^ v4713)
   t96 = (v4724 ^ v4717)
   t97 = (v4735 ^ v4733)
   t98 = (v4737 * v4733)
   t99 = (v4748 >> 0x3c)
  t100 = (v4757 >> 0x20)
  t101 = (v4759 >> (zext<64>(extract<7:0>(v4750)) & 0x3f))
  t102 = (v4766 ^ v4744)
  t103 = (v4773 * v4733)
  t104 = (v4780 ^ v4713)
  t105 = (v4791 ^ v4784)
  t106 = (v4824 - v4647)
  t107 = (v4793 | v4726)
  t108 = concat(extract<63:8>(v4726), ((v4856 == 1) ? 0x1 : 0x0))
  t109 = concat(extract<63:8>(v4726), (((v4856 == 1) ? 0x1 : 0x0) & 0x1))
  t110 = (v4882 ^ v4867)
  t111 = (v4884 * v4867)
  t112 = (v4895 >> 0x3c)
  t113 = (v4904 >> 0x20)
  t114 = (v4906 >> (zext<64>(extract<7:0>(v4897)) & 0x3f))
  t115 = (v4913 ^ v4891)
  t116 = (v4920 * v4867)
  t117 = (v4927 ^ v4713)
  t118 = concat(0x0, ((v4953 == 1) ? 0x1 : 0x0))
  t119 = (v4959 ^ v4957)
  t120 = (v4961 * v4957)
  t121 = (v4972 >> 0x3c)
  t122 = (v4981 >> 0x20)
  t123 = (v4983 >> (zext<64>(extract<7:0>(v4974)) & 0x3f))
  t124 = zext<?>(v4998)
  t125 = zext<?>(v5001)
  t126 = (v4990 ^ v4968)
  t127 = (v5009 * v4957)
  t128 = (v5016 ^ v4713)
  t129 = (v5020 - v4647)
  t130 = (v5027 - v4847)
  t131 = (v5043 + v5035)
  t132 = (v5045 * v5002)
  t133 = (v4847 + v5312)
  t134 = (v5316 + v4647)
  t135 = (v5337 - v5318)
  t136 = (v5318 + v3637)
  t137 = (v5459 - v4647)
  t138 = (v5461 - v4847)
  t139 = (v5469 - v5312)
  t140 = (v5485 + v5493)
  t141 = (v5532 - v5524)
  t142 = (v5534 + v5542)
  t143 = (v5576 * v5544)
  t144 = (v5587 * v3693)
  t145 = (v5589 - v5524)
  t146 = (v5593 - v5583)
  t147 = (v5601 + v5542)
  t148 = (v5544 - v5583)
  t149 = (v5583 + v5524)
  t150 = (v5655 + v5647)
  t151 = -(v5700)
  t152 = (v5702 * v5691)
  t153 = (v5710 + v5700)
  t154 = (v5742 - v5744)
  t155 = (v5763 | v4387)
  t156 = concat(extract<63:8>(v5765), ((v5770 == 0) ? 0x1 : 0x0))
  t157 = concat(extract<63:8>(v5765), (((v5770 == 0) ? 0x1 : 0x0) & 0xfe))
  t158 = zext<?>(v5807)
  t159 = (v5799 | v5808)
  t160 = (v5810 | v5574)
  t161 = (v5830 * v5746)
  t162 = (v5837 + v5744)
  t163 = (v5849 | v4355)
  t164 = (v5871 * v5873)
  t165 = (v5879 | v5817)
  t166 = (v5886 | v5851)
  t167 = (v5900 * v5873)
  t168 = (v5908 * v5906)
  t169 = (v5910 + v5875)
  t170 = (v5902 * v5869)
  t171 = (v5926 * v5873)
  t172 = (v5873 * v5906)
  t173 = (v5928 + v5922)
  t174 = (v5932 + v5922)
  t175 = (v5986 * v5988)
  t176 = (v5893 * v5988)
  t177 = (v6000 * v5998)
  t178 = (v6002 + v5990)
  t179 = (v5994 * v5984)
  t180 = (v6018 * v5988)
  t181 = (v5988 * v5998)
  t182 = (v6020 + v6014)
  t183 = (v6024 + v6014)
  t184 = (v6089 - v6087)
  t185 = (v6106 + v6087)
  t186 = (v6342 * v5851)
  t187 = -(v6350)
  t188 = (v6362 + v6354)
  t189 = (v6354 - v6372)
  t190 = (v6384 + v6376)
  t191 = (v6386 * v5574)
  t192 = (v6376 - v6394)
  t193 = (v6406 + v6398)
  t194 = (v6432 + v6350)
  t195 = (v6440 + v6372)
  t196 = (v6448 + v6394)
  t197 = (v6480 + v6472)
  t198 = (v6482 + v5507)
  t199 = extract<63:56>(v2048)
  t200 = extract<55:48>(v2048)
  t201 = extract<47:40>(v2048)
  t202 = extract<39:32>(v2048)
  t203 = extract<31:24>(v2048)
  t204 = extract<23:16>(v2048)
  t205 = extract<15:8>(v2048)
  t206 = extract<63:56>(v2050)
  t207 = extract<55:48>(v2050)
  t208 = extract<47:40>(v2050)
  t209 = extract<39:32>(v2050)
  t210 = extract<31:24>(v2050)
  t211 = extract<23:16>(v2050)
  t212 = extract<15:8>(v2050)
  t213 = extract<63:56>(v2054)
  t214 = extract<55:48>(v2054)
  t215 = extract<47:40>(v2054)
  t216 = extract<39:32>(v2054)
  t217 = extract<31:24>(v2054)
  t218 = extract<23:16>(v2054)
  t219 = extract<15:8>(v2054)
  t220 = extract<63:56>(v2058)
  t221 = extract<55:48>(v2058)
  t222 = extract<47:40>(v2058)
  t223 = extract<39:32>(v2058)
  t224 = extract<31:24>(v2058)
  t225 = extract<23:16>(v2058)
  t226 = extract<15:8>(v2058)
  t227 = extract<63:56>(v2056)
  t228 = extract<55:48>(v2056)
  t229 = extract<47:40>(v2056)
  t230 = extract<39:32>(v2056)
  t231 = extract<31:24>(v2056)
  t232 = extract<23:16>(v2056)
  t233 = extract<15:8>(v2056)
  t234 = extract<63:56>(v2051)
  t235 = extract<55:48>(v2051)
  t236 = extract<47:40>(v2051)
  t237 = extract<39:32>(v2051)
  t238 = extract<31:24>(v2051)
  t239 = extract<23:16>(v2051)
  t240 = extract<15:8>(v2051)
  t241 = extract<63:56>(v2053)
  t242 = extract<55:48>(v2053)
  t243 = extract<47:40>(v2053)
  t244 = extract<39:32>(v2053)
  t245 = extract<31:24>(v2053)
  t246 = extract<23:16>(v2053)
  t247 = extract<15:8>(v2053)
  t248 = extract<63:56>(v2055)
  t249 = extract<55:48>(v2055)
  t250 = extract<47:40>(v2055)
  t251 = extract<39:32>(v2055)
  t252 = extract<31:24>(v2055)
  t253 = extract<23:16>(v2055)
  t254 = extract<15:8>(v2055)
  t255 = extract<63:56>(v2057)
  t256 = extract<55:48>(v2057)
  t257 = extract<47:40>(v2057)
  t258 = extract<39:32>(v2057)
  t259 = extract<31:24>(v2057)
  t260 = extract<23:16>(v2057)
  t261 = extract<15:8>(v2057)
  t262 = extract<63:56>(v2403)
  t263 = extract<55:48>(v2403)
  t264 = extract<47:40>(v2403)
  t265 = extract<39:32>(v2403)
  t266 = extract<31:24>(v2403)
  t267 = extract<23:16>(v2403)
  t268 = extract<15:8>(v2403)
  t269 = extract<63:56>(v2059)
  t270 = extract<55:48>(v2059)
  t271 = extract<47:40>(v2059)
  t272 = extract<39:32>(v2059)
  t273 = extract<31:24>(v2059)
  t274 = extract<23:16>(v2059)
  t275 = extract<15:8>(v2059)
  t276 = extract<63:56>(v2049)
  t277 = extract<55:48>(v2049)
  t278 = extract<47:40>(v2049)
  t279 = extract<39:32>(v2049)
  t280 = extract<31:24>(v2049)
  t281 = extract<23:16>(v2049)
  t282 = extract<15:8>(v2049)
  t283 = extract<63:56>(v2868)
  t284 = extract<55:48>(v2868)
  t285 = extract<47:40>(v2868)
  t286 = extract<39:32>(v2868)
  t287 = extract<31:24>(v2868)
  t288 = extract<23:16>(v2868)
  t289 = extract<15:8>(v2868)
  t290 = extract<31:0>(v3155)
  t291 = (v3174 & 0x3fffffff)
  t292 = extract<31:0>(v3241)
  t293 = -(v3223)
  t294 = (v3266 + extract<31:0>(v3290))
  t295 = (v3309 & 0x3fffffff)
  t296 = -(v3320)
  t297 = (extract<31:0>(v3241) + extract<31:0>(v3290))
  t298 = (v3422 & 0x3fffffff)
  t299 = (extract<7:0>(v3511) + (((((~(v3284) & ~(v3288)) == 1) ? 0x1 : 0x0) & ((v3436 == 1) ? 0x1 : 0x0)) | (((~(v3414) & ~(v3418)) == 1) ? 0x1 : 0x0)))
  t300 = zext<?>(v3559)
  t301 = extract<63:56>(v3570)
  t302 = extract<55:48>(v3570)
  t303 = extract<47:40>(v3570)
  t304 = extract<39:32>(v3570)
  t305 = extract<31:24>(v3570)
  t306 = extract<23:16>(v3570)
  t307 = extract<15:8>(v3570)
  t308 = extract<63:56>(v3650)
  t309 = extract<55:48>(v3650)
  t310 = extract<47:40>(v3650)
  t311 = extract<39:32>(v3650)
  t312 = extract<31:24>(v3650)
  t313 = extract<23:16>(v3650)
  t314 = extract<15:8>(v3650)
  t315 = extract<63:56>(v3665)
  t316 = extract<55:48>(v3665)
  t317 = extract<47:40>(v3665)
  t318 = extract<39:32>(v3665)
  t319 = extract<31:24>(v3665)
  t320 = extract<23:16>(v3665)
  t321 = extract<15:8>(v3665)
  t322 = extract<63:56>(v3680)
  t323 = extract<55:48>(v3680)
  t324 = extract<47:40>(v3680)
  t325 = extract<39:32>(v3680)
  t326 = extract<31:24>(v3680)
  t327 = extract<23:16>(v3680)
  t328 = extract<15:8>(v3680)
  t329 = extract<63:56>(v3695)
  t330 = extract<55:48>(v3695)
  t331 = extract<47:40>(v3695)
  t332 = extract<39:32>(v3695)
  t333 = extract<31:24>(v3695)
  t334 = extract<23:16>(v3695)
  t335 = extract<15:8>(v3695)
  t336 = extract<63:56>(v3629)
  t337 = extract<55:48>(v3629)
  t338 = extract<47:40>(v3629)
  t339 = extract<39:32>(v3629)
  t340 = extract<31:24>(v3629)
  t341 = extract<23:16>(v3629)
  t342 = extract<15:8>(v3629)
  t343 = extract<63:56>(v4387)
  t344 = extract<55:48>(v4387)
  t345 = extract<47:40>(v4387)
  t346 = extract<39:32>(v4387)
  t347 = extract<31:24>(v4387)
  t348 = extract<23:16>(v4387)
  t349 = extract<15:8>(v4387)
  t350 = extract<63:56>(v4474)
  t351 = extract<55:48>(v4474)
  t352 = extract<47:40>(v4474)
  t353 = extract<39:32>(v4474)
  t354 = extract<31:24>(v4474)
  t355 = extract<23:16>(v4474)
  t356 = extract<15:8>(v4474)
  t357 = (0x1 & ((v4392 == 1) ? 0x1 : 0x0))
  t358 = zext<?>(v4496)
  t359 = (extract<31:0>(v4494) & v4497)
  t360 = extract<63:56>(v4501)
  t361 = extract<55:48>(v4501)
  t362 = extract<47:40>(v4501)
  t363 = extract<39:32>(v4501)
  t364 = extract<31:24>(v4500)
  t365 = extract<23:16>(v4500)
  t366 = extract<15:8>(v4500)
  t367 = extract<63:56>(v3693)
  t368 = extract<55:48>(v3693)
  t369 = extract<47:40>(v3693)
  t370 = extract<39:32>(v3693)
  t371 = extract<31:24>(v3693)
  t372 = extract<23:16>(v3693)
  t373 = extract<15:8>(v3693)
  t374 = (v4931 - v4938)
  t375 = (((v4856 == 1) ? 0x1 : 0x0) & 0x1)
  t376 = zext<?>(v4997)
  t377 = (extract<31:0>(v4955) & v4998)
  t378 = extract<63:56>(v5714)
  t379 = extract<55:48>(v5714)
  t380 = extract<47:40>(v5714)
  t381 = extract<39:32>(v5714)
  t382 = extract<31:24>(v5714)
  t383 = extract<23:16>(v5714)
  t384 = extract<15:8>(v5714)
  t385 = (((v5770 == 0) ? 0x1 : 0x0) & 0xfe)
  t386 = zext<?>(v5806)
  t387 = extract<63:56>(v5574)
  t388 = extract<55:48>(v5574)
  t389 = extract<47:40>(v5574)
  t390 = extract<39:32>(v5574)
  t391 = extract<31:24>(v5001)
  t392 = extract<23:16>(v5001)
  t393 = extract<15:8>(v5001)
  t394 = extract<63:56>(v5851)
  t395 = extract<55:48>(v5851)
  t396 = extract<47:40>(v5851)
  t397 = extract<39:32>(v5851)
  t398 = extract<31:24>(v5851)
  t399 = extract<23:16>(v5851)
  t400 = extract<15:8>(v5851)
  t401 = extract<63:56>(v5507)
  t402 = extract<55:48>(v5507)
  t403 = extract<47:40>(v5507)
  t404 = extract<39:32>(v5507)
  t405 = extract<31:24>(v5507)
  t406 = extract<23:16>(v5507)
  t407 = extract<15:8>(v5507)
  t408 = extract<63:56>(v5669)
  t409 = extract<55:48>(v5669)
  t410 = extract<47:40>(v5669)
  t411 = extract<39:32>(v5669)
  t412 = extract<31:24>(v5669)
  t413 = extract<23:16>(v5669)
  t414 = extract<15:8>(v5669)
  t415 = extract<63:56>(v6160)
  t416 = extract<55:48>(v6160)
  t417 = extract<47:40>(v6160)
  t418 = extract<39:32>(v6160)
  t419 = extract<31:24>(v6160)
  t420 = extract<23:16>(v6160)
  t421 = extract<15:8>(v6160)
  t422 = extract<63:56>(v5841)
  t423 = extract<55:48>(v5841)
  t424 = extract<47:40>(v5841)
  t425 = extract<39:32>(v5841)
  t426 = extract<31:24>(v5841)
  t427 = extract<23:16>(v5841)
  t428 = extract<15:8>(v5841)
  t429 = extract<63:56>(v5976)
  t430 = extract<55:48>(v5976)
  t431 = extract<47:40>(v5976)
  t432 = extract<39:32>(v5976)
  t433 = extract<31:24>(v5976)
  t434 = extract<23:16>(v5976)
  t435 = extract<15:8>(v5976)
  t436 = extract<63:56>(v6076)
  t437 = extract<55:48>(v6076)
  t438 = extract<47:40>(v6076)
  t439 = extract<39:32>(v6076)
  t440 = extract<31:24>(v6076)
  t441 = extract<23:16>(v6076)
  t442 = extract<15:8>(v6076)
  t443 = extract<63:56>(v6118)
  t444 = extract<55:48>(v6118)
  t445 = extract<47:40>(v6118)
  t446 = extract<39:32>(v6118)
  t447 = extract<31:24>(v6118)
  t448 = extract<23:16>(v6118)
  t449 = extract<15:8>(v6118)
  t450 = extract<7:0>(v6556)
  t451 = (0x2 * extract<7:0>(v6556))
  t452 = (0x3 * extract<7:0>(v6556))
  t453 = (0x4 * extract<7:0>(v6556))
  t454 = (0x5 * extract<7:0>(v6556))
  t455 = (0x6 * extract<7:0>(v6556))
  t456 = (0x7 * extract<7:0>(v6556))
  t457 = (0x8 * extract<7:0>(v6556))
  t458 = (0x9 * extract<7:0>(v6556))
  t459 = (0xa * extract<7:0>(v6556))
  t460 = (0xb * extract<7:0>(v6556))
  t461 = (0xc * extract<7:0>(v6556))
  t462 = (0xd * extract<7:0>(v6556))
  t463 = (0xe * extract<7:0>(v6556))
  t464 = (0xf * extract<7:0>(v6556))
  t465 = (0x10 * extract<7:0>(v6556))
  t466 = (0x11 * extract<7:0>(v6556))
  t467 = (0x12 * extract<7:0>(v6556))
  t468 = (0x13 * extract<7:0>(v6556))
  t469 = (0x14 * extract<7:0>(v6556))
  t470 = (0x15 * extract<7:0>(v6556))
  t471 = (0x16 * extract<7:0>(v6556))
  t472 = (0x17 * extract<7:0>(v6556))
  t473 = (0x18 * extract<7:0>(v6556))
  t474 = (0x19 * extract<7:0>(v6556))
  t475 = (0x1a * extract<7:0>(v6556))
  t476 = (0x1b * extract<7:0>(v6556))
  t477 = (0x1c * extract<7:0>(v6556))
  t478 = (0x1d * extract<7:0>(v6556))
  t479 = (0x1e * extract<7:0>(v6556))
  t480 = (0x1f * extract<7:0>(v6556))
  t481 = (0x20 * extract<7:0>(v6556))
  t482 = (0x21 * extract<7:0>(v6556))
  t483 = (0x22 * extract<7:0>(v6556))
  t484 = (0x23 * extract<7:0>(v6556))
  t485 = (0x24 * extract<7:0>(v6556))
  t486 = (0x25 * extract<7:0>(v6556))
  t487 = (0x26 * extract<7:0>(v6556))
  t488 = (0x27 * extract<7:0>(v6556))
  t489 = (0x28 * extract<7:0>(v6556))
  t490 = (0x29 * extract<7:0>(v6556))
  t491 = (0x2a * extract<7:0>(v6556))
  t492 = (0x2b * extract<7:0>(v6556))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14132fa5e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142be2390: mov rbp, rsp
    rbp = v2783;

    // 0x142be239a: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142be23a2: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x142be23aa: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x142be23d9: mov rsi, rdx
    rsi = v2853;

    // 0x142be23e0: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x142be240f: imul rdx, rsi
    rdx = v2899;

    // 0x142be245e: mov r9, r12
    r9 = v2673;

    // 0x142be2480: mov rdx, rdi
    rdx = v2868;

    // 0x142be248a: mov rcx, rdi
    rcx = v2868;

    // 0x142be248d: shr rcx, 0x22
    rcx = t1;

    // 0x142be2499: mov rdi, r8
    rdi = v2807;

    // 0x142be24a4: add rdi, rcx
    rdi = v3077;

    // 0x142be24a7: mov rcx, r8
    rcx = v2807;

    // 0x142be24ad: and rax, rdx
    rax = t2;

    // 0x142be24b3: mov r8, rdi
    r8 = v3094;

    // 0x142be24be: add rdi, rax
    rdi = v3118;

    // 0x142be24c4: mov rax, qword ptr [r9 + 0x50]
    rax = v2054;

    // 0x142be24ce: lea r11d, [rdi + rax]
    r11 = t3;

    // 0x142be24d2: mov r13d, r11d
    r13 = t3;

    // 0x142be24d5: sub r11d, ecx
    r11 = t3;

    // 0x142be24d8: mov rcx, rax
    rcx = v3155;

    // 0x142be24db: shr rcx, 0x1d
    rcx = t4;

    // 0x142be24df: mov r9, rdi
    r9 = v3139;

    // 0x142be24f2: and r13d, esi
    r13 = t5;

    // 0x142be24f5: and r11d, esi
    r11 = t6;

    // 0x142be24f8: mov r14, rax
    r14 = v3155;

    // 0x142be24fb: shr r14, 0x1e
    r14 = t7;

    // 0x142be24ff: mov rdx, rdi
    rdx = v3139;

    // 0x142be250c: add edx, r14d
    rdx = t8;

    // 0x142be2514: seta bl
    rbx = t9;

    // 0x142be2521: add edx, ebx
    rdx = t10;

    // 0x142be2523: mov r13d, edx
    r13 = t10;

    // 0x142be2526: and r13d, esi
    r13 = t11;

    // 0x142be2529: sub edx, r9d
    rdx = t10;

    // 0x142be252c: sub edx, r10d
    rdx = t10;

    // 0x142be252f: mov ecx, edx
    rcx = t10;

    // 0x142be2531: and ecx, esi
    rcx = t12;

    // 0x142be2533: shl rdx, 0x1e
    rdx = t13;

    // 0x142be2537: or rdx, r11
    rdx = t14;

    // 0x142be253e: mov r11, rdi
    r11 = v3139;

    // 0x142be254b: shr rax, 0x3c
    rax = t15;

    // 0x142be2556: seta sil
    rsi = t16;

    // 0x142be255a: add r14d, ebx
    r14 = t17;

    // 0x142be2564: sete r8b
    r8 = t18;

    // 0x142be2568: and bl, r8b
    rbx = t19;

    // 0x142be256b: or bl, sil
    rbx = t20;

    // 0x142be2571: seta cl
    rcx = t21;

    // 0x142be258e: add al, r11b
    rax = v3398;

    // 0x142be2591: add al, bl
    rax = t22;

    // 0x142be2593: sub al, r10b
    rax = t22;

    // 0x142be25a0: and rsi, rdx
    rsi = t23;

    // 0x142be25a3: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2673;

    // 0x142be25a7: mov rcx, qword ptr [rdx + 0xc0]
    rcx = v2390;

    // 0x142be25b2: movzx eax, al
    rax = t24;

    // 0x142be25b5: shl rax, 0x3c
    rax = t25;

    // 0x142be25b9: or rsi, rax
    rsi = t26;

    // 0x142be25cd: mov r14, qword ptr [rbp - 0x68]
    r14 = v2809;

    // 0x142be25d7: sub rax, rsi
    rax = t27;

    // 0x142be25e4: add rcx, rax
    rcx = t28;

    // 0x142be25ec: add rcx, rsi
    rcx = v3570;

    // 0x142be25ef: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x142be25f6: mov rax, qword ptr [rdx + 8]
    rax = v2048;

    // 0x142be2605: mov rax, qword ptr [rdx + 0x88]
    rax = v2058;

    // 0x142be2613: mov rax, qword ptr [rdx + 0xf8]
    rax = v2053;

    // 0x142be261a: mov rsi, qword ptr [rdx + 0x150]
    rsi = v2403;

    // 0x142be2628: mov r13, qword ptr [rdx + 0x158]
    r13 = v2059;

    // 0x142be262f: mov rsi, qword ptr [rdx + 0x170]
    rsi = v2049;

    // 0x142be263d: mov rdx, qword ptr [rdx + 0x198]
    rdx = v2729;

    // 0x142be264b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2911;

    // 0x142be265d: mov r9, qword ptr [rbp - 0x18]
    r9 = v2807;

    // 0x142be2661: mov rdi, r9
    rdi = v3736;

    // 0x142be2664: xor rdi, rdx
    rdi = v3734;

    // 0x142be266b: mov rcx, rdi
    rcx = v3747;

    // 0x142be2672: mov rsi, rdi
    rsi = v3747;

    // 0x142be2689: mov r8, r9
    r8 = v3736;

    // 0x142be268c: mov r11, r9
    r11 = v3736;

    // 0x142be268f: xor r8, rdi
    r8 = v3783;

    // 0x142be2696: mov rcx, r8
    rcx = v3796;

    // 0x142be269d: mov r9, r8
    r9 = v3796;

    // 0x142be26b2: mov r10, r9
    r10 = v3836;

    // 0x142be26bf: mov rdi, r11
    rdi = v3787;

    // 0x142be26c2: xor rdi, rdx
    rdi = v3842;

    // 0x142be26c9: mov rcx, rdi
    rcx = v3853;

    // 0x142be26d0: mov r9, rdi
    r9 = v3853;

    // 0x142be26fb: mov rdi, r11
    rdi = v3787;

    // 0x142be26fe: xor rdi, rdx
    rdi = v3909;

    // 0x142be2705: mov rcx, rdi
    rcx = v3920;

    // 0x142be270c: mov r9, rdi
    r9 = v3920;

    // 0x142be275e: mov r9, r11
    r9 = v3787;

    // 0x142be2761: xor r9, r8
    r9 = v4031;

    // 0x142be2768: mov rcx, r9
    rcx = v4042;

    // 0x142be276f: mov r10, r9
    r10 = v4042;

    // 0x142be27d7: mov r9, rax
    r9 = v3678;

    // 0x142be27da: xor r9, r8
    r9 = t29;

    // 0x142be27dd: imul r9, r8
    r9 = t30;

    // 0x142be27e1: mov rcx, r9
    rcx = v4179;

    // 0x142be27e4: shr rcx, 0x3c
    rcx = t31;

    // 0x142be27e8: mov rsi, r9
    rsi = v4179;

    // 0x142be27eb: shr rsi, 0x20
    rsi = t32;

    // 0x142be27ef: shr rsi, cl
    rsi = t33;

    // 0x142be27fc: mov r11, rax
    r11 = v3678;

    // 0x142be27ff: xor r11, r10
    r11 = t34;

    // 0x142be2802: imul r11, r10
    r11 = t35;

    // 0x142be2806: mov rcx, r11
    rcx = v4219;

    // 0x142be2809: shr rcx, 0x3c
    rcx = t36;

    // 0x142be280d: mov r15, r11
    r15 = v4219;

    // 0x142be2810: shr r15, 0x20
    r15 = t37;

    // 0x142be2814: shr r15, cl
    r15 = t38;

    // 0x142be2817: xor rsi, r9
    rsi = t39;

    // 0x142be281a: imul rsi, r8
    rsi = t40;

    // 0x142be281e: xor r15, r11
    r15 = t41;

    // 0x142be2821: imul r15, r10
    r15 = t42;

    // 0x142be2825: xor r15, rsi
    r15 = t43;

    // 0x142be2832: xor r9, r15
    r9 = t44;

    // 0x142be283f: mov r10, rax
    r10 = v3678;

    // 0x142be2842: xor r10, r8
    r10 = t45;

    // 0x142be2845: imul r10, r8
    r10 = t46;

    // 0x142be2849: mov rcx, r10
    rcx = v4297;

    // 0x142be284c: shr rcx, 0x3c
    rcx = t47;

    // 0x142be2850: mov r11, r10
    r11 = v4297;

    // 0x142be2853: shr r11, 0x20
    r11 = t48;

    // 0x142be2857: shr r11, cl
    r11 = t49;

    // 0x142be285a: xor r11, r10
    r11 = t50;

    // 0x142be285d: imul r11, r8
    r11 = t51;

    // 0x142be2861: xor r11, rsi
    r11 = t52;

    // 0x142be286e: xor r10, r11
    r10 = t53;

    // 0x142be2884: sub r8, rdx
    r8 = v4373;

    // 0x142be2887: imul r8, rcx
    r8 = v4375;

    // 0x142be288b: or r10, r9
    r10 = t54;

    // 0x142be2892: sete r9b
    r9 = t55;

    // 0x142be28a0: mov r11, rax
    r11 = v3678;

    // 0x142be28a3: xor r11, r10
    r11 = t56;

    // 0x142be28a6: imul r11, r10
    r11 = t57;

    // 0x142be28aa: mov rcx, r11
    rcx = v4418;

    // 0x142be28ad: shr rcx, 0x3c
    rcx = t58;

    // 0x142be28b1: mov r15, r11
    r15 = v4418;

    // 0x142be28b4: shr r15, 0x20
    r15 = t59;

    // 0x142be28b8: shr r15, cl
    r15 = t60;

    // 0x142be28bb: xor r15, r11
    r15 = t61;

    // 0x142be28be: imul r15, r10
    r15 = t62;

    // 0x142be28c2: and dil, r9b
    rdi = t63;

    // 0x142be28c5: xor r15, rsi
    r15 = t64;

    // 0x142be28d2: xor rcx, r15
    rcx = t65;

    // 0x142be28df: sete r9b
    r9 = t66;

    // 0x142be28e3: movzx ecx, dil
    rcx = t67;

    // 0x142be28e7: and r9d, ecx
    r9 = t68;

    // 0x142be28ea: mov r11, r9
    r11 = v4501;

    // 0x142be28fb: xor rax, rdi
    rax = t69;

    // 0x142be28fe: imul rax, rdi
    rax = t70;

    // 0x142be2902: mov rcx, rax
    rcx = v4530;

    // 0x142be2905: shr rcx, 0x3c
    rcx = t71;

    // 0x142be2909: mov r9, rax
    r9 = v4530;

    // 0x142be290c: shr r9, 0x20
    r9 = t72;

    // 0x142be2910: shr r9, cl
    r9 = t73;

    // 0x142be2913: xor r9, rax
    r9 = t74;

    // 0x142be2916: imul r9, rdi
    r9 = t75;

    // 0x142be291a: xor r9, rsi
    r9 = t76;

    // 0x142be291d: add r8, rdx
    r8 = v4383;

    // 0x142be2920: sub r9, r8
    r9 = t77;

    // 0x142be292d: add r10, r9
    r10 = t78;

    // 0x142be2930: imul r10, r11
    r10 = t79;

    // 0x142be293e: mov rdx, r13
    rdx = v3693;

    // 0x142be2941: xor rdx, rax
    rdx = t80;

    // 0x142be2944: imul rdx, rax
    rdx = t81;

    // 0x142be2948: mov rcx, rdx
    rcx = v4618;

    // 0x142be294b: shr rcx, 0x3c
    rcx = t82;

    // 0x142be294f: mov rsi, rdx
    rsi = v4618;

    // 0x142be2952: shr rsi, 0x20
    rsi = t83;

    // 0x142be2956: shr rsi, cl
    rsi = t84;

    // 0x142be2959: add r10, r8
    r10 = t85;

    // 0x142be295c: xor rsi, rdx
    rsi = t86;

    // 0x142be295f: imul rsi, rax
    rsi = t87;

    // 0x142be296d: mov rdi, r13
    rdi = v3693;

    // 0x142be2970: xor rdi, rdx
    rdi = t88;

    // 0x142be2973: imul rdi, rdx
    rdi = t89;

    // 0x142be2977: mov rcx, rdi
    rcx = v4677;

    // 0x142be297a: shr rcx, 0x3c
    rcx = t90;

    // 0x142be297e: mov rax, rdi
    rax = v4677;

    // 0x142be2981: shr rax, 0x20
    rax = t91;

    // 0x142be2985: shr rax, cl
    rax = t92;

    // 0x142be2988: xor rax, rdi
    rax = t93;

    // 0x142be298b: imul rax, rdx
    rax = t94;

    // 0x142be298f: xor rsi, rax
    rsi = t95;

    // 0x142be299c: xor rdx, rsi
    rdx = t96;

    // 0x142be29a9: mov rdi, r13
    rdi = v3693;

    // 0x142be29ac: xor rdi, rsi
    rdi = t97;

    // 0x142be29af: imul rdi, rsi
    rdi = t98;

    // 0x142be29b3: mov rcx, rdi
    rcx = v4744;

    // 0x142be29b6: shr rcx, 0x3c
    rcx = t99;

    // 0x142be29ba: mov r8, rdi
    r8 = v4744;

    // 0x142be29bd: shr r8, 0x20
    r8 = t100;

    // 0x142be29c1: shr r8, cl
    r8 = t101;

    // 0x142be29c4: xor r8, rdi
    r8 = t102;

    // 0x142be29c7: imul r8, rsi
    r8 = t103;

    // 0x142be29cb: xor r8, rax
    r8 = t104;

    // 0x142be29d8: xor rcx, r8
    rcx = t105;

    // 0x142be29e9: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2853;

    // 0x142be29fa: sub r11, r10
    r11 = t106;

    // 0x142be2a05: imul r11, rsi
    r11 = v4826;

    // 0x142be2a09: or rcx, rdx
    rcx = t107;

    // 0x142be2a0c: sete dl
    rdx = t108;

    // 0x142be2a0f: and dl, dil
    rdx = t109;

    // 0x142be2a1c: mov r15, r13
    r15 = v3693;

    // 0x142be2a23: mov rdi, r13
    rdi = v3693;

    // 0x142be2a26: xor rdi, rsi
    rdi = t110;

    // 0x142be2a29: imul rdi, rsi
    rdi = t111;

    // 0x142be2a2d: mov rcx, rdi
    rcx = v4891;

    // 0x142be2a30: shr rcx, 0x3c
    rcx = t112;

    // 0x142be2a34: mov r8, rdi
    r8 = v4891;

    // 0x142be2a37: shr r8, 0x20
    r8 = t113;

    // 0x142be2a3b: shr r8, cl
    r8 = t114;

    // 0x142be2a3e: xor r8, rdi
    r8 = t115;

    // 0x142be2a41: imul r8, rsi
    r8 = t116;

    // 0x142be2a45: xor r8, rax
    r8 = t117;

    // 0x142be2a58: sete r13b
    r13 = t118;

    // 0x142be2a66: mov rdi, r15
    rdi = v4869;

    // 0x142be2a69: xor rdi, rsi
    rdi = t119;

    // 0x142be2a6c: imul rdi, rsi
    rdi = t120;

    // 0x142be2a70: mov rcx, rdi
    rcx = v4968;

    // 0x142be2a73: shr rcx, 0x3c
    rcx = t121;

    // 0x142be2a77: mov r8, rdi
    r8 = v4968;

    // 0x142be2a7a: shr r8, 0x20
    r8 = t122;

    // 0x142be2a7e: shr r8, cl
    r8 = t123;

    // 0x142be2a81: movzx ecx, dl
    rcx = t124;

    // 0x142be2a84: and r13d, ecx
    r13 = t125;

    // 0x142be2a87: xor r8, rdi
    r8 = t126;

    // 0x142be2a8a: imul r8, rsi
    r8 = t127;

    // 0x142be2a8e: xor r8, rax
    r8 = t128;

    // 0x142be2a91: sub r8, r10
    r8 = t129;

    // 0x142be2a94: sub r8, r11
    r8 = t130;

    // 0x142be2aa1: add r9, r8
    r9 = t131;

    // 0x142be2aae: mov rdx, rbx
    rdx = v3663;

    // 0x142be2ab8: mov rcx, rdx
    rcx = v5064;

    // 0x142be2abf: mov rsi, rdx
    rsi = v5064;

    // 0x142be2ac6: shr rsi, cl
    rsi = v5079;

    // 0x142be2ad3: mov r8, rbx
    r8 = v3663;

    // 0x142be2add: mov rcx, r8
    rcx = v5104;

    // 0x142be2ae4: mov r15, r8
    r15 = v5104;

    // 0x142be2b16: mov rdi, rbx
    rdi = v3663;

    // 0x142be2b20: mov rcx, rdi
    rcx = v5182;

    // 0x142be2b27: mov r15, rdi
    r15 = v5182;

    // 0x142be2b52: mov rdi, rbx
    rdi = v3663;

    // 0x142be2b5c: mov rcx, rdi
    rcx = v5249;

    // 0x142be2b63: mov r15, rdi
    r15 = v5249;

    // 0x142be2b87: imul r9, r13
    r9 = t132;

    // 0x142be2b8b: lea rax, [r11 + r9]
    rax = t133;

    // 0x142be2b8f: add rax, r10
    rax = t134;

    // 0x142be2b92: mov r15, qword ptr [rbp - 0x40]
    r15 = v2977;

    // 0x142be2ba6: sub rdx, rax
    rdx = t135;

    // 0x142be2ba9: add rax, qword ptr [rbp - 0x50]
    rax = t136;

    // 0x142be2bb9: add rax, rdx
    rax = v5347;

    // 0x142be2bd9: mov rcx, rbx
    rcx = v5412;

    // 0x142be2be0: mov r8, rbx
    r8 = v5412;

    // 0x142be2bf4: mov rcx, r8
    rcx = v5452;

    // 0x142be2bf7: sub rcx, r10
    rcx = t137;

    // 0x142be2bfa: sub rcx, r11
    rcx = t138;

    // 0x142be2bfd: sub rcx, r9
    rcx = t139;

    // 0x142be2c00: sub rcx, rdx
    rcx = v5477;

    // 0x142be2c0d: add rcx, rdx
    rcx = t140;

    // 0x142be2c14: add rcx, rax
    rcx = v5372;

    // 0x142be2c28: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3650;

    // 0x142be2c2f: sub rbx, rax
    rbx = t141;

    // 0x142be2c3c: add rbx, rsi
    rbx = t142;

    // 0x142be2c50: mov r10, rdx
    r10 = v5565;

    // 0x142be2c53: mov r15, r13
    r15 = v5002;

    // 0x142be2c56: or r10, r13
    r10 = v5002;

    // 0x142be2c59: imul r10, rbx
    r10 = t143;

    // 0x142be2c67: imul r11, qword ptr [rbp - 0x28]
    r11 = t144;

    // 0x142be2c6c: sub r11, rax
    r11 = t145;

    // 0x142be2c6f: sub r11, r10
    r11 = t146;

    // 0x142be2c72: add r11, rsi
    r11 = t147;

    // 0x142be2c75: sub rbx, r10
    rbx = t148;

    // 0x142be2c78: add r10, rax
    r10 = t149;

    // 0x142be2c7b: mov r13, qword ptr [rbp - 0x60]
    r13 = v5355;

    // 0x142be2c83: sub rbx, r11
    rbx = v5617;

    // 0x142be2c86: add r10, r11
    r10 = v5625;

    // 0x142be2c93: add r14, r10
    r14 = t150;

    // 0x142be2c9a: add r14, rbx
    r14 = v5657;

    // 0x142be2c9d: or rdx, r13
    rdx = v5633;

    // 0x142be2ca0: or rdx, rdi
    rdx = v5396;

    // 0x142be2ca3: or rdx, r15
    rdx = v5574;

    // 0x142be2ca6: mov rax, qword ptr [rbp - 0x18]
    rax = v2807;

    // 0x142be2caa: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3570;

    // 0x142be2cb1: sub rax, rsi
    rax = t151;

    // 0x142be2cb4: imul rax, rdx
    rax = t152;

    // 0x142be2cb8: add rax, rsi
    rax = t153;

    // 0x142be2cc5: mov rax, qword ptr [rbp - 0xd0]
    rax = v2868;

    // 0x142be2ccc: mov r10, qword ptr [rbp - 0x98]
    r10 = v3708;

    // 0x142be2cd3: sub rax, r10
    rax = t154;

    // 0x142be2cdc: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4474;

    // 0x142be2ce0: or rsi, qword ptr [rbp - 0x78]
    rsi = t155;

    // 0x142be2ce4: setne sil
    rsi = t156;

    // 0x142be2ce8: or sil, bl
    rsi = t156;

    // 0x142be2ceb: and sil, r9b
    rsi = t157;

    // 0x142be2cee: mov rbx, r13
    rbx = v5633;

    // 0x142be2cf1: mov r9, qword ptr [rbp - 0x30]
    r9 = v4834;

    // 0x142be2cf5: or rbx, r9
    rbx = v5790;

    // 0x142be2cf8: or rbx, rdi
    rbx = v5792;

    // 0x142be2cfb: movzx esi, sil
    rsi = t158;

    // 0x142be2cff: or rbx, rsi
    rbx = t159;

    // 0x142be2d02: mov rsi, r15
    rsi = v5574;

    // 0x142be2d09: or rbx, r15
    rbx = t160;

    // 0x142be2d0c: imul rbx, rax
    rbx = t161;

    // 0x142be2d10: add rbx, r10
    rbx = t162;

    // 0x142be2d13: mov rax, qword ptr [rbp - 0x10]
    rax = v4501;

    // 0x142be2d17: or rax, qword ptr [rbp - 0x80]
    rax = t163;

    // 0x142be2d2d: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3680;

    // 0x142be2d34: imul r11, r15
    r11 = t164;

    // 0x142be2d38: or r9, qword ptr [rbp - 0x38]
    r9 = v5790;

    // 0x142be2d3c: or r9, rsi
    r9 = t165;

    // 0x142be2d3f: or r9, rax
    r9 = t166;

    // 0x142be2d42: mov r12, r9
    r12 = v5893;

    // 0x142be2d45: imul r12, r15
    r12 = t167;

    // 0x142be2d53: mov rsi, r12
    rsi = v5902;

    // 0x142be2d56: imul rsi, rax
    rsi = t168;

    // 0x142be2d5a: add rsi, r11
    rsi = t169;

    // 0x142be2d5d: imul r12, r10
    r12 = t170;

    // 0x142be2d6b: imul r10, r15
    r10 = t171;

    // 0x142be2d6f: imul r15, rax
    r15 = t172;

    // 0x142be2d73: add r10, r12
    r10 = t173;

    // 0x142be2d76: add r15, r12
    r15 = t174;

    // 0x142be2d7d: add rsi, r10
    rsi = v5914;

    // 0x142be2d80: sub r15, r10
    r15 = v5944;

    // 0x142be2d87: add r15, rsi
    r15 = v5956;

    // 0x142be2d98: mov r12, qword ptr [rbp - 0x28]
    r12 = v3693;

    // 0x142be2d9c: imul r10, r12
    r10 = t175;

    // 0x142be2da0: imul r9, r12
    r9 = t176;

    // 0x142be2dae: mov rsi, r9
    rsi = v5994;

    // 0x142be2db1: imul rsi, r11
    rsi = t177;

    // 0x142be2db5: add rsi, r10
    rsi = t178;

    // 0x142be2db8: imul r9, rax
    r9 = t179;

    // 0x142be2dc6: imul rax, r12
    rax = t180;

    // 0x142be2dca: imul r12, r11
    r12 = t181;

    // 0x142be2dce: add rax, r9
    rax = t182;

    // 0x142be2dd1: add r12, r9
    r12 = t183;

    // 0x142be2dd8: add rsi, rax
    rsi = v6006;

    // 0x142be2ddb: sub r12, rax
    r12 = v6036;

    // 0x142be2de2: add r12, rsi
    r12 = v6048;

    // 0x142be2de5: mov r9, r12
    r9 = v6068;

    // 0x142be2de8: mov rax, qword ptr [rbp - 0xd8]
    rax = v2947;

    // 0x142be2def: or rax, rdx
    rax = v6078;

    // 0x142be2df2: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3665;

    // 0x142be2df9: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3695;

    // 0x142be2e00: sub rsi, rdx
    rsi = t184;

    // 0x142be2e03: or rax, rdi
    rax = v6080;

    // 0x142be2e06: imul rax, rsi
    rax = v6091;

    // 0x142be2e0a: add rax, rdx
    rax = t185;

    // 0x142be2e0d: mov rdx, rax
    rdx = v6110;

    // 0x142be2e12: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4091;

    // 0x142be2e20: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x142be2e2d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5714;

    // 0x142be2e5c: or rax, rdi
    rax = v6217;

    // 0x142be2e69: imul rdx, rax
    rdx = v6226;

    // 0x142be2e93: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4113;

    // 0x142be2e9b: sub r8, rax
    r8 = v5452;

    // 0x142be2eab: add rax, qword ptr [rbp - 0x50]
    rax = v3637;

    // 0x142be2ec0: add rdx, r8
    rdx = v6297;

    // 0x142be2ef1: add rsi, rdx
    rsi = v6340;

    // 0x142be2ef4: imul rsi, qword ptr [rbp - 0x10]
    rsi = t186;

    // 0x142be2ef9: sub rdx, rsi
    rdx = t187;

    // 0x142be2f06: add r8, rdx
    r8 = t188;

    // 0x142be2f09: imul r8, qword ptr [rbp - 0x30]
    r8 = v6364;

    // 0x142be2f0e: sub rdx, r8
    rdx = t189;

    // 0x142be2f1b: add r9, rdx
    r9 = t190;

    // 0x142be2f1e: imul r9, qword ptr [rbp - 0x20]
    r9 = t191;

    // 0x142be2f23: sub rdx, r9
    rdx = t192;

    // 0x142be2f30: add r10, rdx
    r10 = t193;

    // 0x142be2f37: sub rdx, r10
    rdx = v6398;

    // 0x142be2f3e: add rax, qword ptr [rbp - 0x58]
    rax = v3546;

    // 0x142be2f42: add rax, rsi
    rax = t194;

    // 0x142be2f45: add rax, r8
    rax = t195;

    // 0x142be2f48: add rax, r9
    rax = t196;

    // 0x142be2f4b: add rax, r10
    rax = v6456;

    // 0x142be2f4e: add rax, rdx
    rax = v6464;

    // 0x142be2f5b: add rdx, rax
    rdx = t197;

    // 0x142be2f5e: add rdx, rcx
    rdx = t198;

    // 0x142be2f68: pop rbp
    rbp = v2057;

    // 0x14044c623: mov rsp, r12
    rsp = v6136;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5669;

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
    rax = v6160;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5841;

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
    rbx = v5976;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6076;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6118;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044c633: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t199;
    *(uint8_t*)0x7fff001fee4e = t200;
    *(uint8_t*)0x7fff001fee4d = t201;
    *(uint8_t*)0x7fff001fee4c = t202;
    *(uint8_t*)0x7fff001fee4b = t203;
    *(uint8_t*)0x7fff001fee4a = t204;
    *(uint8_t*)0x7fff001fee49 = t205;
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
    *(uint8_t*)0x7fff001fee77 = t206;
    *(uint8_t*)0x7fff001fee76 = t207;
    *(uint8_t*)0x7fff001fee75 = t208;
    *(uint8_t*)0x7fff001fee74 = t209;
    *(uint8_t*)0x7fff001fee73 = t210;
    *(uint8_t*)0x7fff001fee72 = t211;
    *(uint8_t*)0x7fff001fee71 = t212;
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
    *(uint8_t*)0x7fff001fee97 = t213;
    *(uint8_t*)0x7fff001fee96 = t214;
    *(uint8_t*)0x7fff001fee95 = t215;
    *(uint8_t*)0x7fff001fee94 = t216;
    *(uint8_t*)0x7fff001fee93 = t217;
    *(uint8_t*)0x7fff001fee92 = t218;
    *(uint8_t*)0x7fff001fee91 = t219;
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
    *(uint8_t*)0x7fff001feecf = t220;
    *(uint8_t*)0x7fff001feece = t221;
    *(uint8_t*)0x7fff001feecd = t222;
    *(uint8_t*)0x7fff001feecc = t223;
    *(uint8_t*)0x7fff001feecb = t224;
    *(uint8_t*)0x7fff001feeca = t225;
    *(uint8_t*)0x7fff001feec9 = t226;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t227;
    *(uint8_t*)0x7fff001fee26 = t228;
    *(uint8_t*)0x7fff001fee25 = t229;
    *(uint8_t*)0x7fff001fee24 = t230;
    *(uint8_t*)0x7fff001fee23 = t231;
    *(uint8_t*)0x7fff001fee22 = t232;
    *(uint8_t*)0x7fff001fee21 = t233;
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
    *(uint8_t*)0x7fff001fef2f = t234;
    *(uint8_t*)0x7fff001fef2e = t235;
    *(uint8_t*)0x7fff001fef2d = t236;
    *(uint8_t*)0x7fff001fef2c = t237;
    *(uint8_t*)0x7fff001fef2b = t238;
    *(uint8_t*)0x7fff001fef2a = t239;
    *(uint8_t*)0x7fff001fef29 = t240;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t241;
    *(uint8_t*)0x7fff001fef3e = t242;
    *(uint8_t*)0x7fff001fef3d = t243;
    *(uint8_t*)0x7fff001fef3c = t244;
    *(uint8_t*)0x7fff001fef3b = t245;
    *(uint8_t*)0x7fff001fef3a = t246;
    *(uint8_t*)0x7fff001fef39 = t247;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t248;
    *(uint8_t*)0x7fff001fef46 = t249;
    *(uint8_t*)0x7fff001fef45 = t250;
    *(uint8_t*)0x7fff001fef44 = t251;
    *(uint8_t*)0x7fff001fef43 = t252;
    *(uint8_t*)0x7fff001fef42 = t253;
    *(uint8_t*)0x7fff001fef41 = t254;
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
    *(uint8_t*)0x7fff001fef67 = t255;
    *(uint8_t*)0x7fff001fef66 = t256;
    *(uint8_t*)0x7fff001fef65 = t257;
    *(uint8_t*)0x7fff001fef64 = t258;
    *(uint8_t*)0x7fff001fef63 = t259;
    *(uint8_t*)0x7fff001fef62 = t260;
    *(uint8_t*)0x7fff001fef61 = t261;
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
    *(uint8_t*)0x7fff001fef97 = t262;
    *(uint8_t*)0x7fff001fef96 = t263;
    *(uint8_t*)0x7fff001fef95 = t264;
    *(uint8_t*)0x7fff001fef94 = t265;
    *(uint8_t*)0x7fff001fef93 = t266;
    *(uint8_t*)0x7fff001fef92 = t267;
    *(uint8_t*)0x7fff001fef91 = t268;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t269;
    *(uint8_t*)0x7fff001fef9e = t270;
    *(uint8_t*)0x7fff001fef9d = t271;
    *(uint8_t*)0x7fff001fef9c = t272;
    *(uint8_t*)0x7fff001fef9b = t273;
    *(uint8_t*)0x7fff001fef9a = t274;
    *(uint8_t*)0x7fff001fef99 = t275;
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
    *(uint8_t*)0x7fff001fefb7 = t276;
    *(uint8_t*)0x7fff001fefb6 = t277;
    *(uint8_t*)0x7fff001fefb5 = t278;
    *(uint8_t*)0x7fff001fefb4 = t279;
    *(uint8_t*)0x7fff001fefb3 = t280;
    *(uint8_t*)0x7fff001fefb2 = t281;
    *(uint8_t*)0x7fff001fefb1 = t282;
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

    // 0x14039f152: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14132fa6f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14132fa7d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14132fa92: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142be238f: push rbp
    *(uint8_t*)0x7fff001fee37 = t255;
    *(uint8_t*)0x7fff001fee36 = t256;
    *(uint8_t*)0x7fff001fee35 = t257;
    *(uint8_t*)0x7fff001fee34 = t258;
    *(uint8_t*)0x7fff001fee33 = t259;
    *(uint8_t*)0x7fff001fee32 = t260;
    *(uint8_t*)0x7fff001fee31 = t261;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142be23bc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x38cef94c4f13df67;

    // 0x142be23bf: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142be23cf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x38cef94c4f13df68;

    // 0x142be23d2: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0xc3;
    *(uint8_t*)0x7fff001fedce = 0xa8;
    *(uint8_t*)0x7fff001fedcd = 0xf4;
    *(uint8_t*)0x7fff001fedcc = 0xb7;
    *(uint8_t*)0x7fff001fedcb = 0x9e;
    *(uint8_t*)0x7fff001fedca = 0x24;
    *(uint8_t*)0x7fff001fedc9 = 0xea;
    *(uint64_t*)0x7fff001fedc8 = v2809;

    // 0x142be23dc: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2853;

    // 0x142be2416: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2911;

    // 0x142be2426: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe043bfa1dd5a26dd;

    // 0x142be242d: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2947;

    // 0x142be2440: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe043bfa1dd5a26de;

    // 0x142be2447: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2977;

    // 0x142be2461: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x142be2483: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t283;
    *(uint8_t*)0x7fff001fed66 = t284;
    *(uint8_t*)0x7fff001fed65 = t285;
    *(uint8_t*)0x7fff001fed64 = t286;
    *(uint8_t*)0x7fff001fed63 = t287;
    *(uint8_t*)0x7fff001fed62 = t288;
    *(uint8_t*)0x7fff001fed61 = t289;
    *(uint64_t*)0x7fff001fed60 = v2868;

    // 0x142be2491: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2807;

    // 0x142be24ce: lea r11d, [rdi + rax]
    *(bytes<0>*)<sym> = t290;

    // 0x142be24f2: and r13d, esi
    *(bytes<0>*)<sym> = t291;

    // 0x142be24f5: and r11d, esi
    *(bytes<0>*)<sym> = t291;

    // 0x142be250c: add edx, r14d
    *(bytes<0>*)<sym> = t292;

    // 0x142be2511: cmp ecx, r13d
    *(bytes<0>*)<sym> = t293;

    // 0x142be251a: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142be2521: add edx, ebx
    *(bytes<0>*)<sym> = t294;

    // 0x142be2526: and r13d, esi
    *(bytes<0>*)<sym> = t295;

    // 0x142be2531: and ecx, esi
    *(bytes<0>*)<sym> = t295;

    // 0x142be2553: cmp r15d, r13d
    *(bytes<0>*)<sym> = t296;

    // 0x142be255a: add r14d, ebx
    *(bytes<0>*)<sym> = t297;

    // 0x142be255d: test r14d, 0x3fffffff
    *(bytes<0>*)<sym> = t298;

    // 0x142be256e: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142be257a: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142be25ae: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v3546;

    // 0x142be25b2: movzx eax, al
    *(bytes<0>*)<sym> = t299;
    *(bytes<0>*)<sym> = t300;

    // 0x142be25bc: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t301;
    *(uint8_t*)0x7fff001feda6 = t302;
    *(uint8_t*)0x7fff001feda5 = t303;
    *(uint8_t*)0x7fff001feda4 = t304;
    *(uint8_t*)0x7fff001feda3 = t305;
    *(uint8_t*)0x7fff001feda2 = t306;
    *(uint8_t*)0x7fff001feda1 = t307;
    *(uint64_t*)0x7fff001feda0 = v3570;

    // 0x142be25f2: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x4f;
    *(uint8_t*)0x7fff001fede6 = 0xd7;
    *(uint8_t*)0x7fff001fede5 = 0xad;
    *(uint8_t*)0x7fff001fede4 = 0x6d;
    *(uint8_t*)0x7fff001fede3 = 0xbb;
    *(uint8_t*)0x7fff001fede2 = 0xcb;
    *(uint8_t*)0x7fff001fede1 = 0x9d;
    *(uint64_t*)0x7fff001fede0 = v3637;

    // 0x142be25fa: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t308;
    *(uint8_t*)0x7fff001fedae = t309;
    *(uint8_t*)0x7fff001fedad = t310;
    *(uint8_t*)0x7fff001fedac = t311;
    *(uint8_t*)0x7fff001fedab = t312;
    *(uint8_t*)0x7fff001fedaa = t313;
    *(uint8_t*)0x7fff001feda9 = t314;
    *(uint64_t*)0x7fff001feda8 = v3650;

    // 0x142be260c: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t315;
    *(uint8_t*)0x7fff001fed6e = t316;
    *(uint8_t*)0x7fff001fed6d = t317;
    *(uint8_t*)0x7fff001fed6c = t318;
    *(uint8_t*)0x7fff001fed6b = t319;
    *(uint8_t*)0x7fff001fed6a = t320;
    *(uint8_t*)0x7fff001fed69 = t321;
    *(uint64_t*)0x7fff001fed68 = v3665;

    // 0x142be2621: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t322;
    *(uint8_t*)0x7fff001fed8e = t323;
    *(uint8_t*)0x7fff001fed8d = t324;
    *(uint8_t*)0x7fff001fed8c = t325;
    *(uint8_t*)0x7fff001fed8b = t326;
    *(uint8_t*)0x7fff001fed8a = t327;
    *(uint8_t*)0x7fff001fed89 = t328;
    *(uint64_t*)0x7fff001fed88 = v3680;

    // 0x142be2636: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t329;
    *(uint8_t*)0x7fff001fed76 = t330;
    *(uint8_t*)0x7fff001fed75 = t331;
    *(uint8_t*)0x7fff001fed74 = t332;
    *(uint8_t*)0x7fff001fed73 = t333;
    *(uint8_t*)0x7fff001fed72 = t334;
    *(uint8_t*)0x7fff001fed71 = t335;
    *(uint64_t*)0x7fff001fed70 = v3695;

    // 0x142be2644: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x58;
    *(uint8_t*)0x7fff001fed9e = 0xc4;
    *(uint8_t*)0x7fff001fed9d = 0x65;
    *(uint8_t*)0x7fff001fed9c = 0x80;
    *(uint8_t*)0x7fff001fed9b = 0xdb;
    *(uint8_t*)0x7fff001fed9a = 0x36;
    *(uint8_t*)0x7fff001fed99 = 0xfb;
    *(uint64_t*)0x7fff001fed98 = v3708;

    // 0x142be264f: mov qword ptr [r12 + rdx], rcx
    *(uint8_t*)0x7fff001ff00f = t336;
    *(uint8_t*)0x7fff001ff00e = t337;
    *(uint8_t*)0x7fff001ff00d = t338;
    *(uint8_t*)0x7fff001ff00c = t339;
    *(uint8_t*)0x7fff001ff00b = t340;
    *(uint8_t*)0x7fff001ff00a = t341;
    *(uint8_t*)0x7fff001ff009 = t342;
    *(uint64_t*)0x7fff001ff008 = v3629;

    // 0x142be2730: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0xcc;
    *(uint8_t*)0x7fff001fed7e = 0xca;
    *(uint8_t*)0x7fff001fed7d = 0x85;
    *(uint8_t*)0x7fff001fed7c = 0x6a;
    *(uint8_t*)0x7fff001fed7b = 0x8b;
    *(uint8_t*)0x7fff001fed7a = 0x5;
    *(uint8_t*)0x7fff001fed79 = 0x4f;
    *(uint64_t*)0x7fff001fed78 = v3976;

    // 0x142be2749: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xff;
    *(uint8_t*)0x7fff001fed86 = 0x8b;
    *(uint8_t*)0x7fff001fed85 = 0xef;
    *(uint8_t*)0x7fff001fed84 = 0xbf;
    *(uint8_t*)0x7fff001fed83 = 0x1e;
    *(uint8_t*)0x7fff001fed82 = 0xff;
    *(uint8_t*)0x7fff001fed81 = 0x6e;
    *(uint64_t*)0x7fff001fed80 = v4011;

    // 0x142be2790: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x1b;
    *(uint8_t*)0x7fff001fed96 = 0x73;
    *(uint8_t*)0x7fff001fed95 = 0x2a;
    *(uint8_t*)0x7fff001fed94 = 0x2b;
    *(uint8_t*)0x7fff001fed93 = 0x7b;
    *(uint8_t*)0x7fff001fed92 = 0xe9;
    *(uint8_t*)0x7fff001fed91 = 0xac;
    *(uint64_t*)0x7fff001fed90 = v4091;

    // 0x142be27a1: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4113;

    // 0x142be27b3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x50fe7bc89a7f30f7;

    // 0x142be27b6: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142be27c6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x50fe7bc89a7f30f8;

    // 0x142be2876: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4355;

    // 0x142be288e: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t343;
    *(uint8_t*)0x7fff001fedbe = t344;
    *(uint8_t*)0x7fff001fedbd = t345;
    *(uint8_t*)0x7fff001fedbc = t346;
    *(uint8_t*)0x7fff001fedbb = t347;
    *(uint8_t*)0x7fff001fedba = t348;
    *(uint8_t*)0x7fff001fedb9 = t349;
    *(uint64_t*)0x7fff001fedb8 = v4387;

    // 0x142be28d5: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t350;
    *(uint8_t*)0x7fff001fedc6 = t351;
    *(uint8_t*)0x7fff001fedc5 = t352;
    *(uint8_t*)0x7fff001fedc4 = t353;
    *(uint8_t*)0x7fff001fedc3 = t354;
    *(uint8_t*)0x7fff001fedc2 = t355;
    *(uint8_t*)0x7fff001fedc1 = t356;
    *(uint64_t*)0x7fff001fedc0 = v4474;

    // 0x142be28e3: movzx ecx, dil
    *(bytes<0>*)<sym> = t357;
    *(bytes<0>*)<sym> = t358;

    // 0x142be28e7: and r9d, ecx
    *(bytes<0>*)<sym> = t359;

    // 0x142be28ed: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t360;
    *(uint8_t*)0x7fff001fee26 = t361;
    *(uint8_t*)0x7fff001fee25 = t362;
    *(uint8_t*)0x7fff001fee24 = t363;
    *(uint8_t*)0x7fff001fee23 = t364;
    *(uint8_t*)0x7fff001fee22 = t365;
    *(uint8_t*)0x7fff001fee21 = t366;
    *(uint64_t*)0x7fff001fee20 = v4501;

    // 0x142be29e2: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0xfe;

    // 0x142be2a01: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4834;

    // 0x142be2a1f: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t367;
    *(uint8_t*)0x7fff001fee0e = t368;
    *(uint8_t*)0x7fff001fee0d = t369;
    *(uint8_t*)0x7fff001fee0c = t370;
    *(uint8_t*)0x7fff001fee0b = t371;
    *(uint8_t*)0x7fff001fee0a = t372;
    *(uint8_t*)0x7fff001fee09 = t373;
    *(uint64_t*)0x7fff001fee08 = v3693;

    // 0x142be2a55: cmp r8, rcx
    *(bytes<0>*)<sym> = t374;

    // 0x142be2a81: movzx ecx, dl
    *(bytes<0>*)<sym> = t375;
    *(bytes<0>*)<sym> = t376;

    // 0x142be2a84: and r13d, ecx
    *(bytes<0>*)<sym> = t377;

    // 0x142be2bb1: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5355;

    // 0x142be2cbb: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t378;
    *(uint8_t*)0x7fff001fee1e = t379;
    *(uint8_t*)0x7fff001fee1d = t380;
    *(uint8_t*)0x7fff001fee1c = t381;
    *(uint8_t*)0x7fff001fee1b = t382;
    *(uint8_t*)0x7fff001fee1a = t383;
    *(uint8_t*)0x7fff001fee19 = t384;
    *(uint64_t*)0x7fff001fee18 = v5714;

    // 0x142be2cfb: movzx esi, sil
    *(bytes<0>*)<sym> = t385;
    *(bytes<0>*)<sym> = t386;

    // 0x142be2d05: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t387;
    *(uint8_t*)0x7fff001fee16 = t388;
    *(uint8_t*)0x7fff001fee15 = t389;
    *(uint8_t*)0x7fff001fee14 = t390;
    *(uint8_t*)0x7fff001fee13 = t391;
    *(uint8_t*)0x7fff001fee12 = t392;
    *(uint8_t*)0x7fff001fee11 = t393;
    *(uint64_t*)0x7fff001fee10 = v5574;

    // 0x142be2d1b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t394;
    *(uint8_t*)0x7fff001fee26 = t395;
    *(uint8_t*)0x7fff001fee25 = t396;
    *(uint8_t*)0x7fff001fee24 = t397;
    *(uint8_t*)0x7fff001fee23 = t398;
    *(uint8_t*)0x7fff001fee22 = t399;
    *(uint8_t*)0x7fff001fee21 = t400;
    *(uint64_t*)0x7fff001fee20 = v5851;

    // 0x142be2e24: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t401;
    *(uint8_t*)0x7fff001fee46 = t402;
    *(uint8_t*)0x7fff001fee45 = t403;
    *(uint8_t*)0x7fff001fee44 = t404;
    *(uint8_t*)0x7fff001fee43 = t405;
    *(uint8_t*)0x7fff001fee42 = t406;
    *(uint8_t*)0x7fff001fee41 = t407;
    *(uint64_t*)0x7fff001fee40 = v5507;

    // 0x142be2e28: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t408;
    *(uint8_t*)0x7fff001fee4e = t409;
    *(uint8_t*)0x7fff001fee4d = t410;
    *(uint8_t*)0x7fff001fee4c = t411;
    *(uint8_t*)0x7fff001fee4b = t412;
    *(uint8_t*)0x7fff001fee4a = t413;
    *(uint8_t*)0x7fff001fee49 = t414;
    *(uint64_t*)0x7fff001fee48 = v5669;

    // 0x142be2e31: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t415;
    *(uint8_t*)0x7fff001fef36 = t416;
    *(uint8_t*)0x7fff001fef35 = t417;
    *(uint8_t*)0x7fff001fef34 = t418;
    *(uint8_t*)0x7fff001fef33 = t419;
    *(uint8_t*)0x7fff001fef32 = t420;
    *(uint8_t*)0x7fff001fef31 = t421;
    *(uint64_t*)0x7fff001fef30 = v6160;

    // 0x142be2e39: mov qword ptr [r12 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t422;
    *(uint8_t*)0x7fff001fef46 = t423;
    *(uint8_t*)0x7fff001fef45 = t424;
    *(uint8_t*)0x7fff001fef44 = t425;
    *(uint8_t*)0x7fff001fef43 = t426;
    *(uint8_t*)0x7fff001fef42 = t427;
    *(uint8_t*)0x7fff001fef41 = t428;
    *(uint64_t*)0x7fff001fef40 = v5841;

    // 0x142be2e41: mov qword ptr [r12 + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t429;
    *(uint8_t*)0x7fff001fef96 = t430;
    *(uint8_t*)0x7fff001fef95 = t431;
    *(uint8_t*)0x7fff001fef94 = t432;
    *(uint8_t*)0x7fff001fef93 = t433;
    *(uint8_t*)0x7fff001fef92 = t434;
    *(uint8_t*)0x7fff001fef91 = t435;
    *(uint64_t*)0x7fff001fef90 = v5976;

    // 0x142be2e49: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t436;
    *(uint8_t*)0x7fff001fef9e = t437;
    *(uint8_t*)0x7fff001fef9d = t438;
    *(uint8_t*)0x7fff001fef9c = t439;
    *(uint8_t*)0x7fff001fef9b = t440;
    *(uint8_t*)0x7fff001fef9a = t441;
    *(uint8_t*)0x7fff001fef99 = t442;
    *(uint64_t*)0x7fff001fef98 = v6076;

    // 0x142be2e51: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t443;
    *(uint8_t*)0x7fff001fefb6 = t444;
    *(uint8_t*)0x7fff001fefb5 = t445;
    *(uint8_t*)0x7fff001fefb4 = t446;
    *(uint8_t*)0x7fff001fefb3 = t447;
    *(uint8_t*)0x7fff001fefb2 = t448;
    *(uint8_t*)0x7fff001fefb1 = t449;
    *(uint64_t*)0x7fff001fefb0 = v6118;

    // 0x142be2e7a: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x73;
    *(uint8_t*)0x7fff001fefde = 0xf5;
    *(uint8_t*)0x7fff001fefdd = 0x17;
    *(uint8_t*)0x7fff001fefdc = 0xd5;
    *(uint8_t*)0x7fff001fefdb = 0x1f;
    *(uint8_t*)0x7fff001fefda = 0x9d;
    *(uint8_t*)0x7fff001fefd9 = 0xc9;
    *(uint64_t*)0x7fff001fefd8 = v6234;

    // 0x142be2ec3: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xf4;
    *(uint8_t*)0x7fff001fefe6 = 0xeb;
    *(uint8_t*)0x7fff001fefe5 = 0xc3;
    *(uint8_t*)0x7fff001fefe4 = 0x4b;
    *(uint8_t*)0x7fff001fefe3 = 0x45;
    *(uint8_t*)0x7fff001fefe2 = 0xa6;
    *(uint8_t*)0x7fff001fefe1 = 0x7c;
    *(uint64_t*)0x7fff001fefe0 = v6309;

    // 0x14044c626: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xc6;
    *(uint64_t*)0x7fff001fee38 = 0x14044c62b;

    // 0x14044c633: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xc6;
    *(uint64_t*)0x7fff001feff8 = 0x14044c637;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;
```
