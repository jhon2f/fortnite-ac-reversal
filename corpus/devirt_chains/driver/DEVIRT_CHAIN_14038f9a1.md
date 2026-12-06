# Devirtualized pseudocode — chain driver_14038f9a1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038f9a1` |
| seed | `0x52f29d2efe12a7a9` |
| insns_emulated | `3325` |
| expected_insns | `848` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x82d64af29ae0833a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 836 |
| raw mem_writes | 5852 |
| stmts after lifting | 2002 |
| constant-only writes before fold | 902 |
| constant-only writes after fold  | 902 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 412 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0x82d64af29ae07098
   rcx = 0xf41b50660d318485
   rdx = 0x995ec93be2f725e9
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x82d64af29ae0833c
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
  t138 = concat(extract<63:8>(v4703), (((v4834 == 1) ? 0x1 : 0x0) & 0x1))
  t139 = (v4886 ^ v4864)
  t140 = (v4900 * v4838)
  t141 = (v4907 ^ v4637)
  t142 = concat(0x0, ((v4926 == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v4933)
  t144 = zext<?>(v4936)
  t145 = (v4844 ^ v4946)
  t146 = (v4948 * v4946)
  t147 = (v4959 >> 0x3c)
  t148 = (v4968 >> 0x20)
  t149 = (v4970 >> (zext<64>(extract<7:0>(v4961)) & 0x3f))
  t150 = (v4977 ^ v4955)
  t151 = (v4984 * v4946)
  t152 = (v4991 ^ v4637)
  t153 = (v5013 - v4133)
  t154 = (v5015 - v4452)
  t155 = (v5023 - v4777)
  t156 = (v5031 - v4825)
  t157 = (v5047 + v5039)
  t158 = (v4794 + v5057)
  t159 = (v5070 + v4825)
  t160 = (v5086 + v5078)
  t161 = (v5049 * v4944)
  t162 = (v5088 + v5096)
  t163 = (v5119 - v5121)
  t164 = (v5144 * v5134)
  t165 = (v5121 + v5146)
  t166 = (v5150 - v5154)
  t167 = (v5146 + v5172)
  t168 = (v5134 - v5176)
  t169 = (v5212 - v5154)
  t170 = (v5233 - v5154)
  t171 = (v5154 + v5172)
  t172 = (v5225 - v5172)
  t173 = (v5235 + v5194)
  t174 = (v5259 - v5172)
  t175 = (v5283 | v4439)
  t176 = (v5303 * v5285)
  t177 = (v5315 - v5311)
  t178 = (v5243 + v5323)
  t179 = (v5184 - v5323)
  t180 = (v5331 + v5355)
  t181 = (v5339 + v5367)
  t182 = (v5347 - v5367)
  t183 = (v5379 * v4944)
  t184 = (v5389 + v5371)
  t185 = (v5423 - v5425)
  t186 = (v5427 * v5475)
  t187 = (v5504 + v5425)
  t188 = zext<?>(v5529)
  t189 = zext<?>(v5532)
  t190 = zext<?>(v5540)
  t191 = zext<?>(v5543)
  t192 = zext<?>(v5551)
  t193 = zext<?>(v5560)
  t194 = zext<?>(v5563)
  t195 = zext<?>(v5571)
  t196 = zext<?>(v5580)
  t197 = zext<?>(v5589)
  t198 = zext<?>(v5598)
  t199 = (v5606 >> 0x1e)
  t200 = zext<?>(v5615)
  t201 = zext<?>(v5618)
  t202 = (v5626 >> 0x1d)
  t203 = zext<?>(v5635)
  t204 = concat(0x0, (((~(v5652) & ~(v5656)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v5668)
  t206 = zext<?>(v5679)
  t207 = zext<?>(v5688)
  t208 = (v5689 << 0x1e)
  t209 = (v5599 | v5699)
  t210 = zext<?>(v5713)
  t211 = zext<?>(v5721)
  t212 = (v4087 >> 0x3c)
  t213 = concat(extract<63:8>(v5729), (extract<7:0>(v5729) + zext<?>(v5738)))
  t214 = zext<?>(v5752)
  t215 = zext<?>(v5761)
  t216 = concat(0x3fffff, ((v5775 == 1) ? 0x1 : 0x0))
  t217 = concat(0x0, ((((~(v5652) & ~(v5656)) == 1) ? 0x1 : 0x0) & ((v5775 == 1) ? 0x1 : 0x0)))
  t218 = concat(0x3fffff, (((~(v5788) & ~(v5792)) == 1) ? 0x1 : 0x0))
  t219 = concat(0x3fffff, ((((~(v5788) & ~(v5792)) == 1) ? 0x1 : 0x0) | ((((~(v5652) & ~(v5656)) == 1) ? 0x1 : 0x0) & ((v5775 == 1) ? 0x1 : 0x0))))
  t220 = (v5803 & v5706)
  t221 = concat(extract<63:8>(v5729), ((extract<7:0>(v5729) + zext<?>(v5738)) - ((((~(v5788) & ~(v5792)) == 1) ? 0x1 : 0x0) | ((((~(v5652) & ~(v5656)) == 1) ? 0x1 : 0x0) & ((v5775 == 1) ? 0x1 : 0x0)))))
  t222 = zext<?>(v5821)
  t223 = (v5822 << 0x3c)
  t224 = (v5805 | v5824)
  t225 = (v5838 | v5170)
  t226 = (v5840 | v5365)
  t227 = (v5847 | v5285)
  t228 = (v5861 | v5854)
  t229 = (v5890 & v5886)
  t230 = (v5910 >> 0x1b)
  t231 = (v5914 & v5886)
  t232 = (v6046 >> 0x36)
  t233 = (v6061 - v5831)
  t234 = (v6082 * v6074)
  t235 = (v6084 + v5831)
  t236 = (v6348 | v4332)
  t237 = (v6363 * v6371)
  t238 = (v6373 + v6341)
  t239 = (v6397 | v6399)
  t240 = (v6350 | v4252)
  t241 = concat(extract<63:8>(v6377), ((v6424 == 0) ? 0x1 : 0x0))
  t242 = concat(extract<63:8>(v6377), (((v6424 == 0) ? 0x1 : 0x0) & 0xf2))
  t243 = zext<?>(v6508)
  t244 = (v6509 | v6401)
  t245 = (v6511 * v6387)
  t246 = (v6551 - v6543)
  t247 = (v6561 + v6553)
  t248 = (v6563 * v6371)
  t249 = (v6577 + v6571)
  t250 = (v6634 | v6641)
  t251 = (v6643 | v6395)
  t252 = (v6650 * v6615)
  t253 = (v6229 - v6680)
  t254 = (v6690 * v6692)
  t255 = (v6074 - v6694)
  t256 = (v6694 + v6680)
  t257 = (v6714 + v6710)
  t258 = (v6694 + v6710)
  t259 = (v6682 - v6724)
  t260 = (v6698 - v6746)
  t261 = (v6754 * v6641)
  t262 = (v6724 + v6680)
  t263 = (v6341 - v6774)
  t264 = (v6782 - v6762)
  t265 = (v6716 + v6790)
  t266 = (v6732 - v6790)
  t267 = (v6800 + v6816)
  t268 = (v6808 - v6816)
  t269 = (v6828 * v6395)
  t270 = (v6836 + v6820)
  t271 = (v6861 + v4995)
  t272 = (v6897 * v6692)
  t273 = (v6903 + v6899)
  t274 = (v6899 - v6913)
  t275 = (v6925 + v6917)
  t276 = (v6692 * v6939)
  t277 = (v6917 - v6935)
  t278 = (v6939 + v6945)
  t279 = (v6953 * v4524)
  t280 = (v6945 - v6961)
  t281 = (v6973 + v6965)
  t282 = (v6965 - v6983)
  t283 = (v6995 + v6987)
  t284 = (v6997 * v6395)
  t285 = (v6941 + v3222)
  t286 = (v7009 + v6913)
  t287 = (v7017 + v6935)
  t288 = (v7025 + v6961)
  t289 = (v7033 + v6983)
  t290 = (v7041 + v7005)
  t291 = (v7057 + v7049)
  t292 = (v7059 + v5100)
  t293 = (v7241 * v7239)
  t294 = (v7247 >> 0x20)
  t295 = (v7256 >> 0x3c)
  t296 = (v7249 >> (zext<64>(extract<7:0>(v7258)) & 0x3f))
  t297 = (v7265 ^ v7243)
  t298 = (v7272 * v7239)
  t299 = (v7279 ^ v7107)
  t300 = (v7303 * v7283)
  t301 = (v7309 ^ v7107)
  t302 = (v7311 ^ v7305)
  t303 = (v7283 * v7237)
  t304 = (v7329 - v7325)
  t305 = extract<63:56>(v2048)
  t306 = extract<55:48>(v2048)
  t307 = extract<47:40>(v2048)
  t308 = extract<39:32>(v2048)
  t309 = extract<31:24>(v2048)
  t310 = extract<23:16>(v2048)
  t311 = extract<15:8>(v2048)
  t312 = extract<63:56>(v2050)
  t313 = extract<55:48>(v2050)
  t314 = extract<47:40>(v2050)
  t315 = extract<39:32>(v2050)
  t316 = extract<31:24>(v2050)
  t317 = extract<23:16>(v2050)
  t318 = extract<15:8>(v2050)
  t319 = extract<63:56>(v2054)
  t320 = extract<55:48>(v2054)
  t321 = extract<47:40>(v2054)
  t322 = extract<39:32>(v2054)
  t323 = extract<31:24>(v2054)
  t324 = extract<23:16>(v2054)
  t325 = extract<15:8>(v2054)
  t326 = extract<63:56>(v2058)
  t327 = extract<55:48>(v2058)
  t328 = extract<47:40>(v2058)
  t329 = extract<39:32>(v2058)
  t330 = extract<31:24>(v2058)
  t331 = extract<23:16>(v2058)
  t332 = extract<15:8>(v2058)
  t333 = extract<63:56>(v2056)
  t334 = extract<55:48>(v2056)
  t335 = extract<47:40>(v2056)
  t336 = extract<39:32>(v2056)
  t337 = extract<31:24>(v2056)
  t338 = extract<23:16>(v2056)
  t339 = extract<15:8>(v2056)
  t340 = extract<63:56>(v2051)
  t341 = extract<55:48>(v2051)
  t342 = extract<47:40>(v2051)
  t343 = extract<39:32>(v2051)
  t344 = extract<31:24>(v2051)
  t345 = extract<23:16>(v2051)
  t346 = extract<15:8>(v2051)
  t347 = extract<63:56>(v2053)
  t348 = extract<55:48>(v2053)
  t349 = extract<47:40>(v2053)
  t350 = extract<39:32>(v2053)
  t351 = extract<31:24>(v2053)
  t352 = extract<23:16>(v2053)
  t353 = extract<15:8>(v2053)
  t354 = extract<63:56>(v2055)
  t355 = extract<55:48>(v2055)
  t356 = extract<47:40>(v2055)
  t357 = extract<39:32>(v2055)
  t358 = extract<31:24>(v2055)
  t359 = extract<23:16>(v2055)
  t360 = extract<15:8>(v2055)
  t361 = extract<63:56>(v2057)
  t362 = extract<55:48>(v2057)
  t363 = extract<47:40>(v2057)
  t364 = extract<39:32>(v2057)
  t365 = extract<31:24>(v2057)
  t366 = extract<23:16>(v2057)
  t367 = extract<15:8>(v2057)
  t368 = extract<63:56>(v2403)
  t369 = extract<55:48>(v2403)
  t370 = extract<47:40>(v2403)
  t371 = extract<39:32>(v2403)
  t372 = extract<31:24>(v2403)
  t373 = extract<23:16>(v2403)
  t374 = extract<15:8>(v2403)
  t375 = extract<63:56>(v2059)
  t376 = extract<55:48>(v2059)
  t377 = extract<47:40>(v2059)
  t378 = extract<39:32>(v2059)
  t379 = extract<31:24>(v2059)
  t380 = extract<23:16>(v2059)
  t381 = extract<15:8>(v2059)
  t382 = extract<63:56>(v2049)
  t383 = extract<55:48>(v2049)
  t384 = extract<47:40>(v2049)
  t385 = extract<39:32>(v2049)
  t386 = extract<31:24>(v2049)
  t387 = extract<23:16>(v2049)
  t388 = extract<15:8>(v2049)
  t389 = (v3604 - v3611)
  t390 = (extract<31:0>(v3630) & extract<31:0>(v3553))
  t391 = extract<63:56>(v3677)
  t392 = extract<55:48>(v3677)
  t393 = extract<47:40>(v3677)
  t394 = extract<39:32>(v3677)
  t395 = extract<31:24>(v3676)
  t396 = extract<23:16>(v3676)
  t397 = extract<15:8>(v3676)
  t398 = extract<63:56>(v4252)
  t399 = extract<55:48>(v4252)
  t400 = extract<47:40>(v4252)
  t401 = extract<39:32>(v4252)
  t402 = extract<31:24>(v4252)
  t403 = extract<23:16>(v4252)
  t404 = extract<15:8>(v4252)
  t405 = extract<63:56>(v4332)
  t406 = extract<55:48>(v4332)
  t407 = extract<47:40>(v4332)
  t408 = extract<39:32>(v4332)
  t409 = extract<31:24>(v4332)
  t410 = extract<23:16>(v4332)
  t411 = extract<15:8>(v4332)
  t412 = extract<63:56>(v4372)
  t413 = extract<55:48>(v4372)
  t414 = extract<47:40>(v4372)
  t415 = extract<39:32>(v4372)
  t416 = extract<31:24>(v4372)
  t417 = extract<23:16>(v4372)
  t418 = extract<15:8>(v4372)
  t419 = (extract<31:0>(v4481) & 0x1)
  t420 = extract<63:56>(v4524)
  t421 = extract<55:48>(v4524)
  t422 = extract<47:40>(v4524)
  t423 = extract<39:32>(v4524)
  t424 = extract<31:24>(v4523)
  t425 = extract<23:16>(v4523)
  t426 = extract<15:8>(v4523)
  t427 = extract<63:56>(v4645)
  t428 = extract<55:48>(v4645)
  t429 = extract<47:40>(v4645)
  t430 = extract<39:32>(v4645)
  t431 = extract<31:24>(v4645)
  t432 = extract<23:16>(v4645)
  t433 = extract<15:8>(v4645)
  t434 = (v4911 - v4918)
  t435 = (((v4834 == 1) ? 0x1 : 0x0) & 0x1)
  t436 = zext<?>(v4932)
  t437 = (extract<31:0>(v4930) & v4933)
  t438 = extract<63:56>(v4995)
  t439 = extract<55:48>(v4995)
  t440 = extract<47:40>(v4995)
  t441 = extract<39:32>(v4995)
  t442 = extract<31:24>(v4995)
  t443 = extract<23:16>(v4995)
  t444 = extract<15:8>(v4995)
  t445 = extract<63:56>(v5100)
  t446 = extract<55:48>(v5100)
  t447 = extract<47:40>(v5100)
  t448 = extract<39:32>(v5100)
  t449 = extract<31:24>(v5100)
  t450 = extract<23:16>(v5100)
  t451 = extract<15:8>(v5100)
  t452 = extract<63:56>(v5121)
  t453 = extract<55:48>(v5121)
  t454 = extract<47:40>(v5121)
  t455 = extract<39:32>(v5121)
  t456 = extract<31:24>(v5121)
  t457 = extract<23:16>(v5121)
  t458 = extract<15:8>(v5121)
  t459 = extract<63:56>(v5212)
  t460 = extract<55:48>(v5212)
  t461 = extract<47:40>(v5212)
  t462 = extract<39:32>(v5212)
  t463 = extract<31:24>(v5212)
  t464 = extract<23:16>(v5212)
  t465 = extract<15:8>(v5212)
  t466 = extract<63:56>(v5285)
  t467 = extract<55:48>(v5285)
  t468 = extract<47:40>(v5285)
  t469 = extract<39:32>(v5285)
  t470 = extract<31:24>(v5285)
  t471 = extract<23:16>(v5285)
  t472 = extract<15:8>(v5285)
  t473 = extract<63:56>(v5393)
  t474 = extract<55:48>(v5393)
  t475 = extract<47:40>(v5393)
  t476 = extract<39:32>(v5393)
  t477 = extract<31:24>(v5393)
  t478 = extract<23:16>(v5393)
  t479 = extract<15:8>(v5393)
  t480 = extract<63:56>(v5475)
  t481 = extract<55:48>(v5475)
  t482 = extract<47:40>(v5475)
  t483 = extract<39:32>(v5475)
  t484 = extract<31:24>(v4936)
  t485 = extract<23:16>(v4936)
  t486 = extract<15:8>(v4936)
  t487 = extract<63:56>(v4944)
  t488 = extract<55:48>(v4944)
  t489 = extract<47:40>(v4944)
  t490 = extract<39:32>(v4944)
  t491 = extract<63:56>(v5508)
  t492 = extract<55:48>(v5508)
  t493 = extract<47:40>(v5508)
  t494 = extract<39:32>(v5508)
  t495 = extract<31:24>(v5508)
  t496 = extract<23:16>(v5508)
  t497 = extract<15:8>(v5508)
  t498 = extract<31:0>(v4087)
  t499 = (v5529 & 0x3fffffff)
  t500 = (v5540 & 0x1476089e)
  t501 = (v5543 + v5543)
  t502 = extract<31:0>((0x3476089e + v4087))
  t503 = (v5560 & 0x3fffffff)
  t504 = -(v5551)
  t505 = (v5571 + extract<31:0>(v4087))
  t506 = (v5580 + 0x3476089e)
  t507 = (v5589 & 0x3fffffff)
  t508 = extract<31:0>(v5608)
  t509 = (v5615 & 0x3fffffff)
  t510 = (extract<31:0>(v5628) & 0x3bacc7fd)
  t511 = (v5598 - v5563)
  t512 = (v5563 - v5532)
  t513 = ((extract<31:0>(v5608) + 0x1dd663fe) + zext<?>(v5662))
  t514 = (v5668 - v5635)
  t515 = (v5679 - extract<31:0>(v5658))
  t516 = (v5688 & 0x3fffffff)
  t517 = (v5668 & 0x3fffffff)
  t518 = (v5721 - v5618)
  t519 = (v5635 + extract<31:0>(v5658))
  t520 = -(v5752)
  t521 = (v5761 & 0x3fffffff)
  t522 = (v5713 - v5721)
  t523 = ((extract<7:0>(v5729) + zext<?>(v5738)) - ((((~(v5788) & ~(v5792)) == 1) ? 0x1 : 0x0) | ((((~(v5652) & ~(v5656)) == 1) ? 0x1 : 0x0) & ((v5775 == 1) ? 0x1 : 0x0))))
  t524 = zext<?>(v5820)
  t525 = extract<63:56>(v5868)
  t526 = extract<55:48>(v5868)
  t527 = extract<47:40>(v5868)
  t528 = extract<39:32>(v5868)
  t529 = extract<31:24>(v5868)
  t530 = extract<23:16>(v5868)
  t531 = extract<15:8>(v5868)
  t532 = extract<63:56>(v5831)
  t533 = extract<55:48>(v5831)
  t534 = extract<47:40>(v5831)
  t535 = extract<39:32>(v5831)
  t536 = extract<31:24>(v5831)
  t537 = extract<23:16>(v5831)
  t538 = extract<15:8>(v5831)
  t539 = extract<63:56>(v6088)
  t540 = extract<55:48>(v6088)
  t541 = extract<47:40>(v6088)
  t542 = extract<39:32>(v6088)
  t543 = extract<31:24>(v6088)
  t544 = extract<23:16>(v6088)
  t545 = extract<15:8>(v6088)
  t546 = extract<63:56>(v6426)
  t547 = extract<55:48>(v6426)
  t548 = extract<47:40>(v6426)
  t549 = extract<39:32>(v6426)
  t550 = extract<31:24>(v6426)
  t551 = extract<23:16>(v6426)
  t552 = extract<15:8>(v6426)
  t553 = extract<63:56>(v6439)
  t554 = extract<55:48>(v6439)
  t555 = extract<47:40>(v6439)
  t556 = extract<39:32>(v6439)
  t557 = extract<31:24>(v6439)
  t558 = extract<23:16>(v6439)
  t559 = extract<15:8>(v6439)
  t560 = extract<63:56>(v6452)
  t561 = extract<55:48>(v6452)
  t562 = extract<47:40>(v6452)
  t563 = extract<39:32>(v6452)
  t564 = extract<31:24>(v6452)
  t565 = extract<23:16>(v6452)
  t566 = extract<15:8>(v6452)
  t567 = extract<63:56>(v6465)
  t568 = extract<55:48>(v6465)
  t569 = extract<47:40>(v6465)
  t570 = extract<39:32>(v6465)
  t571 = extract<31:24>(v6465)
  t572 = extract<23:16>(v6465)
  t573 = extract<15:8>(v6465)
  t574 = extract<63:56>(v6377)
  t575 = extract<55:48>(v6377)
  t576 = extract<47:40>(v6377)
  t577 = extract<39:32>(v6377)
  t578 = extract<31:24>(v6377)
  t579 = extract<23:16>(v6377)
  t580 = extract<15:8>(v6377)
  t581 = (((v6424 == 0) ? 0x1 : 0x0) & 0xf2)
  t582 = zext<?>(v6507)
  t583 = extract<63:56>(v6522)
  t584 = extract<55:48>(v6522)
  t585 = extract<47:40>(v6522)
  t586 = extract<39:32>(v6522)
  t587 = extract<31:24>(v6522)
  t588 = extract<23:16>(v6522)
  t589 = extract<15:8>(v6522)
  t590 = extract<63:56>(v6585)
  t591 = extract<55:48>(v6585)
  t592 = extract<47:40>(v6585)
  t593 = extract<39:32>(v6585)
  t594 = extract<31:24>(v6585)
  t595 = extract<23:16>(v6585)
  t596 = extract<15:8>(v6585)
  t597 = extract<63:56>(v6661)
  t598 = extract<55:48>(v6661)
  t599 = extract<47:40>(v6661)
  t600 = extract<39:32>(v6661)
  t601 = extract<31:24>(v6661)
  t602 = extract<23:16>(v6661)
  t603 = extract<15:8>(v6661)
  t604 = extract<63:56>(v6840)
  t605 = extract<55:48>(v6840)
  t606 = extract<47:40>(v6840)
  t607 = extract<39:32>(v6840)
  t608 = extract<31:24>(v6840)
  t609 = extract<23:16>(v6840)
  t610 = extract<15:8>(v6840)
  t611 = extract<63:56>(v6869)
  t612 = extract<55:48>(v6869)
  t613 = extract<47:40>(v6869)
  t614 = extract<39:32>(v6869)
  t615 = extract<31:24>(v6869)
  t616 = extract<23:16>(v6869)
  t617 = extract<15:8>(v6869)
  t618 = extract<63:56>(v7113)
  t619 = extract<55:48>(v7113)
  t620 = extract<47:40>(v7113)
  t621 = extract<39:32>(v7113)
  t622 = extract<31:24>(v7113)
  t623 = extract<23:16>(v7113)
  t624 = extract<15:8>(v7113)
  t625 = extract<63:56>(v7121)
  t626 = extract<55:48>(v7121)
  t627 = extract<47:40>(v7121)
  t628 = extract<39:32>(v7121)
  t629 = extract<31:24>(v7121)
  t630 = extract<23:16>(v7121)
  t631 = extract<15:8>(v7121)
  t632 = extract<63:56>(v7153)
  t633 = extract<55:48>(v7153)
  t634 = extract<47:40>(v7153)
  t635 = extract<39:32>(v7153)
  t636 = extract<31:24>(v7153)
  t637 = extract<23:16>(v7153)
  t638 = extract<15:8>(v7153)
  t639 = extract<63:56>(v7151)
  t640 = extract<55:48>(v7151)
  t641 = extract<47:40>(v7151)
  t642 = extract<39:32>(v7151)
  t643 = extract<31:24>(v7151)
  t644 = extract<23:16>(v7151)
  t645 = extract<15:8>(v7151)
  t646 = extract<63:56>(v7157)
  t647 = extract<55:48>(v7157)
  t648 = extract<47:40>(v7157)
  t649 = extract<39:32>(v7157)
  t650 = extract<31:24>(v7157)
  t651 = extract<23:16>(v7157)
  t652 = extract<15:8>(v7157)
  t653 = extract<7:0>(v7331)
  t654 = (0x2 * extract<7:0>(v7331))
  t655 = (0x3 * extract<7:0>(v7331))
  t656 = (0x4 * extract<7:0>(v7331))
  t657 = (0x5 * extract<7:0>(v7331))
  t658 = (0x6 * extract<7:0>(v7331))
  t659 = (0x7 * extract<7:0>(v7331))
  t660 = (0x8 * extract<7:0>(v7331))
  t661 = (0x9 * extract<7:0>(v7331))
  t662 = (0xa * extract<7:0>(v7331))
  t663 = (0xb * extract<7:0>(v7331))
  t664 = (0xc * extract<7:0>(v7331))
  t665 = (0xd * extract<7:0>(v7331))
  t666 = (0xe * extract<7:0>(v7331))
  t667 = (0xf * extract<7:0>(v7331))
  t668 = (0x10 * extract<7:0>(v7331))
  t669 = (0x11 * extract<7:0>(v7331))
  t670 = (0x12 * extract<7:0>(v7331))
  t671 = (0x13 * extract<7:0>(v7331))
  t672 = (0x14 * extract<7:0>(v7331))
  t673 = (0x15 * extract<7:0>(v7331))
  t674 = (0x16 * extract<7:0>(v7331))
  t675 = (0x17 * extract<7:0>(v7331))
  t676 = (0x18 * extract<7:0>(v7331))
  t677 = (0x19 * extract<7:0>(v7331))
  t678 = (0x1a * extract<7:0>(v7331))
  t679 = (0x1b * extract<7:0>(v7331))
  t680 = (0x1c * extract<7:0>(v7331))
  t681 = (0x1d * extract<7:0>(v7331))
  t682 = (0x1e * extract<7:0>(v7331))
  t683 = (0x1f * extract<7:0>(v7331))
  t684 = (0x20 * extract<7:0>(v7331))
  t685 = (0x21 * extract<7:0>(v7331))
  t686 = (0x22 * extract<7:0>(v7331))
  t687 = (0x23 * extract<7:0>(v7331))
  t688 = (0x24 * extract<7:0>(v7331))
  t689 = (0x25 * extract<7:0>(v7331))
  t690 = (0x26 * extract<7:0>(v7331))
  t691 = (0x27 * extract<7:0>(v7331))
  t692 = (0x28 * extract<7:0>(v7331))
  t693 = (0x29 * extract<7:0>(v7331))
  t694 = (0x2a * extract<7:0>(v7331))
  t695 = (0x2b * extract<7:0>(v7331))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400a7679: mov rax, qword ptr [r12]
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

    // 0x140a6e217: imul r8, r14
    r8 = v3050;

    // 0x140a6e25b: imul rcx, rdx
    rcx = v3136;

    // 0x140a6e27f: imul rdi, r11
    rdi = v3175;

    // 0x140a6e2a3: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140a6e2b3: imul r9, r14
    r9 = v3214;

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

    // 0x140a6e7fa: imul r8, rax
    r8 = v4804;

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

    // 0x140a6e858: movzx ecx, bl
    rcx = t143;

    // 0x140a6e85b: and r11d, ecx
    r11 = t144;

    // 0x140a6e85e: mov r12, r11
    r12 = v4937;

    // 0x140a6e86b: xor rax, r11
    rax = t145;

    // 0x140a6e86e: imul rax, r11
    rax = t146;

    // 0x140a6e872: mov rcx, rax
    rcx = v4955;

    // 0x140a6e875: shr rcx, 0x3c
    rcx = t147;

    // 0x140a6e879: mov r15, rax
    r15 = v4955;

    // 0x140a6e87c: shr r15, 0x20
    r15 = t148;

    // 0x140a6e880: shr r15, cl
    r15 = t149;

    // 0x140a6e883: xor r15, rax
    r15 = t150;

    // 0x140a6e886: imul r15, r11
    r15 = t151;

    // 0x140a6e88a: xor r15, r10
    r15 = t152;

    // 0x140a6e895: mov rcx, r15
    rcx = v4995;

    // 0x140a6e898: sub rcx, rsi
    rcx = t153;

    // 0x140a6e89b: sub rcx, rdi
    rcx = t154;

    // 0x140a6e89e: sub rcx, rdx
    rcx = t155;

    // 0x140a6e8a1: sub rcx, r8
    rcx = t156;

    // 0x140a6e8ae: add rax, rcx
    rax = t157;

    // 0x140a6e8b1: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x140a6e8bc: add r9, rcx
    r9 = t158;

    // 0x140a6e8bf: add r9, r8
    r9 = t159;

    // 0x140a6e8cc: add rcx, r9
    rcx = t160;

    // 0x140a6e8cf: imul rax, r12
    rax = t161;

    // 0x140a6e8d3: add rcx, rax
    rcx = t162;

    // 0x140a6e8db: mov r9, qword ptr [r14 + 8]
    r9 = v2048;

    // 0x140a6e8df: mov rcx, qword ptr [r14 + 0xf8]
    rcx = v2053;

    // 0x140a6e8ee: sub r9, rcx
    r9 = t163;

    // 0x140a6e8f1: mov r13, qword ptr [rsp + 0x40]
    r13 = v3677;

    // 0x140a6e8f6: mov rsi, r13
    rsi = v5142;

    // 0x140a6e8f9: imul rsi, r9
    rsi = t164;

    // 0x140a6e8fd: mov rax, qword ptr [r14 + 0x150]
    rax = v2403;

    // 0x140a6e904: mov r10, r14
    r10 = v4840;

    // 0x140a6e907: add rcx, rsi
    rcx = t165;

    // 0x140a6e90a: sub rax, rcx
    rax = t166;

    // 0x140a6e90d: mov rdx, qword ptr [rsp + 0x48]
    rdx = v3865;

    // 0x140a6e912: imul rax, rdx
    rax = v5162;

    // 0x140a6e916: add rsi, rax
    rsi = t167;

    // 0x140a6e919: sub r9, rsi
    r9 = t168;

    // 0x140a6e933: mov rdi, qword ptr [r14 + 0x120]
    rdi = v2057;

    // 0x140a6e942: sub rdi, rcx
    rdi = t169;

    // 0x140a6e945: mov rsi, qword ptr [rsp + 0x68]
    rsi = v2852;

    // 0x140a6e94a: sub rsi, rcx
    rsi = t170;

    // 0x140a6e94d: add rcx, rax
    rcx = t171;

    // 0x140a6e950: sub rdi, rax
    rdi = t172;

    // 0x140a6e953: add rsi, r8
    rsi = t173;

    // 0x140a6e956: sub rsi, rax
    rsi = t174;

    // 0x140a6e959: mov r14, qword ptr [rsp + 0x38]
    r14 = v3983;

    // 0x140a6e95e: mov rax, r14
    rax = v5275;

    // 0x140a6e965: mov r8, qword ptr [rsp + 0x50]
    r8 = v4524;

    // 0x140a6e96a: or r8, qword ptr [rsp + 0x60]
    r8 = t175;

    // 0x140a6e974: sub rdi, rax
    rdi = v5251;

    // 0x140a6e977: imul rdi, r8
    rdi = t176;

    // 0x140a6e97b: sub rsi, rax
    rsi = v5267;

    // 0x140a6e97e: add rax, rdi
    rax = v5311;

    // 0x140a6e981: sub rsi, rdi
    rsi = t177;

    // 0x140a6e984: add rcx, rax
    rcx = t178;

    // 0x140a6e987: sub r9, rax
    r9 = t179;

    // 0x140a6e994: add rsi, rax
    rsi = t180;

    // 0x140a6e997: mov r15, qword ptr [rsp + 0x28]
    r15 = v4812;

    // 0x140a6e99c: imul rsi, r15
    rsi = v5357;

    // 0x140a6e9a0: add rcx, rsi
    rcx = t181;

    // 0x140a6e9a3: sub r9, rsi
    r9 = t182;

    // 0x140a6e9a6: mov r11, r12
    r11 = v4944;

    // 0x140a6e9a9: imul r9, r12
    r9 = t183;

    // 0x140a6e9ad: add r9, rcx
    r9 = t184;

    // 0x140a6e9c0: mov rsi, qword ptr [r10 + 0x30]
    rsi = v2050;

    // 0x140a6e9c4: mov rax, qword ptr [r10 + 0x100]
    rax = v2055;

    // 0x140a6e9cb: sub rsi, rax
    rsi = t185;

    // 0x140a6e9e6: mov rdi, qword ptr [rsp + 0x20]
    rdi = v2987;

    // 0x140a6e9eb: or rdi, rcx
    rdi = v5448;

    // 0x140a6e9ee: or rdi, r12
    rdi = v4944;

    // 0x140a6e9fb: imul rsi, rdi
    rsi = t186;

    // 0x140a6e9ff: add rsi, rax
    rsi = t187;

    // 0x140a6ea0f: mov r9d, ebp
    r9 = t188;

    // 0x140a6ea12: and r9d, ecx
    r9 = t189;

    // 0x140a6ea15: mov eax, ebp
    rax = t190;

    // 0x140a6ea17: and eax, 0x1476089e
    rax = t191;

    // 0x140a6ea1c: add eax, eax
    rax = t192;

    // 0x140a6ea1e: lea r10d, [rbp + 0x3476089e]
    r10 = t193;

    // 0x140a6ea25: and r10d, ecx
    r10 = t194;

    // 0x140a6ea28: neg eax
    rax = t195;

    // 0x140a6ea2a: add eax, ebp
    rax = t196;

    // 0x140a6ea2c: add eax, 0x3476089e
    rax = t197;

    // 0x140a6ea31: and eax, ecx
    rax = t198;

    // 0x140a6ea33: mov rsi, rbp
    rsi = v4087;

    // 0x140a6ea36: shr rsi, 0x1e
    rsi = t199;

    // 0x140a6ea3a: mov ebx, esi
    rbx = t200;

    // 0x140a6ea3c: and ebx, ecx
    rbx = t201;

    // 0x140a6ea3e: mov r8, rbp
    r8 = v4087;

    // 0x140a6ea41: shr r8, 0x1d
    r8 = t202;

    // 0x140a6ea45: and r8d, 0x3bacc7fd
    r8 = t203;

    // 0x140a6ea51: seta dil
    rdi = t204;

    // 0x140a6ea58: adc esi, 0x1dd663fe
    rsi = t205;

    // 0x140a6ea5e: mov r9d, esi
    r9 = t205;

    // 0x140a6ea61: sub r9d, r8d
    r9 = t206;

    // 0x140a6ea64: sub r9d, edi
    r9 = t207;

    // 0x140a6ea67: mov r10d, r9d
    r10 = t207;

    // 0x140a6ea6a: shl r9, 0x1e
    r9 = t208;

    // 0x140a6ea6e: or rax, r9
    rax = t209;

    // 0x140a6ea71: and r10d, ecx
    r10 = t210;

    // 0x140a6ea74: and esi, ecx
    rsi = t211;

    // 0x140a6ea76: shr rbp, 0x3c
    rbp = t212;

    // 0x140a6ea7c: adc bpl, 0
    rbp = t213;

    // 0x140a6ea80: add r8d, edi
    r8 = t214;

    // 0x140a6ea83: neg r8d
    r8 = t215;

    // 0x140a6ea8d: sete cl
    rcx = t216;

    // 0x140a6ea90: and dil, cl
    rdi = t217;

    // 0x140a6ea96: seta cl
    rcx = t218;

    // 0x140a6ea99: or cl, dil
    rcx = t219;

    // 0x140a6eaa6: and r12, rax
    r12 = t220;

    // 0x140a6eaa9: sub bpl, cl
    rbp = t221;

    // 0x140a6eaac: movzx eax, bpl
    rax = t222;

    // 0x140a6eab0: shl rax, 0x3c
    rax = t223;

    // 0x140a6eab4: or r12, rax
    r12 = t224;

    // 0x140a6eab7: mov rax, r13
    rax = v5142;

    // 0x140a6eaba: or rax, rdx
    rax = t225;

    // 0x140a6eabd: or rax, r15
    rax = t226;

    // 0x140a6eac0: or rax, qword ptr [rsp + 0x10]
    rax = t227;

    // 0x140a6eac5: or r14, r11
    r14 = v5387;

    // 0x140a6eac8: or r14, rax
    r14 = t228;

    // 0x140a6ead5: mov rdx, qword ptr [rsp + 0x30]
    rdx = v4645;

    // 0x140a6eada: mov r9, rdx
    r9 = v5888;

    // 0x140a6eadd: and r9, rcx
    r9 = t229;

    // 0x140a6eae0: mov rsi, qword ptr [rsp + 0x58]
    rsi = v3638;

    // 0x140a6eae5: mov rax, rsi
    rax = v5899;

    // 0x140a6eaeb: mov r10, rdx
    r10 = v5888;

    // 0x140a6eaee: mov r14, rdx
    r14 = v5888;

    // 0x140a6eaf1: shr r10, 0x1b
    r10 = t230;

    // 0x140a6eaf5: and r10, rcx
    r10 = t231;

    // 0x140a6eaf8: mov rdx, rsi
    rdx = v5899;

    // 0x140a6eb0a: mov rdi, r9
    rdi = v5892;

    // 0x140a6eb11: mov r8, r10
    r8 = v5921;

    // 0x140a6eb18: mov rbx, r8
    rbx = v5963;

    // 0x140a6eb1f: add rbx, r9
    rbx = v5957;

    // 0x140a6eb26: mov rbp, rdi
    rbp = v5984;

    // 0x140a6eb2d: add rbp, rbx
    rbp = v5976;

    // 0x140a6eb3a: add r11, r11
    r11 = v6007;

    // 0x140a6eb47: add r15, rbp
    r15 = v6022;

    // 0x140a6eb4a: mov r13, r15
    r13 = v6024;

    // 0x140a6eb4d: sub r15, r11
    r15 = v6024;

    // 0x140a6eb54: mov rdx, r14
    rdx = v5912;

    // 0x140a6eb57: shr rdx, 0x36
    rdx = t232;

    // 0x140a6eb5e: mov r11, qword ptr [rsp + 0x80]
    r11 = v5152;

    // 0x140a6eb6f: sub r14, r12
    r14 = t233;

    // 0x140a6eb72: mov rax, qword ptr [rsp + 8]
    rax = v5868;

    // 0x140a6eb77: imul rax, r14
    rax = t234;

    // 0x140a6eb7b: add rax, r12
    rax = t235;

    // 0x140a6eb93: mov r12, rbp
    r12 = v5997;

    // 0x140a6eba6: mov rbp, rax
    rbp = v6116;

    // 0x140a6ebcd: mov rdx, qword ptr [r11 + 0x170]
    rdx = v2049;

    // 0x140a6ebde: mov rdi, qword ptr [rsp + 0xf0]
    rdi = v3089;

    // 0x140a6ebe6: mov r8, qword ptr [rsp + 0xe8]
    r8 = v3307;

    // 0x140a6ec29: mov r8, qword ptr [rsp + 0xd0]
    r8 = v4372;

    // 0x140a6ec31: or r8, qword ptr [rsp + 0xd8]
    r8 = t236;

    // 0x140a6ec39: mov rcx, qword ptr [rsp + 0x58]
    rcx = v3638;

    // 0x140a6ec3e: mov rax, rcx
    rax = v6357;

    // 0x140a6ec46: mov r10, qword ptr [rsp + 0x20]
    r10 = v5475;

    // 0x140a6ec4b: imul rax, r10
    rax = t237;

    // 0x140a6ec4f: add rax, rbp
    rax = t238;

    // 0x140a6ec52: mov r9, qword ptr [rsp + 0xb8]
    r9 = v5121;

    // 0x140a6ec5a: sub r9, rcx
    r9 = v6385;

    // 0x140a6ec5d: mov r15, qword ptr [rsp + 0x78]
    r15 = v4944;

    // 0x140a6ec62: mov rsi, r15
    rsi = v6395;

    // 0x140a6ec65: mov rdi, qword ptr [rsp + 0x28]
    rdi = v4812;

    // 0x140a6ec6a: or rsi, rdi
    rsi = t239;

    // 0x140a6ec71: mov r13, qword ptr [rsp + 0x90]
    r13 = v5435;

    // 0x140a6ec7c: or r8, qword ptr [rsp + 0xe0]
    r8 = t240;

    // 0x140a6ec84: mov r8, qword ptr [rsp + 0x18]
    r8 = v5100;

    // 0x140a6ec8c: mov r8, qword ptr [rsp + 0x98]
    r8 = v5393;

    // 0x140a6ec98: mov r8, qword ptr [rsp + 0x88]
    r8 = v5508;

    // 0x140a6eca4: mov r8, qword ptr [rsp + 8]
    r8 = v6088;

    // 0x140a6ecb4: mov r12, r11
    r12 = v6059;

    // 0x140a6ecb7: setne al
    rax = t241;

    // 0x140a6ecba: or al, bl
    rax = t241;

    // 0x140a6ecbc: and al, r13b
    rax = t242;

    // 0x140a6ecbf: movzx eax, al
    rax = t243;

    // 0x140a6ecc2: or rax, rsi
    rax = t244;

    // 0x140a6ecc5: imul rax, r9
    rax = t245;

    // 0x140a6ecc9: add rax, rcx
    rax = v6518;

    // 0x140a6ecd3: mov rsi, qword ptr [rsp + 0xa8]
    rsi = v5194;

    // 0x140a6ece0: mov r8, qword ptr [rsp + 0xb0]
    r8 = v5212;

    // 0x140a6ece8: sub r8, rsi
    r8 = t246;

    // 0x140a6ecf5: add rax, r8
    rax = t247;

    // 0x140a6ecf8: imul rax, r10
    rax = t248;

    // 0x140a6ed09: add rsi, rax
    rsi = t249;

    // 0x140a6ed13: mov rax, qword ptr [rsp + 0xf8]
    rax = v2820;

    // 0x140a6ed1b: or rax, qword ptr [rsp + 0xa0]
    rax = v5448;

    // 0x140a6ed23: mov rsi, qword ptr [rsp + 0x30]
    rsi = v4645;

    // 0x140a6ed28: sub rsi, rcx
    rsi = v6613;

    // 0x140a6ed2b: or rax, rdi
    rax = v6399;

    // 0x140a6ed2e: mov rbx, rdi
    rbx = v6399;

    // 0x140a6ed31: mov r10, qword ptr [rsp + 0x38]
    r10 = v3983;

    // 0x140a6ed36: or rax, r10
    rax = v6623;

    // 0x140a6ed39: mov r13, qword ptr [rsp + 0x10]
    r13 = v5285;

    // 0x140a6ed3e: or rax, r13
    rax = t250;

    // 0x140a6ed41: or rax, r15
    rax = t251;

    // 0x140a6ed44: imul rax, rsi
    rax = t252;

    // 0x140a6ed48: add rax, rcx
    rax = v6657;

    // 0x140a6ed52: mov r8, qword ptr [rsp + 0x70]
    r8 = v5831;

    // 0x140a6ed57: sub rdx, r8
    rdx = t253;

    // 0x140a6ed5a: mov rcx, rdx
    rcx = v6682;

    // 0x140a6ed5d: mov r11, qword ptr [rsp + 0x40]
    r11 = v3677;

    // 0x140a6ed62: imul rcx, r11
    rcx = t254;

    // 0x140a6ed66: sub r14, rcx
    r14 = t255;

    // 0x140a6ed69: mov rsi, r14
    rsi = v6698;

    // 0x140a6ed6c: mov r9, qword ptr [rsp + 0x48]
    r9 = v3865;

    // 0x140a6ed71: imul rsi, r9
    rsi = v6706;

    // 0x140a6ed75: lea rax, [rcx + r8]
    rax = t256;

    // 0x140a6ed79: add rax, rsi
    rax = t257;

    // 0x140a6ed7c: add rcx, rsi
    rcx = t258;

    // 0x140a6ed7f: sub rdx, rcx
    rdx = t259;

    // 0x140a6ed82: mov rdi, rdx
    rdi = v6732;

    // 0x140a6ed89: add rsi, rdi
    rsi = v6710;

    // 0x140a6ed8c: sub r14, rsi
    r14 = t260;

    // 0x140a6ed8f: imul r14, r13
    r14 = t261;

    // 0x140a6ed93: add rcx, r8
    rcx = t262;

    // 0x140a6ed96: add rcx, rdi
    rcx = v6766;

    // 0x140a6ed99: sub rbp, rcx
    rbp = t263;

    // 0x140a6ed9c: lea rcx, [rdi + r14]
    rcx = v6762;

    // 0x140a6eda0: sub rbp, r14
    rbp = t264;

    // 0x140a6eda3: add rax, rcx
    rax = t265;

    // 0x140a6eda6: sub rdx, rcx
    rdx = t266;

    // 0x140a6eda9: imul rbp, rbx
    rbp = v6792;

    // 0x140a6edad: add rax, rbp
    rax = t267;

    // 0x140a6edb0: sub rdx, rbp
    rdx = t268;

    // 0x140a6edb3: imul rdx, r15
    rdx = t269;

    // 0x140a6edb7: add rdx, rax
    rdx = t270;

    // 0x140a6edd4: add rax, qword ptr [rsp + 0xc8]
    rax = t271;

    // 0x140a6ede4: mov rsi, r10
    rsi = v6632;

    // 0x140a6ede7: or rsi, r9
    rsi = v6708;

    // 0x140a6edf4: imul rdx, r11
    rdx = t272;

    // 0x140a6ee02: add rax, rdx
    rax = t273;

    // 0x140a6ee05: imul rax, rsi
    rax = v6905;

    // 0x140a6ee09: sub rdx, rax
    rdx = t274;

    // 0x140a6ee16: add rsi, rdx
    rsi = t275;

    // 0x140a6ee19: imul rsi, qword ptr [rsp + 0x60]
    rsi = v6927;

    // 0x140a6ee29: imul r11, rdi
    r11 = t276;

    // 0x140a6ee2d: sub rdx, rsi
    rdx = t277;

    // 0x140a6ee30: add rdi, rdx
    rdi = t278;

    // 0x140a6ee33: imul rdi, qword ptr [rsp + 0x50]
    rdi = t279;

    // 0x140a6ee39: sub rdx, rdi
    rdx = t280;

    // 0x140a6ee46: add r8, rdx
    r8 = t281;

    // 0x140a6ee49: imul r8, rbx
    r8 = v6975;

    // 0x140a6ee4d: sub rdx, r8
    rdx = t282;

    // 0x140a6ee5a: add r9, rdx
    r9 = t283;

    // 0x140a6ee5d: imul r9, r15
    r9 = t284;

    // 0x140a6ee61: add r11, qword ptr [rsp + 0x100]
    r11 = t285;

    // 0x140a6ee69: add r11, rax
    r11 = t286;

    // 0x140a6ee6c: add r11, rsi
    r11 = t287;

    // 0x140a6ee6f: add r11, rdi
    r11 = t288;

    // 0x140a6ee72: add r11, r8
    r11 = t289;

    // 0x140a6ee75: add r11, r9
    r11 = t290;

    // 0x140a6ee82: add rax, r11
    rax = t291;

    // 0x140a6ee85: add rax, qword ptr [rsp + 0x18]
    rax = t292;

    // 0x140a6ee91: pop rbp
    rbp = v2057;

    // 0x14042fe75: mov rsp, r12
    rsp = v6489;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6439;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6452;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6465;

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
    rax = v6377;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6522;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6585;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6661;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6840;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fb85: mov rsi, rcx
    rsi = v7101;

    // 0x14000fb92: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14000fb9c: mov r10, r8
    r10 = v7107;

    // 0x14000fb9f: imul r10, r9
    r10 = t293;

    // 0x14000fba3: mov rbx, r10
    rbx = v7243;

    // 0x14000fba6: shr rbx, 0x20
    rbx = t294;

    // 0x14000fbaa: mov rcx, r10
    rcx = v7243;

    // 0x14000fbad: shr rcx, 0x3c
    rcx = t295;

    // 0x14000fbb1: shr rbx, cl
    rbx = t296;

    // 0x14000fbb4: xor rbx, r10
    rbx = t297;

    // 0x14000fbb7: imul rbx, r9
    rbx = t298;

    // 0x14000fbbb: xor rbx, r8
    rbx = t299;

    // 0x14000fbc1: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000fbd4: imul rcx, rbx
    rcx = t300;

    // 0x14000fbe2: xor rdi, r8
    rdi = t301;

    // 0x14000fbe5: xor rdi, rcx
    rdi = t302;

    // 0x14000fbe8: imul rbx, rax
    rbx = t303;

    // 0x14000fbf3: sub rax, rbx
    rax = t304;

    // 0x14000fbf6: mov rcx, rdi
    rcx = v7318;

    // 0x14000fbf9: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t305;
    *(uint8_t*)0x7fff001fee4e = t306;
    *(uint8_t*)0x7fff001fee4d = t307;
    *(uint8_t*)0x7fff001fee4c = t308;
    *(uint8_t*)0x7fff001fee4b = t309;
    *(uint8_t*)0x7fff001fee4a = t310;
    *(uint8_t*)0x7fff001fee49 = t311;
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
    *(uint8_t*)0x7fff001fee77 = t312;
    *(uint8_t*)0x7fff001fee76 = t313;
    *(uint8_t*)0x7fff001fee75 = t314;
    *(uint8_t*)0x7fff001fee74 = t315;
    *(uint8_t*)0x7fff001fee73 = t316;
    *(uint8_t*)0x7fff001fee72 = t317;
    *(uint8_t*)0x7fff001fee71 = t318;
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
    *(uint8_t*)0x7fff001fee97 = t319;
    *(uint8_t*)0x7fff001fee96 = t320;
    *(uint8_t*)0x7fff001fee95 = t321;
    *(uint8_t*)0x7fff001fee94 = t322;
    *(uint8_t*)0x7fff001fee93 = t323;
    *(uint8_t*)0x7fff001fee92 = t324;
    *(uint8_t*)0x7fff001fee91 = t325;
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
    *(uint8_t*)0x7fff001feecf = t326;
    *(uint8_t*)0x7fff001feece = t327;
    *(uint8_t*)0x7fff001feecd = t328;
    *(uint8_t*)0x7fff001feecc = t329;
    *(uint8_t*)0x7fff001feecb = t330;
    *(uint8_t*)0x7fff001feeca = t331;
    *(uint8_t*)0x7fff001feec9 = t332;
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
    *(uint8_t*)0x7fff001fee27 = t333;
    *(uint8_t*)0x7fff001fee26 = t334;
    *(uint8_t*)0x7fff001fee25 = t335;
    *(uint8_t*)0x7fff001fee24 = t336;
    *(uint8_t*)0x7fff001fee23 = t337;
    *(uint8_t*)0x7fff001fee22 = t338;
    *(uint8_t*)0x7fff001fee21 = t339;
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
    *(uint8_t*)0x7fff001fef2f = t340;
    *(uint8_t*)0x7fff001fef2e = t341;
    *(uint8_t*)0x7fff001fef2d = t342;
    *(uint8_t*)0x7fff001fef2c = t343;
    *(uint8_t*)0x7fff001fef2b = t344;
    *(uint8_t*)0x7fff001fef2a = t345;
    *(uint8_t*)0x7fff001fef29 = t346;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t347;
    *(uint8_t*)0x7fff001fef3e = t348;
    *(uint8_t*)0x7fff001fef3d = t349;
    *(uint8_t*)0x7fff001fef3c = t350;
    *(uint8_t*)0x7fff001fef3b = t351;
    *(uint8_t*)0x7fff001fef3a = t352;
    *(uint8_t*)0x7fff001fef39 = t353;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t354;
    *(uint8_t*)0x7fff001fef46 = t355;
    *(uint8_t*)0x7fff001fef45 = t356;
    *(uint8_t*)0x7fff001fef44 = t357;
    *(uint8_t*)0x7fff001fef43 = t358;
    *(uint8_t*)0x7fff001fef42 = t359;
    *(uint8_t*)0x7fff001fef41 = t360;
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
    *(uint8_t*)0x7fff001fef67 = t361;
    *(uint8_t*)0x7fff001fef66 = t362;
    *(uint8_t*)0x7fff001fef65 = t363;
    *(uint8_t*)0x7fff001fef64 = t364;
    *(uint8_t*)0x7fff001fef63 = t365;
    *(uint8_t*)0x7fff001fef62 = t366;
    *(uint8_t*)0x7fff001fef61 = t367;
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
    *(uint8_t*)0x7fff001fef97 = t368;
    *(uint8_t*)0x7fff001fef96 = t369;
    *(uint8_t*)0x7fff001fef95 = t370;
    *(uint8_t*)0x7fff001fef94 = t371;
    *(uint8_t*)0x7fff001fef93 = t372;
    *(uint8_t*)0x7fff001fef92 = t373;
    *(uint8_t*)0x7fff001fef91 = t374;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t375;
    *(uint8_t*)0x7fff001fef9e = t376;
    *(uint8_t*)0x7fff001fef9d = t377;
    *(uint8_t*)0x7fff001fef9c = t378;
    *(uint8_t*)0x7fff001fef9b = t379;
    *(uint8_t*)0x7fff001fef9a = t380;
    *(uint8_t*)0x7fff001fef99 = t381;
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
    *(uint8_t*)0x7fff001fefb7 = t382;
    *(uint8_t*)0x7fff001fefb6 = t383;
    *(uint8_t*)0x7fff001fefb5 = t384;
    *(uint8_t*)0x7fff001fefb4 = t385;
    *(uint8_t*)0x7fff001fefb3 = t386;
    *(uint8_t*)0x7fff001fefb2 = t387;
    *(uint8_t*)0x7fff001fefb1 = t388;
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

    // 0x14038f9b8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400a768a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400a769b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a6e0ff: push rbp
    *(uint8_t*)0x7fff001fee37 = t361;
    *(uint8_t*)0x7fff001fee36 = t362;
    *(uint8_t*)0x7fff001fee35 = t363;
    *(uint8_t*)0x7fff001fee34 = t364;
    *(uint8_t*)0x7fff001fee33 = t365;
    *(uint8_t*)0x7fff001fee32 = t366;
    *(uint8_t*)0x7fff001fee31 = t367;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a6e12d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x3d8bf242fd6fc069;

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
    *(bytes<0>*)<sym> = 0x3d8bf242fd6fc06a;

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
    *(bytes<0>*)<sym> = 0x1e6e17ee4c083c53;

    // 0x140a6e188: setb byte ptr [rsp + 7]
    *(uint8_t*)0x7fff001fed2f = 0x0;

    // 0x140a6e199: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x1e6e17ee4c083c54;

    // 0x140a6e1d3: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x107c21f7554322fb;

    // 0x140a6e1da: mov qword ptr [rsp + 0x20], r8
    *(uint64_t*)0x7fff001fed48 = v2987;

    // 0x140a6e1eb: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x107c21f7554322fc;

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
    *(uint8_t*)0x7fff001fee11 = 0xfb;
    *(uint64_t*)0x7fff001fee10 = v3307;

    // 0x140a6e3f8: cmp r10, rcx
    *(bytes<0>*)<sym> = t389;

    // 0x140a6e432: and r10d, ebx
    *(bytes<0>*)<sym> = t390;

    // 0x140a6e438: mov qword ptr [rsp + 0x40], r10
    *(uint8_t*)0x7fff001fed6f = t391;
    *(uint8_t*)0x7fff001fed6e = t392;
    *(uint8_t*)0x7fff001fed6d = t393;
    *(uint8_t*)0x7fff001fed6c = t394;
    *(uint8_t*)0x7fff001fed6b = t395;
    *(uint8_t*)0x7fff001fed6a = t396;
    *(uint8_t*)0x7fff001fed69 = t397;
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
    *(uint8_t*)0x7fff001fee0f = t398;
    *(uint8_t*)0x7fff001fee0e = t399;
    *(uint8_t*)0x7fff001fee0d = t400;
    *(uint8_t*)0x7fff001fee0c = t401;
    *(uint8_t*)0x7fff001fee0b = t402;
    *(uint8_t*)0x7fff001fee0a = t403;
    *(uint8_t*)0x7fff001fee09 = t404;
    *(uint64_t*)0x7fff001fee08 = v4252;

    // 0x140a6e664: mov qword ptr [rsp + 0xd8], rcx
    *(uint8_t*)0x7fff001fee07 = t405;
    *(uint8_t*)0x7fff001fee06 = t406;
    *(uint8_t*)0x7fff001fee05 = t407;
    *(uint8_t*)0x7fff001fee04 = t408;
    *(uint8_t*)0x7fff001fee03 = t409;
    *(uint8_t*)0x7fff001fee02 = t410;
    *(uint8_t*)0x7fff001fee01 = t411;
    *(uint64_t*)0x7fff001fee00 = v4332;

    // 0x140a6e686: mov qword ptr [rsp + 0xd0], rcx
    *(uint8_t*)0x7fff001fedff = t412;
    *(uint8_t*)0x7fff001fedfe = t413;
    *(uint8_t*)0x7fff001fedfd = t414;
    *(uint8_t*)0x7fff001fedfc = t415;
    *(uint8_t*)0x7fff001fedfb = t416;
    *(uint8_t*)0x7fff001fedfa = t417;
    *(uint8_t*)0x7fff001fedf9 = t418;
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
    *(bytes<0>*)<sym> = t419;

    // 0x140a6e6fd: mov qword ptr [rsp + 0x50], r15
    *(uint8_t*)0x7fff001fed7f = t420;
    *(uint8_t*)0x7fff001fed7e = t421;
    *(uint8_t*)0x7fff001fed7d = t422;
    *(uint8_t*)0x7fff001fed7c = t423;
    *(uint8_t*)0x7fff001fed7b = t424;
    *(uint8_t*)0x7fff001fed7a = t425;
    *(uint8_t*)0x7fff001fed79 = t426;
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
    *(uint8_t*)0x7fff001fed5f = t427;
    *(uint8_t*)0x7fff001fed5e = t428;
    *(uint8_t*)0x7fff001fed5d = t429;
    *(uint8_t*)0x7fff001fed5c = t430;
    *(uint8_t*)0x7fff001fed5b = t431;
    *(uint8_t*)0x7fff001fed5a = t432;
    *(uint8_t*)0x7fff001fed59 = t433;
    *(uint64_t*)0x7fff001fed58 = v4645;

    // 0x140a6e84b: cmp r13, rcx
    *(bytes<0>*)<sym> = t434;

    // 0x140a6e858: movzx ecx, bl
    *(bytes<0>*)<sym> = t435;
    *(bytes<0>*)<sym> = t436;

    // 0x140a6e85b: and r11d, ecx
    *(bytes<0>*)<sym> = t437;

    // 0x140a6e88d: mov qword ptr [rsp + 0xc8], r15
    *(uint8_t*)0x7fff001fedf7 = t438;
    *(uint8_t*)0x7fff001fedf6 = t439;
    *(uint8_t*)0x7fff001fedf5 = t440;
    *(uint8_t*)0x7fff001fedf4 = t441;
    *(uint8_t*)0x7fff001fedf3 = t442;
    *(uint8_t*)0x7fff001fedf2 = t443;
    *(uint8_t*)0x7fff001fedf1 = t444;
    *(uint64_t*)0x7fff001fedf0 = v4995;

    // 0x140a6e8b4: mov qword ptr [rsp + 0xc0], rcx
    *(uint8_t*)0x7fff001fedef = 0x74;
    *(uint8_t*)0x7fff001fedee = 0x80;
    *(uint8_t*)0x7fff001feded = 0x42;
    *(uint8_t*)0x7fff001fedec = 0x33;
    *(uint8_t*)0x7fff001fedeb = 0xf7;
    *(uint8_t*)0x7fff001fedea = 0xdd;
    *(uint8_t*)0x7fff001fede9 = 0x2b;
    *(uint64_t*)0x7fff001fede8 = v5057;

    // 0x140a6e8d6: mov qword ptr [rsp + 0x18], rcx
    *(uint8_t*)0x7fff001fed47 = t445;
    *(uint8_t*)0x7fff001fed46 = t446;
    *(uint8_t*)0x7fff001fed45 = t447;
    *(uint8_t*)0x7fff001fed44 = t448;
    *(uint8_t*)0x7fff001fed43 = t449;
    *(uint8_t*)0x7fff001fed42 = t450;
    *(uint8_t*)0x7fff001fed41 = t451;
    *(uint64_t*)0x7fff001fed40 = v5100;

    // 0x140a6e8e6: mov qword ptr [rsp + 0xb8], rcx
    *(uint8_t*)0x7fff001fede7 = t452;
    *(uint8_t*)0x7fff001fede6 = t453;
    *(uint8_t*)0x7fff001fede5 = t454;
    *(uint8_t*)0x7fff001fede4 = t455;
    *(uint8_t*)0x7fff001fede3 = t456;
    *(uint8_t*)0x7fff001fede2 = t457;
    *(uint8_t*)0x7fff001fede1 = t458;
    *(uint64_t*)0x7fff001fede0 = v5121;

    // 0x140a6e92b: mov qword ptr [rsp + 0xa8], r8
    *(uint8_t*)0x7fff001fedd7 = 0x5b;
    *(uint8_t*)0x7fff001fedd6 = 0xc3;
    *(uint8_t*)0x7fff001fedd5 = 0xa;
    *(uint8_t*)0x7fff001fedd4 = 0x45;
    *(uint8_t*)0x7fff001fedd3 = 0x53;
    *(uint8_t*)0x7fff001fedd2 = 0xf;
    *(uint8_t*)0x7fff001fedd1 = 0x8e;
    *(uint64_t*)0x7fff001fedd0 = v5194;

    // 0x140a6e93a: mov qword ptr [rsp + 0xb0], rdi
    *(uint8_t*)0x7fff001feddf = t459;
    *(uint8_t*)0x7fff001fedde = t460;
    *(uint8_t*)0x7fff001feddd = t461;
    *(uint8_t*)0x7fff001feddc = t462;
    *(uint8_t*)0x7fff001feddb = t463;
    *(uint8_t*)0x7fff001fedda = t464;
    *(uint8_t*)0x7fff001fedd9 = t465;
    *(uint64_t*)0x7fff001fedd8 = v5212;

    // 0x140a6e96f: mov qword ptr [rsp + 0x10], r8
    *(uint8_t*)0x7fff001fed3f = t466;
    *(uint8_t*)0x7fff001fed3e = t467;
    *(uint8_t*)0x7fff001fed3d = t468;
    *(uint8_t*)0x7fff001fed3c = t469;
    *(uint8_t*)0x7fff001fed3b = t470;
    *(uint8_t*)0x7fff001fed3a = t471;
    *(uint8_t*)0x7fff001fed39 = t472;
    *(uint64_t*)0x7fff001fed38 = v5285;

    // 0x140a6e9b0: mov qword ptr [rsp + 0x98], r9
    *(uint8_t*)0x7fff001fedc7 = t473;
    *(uint8_t*)0x7fff001fedc6 = t474;
    *(uint8_t*)0x7fff001fedc5 = t475;
    *(uint8_t*)0x7fff001fedc4 = t476;
    *(uint8_t*)0x7fff001fedc3 = t477;
    *(uint8_t*)0x7fff001fedc2 = t478;
    *(uint8_t*)0x7fff001fedc1 = t479;
    *(uint64_t*)0x7fff001fedc0 = v5393;

    // 0x140a6e9b8: mov qword ptr [rsp + 0x80], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v5152;

    // 0x140a6e9d3: mov qword ptr [rsp + 0x90], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5435;

    // 0x140a6e9de: mov qword ptr [rsp + 0xa0], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5448;

    // 0x140a6e9f1: mov qword ptr [rsp + 0x20], rdi
    *(uint8_t*)0x7fff001fed4f = t480;
    *(uint8_t*)0x7fff001fed4e = t481;
    *(uint8_t*)0x7fff001fed4d = t482;
    *(uint8_t*)0x7fff001fed4c = t483;
    *(uint8_t*)0x7fff001fed4b = t484;
    *(uint8_t*)0x7fff001fed4a = t485;
    *(uint8_t*)0x7fff001fed49 = t486;
    *(uint64_t*)0x7fff001fed48 = v5475;

    // 0x140a6e9f6: mov qword ptr [rsp + 0x78], r12
    *(uint8_t*)0x7fff001feda7 = t487;
    *(uint8_t*)0x7fff001feda6 = t488;
    *(uint8_t*)0x7fff001feda5 = t489;
    *(uint8_t*)0x7fff001feda4 = t490;
    *(uint8_t*)0x7fff001feda3 = t484;
    *(uint8_t*)0x7fff001feda2 = t485;
    *(uint8_t*)0x7fff001feda1 = t486;
    *(uint64_t*)0x7fff001feda0 = v4944;

    // 0x140a6ea02: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fedb7 = t491;
    *(uint8_t*)0x7fff001fedb6 = t492;
    *(uint8_t*)0x7fff001fedb5 = t493;
    *(uint8_t*)0x7fff001fedb4 = t494;
    *(uint8_t*)0x7fff001fedb3 = t495;
    *(uint8_t*)0x7fff001fedb2 = t496;
    *(uint8_t*)0x7fff001fedb1 = t497;
    *(uint64_t*)0x7fff001fedb0 = v5508;

    // 0x140a6ea0f: mov r9d, ebp
    *(bytes<0>*)<sym> = t498;

    // 0x140a6ea12: and r9d, ecx
    *(bytes<0>*)<sym> = t499;

    // 0x140a6ea15: mov eax, ebp
    *(bytes<0>*)<sym> = t498;

    // 0x140a6ea17: and eax, 0x1476089e
    *(bytes<0>*)<sym> = t500;

    // 0x140a6ea1c: add eax, eax
    *(bytes<0>*)<sym> = t501;

    // 0x140a6ea1e: lea r10d, [rbp + 0x3476089e]
    *(bytes<0>*)<sym> = t502;

    // 0x140a6ea25: and r10d, ecx
    *(bytes<0>*)<sym> = t503;

    // 0x140a6ea28: neg eax
    *(bytes<0>*)<sym> = t504;

    // 0x140a6ea2a: add eax, ebp
    *(bytes<0>*)<sym> = t505;

    // 0x140a6ea2c: add eax, 0x3476089e
    *(bytes<0>*)<sym> = t506;

    // 0x140a6ea31: and eax, ecx
    *(bytes<0>*)<sym> = t507;

    // 0x140a6ea3a: mov ebx, esi
    *(bytes<0>*)<sym> = t508;

    // 0x140a6ea3c: and ebx, ecx
    *(bytes<0>*)<sym> = t509;

    // 0x140a6ea45: and r8d, 0x3bacc7fd
    *(bytes<0>*)<sym> = t510;

    // 0x140a6ea4e: cmp eax, r10d
    *(bytes<0>*)<sym> = t511;

    // 0x140a6ea55: cmp r10d, r9d
    *(bytes<0>*)<sym> = t512;

    // 0x140a6ea58: adc esi, 0x1dd663fe
    *(bytes<0>*)<sym> = t513;

    // 0x140a6ea61: sub r9d, r8d
    *(bytes<0>*)<sym> = t514;

    // 0x140a6ea64: sub r9d, edi
    *(bytes<0>*)<sym> = t515;

    // 0x140a6ea71: and r10d, ecx
    *(bytes<0>*)<sym> = t516;

    // 0x140a6ea74: and esi, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x140a6ea7a: cmp esi, ebx
    *(bytes<0>*)<sym> = t518;

    // 0x140a6ea80: add r8d, edi
    *(bytes<0>*)<sym> = t519;

    // 0x140a6ea83: neg r8d
    *(bytes<0>*)<sym> = t520;

    // 0x140a6ea86: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t521;

    // 0x140a6ea93: cmp r10d, esi
    *(bytes<0>*)<sym> = t522;

    // 0x140a6eaac: movzx eax, bpl
    *(bytes<0>*)<sym> = t523;
    *(bytes<0>*)<sym> = t524;

    // 0x140a6eacb: mov qword ptr [rsp + 8], r14
    *(uint8_t*)0x7fff001fed37 = t525;
    *(uint8_t*)0x7fff001fed36 = t526;
    *(uint8_t*)0x7fff001fed35 = t527;
    *(uint8_t*)0x7fff001fed34 = t528;
    *(uint8_t*)0x7fff001fed33 = t529;
    *(uint8_t*)0x7fff001fed32 = t530;
    *(uint8_t*)0x7fff001fed31 = t531;
    *(uint64_t*)0x7fff001fed30 = v5868;

    // 0x140a6eb6a: mov qword ptr [rsp + 0x70], r12
    *(uint8_t*)0x7fff001fed9f = t532;
    *(uint8_t*)0x7fff001fed9e = t533;
    *(uint8_t*)0x7fff001fed9d = t534;
    *(uint8_t*)0x7fff001fed9c = t535;
    *(uint8_t*)0x7fff001fed9b = t536;
    *(uint8_t*)0x7fff001fed9a = t537;
    *(uint8_t*)0x7fff001fed99 = t538;
    *(uint64_t*)0x7fff001fed98 = v5831;

    // 0x140a6eb7e: mov qword ptr [rsp + 8], rax
    *(uint8_t*)0x7fff001fed37 = t539;
    *(uint8_t*)0x7fff001fed36 = t540;
    *(uint8_t*)0x7fff001fed35 = t541;
    *(uint8_t*)0x7fff001fed34 = t542;
    *(uint8_t*)0x7fff001fed33 = t543;
    *(uint8_t*)0x7fff001fed32 = t544;
    *(uint8_t*)0x7fff001fed31 = t545;
    *(uint64_t*)0x7fff001fed30 = v6088;

    // 0x140a6ebb7: cmp r9, rbx
    *(bytes<0>*)<sym> = v5957;

    // 0x140a6ebc8: cmp rax, rbx
    *(bytes<0>*)<sym> = v6116;

    // 0x140a6ebee: mov qword ptr [rsi + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v6235;

    // 0x140a6ec05: cmp r13, r12
    *(bytes<0>*)<sym> = v6134;

    // 0x140a6ec17: cmp r13, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6ec89: mov qword ptr [r11], r8
    *(uint8_t*)0x7fff001fee47 = t546;
    *(uint8_t*)0x7fff001fee46 = t547;
    *(uint8_t*)0x7fff001fee45 = t548;
    *(uint8_t*)0x7fff001fee44 = t549;
    *(uint8_t*)0x7fff001fee43 = t550;
    *(uint8_t*)0x7fff001fee42 = t551;
    *(uint8_t*)0x7fff001fee41 = t552;
    *(uint64_t*)0x7fff001fee40 = v6426;

    // 0x140a6ec94: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t553;
    *(uint8_t*)0x7fff001fee4e = t554;
    *(uint8_t*)0x7fff001fee4d = t555;
    *(uint8_t*)0x7fff001fee4c = t556;
    *(uint8_t*)0x7fff001fee4b = t557;
    *(uint8_t*)0x7fff001fee4a = t558;
    *(uint8_t*)0x7fff001fee49 = t559;
    *(uint64_t*)0x7fff001fee48 = v6439;

    // 0x140a6eca0: mov qword ptr [r11 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t560;
    *(uint8_t*)0x7fff001fee76 = t561;
    *(uint8_t*)0x7fff001fee75 = t562;
    *(uint8_t*)0x7fff001fee74 = t563;
    *(uint8_t*)0x7fff001fee73 = t564;
    *(uint8_t*)0x7fff001fee72 = t565;
    *(uint8_t*)0x7fff001fee71 = t566;
    *(uint64_t*)0x7fff001fee70 = v6452;

    // 0x140a6eca9: mov qword ptr [r11 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t567;
    *(uint8_t*)0x7fff001fee8e = t568;
    *(uint8_t*)0x7fff001fee8d = t569;
    *(uint8_t*)0x7fff001fee8c = t570;
    *(uint8_t*)0x7fff001fee8b = t571;
    *(uint8_t*)0x7fff001fee8a = t572;
    *(uint8_t*)0x7fff001fee89 = t573;
    *(uint64_t*)0x7fff001fee88 = v6465;

    // 0x140a6ecad: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t574;
    *(uint8_t*)0x7fff001fef36 = t575;
    *(uint8_t*)0x7fff001fef35 = t576;
    *(uint8_t*)0x7fff001fef34 = t577;
    *(uint8_t*)0x7fff001fef33 = t578;
    *(uint8_t*)0x7fff001fef32 = t579;
    *(uint8_t*)0x7fff001fef31 = t580;
    *(uint64_t*)0x7fff001fef30 = v6377;

    // 0x140a6ecbf: movzx eax, al
    *(bytes<0>*)<sym> = t581;
    *(bytes<0>*)<sym> = t582;

    // 0x140a6eccc: mov qword ptr [r11 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t583;
    *(uint8_t*)0x7fff001fef3e = t584;
    *(uint8_t*)0x7fff001fef3d = t585;
    *(uint8_t*)0x7fff001fef3c = t586;
    *(uint8_t*)0x7fff001fef3b = t587;
    *(uint8_t*)0x7fff001fef3a = t588;
    *(uint8_t*)0x7fff001fef39 = t589;
    *(uint64_t*)0x7fff001fef38 = v6522;

    // 0x140a6ed0c: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t590;
    *(uint8_t*)0x7fff001fef66 = t591;
    *(uint8_t*)0x7fff001fef65 = t592;
    *(uint8_t*)0x7fff001fef64 = t593;
    *(uint8_t*)0x7fff001fef63 = t594;
    *(uint8_t*)0x7fff001fef62 = t595;
    *(uint8_t*)0x7fff001fef61 = t596;
    *(uint64_t*)0x7fff001fef60 = v6585;

    // 0x140a6ed4b: mov qword ptr [r11 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t597;
    *(uint8_t*)0x7fff001fef9e = t598;
    *(uint8_t*)0x7fff001fef9d = t599;
    *(uint8_t*)0x7fff001fef9c = t600;
    *(uint8_t*)0x7fff001fef9b = t601;
    *(uint8_t*)0x7fff001fef9a = t602;
    *(uint8_t*)0x7fff001fef99 = t603;
    *(uint64_t*)0x7fff001fef98 = v6661;

    // 0x140a6edba: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t604;
    *(uint8_t*)0x7fff001fefb6 = t605;
    *(uint8_t*)0x7fff001fefb5 = t606;
    *(uint8_t*)0x7fff001fefb4 = t607;
    *(uint8_t*)0x7fff001fefb3 = t608;
    *(uint8_t*)0x7fff001fefb2 = t609;
    *(uint8_t*)0x7fff001fefb1 = t610;
    *(uint64_t*)0x7fff001fefb0 = v6840;

    // 0x140a6eddc: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t611;
    *(uint8_t*)0x7fff001fefde = t612;
    *(uint8_t*)0x7fff001fefdd = t613;
    *(uint8_t*)0x7fff001fefdc = t614;
    *(uint8_t*)0x7fff001fefdb = t615;
    *(uint8_t*)0x7fff001fefda = t616;
    *(uint8_t*)0x7fff001fefd9 = t617;
    *(uint64_t*)0x7fff001fefd8 = v6869;

    // 0x14042fe78: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xfe;
    *(uint64_t*)0x7fff001fee38 = 0x14042fe7d;

    // 0x14042fe85: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xfe;
    *(uint64_t*)0x7fff001feff8 = 0x14042fe89;

    // 0x14000fb7c: push r14
    *(uint8_t*)0x7fff001feff7 = t618;
    *(uint8_t*)0x7fff001feff6 = t619;
    *(uint8_t*)0x7fff001feff5 = t620;
    *(uint8_t*)0x7fff001feff4 = t621;
    *(uint8_t*)0x7fff001feff3 = t622;
    *(uint8_t*)0x7fff001feff2 = t623;
    *(uint8_t*)0x7fff001feff1 = t624;
    *(uint64_t*)0x7fff001feff0 = v7113;

    // 0x14000fb7e: push rsi
    *(uint8_t*)0x7fff001fefef = t625;
    *(uint8_t*)0x7fff001fefee = t626;
    *(uint8_t*)0x7fff001fefed = t627;
    *(uint8_t*)0x7fff001fefec = t628;
    *(uint8_t*)0x7fff001fefeb = t629;
    *(uint8_t*)0x7fff001fefea = t630;
    *(uint8_t*)0x7fff001fefe9 = t631;
    *(uint64_t*)0x7fff001fefe8 = v7121;

    // 0x14000fb7f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t632;
    *(uint8_t*)0x7fff001fefe6 = t633;
    *(uint8_t*)0x7fff001fefe5 = t634;
    *(uint8_t*)0x7fff001fefe4 = t635;
    *(uint8_t*)0x7fff001fefe3 = t636;
    *(uint8_t*)0x7fff001fefe2 = t637;
    *(uint8_t*)0x7fff001fefe1 = t638;
    *(uint64_t*)0x7fff001fefe0 = v7153;

    // 0x14000fb80: push rbx
    *(uint8_t*)0x7fff001fefdf = t639;
    *(uint8_t*)0x7fff001fefde = t640;
    *(uint8_t*)0x7fff001fefdd = t641;
    *(uint8_t*)0x7fff001fefdc = t642;
    *(uint8_t*)0x7fff001fefdb = t643;
    *(uint8_t*)0x7fff001fefda = t644;
    *(uint8_t*)0x7fff001fefd9 = t645;
    *(uint64_t*)0x7fff001fefd8 = v7151;

    // 0x14000fbbe: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001ff0b7 = t646;
    *(uint8_t*)0x7fff001ff0b6 = t647;
    *(uint8_t*)0x7fff001ff0b5 = t648;
    *(uint8_t*)0x7fff001ff0b4 = t649;
    *(uint8_t*)0x7fff001ff0b3 = t650;
    *(uint8_t*)0x7fff001ff0b2 = t651;
    *(uint8_t*)0x7fff001ff0b1 = t652;
    *(uint64_t*)0x7fff001ff0b0 = v7157;

    // 0x14000fbf9: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xfb;
    *(uint64_t*)0x7fff001fefa8 = 0x14000fbfb;

    // 0x82d64af29ae07098: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t653;
    *(uint8_t*)0x82d64af29ae07098 = t653;

    // 0x82d64af29ae0709a: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t654;
    *(uint8_t*)0x82d64af29ae07098 = t654;

    // 0x82d64af29ae0709c: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t655;
    *(uint8_t*)0x82d64af29ae07098 = t655;

    // 0x82d64af29ae0709e: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t656;
    *(uint8_t*)0x82d64af29ae07098 = t656;

    // 0x82d64af29ae070a0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t657;
    *(uint8_t*)0x82d64af29ae07098 = t657;

    // 0x82d64af29ae070a2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t658;
    *(uint8_t*)0x82d64af29ae07098 = t658;

    // 0x82d64af29ae070a4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t659;
    *(uint8_t*)0x82d64af29ae07098 = t659;

    // 0x82d64af29ae070a6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t660;
    *(uint8_t*)0x82d64af29ae07098 = t660;

    // 0x82d64af29ae070a8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t661;
    *(uint8_t*)0x82d64af29ae07098 = t661;

    // 0x82d64af29ae070aa: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t662;
    *(uint8_t*)0x82d64af29ae07098 = t662;

    // 0x82d64af29ae070ac: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t663;
    *(uint8_t*)0x82d64af29ae07098 = t663;

    // 0x82d64af29ae070ae: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t664;
    *(uint8_t*)0x82d64af29ae07098 = t664;

    // 0x82d64af29ae070b0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t665;
    *(uint8_t*)0x82d64af29ae07098 = t665;

    // 0x82d64af29ae070b2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t666;
    *(uint8_t*)0x82d64af29ae07098 = t666;

    // 0x82d64af29ae070b4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t667;
    *(uint8_t*)0x82d64af29ae07098 = t667;

    // 0x82d64af29ae070b6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t668;
    *(uint8_t*)0x82d64af29ae07098 = t668;

    // 0x82d64af29ae070b8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t669;
    *(uint8_t*)0x82d64af29ae07098 = t669;

    // 0x82d64af29ae070ba: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t670;
    *(uint8_t*)0x82d64af29ae07098 = t670;

    // 0x82d64af29ae070bc: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t671;
    *(uint8_t*)0x82d64af29ae07098 = t671;

    // 0x82d64af29ae070be: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t672;
    *(uint8_t*)0x82d64af29ae07098 = t672;

    // 0x82d64af29ae070c0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t673;
    *(uint8_t*)0x82d64af29ae07098 = t673;

    // 0x82d64af29ae070c2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t674;
    *(uint8_t*)0x82d64af29ae07098 = t674;

    // 0x82d64af29ae070c4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t675;
    *(uint8_t*)0x82d64af29ae07098 = t675;

    // 0x82d64af29ae070c6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t676;
    *(uint8_t*)0x82d64af29ae07098 = t676;

    // 0x82d64af29ae070c8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t677;
    *(uint8_t*)0x82d64af29ae07098 = t677;

    // 0x82d64af29ae070ca: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t678;
    *(uint8_t*)0x82d64af29ae07098 = t678;

    // 0x82d64af29ae070cc: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t679;
    *(uint8_t*)0x82d64af29ae07098 = t679;

    // 0x82d64af29ae070ce: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t680;
    *(uint8_t*)0x82d64af29ae07098 = t680;

    // 0x82d64af29ae070d0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t681;
    *(uint8_t*)0x82d64af29ae07098 = t681;

    // 0x82d64af29ae070d2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t682;
    *(uint8_t*)0x82d64af29ae07098 = t682;

    // 0x82d64af29ae070d4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t683;
    *(uint8_t*)0x82d64af29ae07098 = t683;

    // 0x82d64af29ae070d6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t684;
    *(uint8_t*)0x82d64af29ae07098 = t684;

    // 0x82d64af29ae070d8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t685;
    *(uint8_t*)0x82d64af29ae07098 = t685;

    // 0x82d64af29ae070da: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t686;
    *(uint8_t*)0x82d64af29ae07098 = t686;

    // 0x82d64af29ae070dc: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t687;
    *(uint8_t*)0x82d64af29ae07098 = t687;

    // 0x82d64af29ae070de: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t688;
    *(uint8_t*)0x82d64af29ae07098 = t688;

    // 0x82d64af29ae070e0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t689;
    *(uint8_t*)0x82d64af29ae07098 = t689;

    // 0x82d64af29ae070e2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t690;
    *(uint8_t*)0x82d64af29ae07098 = t690;

    // 0x82d64af29ae070e4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t691;
    *(uint8_t*)0x82d64af29ae07098 = t691;

    // 0x82d64af29ae070e6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t692;
    *(uint8_t*)0x82d64af29ae07098 = t692;

    // 0x82d64af29ae070e8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t693;
    *(uint8_t*)0x82d64af29ae07098 = t693;

    // 0x82d64af29ae070ea: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t694;
    *(uint8_t*)0x82d64af29ae07098 = t694;

    // 0x82d64af29ae070ec: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t695;
    *(uint8_t*)0x82d64af29ae07098 = t695;
```
