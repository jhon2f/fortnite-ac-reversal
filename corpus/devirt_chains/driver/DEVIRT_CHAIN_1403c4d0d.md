# Devirtualized pseudocode — chain driver_1403c4d0d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c4d0d` |
| seed | `0xc73843a05a05fac5` |
| insns_emulated | `3317` |
| expected_insns | `902` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8ccf5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 850 |
| raw mem_writes | 5857 |
| stmts after lifting | 2085 |
| constant-only writes before fold | 933 |
| constant-only writes after fold  | 933 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 433 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8ccf7
```

## CSE common sub-expressions

```
    t1 = (v3558 ^ v3556)
    t2 = (v3560 * v3556)
    t3 = (v3571 >> 0x3c)
    t4 = (v3580 >> 0x20)
    t5 = (v3582 >> (zext<64>(extract<7:0>(v3573)) & 0x3f))
    t6 = (v3598 ^ v3596)
    t7 = (v3600 * v3596)
    t8 = (v3611 >> 0x3c)
    t9 = (v3620 >> 0x20)
   t10 = (v3622 >> (zext<64>(extract<7:0>(v3613)) & 0x3f))
   t11 = (v3589 ^ v3567)
   t12 = (v3636 * v3556)
   t13 = (v3629 ^ v3607)
   t14 = (v3647 * v3596)
   t15 = (v3660 ^ v3658)
   t16 = (v3662 * v3658)
   t17 = (v3673 >> 0x3c)
   t18 = (v3682 >> 0x20)
   t19 = (v3684 >> (zext<64>(extract<7:0>(v3675)) & 0x3f))
   t20 = (v3691 ^ v3669)
   t21 = (v3698 * v3658)
   t22 = (v3705 ^ v3654)
   t23 = (v3718 ^ v3716)
   t24 = (v3720 * v3716)
   t25 = (v3731 >> 0x3c)
   t26 = (v3740 >> 0x20)
   t27 = (v3742 >> (zext<64>(extract<7:0>(v3733)) & 0x3f))
   t28 = (v3756 ^ v3709)
   t29 = (v3749 ^ v3727)
   t30 = (v3765 * v3716)
   t31 = (v3772 ^ v3654)
   t32 = (v3783 ^ v3776)
   t33 = (v3643 ^ v3654)
   t34 = (v3810 + v3792)
   t35 = (v3785 | v3758)
   t36 = concat(0x0, ((v3832 == 1) ? 0x1 : 0x0))
   t37 = (v3531 ^ v3836)
   t38 = (v3838 * v3836)
   t39 = (v3849 >> 0x3c)
   t40 = (v3858 >> 0x20)
   t41 = (v3860 >> (zext<64>(extract<7:0>(v3851)) & 0x3f))
   t42 = (v3867 ^ v3845)
   t43 = (v3874 * v3836)
   t44 = (v3881 ^ v3654)
   t45 = concat(0x0, ((v3900 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3906)
   t47 = (v3931 ^ v3929)
   t48 = (v3933 * v3929)
   t49 = (v3944 >> 0x3c)
   t50 = (v3953 >> 0x20)
   t51 = (v3955 >> (zext<64>(extract<7:0>(v3946)) & 0x3f))
   t52 = (v3971 ^ v3969)
   t53 = (v3973 * v3969)
   t54 = (v3984 >> 0x3c)
   t55 = (v3993 >> 0x20)
   t56 = (v3995 >> (zext<64>(extract<7:0>(v3986)) & 0x3f))
   t57 = (v3962 ^ v3940)
   t58 = (v4009 * v3929)
   t59 = (v4002 ^ v3980)
   t60 = (v4020 * v3969)
   t61 = (v4016 ^ v4027)
   t62 = (v4038 ^ v4031)
   t63 = (v4062 ^ v4060)
   t64 = (v4064 * v4060)
   t65 = (v4075 >> 0x3c)
   t66 = (v4084 >> 0x20)
   t67 = (v4086 >> (zext<64>(extract<7:0>(v4077)) & 0x3f))
   t68 = (v4093 ^ v4071)
   t69 = (v4100 * v4060)
   t70 = (v4107 ^ v4027)
   t71 = (v4118 ^ v4111)
   t72 = (v3812 * v3914)
   t73 = (v4179 - v4138)
   t74 = (v4193 | v4120)
   t75 = concat(extract<63:8>(v4195), ((v4200 == 1) ? 0x1 : 0x0))
   t76 = (v4206 ^ v4204)
   t77 = (v4208 * v4204)
   t78 = (v4219 >> 0x3c)
   t79 = (v4228 >> 0x20)
   t80 = (v4230 >> (zext<64>(extract<7:0>(v4221)) & 0x3f))
   t81 = (v4237 ^ v4215)
   t82 = (v4244 * v4204)
   t83 = concat(0x0, (0x1 & ((v4200 == 1) ? 0x1 : 0x0)))
   t84 = (v4251 ^ v4027)
   t85 = (v4269 ^ v4262)
   t86 = concat(0x0, ((v4276 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v4294)
   t88 = zext<?>(v4297)
   t89 = (v3927 ^ v4318)
   t90 = (v4320 * v4318)
   t91 = (v4331 >> 0x3c)
   t92 = (v4340 >> 0x20)
   t93 = (v4342 >> (zext<64>(extract<7:0>(v4333)) & 0x3f))
   t94 = (v4349 ^ v4327)
   t95 = (v4356 * v4318)
   t96 = (v4363 ^ v4027)
   t97 = (v4189 + v4138)
   t98 = (v4393 - v4385)
   t99 = (v4403 + v4395)
  t100 = (v4405 * v4305)
  t101 = (v4413 + v4385)
  t102 = (v4429 ^ v4427)
  t103 = (v4433 * v4427)
  t104 = (v4444 >> 0x3c)
  t105 = (v4453 >> 0x20)
  t106 = (v4455 >> (zext<64>(extract<7:0>(v4446)) & 0x3f))
  t107 = (v4462 ^ v4440)
  t108 = (v4478 ^ v4476)
  t109 = (v4482 * v4476)
  t110 = (v4493 >> 0x3c)
  t111 = (v4502 >> 0x20)
  t112 = (v4504 >> (zext<64>(extract<7:0>(v4495)) & 0x3f))
  t113 = (v4469 * v4427)
  t114 = (v4511 ^ v4489)
  t115 = (v4522 * v4476)
  t116 = (v4518 ^ v4529)
  t117 = (v4542 ^ v4540)
  t118 = (v4544 * v4540)
  t119 = (v4555 >> 0x3c)
  t120 = (v4564 >> 0x20)
  t121 = (v4566 >> (zext<64>(extract<7:0>(v4557)) & 0x3f))
  t122 = (v4580 ^ v4533)
  t123 = (v4573 ^ v4551)
  t124 = (v4589 * v4540)
  t125 = (v4596 ^ v4529)
  t126 = (v4607 ^ v4600)
  t127 = (v4609 | v4582)
  t128 = (v4625 ^ v4623)
  t129 = (v4638 * v4623)
  t130 = (v4649 >> 0x3c)
  t131 = (v4658 >> 0x20)
  t132 = (v4660 >> (zext<64>(extract<7:0>(v4651)) & 0x3f))
  t133 = (v4667 ^ v4645)
  t134 = (v4674 * v4623)
  t135 = (v4681 ^ v4529)
  t136 = (v4692 ^ v4685)
  t137 = (v4712 - v4417)
  t138 = (v4694 | v4616)
  t139 = concat(0x0, ((v4751 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v4755)
  t141 = (v4776 ^ v4774)
  t142 = (v4778 * v4774)
  t143 = (v4789 >> 0x3c)
  t144 = (v4798 >> 0x20)
  t145 = (v4800 >> (zext<64>(extract<7:0>(v4791)) & 0x3f))
  t146 = (v4807 ^ v4785)
  t147 = (v4814 * v4774)
  t148 = (v4821 ^ v4529)
  t149 = (v4843 - v4417)
  t150 = (v4845 - v4735)
  t151 = (v4861 + v4853)
  t152 = (v4875 ^ v4873)
  t153 = (v4877 * v4873)
  t154 = (v4888 >> 0x3c)
  t155 = (v4897 >> 0x20)
  t156 = (v4899 >> (zext<64>(extract<7:0>(v4890)) & 0x3f))
  t157 = (v4915 ^ v4913)
  t158 = (v4917 * v4913)
  t159 = (v4928 >> 0x3c)
  t160 = (v4937 >> 0x20)
  t161 = (v4939 >> (zext<64>(extract<7:0>(v4930)) & 0x3f))
  t162 = (v4906 ^ v4884)
  t163 = (v4953 * v4873)
  t164 = (v4946 ^ v4924)
  t165 = (v4964 * v4913)
  t166 = (v4960 ^ v4971)
  t167 = (v4982 ^ v4975)
  t168 = (v4993 ^ v4991)
  t169 = (v4995 * v4991)
  t170 = (v5006 >> 0x3c)
  t171 = (v5015 >> 0x20)
  t172 = (v5017 >> (zext<64>(extract<7:0>(v5008)) & 0x3f))
  t173 = (v5024 ^ v5002)
  t174 = (v5031 * v4991)
  t175 = (v5038 ^ v4971)
  t176 = (v5049 ^ v5042)
  t177 = (v5060 ^ v5058)
  t178 = (v5073 * v5058)
  t179 = (v5084 >> 0x3c)
  t180 = (v5093 >> 0x20)
  t181 = (v5095 >> (zext<64>(extract<7:0>(v5086)) & 0x3f))
  t182 = (v5051 | v4984)
  t183 = (v5102 ^ v5080)
  t184 = (v5116 * v5058)
  t185 = (v5123 ^ v4971)
  t186 = (v5134 ^ v5127)
  t187 = (v4863 * v4756)
  t188 = (v4735 + v5143)
  t189 = (v5158 + v4417)
  t190 = (v5168 - v5160)
  t191 = (v5136 | v5109)
  t192 = concat(0x0, ((v5200 == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v5206)
  t194 = (v5229 ^ v5227)
  t195 = (v5231 * v5227)
  t196 = (v5242 >> 0x3c)
  t197 = (v5251 >> 0x20)
  t198 = (v5253 >> (zext<64>(extract<7:0>(v5244)) & 0x3f))
  t199 = (v5260 ^ v5238)
  t200 = (v5267 * v5227)
  t201 = (v5274 ^ v4971)
  t202 = (v5296 - v4417)
  t203 = (v5298 - v4735)
  t204 = (v5306 - v5143)
  t205 = (v5314 - v5191)
  t206 = (v5330 + v5322)
  t207 = (v5160 + v5340)
  t208 = (v5353 + v5191)
  t209 = (v5369 + v5361)
  t210 = (v5332 * v5214)
  t211 = (v5371 + v5379)
  t212 = (v5434 * v5421)
  t213 = zext<?>(v5440)
  t214 = zext<?>(v5443)
  t215 = zext<?>(v5451)
  t216 = zext<?>(v5460)
  t217 = zext<?>(v5465)
  t218 = (v5474 >> 0x16)
  t219 = zext<?>(v5492)
  t220 = zext<?>(v5511)
  t221 = zext<?>(v5519)
  t222 = (v5536 >> 0x17)
  t223 = zext<?>(v5545)
  t224 = concat(0x0, (((~(v5564) & ~(v5568)) == 1) ? 0x1 : 0x0))
  t225 = concat(0x0, (((~(v5581) & ~(v5585)) == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v5589)
  t227 = zext<?>(v5600)
  t228 = zext<?>(v5608)
  t229 = zext<?>(v5617)
  t230 = zext<?>(v5626)
  t231 = (v5618 << 0x17)
  t232 = (v5520 | v5634)
  t233 = (v5648 >> 0x2d)
  t234 = zext<?>(v5666)
  t235 = (v5683 >> 0x2e)
  t236 = concat(0x0, (((~(v5701) & ~(v5705)) == 1) ? 0x1 : 0x0))
  t237 = zext<?>(v5709)
  t238 = concat(0x0, ((v5730 == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v5734)
  t240 = zext<?>(v5742)
  t241 = concat(0x0, (((~(v5759) & ~(v5763)) == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v5864)
  t243 = zext<?>(v5873)
  t244 = concat(0x0, ((v5894 == 1) ? 0x1 : 0x0))
  t245 = zext<?>(v5898)
  t246 = zext<?>(v5906)
  t247 = zext<?>(v5914)
  t248 = zext<?>(v5923)
  t249 = zext<?>(v5932)
  t250 = zext<?>(v5941)
  t251 = (v5950 & v5641)
  t252 = (v5942 << 0x2e)
  t253 = (v5952 | v5959)
  t254 = concat(extract<63:8>(v5743), 0x28)
  t255 = (v5997 | v5999)
  t256 = (v6019 | v6001)
  t257 = (v6033 - v5966)
  t258 = (v6035 * v6026)
  t259 = (v5769 - v5966)
  t260 = (v5966 + v6043)
  t261 = (v6047 - v6043)
  t262 = (v6073 | v6075)
  t263 = (v6063 * v6077)
  t264 = (v6095 + v6055)
  t265 = (v6107 | v4040)
  t266 = (v6136 | v6071)
  t267 = (v6138 | v6118)
  t268 = (v6109 | v4120)
  t269 = concat(extract<63:8>(v6172), ((v6170 == 0) ? 0x1 : 0x0))
  t270 = concat(0x0, (0x28 & ((v6170 == 0) ? 0x1 : 0x0)))
  t271 = zext<?>(v6221)
  t272 = (v6222 | v6152)
  t273 = (v6202 * v6224)
  t274 = (v6231 + v5417)
  t275 = (v6254 * v5421)
  t276 = (v6256 * v6224)
  t277 = (v6260 + v5436)
  t278 = (v6291 * v6293)
  t279 = (v6293 + v6299)
  t280 = (v6301 + v6287)
  t281 = (v6321 * v6303)
  t282 = (v6295 - v6323)
  t283 = (v6311 + v6327)
  t284 = (v6431 * v6319)
  t285 = (v6454 - v6439)
  t286 = (v6464 + v6456)
  t287 = (v6478 + v4825)
  t288 = (v6511 - v6496)
  t289 = (v6527 + v6519)
  t290 = (v6529 * v6537)
  t291 = (v6537 | v6543)
  t292 = (v6466 * v6543)
  t293 = (v6567 * v6319)
  t294 = (v6573 + v6569)
  t295 = (v6569 - v6585)
  t296 = (v6608 + v6600)
  t297 = (v6610 * v6543)
  t298 = (v6543 | v6583)
  t299 = (v6335 * v6622)
  t300 = (v6303 - v6323)
  t301 = (v6633 - v6629)
  t302 = (v6641 * v6145)
  t303 = (v6323 + v6655)
  t304 = (v6659 + v6629)
  t305 = (v6675 + v6667)
  t306 = (v6677 + v6649)
  t307 = (v6622 | v6001)
  t308 = (v6731 | v6319)
  t309 = (v6735 * v6716)
  t310 = (v6706 - v6742)
  t311 = (v6746 + v3475)
  t312 = (v6764 + v6742)
  t313 = (v6754 * v6776)
  t314 = (v6768 + v6778)
  t315 = (v6776 | v6733)
  t316 = (v6834 | v6724)
  t317 = (v6843 * v6826)
  t318 = (v6856 + v6850)
  t319 = (v6885 - v6887)
  t320 = (v6921 + v6913)
  t321 = (v6913 + v5769)
  t322 = (v6939 * v6841)
  t323 = (v6841 * v6923)
  t324 = (v6931 - v6945)
  t325 = (v6963 | v6961)
  t326 = (v6965 | v6545)
  t327 = (v6923 - v6945)
  t328 = (v6979 - v6957)
  t329 = (v6987 * v6972)
  t330 = (v7011 + v6945)
  t331 = (v7015 + v6957)
  t332 = (v7023 + v6999)
  t333 = (v6563 + v6439)
  t334 = (v7067 + v7059)
  t335 = (v7052 - v7069)
  t336 = (v7079 + v7071)
  t337 = (v7089 - v7059)
  t338 = (v7081 * v7099)
  t339 = (v7091 - v7101)
  t340 = (v7115 + v7113)
  t341 = (v7101 + v7069)
  t342 = (v7133 + v7125)
  t343 = (v7117 * v6961)
  t344 = (v7135 + v7143)
  t345 = (v6539 + v7166)
  t346 = (v7195 + v3792)
  t347 = (v6600 - v6618)
  t348 = (v7230 + v7222)
  t349 = (v7232 * v7099)
  t350 = (v7222 - v7240)
  t351 = (v7252 + v7244)
  t352 = (v7244 - v7262)
  t353 = (v7274 + v7266)
  t354 = (v7276 * v6961)
  t355 = (v6941 + v3439)
  t356 = (v7288 + v6585)
  t357 = (v7296 + v6618)
  t358 = (v7304 + v7240)
  t359 = (v7312 + v7262)
  t360 = (v7320 + v7284)
  t361 = (v7336 + v7328)
  t362 = (v7338 + v5383)
  t363 = extract<63:56>(v2048)
  t364 = extract<55:48>(v2048)
  t365 = extract<47:40>(v2048)
  t366 = extract<39:32>(v2048)
  t367 = extract<31:24>(v2048)
  t368 = extract<23:16>(v2048)
  t369 = extract<15:8>(v2048)
  t370 = extract<63:56>(v2050)
  t371 = extract<55:48>(v2050)
  t372 = extract<47:40>(v2050)
  t373 = extract<39:32>(v2050)
  t374 = extract<31:24>(v2050)
  t375 = extract<23:16>(v2050)
  t376 = extract<15:8>(v2050)
  t377 = extract<63:56>(v2054)
  t378 = extract<55:48>(v2054)
  t379 = extract<47:40>(v2054)
  t380 = extract<39:32>(v2054)
  t381 = extract<31:24>(v2054)
  t382 = extract<23:16>(v2054)
  t383 = extract<15:8>(v2054)
  t384 = extract<63:56>(v2058)
  t385 = extract<55:48>(v2058)
  t386 = extract<47:40>(v2058)
  t387 = extract<39:32>(v2058)
  t388 = extract<31:24>(v2058)
  t389 = extract<23:16>(v2058)
  t390 = extract<15:8>(v2058)
  t391 = extract<63:56>(v2056)
  t392 = extract<55:48>(v2056)
  t393 = extract<47:40>(v2056)
  t394 = extract<39:32>(v2056)
  t395 = extract<31:24>(v2056)
  t396 = extract<23:16>(v2056)
  t397 = extract<15:8>(v2056)
  t398 = extract<63:56>(v2051)
  t399 = extract<55:48>(v2051)
  t400 = extract<47:40>(v2051)
  t401 = extract<39:32>(v2051)
  t402 = extract<31:24>(v2051)
  t403 = extract<23:16>(v2051)
  t404 = extract<15:8>(v2051)
  t405 = extract<63:56>(v2053)
  t406 = extract<55:48>(v2053)
  t407 = extract<47:40>(v2053)
  t408 = extract<39:32>(v2053)
  t409 = extract<31:24>(v2053)
  t410 = extract<23:16>(v2053)
  t411 = extract<15:8>(v2053)
  t412 = extract<63:56>(v2055)
  t413 = extract<55:48>(v2055)
  t414 = extract<47:40>(v2055)
  t415 = extract<39:32>(v2055)
  t416 = extract<31:24>(v2055)
  t417 = extract<23:16>(v2055)
  t418 = extract<15:8>(v2055)
  t419 = extract<63:56>(v2057)
  t420 = extract<55:48>(v2057)
  t421 = extract<47:40>(v2057)
  t422 = extract<39:32>(v2057)
  t423 = extract<31:24>(v2057)
  t424 = extract<23:16>(v2057)
  t425 = extract<15:8>(v2057)
  t426 = extract<63:56>(v2403)
  t427 = extract<55:48>(v2403)
  t428 = extract<47:40>(v2403)
  t429 = extract<39:32>(v2403)
  t430 = extract<31:24>(v2403)
  t431 = extract<23:16>(v2403)
  t432 = extract<15:8>(v2403)
  t433 = extract<63:56>(v2059)
  t434 = extract<55:48>(v2059)
  t435 = extract<47:40>(v2059)
  t436 = extract<39:32>(v2059)
  t437 = extract<31:24>(v2059)
  t438 = extract<23:16>(v2059)
  t439 = extract<15:8>(v2059)
  t440 = extract<63:56>(v2049)
  t441 = extract<55:48>(v2049)
  t442 = extract<47:40>(v2049)
  t443 = extract<39:32>(v2049)
  t444 = extract<31:24>(v2049)
  t445 = extract<23:16>(v2049)
  t446 = extract<15:8>(v2049)
  t447 = extract<63:56>(v3792)
  t448 = extract<55:48>(v3792)
  t449 = extract<47:40>(v3792)
  t450 = extract<39:32>(v3792)
  t451 = extract<31:24>(v3792)
  t452 = extract<23:16>(v3792)
  t453 = extract<15:8>(v3792)
  t454 = (v3885 - v3892)
  t455 = (extract<31:0>(v3904) & extract<31:0>(v3834))
  t456 = extract<63:56>(v3907)
  t457 = extract<55:48>(v3907)
  t458 = extract<47:40>(v3907)
  t459 = extract<39:32>(v3907)
  t460 = extract<31:24>(v3906)
  t461 = extract<23:16>(v3906)
  t462 = extract<15:8>(v3906)
  t463 = extract<63:56>(v4040)
  t464 = extract<55:48>(v4040)
  t465 = extract<47:40>(v4040)
  t466 = extract<39:32>(v4040)
  t467 = extract<31:24>(v4040)
  t468 = extract<23:16>(v4040)
  t469 = extract<15:8>(v4040)
  t470 = extract<63:56>(v4120)
  t471 = extract<55:48>(v4120)
  t472 = extract<47:40>(v4120)
  t473 = extract<39:32>(v4120)
  t474 = extract<31:24>(v4120)
  t475 = extract<23:16>(v4120)
  t476 = extract<15:8>(v4120)
  t477 = extract<63:56>(v4271)
  t478 = extract<55:48>(v4271)
  t479 = extract<47:40>(v4271)
  t480 = extract<39:32>(v4271)
  t481 = extract<31:24>(v4271)
  t482 = extract<23:16>(v4271)
  t483 = extract<15:8>(v4271)
  t484 = (0x1 & ((v4200 == 1) ? 0x1 : 0x0))
  t485 = zext<?>(v4293)
  t486 = (extract<31:0>(v4291) & v4294)
  t487 = extract<63:56>(v4298)
  t488 = extract<55:48>(v4298)
  t489 = extract<47:40>(v4298)
  t490 = extract<39:32>(v4298)
  t491 = extract<31:24>(v4297)
  t492 = extract<23:16>(v4297)
  t493 = extract<15:8>(v4297)
  t494 = extract<63:56>(v4367)
  t495 = extract<55:48>(v4367)
  t496 = extract<47:40>(v4367)
  t497 = extract<39:32>(v4367)
  t498 = extract<31:24>(v4367)
  t499 = extract<23:16>(v4367)
  t500 = extract<15:8>(v4367)
  t501 = extract<63:56>(v4480)
  t502 = extract<55:48>(v4480)
  t503 = extract<47:40>(v4480)
  t504 = extract<39:32>(v4480)
  t505 = extract<31:24>(v4480)
  t506 = extract<23:16>(v4480)
  t507 = extract<15:8>(v4480)
  t508 = (0x1 & extract<31:0>(v4753))
  t509 = extract<63:56>(v4756)
  t510 = extract<55:48>(v4756)
  t511 = extract<47:40>(v4756)
  t512 = extract<39:32>(v4756)
  t513 = extract<31:24>(v4755)
  t514 = extract<23:16>(v4755)
  t515 = extract<15:8>(v4755)
  t516 = extract<63:56>(v4825)
  t517 = extract<55:48>(v4825)
  t518 = extract<47:40>(v4825)
  t519 = extract<39:32>(v4825)
  t520 = extract<31:24>(v4825)
  t521 = extract<23:16>(v4825)
  t522 = extract<15:8>(v4825)
  t523 = extract<63:56>(v4871)
  t524 = extract<55:48>(v4871)
  t525 = extract<47:40>(v4871)
  t526 = extract<39:32>(v4871)
  t527 = extract<31:24>(v4871)
  t528 = extract<23:16>(v4871)
  t529 = extract<15:8>(v4871)
  t530 = (extract<31:0>(v5204) & 0x1)
  t531 = extract<63:56>(v5207)
  t532 = extract<55:48>(v5207)
  t533 = extract<47:40>(v5207)
  t534 = extract<39:32>(v5207)
  t535 = extract<31:24>(v5206)
  t536 = extract<23:16>(v5206)
  t537 = extract<15:8>(v5206)
  t538 = extract<63:56>(v5278)
  t539 = extract<55:48>(v5278)
  t540 = extract<47:40>(v5278)
  t541 = extract<39:32>(v5278)
  t542 = extract<31:24>(v5278)
  t543 = extract<23:16>(v5278)
  t544 = extract<15:8>(v5278)
  t545 = extract<63:56>(v5383)
  t546 = extract<55:48>(v5383)
  t547 = extract<47:40>(v5383)
  t548 = extract<39:32>(v5383)
  t549 = extract<31:24>(v5383)
  t550 = extract<23:16>(v5383)
  t551 = extract<15:8>(v5383)
  t552 = extract<63:56>(v5421)
  t553 = extract<55:48>(v5421)
  t554 = extract<47:40>(v5421)
  t555 = extract<39:32>(v5421)
  t556 = extract<31:24>(v5421)
  t557 = extract<23:16>(v5421)
  t558 = extract<15:8>(v5421)
  t559 = extract<31:0>(v5436)
  t560 = (v5440 & 0x10521c00)
  t561 = (v5443 + v5443)
  t562 = extract<31:0>((v5417 + v5436))
  t563 = (v5460 - v5451)
  t564 = (extract<31:0>(v5476) & 0x66465441)
  t565 = (v5460 & 0x7fffff)
  t566 = (v5465 & 0x7fffff)
  t567 = extract<31:0>((v5538 + v5529))
  t568 = (0x521c00 - v5511)
  t569 = (v5519 - v5511)
  t570 = (v5545 + extract<31:0>(v5570))
  t571 = (v5589 & 0x7fffff)
  t572 = (v5589 - v5492)
  t573 = (v5608 - extract<31:0>(v5587))
  t574 = (0x7fffff & v5617)
  t575 = (extract<31:0>(v5650) & 0x212cc)
  t576 = (0x232a20 - v5600)
  t577 = (extract<31:0>(v5538) + extract<31:0>(v5570))
  t578 = (v5709 & 0x7fffff)
  t579 = (extract<31:0>(v5732) & extract<31:0>(v5570))
  t580 = (v5734 | extract<31:0>(v5707))
  t581 = (v5626 - v5600)
  t582 = extract<63:56>(v5769)
  t583 = extract<55:48>(v5769)
  t584 = extract<47:40>(v5769)
  t585 = extract<39:32>(v5769)
  t586 = extract<31:24>(v5769)
  t587 = extract<23:16>(v5769)
  t588 = extract<15:8>(v5769)
  t589 = extract<63:56>(v5795)
  t590 = extract<55:48>(v5795)
  t591 = extract<47:40>(v5795)
  t592 = extract<39:32>(v5795)
  t593 = extract<31:24>(v5795)
  t594 = extract<23:16>(v5795)
  t595 = extract<15:8>(v5795)
  t596 = (v5492 + extract<31:0>(v5587))
  t597 = -(v5864)
  t598 = (v5873 & 0x7fffff)
  t599 = (extract<31:0>(v5896) & extract<31:0>(v5587))
  t600 = (v5898 | extract<31:0>(v5765))
  t601 = (v5906 + v5666)
  t602 = (extract<31:0>(v5685) + 0x10966)
  t603 = (v5923 + v5742)
  t604 = (v5932 - v5914)
  t605 = extract<63:56>(v6001)
  t606 = extract<55:48>(v6001)
  t607 = extract<47:40>(v6001)
  t608 = extract<39:32>(v6001)
  t609 = extract<31:24>(v6001)
  t610 = extract<23:16>(v6001)
  t611 = extract<15:8>(v6001)
  t612 = extract<63:56>(v6077)
  t613 = extract<55:48>(v6077)
  t614 = extract<47:40>(v6077)
  t615 = extract<39:32>(v6077)
  t616 = extract<31:24>(v6077)
  t617 = extract<23:16>(v6077)
  t618 = extract<15:8>(v6077)
  t619 = extract<63:56>(v6145)
  t620 = extract<55:48>(v6145)
  t621 = extract<47:40>(v6145)
  t622 = extract<39:32>(v6145)
  t623 = extract<31:24>(v6145)
  t624 = extract<23:16>(v6145)
  t625 = extract<15:8>(v6145)
  t626 = extract<63:56>(v6172)
  t627 = extract<55:48>(v6172)
  t628 = extract<47:40>(v6172)
  t629 = extract<39:32>(v6172)
  t630 = extract<31:24>(v6172)
  t631 = extract<23:16>(v6172)
  t632 = extract<15:8>(v6172)
  t633 = extract<63:56>(v6099)
  t634 = extract<55:48>(v6099)
  t635 = extract<47:40>(v6099)
  t636 = extract<39:32>(v6099)
  t637 = extract<31:24>(v6099)
  t638 = extract<23:16>(v6099)
  t639 = extract<15:8>(v6099)
  t640 = (0x28 & ((v6170 == 0) ? 0x1 : 0x0))
  t641 = zext<?>(v6220)
  t642 = extract<63:56>(v6235)
  t643 = extract<55:48>(v6235)
  t644 = extract<47:40>(v6235)
  t645 = extract<39:32>(v6235)
  t646 = extract<31:24>(v6235)
  t647 = extract<23:16>(v6235)
  t648 = extract<15:8>(v6235)
  t649 = extract<63:56>(v6264)
  t650 = extract<55:48>(v6264)
  t651 = extract<47:40>(v6264)
  t652 = extract<39:32>(v6264)
  t653 = extract<31:24>(v6264)
  t654 = extract<23:16>(v6264)
  t655 = extract<15:8>(v6264)
  t656 = extract<63:56>(v6439)
  t657 = extract<55:48>(v6439)
  t658 = extract<47:40>(v6439)
  t659 = extract<39:32>(v6439)
  t660 = extract<31:24>(v6439)
  t661 = extract<23:16>(v6439)
  t662 = extract<15:8>(v6439)
  t663 = extract<63:56>(v6545)
  t664 = extract<55:48>(v6545)
  t665 = extract<47:40>(v6545)
  t666 = extract<39:32>(v6545)
  t667 = extract<31:24>(v6545)
  t668 = extract<23:16>(v6545)
  t669 = extract<15:8>(v6545)
  t670 = extract<63:56>(v6585)
  t671 = extract<55:48>(v6585)
  t672 = extract<47:40>(v6585)
  t673 = extract<39:32>(v6585)
  t674 = extract<31:24>(v6585)
  t675 = extract<23:16>(v6585)
  t676 = extract<15:8>(v6585)
  t677 = extract<63:56>(v6685)
  t678 = extract<55:48>(v6685)
  t679 = extract<47:40>(v6685)
  t680 = extract<39:32>(v6685)
  t681 = extract<31:24>(v6685)
  t682 = extract<23:16>(v6685)
  t683 = extract<15:8>(v6685)
  t684 = extract<63:56>(v6782)
  t685 = extract<55:48>(v6782)
  t686 = extract<47:40>(v6782)
  t687 = extract<39:32>(v6782)
  t688 = extract<31:24>(v6782)
  t689 = extract<23:16>(v6782)
  t690 = extract<15:8>(v6782)
  t691 = extract<63:56>(v6864)
  t692 = extract<55:48>(v6864)
  t693 = extract<47:40>(v6864)
  t694 = extract<39:32>(v6864)
  t695 = extract<31:24>(v6864)
  t696 = extract<23:16>(v6864)
  t697 = extract<15:8>(v6864)
  t698 = extract<63:56>(v7031)
  t699 = extract<55:48>(v7031)
  t700 = extract<47:40>(v7031)
  t701 = extract<39:32>(v7031)
  t702 = extract<31:24>(v7031)
  t703 = extract<23:16>(v7031)
  t704 = extract<15:8>(v7031)
  t705 = extract<63:56>(v7147)
  t706 = extract<55:48>(v7147)
  t707 = extract<47:40>(v7147)
  t708 = extract<39:32>(v7147)
  t709 = extract<31:24>(v7147)
  t710 = extract<23:16>(v7147)
  t711 = extract<15:8>(v7147)
  t712 = extract<63:56>(v7174)
  t713 = extract<55:48>(v7174)
  t714 = extract<47:40>(v7174)
  t715 = extract<39:32>(v7174)
  t716 = extract<31:24>(v7174)
  t717 = extract<23:16>(v7174)
  t718 = extract<15:8>(v7174)
  t719 = extract<63:56>(v7203)
  t720 = extract<55:48>(v7203)
  t721 = extract<47:40>(v7203)
  t722 = extract<39:32>(v7203)
  t723 = extract<31:24>(v7203)
  t724 = extract<23:16>(v7203)
  t725 = extract<15:8>(v7203)
  t726 = extract<7:0>(v7414)
  t727 = (0x2 * extract<7:0>(v7414))
  t728 = (0x3 * extract<7:0>(v7414))
  t729 = (0x4 * extract<7:0>(v7414))
  t730 = (0x5 * extract<7:0>(v7414))
  t731 = (0x6 * extract<7:0>(v7414))
  t732 = (0x7 * extract<7:0>(v7414))
  t733 = (0x8 * extract<7:0>(v7414))
  t734 = (0x9 * extract<7:0>(v7414))
  t735 = (0xa * extract<7:0>(v7414))
  t736 = (0xb * extract<7:0>(v7414))
  t737 = (0xc * extract<7:0>(v7414))
  t738 = (0xd * extract<7:0>(v7414))
  t739 = (0xe * extract<7:0>(v7414))
  t740 = (0xf * extract<7:0>(v7414))
  t741 = (0x10 * extract<7:0>(v7414))
  t742 = (0x11 * extract<7:0>(v7414))
  t743 = (0x12 * extract<7:0>(v7414))
  t744 = (0x13 * extract<7:0>(v7414))
  t745 = (0x14 * extract<7:0>(v7414))
  t746 = (0x15 * extract<7:0>(v7414))
  t747 = (0x16 * extract<7:0>(v7414))
  t748 = (0x17 * extract<7:0>(v7414))
  t749 = (0x18 * extract<7:0>(v7414))
  t750 = (0x19 * extract<7:0>(v7414))
  t751 = (0x1a * extract<7:0>(v7414))
  t752 = (0x1b * extract<7:0>(v7414))
  t753 = (0x1c * extract<7:0>(v7414))
  t754 = (0x1d * extract<7:0>(v7414))
  t755 = (0x1e * extract<7:0>(v7414))
  t756 = (0x1f * extract<7:0>(v7414))
  t757 = (0x20 * extract<7:0>(v7414))
  t758 = (0x21 * extract<7:0>(v7414))
  t759 = (0x22 * extract<7:0>(v7414))
  t760 = (0x23 * extract<7:0>(v7414))
  t761 = (0x24 * extract<7:0>(v7414))
  t762 = (0x25 * extract<7:0>(v7414))
  t763 = (0x26 * extract<7:0>(v7414))
  t764 = (0x27 * extract<7:0>(v7414))
  t765 = (0x28 * extract<7:0>(v7414))
  t766 = (0x29 * extract<7:0>(v7414))
  t767 = (0x2a * extract<7:0>(v7414))
  t768 = (0x2b * extract<7:0>(v7414))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141319711: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140778796: mov rbp, rsp
    rbp = v2809;

    // 0x1407787a0: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1407787a8: mov r10, qword ptr [r12 + 0x1b0]
    r10 = v2770;

    // 0x14077881c: imul rsi, rax
    rsi = v2945;

    // 0x140778832: mov r9, rdx
    r9 = v2974;

    // 0x140778839: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140778868: imul rdx, r9
    rdx = v3029;

    // 0x14077887e: mov rdi, r8
    rdi = v2989;

    // 0x140778881: mov r13, r8
    r13 = v2989;

    // 0x14077888e: mov r15, r8
    r15 = v2989;

    // 0x1407788a6: mov r14, r8
    r14 = v3120;

    // 0x1407788ad: add r14, r11
    r14 = v3089;

    // 0x1407788bb: mov rcx, r12
    rcx = v3152;

    // 0x1407788c2: add rcx, r14
    rcx = v3133;

    // 0x1407788df: mov rax, rcx
    rax = v3165;

    // 0x1407788e5: add rax, rax
    rax = v3193;

    // 0x1407788e8: add rcx, rsi
    rcx = v3189;

    // 0x1407788eb: mov rbx, rcx
    rbx = v3208;

    // 0x1407788ee: sub rcx, rax
    rcx = v3208;

    // 0x140778943: mov rdi, rdx
    rdi = v3182;

    // 0x140778984: mov r12, qword ptr [rbp - 0x28]
    r12 = v2673;

    // 0x140778988: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1407789b0: mov rax, rdi
    rax = v3475;

    // 0x1407789d0: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1407789d8: imul rcx, qword ptr [rbp - 8]
    rcx = v3513;

    // 0x1407789ee: mov rdx, rsi
    rdx = v3531;

    // 0x1407789f1: xor rdx, rax
    rdx = t1;

    // 0x1407789f4: imul rdx, rax
    rdx = t2;

    // 0x1407789f8: mov rcx, rdx
    rcx = v3567;

    // 0x1407789fb: shr rcx, 0x3c
    rcx = t3;

    // 0x1407789ff: mov rdi, rdx
    rdi = v3567;

    // 0x140778a02: shr rdi, 0x20
    rdi = t4;

    // 0x140778a06: shr rdi, cl
    rdi = t5;

    // 0x140778a13: mov r10, rsi
    r10 = v3531;

    // 0x140778a16: xor r10, r9
    r10 = t6;

    // 0x140778a19: imul r10, r9
    r10 = t7;

    // 0x140778a1d: mov rcx, r10
    rcx = v3607;

    // 0x140778a20: shr rcx, 0x3c
    rcx = t8;

    // 0x140778a24: mov r8, r10
    r8 = v3607;

    // 0x140778a27: shr r8, 0x20
    r8 = t9;

    // 0x140778a2b: shr r8, cl
    r8 = t10;

    // 0x140778a2e: xor rdi, rdx
    rdi = t11;

    // 0x140778a31: imul rdi, rax
    rdi = t12;

    // 0x140778a35: xor r8, r10
    r8 = t13;

    // 0x140778a38: imul r8, r9
    r8 = t14;

    // 0x140778a46: mov r9, rsi
    r9 = v3531;

    // 0x140778a49: xor r9, rdx
    r9 = t15;

    // 0x140778a4c: imul r9, rdx
    r9 = t16;

    // 0x140778a50: mov rcx, r9
    rcx = v3669;

    // 0x140778a53: shr rcx, 0x3c
    rcx = t17;

    // 0x140778a57: mov rax, r9
    rax = v3669;

    // 0x140778a5a: shr rax, 0x20
    rax = t18;

    // 0x140778a5e: shr rax, cl
    rax = t19;

    // 0x140778a61: xor rax, r9
    rax = t20;

    // 0x140778a64: imul rax, rdx
    rax = t21;

    // 0x140778a68: xor rax, r8
    rax = t22;

    // 0x140778a75: mov r9, rsi
    r9 = v3531;

    // 0x140778a78: xor r9, rdx
    r9 = t23;

    // 0x140778a7b: imul r9, rdx
    r9 = t24;

    // 0x140778a7f: mov rcx, r9
    rcx = v3727;

    // 0x140778a82: shr rcx, 0x3c
    rcx = t25;

    // 0x140778a86: mov r10, r9
    r10 = v3727;

    // 0x140778a89: shr r10, 0x20
    r10 = t26;

    // 0x140778a8d: shr r10, cl
    r10 = t27;

    // 0x140778a9a: xor rcx, rax
    rcx = t28;

    // 0x140778a9d: xor r10, r9
    r10 = t29;

    // 0x140778aa0: imul r10, rdx
    r10 = t30;

    // 0x140778aa4: xor r10, r8
    r10 = t31;

    // 0x140778ab1: xor r9, r10
    r9 = t32;

    // 0x140778ab4: xor rdi, r8
    rdi = t33;

    // 0x140778ac8: add rdx, rdi
    rdx = t34;

    // 0x140778acd: or r9, rcx
    r9 = t35;

    // 0x140778ad0: sete al
    rax = t36;

    // 0x140778add: xor rsi, r9
    rsi = t37;

    // 0x140778ae0: imul rsi, r9
    rsi = t38;

    // 0x140778ae4: mov rcx, rsi
    rcx = v3845;

    // 0x140778ae7: shr rcx, 0x3c
    rcx = t39;

    // 0x140778aeb: mov r10, rsi
    r10 = v3845;

    // 0x140778aee: shr r10, 0x20
    r10 = t40;

    // 0x140778af2: shr r10, cl
    r10 = t41;

    // 0x140778af5: xor r10, rsi
    r10 = t42;

    // 0x140778af8: imul r10, r9
    r10 = t43;

    // 0x140778afc: xor r10, r8
    r10 = t44;

    // 0x140778b11: sete cl
    rcx = t45;

    // 0x140778b14: and ecx, eax
    rcx = t46;

    // 0x140778b16: mov rdi, rcx
    rdi = v3907;

    // 0x140778b20: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x140778b32: mov r10, rsi
    r10 = v3927;

    // 0x140778b35: xor r10, r9
    r10 = t47;

    // 0x140778b38: imul r10, r9
    r10 = t48;

    // 0x140778b3c: mov rcx, r10
    rcx = v3940;

    // 0x140778b3f: shr rcx, 0x3c
    rcx = t49;

    // 0x140778b43: mov rax, r10
    rax = v3940;

    // 0x140778b46: shr rax, 0x20
    rax = t50;

    // 0x140778b4a: shr rax, cl
    rax = t51;

    // 0x140778b57: mov rbx, rsi
    rbx = v3927;

    // 0x140778b5a: xor rbx, r11
    rbx = t52;

    // 0x140778b5d: imul rbx, r11
    rbx = t53;

    // 0x140778b61: mov rcx, rbx
    rcx = v3980;

    // 0x140778b64: shr rcx, 0x3c
    rcx = t54;

    // 0x140778b68: mov r8, rbx
    r8 = v3980;

    // 0x140778b6b: shr r8, 0x20
    r8 = t55;

    // 0x140778b6f: shr r8, cl
    r8 = t56;

    // 0x140778b72: xor rax, r10
    rax = t57;

    // 0x140778b75: imul rax, r9
    rax = t58;

    // 0x140778b79: xor r8, rbx
    r8 = t59;

    // 0x140778b7c: imul r8, r11
    r8 = t60;

    // 0x140778b80: xor rax, r8
    rax = t61;

    // 0x140778b8d: xor rcx, rax
    rcx = t62;

    // 0x140778b90: mov r11, rcx
    r11 = v4040;

    // 0x140778ba1: mov r9, rsi
    r9 = v3927;

    // 0x140778ba4: xor r9, rax
    r9 = t63;

    // 0x140778ba7: imul r9, rax
    r9 = t64;

    // 0x140778bab: mov rcx, r9
    rcx = v4071;

    // 0x140778bae: shr rcx, 0x3c
    rcx = t65;

    // 0x140778bb2: mov r10, r9
    r10 = v4071;

    // 0x140778bb5: shr r10, 0x20
    r10 = t66;

    // 0x140778bb9: shr r10, cl
    r10 = t67;

    // 0x140778bbc: xor r10, r9
    r10 = t68;

    // 0x140778bbf: imul r10, rax
    r10 = t69;

    // 0x140778bc3: xor r10, r8
    r10 = t70;

    // 0x140778bd0: xor r9, r10
    r9 = t71;

    // 0x140778bd7: imul rdx, rdi
    rdx = t72;

    // 0x140778bdb: mov r15, qword ptr [rbp - 0x90]
    r15 = v2833;

    // 0x140778c04: sub r10, rdx
    r10 = t73;

    // 0x140778c07: imul r10, rcx
    r10 = v4181;

    // 0x140778c0b: mov rax, r11
    rax = v4047;

    // 0x140778c0e: or rax, r9
    rax = t74;

    // 0x140778c11: sete al
    rax = t75;

    // 0x140778c1e: mov r11, rsi
    r11 = v3927;

    // 0x140778c21: xor r11, r9
    r11 = t76;

    // 0x140778c24: imul r11, r9
    r11 = t77;

    // 0x140778c28: mov rcx, r11
    rcx = v4215;

    // 0x140778c2b: shr rcx, 0x3c
    rcx = t78;

    // 0x140778c2f: mov rbx, r11
    rbx = v4215;

    // 0x140778c32: shr rbx, 0x20
    rbx = t79;

    // 0x140778c36: shr rbx, cl
    rbx = t80;

    // 0x140778c39: xor rbx, r11
    rbx = t81;

    // 0x140778c3c: imul rbx, r9
    rbx = t82;

    // 0x140778c40: and dil, al
    rdi = t83;

    // 0x140778c43: xor rbx, r8
    rbx = t84;

    // 0x140778c50: xor rax, rbx
    rax = t85;

    // 0x140778c5f: sete cl
    rcx = t86;

    // 0x140778c62: movzx eax, dil
    rax = t87;

    // 0x140778c66: and ecx, eax
    rcx = t88;

    // 0x140778c68: mov rdi, rcx
    rdi = v4298;

    // 0x140778c7c: xor rsi, rax
    rsi = t89;

    // 0x140778c7f: imul rsi, rax
    rsi = t90;

    // 0x140778c83: mov rcx, rsi
    rcx = v4327;

    // 0x140778c86: shr rcx, 0x3c
    rcx = t91;

    // 0x140778c8a: mov r9, rsi
    r9 = v4327;

    // 0x140778c8d: shr r9, 0x20
    r9 = t92;

    // 0x140778c91: shr r9, cl
    r9 = t93;

    // 0x140778c94: xor r9, rsi
    r9 = t94;

    // 0x140778c97: imul r9, rax
    r9 = t95;

    // 0x140778c9b: xor r9, r8
    r9 = t96;

    // 0x140778ca2: add r10, rdx
    r10 = t97;

    // 0x140778ca5: mov rcx, r9
    rcx = v4367;

    // 0x140778ca8: sub rcx, r10
    rcx = t98;

    // 0x140778cb5: add rax, rcx
    rax = t99;

    // 0x140778cb8: imul rax, rdi
    rax = t100;

    // 0x140778cbc: add rax, r10
    rax = t101;

    // 0x140778cbf: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140778cce: mov rdi, rcx
    rdi = v4425;

    // 0x140778cd1: mov r8, rcx
    r8 = v4425;

    // 0x140778cd4: xor rdi, rsi
    rdi = t102;

    // 0x140778cd7: imul rdi, rsi
    rdi = t103;

    // 0x140778cdb: mov rcx, rdi
    rcx = v4440;

    // 0x140778cde: shr rcx, 0x3c
    rcx = t104;

    // 0x140778ce2: mov rdx, rdi
    rdx = v4440;

    // 0x140778ce5: shr rdx, 0x20
    rdx = t105;

    // 0x140778ce9: shr rdx, cl
    rdx = t106;

    // 0x140778cec: xor rdx, rdi
    rdx = t107;

    // 0x140778cf9: mov r9, r8
    r9 = v4431;

    // 0x140778cfc: mov r10, r8
    r10 = v4431;

    // 0x140778cff: xor r9, rdi
    r9 = t108;

    // 0x140778d02: imul r9, rdi
    r9 = t109;

    // 0x140778d06: mov rcx, r9
    rcx = v4489;

    // 0x140778d09: shr rcx, 0x3c
    rcx = t110;

    // 0x140778d0d: mov r8, r9
    r8 = v4489;

    // 0x140778d10: shr r8, 0x20
    r8 = t111;

    // 0x140778d14: shr r8, cl
    r8 = t112;

    // 0x140778d17: imul rdx, rsi
    rdx = t113;

    // 0x140778d1b: xor r8, r9
    r8 = t114;

    // 0x140778d1e: imul r8, rdi
    r8 = t115;

    // 0x140778d22: xor rdx, r8
    rdx = t116;

    // 0x140778d2f: mov rdi, r10
    rdi = v4480;

    // 0x140778d32: xor rdi, rsi
    rdi = t117;

    // 0x140778d35: imul rdi, rsi
    rdi = t118;

    // 0x140778d39: mov rcx, rdi
    rcx = v4551;

    // 0x140778d3c: shr rcx, 0x3c
    rcx = t119;

    // 0x140778d40: mov r9, rdi
    r9 = v4551;

    // 0x140778d43: shr r9, 0x20
    r9 = t120;

    // 0x140778d47: shr r9, cl
    r9 = t121;

    // 0x140778d54: xor rcx, rdx
    rcx = t122;

    // 0x140778d57: xor r9, rdi
    r9 = t123;

    // 0x140778d5a: imul r9, rsi
    r9 = t124;

    // 0x140778d5e: xor r9, r8
    r9 = t125;

    // 0x140778d6b: xor rdx, r9
    rdx = t126;

    // 0x140778d6e: or rdx, rcx
    rdx = t127;

    // 0x140778d7b: mov rdi, r10
    rdi = v4480;

    // 0x140778d85: xor rdi, rsi
    rdi = t128;

    // 0x140778d88: imul rdi, rsi
    rdi = t129;

    // 0x140778d8c: mov rcx, rdi
    rcx = v4645;

    // 0x140778d8f: shr rcx, 0x3c
    rcx = t130;

    // 0x140778d93: mov r9, rdi
    r9 = v4645;

    // 0x140778d96: shr r9, 0x20
    r9 = t131;

    // 0x140778d9a: shr r9, cl
    r9 = t132;

    // 0x140778d9d: xor r9, rdi
    r9 = t133;

    // 0x140778da0: imul r9, rsi
    r9 = t134;

    // 0x140778da4: xor r9, r8
    r9 = t135;

    // 0x140778db1: xor rcx, r9
    rcx = t136;

    // 0x140778db7: mov r14, qword ptr [rbp - 0x10]
    r14 = v2861;

    // 0x140778dc8: sub rsi, rax
    rsi = t137;

    // 0x140778dd5: imul rsi, rdi
    rsi = v4714;

    // 0x140778ddb: or rcx, rdx
    rcx = t138;

    // 0x140778dde: sete dil
    rdi = t139;

    // 0x140778de2: and r14d, edi
    r14 = t140;

    // 0x140778df3: mov rdi, r10
    rdi = v4480;

    // 0x140778df6: xor rdi, rdx
    rdi = t141;

    // 0x140778df9: imul rdi, rdx
    rdi = t142;

    // 0x140778dfd: mov rcx, rdi
    rcx = v4785;

    // 0x140778e00: shr rcx, 0x3c
    rcx = t143;

    // 0x140778e04: mov r9, rdi
    r9 = v4785;

    // 0x140778e07: shr r9, 0x20
    r9 = t144;

    // 0x140778e0b: shr r9, cl
    r9 = t145;

    // 0x140778e0e: xor r9, rdi
    r9 = t146;

    // 0x140778e11: imul r9, rdx
    r9 = t147;

    // 0x140778e15: xor r9, r8
    r9 = t148;

    // 0x140778e1c: mov rcx, r9
    rcx = v4825;

    // 0x140778e1f: sub rcx, rax
    rcx = t149;

    // 0x140778e22: sub rcx, rsi
    rcx = t150;

    // 0x140778e2f: add r10, rcx
    r10 = t151;

    // 0x140778e32: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x140778e44: mov r9, r13
    r9 = v4871;

    // 0x140778e47: xor r9, rdx
    r9 = t152;

    // 0x140778e4a: imul r9, rdx
    r9 = t153;

    // 0x140778e4e: mov rcx, r9
    rcx = v4884;

    // 0x140778e51: shr rcx, 0x3c
    rcx = t154;

    // 0x140778e55: mov rdi, r9
    rdi = v4884;

    // 0x140778e58: shr rdi, 0x20
    rdi = t155;

    // 0x140778e5c: shr rdi, cl
    rdi = t156;

    // 0x140778e69: mov rbx, r13
    rbx = v4871;

    // 0x140778e6c: xor rbx, r11
    rbx = t157;

    // 0x140778e6f: imul rbx, r11
    rbx = t158;

    // 0x140778e73: mov rcx, rbx
    rcx = v4924;

    // 0x140778e76: shr rcx, 0x3c
    rcx = t159;

    // 0x140778e7a: mov r8, rbx
    r8 = v4924;

    // 0x140778e7d: shr r8, 0x20
    r8 = t160;

    // 0x140778e81: shr r8, cl
    r8 = t161;

    // 0x140778e84: xor rdi, r9
    rdi = t162;

    // 0x140778e87: imul rdi, rdx
    rdi = t163;

    // 0x140778e8b: xor r8, rbx
    r8 = t164;

    // 0x140778e8e: imul r8, r11
    r8 = t165;

    // 0x140778e92: xor rdi, r8
    rdi = t166;

    // 0x140778e9f: xor rdx, rdi
    rdx = t167;

    // 0x140778eac: mov r9, r13
    r9 = v4871;

    // 0x140778eaf: xor r9, rdi
    r9 = t168;

    // 0x140778eb2: imul r9, rdi
    r9 = t169;

    // 0x140778eb6: mov rcx, r9
    rcx = v5002;

    // 0x140778eb9: shr rcx, 0x3c
    rcx = t170;

    // 0x140778ebd: mov r11, r9
    r11 = v5002;

    // 0x140778ec0: shr r11, 0x20
    r11 = t171;

    // 0x140778ec4: shr r11, cl
    r11 = t172;

    // 0x140778ec7: xor r11, r9
    r11 = t173;

    // 0x140778eca: imul r11, rdi
    r11 = t174;

    // 0x140778ece: xor r11, r8
    r11 = t175;

    // 0x140778edb: xor rdi, r11
    rdi = t176;

    // 0x140778ee8: mov r11, r13
    r11 = v4871;

    // 0x140778ef2: xor r11, r9
    r11 = t177;

    // 0x140778ef5: imul r11, r9
    r11 = t178;

    // 0x140778ef9: mov rcx, r11
    rcx = v5080;

    // 0x140778efc: shr rcx, 0x3c
    rcx = t179;

    // 0x140778f00: mov rbx, r11
    rbx = v5080;

    // 0x140778f03: shr rbx, 0x20
    rbx = t180;

    // 0x140778f07: shr rbx, cl
    rbx = t181;

    // 0x140778f0a: or rdi, rdx
    rdi = t182;

    // 0x140778f0d: xor rbx, r11
    rbx = t183;

    // 0x140778f10: imul rbx, r9
    rbx = t184;

    // 0x140778f14: xor rbx, r8
    rbx = t185;

    // 0x140778f21: xor rcx, rbx
    rcx = t186;

    // 0x140778f24: imul r10, r14
    r10 = t187;

    // 0x140778f28: mov r11, qword ptr [rbp - 8]
    r11 = v2974;

    // 0x140778f32: lea rbx, [rsi + r10]
    rbx = t188;

    // 0x140778f36: add rbx, rax
    rbx = t189;

    // 0x140778f43: sub rdx, rbx
    rdx = t190;

    // 0x140778f4e: imul rdx, r9
    rdx = v5170;

    // 0x140778f52: or rcx, rdi
    rcx = t191;

    // 0x140778f5a: sete cl
    rcx = t192;

    // 0x140778f5d: and ecx, r11d
    rcx = t193;

    // 0x140778f60: mov r14, rcx
    r14 = v5207;

    // 0x140778f71: mov r9, r13
    r9 = v4871;

    // 0x140778f74: xor r9, rdi
    r9 = t194;

    // 0x140778f77: imul r9, rdi
    r9 = t195;

    // 0x140778f7b: mov rcx, r9
    rcx = v5238;

    // 0x140778f7e: shr rcx, 0x3c
    rcx = t196;

    // 0x140778f82: mov r11, r9
    r11 = v5238;

    // 0x140778f85: shr r11, 0x20
    r11 = t197;

    // 0x140778f89: shr r11, cl
    r11 = t198;

    // 0x140778f8c: xor r11, r9
    r11 = t199;

    // 0x140778f8f: imul r11, rdi
    r11 = t200;

    // 0x140778f93: xor r11, r8
    r11 = t201;

    // 0x140778f9d: mov rcx, r11
    rcx = v5278;

    // 0x140778fa0: sub rcx, rax
    rcx = t202;

    // 0x140778fa3: sub rcx, rsi
    rcx = t203;

    // 0x140778fa6: sub rcx, r10
    rcx = t204;

    // 0x140778fa9: sub rcx, rdx
    rcx = t205;

    // 0x140778fb6: add rax, rcx
    rax = t206;

    // 0x140778fb9: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140778fc1: add rbx, rcx
    rbx = t207;

    // 0x140778fc4: add rbx, rdx
    rbx = t208;

    // 0x140778fd1: add rcx, rbx
    rcx = t209;

    // 0x140778fd4: imul rax, r14
    rax = t210;

    // 0x140778fd8: add rcx, rax
    rcx = t211;

    // 0x140778ff9: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14077900f: imul r13, rcx
    r13 = t212;

    // 0x140779013: mov ecx, r13d
    rcx = t213;

    // 0x140779016: and ecx, r11d
    rcx = t214;

    // 0x140779019: add ecx, ecx
    rcx = t215;

    // 0x14077901b: lea r9d, [r11 + r13]
    r9 = t216;

    // 0x14077901f: mov eax, r9d
    rax = t216;

    // 0x140779022: sub r9d, ecx
    r9 = t217;

    // 0x140779025: mov rdi, r13
    rdi = v5436;

    // 0x140779028: shr rdi, 0x16
    rdi = t218;

    // 0x14077902c: mov rcx, r11
    rcx = v5417;

    // 0x140779033: and edi, ecx
    rdi = t219;

    // 0x140779041: and eax, r8d
    rax = t220;

    // 0x140779044: and r9d, r8d
    r9 = t221;

    // 0x140779047: mov rcx, r11
    rcx = v5417;

    // 0x14077904e: mov r15, r13
    r15 = v5436;

    // 0x140779051: shr r15, 0x17
    r15 = t222;

    // 0x140779055: lea r10d, [r15 + rcx]
    r10 = t223;

    // 0x140779061: seta r14b
    r14 = t224;

    // 0x14077906a: seta bl
    rbx = t225;

    // 0x14077906d: add r10d, r14d
    r10 = t226;

    // 0x140779070: mov esi, r10d
    rsi = t226;

    // 0x140779073: and esi, r8d
    rsi = t227;

    // 0x140779076: sub r10d, edi
    r10 = t228;

    // 0x140779079: sub r10d, ebx
    r10 = t229;

    // 0x14077907c: and r8d, r10d
    r8 = t230;

    // 0x14077907f: shl r10, 0x17
    r10 = t231;

    // 0x140779083: or r9, r10
    r9 = t232;

    // 0x140779086: mov r12, r13
    r12 = v5436;

    // 0x140779089: shr r12, 0x2d
    r12 = t233;

    // 0x14077908d: mov rdx, r11
    rdx = v5417;

    // 0x140779094: and r12d, edx
    r12 = t234;

    // 0x140779097: mov rdx, r11
    rdx = v5417;

    // 0x14077909e: mov r10, r13
    r10 = v5436;

    // 0x1407790a1: shr r10, 0x2e
    r10 = t235;

    // 0x1407790a9: seta al
    rax = t236;

    // 0x1407790ac: add r15d, r14d
    r15 = t237;

    // 0x1407790b8: sete cl
    rcx = t238;

    // 0x1407790bb: and ecx, r14d
    rcx = t239;

    // 0x1407790be: or ecx, eax
    rcx = t240;

    // 0x1407790c5: seta al
    rax = t241;

    // 0x1407790c8: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2673;

    // 0x1407790cc: mov r14, qword ptr [rsi + 0xf8]
    r14 = v2053;

    // 0x1407790e8: mov r8, qword ptr [rsi + 0x170]
    r8 = v2049;

    // 0x1407790f6: mov r8, qword ptr [rsi + 0x198]
    r8 = v2729;

    // 0x140779104: mov r8, qword ptr [rsi + 0x1a0]
    r8 = v2742;

    // 0x140779124: mov r8, qword ptr [rbp - 0x18]
    r8 = v3057;

    // 0x140779128: mov r15, qword ptr [rbp - 0x58]
    r15 = v3537;

    // 0x140779130: add edi, ebx
    rdi = t242;

    // 0x140779132: neg edi
    rdi = t243;

    // 0x14077913c: sete sil
    rsi = t244;

    // 0x140779140: and esi, ebx
    rsi = t245;

    // 0x140779142: or esi, eax
    rsi = t246;

    // 0x140779144: add esi, r12d
    rsi = t247;

    // 0x140779147: add r10d, edx
    r10 = t248;

    // 0x14077914a: add r10d, ecx
    r10 = t249;

    // 0x14077914d: sub r10d, esi
    r10 = t250;

    // 0x14077915a: and rax, r9
    rax = t251;

    // 0x14077915d: shl r10, 0x2e
    r10 = t252;

    // 0x140779161: or rax, r10
    rax = t253;

    // 0x140779167: mov cl, byte ptr [rbp - 0x30]
    rcx = t254;

    // 0x14077916a: or cl, dl
    rcx = t254;

    // 0x140779174: mov r8, qword ptr [rbp - 0x10]
    r8 = v4756;

    // 0x140779178: mov rdi, r8
    rdi = v5995;

    // 0x14077917b: mov r12, qword ptr [rbp - 0xe0]
    r12 = v4722;

    // 0x140779182: or rdi, r12
    rdi = t255;

    // 0x140779189: or rcx, qword ptr [rbp - 0x88]
    rcx = v4298;

    // 0x140779190: or rcx, rdi
    rcx = t256;

    // 0x140779193: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4480;

    // 0x14077919a: sub r9, rax
    r9 = t257;

    // 0x14077919d: imul r9, rcx
    r9 = t258;

    // 0x1407791a1: sub r14, rax
    r14 = t259;

    // 0x1407791a4: add rax, r9
    rax = t260;

    // 0x1407791a7: sub r14, r9
    r14 = t261;

    // 0x1407791aa: mov r10, qword ptr [rbp - 0x70]
    r10 = v5207;

    // 0x1407791ae: mov r9, r10
    r9 = v6071;

    // 0x1407791b1: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5178;

    // 0x1407791b5: or r9, rdi
    r9 = t262;

    // 0x1407791bc: imul r14, r9
    r14 = t263;

    // 0x1407791c0: add r14, rax
    r14 = t264;

    // 0x1407791c3: mov rax, qword ptr [rbp - 0xf8]
    rax = v4271;

    // 0x1407791ca: or rax, qword ptr [rbp - 0x38]
    rax = t265;

    // 0x1407791ce: mov r9, r12
    r9 = v5999;

    // 0x1407791d8: mov rdi, r8
    rdi = v5995;

    // 0x1407791db: or rdi, r10
    rdi = t266;

    // 0x1407791de: or rdi, r9
    rdi = t267;

    // 0x1407791e1: mov r8, rdi
    r8 = v6145;

    // 0x1407791e8: or rax, qword ptr [rbp - 0x40]
    rax = t268;

    // 0x1407791ec: mov rax, qword ptr [rbp - 0x20]
    rax = v5383;

    // 0x1407791f0: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2673;

    // 0x1407791fb: setne al
    rax = t269;

    // 0x140779210: or al, dl
    rax = t269;

    // 0x140779212: and sil, al
    rsi = t270;

    // 0x140779215: movzx eax, sil
    rax = t271;

    // 0x140779219: or rax, r8
    rax = t272;

    // 0x14077921c: imul rcx, rax
    rcx = t273;

    // 0x140779220: add rcx, r11
    rcx = t274;

    // 0x140779231: imul rcx, qword ptr [rbp - 0xc0]
    rcx = t275;

    // 0x140779239: imul rcx, rax
    rcx = t276;

    // 0x14077923d: add rcx, r13
    rcx = t277;

    // 0x14077924e: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3439;

    // 0x140779263: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4871;

    // 0x14077926a: imul rax, rsi
    rax = t278;

    // 0x140779278: lea r11, [rsi + rcx]
    r11 = t279;

    // 0x14077927c: add r11, r9
    r11 = t280;

    // 0x140779282: mov r15, qword ptr [rbp - 0x108]
    r15 = v3907;

    // 0x140779289: mov r10, r15
    r10 = v6319;

    // 0x14077928c: imul r10, r11
    r10 = t281;

    // 0x140779290: sub rax, r10
    rax = t282;

    // 0x140779293: add r9, rax
    r9 = t283;

    // 0x140779296: mov rax, qword ptr [rbp - 8]
    rax = v5834;

    // 0x1407792a4: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2989;

    // 0x1407792ab: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5808;

    // 0x1407792c3: mov r14, r8
    r14 = v6372;

    // 0x1407792c6: mov rax, r8
    rax = v6372;

    // 0x1407792d5: add rbx, r8
    rbx = v6372;

    // 0x1407792d8: mov r13, qword ptr [rbp - 0x80]
    r13 = v5340;

    // 0x1407792ec: imul r8, r15
    r8 = t284;

    // 0x1407792f4: mov rax, qword ptr [rbp - 0x50]
    rax = v4367;

    // 0x1407792f8: sub rax, r8
    rax = t285;

    // 0x140779305: add r14, rax
    r14 = t286;

    // 0x14077930c: mov rsi, rdx
    rsi = v6285;

    // 0x140779320: imul rdx, r12
    rdx = v6488;

    // 0x140779328: add rax, qword ptr [rbp - 0x48]
    rax = t287;

    // 0x14077932c: sub rax, rdx
    rax = t288;

    // 0x140779339: add r8, rax
    r8 = t289;

    // 0x14077933c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4756;

    // 0x140779340: imul r8, rdx
    r8 = t290;

    // 0x140779344: mov rax, qword ptr [rbp - 0x88]
    rax = v4298;

    // 0x14077934b: or rdx, rax
    rdx = t291;

    // 0x140779352: imul r14, rax
    r14 = t292;

    // 0x140779360: imul rdx, r15
    rdx = t293;

    // 0x14077936e: add r13, rdx
    r13 = t294;

    // 0x140779371: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4161;

    // 0x140779378: imul r13, rdi
    r13 = v6575;

    // 0x140779380: sub rdx, r13
    rdx = t295;

    // 0x14077938d: add r13, rdx
    r13 = t296;

    // 0x140779390: imul r13, rax
    r13 = t297;

    // 0x140779394: or rax, rdi
    rax = t298;

    // 0x140779397: imul r9, rax
    r9 = t299;

    // 0x14077939b: sub r11, r10
    r11 = t300;

    // 0x14077939e: sub r11, r9
    r11 = t301;

    // 0x1407793a1: imul r11, qword ptr [rbp - 0x38]
    r11 = t302;

    // 0x1407793b4: add r10, r12
    r10 = t303;

    // 0x1407793b7: add r10, r9
    r10 = t304;

    // 0x1407793c4: add r9, r10
    r9 = t305;

    // 0x1407793c7: add r9, r11
    r9 = t306;

    // 0x1407793ca: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2673;

    // 0x1407793d5: add rcx, qword ptr [rbp - 0x60]
    rcx = v6392;

    // 0x1407793d9: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2989;

    // 0x1407793e0: add r10, rcx
    r10 = v6706;

    // 0x1407793e3: or rax, qword ptr [rbp - 0x18]
    rax = t307;

    // 0x1407793e7: mov r9, rax
    r9 = v6724;

    // 0x1407793ea: mov r11, r15
    r11 = v6319;

    // 0x1407793ed: or r9, r15
    r9 = t308;

    // 0x1407793f0: imul r9, r10
    r9 = t309;

    // 0x1407793f4: sub rcx, r9
    rcx = t310;

    // 0x1407793f7: add rcx, qword ptr [rbp - 0x118]
    rcx = t311;

    // 0x14077940c: add r10, r9
    r10 = t312;

    // 0x14077940f: mov r12, qword ptr [rbp - 0x30]
    r12 = v6077;

    // 0x140779413: imul rcx, r12
    rcx = t313;

    // 0x140779417: add r10, rcx
    r10 = t314;

    // 0x140779421: mov r15, rdi
    r15 = v6693;

    // 0x14077942e: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2833;

    // 0x140779438: mov r10, qword ptr [rbp - 0xe8]
    r10 = v5782;

    // 0x14077944f: or r12, r11
    r12 = t315;

    // 0x140779452: mov r10, r11
    r10 = v6733;

    // 0x140779455: or r12, rax
    r12 = t316;

    // 0x140779458: imul r12, r9
    r12 = t317;

    // 0x140779469: add rax, r12
    rax = t318;

    // 0x140779473: mov r12, qword ptr [rbp - 0xf0]
    r12 = v5795;

    // 0x14077947a: mov rax, r12
    rax = v6883;

    // 0x14077947d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5821;

    // 0x140779481: sub rax, rsi
    rax = t319;

    // 0x140779493: mov rcx, rsi
    rcx = v6887;

    // 0x14077949e: add r9, rcx
    r9 = v6905;

    // 0x1407794a1: mov r11, r12
    r11 = v6883;

    // 0x1407794a4: add r11, r9
    r11 = t320;

    // 0x1407794a7: add r9, qword ptr [rbp - 0xd0]
    r9 = t321;

    // 0x1407794b8: imul rcx, r10
    rcx = t322;

    // 0x1407794bc: imul r10, r11
    r10 = t323;

    // 0x1407794c0: sub r9, r10
    r9 = t324;

    // 0x1407794c3: imul r9, qword ptr [rbp - 0xa0]
    r9 = v6949;

    // 0x1407794cb: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5207;

    // 0x1407794cf: mov r12, qword ptr [rbp - 0x58]
    r12 = v6118;

    // 0x1407794d3: or r12, rdi
    r12 = t325;

    // 0x1407794d6: or r12, qword ptr [rbp - 0x48]
    r12 = t326;

    // 0x1407794da: sub r11, r10
    r11 = t327;

    // 0x1407794dd: sub r11, r9
    r11 = t328;

    // 0x1407794e0: imul r11, r12
    r11 = t329;

    // 0x1407794e4: mov r12, r11
    r12 = v6995;

    // 0x1407794e7: add rax, rsi
    rax = v6887;

    // 0x1407794f8: add r11, r10
    r11 = t330;

    // 0x1407794fb: add r11, r9
    r11 = t331;

    // 0x1407794fe: add r11, r12
    r11 = t332;

    // 0x140779515: add r14, qword ptr [rbp - 0x40]
    r14 = t333;

    // 0x140779519: mov rbx, qword ptr [rbp - 0x80]
    rbx = v5340;

    // 0x14077951d: lea r9, [rbx + r14]
    r9 = t334;

    // 0x140779521: sub rax, r9
    rax = t335;

    // 0x14077952e: add r10, rax
    r10 = t336;

    // 0x140779531: mov rax, qword ptr [rbp - 0x100]
    rax = v5278;

    // 0x140779538: sub rax, r14
    rax = t337;

    // 0x14077953b: mov r14, qword ptr [rbp - 0x18]
    r14 = v6001;

    // 0x14077953f: imul r10, r14
    r10 = t338;

    // 0x140779543: sub rax, r10
    rax = t339;

    // 0x140779546: mov r11, rax
    r11 = v7105;

    // 0x140779553: add rax, r11
    rax = t340;

    // 0x140779556: add r10, r9
    r10 = t341;

    // 0x140779563: add r9, r10
    r9 = t342;

    // 0x140779566: imul rax, rdi
    rax = t343;

    // 0x14077956a: add r9, rax
    r9 = t344;

    // 0x140779578: add r8, rsi
    r8 = t345;

    // 0x14077958f: add rax, qword ptr [rbp - 0x110]
    rax = t346;

    // 0x14077959d: sub rdx, r13
    rdx = t347;

    // 0x1407795aa: add rax, rdx
    rax = t348;

    // 0x1407795ad: imul rax, r14
    rax = t349;

    // 0x1407795b1: sub rdx, rax
    rdx = t350;

    // 0x1407795be: add rsi, rdx
    rsi = t351;

    // 0x1407795c1: imul rsi, qword ptr [rbp - 0x78]
    rsi = v7254;

    // 0x1407795c6: sub rdx, rsi
    rdx = t352;

    // 0x1407795d3: add r9, rdx
    r9 = t353;

    // 0x1407795d6: imul r9, rdi
    r9 = t354;

    // 0x1407795da: add rcx, qword ptr [rbp - 0x98]
    rcx = t355;

    // 0x1407795e1: add rcx, qword ptr [rbp - 0x10]
    rcx = t356;

    // 0x1407795e5: add rcx, r13
    rcx = t357;

    // 0x1407795e8: add rcx, rax
    rcx = t358;

    // 0x1407795eb: add rcx, rsi
    rcx = t359;

    // 0x1407795ee: add rcx, r9
    rcx = t360;

    // 0x1407795fb: add rax, rcx
    rax = t361;

    // 0x1407795fe: add rax, qword ptr [rbp - 0x20]
    rax = t362;

    // 0x140779602: mov r12, r15
    r12 = v6801;

    // 0x14077960c: pop rbp
    rbp = v2057;

    // 0x14047bced: mov rsp, r12
    rsp = v7354;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6099;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6235;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6264;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6685;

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
    rax = v6782;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v6864;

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
    rdx = v7031;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14047bcfd: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t363;
    *(uint8_t*)0x7fff001fee4e = t364;
    *(uint8_t*)0x7fff001fee4d = t365;
    *(uint8_t*)0x7fff001fee4c = t366;
    *(uint8_t*)0x7fff001fee4b = t367;
    *(uint8_t*)0x7fff001fee4a = t368;
    *(uint8_t*)0x7fff001fee49 = t369;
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
    *(uint8_t*)0x7fff001fee77 = t370;
    *(uint8_t*)0x7fff001fee76 = t371;
    *(uint8_t*)0x7fff001fee75 = t372;
    *(uint8_t*)0x7fff001fee74 = t373;
    *(uint8_t*)0x7fff001fee73 = t374;
    *(uint8_t*)0x7fff001fee72 = t375;
    *(uint8_t*)0x7fff001fee71 = t376;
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
    *(uint8_t*)0x7fff001fee97 = t377;
    *(uint8_t*)0x7fff001fee96 = t378;
    *(uint8_t*)0x7fff001fee95 = t379;
    *(uint8_t*)0x7fff001fee94 = t380;
    *(uint8_t*)0x7fff001fee93 = t381;
    *(uint8_t*)0x7fff001fee92 = t382;
    *(uint8_t*)0x7fff001fee91 = t383;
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
    *(uint8_t*)0x7fff001feecf = t384;
    *(uint8_t*)0x7fff001feece = t385;
    *(uint8_t*)0x7fff001feecd = t386;
    *(uint8_t*)0x7fff001feecc = t387;
    *(uint8_t*)0x7fff001feecb = t388;
    *(uint8_t*)0x7fff001feeca = t389;
    *(uint8_t*)0x7fff001feec9 = t390;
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
    *(uint8_t*)0x7fff001fee27 = t391;
    *(uint8_t*)0x7fff001fee26 = t392;
    *(uint8_t*)0x7fff001fee25 = t393;
    *(uint8_t*)0x7fff001fee24 = t394;
    *(uint8_t*)0x7fff001fee23 = t395;
    *(uint8_t*)0x7fff001fee22 = t396;
    *(uint8_t*)0x7fff001fee21 = t397;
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
    *(uint8_t*)0x7fff001fef2f = t398;
    *(uint8_t*)0x7fff001fef2e = t399;
    *(uint8_t*)0x7fff001fef2d = t400;
    *(uint8_t*)0x7fff001fef2c = t401;
    *(uint8_t*)0x7fff001fef2b = t402;
    *(uint8_t*)0x7fff001fef2a = t403;
    *(uint8_t*)0x7fff001fef29 = t404;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t405;
    *(uint8_t*)0x7fff001fef3e = t406;
    *(uint8_t*)0x7fff001fef3d = t407;
    *(uint8_t*)0x7fff001fef3c = t408;
    *(uint8_t*)0x7fff001fef3b = t409;
    *(uint8_t*)0x7fff001fef3a = t410;
    *(uint8_t*)0x7fff001fef39 = t411;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t412;
    *(uint8_t*)0x7fff001fef46 = t413;
    *(uint8_t*)0x7fff001fef45 = t414;
    *(uint8_t*)0x7fff001fef44 = t415;
    *(uint8_t*)0x7fff001fef43 = t416;
    *(uint8_t*)0x7fff001fef42 = t417;
    *(uint8_t*)0x7fff001fef41 = t418;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t419;
    *(uint8_t*)0x7fff001fef66 = t420;
    *(uint8_t*)0x7fff001fef65 = t421;
    *(uint8_t*)0x7fff001fef64 = t422;
    *(uint8_t*)0x7fff001fef63 = t423;
    *(uint8_t*)0x7fff001fef62 = t424;
    *(uint8_t*)0x7fff001fef61 = t425;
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
    *(uint8_t*)0x7fff001fef97 = t426;
    *(uint8_t*)0x7fff001fef96 = t427;
    *(uint8_t*)0x7fff001fef95 = t428;
    *(uint8_t*)0x7fff001fef94 = t429;
    *(uint8_t*)0x7fff001fef93 = t430;
    *(uint8_t*)0x7fff001fef92 = t431;
    *(uint8_t*)0x7fff001fef91 = t432;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t433;
    *(uint8_t*)0x7fff001fef9e = t434;
    *(uint8_t*)0x7fff001fef9d = t435;
    *(uint8_t*)0x7fff001fef9c = t436;
    *(uint8_t*)0x7fff001fef9b = t437;
    *(uint8_t*)0x7fff001fef9a = t438;
    *(uint8_t*)0x7fff001fef99 = t439;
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
    *(uint8_t*)0x7fff001fefb7 = t440;
    *(uint8_t*)0x7fff001fefb6 = t441;
    *(uint8_t*)0x7fff001fefb5 = t442;
    *(uint8_t*)0x7fff001fefb4 = t443;
    *(uint8_t*)0x7fff001fefb3 = t444;
    *(uint8_t*)0x7fff001fefb2 = t445;
    *(uint8_t*)0x7fff001fefb1 = t446;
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

    // 0x1403c4d24: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141319722: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141319730: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141319742: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141319754: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x3c;
    *(uint8_t*)0x7fff001fefee = 0xb;
    *(uint8_t*)0x7fff001fefed = 0x7f;
    *(uint8_t*)0x7fff001fefec = 0xc8;
    *(uint8_t*)0x7fff001fefeb = 0xcf;
    *(uint8_t*)0x7fff001fefea = 0xf4;
    *(uint8_t*)0x7fff001fefe9 = 0xb5;
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x141319769: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x140778795: push rbp
    *(uint8_t*)0x7fff001fee37 = t419;
    *(uint8_t*)0x7fff001fee36 = t420;
    *(uint8_t*)0x7fff001fee35 = t421;
    *(uint8_t*)0x7fff001fee34 = t422;
    *(uint8_t*)0x7fff001fee33 = t423;
    *(uint8_t*)0x7fff001fee32 = t424;
    *(uint8_t*)0x7fff001fee31 = t425;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1407787c9: cmp r10, rax
    *(bytes<0>*)<sym> = 0x56fcb786a9058758;

    // 0x1407787d0: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2861;

    // 0x1407787e0: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa77fc66d86628c78;

    // 0x1407787e6: mov dword ptr [rbp - 0x20], ebx
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x1407787f3: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa77fc66d86628c77;

    // 0x14077882c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5b197f3d1cf5e34;

    // 0x140778835: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2974;

    // 0x14077884e: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0xf7;
    *(uint8_t*)0x7fff001feda6 = 0x20;
    *(uint8_t*)0x7fff001feda5 = 0xaf;
    *(uint8_t*)0x7fff001feda4 = 0x82;
    *(uint8_t*)0x7fff001feda3 = 0xcd;
    *(uint8_t*)0x7fff001feda2 = 0x38;
    *(uint8_t*)0x7fff001feda1 = 0xfc;
    *(uint64_t*)0x7fff001feda0 = v2833;

    // 0x140778875: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3057;

    // 0x140778891: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2989;

    // 0x1407788b0: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x140778910: cmp rcx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14077894d: cmp r11, r14
    *(bytes<0>*)<sym> = v3089;

    // 0x140778954: cmp rdx, r14
    *(bytes<0>*)<sym> = v3182;

    // 0x14077897e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140778990: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3439;

    // 0x1407789a6: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0xb4;
    *(uint8_t*)0x7fff001fed1e = 0x73;
    *(uint8_t*)0x7fff001fed1d = 0xee;
    *(uint8_t*)0x7fff001fed1c = 0x7a;
    *(uint8_t*)0x7fff001fed1b = 0xc7;
    *(uint8_t*)0x7fff001fed1a = 0xc8;
    *(uint8_t*)0x7fff001fed19 = 0xba;
    *(uint64_t*)0x7fff001fed18 = v3475;

    // 0x1407789e0: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3537;

    // 0x140778ab7: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t447;
    *(uint8_t*)0x7fff001fed26 = t448;
    *(uint8_t*)0x7fff001fed25 = t449;
    *(uint8_t*)0x7fff001fed24 = t450;
    *(uint8_t*)0x7fff001fed23 = t451;
    *(uint8_t*)0x7fff001fed22 = t452;
    *(uint8_t*)0x7fff001fed21 = t453;
    *(uint64_t*)0x7fff001fed20 = v3792;

    // 0x140778b09: cmp r10, rcx
    *(bytes<0>*)<sym> = t454;

    // 0x140778b14: and ecx, eax
    *(bytes<0>*)<sym> = t455;

    // 0x140778b19: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t456;
    *(uint8_t*)0x7fff001fed2e = t457;
    *(uint8_t*)0x7fff001fed2d = t458;
    *(uint8_t*)0x7fff001fed2c = t459;
    *(uint8_t*)0x7fff001fed2b = t460;
    *(uint8_t*)0x7fff001fed2a = t461;
    *(uint8_t*)0x7fff001fed29 = t462;
    *(uint64_t*)0x7fff001fed28 = v3907;

    // 0x140778b93: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t463;
    *(uint8_t*)0x7fff001fedfe = t464;
    *(uint8_t*)0x7fff001fedfd = t465;
    *(uint8_t*)0x7fff001fedfc = t466;
    *(uint8_t*)0x7fff001fedfb = t467;
    *(uint8_t*)0x7fff001fedfa = t468;
    *(uint8_t*)0x7fff001fedf9 = t469;
    *(uint64_t*)0x7fff001fedf8 = v4040;

    // 0x140778bd3: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t470;
    *(uint8_t*)0x7fff001fedf6 = t471;
    *(uint8_t*)0x7fff001fedf5 = t472;
    *(uint8_t*)0x7fff001fedf4 = t473;
    *(uint8_t*)0x7fff001fedf3 = t474;
    *(uint8_t*)0x7fff001fedf2 = t475;
    *(uint8_t*)0x7fff001fedf1 = t476;
    *(uint64_t*)0x7fff001fedf0 = v4120;

    // 0x140778bf3: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4161;

    // 0x140778c53: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t477;
    *(uint8_t*)0x7fff001fed3e = t478;
    *(uint8_t*)0x7fff001fed3d = t479;
    *(uint8_t*)0x7fff001fed3c = t480;
    *(uint8_t*)0x7fff001fed3b = t481;
    *(uint8_t*)0x7fff001fed3a = t482;
    *(uint8_t*)0x7fff001fed39 = t483;
    *(uint64_t*)0x7fff001fed38 = v4271;

    // 0x140778c62: movzx eax, dil
    *(bytes<0>*)<sym> = t484;
    *(bytes<0>*)<sym> = t485;

    // 0x140778c66: and ecx, eax
    *(bytes<0>*)<sym> = t486;

    // 0x140778c6b: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t487;
    *(uint8_t*)0x7fff001fedae = t488;
    *(uint8_t*)0x7fff001fedad = t489;
    *(uint8_t*)0x7fff001fedac = t490;
    *(uint8_t*)0x7fff001fedab = t491;
    *(uint8_t*)0x7fff001fedaa = t492;
    *(uint8_t*)0x7fff001feda9 = t493;
    *(uint64_t*)0x7fff001feda8 = v4298;

    // 0x140778c9e: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t494;
    *(uint8_t*)0x7fff001fede6 = t495;
    *(uint8_t*)0x7fff001fede5 = t496;
    *(uint8_t*)0x7fff001fede4 = t497;
    *(uint8_t*)0x7fff001fede3 = t498;
    *(uint8_t*)0x7fff001fede2 = t499;
    *(uint8_t*)0x7fff001fede1 = t500;
    *(uint64_t*)0x7fff001fede0 = v4367;

    // 0x140778d7e: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t501;
    *(uint8_t*)0x7fff001fed5e = t502;
    *(uint8_t*)0x7fff001fed5d = t503;
    *(uint8_t*)0x7fff001fed5c = t504;
    *(uint8_t*)0x7fff001fed5b = t505;
    *(uint8_t*)0x7fff001fed5a = t506;
    *(uint8_t*)0x7fff001fed59 = t507;
    *(uint64_t*)0x7fff001fed58 = v4480;

    // 0x140778dce: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4722;

    // 0x140778de2: and r14d, edi
    *(bytes<0>*)<sym> = t508;

    // 0x140778de5: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t509;
    *(uint8_t*)0x7fff001fee26 = t510;
    *(uint8_t*)0x7fff001fee25 = t511;
    *(uint8_t*)0x7fff001fee24 = t512;
    *(uint8_t*)0x7fff001fee23 = t513;
    *(uint8_t*)0x7fff001fee22 = t514;
    *(uint8_t*)0x7fff001fee21 = t515;
    *(uint64_t*)0x7fff001fee20 = v4756;

    // 0x140778e18: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t516;
    *(uint8_t*)0x7fff001fedee = t517;
    *(uint8_t*)0x7fff001feded = t518;
    *(uint8_t*)0x7fff001fedec = t519;
    *(uint8_t*)0x7fff001fedeb = t520;
    *(uint8_t*)0x7fff001fedea = t521;
    *(uint8_t*)0x7fff001fede9 = t522;
    *(uint64_t*)0x7fff001fede8 = v4825;

    // 0x140778eeb: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t523;
    *(uint8_t*)0x7fff001fed6e = t524;
    *(uint8_t*)0x7fff001fed6d = t525;
    *(uint8_t*)0x7fff001fed6c = t526;
    *(uint8_t*)0x7fff001fed6b = t527;
    *(uint8_t*)0x7fff001fed6a = t528;
    *(uint8_t*)0x7fff001fed69 = t529;
    *(uint64_t*)0x7fff001fed68 = v4871;

    // 0x140778f4a: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5178;

    // 0x140778f5d: and ecx, r11d
    *(bytes<0>*)<sym> = t530;

    // 0x140778f63: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t531;
    *(uint8_t*)0x7fff001fedc6 = t532;
    *(uint8_t*)0x7fff001fedc5 = t533;
    *(uint8_t*)0x7fff001fedc4 = t534;
    *(uint8_t*)0x7fff001fedc3 = t535;
    *(uint8_t*)0x7fff001fedc2 = t536;
    *(uint8_t*)0x7fff001fedc1 = t537;
    *(uint64_t*)0x7fff001fedc0 = v5207;

    // 0x140778f96: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t538;
    *(uint8_t*)0x7fff001fed36 = t539;
    *(uint8_t*)0x7fff001fed35 = t540;
    *(uint8_t*)0x7fff001fed34 = t541;
    *(uint8_t*)0x7fff001fed33 = t542;
    *(uint8_t*)0x7fff001fed32 = t543;
    *(uint8_t*)0x7fff001fed31 = t544;
    *(uint64_t*)0x7fff001fed30 = v5278;

    // 0x140778fbd: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x36;
    *(uint8_t*)0x7fff001fedb6 = 0x5b;
    *(uint8_t*)0x7fff001fedb5 = 0x5e;
    *(uint8_t*)0x7fff001fedb4 = 0x95;
    *(uint8_t*)0x7fff001fedb3 = 0x44;
    *(uint8_t*)0x7fff001fedb2 = 0xa9;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v5340;

    // 0x140778fdb: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t545;
    *(uint8_t*)0x7fff001fee16 = t546;
    *(uint8_t*)0x7fff001fee15 = t547;
    *(uint8_t*)0x7fff001fee14 = t548;
    *(uint8_t*)0x7fff001fee13 = t549;
    *(uint8_t*)0x7fff001fee12 = t550;
    *(uint8_t*)0x7fff001fee11 = t551;
    *(uint64_t*)0x7fff001fee10 = v5383;

    // 0x140778fe4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v5402;

    // 0x140778ffe: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t552;
    *(uint8_t*)0x7fff001fed76 = t553;
    *(uint8_t*)0x7fff001fed75 = t554;
    *(uint8_t*)0x7fff001fed74 = t555;
    *(uint8_t*)0x7fff001fed73 = t556;
    *(uint8_t*)0x7fff001fed72 = t557;
    *(uint8_t*)0x7fff001fed71 = t558;
    *(uint64_t*)0x7fff001fed70 = v5421;

    // 0x140779013: mov ecx, r13d
    *(bytes<0>*)<sym> = t559;

    // 0x140779016: and ecx, r11d
    *(bytes<0>*)<sym> = t560;

    // 0x140779019: add ecx, ecx
    *(bytes<0>*)<sym> = t561;

    // 0x14077901b: lea r9d, [r11 + r13]
    *(bytes<0>*)<sym> = t562;

    // 0x140779022: sub r9d, ecx
    *(bytes<0>*)<sym> = t563;

    // 0x140779033: and edi, ecx
    *(bytes<0>*)<sym> = t564;

    // 0x140779041: and eax, r8d
    *(bytes<0>*)<sym> = t565;

    // 0x140779044: and r9d, r8d
    *(bytes<0>*)<sym> = t566;

    // 0x140779055: lea r10d, [r15 + rcx]
    *(bytes<0>*)<sym> = t567;

    // 0x14077905f: cmp edx, eax
    *(bytes<0>*)<sym> = t568;

    // 0x140779067: cmp r9d, eax
    *(bytes<0>*)<sym> = t569;

    // 0x14077906d: add r10d, r14d
    *(bytes<0>*)<sym> = t570;

    // 0x140779073: and esi, r8d
    *(bytes<0>*)<sym> = t571;

    // 0x140779076: sub r10d, edi
    *(bytes<0>*)<sym> = t572;

    // 0x140779079: sub r10d, ebx
    *(bytes<0>*)<sym> = t573;

    // 0x14077907c: and r8d, r10d
    *(bytes<0>*)<sym> = t574;

    // 0x140779094: and r12d, edx
    *(bytes<0>*)<sym> = t575;

    // 0x1407790a7: cmp ecx, esi
    *(bytes<0>*)<sym> = t576;

    // 0x1407790ac: add r15d, r14d
    *(bytes<0>*)<sym> = t577;

    // 0x1407790b1: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = t578;

    // 0x1407790bb: and ecx, r14d
    *(bytes<0>*)<sym> = t579;

    // 0x1407790be: or ecx, eax
    *(bytes<0>*)<sym> = t580;

    // 0x1407790c2: cmp r8d, esi
    *(bytes<0>*)<sym> = t581;

    // 0x1407790d3: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t582;
    *(uint8_t*)0x7fff001fed66 = t583;
    *(uint8_t*)0x7fff001fed65 = t584;
    *(uint8_t*)0x7fff001fed64 = t585;
    *(uint8_t*)0x7fff001fed63 = t586;
    *(uint8_t*)0x7fff001fed62 = t587;
    *(uint8_t*)0x7fff001fed61 = t588;
    *(uint64_t*)0x7fff001fed60 = v5769;

    // 0x1407790e1: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5782;

    // 0x1407790ef: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t589;
    *(uint8_t*)0x7fff001fed46 = t590;
    *(uint8_t*)0x7fff001fed45 = t591;
    *(uint8_t*)0x7fff001fed44 = t592;
    *(uint8_t*)0x7fff001fed43 = t593;
    *(uint8_t*)0x7fff001fed42 = t594;
    *(uint8_t*)0x7fff001fed41 = t595;
    *(uint64_t*)0x7fff001fed40 = v5795;

    // 0x1407790fd: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x7;
    *(uint8_t*)0x7fff001fed86 = 0xbd;
    *(uint8_t*)0x7fff001fed85 = 0xa2;
    *(uint8_t*)0x7fff001fed84 = 0x1f;
    *(uint8_t*)0x7fff001fed83 = 0x3b;
    *(uint8_t*)0x7fff001fed82 = 0x54;
    *(uint8_t*)0x7fff001fed81 = 0xdd;
    *(uint64_t*)0x7fff001fed80 = v5808;

    // 0x14077910b: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x4c;
    *(uint8_t*)0x7fff001fedce = 0x2;
    *(uint8_t*)0x7fff001fedcd = 0x16;
    *(uint8_t*)0x7fff001fedcc = 0xbd;
    *(uint8_t*)0x7fff001fedcb = 0x95;
    *(uint8_t*)0x7fff001fedca = 0xb6;
    *(uint8_t*)0x7fff001fedc9 = 0xbc;
    *(uint64_t*)0x7fff001fedc8 = v5821;

    // 0x140779116: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v5834;

    // 0x14077912c: mov qword ptr [rsi + r8], r15
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v5851;

    // 0x140779130: add edi, ebx
    *(bytes<0>*)<sym> = t596;

    // 0x140779132: neg edi
    *(bytes<0>*)<sym> = t597;

    // 0x140779136: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t598;

    // 0x140779140: and esi, ebx
    *(bytes<0>*)<sym> = t599;

    // 0x140779142: or esi, eax
    *(bytes<0>*)<sym> = t600;

    // 0x140779144: add esi, r12d
    *(bytes<0>*)<sym> = t601;

    // 0x140779147: add r10d, edx
    *(bytes<0>*)<sym> = t602;

    // 0x14077914a: add r10d, ecx
    *(bytes<0>*)<sym> = t603;

    // 0x14077914d: sub r10d, esi
    *(bytes<0>*)<sym> = t604;

    // 0x140779185: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t605;
    *(uint8_t*)0x7fff001fee1e = t606;
    *(uint8_t*)0x7fff001fee1d = t607;
    *(uint8_t*)0x7fff001fee1c = t608;
    *(uint8_t*)0x7fff001fee1b = t609;
    *(uint8_t*)0x7fff001fee1a = t610;
    *(uint8_t*)0x7fff001fee19 = t611;
    *(uint64_t*)0x7fff001fee18 = v6001;

    // 0x1407791b8: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t612;
    *(uint8_t*)0x7fff001fee06 = t613;
    *(uint8_t*)0x7fff001fee05 = t614;
    *(uint8_t*)0x7fff001fee04 = t615;
    *(uint8_t*)0x7fff001fee03 = t616;
    *(uint8_t*)0x7fff001fee02 = t617;
    *(uint8_t*)0x7fff001fee01 = t618;
    *(uint64_t*)0x7fff001fee00 = v6077;

    // 0x1407791d4: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6118;

    // 0x1407791e4: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t619;
    *(uint8_t*)0x7fff001fedfe = t620;
    *(uint8_t*)0x7fff001fedfd = t621;
    *(uint8_t*)0x7fff001fedfc = t622;
    *(uint8_t*)0x7fff001fedfb = t623;
    *(uint8_t*)0x7fff001fedfa = t624;
    *(uint8_t*)0x7fff001fedf9 = t625;
    *(uint64_t*)0x7fff001fedf8 = v6145;

    // 0x1407791f4: mov qword ptr [rdi], rax
    *(uint8_t*)0x7fff001fee47 = t626;
    *(uint8_t*)0x7fff001fee46 = t627;
    *(uint8_t*)0x7fff001fee45 = t628;
    *(uint8_t*)0x7fff001fee44 = t629;
    *(uint8_t*)0x7fff001fee43 = t630;
    *(uint8_t*)0x7fff001fee42 = t631;
    *(uint8_t*)0x7fff001fee41 = t632;
    *(uint64_t*)0x7fff001fee40 = v6172;

    // 0x1407791f7: mov qword ptr [rdi + 8], r14
    *(uint8_t*)0x7fff001fee4f = t633;
    *(uint8_t*)0x7fff001fee4e = t634;
    *(uint8_t*)0x7fff001fee4d = t635;
    *(uint8_t*)0x7fff001fee4c = t636;
    *(uint8_t*)0x7fff001fee4b = t637;
    *(uint8_t*)0x7fff001fee4a = t638;
    *(uint8_t*)0x7fff001fee49 = t639;
    *(uint64_t*)0x7fff001fee48 = v6099;

    // 0x140779215: movzx eax, sil
    *(bytes<0>*)<sym> = t640;
    *(bytes<0>*)<sym> = t641;

    // 0x140779223: mov qword ptr [rdi + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t642;
    *(uint8_t*)0x7fff001fee8e = t643;
    *(uint8_t*)0x7fff001fee8d = t644;
    *(uint8_t*)0x7fff001fee8c = t645;
    *(uint8_t*)0x7fff001fee8b = t646;
    *(uint8_t*)0x7fff001fee8a = t647;
    *(uint8_t*)0x7fff001fee89 = t648;
    *(uint64_t*)0x7fff001fee88 = v6235;

    // 0x140779240: mov qword ptr [rdi + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t649;
    *(uint8_t*)0x7fff001fee96 = t650;
    *(uint8_t*)0x7fff001fee95 = t651;
    *(uint8_t*)0x7fff001fee94 = t652;
    *(uint8_t*)0x7fff001fee93 = t653;
    *(uint8_t*)0x7fff001fee92 = t654;
    *(uint8_t*)0x7fff001fee91 = t655;
    *(uint64_t*)0x7fff001fee90 = v6264;

    // 0x1407792a0: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6352;

    // 0x1407792cd: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x6e;
    *(uint8_t*)0x7fff001fedd6 = 0xfa;
    *(uint8_t*)0x7fff001fedd5 = 0xd2;
    *(uint8_t*)0x7fff001fedd4 = 0xcb;
    *(uint8_t*)0x7fff001fedd3 = 0xc6;
    *(uint8_t*)0x7fff001fedd2 = 0x8d;
    *(uint8_t*)0x7fff001fedd1 = 0x7f;
    *(uint64_t*)0x7fff001fedd0 = v6392;

    // 0x1407792f0: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t656;
    *(uint8_t*)0x7fff001fedf6 = t657;
    *(uint8_t*)0x7fff001fedf5 = t658;
    *(uint8_t*)0x7fff001fedf4 = t659;
    *(uint8_t*)0x7fff001fedf3 = t660;
    *(uint8_t*)0x7fff001fedf2 = t661;
    *(uint8_t*)0x7fff001fedf1 = t662;
    *(uint64_t*)0x7fff001fedf0 = v6439;

    // 0x140779324: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0xb3;
    *(uint8_t*)0x7fff001fede6 = 0xfd;
    *(uint8_t*)0x7fff001fede5 = 0xe9;
    *(uint8_t*)0x7fff001fede4 = 0x43;
    *(uint8_t*)0x7fff001fede3 = 0xaa;
    *(uint8_t*)0x7fff001fede2 = 0x86;
    *(uint8_t*)0x7fff001fede1 = 0x16;
    *(uint64_t*)0x7fff001fede0 = v6496;

    // 0x14077934e: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t663;
    *(uint8_t*)0x7fff001fedee = t664;
    *(uint8_t*)0x7fff001feded = t665;
    *(uint8_t*)0x7fff001fedec = t666;
    *(uint8_t*)0x7fff001fedeb = t667;
    *(uint8_t*)0x7fff001fedea = t668;
    *(uint8_t*)0x7fff001fede9 = t669;
    *(uint64_t*)0x7fff001fede8 = v6545;

    // 0x14077937c: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t670;
    *(uint8_t*)0x7fff001fee26 = t671;
    *(uint8_t*)0x7fff001fee25 = t672;
    *(uint8_t*)0x7fff001fee24 = t673;
    *(uint8_t*)0x7fff001fee23 = t674;
    *(uint8_t*)0x7fff001fee22 = t675;
    *(uint8_t*)0x7fff001fee21 = t676;
    *(uint64_t*)0x7fff001fee20 = v6585;

    // 0x1407793ce: mov qword ptr [rdi + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t677;
    *(uint8_t*)0x7fff001feece = t678;
    *(uint8_t*)0x7fff001feecd = t679;
    *(uint8_t*)0x7fff001feecc = t680;
    *(uint8_t*)0x7fff001feecb = t681;
    *(uint8_t*)0x7fff001feeca = t682;
    *(uint8_t*)0x7fff001feec9 = t683;
    *(uint64_t*)0x7fff001feec8 = v6685;

    // 0x14077941a: mov qword ptr [rdi + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t684;
    *(uint8_t*)0x7fff001fef36 = t685;
    *(uint8_t*)0x7fff001fef35 = t686;
    *(uint8_t*)0x7fff001fef34 = t687;
    *(uint8_t*)0x7fff001fef33 = t688;
    *(uint8_t*)0x7fff001fef32 = t689;
    *(uint8_t*)0x7fff001fef31 = t690;
    *(uint64_t*)0x7fff001fef30 = v6782;

    // 0x14077946c: mov qword ptr [rdi + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = t691;
    *(uint8_t*)0x7fff001fef4e = t692;
    *(uint8_t*)0x7fff001fef4d = t693;
    *(uint8_t*)0x7fff001fef4c = t694;
    *(uint8_t*)0x7fff001fef4b = t695;
    *(uint8_t*)0x7fff001fef4a = t696;
    *(uint8_t*)0x7fff001fef49 = t697;
    *(uint64_t*)0x7fff001fef48 = v6864;

    // 0x140779501: mov qword ptr [r15 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t698;
    *(uint8_t*)0x7fff001fefb6 = t699;
    *(uint8_t*)0x7fff001fefb5 = t700;
    *(uint8_t*)0x7fff001fefb4 = t701;
    *(uint8_t*)0x7fff001fefb3 = t702;
    *(uint8_t*)0x7fff001fefb2 = t703;
    *(uint8_t*)0x7fff001fefb1 = t704;
    *(uint64_t*)0x7fff001fefb0 = v7031;

    // 0x14077956d: mov qword ptr [r15 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t705;
    *(uint8_t*)0x7fff001fefde = t706;
    *(uint8_t*)0x7fff001fefdd = t707;
    *(uint8_t*)0x7fff001fefdc = t708;
    *(uint8_t*)0x7fff001fefdb = t709;
    *(uint8_t*)0x7fff001fefda = t710;
    *(uint8_t*)0x7fff001fefd9 = t711;
    *(uint64_t*)0x7fff001fefd8 = v7147;

    // 0x14077957b: mov qword ptr [r15 + 0x1a0], r8
    *(uint8_t*)0x7fff001fefe7 = t712;
    *(uint8_t*)0x7fff001fefe6 = t713;
    *(uint8_t*)0x7fff001fefe5 = t714;
    *(uint8_t*)0x7fff001fefe4 = t715;
    *(uint8_t*)0x7fff001fefe3 = t716;
    *(uint8_t*)0x7fff001fefe2 = t717;
    *(uint8_t*)0x7fff001fefe1 = t718;
    *(uint64_t*)0x7fff001fefe0 = v7174;

    // 0x140779596: mov qword ptr [r15 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t719;
    *(uint8_t*)0x7fff001feff6 = t720;
    *(uint8_t*)0x7fff001feff5 = t721;
    *(uint8_t*)0x7fff001feff4 = t722;
    *(uint8_t*)0x7fff001feff3 = t723;
    *(uint8_t*)0x7fff001feff2 = t724;
    *(uint8_t*)0x7fff001feff1 = t725;
    *(uint64_t*)0x7fff001feff0 = v7203;

    // 0x14047bcf0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xbc;
    *(uint64_t*)0x7fff001fee38 = 0x14047bcf5;

    // 0x14047bcfd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xbd;
    *(uint64_t*)0x7fff001feff8 = 0x14047bd01;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t726;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t726;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t727;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t727;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t728;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t728;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t729;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t729;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t730;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t730;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t731;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t731;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t732;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t732;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t733;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t733;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t734;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t734;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t735;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t735;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t736;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t736;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t737;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t737;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t738;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t738;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t739;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t739;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t740;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t740;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t741;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t741;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t742;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t742;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t743;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t743;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t744;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t744;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t745;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t745;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t746;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t746;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t747;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t747;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t748;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t748;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t749;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t749;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t750;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t750;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t751;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t751;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t752;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t752;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t753;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t753;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t754;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t754;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t755;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t755;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t756;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t756;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t757;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t757;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t758;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t758;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t759;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t759;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t760;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t760;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t761;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t761;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t762;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t762;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t763;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t763;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t764;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t764;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t765;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t765;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t766;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t766;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t767;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t767;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t768;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t768;
```
