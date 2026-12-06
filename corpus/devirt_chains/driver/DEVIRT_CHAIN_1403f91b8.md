# Devirtualized pseudocode — chain driver_1403f91b8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f91b8` |
| seed | `0xce90c546b10364d2` |
| insns_emulated | `1124` |
| expected_insns | `912` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 989 |
| raw mem_writes | 1578 |
| stmts after lifting | 2567 |
| constant-only writes before fold | 1092 |
| constant-only writes after fold  | 1092 |
| byte-stores coalesced | 169 |
| stmts killed by DCE | 643 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feeb0
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2974 * v2820)
    t2 = (v2976 + v2729)
    t3 = (v3343 - v3150)
    t4 = (v3356 + v3336)
    t5 = (v3372 + v3364)
    t6 = (v3384 + v3150)
    t7 = (v3501 * v3152)
    t8 = (v3509 ^ v3507)
    t9 = (v3511 * v3507)
   t10 = (v3522 >> 0x3c)
   t11 = (v3531 >> 0x20)
   t12 = (v3533 >> (zext<64>(extract<7:0>(v3524)) & 0x3f))
   t13 = (v3549 ^ v3547)
   t14 = (v3551 * v3547)
   t15 = (v3562 >> 0x3c)
   t16 = (v3571 >> 0x20)
   t17 = (v3573 >> (zext<64>(extract<7:0>(v3564)) & 0x3f))
   t18 = (v3540 ^ v3518)
   t19 = (v3587 * v3507)
   t20 = (v3580 ^ v3558)
   t21 = (v3598 * v3547)
   t22 = (v3611 ^ v3609)
   t23 = (v3613 * v3609)
   t24 = (v3624 >> 0x3c)
   t25 = (v3633 >> 0x20)
   t26 = (v3635 >> (zext<64>(extract<7:0>(v3626)) & 0x3f))
   t27 = (v3642 ^ v3620)
   t28 = (v3649 * v3609)
   t29 = (v3656 ^ v3605)
   t30 = (v3669 ^ v3667)
   t31 = (v3671 * v3667)
   t32 = (v3682 >> 0x3c)
   t33 = (v3691 >> 0x20)
   t34 = (v3693 >> (zext<64>(extract<7:0>(v3684)) & 0x3f))
   t35 = (v3707 ^ v3660)
   t36 = (v3700 ^ v3678)
   t37 = (v3729 * v3667)
   t38 = (v3736 ^ v3605)
   t39 = (v3747 ^ v3740)
   t40 = (v3594 ^ v3605)
   t41 = (v3785 + v3767)
   t42 = (v3749 | v3716)
   t43 = concat(0x0, ((v3807 == 1) ? 0x1 : 0x0))
   t44 = (v3503 ^ v3811)
   t45 = (v3813 * v3811)
   t46 = (v3824 >> 0x3c)
   t47 = (v3833 >> 0x20)
   t48 = (v3835 >> (zext<64>(extract<7:0>(v3826)) & 0x3f))
   t49 = (v3842 ^ v3820)
   t50 = (v3849 * v3811)
   t51 = (v3856 ^ v3605)
   t52 = (v3867 ^ v3860)
   t53 = concat(0x0, ((v3874 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v3891)
   t55 = (v3914 ^ v3912)
   t56 = (v3916 * v3912)
   t57 = (v3927 >> 0x3c)
   t58 = (v3936 >> 0x20)
   t59 = (v3938 >> (zext<64>(extract<7:0>(v3929)) & 0x3f))
   t60 = (v3954 ^ v3952)
   t61 = (v3956 * v3952)
   t62 = (v3967 >> 0x3c)
   t63 = (v3976 >> 0x20)
   t64 = (v3978 >> (zext<64>(extract<7:0>(v3969)) & 0x3f))
   t65 = (v3945 ^ v3923)
   t66 = (v3992 * v3912)
   t67 = (v3985 ^ v3963)
   t68 = (v4003 * v3952)
   t69 = (v3999 ^ v4010)
   t70 = (v4021 ^ v4014)
   t71 = (v4032 ^ v4030)
   t72 = (v4034 * v4030)
   t73 = (v4045 >> 0x3c)
   t74 = (v4054 >> 0x20)
   t75 = (v4056 >> (zext<64>(extract<7:0>(v4047)) & 0x3f))
   t76 = (v4063 ^ v4041)
   t77 = (v4070 * v4030)
   t78 = (v4077 ^ v4010)
   t79 = (v4088 ^ v4081)
   t80 = (v4099 ^ v4097)
   t81 = (v4101 * v4097)
   t82 = (v4112 >> 0x3c)
   t83 = (v4121 >> 0x20)
   t84 = (v4123 >> (zext<64>(extract<7:0>(v4114)) & 0x3f))
   t85 = (v4090 | v4023)
   t86 = (v4130 ^ v4108)
   t87 = (v4144 * v4097)
   t88 = (v4151 ^ v4010)
   t89 = (v4162 ^ v4155)
   t90 = (v3787 * v3899)
   t91 = (v4186 - v4171)
   t92 = (v4164 | v4137)
   t93 = concat(0x0, ((v4218 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v4224)
   t95 = (v3191 ^ v4245)
   t96 = (v4247 * v4245)
   t97 = (v4258 >> 0x3c)
   t98 = (v4267 >> 0x20)
   t99 = (v4269 >> (zext<64>(extract<7:0>(v4260)) & 0x3f))
  t100 = (v4276 ^ v4254)
  t101 = (v4283 * v4245)
  t102 = (v4290 ^ v4010)
  t103 = (v4209 + v4171)
  t104 = (v4294 - v4301)
  t105 = (v4317 + v4309)
  t106 = (v4319 * v4232)
  t107 = (v4335 ^ v4331)
  t108 = (v4337 * v4331)
  t109 = (v4348 >> 0x3c)
  t110 = (v4357 >> 0x20)
  t111 = (v4359 >> (zext<64>(extract<7:0>(v4350)) & 0x3f))
  t112 = (v4327 + v4301)
  t113 = (v4366 ^ v4344)
  t114 = (v4381 * v4331)
  t115 = (v4394 ^ v4392)
  t116 = (v4396 * v4392)
  t117 = (v4407 >> 0x3c)
  t118 = (v4416 >> 0x20)
  t119 = (v4418 >> (zext<64>(extract<7:0>(v4409)) & 0x3f))
  t120 = (v4425 ^ v4403)
  t121 = (v4432 * v4392)
  t122 = (v4439 ^ v4388)
  t123 = (v4450 ^ v4443)
  t124 = (v4461 ^ v4459)
  t125 = (v4463 * v4459)
  t126 = (v4474 >> 0x3c)
  t127 = (v4483 >> 0x20)
  t128 = (v4485 >> (zext<64>(extract<7:0>(v4476)) & 0x3f))
  t129 = (v4492 ^ v4470)
  t130 = (v4499 * v4459)
  t131 = (v4506 ^ v4388)
  t132 = (v4519 ^ v4517)
  t133 = (v4521 * v4517)
  t134 = (v4532 >> 0x3c)
  t135 = (v4541 >> 0x20)
  t136 = (v4543 >> (zext<64>(extract<7:0>(v4534)) & 0x3f))
  t137 = (v4557 ^ v4510)
  t138 = (v4559 | v4452)
  t139 = (v4550 ^ v4528)
  t140 = (v4573 * v4517)
  t141 = (v4580 ^ v4388)
  t142 = (v4591 ^ v4584)
  t143 = (v4624 - v4373)
  t144 = (v4593 | v4566)
  t145 = concat(0x0, ((v4663 == 1) ? 0x1 : 0x0))
  t146 = (v4671 ^ v4669)
  t147 = (v4673 * v4669)
  t148 = (v4684 >> 0x3c)
  t149 = (v4693 >> 0x20)
  t150 = (v4695 >> (zext<64>(extract<7:0>(v4686)) & 0x3f))
  t151 = zext<?>(v4709)
  t152 = (v4702 ^ v4680)
  t153 = (v4728 * v4669)
  t154 = (v4735 ^ v4388)
  t155 = (v4757 - v4373)
  t156 = (v4759 - v4647)
  t157 = (v4779 ^ v4775)
  t158 = (v4781 * v4775)
  t159 = (v4792 >> 0x3c)
  t160 = (v4801 >> 0x20)
  t161 = (v4803 >> (zext<64>(extract<7:0>(v4794)) & 0x3f))
  t162 = (v4817 + v4767)
  t163 = (v4810 ^ v4788)
  t164 = (v4827 * v4775)
  t165 = (v4840 ^ v4838)
  t166 = (v4844 * v4838)
  t167 = (v4855 >> 0x3c)
  t168 = (v4864 >> 0x20)
  t169 = (v4866 >> (zext<64>(extract<7:0>(v4857)) & 0x3f))
  t170 = (v4873 ^ v4851)
  t171 = (v4880 * v4838)
  t172 = (v4887 ^ v4834)
  t173 = (v4898 ^ v4891)
  t174 = (v4909 ^ v4907)
  t175 = (v4911 * v4907)
  t176 = (v4922 >> 0x3c)
  t177 = (v4931 >> 0x20)
  t178 = (v4933 >> (zext<64>(extract<7:0>(v4924)) & 0x3f))
  t179 = (v4940 ^ v4918)
  t180 = (v4947 * v4907)
  t181 = (v4954 ^ v4834)
  t182 = (v4965 ^ v4958)
  t183 = (v4819 * v4710)
  t184 = (v4647 + v4974)
  t185 = (v4989 + v4373)
  t186 = (v4999 - v4991)
  t187 = (v4967 | v4900)
  t188 = concat(extract<63:8>(v4900), ((v5031 == 1) ? 0x1 : 0x0))
  t189 = (v5037 ^ v5035)
  t190 = (v5041 * v5035)
  t191 = (v5052 >> 0x3c)
  t192 = (v5061 >> 0x20)
  t193 = (v5063 >> (zext<64>(extract<7:0>(v5054)) & 0x3f))
  t194 = concat(extract<63:8>(v4900), 0x0)
  t195 = (v5070 ^ v5048)
  t196 = (v5084 * v5035)
  t197 = (v5091 ^ v4834)
  t198 = concat(0x0, ((v5117 == 1) ? 0x1 : 0x0))
  t199 = (v5039 ^ v5123)
  t200 = (v5125 * v5123)
  t201 = (v5136 >> 0x3c)
  t202 = (v5145 >> 0x20)
  t203 = (v5147 >> (zext<64>(extract<7:0>(v5138)) & 0x3f))
  t204 = (v5154 ^ v5132)
  t205 = (v5181 * v5123)
  t206 = (v5188 ^ v4834)
  t207 = (v5192 - v4373)
  t208 = (v5210 - v4647)
  t209 = (v5218 - v4974)
  t210 = (v5242 + v5234)
  t211 = (v4991 + v3111)
  t212 = (v5260 + v5272)
  t213 = (v5301 | v3709)
  t214 = (v5312 * v5314)
  t215 = (v5303 | v3749)
  t216 = concat(0x0, ((v5332 == 0) ? 0x1 : 0x0))
  t217 = (v5338 | v5340)
  t218 = (v5360 | v5340)
  t219 = (v5374 | v4710)
  t220 = (v5376 | v5334)
  t221 = (v5334 | v5342)
  t222 = (v5390 * v5314)
  t223 = (v5414 * v5397)
  t224 = (v5421 + v5316)
  t225 = (v5446 * v5448)
  t226 = (v5465 * v5448)
  t227 = (v5471 * v5450)
  t228 = (v5467 + v5473)
  t229 = (v5496 * v5448)
  t230 = (v5498 + v5473)
  t231 = (v5510 + v3767)
  t232 = (v5566 * v5444)
  t233 = -(v5574)
  t234 = (v5603 + v5562)
  t235 = (v5633 * v5367)
  t236 = (v5512 * v5444)
  t237 = (v5665 * v5444)
  t238 = (v5367 * v5477)
  t239 = (v5502 - v5671)
  t240 = (v5686 * v5694)
  t241 = (v5562 - v5635)
  t242 = (v5719 - v5574)
  t243 = (v5727 * v5694)
  t244 = (v5766 + v5650)
  t245 = (v5787 - v5768)
  t246 = (v5789 * v5694)
  t247 = (v5812 + v5667)
  t248 = (v5814 * v5342)
  t249 = (v5667 - v5822)
  t250 = (v5845 + v5837)
  t251 = (v5837 - v5857)
  t252 = (v5872 + v5880)
  t253 = (v5882 + 0x5f0b5)
  t254 = (v5884 * v5694)
  t255 = (v5694 | v5855)
  t256 = (v5925 * v3124)
  t257 = (v5927 + v5524)
  t258 = (v5941 * v5939)
  t259 = (v5958 + v5931)
  t260 = (v5968 * v5970)
  t261 = (v5976 * v5972)
  t262 = (v5993 * v5970)
  t263 = (v5972 * v5999)
  t264 = (v5995 + v6001)
  t265 = (v6013 * v5970)
  t266 = (v6015 + v6001)
  t267 = (v6048 * v6031)
  t268 = (v5383 * v6068)
  t269 = (v6074 * v6070)
  t270 = (v6091 * v6068)
  t271 = (v6070 * v6097)
  t272 = (v6093 + v6099)
  t273 = (v6111 * v6068)
  t274 = (v6113 + v6099)
  t275 = (v6228 * v6211)
  t276 = (v6248 * v6250)
  t277 = (v6250 - v6211)
  t278 = (v5759 * v6256)
  t279 = (v6264 + v6211)
  t280 = (v6287 - v6268)
  t281 = (v6297 + v6289)
  t282 = (v6307 + v5797)
  t283 = (v6317 - v6309)
  t284 = (v6327 - v6309)
  t285 = (v6362 + v6354)
  t286 = (v5872 - v5892)
  t287 = (v6391 + v6383)
  t288 = (v6424 + v6416)
  t289 = (v5603 + v5711)
  t290 = (v6483 - v6485)
  t291 = (v6512 - v5574)
  t292 = (v6514 - v6485)
  t293 = (v6580 * v3219)
  t294 = (v6252 - v6268)
  t295 = (v6661 * v3124)
  t296 = (v5960 + v6667)
  t297 = (v6663 + v6667)
  t298 = (v6669 * v5907)
  t299 = (v6689 + v6685)
  t300 = (v6677 - v6685)
  t301 = (v6747 * v3137)
  t302 = (v6758 + v6754)
  t303 = (v6828 * v3152)
  t304 = (v6834 * v5450)
  t305 = (v6836 + v6830)
  t306 = (v6840 + v6848)
  t307 = (v6858 - v6848)
  t308 = (v6850 + v6868)
  t309 = (v6860 - v6868)
  t310 = (v6911 * v3178)
  t311 = (v6922 + v6918)
  t312 = (v6959 + v5574)
  t313 = (v6961 + v5735)
  t314 = (v6987 + v6985)
  t315 = (v7016 * v7018)
  t316 = (v7026 * v7028)
  t317 = (v7018 * v7028)
  t318 = (v7038 * v7040)
  t319 = (v7042 + v7030)
  t320 = (v7034 * v7024)
  t321 = (v7058 + v7054)
  t322 = (v7060 * v5342)
  t323 = (v7028 * v7040)
  t324 = (v7079 + v7054)
  t325 = (v7046 + v7068)
  t326 = (v7083 - v7068)
  t327 = (v7099 * v7072)
  t328 = (v7107 + v7091)
  t329 = (v7263 + v5768)
  t330 = (v7283 + v7281)
  t331 = (v7314 + v4739)
  t332 = (v7020 + v3165)
  t333 = (v7341 + v5822)
  t334 = (v7349 + v5857)
  t335 = (v7357 + v5892)
  t336 = (v7389 + v7381)
  t337 = (v7391 + v5282)
  t338 = (v7549 * v7547)
  t339 = (v7555 >> 0x20)
  t340 = (v7564 >> 0x3c)
  t341 = (v7557 >> (zext<64>(extract<7:0>(v7566)) & 0x3f))
  t342 = (v7573 ^ v7551)
  t343 = (v7580 * v7547)
  t344 = (v7587 ^ v7545)
  t345 = concat(extract<63:8>(v7485), 0x0)
  t346 = (v7602 * v7591)
  t347 = (v7608 ^ v7545)
  t348 = (v7610 ^ v7604)
  t349 = (v7624 * v7591)
  t350 = (v7630 - v7626)
  t351 = (v7760 * v7758)
  t352 = (v7766 >> 0x20)
  t353 = (v7775 >> 0x3c)
  t354 = (v7768 >> (zext<64>(extract<7:0>(v7777)) & 0x3f))
  t355 = (v7784 ^ v7762)
  t356 = (v7793 * v7758)
  t357 = (v7800 ^ v7756)
  t358 = (v7791 * v7804)
  t359 = -(v7811)
  t360 = zext<?>(v7827)
  t361 = zext<?>(v7834)
  t362 = (v7851 * v7804)
  t363 = -(v7853)
  t364 = (v7869 * v7804)
  t365 = -(v7871)
  t366 = (v7887 * v7804)
  t367 = (v7893 ^ v7756)
  t368 = (v7895 ^ v7889)
  t369 = (v7925 * v7804)
  t370 = (v7931 - v7927)
  t371 = (v8015 * v8013)
  t372 = (v8021 >> 0x20)
  t373 = (v8030 >> 0x3c)
  t374 = (v8023 >> (zext<64>(extract<7:0>(v8032)) & 0x3f))
  t375 = (v8039 ^ v8017)
  t376 = (v8048 * v8013)
  t377 = (v8055 ^ v8009)
  t378 = (v8080 * v8059)
  t379 = -(v8082)
  t380 = (v8098 * v8059)
  t381 = (v8104 ^ v8009)
  t382 = (v8106 ^ v8100)
  t383 = (v8120 * v8059)
  t384 = (v8126 - v8122)
  t385 = (v8192 * v8190)
  t386 = (v8198 >> 0x20)
  t387 = (v8207 >> 0x3c)
  t388 = (v8200 >> (zext<64>(extract<7:0>(v8209)) & 0x3f))
  t389 = (v8216 ^ v8194)
  t390 = (v8223 * v8190)
  t391 = (v8230 ^ v8188)
  t392 = (v8241 * v8234)
  t393 = (v8247 ^ v8243)
  t394 = (v8256 * v8234)
  t395 = (v8262 ^ v8258)
  t396 = (v8271 * v8234)
  t397 = (v8277 ^ v8273)
  t398 = extract<63:56>(v2048)
  t399 = extract<55:48>(v2048)
  t400 = extract<47:40>(v2048)
  t401 = extract<39:32>(v2048)
  t402 = extract<31:24>(v2048)
  t403 = extract<23:16>(v2048)
  t404 = extract<15:8>(v2048)
  t405 = extract<63:56>(v2050)
  t406 = extract<55:48>(v2050)
  t407 = extract<47:40>(v2050)
  t408 = extract<39:32>(v2050)
  t409 = extract<31:24>(v2050)
  t410 = extract<23:16>(v2050)
  t411 = extract<15:8>(v2050)
  t412 = extract<63:56>(v2054)
  t413 = extract<55:48>(v2054)
  t414 = extract<47:40>(v2054)
  t415 = extract<39:32>(v2054)
  t416 = extract<31:24>(v2054)
  t417 = extract<23:16>(v2054)
  t418 = extract<15:8>(v2054)
  t419 = extract<63:56>(v2058)
  t420 = extract<55:48>(v2058)
  t421 = extract<47:40>(v2058)
  t422 = extract<39:32>(v2058)
  t423 = extract<31:24>(v2058)
  t424 = extract<23:16>(v2058)
  t425 = extract<15:8>(v2058)
  t426 = extract<63:56>(v2056)
  t427 = extract<55:48>(v2056)
  t428 = extract<47:40>(v2056)
  t429 = extract<39:32>(v2056)
  t430 = extract<31:24>(v2056)
  t431 = extract<23:16>(v2056)
  t432 = extract<15:8>(v2056)
  t433 = extract<63:56>(v2051)
  t434 = extract<55:48>(v2051)
  t435 = extract<47:40>(v2051)
  t436 = extract<39:32>(v2051)
  t437 = extract<31:24>(v2051)
  t438 = extract<23:16>(v2051)
  t439 = extract<15:8>(v2051)
  t440 = extract<63:56>(v2053)
  t441 = extract<55:48>(v2053)
  t442 = extract<47:40>(v2053)
  t443 = extract<39:32>(v2053)
  t444 = extract<31:24>(v2053)
  t445 = extract<23:16>(v2053)
  t446 = extract<15:8>(v2053)
  t447 = extract<63:56>(v2055)
  t448 = extract<55:48>(v2055)
  t449 = extract<47:40>(v2055)
  t450 = extract<39:32>(v2055)
  t451 = extract<31:24>(v2055)
  t452 = extract<23:16>(v2055)
  t453 = extract<15:8>(v2055)
  t454 = extract<63:56>(v2057)
  t455 = extract<55:48>(v2057)
  t456 = extract<47:40>(v2057)
  t457 = extract<39:32>(v2057)
  t458 = extract<31:24>(v2057)
  t459 = extract<23:16>(v2057)
  t460 = extract<15:8>(v2057)
  t461 = extract<63:56>(v2403)
  t462 = extract<55:48>(v2403)
  t463 = extract<47:40>(v2403)
  t464 = extract<39:32>(v2403)
  t465 = extract<31:24>(v2403)
  t466 = extract<23:16>(v2403)
  t467 = extract<15:8>(v2403)
  t468 = extract<63:56>(v2059)
  t469 = extract<55:48>(v2059)
  t470 = extract<47:40>(v2059)
  t471 = extract<39:32>(v2059)
  t472 = extract<31:24>(v2059)
  t473 = extract<23:16>(v2059)
  t474 = extract<15:8>(v2059)
  t475 = extract<63:56>(v2049)
  t476 = extract<55:48>(v2049)
  t477 = extract<47:40>(v2049)
  t478 = extract<39:32>(v2049)
  t479 = extract<31:24>(v2049)
  t480 = extract<23:16>(v2049)
  t481 = extract<15:8>(v2049)
  t482 = extract<63:56>(v2820)
  t483 = extract<55:48>(v2820)
  t484 = extract<47:40>(v2820)
  t485 = extract<39:32>(v2820)
  t486 = extract<31:24>(v2820)
  t487 = extract<23:16>(v2820)
  t488 = extract<15:8>(v2820)
  t489 = extract<63:56>(v2980)
  t490 = extract<55:48>(v2980)
  t491 = extract<47:40>(v2980)
  t492 = extract<39:32>(v2980)
  t493 = extract<31:24>(v2980)
  t494 = extract<23:16>(v2980)
  t495 = extract<15:8>(v2980)
  t496 = extract<63:56>(v3124)
  t497 = extract<55:48>(v3124)
  t498 = extract<47:40>(v3124)
  t499 = extract<39:32>(v3124)
  t500 = extract<31:24>(v3124)
  t501 = extract<23:16>(v3124)
  t502 = extract<15:8>(v3124)
  t503 = extract<63:56>(v3137)
  t504 = extract<55:48>(v3137)
  t505 = extract<47:40>(v3137)
  t506 = extract<39:32>(v3137)
  t507 = extract<31:24>(v3137)
  t508 = extract<23:16>(v3137)
  t509 = extract<15:8>(v3137)
  t510 = extract<63:56>(v3152)
  t511 = extract<55:48>(v3152)
  t512 = extract<47:40>(v3152)
  t513 = extract<39:32>(v3152)
  t514 = extract<31:24>(v3152)
  t515 = extract<23:16>(v3152)
  t516 = extract<15:8>(v3152)
  t517 = extract<63:56>(v3178)
  t518 = extract<55:48>(v3178)
  t519 = extract<47:40>(v3178)
  t520 = extract<39:32>(v3178)
  t521 = extract<31:24>(v3178)
  t522 = extract<23:16>(v3178)
  t523 = extract<15:8>(v3178)
  t524 = extract<63:56>(v3219)
  t525 = extract<55:48>(v3219)
  t526 = extract<47:40>(v3219)
  t527 = extract<39:32>(v3219)
  t528 = extract<31:24>(v3219)
  t529 = extract<23:16>(v3219)
  t530 = extract<15:8>(v3219)
  t531 = extract<63:56>(v3232)
  t532 = extract<55:48>(v3232)
  t533 = extract<47:40>(v3232)
  t534 = extract<39:32>(v3232)
  t535 = extract<31:24>(v3232)
  t536 = extract<23:16>(v3232)
  t537 = extract<15:8>(v3232)
  t538 = extract<63:56>(v3245)
  t539 = extract<55:48>(v3245)
  t540 = extract<47:40>(v3245)
  t541 = extract<39:32>(v3245)
  t542 = extract<31:24>(v3245)
  t543 = extract<23:16>(v3245)
  t544 = extract<15:8>(v3245)
  t545 = extract<63:56>(v3150)
  t546 = extract<55:48>(v3150)
  t547 = extract<47:40>(v3150)
  t548 = extract<39:32>(v3150)
  t549 = extract<31:24>(v3150)
  t550 = extract<23:16>(v3150)
  t551 = extract<15:8>(v3150)
  t552 = extract<63:56>(v3388)
  t553 = extract<55:48>(v3388)
  t554 = extract<47:40>(v3388)
  t555 = extract<39:32>(v3388)
  t556 = extract<31:24>(v3388)
  t557 = extract<23:16>(v3388)
  t558 = extract<15:8>(v3388)
  t559 = extract<63:56>(v3709)
  t560 = extract<55:48>(v3709)
  t561 = extract<47:40>(v3709)
  t562 = extract<39:32>(v3709)
  t563 = extract<31:24>(v3709)
  t564 = extract<23:16>(v3709)
  t565 = extract<15:8>(v3709)
  t566 = extract<63:56>(v3749)
  t567 = extract<55:48>(v3749)
  t568 = extract<47:40>(v3749)
  t569 = extract<39:32>(v3749)
  t570 = extract<31:24>(v3749)
  t571 = extract<23:16>(v3749)
  t572 = extract<15:8>(v3749)
  t573 = extract<63:56>(v3767)
  t574 = extract<55:48>(v3767)
  t575 = extract<47:40>(v3767)
  t576 = extract<39:32>(v3767)
  t577 = extract<31:24>(v3767)
  t578 = extract<23:16>(v3767)
  t579 = extract<15:8>(v3767)
  t580 = extract<63:56>(v3869)
  t581 = extract<55:48>(v3869)
  t582 = extract<47:40>(v3869)
  t583 = extract<39:32>(v3869)
  t584 = extract<31:24>(v3869)
  t585 = extract<23:16>(v3869)
  t586 = extract<15:8>(v3869)
  t587 = (extract<31:0>(v3889) & extract<31:0>(v3809))
  t588 = extract<63:56>(v3892)
  t589 = extract<55:48>(v3892)
  t590 = extract<47:40>(v3892)
  t591 = extract<39:32>(v3892)
  t592 = extract<31:24>(v3891)
  t593 = extract<23:16>(v3891)
  t594 = extract<15:8>(v3891)
  t595 = (extract<31:0>(v4222) & 0x1)
  t596 = extract<63:56>(v4225)
  t597 = extract<55:48>(v4225)
  t598 = extract<47:40>(v4225)
  t599 = extract<39:32>(v4225)
  t600 = extract<31:24>(v4224)
  t601 = extract<23:16>(v4224)
  t602 = extract<15:8>(v4224)
  t603 = (extract<31:0>(v4667) & 0x1)
  t604 = extract<63:56>(v4710)
  t605 = extract<55:48>(v4710)
  t606 = extract<47:40>(v4710)
  t607 = extract<39:32>(v4710)
  t608 = extract<31:24>(v4709)
  t609 = extract<23:16>(v4709)
  t610 = extract<15:8>(v4709)
  t611 = extract<63:56>(v4739)
  t612 = extract<55:48>(v4739)
  t613 = extract<47:40>(v4739)
  t614 = extract<39:32>(v4739)
  t615 = extract<31:24>(v4739)
  t616 = extract<23:16>(v4739)
  t617 = extract<15:8>(v4739)
  t618 = (v5095 - v5102)
  t619 = extract<63:56>(v5192)
  t620 = extract<55:48>(v5192)
  t621 = extract<47:40>(v5192)
  t622 = extract<39:32>(v5192)
  t623 = extract<31:24>(v5192)
  t624 = extract<23:16>(v5192)
  t625 = extract<15:8>(v5192)
  t626 = extract<63:56>(v5282)
  t627 = extract<55:48>(v5282)
  t628 = extract<47:40>(v5282)
  t629 = extract<39:32>(v5282)
  t630 = extract<31:24>(v5282)
  t631 = extract<23:16>(v5282)
  t632 = extract<15:8>(v5282)
  t633 = extract<63:56>(v5342)
  t634 = extract<55:48>(v5342)
  t635 = extract<47:40>(v5342)
  t636 = extract<39:32>(v5342)
  t637 = extract<31:24>(v5342)
  t638 = extract<23:16>(v5342)
  t639 = extract<15:8>(v5342)
  t640 = extract<63:56>(v5397)
  t641 = extract<55:48>(v5397)
  t642 = extract<47:40>(v5397)
  t643 = extract<39:32>(v5397)
  t644 = extract<31:24>(v5397)
  t645 = extract<23:16>(v5397)
  t646 = extract<15:8>(v5397)
  t647 = extract<63:56>(v5425)
  t648 = extract<55:48>(v5425)
  t649 = extract<47:40>(v5425)
  t650 = extract<39:32>(v5425)
  t651 = extract<31:24>(v5425)
  t652 = extract<23:16>(v5425)
  t653 = extract<15:8>(v5425)
  t654 = extract<63:56>(v5450)
  t655 = extract<55:48>(v5450)
  t656 = extract<47:40>(v5450)
  t657 = extract<39:32>(v5450)
  t658 = extract<31:24>(v5450)
  t659 = extract<23:16>(v5450)
  t660 = extract<15:8>(v5450)
  t661 = extract<63:56>(v5477)
  t662 = extract<55:48>(v5477)
  t663 = extract<47:40>(v5477)
  t664 = extract<39:32>(v5477)
  t665 = extract<31:24>(v5477)
  t666 = extract<23:16>(v5477)
  t667 = extract<15:8>(v5477)
  t668 = extract<63:56>(v5603)
  t669 = extract<55:48>(v5603)
  t670 = extract<47:40>(v5603)
  t671 = extract<39:32>(v5603)
  t672 = extract<31:24>(v5603)
  t673 = extract<23:16>(v5603)
  t674 = extract<15:8>(v5603)
  t675 = extract<63:56>(v5574)
  t676 = extract<55:48>(v5574)
  t677 = extract<47:40>(v5574)
  t678 = extract<39:32>(v5574)
  t679 = extract<31:24>(v5574)
  t680 = extract<23:16>(v5574)
  t681 = extract<15:8>(v5574)
  t682 = extract<63:56>(v5635)
  t683 = extract<55:48>(v5635)
  t684 = extract<47:40>(v5635)
  t685 = extract<39:32>(v5635)
  t686 = extract<31:24>(v5635)
  t687 = extract<23:16>(v5635)
  t688 = extract<15:8>(v5635)
  t689 = extract<63:56>(v5650)
  t690 = extract<55:48>(v5650)
  t691 = extract<47:40>(v5650)
  t692 = extract<39:32>(v5650)
  t693 = extract<31:24>(v5650)
  t694 = extract<23:16>(v5650)
  t695 = extract<15:8>(v5650)
  t696 = extract<63:56>(v5671)
  t697 = extract<55:48>(v5671)
  t698 = extract<47:40>(v5671)
  t699 = extract<39:32>(v5671)
  t700 = extract<31:24>(v5671)
  t701 = extract<23:16>(v5671)
  t702 = extract<15:8>(v5671)
  t703 = extract<63:56>(v5696)
  t704 = extract<55:48>(v5696)
  t705 = extract<47:40>(v5696)
  t706 = extract<39:32>(v5696)
  t707 = extract<31:24>(v5696)
  t708 = extract<23:16>(v5696)
  t709 = extract<15:8>(v5696)
  t710 = extract<63:56>(v5735)
  t711 = extract<55:48>(v5735)
  t712 = extract<47:40>(v5735)
  t713 = extract<39:32>(v5735)
  t714 = extract<31:24>(v5735)
  t715 = extract<23:16>(v5735)
  t716 = extract<15:8>(v5735)
  t717 = extract<63:56>(v5768)
  t718 = extract<55:48>(v5768)
  t719 = extract<47:40>(v5768)
  t720 = extract<39:32>(v5768)
  t721 = extract<31:24>(v5768)
  t722 = extract<23:16>(v5768)
  t723 = extract<15:8>(v5768)
  t724 = extract<63:56>(v5797)
  t725 = extract<55:48>(v5797)
  t726 = extract<47:40>(v5797)
  t727 = extract<39:32>(v5797)
  t728 = extract<31:24>(v5797)
  t729 = extract<23:16>(v5797)
  t730 = extract<15:8>(v5797)
  t731 = extract<63:56>(v5822)
  t732 = extract<55:48>(v5822)
  t733 = extract<47:40>(v5822)
  t734 = extract<39:32>(v5822)
  t735 = extract<31:24>(v5822)
  t736 = extract<23:16>(v5822)
  t737 = extract<15:8>(v5822)
  t738 = extract<63:56>(v5857)
  t739 = extract<55:48>(v5857)
  t740 = extract<47:40>(v5857)
  t741 = extract<39:32>(v5857)
  t742 = extract<31:24>(v5857)
  t743 = extract<23:16>(v5857)
  t744 = extract<15:8>(v5857)
  t745 = extract<63:56>(v5892)
  t746 = extract<55:48>(v5892)
  t747 = extract<47:40>(v5892)
  t748 = extract<39:32>(v5892)
  t749 = extract<31:24>(v5892)
  t750 = extract<23:16>(v5892)
  t751 = extract<15:8>(v5892)
  t752 = extract<63:56>(v5907)
  t753 = extract<55:48>(v5907)
  t754 = extract<47:40>(v5907)
  t755 = extract<39:32>(v5907)
  t756 = extract<31:24>(v5907)
  t757 = extract<23:16>(v5907)
  t758 = extract<15:8>(v5907)
  t759 = extract<63:56>(v5943)
  t760 = extract<55:48>(v5943)
  t761 = extract<47:40>(v5943)
  t762 = extract<39:32>(v5943)
  t763 = extract<31:24>(v5943)
  t764 = extract<23:16>(v5943)
  t765 = extract<15:8>(v5943)
  t766 = extract<63:56>(v5978)
  t767 = extract<55:48>(v5978)
  t768 = extract<47:40>(v5978)
  t769 = extract<39:32>(v5978)
  t770 = extract<31:24>(v5978)
  t771 = extract<23:16>(v5978)
  t772 = extract<15:8>(v5978)
  t773 = extract<63:56>(v6076)
  t774 = extract<55:48>(v6076)
  t775 = extract<47:40>(v6076)
  t776 = extract<39:32>(v6076)
  t777 = extract<31:24>(v6076)
  t778 = extract<23:16>(v6076)
  t779 = extract<15:8>(v6076)
  t780 = extract<63:56>((v5603 + v5711))
  t781 = extract<55:48>((v5603 + v5711))
  t782 = extract<47:40>((v5603 + v5711))
  t783 = extract<39:32>((v5603 + v5711))
  t784 = extract<31:24>((v5603 + v5711))
  t785 = extract<23:16>((v5603 + v5711))
  t786 = extract<15:8>((v5603 + v5711))
  t787 = extract<63:56>(v5711)
  t788 = extract<55:48>(v5711)
  t789 = extract<47:40>(v5711)
  t790 = extract<39:32>(v5711)
  t791 = extract<31:24>(v5711)
  t792 = extract<23:16>(v5711)
  t793 = extract<15:8>(v5711)
  t794 = extract<63:56>(v6268)
  t795 = extract<55:48>(v6268)
  t796 = extract<47:40>(v6268)
  t797 = extract<39:32>(v6268)
  t798 = extract<31:24>(v6268)
  t799 = extract<23:16>(v6268)
  t800 = extract<15:8>(v6268)
  t801 = extract<63:56>(v6364)
  t802 = extract<55:48>(v6364)
  t803 = extract<47:40>(v6364)
  t804 = extract<39:32>(v6364)
  t805 = extract<31:24>(v6364)
  t806 = extract<23:16>(v6364)
  t807 = extract<15:8>(v6364)
  t808 = extract<63:56>(v6426)
  t809 = extract<55:48>(v6426)
  t810 = extract<47:40>(v6426)
  t811 = extract<39:32>(v6426)
  t812 = extract<31:24>(v6426)
  t813 = extract<23:16>(v6426)
  t814 = extract<15:8>(v6426)
  t815 = extract<63:56>(v6721)
  t816 = extract<55:48>(v6721)
  t817 = extract<47:40>(v6721)
  t818 = extract<39:32>(v6721)
  t819 = extract<31:24>(v6721)
  t820 = extract<23:16>(v6721)
  t821 = extract<15:8>(v6721)
  t822 = extract<63:56>(v6711)
  t823 = extract<55:48>(v6711)
  t824 = extract<47:40>(v6711)
  t825 = extract<39:32>(v6711)
  t826 = extract<31:24>(v6711)
  t827 = extract<23:16>(v6711)
  t828 = extract<15:8>(v6711)
  t829 = extract<63:56>(v6776)
  t830 = extract<55:48>(v6776)
  t831 = extract<47:40>(v6776)
  t832 = extract<39:32>(v6776)
  t833 = extract<31:24>(v6776)
  t834 = extract<23:16>(v6776)
  t835 = extract<15:8>(v6776)
  t836 = extract<63:56>(v6809)
  t837 = extract<55:48>(v6809)
  t838 = extract<47:40>(v6809)
  t839 = extract<39:32>(v6809)
  t840 = extract<31:24>(v6809)
  t841 = extract<23:16>(v6809)
  t842 = extract<15:8>(v6809)
  t843 = extract<63:56>(v6890)
  t844 = extract<55:48>(v6890)
  t845 = extract<47:40>(v6890)
  t846 = extract<39:32>(v6890)
  t847 = extract<31:24>(v6890)
  t848 = extract<23:16>(v6890)
  t849 = extract<15:8>(v6890)
  t850 = extract<63:56>(v6940)
  t851 = extract<55:48>(v6940)
  t852 = extract<47:40>(v6940)
  t853 = extract<39:32>(v6940)
  t854 = extract<31:24>(v6940)
  t855 = extract<23:16>(v6940)
  t856 = extract<15:8>(v6940)
  t857 = extract<63:56>(v6997)
  t858 = extract<55:48>(v6997)
  t859 = extract<47:40>(v6997)
  t860 = extract<39:32>(v6997)
  t861 = extract<31:24>(v6997)
  t862 = extract<23:16>(v6997)
  t863 = extract<15:8>(v6997)
  t864 = extract<63:56>(v7111)
  t865 = extract<55:48>(v7111)
  t866 = extract<47:40>(v7111)
  t867 = extract<39:32>(v7111)
  t868 = extract<31:24>(v7111)
  t869 = extract<23:16>(v7111)
  t870 = extract<15:8>(v7111)
  t871 = extract<63:56>(v7184)
  t872 = extract<55:48>(v7184)
  t873 = extract<47:40>(v7184)
  t874 = extract<39:32>(v7184)
  t875 = extract<31:24>(v7184)
  t876 = extract<23:16>(v7184)
  t877 = extract<15:8>(v7184)
  t878 = extract<63:56>(v7217)
  t879 = extract<55:48>(v7217)
  t880 = extract<47:40>(v7217)
  t881 = extract<39:32>(v7217)
  t882 = extract<31:24>(v7217)
  t883 = extract<23:16>(v7217)
  t884 = extract<15:8>(v7217)
  t885 = extract<63:56>(v7244)
  t886 = extract<55:48>(v7244)
  t887 = extract<47:40>(v7244)
  t888 = extract<39:32>(v7244)
  t889 = extract<31:24>(v7244)
  t890 = extract<23:16>(v7244)
  t891 = extract<15:8>(v7244)
  t892 = extract<63:56>(v7293)
  t893 = extract<55:48>(v7293)
  t894 = extract<47:40>(v7293)
  t895 = extract<39:32>(v7293)
  t896 = extract<31:24>(v7293)
  t897 = extract<23:16>(v7293)
  t898 = extract<15:8>(v7293)
  t899 = extract<63:56>(v7322)
  t900 = extract<55:48>(v7322)
  t901 = extract<47:40>(v7322)
  t902 = extract<39:32>(v7322)
  t903 = extract<31:24>(v7322)
  t904 = extract<23:16>(v7322)
  t905 = extract<15:8>(v7322)
  t906 = extract<63:56>(v7455)
  t907 = extract<55:48>(v7455)
  t908 = extract<47:40>(v7455)
  t909 = extract<39:32>(v7455)
  t910 = extract<31:24>(v7455)
  t911 = extract<23:16>(v7455)
  t912 = extract<15:8>(v7455)
  t913 = extract<63:56>(v7485)
  t914 = extract<55:48>(v7485)
  t915 = extract<47:40>(v7485)
  t916 = extract<39:32>(v7485)
  t917 = extract<31:24>(v7485)
  t918 = extract<23:16>(v7485)
  t919 = extract<15:8>(v7485)
  t920 = extract<63:56>(v7471)
  t921 = extract<55:48>(v7471)
  t922 = extract<47:40>(v7471)
  t923 = extract<39:32>(v7471)
  t924 = extract<31:24>(v7471)
  t925 = extract<23:16>(v7471)
  t926 = extract<15:8>(v7471)
  t927 = extract<63:56>(v7447)
  t928 = extract<55:48>(v7447)
  t929 = extract<47:40>(v7447)
  t930 = extract<39:32>(v7447)
  t931 = extract<31:24>(v7447)
  t932 = extract<23:16>(v7447)
  t933 = extract<15:8>(v7447)
  t934 = extract<63:56>(v7469)
  t935 = extract<55:48>(v7469)
  t936 = extract<47:40>(v7469)
  t937 = extract<39:32>(v7469)
  t938 = extract<31:24>(v7469)
  t939 = extract<23:16>(v7469)
  t940 = extract<15:8>(v7469)
  t941 = extract<63:56>(v7487)
  t942 = extract<55:48>(v7487)
  t943 = extract<47:40>(v7487)
  t944 = extract<39:32>(v7487)
  t945 = extract<31:24>(v7487)
  t946 = extract<23:16>(v7487)
  t947 = extract<15:8>(v7487)
  t948 = extract<63:56>(v7477)
  t949 = extract<55:48>(v7477)
  t950 = extract<47:40>(v7477)
  t951 = extract<39:32>(v7477)
  t952 = extract<31:24>(v7477)
  t953 = extract<23:16>(v7477)
  t954 = extract<15:8>(v7477)
  t955 = (extract<31:0>(v7804) * 0xcdddc476)
  t956 = (v7827 ^ 0xffffffff)
  t957 = (v7834 - 0xe2eaae55)
  t958 = extract<63:56>(v7817)
  t959 = extract<55:48>(v7817)
  t960 = extract<47:40>(v7817)
  t961 = extract<39:32>(v7817)
  t962 = extract<31:24>(v7817)
  t963 = extract<23:16>(v7817)
  t964 = extract<15:8>(v7817)
  t965 = extract<63:56>(v7756)
  t966 = extract<55:48>(v7756)
  t967 = extract<47:40>(v7756)
  t968 = extract<39:32>(v7756)
  t969 = extract<31:24>(v7756)
  t970 = extract<23:16>(v7756)
  t971 = extract<15:8>(v7756)
  t972 = extract<63:56>(v7828)
  t973 = extract<55:48>(v7828)
  t974 = extract<47:40>(v7828)
  t975 = extract<39:32>(v7828)
  t976 = extract<31:24>(v7827)
  t977 = extract<23:16>(v7827)
  t978 = extract<15:8>(v7827)
  t979 = extract<63:56>(v8009)
  t980 = extract<55:48>(v8009)
  t981 = extract<47:40>(v8009)
  t982 = extract<39:32>(v8009)
  t983 = extract<31:24>(v8009)
  t984 = extract<23:16>(v8009)
  t985 = extract<15:8>(v8009)
  t986 = extract<63:56>(v8059)
  t987 = extract<55:48>(v8059)
  t988 = extract<47:40>(v8059)
  t989 = extract<39:32>(v8059)
  t990 = extract<31:24>(v8059)
  t991 = extract<23:16>(v8059)
  t992 = extract<15:8>(v8059)
  t993 = (v8264 & v8249)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1424f31ab: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a9e07a: mov rbp, rsp
    rbp = v2783;

    // 0x141a9e084: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141a9e08c: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x141a9e098: mov r14, qword ptr [r12 + 0x100]
    r14 = v2055;

    // 0x141a9e0a7: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2744;

    // 0x141a9e0cb: mov rcx, rdx
    rcx = v2833;

    // 0x141a9e0d2: mov rdi, rsi
    rdi = v2863;

    // 0x141a9e0df: mov rsi, rdx
    rsi = v2869;

    // 0x141a9e0f2: imul r9, rdi
    r9 = v2889;

    // 0x141a9e13d: imul rdx, r14
    rdx = t1;

    // 0x141a9e141: add rdx, qword ptr [r12 + 0x198]
    rdx = t2;

    // 0x141a9e150: mov r14, r11
    r14 = v2966;

    // 0x141a9e153: imul r14, rdi
    r14 = v2999;

    // 0x141a9e17a: mov rdi, rdx
    rdi = v3036;

    // 0x141a9e18e: mov rdx, rcx
    rdx = v2861;

    // 0x141a9e1a4: imul r15, rdi
    r15 = v3080;

    // 0x141a9e1bb: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141a9e1c6: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141a9e1d2: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141a9e1de: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141a9e1e3: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141a9e1f2: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141a9e201: mov r9, qword ptr [r12 + 0xe8]
    r9 = v2051;

    // 0x141a9e210: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x141a9e236: mov r13, qword ptr [r12 + 0x150]
    r13 = v2403;

    // 0x141a9e245: mov r13, qword ptr [r12 + 0x158]
    r13 = v2059;

    // 0x141a9e254: mov r13, qword ptr [r12 + 0x170]
    r13 = v2049;

    // 0x141a9e288: add r10, r11
    r10 = v3314;

    // 0x141a9e298: mov r11, rsi
    r11 = v3165;

    // 0x141a9e2a2: sub r11, rcx
    r11 = t3;

    // 0x141a9e2a5: add r11, r8
    r11 = t4;

    // 0x141a9e2b2: add r8, r11
    r8 = t5;

    // 0x141a9e2b5: mov r13, qword ptr [rbp - 8]
    r13 = v3036;

    // 0x141a9e2b9: imul r8, r13
    r8 = v3374;

    // 0x141a9e2bd: add r8, rcx
    r8 = t6;

    // 0x141a9e330: imul rax, qword ptr [rbp - 0xa0]
    rax = t7;

    // 0x141a9e342: mov r11, rax
    r11 = v3503;

    // 0x141a9e345: xor r11, r10
    r11 = t8;

    // 0x141a9e348: imul r11, r10
    r11 = t9;

    // 0x141a9e34c: mov rcx, r11
    rcx = v3518;

    // 0x141a9e34f: shr rcx, 0x3c
    rcx = t10;

    // 0x141a9e353: mov rsi, r11
    rsi = v3518;

    // 0x141a9e356: shr rsi, 0x20
    rsi = t11;

    // 0x141a9e35a: shr rsi, cl
    rsi = t12;

    // 0x141a9e367: mov r15, rax
    r15 = v3503;

    // 0x141a9e36a: xor r15, r14
    r15 = t13;

    // 0x141a9e36d: imul r15, r14
    r15 = t14;

    // 0x141a9e371: mov rcx, r15
    rcx = v3558;

    // 0x141a9e374: shr rcx, 0x3c
    rcx = t15;

    // 0x141a9e378: mov r8, r15
    r8 = v3558;

    // 0x141a9e37b: shr r8, 0x20
    r8 = t16;

    // 0x141a9e37f: shr r8, cl
    r8 = t17;

    // 0x141a9e382: xor rsi, r11
    rsi = t18;

    // 0x141a9e385: imul rsi, r10
    rsi = t19;

    // 0x141a9e389: xor r8, r15
    r8 = t20;

    // 0x141a9e38c: imul r8, r14
    r8 = t21;

    // 0x141a9e39a: mov r14, rax
    r14 = v3503;

    // 0x141a9e39d: xor r14, r11
    r14 = t22;

    // 0x141a9e3a0: imul r14, r11
    r14 = t23;

    // 0x141a9e3a4: mov rcx, r14
    rcx = v3620;

    // 0x141a9e3a7: shr rcx, 0x3c
    rcx = t24;

    // 0x141a9e3ab: mov r10, r14
    r10 = v3620;

    // 0x141a9e3ae: shr r10, 0x20
    r10 = t25;

    // 0x141a9e3b2: shr r10, cl
    r10 = t26;

    // 0x141a9e3b5: xor r10, r14
    r10 = t27;

    // 0x141a9e3b8: imul r10, r11
    r10 = t28;

    // 0x141a9e3bc: xor r10, r8
    r10 = t29;

    // 0x141a9e3c9: mov r14, rax
    r14 = v3503;

    // 0x141a9e3cc: xor r14, r11
    r14 = t30;

    // 0x141a9e3cf: imul r14, r11
    r14 = t31;

    // 0x141a9e3d3: mov rcx, r14
    rcx = v3678;

    // 0x141a9e3d6: shr rcx, 0x3c
    rcx = t32;

    // 0x141a9e3da: mov r15, r14
    r15 = v3678;

    // 0x141a9e3dd: shr r15, 0x20
    r15 = t33;

    // 0x141a9e3e1: shr r15, cl
    r15 = t34;

    // 0x141a9e3ee: xor rcx, r10
    rcx = t35;

    // 0x141a9e3f1: mov rdi, rcx
    rdi = v3709;

    // 0x141a9e3f8: xor r15, r14
    r15 = t36;

    // 0x141a9e3fb: imul r15, r11
    r15 = t37;

    // 0x141a9e3ff: xor r15, r8
    r15 = t38;

    // 0x141a9e40c: xor rcx, r15
    rcx = t39;

    // 0x141a9e413: xor rsi, r8
    rsi = t40;

    // 0x141a9e424: add r10, rsi
    r10 = t41;

    // 0x141a9e42a: or rcx, rdi
    rcx = t42;

    // 0x141a9e42d: sete r11b
    r11 = t43;

    // 0x141a9e43b: xor rax, r14
    rax = t44;

    // 0x141a9e43e: imul rax, r14
    rax = t45;

    // 0x141a9e442: mov rcx, rax
    rcx = v3820;

    // 0x141a9e445: shr rcx, 0x3c
    rcx = t46;

    // 0x141a9e449: mov r15, rax
    r15 = v3820;

    // 0x141a9e44c: shr r15, 0x20
    r15 = t47;

    // 0x141a9e450: shr r15, cl
    r15 = t48;

    // 0x141a9e453: xor r15, rax
    r15 = t49;

    // 0x141a9e456: imul r15, r14
    r15 = t50;

    // 0x141a9e45a: xor r15, r8
    r15 = t51;

    // 0x141a9e467: xor rax, r15
    rax = t52;

    // 0x141a9e473: sete al
    rax = t53;

    // 0x141a9e476: and eax, r11d
    rax = t54;

    // 0x141a9e479: mov rsi, rax
    rsi = v3892;

    // 0x141a9e48d: mov r15, r9
    r15 = v3191;

    // 0x141a9e490: xor r15, r8
    r15 = t55;

    // 0x141a9e493: imul r15, r8
    r15 = t56;

    // 0x141a9e497: mov rcx, r15
    rcx = v3923;

    // 0x141a9e49a: shr rcx, 0x3c
    rcx = t57;

    // 0x141a9e49e: mov r14, r15
    r14 = v3923;

    // 0x141a9e4a1: shr r14, 0x20
    r14 = t58;

    // 0x141a9e4a5: shr r14, cl
    r14 = t59;

    // 0x141a9e4b2: mov r11, r9
    r11 = v3191;

    // 0x141a9e4b5: xor r11, r12
    r11 = t60;

    // 0x141a9e4b8: imul r11, r12
    r11 = t61;

    // 0x141a9e4bc: mov rcx, r11
    rcx = v3963;

    // 0x141a9e4bf: shr rcx, 0x3c
    rcx = t62;

    // 0x141a9e4c3: mov rax, r11
    rax = v3963;

    // 0x141a9e4c6: shr rax, 0x20
    rax = t63;

    // 0x141a9e4ca: shr rax, cl
    rax = t64;

    // 0x141a9e4cd: xor r14, r15
    r14 = t65;

    // 0x141a9e4d0: imul r14, r8
    r14 = t66;

    // 0x141a9e4d4: xor rax, r11
    rax = t67;

    // 0x141a9e4d7: imul rax, r12
    rax = t68;

    // 0x141a9e4db: xor r14, rax
    r14 = t69;

    // 0x141a9e4e8: xor r8, r14
    r8 = t70;

    // 0x141a9e4f5: mov r14, r9
    r14 = v3191;

    // 0x141a9e4f8: xor r14, r11
    r14 = t71;

    // 0x141a9e4fb: imul r14, r11
    r14 = t72;

    // 0x141a9e4ff: mov rcx, r14
    rcx = v4041;

    // 0x141a9e502: shr rcx, 0x3c
    rcx = t73;

    // 0x141a9e506: mov r12, r14
    r12 = v4041;

    // 0x141a9e509: shr r12, 0x20
    r12 = t74;

    // 0x141a9e50d: shr r12, cl
    r12 = t75;

    // 0x141a9e510: xor r12, r14
    r12 = t76;

    // 0x141a9e513: imul r12, r11
    r12 = t77;

    // 0x141a9e517: xor r12, rax
    r12 = t78;

    // 0x141a9e524: xor r15, r12
    r15 = t79;

    // 0x141a9e531: mov r14, r9
    r14 = v3191;

    // 0x141a9e534: xor r14, r11
    r14 = t80;

    // 0x141a9e537: imul r14, r11
    r14 = t81;

    // 0x141a9e53b: mov rcx, r14
    rcx = v4108;

    // 0x141a9e53e: shr rcx, 0x3c
    rcx = t82;

    // 0x141a9e542: mov r12, r14
    r12 = v4108;

    // 0x141a9e545: shr r12, 0x20
    r12 = t83;

    // 0x141a9e549: shr r12, cl
    r12 = t84;

    // 0x141a9e54c: or r15, r8
    r15 = t85;

    // 0x141a9e54f: xor r12, r14
    r12 = t86;

    // 0x141a9e552: imul r12, r11
    r12 = t87;

    // 0x141a9e556: xor r12, rax
    r12 = t88;

    // 0x141a9e563: xor rcx, r12
    rcx = t89;

    // 0x141a9e566: imul r10, rsi
    r10 = t90;

    // 0x141a9e56a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2865;

    // 0x141a9e57e: sub r14, r10
    r14 = t91;

    // 0x141a9e589: imul r14, rsi
    r14 = v4188;

    // 0x141a9e58d: or rcx, r15
    rcx = t92;

    // 0x141a9e595: sete cl
    rcx = t93;

    // 0x141a9e598: and ecx, edi
    rcx = t94;

    // 0x141a9e59a: mov rsi, rcx
    rsi = v4225;

    // 0x141a9e5ab: xor r9, rdi
    r9 = t95;

    // 0x141a9e5ae: imul r9, rdi
    r9 = t96;

    // 0x141a9e5b2: mov rcx, r9
    rcx = v4254;

    // 0x141a9e5b5: shr rcx, 0x3c
    rcx = t97;

    // 0x141a9e5b9: mov r15, r9
    r15 = v4254;

    // 0x141a9e5bc: shr r15, 0x20
    r15 = t98;

    // 0x141a9e5c0: shr r15, cl
    r15 = t99;

    // 0x141a9e5c3: xor r15, r9
    r15 = t100;

    // 0x141a9e5c6: imul r15, rdi
    r15 = t101;

    // 0x141a9e5ca: xor r15, rax
    r15 = t102;

    // 0x141a9e5cd: add r14, r10
    r14 = t103;

    // 0x141a9e5d0: sub r15, r14
    r15 = t104;

    // 0x141a9e5dd: add rbx, r15
    rbx = t105;

    // 0x141a9e5e0: imul rbx, rsi
    rbx = t106;

    // 0x141a9e5ee: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3150;

    // 0x141a9e5f5: mov rdi, rsi
    rdi = v4333;

    // 0x141a9e5f8: xor rdi, rax
    rdi = t107;

    // 0x141a9e5fb: imul rdi, rax
    rdi = t108;

    // 0x141a9e5ff: mov rcx, rdi
    rcx = v4344;

    // 0x141a9e602: shr rcx, 0x3c
    rcx = t109;

    // 0x141a9e606: mov r9, rdi
    r9 = v4344;

    // 0x141a9e609: shr r9, 0x20
    r9 = t110;

    // 0x141a9e60d: shr r9, cl
    r9 = t111;

    // 0x141a9e610: add rbx, r14
    rbx = t112;

    // 0x141a9e613: xor r9, rdi
    r9 = t113;

    // 0x141a9e616: imul r9, rax
    r9 = t114;

    // 0x141a9e624: mov rdi, rsi
    rdi = v4333;

    // 0x141a9e627: xor rdi, rax
    rdi = t115;

    // 0x141a9e62a: imul rdi, rax
    rdi = t116;

    // 0x141a9e62e: mov rcx, rdi
    rcx = v4403;

    // 0x141a9e631: shr rcx, 0x3c
    rcx = t117;

    // 0x141a9e635: mov r10, rdi
    r10 = v4403;

    // 0x141a9e638: shr r10, 0x20
    r10 = t118;

    // 0x141a9e63c: shr r10, cl
    r10 = t119;

    // 0x141a9e63f: xor r10, rdi
    r10 = t120;

    // 0x141a9e642: imul r10, rax
    r10 = t121;

    // 0x141a9e646: xor r10, r9
    r10 = t122;

    // 0x141a9e653: xor rdi, r10
    rdi = t123;

    // 0x141a9e660: mov r14, rsi
    r14 = v4333;

    // 0x141a9e663: xor r14, rax
    r14 = t124;

    // 0x141a9e666: imul r14, rax
    r14 = t125;

    // 0x141a9e66a: mov rcx, r14
    rcx = v4470;

    // 0x141a9e66d: shr rcx, 0x3c
    rcx = t126;

    // 0x141a9e671: mov r10, r14
    r10 = v4470;

    // 0x141a9e674: shr r10, 0x20
    r10 = t127;

    // 0x141a9e678: shr r10, cl
    r10 = t128;

    // 0x141a9e67b: xor r10, r14
    r10 = t129;

    // 0x141a9e67e: imul r10, rax
    r10 = t130;

    // 0x141a9e682: xor r10, r9
    r10 = t131;

    // 0x141a9e68f: mov r14, rsi
    r14 = v4333;

    // 0x141a9e692: xor r14, rax
    r14 = t132;

    // 0x141a9e695: imul r14, rax
    r14 = t133;

    // 0x141a9e699: mov rcx, r14
    rcx = v4528;

    // 0x141a9e69c: shr rcx, 0x3c
    rcx = t134;

    // 0x141a9e6a0: mov r15, r14
    r15 = v4528;

    // 0x141a9e6a3: shr r15, 0x20
    r15 = t135;

    // 0x141a9e6a7: shr r15, cl
    r15 = t136;

    // 0x141a9e6b4: xor rcx, r10
    rcx = t137;

    // 0x141a9e6b7: or rcx, rdi
    rcx = t138;

    // 0x141a9e6ba: xor r15, r14
    r15 = t139;

    // 0x141a9e6bd: imul r15, rax
    r15 = t140;

    // 0x141a9e6c1: xor r15, r9
    r15 = t141;

    // 0x141a9e6ce: xor rax, r15
    rax = t142;

    // 0x141a9e6d1: mov r8, r13
    r8 = v3382;

    // 0x141a9e6d7: mov r13, rdx
    r13 = v3060;

    // 0x141a9e6eb: sub r11, rbx
    r11 = t143;

    // 0x141a9e6f6: imul r11, rdx
    r11 = v4626;

    // 0x141a9e6fc: or rax, rcx
    rax = t144;

    // 0x141a9e6ff: sete dl
    rdx = t145;

    // 0x141a9e702: mov rdi, rdx
    rdi = v4665;

    // 0x141a9e70f: mov r10, rsi
    r10 = v4333;

    // 0x141a9e712: xor r10, rax
    r10 = t146;

    // 0x141a9e715: imul r10, rax
    r10 = t147;

    // 0x141a9e719: mov rcx, r10
    rcx = v4680;

    // 0x141a9e71c: shr rcx, 0x3c
    rcx = t148;

    // 0x141a9e720: mov rdx, r10
    rdx = v4680;

    // 0x141a9e723: shr rdx, 0x20
    rdx = t149;

    // 0x141a9e727: shr rdx, cl
    rdx = t150;

    // 0x141a9e72a: and edi, r8d
    rdi = t151;

    // 0x141a9e731: xor rdx, r10
    rdx = t152;

    // 0x141a9e734: imul rdx, rax
    rdx = t153;

    // 0x141a9e738: xor rdx, r9
    rdx = t154;

    // 0x141a9e742: mov r10, rdx
    r10 = v4739;

    // 0x141a9e745: sub r10, rbx
    r10 = t155;

    // 0x141a9e748: sub r10, r11
    r10 = t156;

    // 0x141a9e755: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3219;

    // 0x141a9e75c: mov r14, r15
    r14 = v4777;

    // 0x141a9e75f: xor r14, rax
    r14 = t157;

    // 0x141a9e762: imul r14, rax
    r14 = t158;

    // 0x141a9e766: mov rcx, r14
    rcx = v4788;

    // 0x141a9e769: shr rcx, 0x3c
    rcx = t159;

    // 0x141a9e76d: mov r9, r14
    r9 = v4788;

    // 0x141a9e770: shr r9, 0x20
    r9 = t160;

    // 0x141a9e774: shr r9, cl
    r9 = t161;

    // 0x141a9e781: add r8, r10
    r8 = t162;

    // 0x141a9e784: xor r9, r14
    r9 = t163;

    // 0x141a9e787: imul r9, rax
    r9 = t164;

    // 0x141a9e795: mov r10, r15
    r10 = v4777;

    // 0x141a9e798: mov r12, r15
    r12 = v4777;

    // 0x141a9e79b: xor r10, rax
    r10 = t165;

    // 0x141a9e79e: imul r10, rax
    r10 = t166;

    // 0x141a9e7a2: mov rcx, r10
    rcx = v4851;

    // 0x141a9e7a5: shr rcx, 0x3c
    rcx = t167;

    // 0x141a9e7a9: mov r15, r10
    r15 = v4851;

    // 0x141a9e7ac: shr r15, 0x20
    r15 = t168;

    // 0x141a9e7b0: shr r15, cl
    r15 = t169;

    // 0x141a9e7b3: xor r15, r10
    r15 = t170;

    // 0x141a9e7b6: imul r15, rax
    r15 = t171;

    // 0x141a9e7ba: xor r15, r9
    r15 = t172;

    // 0x141a9e7c7: xor r14, r15
    r14 = t173;

    // 0x141a9e7d4: mov r10, r12
    r10 = v4842;

    // 0x141a9e7d7: xor r10, rax
    r10 = t174;

    // 0x141a9e7da: imul r10, rax
    r10 = t175;

    // 0x141a9e7de: mov rcx, r10
    rcx = v4918;

    // 0x141a9e7e1: shr rcx, 0x3c
    rcx = t176;

    // 0x141a9e7e5: mov r15, r10
    r15 = v4918;

    // 0x141a9e7e8: shr r15, 0x20
    r15 = t177;

    // 0x141a9e7ec: shr r15, cl
    r15 = t178;

    // 0x141a9e7ef: xor r15, r10
    r15 = t179;

    // 0x141a9e7f2: imul r15, rax
    r15 = t180;

    // 0x141a9e7f6: xor r15, r9
    r15 = t181;

    // 0x141a9e803: xor rax, r15
    rax = t182;

    // 0x141a9e806: imul r8, rdi
    r8 = t183;

    // 0x141a9e80a: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3109;

    // 0x141a9e813: lea rsi, [r11 + r8]
    rsi = t184;

    // 0x141a9e817: add rsi, rbx
    rsi = t185;

    // 0x141a9e824: sub r10, rsi
    r10 = t186;

    // 0x141a9e835: or rax, r14
    rax = t187;

    // 0x141a9e838: sete r14b
    r14 = t188;

    // 0x141a9e846: mov r15, r12
    r15 = v4842;

    // 0x141a9e849: mov rax, r12
    rax = v4842;

    // 0x141a9e84c: xor r15, rdi
    r15 = t189;

    // 0x141a9e84f: imul r15, rdi
    r15 = t190;

    // 0x141a9e853: mov rcx, r15
    rcx = v5048;

    // 0x141a9e856: shr rcx, 0x3c
    rcx = t191;

    // 0x141a9e85a: mov r12, r15
    r12 = v5048;

    // 0x141a9e85d: shr r12, 0x20
    r12 = t192;

    // 0x141a9e861: shr r12, cl
    r12 = t193;

    // 0x141a9e864: and r14b, dl
    r14 = t194;

    // 0x141a9e867: xor r12, r15
    r12 = t195;

    // 0x141a9e86a: imul r12, rdi
    r12 = t196;

    // 0x141a9e86e: xor r12, r9
    r12 = t197;

    // 0x141a9e880: sete dil
    rdi = t198;

    // 0x141a9e884: mov r12, rdi
    r12 = v5119;

    // 0x141a9e891: xor rax, rdi
    rax = t199;

    // 0x141a9e894: imul rax, rdi
    rax = t200;

    // 0x141a9e898: mov rcx, rax
    rcx = v5132;

    // 0x141a9e89b: shr rcx, 0x3c
    rcx = t201;

    // 0x141a9e89f: mov r15, rax
    r15 = v5132;

    // 0x141a9e8a2: shr r15, 0x20
    r15 = t202;

    // 0x141a9e8a6: shr r15, cl
    r15 = t203;

    // 0x141a9e8b7: xor r15, rax
    r15 = t204;

    // 0x141a9e8ba: imul r15, rdi
    r15 = t205;

    // 0x141a9e8be: xor r15, r9
    r15 = t206;

    // 0x141a9e8c5: sub r15, rbx
    r15 = t207;

    // 0x141a9e8c8: sub r15, r11
    r15 = t208;

    // 0x141a9e8cb: sub r15, r8
    r15 = t209;

    // 0x141a9e8ce: sub r15, r10
    r15 = v5226;

    // 0x141a9e8db: add rcx, r15
    rcx = t210;

    // 0x141a9e8de: add rsi, qword ptr [rbp - 0x88]
    rsi = t211;

    // 0x141a9e8e5: add rsi, r10
    rsi = v5252;

    // 0x141a9e8f6: add rsi, rax
    rsi = t212;

    // 0x141a9e8f9: add rsi, rcx
    rsi = v5274;

    // 0x141a9e900: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3869;

    // 0x141a9e904: or rsi, qword ptr [rbp - 0x60]
    rsi = t213;

    // 0x141a9e916: mov rax, qword ptr [rbp - 0x90]
    rax = v3124;

    // 0x141a9e91d: imul rcx, rax
    rcx = t214;

    // 0x141a9e923: or rsi, qword ptr [rbp - 0x30]
    rsi = t215;

    // 0x141a9e927: setne dl
    rdx = t216;

    // 0x141a9e92a: mov r13, qword ptr [rbp - 0x40]
    r13 = v4196;

    // 0x141a9e92e: mov rsi, r13
    rsi = v5336;

    // 0x141a9e931: mov r8, qword ptr [rbp - 0x38]
    r8 = v4225;

    // 0x141a9e935: or rsi, r8
    rsi = t217;

    // 0x141a9e940: or r13, r8
    r13 = t218;

    // 0x141a9e943: mov r15, r13
    r15 = v5367;

    // 0x141a9e946: or r15, qword ptr [rbp - 8]
    r15 = t219;

    // 0x141a9e94a: or r15, rdx
    r15 = t220;

    // 0x141a9e94d: or rdx, rsi
    rdx = t221;

    // 0x141a9e950: imul rdx, rax
    rdx = t222;

    // 0x141a9e965: imul rax, rdx
    rax = t223;

    // 0x141a9e969: add rax, rcx
    rax = t224;

    // 0x141a9e973: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3892;

    // 0x141a9e97a: mov rcx, r10
    rcx = v5444;

    // 0x141a9e97d: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3152;

    // 0x141a9e984: imul rcx, rsi
    rcx = t225;

    // 0x141a9e999: imul rdx, rsi
    rdx = t226;

    // 0x141a9e9a7: imul rax, rcx
    rax = t227;

    // 0x141a9e9ab: add rdx, rax
    rdx = t228;

    // 0x141a9e9bc: imul rdi, rsi
    rdi = t229;

    // 0x141a9e9c0: add rdi, rax
    rdi = t230;

    // 0x141a9e9cd: add rbx, qword ptr [rbp - 0x58]
    rbx = t231;

    // 0x141a9e9db: mov rax, qword ptr [rbp - 0x50]
    rax = v3060;

    // 0x141a9ea04: mov r11, qword ptr [rbp - 0x70]
    r11 = v2930;

    // 0x141a9ea08: add r11, r12
    r11 = v5562;

    // 0x141a9ea0b: imul r11, r10
    r11 = t232;

    // 0x141a9ea19: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2807;

    // 0x141a9ea33: sub rsi, r11
    rsi = t233;

    // 0x141a9ea3e: lea r8, [rsi + r12]
    r8 = t234;

    // 0x141a9ea42: imul r8, r13
    r8 = t235;

    // 0x141a9ea4d: imul rbx, r10
    rbx = t236;

    // 0x141a9ea62: imul rax, r10
    rax = t237;

    // 0x141a9ea66: imul r13, qword ptr [rbp - 0x40]
    r13 = t238;

    // 0x141a9ea72: sub rdi, r13
    rdi = t239;

    // 0x141a9ea75: mov rsi, qword ptr [rbp - 8]
    rsi = v4710;

    // 0x141a9ea79: imul rdi, rsi
    rdi = t240;

    // 0x141a9ea84: sub r12, r8
    r12 = t241;

    // 0x141a9ea87: add r9, r12
    r9 = v5711;

    // 0x141a9ea8a: sub r9, r11
    r9 = t242;

    // 0x141a9ea8d: imul r9, rsi
    r9 = t243;

    // 0x141a9eaa0: or r9, rsi
    r9 = v5694;

    // 0x141a9eaa3: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3111;

    // 0x141a9eaaa: add rcx, rbx
    rcx = t244;

    // 0x141a9eabe: sub rdx, rcx
    rdx = t245;

    // 0x141a9eac1: imul rdx, rsi
    rdx = t246;

    // 0x141a9ead3: add rcx, rax
    rcx = t247;

    // 0x141a9ead6: imul rcx, qword ptr [rbp - 0x60]
    rcx = t248;

    // 0x141a9eae2: sub rax, rcx
    rax = t249;

    // 0x141a9eaef: add rcx, rax
    rcx = t250;

    // 0x141a9eaf2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4634;

    // 0x141a9eaf6: imul rcx, rdx
    rcx = v5847;

    // 0x141a9eb01: sub rax, rcx
    rax = t251;

    // 0x141a9eb0e: lea rcx, [rax + rdi]
    rcx = t252;

    // 0x141a9eb12: add rcx, 0x5f0b5
    rcx = t253;

    // 0x141a9eb19: imul rcx, rsi
    rcx = t254;

    // 0x141a9eb21: or rsi, rdx
    rsi = t255;

    // 0x141a9eb32: imul rdx, qword ptr [rbp - 0x90]
    rdx = t256;

    // 0x141a9eb3a: add rdx, r14
    rdx = t257;

    // 0x141a9eb47: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5397;

    // 0x141a9eb4b: imul rsi, rcx
    rsi = t258;

    // 0x141a9eb5d: add r11, rdx
    r11 = t259;

    // 0x141a9eb60: mov rdx, r15
    rdx = v5383;

    // 0x141a9eb63: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3137;

    // 0x141a9eb6a: imul rdx, rsi
    rdx = t260;

    // 0x141a9eb78: imul rcx, rdx
    rcx = t261;

    // 0x141a9eb8d: imul rbx, rsi
    rbx = t262;

    // 0x141a9eb9b: imul rdx, rcx
    rdx = t263;

    // 0x141a9eb9f: add rbx, rdx
    rbx = t264;

    // 0x141a9ebac: imul rcx, rsi
    rcx = t265;

    // 0x141a9ebb0: add rcx, rdx
    rcx = t266;

    // 0x141a9ebb3: mov r10, qword ptr [rbp - 0x160]
    r10 = v5009;

    // 0x141a9ebba: mov r8, r10
    r8 = v6027;

    // 0x141a9ebbd: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3150;

    // 0x141a9ebd9: imul rdx, rsi
    rdx = t267;

    // 0x141a9ebeb: add rdi, rdx
    rdi = v6050;

    // 0x141a9ebee: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3178;

    // 0x141a9ebf5: imul r15, rdx
    r15 = t268;

    // 0x141a9ec03: imul rsi, r15
    rsi = t269;

    // 0x141a9ec18: imul r14, rdx
    r14 = t270;

    // 0x141a9ec26: imul r15, rsi
    r15 = t271;

    // 0x141a9ec2a: add r14, r15
    r14 = t272;

    // 0x141a9ec37: imul rsi, rdx
    rsi = t273;

    // 0x141a9ec3b: add rsi, r15
    rsi = t274;

    // 0x141a9ec46: mov r15, r10
    r15 = v6027;

    // 0x141a9ec49: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3206;

    // 0x141a9ec77: add rdx, r8
    rdx = v6180;

    // 0x141a9ec7e: mov r15, r10
    r15 = v6027;

    // 0x141a9ec81: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3232;

    // 0x141a9ec9d: imul r8, rdx
    r8 = t275;

    // 0x141a9ecaf: add r13, r8
    r13 = v6230;

    // 0x141a9ecbc: mov r8, qword ptr [rbp - 0x28]
    r8 = v3245;

    // 0x141a9ecc0: imul r12, r8
    r12 = t276;

    // 0x141a9ecc4: sub r8, rdx
    r8 = t277;

    // 0x141a9ecc7: imul r9, r8
    r9 = t278;

    // 0x141a9eccb: add r9, rdx
    r9 = t279;

    // 0x141a9ecd2: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5533;

    // 0x141a9ecd6: sub rdx, r9
    rdx = t280;

    // 0x141a9ece3: add r15, rdx
    r15 = t281;

    // 0x141a9ece6: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5650;

    // 0x141a9eced: add rdx, qword ptr [rbp - 0x50]
    rdx = t282;

    // 0x141a9ecfb: sub r9, rdx
    r9 = t283;

    // 0x141a9ecfe: mov r8, qword ptr [rbp - 0x80]
    r8 = v5192;

    // 0x141a9ed02: sub r8, rdx
    r8 = t284;

    // 0x141a9ed05: mov rdx, r10
    rdx = v6027;

    // 0x141a9ed10: sub r8, r9
    r8 = v6329;

    // 0x141a9ed1d: add r9, r8
    r9 = t285;

    // 0x141a9ed24: sub rax, qword ptr [rbp - 0x58]
    rax = t286;

    // 0x141a9ed32: add r8, rax
    r8 = t287;

    // 0x141a9ed3d: sub rax, r8
    rax = v6383;

    // 0x141a9ed4a: add r8, rax
    r8 = t288;

    // 0x141a9ed55: sub rcx, rbx
    rcx = v6019;

    // 0x141a9ed58: mov r8, qword ptr [rbp - 0x158]
    r8 = v5163;

    // 0x141a9ed6b: sub rsi, r14
    rsi = v6117;

    // 0x141a9ed72: mov r9, qword ptr [rbp - 0x18]
    r9 = t289;

    // 0x141a9ed76: mov r10, qword ptr [rbp - 0xb0]
    r10 = v5735;

    // 0x141a9ed7d: sub r9, r10
    r9 = t290;

    // 0x141a9ed88: mov rax, rdx
    rax = v6337;

    // 0x141a9ed8b: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5711;

    // 0x141a9ed8f: sub rdx, qword ptr [rbp - 0x70]
    rdx = t291;

    // 0x141a9ed93: sub rdx, r10
    rdx = t292;

    // 0x141a9ed96: sub rdx, r9
    rdx = v6522;

    // 0x141a9edb7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6190;

    // 0x141a9edcd: imul r10, qword ptr [rbp - 0xa8]
    r10 = t293;

    // 0x141a9ede1: sub r12, qword ptr [rbp - 0x38]
    r12 = t294;

    // 0x141a9ede5: sub r12, r15
    r12 = v6598;

    // 0x141a9edec: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6364;

    // 0x141a9edf8: mov rdx, qword ptr [rbp - 8]
    rdx = v6426;

    // 0x141a9ee04: mov rdx, r8
    rdx = v6457;

    // 0x141a9ee07: or rdx, rax
    rdx = v6510;

    // 0x141a9ee14: imul rax, qword ptr [rbp - 0x90]
    rax = t295;

    // 0x141a9ee1c: mov r8, qword ptr [rbp - 0x30]
    r8 = v5943;

    // 0x141a9ee20: add r11, r8
    r11 = t296;

    // 0x141a9ee23: add rax, r8
    rax = t297;

    // 0x141a9ee26: imul r11, qword ptr [rbp - 0x48]
    r11 = t298;

    // 0x141a9ee2b: mov r8, qword ptr [rbp - 0x150]
    r8 = v5425;

    // 0x141a9ee32: add r8, r11
    r8 = t299;

    // 0x141a9ee35: sub rax, r11
    rax = t300;

    // 0x141a9ee3c: add rax, r8
    rax = v6691;

    // 0x141a9ee3f: mov r8, qword ptr [rbp - 0x170]
    r8 = v2673;

    // 0x141a9ee46: mov r11, qword ptr [rbp - 0x68]
    r11 = v5282;

    // 0x141a9ee5e: imul rax, qword ptr [rbp - 0xc0]
    rax = t301;

    // 0x141a9ee66: mov r11, qword ptr [rbp - 0xf8]
    r11 = v5978;

    // 0x141a9ee6d: add r11, rax
    r11 = t302;

    // 0x141a9ee70: add r11, rbx
    r11 = v6760;

    // 0x141a9ee73: add rcx, r11
    rcx = v6768;

    // 0x141a9ee8c: add rax, qword ptr [rbp - 0x98]
    rax = v3150;

    // 0x141a9ee93: add rdi, rax
    rdi = v6801;

    // 0x141a9eea4: imul rax, qword ptr [rbp - 0xa0]
    rax = t303;

    // 0x141a9eeb6: imul rcx, qword ptr [rbp - 0x148]
    rcx = t304;

    // 0x141a9eebe: add rcx, rax
    rcx = t305;

    // 0x141a9eec1: mov rdi, qword ptr [rbp - 0x118]
    rdi = v5671;

    // 0x141a9eec8: add rcx, rdi
    rcx = t306;

    // 0x141a9eecb: mov rax, qword ptr [rbp - 0x40]
    rax = v5477;

    // 0x141a9eecf: sub rax, rdi
    rax = t307;

    // 0x141a9eed2: mov rdi, qword ptr [rbp - 0x120]
    rdi = v5696;

    // 0x141a9eed9: add rcx, rdi
    rcx = t308;

    // 0x141a9eedc: sub rax, rdi
    rax = t309;

    // 0x141a9eee3: add rax, rcx
    rax = v6870;

    // 0x141a9eefa: imul rax, qword ptr [rbp - 0xc8]
    rax = t310;

    // 0x141a9ef02: mov rcx, qword ptr [rbp - 0x100]
    rcx = v6076;

    // 0x141a9ef09: add rcx, rax
    rcx = t311;

    // 0x141a9ef0c: add rcx, r14
    rcx = v6924;

    // 0x141a9ef0f: add rsi, rcx
    rsi = v6932;

    // 0x141a9ef19: mov rax, qword ptr [rbp - 0x128]
    rax = v5635;

    // 0x141a9ef20: add rax, qword ptr [rbp - 0x70]
    rax = t312;

    // 0x141a9ef24: add rax, qword ptr [rbp - 0xb0]
    rax = t313;

    // 0x141a9ef2b: add rax, qword ptr [rbp - 0x18]
    rax = v6969;

    // 0x141a9ef2f: mov rcx, rax
    rcx = v6977;

    // 0x141a9ef3c: add rax, rcx
    rax = t314;

    // 0x141a9ef3f: add rax, qword ptr [rbp - 0x20]
    rax = v6989;

    // 0x141a9ef54: mov rax, qword ptr [rbp - 0xb8]
    rax = v3892;

    // 0x141a9ef5b: imul rcx, rax
    rcx = t315;

    // 0x141a9ef6d: mov rbx, qword ptr [rbp - 0x180]
    rbx = v2820;

    // 0x141a9ef74: imul rdi, rbx
    rdi = t316;

    // 0x141a9ef78: imul rax, rbx
    rax = t317;

    // 0x141a9ef7c: mov r11, rax
    r11 = v7034;

    // 0x141a9ef89: imul r11, r14
    r11 = t318;

    // 0x141a9ef8d: add r11, rdi
    r11 = t319;

    // 0x141a9ef90: imul rax, rsi
    rax = t320;

    // 0x141a9ef94: mov rsi, qword ptr [rbp - 0x188]
    rsi = v2980;

    // 0x141a9ef9b: add rsi, rax
    rsi = t321;

    // 0x141a9ef9e: imul rsi, qword ptr [rbp - 0x60]
    rsi = t322;

    // 0x141a9efa3: or rdx, qword ptr [rbp - 0x48]
    rdx = v5907;

    // 0x141a9efa7: imul rbx, r14
    rbx = t323;

    // 0x141a9efab: add rbx, rax
    rbx = t324;

    // 0x141a9efae: add r11, rsi
    r11 = t325;

    // 0x141a9efb1: sub rbx, rsi
    rbx = t326;

    // 0x141a9efb4: imul rbx, rdx
    rbx = t327;

    // 0x141a9efb8: add rbx, r11
    rbx = t328;

    // 0x141a9efc2: add r9, qword ptr [rbp - 0xe0]
    r9 = v3193;

    // 0x141a9efe2: add rax, qword ptr [rbp - 0xd0]
    rax = v3206;

    // 0x141a9efe9: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6565;

    // 0x141a9efed: add rsi, rax
    rsi = v7155;

    // 0x141a9eff7: add r10, qword ptr [rbp - 0xa8]
    r10 = v3219;

    // 0x141a9f017: add rax, qword ptr [rbp - 0xd8]
    rax = v3232;

    // 0x141a9f01e: add r13, rax
    r13 = v7209;

    // 0x141a9f028: add r15, qword ptr [rbp - 0x38]
    r15 = v6268;

    // 0x141a9f02c: add r15, r12
    r15 = v7236;

    // 0x141a9f036: mov rax, qword ptr [rbp - 0x50]
    rax = v5797;

    // 0x141a9f03a: add rax, qword ptr [rbp - 0x130]
    rax = t329;

    // 0x141a9f041: add rax, qword ptr [rbp - 0x78]
    rax = v7265;

    // 0x141a9f045: mov rsi, rax
    rsi = v7273;

    // 0x141a9f052: add rax, rsi
    rax = t330;

    // 0x141a9f055: add rax, qword ptr [rbp - 0x28]
    rax = v7285;

    // 0x141a9f071: add rax, qword ptr [rbp - 0x168]
    rax = t331;

    // 0x141a9f07f: add rcx, qword ptr [rbp - 0x178]
    rcx = t332;

    // 0x141a9f086: add rcx, qword ptr [rbp - 0x140]
    rcx = t333;

    // 0x141a9f08d: add rcx, qword ptr [rbp - 0x138]
    rcx = t334;

    // 0x141a9f094: add rcx, qword ptr [rbp - 0x58]
    rcx = t335;

    // 0x141a9f098: add rcx, qword ptr [rbp - 0x80]
    rcx = v7365;

    // 0x141a9f09c: add rcx, qword ptr [rbp - 8]
    rcx = v7373;

    // 0x141a9f0aa: add rax, rcx
    rax = t336;

    // 0x141a9f0ad: add rax, qword ptr [rbp - 0x68]
    rax = t337;

    // 0x141a9f0b1: mov r12, r8
    r12 = v6719;

    // 0x141a9f0bb: pop rbp
    rbp = v2057;

    // 0x140486c52: mov rsp, r12
    rsp = v7407;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6711;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6776;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6809;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6890;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6940;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6997;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7111;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7130;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7165;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7184;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7217;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7244;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v7435;

    // 0x14001610f: mov r9, rcx
    r9 = v7435;

    // 0x140016112: imul r9, r8
    r9 = t338;

    // 0x140016116: mov r10, r9
    r10 = v7551;

    // 0x140016119: shr r10, 0x20
    r10 = t339;

    // 0x14001611d: mov rcx, r9
    rcx = v7551;

    // 0x140016120: shr rcx, 0x3c
    rcx = t340;

    // 0x140016124: shr r10, cl
    r10 = t341;

    // 0x140016127: xor r10, r9
    r10 = t342;

    // 0x14001612a: imul r10, r8
    r10 = t343;

    // 0x14001612e: xor r10, rax
    r10 = t344;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t345;

    // 0x140016147: imul rdx, r10
    rdx = t346;

    // 0x140016155: xor rcx, rax
    rcx = t347;

    // 0x140016158: xor rcx, rdx
    rcx = t348;

    // 0x140016165: imul rax, r10
    rax = t349;

    // 0x140016170: sub rdx, rax
    rdx = t350;

    // 0x1400bd968: mov rsi, rcx
    rsi = v7617;

    // 0x1400bd975: mov rdx, rcx
    rdx = v7617;

    // 0x1400bd978: imul rdx, rax
    rdx = t351;

    // 0x1400bd97c: mov r15, rdx
    r15 = v7762;

    // 0x1400bd97f: shr r15, 0x20
    r15 = t352;

    // 0x1400bd983: mov rcx, rdx
    rcx = v7762;

    // 0x1400bd986: shr rcx, 0x3c
    rcx = t353;

    // 0x1400bd98a: shr r15, cl
    r15 = t354;

    // 0x1400bd997: xor r15, rdx
    r15 = t355;

    // 0x1400bd99a: imul r15, rax
    r15 = t356;

    // 0x1400bd99e: xor r15, rsi
    r15 = t357;

    // 0x1400bd9a1: imul r14, r15
    r14 = t358;

    // 0x1400bd9ac: neg r14
    r14 = t359;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    rbx = t360;

    // 0x1400bd9ba: mov ecx, ebx
    rcx = t360;

    // 0x1400bd9bc: xor ecx, eax
    rcx = t361;

    // 0x1400bd9d4: imul rax, r15
    rax = t362;

    // 0x1400bd9df: neg rax
    rax = t363;

    // 0x1400bd9f0: imul rax, r15
    rax = t364;

    // 0x1400bd9fb: neg rax
    rax = t365;

    // 0x1400bda0c: imul rax, r15
    rax = t366;

    // 0x1400bda1a: xor r8, rsi
    r8 = t367;

    // 0x1400bda1d: xor r8, rax
    r8 = t368;

    // 0x1400bda3b: imul rax, r15
    rax = t369;

    // 0x1400bda46: sub r10, rax
    r10 = t370;

    // 0x14014ff78: mov rsi, r8
    rsi = v7902;

    // 0x14014ff7b: mov rax, rcx
    rax = v7918;

    // 0x14014ff88: mov r10, rsi
    r10 = v8009;

    // 0x14014ff8b: imul r10, r8
    r10 = t371;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8017;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t372;

    // 0x14014ff96: mov rcx, r10
    rcx = v8017;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t373;

    // 0x14014ff9d: shr rbx, cl
    rbx = t374;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7885;

    // 0x14014ffa3: xor rbx, r10
    rbx = t375;

    // 0x14014ffa6: imul rbx, r8
    rbx = t376;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t377;

    // 0x14014ffb1: or rax, r9
    rax = v7911;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t378;

    // 0x14014ffc9: neg rcx
    rcx = t379;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t380;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t381;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t382;

    // 0x14014fff8: imul rdx, rbx
    rdx = t383;

    // 0x140150003: sub r9, rdx
    r9 = t384;

    // 0x140150006: mov rdx, rax
    rdx = v8073;

    // 0x140097d90: push rbx
    rsp = 0x7fff001feeb0;

    // 0x140097d91: mov r9, rdx
    r9 = v8136;

    // 0x140097d94: mov rax, rcx
    rax = v8113;

    // 0x140097da1: mov r10, rcx
    r10 = v8113;

    // 0x140097da4: imul r10, rdx
    r10 = t385;

    // 0x140097da8: mov rsi, r10
    rsi = v8194;

    // 0x140097dab: shr rsi, 0x20
    rsi = t386;

    // 0x140097daf: mov rcx, r10
    rcx = v8194;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t387;

    // 0x140097db6: shr rsi, cl
    rsi = t388;

    // 0x140097db9: xor rsi, r10
    rsi = t389;

    // 0x140097dbc: imul rsi, rdx
    rsi = t390;

    // 0x140097dc0: xor rsi, rax
    rsi = t391;

    // 0x140097dcd: imul rax, rsi
    rax = t392;

    // 0x140097ddb: xor rcx, rax
    rcx = t393;

    // 0x140097de8: imul rax, rsi
    rax = t394;

    // 0x140097df6: xor r11, rax
    r11 = t395;

    // 0x140097e03: imul rax, rsi
    rax = t396;

    // 0x140097e11: xor rsi, rax
    rsi = t397;

    // 0x140097e14: mov r10, rcx
    r10 = v8249;

    // 0x140097e1c: mov rax, r10
    rax = v8286;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t398;
    *(uint8_t*)0x7fff001fee4e = t399;
    *(uint8_t*)0x7fff001fee4d = t400;
    *(uint8_t*)0x7fff001fee4c = t401;
    *(uint8_t*)0x7fff001fee4b = t402;
    *(uint8_t*)0x7fff001fee4a = t403;
    *(uint8_t*)0x7fff001fee49 = t404;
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
    *(uint8_t*)0x7fff001fee77 = t405;
    *(uint8_t*)0x7fff001fee76 = t406;
    *(uint8_t*)0x7fff001fee75 = t407;
    *(uint8_t*)0x7fff001fee74 = t408;
    *(uint8_t*)0x7fff001fee73 = t409;
    *(uint8_t*)0x7fff001fee72 = t410;
    *(uint8_t*)0x7fff001fee71 = t411;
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
    *(uint8_t*)0x7fff001fee97 = t412;
    *(uint8_t*)0x7fff001fee96 = t413;
    *(uint8_t*)0x7fff001fee95 = t414;
    *(uint8_t*)0x7fff001fee94 = t415;
    *(uint8_t*)0x7fff001fee93 = t416;
    *(uint8_t*)0x7fff001fee92 = t417;
    *(uint8_t*)0x7fff001fee91 = t418;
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
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t419;
    *(uint8_t*)0x7fff001feece = t420;
    *(uint8_t*)0x7fff001feecd = t421;
    *(uint8_t*)0x7fff001feecc = t422;
    *(uint8_t*)0x7fff001feecb = t423;
    *(uint8_t*)0x7fff001feeca = t424;
    *(uint8_t*)0x7fff001feec9 = t425;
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
    *(uint8_t*)0x7fff001fee27 = t426;
    *(uint8_t*)0x7fff001fee26 = t427;
    *(uint8_t*)0x7fff001fee25 = t428;
    *(uint8_t*)0x7fff001fee24 = t429;
    *(uint8_t*)0x7fff001fee23 = t430;
    *(uint8_t*)0x7fff001fee22 = t431;
    *(uint8_t*)0x7fff001fee21 = t432;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t433;
    *(uint8_t*)0x7fff001fef2e = t434;
    *(uint8_t*)0x7fff001fef2d = t435;
    *(uint8_t*)0x7fff001fef2c = t436;
    *(uint8_t*)0x7fff001fef2b = t437;
    *(uint8_t*)0x7fff001fef2a = t438;
    *(uint8_t*)0x7fff001fef29 = t439;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t440;
    *(uint8_t*)0x7fff001fef3e = t441;
    *(uint8_t*)0x7fff001fef3d = t442;
    *(uint8_t*)0x7fff001fef3c = t443;
    *(uint8_t*)0x7fff001fef3b = t444;
    *(uint8_t*)0x7fff001fef3a = t445;
    *(uint8_t*)0x7fff001fef39 = t446;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t447;
    *(uint8_t*)0x7fff001fef46 = t448;
    *(uint8_t*)0x7fff001fef45 = t449;
    *(uint8_t*)0x7fff001fef44 = t450;
    *(uint8_t*)0x7fff001fef43 = t451;
    *(uint8_t*)0x7fff001fef42 = t452;
    *(uint8_t*)0x7fff001fef41 = t453;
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
    *(uint8_t*)0x7fff001fef67 = t454;
    *(uint8_t*)0x7fff001fef66 = t455;
    *(uint8_t*)0x7fff001fef65 = t456;
    *(uint8_t*)0x7fff001fef64 = t457;
    *(uint8_t*)0x7fff001fef63 = t458;
    *(uint8_t*)0x7fff001fef62 = t459;
    *(uint8_t*)0x7fff001fef61 = t460;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t461;
    *(uint8_t*)0x7fff001fef96 = t462;
    *(uint8_t*)0x7fff001fef95 = t463;
    *(uint8_t*)0x7fff001fef94 = t464;
    *(uint8_t*)0x7fff001fef93 = t465;
    *(uint8_t*)0x7fff001fef92 = t466;
    *(uint8_t*)0x7fff001fef91 = t467;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t468;
    *(uint8_t*)0x7fff001fef9e = t469;
    *(uint8_t*)0x7fff001fef9d = t470;
    *(uint8_t*)0x7fff001fef9c = t471;
    *(uint8_t*)0x7fff001fef9b = t472;
    *(uint8_t*)0x7fff001fef9a = t473;
    *(uint8_t*)0x7fff001fef99 = t474;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t475;
    *(uint8_t*)0x7fff001fefb6 = t476;
    *(uint8_t*)0x7fff001fefb5 = t477;
    *(uint8_t*)0x7fff001fefb4 = t478;
    *(uint8_t*)0x7fff001fefb3 = t479;
    *(uint8_t*)0x7fff001fefb2 = t480;
    *(uint8_t*)0x7fff001fefb1 = t481;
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

    // 0x1403f91cf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1424f31bc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1424f31ca: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1424f31df: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141a9e079: push rbp
    *(uint8_t*)0x7fff001fee37 = t454;
    *(uint8_t*)0x7fff001fee36 = t455;
    *(uint8_t*)0x7fff001fee35 = t456;
    *(uint8_t*)0x7fff001fee34 = t457;
    *(uint8_t*)0x7fff001fee33 = t458;
    *(uint8_t*)0x7fff001fee32 = t459;
    *(uint8_t*)0x7fff001fee31 = t460;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a9e094: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2807;

    // 0x141a9e0a0: mov qword ptr [rbp - 0x180], r14
    *(uint8_t*)0x7fff001fecb7 = t482;
    *(uint8_t*)0x7fff001fecb6 = t483;
    *(uint8_t*)0x7fff001fecb5 = t484;
    *(uint8_t*)0x7fff001fecb4 = t485;
    *(uint8_t*)0x7fff001fecb3 = t486;
    *(uint8_t*)0x7fff001fecb2 = t487;
    *(uint8_t*)0x7fff001fecb1 = t488;
    *(uint64_t*)0x7fff001fecb0 = v2820;

    // 0x141a9e0c8: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x8c46bd8a99e23c9c;

    // 0x141a9e0f6: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2865;

    // 0x141a9e10e: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v2930;

    // 0x141a9e149: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t489;
    *(uint8_t*)0x7fff001fecae = t490;
    *(uint8_t*)0x7fff001fecad = t491;
    *(uint8_t*)0x7fff001fecac = t492;
    *(uint8_t*)0x7fff001fecab = t493;
    *(uint8_t*)0x7fff001fecaa = t494;
    *(uint8_t*)0x7fff001feca9 = t495;
    *(uint64_t*)0x7fff001feca8 = v2980;

    // 0x141a9e161: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x6e63de9ce42c6ffd;

    // 0x141a9e174: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x6e63de9ce42c6ffe;

    // 0x141a9e17d: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3036;

    // 0x141a9e1b4: cmp rcx, r9
    *(bytes<0>*)<sym> = 0xfb52dc95115b1074;

    // 0x141a9e1bf: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xd0;
    *(uint8_t*)0x7fff001fedae = 0x17;
    *(uint8_t*)0x7fff001fedad = 0xdd;
    *(uint8_t*)0x7fff001fedac = 0x5;
    *(uint8_t*)0x7fff001fedab = 0x66;
    *(uint8_t*)0x7fff001fedaa = 0x7d;
    *(uint8_t*)0x7fff001feda9 = 0xef;
    *(uint64_t*)0x7fff001feda8 = v3111;

    // 0x141a9e1cb: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t496;
    *(uint8_t*)0x7fff001feda6 = t497;
    *(uint8_t*)0x7fff001feda5 = t498;
    *(uint8_t*)0x7fff001feda4 = t499;
    *(uint8_t*)0x7fff001feda3 = t500;
    *(uint8_t*)0x7fff001feda2 = t501;
    *(uint8_t*)0x7fff001feda1 = t502;
    *(uint64_t*)0x7fff001feda0 = v3124;

    // 0x141a9e1d7: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t503;
    *(uint8_t*)0x7fff001fed76 = t504;
    *(uint8_t*)0x7fff001fed75 = t505;
    *(uint8_t*)0x7fff001fed74 = t506;
    *(uint8_t*)0x7fff001fed73 = t507;
    *(uint8_t*)0x7fff001fed72 = t508;
    *(uint8_t*)0x7fff001fed71 = t509;
    *(uint64_t*)0x7fff001fed70 = v3137;

    // 0x141a9e1eb: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t510;
    *(uint8_t*)0x7fff001fed96 = t511;
    *(uint8_t*)0x7fff001fed95 = t512;
    *(uint8_t*)0x7fff001fed94 = t513;
    *(uint8_t*)0x7fff001fed93 = t514;
    *(uint8_t*)0x7fff001fed92 = t515;
    *(uint8_t*)0x7fff001fed91 = t516;
    *(uint64_t*)0x7fff001fed90 = v3152;

    // 0x141a9e1fa: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x40;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x3d;
    *(uint64_t*)0x7fff001fecb8 = v3165;

    // 0x141a9e209: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t517;
    *(uint8_t*)0x7fff001fed6e = t518;
    *(uint8_t*)0x7fff001fed6d = t519;
    *(uint8_t*)0x7fff001fed6c = t520;
    *(uint8_t*)0x7fff001fed6b = t521;
    *(uint8_t*)0x7fff001fed6a = t522;
    *(uint8_t*)0x7fff001fed69 = t523;
    *(uint64_t*)0x7fff001fed68 = v3178;

    // 0x141a9e220: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3193;

    // 0x141a9e22f: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3206;

    // 0x141a9e23e: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = t524;
    *(uint8_t*)0x7fff001fed8e = t525;
    *(uint8_t*)0x7fff001fed8d = t526;
    *(uint8_t*)0x7fff001fed8c = t527;
    *(uint8_t*)0x7fff001fed8b = t528;
    *(uint8_t*)0x7fff001fed8a = t529;
    *(uint8_t*)0x7fff001fed89 = t530;
    *(uint64_t*)0x7fff001fed88 = v3219;

    // 0x141a9e24d: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t531;
    *(uint8_t*)0x7fff001fed5e = t532;
    *(uint8_t*)0x7fff001fed5d = t533;
    *(uint8_t*)0x7fff001fed5c = t534;
    *(uint8_t*)0x7fff001fed5b = t535;
    *(uint8_t*)0x7fff001fed5a = t536;
    *(uint8_t*)0x7fff001fed59 = t537;
    *(uint64_t*)0x7fff001fed58 = v3232;

    // 0x141a9e25c: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t538;
    *(uint8_t*)0x7fff001fee0e = t539;
    *(uint8_t*)0x7fff001fee0d = t540;
    *(uint8_t*)0x7fff001fee0c = t541;
    *(uint8_t*)0x7fff001fee0b = t542;
    *(uint8_t*)0x7fff001fee0a = t543;
    *(uint8_t*)0x7fff001fee09 = t544;
    *(uint64_t*)0x7fff001fee08 = v3245;

    // 0x141a9e260: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x141a9e271: mov qword ptr [r12 + r8], rbx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v2930;

    // 0x141a9e29b: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t545;
    *(uint8_t*)0x7fff001fed9e = t546;
    *(uint8_t*)0x7fff001fed9d = t547;
    *(uint8_t*)0x7fff001fed9c = t548;
    *(uint8_t*)0x7fff001fed9b = t549;
    *(uint8_t*)0x7fff001fed9a = t550;
    *(uint8_t*)0x7fff001fed99 = t551;
    *(uint64_t*)0x7fff001fed98 = v3150;

    // 0x141a9e2ca: mov qword ptr [r11 + r10], r8
    *(uint8_t*)0x7fff001ff00f = t552;
    *(uint8_t*)0x7fff001ff00e = t553;
    *(uint8_t*)0x7fff001ff00d = t554;
    *(uint8_t*)0x7fff001ff00c = t555;
    *(uint8_t*)0x7fff001ff00b = t556;
    *(uint8_t*)0x7fff001ff00a = t557;
    *(uint8_t*)0x7fff001ff009 = t558;
    *(uint64_t*)0x7fff001ff008 = v3388;

    // 0x141a9e312: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3109;

    // 0x141a9e322: mov dword ptr [rax + rcx], r8d
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x141a9e3f4: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t559;
    *(uint8_t*)0x7fff001fedd6 = t560;
    *(uint8_t*)0x7fff001fedd5 = t561;
    *(uint8_t*)0x7fff001fedd4 = t562;
    *(uint8_t*)0x7fff001fedd3 = t563;
    *(uint8_t*)0x7fff001fedd2 = t564;
    *(uint8_t*)0x7fff001fedd1 = t565;
    *(uint64_t*)0x7fff001fedd0 = v3709;

    // 0x141a9e40f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t566;
    *(uint8_t*)0x7fff001fee06 = t567;
    *(uint8_t*)0x7fff001fee05 = t568;
    *(uint8_t*)0x7fff001fee04 = t569;
    *(uint8_t*)0x7fff001fee03 = t570;
    *(uint8_t*)0x7fff001fee02 = t571;
    *(uint8_t*)0x7fff001fee01 = t572;
    *(uint64_t*)0x7fff001fee00 = v3749;

    // 0x141a9e416: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t573;
    *(uint8_t*)0x7fff001fedde = t574;
    *(uint8_t*)0x7fff001feddd = t575;
    *(uint8_t*)0x7fff001feddc = t576;
    *(uint8_t*)0x7fff001feddb = t577;
    *(uint8_t*)0x7fff001fedda = t578;
    *(uint8_t*)0x7fff001fedd9 = t579;
    *(uint64_t*)0x7fff001fedd8 = v3767;

    // 0x141a9e46a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t580;
    *(uint8_t*)0x7fff001fedee = t581;
    *(uint8_t*)0x7fff001feded = t582;
    *(uint8_t*)0x7fff001fedec = t583;
    *(uint8_t*)0x7fff001fedeb = t584;
    *(uint8_t*)0x7fff001fedea = t585;
    *(uint8_t*)0x7fff001fede9 = t586;
    *(uint64_t*)0x7fff001fede8 = v3869;

    // 0x141a9e476: and eax, r11d
    *(bytes<0>*)<sym> = t587;

    // 0x141a9e47c: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t588;
    *(uint8_t*)0x7fff001fed7e = t589;
    *(uint8_t*)0x7fff001fed7d = t590;
    *(uint8_t*)0x7fff001fed7c = t591;
    *(uint8_t*)0x7fff001fed7b = t592;
    *(uint8_t*)0x7fff001fed7a = t593;
    *(uint8_t*)0x7fff001fed79 = t594;
    *(uint64_t*)0x7fff001fed78 = v3892;

    // 0x141a9e585: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4196;

    // 0x141a9e598: and ecx, edi
    *(bytes<0>*)<sym> = t595;

    // 0x141a9e59d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t596;
    *(uint8_t*)0x7fff001fedfe = t597;
    *(uint8_t*)0x7fff001fedfd = t598;
    *(uint8_t*)0x7fff001fedfc = t599;
    *(uint8_t*)0x7fff001fedfb = t600;
    *(uint8_t*)0x7fff001fedfa = t601;
    *(uint8_t*)0x7fff001fedf9 = t602;
    *(uint64_t*)0x7fff001fedf8 = v4225;

    // 0x141a9e6da: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3060;

    // 0x141a9e6f2: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4634;

    // 0x141a9e72a: and edi, r8d
    *(bytes<0>*)<sym> = t603;

    // 0x141a9e72d: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t604;
    *(uint8_t*)0x7fff001fee2e = t605;
    *(uint8_t*)0x7fff001fee2d = t606;
    *(uint8_t*)0x7fff001fee2c = t607;
    *(uint8_t*)0x7fff001fee2b = t608;
    *(uint8_t*)0x7fff001fee2a = t609;
    *(uint8_t*)0x7fff001fee29 = t610;
    *(uint64_t*)0x7fff001fee28 = v4710;

    // 0x141a9e73b: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t611;
    *(uint8_t*)0x7fff001fecce = t612;
    *(uint8_t*)0x7fff001feccd = t613;
    *(uint8_t*)0x7fff001feccc = t614;
    *(uint8_t*)0x7fff001feccb = t615;
    *(uint8_t*)0x7fff001fecca = t616;
    *(uint8_t*)0x7fff001fecc9 = t617;
    *(uint64_t*)0x7fff001fecc8 = v4739;

    // 0x141a9e82a: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5009;

    // 0x141a9e87d: cmp r12, rcx
    *(bytes<0>*)<sym> = t618;

    // 0x141a9e8b0: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5163;

    // 0x141a9e8c1: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t619;
    *(uint8_t*)0x7fff001fedb6 = t620;
    *(uint8_t*)0x7fff001fedb5 = t621;
    *(uint8_t*)0x7fff001fedb4 = t622;
    *(uint8_t*)0x7fff001fedb3 = t623;
    *(uint8_t*)0x7fff001fedb2 = t624;
    *(uint8_t*)0x7fff001fedb1 = t625;
    *(uint64_t*)0x7fff001fedb0 = v5192;

    // 0x141a9e8fc: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t626;
    *(uint8_t*)0x7fff001fedce = t627;
    *(uint8_t*)0x7fff001fedcd = t628;
    *(uint8_t*)0x7fff001fedcc = t629;
    *(uint8_t*)0x7fff001fedcb = t630;
    *(uint8_t*)0x7fff001fedca = t631;
    *(uint8_t*)0x7fff001fedc9 = t632;
    *(uint64_t*)0x7fff001fedc8 = v5282;

    // 0x141a9e938: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t633;
    *(uint8_t*)0x7fff001fedd6 = t634;
    *(uint8_t*)0x7fff001fedd5 = t635;
    *(uint8_t*)0x7fff001fedd4 = t636;
    *(uint8_t*)0x7fff001fedd3 = t637;
    *(uint8_t*)0x7fff001fedd2 = t638;
    *(uint8_t*)0x7fff001fedd1 = t639;
    *(uint64_t*)0x7fff001fedd0 = v5342;

    // 0x141a9e954: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t640;
    *(uint8_t*)0x7fff001fee06 = t641;
    *(uint8_t*)0x7fff001fee05 = t642;
    *(uint8_t*)0x7fff001fee04 = t643;
    *(uint8_t*)0x7fff001fee03 = t644;
    *(uint8_t*)0x7fff001fee02 = t645;
    *(uint8_t*)0x7fff001fee01 = t646;
    *(uint64_t*)0x7fff001fee00 = v5397;

    // 0x141a9e96c: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t647;
    *(uint8_t*)0x7fff001fece6 = t648;
    *(uint8_t*)0x7fff001fece5 = t649;
    *(uint8_t*)0x7fff001fece4 = t650;
    *(uint8_t*)0x7fff001fece3 = t651;
    *(uint8_t*)0x7fff001fece2 = t652;
    *(uint8_t*)0x7fff001fece1 = t653;
    *(uint64_t*)0x7fff001fece0 = v5425;

    // 0x141a9e988: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t654;
    *(uint8_t*)0x7fff001fecee = t655;
    *(uint8_t*)0x7fff001feced = t656;
    *(uint8_t*)0x7fff001fecec = t657;
    *(uint8_t*)0x7fff001feceb = t658;
    *(uint8_t*)0x7fff001fecea = t659;
    *(uint8_t*)0x7fff001fece9 = t660;
    *(uint64_t*)0x7fff001fece8 = v5450;

    // 0x141a9e9ae: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t661;
    *(uint8_t*)0x7fff001fedf6 = t662;
    *(uint8_t*)0x7fff001fedf5 = t663;
    *(uint8_t*)0x7fff001fedf4 = t664;
    *(uint8_t*)0x7fff001fedf3 = t665;
    *(uint8_t*)0x7fff001fedf2 = t666;
    *(uint8_t*)0x7fff001fedf1 = t667;
    *(uint64_t*)0x7fff001fedf0 = v5477;

    // 0x141a9e9ef: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5533;

    // 0x141a9ea2f: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v5588;

    // 0x141a9ea36: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t668;
    *(uint8_t*)0x7fff001fee1e = t669;
    *(uint8_t*)0x7fff001fee1d = t670;
    *(uint8_t*)0x7fff001fee1c = t671;
    *(uint8_t*)0x7fff001fee1b = t672;
    *(uint8_t*)0x7fff001fee1a = t673;
    *(uint8_t*)0x7fff001fee19 = t674;
    *(uint64_t*)0x7fff001fee18 = v5603;

    // 0x141a9ea3a: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t675;
    *(uint8_t*)0x7fff001fedc6 = t676;
    *(uint8_t*)0x7fff001fedc5 = t677;
    *(uint8_t*)0x7fff001fedc4 = t678;
    *(uint8_t*)0x7fff001fedc3 = t679;
    *(uint8_t*)0x7fff001fedc2 = t680;
    *(uint8_t*)0x7fff001fedc1 = t681;
    *(uint64_t*)0x7fff001fedc0 = v5574;

    // 0x141a9ea46: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t682;
    *(uint8_t*)0x7fff001fed0e = t683;
    *(uint8_t*)0x7fff001fed0d = t684;
    *(uint8_t*)0x7fff001fed0c = t685;
    *(uint8_t*)0x7fff001fed0b = t686;
    *(uint8_t*)0x7fff001fed0a = t687;
    *(uint8_t*)0x7fff001fed09 = t688;
    *(uint64_t*)0x7fff001fed08 = v5635;

    // 0x141a9ea51: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t689;
    *(uint8_t*)0x7fff001fed4e = t690;
    *(uint8_t*)0x7fff001fed4d = t691;
    *(uint8_t*)0x7fff001fed4c = t692;
    *(uint8_t*)0x7fff001fed4b = t693;
    *(uint8_t*)0x7fff001fed4a = t694;
    *(uint8_t*)0x7fff001fed49 = t695;
    *(uint64_t*)0x7fff001fed48 = v5650;

    // 0x141a9ea6b: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = t696;
    *(uint8_t*)0x7fff001fed1e = t697;
    *(uint8_t*)0x7fff001fed1d = t698;
    *(uint8_t*)0x7fff001fed1c = t699;
    *(uint8_t*)0x7fff001fed1b = t700;
    *(uint8_t*)0x7fff001fed1a = t701;
    *(uint8_t*)0x7fff001fed19 = t702;
    *(uint64_t*)0x7fff001fed18 = v5671;

    // 0x141a9ea7d: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t703;
    *(uint8_t*)0x7fff001fed16 = t704;
    *(uint8_t*)0x7fff001fed15 = t705;
    *(uint8_t*)0x7fff001fed14 = t706;
    *(uint8_t*)0x7fff001fed13 = t707;
    *(uint8_t*)0x7fff001fed12 = t708;
    *(uint8_t*)0x7fff001fed11 = t709;
    *(uint64_t*)0x7fff001fed10 = v5696;

    // 0x141a9ea91: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t710;
    *(uint8_t*)0x7fff001fed86 = t711;
    *(uint8_t*)0x7fff001fed85 = t712;
    *(uint8_t*)0x7fff001fed84 = t713;
    *(uint8_t*)0x7fff001fed83 = t714;
    *(uint8_t*)0x7fff001fed82 = t715;
    *(uint8_t*)0x7fff001fed81 = t716;
    *(uint64_t*)0x7fff001fed80 = v5735;

    // 0x141a9eaad: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t717;
    *(uint8_t*)0x7fff001fed06 = t718;
    *(uint8_t*)0x7fff001fed05 = t719;
    *(uint8_t*)0x7fff001fed04 = t720;
    *(uint8_t*)0x7fff001fed03 = t721;
    *(uint8_t*)0x7fff001fed02 = t722;
    *(uint8_t*)0x7fff001fed01 = t723;
    *(uint64_t*)0x7fff001fed00 = v5768;

    // 0x141a9eac5: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t724;
    *(uint8_t*)0x7fff001fede6 = t725;
    *(uint8_t*)0x7fff001fede5 = t726;
    *(uint8_t*)0x7fff001fede4 = t727;
    *(uint8_t*)0x7fff001fede3 = t728;
    *(uint8_t*)0x7fff001fede2 = t729;
    *(uint8_t*)0x7fff001fede1 = t730;
    *(uint64_t*)0x7fff001fede0 = v5797;

    // 0x141a9eadb: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t731;
    *(uint8_t*)0x7fff001fecf6 = t732;
    *(uint8_t*)0x7fff001fecf5 = t733;
    *(uint8_t*)0x7fff001fecf4 = t734;
    *(uint8_t*)0x7fff001fecf3 = t735;
    *(uint8_t*)0x7fff001fecf2 = t736;
    *(uint8_t*)0x7fff001fecf1 = t737;
    *(uint64_t*)0x7fff001fecf0 = v5822;

    // 0x141a9eafa: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t738;
    *(uint8_t*)0x7fff001fecfe = t739;
    *(uint8_t*)0x7fff001fecfd = t740;
    *(uint8_t*)0x7fff001fecfc = t741;
    *(uint8_t*)0x7fff001fecfb = t742;
    *(uint8_t*)0x7fff001fecfa = t743;
    *(uint8_t*)0x7fff001fecf9 = t744;
    *(uint64_t*)0x7fff001fecf8 = v5857;

    // 0x141a9eb1d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t745;
    *(uint8_t*)0x7fff001fedde = t746;
    *(uint8_t*)0x7fff001feddd = t747;
    *(uint8_t*)0x7fff001feddc = t748;
    *(uint8_t*)0x7fff001feddb = t749;
    *(uint8_t*)0x7fff001fedda = t750;
    *(uint8_t*)0x7fff001fedd9 = t751;
    *(uint64_t*)0x7fff001fedd8 = v5892;

    // 0x141a9eb24: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t752;
    *(uint8_t*)0x7fff001fedee = t753;
    *(uint8_t*)0x7fff001feded = t754;
    *(uint8_t*)0x7fff001fedec = t755;
    *(uint8_t*)0x7fff001fedeb = t756;
    *(uint8_t*)0x7fff001fedea = t757;
    *(uint8_t*)0x7fff001fede9 = t758;
    *(uint64_t*)0x7fff001fede8 = v5907;

    // 0x141a9eb4f: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t759;
    *(uint8_t*)0x7fff001fee06 = t760;
    *(uint8_t*)0x7fff001fee05 = t761;
    *(uint8_t*)0x7fff001fee04 = t762;
    *(uint8_t*)0x7fff001fee03 = t763;
    *(uint8_t*)0x7fff001fee02 = t764;
    *(uint8_t*)0x7fff001fee01 = t765;
    *(uint64_t*)0x7fff001fee00 = v5943;

    // 0x141a9eb7c: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t766;
    *(uint8_t*)0x7fff001fed3e = t767;
    *(uint8_t*)0x7fff001fed3d = t768;
    *(uint8_t*)0x7fff001fed3c = t769;
    *(uint8_t*)0x7fff001fed3b = t770;
    *(uint8_t*)0x7fff001fed3a = t771;
    *(uint8_t*)0x7fff001fed39 = t772;
    *(uint64_t*)0x7fff001fed38 = v5978;

    // 0x141a9ebc8: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6033;

    // 0x141a9ec07: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t773;
    *(uint8_t*)0x7fff001fed36 = t774;
    *(uint8_t*)0x7fff001fed35 = t775;
    *(uint8_t*)0x7fff001fed34 = t776;
    *(uint8_t*)0x7fff001fed33 = t777;
    *(uint8_t*)0x7fff001fed32 = t778;
    *(uint8_t*)0x7fff001fed31 = t779;
    *(uint64_t*)0x7fff001fed30 = v6076;

    // 0x141a9ec3e: add qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t780;
    *(uint8_t*)0x7fff001fee1e = t781;
    *(uint8_t*)0x7fff001fee1d = t782;
    *(uint8_t*)0x7fff001fee1c = t783;
    *(uint8_t*)0x7fff001fee1b = t784;
    *(uint8_t*)0x7fff001fee1a = t785;
    *(uint8_t*)0x7fff001fee19 = t786;
    *(uint64_t*)0x7fff001fee18 = t289;

    // 0x141a9ec42: add qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t787;
    *(uint8_t*)0x7fff001fee16 = t788;
    *(uint8_t*)0x7fff001fee15 = t789;
    *(uint8_t*)0x7fff001fee14 = t790;
    *(uint8_t*)0x7fff001fee13 = t791;
    *(uint8_t*)0x7fff001fee12 = t792;
    *(uint8_t*)0x7fff001fee11 = t793;
    *(uint64_t*)0x7fff001fee10 = v5711;

    // 0x141a9ec54: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6163;

    // 0x141a9ec7a: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6190;

    // 0x141a9ec8c: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6213;

    // 0x141a9ecce: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t794;
    *(uint8_t*)0x7fff001fedfe = t795;
    *(uint8_t*)0x7fff001fedfd = t796;
    *(uint8_t*)0x7fff001fedfc = t797;
    *(uint8_t*)0x7fff001fedfb = t798;
    *(uint8_t*)0x7fff001fedfa = t799;
    *(uint8_t*)0x7fff001fedf9 = t800;
    *(uint64_t*)0x7fff001fedf8 = v6268;

    // 0x141a9ed0c: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6339;

    // 0x141a9ed20: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t801;
    *(uint8_t*)0x7fff001fee0e = t802;
    *(uint8_t*)0x7fff001fee0d = t803;
    *(uint8_t*)0x7fff001fee0c = t804;
    *(uint8_t*)0x7fff001fee0b = t805;
    *(uint8_t*)0x7fff001fee0a = t806;
    *(uint8_t*)0x7fff001fee09 = t807;
    *(uint64_t*)0x7fff001fee08 = v6364;

    // 0x141a9ed39: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6401;

    // 0x141a9ed4d: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t808;
    *(uint8_t*)0x7fff001fee2e = t809;
    *(uint8_t*)0x7fff001fee2d = t810;
    *(uint8_t*)0x7fff001fee2c = t811;
    *(uint8_t*)0x7fff001fee2b = t812;
    *(uint8_t*)0x7fff001fee2a = t813;
    *(uint8_t*)0x7fff001fee29 = t814;
    *(uint64_t*)0x7fff001fee28 = v6426;

    // 0x141a9ed84: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6495;

    // 0x141a9ed9d: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6538;

    // 0x141a9edbf: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6565;

    // 0x141a9edf4: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6620;

    // 0x141a9ee00: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6637;

    // 0x141a9ee4a: mov qword ptr [r8], r11
    *(uint8_t*)0x7fff001fee47 = t815;
    *(uint8_t*)0x7fff001fee46 = t816;
    *(uint8_t*)0x7fff001fee45 = t817;
    *(uint8_t*)0x7fff001fee44 = t818;
    *(uint8_t*)0x7fff001fee43 = t819;
    *(uint8_t*)0x7fff001fee42 = t820;
    *(uint8_t*)0x7fff001fee41 = t821;
    *(uint64_t*)0x7fff001fee40 = v6721;

    // 0x141a9ee4d: mov qword ptr [r8 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t822;
    *(uint8_t*)0x7fff001fee4e = t823;
    *(uint8_t*)0x7fff001fee4d = t824;
    *(uint8_t*)0x7fff001fee4c = t825;
    *(uint8_t*)0x7fff001fee4b = t826;
    *(uint8_t*)0x7fff001fee4a = t827;
    *(uint8_t*)0x7fff001fee49 = t828;
    *(uint64_t*)0x7fff001fee48 = v6711;

    // 0x141a9ee76: mov qword ptr [r8 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t829;
    *(uint8_t*)0x7fff001fee76 = t830;
    *(uint8_t*)0x7fff001fee75 = t831;
    *(uint8_t*)0x7fff001fee74 = t832;
    *(uint8_t*)0x7fff001fee73 = t833;
    *(uint8_t*)0x7fff001fee72 = t834;
    *(uint8_t*)0x7fff001fee71 = t835;
    *(uint64_t*)0x7fff001fee70 = v6776;

    // 0x141a9ee96: mov qword ptr [r8 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t836;
    *(uint8_t*)0x7fff001fee96 = t837;
    *(uint8_t*)0x7fff001fee95 = t838;
    *(uint8_t*)0x7fff001fee94 = t839;
    *(uint8_t*)0x7fff001fee93 = t840;
    *(uint8_t*)0x7fff001fee92 = t841;
    *(uint8_t*)0x7fff001fee91 = t842;
    *(uint64_t*)0x7fff001fee90 = v6809;

    // 0x141a9eee6: mov qword ptr [r8 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t843;
    *(uint8_t*)0x7fff001feece = t844;
    *(uint8_t*)0x7fff001feecd = t845;
    *(uint8_t*)0x7fff001feecc = t846;
    *(uint8_t*)0x7fff001feecb = t847;
    *(uint8_t*)0x7fff001feeca = t848;
    *(uint8_t*)0x7fff001feec9 = t849;
    *(uint64_t*)0x7fff001feec8 = v6890;

    // 0x141a9ef12: mov qword ptr [r8 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t850;
    *(uint8_t*)0x7fff001fef2e = t851;
    *(uint8_t*)0x7fff001fef2d = t852;
    *(uint8_t*)0x7fff001fef2c = t853;
    *(uint8_t*)0x7fff001fef2b = t854;
    *(uint8_t*)0x7fff001fef2a = t855;
    *(uint8_t*)0x7fff001fef29 = t856;
    *(uint64_t*)0x7fff001fef28 = v6940;

    // 0x141a9ef43: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t857;
    *(uint8_t*)0x7fff001fef36 = t858;
    *(uint8_t*)0x7fff001fef35 = t859;
    *(uint8_t*)0x7fff001fef34 = t860;
    *(uint8_t*)0x7fff001fef33 = t861;
    *(uint8_t*)0x7fff001fef32 = t862;
    *(uint8_t*)0x7fff001fef31 = t863;
    *(uint64_t*)0x7fff001fef30 = v6997;

    // 0x141a9efbb: mov qword ptr [r8 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t864;
    *(uint8_t*)0x7fff001fef46 = t865;
    *(uint8_t*)0x7fff001fef45 = t866;
    *(uint8_t*)0x7fff001fef44 = t867;
    *(uint8_t*)0x7fff001fef43 = t868;
    *(uint8_t*)0x7fff001fef42 = t869;
    *(uint8_t*)0x7fff001fef41 = t870;
    *(uint64_t*)0x7fff001fef40 = v7111;

    // 0x141a9efc9: mov qword ptr [r8 + 0x108], r9
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7130;

    // 0x141a9eff0: mov qword ptr [r8 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7165;

    // 0x141a9effe: mov qword ptr [r8 + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t871;
    *(uint8_t*)0x7fff001fef96 = t872;
    *(uint8_t*)0x7fff001fef95 = t873;
    *(uint8_t*)0x7fff001fef94 = t874;
    *(uint8_t*)0x7fff001fef93 = t875;
    *(uint8_t*)0x7fff001fef92 = t876;
    *(uint8_t*)0x7fff001fef91 = t877;
    *(uint64_t*)0x7fff001fef90 = v7184;

    // 0x141a9f021: mov qword ptr [r8 + 0x158], r13
    *(uint8_t*)0x7fff001fef9f = t878;
    *(uint8_t*)0x7fff001fef9e = t879;
    *(uint8_t*)0x7fff001fef9d = t880;
    *(uint8_t*)0x7fff001fef9c = t881;
    *(uint8_t*)0x7fff001fef9b = t882;
    *(uint8_t*)0x7fff001fef9a = t883;
    *(uint8_t*)0x7fff001fef99 = t884;
    *(uint64_t*)0x7fff001fef98 = v7217;

    // 0x141a9f02f: mov qword ptr [r8 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t885;
    *(uint8_t*)0x7fff001fefb6 = t886;
    *(uint8_t*)0x7fff001fefb5 = t887;
    *(uint8_t*)0x7fff001fefb4 = t888;
    *(uint8_t*)0x7fff001fefb3 = t889;
    *(uint8_t*)0x7fff001fefb2 = t890;
    *(uint8_t*)0x7fff001fefb1 = t891;
    *(uint64_t*)0x7fff001fefb0 = v7244;

    // 0x141a9f059: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t892;
    *(uint8_t*)0x7fff001fefde = t893;
    *(uint8_t*)0x7fff001fefdd = t894;
    *(uint8_t*)0x7fff001fefdc = t895;
    *(uint8_t*)0x7fff001fefdb = t896;
    *(uint8_t*)0x7fff001fefda = t897;
    *(uint8_t*)0x7fff001fefd9 = t898;
    *(uint64_t*)0x7fff001fefd8 = v7293;

    // 0x141a9f078: mov qword ptr [r8 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t899;
    *(uint8_t*)0x7fff001fefe6 = t900;
    *(uint8_t*)0x7fff001fefe5 = t901;
    *(uint8_t*)0x7fff001fefe4 = t902;
    *(uint8_t*)0x7fff001fefe3 = t903;
    *(uint8_t*)0x7fff001fefe2 = t904;
    *(uint8_t*)0x7fff001fefe1 = t905;
    *(uint64_t*)0x7fff001fefe0 = v7322;

    // 0x140486c55: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x6c;
    *(uint64_t*)0x7fff001fee38 = 0x140486c5a;

    // 0x140486c62: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x6c;
    *(uint64_t*)0x7fff001feff8 = 0x140486c66;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t906;
    *(uint8_t*)0x7fff001feff6 = t907;
    *(uint8_t*)0x7fff001feff5 = t908;
    *(uint8_t*)0x7fff001feff4 = t909;
    *(uint8_t*)0x7fff001feff3 = t910;
    *(uint8_t*)0x7fff001feff2 = t911;
    *(uint8_t*)0x7fff001feff1 = t912;
    *(uint64_t*)0x7fff001feff0 = v7455;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t913;
    *(uint8_t*)0x7fff001fefee = t914;
    *(uint8_t*)0x7fff001fefed = t915;
    *(uint8_t*)0x7fff001fefec = t916;
    *(uint8_t*)0x7fff001fefeb = t917;
    *(uint8_t*)0x7fff001fefea = t918;
    *(uint8_t*)0x7fff001fefe9 = t919;
    *(uint64_t*)0x7fff001fefe8 = v7485;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x1400bd958: push r15
    *(uint8_t*)0x7fff001fefb7 = t920;
    *(uint8_t*)0x7fff001fefb6 = t921;
    *(uint8_t*)0x7fff001fefb5 = t922;
    *(uint8_t*)0x7fff001fefb4 = t923;
    *(uint8_t*)0x7fff001fefb3 = t924;
    *(uint8_t*)0x7fff001fefb2 = t925;
    *(uint8_t*)0x7fff001fefb1 = t926;
    *(uint64_t*)0x7fff001fefb0 = v7471;

    // 0x1400bd95a: push r14
    *(uint8_t*)0x7fff001fefaf = t927;
    *(uint8_t*)0x7fff001fefae = t928;
    *(uint8_t*)0x7fff001fefad = t929;
    *(uint8_t*)0x7fff001fefac = t930;
    *(uint8_t*)0x7fff001fefab = t931;
    *(uint8_t*)0x7fff001fefaa = t932;
    *(uint8_t*)0x7fff001fefa9 = t933;
    *(uint64_t*)0x7fff001fefa8 = v7447;

    // 0x1400bd95c: push r13
    *(uint8_t*)0x7fff001fefa7 = t934;
    *(uint8_t*)0x7fff001fefa6 = t935;
    *(uint8_t*)0x7fff001fefa5 = t936;
    *(uint8_t*)0x7fff001fefa4 = t937;
    *(uint8_t*)0x7fff001fefa3 = t938;
    *(uint8_t*)0x7fff001fefa2 = t939;
    *(uint8_t*)0x7fff001fefa1 = t940;
    *(uint64_t*)0x7fff001fefa0 = v7469;

    // 0x1400bd95e: push r12
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x60;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x4;
    *(uint64_t*)0x7fff001fef98 = v7445;

    // 0x1400bd960: push rsi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7600;

    // 0x1400bd961: push rdi
    *(uint8_t*)0x7fff001fef8f = t941;
    *(uint8_t*)0x7fff001fef8e = t942;
    *(uint8_t*)0x7fff001fef8d = t943;
    *(uint8_t*)0x7fff001fef8c = t944;
    *(uint8_t*)0x7fff001fef8b = t945;
    *(uint8_t*)0x7fff001fef8a = t946;
    *(uint8_t*)0x7fff001fef89 = t947;
    *(uint64_t*)0x7fff001fef88 = v7487;

    // 0x1400bd962: push rbp
    *(uint8_t*)0x7fff001fef87 = t948;
    *(uint8_t*)0x7fff001fef86 = t949;
    *(uint8_t*)0x7fff001fef85 = t950;
    *(uint8_t*)0x7fff001fef84 = t951;
    *(uint8_t*)0x7fff001fef83 = t952;
    *(uint8_t*)0x7fff001fef82 = t953;
    *(uint8_t*)0x7fff001fef81 = t954;
    *(uint64_t*)0x7fff001fef80 = v7477;

    // 0x1400bd963: push rbx
    *(uint8_t*)0x7fff001fef7f = t913;
    *(uint8_t*)0x7fff001fef7e = t914;
    *(uint8_t*)0x7fff001fef7d = t915;
    *(uint8_t*)0x7fff001fef7c = t916;
    *(uint8_t*)0x7fff001fef7b = t917;
    *(uint8_t*)0x7fff001fef7a = t918;
    *(uint8_t*)0x7fff001fef79 = t919;
    *(uint64_t*)0x7fff001fef78 = v7598;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    *(bytes<0>*)<sym> = t955;

    // 0x1400bd9bc: xor ecx, eax
    *(bytes<0>*)<sym> = t956;

    // 0x1400bd9be: cmp ecx, 0xe2eaae55
    *(bytes<0>*)<sym> = t957;

    // 0x1400bda49: call r10
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0xb;
    *(uint8_t*)0x7fff001fef19 = 0xda;
    *(uint64_t*)0x7fff001fef18 = 0x1400bda4c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef17 = t958;
    *(uint8_t*)0x7fff001fef16 = t959;
    *(uint8_t*)0x7fff001fef15 = t960;
    *(uint8_t*)0x7fff001fef14 = t961;
    *(uint8_t*)0x7fff001fef13 = t962;
    *(uint8_t*)0x7fff001fef12 = t963;
    *(uint8_t*)0x7fff001fef11 = t964;
    *(uint64_t*)0x7fff001fef10 = v7817;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef0f = t965;
    *(uint8_t*)0x7fff001fef0e = t966;
    *(uint8_t*)0x7fff001fef0d = t967;
    *(uint8_t*)0x7fff001fef0c = t968;
    *(uint8_t*)0x7fff001fef0b = t969;
    *(uint8_t*)0x7fff001fef0a = t970;
    *(uint8_t*)0x7fff001fef09 = t971;
    *(uint64_t*)0x7fff001fef08 = v7756;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef07 = t941;
    *(uint8_t*)0x7fff001fef06 = t942;
    *(uint8_t*)0x7fff001fef05 = t943;
    *(uint8_t*)0x7fff001fef04 = t944;
    *(uint8_t*)0x7fff001fef03 = t945;
    *(uint8_t*)0x7fff001fef02 = t946;
    *(uint8_t*)0x7fff001fef01 = t947;
    *(uint64_t*)0x7fff001fef00 = v7487;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feeff = t972;
    *(uint8_t*)0x7fff001feefe = t973;
    *(uint8_t*)0x7fff001feefd = t974;
    *(uint8_t*)0x7fff001feefc = t975;
    *(uint8_t*)0x7fff001feefb = t976;
    *(uint8_t*)0x7fff001feefa = t977;
    *(uint8_t*)0x7fff001feef9 = t978;
    *(uint64_t*)0x7fff001feef8 = v7828;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x40;
    *(uint8_t*)0x7fff001feeca = 0x15;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001feec7 = t979;
    *(uint8_t*)0x7fff001feec6 = t980;
    *(uint8_t*)0x7fff001feec5 = t981;
    *(uint8_t*)0x7fff001feec4 = t982;
    *(uint8_t*)0x7fff001feec3 = t983;
    *(uint8_t*)0x7fff001feec2 = t984;
    *(uint8_t*)0x7fff001feec1 = t985;
    *(uint64_t*)0x7fff001feec0 = v8009;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v8046;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001feeb7 = t986;
    *(uint8_t*)0x7fff001feeb6 = t987;
    *(uint8_t*)0x7fff001feeb5 = t988;
    *(uint8_t*)0x7fff001feeb4 = t989;
    *(uint8_t*)0x7fff001feeb3 = t990;
    *(uint8_t*)0x7fff001feeb2 = t991;
    *(uint8_t*)0x7fff001feeb1 = t992;
    *(uint64_t*)0x7fff001feeb0 = v8059;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t993;
```
