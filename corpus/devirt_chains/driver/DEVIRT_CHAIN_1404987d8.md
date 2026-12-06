# Devirtualized pseudocode — chain driver_1404987d8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404987d8` |
| seed | `0x452c5b43c043c95a` |
| insns_emulated | `3829` |
| expected_insns | `959` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x54111c65628185ad` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 895 |
| raw mem_writes | 6814 |
| stmts after lifting | 2177 |
| constant-only writes before fold | 1055 |
| constant-only writes after fold  | 1055 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 452 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.25 |

## Final register state (meta.final_regs)

```
   rax = 0x54111c6562816fbd
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x54111c65628185af
```

## CSE common sub-expressions

```
    t1 = (v3384 ^ v3382)
    t2 = (v3388 * v3382)
    t3 = (v3399 >> 0x3c)
    t4 = (v3408 >> 0x20)
    t5 = (v3410 >> (zext<64>(extract<7:0>(v3401)) & 0x3f))
    t6 = (v3417 ^ v3395)
    t7 = (v3435 ^ v3433)
    t8 = (v3439 * v3433)
    t9 = (v3450 >> 0x3c)
   t10 = (v3459 >> 0x20)
   t11 = (v3461 >> (zext<64>(extract<7:0>(v3452)) & 0x3f))
   t12 = (v3431 * v3382)
   t13 = (v3468 ^ v3446)
   t14 = (v3479 * v3433)
   t15 = (v3486 ^ v3475)
   t16 = (v3497 ^ v3490)
   t17 = concat(0x0, ((v3511 == 0) ? 0x1 : 0x0))
   t18 = (v3528 ^ v3526)
   t19 = (v3541 * v3526)
   t20 = (v3552 >> 0x3c)
   t21 = (v3561 >> 0x20)
   t22 = (v3563 >> (zext<64>(extract<7:0>(v3554)) & 0x3f))
   t23 = (v3570 ^ v3548)
   t24 = (v3577 * v3526)
   t25 = (v3584 ^ v3475)
   t26 = (v3606 ^ v3588)
   t27 = concat(0x0, ((v3620 == 0) ? 0x1 : 0x0))
   t28 = (v3615 | v3506)
   t29 = concat(0x0, ((v3647 == 1) ? 0x1 : 0x0))
   t30 = (v3653 ^ v3651)
   t31 = (v3655 * v3651)
   t32 = (v3666 >> 0x3c)
   t33 = (v3675 >> 0x20)
   t34 = (v3677 >> (zext<64>(extract<7:0>(v3668)) & 0x3f))
   t35 = (v3684 ^ v3662)
   t36 = (v3691 * v3651)
   t37 = (v3698 ^ v3475)
   t38 = concat(0x0, ((v3731 == 0) ? 0x1 : 0x0))
   t39 = concat(0x0, ((v3731 == 1) ? 0x1 : 0x0))
   t40 = (v3756 ^ v3754)
   t41 = (v3758 * v3754)
   t42 = (v3769 >> 0x3c)
   t43 = (v3778 >> 0x20)
   t44 = (v3780 >> (zext<64>(extract<7:0>(v3771)) & 0x3f))
   t45 = zext<?>(v3794)
   t46 = (v3787 ^ v3765)
   t47 = (v3813 * v3754)
   t48 = (v3826 ^ v3824)
   t49 = (v3828 * v3824)
   t50 = (v3839 >> 0x3c)
   t51 = (v3848 >> 0x20)
   t52 = (v3850 >> (zext<64>(extract<7:0>(v3841)) & 0x3f))
   t53 = (v3857 ^ v3835)
   t54 = (v3864 * v3824)
   t55 = (v3871 ^ v3820)
   t56 = (v3884 ^ v3882)
   t57 = (v3897 * v3882)
   t58 = (v3908 >> 0x3c)
   t59 = (v3917 >> 0x20)
   t60 = (v3919 >> (zext<64>(extract<7:0>(v3910)) & 0x3f))
   t61 = (v3933 ^ v3875)
   t62 = (v3926 ^ v3904)
   t63 = (v3942 * v3882)
   t64 = (v3949 ^ v3820)
   t65 = (v3971 ^ v3964)
   t66 = (v3973 | v3935)
   t67 = (v3989 ^ v3987)
   t68 = (v3991 * v3987)
   t69 = (v4002 >> 0x3c)
   t70 = (v4011 >> 0x20)
   t71 = (v4013 >> (zext<64>(extract<7:0>(v4004)) & 0x3f))
   t72 = (v4020 ^ v3998)
   t73 = (v4027 * v3987)
   t74 = (v4034 ^ v3820)
   t75 = (v4045 ^ v4038)
   t76 = (v4047 | v3980)
   t77 = concat(0x0, ((v4074 == 1) ? 0x1 : 0x0))
   t78 = (v4134 ^ v4132)
   t79 = (v4136 * v4132)
   t80 = (v4147 >> 0x3c)
   t81 = (v4156 >> 0x20)
   t82 = (v4158 >> (zext<64>(extract<7:0>(v4149)) & 0x3f))
   t83 = (v4165 ^ v4143)
   t84 = (v4172 * v4132)
   t85 = (v4185 ^ v4183)
   t86 = (v4187 * v4183)
   t87 = (v4198 >> 0x3c)
   t88 = (v4207 >> 0x20)
   t89 = (v4209 >> (zext<64>(extract<7:0>(v4200)) & 0x3f))
   t90 = (v4216 ^ v4194)
   t91 = (v4232 ^ v4230)
   t92 = (v4247 * v4230)
   t93 = (v4258 >> 0x3c)
   t94 = (v4267 >> 0x20)
   t95 = (v4269 >> (zext<64>(extract<7:0>(v4260)) & 0x3f))
   t96 = (v4223 * v4183)
   t97 = (v4276 ^ v4254)
   t98 = (v4287 * v4230)
   t99 = (v4300 ^ v4298)
  t100 = (v4302 * v4298)
  t101 = (v4313 >> 0x3c)
  t102 = (v4322 >> 0x20)
  t103 = (v4324 >> (zext<64>(extract<7:0>(v4315)) & 0x3f))
  t104 = (v4342 ^ v4340)
  t105 = (v4346 * v4340)
  t106 = (v4357 >> 0x3c)
  t107 = (v4366 >> 0x20)
  t108 = (v4368 >> (zext<64>(extract<7:0>(v4359)) & 0x3f))
  t109 = (v4331 ^ v4309)
  t110 = (v4382 * v4298)
  t111 = (v4375 ^ v4353)
  t112 = (v4393 * v4340)
  t113 = (v4406 ^ v4404)
  t114 = (v4410 * v4404)
  t115 = (v4421 >> 0x3c)
  t116 = (v4430 >> 0x20)
  t117 = (v4432 >> (zext<64>(extract<7:0>(v4423)) & 0x3f))
  t118 = (v4439 ^ v4417)
  t119 = (v4446 * v4404)
  t120 = (v4179 ^ v4283)
  t121 = (v4294 ^ v4283)
  t122 = (v4389 ^ v4283)
  t123 = (v4453 ^ v4400)
  t124 = (v4512 ^ v4505)
  t125 = concat(0x0, ((v4526 == 1) ? 0x1 : 0x0))
  t126 = concat(0x0, ((v4559 == 0) ? 0x1 : 0x0))
  t127 = concat(0x0, ((v4559 == 1) ? 0x1 : 0x0))
  t128 = concat(0x0, ((v4587 == 0) ? 0x1 : 0x0))
  t129 = concat(extract<63:8>(v4491), ((v4587 == 1) ? 0x1 : 0x0))
  t130 = concat(0x0, ((v4615 == 0) ? 0x1 : 0x0))
  t131 = concat(extract<63:8>(v4484), ((v4615 == 1) ? 0x1 : 0x0))
  t132 = (v4643 ^ v4628)
  t133 = (v4645 * v4628)
  t134 = (v4656 >> 0x3c)
  t135 = (v4665 >> 0x20)
  t136 = (v4667 >> (zext<64>(extract<7:0>(v4658)) & 0x3f))
  t137 = (v4674 ^ v4652)
  t138 = (v4681 * v4628)
  t139 = (v4688 ^ v4400)
  t140 = (v4630 ^ v4699)
  t141 = (v4701 * v4699)
  t142 = (v4712 >> 0x3c)
  t143 = (v4721 >> 0x20)
  t144 = (v4723 >> (zext<64>(extract<7:0>(v4714)) & 0x3f))
  t145 = (v4737 ^ v4692)
  t146 = (v4730 ^ v4708)
  t147 = (v4746 * v4699)
  t148 = (v4753 ^ v4400)
  t149 = (v4764 ^ v4757)
  t150 = (v4766 | v4739)
  t151 = (v4521 | v4773)
  t152 = concat(extract<63:8>(v4773), ((v4796 == 0) ? 0x1 : 0x0))
  t153 = (v4836 ^ v4834)
  t154 = (v4838 * v4834)
  t155 = (v4849 >> 0x3c)
  t156 = (v4858 >> 0x20)
  t157 = (v4860 >> (zext<64>(extract<7:0>(v4851)) & 0x3f))
  t158 = (v4876 ^ v4874)
  t159 = (v4878 * v4874)
  t160 = (v4889 >> 0x3c)
  t161 = (v4898 >> 0x20)
  t162 = (v4900 >> (zext<64>(extract<7:0>(v4891)) & 0x3f))
  t163 = (v4867 ^ v4845)
  t164 = (v4914 * v4834)
  t165 = (v4907 ^ v4885)
  t166 = (v4925 * v4874)
  t167 = (v4932 ^ v4921)
  t168 = concat(extract<63:8>(v4283), ((v4973 == 1) ? 0x1 : 0x0))
  t169 = (v4983 ^ v4981)
  t170 = (v4985 * v4981)
  t171 = (v4996 >> 0x3c)
  t172 = (v5005 >> 0x20)
  t173 = (v5007 >> (zext<64>(extract<7:0>(v4998)) & 0x3f))
  t174 = (v5014 ^ v4992)
  t175 = (v5021 * v4981)
  t176 = (v5028 ^ v4921)
  t177 = concat(0x7ad94b4c1c2fc2, ((v5047 == 1) ? 0x1 : 0x0))
  t178 = (v5057 ^ v5055)
  t179 = (v5070 * v5055)
  t180 = (v5081 >> 0x3c)
  t181 = (v5090 >> 0x20)
  t182 = (v5092 >> (zext<64>(extract<7:0>(v5083)) & 0x3f))
  t183 = (v5099 ^ v5077)
  t184 = (v5106 * v5055)
  t185 = (v5113 ^ v4921)
  t186 = concat(extract<63:8>(v5117), ((v5132 == 1) ? 0x1 : 0x0))
  t187 = concat(0x7ad94b4c1c2fc2, (((v5047 == 1) ? 0x1 : 0x0) & ((v4973 == 1) ? 0x1 : 0x0)))
  t188 = concat(0x7ad94b4c1c2fc2, ((((v5047 == 1) ? 0x1 : 0x0) & ((v4973 == 1) ? 0x1 : 0x0)) & ((v5132 == 1) ? 0x1 : 0x0)))
  t189 = zext<?>(v5184)
  t190 = (v5314 | v3513)
  t191 = (v5334 | v3622)
  t192 = (v5402 * v5395)
  t193 = (v5408 + v5404)
  t194 = (v5418 * v5395)
  t195 = (v5424 + v5420)
  t196 = (v5434 * v5395)
  t197 = (v5440 + v5436)
  t198 = (v5450 * v5395)
  t199 = (v5456 + v5452)
  t200 = (v5442 * v2403)
  t201 = (v5458 * v2049)
  t202 = (v5541 * v5543)
  t203 = (v5545 + v2390)
  t204 = (v5568 - v5570)
  t205 = (v5742 ^ v5740)
  t206 = (v5744 * v5740)
  t207 = (v5755 >> 0x3c)
  t208 = (v5764 >> 0x20)
  t209 = (v5766 >> (zext<64>(extract<7:0>(v5757)) & 0x3f))
  t210 = (v5773 ^ v5751)
  t211 = (v5791 ^ v5789)
  t212 = (v5793 * v5789)
  t213 = (v5804 >> 0x3c)
  t214 = (v5813 >> 0x20)
  t215 = (v5815 >> (zext<64>(extract<7:0>(v5806)) & 0x3f))
  t216 = (v5787 * v5740)
  t217 = (v5829 ^ v3475)
  t218 = (v5822 ^ v5800)
  t219 = (v5851 * v5789)
  t220 = (v5858 ^ v3820)
  t221 = (v5869 + v5833)
  t222 = (v5871 * v5543)
  t223 = (v5883 - v5879)
  t224 = (v5905 - v5897)
  t225 = (v5915 + v5907)
  t226 = (v5957 ^ v5955)
  t227 = (v5959 * v5955)
  t228 = (v5970 >> 0x3c)
  t229 = (v5979 >> 0x20)
  t230 = (v5981 >> (zext<64>(extract<7:0>(v5972)) & 0x3f))
  t231 = (v5988 ^ v5966)
  t232 = (v6003 * v5955)
  t233 = (v6010 ^ v4283)
  t234 = (v6021 - v5995)
  t235 = (v6037 - v5995)
  t236 = (v6055 + v6047)
  t237 = (v6067 ^ v6065)
  t238 = (v6069 * v6065)
  t239 = (v6080 >> 0x3c)
  t240 = (v6089 >> 0x20)
  t241 = (v6091 >> (zext<64>(extract<7:0>(v6082)) & 0x3f))
  t242 = (v6098 ^ v6076)
  t243 = (v6105 * v6065)
  t244 = (v6112 ^ v4921)
  t245 = (v6139 - v5995)
  t246 = (v6165 - v6131)
  t247 = (v6187 + v6179)
  t248 = (v6131 + v5644)
  t249 = (v6213 + v6205)
  t250 = (v6263 * v5657)
  t251 = (v6269 * v3795)
  t252 = (v6289 * v5657)
  t253 = (v6291 - v6281)
  t254 = (v6307 * v5657)
  t255 = (v6309 - v6281)
  t256 = (v5657 - v6281)
  t257 = concat(0x0, ((v6487 == 1) ? 0x1 : 0x0))
  t258 = zext<?>(v6491)
  t259 = zext<?>(v6494)
  t260 = zext<?>(v6502)
  t261 = zext<?>(v6505)
  t262 = zext<?>(v6513)
  t263 = zext<?>(v6516)
  t264 = zext<?>(v6524)
  t265 = zext<?>(v6527)
  t266 = zext<?>(v6535)
  t267 = (v6601 * v6603)
  t268 = (v6609 * v6605)
  t269 = (v6611 + v6603)
  t270 = (v6623 * v6603)
  t271 = (v6629 * v6605)
  t272 = (v6625 + v6631)
  t273 = (v6709 * v6599)
  t274 = (v6717 + v6707)
  t275 = -(v6721)
  t276 = (v6805 - v6721)
  t277 = (v6902 + v6894)
  t278 = (v6939 * v6941)
  t279 = (v6949 * v6941)
  t280 = (v6962 * v6960)
  t281 = (v6964 + v6943)
  t282 = (v6956 * v6937)
  t283 = (v6980 * v6941)
  t284 = (v6982 * v6960)
  t285 = (v6984 + v6976)
  t286 = (v6988 + v6976)
  t287 = concat(extract<63:8>(v7090), ((v5047 == 1) ? 0x1 : 0x0))
  t288 = concat(extract<63:8>(v7090), (((v5047 == 1) ? 0x1 : 0x0) & ((v5132 == 1) ? 0x1 : 0x0)))
  t289 = concat(extract<63:8>(v7090), ((((v5047 == 1) ? 0x1 : 0x0) & ((v5132 == 1) ? 0x1 : 0x0)) & ((v4973 == 1) ? 0x1 : 0x0)))
  t290 = zext<?>(v7144)
  t291 = zext<?>(v7147)
  t292 = (v7221 - v7223)
  t293 = (v5862 - v7239)
  t294 = (v7255 + v7247)
  t295 = (v7279 - v7271)
  t296 = (v6014 - v7271)
  t297 = (v7309 + v7301)
  t298 = (v7333 - v7325)
  t299 = (v6116 - v7271)
  t300 = (v7379 + v7371)
  t301 = (v7325 + v5644)
  t302 = (v7409 + v7401)
  t303 = (v7438 * v3795)
  t304 = (v7444 + v7440)
  t305 = (v7458 + v7466)
  t306 = (v7482 + v7474)
  t307 = (v7496 + v7466)
  t308 = (v7548 + v7540)
  t309 = (v7550 + v6227)
  t310 = extract<63:56>(v2048)
  t311 = extract<55:48>(v2048)
  t312 = extract<47:40>(v2048)
  t313 = extract<39:32>(v2048)
  t314 = extract<31:24>(v2048)
  t315 = extract<23:16>(v2048)
  t316 = extract<15:8>(v2048)
  t317 = extract<63:56>(v2050)
  t318 = extract<55:48>(v2050)
  t319 = extract<47:40>(v2050)
  t320 = extract<39:32>(v2050)
  t321 = extract<31:24>(v2050)
  t322 = extract<23:16>(v2050)
  t323 = extract<15:8>(v2050)
  t324 = extract<63:56>(v2054)
  t325 = extract<55:48>(v2054)
  t326 = extract<47:40>(v2054)
  t327 = extract<39:32>(v2054)
  t328 = extract<31:24>(v2054)
  t329 = extract<23:16>(v2054)
  t330 = extract<15:8>(v2054)
  t331 = extract<63:56>(v2058)
  t332 = extract<55:48>(v2058)
  t333 = extract<47:40>(v2058)
  t334 = extract<39:32>(v2058)
  t335 = extract<31:24>(v2058)
  t336 = extract<23:16>(v2058)
  t337 = extract<15:8>(v2058)
  t338 = extract<63:56>(v2056)
  t339 = extract<55:48>(v2056)
  t340 = extract<47:40>(v2056)
  t341 = extract<39:32>(v2056)
  t342 = extract<31:24>(v2056)
  t343 = extract<23:16>(v2056)
  t344 = extract<15:8>(v2056)
  t345 = extract<63:56>(v2051)
  t346 = extract<55:48>(v2051)
  t347 = extract<47:40>(v2051)
  t348 = extract<39:32>(v2051)
  t349 = extract<31:24>(v2051)
  t350 = extract<23:16>(v2051)
  t351 = extract<15:8>(v2051)
  t352 = extract<63:56>(v2053)
  t353 = extract<55:48>(v2053)
  t354 = extract<47:40>(v2053)
  t355 = extract<39:32>(v2053)
  t356 = extract<31:24>(v2053)
  t357 = extract<23:16>(v2053)
  t358 = extract<15:8>(v2053)
  t359 = extract<63:56>(v2055)
  t360 = extract<55:48>(v2055)
  t361 = extract<47:40>(v2055)
  t362 = extract<39:32>(v2055)
  t363 = extract<31:24>(v2055)
  t364 = extract<23:16>(v2055)
  t365 = extract<15:8>(v2055)
  t366 = extract<63:56>(v2057)
  t367 = extract<55:48>(v2057)
  t368 = extract<47:40>(v2057)
  t369 = extract<39:32>(v2057)
  t370 = extract<31:24>(v2057)
  t371 = extract<23:16>(v2057)
  t372 = extract<15:8>(v2057)
  t373 = extract<63:56>(v2403)
  t374 = extract<55:48>(v2403)
  t375 = extract<47:40>(v2403)
  t376 = extract<39:32>(v2403)
  t377 = extract<31:24>(v2403)
  t378 = extract<23:16>(v2403)
  t379 = extract<15:8>(v2403)
  t380 = extract<63:56>(v2059)
  t381 = extract<55:48>(v2059)
  t382 = extract<47:40>(v2059)
  t383 = extract<39:32>(v2059)
  t384 = extract<31:24>(v2059)
  t385 = extract<23:16>(v2059)
  t386 = extract<15:8>(v2059)
  t387 = extract<63:56>(v2049)
  t388 = extract<55:48>(v2049)
  t389 = extract<47:40>(v2049)
  t390 = extract<39:32>(v2049)
  t391 = extract<31:24>(v2049)
  t392 = extract<23:16>(v2049)
  t393 = extract<15:8>(v2049)
  t394 = extract<63:56>(v3437)
  t395 = extract<55:48>(v3437)
  t396 = extract<47:40>(v3437)
  t397 = extract<39:32>(v3437)
  t398 = extract<31:24>(v3437)
  t399 = extract<23:16>(v3437)
  t400 = extract<15:8>(v3437)
  t401 = extract<63:56>(v3475)
  t402 = extract<55:48>(v3475)
  t403 = extract<47:40>(v3475)
  t404 = extract<39:32>(v3475)
  t405 = extract<31:24>(v3475)
  t406 = extract<23:16>(v3475)
  t407 = extract<15:8>(v3475)
  t408 = (v3702 - v3709)
  t409 = (extract<31:0>(v3748) & extract<31:0>(v3649))
  t410 = extract<63:56>(v3795)
  t411 = extract<55:48>(v3795)
  t412 = extract<47:40>(v3795)
  t413 = extract<39:32>(v3795)
  t414 = extract<31:24>(v3794)
  t415 = extract<23:16>(v3794)
  t416 = extract<15:8>(v3794)
  t417 = extract<63:56>(v3750)
  t418 = extract<55:48>(v3750)
  t419 = extract<47:40>(v3750)
  t420 = extract<39:32>(v3750)
  t421 = extract<31:24>(v3750)
  t422 = extract<23:16>(v3750)
  t423 = extract<15:8>(v3750)
  t424 = extract<63:56>(v3820)
  t425 = extract<55:48>(v3820)
  t426 = extract<47:40>(v3820)
  t427 = extract<39:32>(v3820)
  t428 = extract<31:24>(v3820)
  t429 = extract<23:16>(v3820)
  t430 = extract<15:8>(v3820)
  t431 = extract<63:56>(v4117)
  t432 = extract<55:48>(v4117)
  t433 = extract<47:40>(v4117)
  t434 = extract<39:32>(v4117)
  t435 = extract<31:24>(v4117)
  t436 = extract<23:16>(v4117)
  t437 = extract<15:8>(v4117)
  t438 = extract<63:56>(v4283)
  t439 = extract<55:48>(v4283)
  t440 = extract<47:40>(v4283)
  t441 = extract<39:32>(v4283)
  t442 = extract<31:24>(v4283)
  t443 = extract<23:16>(v4283)
  t444 = extract<15:8>(v4283)
  t445 = ((v4526 == 1) ? 0x1 : 0x0)
  t446 = extract<31:0>(v4528)
  t447 = (v4498 - v4537)
  t448 = ((v4559 == 0) ? 0x1 : 0x0)
  t449 = extract<31:0>(v4561)
  t450 = (v4491 - v4572)
  t451 = ((v4587 == 0) ? 0x1 : 0x0)
  t452 = extract<31:0>(v4589)
  t453 = (v4484 - v4600)
  t454 = ((v4615 == 0) ? 0x1 : 0x0)
  t455 = extract<31:0>(v4617)
  t456 = extract<63:56>(v4408)
  t457 = extract<55:48>(v4408)
  t458 = extract<47:40>(v4408)
  t459 = extract<39:32>(v4408)
  t460 = extract<31:24>(v4408)
  t461 = extract<23:16>(v4408)
  t462 = extract<15:8>(v4408)
  t463 = extract<63:56>(v4773)
  t464 = extract<55:48>(v4773)
  t465 = extract<47:40>(v4773)
  t466 = extract<39:32>(v4773)
  t467 = extract<31:24>(v4773)
  t468 = extract<23:16>(v4773)
  t469 = extract<15:8>(v4773)
  t470 = (v4958 - v4965)
  t471 = ((v4973 == 1) ? 0x1 : 0x0)
  t472 = (v5032 - v5039)
  t473 = ((v5047 == 1) ? 0x1 : 0x0)
  t474 = extract<63:56>(v4832)
  t475 = extract<55:48>(v4832)
  t476 = extract<47:40>(v4832)
  t477 = extract<39:32>(v4832)
  t478 = extract<31:24>(v4832)
  t479 = extract<23:16>(v4832)
  t480 = extract<15:8>(v4832)
  t481 = (v5117 - v5124)
  t482 = ((v5132 == 1) ? 0x1 : 0x0)
  t483 = ((((v5047 == 1) ? 0x1 : 0x0) & ((v4973 == 1) ? 0x1 : 0x0)) & ((v5132 == 1) ? 0x1 : 0x0))
  t484 = zext<?>(v5183)
  t485 = extract<63:56>(v5341)
  t486 = extract<55:48>(v5341)
  t487 = extract<47:40>(v5341)
  t488 = extract<39:32>(v5341)
  t489 = extract<31:24>(v5341)
  t490 = extract<23:16>(v5341)
  t491 = extract<15:8>(v5341)
  t492 = extract<63:56>(v5466)
  t493 = extract<55:48>(v5466)
  t494 = extract<47:40>(v5466)
  t495 = extract<39:32>(v5466)
  t496 = extract<31:24>(v5466)
  t497 = extract<23:16>(v5466)
  t498 = extract<15:8>(v5466)
  t499 = extract<63:56>(v5511)
  t500 = extract<55:48>(v5511)
  t501 = extract<47:40>(v5511)
  t502 = extract<39:32>(v5511)
  t503 = extract<31:24>(v5511)
  t504 = extract<23:16>(v5511)
  t505 = extract<15:8>(v5511)
  t506 = extract<63:56>(v5526)
  t507 = extract<55:48>(v5526)
  t508 = extract<47:40>(v5526)
  t509 = extract<39:32>(v5526)
  t510 = extract<31:24>(v5526)
  t511 = extract<23:16>(v5526)
  t512 = extract<15:8>(v5526)
  t513 = extract<63:56>(v5549)
  t514 = extract<55:48>(v5549)
  t515 = extract<47:40>(v5549)
  t516 = extract<39:32>(v5549)
  t517 = extract<31:24>(v5549)
  t518 = extract<23:16>(v5549)
  t519 = extract<15:8>(v5549)
  t520 = extract<63:56>(v5659)
  t521 = extract<55:48>(v5659)
  t522 = extract<47:40>(v5659)
  t523 = extract<39:32>(v5659)
  t524 = extract<31:24>(v5659)
  t525 = extract<23:16>(v5659)
  t526 = extract<15:8>(v5659)
  t527 = extract<63:56>(v5833)
  t528 = extract<55:48>(v5833)
  t529 = extract<47:40>(v5833)
  t530 = extract<39:32>(v5833)
  t531 = extract<31:24>(v5833)
  t532 = extract<23:16>(v5833)
  t533 = extract<15:8>(v5833)
  t534 = extract<63:56>(v6227)
  t535 = extract<55:48>(v6227)
  t536 = extract<47:40>(v6227)
  t537 = extract<39:32>(v6227)
  t538 = extract<31:24>(v6227)
  t539 = extract<23:16>(v6227)
  t540 = extract<15:8>(v6227)
  t541 = extract<63:56>(v6420)
  t542 = extract<55:48>(v6420)
  t543 = extract<47:40>(v6420)
  t544 = extract<39:32>(v6420)
  t545 = extract<31:24>(v6420)
  t546 = extract<23:16>(v6420)
  t547 = extract<15:8>(v6420)
  t548 = extract<63:56>(v6450)
  t549 = extract<55:48>(v6450)
  t550 = extract<47:40>(v6450)
  t551 = extract<39:32>(v6450)
  t552 = extract<31:24>(v6450)
  t553 = extract<23:16>(v6450)
  t554 = extract<15:8>(v6450)
  t555 = (v6491 & extract<31:0>(v6489))
  t556 = (v6502 | 0x1)
  t557 = (v6513 | v6505)
  t558 = (v6524 | v6516)
  t559 = (v6527 | v6494)
  t560 = extract<63:56>(v6680)
  t561 = extract<55:48>(v6680)
  t562 = extract<47:40>(v6680)
  t563 = extract<39:32>(v6680)
  t564 = extract<31:24>(v6680)
  t565 = extract<23:16>(v6680)
  t566 = extract<15:8>(v6680)
  t567 = extract<63:56>(v6918)
  t568 = extract<55:48>(v6918)
  t569 = extract<47:40>(v6918)
  t570 = extract<39:32>(v6918)
  t571 = extract<31:24>(v6918)
  t572 = extract<23:16>(v6918)
  t573 = extract<15:8>(v6918)
  t574 = extract<63:56>(v7045)
  t575 = extract<55:48>(v7045)
  t576 = extract<47:40>(v7045)
  t577 = extract<39:32>(v7045)
  t578 = extract<31:24>(v7045)
  t579 = extract<23:16>(v7045)
  t580 = extract<15:8>(v7045)
  t581 = extract<63:56>(v7090)
  t582 = extract<55:48>(v7090)
  t583 = extract<47:40>(v7090)
  t584 = extract<39:32>(v7090)
  t585 = extract<31:24>(v7090)
  t586 = extract<23:16>(v7090)
  t587 = extract<15:8>(v7090)
  t588 = ((((v5047 == 1) ? 0x1 : 0x0) & ((v5132 == 1) ? 0x1 : 0x0)) & ((v4973 == 1) ? 0x1 : 0x0))
  t589 = zext<?>(v7143)
  t590 = (v7144 | 0x1c2fc249)
  t591 = extract<63:56>(v7208)
  t592 = extract<55:48>(v7208)
  t593 = extract<47:40>(v7208)
  t594 = extract<39:32>(v7208)
  t595 = extract<31:24>(v7208)
  t596 = extract<23:16>(v7208)
  t597 = extract<15:8>(v7208)
  t598 = extract<63:56>(v7419)
  t599 = extract<55:48>(v7419)
  t600 = extract<47:40>(v7419)
  t601 = extract<39:32>(v7419)
  t602 = extract<31:24>(v7419)
  t603 = extract<23:16>(v7419)
  t604 = extract<15:8>(v7419)
  t605 = extract<7:0>(v7624)
  t606 = (0x2 * extract<7:0>(v7624))
  t607 = (0x3 * extract<7:0>(v7624))
  t608 = (0x4 * extract<7:0>(v7624))
  t609 = (0x5 * extract<7:0>(v7624))
  t610 = (0x6 * extract<7:0>(v7624))
  t611 = (0x7 * extract<7:0>(v7624))
  t612 = (0x8 * extract<7:0>(v7624))
  t613 = (0x9 * extract<7:0>(v7624))
  t614 = (0xa * extract<7:0>(v7624))
  t615 = (0xb * extract<7:0>(v7624))
  t616 = (0xc * extract<7:0>(v7624))
  t617 = (0xd * extract<7:0>(v7624))
  t618 = (0xe * extract<7:0>(v7624))
  t619 = (0xf * extract<7:0>(v7624))
  t620 = (0x10 * extract<7:0>(v7624))
  t621 = (0x11 * extract<7:0>(v7624))
  t622 = (0x12 * extract<7:0>(v7624))
  t623 = (0x13 * extract<7:0>(v7624))
  t624 = (0x14 * extract<7:0>(v7624))
  t625 = (0x15 * extract<7:0>(v7624))
  t626 = (0x16 * extract<7:0>(v7624))
  t627 = (0x17 * extract<7:0>(v7624))
  t628 = (0x18 * extract<7:0>(v7624))
  t629 = (0x19 * extract<7:0>(v7624))
  t630 = (0x1a * extract<7:0>(v7624))
  t631 = (0x1b * extract<7:0>(v7624))
  t632 = (0x1c * extract<7:0>(v7624))
  t633 = (0x1d * extract<7:0>(v7624))
  t634 = (0x1e * extract<7:0>(v7624))
  t635 = (0x1f * extract<7:0>(v7624))
  t636 = (0x20 * extract<7:0>(v7624))
  t637 = (0x21 * extract<7:0>(v7624))
  t638 = (0x22 * extract<7:0>(v7624))
  t639 = (0x23 * extract<7:0>(v7624))
  t640 = (0x24 * extract<7:0>(v7624))
  t641 = (0x25 * extract<7:0>(v7624))
  t642 = (0x26 * extract<7:0>(v7624))
  t643 = (0x27 * extract<7:0>(v7624))
  t644 = (0x28 * extract<7:0>(v7624))
  t645 = (0x29 * extract<7:0>(v7624))
  t646 = (0x2a * extract<7:0>(v7624))
  t647 = (0x2b * extract<7:0>(v7624))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142522ddd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141cec06b: mov rbp, rsp
    rbp = v2770;

    // 0x141cec075: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141cec084: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x141cec0c5: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141cec0eb: add rdi, rcx
    rdi = v2878;

    // 0x141cec0f7: mov r10, rsi
    r10 = v2876;

    // 0x141cec10b: mov rbx, rsi
    rbx = v2876;

    // 0x141cec10e: mov r15, rsi
    r15 = v2876;

    // 0x141cec11f: mov r9, r8
    r9 = v2944;

    // 0x141cec126: add r9, rdx
    r9 = v2940;

    // 0x141cec130: mov rcx, r11
    rcx = v2994;

    // 0x141cec137: add rcx, r9
    rcx = v2986;

    // 0x141cec14a: mov r13, rsi
    r13 = v3024;

    // 0x141cec157: mov r14, rcx
    r14 = v3007;

    // 0x141cec15d: mov rsi, rcx
    rsi = v3007;

    // 0x141cec160: add rcx, rdi
    rcx = v3033;

    // 0x141cec163: add r14, r14
    r14 = v3037;

    // 0x141cec166: mov rdi, rcx
    rdi = v3046;

    // 0x141cec169: sub rcx, r14
    rcx = v3046;

    // 0x141cec17a: add rbx, r10
    rbx = v3072;

    // 0x141cec181: add r11, rbx
    r11 = v3080;

    // 0x141cec188: mov r10, r15
    r10 = v2950;

    // 0x141cec196: add r10, r8
    r10 = v3103;

    // 0x141cec199: add r10, r11
    r10 = v3095;

    // 0x141cec1ac: mov r11, r13
    r11 = v3031;

    // 0x141cec1cd: mov r9, rbx
    r9 = v3200;

    // 0x141cec1e2: mov r8, r13
    r8 = v3031;

    // 0x141cec224: mov r11, qword ptr [rbp - 0x28]
    r11 = v2805;

    // 0x141cec22b: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141cec247: mov rsi, rcx
    rsi = v3367;

    // 0x141cec24a: mov r8, rcx
    r8 = v3367;

    // 0x141cec24d: xor rsi, rdx
    rsi = t1;

    // 0x141cec250: imul rsi, rdx
    rsi = t2;

    // 0x141cec254: mov rcx, rsi
    rcx = v3395;

    // 0x141cec257: shr rcx, 0x3c
    rcx = t3;

    // 0x141cec25b: mov rdi, rsi
    rdi = v3395;

    // 0x141cec25e: shr rdi, 0x20
    rdi = t4;

    // 0x141cec262: shr rdi, cl
    rdi = t5;

    // 0x141cec265: xor rdi, rsi
    rdi = t6;

    // 0x141cec268: mov r9, rdi
    r9 = v3424;

    // 0x141cec275: mov rdi, r8
    rdi = v3386;

    // 0x141cec278: mov r10, r8
    r10 = v3386;

    // 0x141cec27b: xor rdi, rsi
    rdi = t7;

    // 0x141cec27e: imul rdi, rsi
    rdi = t8;

    // 0x141cec282: mov rcx, rdi
    rcx = v3446;

    // 0x141cec285: shr rcx, 0x3c
    rcx = t9;

    // 0x141cec289: mov r8, rdi
    r8 = v3446;

    // 0x141cec28c: shr r8, 0x20
    r8 = t10;

    // 0x141cec290: shr r8, cl
    r8 = t11;

    // 0x141cec293: imul r9, rdx
    r9 = t12;

    // 0x141cec297: xor r8, rdi
    r8 = t13;

    // 0x141cec29a: imul r8, rsi
    r8 = t14;

    // 0x141cec29e: xor r8, r9
    r8 = t15;

    // 0x141cec2ad: xor rsi, r8
    rsi = t16;

    // 0x141cec2b0: setne cl
    rcx = t17;

    // 0x141cec2c1: mov rdi, r10
    rdi = v3437;

    // 0x141cec2c8: xor rdi, rdx
    rdi = t18;

    // 0x141cec2cb: imul rdi, rdx
    rdi = t19;

    // 0x141cec2cf: mov rcx, rdi
    rcx = v3548;

    // 0x141cec2d2: shr rcx, 0x3c
    rcx = t20;

    // 0x141cec2d6: mov r8, rdi
    r8 = v3548;

    // 0x141cec2d9: shr r8, 0x20
    r8 = t21;

    // 0x141cec2dd: shr r8, cl
    r8 = t22;

    // 0x141cec2e0: xor r8, rdi
    r8 = t23;

    // 0x141cec2e3: imul r8, rdx
    r8 = t24;

    // 0x141cec2e7: xor r8, r9
    r8 = t25;

    // 0x141cec2fa: xor rcx, r8
    rcx = t26;

    // 0x141cec2fd: setne dl
    rdx = t27;

    // 0x141cec306: or rcx, rsi
    rcx = t28;

    // 0x141cec309: sete dl
    rdx = t29;

    // 0x141cec316: mov rdi, r10
    rdi = v3437;

    // 0x141cec319: xor rdi, rsi
    rdi = t30;

    // 0x141cec31c: imul rdi, rsi
    rdi = t31;

    // 0x141cec320: mov rcx, rdi
    rcx = v3662;

    // 0x141cec323: shr rcx, 0x3c
    rcx = t32;

    // 0x141cec327: mov r8, rdi
    r8 = v3662;

    // 0x141cec32a: shr r8, 0x20
    r8 = t33;

    // 0x141cec32e: shr r8, cl
    r8 = t34;

    // 0x141cec331: xor r8, rdi
    r8 = t35;

    // 0x141cec334: imul r8, rsi
    r8 = t36;

    // 0x141cec338: xor r8, r9
    r8 = t37;

    // 0x141cec34c: setne dil
    rdi = t38;

    // 0x141cec354: sete sil
    rsi = t39;

    // 0x141cec358: mov r8, rsi
    r8 = v3746;

    // 0x141cec35b: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x141cec360: mov r14, r12
    r14 = v2673;

    // 0x141cec36d: mov rdi, r9
    rdi = v3750;

    // 0x141cec370: xor rdi, rsi
    rdi = t40;

    // 0x141cec373: imul rdi, rsi
    rdi = t41;

    // 0x141cec377: mov rcx, rdi
    rcx = v3765;

    // 0x141cec37a: shr rcx, 0x3c
    rcx = t42;

    // 0x141cec37e: mov r10, rdi
    r10 = v3765;

    // 0x141cec381: shr r10, 0x20
    r10 = t43;

    // 0x141cec385: shr r10, cl
    r10 = t44;

    // 0x141cec388: and r8d, edx
    r8 = t45;

    // 0x141cec38f: xor r10, rdi
    r10 = t46;

    // 0x141cec392: imul r10, rsi
    r10 = t47;

    // 0x141cec3a0: mov rdi, r9
    rdi = v3750;

    // 0x141cec3a3: xor rdi, rsi
    rdi = t48;

    // 0x141cec3a6: imul rdi, rsi
    rdi = t49;

    // 0x141cec3aa: mov rcx, rdi
    rcx = v3835;

    // 0x141cec3ad: shr rcx, 0x3c
    rcx = t50;

    // 0x141cec3b1: mov rdx, rdi
    rdx = v3835;

    // 0x141cec3b4: shr rdx, 0x20
    rdx = t51;

    // 0x141cec3b8: shr rdx, cl
    rdx = t52;

    // 0x141cec3bb: xor rdx, rdi
    rdx = t53;

    // 0x141cec3be: imul rdx, rsi
    rdx = t54;

    // 0x141cec3c2: xor rdx, r10
    rdx = t55;

    // 0x141cec3cf: mov rdi, r9
    rdi = v3750;

    // 0x141cec3d9: xor rdi, rsi
    rdi = t56;

    // 0x141cec3dc: imul rdi, rsi
    rdi = t57;

    // 0x141cec3e0: mov rcx, rdi
    rcx = v3904;

    // 0x141cec3e3: shr rcx, 0x3c
    rcx = t58;

    // 0x141cec3e7: mov r8, rdi
    r8 = v3904;

    // 0x141cec3ea: shr r8, 0x20
    r8 = t59;

    // 0x141cec3ee: shr r8, cl
    r8 = t60;

    // 0x141cec3fb: xor rcx, rdx
    rcx = t61;

    // 0x141cec3fe: xor r8, rdi
    r8 = t62;

    // 0x141cec401: imul r8, rsi
    r8 = t63;

    // 0x141cec40c: xor r8, r10
    r8 = t64;

    // 0x141cec419: xor rdx, r8
    rdx = t65;

    // 0x141cec41c: or rdx, rcx
    rdx = t66;

    // 0x141cec429: mov rdi, r9
    rdi = v3750;

    // 0x141cec42c: xor rdi, rsi
    rdi = t67;

    // 0x141cec42f: imul rdi, rsi
    rdi = t68;

    // 0x141cec433: mov rcx, rdi
    rcx = v3998;

    // 0x141cec436: shr rcx, 0x3c
    rcx = t69;

    // 0x141cec43a: mov r8, rdi
    r8 = v3998;

    // 0x141cec43d: shr r8, 0x20
    r8 = t70;

    // 0x141cec441: shr r8, cl
    r8 = t71;

    // 0x141cec444: xor r8, rdi
    r8 = t72;

    // 0x141cec447: imul r8, rsi
    r8 = t73;

    // 0x141cec44b: xor r8, r10
    r8 = t74;

    // 0x141cec458: xor rcx, r8
    rcx = t75;

    // 0x141cec45d: mov r12, r11
    r12 = v3357;

    // 0x141cec466: or rcx, rdx
    rcx = t76;

    // 0x141cec46e: sete cl
    rcx = t77;

    // 0x141cec489: mov rax, qword ptr [r14 + 0x120]
    rax = v2057;

    // 0x141cec490: mov r15, r14
    r15 = v3752;

    // 0x141cec4a4: mov rdi, rax
    rdi = v4117;

    // 0x141cec4a7: xor rdi, rdx
    rdi = t78;

    // 0x141cec4aa: imul rdi, rdx
    rdi = t79;

    // 0x141cec4ae: mov rcx, rdi
    rcx = v4143;

    // 0x141cec4b1: shr rcx, 0x3c
    rcx = t80;

    // 0x141cec4b5: mov rsi, rdi
    rsi = v4143;

    // 0x141cec4b8: shr rsi, 0x20
    rsi = t81;

    // 0x141cec4bc: shr rsi, cl
    rsi = t82;

    // 0x141cec4bf: xor rsi, rdi
    rsi = t83;

    // 0x141cec4c2: imul rsi, rdx
    rsi = t84;

    // 0x141cec4d0: mov rdi, rax
    rdi = v4117;

    // 0x141cec4d3: xor rdi, rdx
    rdi = t85;

    // 0x141cec4d6: imul rdi, rdx
    rdi = t86;

    // 0x141cec4da: mov rcx, rdi
    rcx = v4194;

    // 0x141cec4dd: shr rcx, 0x3c
    rcx = t87;

    // 0x141cec4e1: mov r11, rdi
    r11 = v4194;

    // 0x141cec4e4: shr r11, 0x20
    r11 = t88;

    // 0x141cec4e8: shr r11, cl
    r11 = t89;

    // 0x141cec4eb: xor r11, rdi
    r11 = t90;

    // 0x141cec4f8: mov r8, rax
    r8 = v4117;

    // 0x141cec4fb: mov r9, rax
    r9 = v4117;

    // 0x141cec505: xor r8, rdi
    r8 = t91;

    // 0x141cec508: imul r8, rdi
    r8 = t92;

    // 0x141cec50c: mov rcx, r8
    rcx = v4254;

    // 0x141cec50f: shr rcx, 0x3c
    rcx = t93;

    // 0x141cec513: mov r10, r8
    r10 = v4254;

    // 0x141cec516: shr r10, 0x20
    r10 = t94;

    // 0x141cec51a: shr r10, cl
    r10 = t95;

    // 0x141cec51d: imul r11, rdx
    r11 = t96;

    // 0x141cec521: xor r10, r8
    r10 = t97;

    // 0x141cec524: imul r10, rdi
    r10 = t98;

    // 0x141cec532: mov r8, r9
    r8 = v4234;

    // 0x141cec535: xor r8, rax
    r8 = t99;

    // 0x141cec538: imul r8, rax
    r8 = t100;

    // 0x141cec53c: mov rcx, r8
    rcx = v4309;

    // 0x141cec53f: shr rcx, 0x3c
    rcx = t101;

    // 0x141cec543: mov r14, r8
    r14 = v4309;

    // 0x141cec546: shr r14, 0x20
    r14 = t102;

    // 0x141cec54a: shr r14, cl
    r14 = t103;

    // 0x141cec54d: mov rcx, qword ptr [r15 + 0xe8]
    rcx = v2051;

    // 0x141cec55e: mov rdi, rcx
    rdi = v4338;

    // 0x141cec561: mov r13, rcx
    r13 = v4338;

    // 0x141cec564: xor rdi, r15
    rdi = t104;

    // 0x141cec567: imul rdi, r15
    rdi = t105;

    // 0x141cec56b: mov rcx, rdi
    rcx = v4353;

    // 0x141cec56e: shr rcx, 0x3c
    rcx = t106;

    // 0x141cec572: mov rdx, rdi
    rdx = v4353;

    // 0x141cec575: shr rdx, 0x20
    rdx = t107;

    // 0x141cec579: shr rdx, cl
    rdx = t108;

    // 0x141cec57c: xor r14, r8
    r14 = t109;

    // 0x141cec57f: imul r14, rax
    r14 = t110;

    // 0x141cec583: xor rdx, rdi
    rdx = t111;

    // 0x141cec586: imul rdx, r15
    rdx = t112;

    // 0x141cec594: mov rdi, r13
    rdi = v4344;

    // 0x141cec597: mov r9, r13
    r9 = v4344;

    // 0x141cec59a: xor rdi, rax
    rdi = t113;

    // 0x141cec59d: imul rdi, rax
    rdi = t114;

    // 0x141cec5a1: mov rcx, rdi
    rcx = v4417;

    // 0x141cec5a4: shr rcx, 0x3c
    rcx = t115;

    // 0x141cec5a8: mov r15, rdi
    r15 = v4417;

    // 0x141cec5ab: shr r15, 0x20
    r15 = t116;

    // 0x141cec5af: shr r15, cl
    r15 = t117;

    // 0x141cec5b2: xor r15, rdi
    r15 = t118;

    // 0x141cec5b5: imul r15, rax
    r15 = t119;

    // 0x141cec5c8: xor rsi, r11
    rsi = t120;

    // 0x141cec5cb: xor r10, r11
    r10 = t121;

    // 0x141cec5ce: xor r14, r11
    r14 = t122;

    // 0x141cec5d1: xor r15, rdx
    r15 = t123;

    // 0x141cec5e0: xor r8, r15
    r8 = t124;

    // 0x141cec5e3: sete al
    rax = t125;

    // 0x141cec5fb: setne dil
    rdi = t126;

    // 0x141cec602: sete r13b
    r13 = t127;

    // 0x141cec615: setne al
    rax = t128;

    // 0x141cec61b: sete r10b
    r10 = t129;

    // 0x141cec62e: setne al
    rax = t130;

    // 0x141cec634: sete sil
    rsi = t131;

    // 0x141cec642: mov rax, r9
    rax = v4408;

    // 0x141cec64c: mov r15, r9
    r15 = v4408;

    // 0x141cec64f: xor r15, rdi
    r15 = t132;

    // 0x141cec652: imul r15, rdi
    r15 = t133;

    // 0x141cec656: mov rcx, r15
    rcx = v4652;

    // 0x141cec659: shr rcx, 0x3c
    rcx = t134;

    // 0x141cec65d: mov r14, r15
    r14 = v4652;

    // 0x141cec660: shr r14, 0x20
    r14 = t135;

    // 0x141cec664: shr r14, cl
    r14 = t136;

    // 0x141cec667: xor r14, r15
    r14 = t137;

    // 0x141cec66a: imul r14, rdi
    r14 = t138;

    // 0x141cec66e: xor r14, rdx
    r14 = t139;

    // 0x141cec67b: xor rax, rdi
    rax = t140;

    // 0x141cec67e: imul rax, rdi
    rax = t141;

    // 0x141cec682: mov rcx, rax
    rcx = v4708;

    // 0x141cec685: shr rcx, 0x3c
    rcx = t142;

    // 0x141cec689: mov r15, rax
    r15 = v4708;

    // 0x141cec68c: shr r15, 0x20
    r15 = t143;

    // 0x141cec690: shr r15, cl
    r15 = t144;

    // 0x141cec69d: xor rcx, r14
    rcx = t145;

    // 0x141cec6a0: xor r15, rax
    r15 = t146;

    // 0x141cec6a3: imul r15, rdi
    r15 = t147;

    // 0x141cec6a7: xor r15, rdx
    r15 = t148;

    // 0x141cec6b4: xor rax, r15
    rax = t149;

    // 0x141cec6b7: or rax, rcx
    rax = t150;

    // 0x141cec6c1: or r8, rax
    r8 = t151;

    // 0x141cec6c4: setne al
    rax = t152;

    // 0x141cec6d5: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3752;

    // 0x141cec6dc: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x141cec6ee: mov rdi, r15
    rdi = v4832;

    // 0x141cec6f1: xor rdi, rax
    rdi = t153;

    // 0x141cec6f4: imul rdi, rax
    rdi = t154;

    // 0x141cec6f8: mov rcx, rdi
    rcx = v4845;

    // 0x141cec6fb: shr rcx, 0x3c
    rcx = t155;

    // 0x141cec6ff: mov r14, rdi
    r14 = v4845;

    // 0x141cec702: shr r14, 0x20
    r14 = t156;

    // 0x141cec706: shr r14, cl
    r14 = t157;

    // 0x141cec713: mov r10, r15
    r10 = v4832;

    // 0x141cec716: xor r10, rdx
    r10 = t158;

    // 0x141cec719: imul r10, rdx
    r10 = t159;

    // 0x141cec71d: mov rcx, r10
    rcx = v4885;

    // 0x141cec720: shr rcx, 0x3c
    rcx = t160;

    // 0x141cec724: mov rbx, r10
    rbx = v4885;

    // 0x141cec727: shr rbx, 0x20
    rbx = t161;

    // 0x141cec72b: shr rbx, cl
    rbx = t162;

    // 0x141cec72e: xor r14, rdi
    r14 = t163;

    // 0x141cec731: imul r14, rax
    r14 = t164;

    // 0x141cec735: xor rbx, r10
    rbx = t165;

    // 0x141cec738: imul rbx, rdx
    rbx = t166;

    // 0x141cec73c: mov rax, qword ptr [rbp - 0x28]
    rax = v2805;

    // 0x141cec746: mov r8, qword ptr [rbp - 0x98]
    r8 = v3369;

    // 0x141cec753: xor rbx, r14
    rbx = t167;

    // 0x141cec763: sete r11b
    r11 = t168;

    // 0x141cec775: mov r10, r15
    r10 = v4832;

    // 0x141cec778: xor r10, rdx
    r10 = t169;

    // 0x141cec77b: imul r10, rdx
    r10 = t170;

    // 0x141cec77f: mov rcx, r10
    rcx = v4992;

    // 0x141cec782: shr rcx, 0x3c
    rcx = t171;

    // 0x141cec786: mov rbx, r10
    rbx = v4992;

    // 0x141cec789: shr rbx, 0x20
    rbx = t172;

    // 0x141cec78d: shr rbx, cl
    rbx = t173;

    // 0x141cec790: xor rbx, r10
    rbx = t174;

    // 0x141cec793: imul rbx, rdx
    rbx = t175;

    // 0x141cec797: xor rbx, r14
    rbx = t176;

    // 0x141cec7a7: sete al
    rax = t177;

    // 0x141cec7b7: mov r10, r15
    r10 = v4832;

    // 0x141cec7c1: xor r10, rdx
    r10 = t178;

    // 0x141cec7c4: imul r10, rdx
    r10 = t179;

    // 0x141cec7c8: mov rcx, r10
    rcx = v5077;

    // 0x141cec7cb: shr rcx, 0x3c
    rcx = t180;

    // 0x141cec7cf: mov rbx, r10
    rbx = v5077;

    // 0x141cec7d2: shr rbx, 0x20
    rbx = t181;

    // 0x141cec7d6: shr rbx, cl
    rbx = t182;

    // 0x141cec7d9: xor rbx, r10
    rbx = t183;

    // 0x141cec7dc: imul rbx, rdx
    rbx = t184;

    // 0x141cec7e0: xor rbx, r14
    rbx = t185;

    // 0x141cec7f0: sete bl
    rbx = t186;

    // 0x141cec804: or rcx, qword ptr [rbp - 0x10]
    rcx = v2844;

    // 0x141cec80c: and al, r11b
    rax = t187;

    // 0x141cec80f: and al, bl
    rax = t188;

    // 0x141cec811: movzx edx, al
    rdx = t189;

    // 0x141cec826: mov rsi, rdx
    rsi = v5187;

    // 0x141cec829: or rsi, rax
    rsi = v5205;

    // 0x141cec82c: or rcx, rdi
    rcx = v5160;

    // 0x141cec836: mov r11, qword ptr [rbp - 0x68]
    r11 = v4080;

    // 0x141cec83a: or rcx, r11
    rcx = v5227;

    // 0x141cec83d: or rcx, rsi
    rcx = v5247;

    // 0x141cec840: mov r9, rsi
    r9 = v5220;

    // 0x141cec84e: or rcx, r13
    rcx = v5254;

    // 0x141cec85b: imul rax, rcx
    rax = v5292;

    // 0x141cec86c: mov r10, rcx
    r10 = v5300;

    // 0x141cec873: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3733;

    // 0x141cec877: or rcx, rax
    rcx = v5312;

    // 0x141cec87a: mov rbx, rax
    rbx = v5310;

    // 0x141cec881: or rcx, qword ptr [rbp - 0x18]
    rcx = t190;

    // 0x141cec885: or rcx, qword ptr [rbp - 0x40]
    rcx = t191;

    // 0x141cec88d: mov rsi, rdi
    rsi = v5167;

    // 0x141cec890: or rsi, r11
    rsi = v5245;

    // 0x141cec893: or rsi, r9
    rsi = v5261;

    // 0x141cec89d: mov rax, rcx
    rax = v5341;

    // 0x141cec8a0: or rax, r13
    rax = v5386;

    // 0x141cec8a3: or rax, rsi
    rax = v5388;

    // 0x141cec8b0: imul rcx, rax
    rcx = t192;

    // 0x141cec8be: add rdx, rcx
    rdx = t193;

    // 0x141cec8cb: imul rcx, rax
    rcx = t194;

    // 0x141cec8d9: add rsi, rcx
    rsi = t195;

    // 0x141cec8e6: imul rcx, rax
    rcx = t196;

    // 0x141cec8f4: add rdi, rcx
    rdi = t197;

    // 0x141cec901: imul rcx, rax
    rcx = t198;

    // 0x141cec90f: add rax, rcx
    rax = t199;

    // 0x141cec912: imul r10, qword ptr [r12 + 0x30]
    r10 = v2050;

    // 0x141cec93f: imul rdi, qword ptr [r12 + 0x150]
    rdi = t200;

    // 0x141cec94f: imul rax, qword ptr [r12 + 0x170]
    rax = t201;

    // 0x141cec966: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3795;

    // 0x141cec96a: imul rax, rsi
    rax = t202;

    // 0x141cec96e: add rax, qword ptr [r12 + 0xc0]
    rax = t203;

    // 0x141cec97a: mov rax, r15
    rax = v4832;

    // 0x141cec984: sub rax, r10
    rax = t204;

    // 0x141cec995: mov r8, qword ptr [rbp - 0x28]
    r8 = v2805;

    // 0x141cec9ac: mov r13, rdx
    r13 = v5604;

    // 0x141cec9c1: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141cec9c9: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x141cec9ce: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141ceca05: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3330;

    // 0x141ceca0c: mov r15, qword ptr [rbp - 0x58]
    r15 = v2910;

    // 0x141ceca32: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3437;

    // 0x141ceca36: xor rdx, rax
    rdx = t205;

    // 0x141ceca39: imul rdx, rax
    rdx = t206;

    // 0x141ceca3d: mov rcx, rdx
    rcx = v5751;

    // 0x141ceca40: shr rcx, 0x3c
    rcx = t207;

    // 0x141ceca44: mov r9, rdx
    r9 = v5751;

    // 0x141ceca47: shr r9, 0x20
    r9 = t208;

    // 0x141ceca4b: shr r9, cl
    r9 = t209;

    // 0x141ceca4e: xor r9, rdx
    r9 = t210;

    // 0x141ceca51: mov r10, r9
    r10 = v5780;

    // 0x141ceca5e: mov r9, qword ptr [rbp - 0x130]
    r9 = v3750;

    // 0x141ceca65: xor r9, rdx
    r9 = t211;

    // 0x141ceca68: imul r9, rdx
    r9 = t212;

    // 0x141ceca6c: mov rcx, r9
    rcx = v5800;

    // 0x141ceca6f: shr rcx, 0x3c
    rcx = t213;

    // 0x141ceca73: mov r13, r9
    r13 = v5800;

    // 0x141ceca76: shr r13, 0x20
    r13 = t214;

    // 0x141ceca7a: shr r13, cl
    r13 = t215;

    // 0x141ceca7d: imul r10, rax
    r10 = t216;

    // 0x141ceca81: xor r10, qword ptr [rbp - 0x50]
    r10 = t217;

    // 0x141ceca89: xor r13, r9
    r13 = t218;

    // 0x141ceca8c: imul r13, rdx
    r13 = t219;

    // 0x141ceca90: xor r13, qword ptr [rbp - 0x138]
    r13 = t220;

    // 0x141cecaa1: add rcx, r10
    rcx = t221;

    // 0x141cecaa4: imul rcx, rsi
    rcx = t222;

    // 0x141cecab2: sub rax, rcx
    rax = t223;

    // 0x141cecab9: add rax, rcx
    rax = v5879;

    // 0x141cecabc: mov rcx, r13
    rcx = v5862;

    // 0x141cecabf: sub rcx, rax
    rcx = t224;

    // 0x141cecacc: add rdx, rcx
    rdx = t225;

    // 0x141cecaf3: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4117;

    // 0x141cecafa: xor rsi, r9
    rsi = t226;

    // 0x141cecafd: imul rsi, r9
    rsi = t227;

    // 0x141cecb01: mov rcx, rsi
    rcx = v5966;

    // 0x141cecb04: shr rcx, 0x3c
    rcx = t228;

    // 0x141cecb08: mov r10, rsi
    r10 = v5966;

    // 0x141cecb0b: shr r10, 0x20
    r10 = t229;

    // 0x141cecb0f: shr r10, cl
    r10 = t230;

    // 0x141cecb12: add rdx, rax
    rdx = v5897;

    // 0x141cecb15: xor r10, rsi
    r10 = t231;

    // 0x141cecb18: imul r10, r9
    r10 = t232;

    // 0x141cecb1c: xor r10, qword ptr [rbp - 0xc8]
    r10 = t233;

    // 0x141cecb2d: sub r11, rdx
    r11 = t234;

    // 0x141cecb30: mov r15, qword ptr [rbp - 0x88]
    r15 = v5167;

    // 0x141cecb3b: mov rcx, r10
    rcx = v6014;

    // 0x141cecb3e: sub rcx, rdx
    rcx = t235;

    // 0x141cecb41: sub rcx, r11
    rcx = v6039;

    // 0x141cecb4e: add rax, rcx
    rax = t236;

    // 0x141cecb5b: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4832;

    // 0x141cecb62: xor r8, rsi
    r8 = t237;

    // 0x141cecb65: imul r8, rsi
    r8 = t238;

    // 0x141cecb69: mov rcx, r8
    rcx = v6076;

    // 0x141cecb6c: shr rcx, 0x3c
    rcx = t239;

    // 0x141cecb70: mov r9, r8
    r9 = v6076;

    // 0x141cecb73: shr r9, 0x20
    r9 = t240;

    // 0x141cecb77: shr r9, cl
    r9 = t241;

    // 0x141cecb7a: xor r9, r8
    r9 = t242;

    // 0x141cecb7d: imul r9, rsi
    r9 = t243;

    // 0x141cecb81: xor r9, r14
    r9 = t244;

    // 0x141cecb84: mov r14, qword ptr [rbp - 0x60]
    r14 = v4823;

    // 0x141cecb90: add rsi, rdx
    rsi = v5995;

    // 0x141cecb93: mov rcx, r9
    rcx = v6116;

    // 0x141cecb96: sub rcx, rdx
    rcx = t245;

    // 0x141cecb99: sub rcx, r11
    rcx = v6141;

    // 0x141cecb9c: sub rcx, rax
    rcx = v6149;

    // 0x141cecba9: sub rax, rsi
    rax = t246;

    // 0x141cecbb4: sub rcx, rax
    rcx = v6157;

    // 0x141cecbc1: add rdx, rcx
    rdx = t247;

    // 0x141cecbc4: add rsi, qword ptr [rbp - 0x18]
    rsi = t248;

    // 0x141cecbc8: add rsi, rax
    rsi = v6197;

    // 0x141cecbd5: add rbx, rsi
    rbx = t249;

    // 0x141cecbdd: add rbx, rdx
    rbx = v6215;

    // 0x141cecbe4: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3200;

    // 0x141cecbef: add rdx, qword ptr [rbp - 0x150]
    rdx = v3031;

    // 0x141cecc00: imul rax, rdi
    rax = t250;

    // 0x141cecc04: sub rax, rdx
    rax = v6265;

    // 0x141cecc07: imul rax, qword ptr [rbp - 0x30]
    rax = t251;

    // 0x141cecc0c: add rax, rdx
    rax = v6277;

    // 0x141cecc19: imul rsi, rdi
    rsi = t252;

    // 0x141cecc1d: sub rsi, rax
    rsi = t253;

    // 0x141cecc2f: imul rdx, rdi
    rdx = t254;

    // 0x141cecc33: sub rdx, rax
    rdx = t255;

    // 0x141cecc36: sub rdx, rsi
    rdx = v6313;

    // 0x141cecc39: mov r8, rdx
    r8 = v6321;

    // 0x141cecc3c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4080;

    // 0x141cecc44: mov r11, r14
    r11 = v6123;

    // 0x141cecc47: or r11, r15
    r11 = v6031;

    // 0x141cecc4a: sub rdi, rax
    rdi = t256;

    // 0x141cecc4d: sub rdi, rsi
    rdi = v6346;

    // 0x141cecc50: sub rdi, r8
    rdi = v6354;

    // 0x141cecc57: add rsi, rax
    rsi = v6281;

    // 0x141cecc5a: sub rdx, r8
    rdx = v6321;

    // 0x141cecc5d: add rsi, r8
    rsi = v6374;

    // 0x141cecc60: sub rdx, rdi
    rdx = v6382;

    // 0x141cecc63: add rsi, rdi
    rsi = v6390;

    // 0x141cecc66: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5220;

    // 0x141cecc71: add rsi, rdx
    rsi = v6406;

    // 0x141cecc7d: mov rax, qword ptr [rbp - 0xc0]
    rax = v5466;

    // 0x141cecc89: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5140;

    // 0x141cecca0: sete al
    rax = t257;

    // 0x141cecca3: mov edx, dword ptr [rbp - 0x7c]
    rdx = t258;

    // 0x141cecca6: and edx, eax
    rdx = t259;

    // 0x141cecca8: mov esi, dword ptr [rbp - 0x74]
    rsi = t260;

    // 0x141ceccab: or esi, ebx
    rsi = t261;

    // 0x141ceccad: mov eax, dword ptr [rbp - 0x80]
    rax = t262;

    // 0x141ceccb0: or eax, esi
    rax = t263;

    // 0x141ceccb2: mov esi, dword ptr [rbp - 0x78]
    rsi = t264;

    // 0x141ceccb5: or esi, eax
    rsi = t265;

    // 0x141ceccb7: or esi, edx
    rsi = t266;

    // 0x141ceccbf: mov rbx, rcx
    rbx = v6331;

    // 0x141ceccc4: or rax, rdi
    rax = v6414;

    // 0x141ceccd1: mov rsi, qword ptr [rbp - 0x160]
    rsi = v2792;

    // 0x141cecce0: add rdx, rsi
    rdx = v6570;

    // 0x141cecceb: mov r8, qword ptr [rbp - 0x30]
    r8 = v3795;

    // 0x141ceccef: mov rax, r8
    rax = v6599;

    // 0x141ceccf2: mov rdi, qword ptr [rbp - 0x140]
    rdi = v4408;

    // 0x141ceccf9: imul rax, rdi
    rax = t267;

    // 0x141cecd07: imul rdx, rax
    rdx = t268;

    // 0x141cecd0b: add rdx, rdi
    rdx = t269;

    // 0x141cecd18: imul rsi, rdi
    rsi = t270;

    // 0x141cecd26: imul rdi, rax
    rdi = t271;

    // 0x141cecd2a: add rsi, rdi
    rsi = t272;

    // 0x141cecd2d: mov r14, qword ptr [rbp - 0x10]
    r14 = v5310;

    // 0x141cecd35: add rdx, rsi
    rdx = v6615;

    // 0x141cecd38: sub rdi, rsi
    rdi = v6631;

    // 0x141cecd3b: mov rax, qword ptr [rbp - 0xd8]
    rax = v5368;

    // 0x141cecd42: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4823;

    // 0x141cecd46: or rax, rcx
    rax = v6667;

    // 0x141cecd4d: add rdi, rdx
    rdi = v6649;

    // 0x141cecd62: mov rdi, qword ptr [rbp - 0x158]
    rdi = v2876;

    // 0x141cecd6d: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3330;

    // 0x141cecd77: imul rax, r8
    rax = t273;

    // 0x141cecd7b: add rax, rdx
    rax = t274;

    // 0x141cecd9a: sub rdi, rax
    rdi = t275;

    // 0x141cecd9d: mov r11, rdi
    r11 = v6741;

    // 0x141cecda4: sub rdx, rax
    rdx = t275;

    // 0x141cecda7: sub rdx, r11
    rdx = v6755;

    // 0x141cecdb2: sub rdi, r8
    rdi = v6741;

    // 0x141cecdb5: add r8, rax
    r8 = v6721;

    // 0x141cecdb8: sub rsi, rax
    rsi = t275;

    // 0x141cecdc5: mov r15, qword ptr [rbp - 0x28]
    r15 = v2805;

    // 0x141cecdcc: sub r14, rax
    r14 = t276;

    // 0x141cecdcf: sub rsi, r11
    rsi = v6793;

    // 0x141cecdd2: sub r14, r11
    r14 = v6812;

    // 0x141cecdd5: sub rsi, rdx
    rsi = v6820;

    // 0x141cecdd8: sub r14, rdx
    r14 = v6828;

    // 0x141cecddb: mov r11, qword ptr [rbp - 0x88]
    r11 = v5167;

    // 0x141cecde6: add r8, rdi
    r8 = v6785;

    // 0x141cecde9: sub rsi, rdi
    rsi = v6836;

    // 0x141cecdec: sub r14, rdi
    r14 = v6844;

    // 0x141cecdf3: add r8, rsi
    r8 = v6858;

    // 0x141cecdf6: sub r14, rsi
    r14 = v6874;

    // 0x141cece03: add rax, r14
    rax = t277;

    // 0x141cece06: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5220;

    // 0x141cece11: add rax, r8
    rax = v6886;

    // 0x141cece2a: mov r14, qword ptr [rbp - 0xe0]
    r14 = v5659;

    // 0x141cece31: imul rsi, r14
    rsi = t278;

    // 0x141cece35: mov r8, qword ptr [rbp - 0x70]
    r8 = v5341;

    // 0x141cece39: or r8, rbx
    r8 = v6947;

    // 0x141cece3c: imul r8, r14
    r8 = t279;

    // 0x141cece4a: mov rax, r8
    rax = v6956;

    // 0x141cece4d: imul rax, rdi
    rax = t280;

    // 0x141cece51: add rax, rsi
    rax = t281;

    // 0x141cece54: imul r8, rdx
    r8 = t282;

    // 0x141cece62: mov rsi, r14
    rsi = v6941;

    // 0x141cece65: imul rdx, r14
    rdx = t283;

    // 0x141cece69: imul rsi, rdi
    rsi = t284;

    // 0x141cece6d: add rdx, r8
    rdx = t285;

    // 0x141cece70: add rsi, r8
    rsi = t286;

    // 0x141cece77: mov r14, r11
    r14 = v6852;

    // 0x141cece7a: add rax, rdx
    rax = v6968;

    // 0x141cece7d: sub rsi, rdx
    rsi = v7000;

    // 0x141cece80: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4823;

    // 0x141cece84: or rcx, rbx
    rcx = v7030;

    // 0x141cece8b: mov r11, rcx
    r11 = v7032;

    // 0x141cece8e: add rsi, rax
    rsi = v7014;

    // 0x141cece99: mov rax, qword ptr [rbp - 0x120]
    rax = v5481;

    // 0x141cecea8: mov rax, qword ptr [rbp - 0x118]
    rax = v5496;

    // 0x141ceceb7: mov rax, qword ptr [rbp - 0x110]
    rax = v5511;

    // 0x141cecec6: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5604;

    // 0x141cececd: mov r8, qword ptr [rbp - 0xf8]
    r8 = v5685;

    // 0x141ceced4: sub rdx, r8
    rdx = v7103;

    // 0x141ceced7: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5625;

    // 0x141cecede: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5672;

    // 0x141cecee5: sbb rsi, rdi
    rsi = v7115;

    // 0x141cecee8: mov al, byte ptr [rbp - 2]
    rax = t287;

    // 0x141ceceeb: and al, byte ptr [rbp - 1]
    rax = t288;

    // 0x141ceceee: and al, byte ptr [rbp - 3]
    rax = t289;

    // 0x141cecef1: movzx eax, al
    rax = t290;

    // 0x141cecef4: or eax, r15d
    rax = t291;

    // 0x141cecf05: add rdx, r8
    rdx = v7105;

    // 0x141cecf1b: mov rax, qword ptr [rbp - 0x38]
    rax = v5526;

    // 0x141cecf31: mov rax, qword ptr [rbp - 0x58]
    rax = v5833;

    // 0x141cecf35: sub rdx, rax
    rdx = t292;

    // 0x141cecf38: mov r15, qword ptr [rbp - 0x10]
    r15 = v5310;

    // 0x141cecf40: add rdx, rax
    rdx = v7223;

    // 0x141cecf43: sub r13, rdx
    r13 = t293;

    // 0x141cecf50: add rax, r13
    rax = t294;

    // 0x141cecf53: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4080;

    // 0x141cecf5b: add rax, rdx
    rax = v7239;

    // 0x141cecf68: sub rdx, rax
    rdx = t295;

    // 0x141cecf6f: sub r10, rax
    r10 = t296;

    // 0x141cecf72: sub r10, rdx
    r10 = v7293;

    // 0x141cecf7f: add rsi, r10
    rsi = t297;

    // 0x141cecf8a: add rdi, rax
    rdi = v7271;

    // 0x141cecf97: sub r8, rdi
    r8 = t298;

    // 0x141cecfa2: sub r9, rax
    r9 = t299;

    // 0x141cecfa5: sub r9, rdx
    r9 = v7347;

    // 0x141cecfa8: sub r9, rsi
    r9 = v7355;

    // 0x141cecfab: sub r9, r8
    r9 = v7363;

    // 0x141cecfb8: add rax, r9
    rax = t300;

    // 0x141cecfc0: add rdi, qword ptr [rbp - 0x18]
    rdi = t301;

    // 0x141cecfc4: add rdi, r8
    rdi = v7393;

    // 0x141cecfd1: add rdx, rdi
    rdx = t302;

    // 0x141cecfd4: add rdx, rax
    rdx = v7411;

    // 0x141cecfe9: imul rdx, qword ptr [rbp - 0x30]
    rdx = t303;

    // 0x141cecff8: add rax, rdx
    rax = t304;

    // 0x141cecfff: sub rdx, rax
    rdx = v7440;

    // 0x141ced00c: lea rdi, [rdx + rsi]
    rdi = t305;

    // 0x141ced014: sub rdx, rdi
    rdx = v7458;

    // 0x141ced021: add r8, rdx
    r8 = t306;

    // 0x141ced028: sub rdx, r8
    rdx = v7474;

    // 0x141ced02b: add rdx, rsi
    rdx = t307;

    // 0x141ced032: add rax, qword ptr [rbp - 0x40]
    rax = v5549;

    // 0x141ced036: add rax, rdi
    rax = v7516;

    // 0x141ced039: add rax, r8
    rax = v7524;

    // 0x141ced03c: add rax, rdx
    rax = v7532;

    // 0x141ced049: add rdx, rax
    rdx = t308;

    // 0x141ced04c: add rdx, qword ptr [rbp - 0x50]
    rdx = t309;

    // 0x141ced057: pop rbp
    rbp = v2057;

    // 0x14049b2a2: mov rsp, r12
    rsp = v4830;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6420;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6450;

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
    r9 = v6680;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6918;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7045;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7064;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7077;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7090;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7208;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14049b2b2: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t310;
    *(uint8_t*)0x7fff001fee4e = t311;
    *(uint8_t*)0x7fff001fee4d = t312;
    *(uint8_t*)0x7fff001fee4c = t313;
    *(uint8_t*)0x7fff001fee4b = t314;
    *(uint8_t*)0x7fff001fee4a = t315;
    *(uint8_t*)0x7fff001fee49 = t316;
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
    *(uint8_t*)0x7fff001fee77 = t317;
    *(uint8_t*)0x7fff001fee76 = t318;
    *(uint8_t*)0x7fff001fee75 = t319;
    *(uint8_t*)0x7fff001fee74 = t320;
    *(uint8_t*)0x7fff001fee73 = t321;
    *(uint8_t*)0x7fff001fee72 = t322;
    *(uint8_t*)0x7fff001fee71 = t323;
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
    *(uint8_t*)0x7fff001fee97 = t324;
    *(uint8_t*)0x7fff001fee96 = t325;
    *(uint8_t*)0x7fff001fee95 = t326;
    *(uint8_t*)0x7fff001fee94 = t327;
    *(uint8_t*)0x7fff001fee93 = t328;
    *(uint8_t*)0x7fff001fee92 = t329;
    *(uint8_t*)0x7fff001fee91 = t330;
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
    *(uint8_t*)0x7fff001feecf = t331;
    *(uint8_t*)0x7fff001feece = t332;
    *(uint8_t*)0x7fff001feecd = t333;
    *(uint8_t*)0x7fff001feecc = t334;
    *(uint8_t*)0x7fff001feecb = t335;
    *(uint8_t*)0x7fff001feeca = t336;
    *(uint8_t*)0x7fff001feec9 = t337;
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
    *(uint8_t*)0x7fff001fee27 = t338;
    *(uint8_t*)0x7fff001fee26 = t339;
    *(uint8_t*)0x7fff001fee25 = t340;
    *(uint8_t*)0x7fff001fee24 = t341;
    *(uint8_t*)0x7fff001fee23 = t342;
    *(uint8_t*)0x7fff001fee22 = t343;
    *(uint8_t*)0x7fff001fee21 = t344;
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
    *(uint8_t*)0x7fff001fef2f = t345;
    *(uint8_t*)0x7fff001fef2e = t346;
    *(uint8_t*)0x7fff001fef2d = t347;
    *(uint8_t*)0x7fff001fef2c = t348;
    *(uint8_t*)0x7fff001fef2b = t349;
    *(uint8_t*)0x7fff001fef2a = t350;
    *(uint8_t*)0x7fff001fef29 = t351;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t352;
    *(uint8_t*)0x7fff001fef3e = t353;
    *(uint8_t*)0x7fff001fef3d = t354;
    *(uint8_t*)0x7fff001fef3c = t355;
    *(uint8_t*)0x7fff001fef3b = t356;
    *(uint8_t*)0x7fff001fef3a = t357;
    *(uint8_t*)0x7fff001fef39 = t358;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t359;
    *(uint8_t*)0x7fff001fef46 = t360;
    *(uint8_t*)0x7fff001fef45 = t361;
    *(uint8_t*)0x7fff001fef44 = t362;
    *(uint8_t*)0x7fff001fef43 = t363;
    *(uint8_t*)0x7fff001fef42 = t364;
    *(uint8_t*)0x7fff001fef41 = t365;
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
    *(uint8_t*)0x7fff001fef67 = t366;
    *(uint8_t*)0x7fff001fef66 = t367;
    *(uint8_t*)0x7fff001fef65 = t368;
    *(uint8_t*)0x7fff001fef64 = t369;
    *(uint8_t*)0x7fff001fef63 = t370;
    *(uint8_t*)0x7fff001fef62 = t371;
    *(uint8_t*)0x7fff001fef61 = t372;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t373;
    *(uint8_t*)0x7fff001fef96 = t374;
    *(uint8_t*)0x7fff001fef95 = t375;
    *(uint8_t*)0x7fff001fef94 = t376;
    *(uint8_t*)0x7fff001fef93 = t377;
    *(uint8_t*)0x7fff001fef92 = t378;
    *(uint8_t*)0x7fff001fef91 = t379;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t380;
    *(uint8_t*)0x7fff001fef9e = t381;
    *(uint8_t*)0x7fff001fef9d = t382;
    *(uint8_t*)0x7fff001fef9c = t383;
    *(uint8_t*)0x7fff001fef9b = t384;
    *(uint8_t*)0x7fff001fef9a = t385;
    *(uint8_t*)0x7fff001fef99 = t386;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t387;
    *(uint8_t*)0x7fff001fefb6 = t388;
    *(uint8_t*)0x7fff001fefb5 = t389;
    *(uint8_t*)0x7fff001fefb4 = t390;
    *(uint8_t*)0x7fff001fefb3 = t391;
    *(uint8_t*)0x7fff001fefb2 = t392;
    *(uint8_t*)0x7fff001fefb1 = t393;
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

    // 0x1404987ef: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142522dee: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142522dff: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141cec06a: push rbp
    *(uint8_t*)0x7fff001fee37 = t366;
    *(uint8_t*)0x7fff001fee36 = t367;
    *(uint8_t*)0x7fff001fee35 = t368;
    *(uint8_t*)0x7fff001fee34 = t369;
    *(uint8_t*)0x7fff001fee33 = t370;
    *(uint8_t*)0x7fff001fee32 = t371;
    *(uint8_t*)0x7fff001fee31 = t372;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141cec07d: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xf0;
    *(uint64_t*)0x7fff001fecd0 = v2792;

    // 0x141cec08c: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x7a;
    *(uint8_t*)0x7fff001fee0e = 0xd9;
    *(uint8_t*)0x7fff001fee0d = 0x4b;
    *(uint8_t*)0x7fff001fee0c = 0x4c;
    *(uint8_t*)0x7fff001fee0b = 0x1c;
    *(uint8_t*)0x7fff001fee0a = 0x2f;
    *(uint8_t*)0x7fff001fee09 = 0xc2;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x141cec0a9: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xeab620db314a096d;

    // 0x141cec0af: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2844;

    // 0x141cec0bf: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xeab620db314a096e;

    // 0x141cec0ee: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v2910;

    // 0x141cec111: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v2876;

    // 0x141cec1b5: cmp rdx, r9
    *(bytes<0>*)<sym> = v2940;

    // 0x141cec1bb: cmp r13, r9
    *(bytes<0>*)<sym> = v3031;

    // 0x141cec1be: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3031;

    // 0x141cec1d0: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3200;

    // 0x141cec1dc: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cec1fa: cmp rdi, rsi
    *(bytes<0>*)<sym> = v3148;

    // 0x141cec211: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x54;
    *(uint8_t*)0x7fff001fed8e = 0x11;
    *(uint8_t*)0x7fff001fed8d = 0x1c;
    *(uint8_t*)0x7fff001fed8c = 0x65;
    *(uint8_t*)0x7fff001fed8b = 0x62;
    *(uint8_t*)0x7fff001fed8a = 0x81;
    *(uint8_t*)0x7fff001fed89 = 0x6f;
    *(uint64_t*)0x7fff001fed88 = v3330;

    // 0x141cec228: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc5db192a51b7ca9e;

    // 0x141cec236: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3369;

    // 0x141cec2b3: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3513;

    // 0x141cec2c4: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t394;
    *(uint8_t*)0x7fff001fedee = t395;
    *(uint8_t*)0x7fff001feded = t396;
    *(uint8_t*)0x7fff001fedec = t397;
    *(uint8_t*)0x7fff001fedeb = t398;
    *(uint8_t*)0x7fff001fedea = t399;
    *(uint8_t*)0x7fff001fede9 = t400;
    *(uint64_t*)0x7fff001fede8 = v3437;

    // 0x141cec2ea: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t401;
    *(uint8_t*)0x7fff001fede6 = t402;
    *(uint8_t*)0x7fff001fede5 = t403;
    *(uint8_t*)0x7fff001fede4 = t404;
    *(uint8_t*)0x7fff001fede3 = t405;
    *(uint8_t*)0x7fff001fede2 = t406;
    *(uint8_t*)0x7fff001fede1 = t407;
    *(uint64_t*)0x7fff001fede0 = v3475;

    // 0x141cec300: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3622;

    // 0x141cec349: cmp r8, rcx
    *(bytes<0>*)<sym> = t408;

    // 0x141cec350: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3733;

    // 0x141cec388: and r8d, edx
    *(bytes<0>*)<sym> = t409;

    // 0x141cec38b: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t410;
    *(uint8_t*)0x7fff001fee06 = t411;
    *(uint8_t*)0x7fff001fee05 = t412;
    *(uint8_t*)0x7fff001fee04 = t413;
    *(uint8_t*)0x7fff001fee03 = t414;
    *(uint8_t*)0x7fff001fee02 = t415;
    *(uint8_t*)0x7fff001fee01 = t416;
    *(uint64_t*)0x7fff001fee00 = v3795;

    // 0x141cec3d2: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t417;
    *(uint8_t*)0x7fff001fed06 = t418;
    *(uint8_t*)0x7fff001fed05 = t419;
    *(uint8_t*)0x7fff001fed04 = t420;
    *(uint8_t*)0x7fff001fed03 = t421;
    *(uint8_t*)0x7fff001fed02 = t422;
    *(uint8_t*)0x7fff001fed01 = t423;
    *(uint64_t*)0x7fff001fed00 = v3750;

    // 0x141cec405: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t424;
    *(uint8_t*)0x7fff001fecfe = t425;
    *(uint8_t*)0x7fff001fecfd = t426;
    *(uint8_t*)0x7fff001fecfc = t427;
    *(uint8_t*)0x7fff001fecfb = t428;
    *(uint8_t*)0x7fff001fecfa = t429;
    *(uint8_t*)0x7fff001fecf9 = t430;
    *(uint64_t*)0x7fff001fecf8 = v3820;

    // 0x141cec473: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4080;

    // 0x141cec483: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd5ea7164d09216e6;

    // 0x141cec493: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v3752;

    // 0x141cec4fe: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t431;
    *(uint8_t*)0x7fff001fed2e = t432;
    *(uint8_t*)0x7fff001fed2d = t433;
    *(uint8_t*)0x7fff001fed2c = t434;
    *(uint8_t*)0x7fff001fed2b = t435;
    *(uint8_t*)0x7fff001fed2a = t436;
    *(uint8_t*)0x7fff001fed29 = t437;
    *(uint64_t*)0x7fff001fed28 = v4117;

    // 0x141cec5be: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x141cec5c1: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t438;
    *(uint8_t*)0x7fff001fed6e = t439;
    *(uint8_t*)0x7fff001fed6d = t440;
    *(uint8_t*)0x7fff001fed6c = t441;
    *(uint8_t*)0x7fff001fed6b = t442;
    *(uint8_t*)0x7fff001fed6a = t443;
    *(uint8_t*)0x7fff001fed69 = t444;
    *(uint64_t*)0x7fff001fed68 = v4283;

    // 0x141cec5e6: mov dword ptr [rbp - 0x7c], eax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = t445;
    *(uint32_t*)0x7fff001fedb4 = t446;

    // 0x141cec5f8: cmp r14, rcx
    *(bytes<0>*)<sym> = t447;

    // 0x141cec5ff: mov dword ptr [rbp - 0x80], edi
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = t448;
    *(uint32_t*)0x7fff001fedb0 = t449;

    // 0x141cec612: cmp r10, rcx
    *(bytes<0>*)<sym> = t450;

    // 0x141cec618: mov dword ptr [rbp - 0x74], eax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = t451;
    *(uint32_t*)0x7fff001fedbc = t452;

    // 0x141cec62b: cmp rsi, rcx
    *(bytes<0>*)<sym> = t453;

    // 0x141cec631: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = t454;
    *(uint32_t*)0x7fff001fedb8 = t455;

    // 0x141cec645: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t456;
    *(uint8_t*)0x7fff001fecf6 = t457;
    *(uint8_t*)0x7fff001fecf5 = t458;
    *(uint8_t*)0x7fff001fecf4 = t459;
    *(uint8_t*)0x7fff001fecf3 = t460;
    *(uint8_t*)0x7fff001fecf2 = t461;
    *(uint8_t*)0x7fff001fecf1 = t462;
    *(uint64_t*)0x7fff001fecf0 = v4408;

    // 0x141cec6ba: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t463;
    *(uint8_t*)0x7fff001fed0e = t464;
    *(uint8_t*)0x7fff001fed0d = t465;
    *(uint8_t*)0x7fff001fed0c = t466;
    *(uint8_t*)0x7fff001fed0b = t467;
    *(uint8_t*)0x7fff001fed0a = t468;
    *(uint8_t*)0x7fff001fed09 = t469;
    *(uint64_t*)0x7fff001fed08 = v4773;

    // 0x141cec760: cmp rbx, rcx
    *(bytes<0>*)<sym> = t470;

    // 0x141cec767: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = t471;
    *(uint8_t*)0x7fff001fee2d = t471;

    // 0x141cec7a4: cmp rbx, rcx
    *(bytes<0>*)<sym> = t472;

    // 0x141cec7aa: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = t473;
    *(uint8_t*)0x7fff001fee2e = t473;

    // 0x141cec7ba: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t474;
    *(uint8_t*)0x7fff001fed7e = t475;
    *(uint8_t*)0x7fff001fed7d = t476;
    *(uint8_t*)0x7fff001fed7c = t477;
    *(uint8_t*)0x7fff001fed7b = t478;
    *(uint8_t*)0x7fff001fed7a = t479;
    *(uint8_t*)0x7fff001fed79 = t480;
    *(uint64_t*)0x7fff001fed78 = v4832;

    // 0x141cec7ed: cmp rbx, rcx
    *(bytes<0>*)<sym> = t481;

    // 0x141cec7f3: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t482;
    *(uint8_t*)0x7fff001fee2f = t482;

    // 0x141cec7fa: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5140;

    // 0x141cec811: movzx edx, al
    *(bytes<0>*)<sym> = t483;
    *(bytes<0>*)<sym> = t484;

    // 0x141cec817: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5187;

    // 0x141cec81f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5205;

    // 0x141cec82f: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5167;

    // 0x141cec843: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5220;

    // 0x141cec84a: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4823;

    // 0x141cec87d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5310;

    // 0x141cec889: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t485;
    *(uint8_t*)0x7fff001fedc6 = t486;
    *(uint8_t*)0x7fff001fedc5 = t487;
    *(uint8_t*)0x7fff001fedc4 = t488;
    *(uint8_t*)0x7fff001fedc3 = t489;
    *(uint8_t*)0x7fff001fedc2 = t490;
    *(uint8_t*)0x7fff001fedc1 = t491;
    *(uint64_t*)0x7fff001fedc0 = v5341;

    // 0x141cec896: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5368;

    // 0x141cec918: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t492;
    *(uint8_t*)0x7fff001fed76 = t493;
    *(uint8_t*)0x7fff001fed75 = t494;
    *(uint8_t*)0x7fff001fed74 = t495;
    *(uint8_t*)0x7fff001fed73 = t496;
    *(uint8_t*)0x7fff001fed72 = t497;
    *(uint8_t*)0x7fff001fed71 = t498;
    *(uint64_t*)0x7fff001fed70 = v5466;

    // 0x141cec928: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5481;

    // 0x141cec938: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5496;

    // 0x141cec948: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t499;
    *(uint8_t*)0x7fff001fed26 = t500;
    *(uint8_t*)0x7fff001fed25 = t501;
    *(uint8_t*)0x7fff001fed24 = t502;
    *(uint8_t*)0x7fff001fed23 = t503;
    *(uint8_t*)0x7fff001fed22 = t504;
    *(uint8_t*)0x7fff001fed21 = t505;
    *(uint64_t*)0x7fff001fed20 = v5511;

    // 0x141cec958: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t506;
    *(uint8_t*)0x7fff001fedfe = t507;
    *(uint8_t*)0x7fff001fedfd = t508;
    *(uint8_t*)0x7fff001fedfc = t509;
    *(uint8_t*)0x7fff001fedfb = t510;
    *(uint8_t*)0x7fff001fedfa = t511;
    *(uint8_t*)0x7fff001fedf9 = t512;
    *(uint64_t*)0x7fff001fedf8 = v5526;

    // 0x141cec976: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t513;
    *(uint8_t*)0x7fff001fedf6 = t514;
    *(uint8_t*)0x7fff001fedf5 = t515;
    *(uint8_t*)0x7fff001fedf4 = t516;
    *(uint8_t*)0x7fff001fedf3 = t517;
    *(uint8_t*)0x7fff001fedf2 = t518;
    *(uint8_t*)0x7fff001fedf1 = t519;
    *(uint64_t*)0x7fff001fedf0 = v5549;

    // 0x141cec9af: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xa2;
    *(uint8_t*)0x7fff001fed4e = 0x6f;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0x29;
    *(uint8_t*)0x7fff001fed4b = 0x5;
    *(uint8_t*)0x7fff001fed4a = 0x34;
    *(uint8_t*)0x7fff001fed49 = 0xf7;
    *(uint64_t*)0x7fff001fed48 = v5604;

    // 0x141cec9ba: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0xff;
    *(uint8_t*)0x7fff001fed46 = 0xff;
    *(uint8_t*)0x7fff001fed45 = 0xff;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0xff;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xff;
    *(uint64_t*)0x7fff001fed40 = v5625;

    // 0x141cec9c5: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x3f;
    *(uint8_t*)0x7fff001fee1e = 0x29;
    *(uint8_t*)0x7fff001fee1d = 0xdc;
    *(uint8_t*)0x7fff001fee1c = 0x48;
    *(uint8_t*)0x7fff001fee1b = 0xad;
    *(uint8_t*)0x7fff001fee1a = 0x64;
    *(uint8_t*)0x7fff001fee19 = 0x6d;
    *(uint64_t*)0x7fff001fee18 = v5644;

    // 0x141cec9d6: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t520;
    *(uint8_t*)0x7fff001fed56 = t521;
    *(uint8_t*)0x7fff001fed55 = t522;
    *(uint8_t*)0x7fff001fed54 = t523;
    *(uint8_t*)0x7fff001fed53 = t524;
    *(uint8_t*)0x7fff001fed52 = t525;
    *(uint8_t*)0x7fff001fed51 = t526;
    *(uint64_t*)0x7fff001fed50 = v5659;

    // 0x141cec9e5: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5672;

    // 0x141cec9f4: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5685;

    // 0x141ceca10: mov qword ptr [rcx + r15], rdx
    *(uint8_t*)0x7fff001ff00f = 0x54;
    *(uint8_t*)0x7fff001ff00e = 0x11;
    *(uint8_t*)0x7fff001ff00d = 0x1c;
    *(uint8_t*)0x7fff001ff00c = 0x65;
    *(uint8_t*)0x7fff001ff00b = 0x62;
    *(uint8_t*)0x7fff001ff00a = 0x81;
    *(uint8_t*)0x7fff001ff009 = 0x6f;
    *(uint64_t*)0x7fff001ff008 = v5700;

    // 0x141ceca22: movdqu xmmword ptr [rax + r10], xmm0
    *(uint8_t*)0x7fff001feccf = 0xff;
    *(uint8_t*)0x7fff001fecce = 0xff;
    *(uint8_t*)0x7fff001feccd = 0xff;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0xff;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xff;
    *(uint8_t*)0x7fff001fecc8 = 0xff;
    *(uint8_t*)0x7fff001fecc7 = 0xa2;
    *(uint8_t*)0x7fff001fecc6 = 0x6f;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0x29;
    *(uint8_t*)0x7fff001fecc3 = 0x5;
    *(uint8_t*)0x7fff001fecc2 = 0x34;
    *(uint8_t*)0x7fff001fecc1 = 0xf7;
    *(uint128_t*)0x7fff001fecc0 = 0xffffffffffffffffa26f7f290534f782;

    // 0x141ceca85: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t527;
    *(uint8_t*)0x7fff001fedde = t528;
    *(uint8_t*)0x7fff001feddd = t529;
    *(uint8_t*)0x7fff001feddc = t530;
    *(uint8_t*)0x7fff001feddb = t531;
    *(uint8_t*)0x7fff001fedda = t532;
    *(uint8_t*)0x7fff001fedd9 = t533;
    *(uint64_t*)0x7fff001fedd8 = v5833;

    // 0x141cecadf: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd5ea7164d09216e5;

    // 0x141cecae6: mov dword ptr [rbp - 0x48], esi
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x141cecbe0: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t534;
    *(uint8_t*)0x7fff001fede6 = t535;
    *(uint8_t*)0x7fff001fede5 = t536;
    *(uint8_t*)0x7fff001fede4 = t537;
    *(uint8_t*)0x7fff001fede3 = t538;
    *(uint8_t*)0x7fff001fede2 = t539;
    *(uint8_t*)0x7fff001fede1 = t540;
    *(uint64_t*)0x7fff001fede0 = v6227;

    // 0x141cecc74: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t534;
    *(uint8_t*)0x7fff001fee46 = t535;
    *(uint8_t*)0x7fff001fee45 = t536;
    *(uint8_t*)0x7fff001fee44 = t537;
    *(uint8_t*)0x7fff001fee43 = t538;
    *(uint8_t*)0x7fff001fee42 = t539;
    *(uint8_t*)0x7fff001fee41 = t540;
    *(uint64_t*)0x7fff001fee40 = v6227;

    // 0x141cecc78: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t541;
    *(uint8_t*)0x7fff001fee4e = t542;
    *(uint8_t*)0x7fff001fee4d = t543;
    *(uint8_t*)0x7fff001fee4c = t544;
    *(uint8_t*)0x7fff001fee4b = t545;
    *(uint8_t*)0x7fff001fee4a = t546;
    *(uint8_t*)0x7fff001fee49 = t547;
    *(uint64_t*)0x7fff001fee48 = v6420;

    // 0x141cecc84: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t548;
    *(uint8_t*)0x7fff001fee76 = t549;
    *(uint8_t*)0x7fff001fee75 = t550;
    *(uint8_t*)0x7fff001fee74 = t551;
    *(uint8_t*)0x7fff001fee73 = t552;
    *(uint8_t*)0x7fff001fee72 = t553;
    *(uint8_t*)0x7fff001fee71 = t554;
    *(uint64_t*)0x7fff001fee70 = v6450;

    // 0x141cecc98: cmp qword ptr [rbp - 0x128], 0
    *(bytes<0>*)<sym> = v4773;

    // 0x141cecca3: mov edx, dword ptr [rbp - 0x7c]
    *(bytes<0>*)<sym> = t446;

    // 0x141cecca6: and edx, eax
    *(bytes<0>*)<sym> = t555;

    // 0x141cecca8: mov esi, dword ptr [rbp - 0x74]
    *(bytes<0>*)<sym> = t452;

    // 0x141ceccab: or esi, ebx
    *(bytes<0>*)<sym> = t556;

    // 0x141ceccad: mov eax, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t449;

    // 0x141ceccb0: or eax, esi
    *(bytes<0>*)<sym> = t557;

    // 0x141ceccb2: mov esi, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t455;

    // 0x141ceccb5: or esi, eax
    *(bytes<0>*)<sym> = t558;

    // 0x141ceccb7: or esi, edx
    *(bytes<0>*)<sym> = t559;

    // 0x141cecce3: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6580;

    // 0x141cecd50: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t560;
    *(uint8_t*)0x7fff001fef2e = t561;
    *(uint8_t*)0x7fff001fef2d = t562;
    *(uint8_t*)0x7fff001fef2c = t563;
    *(uint8_t*)0x7fff001fef2b = t564;
    *(uint8_t*)0x7fff001fef2a = t565;
    *(uint8_t*)0x7fff001fef29 = t566;
    *(uint64_t*)0x7fff001fef28 = v6680;

    // 0x141cece14: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t567;
    *(uint8_t*)0x7fff001fef36 = t568;
    *(uint8_t*)0x7fff001fef35 = t569;
    *(uint8_t*)0x7fff001fef34 = t570;
    *(uint8_t*)0x7fff001fef33 = t571;
    *(uint8_t*)0x7fff001fef32 = t572;
    *(uint8_t*)0x7fff001fef31 = t573;
    *(uint64_t*)0x7fff001fef30 = v6918;

    // 0x141cece91: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t574;
    *(uint8_t*)0x7fff001fef46 = t575;
    *(uint8_t*)0x7fff001fef45 = t576;
    *(uint8_t*)0x7fff001fef44 = t577;
    *(uint8_t*)0x7fff001fef43 = t578;
    *(uint8_t*)0x7fff001fef42 = t579;
    *(uint8_t*)0x7fff001fef41 = t580;
    *(uint64_t*)0x7fff001fef40 = v7045;

    // 0x141cecea0: mov qword ptr [r12 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7064;

    // 0x141ceceaf: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7077;

    // 0x141cecebe: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t581;
    *(uint8_t*)0x7fff001fef96 = t582;
    *(uint8_t*)0x7fff001fef95 = t583;
    *(uint8_t*)0x7fff001fef94 = t584;
    *(uint8_t*)0x7fff001fef93 = t585;
    *(uint8_t*)0x7fff001fef92 = t586;
    *(uint8_t*)0x7fff001fef91 = t587;
    *(uint64_t*)0x7fff001fef90 = v7090;

    // 0x141cecef1: movzx eax, al
    *(bytes<0>*)<sym> = t588;
    *(bytes<0>*)<sym> = t589;

    // 0x141cecef4: or eax, r15d
    *(bytes<0>*)<sym> = t590;

    // 0x141cecf0b: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7178;

    // 0x141cecf13: mov qword ptr [r12 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7170;

    // 0x141cecf1f: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t591;
    *(uint8_t*)0x7fff001fefb6 = t592;
    *(uint8_t*)0x7fff001fefb5 = t593;
    *(uint8_t*)0x7fff001fefb4 = t594;
    *(uint8_t*)0x7fff001fefb3 = t595;
    *(uint8_t*)0x7fff001fefb2 = t596;
    *(uint8_t*)0x7fff001fefb1 = t597;
    *(uint64_t*)0x7fff001fefb0 = v7208;

    // 0x141cecfd7: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t598;
    *(uint8_t*)0x7fff001fefde = t599;
    *(uint8_t*)0x7fff001fefdd = t600;
    *(uint8_t*)0x7fff001fefdc = t601;
    *(uint8_t*)0x7fff001fefdb = t602;
    *(uint8_t*)0x7fff001fefda = t603;
    *(uint8_t*)0x7fff001fefd9 = t604;
    *(uint64_t*)0x7fff001fefd8 = v7419;

    // 0x14049b2a5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xb2;
    *(uint64_t*)0x7fff001fee38 = 0x14049b2aa;

    // 0x14049b2b2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xb2;
    *(uint64_t*)0x7fff001feff8 = 0x14049b2b6;

    // 0x54111c6562816fbd: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t605;
    *(uint8_t*)0x54111c6562816fbd = t605;

    // 0x54111c6562816fbf: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t606;
    *(uint8_t*)0x54111c6562816fbd = t606;

    // 0x54111c6562816fc1: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t607;
    *(uint8_t*)0x54111c6562816fbd = t607;

    // 0x54111c6562816fc3: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t608;
    *(uint8_t*)0x54111c6562816fbd = t608;

    // 0x54111c6562816fc5: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t609;
    *(uint8_t*)0x54111c6562816fbd = t609;

    // 0x54111c6562816fc7: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t610;
    *(uint8_t*)0x54111c6562816fbd = t610;

    // 0x54111c6562816fc9: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t611;
    *(uint8_t*)0x54111c6562816fbd = t611;

    // 0x54111c6562816fcb: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t612;
    *(uint8_t*)0x54111c6562816fbd = t612;

    // 0x54111c6562816fcd: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t613;
    *(uint8_t*)0x54111c6562816fbd = t613;

    // 0x54111c6562816fcf: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t614;
    *(uint8_t*)0x54111c6562816fbd = t614;

    // 0x54111c6562816fd1: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t615;
    *(uint8_t*)0x54111c6562816fbd = t615;

    // 0x54111c6562816fd3: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t616;
    *(uint8_t*)0x54111c6562816fbd = t616;

    // 0x54111c6562816fd5: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t617;
    *(uint8_t*)0x54111c6562816fbd = t617;

    // 0x54111c6562816fd7: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t618;
    *(uint8_t*)0x54111c6562816fbd = t618;

    // 0x54111c6562816fd9: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t619;
    *(uint8_t*)0x54111c6562816fbd = t619;

    // 0x54111c6562816fdb: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t620;
    *(uint8_t*)0x54111c6562816fbd = t620;

    // 0x54111c6562816fdd: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t621;
    *(uint8_t*)0x54111c6562816fbd = t621;

    // 0x54111c6562816fdf: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t622;
    *(uint8_t*)0x54111c6562816fbd = t622;

    // 0x54111c6562816fe1: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t623;
    *(uint8_t*)0x54111c6562816fbd = t623;

    // 0x54111c6562816fe3: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t624;
    *(uint8_t*)0x54111c6562816fbd = t624;

    // 0x54111c6562816fe5: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t625;
    *(uint8_t*)0x54111c6562816fbd = t625;

    // 0x54111c6562816fe7: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t626;
    *(uint8_t*)0x54111c6562816fbd = t626;

    // 0x54111c6562816fe9: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t627;
    *(uint8_t*)0x54111c6562816fbd = t627;

    // 0x54111c6562816feb: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t628;
    *(uint8_t*)0x54111c6562816fbd = t628;

    // 0x54111c6562816fed: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t629;
    *(uint8_t*)0x54111c6562816fbd = t629;

    // 0x54111c6562816fef: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t630;
    *(uint8_t*)0x54111c6562816fbd = t630;

    // 0x54111c6562816ff1: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t631;
    *(uint8_t*)0x54111c6562816fbd = t631;

    // 0x54111c6562816ff3: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t632;
    *(uint8_t*)0x54111c6562816fbd = t632;

    // 0x54111c6562816ff5: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t633;
    *(uint8_t*)0x54111c6562816fbd = t633;

    // 0x54111c6562816ff7: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t634;
    *(uint8_t*)0x54111c6562816fbd = t634;

    // 0x54111c6562816ff9: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t635;
    *(uint8_t*)0x54111c6562816fbd = t635;

    // 0x54111c6562816ffb: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t636;
    *(uint8_t*)0x54111c6562816fbd = t636;

    // 0x54111c6562816ffd: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t637;
    *(uint8_t*)0x54111c6562816fbd = t637;

    // 0x54111c6562816fff: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t638;
    *(uint8_t*)0x54111c6562816fbd = t638;

    // 0x54111c6562817001: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t639;
    *(uint8_t*)0x54111c6562816fbd = t639;

    // 0x54111c6562817003: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t640;
    *(uint8_t*)0x54111c6562816fbd = t640;

    // 0x54111c6562817005: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t641;
    *(uint8_t*)0x54111c6562816fbd = t641;

    // 0x54111c6562817007: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t642;
    *(uint8_t*)0x54111c6562816fbd = t642;

    // 0x54111c6562817009: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t643;
    *(uint8_t*)0x54111c6562816fbd = t643;

    // 0x54111c656281700b: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t644;
    *(uint8_t*)0x54111c6562816fbd = t644;

    // 0x54111c656281700d: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t645;
    *(uint8_t*)0x54111c6562816fbd = t645;

    // 0x54111c656281700f: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t646;
    *(uint8_t*)0x54111c6562816fbd = t646;

    // 0x54111c6562817011: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t647;
    *(uint8_t*)0x54111c6562816fbd = t647;
```
