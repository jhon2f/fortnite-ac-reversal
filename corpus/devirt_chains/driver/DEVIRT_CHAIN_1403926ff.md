# Devirtualized pseudocode — chain driver_1403926ff

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403926ff` |
| seed | `0xfab7dfe78855fdac` |
| insns_emulated | `3326` |
| expected_insns | `848` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd36bd25bbf0538e8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 834 |
| raw mem_writes | 5830 |
| stmts after lifting | 1970 |
| constant-only writes before fold | 935 |
| constant-only writes after fold  | 935 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 421 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0xe076a2a09d959d27
   rcx = 0xe78726cf4b92eb44
   rdx = 0xd36bd25bbf05263e
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xd36bd25bbf0538ea
```

## CSE common sub-expressions

```
    t1 = (v3269 ^ v3267)
    t2 = (v3271 * v3267)
    t3 = (v3282 >> 0x3c)
    t4 = (v3291 >> 0x20)
    t5 = (v3293 >> (zext<64>(extract<7:0>(v3284)) & 0x3f))
    t6 = (v3300 ^ v3278)
    t7 = (v3326 * v3267)
    t8 = (v3339 ^ v3337)
    t9 = (v3341 * v3337)
   t10 = (v3352 >> 0x3c)
   t11 = (v3361 >> 0x20)
   t12 = (v3363 >> (zext<64>(extract<7:0>(v3354)) & 0x3f))
   t13 = (v3370 ^ v3348)
   t14 = (v3377 * v3337)
   t15 = (v3384 ^ v3333)
   t16 = (v3395 + v3388)
   t17 = (v3407 ^ v3405)
   t18 = (v3409 * v3405)
   t19 = (v3420 >> 0x3c)
   t20 = (v3429 >> 0x20)
   t21 = (v3431 >> (zext<64>(extract<7:0>(v3422)) & 0x3f))
   t22 = (v3438 ^ v3416)
   t23 = (v3445 * v3405)
   t24 = (v3452 ^ v3333)
   t25 = (v3465 ^ v3463)
   t26 = (v3467 * v3463)
   t27 = (v3478 >> 0x3c)
   t28 = (v3487 >> 0x20)
   t29 = (v3489 >> (zext<64>(extract<7:0>(v3480)) & 0x3f))
   t30 = (v3503 ^ v3456)
   t31 = (v3496 ^ v3474)
   t32 = (v3512 * v3463)
   t33 = (v3519 ^ v3333)
   t34 = (v3530 ^ v3523)
   t35 = (v3532 | v3505)
   t36 = concat(0x0, ((v3551 == 1) ? 0x1 : 0x0))
   t37 = (v2790 ^ v3555)
   t38 = (v3557 * v3555)
   t39 = (v3568 >> 0x3c)
   t40 = (v3577 >> 0x20)
   t41 = (v3579 >> (zext<64>(extract<7:0>(v3570)) & 0x3f))
   t42 = (v3586 ^ v3564)
   t43 = (v3593 * v3555)
   t44 = (v3600 ^ v3333)
   t45 = concat(0x0, ((v3626 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3676)
   t47 = (v3397 * v3684)
   t48 = (v3855 - v3842)
   t49 = (v3878 + v3842)
   t50 = (v4054 - v4061)
   t51 = (v4077 + v4069)
   t52 = (v4091 ^ v4089)
   t53 = (v4093 * v4089)
   t54 = (v4104 >> 0x3c)
   t55 = (v4113 >> 0x20)
   t56 = (v4115 >> (zext<64>(extract<7:0>(v4106)) & 0x3f))
   t57 = (v4122 ^ v4100)
   t58 = (v4141 * v4089)
   t59 = (v4154 ^ v4152)
   t60 = (v4156 * v4152)
   t61 = (v4167 >> 0x3c)
   t62 = (v4176 >> 0x20)
   t63 = (v4178 >> (zext<64>(extract<7:0>(v4169)) & 0x3f))
   t64 = (v4185 ^ v4163)
   t65 = (v4192 * v4152)
   t66 = (v4148 ^ v4199)
   t67 = (v4212 ^ v4210)
   t68 = (v4214 * v4210)
   t69 = (v4225 >> 0x3c)
   t70 = (v4234 >> 0x20)
   t71 = (v4236 >> (zext<64>(extract<7:0>(v4227)) & 0x3f))
   t72 = (v4250 ^ v4203)
   t73 = (v4243 ^ v4221)
   t74 = (v4272 * v4210)
   t75 = (v4279 ^ v4199)
   t76 = (v4292 ^ v4290)
   t77 = (v4294 * v4290)
   t78 = (v4305 >> 0x3c)
   t79 = (v4314 >> 0x20)
   t80 = (v4316 >> (zext<64>(extract<7:0>(v4307)) & 0x3f))
   t81 = (v4330 ^ v4283)
   t82 = (v4323 ^ v4301)
   t83 = (v4352 * v4290)
   t84 = (v4359 ^ v4199)
   t85 = (v4370 ^ v4363)
   t86 = (v4429 - v4133)
   t87 = (v4456 | v4259)
   t88 = (v4458 | v4379)
   t89 = concat(0x0, ((v4477 == 1) ? 0x1 : 0x0))
   t90 = (v4485 ^ v4483)
   t91 = (v4487 * v4483)
   t92 = (v4498 >> 0x3c)
   t93 = (v4507 >> 0x20)
   t94 = (v4509 >> (zext<64>(extract<7:0>(v4500)) & 0x3f))
   t95 = zext<?>(v4523)
   t96 = (v4516 ^ v4494)
   t97 = (v4544 * v4483)
   t98 = (v4551 ^ v4199)
   t99 = (v4555 - v4133)
  t100 = (v4562 - v4452)
  t101 = (v4582 ^ v4580)
  t102 = (v4584 * v4580)
  t103 = (v4595 >> 0x3c)
  t104 = (v4604 >> 0x20)
  t105 = (v4606 >> (zext<64>(extract<7:0>(v4597)) & 0x3f))
  t106 = (v4620 + v4570)
  t107 = (v4613 ^ v4591)
  t108 = (v4630 * v4580)
  t109 = (v4643 ^ v4641)
  t110 = (v4647 * v4641)
  t111 = (v4658 >> 0x3c)
  t112 = (v4667 >> 0x20)
  t113 = (v4669 >> (zext<64>(extract<7:0>(v4660)) & 0x3f))
  t114 = (v4676 ^ v4654)
  t115 = (v4683 * v4641)
  t116 = (v4690 ^ v4637)
  t117 = (v4701 ^ v4694)
  t118 = (v4712 ^ v4710)
  t119 = (v4714 * v4710)
  t120 = (v4725 >> 0x3c)
  t121 = (v4734 >> 0x20)
  t122 = (v4736 >> (zext<64>(extract<7:0>(v4727)) & 0x3f))
  t123 = (v4743 ^ v4721)
  t124 = (v4750 * v4710)
  t125 = (v4757 ^ v4637)
  t126 = (v4768 ^ v4761)
  t127 = (v4622 * v4531)
  t128 = (v4452 + v4777)
  t129 = (v4792 + v4133)
  t130 = (v4802 - v4794)
  t131 = (v4770 | v4703)
  t132 = concat(extract<63:8>(v4703), ((v4834 == 1) ? 0x1 : 0x0))
  t133 = (v4842 ^ v4838)
  t134 = (v4857 * v4838)
  t135 = (v4868 >> 0x3c)
  t136 = (v4877 >> 0x20)
  t137 = (v4879 >> (zext<64>(extract<7:0>(v4870)) & 0x3f))
  t138 = concat(extract<63:8>(v4703), 0x0)
  t139 = (v4886 ^ v4864)
  t140 = (v4900 * v4838)
  t141 = (v4907 ^ v4637)
  t142 = concat(0x0, ((v4926 == 1) ? 0x1 : 0x0))
  t143 = (v4844 ^ v4943)
  t144 = (v4945 * v4943)
  t145 = (v4956 >> 0x3c)
  t146 = (v4965 >> 0x20)
  t147 = (v4967 >> (zext<64>(extract<7:0>(v4958)) & 0x3f))
  t148 = (v4974 ^ v4952)
  t149 = (v4981 * v4943)
  t150 = (v4988 ^ v4637)
  t151 = (v5010 - v4133)
  t152 = (v5012 - v4452)
  t153 = (v5020 - v4777)
  t154 = (v5044 + v5036)
  t155 = (v4794 + v5054)
  t156 = (v5083 + v5075)
  t157 = (v5116 - v5118)
  t158 = (v5141 * v5131)
  t159 = (v5118 + v5143)
  t160 = (v5147 - v5151)
  t161 = (v5143 + v5169)
  t162 = (v5131 - v5173)
  t163 = (v5209 - v5151)
  t164 = (v5230 - v5151)
  t165 = (v5151 + v5169)
  t166 = (v5222 - v5169)
  t167 = (v5232 + v5191)
  t168 = (v5256 - v5169)
  t169 = (v5280 | v4439)
  t170 = (v5300 * v5282)
  t171 = (v5312 - v5308)
  t172 = (v5240 + v5320)
  t173 = (v5181 - v5320)
  t174 = (v5328 + v5352)
  t175 = (v5420 - v5422)
  t176 = (v5501 + v5422)
  t177 = zext<?>(v5526)
  t178 = zext<?>(v5529)
  t179 = zext<?>(v5537)
  t180 = zext<?>(v5540)
  t181 = zext<?>(v5548)
  t182 = zext<?>(v5557)
  t183 = zext<?>(v5560)
  t184 = zext<?>(v5568)
  t185 = zext<?>(v5577)
  t186 = zext<?>(v5586)
  t187 = zext<?>(v5595)
  t188 = (v5603 >> 0x1e)
  t189 = zext<?>(v5612)
  t190 = zext<?>(v5615)
  t191 = (v5623 >> 0x1d)
  t192 = zext<?>(v5632)
  t193 = concat(0x0, (((~(v5649) & ~(v5653)) == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v5665)
  t195 = zext<?>(v5676)
  t196 = zext<?>(v5685)
  t197 = (v5686 << 0x1e)
  t198 = (v5596 | v5696)
  t199 = zext<?>(v5710)
  t200 = zext<?>(v5718)
  t201 = (v4087 >> 0x3c)
  t202 = concat(extract<63:8>(v5726), (extract<7:0>(v5726) + zext<?>(v5735)))
  t203 = zext<?>(v5749)
  t204 = zext<?>(v5758)
  t205 = concat(0x3fffff, ((v5772 == 1) ? 0x1 : 0x0))
  t206 = concat(0x0, ((((~(v5649) & ~(v5653)) == 1) ? 0x1 : 0x0) & ((v5772 == 1) ? 0x1 : 0x0)))
  t207 = concat(0x3fffff, (((~(v5785) & ~(v5789)) == 1) ? 0x1 : 0x0))
  t208 = concat(0x3fffff, ((((~(v5785) & ~(v5789)) == 1) ? 0x1 : 0x0) | ((((~(v5649) & ~(v5653)) == 1) ? 0x1 : 0x0) & ((v5772 == 1) ? 0x1 : 0x0))))
  t209 = (v5800 & v5703)
  t210 = concat(extract<63:8>(v5726), ((extract<7:0>(v5726) + zext<?>(v5735)) - ((((~(v5785) & ~(v5789)) == 1) ? 0x1 : 0x0) | ((((~(v5649) & ~(v5653)) == 1) ? 0x1 : 0x0) & ((v5772 == 1) ? 0x1 : 0x0)))))
  t211 = zext<?>(v5818)
  t212 = (v5819 << 0x3c)
  t213 = (v5802 | v5821)
  t214 = (v5835 | v5167)
  t215 = (v5844 | v5282)
  t216 = (v5887 & v5883)
  t217 = (v5907 >> 0x1b)
  t218 = (v5911 & v5883)
  t219 = (v6043 >> 0x36)
  t220 = (v6058 - v5828)
  t221 = (v6079 * v6071)
  t222 = (v6081 + v5828)
  t223 = (v6345 | v4332)
  t224 = (v6347 | v4252)
  t225 = concat(0x0, ((v6421 == 0) ? 0x1 : 0x0))
  t226 = concat(0x0, (((v6421 == 0) ? 0x1 : 0x0) & 0xbe))
  t227 = zext<?>(v6505)
  t228 = (v6508 * v6384)
  t229 = (v6548 - v6540)
  t230 = (v6558 + v6550)
  t231 = (v6574 + v6568)
  t232 = (v6647 * v6612)
  t233 = (v6226 - v6677)
  t234 = (v6687 * v6689)
  t235 = (v6071 - v6691)
  t236 = (v6691 + v6677)
  t237 = (v6711 + v6707)
  t238 = (v6691 + v6707)
  t239 = (v6679 - v6721)
  t240 = (v6695 - v6743)
  t241 = (v6751 * v6638)
  t242 = (v6721 + v6677)
  t243 = (v6338 - v6771)
  t244 = (v6779 - v6759)
  t245 = (v6713 + v6787)
  t246 = (v6729 - v6787)
  t247 = (v6858 + v4992)
  t248 = (v6894 * v6689)
  t249 = (v6900 + v6896)
  t250 = (v6896 - v6910)
  t251 = (v6922 + v6914)
  t252 = (v6689 * v6936)
  t253 = (v6914 - v6932)
  t254 = (v6936 + v6942)
  t255 = (v6950 * v4524)
  t256 = (v6942 - v6958)
  t257 = (v6970 + v6962)
  t258 = (v6992 + v6984)
  t259 = (v6938 + v3222)
  t260 = (v7006 + v6910)
  t261 = (v7014 + v6932)
  t262 = (v7022 + v6958)
  t263 = (v7054 + v7046)
  t264 = (v7056 + v5097)
  t265 = (v7212 * v7210)
  t266 = (v7218 >> 0x20)
  t267 = (v7227 >> 0x3c)
  t268 = (v7220 >> (zext<64>(extract<7:0>(v7229)) & 0x3f))
  t269 = (v7236 ^ v7214)
  t270 = (v7243 * v7210)
  t271 = (v7250 ^ v7154)
  t272 = concat(extract<63:8>(v7148), 0x0)
  t273 = (v7265 * v7254)
  t274 = (v7271 ^ v7154)
  t275 = (v7273 ^ v7267)
  t276 = (v7287 * v7254)
  t277 = (v7293 - v7289)
  t278 = extract<63:56>(v2048)
  t279 = extract<55:48>(v2048)
  t280 = extract<47:40>(v2048)
  t281 = extract<39:32>(v2048)
  t282 = extract<31:24>(v2048)
  t283 = extract<23:16>(v2048)
  t284 = extract<15:8>(v2048)
  t285 = extract<63:56>(v2050)
  t286 = extract<55:48>(v2050)
  t287 = extract<47:40>(v2050)
  t288 = extract<39:32>(v2050)
  t289 = extract<31:24>(v2050)
  t290 = extract<23:16>(v2050)
  t291 = extract<15:8>(v2050)
  t292 = extract<63:56>(v2054)
  t293 = extract<55:48>(v2054)
  t294 = extract<47:40>(v2054)
  t295 = extract<39:32>(v2054)
  t296 = extract<31:24>(v2054)
  t297 = extract<23:16>(v2054)
  t298 = extract<15:8>(v2054)
  t299 = extract<63:56>(v2058)
  t300 = extract<55:48>(v2058)
  t301 = extract<47:40>(v2058)
  t302 = extract<39:32>(v2058)
  t303 = extract<31:24>(v2058)
  t304 = extract<23:16>(v2058)
  t305 = extract<15:8>(v2058)
  t306 = extract<63:56>(v2056)
  t307 = extract<55:48>(v2056)
  t308 = extract<47:40>(v2056)
  t309 = extract<39:32>(v2056)
  t310 = extract<31:24>(v2056)
  t311 = extract<23:16>(v2056)
  t312 = extract<15:8>(v2056)
  t313 = extract<63:56>(v2051)
  t314 = extract<55:48>(v2051)
  t315 = extract<47:40>(v2051)
  t316 = extract<39:32>(v2051)
  t317 = extract<31:24>(v2051)
  t318 = extract<23:16>(v2051)
  t319 = extract<15:8>(v2051)
  t320 = extract<63:56>(v2053)
  t321 = extract<55:48>(v2053)
  t322 = extract<47:40>(v2053)
  t323 = extract<39:32>(v2053)
  t324 = extract<31:24>(v2053)
  t325 = extract<23:16>(v2053)
  t326 = extract<15:8>(v2053)
  t327 = extract<63:56>(v2055)
  t328 = extract<55:48>(v2055)
  t329 = extract<47:40>(v2055)
  t330 = extract<39:32>(v2055)
  t331 = extract<31:24>(v2055)
  t332 = extract<23:16>(v2055)
  t333 = extract<15:8>(v2055)
  t334 = extract<63:56>(v2057)
  t335 = extract<55:48>(v2057)
  t336 = extract<47:40>(v2057)
  t337 = extract<39:32>(v2057)
  t338 = extract<31:24>(v2057)
  t339 = extract<23:16>(v2057)
  t340 = extract<15:8>(v2057)
  t341 = extract<63:56>(v2403)
  t342 = extract<55:48>(v2403)
  t343 = extract<47:40>(v2403)
  t344 = extract<39:32>(v2403)
  t345 = extract<31:24>(v2403)
  t346 = extract<23:16>(v2403)
  t347 = extract<15:8>(v2403)
  t348 = extract<63:56>(v2059)
  t349 = extract<55:48>(v2059)
  t350 = extract<47:40>(v2059)
  t351 = extract<39:32>(v2059)
  t352 = extract<31:24>(v2059)
  t353 = extract<23:16>(v2059)
  t354 = extract<15:8>(v2059)
  t355 = extract<63:56>(v2049)
  t356 = extract<55:48>(v2049)
  t357 = extract<47:40>(v2049)
  t358 = extract<39:32>(v2049)
  t359 = extract<31:24>(v2049)
  t360 = extract<23:16>(v2049)
  t361 = extract<15:8>(v2049)
  t362 = (v3604 - v3611)
  t363 = (extract<31:0>(v3630) & extract<31:0>(v3553))
  t364 = extract<63:56>(v3677)
  t365 = extract<55:48>(v3677)
  t366 = extract<47:40>(v3677)
  t367 = extract<39:32>(v3677)
  t368 = extract<31:24>(v3676)
  t369 = extract<23:16>(v3676)
  t370 = extract<15:8>(v3676)
  t371 = extract<63:56>(v4252)
  t372 = extract<55:48>(v4252)
  t373 = extract<47:40>(v4252)
  t374 = extract<39:32>(v4252)
  t375 = extract<31:24>(v4252)
  t376 = extract<23:16>(v4252)
  t377 = extract<15:8>(v4252)
  t378 = extract<63:56>(v4332)
  t379 = extract<55:48>(v4332)
  t380 = extract<47:40>(v4332)
  t381 = extract<39:32>(v4332)
  t382 = extract<31:24>(v4332)
  t383 = extract<23:16>(v4332)
  t384 = extract<15:8>(v4332)
  t385 = extract<63:56>(v4372)
  t386 = extract<55:48>(v4372)
  t387 = extract<47:40>(v4372)
  t388 = extract<39:32>(v4372)
  t389 = extract<31:24>(v4372)
  t390 = extract<23:16>(v4372)
  t391 = extract<15:8>(v4372)
  t392 = (extract<31:0>(v4481) & 0x1)
  t393 = extract<63:56>(v4524)
  t394 = extract<55:48>(v4524)
  t395 = extract<47:40>(v4524)
  t396 = extract<39:32>(v4524)
  t397 = extract<31:24>(v4523)
  t398 = extract<23:16>(v4523)
  t399 = extract<15:8>(v4523)
  t400 = extract<63:56>(v4645)
  t401 = extract<55:48>(v4645)
  t402 = extract<47:40>(v4645)
  t403 = extract<39:32>(v4645)
  t404 = extract<31:24>(v4645)
  t405 = extract<23:16>(v4645)
  t406 = extract<15:8>(v4645)
  t407 = (v4911 - v4918)
  t408 = extract<63:56>(v4992)
  t409 = extract<55:48>(v4992)
  t410 = extract<47:40>(v4992)
  t411 = extract<39:32>(v4992)
  t412 = extract<31:24>(v4992)
  t413 = extract<23:16>(v4992)
  t414 = extract<15:8>(v4992)
  t415 = extract<63:56>(v5097)
  t416 = extract<55:48>(v5097)
  t417 = extract<47:40>(v5097)
  t418 = extract<39:32>(v5097)
  t419 = extract<31:24>(v5097)
  t420 = extract<23:16>(v5097)
  t421 = extract<15:8>(v5097)
  t422 = extract<63:56>(v5118)
  t423 = extract<55:48>(v5118)
  t424 = extract<47:40>(v5118)
  t425 = extract<39:32>(v5118)
  t426 = extract<31:24>(v5118)
  t427 = extract<23:16>(v5118)
  t428 = extract<15:8>(v5118)
  t429 = extract<63:56>(v5209)
  t430 = extract<55:48>(v5209)
  t431 = extract<47:40>(v5209)
  t432 = extract<39:32>(v5209)
  t433 = extract<31:24>(v5209)
  t434 = extract<23:16>(v5209)
  t435 = extract<15:8>(v5209)
  t436 = extract<63:56>(v5282)
  t437 = extract<55:48>(v5282)
  t438 = extract<47:40>(v5282)
  t439 = extract<39:32>(v5282)
  t440 = extract<31:24>(v5282)
  t441 = extract<23:16>(v5282)
  t442 = extract<15:8>(v5282)
  t443 = extract<63:56>(v5390)
  t444 = extract<55:48>(v5390)
  t445 = extract<47:40>(v5390)
  t446 = extract<39:32>(v5390)
  t447 = extract<31:24>(v5390)
  t448 = extract<23:16>(v5390)
  t449 = extract<15:8>(v5390)
  t450 = extract<63:56>(v5505)
  t451 = extract<55:48>(v5505)
  t452 = extract<47:40>(v5505)
  t453 = extract<39:32>(v5505)
  t454 = extract<31:24>(v5505)
  t455 = extract<23:16>(v5505)
  t456 = extract<15:8>(v5505)
  t457 = extract<31:0>(v4087)
  t458 = (v5526 & 0x3fffffff)
  t459 = (v5537 & 0x1476089e)
  t460 = (v5540 + v5540)
  t461 = extract<31:0>((0x3476089e + v4087))
  t462 = (v5557 & 0x3fffffff)
  t463 = -(v5548)
  t464 = (v5568 + extract<31:0>(v4087))
  t465 = (v5577 + 0x3476089e)
  t466 = (v5586 & 0x3fffffff)
  t467 = extract<31:0>(v5605)
  t468 = (v5612 & 0x3fffffff)
  t469 = (extract<31:0>(v5625) & 0x3bacc7fd)
  t470 = (v5595 - v5560)
  t471 = (v5560 - v5529)
  t472 = ((extract<31:0>(v5605) + 0x1dd663fe) + zext<?>(v5659))
  t473 = (v5665 - v5632)
  t474 = (v5676 - extract<31:0>(v5655))
  t475 = (v5685 & 0x3fffffff)
  t476 = (v5665 & 0x3fffffff)
  t477 = (v5718 - v5615)
  t478 = (v5632 + extract<31:0>(v5655))
  t479 = -(v5749)
  t480 = (v5758 & 0x3fffffff)
  t481 = (v5710 - v5718)
  t482 = ((extract<7:0>(v5726) + zext<?>(v5735)) - ((((~(v5785) & ~(v5789)) == 1) ? 0x1 : 0x0) | ((((~(v5649) & ~(v5653)) == 1) ? 0x1 : 0x0) & ((v5772 == 1) ? 0x1 : 0x0))))
  t483 = zext<?>(v5817)
  t484 = extract<63:56>(v5865)
  t485 = extract<55:48>(v5865)
  t486 = extract<47:40>(v5865)
  t487 = extract<39:32>(v5865)
  t488 = extract<31:24>(v5865)
  t489 = extract<23:16>(v5865)
  t490 = extract<15:8>(v5865)
  t491 = extract<63:56>(v5828)
  t492 = extract<55:48>(v5828)
  t493 = extract<47:40>(v5828)
  t494 = extract<39:32>(v5828)
  t495 = extract<31:24>(v5828)
  t496 = extract<23:16>(v5828)
  t497 = extract<15:8>(v5828)
  t498 = extract<63:56>(v6085)
  t499 = extract<55:48>(v6085)
  t500 = extract<47:40>(v6085)
  t501 = extract<39:32>(v6085)
  t502 = extract<31:24>(v6085)
  t503 = extract<23:16>(v6085)
  t504 = extract<15:8>(v6085)
  t505 = extract<63:56>(v6423)
  t506 = extract<55:48>(v6423)
  t507 = extract<47:40>(v6423)
  t508 = extract<39:32>(v6423)
  t509 = extract<31:24>(v6423)
  t510 = extract<23:16>(v6423)
  t511 = extract<15:8>(v6423)
  t512 = extract<63:56>(v6436)
  t513 = extract<55:48>(v6436)
  t514 = extract<47:40>(v6436)
  t515 = extract<39:32>(v6436)
  t516 = extract<31:24>(v6436)
  t517 = extract<23:16>(v6436)
  t518 = extract<15:8>(v6436)
  t519 = extract<63:56>(v6449)
  t520 = extract<55:48>(v6449)
  t521 = extract<47:40>(v6449)
  t522 = extract<39:32>(v6449)
  t523 = extract<31:24>(v6449)
  t524 = extract<23:16>(v6449)
  t525 = extract<15:8>(v6449)
  t526 = extract<63:56>(v6462)
  t527 = extract<55:48>(v6462)
  t528 = extract<47:40>(v6462)
  t529 = extract<39:32>(v6462)
  t530 = extract<31:24>(v6462)
  t531 = extract<23:16>(v6462)
  t532 = extract<15:8>(v6462)
  t533 = (((v6421 == 0) ? 0x1 : 0x0) & 0xbe)
  t534 = zext<?>(v6504)
  t535 = extract<63:56>(v6519)
  t536 = extract<55:48>(v6519)
  t537 = extract<47:40>(v6519)
  t538 = extract<39:32>(v6519)
  t539 = extract<31:24>(v6519)
  t540 = extract<23:16>(v6519)
  t541 = extract<15:8>(v6519)
  t542 = extract<63:56>(v6582)
  t543 = extract<55:48>(v6582)
  t544 = extract<47:40>(v6582)
  t545 = extract<39:32>(v6582)
  t546 = extract<31:24>(v6582)
  t547 = extract<23:16>(v6582)
  t548 = extract<15:8>(v6582)
  t549 = extract<63:56>(v6658)
  t550 = extract<55:48>(v6658)
  t551 = extract<47:40>(v6658)
  t552 = extract<39:32>(v6658)
  t553 = extract<31:24>(v6658)
  t554 = extract<23:16>(v6658)
  t555 = extract<15:8>(v6658)
  t556 = extract<63:56>(v6837)
  t557 = extract<55:48>(v6837)
  t558 = extract<47:40>(v6837)
  t559 = extract<39:32>(v6837)
  t560 = extract<31:24>(v6837)
  t561 = extract<23:16>(v6837)
  t562 = extract<15:8>(v6837)
  t563 = extract<63:56>(v6866)
  t564 = extract<55:48>(v6866)
  t565 = extract<47:40>(v6866)
  t566 = extract<39:32>(v6866)
  t567 = extract<31:24>(v6866)
  t568 = extract<23:16>(v6866)
  t569 = extract<15:8>(v6866)
  t570 = extract<63:56>(v7118)
  t571 = extract<55:48>(v7118)
  t572 = extract<47:40>(v7118)
  t573 = extract<39:32>(v7118)
  t574 = extract<31:24>(v7118)
  t575 = extract<23:16>(v7118)
  t576 = extract<15:8>(v7118)
  t577 = extract<63:56>(v7148)
  t578 = extract<55:48>(v7148)
  t579 = extract<47:40>(v7148)
  t580 = extract<39:32>(v7148)
  t581 = extract<31:24>(v7148)
  t582 = extract<23:16>(v7148)
  t583 = extract<15:8>(v7148)
  t584 = extract<7:0>(v7289)
  t585 = (0x2 * extract<7:0>(v7289))
  t586 = (0x3 * extract<7:0>(v7289))
  t587 = (0x4 * extract<7:0>(v7289))
  t588 = (0x5 * extract<7:0>(v7289))
  t589 = (0x6 * extract<7:0>(v7289))
  t590 = (0x7 * extract<7:0>(v7289))
  t591 = (0x8 * extract<7:0>(v7289))
  t592 = (0x9 * extract<7:0>(v7289))
  t593 = (0xa * extract<7:0>(v7289))
  t594 = (0xb * extract<7:0>(v7289))
  t595 = (0xc * extract<7:0>(v7289))
  t596 = (0xd * extract<7:0>(v7289))
  t597 = (0xe * extract<7:0>(v7289))
  t598 = (0xf * extract<7:0>(v7289))
  t599 = (0x10 * extract<7:0>(v7289))
  t600 = (0x11 * extract<7:0>(v7289))
  t601 = (0x12 * extract<7:0>(v7289))
  t602 = (0x13 * extract<7:0>(v7289))
  t603 = (0x14 * extract<7:0>(v7289))
  t604 = (0x15 * extract<7:0>(v7289))
  t605 = (0x16 * extract<7:0>(v7289))
  t606 = (0x17 * extract<7:0>(v7289))
  t607 = (0x18 * extract<7:0>(v7289))
  t608 = (0x19 * extract<7:0>(v7289))
  t609 = (0x1a * extract<7:0>(v7289))
  t610 = (0x1b * extract<7:0>(v7289))
  t611 = (0x1c * extract<7:0>(v7289))
  t612 = (0x1d * extract<7:0>(v7289))
  t613 = (0x1e * extract<7:0>(v7289))
  t614 = (0x1f * extract<7:0>(v7289))
  t615 = (0x20 * extract<7:0>(v7289))
  t616 = (0x21 * extract<7:0>(v7289))
  t617 = (0x22 * extract<7:0>(v7289))
  t618 = (0x23 * extract<7:0>(v7289))
  t619 = (0x24 * extract<7:0>(v7289))
  t620 = (0x25 * extract<7:0>(v7289))
  t621 = (0x26 * extract<7:0>(v7289))
  t622 = (0x27 * extract<7:0>(v7289))
  t623 = (0x28 * extract<7:0>(v7289))
  t624 = (0x29 * extract<7:0>(v7289))
  t625 = (0x2a * extract<7:0>(v7289))
  t626 = (0x2b * extract<7:0>(v7289))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426942ce: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a6e107: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x140a6e10c: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x140a6e14d: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140a6e177: imul r10, rdx
    r10 = v2884;

    // 0x140a6e1bf: imul rcx, rax
    rcx = v2956;

    // 0x140a6e1c3: mov r11, rax
    r11 = v2927;

    // 0x140a6e1f1: mov r14, rax
    r14 = v3017;

    // 0x140a6e201: mov rax, rbx
    rax = v2792;

    // 0x140a6e226: add r10, r8
    r10 = v3081;

    // 0x140a6e25b: imul rcx, rdx
    rcx = v3136;

    // 0x140a6e27f: imul rdi, r11
    rdi = v3175;

    // 0x140a6e2a3: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140a6e2ca: mov rbx, rdi
    rbx = v3257;

    // 0x140a6e2d7: mov r10, rsi
    r10 = v2790;

    // 0x140a6e2da: xor r10, rdi
    r10 = t1;

    // 0x140a6e2dd: imul r10, rdi
    r10 = t2;

    // 0x140a6e2e1: mov rcx, r10
    rcx = v3278;

    // 0x140a6e2e4: shr rcx, 0x3c
    rcx = t3;

    // 0x140a6e2e8: mov r8, r10
    r8 = v3278;

    // 0x140a6e2eb: shr r8, 0x20
    r8 = t4;

    // 0x140a6e2ef: shr r8, cl
    r8 = t5;

    // 0x140a6e2f2: add rbx, r9
    rbx = v3265;

    // 0x140a6e2fd: xor r8, r10
    r8 = t6;

    // 0x140a6e300: imul r8, rdi
    r8 = t7;

    // 0x140a6e30e: mov r9, rsi
    r9 = v2790;

    // 0x140a6e311: xor r9, rdi
    r9 = t8;

    // 0x140a6e314: imul r9, rdi
    r9 = t9;

    // 0x140a6e318: mov rcx, r9
    rcx = v3348;

    // 0x140a6e31b: shr rcx, 0x3c
    rcx = t10;

    // 0x140a6e31f: mov r10, r9
    r10 = v3348;

    // 0x140a6e322: shr r10, 0x20
    r10 = t11;

    // 0x140a6e326: shr r10, cl
    r10 = t12;

    // 0x140a6e329: xor r10, r9
    r10 = t13;

    // 0x140a6e32c: imul r10, rdi
    r10 = t14;

    // 0x140a6e330: xor r10, r8
    r10 = t15;

    // 0x140a6e33d: add rdi, r10
    rdi = t16;

    // 0x140a6e34a: mov r10, rsi
    r10 = v2790;

    // 0x140a6e34d: xor r10, r9
    r10 = t17;

    // 0x140a6e350: imul r10, r9
    r10 = t18;

    // 0x140a6e354: mov rcx, r10
    rcx = v3416;

    // 0x140a6e357: shr rcx, 0x3c
    rcx = t19;

    // 0x140a6e35b: mov rbx, r10
    rbx = v3416;

    // 0x140a6e35e: shr rbx, 0x20
    rbx = t20;

    // 0x140a6e362: shr rbx, cl
    rbx = t21;

    // 0x140a6e365: xor rbx, r10
    rbx = t22;

    // 0x140a6e368: imul rbx, r9
    rbx = t23;

    // 0x140a6e36c: xor rbx, r8
    rbx = t24;

    // 0x140a6e379: mov r10, rsi
    r10 = v2790;

    // 0x140a6e37c: xor r10, r9
    r10 = t25;

    // 0x140a6e37f: imul r10, r9
    r10 = t26;

    // 0x140a6e383: mov rcx, r10
    rcx = v3474;

    // 0x140a6e386: shr rcx, 0x3c
    rcx = t27;

    // 0x140a6e38a: mov r15, r10
    r15 = v3474;

    // 0x140a6e38d: shr r15, 0x20
    r15 = t28;

    // 0x140a6e391: shr r15, cl
    r15 = t29;

    // 0x140a6e39e: xor rcx, rbx
    rcx = t30;

    // 0x140a6e3a1: xor r15, r10
    r15 = t31;

    // 0x140a6e3a4: imul r15, r9
    r15 = t32;

    // 0x140a6e3a8: xor r15, r8
    r15 = t33;

    // 0x140a6e3b5: xor r9, r15
    r9 = t34;

    // 0x140a6e3ba: or r9, rcx
    r9 = t35;

    // 0x140a6e3bd: sete bl
    rbx = t36;

    // 0x140a6e3ca: xor rsi, r9
    rsi = t37;

    // 0x140a6e3cd: imul rsi, r9
    rsi = t38;

    // 0x140a6e3d1: mov rcx, rsi
    rcx = v3564;

    // 0x140a6e3d4: shr rcx, 0x3c
    rcx = t39;

    // 0x140a6e3d8: mov r10, rsi
    r10 = v3564;

    // 0x140a6e3db: shr r10, 0x20
    r10 = t40;

    // 0x140a6e3df: shr r10, cl
    r10 = t41;

    // 0x140a6e3e2: xor r10, rsi
    r10 = t42;

    // 0x140a6e3e5: imul r10, r9
    r10 = t43;

    // 0x140a6e3e9: xor r10, r8
    r10 = t44;

    // 0x140a6e3fb: sete sil
    rsi = t45;

    // 0x140a6e3ff: mov r10, rsi
    r10 = v3628;

    // 0x140a6e402: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140a6e414: mov r9, rcx
    r9 = v3632;

    // 0x140a6e417: mov r13, rcx
    r13 = v3632;

    // 0x140a6e41a: xor r9, rsi
    r9 = v3634;

    // 0x140a6e421: mov rcx, r9
    rcx = v3647;

    // 0x140a6e428: mov r8, r9
    r8 = v3647;

    // 0x140a6e432: and r10d, ebx
    r10 = t46;

    // 0x140a6e435: mov r14, r10
    r14 = v3677;

    // 0x140a6e444: mov r9, r13
    r9 = v3638;

    // 0x140a6e451: xor r9, r10
    r9 = v3710;

    // 0x140a6e458: mov rcx, r9
    rcx = v3719;

    // 0x140a6e45f: mov rsi, r9
    rsi = v3719;

    // 0x140a6e480: mov r8, r13
    r8 = v3638;

    // 0x140a6e48d: xor r8, r10
    r8 = v3777;

    // 0x140a6e494: mov rcx, r8
    rcx = v3786;

    // 0x140a6e49b: mov rbx, r8
    rbx = v3786;

    // 0x140a6e4bc: imul rdi, r14
    rdi = t47;

    // 0x140a6e4ce: sub r8, rdi
    r8 = t48;

    // 0x140a6e4da: imul r8, r10
    r8 = v3857;

    // 0x140a6e4e6: mov rdx, r13
    rdx = v3638;

    // 0x140a6e4f8: xor rdx, r9
    rdx = v3911;

    // 0x140a6e4ff: mov rcx, rdx
    rcx = v3920;

    // 0x140a6e506: mov r10, rdx
    r10 = v3920;

    // 0x140a6e534: mov rbx, rdx
    rbx = v3983;

    // 0x140a6e53c: mov rdx, r13
    rdx = v3638;

    // 0x140a6e549: xor rdx, r9
    rdx = v4005;

    // 0x140a6e550: mov rcx, rdx
    rcx = v4014;

    // 0x140a6e557: mov r10, rdx
    r10 = v4014;

    // 0x140a6e55e: shr r10, cl
    r10 = v4029;

    // 0x140a6e56b: add r8, rdi
    r8 = t49;

    // 0x140a6e56e: sub r10, r8
    r10 = t50;

    // 0x140a6e57b: add rsi, r10
    rsi = t51;

    // 0x140a6e57e: mov rbp, qword ptr [r12 + 0x88]
    rbp = v2058;

    // 0x140a6e590: mov r10, rbp
    r10 = v4087;

    // 0x140a6e593: xor r10, r9
    r10 = t52;

    // 0x140a6e596: imul r10, r9
    r10 = t53;

    // 0x140a6e59a: mov rcx, r10
    rcx = v4100;

    // 0x140a6e59d: shr rcx, 0x3c
    rcx = t54;

    // 0x140a6e5a1: mov rdi, r10
    rdi = v4100;

    // 0x140a6e5a4: shr rdi, 0x20
    rdi = t55;

    // 0x140a6e5a8: shr rdi, cl
    rdi = t56;

    // 0x140a6e5af: add rsi, r8
    rsi = v4061;

    // 0x140a6e5b2: xor rdi, r10
    rdi = t57;

    // 0x140a6e5b5: imul rdi, r9
    rdi = t58;

    // 0x140a6e5c3: mov r9, rbp
    r9 = v4087;

    // 0x140a6e5c6: xor r9, r8
    r9 = t59;

    // 0x140a6e5c9: imul r9, r8
    r9 = t60;

    // 0x140a6e5cd: mov rcx, r9
    rcx = v4163;

    // 0x140a6e5d0: shr rcx, 0x3c
    rcx = t61;

    // 0x140a6e5d4: mov r10, r9
    r10 = v4163;

    // 0x140a6e5d7: shr r10, 0x20
    r10 = t62;

    // 0x140a6e5db: shr r10, cl
    r10 = t63;

    // 0x140a6e5de: xor r10, r9
    r10 = t64;

    // 0x140a6e5e1: imul r10, r8
    r10 = t65;

    // 0x140a6e5e5: xor rdi, r10
    rdi = t66;

    // 0x140a6e5f2: mov rbx, rbp
    rbx = v4087;

    // 0x140a6e5f5: xor rbx, r9
    rbx = t67;

    // 0x140a6e5f8: imul rbx, r9
    rbx = t68;

    // 0x140a6e5fc: mov rcx, rbx
    rcx = v4221;

    // 0x140a6e5ff: shr rcx, 0x3c
    rcx = t69;

    // 0x140a6e603: mov r8, rbx
    r8 = v4221;

    // 0x140a6e606: shr r8, 0x20
    r8 = t70;

    // 0x140a6e60a: shr r8, cl
    r8 = t71;

    // 0x140a6e617: xor rcx, rdi
    rcx = t72;

    // 0x140a6e61a: mov r15, rcx
    r15 = v4252;

    // 0x140a6e625: xor r8, rbx
    r8 = t73;

    // 0x140a6e628: imul r8, r9
    r8 = t74;

    // 0x140a6e62c: xor r8, r10
    r8 = t75;

    // 0x140a6e639: mov r9, rbp
    r9 = v4087;

    // 0x140a6e63c: xor r9, rdi
    r9 = t76;

    // 0x140a6e63f: imul r9, rdi
    r9 = t77;

    // 0x140a6e643: mov rcx, r9
    rcx = v4301;

    // 0x140a6e646: shr rcx, 0x3c
    rcx = t78;

    // 0x140a6e64a: mov rbx, r9
    rbx = v4301;

    // 0x140a6e64d: shr rbx, 0x20
    rbx = t79;

    // 0x140a6e651: shr rbx, cl
    rbx = t80;

    // 0x140a6e65e: xor rcx, r8
    rcx = t81;

    // 0x140a6e661: mov r8, rcx
    r8 = v4332;

    // 0x140a6e66c: xor rbx, r9
    rbx = t82;

    // 0x140a6e66f: imul rbx, rdi
    rbx = t83;

    // 0x140a6e673: xor rbx, r10
    rbx = t84;

    // 0x140a6e680: xor rcx, rbx
    rcx = t85;

    // 0x140a6e683: mov r9, rcx
    r9 = v4372;

    // 0x140a6e697: mov rdx, r11
    rdx = v2968;

    // 0x140a6e69e: mov r11, rax
    r11 = v3030;

    // 0x140a6e6b0: sub rdi, rsi
    rdi = t86;

    // 0x140a6e6bb: imul rdi, rcx
    rdi = v4431;

    // 0x140a6e6bf: mov rcx, r8
    rcx = v4339;

    // 0x140a6e6c2: or rcx, r15
    rcx = t87;

    // 0x140a6e6c8: or rcx, r9
    rcx = t88;

    // 0x140a6e6cb: sete r8b
    r8 = t89;

    // 0x140a6e6cf: mov r15, r8
    r15 = v4479;

    // 0x140a6e6dc: mov rbx, rbp
    rbx = v4087;

    // 0x140a6e6df: xor rbx, r9
    rbx = t90;

    // 0x140a6e6e2: imul rbx, r9
    rbx = t91;

    // 0x140a6e6e6: mov rcx, rbx
    rcx = v4494;

    // 0x140a6e6e9: shr rcx, 0x3c
    rcx = t92;

    // 0x140a6e6ed: mov r8, rbx
    r8 = v4494;

    // 0x140a6e6f0: shr r8, 0x20
    r8 = t93;

    // 0x140a6e6f4: shr r8, cl
    r8 = t94;

    // 0x140a6e6f7: and r15d, edx
    r15 = t95;

    // 0x140a6e6fa: mov r14, r15
    r14 = v4524;

    // 0x140a6e702: xor r8, rbx
    r8 = t96;

    // 0x140a6e705: imul r8, r9
    r8 = t97;

    // 0x140a6e709: xor r8, r10
    r8 = t98;

    // 0x140a6e70c: sub r8, rsi
    r8 = t99;

    // 0x140a6e70f: sub r8, rdi
    r8 = t100;

    // 0x140a6e712: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140a6e724: mov rbx, rax
    rbx = v4578;

    // 0x140a6e727: xor rbx, r9
    rbx = t101;

    // 0x140a6e72a: imul rbx, r9
    rbx = t102;

    // 0x140a6e72e: mov rcx, rbx
    rcx = v4591;

    // 0x140a6e731: shr rcx, 0x3c
    rcx = t103;

    // 0x140a6e735: mov r10, rbx
    r10 = v4591;

    // 0x140a6e738: shr r10, 0x20
    r10 = t104;

    // 0x140a6e73c: shr r10, cl
    r10 = t105;

    // 0x140a6e749: add rdx, r8
    rdx = t106;

    // 0x140a6e74c: xor r10, rbx
    r10 = t107;

    // 0x140a6e74f: imul r10, r9
    r10 = t108;

    // 0x140a6e75d: mov r9, rax
    r9 = v4578;

    // 0x140a6e760: mov r13, rax
    r13 = v4578;

    // 0x140a6e763: xor r9, r8
    r9 = t109;

    // 0x140a6e766: imul r9, r8
    r9 = t110;

    // 0x140a6e76a: mov rcx, r9
    rcx = v4654;

    // 0x140a6e76d: shr rcx, 0x3c
    rcx = t111;

    // 0x140a6e771: mov r15, r9
    r15 = v4654;

    // 0x140a6e774: shr r15, 0x20
    r15 = t112;

    // 0x140a6e778: shr r15, cl
    r15 = t113;

    // 0x140a6e77b: xor r15, r9
    r15 = t114;

    // 0x140a6e77e: imul r15, r8
    r15 = t115;

    // 0x140a6e782: xor r15, r10
    r15 = t116;

    // 0x140a6e78f: xor rbx, r15
    rbx = t117;

    // 0x140a6e79c: mov r9, rax
    r9 = v4578;

    // 0x140a6e79f: xor r9, r8
    r9 = t118;

    // 0x140a6e7a2: imul r9, r8
    r9 = t119;

    // 0x140a6e7a6: mov rcx, r9
    rcx = v4721;

    // 0x140a6e7a9: shr rcx, 0x3c
    rcx = t120;

    // 0x140a6e7ad: mov r15, r9
    r15 = v4721;

    // 0x140a6e7b0: shr r15, 0x20
    r15 = t121;

    // 0x140a6e7b4: shr r15, cl
    r15 = t122;

    // 0x140a6e7b7: xor r15, r9
    r15 = t123;

    // 0x140a6e7ba: imul r15, r8
    r15 = t124;

    // 0x140a6e7be: xor r15, r10
    r15 = t125;

    // 0x140a6e7cb: xor rcx, r15
    rcx = t126;

    // 0x140a6e7ce: imul rdx, r14
    rdx = t127;

    // 0x140a6e7d5: mov r11, qword ptr [rsp + 0x18]
    r11 = v3019;

    // 0x140a6e7dd: lea r9, [rdi + rdx]
    r9 = t128;

    // 0x140a6e7e1: add r9, rsi
    r9 = t129;

    // 0x140a6e7ee: sub r8, r9
    r8 = t130;

    // 0x140a6e7fe: or rcx, rbx
    rcx = t131;

    // 0x140a6e801: sete bl
    rbx = t132;

    // 0x140a6e80e: mov r14, r12
    r14 = v2673;

    // 0x140a6e811: mov r12, r13
    r12 = v4645;

    // 0x140a6e814: mov rax, r13
    rax = v4645;

    // 0x140a6e81c: xor r12, r15
    r12 = t133;

    // 0x140a6e81f: imul r12, r15
    r12 = t134;

    // 0x140a6e823: mov rcx, r12
    rcx = v4864;

    // 0x140a6e826: shr rcx, 0x3c
    rcx = t135;

    // 0x140a6e82a: mov r13, r12
    r13 = v4864;

    // 0x140a6e82d: shr r13, 0x20
    r13 = t136;

    // 0x140a6e831: shr r13, cl
    r13 = t137;

    // 0x140a6e834: and bl, r11b
    rbx = t138;

    // 0x140a6e837: xor r13, r12
    r13 = t139;

    // 0x140a6e83a: imul r13, r15
    r13 = t140;

    // 0x140a6e83e: xor r13, r10
    r13 = t141;

    // 0x140a6e854: sete r11b
    r11 = t142;

    // 0x140a6e85e: mov r12, r11
    r12 = v4934;

    // 0x140a6e86b: xor rax, r11
    rax = t143;

    // 0x140a6e86e: imul rax, r11
    rax = t144;

    // 0x140a6e872: mov rcx, rax
    rcx = v4952;

    // 0x140a6e875: shr rcx, 0x3c
    rcx = t145;

    // 0x140a6e879: mov r15, rax
    r15 = v4952;

    // 0x140a6e87c: shr r15, 0x20
    r15 = t146;

    // 0x140a6e880: shr r15, cl
    r15 = t147;

    // 0x140a6e883: xor r15, rax
    r15 = t148;

    // 0x140a6e886: imul r15, r11
    r15 = t149;

    // 0x140a6e88a: xor r15, r10
    r15 = t150;

    // 0x140a6e895: mov rcx, r15
    rcx = v4992;

    // 0x140a6e898: sub rcx, rsi
    rcx = t151;

    // 0x140a6e89b: sub rcx, rdi
    rcx = t152;

    // 0x140a6e89e: sub rcx, rdx
    rcx = t153;

    // 0x140a6e8a1: sub rcx, r8
    rcx = v5028;

    // 0x140a6e8ae: add rax, rcx
    rax = t154;

    // 0x140a6e8b1: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x140a6e8bc: add r9, rcx
    r9 = t155;

    // 0x140a6e8bf: add r9, r8
    r9 = v5067;

    // 0x140a6e8cc: add rcx, r9
    rcx = t156;

    // 0x140a6e8d3: add rcx, rax
    rcx = v5085;

    // 0x140a6e8db: mov r9, qword ptr [r14 + 8]
    r9 = v2048;

    // 0x140a6e8df: mov rcx, qword ptr [r14 + 0xf8]
    rcx = v2053;

    // 0x140a6e8ee: sub r9, rcx
    r9 = t157;

    // 0x140a6e8f1: mov r13, qword ptr [rsp + 0x40]
    r13 = v3677;

    // 0x140a6e8f6: mov rsi, r13
    rsi = v5139;

    // 0x140a6e8f9: imul rsi, r9
    rsi = t158;

    // 0x140a6e8fd: mov rax, qword ptr [r14 + 0x150]
    rax = v2403;

    // 0x140a6e904: mov r10, r14
    r10 = v4840;

    // 0x140a6e907: add rcx, rsi
    rcx = t159;

    // 0x140a6e90a: sub rax, rcx
    rax = t160;

    // 0x140a6e90d: mov rdx, qword ptr [rsp + 0x48]
    rdx = v3865;

    // 0x140a6e912: imul rax, rdx
    rax = v5159;

    // 0x140a6e916: add rsi, rax
    rsi = t161;

    // 0x140a6e919: sub r9, rsi
    r9 = t162;

    // 0x140a6e933: mov rdi, qword ptr [r14 + 0x120]
    rdi = v2057;

    // 0x140a6e942: sub rdi, rcx
    rdi = t163;

    // 0x140a6e945: mov rsi, qword ptr [rsp + 0x68]
    rsi = v2852;

    // 0x140a6e94a: sub rsi, rcx
    rsi = t164;

    // 0x140a6e94d: add rcx, rax
    rcx = t165;

    // 0x140a6e950: sub rdi, rax
    rdi = t166;

    // 0x140a6e953: add rsi, r8
    rsi = t167;

    // 0x140a6e956: sub rsi, rax
    rsi = t168;

    // 0x140a6e959: mov r14, qword ptr [rsp + 0x38]
    r14 = v3983;

    // 0x140a6e95e: mov rax, r14
    rax = v5272;

    // 0x140a6e965: mov r8, qword ptr [rsp + 0x50]
    r8 = v4524;

    // 0x140a6e96a: or r8, qword ptr [rsp + 0x60]
    r8 = t169;

    // 0x140a6e974: sub rdi, rax
    rdi = v5248;

    // 0x140a6e977: imul rdi, r8
    rdi = t170;

    // 0x140a6e97b: sub rsi, rax
    rsi = v5264;

    // 0x140a6e97e: add rax, rdi
    rax = v5308;

    // 0x140a6e981: sub rsi, rdi
    rsi = t171;

    // 0x140a6e984: add rcx, rax
    rcx = t172;

    // 0x140a6e987: sub r9, rax
    r9 = t173;

    // 0x140a6e994: add rsi, rax
    rsi = t174;

    // 0x140a6e997: mov r15, qword ptr [rsp + 0x28]
    r15 = v4812;

    // 0x140a6e9a0: add rcx, rsi
    rcx = v5336;

    // 0x140a6e9a3: sub r9, rsi
    r9 = v5344;

    // 0x140a6e9a6: mov r11, r12
    r11 = v4941;

    // 0x140a6e9ad: add r9, rcx
    r9 = v5368;

    // 0x140a6e9c0: mov rsi, qword ptr [r10 + 0x30]
    rsi = v2050;

    // 0x140a6e9c4: mov rax, qword ptr [r10 + 0x100]
    rax = v2055;

    // 0x140a6e9cb: sub rsi, rax
    rsi = t175;

    // 0x140a6e9e6: mov rdi, qword ptr [rsp + 0x20]
    rdi = v2987;

    // 0x140a6e9eb: or rdi, rcx
    rdi = v5463;

    // 0x140a6e9ee: or rdi, r12
    rdi = v5465;

    // 0x140a6e9fb: imul rsi, rdi
    rsi = v5424;

    // 0x140a6e9ff: add rsi, rax
    rsi = t176;

    // 0x140a6ea0f: mov r9d, ebp
    r9 = t177;

    // 0x140a6ea12: and r9d, ecx
    r9 = t178;

    // 0x140a6ea15: mov eax, ebp
    rax = t179;

    // 0x140a6ea17: and eax, 0x1476089e
    rax = t180;

    // 0x140a6ea1c: add eax, eax
    rax = t181;

    // 0x140a6ea1e: lea r10d, [rbp + 0x3476089e]
    r10 = t182;

    // 0x140a6ea25: and r10d, ecx
    r10 = t183;

    // 0x140a6ea28: neg eax
    rax = t184;

    // 0x140a6ea2a: add eax, ebp
    rax = t185;

    // 0x140a6ea2c: add eax, 0x3476089e
    rax = t186;

    // 0x140a6ea31: and eax, ecx
    rax = t187;

    // 0x140a6ea33: mov rsi, rbp
    rsi = v4087;

    // 0x140a6ea36: shr rsi, 0x1e
    rsi = t188;

    // 0x140a6ea3a: mov ebx, esi
    rbx = t189;

    // 0x140a6ea3c: and ebx, ecx
    rbx = t190;

    // 0x140a6ea3e: mov r8, rbp
    r8 = v4087;

    // 0x140a6ea41: shr r8, 0x1d
    r8 = t191;

    // 0x140a6ea45: and r8d, 0x3bacc7fd
    r8 = t192;

    // 0x140a6ea51: seta dil
    rdi = t193;

    // 0x140a6ea58: adc esi, 0x1dd663fe
    rsi = t194;

    // 0x140a6ea5e: mov r9d, esi
    r9 = t194;

    // 0x140a6ea61: sub r9d, r8d
    r9 = t195;

    // 0x140a6ea64: sub r9d, edi
    r9 = t196;

    // 0x140a6ea67: mov r10d, r9d
    r10 = t196;

    // 0x140a6ea6a: shl r9, 0x1e
    r9 = t197;

    // 0x140a6ea6e: or rax, r9
    rax = t198;

    // 0x140a6ea71: and r10d, ecx
    r10 = t199;

    // 0x140a6ea74: and esi, ecx
    rsi = t200;

    // 0x140a6ea76: shr rbp, 0x3c
    rbp = t201;

    // 0x140a6ea7c: adc bpl, 0
    rbp = t202;

    // 0x140a6ea80: add r8d, edi
    r8 = t203;

    // 0x140a6ea83: neg r8d
    r8 = t204;

    // 0x140a6ea8d: sete cl
    rcx = t205;

    // 0x140a6ea90: and dil, cl
    rdi = t206;

    // 0x140a6ea96: seta cl
    rcx = t207;

    // 0x140a6ea99: or cl, dil
    rcx = t208;

    // 0x140a6eaa6: and r12, rax
    r12 = t209;

    // 0x140a6eaa9: sub bpl, cl
    rbp = t210;

    // 0x140a6eaac: movzx eax, bpl
    rax = t211;

    // 0x140a6eab0: shl rax, 0x3c
    rax = t212;

    // 0x140a6eab4: or r12, rax
    r12 = t213;

    // 0x140a6eab7: mov rax, r13
    rax = v5139;

    // 0x140a6eaba: or rax, rdx
    rax = t214;

    // 0x140a6eabd: or rax, r15
    rax = v5837;

    // 0x140a6eac0: or rax, qword ptr [rsp + 0x10]
    rax = t215;

    // 0x140a6eac5: or r14, r11
    r14 = v5384;

    // 0x140a6eac8: or r14, rax
    r14 = v5851;

    // 0x140a6ead5: mov rdx, qword ptr [rsp + 0x30]
    rdx = v4645;

    // 0x140a6eada: mov r9, rdx
    r9 = v5885;

    // 0x140a6eadd: and r9, rcx
    r9 = t216;

    // 0x140a6eae0: mov rsi, qword ptr [rsp + 0x58]
    rsi = v3638;

    // 0x140a6eae5: mov rax, rsi
    rax = v5896;

    // 0x140a6eaeb: mov r10, rdx
    r10 = v5885;

    // 0x140a6eaee: mov r14, rdx
    r14 = v5885;

    // 0x140a6eaf1: shr r10, 0x1b
    r10 = t217;

    // 0x140a6eaf5: and r10, rcx
    r10 = t218;

    // 0x140a6eaf8: mov rdx, rsi
    rdx = v5896;

    // 0x140a6eb0a: mov rdi, r9
    rdi = v5889;

    // 0x140a6eb11: mov r8, r10
    r8 = v5918;

    // 0x140a6eb18: mov rbx, r8
    rbx = v5960;

    // 0x140a6eb1f: add rbx, r9
    rbx = v5954;

    // 0x140a6eb26: mov rbp, rdi
    rbp = v5981;

    // 0x140a6eb2d: add rbp, rbx
    rbp = v5973;

    // 0x140a6eb3a: add r11, r11
    r11 = v6004;

    // 0x140a6eb47: add r15, rbp
    r15 = v6019;

    // 0x140a6eb4a: mov r13, r15
    r13 = v6021;

    // 0x140a6eb4d: sub r15, r11
    r15 = v6021;

    // 0x140a6eb54: mov rdx, r14
    rdx = v5909;

    // 0x140a6eb57: shr rdx, 0x36
    rdx = t219;

    // 0x140a6eb5e: mov r11, qword ptr [rsp + 0x80]
    r11 = v5149;

    // 0x140a6eb6f: sub r14, r12
    r14 = t220;

    // 0x140a6eb72: mov rax, qword ptr [rsp + 8]
    rax = v5865;

    // 0x140a6eb77: imul rax, r14
    rax = t221;

    // 0x140a6eb7b: add rax, r12
    rax = t222;

    // 0x140a6eb93: mov r12, rbp
    r12 = v5994;

    // 0x140a6eba6: mov rbp, rax
    rbp = v6113;

    // 0x140a6ebcd: mov rdx, qword ptr [r11 + 0x170]
    rdx = v2049;

    // 0x140a6ebde: mov rdi, qword ptr [rsp + 0xf0]
    rdi = v3089;

    // 0x140a6ebe6: mov r8, qword ptr [rsp + 0xe8]
    r8 = v3307;

    // 0x140a6ec29: mov r8, qword ptr [rsp + 0xd0]
    r8 = v4372;

    // 0x140a6ec31: or r8, qword ptr [rsp + 0xd8]
    r8 = t223;

    // 0x140a6ec39: mov rcx, qword ptr [rsp + 0x58]
    rcx = v3638;

    // 0x140a6ec3e: mov rax, rcx
    rax = v6354;

    // 0x140a6ec46: mov r10, qword ptr [rsp + 0x20]
    r10 = v5472;

    // 0x140a6ec4b: imul rax, r10
    rax = v6360;

    // 0x140a6ec52: mov r9, qword ptr [rsp + 0xb8]
    r9 = v5118;

    // 0x140a6ec5a: sub r9, rcx
    r9 = v6382;

    // 0x140a6ec5d: mov r15, qword ptr [rsp + 0x78]
    r15 = v4941;

    // 0x140a6ec62: mov rsi, r15
    rsi = v6392;

    // 0x140a6ec65: mov rdi, qword ptr [rsp + 0x28]
    rdi = v4812;

    // 0x140a6ec6a: or rsi, rdi
    rsi = v6396;

    // 0x140a6ec71: mov r13, qword ptr [rsp + 0x90]
    r13 = v5432;

    // 0x140a6ec7c: or r8, qword ptr [rsp + 0xe0]
    r8 = t224;

    // 0x140a6ec84: mov r8, qword ptr [rsp + 0x18]
    r8 = v5097;

    // 0x140a6ec8c: mov r8, qword ptr [rsp + 0x98]
    r8 = v5390;

    // 0x140a6ec98: mov r8, qword ptr [rsp + 0x88]
    r8 = v5505;

    // 0x140a6eca4: mov r8, qword ptr [rsp + 8]
    r8 = v6085;

    // 0x140a6ecb4: mov r12, r11
    r12 = v6056;

    // 0x140a6ecb7: setne al
    rax = t225;

    // 0x140a6ecba: or al, bl
    rax = t225;

    // 0x140a6ecbc: and al, r13b
    rax = t226;

    // 0x140a6ecbf: movzx eax, al
    rax = t227;

    // 0x140a6ecc2: or rax, rsi
    rax = v6506;

    // 0x140a6ecc5: imul rax, r9
    rax = t228;

    // 0x140a6ecc9: add rax, rcx
    rax = v6515;

    // 0x140a6ecd3: mov rsi, qword ptr [rsp + 0xa8]
    rsi = v5191;

    // 0x140a6ece0: mov r8, qword ptr [rsp + 0xb0]
    r8 = v5209;

    // 0x140a6ece8: sub r8, rsi
    r8 = t229;

    // 0x140a6ecf5: add rax, r8
    rax = t230;

    // 0x140a6ecf8: imul rax, r10
    rax = v6560;

    // 0x140a6ed09: add rsi, rax
    rsi = t231;

    // 0x140a6ed13: mov rax, qword ptr [rsp + 0xf8]
    rax = v2820;

    // 0x140a6ed1b: or rax, qword ptr [rsp + 0xa0]
    rax = v5445;

    // 0x140a6ed23: mov rsi, qword ptr [rsp + 0x30]
    rsi = v4645;

    // 0x140a6ed28: sub rsi, rcx
    rsi = v6610;

    // 0x140a6ed2b: or rax, rdi
    rax = v6396;

    // 0x140a6ed2e: mov rbx, rdi
    rbx = v6396;

    // 0x140a6ed31: mov r10, qword ptr [rsp + 0x38]
    r10 = v3983;

    // 0x140a6ed36: or rax, r10
    rax = v6629;

    // 0x140a6ed39: mov r13, qword ptr [rsp + 0x10]
    r13 = v5282;

    // 0x140a6ed3e: or rax, r13
    rax = v6638;

    // 0x140a6ed41: or rax, r15
    rax = v6640;

    // 0x140a6ed44: imul rax, rsi
    rax = t232;

    // 0x140a6ed48: add rax, rcx
    rax = v6654;

    // 0x140a6ed52: mov r8, qword ptr [rsp + 0x70]
    r8 = v5828;

    // 0x140a6ed57: sub rdx, r8
    rdx = t233;

    // 0x140a6ed5a: mov rcx, rdx
    rcx = v6679;

    // 0x140a6ed5d: mov r11, qword ptr [rsp + 0x40]
    r11 = v3677;

    // 0x140a6ed62: imul rcx, r11
    rcx = t234;

    // 0x140a6ed66: sub r14, rcx
    r14 = t235;

    // 0x140a6ed69: mov rsi, r14
    rsi = v6695;

    // 0x140a6ed6c: mov r9, qword ptr [rsp + 0x48]
    r9 = v3865;

    // 0x140a6ed71: imul rsi, r9
    rsi = v6703;

    // 0x140a6ed75: lea rax, [rcx + r8]
    rax = t236;

    // 0x140a6ed79: add rax, rsi
    rax = t237;

    // 0x140a6ed7c: add rcx, rsi
    rcx = t238;

    // 0x140a6ed7f: sub rdx, rcx
    rdx = t239;

    // 0x140a6ed82: mov rdi, rdx
    rdi = v6729;

    // 0x140a6ed89: add rsi, rdi
    rsi = v6707;

    // 0x140a6ed8c: sub r14, rsi
    r14 = t240;

    // 0x140a6ed8f: imul r14, r13
    r14 = t241;

    // 0x140a6ed93: add rcx, r8
    rcx = t242;

    // 0x140a6ed96: add rcx, rdi
    rcx = v6763;

    // 0x140a6ed99: sub rbp, rcx
    rbp = t243;

    // 0x140a6ed9c: lea rcx, [rdi + r14]
    rcx = v6759;

    // 0x140a6eda0: sub rbp, r14
    rbp = t244;

    // 0x140a6eda3: add rax, rcx
    rax = t245;

    // 0x140a6eda6: sub rdx, rcx
    rdx = t246;

    // 0x140a6edad: add rax, rbp
    rax = v6797;

    // 0x140a6edb0: sub rdx, rbp
    rdx = v6805;

    // 0x140a6edb7: add rdx, rax
    rdx = v6817;

    // 0x140a6edd4: add rax, qword ptr [rsp + 0xc8]
    rax = t247;

    // 0x140a6ede4: mov rsi, r10
    rsi = v6629;

    // 0x140a6ede7: or rsi, r9
    rsi = v6705;

    // 0x140a6edf4: imul rdx, r11
    rdx = t248;

    // 0x140a6ee02: add rax, rdx
    rax = t249;

    // 0x140a6ee05: imul rax, rsi
    rax = v6902;

    // 0x140a6ee09: sub rdx, rax
    rdx = t250;

    // 0x140a6ee16: add rsi, rdx
    rsi = t251;

    // 0x140a6ee19: imul rsi, qword ptr [rsp + 0x60]
    rsi = v6924;

    // 0x140a6ee29: imul r11, rdi
    r11 = t252;

    // 0x140a6ee2d: sub rdx, rsi
    rdx = t253;

    // 0x140a6ee30: add rdi, rdx
    rdi = t254;

    // 0x140a6ee33: imul rdi, qword ptr [rsp + 0x50]
    rdi = t255;

    // 0x140a6ee39: sub rdx, rdi
    rdx = t256;

    // 0x140a6ee46: add r8, rdx
    r8 = t257;

    // 0x140a6ee4d: sub rdx, r8
    rdx = v6962;

    // 0x140a6ee5a: add r9, rdx
    r9 = t258;

    // 0x140a6ee61: add r11, qword ptr [rsp + 0x100]
    r11 = t259;

    // 0x140a6ee69: add r11, rax
    r11 = t260;

    // 0x140a6ee6c: add r11, rsi
    r11 = t261;

    // 0x140a6ee6f: add r11, rdi
    r11 = t262;

    // 0x140a6ee72: add r11, r8
    r11 = v7030;

    // 0x140a6ee75: add r11, r9
    r11 = v7038;

    // 0x140a6ee82: add rax, r11
    rax = t263;

    // 0x140a6ee85: add rax, qword ptr [rsp + 0x18]
    rax = t264;

    // 0x140a6ee91: pop rbp
    rbp = v2057;

    // 0x1403c67ca: mov rsp, r12
    rsp = v6486;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6436;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6449;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6462;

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
    rax = v6374;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6519;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6582;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6658;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6837;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fc4a: mov rax, rcx
    rax = v7098;

    // 0x14000fc4d: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000fc57: mov r9, rdx
    r9 = v7154;

    // 0x14000fc5a: imul r9, r8
    r9 = t265;

    // 0x14000fc5e: mov r10, r9
    r10 = v7214;

    // 0x14000fc61: shr r10, 0x20
    r10 = t266;

    // 0x14000fc65: mov rcx, r9
    rcx = v7214;

    // 0x14000fc68: shr rcx, 0x3c
    rcx = t267;

    // 0x14000fc6c: shr r10, cl
    r10 = t268;

    // 0x14000fc6f: xor r10, r9
    r10 = t269;

    // 0x14000fc72: imul r10, r8
    r10 = t270;

    // 0x14000fc76: xor r10, rdx
    r10 = t271;

    // 0x14000fc79: mov bl, byte ptr [rax + 8]
    rbx = t272;

    // 0x14000fc7c: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000fc8f: imul rax, r10
    rax = t273;

    // 0x14000fc9d: xor rcx, rdx
    rcx = t274;

    // 0x14000fca0: xor rcx, rax
    rcx = t275;

    // 0x14000fcad: imul rax, r10
    rax = t276;

    // 0x14000fcb8: sub rdx, rax
    rdx = t277;

    // 0x14000fcbb: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t278;
    *(uint8_t*)0x7fff001fee4e = t279;
    *(uint8_t*)0x7fff001fee4d = t280;
    *(uint8_t*)0x7fff001fee4c = t281;
    *(uint8_t*)0x7fff001fee4b = t282;
    *(uint8_t*)0x7fff001fee4a = t283;
    *(uint8_t*)0x7fff001fee49 = t284;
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
    *(uint8_t*)0x7fff001fee77 = t285;
    *(uint8_t*)0x7fff001fee76 = t286;
    *(uint8_t*)0x7fff001fee75 = t287;
    *(uint8_t*)0x7fff001fee74 = t288;
    *(uint8_t*)0x7fff001fee73 = t289;
    *(uint8_t*)0x7fff001fee72 = t290;
    *(uint8_t*)0x7fff001fee71 = t291;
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
    *(uint8_t*)0x7fff001fee97 = t292;
    *(uint8_t*)0x7fff001fee96 = t293;
    *(uint8_t*)0x7fff001fee95 = t294;
    *(uint8_t*)0x7fff001fee94 = t295;
    *(uint8_t*)0x7fff001fee93 = t296;
    *(uint8_t*)0x7fff001fee92 = t297;
    *(uint8_t*)0x7fff001fee91 = t298;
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
    *(uint8_t*)0x7fff001feecf = t299;
    *(uint8_t*)0x7fff001feece = t300;
    *(uint8_t*)0x7fff001feecd = t301;
    *(uint8_t*)0x7fff001feecc = t302;
    *(uint8_t*)0x7fff001feecb = t303;
    *(uint8_t*)0x7fff001feeca = t304;
    *(uint8_t*)0x7fff001feec9 = t305;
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
    *(uint8_t*)0x7fff001fee27 = t306;
    *(uint8_t*)0x7fff001fee26 = t307;
    *(uint8_t*)0x7fff001fee25 = t308;
    *(uint8_t*)0x7fff001fee24 = t309;
    *(uint8_t*)0x7fff001fee23 = t310;
    *(uint8_t*)0x7fff001fee22 = t311;
    *(uint8_t*)0x7fff001fee21 = t312;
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
    *(uint8_t*)0x7fff001fef2f = t313;
    *(uint8_t*)0x7fff001fef2e = t314;
    *(uint8_t*)0x7fff001fef2d = t315;
    *(uint8_t*)0x7fff001fef2c = t316;
    *(uint8_t*)0x7fff001fef2b = t317;
    *(uint8_t*)0x7fff001fef2a = t318;
    *(uint8_t*)0x7fff001fef29 = t319;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t320;
    *(uint8_t*)0x7fff001fef3e = t321;
    *(uint8_t*)0x7fff001fef3d = t322;
    *(uint8_t*)0x7fff001fef3c = t323;
    *(uint8_t*)0x7fff001fef3b = t324;
    *(uint8_t*)0x7fff001fef3a = t325;
    *(uint8_t*)0x7fff001fef39 = t326;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t327;
    *(uint8_t*)0x7fff001fef46 = t328;
    *(uint8_t*)0x7fff001fef45 = t329;
    *(uint8_t*)0x7fff001fef44 = t330;
    *(uint8_t*)0x7fff001fef43 = t331;
    *(uint8_t*)0x7fff001fef42 = t332;
    *(uint8_t*)0x7fff001fef41 = t333;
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
    *(uint8_t*)0x7fff001fef67 = t334;
    *(uint8_t*)0x7fff001fef66 = t335;
    *(uint8_t*)0x7fff001fef65 = t336;
    *(uint8_t*)0x7fff001fef64 = t337;
    *(uint8_t*)0x7fff001fef63 = t338;
    *(uint8_t*)0x7fff001fef62 = t339;
    *(uint8_t*)0x7fff001fef61 = t340;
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
    *(uint8_t*)0x7fff001fef97 = t341;
    *(uint8_t*)0x7fff001fef96 = t342;
    *(uint8_t*)0x7fff001fef95 = t343;
    *(uint8_t*)0x7fff001fef94 = t344;
    *(uint8_t*)0x7fff001fef93 = t345;
    *(uint8_t*)0x7fff001fef92 = t346;
    *(uint8_t*)0x7fff001fef91 = t347;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t348;
    *(uint8_t*)0x7fff001fef9e = t349;
    *(uint8_t*)0x7fff001fef9d = t350;
    *(uint8_t*)0x7fff001fef9c = t351;
    *(uint8_t*)0x7fff001fef9b = t352;
    *(uint8_t*)0x7fff001fef9a = t353;
    *(uint8_t*)0x7fff001fef99 = t354;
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
    *(uint8_t*)0x7fff001fefb7 = t355;
    *(uint8_t*)0x7fff001fefb6 = t356;
    *(uint8_t*)0x7fff001fefb5 = t357;
    *(uint8_t*)0x7fff001fefb4 = t358;
    *(uint8_t*)0x7fff001fefb3 = t359;
    *(uint8_t*)0x7fff001fefb2 = t360;
    *(uint8_t*)0x7fff001fefb1 = t361;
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

    // 0x140392716: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426942df: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426942f0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a6e0ff: push rbp
    *(uint8_t*)0x7fff001fee37 = t334;
    *(uint8_t*)0x7fff001fee36 = t335;
    *(uint8_t*)0x7fff001fee35 = t336;
    *(uint8_t*)0x7fff001fee34 = t337;
    *(uint8_t*)0x7fff001fee33 = t338;
    *(uint8_t*)0x7fff001fee32 = t339;
    *(uint8_t*)0x7fff001fee31 = t340;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a6e12d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x2719cad04d5bda35;

    // 0x140a6e133: mov qword ptr [rsp + 0xf8], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v2820;

    // 0x140a6e147: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x2719cad04d5bda36;

    // 0x140a6e155: mov qword ptr [rsp + 0x68], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2852;

    // 0x140a6e185: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x7fbf07b9bf4561f;

    // 0x140a6e188: setb byte ptr [rsp + 7]
    *(uint8_t*)0x7fff001fed2f = 0x0;

    // 0x140a6e199: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x7fbf07b9bf45620;

    // 0x140a6e1d3: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xfa09fa84a52f3cc7;

    // 0x140a6e1da: mov qword ptr [rsp + 0x20], r8
    *(uint64_t*)0x7fff001fed48 = v2987;

    // 0x140a6e1eb: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xfa09fa84a52f3cc8;

    // 0x140a6e21b: mov qword ptr [rsp + 0x18], r14
    *(uint64_t*)0x7fff001fed40 = v3019;

    // 0x140a6e229: mov qword ptr [rsp + 0xf0], r10
    *(uint8_t*)0x7fff001fee1f = 0xc2;
    *(uint8_t*)0x7fff001fee1e = 0x60;
    *(uint8_t*)0x7fff001fee1d = 0x45;
    *(uint8_t*)0x7fff001fee1c = 0x9d;
    *(uint8_t*)0x7fff001fee1b = 0xdd;
    *(uint8_t*)0x7fff001fee1a = 0x8e;
    *(uint8_t*)0x7fff001fee19 = 0x1f;
    *(uint64_t*)0x7fff001fee18 = v3089;

    // 0x140a6e2ab: mov qword ptr [rsp + 0x100], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x3d;
    *(uint64_t*)0x7fff001fee28 = v3222;

    // 0x140a6e2f5: mov qword ptr [rsp + 0xe8], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint8_t*)0x7fff001fee13 = 0x40;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0xfc;
    *(uint64_t*)0x7fff001fee10 = v3307;

    // 0x140a6e3f8: cmp r10, rcx
    *(bytes<0>*)<sym> = t362;

    // 0x140a6e432: and r10d, ebx
    *(bytes<0>*)<sym> = t363;

    // 0x140a6e438: mov qword ptr [rsp + 0x40], r10
    *(uint8_t*)0x7fff001fed6f = t364;
    *(uint8_t*)0x7fff001fed6e = t365;
    *(uint8_t*)0x7fff001fed6d = t366;
    *(uint8_t*)0x7fff001fed6c = t367;
    *(uint8_t*)0x7fff001fed6b = t368;
    *(uint8_t*)0x7fff001fed6a = t369;
    *(uint8_t*)0x7fff001fed69 = t370;
    *(uint64_t*)0x7fff001fed68 = v3677;

    // 0x140a6e4d5: mov qword ptr [rsp + 0x48], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3865;

    // 0x140a6e4e9: mov qword ptr [rsp + 0x58], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3638;

    // 0x140a6e524: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x840baeaddba0d516;

    // 0x140a6e537: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3983;

    // 0x140a6e61d: mov qword ptr [rsp + 0xe0], rcx
    *(uint8_t*)0x7fff001fee0f = t371;
    *(uint8_t*)0x7fff001fee0e = t372;
    *(uint8_t*)0x7fff001fee0d = t373;
    *(uint8_t*)0x7fff001fee0c = t374;
    *(uint8_t*)0x7fff001fee0b = t375;
    *(uint8_t*)0x7fff001fee0a = t376;
    *(uint8_t*)0x7fff001fee09 = t377;
    *(uint64_t*)0x7fff001fee08 = v4252;

    // 0x140a6e664: mov qword ptr [rsp + 0xd8], rcx
    *(uint8_t*)0x7fff001fee07 = t378;
    *(uint8_t*)0x7fff001fee06 = t379;
    *(uint8_t*)0x7fff001fee05 = t380;
    *(uint8_t*)0x7fff001fee04 = t381;
    *(uint8_t*)0x7fff001fee03 = t382;
    *(uint8_t*)0x7fff001fee02 = t383;
    *(uint8_t*)0x7fff001fee01 = t384;
    *(uint64_t*)0x7fff001fee00 = v4332;

    // 0x140a6e686: mov qword ptr [rsp + 0xd0], rcx
    *(uint8_t*)0x7fff001fedff = t385;
    *(uint8_t*)0x7fff001fedfe = t386;
    *(uint8_t*)0x7fff001fedfd = t387;
    *(uint8_t*)0x7fff001fedfc = t388;
    *(uint8_t*)0x7fff001fedfb = t389;
    *(uint8_t*)0x7fff001fedfa = t390;
    *(uint8_t*)0x7fff001fedf9 = t391;
    *(uint64_t*)0x7fff001fedf8 = v4372;

    // 0x140a6e6a1: mov qword ptr [rsp + 0x10], rax
    *(uint64_t*)0x7fff001fed38 = v3030;

    // 0x140a6e6b6: mov qword ptr [rsp + 0x60], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4439;

    // 0x140a6e6f7: and r15d, edx
    *(bytes<0>*)<sym> = t392;

    // 0x140a6e6fd: mov qword ptr [rsp + 0x50], r15
    *(uint8_t*)0x7fff001fed7f = t393;
    *(uint8_t*)0x7fff001fed7e = t394;
    *(uint8_t*)0x7fff001fed7d = t395;
    *(uint8_t*)0x7fff001fed7c = t396;
    *(uint8_t*)0x7fff001fed7b = t397;
    *(uint8_t*)0x7fff001fed7a = t398;
    *(uint8_t*)0x7fff001fed79 = t399;
    *(uint64_t*)0x7fff001fed78 = v4524;

    // 0x140a6e7f5: mov qword ptr [rsp + 0x28], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4812;

    // 0x140a6e817: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fed5f = t400;
    *(uint8_t*)0x7fff001fed5e = t401;
    *(uint8_t*)0x7fff001fed5d = t402;
    *(uint8_t*)0x7fff001fed5c = t403;
    *(uint8_t*)0x7fff001fed5b = t404;
    *(uint8_t*)0x7fff001fed5a = t405;
    *(uint8_t*)0x7fff001fed59 = t406;
    *(uint64_t*)0x7fff001fed58 = v4645;

    // 0x140a6e84b: cmp r13, rcx
    *(bytes<0>*)<sym> = t407;

    // 0x140a6e88d: mov qword ptr [rsp + 0xc8], r15
    *(uint8_t*)0x7fff001fedf7 = t408;
    *(uint8_t*)0x7fff001fedf6 = t409;
    *(uint8_t*)0x7fff001fedf5 = t410;
    *(uint8_t*)0x7fff001fedf4 = t411;
    *(uint8_t*)0x7fff001fedf3 = t412;
    *(uint8_t*)0x7fff001fedf2 = t413;
    *(uint8_t*)0x7fff001fedf1 = t414;
    *(uint64_t*)0x7fff001fedf0 = v4992;

    // 0x140a6e8b4: mov qword ptr [rsp + 0xc0], rcx
    *(uint8_t*)0x7fff001fedef = 0x74;
    *(uint8_t*)0x7fff001fedee = 0x80;
    *(uint8_t*)0x7fff001feded = 0x42;
    *(uint8_t*)0x7fff001fedec = 0x33;
    *(uint8_t*)0x7fff001fedeb = 0xf7;
    *(uint8_t*)0x7fff001fedea = 0xdd;
    *(uint8_t*)0x7fff001fede9 = 0x2b;
    *(uint64_t*)0x7fff001fede8 = v5054;

    // 0x140a6e8d6: mov qword ptr [rsp + 0x18], rcx
    *(uint8_t*)0x7fff001fed47 = t415;
    *(uint8_t*)0x7fff001fed46 = t416;
    *(uint8_t*)0x7fff001fed45 = t417;
    *(uint8_t*)0x7fff001fed44 = t418;
    *(uint8_t*)0x7fff001fed43 = t419;
    *(uint8_t*)0x7fff001fed42 = t420;
    *(uint8_t*)0x7fff001fed41 = t421;
    *(uint64_t*)0x7fff001fed40 = v5097;

    // 0x140a6e8e6: mov qword ptr [rsp + 0xb8], rcx
    *(uint8_t*)0x7fff001fede7 = t422;
    *(uint8_t*)0x7fff001fede6 = t423;
    *(uint8_t*)0x7fff001fede5 = t424;
    *(uint8_t*)0x7fff001fede4 = t425;
    *(uint8_t*)0x7fff001fede3 = t426;
    *(uint8_t*)0x7fff001fede2 = t427;
    *(uint8_t*)0x7fff001fede1 = t428;
    *(uint64_t*)0x7fff001fede0 = v5118;

    // 0x140a6e92b: mov qword ptr [rsp + 0xa8], r8
    *(uint8_t*)0x7fff001fedd7 = 0x6d;
    *(uint8_t*)0x7fff001fedd6 = 0x71;
    *(uint8_t*)0x7fff001fedd5 = 0x61;
    *(uint8_t*)0x7fff001fedd4 = 0xd2;
    *(uint8_t*)0x7fff001fedd3 = 0x23;
    *(uint8_t*)0x7fff001fedd2 = 0xfb;
    *(uint8_t*)0x7fff001fedd1 = 0x74;
    *(uint64_t*)0x7fff001fedd0 = v5191;

    // 0x140a6e93a: mov qword ptr [rsp + 0xb0], rdi
    *(uint8_t*)0x7fff001feddf = t429;
    *(uint8_t*)0x7fff001fedde = t430;
    *(uint8_t*)0x7fff001feddd = t431;
    *(uint8_t*)0x7fff001feddc = t432;
    *(uint8_t*)0x7fff001feddb = t433;
    *(uint8_t*)0x7fff001fedda = t434;
    *(uint8_t*)0x7fff001fedd9 = t435;
    *(uint64_t*)0x7fff001fedd8 = v5209;

    // 0x140a6e96f: mov qword ptr [rsp + 0x10], r8
    *(uint8_t*)0x7fff001fed3f = t436;
    *(uint8_t*)0x7fff001fed3e = t437;
    *(uint8_t*)0x7fff001fed3d = t438;
    *(uint8_t*)0x7fff001fed3c = t439;
    *(uint8_t*)0x7fff001fed3b = t440;
    *(uint8_t*)0x7fff001fed3a = t441;
    *(uint8_t*)0x7fff001fed39 = t442;
    *(uint64_t*)0x7fff001fed38 = v5282;

    // 0x140a6e9b0: mov qword ptr [rsp + 0x98], r9
    *(uint8_t*)0x7fff001fedc7 = t443;
    *(uint8_t*)0x7fff001fedc6 = t444;
    *(uint8_t*)0x7fff001fedc5 = t445;
    *(uint8_t*)0x7fff001fedc4 = t446;
    *(uint8_t*)0x7fff001fedc3 = t447;
    *(uint8_t*)0x7fff001fedc2 = t448;
    *(uint8_t*)0x7fff001fedc1 = t449;
    *(uint64_t*)0x7fff001fedc0 = v5390;

    // 0x140a6e9b8: mov qword ptr [rsp + 0x80], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v5149;

    // 0x140a6e9d3: mov qword ptr [rsp + 0x90], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5432;

    // 0x140a6e9de: mov qword ptr [rsp + 0xa0], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5445;

    // 0x140a6e9f1: mov qword ptr [rsp + 0x20], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5472;

    // 0x140a6e9f6: mov qword ptr [rsp + 0x78], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4941;

    // 0x140a6ea02: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fedb7 = t450;
    *(uint8_t*)0x7fff001fedb6 = t451;
    *(uint8_t*)0x7fff001fedb5 = t452;
    *(uint8_t*)0x7fff001fedb4 = t453;
    *(uint8_t*)0x7fff001fedb3 = t454;
    *(uint8_t*)0x7fff001fedb2 = t455;
    *(uint8_t*)0x7fff001fedb1 = t456;
    *(uint64_t*)0x7fff001fedb0 = v5505;

    // 0x140a6ea0f: mov r9d, ebp
    *(bytes<0>*)<sym> = t457;

    // 0x140a6ea12: and r9d, ecx
    *(bytes<0>*)<sym> = t458;

    // 0x140a6ea15: mov eax, ebp
    *(bytes<0>*)<sym> = t457;

    // 0x140a6ea17: and eax, 0x1476089e
    *(bytes<0>*)<sym> = t459;

    // 0x140a6ea1c: add eax, eax
    *(bytes<0>*)<sym> = t460;

    // 0x140a6ea1e: lea r10d, [rbp + 0x3476089e]
    *(bytes<0>*)<sym> = t461;

    // 0x140a6ea25: and r10d, ecx
    *(bytes<0>*)<sym> = t462;

    // 0x140a6ea28: neg eax
    *(bytes<0>*)<sym> = t463;

    // 0x140a6ea2a: add eax, ebp
    *(bytes<0>*)<sym> = t464;

    // 0x140a6ea2c: add eax, 0x3476089e
    *(bytes<0>*)<sym> = t465;

    // 0x140a6ea31: and eax, ecx
    *(bytes<0>*)<sym> = t466;

    // 0x140a6ea3a: mov ebx, esi
    *(bytes<0>*)<sym> = t467;

    // 0x140a6ea3c: and ebx, ecx
    *(bytes<0>*)<sym> = t468;

    // 0x140a6ea45: and r8d, 0x3bacc7fd
    *(bytes<0>*)<sym> = t469;

    // 0x140a6ea4e: cmp eax, r10d
    *(bytes<0>*)<sym> = t470;

    // 0x140a6ea55: cmp r10d, r9d
    *(bytes<0>*)<sym> = t471;

    // 0x140a6ea58: adc esi, 0x1dd663fe
    *(bytes<0>*)<sym> = t472;

    // 0x140a6ea61: sub r9d, r8d
    *(bytes<0>*)<sym> = t473;

    // 0x140a6ea64: sub r9d, edi
    *(bytes<0>*)<sym> = t474;

    // 0x140a6ea71: and r10d, ecx
    *(bytes<0>*)<sym> = t475;

    // 0x140a6ea74: and esi, ecx
    *(bytes<0>*)<sym> = t476;

    // 0x140a6ea7a: cmp esi, ebx
    *(bytes<0>*)<sym> = t477;

    // 0x140a6ea80: add r8d, edi
    *(bytes<0>*)<sym> = t478;

    // 0x140a6ea83: neg r8d
    *(bytes<0>*)<sym> = t479;

    // 0x140a6ea86: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t480;

    // 0x140a6ea93: cmp r10d, esi
    *(bytes<0>*)<sym> = t481;

    // 0x140a6eaac: movzx eax, bpl
    *(bytes<0>*)<sym> = t482;
    *(bytes<0>*)<sym> = t483;

    // 0x140a6eacb: mov qword ptr [rsp + 8], r14
    *(uint8_t*)0x7fff001fed37 = t484;
    *(uint8_t*)0x7fff001fed36 = t485;
    *(uint8_t*)0x7fff001fed35 = t486;
    *(uint8_t*)0x7fff001fed34 = t487;
    *(uint8_t*)0x7fff001fed33 = t488;
    *(uint8_t*)0x7fff001fed32 = t489;
    *(uint8_t*)0x7fff001fed31 = t490;
    *(uint64_t*)0x7fff001fed30 = v5865;

    // 0x140a6eb6a: mov qword ptr [rsp + 0x70], r12
    *(uint8_t*)0x7fff001fed9f = t491;
    *(uint8_t*)0x7fff001fed9e = t492;
    *(uint8_t*)0x7fff001fed9d = t493;
    *(uint8_t*)0x7fff001fed9c = t494;
    *(uint8_t*)0x7fff001fed9b = t495;
    *(uint8_t*)0x7fff001fed9a = t496;
    *(uint8_t*)0x7fff001fed99 = t497;
    *(uint64_t*)0x7fff001fed98 = v5828;

    // 0x140a6eb7e: mov qword ptr [rsp + 8], rax
    *(uint8_t*)0x7fff001fed37 = t498;
    *(uint8_t*)0x7fff001fed36 = t499;
    *(uint8_t*)0x7fff001fed35 = t500;
    *(uint8_t*)0x7fff001fed34 = t501;
    *(uint8_t*)0x7fff001fed33 = t502;
    *(uint8_t*)0x7fff001fed32 = t503;
    *(uint8_t*)0x7fff001fed31 = t504;
    *(uint64_t*)0x7fff001fed30 = v6085;

    // 0x140a6ebb7: cmp r9, rbx
    *(bytes<0>*)<sym> = v5954;

    // 0x140a6ebc8: cmp rax, rbx
    *(bytes<0>*)<sym> = v6113;

    // 0x140a6ebee: mov qword ptr [rsi + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfc;
    *(uint64_t*)0x7fff001ff008 = v6232;

    // 0x140a6ec05: cmp r13, r12
    *(bytes<0>*)<sym> = v6131;

    // 0x140a6ec17: cmp r13, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6ec89: mov qword ptr [r11], r8
    *(uint8_t*)0x7fff001fee47 = t505;
    *(uint8_t*)0x7fff001fee46 = t506;
    *(uint8_t*)0x7fff001fee45 = t507;
    *(uint8_t*)0x7fff001fee44 = t508;
    *(uint8_t*)0x7fff001fee43 = t509;
    *(uint8_t*)0x7fff001fee42 = t510;
    *(uint8_t*)0x7fff001fee41 = t511;
    *(uint64_t*)0x7fff001fee40 = v6423;

    // 0x140a6ec94: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t512;
    *(uint8_t*)0x7fff001fee4e = t513;
    *(uint8_t*)0x7fff001fee4d = t514;
    *(uint8_t*)0x7fff001fee4c = t515;
    *(uint8_t*)0x7fff001fee4b = t516;
    *(uint8_t*)0x7fff001fee4a = t517;
    *(uint8_t*)0x7fff001fee49 = t518;
    *(uint64_t*)0x7fff001fee48 = v6436;

    // 0x140a6eca0: mov qword ptr [r11 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t519;
    *(uint8_t*)0x7fff001fee76 = t520;
    *(uint8_t*)0x7fff001fee75 = t521;
    *(uint8_t*)0x7fff001fee74 = t522;
    *(uint8_t*)0x7fff001fee73 = t523;
    *(uint8_t*)0x7fff001fee72 = t524;
    *(uint8_t*)0x7fff001fee71 = t525;
    *(uint64_t*)0x7fff001fee70 = v6449;

    // 0x140a6eca9: mov qword ptr [r11 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t526;
    *(uint8_t*)0x7fff001fee8e = t527;
    *(uint8_t*)0x7fff001fee8d = t528;
    *(uint8_t*)0x7fff001fee8c = t529;
    *(uint8_t*)0x7fff001fee8b = t530;
    *(uint8_t*)0x7fff001fee8a = t531;
    *(uint8_t*)0x7fff001fee89 = t532;
    *(uint64_t*)0x7fff001fee88 = v6462;

    // 0x140a6ecad: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6374;

    // 0x140a6ecbf: movzx eax, al
    *(bytes<0>*)<sym> = t533;
    *(bytes<0>*)<sym> = t534;

    // 0x140a6eccc: mov qword ptr [r11 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t535;
    *(uint8_t*)0x7fff001fef3e = t536;
    *(uint8_t*)0x7fff001fef3d = t537;
    *(uint8_t*)0x7fff001fef3c = t538;
    *(uint8_t*)0x7fff001fef3b = t539;
    *(uint8_t*)0x7fff001fef3a = t540;
    *(uint8_t*)0x7fff001fef39 = t541;
    *(uint64_t*)0x7fff001fef38 = v6519;

    // 0x140a6ed0c: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t542;
    *(uint8_t*)0x7fff001fef66 = t543;
    *(uint8_t*)0x7fff001fef65 = t544;
    *(uint8_t*)0x7fff001fef64 = t545;
    *(uint8_t*)0x7fff001fef63 = t546;
    *(uint8_t*)0x7fff001fef62 = t547;
    *(uint8_t*)0x7fff001fef61 = t548;
    *(uint64_t*)0x7fff001fef60 = v6582;

    // 0x140a6ed4b: mov qword ptr [r11 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t549;
    *(uint8_t*)0x7fff001fef9e = t550;
    *(uint8_t*)0x7fff001fef9d = t551;
    *(uint8_t*)0x7fff001fef9c = t552;
    *(uint8_t*)0x7fff001fef9b = t553;
    *(uint8_t*)0x7fff001fef9a = t554;
    *(uint8_t*)0x7fff001fef99 = t555;
    *(uint64_t*)0x7fff001fef98 = v6658;

    // 0x140a6edba: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t556;
    *(uint8_t*)0x7fff001fefb6 = t557;
    *(uint8_t*)0x7fff001fefb5 = t558;
    *(uint8_t*)0x7fff001fefb4 = t559;
    *(uint8_t*)0x7fff001fefb3 = t560;
    *(uint8_t*)0x7fff001fefb2 = t561;
    *(uint8_t*)0x7fff001fefb1 = t562;
    *(uint64_t*)0x7fff001fefb0 = v6837;

    // 0x140a6eddc: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t563;
    *(uint8_t*)0x7fff001fefde = t564;
    *(uint8_t*)0x7fff001fefdd = t565;
    *(uint8_t*)0x7fff001fefdc = t566;
    *(uint8_t*)0x7fff001fefdb = t567;
    *(uint8_t*)0x7fff001fefda = t568;
    *(uint8_t*)0x7fff001fefd9 = t569;
    *(uint64_t*)0x7fff001fefd8 = v6866;

    // 0x1403c67cd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x67;
    *(uint64_t*)0x7fff001fee38 = 0x1403c67d2;

    // 0x1403c67da: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x67;
    *(uint64_t*)0x7fff001feff8 = 0x1403c67de;

    // 0x14000fc44: push rsi
    *(uint8_t*)0x7fff001feff7 = t570;
    *(uint8_t*)0x7fff001feff6 = t571;
    *(uint8_t*)0x7fff001feff5 = t572;
    *(uint8_t*)0x7fff001feff4 = t573;
    *(uint8_t*)0x7fff001feff3 = t574;
    *(uint8_t*)0x7fff001feff2 = t575;
    *(uint8_t*)0x7fff001feff1 = t576;
    *(uint64_t*)0x7fff001feff0 = v7118;

    // 0x14000fc45: push rbx
    *(uint8_t*)0x7fff001fefef = t577;
    *(uint8_t*)0x7fff001fefee = t578;
    *(uint8_t*)0x7fff001fefed = t579;
    *(uint8_t*)0x7fff001fefec = t580;
    *(uint8_t*)0x7fff001fefeb = t581;
    *(uint8_t*)0x7fff001fefea = t582;
    *(uint8_t*)0x7fff001fefe9 = t583;
    *(uint64_t*)0x7fff001fefe8 = v7148;

    // 0x14000fcbb: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xfc;
    *(uint64_t*)0x7fff001fefb8 = 0x14000fcbd;

    // 0xd36bd25bbf05263e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t584;
    *(uint8_t*)0xe076a2a09d959d27 = t584;

    // 0xd36bd25bbf052640: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t585;
    *(uint8_t*)0xe076a2a09d959d27 = t585;

    // 0xd36bd25bbf052642: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t586;
    *(uint8_t*)0xe076a2a09d959d27 = t586;

    // 0xd36bd25bbf052644: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t587;
    *(uint8_t*)0xe076a2a09d959d27 = t587;

    // 0xd36bd25bbf052646: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t588;
    *(uint8_t*)0xe076a2a09d959d27 = t588;

    // 0xd36bd25bbf052648: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t589;
    *(uint8_t*)0xe076a2a09d959d27 = t589;

    // 0xd36bd25bbf05264a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t590;
    *(uint8_t*)0xe076a2a09d959d27 = t590;

    // 0xd36bd25bbf05264c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t591;
    *(uint8_t*)0xe076a2a09d959d27 = t591;

    // 0xd36bd25bbf05264e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t592;
    *(uint8_t*)0xe076a2a09d959d27 = t592;

    // 0xd36bd25bbf052650: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t593;
    *(uint8_t*)0xe076a2a09d959d27 = t593;

    // 0xd36bd25bbf052652: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t594;
    *(uint8_t*)0xe076a2a09d959d27 = t594;

    // 0xd36bd25bbf052654: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t595;
    *(uint8_t*)0xe076a2a09d959d27 = t595;

    // 0xd36bd25bbf052656: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t596;
    *(uint8_t*)0xe076a2a09d959d27 = t596;

    // 0xd36bd25bbf052658: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t597;
    *(uint8_t*)0xe076a2a09d959d27 = t597;

    // 0xd36bd25bbf05265a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t598;
    *(uint8_t*)0xe076a2a09d959d27 = t598;

    // 0xd36bd25bbf05265c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t599;
    *(uint8_t*)0xe076a2a09d959d27 = t599;

    // 0xd36bd25bbf05265e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t600;
    *(uint8_t*)0xe076a2a09d959d27 = t600;

    // 0xd36bd25bbf052660: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t601;
    *(uint8_t*)0xe076a2a09d959d27 = t601;

    // 0xd36bd25bbf052662: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t602;
    *(uint8_t*)0xe076a2a09d959d27 = t602;

    // 0xd36bd25bbf052664: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t603;
    *(uint8_t*)0xe076a2a09d959d27 = t603;

    // 0xd36bd25bbf052666: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t604;
    *(uint8_t*)0xe076a2a09d959d27 = t604;

    // 0xd36bd25bbf052668: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t605;
    *(uint8_t*)0xe076a2a09d959d27 = t605;

    // 0xd36bd25bbf05266a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t606;
    *(uint8_t*)0xe076a2a09d959d27 = t606;

    // 0xd36bd25bbf05266c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t607;
    *(uint8_t*)0xe076a2a09d959d27 = t607;

    // 0xd36bd25bbf05266e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t608;
    *(uint8_t*)0xe076a2a09d959d27 = t608;

    // 0xd36bd25bbf052670: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t609;
    *(uint8_t*)0xe076a2a09d959d27 = t609;

    // 0xd36bd25bbf052672: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t610;
    *(uint8_t*)0xe076a2a09d959d27 = t610;

    // 0xd36bd25bbf052674: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t611;
    *(uint8_t*)0xe076a2a09d959d27 = t611;

    // 0xd36bd25bbf052676: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t612;
    *(uint8_t*)0xe076a2a09d959d27 = t612;

    // 0xd36bd25bbf052678: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t613;
    *(uint8_t*)0xe076a2a09d959d27 = t613;

    // 0xd36bd25bbf05267a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t614;
    *(uint8_t*)0xe076a2a09d959d27 = t614;

    // 0xd36bd25bbf05267c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t615;
    *(uint8_t*)0xe076a2a09d959d27 = t615;

    // 0xd36bd25bbf05267e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t616;
    *(uint8_t*)0xe076a2a09d959d27 = t616;

    // 0xd36bd25bbf052680: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t617;
    *(uint8_t*)0xe076a2a09d959d27 = t617;

    // 0xd36bd25bbf052682: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t618;
    *(uint8_t*)0xe076a2a09d959d27 = t618;

    // 0xd36bd25bbf052684: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t619;
    *(uint8_t*)0xe076a2a09d959d27 = t619;

    // 0xd36bd25bbf052686: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t620;
    *(uint8_t*)0xe076a2a09d959d27 = t620;

    // 0xd36bd25bbf052688: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t621;
    *(uint8_t*)0xe076a2a09d959d27 = t621;

    // 0xd36bd25bbf05268a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t622;
    *(uint8_t*)0xe076a2a09d959d27 = t622;

    // 0xd36bd25bbf05268c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t623;
    *(uint8_t*)0xe076a2a09d959d27 = t623;

    // 0xd36bd25bbf05268e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t624;
    *(uint8_t*)0xe076a2a09d959d27 = t624;

    // 0xd36bd25bbf052690: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t625;
    *(uint8_t*)0xe076a2a09d959d27 = t625;

    // 0xd36bd25bbf052692: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t626;
    *(uint8_t*)0xe076a2a09d959d27 = t626;
```
