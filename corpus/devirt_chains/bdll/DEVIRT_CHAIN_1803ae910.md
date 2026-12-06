# Devirtualized pseudocode — chain bdll_1803ae910

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ae910` |
| seed | `0x3636999ed80ad417` |
| insns_emulated | `3317` |
| expected_insns | `768` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb7ac83e099551dcd` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 810 |
| raw mem_writes | 5811 |
| stmts after lifting | 1863 |
| constant-only writes before fold | 805 |
| constant-only writes after fold  | 805 |
| byte-stores coalesced | 89 |
| stmts killed by DCE | 407 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x6b62251a7b789459
   rdx = 0x4e20a15c2de4177c
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef28
   rip = 0xb7ac83e099551dcf
```

## CSE common sub-expressions

```
    t1 = (v3257 * v2055)
    t2 = zext<?>(v3279)
    t3 = zext<?>(v3282)
    t4 = zext<?>(v3290)
    t5 = zext<?>(v3293)
    t6 = (v3303 >> 0x16)
    t7 = (v3338 >> 0x16)
    t8 = zext<?>(v3347)
    t9 = zext<?>(v3350)
   t10 = concat(0x0, (((~(v3367) & ~(v3371)) == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v3375)
   t12 = zext<?>(v3378)
   t13 = (v3379 << 0x16)
   t14 = (v3294 | v3389)
   t15 = zext<?>(v3403)
   t16 = (v3411 >> 0x2c)
   t17 = (v3265 >> 0x2c)
   t18 = zext<?>(v3438)
   t19 = concat(0x0, (((~(v3456) & ~(v3460)) == 1) ? 0x1 : 0x0))
   t20 = concat(0x0, ((v3476 == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v3480)
   t22 = zext<?>(v3488)
   t23 = zext<?>(v3496)
   t24 = (v3497 << 0x2c)
   t25 = (v3396 & v3512)
   t26 = (v3514 | v3505)
   t27 = (v3530 ^ v3528)
   t28 = (v3532 * v3528)
   t29 = (v3543 >> 0x3c)
   t30 = (v3552 >> 0x20)
   t31 = (v3554 >> (zext<64>(extract<7:0>(v3545)) & 0x3f))
   t32 = (v3570 ^ v3568)
   t33 = (v3572 * v3568)
   t34 = (v3583 >> 0x3c)
   t35 = (v3592 >> 0x20)
   t36 = (v3594 >> (zext<64>(extract<7:0>(v3585)) & 0x3f))
   t37 = (v3561 ^ v3539)
   t38 = (v3608 * v3528)
   t39 = (v3601 ^ v3579)
   t40 = (v3619 * v3568)
   t41 = (v3626 ^ v3615)
   t42 = (v3648 - v3269)
   t43 = (v3698 + v3650)
   t44 = (v3936 ^ v3934)
   t45 = (v3938 * v3934)
   t46 = (v3949 >> 0x3c)
   t47 = (v3958 >> 0x20)
   t48 = (v3960 >> (zext<64>(extract<7:0>(v3951)) & 0x3f))
   t49 = (v3967 ^ v3945)
   t50 = (v3974 * v3934)
   t51 = (v3981 ^ v3615)
   t52 = concat(0x782339e1d715d2, ((v4007 == 1) ? 0x1 : 0x0))
   t53 = (v4013 ^ v4011)
   t54 = (v4015 * v4011)
   t55 = (v4026 >> 0x3c)
   t56 = (v4035 >> 0x20)
   t57 = (v4037 >> (zext<64>(extract<7:0>(v4028)) & 0x3f))
   t58 = concat(0x782339e1d715d2, (((v4007 == 1) ? 0x1 : 0x0) & 0x1))
   t59 = (v4044 ^ v4022)
   t60 = (v4058 * v4011)
   t61 = (v4065 ^ v3615)
   t62 = concat(0x0, ((v4084 == 1) ? 0x1 : 0x0))
   t63 = (v4090 ^ v4088)
   t64 = (v4092 * v4088)
   t65 = (v4103 >> 0x3c)
   t66 = (v4112 >> 0x20)
   t67 = (v4114 >> (zext<64>(extract<7:0>(v4105)) & 0x3f))
   t68 = (v4121 ^ v4099)
   t69 = (v4128 * v4088)
   t70 = (v4135 ^ v3615)
   t71 = concat(0x0, (((v4084 == 1) ? 0x1 : 0x0) & (((v4007 == 1) ? 0x1 : 0x0) & 0x1)))
   t72 = concat(0x0, ((v4161 == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v4168)
   t74 = zext<?>(v4171)
   t75 = (v3700 * v4172)
   t76 = (v4219 ^ v4217)
   t77 = (v4221 * v4217)
   t78 = (v4232 >> 0x3c)
   t79 = (v4241 >> 0x20)
   t80 = (v4243 >> (zext<64>(extract<7:0>(v4234)) & 0x3f))
   t81 = (v4250 ^ v4228)
   t82 = (v4257 * v4217)
   t83 = (v4270 ^ v4268)
   t84 = (v4272 * v4268)
   t85 = (v4283 >> 0x3c)
   t86 = (v4292 >> 0x20)
   t87 = (v4294 >> (zext<64>(extract<7:0>(v4285)) & 0x3f))
   t88 = (v4301 ^ v4279)
   t89 = (v4308 * v4268)
   t90 = (v4315 ^ v4264)
   t91 = (v4326 ^ v4319)
   t92 = (v4337 ^ v4335)
   t93 = (v4339 * v4335)
   t94 = (v4350 >> 0x3c)
   t95 = (v4359 >> 0x20)
   t96 = (v4361 >> (zext<64>(extract<7:0>(v4352)) & 0x3f))
   t97 = (v4368 ^ v4346)
   t98 = (v4375 * v4335)
   t99 = (v4382 ^ v4264)
  t100 = (v4395 ^ v4393)
  t101 = (v4408 * v4393)
  t102 = (v4419 >> 0x3c)
  t103 = (v4428 >> 0x20)
  t104 = (v4430 >> (zext<64>(extract<7:0>(v4421)) & 0x3f))
  t105 = (v4444 ^ v4386)
  t106 = (v4446 | v4328)
  t107 = (v4437 ^ v4415)
  t108 = (v4460 * v4393)
  t109 = (v4467 ^ v4264)
  t110 = (v4478 ^ v4471)
  t111 = (v3269 + v4190)
  t112 = (v4500 - v4498)
  t113 = -(v4498)
  t114 = (v4480 | v4453)
  t115 = concat(0x0, ((v4547 == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v4551)
  t117 = (v4572 ^ v4570)
  t118 = (v4574 * v4570)
  t119 = (v4585 >> 0x3c)
  t120 = (v4596 >> 0x20)
  t121 = (v4598 >> (zext<64>(extract<7:0>(v4587)) & 0x3f))
  t122 = (v4605 ^ v4581)
  t123 = (v4612 * v4570)
  t124 = (v4619 ^ v4264)
  t125 = (v4641 - v3269)
  t126 = (v4643 - v4190)
  t127 = (v4651 - v4531)
  t128 = (v4667 + v4659)
  t129 = (v4669 * v4552)
  t130 = (v4531 + v4677)
  t131 = (v4510 - v4724)
  t132 = (v4749 ^ v4745)
  t133 = (v4751 * v4745)
  t134 = (v4762 >> 0x3c)
  t135 = (v4771 >> 0x20)
  t136 = (v4773 >> (zext<64>(extract<7:0>(v4764)) & 0x3f))
  t137 = (v4787 + v4737)
  t138 = (v4780 ^ v4758)
  t139 = (v4797 * v4745)
  t140 = (v4810 ^ v4808)
  t141 = (v4812 * v4808)
  t142 = (v4823 >> 0x3c)
  t143 = (v4832 >> 0x20)
  t144 = (v4834 >> (zext<64>(extract<7:0>(v4825)) & 0x3f))
  t145 = (v4841 ^ v4819)
  t146 = (v4848 * v4808)
  t147 = (v4855 ^ v4804)
  t148 = (v4868 ^ v4866)
  t149 = (v4870 * v4866)
  t150 = (v4881 >> 0x3c)
  t151 = (v4890 >> 0x20)
  t152 = (v4892 >> (zext<64>(extract<7:0>(v4883)) & 0x3f))
  t153 = (v4906 ^ v4859)
  t154 = (v4899 ^ v4877)
  t155 = (v4915 * v4866)
  t156 = (v4922 ^ v4804)
  t157 = (v4933 ^ v4926)
  t158 = (v4935 | v4908)
  t159 = (v4951 ^ v4949)
  t160 = (v4953 * v4949)
  t161 = (v4964 >> 0x3c)
  t162 = (v4973 >> 0x20)
  t163 = (v4975 >> (zext<64>(extract<7:0>(v4966)) & 0x3f))
  t164 = (v4982 ^ v4960)
  t165 = (v4989 * v4949)
  t166 = (v4996 ^ v4804)
  t167 = (v5007 ^ v5000)
  t168 = (v5009 | v4942)
  t169 = concat(0x0, ((v5056 == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v5060)
  t171 = (v5083 ^ v5081)
  t172 = (v5085 * v5081)
  t173 = (v5096 >> 0x3c)
  t174 = (v5105 >> 0x20)
  t175 = (v5107 >> (zext<64>(extract<7:0>(v5098)) & 0x3f))
  t176 = (v5114 ^ v5092)
  t177 = (v5121 * v5081)
  t178 = (v5128 ^ v4804)
  t179 = (v5139 - v3269)
  t180 = (v5141 - v4190)
  t181 = (v5149 - v4531)
  t182 = (v5157 - v4677)
  t183 = (v5165 - v5040)
  t184 = (v5181 + v5173)
  t185 = (v5204 + v4190)
  t186 = (v5212 + v4724)
  t187 = (v5220 + v5040)
  t188 = (v5236 + v5228)
  t189 = (v5183 * v5068)
  t190 = (v5238 + v5246)
  t191 = zext<?>(v5271)
  t192 = zext<?>(v5276)
  t193 = concat(0x0, ((v5293 == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v5303)
  t195 = (v5306 << 0x16)
  t196 = (v5277 | v5308)
  t197 = concat(0x0, ((v5334 == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v5338)
  t199 = zext<?>(v5348)
  t200 = (v5349 << 0x2c)
  t201 = (v5315 & v5364)
  t202 = (v5366 | v5357)
  t203 = (v5380 * v5373)
  t204 = (v5388 ^ v5386)
  t205 = (v5390 * v5386)
  t206 = (v5401 >> 0x3c)
  t207 = (v5410 >> 0x20)
  t208 = (v5412 >> (zext<64>(extract<7:0>(v5403)) & 0x3f))
  t209 = (v5419 ^ v5397)
  t210 = (v3521 ^ v5433)
  t211 = (v5435 * v5433)
  t212 = (v5446 >> 0x3c)
  t213 = (v5455 >> 0x20)
  t214 = (v5457 >> (zext<64>(extract<7:0>(v5448)) & 0x3f))
  t215 = (v5426 * v5386)
  t216 = (v5464 ^ v5442)
  t217 = (v5475 * v5433)
  t218 = (v5482 ^ v5471)
  t219 = (v5493 ^ v5486)
  t220 = (v5502 + v5495)
  t221 = (v5382 - v4747)
  t222 = zext<?>(v5528)
  t223 = (v5512 + v5524)
  t224 = zext<?>(v5539)
  t225 = zext<?>(v5544)
  t226 = zext<?>(v5552)
  t227 = (v5560 >> 0x16)
  t228 = zext<?>(v5569)
  t229 = zext<?>(v5572)
  t230 = concat(0x0, (((~(v5591) & ~(v5595)) == 1) ? 0x1 : 0x0))
  t231 = zext<?>(v5599)
  t232 = zext<?>(v5608)
  t233 = zext<?>(v5617)
  t234 = (v5609 << 0x16)
  t235 = (v5553 | v5625)
  t236 = (v5504 >> 0x2c)
  t237 = zext<?>(v5646)
  t238 = concat(0x0, (((~(v5664) & ~(v5668)) == 1) ? 0x1 : 0x0))
  t239 = concat(0x0, ((v5684 == 1) ? 0x1 : 0x0))
  t240 = zext<?>(v5688)
  t241 = zext<?>(v5696)
  t242 = zext<?>(v5704)
  t243 = (v5632 & v5713)
  t244 = (v5705 << 0x2c)
  t245 = (v5715 | v5722)
  t246 = (v5736 * v5729)
  t247 = (v5738 - v5531)
  t248 = (v5742 * v5750)
  t249 = (v5531 + v5752)
  t250 = (v5752 + v5524)
  t251 = (v5772 | v4552)
  t252 = (v5783 | v5785)
  t253 = (v5794 | v5787)
  t254 = -(v5764)
  t255 = (v5803 * v5796)
  t256 = (v5811 + v5756)
  t257 = (v5851 - v5877)
  t258 = (v5879 * v5787)
  t259 = (v5887 + v5877)
  t260 = (v5931 + v5923)
  t261 = (v5941 | v5522)
  t262 = (v5943 | v5750)
  t263 = (v5923 + v2247)
  t264 = (v5950 * v5933)
  t265 = (v5957 - v5965)
  t266 = (v5965 + v5914)
  t267 = (v5985 + v5977)
  t268 = (v5969 * v5787)
  t269 = (v5987 + v5995)
  t270 = (v6049 | v5785)
  t271 = (v6056 | v5774)
  t272 = (v6063 | v5750)
  t273 = (v6077 * v6070)
  t274 = (v6083 + v6079)
  t275 = (v6085 * v5849)
  t276 = (v5849 - v6097)
  t277 = (v6099 * v5787)
  t278 = (v6107 + v6097)
  t279 = (v6141 * v6070)
  t280 = (v6147 + v6143)
  t281 = (v6157 + v3630)
  t282 = (v6159 * v5750)
  t283 = (v6173 - v6167)
  t284 = (v6189 + v6181)
  t285 = (v6225 * v5750)
  t286 = (v6149 * 0x600000000400)
  t287 = (v6191 * v5774)
  t288 = (v6215 - v6233)
  t289 = (v6253 + v6245)
  t290 = (v6255 * v5774)
  t291 = (v6245 - v6263)
  t292 = (v6275 + v6267)
  t293 = (v5132 - v6167)
  t294 = (v6300 - v6241)
  t295 = (v6316 + v6308)
  t296 = (v6167 + v6171)
  t297 = (v6326 + v6241)
  t298 = (v6342 + v6334)
  t299 = (v6318 * v6352)
  t300 = (v6344 + v6354)
  t301 = (v6377 + v4623)
  t302 = (v6379 * v4552)
  t303 = (v6403 + v6387)
  t304 = (v6267 - v6285)
  t305 = (v6436 + v6207)
  t306 = (v6444 * v6352)
  t307 = (v6464 + v6233)
  t308 = (v6472 + v6263)
  t309 = (v6480 + v6285)
  t310 = (v6488 + v6452)
  t311 = (v6504 + v6496)
  t312 = (v6506 + v5250)
  t313 = (v6734 * v6732)
  t314 = (v6740 >> 0x20)
  t315 = (v6749 >> 0x3c)
  t316 = (v6742 >> (zext<64>(extract<7:0>(v6751)) & 0x3f))
  t317 = (v6758 ^ v6736)
  t318 = (v6769 * v6732)
  t319 = (v6776 ^ v6730)
  t320 = (v6808 * v6780)
  t321 = (v6814 ^ v6810)
  t322 = extract<63:0>(bvsdiv(0x0, sext<?>(v6816)))
  t323 = extract<63:0>(bvsmod(0x0, sext<?>(v6816)))
  t324 = (v6831 * v6780)
  t325 = (v6837 ^ v6833)
  t326 = (v6846 >> (zext<64>(extract<7:0>(v6839)) & 0x3f))
  t327 = (v6828 + v6839)
  t328 = (v6857 * v6780)
  t329 = (v6863 ^ v6859)
  t330 = (v6872 - v6848)
  t331 = (v6848 + v6828)
  t332 = (((v6892 | v6896) == 1) ? v6855 : v6882)
  t333 = (((~(v6913) & ~(v6917)) == 1) ? v6865 : v6909)
  t334 = (v6816 * v6919)
  t335 = (v6925 * v6780)
  t336 = (v6931 ^ v6730)
  t337 = (v6933 ^ v6927)
  t338 = (v6947 * v6780)
  t339 = (v6953 - v6949)
  t340 = extract<63:56>(v2059)
  t341 = extract<55:48>(v2059)
  t342 = extract<47:40>(v2059)
  t343 = extract<39:32>(v2059)
  t344 = extract<31:24>(v2059)
  t345 = extract<23:16>(v2059)
  t346 = extract<15:8>(v2059)
  t347 = extract<63:56>(v2050)
  t348 = extract<55:48>(v2050)
  t349 = extract<47:40>(v2050)
  t350 = extract<39:32>(v2050)
  t351 = extract<31:24>(v2050)
  t352 = extract<23:16>(v2050)
  t353 = extract<15:8>(v2050)
  t354 = extract<63:56>(v2056)
  t355 = extract<55:48>(v2056)
  t356 = extract<47:40>(v2056)
  t357 = extract<39:32>(v2056)
  t358 = extract<31:24>(v2056)
  t359 = extract<23:16>(v2056)
  t360 = extract<15:8>(v2056)
  t361 = extract<63:56>(v2048)
  t362 = extract<55:48>(v2048)
  t363 = extract<47:40>(v2048)
  t364 = extract<39:32>(v2048)
  t365 = extract<31:24>(v2048)
  t366 = extract<23:16>(v2048)
  t367 = extract<15:8>(v2048)
  t368 = extract<63:56>(v2049)
  t369 = extract<55:48>(v2049)
  t370 = extract<47:40>(v2049)
  t371 = extract<39:32>(v2049)
  t372 = extract<31:24>(v2049)
  t373 = extract<23:16>(v2049)
  t374 = extract<15:8>(v2049)
  t375 = extract<63:56>(v2055)
  t376 = extract<55:48>(v2055)
  t377 = extract<47:40>(v2055)
  t378 = extract<39:32>(v2055)
  t379 = extract<31:24>(v2055)
  t380 = extract<23:16>(v2055)
  t381 = extract<15:8>(v2055)
  t382 = extract<63:56>(v2054)
  t383 = extract<55:48>(v2054)
  t384 = extract<47:40>(v2054)
  t385 = extract<39:32>(v2054)
  t386 = extract<31:24>(v2054)
  t387 = extract<23:16>(v2054)
  t388 = extract<15:8>(v2054)
  t389 = extract<63:56>(v2051)
  t390 = extract<55:48>(v2051)
  t391 = extract<47:40>(v2051)
  t392 = extract<39:32>(v2051)
  t393 = extract<31:24>(v2051)
  t394 = extract<23:16>(v2051)
  t395 = extract<15:8>(v2051)
  t396 = extract<63:56>(v2247)
  t397 = extract<55:48>(v2247)
  t398 = extract<47:40>(v2247)
  t399 = extract<39:32>(v2247)
  t400 = extract<31:24>(v2247)
  t401 = extract<23:16>(v2247)
  t402 = extract<15:8>(v2247)
  t403 = extract<63:56>(v2058)
  t404 = extract<55:48>(v2058)
  t405 = extract<47:40>(v2058)
  t406 = extract<39:32>(v2058)
  t407 = extract<31:24>(v2058)
  t408 = extract<23:16>(v2058)
  t409 = extract<15:8>(v2058)
  t410 = extract<63:56>(v2053)
  t411 = extract<55:48>(v2053)
  t412 = extract<47:40>(v2053)
  t413 = extract<39:32>(v2053)
  t414 = extract<31:24>(v2053)
  t415 = extract<23:16>(v2053)
  t416 = extract<15:8>(v2053)
  t417 = extract<63:56>(v2057)
  t418 = extract<55:48>(v2057)
  t419 = extract<47:40>(v2057)
  t420 = extract<39:32>(v2057)
  t421 = extract<31:24>(v2057)
  t422 = extract<23:16>(v2057)
  t423 = extract<15:8>(v2057)
  t424 = extract<31:0>(v3265)
  t425 = (v3279 & 0x3fffff)
  t426 = extract<31:0>((v3265 + v3208))
  t427 = (v3290 & 0x3fffff)
  t428 = extract<63:56>(v3208)
  t429 = extract<55:48>(v3208)
  t430 = extract<47:40>(v3208)
  t431 = extract<39:32>(v3208)
  t432 = extract<31:24>(v3208)
  t433 = extract<23:16>(v3208)
  t434 = extract<15:8>(v3208)
  t435 = extract<63:56>(v3318)
  t436 = extract<55:48>(v3318)
  t437 = extract<47:40>(v3318)
  t438 = extract<39:32>(v3318)
  t439 = extract<31:24>(v3318)
  t440 = extract<23:16>(v3318)
  t441 = extract<15:8>(v3318)
  t442 = extract<31:0>(v3340)
  t443 = (v3347 & 0x3fffff)
  t444 = (v3282 - v3293)
  t445 = extract<31:0>((v3373 + v3325))
  t446 = (extract<31:0>(v3340) + v3375)
  t447 = (v3378 & 0x3fffff)
  t448 = extract<63:56>(v3413)
  t449 = extract<55:48>(v3413)
  t450 = extract<47:40>(v3413)
  t451 = extract<39:32>(v3413)
  t452 = extract<31:24>(v3413)
  t453 = extract<23:16>(v3413)
  t454 = extract<15:8>(v3413)
  t455 = (extract<31:0>(v3431) + extract<31:0>(v3413))
  t456 = (v3350 - v3403)
  t457 = (v3375 & 0x3fffff)
  t458 = (extract<31:0>(v3478) & extract<31:0>(v3373))
  t459 = (v3480 | extract<31:0>(v3462))
  t460 = (v3488 + v3438)
  t461 = extract<63:56>(v3630)
  t462 = extract<55:48>(v3630)
  t463 = extract<47:40>(v3630)
  t464 = extract<39:32>(v3630)
  t465 = extract<31:24>(v3630)
  t466 = extract<23:16>(v3630)
  t467 = extract<15:8>(v3630)
  t468 = (v3992 - v3999)
  t469 = (v4069 - v4076)
  t470 = (v4139 - v4153)
  t471 = (((v4084 == 1) ? 0x1 : 0x0) & (((v4007 == 1) ? 0x1 : 0x0) & 0x1))
  t472 = zext<?>(v4167)
  t473 = (extract<31:0>(v4165) & v4168)
  t474 = extract<63:56>(v4172)
  t475 = extract<55:48>(v4172)
  t476 = extract<47:40>(v4172)
  t477 = extract<39:32>(v4172)
  t478 = extract<31:24>(v4171)
  t479 = extract<23:16>(v4171)
  t480 = extract<15:8>(v4171)
  t481 = extract<63:56>(v4215)
  t482 = extract<55:48>(v4215)
  t483 = extract<47:40>(v4215)
  t484 = extract<39:32>(v4215)
  t485 = extract<31:24>(v4215)
  t486 = extract<23:16>(v4215)
  t487 = extract<15:8>(v4215)
  t488 = (0x1 & extract<31:0>(v4549))
  t489 = extract<63:56>(v4552)
  t490 = extract<55:48>(v4552)
  t491 = extract<47:40>(v4552)
  t492 = extract<39:32>(v4552)
  t493 = extract<31:24>(v4551)
  t494 = extract<23:16>(v4551)
  t495 = extract<15:8>(v4551)
  t496 = extract<63:56>(v4623)
  t497 = extract<55:48>(v4623)
  t498 = extract<47:40>(v4623)
  t499 = extract<39:32>(v4623)
  t500 = extract<31:24>(v4623)
  t501 = extract<23:16>(v4623)
  t502 = extract<15:8>(v4623)
  t503 = extract<63:56>(v4724)
  t504 = extract<55:48>(v4724)
  t505 = extract<47:40>(v4724)
  t506 = extract<39:32>(v4724)
  t507 = extract<31:24>(v4724)
  t508 = extract<23:16>(v4724)
  t509 = extract<15:8>(v4724)
  t510 = (0x1 & extract<31:0>(v5058))
  t511 = extract<63:56>(v5061)
  t512 = extract<55:48>(v5061)
  t513 = extract<47:40>(v5061)
  t514 = extract<39:32>(v5061)
  t515 = extract<31:24>(v5060)
  t516 = extract<23:16>(v5060)
  t517 = extract<15:8>(v5060)
  t518 = extract<63:56>(v5250)
  t519 = extract<55:48>(v5250)
  t520 = extract<47:40>(v5250)
  t521 = extract<39:32>(v5250)
  t522 = extract<31:24>(v5250)
  t523 = extract<23:16>(v5250)
  t524 = extract<15:8>(v5250)
  t525 = extract<31:0>((v4747 + v5269))
  t526 = (v5271 & 0x3fffff)
  t527 = (v5276 - 0x110)
  t528 = extract<31:0>((v5299 + v5301))
  t529 = (v5303 & 0x3fffff)
  t530 = (extract<31:0>(v5336) & extract<31:0>(v5299))
  t531 = (v5338 + extract<31:0>(v5346))
  t532 = extract<31:0>((v5504 + v5512))
  t533 = extract<31:0>(v5504)
  t534 = (v5539 & 0x3fffff)
  t535 = (v5528 & 0x3fffff)
  t536 = extract<31:0>(v5562)
  t537 = (v5569 & 0x3fffff)
  t538 = (v5544 - v5552)
  t539 = (extract<31:0>(v5301) + extract<31:0>(v5597))
  t540 = (extract<31:0>(v5562) + v5599)
  t541 = (0x3fffff & v5608)
  t542 = (extract<31:0>(v5639) + extract<31:0>(v5346))
  t543 = (v5572 - v5617)
  t544 = (v5599 & 0x3fffff)
  t545 = (extract<31:0>(v5686) & extract<31:0>(v5597))
  t546 = (v5688 | extract<31:0>(v5670))
  t547 = (v5696 + v5646)
  t548 = extract<63:56>(v5836)
  t549 = extract<55:48>(v5836)
  t550 = extract<47:40>(v5836)
  t551 = extract<39:32>(v5836)
  t552 = extract<31:24>(v5836)
  t553 = extract<23:16>(v5836)
  t554 = extract<15:8>(v5836)
  t555 = extract<63:56>(v5853)
  t556 = extract<55:48>(v5853)
  t557 = extract<47:40>(v5853)
  t558 = extract<39:32>(v5853)
  t559 = extract<31:24>(v5853)
  t560 = extract<23:16>(v5853)
  t561 = extract<15:8>(v5853)
  t562 = extract<63:56>(v5815)
  t563 = extract<55:48>(v5815)
  t564 = extract<47:40>(v5815)
  t565 = extract<39:32>(v5815)
  t566 = extract<31:24>(v5815)
  t567 = extract<23:16>(v5815)
  t568 = extract<15:8>(v5815)
  t569 = extract<63:56>(v5891)
  t570 = extract<55:48>(v5891)
  t571 = extract<47:40>(v5891)
  t572 = extract<39:32>(v5891)
  t573 = extract<31:24>(v5891)
  t574 = extract<23:16>(v5891)
  t575 = extract<15:8>(v5891)
  t576 = extract<63:56>(v5999)
  t577 = extract<55:48>(v5999)
  t578 = extract<47:40>(v5999)
  t579 = extract<39:32>(v5999)
  t580 = extract<31:24>(v5999)
  t581 = extract<23:16>(v5999)
  t582 = extract<15:8>(v5999)
  t583 = extract<63:56>(v6111)
  t584 = extract<55:48>(v6111)
  t585 = extract<47:40>(v6111)
  t586 = extract<39:32>(v6111)
  t587 = extract<31:24>(v6111)
  t588 = extract<23:16>(v6111)
  t589 = extract<15:8>(v6111)
  t590 = extract<63:56>(v6093)
  t591 = extract<55:48>(v6093)
  t592 = extract<47:40>(v6093)
  t593 = extract<39:32>(v6093)
  t594 = extract<31:24>(v6093)
  t595 = extract<23:16>(v6093)
  t596 = extract<15:8>(v6093)
  t597 = extract<63:56>(v6237)
  t598 = extract<55:48>(v6237)
  t599 = extract<47:40>(v6237)
  t600 = extract<39:32>(v6237)
  t601 = extract<31:24>(v6237)
  t602 = extract<23:16>(v6237)
  t603 = extract<15:8>(v6237)
  t604 = extract<63:56>(v6358)
  t605 = extract<55:48>(v6358)
  t606 = extract<47:40>(v6358)
  t607 = extract<39:32>(v6358)
  t608 = extract<31:24>(v6358)
  t609 = extract<23:16>(v6358)
  t610 = extract<15:8>(v6358)
  t611 = extract<63:56>(v6411)
  t612 = extract<55:48>(v6411)
  t613 = extract<47:40>(v6411)
  t614 = extract<39:32>(v6411)
  t615 = extract<31:24>(v6411)
  t616 = extract<23:16>(v6411)
  t617 = extract<15:8>(v6411)
  t618 = extract<63:56>(v6570)
  t619 = extract<55:48>(v6570)
  t620 = extract<47:40>(v6570)
  t621 = extract<39:32>(v6570)
  t622 = extract<31:24>(v6570)
  t623 = extract<23:16>(v6570)
  t624 = extract<15:8>(v6570)
  t625 = extract<63:56>(v6574)
  t626 = extract<55:48>(v6574)
  t627 = extract<47:40>(v6574)
  t628 = extract<39:32>(v6574)
  t629 = extract<31:24>(v6574)
  t630 = extract<23:16>(v6574)
  t631 = extract<15:8>(v6574)
  t632 = extract<63:56>(v6594)
  t633 = extract<55:48>(v6594)
  t634 = extract<47:40>(v6594)
  t635 = extract<39:32>(v6594)
  t636 = extract<31:24>(v6594)
  t637 = extract<23:16>(v6594)
  t638 = extract<15:8>(v6594)
  t639 = extract<63:56>(v6584)
  t640 = extract<55:48>(v6584)
  t641 = extract<47:40>(v6584)
  t642 = extract<39:32>(v6584)
  t643 = extract<31:24>(v6584)
  t644 = extract<23:16>(v6584)
  t645 = extract<15:8>(v6584)
  t646 = extract<63:56>(v6590)
  t647 = extract<55:48>(v6590)
  t648 = extract<47:40>(v6590)
  t649 = extract<39:32>(v6590)
  t650 = extract<31:24>(v6590)
  t651 = extract<23:16>(v6590)
  t652 = extract<15:8>(v6590)
  t653 = extract<63:56>(v6548)
  t654 = extract<55:48>(v6548)
  t655 = extract<47:40>(v6548)
  t656 = extract<39:32>(v6548)
  t657 = extract<31:24>(v6548)
  t658 = extract<23:16>(v6548)
  t659 = extract<15:8>(v6548)
  t660 = extract<63:56>(v6604)
  t661 = extract<55:48>(v6604)
  t662 = extract<47:40>(v6604)
  t663 = extract<39:32>(v6604)
  t664 = extract<31:24>(v6604)
  t665 = extract<23:16>(v6604)
  t666 = extract<15:8>(v6604)
  t667 = extract<63:56>(v6582)
  t668 = extract<55:48>(v6582)
  t669 = extract<47:40>(v6582)
  t670 = extract<39:32>(v6582)
  t671 = extract<31:24>(v6582)
  t672 = extract<23:16>(v6582)
  t673 = extract<15:8>(v6582)
  t674 = (v6882 - v6855)
  t675 = extract<63:56>(v6855)
  t676 = extract<55:48>(v6855)
  t677 = extract<47:40>(v6855)
  t678 = extract<39:32>(v6855)
  t679 = extract<31:24>(v6855)
  t680 = extract<23:16>(v6855)
  t681 = extract<15:8>(v6855)
  t682 = (v6828 - v6874)
  t683 = extract<7:0>(v6949)
  t684 = (0x2 * extract<7:0>(v6949))
  t685 = (0x3 * extract<7:0>(v6949))
  t686 = (0x4 * extract<7:0>(v6949))
  t687 = (0x5 * extract<7:0>(v6949))
  t688 = (0x6 * extract<7:0>(v6949))
  t689 = (0x7 * extract<7:0>(v6949))
  t690 = (0x8 * extract<7:0>(v6949))
  t691 = (0x9 * extract<7:0>(v6949))
  t692 = (0xa * extract<7:0>(v6949))
  t693 = (0xb * extract<7:0>(v6949))
  t694 = (0xc * extract<7:0>(v6949))
  t695 = (0xd * extract<7:0>(v6949))
  t696 = (0xe * extract<7:0>(v6949))
  t697 = (0xf * extract<7:0>(v6949))
  t698 = (0x10 * extract<7:0>(v6949))
  t699 = (0x11 * extract<7:0>(v6949))
  t700 = (0x12 * extract<7:0>(v6949))
  t701 = (0x13 * extract<7:0>(v6949))
  t702 = (0x14 * extract<7:0>(v6949))
  t703 = (0x15 * extract<7:0>(v6949))
  t704 = (0x16 * extract<7:0>(v6949))
  t705 = (0x17 * extract<7:0>(v6949))
  t706 = (0x18 * extract<7:0>(v6949))
  t707 = (0x19 * extract<7:0>(v6949))
  t708 = (0x1a * extract<7:0>(v6949))
  t709 = (0x1b * extract<7:0>(v6949))
  t710 = (0x1c * extract<7:0>(v6949))
  t711 = (0x1d * extract<7:0>(v6949))
  t712 = (0x1e * extract<7:0>(v6949))
  t713 = (0x1f * extract<7:0>(v6949))
  t714 = (0x20 * extract<7:0>(v6949))
  t715 = (0x21 * extract<7:0>(v6949))
  t716 = (0x22 * extract<7:0>(v6949))
  t717 = (0x23 * extract<7:0>(v6949))
  t718 = (0x24 * extract<7:0>(v6949))
  t719 = (0x25 * extract<7:0>(v6949))
  t720 = (0x26 * extract<7:0>(v6949))
  t721 = (0x27 * extract<7:0>(v6949))
  t722 = (0x28 * extract<7:0>(v6949))
  t723 = (0x29 * extract<7:0>(v6949))
  t724 = (0x2a * extract<7:0>(v6949))
  t725 = (0x2b * extract<7:0>(v6949))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18129b754: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807539a6: mov r13, r12
    r13 = v2673;

    // 0x1807539a9: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1807539bb: mov r8, rax
    r8 = v2792;

    // 0x1807539be: xor r8, rsi
    r8 = v2794;

    // 0x1807539c5: mov rcx, r8
    rcx = v2805;

    // 0x1807539cc: mov rdi, r8
    rdi = v2805;

    // 0x1807539e0: mov r10, rax
    r10 = v2792;

    // 0x1807539e3: xor r10, r9
    r10 = v2834;

    // 0x1807539ea: mov rcx, r10
    rcx = v2845;

    // 0x1807539f1: mov rdx, r10
    rdx = v2845;

    // 0x180753a23: mov r8, rax
    r8 = v2792;

    // 0x180753a26: xor r8, rdi
    r8 = v2913;

    // 0x180753a2d: mov rcx, r8
    rcx = v2924;

    // 0x180753a34: mov r9, r8
    r9 = v2924;

    // 0x180753a5f: mov r9, rax
    r9 = v2792;

    // 0x180753a62: xor r9, rdi
    r9 = v2980;

    // 0x180753a69: mov rcx, r9
    rcx = v2991;

    // 0x180753a70: mov r10, r9
    r10 = v2991;

    // 0x180753aa4: mov r9, rax
    r9 = v2792;

    // 0x180753aa7: xor r9, r8
    r9 = v3063;

    // 0x180753aae: mov rcx, r9
    rcx = v3074;

    // 0x180753ab5: mov r10, r9
    r10 = v3074;

    // 0x180753abf: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180753b1d: mov r9, qword ptr [r12 + 8]
    r9 = v2059;

    // 0x180753b36: sub r14, rsi
    r14 = v3230;

    // 0x180753b39: imul r14, rcx
    r14 = v3232;

    // 0x180753b4a: mov r8, r11
    r8 = v3103;

    // 0x180753b5a: imul rcx, qword ptr [r12 + 0xa0]
    rcx = t1;

    // 0x180753b63: add r14, rsi
    r14 = v3240;

    // 0x180753b6b: mov edi, ecx
    rdi = t2;

    // 0x180753b6d: and edi, esi
    rdi = t3;

    // 0x180753b6f: lea ebp, [rcx + r9]
    rbp = t4;

    // 0x180753b73: and ebp, esi
    rbp = t5;

    // 0x180753b7b: mov rsi, r9
    rsi = v3208;

    // 0x180753b7e: mov r15, r9
    r15 = v3208;

    // 0x180753b86: shr rsi, 0x16
    rsi = t6;

    // 0x180753b8a: mov r10, rsi
    r10 = v3318;

    // 0x180753b92: mov r9, rcx
    r9 = v3265;

    // 0x180753b95: shr r9, 0x16
    r9 = t7;

    // 0x180753b99: mov ebx, r9d
    rbx = t8;

    // 0x180753b9c: and ebx, r11d
    rbx = t9;

    // 0x180753ba3: seta sil
    rsi = t10;

    // 0x180753ba7: lea edi, [rsi + r10]
    rdi = t11;

    // 0x180753bab: add r9d, edi
    r9 = t12;

    // 0x180753bae: mov r10d, r9d
    r10 = t12;

    // 0x180753bb1: shl r9, 0x16
    r9 = t13;

    // 0x180753bb5: or rbp, r9
    rbp = t14;

    // 0x180753bb8: and r10d, r11d
    r10 = t15;

    // 0x180753bbb: mov r9, r15
    r9 = v3305;

    // 0x180753bbe: shr r9, 0x2c
    r9 = t16;

    // 0x180753bc7: shr rcx, 0x2c
    rcx = t17;

    // 0x180753bcb: add ecx, r9d
    rcx = t18;

    // 0x180753bd4: seta r9b
    r9 = t19;

    // 0x180753be1: sete r10b
    r10 = t20;

    // 0x180753be5: and r10d, esi
    r10 = t21;

    // 0x180753be8: or r10d, r9d
    r10 = t22;

    // 0x180753beb: add r10d, ecx
    r10 = t23;

    // 0x180753bee: shl r10, 0x2c
    r10 = t24;

    // 0x180753bfc: and rbp, rcx
    rbp = t25;

    // 0x180753bff: or rbp, r10
    rbp = t26;

    // 0x180753c0c: mov r9, rbp
    r9 = v3521;

    // 0x180753c0f: xor r9, rsi
    r9 = t27;

    // 0x180753c12: imul r9, rsi
    r9 = t28;

    // 0x180753c16: mov rcx, r9
    rcx = v3539;

    // 0x180753c19: shr rcx, 0x3c
    rcx = t29;

    // 0x180753c1d: mov rdi, r9
    rdi = v3539;

    // 0x180753c20: shr rdi, 0x20
    rdi = t30;

    // 0x180753c24: shr rdi, cl
    rdi = t31;

    // 0x180753c31: mov r11, rbp
    r11 = v3521;

    // 0x180753c34: xor r11, r10
    r11 = t32;

    // 0x180753c37: imul r11, r10
    r11 = t33;

    // 0x180753c3b: mov rcx, r11
    rcx = v3579;

    // 0x180753c3e: shr rcx, 0x3c
    rcx = t34;

    // 0x180753c42: mov rbx, r11
    rbx = v3579;

    // 0x180753c45: shr rbx, 0x20
    rbx = t35;

    // 0x180753c49: shr rbx, cl
    rbx = t36;

    // 0x180753c4c: xor rdi, r9
    rdi = t37;

    // 0x180753c4f: imul rdi, rsi
    rdi = t38;

    // 0x180753c53: xor rbx, r11
    rbx = t39;

    // 0x180753c56: imul rbx, r10
    rbx = t40;

    // 0x180753c5a: xor rbx, rdi
    rbx = t41;

    // 0x180753c62: mov r9, rbx
    r9 = v3630;

    // 0x180753c65: sub r9, r14
    r9 = t42;

    // 0x180753c72: mov r11, rax
    r11 = v2792;

    // 0x180753c75: xor r11, r10
    r11 = v3658;

    // 0x180753c7c: mov rcx, r11
    rcx = v3669;

    // 0x180753c83: mov rsi, r11
    rsi = v3669;

    // 0x180753c97: add rbx, r9
    rbx = t43;

    // 0x180753cab: mov r10, rax
    r10 = v2792;

    // 0x180753cae: xor r10, r9
    r10 = v3719;

    // 0x180753cb5: mov rcx, r10
    rcx = v3730;

    // 0x180753cbc: mov r11, r10
    r11 = v3730;

    // 0x180753ce7: mov r11, rax
    r11 = v2792;

    // 0x180753cea: xor r11, r10
    r11 = v3786;

    // 0x180753cf1: mov rcx, r11
    rcx = v3797;

    // 0x180753cf8: mov r15, r11
    r15 = v3797;

    // 0x180753d23: xor rax, r11
    rax = v3853;

    // 0x180753d2a: mov rcx, rax
    rcx = v3862;

    // 0x180753d31: mov r15, rax
    r15 = v3862;

    // 0x180753d65: mov r9, rbp
    r9 = v3521;

    // 0x180753d68: xor r9, rsi
    r9 = t44;

    // 0x180753d6b: imul r9, rsi
    r9 = t45;

    // 0x180753d6f: mov rcx, r9
    rcx = v3945;

    // 0x180753d72: shr rcx, 0x3c
    rcx = t46;

    // 0x180753d76: mov r10, r9
    r10 = v3945;

    // 0x180753d79: shr r10, 0x20
    r10 = t47;

    // 0x180753d7d: shr r10, cl
    r10 = t48;

    // 0x180753d80: xor r10, r9
    r10 = t49;

    // 0x180753d83: imul r10, rsi
    r10 = t50;

    // 0x180753d89: xor r10, rdi
    r10 = t51;

    // 0x180753d99: sete al
    rax = t52;

    // 0x180753da6: mov r9, rbp
    r9 = v3521;

    // 0x180753da9: xor r9, rsi
    r9 = t53;

    // 0x180753dac: imul r9, rsi
    r9 = t54;

    // 0x180753db0: mov rcx, r9
    rcx = v4022;

    // 0x180753db3: shr rcx, 0x3c
    rcx = t55;

    // 0x180753db7: mov r10, r9
    r10 = v4022;

    // 0x180753dba: shr r10, 0x20
    r10 = t56;

    // 0x180753dbe: shr r10, cl
    r10 = t57;

    // 0x180753dc1: and al, dl
    rax = t58;

    // 0x180753dc3: xor r10, r9
    r10 = t59;

    // 0x180753dc6: imul r10, rsi
    r10 = t60;

    // 0x180753dca: xor r10, rdi
    r10 = t61;

    // 0x180753dda: sete dl
    rdx = t62;

    // 0x180753de7: mov r9, rbp
    r9 = v3521;

    // 0x180753dea: xor r9, rsi
    r9 = t63;

    // 0x180753ded: imul r9, rsi
    r9 = t64;

    // 0x180753df1: mov rcx, r9
    rcx = v4099;

    // 0x180753df4: shr rcx, 0x3c
    rcx = t65;

    // 0x180753df8: mov r10, r9
    r10 = v4099;

    // 0x180753dfb: shr r10, 0x20
    r10 = t66;

    // 0x180753dff: shr r10, cl
    r10 = t67;

    // 0x180753e02: xor r10, r9
    r10 = t68;

    // 0x180753e05: imul r10, rsi
    r10 = t69;

    // 0x180753e09: xor r10, rdi
    r10 = t70;

    // 0x180753e0c: and dl, al
    rdx = t71;

    // 0x180753e20: sete cl
    rcx = t72;

    // 0x180753e23: movzx eax, dl
    rax = t73;

    // 0x180753e26: and ecx, eax
    rcx = t74;

    // 0x180753e2d: imul rbx, rcx
    rbx = t75;

    // 0x180753e43: mov r11, rcx
    r11 = v4211;

    // 0x180753e46: mov r12, qword ptr [r12 + 0x38]
    r12 = v2050;

    // 0x180753e55: mov rsi, r12
    rsi = v4215;

    // 0x180753e58: xor rsi, rdx
    rsi = t76;

    // 0x180753e5b: imul rsi, rdx
    rsi = t77;

    // 0x180753e5f: mov rcx, rsi
    rcx = v4228;

    // 0x180753e62: shr rcx, 0x3c
    rcx = t78;

    // 0x180753e66: mov rax, rsi
    rax = v4228;

    // 0x180753e69: shr rax, 0x20
    rax = t79;

    // 0x180753e6d: shr rax, cl
    rax = t80;

    // 0x180753e70: xor rax, rsi
    rax = t81;

    // 0x180753e73: imul rax, rdx
    rax = t82;

    // 0x180753e81: mov rsi, r12
    rsi = v4215;

    // 0x180753e84: xor rsi, rdx
    rsi = t83;

    // 0x180753e87: imul rsi, rdx
    rsi = t84;

    // 0x180753e8b: mov rcx, rsi
    rcx = v4279;

    // 0x180753e8e: shr rcx, 0x3c
    rcx = t85;

    // 0x180753e92: mov rdi, rsi
    rdi = v4279;

    // 0x180753e95: shr rdi, 0x20
    rdi = t86;

    // 0x180753e99: shr rdi, cl
    rdi = t87;

    // 0x180753e9c: xor rdi, rsi
    rdi = t88;

    // 0x180753e9f: imul rdi, rdx
    rdi = t89;

    // 0x180753ea3: xor rdi, rax
    rdi = t90;

    // 0x180753eb0: xor rdx, rdi
    rdx = t91;

    // 0x180753ebd: mov r9, r12
    r9 = v4215;

    // 0x180753ec0: xor r9, rdi
    r9 = t92;

    // 0x180753ec3: imul r9, rdi
    r9 = t93;

    // 0x180753ec7: mov rcx, r9
    rcx = v4346;

    // 0x180753eca: shr rcx, 0x3c
    rcx = t94;

    // 0x180753ece: mov rsi, r9
    rsi = v4346;

    // 0x180753ed1: shr rsi, 0x20
    rsi = t95;

    // 0x180753ed5: shr rsi, cl
    rsi = t96;

    // 0x180753ed8: xor rsi, r9
    rsi = t97;

    // 0x180753edb: imul rsi, rdi
    rsi = t98;

    // 0x180753edf: xor rsi, rax
    rsi = t99;

    // 0x180753eec: mov r9, r12
    r9 = v4215;

    // 0x180753ef4: xor r9, rdi
    r9 = t100;

    // 0x180753ef7: imul r9, rdi
    r9 = t101;

    // 0x180753efb: mov rcx, r9
    rcx = v4415;

    // 0x180753efe: shr rcx, 0x3c
    rcx = t102;

    // 0x180753f02: mov r10, r9
    r10 = v4415;

    // 0x180753f05: shr r10, 0x20
    r10 = t103;

    // 0x180753f09: shr r10, cl
    r10 = t104;

    // 0x180753f16: xor rcx, rsi
    rcx = t105;

    // 0x180753f19: or rcx, rdx
    rcx = t106;

    // 0x180753f1c: xor r10, r9
    r10 = t107;

    // 0x180753f1f: imul r10, rdi
    r10 = t108;

    // 0x180753f23: xor r10, rax
    r10 = t109;

    // 0x180753f30: xor rdx, r10
    rdx = t110;

    // 0x180753f36: mov r15, r8
    r15 = v3253;

    // 0x180753f3c: lea rdi, [r14 + rbx]
    rdi = t111;

    // 0x180753f4a: sub r10, rdi
    r10 = t112;

    // 0x180753f4d: neg rdi
    rdi = t113;

    // 0x180753f59: imul r10, rsi
    r10 = v4502;

    // 0x180753f5f: or rdx, rcx
    rdx = t114;

    // 0x180753f62: sete sil
    rsi = t115;

    // 0x180753f66: and r11d, esi
    r11 = t116;

    // 0x180753f78: mov rsi, r12
    rsi = v4215;

    // 0x180753f7b: xor rsi, rdx
    rsi = t117;

    // 0x180753f7e: imul rsi, rdx
    rsi = t118;

    // 0x180753f82: mov rcx, rsi
    rcx = v4581;

    // 0x180753f85: shr rcx, 0x3c
    rcx = t119;

    // 0x180753f89: mov r12, r13
    r12 = v2790;

    // 0x180753f8c: mov r8, rsi
    r8 = v4581;

    // 0x180753f8f: shr r8, 0x20
    r8 = t120;

    // 0x180753f93: shr r8, cl
    r8 = t121;

    // 0x180753f96: xor r8, rsi
    r8 = t122;

    // 0x180753f99: imul r8, rdx
    r8 = t123;

    // 0x180753f9d: xor r8, rax
    r8 = t124;

    // 0x180753fa5: mov rax, r8
    rax = v4623;

    // 0x180753fa8: sub rax, r14
    rax = t125;

    // 0x180753fab: sub rax, rbx
    rax = t126;

    // 0x180753fae: sub rax, r10
    rax = t127;

    // 0x180753fbb: add r9, rax
    r9 = t128;

    // 0x180753fbe: imul r9, r11
    r9 = t129;

    // 0x180753fd1: mov r11, r15
    r11 = v4489;

    // 0x180753fe1: lea rax, [r10 + r9]
    rax = t130;

    // 0x180753fe9: sub rdi, rax
    rdi = t131;

    // 0x180753ff6: mov r15, qword ptr [rsp + 0x50]
    r15 = v3208;

    // 0x180753ffb: mov rax, r15
    rax = v4747;

    // 0x180753ffe: xor rax, rsi
    rax = t132;

    // 0x180754001: imul rax, rsi
    rax = t133;

    // 0x180754005: mov rcx, rax
    rcx = v4758;

    // 0x180754008: shr rcx, 0x3c
    rcx = t134;

    // 0x18075400c: mov rdx, rax
    rdx = v4758;

    // 0x18075400f: shr rdx, 0x20
    rdx = t135;

    // 0x180754013: shr rdx, cl
    rdx = t136;

    // 0x180754020: add r8, rdi
    r8 = t137;

    // 0x180754023: xor rdx, rax
    rdx = t138;

    // 0x180754026: imul rdx, rsi
    rdx = t139;

    // 0x180754034: mov rsi, r15
    rsi = v4747;

    // 0x180754037: xor rsi, rax
    rsi = t140;

    // 0x18075403a: imul rsi, rax
    rsi = t141;

    // 0x18075403e: mov rcx, rsi
    rcx = v4819;

    // 0x180754041: shr rcx, 0x3c
    rcx = t142;

    // 0x180754045: mov rdi, rsi
    rdi = v4819;

    // 0x180754048: shr rdi, 0x20
    rdi = t143;

    // 0x18075404c: shr rdi, cl
    rdi = t144;

    // 0x18075404f: xor rdi, rsi
    rdi = t145;

    // 0x180754052: imul rdi, rax
    rdi = t146;

    // 0x180754056: xor rdi, rdx
    rdi = t147;

    // 0x180754063: mov r13, r15
    r13 = v4747;

    // 0x180754066: xor r13, rax
    r13 = t148;

    // 0x180754069: imul r13, rax
    r13 = t149;

    // 0x18075406d: mov rcx, r13
    rcx = v4877;

    // 0x180754070: shr rcx, 0x3c
    rcx = t150;

    // 0x180754074: mov rsi, r13
    rsi = v4877;

    // 0x180754077: shr rsi, 0x20
    rsi = t151;

    // 0x18075407b: shr rsi, cl
    rsi = t152;

    // 0x180754088: xor rcx, rdi
    rcx = t153;

    // 0x18075408b: xor rsi, r13
    rsi = t154;

    // 0x18075408e: imul rsi, rax
    rsi = t155;

    // 0x180754092: xor rsi, rdx
    rsi = t156;

    // 0x18075409f: xor rdi, rsi
    rdi = t157;

    // 0x1807540a2: or rdi, rcx
    rdi = t158;

    // 0x1807540af: mov rsi, r15
    rsi = v4747;

    // 0x1807540b2: xor rsi, rax
    rsi = t159;

    // 0x1807540b5: imul rsi, rax
    rsi = t160;

    // 0x1807540b9: mov rcx, rsi
    rcx = v4960;

    // 0x1807540bc: shr rcx, 0x3c
    rcx = t161;

    // 0x1807540c0: mov r13, rsi
    r13 = v4960;

    // 0x1807540c3: shr r13, 0x20
    r13 = t162;

    // 0x1807540c7: shr r13, cl
    r13 = t163;

    // 0x1807540ca: xor r13, rsi
    r13 = t164;

    // 0x1807540cd: imul r13, rax
    r13 = t165;

    // 0x1807540d1: xor r13, rdx
    r13 = t166;

    // 0x1807540de: xor rax, r13
    rax = t167;

    // 0x1807540e4: mov rsi, qword ptr [rsp + 8]
    rsi = v4711;

    // 0x1807540f4: imul r8, rcx
    r8 = v4789;

    // 0x1807540fa: or rax, rdi
    rax = t168;

    // 0x1807540fd: sete cl
    rcx = t169;

    // 0x180754100: and esi, ecx
    rsi = t170;

    // 0x180754102: mov r11, rsi
    r11 = v5061;

    // 0x180754114: mov rsi, r15
    rsi = v4747;

    // 0x180754117: xor rsi, rax
    rsi = t171;

    // 0x18075411a: imul rsi, rax
    rsi = t172;

    // 0x18075411e: mov rcx, rsi
    rcx = v5092;

    // 0x180754121: shr rcx, 0x3c
    rcx = t173;

    // 0x180754125: mov rdi, rsi
    rdi = v5092;

    // 0x180754128: shr rdi, 0x20
    rdi = t174;

    // 0x18075412c: shr rdi, cl
    rdi = t175;

    // 0x18075412f: xor rdi, rsi
    rdi = t176;

    // 0x180754132: imul rdi, rax
    rdi = t177;

    // 0x180754136: xor rdi, rdx
    rdi = t178;

    // 0x180754139: mov rax, rdi
    rax = v5132;

    // 0x18075413c: sub rax, r14
    rax = t179;

    // 0x18075413f: sub rax, rbx
    rax = t180;

    // 0x180754142: sub rax, r10
    rax = t181;

    // 0x180754145: sub rax, r9
    rax = t182;

    // 0x180754148: sub rax, r8
    rax = t183;

    // 0x180754155: add rcx, rax
    rcx = t184;

    // 0x180754158: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180754164: add r14, rbx
    r14 = t185;

    // 0x180754167: add r14, qword ptr [rsp]
    r14 = t186;

    // 0x18075416b: add r14, r8
    r14 = t187;

    // 0x180754178: add rax, r14
    rax = t188;

    // 0x18075417b: imul rcx, r11
    rcx = t189;

    // 0x18075417f: add rax, rcx
    rax = t190;

    // 0x18075418b: lea eax, [r15 + rcx]
    rax = t191;

    // 0x180754194: and eax, edx
    rax = t192;

    // 0x18075419a: setb dl
    rdx = t193;

    // 0x18075419d: mov r9, qword ptr [rsp + 0x18]
    r9 = v3318;

    // 0x1807541a2: lea ecx, [rdx + r9]
    rcx = t194;

    // 0x1807541a6: mov rsi, rcx
    rsi = v5304;

    // 0x1807541a9: shl rsi, 0x16
    rsi = t195;

    // 0x1807541ad: or rax, rsi
    rax = t196;

    // 0x1807541b8: sete sil
    rsi = t197;

    // 0x1807541bc: and esi, edx
    rsi = t198;

    // 0x1807541be: mov r11, qword ptr [rsp + 0x10]
    r11 = v3413;

    // 0x1807541c3: add esi, r11d
    rsi = t199;

    // 0x1807541c6: shl rsi, 0x2c
    rsi = t200;

    // 0x1807541d4: and rax, rcx
    rax = t201;

    // 0x1807541d7: or rax, rsi
    rax = t202;

    // 0x1807541e4: imul rdx, rax
    rdx = t203;

    // 0x1807541f2: mov rsi, rbp
    rsi = v3521;

    // 0x1807541f5: xor rsi, rax
    rsi = t204;

    // 0x1807541f8: imul rsi, rax
    rsi = t205;

    // 0x1807541fc: mov rcx, rsi
    rcx = v5397;

    // 0x1807541ff: shr rcx, 0x3c
    rcx = t206;

    // 0x180754203: mov r8, rsi
    r8 = v5397;

    // 0x180754206: shr r8, 0x20
    r8 = t207;

    // 0x18075420a: shr r8, cl
    r8 = t208;

    // 0x18075420d: xor r8, rsi
    r8 = t209;

    // 0x18075421a: xor rbp, rsi
    rbp = t210;

    // 0x18075421d: imul rbp, rsi
    rbp = t211;

    // 0x180754221: mov rcx, rbp
    rcx = v5442;

    // 0x180754224: shr rcx, 0x3c
    rcx = t212;

    // 0x180754228: mov r10, rbp
    r10 = v5442;

    // 0x18075422b: shr r10, 0x20
    r10 = t213;

    // 0x18075422f: shr r10, cl
    r10 = t214;

    // 0x180754232: imul r8, rax
    r8 = t215;

    // 0x180754236: xor r10, rbp
    r10 = t216;

    // 0x180754239: imul r10, rsi
    r10 = t217;

    // 0x18075423d: xor r10, r8
    r10 = t218;

    // 0x18075424a: xor rax, r10
    rax = t219;

    // 0x180754257: add rsi, rax
    rsi = t220;

    // 0x18075425a: mov r14, r15
    r14 = v4747;

    // 0x18075425d: sub rdx, r15
    rdx = t221;

    // 0x180754260: mov r15, qword ptr [rsp + 0x68]
    r15 = v3212;

    // 0x180754265: imul rdx, r15
    rdx = v5514;

    // 0x180754269: lea ecx, [rsi + r14]
    rcx = t222;

    // 0x18075426d: add r14, rdx
    r14 = t223;

    // 0x180754270: mov ebx, esi
    rbx = t224;

    // 0x180754277: and ebx, eax
    rbx = t225;

    // 0x180754279: and ecx, eax
    rcx = t226;

    // 0x18075427b: mov r8, rsi
    r8 = v5504;

    // 0x18075427e: shr r8, 0x16
    r8 = t227;

    // 0x180754282: mov r10d, r8d
    r10 = t228;

    // 0x180754285: and r10d, eax
    r10 = t229;

    // 0x180754292: seta al
    rax = t230;

    // 0x180754295: add r9d, eax
    r9 = t231;

    // 0x180754298: add r8d, r9d
    r8 = t232;

    // 0x18075429b: and r13d, r8d
    r13 = t233;

    // 0x18075429e: shl r8, 0x16
    r8 = t234;

    // 0x1807542a2: or rcx, r8
    rcx = t235;

    // 0x1807542a5: shr rsi, 0x2c
    rsi = t236;

    // 0x1807542a9: add esi, r11d
    rsi = t237;

    // 0x1807542b1: seta bl
    rbx = t238;

    // 0x1807542be: sete r8b
    r8 = t239;

    // 0x1807542c2: and r8d, eax
    r8 = t240;

    // 0x1807542c5: or r8d, ebx
    r8 = t241;

    // 0x1807542c8: add r8d, esi
    r8 = t242;

    // 0x1807542d5: and rcx, rax
    rcx = t243;

    // 0x1807542d8: shl r8, 0x2c
    r8 = t244;

    // 0x1807542dc: or rcx, r8
    rcx = t245;

    // 0x1807542e9: imul rax, rcx
    rax = t246;

    // 0x1807542ed: sub rax, r14
    rax = t247;

    // 0x1807542f0: mov r9, qword ptr [rsp + 0x58]
    r9 = v4172;

    // 0x1807542f5: imul rax, r9
    rax = t248;

    // 0x1807542f9: add r14, rax
    r14 = t249;

    // 0x1807542fc: add rax, rdx
    rax = t250;

    // 0x1807542ff: mov r11, qword ptr [rsp + 0x40]
    r11 = v4518;

    // 0x180754304: or r11, qword ptr [rsp + 0x28]
    r11 = t251;

    // 0x180754309: mov rbp, qword ptr [rsp + 0x20]
    rbp = v5027;

    // 0x18075430e: mov rdx, rbp
    rdx = v5781;

    // 0x180754311: mov rsi, qword ptr [rsp + 8]
    rsi = v5061;

    // 0x180754316: or rdx, rsi
    rdx = t252;

    // 0x180754319: mov rcx, r11
    rcx = v5774;

    // 0x18075431c: or rcx, rdx
    rcx = t253;

    // 0x18075431f: neg rax
    rax = t254;

    // 0x180754322: imul rax, rcx
    rax = t255;

    // 0x180754326: add rax, r14
    rax = t256;

    // 0x180754329: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180754333: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180754340: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x180754348: mov r10, qword ptr [r12 + 0x120]
    r10 = v2058;

    // 0x180754350: mov rcx, qword ptr [rsp]
    rcx = v5250;

    // 0x18075435d: mov rax, qword ptr [rsp + 0x48]
    rax = v4215;

    // 0x180754362: sub r10, rax
    r10 = t257;

    // 0x180754365: imul r10, rdx
    r10 = t258;

    // 0x180754369: add r10, rax
    r10 = t259;

    // 0x18075437b: mov r13, qword ptr [rsp + 0x30]
    r13 = v4489;

    // 0x180754390: mov rbx, qword ptr [r12 + 0x78]
    rbx = v2048;

    // 0x180754395: add rbx, r10
    rbx = t260;

    // 0x180754398: mov r14, r11
    r14 = v5774;

    // 0x18075439b: or r14, r15
    r14 = t261;

    // 0x18075439e: or r14, r9
    r14 = t262;

    // 0x1807543a1: add r10, qword ptr [r12 + 0xf0]
    r10 = t263;

    // 0x1807543a9: imul r14, rbx
    r14 = t264;

    // 0x1807543ad: sub r10, r14
    r10 = t265;

    // 0x1807543b0: add r14, rax
    r14 = t266;

    // 0x1807543bd: add rax, r14
    rax = t267;

    // 0x1807543c0: imul r10, rdx
    r10 = t268;

    // 0x1807543c4: add rax, r10
    rax = t269;

    // 0x1807543d6: mov r10, r13
    r10 = v5912;

    // 0x1807543e9: or r10, qword ptr [rsp + 0x78]
    r10 = v3176;

    // 0x1807543ee: or r10, rbp
    r10 = v5781;

    // 0x1807543f1: or r10, rsi
    r10 = t270;

    // 0x1807543f4: or r10, r11
    r10 = t271;

    // 0x1807543f7: or r10, r9
    r10 = t272;

    // 0x180754404: imul rbx, r10
    rbx = t273;

    // 0x180754412: add r14, rbx
    r14 = t274;

    // 0x180754415: imul r14, r8
    r14 = t275;

    // 0x180754419: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5836;

    // 0x18075441e: sub r8, rcx
    r8 = t276;

    // 0x180754421: imul r8, rdx
    r8 = t277;

    // 0x180754425: add r8, rcx
    r8 = t278;

    // 0x180754442: imul rdx, r10
    rdx = t279;

    // 0x180754450: add rsi, rdx
    rsi = t280;

    // 0x18075445d: add rdx, qword ptr [rsp + 0x70]
    rdx = t281;

    // 0x180754462: imul rdx, r9
    rdx = t282;

    // 0x180754466: mov rcx, qword ptr [rsp + 0x38]
    rcx = v5191;

    // 0x18075446e: sub rax, rdx
    rax = t283;

    // 0x18075447b: add r8, rax
    r8 = t284;

    // 0x180754488: mov r10, qword ptr [rsp + 0x80]
    r10 = v3137;

    // 0x18075449e: lea r14, [rbx + r13]
    r14 = v6207;

    // 0x1807544a2: imul r14, r15
    r14 = v6209;

    // 0x1807544b6: imul r15, r9
    r15 = t285;

    // 0x1807544ba: imul rsi, qword ptr [r12 + 0xf8]
    rsi = t286;

    // 0x1807544c3: imul r8, r11
    r8 = t287;

    // 0x1807544c7: sub rbx, r15
    rbx = t288;

    // 0x1807544d4: add rbp, rbx
    rbp = t289;

    // 0x1807544d7: imul rbp, r11
    rbp = t290;

    // 0x1807544db: sub rbx, rbp
    rbx = t291;

    // 0x1807544e8: add rax, rbx
    rax = t292;

    // 0x1807544eb: imul rax, qword ptr [rsp + 0x20]
    rax = v6277;

    // 0x1807544f9: sub rdi, rdx
    rdi = t293;

    // 0x1807544fc: sub rdi, r8
    rdi = t294;

    // 0x180754509: add rsi, rdi
    rsi = t295;

    // 0x18075450c: add rdx, rcx
    rdx = t296;

    // 0x18075450f: add rdx, r8
    rdx = t297;

    // 0x18075451c: add rdi, rdx
    rdi = t298;

    // 0x18075451f: mov r8, qword ptr [rsp + 8]
    r8 = v5061;

    // 0x180754524: imul rsi, r8
    rsi = t299;

    // 0x180754528: add rdi, rsi
    rdi = t300;

    // 0x18075453d: add rdx, qword ptr [rsp + 0x60]
    rdx = t301;

    // 0x180754542: imul rdx, qword ptr [rsp + 0x28]
    rdx = t302;

    // 0x180754548: mov rdi, qword ptr [rsp + 0x18]
    rdi = v5823;

    // 0x18075455d: add rsi, rdx
    rsi = t303;

    // 0x180754576: sub rbx, rax
    rbx = t304;

    // 0x180754579: add rbx, r13
    rbx = t305;

    // 0x18075457c: imul rbx, r8
    rbx = t306;

    // 0x180754580: add rdx, rdi
    rdx = v6391;

    // 0x180754586: add rdx, r15
    rdx = t307;

    // 0x180754589: add rdx, rbp
    rdx = t308;

    // 0x18075458c: add rdx, rax
    rdx = t309;

    // 0x18075458f: add rdx, rbx
    rdx = t310;

    // 0x18075459c: add rax, rdx
    rax = t311;

    // 0x18075459f: add rax, qword ptr [rsp]
    rax = t312;

    // 0x1807545aa: pop rbp
    rbp = v2057;

    // 0x1803e304b: mov rsp, r12
    rsp = v4594;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5815;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5891;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5999;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6111;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6093;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6237;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18021da35: mov r12, rcx
    r12 = v6562;

    // 0x18021da42: mov r9, rcx
    r9 = v6562;

    // 0x18021da45: imul r9, rax
    r9 = t313;

    // 0x18021da49: mov r13, r9
    r13 = v6736;

    // 0x18021da4c: shr r13, 0x20
    r13 = t314;

    // 0x18021da50: mov rcx, r9
    rcx = v6736;

    // 0x18021da53: shr rcx, 0x3c
    rcx = t315;

    // 0x18021da57: shr r13, cl
    r13 = t316;

    // 0x18021da5a: mov rdi, r8
    rdi = v6554;

    // 0x18021da5d: mov rbx, rdx
    rbx = v6564;

    // 0x18021da60: xor r13, r9
    r13 = t317;

    // 0x18021da63: imul r13, rax
    r13 = t318;

    // 0x18021da67: xor r13, r12
    r13 = t319;

    // 0x18021da6a: mov rsi, qword ptr [r8 + 8]
    rsi = 0x0;

    // 0x18021dac3: mov r14, rsi
    r14 = v6787;

    // 0x18021dac6: sub r14, qword ptr [rdi]
    r14 = v6798;

    // 0x18021dad3: imul rax, r13
    rax = t320;

    // 0x18021dae1: xor r8, rax
    r8 = t321;

    // 0x18021dae4: mov rax, r14
    rax = v6800;

    // 0x18021dae9: idiv r8
    rax = t322;
    rdx = t323;

    // 0x18021daf6: imul rdx, r13
    rdx = t324;

    // 0x18021db04: xor rcx, rdx
    rcx = t325;

    // 0x18021db07: mov rbp, rax
    rbp = v6828;

    // 0x18021db0a: shr rbp, cl
    rbp = t326;

    // 0x18021db0d: lea r9, [rax + rcx]
    r9 = t327;

    // 0x18021db1b: imul rcx, r13
    rcx = t328;

    // 0x18021db29: xor rdx, rcx
    rdx = t329;

    // 0x18021db2c: mov rcx, rdx
    rcx = v6865;

    // 0x18021db2f: sub rcx, rbp
    rcx = t330;

    // 0x18021db32: add rbp, rax
    rbp = t331;

    // 0x18021db3d: cmovbe rbp, r9
    rbp = t332;

    // 0x18021db44: cmova rbp, rdx
    rbp = t333;

    // 0x18021db48: imul r8, rbp
    r8 = t334;

    // 0x18021db56: imul rax, r13
    rax = t335;

    // 0x18021db64: xor rcx, r12
    rcx = t336;

    // 0x18021db67: xor rcx, rax
    rcx = t337;

    // 0x18021db74: imul rax, r13
    rax = t338;

    // 0x18021db7f: sub r9, rax
    r9 = t339;

    // 0x18021db82: mov rdx, r8
    rdx = v6921;

    // 0x18021db85: call r9
    rsp = 0x7fff001fef28;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t340;
    *(uint8_t*)0x7fff001fee4e = t341;
    *(uint8_t*)0x7fff001fee4d = t342;
    *(uint8_t*)0x7fff001fee4c = t343;
    *(uint8_t*)0x7fff001fee4b = t344;
    *(uint8_t*)0x7fff001fee4a = t345;
    *(uint8_t*)0x7fff001fee49 = t346;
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
    *(uint8_t*)0x7fff001fee7f = t347;
    *(uint8_t*)0x7fff001fee7e = t348;
    *(uint8_t*)0x7fff001fee7d = t349;
    *(uint8_t*)0x7fff001fee7c = t350;
    *(uint8_t*)0x7fff001fee7b = t351;
    *(uint8_t*)0x7fff001fee7a = t352;
    *(uint8_t*)0x7fff001fee79 = t353;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t354;
    *(uint8_t*)0x7fff001fee26 = t355;
    *(uint8_t*)0x7fff001fee25 = t356;
    *(uint8_t*)0x7fff001fee24 = t357;
    *(uint8_t*)0x7fff001fee23 = t358;
    *(uint8_t*)0x7fff001fee22 = t359;
    *(uint8_t*)0x7fff001fee21 = t360;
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
    *(uint8_t*)0x7fff001feebf = t361;
    *(uint8_t*)0x7fff001feebe = t362;
    *(uint8_t*)0x7fff001feebd = t363;
    *(uint8_t*)0x7fff001feebc = t364;
    *(uint8_t*)0x7fff001feebb = t365;
    *(uint8_t*)0x7fff001feeba = t366;
    *(uint8_t*)0x7fff001feeb9 = t367;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t368;
    *(uint8_t*)0x7fff001feec6 = t369;
    *(uint8_t*)0x7fff001feec5 = t370;
    *(uint8_t*)0x7fff001feec4 = t371;
    *(uint8_t*)0x7fff001feec3 = t372;
    *(uint8_t*)0x7fff001feec2 = t373;
    *(uint8_t*)0x7fff001feec1 = t374;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t375;
    *(uint8_t*)0x7fff001feee6 = t376;
    *(uint8_t*)0x7fff001feee5 = t377;
    *(uint8_t*)0x7fff001feee4 = t378;
    *(uint8_t*)0x7fff001feee3 = t379;
    *(uint8_t*)0x7fff001feee2 = t380;
    *(uint8_t*)0x7fff001feee1 = t381;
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
    *(uint8_t*)0x7fff001feeff = t382;
    *(uint8_t*)0x7fff001feefe = t383;
    *(uint8_t*)0x7fff001feefd = t384;
    *(uint8_t*)0x7fff001feefc = t385;
    *(uint8_t*)0x7fff001feefb = t386;
    *(uint8_t*)0x7fff001feefa = t387;
    *(uint8_t*)0x7fff001feef9 = t388;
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
    *(uint8_t*)0x7fff001fef0f = t389;
    *(uint8_t*)0x7fff001fef0e = t390;
    *(uint8_t*)0x7fff001fef0d = t391;
    *(uint8_t*)0x7fff001fef0c = t392;
    *(uint8_t*)0x7fff001fef0b = t393;
    *(uint8_t*)0x7fff001fef0a = t394;
    *(uint8_t*)0x7fff001fef09 = t395;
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
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t396;
    *(uint8_t*)0x7fff001fef36 = t397;
    *(uint8_t*)0x7fff001fef35 = t398;
    *(uint8_t*)0x7fff001fef34 = t399;
    *(uint8_t*)0x7fff001fef33 = t400;
    *(uint8_t*)0x7fff001fef32 = t401;
    *(uint8_t*)0x7fff001fef31 = t402;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t403;
    *(uint8_t*)0x7fff001fef66 = t404;
    *(uint8_t*)0x7fff001fef65 = t405;
    *(uint8_t*)0x7fff001fef64 = t406;
    *(uint8_t*)0x7fff001fef63 = t407;
    *(uint8_t*)0x7fff001fef62 = t408;
    *(uint8_t*)0x7fff001fef61 = t409;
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
    *(uint8_t*)0x7fff001fef7f = t410;
    *(uint8_t*)0x7fff001fef7e = t411;
    *(uint8_t*)0x7fff001fef7d = t412;
    *(uint8_t*)0x7fff001fef7c = t413;
    *(uint8_t*)0x7fff001fef7b = t414;
    *(uint8_t*)0x7fff001fef7a = t415;
    *(uint8_t*)0x7fff001fef79 = t416;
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
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t417;
    *(uint8_t*)0x7fff001fefbe = t418;
    *(uint8_t*)0x7fff001fefbd = t419;
    *(uint8_t*)0x7fff001fefbc = t420;
    *(uint8_t*)0x7fff001fefbb = t421;
    *(uint8_t*)0x7fff001fefba = t422;
    *(uint8_t*)0x7fff001fefb9 = t423;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ae927: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18129b765: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18129b776: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18075399e: push rbp
    *(uint8_t*)0x7fff001fee37 = t417;
    *(uint8_t*)0x7fff001fee36 = t418;
    *(uint8_t*)0x7fff001fee35 = t419;
    *(uint8_t*)0x7fff001fee34 = t420;
    *(uint8_t*)0x7fff001fee33 = t421;
    *(uint8_t*)0x7fff001fee32 = t422;
    *(uint8_t*)0x7fff001fee31 = t423;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180753adb: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x997db1c5209b4fd7;

    // 0x180753ae8: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v3137;

    // 0x180753b00: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x878dcfe517f91b01;

    // 0x180753b06: mov qword ptr [rsp + 0x78], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v3176;

    // 0x180753b17: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x878dcfe517f91b02;

    // 0x180753b27: mov qword ptr [rsp + 0x68], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3212;

    // 0x180753b6b: mov edi, ecx
    *(bytes<0>*)<sym> = t424;

    // 0x180753b6d: and edi, esi
    *(bytes<0>*)<sym> = t425;

    // 0x180753b6f: lea ebp, [rcx + r9]
    *(bytes<0>*)<sym> = t426;

    // 0x180753b73: and ebp, esi
    *(bytes<0>*)<sym> = t427;

    // 0x180753b81: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fedff = t428;
    *(uint8_t*)0x7fff001fedfe = t429;
    *(uint8_t*)0x7fff001fedfd = t430;
    *(uint8_t*)0x7fff001fedfc = t431;
    *(uint8_t*)0x7fff001fedfb = t432;
    *(uint8_t*)0x7fff001fedfa = t433;
    *(uint8_t*)0x7fff001fedf9 = t434;
    *(uint64_t*)0x7fff001fedf8 = v3208;

    // 0x180753b8d: mov qword ptr [rsp + 0x18], rsi
    *(uint8_t*)0x7fff001fedc7 = t435;
    *(uint8_t*)0x7fff001fedc6 = t436;
    *(uint8_t*)0x7fff001fedc5 = t437;
    *(uint8_t*)0x7fff001fedc4 = t438;
    *(uint8_t*)0x7fff001fedc3 = t439;
    *(uint8_t*)0x7fff001fedc2 = t440;
    *(uint8_t*)0x7fff001fedc1 = t441;
    *(uint64_t*)0x7fff001fedc0 = v3318;

    // 0x180753b99: mov ebx, r9d
    *(bytes<0>*)<sym> = t442;

    // 0x180753b9c: and ebx, r11d
    *(bytes<0>*)<sym> = t443;

    // 0x180753ba1: cmp edi, ebp
    *(bytes<0>*)<sym> = t444;

    // 0x180753ba7: lea edi, [rsi + r10]
    *(bytes<0>*)<sym> = t445;

    // 0x180753bab: add r9d, edi
    *(bytes<0>*)<sym> = t446;

    // 0x180753bb8: and r10d, r11d
    *(bytes<0>*)<sym> = t447;

    // 0x180753bc2: mov qword ptr [rsp + 0x10], r9
    *(uint8_t*)0x7fff001fedbf = t448;
    *(uint8_t*)0x7fff001fedbe = t449;
    *(uint8_t*)0x7fff001fedbd = t450;
    *(uint8_t*)0x7fff001fedbc = t451;
    *(uint8_t*)0x7fff001fedbb = t452;
    *(uint8_t*)0x7fff001fedba = t453;
    *(uint8_t*)0x7fff001fedb9 = t454;
    *(uint64_t*)0x7fff001fedb8 = v3413;

    // 0x180753bcb: add ecx, r9d
    *(bytes<0>*)<sym> = t455;

    // 0x180753bd1: cmp ebx, r10d
    *(bytes<0>*)<sym> = t456;

    // 0x180753bdb: test edi, 0x3fffff
    *(bytes<0>*)<sym> = t457;

    // 0x180753be5: and r10d, esi
    *(bytes<0>*)<sym> = t458;

    // 0x180753be8: or r10d, r9d
    *(bytes<0>*)<sym> = t459;

    // 0x180753beb: add r10d, ecx
    *(bytes<0>*)<sym> = t460;

    // 0x180753c5d: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee1f = t461;
    *(uint8_t*)0x7fff001fee1e = t462;
    *(uint8_t*)0x7fff001fee1d = t463;
    *(uint8_t*)0x7fff001fee1c = t464;
    *(uint8_t*)0x7fff001fee1b = t465;
    *(uint8_t*)0x7fff001fee1a = t466;
    *(uint8_t*)0x7fff001fee19 = t467;
    *(uint64_t*)0x7fff001fee18 = v3630;

    // 0x180753d96: cmp r10, rax
    *(bytes<0>*)<sym> = t468;

    // 0x180753dd7: cmp r10, rcx
    *(bytes<0>*)<sym> = t469;

    // 0x180753e18: cmp r10, rax
    *(bytes<0>*)<sym> = t470;

    // 0x180753e23: movzx eax, dl
    *(bytes<0>*)<sym> = t471;
    *(bytes<0>*)<sym> = t472;

    // 0x180753e26: and ecx, eax
    *(bytes<0>*)<sym> = t473;

    // 0x180753e28: mov qword ptr [rsp + 0x58], rcx
    *(uint8_t*)0x7fff001fee07 = t474;
    *(uint8_t*)0x7fff001fee06 = t475;
    *(uint8_t*)0x7fff001fee05 = t476;
    *(uint8_t*)0x7fff001fee04 = t477;
    *(uint8_t*)0x7fff001fee03 = t478;
    *(uint8_t*)0x7fff001fee02 = t479;
    *(uint8_t*)0x7fff001fee01 = t480;
    *(uint64_t*)0x7fff001fee00 = v4172;

    // 0x180753e3d: cmp r8, rax
    *(bytes<0>*)<sym> = 0x51da6637ee8d24b8;

    // 0x180753eef: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fedf7 = t481;
    *(uint8_t*)0x7fff001fedf6 = t482;
    *(uint8_t*)0x7fff001fedf5 = t483;
    *(uint8_t*)0x7fff001fedf4 = t484;
    *(uint8_t*)0x7fff001fedf3 = t485;
    *(uint8_t*)0x7fff001fedf2 = t486;
    *(uint8_t*)0x7fff001fedf1 = t487;
    *(uint64_t*)0x7fff001fedf0 = v4215;

    // 0x180753f54: mov qword ptr [rsp + 0x40], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4518;

    // 0x180753f66: and r11d, esi
    *(bytes<0>*)<sym> = t488;

    // 0x180753f69: mov qword ptr [rsp + 0x28], r11
    *(uint8_t*)0x7fff001fedd7 = t489;
    *(uint8_t*)0x7fff001fedd6 = t490;
    *(uint8_t*)0x7fff001fedd5 = t491;
    *(uint8_t*)0x7fff001fedd4 = t492;
    *(uint8_t*)0x7fff001fedd3 = t493;
    *(uint8_t*)0x7fff001fedd2 = t494;
    *(uint8_t*)0x7fff001fedd1 = t495;
    *(uint64_t*)0x7fff001fedd0 = v4552;

    // 0x180753fa0: mov qword ptr [rsp + 0x60], r8
    *(uint8_t*)0x7fff001fee0f = t496;
    *(uint8_t*)0x7fff001fee0e = t497;
    *(uint8_t*)0x7fff001fee0d = t498;
    *(uint8_t*)0x7fff001fee0c = t499;
    *(uint8_t*)0x7fff001fee0b = t500;
    *(uint8_t*)0x7fff001fee0a = t501;
    *(uint8_t*)0x7fff001fee09 = t502;
    *(uint64_t*)0x7fff001fee08 = v4623;

    // 0x180753fce: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9b8cc8bdb5c4a00;

    // 0x180753fd4: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001feddf = 0xdc;
    *(uint8_t*)0x7fff001fedde = 0x36;
    *(uint8_t*)0x7fff001feddd = 0xc3;
    *(uint8_t*)0x7fff001feddc = 0xfc;
    *(uint8_t*)0x7fff001feddb = 0xe4;
    *(uint8_t*)0x7fff001fedda = 0x93;
    *(uint8_t*)0x7fff001fedd9 = 0x81;
    *(uint64_t*)0x7fff001fedd8 = v4489;

    // 0x180753fdc: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fedb0 = v4711;

    // 0x180753fe5: mov qword ptr [rsp], rax
    *(uint8_t*)0x7fff001fedaf = t503;
    *(uint8_t*)0x7fff001fedae = t504;
    *(uint8_t*)0x7fff001fedad = t505;
    *(uint8_t*)0x7fff001fedac = t506;
    *(uint8_t*)0x7fff001fedab = t507;
    *(uint8_t*)0x7fff001fedaa = t508;
    *(uint8_t*)0x7fff001feda9 = t509;
    *(uint64_t*)0x7fff001feda8 = v4724;

    // 0x1807540ef: mov qword ptr [rsp + 0x20], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5027;

    // 0x180754100: and esi, ecx
    *(bytes<0>*)<sym> = t510;

    // 0x180754105: mov qword ptr [rsp + 8], rsi
    *(uint8_t*)0x7fff001fedb7 = t511;
    *(uint8_t*)0x7fff001fedb6 = t512;
    *(uint8_t*)0x7fff001fedb5 = t513;
    *(uint8_t*)0x7fff001fedb4 = t514;
    *(uint8_t*)0x7fff001fedb3 = t515;
    *(uint8_t*)0x7fff001fedb2 = t516;
    *(uint8_t*)0x7fff001fedb1 = t517;
    *(uint64_t*)0x7fff001fedb0 = v5061;

    // 0x18075415c: mov qword ptr [rsp + 0x38], rax
    *(uint8_t*)0x7fff001fede7 = 0x35;
    *(uint8_t*)0x7fff001fede6 = 0x82;
    *(uint8_t*)0x7fff001fede5 = 0xd1;
    *(uint8_t*)0x7fff001fede4 = 0x46;
    *(uint8_t*)0x7fff001fede3 = 0xd3;
    *(uint8_t*)0x7fff001fede2 = 0x8;
    *(uint8_t*)0x7fff001fede1 = 0x60;
    *(uint64_t*)0x7fff001fede0 = v5191;

    // 0x180754182: mov qword ptr [rsp], rax
    *(uint8_t*)0x7fff001fedaf = t518;
    *(uint8_t*)0x7fff001fedae = t519;
    *(uint8_t*)0x7fff001fedad = t520;
    *(uint8_t*)0x7fff001fedac = t521;
    *(uint8_t*)0x7fff001fedab = t522;
    *(uint8_t*)0x7fff001fedaa = t523;
    *(uint8_t*)0x7fff001feda9 = t524;
    *(uint64_t*)0x7fff001feda8 = v5250;

    // 0x18075418b: lea eax, [r15 + rcx]
    *(bytes<0>*)<sym> = t525;

    // 0x180754194: and eax, edx
    *(bytes<0>*)<sym> = t526;

    // 0x180754198: cmp eax, ecx
    *(bytes<0>*)<sym> = t527;

    // 0x1807541a2: lea ecx, [rdx + r9]
    *(bytes<0>*)<sym> = t528;

    // 0x1807541b2: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = t529;

    // 0x1807541bc: and esi, edx
    *(bytes<0>*)<sym> = t530;

    // 0x1807541c3: add esi, r11d
    *(bytes<0>*)<sym> = t531;

    // 0x180754269: lea ecx, [rsi + r14]
    *(bytes<0>*)<sym> = t532;

    // 0x180754270: mov ebx, esi
    *(bytes<0>*)<sym> = t533;

    // 0x180754277: and ebx, eax
    *(bytes<0>*)<sym> = t534;

    // 0x180754279: and ecx, eax
    *(bytes<0>*)<sym> = t535;

    // 0x180754282: mov r10d, r8d
    *(bytes<0>*)<sym> = t536;

    // 0x180754285: and r10d, eax
    *(bytes<0>*)<sym> = t537;

    // 0x180754290: cmp ebx, ecx
    *(bytes<0>*)<sym> = t538;

    // 0x180754295: add r9d, eax
    *(bytes<0>*)<sym> = t539;

    // 0x180754298: add r8d, r9d
    *(bytes<0>*)<sym> = t540;

    // 0x18075429b: and r13d, r8d
    *(bytes<0>*)<sym> = t541;

    // 0x1807542a9: add esi, r11d
    *(bytes<0>*)<sym> = t542;

    // 0x1807542ae: cmp r10d, r13d
    *(bytes<0>*)<sym> = t543;

    // 0x1807542b7: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = t544;

    // 0x1807542c2: and r8d, eax
    *(bytes<0>*)<sym> = t545;

    // 0x1807542c5: or r8d, ebx
    *(bytes<0>*)<sym> = t546;

    // 0x1807542c8: add r8d, esi
    *(bytes<0>*)<sym> = t547;

    // 0x18075432e: mov qword ptr [rsp + 0x18], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x7f;
    *(uint8_t*)0x7fff001fedc2 = 0xff;
    *(uint8_t*)0x7fff001fedc1 = 0xb6;
    *(uint64_t*)0x7fff001fedc0 = v5823;

    // 0x18075433b: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fedbf = t548;
    *(uint8_t*)0x7fff001fedbe = t549;
    *(uint8_t*)0x7fff001fedbd = t550;
    *(uint8_t*)0x7fff001fedbc = t551;
    *(uint8_t*)0x7fff001fedbb = t552;
    *(uint8_t*)0x7fff001fedba = t553;
    *(uint8_t*)0x7fff001fedb9 = t554;
    *(uint64_t*)0x7fff001fedb8 = v5836;

    // 0x180754354: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t555;
    *(uint8_t*)0x7fff001fee46 = t556;
    *(uint8_t*)0x7fff001fee45 = t557;
    *(uint8_t*)0x7fff001fee44 = t558;
    *(uint8_t*)0x7fff001fee43 = t559;
    *(uint8_t*)0x7fff001fee42 = t560;
    *(uint8_t*)0x7fff001fee41 = t561;
    *(uint64_t*)0x7fff001fee40 = v5853;

    // 0x180754358: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t562;
    *(uint8_t*)0x7fff001fee4e = t563;
    *(uint8_t*)0x7fff001fee4d = t564;
    *(uint8_t*)0x7fff001fee4c = t565;
    *(uint8_t*)0x7fff001fee4b = t566;
    *(uint8_t*)0x7fff001fee4a = t567;
    *(uint8_t*)0x7fff001fee49 = t568;
    *(uint64_t*)0x7fff001fee48 = v5815;

    // 0x18075436c: mov qword ptr [r12 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t569;
    *(uint8_t*)0x7fff001fee7e = t570;
    *(uint8_t*)0x7fff001fee7d = t571;
    *(uint8_t*)0x7fff001fee7c = t572;
    *(uint8_t*)0x7fff001fee7b = t573;
    *(uint8_t*)0x7fff001fee7a = t574;
    *(uint8_t*)0x7fff001fee79 = t575;
    *(uint64_t*)0x7fff001fee78 = v5891;

    // 0x1807543c7: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t576;
    *(uint8_t*)0x7fff001feebe = t577;
    *(uint8_t*)0x7fff001feebd = t578;
    *(uint8_t*)0x7fff001feebc = t579;
    *(uint8_t*)0x7fff001feebb = t580;
    *(uint8_t*)0x7fff001feeba = t581;
    *(uint8_t*)0x7fff001feeb9 = t582;
    *(uint64_t*)0x7fff001feeb8 = v5999;

    // 0x180754428: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t583;
    *(uint8_t*)0x7fff001feec6 = t584;
    *(uint8_t*)0x7fff001feec5 = t585;
    *(uint8_t*)0x7fff001feec4 = t586;
    *(uint8_t*)0x7fff001feec3 = t587;
    *(uint8_t*)0x7fff001feec2 = t588;
    *(uint8_t*)0x7fff001feec1 = t589;
    *(uint64_t*)0x7fff001feec0 = v6111;

    // 0x180754430: mov qword ptr [r12 + 0xb8], r14
    *(uint8_t*)0x7fff001feeff = t590;
    *(uint8_t*)0x7fff001feefe = t591;
    *(uint8_t*)0x7fff001feefd = t592;
    *(uint8_t*)0x7fff001feefc = t593;
    *(uint8_t*)0x7fff001feefb = t594;
    *(uint8_t*)0x7fff001feefa = t595;
    *(uint8_t*)0x7fff001feef9 = t596;
    *(uint64_t*)0x7fff001feef8 = v6093;

    // 0x1807544f1: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t597;
    *(uint8_t*)0x7fff001fef3e = t598;
    *(uint8_t*)0x7fff001fef3d = t599;
    *(uint8_t*)0x7fff001fef3c = t600;
    *(uint8_t*)0x7fff001fef3b = t601;
    *(uint8_t*)0x7fff001fef3a = t602;
    *(uint8_t*)0x7fff001fef39 = t603;
    *(uint64_t*)0x7fff001fef38 = v6237;

    // 0x18075452b: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t604;
    *(uint8_t*)0x7fff001fefde = t605;
    *(uint8_t*)0x7fff001fefdd = t606;
    *(uint8_t*)0x7fff001fefdc = t607;
    *(uint8_t*)0x7fff001fefdb = t608;
    *(uint8_t*)0x7fff001fefda = t609;
    *(uint8_t*)0x7fff001fefd9 = t610;
    *(uint64_t*)0x7fff001fefd8 = v6358;

    // 0x180754560: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t611;
    *(uint8_t*)0x7fff001fefe6 = t612;
    *(uint8_t*)0x7fff001fefe5 = t613;
    *(uint8_t*)0x7fff001fefe4 = t614;
    *(uint8_t*)0x7fff001fefe3 = t615;
    *(uint8_t*)0x7fff001fefe2 = t616;
    *(uint8_t*)0x7fff001fefe1 = t617;
    *(uint64_t*)0x7fff001fefe0 = v6411;

    // 0x1803e304e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x30;
    *(uint64_t*)0x7fff001fee38 = 0x1803e3053;

    // 0x1803e305b: call 0x18021da22
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x30;
    *(uint64_t*)0x7fff001feff8 = 0x1803e3060;

    // 0x18021da22: push r15
    *(uint8_t*)0x7fff001feff7 = t618;
    *(uint8_t*)0x7fff001feff6 = t619;
    *(uint8_t*)0x7fff001feff5 = t620;
    *(uint8_t*)0x7fff001feff4 = t621;
    *(uint8_t*)0x7fff001feff3 = t622;
    *(uint8_t*)0x7fff001feff2 = t623;
    *(uint8_t*)0x7fff001feff1 = t624;
    *(uint64_t*)0x7fff001feff0 = v6570;

    // 0x18021da24: push r14
    *(uint8_t*)0x7fff001fefef = t625;
    *(uint8_t*)0x7fff001fefee = t626;
    *(uint8_t*)0x7fff001fefed = t627;
    *(uint8_t*)0x7fff001fefec = t628;
    *(uint8_t*)0x7fff001fefeb = t629;
    *(uint8_t*)0x7fff001fefea = t630;
    *(uint8_t*)0x7fff001fefe9 = t631;
    *(uint64_t*)0x7fff001fefe8 = v6574;

    // 0x18021da26: push r13
    *(uint8_t*)0x7fff001fefe7 = t632;
    *(uint8_t*)0x7fff001fefe6 = t633;
    *(uint8_t*)0x7fff001fefe5 = t634;
    *(uint8_t*)0x7fff001fefe4 = t635;
    *(uint8_t*)0x7fff001fefe3 = t636;
    *(uint8_t*)0x7fff001fefe2 = t637;
    *(uint8_t*)0x7fff001fefe1 = t638;
    *(uint64_t*)0x7fff001fefe0 = v6594;

    // 0x18021da28: push r12
    *(uint8_t*)0x7fff001fefdf = t639;
    *(uint8_t*)0x7fff001fefde = t640;
    *(uint8_t*)0x7fff001fefdd = t641;
    *(uint8_t*)0x7fff001fefdc = t642;
    *(uint8_t*)0x7fff001fefdb = t643;
    *(uint8_t*)0x7fff001fefda = t644;
    *(uint8_t*)0x7fff001fefd9 = t645;
    *(uint64_t*)0x7fff001fefd8 = v6584;

    // 0x18021da2a: push rsi
    *(uint8_t*)0x7fff001fefd7 = t646;
    *(uint8_t*)0x7fff001fefd6 = t647;
    *(uint8_t*)0x7fff001fefd5 = t648;
    *(uint8_t*)0x7fff001fefd4 = t649;
    *(uint8_t*)0x7fff001fefd3 = t650;
    *(uint8_t*)0x7fff001fefd2 = t651;
    *(uint8_t*)0x7fff001fefd1 = t652;
    *(uint64_t*)0x7fff001fefd0 = v6590;

    // 0x18021da2b: push rdi
    *(uint8_t*)0x7fff001fefcf = t653;
    *(uint8_t*)0x7fff001fefce = t654;
    *(uint8_t*)0x7fff001fefcd = t655;
    *(uint8_t*)0x7fff001fefcc = t656;
    *(uint8_t*)0x7fff001fefcb = t657;
    *(uint8_t*)0x7fff001fefca = t658;
    *(uint8_t*)0x7fff001fefc9 = t659;
    *(uint64_t*)0x7fff001fefc8 = v6548;

    // 0x18021da2c: push rbp
    *(uint8_t*)0x7fff001fefc7 = t660;
    *(uint8_t*)0x7fff001fefc6 = t661;
    *(uint8_t*)0x7fff001fefc5 = t662;
    *(uint8_t*)0x7fff001fefc4 = t663;
    *(uint8_t*)0x7fff001fefc3 = t664;
    *(uint8_t*)0x7fff001fefc2 = t665;
    *(uint8_t*)0x7fff001fefc1 = t666;
    *(uint64_t*)0x7fff001fefc0 = v6604;

    // 0x18021da2d: push rbx
    *(uint8_t*)0x7fff001fefbf = t667;
    *(uint8_t*)0x7fff001fefbe = t668;
    *(uint8_t*)0x7fff001fefbd = t669;
    *(uint8_t*)0x7fff001fefbc = t670;
    *(uint8_t*)0x7fff001fefbb = t671;
    *(uint8_t*)0x7fff001fefba = t672;
    *(uint8_t*)0x7fff001fefb9 = t673;
    *(uint64_t*)0x7fff001fefb8 = v6582;

    // 0x18021da6e: cmp rsi, qword ptr [r8 + 0x10]
    *(bytes<0>*)<sym> = v6787;

    // 0x18021dae7: cqo
    *(bytes<0>*)<sym> = 0x0;

    // 0x18021db35: cmp rbp, r9
    *(bytes<0>*)<sym> = t674;

    // 0x18021db38: mov qword ptr [rsp + 0x70], r9
    *(uint8_t*)0x7fff001fefa7 = t675;
    *(uint8_t*)0x7fff001fefa6 = t676;
    *(uint8_t*)0x7fff001fefa5 = t677;
    *(uint8_t*)0x7fff001fefa4 = t678;
    *(uint8_t*)0x7fff001fefa3 = t679;
    *(uint8_t*)0x7fff001fefa2 = t680;
    *(uint8_t*)0x7fff001fefa1 = t681;
    *(uint64_t*)0x7fff001fefa0 = v6855;

    // 0x18021db41: cmp rax, rcx
    *(bytes<0>*)<sym> = t682;

    // 0x18021db85: call r9
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x1;
    *(uint8_t*)0x7fff001fef2b = 0x80;
    *(uint8_t*)0x7fff001fef2a = 0x21;
    *(uint8_t*)0x7fff001fef29 = 0xdb;
    *(uint64_t*)0x7fff001fef28 = 0x18021db88;

    // 0xb7ac83e099550ae3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0xb7ac83e099550ae5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0xb7ac83e099550ae7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0xb7ac83e099550ae9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0xb7ac83e099550aeb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0xb7ac83e099550aed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0xb7ac83e099550aef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0xb7ac83e099550af1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0xb7ac83e099550af3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0xb7ac83e099550af5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0xb7ac83e099550af7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0xb7ac83e099550af9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0xb7ac83e099550afb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0xb7ac83e099550afd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0xb7ac83e099550aff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0xb7ac83e099550b01: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0xb7ac83e099550b03: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0xb7ac83e099550b05: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0xb7ac83e099550b07: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0xb7ac83e099550b09: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0xb7ac83e099550b0b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0xb7ac83e099550b0d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0xb7ac83e099550b0f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0xb7ac83e099550b11: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0xb7ac83e099550b13: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0xb7ac83e099550b15: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0xb7ac83e099550b17: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0xb7ac83e099550b19: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0xb7ac83e099550b1b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0xb7ac83e099550b1d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0xb7ac83e099550b1f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0xb7ac83e099550b21: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0xb7ac83e099550b23: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0xb7ac83e099550b25: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0xb7ac83e099550b27: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0xb7ac83e099550b29: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0xb7ac83e099550b2b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0xb7ac83e099550b2d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0xb7ac83e099550b2f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0xb7ac83e099550b31: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0xb7ac83e099550b33: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0xb7ac83e099550b35: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0xb7ac83e099550b37: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;
```
