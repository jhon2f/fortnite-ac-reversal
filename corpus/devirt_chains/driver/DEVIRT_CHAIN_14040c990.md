# Devirtualized pseudocode — chain driver_14040c990

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040c990` |
| seed | `0xc3dfcb659bbe2a84` |
| insns_emulated | `4000` |
| expected_insns | `844` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x182c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 793 |
| raw mem_writes | 7367 |
| stmts after lifting | 8160 |
| constant-only writes before fold | 7202 |
| constant-only writes after fold  | 7202 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 6660 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff020
   rdx = 0x2
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x182e
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2807)
    t2 = (v2896 + v2807)
    t3 = (v2935 - v2807)
    t4 = (v2937 - v2896)
    t5 = (v2900 + v2953)
    t6 = (v2813 - v2896)
    t7 = (v2984 - v2953)
    t8 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
    t9 = (v3343 - v3335)
   t10 = (v3353 + v3345)
   t11 = (v3385 - v3372)
   t12 = (v3401 + v3393)
   t13 = (v3372 + v3335)
   t14 = (v3419 + v3411)
   t15 = (v3723 ^ v3719)
   t16 = (v3725 * v3719)
   t17 = (v3736 >> 0x3c)
   t18 = (v3745 >> 0x20)
   t19 = (v3747 >> (zext<64>(extract<7:0>(v3738)) & 0x3f))
   t20 = (v3763 ^ v3761)
   t21 = (v3765 * v3761)
   t22 = (v3776 >> 0x3c)
   t23 = (v3785 >> 0x20)
   t24 = (v3787 >> (zext<64>(extract<7:0>(v3778)) & 0x3f))
   t25 = (v3754 ^ v3732)
   t26 = (v3801 * v3719)
   t27 = (v3794 ^ v3772)
   t28 = (v3812 * v3761)
   t29 = (v3825 ^ v3823)
   t30 = (v3827 * v3823)
   t31 = (v3838 >> 0x3c)
   t32 = (v3847 >> 0x20)
   t33 = (v3849 >> (zext<64>(extract<7:0>(v3840)) & 0x3f))
   t34 = (v3856 ^ v3834)
   t35 = (v3863 * v3823)
   t36 = (v3870 ^ v3808)
   t37 = (v3883 ^ v3881)
   t38 = (v3885 * v3881)
   t39 = (v3896 >> 0x3c)
   t40 = (v3905 >> 0x20)
   t41 = (v3907 >> (zext<64>(extract<7:0>(v3898)) & 0x3f))
   t42 = (v3921 ^ v3874)
   t43 = (v3914 ^ v3892)
   t44 = (v3930 * v3881)
   t45 = (v3937 ^ v3808)
   t46 = (v3948 ^ v3941)
   t47 = (v3819 ^ v3808)
   t48 = (v4103 + v4085)
   t49 = (v3950 | v3923)
   t50 = concat(0x0, ((v4125 == 1) ? 0x1 : 0x0))
   t51 = (v3721 ^ v4129)
   t52 = (v4131 * v4129)
   t53 = (v4142 >> 0x3c)
   t54 = (v4151 >> 0x20)
   t55 = (v4153 >> (zext<64>(extract<7:0>(v4144)) & 0x3f))
   t56 = (v4160 ^ v4138)
   t57 = (v4180 * v4129)
   t58 = (v4187 ^ v3808)
   t59 = concat(0x0, ((v4213 == 1) ? 0x1 : 0x0))
   t60 = (v4223 ^ v4219)
   t61 = (v4225 * v4219)
   t62 = (v4236 >> 0x3c)
   t63 = (v4245 >> 0x20)
   t64 = (v4247 >> (zext<64>(extract<7:0>(v4238)) & 0x3f))
   t65 = zext<?>(v4261)
   t66 = (v4254 ^ v4232)
   t67 = (v4282 * v4219)
   t68 = (v4295 ^ v4293)
   t69 = (v4299 * v4293)
   t70 = (v4310 >> 0x3c)
   t71 = (v4319 >> 0x20)
   t72 = (v4321 >> (zext<64>(extract<7:0>(v4312)) & 0x3f))
   t73 = (v4328 ^ v4306)
   t74 = (v4335 * v4293)
   t75 = (v4342 ^ v4289)
   t76 = (v4353 ^ v4346)
   t77 = (v4364 ^ v4362)
   t78 = (v4366 * v4362)
   t79 = (v4377 >> 0x3c)
   t80 = (v4386 >> 0x20)
   t81 = (v4388 >> (zext<64>(extract<7:0>(v4379)) & 0x3f))
   t82 = (v4395 ^ v4373)
   t83 = (v4402 * v4362)
   t84 = (v4409 ^ v4289)
   t85 = (v4422 ^ v4420)
   t86 = (v4426 * v4420)
   t87 = (v4437 >> 0x3c)
   t88 = (v4446 >> 0x20)
   t89 = (v4448 >> (zext<64>(extract<7:0>(v4439)) & 0x3f))
   t90 = (v4462 ^ v4413)
   t91 = (v4464 | v4355)
   t92 = (v4455 ^ v4433)
   t93 = (v4478 * v4420)
   t94 = (v4485 ^ v4289)
   t95 = (v4496 ^ v4489)
   t96 = (v4105 * v4269)
   t97 = (v4533 - v4505)
   t98 = (v4498 | v4471)
   t99 = concat(0x0, ((v4559 == 1) ? 0x1 : 0x0))
  t100 = (v4567 ^ v4565)
  t101 = (v4569 * v4565)
  t102 = (v4580 >> 0x3c)
  t103 = (v4589 >> 0x20)
  t104 = (v4591 >> (zext<64>(extract<7:0>(v4582)) & 0x3f))
  t105 = zext<?>(v4605)
  t106 = (v4598 ^ v4576)
  t107 = (v4624 * v4565)
  t108 = (v4631 ^ v4289)
  t109 = (v4543 + v4505)
  t110 = (v4661 - v4653)
  t111 = (v4671 + v4663)
  t112 = (v4673 * v4606)
  t113 = (v4681 + v4653)
  t114 = (v4697 ^ v4693)
  t115 = (v4699 * v4693)
  t116 = (v4710 >> 0x3c)
  t117 = (v4719 >> 0x20)
  t118 = (v4721 >> (zext<64>(extract<7:0>(v4712)) & 0x3f))
  t119 = (v4728 ^ v4706)
  t120 = (v4744 ^ v4742)
  t121 = (v4746 * v4742)
  t122 = (v4757 >> 0x3c)
  t123 = (v4766 >> 0x20)
  t124 = (v4768 >> (zext<64>(extract<7:0>(v4759)) & 0x3f))
  t125 = (v4735 * v4693)
  t126 = (v4775 ^ v4753)
  t127 = (v4786 * v4742)
  t128 = (v4782 ^ v4793)
  t129 = (v4806 ^ v4804)
  t130 = (v4808 * v4804)
  t131 = (v4819 >> 0x3c)
  t132 = (v4828 >> 0x20)
  t133 = (v4830 >> (zext<64>(extract<7:0>(v4821)) & 0x3f))
  t134 = (v4844 ^ v4797)
  t135 = (v4837 ^ v4815)
  t136 = (v4866 * v4804)
  t137 = (v4873 ^ v4793)
  t138 = (v4884 ^ v4877)
  t139 = -(v4917)
  t140 = (v4927 - v4685)
  t141 = (v4954 | v4886)
  t142 = concat(extract<63:8>(v4886), ((v4961 == 1) ? 0x1 : 0x0))
  t143 = concat(extract<63:8>(v4886), (((v4961 == 1) ? 0x1 : 0x0) & 0x1))
  t144 = (v4974 ^ v4972)
  t145 = (v4976 * v4972)
  t146 = (v4987 >> 0x3c)
  t147 = (v4996 >> 0x20)
  t148 = (v4998 >> (zext<64>(extract<7:0>(v4989)) & 0x3f))
  t149 = (v5005 ^ v4983)
  t150 = (v5012 * v4972)
  t151 = (v5019 ^ v4793)
  t152 = (v5030 ^ v5023)
  t153 = concat(0x0, ((v5037 == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v5055)
  t155 = zext<?>(v5058)
  t156 = (v5081 ^ v5079)
  t157 = (v5083 * v5079)
  t158 = (v5094 >> 0x3c)
  t159 = (v5114 >> 0x20)
  t160 = (v5116 >> (zext<64>(extract<7:0>(v5096)) & 0x3f))
  t161 = (v5123 ^ v5090)
  t162 = (v5130 * v5079)
  t163 = (v5137 ^ v4793)
  t164 = (v5242 - v4950)
  t165 = (v5252 + v5148)
  t166 = (v5254 + v5244)
  t167 = (v5262 * v5066)
  t168 = (v4950 + v5270)
  t169 = (v4919 - v5274)
  t170 = (v5330 + v5282)
  t171 = (v5244 + v5666)
  t172 = (v5673 - v5270)
  t173 = (v5697 + v5689)
  t174 = (v4685 + v3000)
  t175 = (v5707 + v5274)
  t176 = (v5731 + v5723)
  t177 = (v5768 & v5764)
  t178 = (v5770 + v5770)
  t179 = (v5764 + v5766)
  t180 = (v5785 - v5777)
  t181 = (v5805 & v5803)
  t182 = (v5793 & v5803)
  t183 = (v5795 & v5803)
  t184 = (v5830 - v5832)
  t185 = (v5842 * v5834)
  t186 = (v5848 >> 0x26)
  t187 = (v5857 >> 0x25)
  t188 = zext<?>(v5866)
  t189 = concat(0x0, (((~(v5883) & ~(v5887)) == 1) ? 0x1 : 0x0))
  t190 = zext<?>(v5891)
  t191 = zext<?>(v5907)
  t192 = zext<?>(v5916)
  t193 = zext<?>(v5925)
  t194 = (v5926 << 0x26)
  t195 = (v5844 + v5832)
  t196 = (v5821 - v5941)
  t197 = (v5943 + v5934)
  t198 = (v5844 + v5959)
  t199 = (v5834 - v5963)
  t200 = (v5990 - v5941)
  t201 = (v5992 + v5983)
  t202 = (v5971 * v4606)
  t203 = (v6000 - v5959)
  t204 = (v6012 - v6008)
  t205 = (v6030 + v6028)
  t206 = (v6040 * v5828)
  t207 = (v6042 - v5941)
  t208 = (v5941 + v5959)
  t209 = (v6046 - v5959)
  t210 = (v6054 + v6008)
  t211 = (v6062 - v6008)
  t212 = (v6086 | v4937)
  t213 = (v6032 * v6088)
  t214 = (v6070 + v6095)
  t215 = (v6078 - v6095)
  t216 = (v6134 | v4846)
  t217 = (v6143 - v6145)
  t218 = (v6136 | v4886)
  t219 = concat(extract<63:8>(v6199), ((v6189 == 0) ? 0x1 : 0x0))
  t220 = concat(extract<63:8>(v6199), (((v6189 == 0) ? 0x1 : 0x0) & 0x6c))
  t221 = zext<?>(v6240)
  t222 = (v6243 * v6147)
  t223 = (v6250 + v6145)
  t224 = -(v6308)
  t225 = -(v5766)
  t226 = (v6374 * v6376)
  t227 = -(v6405)
  t228 = -(v6440)
  t229 = -(v6475)
  t230 = (v6517 - v6475)
  t231 = (v6529 * v6519)
  t232 = (v6544 - v6475)
  t233 = (v6551 - v6536)
  t234 = (v6567 + v6559)
  t235 = (v6569 * v6088)
  t236 = (v6536 + v6475)
  t237 = (v6583 - v6536)
  t238 = (v6581 + v6577)
  t239 = (v6585 - v6577)
  t240 = (v6634 - v6632)
  t241 = (v6644 + v6636)
  t242 = (v6646 * v6527)
  t243 = (v6654 + v6632)
  t244 = (v6666 - v6658)
  t245 = (v6676 + v6668)
  t246 = (v6678 * v6686)
  t247 = -(v6658)
  t248 = (v6692 - v6688)
  t249 = (v6702 - v6700)
  t250 = (v6718 + v6710)
  t251 = (v6658 + v6700)
  t252 = (v6728 + v6688)
  t253 = (v6744 + v6736)
  t254 = (v6862 * v6864)
  t255 = (v6870 + v6866)
  t256 = (v6866 - v6880)
  t257 = (v6884 + v6860)
  t258 = (v6892 * v6527)
  t259 = (v6884 - v6894)
  t260 = (v6906 + v6898)
  t261 = (v6864 * v6860)
  t262 = (v6898 - v6916)
  t263 = (v6860 + v6924)
  t264 = (v6932 * v6686)
  t265 = (v6924 - v6940)
  t266 = (v6952 + v6944)
  t267 = (v6920 + v6821)
  t268 = (v6966 + v6880)
  t269 = (v6974 + v6894)
  t270 = (v6982 + v6916)
  t271 = (v6990 + v6940)
  t272 = (v7014 + v7006)
  t273 = (v7016 + v5745)
  t274 = extract<63:56>(v2048)
  t275 = extract<55:48>(v2048)
  t276 = extract<47:40>(v2048)
  t277 = extract<39:32>(v2048)
  t278 = extract<31:24>(v2048)
  t279 = extract<23:16>(v2048)
  t280 = extract<15:8>(v2048)
  t281 = extract<63:56>(v2050)
  t282 = extract<55:48>(v2050)
  t283 = extract<47:40>(v2050)
  t284 = extract<39:32>(v2050)
  t285 = extract<31:24>(v2050)
  t286 = extract<23:16>(v2050)
  t287 = extract<15:8>(v2050)
  t288 = extract<63:56>(v2054)
  t289 = extract<55:48>(v2054)
  t290 = extract<47:40>(v2054)
  t291 = extract<39:32>(v2054)
  t292 = extract<31:24>(v2054)
  t293 = extract<23:16>(v2054)
  t294 = extract<15:8>(v2054)
  t295 = extract<63:56>(v2058)
  t296 = extract<55:48>(v2058)
  t297 = extract<47:40>(v2058)
  t298 = extract<39:32>(v2058)
  t299 = extract<31:24>(v2058)
  t300 = extract<23:16>(v2058)
  t301 = extract<15:8>(v2058)
  t302 = extract<63:56>(v2056)
  t303 = extract<55:48>(v2056)
  t304 = extract<47:40>(v2056)
  t305 = extract<39:32>(v2056)
  t306 = extract<31:24>(v2056)
  t307 = extract<23:16>(v2056)
  t308 = extract<15:8>(v2056)
  t309 = extract<63:56>(v2051)
  t310 = extract<55:48>(v2051)
  t311 = extract<47:40>(v2051)
  t312 = extract<39:32>(v2051)
  t313 = extract<31:24>(v2051)
  t314 = extract<23:16>(v2051)
  t315 = extract<15:8>(v2051)
  t316 = extract<63:56>(v2053)
  t317 = extract<55:48>(v2053)
  t318 = extract<47:40>(v2053)
  t319 = extract<39:32>(v2053)
  t320 = extract<31:24>(v2053)
  t321 = extract<23:16>(v2053)
  t322 = extract<15:8>(v2053)
  t323 = extract<63:56>(v2055)
  t324 = extract<55:48>(v2055)
  t325 = extract<47:40>(v2055)
  t326 = extract<39:32>(v2055)
  t327 = extract<31:24>(v2055)
  t328 = extract<23:16>(v2055)
  t329 = extract<15:8>(v2055)
  t330 = extract<63:56>(v2057)
  t331 = extract<55:48>(v2057)
  t332 = extract<47:40>(v2057)
  t333 = extract<39:32>(v2057)
  t334 = extract<31:24>(v2057)
  t335 = extract<23:16>(v2057)
  t336 = extract<15:8>(v2057)
  t337 = extract<63:56>(v2403)
  t338 = extract<55:48>(v2403)
  t339 = extract<47:40>(v2403)
  t340 = extract<39:32>(v2403)
  t341 = extract<31:24>(v2403)
  t342 = extract<23:16>(v2403)
  t343 = extract<15:8>(v2403)
  t344 = extract<63:56>(v2059)
  t345 = extract<55:48>(v2059)
  t346 = extract<47:40>(v2059)
  t347 = extract<39:32>(v2059)
  t348 = extract<31:24>(v2059)
  t349 = extract<23:16>(v2059)
  t350 = extract<15:8>(v2059)
  t351 = extract<63:56>(v2049)
  t352 = extract<55:48>(v2049)
  t353 = extract<47:40>(v2049)
  t354 = extract<39:32>(v2049)
  t355 = extract<31:24>(v2049)
  t356 = extract<23:16>(v2049)
  t357 = extract<15:8>(v2049)
  t358 = extract<63:56>(v2807)
  t359 = extract<55:48>(v2807)
  t360 = extract<47:40>(v2807)
  t361 = extract<39:32>(v2807)
  t362 = extract<31:24>(v2807)
  t363 = extract<23:16>(v2807)
  t364 = extract<15:8>(v2807)
  t365 = extract<63:56>(v3017)
  t366 = extract<55:48>(v3017)
  t367 = extract<47:40>(v3017)
  t368 = extract<39:32>(v3017)
  t369 = extract<31:24>(v3017)
  t370 = extract<23:16>(v3017)
  t371 = extract<15:8>(v3017)
  t372 = extract<63:56>(v3030)
  t373 = extract<55:48>(v3030)
  t374 = extract<47:40>(v3030)
  t375 = extract<39:32>(v3030)
  t376 = extract<31:24>(v3030)
  t377 = extract<23:16>(v3030)
  t378 = extract<15:8>(v3030)
  t379 = extract<63:56>(v3043)
  t380 = extract<55:48>(v3043)
  t381 = extract<47:40>(v3043)
  t382 = extract<39:32>(v3043)
  t383 = extract<31:24>(v3043)
  t384 = extract<23:16>(v3043)
  t385 = extract<15:8>(v3043)
  t386 = extract<63:56>(v3056)
  t387 = extract<55:48>(v3056)
  t388 = extract<47:40>(v3056)
  t389 = extract<39:32>(v3056)
  t390 = extract<31:24>(v3056)
  t391 = extract<23:16>(v3056)
  t392 = extract<15:8>(v3056)
  t393 = extract<63:56>(v3084)
  t394 = extract<55:48>(v3084)
  t395 = extract<47:40>(v3084)
  t396 = extract<39:32>(v3084)
  t397 = extract<31:24>(v3084)
  t398 = extract<23:16>(v3084)
  t399 = extract<15:8>(v3084)
  t400 = extract<63:56>(v3097)
  t401 = extract<55:48>(v3097)
  t402 = extract<47:40>(v3097)
  t403 = extract<39:32>(v3097)
  t404 = extract<31:24>(v3097)
  t405 = extract<23:16>(v3097)
  t406 = extract<15:8>(v3097)
  t407 = extract<63:56>(v3110)
  t408 = extract<55:48>(v3110)
  t409 = extract<47:40>(v3110)
  t410 = extract<39:32>(v3110)
  t411 = extract<31:24>(v3110)
  t412 = extract<23:16>(v3110)
  t413 = extract<15:8>(v3110)
  t414 = extract<63:56>(v3123)
  t415 = extract<55:48>(v3123)
  t416 = extract<47:40>(v3123)
  t417 = extract<39:32>(v3123)
  t418 = extract<31:24>(v3123)
  t419 = extract<23:16>(v3123)
  t420 = extract<15:8>(v3123)
  t421 = extract<63:56>(v3136)
  t422 = extract<55:48>(v3136)
  t423 = extract<47:40>(v3136)
  t424 = extract<39:32>(v3136)
  t425 = extract<31:24>(v3136)
  t426 = extract<23:16>(v3136)
  t427 = extract<15:8>(v3136)
  t428 = extract<63:56>(v4085)
  t429 = extract<55:48>(v4085)
  t430 = extract<47:40>(v4085)
  t431 = extract<39:32>(v4085)
  t432 = extract<31:24>(v4085)
  t433 = extract<23:16>(v4085)
  t434 = extract<15:8>(v4085)
  t435 = extract<63:56>(v3433)
  t436 = extract<55:48>(v3433)
  t437 = extract<47:40>(v3433)
  t438 = extract<39:32>(v3433)
  t439 = extract<31:24>(v3433)
  t440 = extract<23:16>(v3433)
  t441 = extract<15:8>(v3433)
  t442 = (v4191 - v4198)
  t443 = (extract<31:0>(v4217) & extract<31:0>(v4127))
  t444 = extract<63:56>(v4262)
  t445 = extract<55:48>(v4262)
  t446 = extract<47:40>(v4262)
  t447 = extract<39:32>(v4262)
  t448 = extract<31:24>(v4261)
  t449 = extract<23:16>(v4261)
  t450 = extract<15:8>(v4261)
  t451 = (extract<31:0>(v4563) & 0x1)
  t452 = extract<63:56>(v4606)
  t453 = extract<55:48>(v4606)
  t454 = extract<47:40>(v4606)
  t455 = extract<39:32>(v4606)
  t456 = extract<31:24>(v4605)
  t457 = extract<23:16>(v4605)
  t458 = extract<15:8>(v4605)
  t459 = extract<63:56>(v4635)
  t460 = extract<55:48>(v4635)
  t461 = extract<47:40>(v4635)
  t462 = extract<39:32>(v4635)
  t463 = extract<31:24>(v4635)
  t464 = extract<23:16>(v4635)
  t465 = extract<15:8>(v4635)
  t466 = extract<63:56>(v4846)
  t467 = extract<55:48>(v4846)
  t468 = extract<47:40>(v4846)
  t469 = extract<39:32>(v4846)
  t470 = extract<31:24>(v4846)
  t471 = extract<23:16>(v4846)
  t472 = extract<15:8>(v4846)
  t473 = extract<63:56>(v4886)
  t474 = extract<55:48>(v4886)
  t475 = extract<47:40>(v4886)
  t476 = extract<39:32>(v4886)
  t477 = extract<31:24>(v4886)
  t478 = extract<23:16>(v4886)
  t479 = extract<15:8>(v4886)
  t480 = extract<63:56>(v5032)
  t481 = extract<55:48>(v5032)
  t482 = extract<47:40>(v5032)
  t483 = extract<39:32>(v5032)
  t484 = extract<31:24>(v5032)
  t485 = extract<23:16>(v5032)
  t486 = extract<15:8>(v5032)
  t487 = (((v4961 == 1) ? 0x1 : 0x0) & 0x1)
  t488 = zext<?>(v5054)
  t489 = (extract<31:0>(v5052) & v5055)
  t490 = extract<63:56>(v5059)
  t491 = extract<55:48>(v5059)
  t492 = extract<47:40>(v5059)
  t493 = extract<39:32>(v5059)
  t494 = extract<31:24>(v5058)
  t495 = extract<23:16>(v5058)
  t496 = extract<15:8>(v5058)
  t497 = extract<63:56>(v5141)
  t498 = extract<55:48>(v5141)
  t499 = extract<47:40>(v5141)
  t500 = extract<39:32>(v5141)
  t501 = extract<31:24>(v5141)
  t502 = extract<23:16>(v5141)
  t503 = extract<15:8>(v5141)
  t504 = extract<63:56>(v5745)
  t505 = extract<55:48>(v5745)
  t506 = extract<47:40>(v5745)
  t507 = extract<39:32>(v5745)
  t508 = extract<31:24>(v5745)
  t509 = extract<23:16>(v5745)
  t510 = extract<15:8>(v5745)
  t511 = (extract<31:0>(v5859) & 0x1a3ccd0)
  t512 = (v5821 - v5814)
  t513 = (extract<31:0>(v5889) | v5866)
  t514 = (v5814 - v5807)
  t515 = (extract<31:0>(v5850) + zext<?>(v5901))
  t516 = (v5907 - v5891)
  t517 = (v5916 + 0xd1e668)
  t518 = extract<63:56>(v6199)
  t519 = extract<55:48>(v6199)
  t520 = extract<47:40>(v6199)
  t521 = extract<39:32>(v6199)
  t522 = extract<31:24>(v6199)
  t523 = extract<23:16>(v6199)
  t524 = extract<15:8>(v6199)
  t525 = extract<63:56>(v6126)
  t526 = extract<55:48>(v6126)
  t527 = extract<47:40>(v6126)
  t528 = extract<39:32>(v6126)
  t529 = extract<31:24>(v6126)
  t530 = extract<23:16>(v6126)
  t531 = extract<15:8>(v6126)
  t532 = (((v6189 == 0) ? 0x1 : 0x0) & 0x6c)
  t533 = zext<?>(v6239)
  t534 = extract<63:56>(v6254)
  t535 = extract<55:48>(v6254)
  t536 = extract<47:40>(v6254)
  t537 = extract<39:32>(v6254)
  t538 = extract<31:24>(v6254)
  t539 = extract<23:16>(v6254)
  t540 = extract<15:8>(v6254)
  t541 = extract<63:56>(v6322)
  t542 = extract<55:48>(v6322)
  t543 = extract<47:40>(v6322)
  t544 = extract<39:32>(v6322)
  t545 = extract<31:24>(v6322)
  t546 = extract<23:16>(v6322)
  t547 = extract<15:8>(v6322)
  t548 = extract<63:56>(v6355)
  t549 = extract<55:48>(v6355)
  t550 = extract<47:40>(v6355)
  t551 = extract<39:32>(v6355)
  t552 = extract<31:24>(v6355)
  t553 = extract<23:16>(v6355)
  t554 = extract<15:8>(v6355)
  t555 = extract<63:56>(v6386)
  t556 = extract<55:48>(v6386)
  t557 = extract<47:40>(v6386)
  t558 = extract<39:32>(v6386)
  t559 = extract<31:24>(v6386)
  t560 = extract<23:16>(v6386)
  t561 = extract<15:8>(v6386)
  t562 = extract<63:56>(v6421)
  t563 = extract<55:48>(v6421)
  t564 = extract<47:40>(v6421)
  t565 = extract<39:32>(v6421)
  t566 = extract<31:24>(v6421)
  t567 = extract<23:16>(v6421)
  t568 = extract<15:8>(v6421)
  t569 = extract<63:56>(v6456)
  t570 = extract<55:48>(v6456)
  t571 = extract<47:40>(v6456)
  t572 = extract<39:32>(v6456)
  t573 = extract<31:24>(v6456)
  t574 = extract<23:16>(v6456)
  t575 = extract<15:8>(v6456)
  t576 = extract<63:56>(v6491)
  t577 = extract<55:48>(v6491)
  t578 = extract<47:40>(v6491)
  t579 = extract<39:32>(v6491)
  t580 = extract<31:24>(v6491)
  t581 = extract<23:16>(v6491)
  t582 = extract<15:8>(v6491)
  t583 = extract<63:56>(v6613)
  t584 = extract<55:48>(v6613)
  t585 = extract<47:40>(v6613)
  t586 = extract<39:32>(v6613)
  t587 = extract<31:24>(v6613)
  t588 = extract<23:16>(v6613)
  t589 = extract<15:8>(v6613)
  t590 = extract<63:56>(v6758)
  t591 = extract<55:48>(v6758)
  t592 = extract<47:40>(v6758)
  t593 = extract<39:32>(v6758)
  t594 = extract<31:24>(v6758)
  t595 = extract<23:16>(v6758)
  t596 = extract<15:8>(v6758)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414393a3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141050bea: mov rbp, rsp
    rbp = v2770;

    // 0x141050bf4: mov r13, r12
    r13 = v2673;

    // 0x141050c03: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x141050c0b: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141050c17: sub rax, rdi
    rax = t1;

    // 0x141050c33: mov r14, rdx
    r14 = v2849;

    // 0x141050c51: mov rdx, r11
    rdx = v2881;

    // 0x141050c58: imul rdx, rax
    rdx = v2813;

    // 0x141050c5c: lea rcx, [rdx + rdi]
    rcx = t2;

    // 0x141050c85: mov rsi, r9
    rsi = v2794;

    // 0x141050c88: sub rsi, rdi
    rsi = t3;

    // 0x141050c8b: sub rsi, rdx
    rsi = t4;

    // 0x141050c8e: imul rsi, r10
    rsi = v2945;

    // 0x141050c92: add rcx, rsi
    rcx = t5;

    // 0x141050ca9: sub rax, rdx
    rax = t6;

    // 0x141050cac: sub rax, rsi
    rax = t7;

    // 0x141050caf: mov rdx, qword ptr [r13]
    rdx = v2710;

    // 0x141050cbe: mov rdx, qword ptr [r13 + 8]
    rdx = v2048;

    // 0x141050cc9: mov rdx, qword ptr [r13 + 0x30]
    rdx = v2050;

    // 0x141050cd4: mov rdx, qword ptr [r13 + 0x50]
    rdx = v2054;

    // 0x141050cdc: mov rdx, qword ptr [r13 + 0x88]
    rdx = v2058;

    // 0x141050ce7: mov r15, qword ptr [r13 + 0xa8]
    r15 = v2315;

    // 0x141050cee: mov r9, qword ptr [r13 + 0xc0]
    r9 = v2390;

    // 0x141050cfc: mov rdx, qword ptr [r13 + 0xe8]
    rdx = v2051;

    // 0x141050d0a: mov rdx, qword ptr [r13 + 0x100]
    rdx = v2055;

    // 0x141050d18: mov rdx, qword ptr [r13 + 0x120]
    rdx = v2057;

    // 0x141050d26: mov rdx, qword ptr [r13 + 0x150]
    rdx = v2403;

    // 0x141050d34: mov rdx, qword ptr [r13 + 0x170]
    rdx = v2049;

    // 0x141050d42: mov rsi, qword ptr [rax + rcx]
    rsi = t8;

    // 0x141050d74: imul rax, r11
    rax = v3190;

    // 0x141050d9c: imul rdx, r10
    rdx = v3229;

    // 0x141050dd1: add rax, rdi
    rax = v3306;

    // 0x141050de4: mov rdx, rsi
    rdx = v3149;

    // 0x141050de7: sub rdx, rcx
    rdx = t9;

    // 0x141050df4: add rdi, rdx
    rdi = t10;

    // 0x141050df7: mov rdx, r14
    rdx = v2851;

    // 0x141050dfa: or rdx, r10
    rdx = v2933;

    // 0x141050dfd: imul rdi, rdx
    rdi = v3355;

    // 0x141050e11: sub rdx, rdi
    rdx = t11;

    // 0x141050e1e: add r8, rdx
    r8 = t12;

    // 0x141050e21: add rdi, rcx
    rdi = t13;

    // 0x141050e2e: add r11, rdi
    r11 = t14;

    // 0x141050e35: add r11, r8
    r11 = v3421;

    // 0x141050e38: mov rcx, r15
    rcx = v3069;

    // 0x141050f33: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3056;

    // 0x141050f37: mov r9, rdx
    r9 = v3721;

    // 0x141050f3a: xor r9, r8
    r9 = t15;

    // 0x141050f3d: imul r9, r8
    r9 = t16;

    // 0x141050f41: mov rcx, r9
    rcx = v3732;

    // 0x141050f44: shr rcx, 0x3c
    rcx = t17;

    // 0x141050f48: mov rdi, r9
    rdi = v3732;

    // 0x141050f4b: shr rdi, 0x20
    rdi = t18;

    // 0x141050f4f: shr rdi, cl
    rdi = t19;

    // 0x141050f5c: mov r14, rdx
    r14 = v3721;

    // 0x141050f5f: xor r14, rbx
    r14 = t20;

    // 0x141050f62: imul r14, rbx
    r14 = t21;

    // 0x141050f66: mov rcx, r14
    rcx = v3772;

    // 0x141050f69: shr rcx, 0x3c
    rcx = t22;

    // 0x141050f6d: mov r15, r14
    r15 = v3772;

    // 0x141050f70: shr r15, 0x20
    r15 = t23;

    // 0x141050f74: shr r15, cl
    r15 = t24;

    // 0x141050f77: xor rdi, r9
    rdi = t25;

    // 0x141050f7a: imul rdi, r8
    rdi = t26;

    // 0x141050f7e: xor r15, r14
    r15 = t27;

    // 0x141050f81: imul r15, rbx
    r15 = t28;

    // 0x141050f8f: mov rbx, rdx
    rbx = v3721;

    // 0x141050f92: xor rbx, r9
    rbx = t29;

    // 0x141050f95: imul rbx, r9
    rbx = t30;

    // 0x141050f99: mov rcx, rbx
    rcx = v3834;

    // 0x141050f9c: shr rcx, 0x3c
    rcx = t31;

    // 0x141050fa0: mov r8, rbx
    r8 = v3834;

    // 0x141050fa3: shr r8, 0x20
    r8 = t32;

    // 0x141050fa7: shr r8, cl
    r8 = t33;

    // 0x141050faa: xor r8, rbx
    r8 = t34;

    // 0x141050fad: imul r8, r9
    r8 = t35;

    // 0x141050fb1: xor r8, rdi
    r8 = t36;

    // 0x141050fbe: mov rbx, rdx
    rbx = v3721;

    // 0x141050fc1: xor rbx, r9
    rbx = t37;

    // 0x141050fc4: imul rbx, r9
    rbx = t38;

    // 0x141050fc8: mov rcx, rbx
    rcx = v3892;

    // 0x141050fcb: shr rcx, 0x3c
    rcx = t39;

    // 0x141050fcf: mov r14, rbx
    r14 = v3892;

    // 0x141050fd2: shr r14, 0x20
    r14 = t40;

    // 0x141050fd6: shr r14, cl
    r14 = t41;

    // 0x141050fe3: xor rcx, r8
    rcx = t42;

    // 0x141050fe6: xor r14, rbx
    r14 = t43;

    // 0x141050fe9: imul r14, r9
    r14 = t44;

    // 0x141050fed: xor r14, rdi
    r14 = t45;

    // 0x141050ffa: xor r9, r14
    r9 = t46;

    // 0x141051004: mov r8, qword ptr [rbp - 0x18]
    r8 = v3472;

    // 0x141051010: mov r8, qword ptr [rbp - 0x10]
    r8 = v3521;

    // 0x14105101c: mov r8, qword ptr [rbp - 0x30]
    r8 = v3559;

    // 0x141051028: mov r8, qword ptr [rbp - 0x28]
    r8 = v3597;

    // 0x141051034: mov r8, qword ptr [rbp - 0x20]
    r8 = v3635;

    // 0x141051040: mov r8, qword ptr [rbp - 0x60]
    r8 = v3673;

    // 0x141051057: xor r15, rdi
    r15 = t47;

    // 0x14105106b: add r8, r15
    r8 = t48;

    // 0x141051070: or r9, rcx
    r9 = t49;

    // 0x141051073: sete bl
    rbx = t50;

    // 0x141051080: xor rdx, r9
    rdx = t51;

    // 0x141051083: imul rdx, r9
    rdx = t52;

    // 0x141051087: mov rcx, rdx
    rcx = v4138;

    // 0x14105108a: shr rcx, 0x3c
    rcx = t53;

    // 0x14105108e: mov r15, rdx
    r15 = v4138;

    // 0x141051091: shr r15, 0x20
    r15 = t54;

    // 0x141051095: shr r15, cl
    r15 = t55;

    // 0x1410510a6: xor r15, rdx
    r15 = t56;

    // 0x1410510a9: imul r15, r9
    r15 = t57;

    // 0x1410510ad: xor r15, rdi
    r15 = t58;

    // 0x1410510bf: sete cl
    rcx = t59;

    // 0x1410510c2: mov r14, rcx
    r14 = v4215;

    // 0x1410510cf: mov r9, qword ptr [rbp - 0x58]
    r9 = v3043;

    // 0x1410510d3: mov rdi, r9
    rdi = v4221;

    // 0x1410510d6: xor rdi, rdx
    rdi = t60;

    // 0x1410510d9: imul rdi, rdx
    rdi = t61;

    // 0x1410510dd: mov rcx, rdi
    rcx = v4232;

    // 0x1410510e0: shr rcx, 0x3c
    rcx = t62;

    // 0x1410510e4: mov rax, rdi
    rax = v4232;

    // 0x1410510e7: shr rax, 0x20
    rax = t63;

    // 0x1410510eb: shr rax, cl
    rax = t64;

    // 0x1410510ee: and r14d, ebx
    r14 = t65;

    // 0x1410510f1: mov rsi, r14
    rsi = v4262;

    // 0x1410510f8: xor rax, rdi
    rax = t66;

    // 0x1410510fb: imul rax, rdx
    rax = t67;

    // 0x141051109: mov rdi, r9
    rdi = v4221;

    // 0x14105110c: mov r10, r9
    r10 = v4221;

    // 0x14105110f: xor rdi, rdx
    rdi = t68;

    // 0x141051112: imul rdi, rdx
    rdi = t69;

    // 0x141051116: mov rcx, rdi
    rcx = v4306;

    // 0x141051119: shr rcx, 0x3c
    rcx = t70;

    // 0x14105111d: mov r9, rdi
    r9 = v4306;

    // 0x141051120: shr r9, 0x20
    r9 = t71;

    // 0x141051124: shr r9, cl
    r9 = t72;

    // 0x141051127: xor r9, rdi
    r9 = t73;

    // 0x14105112a: imul r9, rdx
    r9 = t74;

    // 0x14105112e: xor r9, rax
    r9 = t75;

    // 0x14105113b: xor rdx, r9
    rdx = t76;

    // 0x141051148: mov rbx, r10
    rbx = v4297;

    // 0x14105114b: xor rbx, r9
    rbx = t77;

    // 0x14105114e: imul rbx, r9
    rbx = t78;

    // 0x141051152: mov rcx, rbx
    rcx = v4373;

    // 0x141051155: shr rcx, 0x3c
    rcx = t79;

    // 0x141051159: mov rdi, rbx
    rdi = v4373;

    // 0x14105115c: shr rdi, 0x20
    rdi = t80;

    // 0x141051160: shr rdi, cl
    rdi = t81;

    // 0x141051163: xor rdi, rbx
    rdi = t82;

    // 0x141051166: imul rdi, r9
    rdi = t83;

    // 0x14105116a: xor rdi, rax
    rdi = t84;

    // 0x141051177: mov rbx, r10
    rbx = v4297;

    // 0x14105117a: mov r11, r10
    r11 = v4297;

    // 0x14105117d: xor rbx, r9
    rbx = t85;

    // 0x141051180: imul rbx, r9
    rbx = t86;

    // 0x141051184: mov rcx, rbx
    rcx = v4433;

    // 0x141051187: shr rcx, 0x3c
    rcx = t87;

    // 0x14105118b: mov r14, rbx
    r14 = v4433;

    // 0x14105118e: shr r14, 0x20
    r14 = t88;

    // 0x141051192: shr r14, cl
    r14 = t89;

    // 0x14105119f: xor rcx, rdi
    rcx = t90;

    // 0x1410511a2: or rcx, rdx
    rcx = t91;

    // 0x1410511a5: xor r14, rbx
    r14 = t92;

    // 0x1410511a8: imul r14, r9
    r14 = t93;

    // 0x1410511ac: xor r14, rax
    r14 = t94;

    // 0x1410511b9: xor rdi, r14
    rdi = t95;

    // 0x1410511bc: imul r8, rsi
    r8 = t96;

    // 0x1410511c0: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2809;

    // 0x1410511c7: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2881;

    // 0x1410511df: sub rdx, r8
    rdx = t97;

    // 0x1410511e2: imul rdx, r9
    rdx = v4535;

    // 0x1410511e9: or rdi, rcx
    rdi = t98;

    // 0x1410511ec: sete r9b
    r9 = t99;

    // 0x1410511f0: mov r10, r9
    r10 = v4561;

    // 0x1410511fd: mov r9, r11
    r9 = v4424;

    // 0x141051200: xor r9, rdi
    r9 = t100;

    // 0x141051203: imul r9, rdi
    r9 = t101;

    // 0x141051207: mov rcx, r9
    rcx = v4576;

    // 0x14105120a: shr rcx, 0x3c
    rcx = t102;

    // 0x14105120e: mov r11, r9
    r11 = v4576;

    // 0x141051211: shr r11, 0x20
    r11 = t103;

    // 0x141051215: shr r11, cl
    r11 = t104;

    // 0x141051218: and r10d, ebx
    r10 = t105;

    // 0x14105121f: xor r11, r9
    r11 = t106;

    // 0x141051222: imul r11, rdi
    r11 = t107;

    // 0x141051226: xor r11, rax
    r11 = t108;

    // 0x141051230: add rdx, r8
    rdx = t109;

    // 0x141051233: mov rax, r11
    rax = v4635;

    // 0x141051236: sub rax, rdx
    rax = t110;

    // 0x141051243: add r12, rax
    r12 = t111;

    // 0x141051246: imul r12, r10
    r12 = t112;

    // 0x14105124a: add r12, rdx
    r12 = t113;

    // 0x141051257: mov r14, qword ptr [rbp - 0x48]
    r14 = v3149;

    // 0x14105125b: mov rax, r14
    rax = v4695;

    // 0x14105125e: xor rax, r8
    rax = t114;

    // 0x141051261: imul rax, r8
    rax = t115;

    // 0x141051265: mov rcx, rax
    rcx = v4706;

    // 0x141051268: shr rcx, 0x3c
    rcx = t116;

    // 0x14105126c: mov rdx, rax
    rdx = v4706;

    // 0x14105126f: shr rdx, 0x20
    rdx = t117;

    // 0x141051273: shr rdx, cl
    rdx = t118;

    // 0x141051276: xor rdx, rax
    rdx = t119;

    // 0x141051283: mov r10, r14
    r10 = v4695;

    // 0x141051286: xor r10, r9
    r10 = t120;

    // 0x141051289: imul r10, r9
    r10 = t121;

    // 0x14105128d: mov rcx, r10
    rcx = v4753;

    // 0x141051290: shr rcx, 0x3c
    rcx = t122;

    // 0x141051294: mov rax, r10
    rax = v4753;

    // 0x141051297: shr rax, 0x20
    rax = t123;

    // 0x14105129b: shr rax, cl
    rax = t124;

    // 0x14105129e: imul rdx, r8
    rdx = t125;

    // 0x1410512a2: xor rax, r10
    rax = t126;

    // 0x1410512a5: imul rax, r9
    rax = t127;

    // 0x1410512a9: xor rdx, rax
    rdx = t128;

    // 0x1410512b6: mov r9, r14
    r9 = v4695;

    // 0x1410512b9: xor r9, r8
    r9 = t129;

    // 0x1410512bc: imul r9, r8
    r9 = t130;

    // 0x1410512c0: mov rcx, r9
    rcx = v4815;

    // 0x1410512c3: shr rcx, 0x3c
    rcx = t131;

    // 0x1410512c7: mov r10, r9
    r10 = v4815;

    // 0x1410512ca: shr r10, 0x20
    r10 = t132;

    // 0x1410512ce: shr r10, cl
    r10 = t133;

    // 0x1410512db: xor rcx, rdx
    rcx = t134;

    // 0x1410512de: mov rdi, rcx
    rdi = v4846;

    // 0x1410512e8: xor r10, r9
    r10 = t135;

    // 0x1410512eb: imul r10, r8
    r10 = t136;

    // 0x1410512ef: xor r10, rax
    r10 = t137;

    // 0x1410512fc: xor rdx, r10
    rdx = t138;

    // 0x141051308: mov r15, rsi
    r15 = v4509;

    // 0x14105130b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2933;

    // 0x141051312: mov r10, r12
    r10 = v4685;

    // 0x141051315: neg r10
    r10 = t139;

    // 0x141051322: sub r9, r12
    r9 = t140;

    // 0x14105132c: imul r9, rcx
    r9 = v4929;

    // 0x141051330: mov rcx, rdi
    rcx = v4853;

    // 0x141051333: or rcx, rdx
    rcx = t141;

    // 0x141051336: sete dl
    rdx = t142;

    // 0x141051339: and dl, sil
    rdx = t143;

    // 0x141051346: mov r11, r14
    r11 = v4695;

    // 0x141051349: xor r11, r8
    r11 = t144;

    // 0x14105134c: imul r11, r8
    r11 = t145;

    // 0x141051350: mov rcx, r11
    rcx = v4983;

    // 0x141051353: shr rcx, 0x3c
    rcx = t146;

    // 0x141051357: mov rbx, r11
    rbx = v4983;

    // 0x14105135a: shr rbx, 0x20
    rbx = t147;

    // 0x14105135e: shr rbx, cl
    rbx = t148;

    // 0x141051361: xor rbx, r11
    rbx = t149;

    // 0x141051364: imul rbx, r8
    rbx = t150;

    // 0x141051368: xor rbx, rax
    rbx = t151;

    // 0x141051375: xor rcx, rbx
    rcx = t152;

    // 0x141051384: sete sil
    rsi = t153;

    // 0x141051388: movzx ecx, dl
    rcx = t154;

    // 0x14105138b: and esi, ecx
    rsi = t155;

    // 0x14105138d: mov r8, rsi
    r8 = v5059;

    // 0x14105139e: mov rsi, r14
    rsi = v4695;

    // 0x1410513a1: xor rsi, rdx
    rsi = t156;

    // 0x1410513a4: imul rsi, rdx
    rsi = t157;

    // 0x1410513a8: mov rcx, rsi
    rcx = v5090;

    // 0x1410513ab: shr rcx, 0x3c
    rcx = t158;

    // 0x1410513b6: mov rdi, rsi
    rdi = v5090;

    // 0x1410513b9: shr rdi, 0x20
    rdi = t159;

    // 0x1410513bd: shr rdi, cl
    rdi = t160;

    // 0x1410513c0: xor rdi, rsi
    rdi = t161;

    // 0x1410513c3: imul rdi, rdx
    rdi = t162;

    // 0x1410513c7: xor rdi, rax
    rdi = t163;

    // 0x1410513ca: mov rdx, rdi
    rdx = v5141;

    // 0x1410513d5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3970;

    // 0x1410513e4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3987;

    // 0x1410513f3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4004;

    // 0x1410513ff: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4021;

    // 0x14105140b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4038;

    // 0x141051417: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4055;

    // 0x14105141f: mov rsi, r10
    rsi = v4919;

    // 0x141051422: sub rsi, r9
    rsi = t164;

    // 0x14105142f: add rdi, rdx
    rdi = t165;

    // 0x141051432: add rdi, rsi
    rdi = t166;

    // 0x141051435: imul rdi, r8
    rdi = t167;

    // 0x141051439: add r9, rdi
    r9 = t168;

    // 0x14105143c: sub r10, r9
    r10 = t169;

    // 0x141051449: mov rbx, r13
    rbx = v5240;

    // 0x14105144c: xor rbx, r11
    rbx = v5290;

    // 0x141051453: mov rcx, rbx
    rcx = v5301;

    // 0x14105145a: mov rax, rbx
    rax = v5301;

    // 0x14105146e: add r8, r10
    r8 = t170;

    // 0x141051482: mov rbx, r13
    rbx = v5240;

    // 0x141051485: xor rbx, r11
    rbx = v5351;

    // 0x14105148c: mov rcx, rbx
    rcx = v5362;

    // 0x141051493: mov r10, rbx
    r10 = v5362;

    // 0x1410514b1: mov r14, r13
    r14 = v5240;

    // 0x1410514b4: xor r14, r11
    r14 = v5409;

    // 0x1410514bb: mov rcx, r14
    rcx = v5420;

    // 0x1410514c2: mov rbx, r14
    rbx = v5420;

    // 0x1410514f3: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2982;

    // 0x141051514: mov r15, r13
    r15 = v5240;

    // 0x141051517: xor r15, r10
    r15 = v5511;

    // 0x14105151e: mov rcx, r15
    rcx = v5522;

    // 0x141051525: mov r14, r15
    r14 = v5522;

    // 0x141051557: mov r15, r13
    r15 = v5240;

    // 0x14105155a: xor r15, r14
    r15 = v5595;

    // 0x141051561: mov rcx, r15
    rcx = v5606;

    // 0x141051568: mov r10, r15
    r10 = v5606;

    // 0x141051585: add rsi, r10
    rsi = t171;

    // 0x141051588: sub rsi, rdi
    rsi = t172;

    // 0x14105158b: sub rsi, r8
    rsi = v5681;

    // 0x141051598: add rax, rsi
    rax = t173;

    // 0x14105159b: add r12, qword ptr [rbp - 0x90]
    r12 = t174;

    // 0x1410515a2: add r12, r9
    r12 = t175;

    // 0x1410515a5: add r12, r8
    r12 = v5715;

    // 0x1410515b2: add rcx, r12
    rcx = t176;

    // 0x1410515b9: add rcx, rax
    rcx = v5733;

    // 0x1410515ca: mov r12, qword ptr [rbp - 0x70]
    r12 = v3056;

    // 0x1410515ce: mov rdx, r12
    rdx = v5766;

    // 0x1410515d1: and rdx, rax
    rdx = t177;

    // 0x1410515d4: add rdx, rdx
    rdx = t178;

    // 0x1410515d7: add rax, r12
    rax = t179;

    // 0x1410515da: mov rsi, rax
    rsi = v5785;

    // 0x1410515dd: sub rax, rdx
    rax = t180;

    // 0x1410515ea: mov r8, r12
    r8 = v5766;

    // 0x1410515ed: and r8, rdx
    r8 = t181;

    // 0x1410515f0: and rsi, rdx
    rsi = t182;

    // 0x1410515f3: and rax, rdx
    rax = t183;

    // 0x1410515f6: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3017;

    // 0x1410515fd: mov rdx, r15
    rdx = v5828;

    // 0x141051600: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3043;

    // 0x141051604: sub rdx, rcx
    rdx = t184;

    // 0x141051607: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4262;

    // 0x14105160b: imul rdi, rdx
    rdi = t185;

    // 0x14105160f: mov r9, r12
    r9 = v5766;

    // 0x141051612: shr r9, 0x26
    r9 = t186;

    // 0x141051616: mov rbx, r12
    rbx = v5766;

    // 0x141051619: shr rbx, 0x25
    rbx = t187;

    // 0x14105161d: and ebx, 0x1a3ccd0
    rbx = t188;

    // 0x141051629: seta r14b
    r14 = t189;

    // 0x14105162d: or r14d, ebx
    r14 = t190;

    // 0x141051633: adc r9d, 0
    r9 = t191;

    // 0x141051637: sub r9d, r14d
    r9 = t192;

    // 0x14105163a: add r9d, 0xd1e668
    r9 = t193;

    // 0x141051641: shl r9, 0x26
    r9 = t194;

    // 0x141051645: lea rsi, [rdi + rcx]
    rsi = t195;

    // 0x141051649: sub rax, rsi
    rax = t196;

    // 0x14105164c: add rax, r9
    rax = t197;

    // 0x14105164f: imul rax, qword ptr [rbp - 0x88]
    rax = v5951;

    // 0x141051657: add rdi, rax
    rdi = t198;

    // 0x14105165a: sub rdx, rdi
    rdx = t199;

    // 0x141051667: mov r9, qword ptr [rbp - 0x50]
    r9 = v2809;

    // 0x14105166e: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3069;

    // 0x141051675: sub r8, rsi
    r8 = t200;

    // 0x141051678: add r8, rdi
    r8 = t201;

    // 0x14105167b: imul rdx, qword ptr [rbp - 0x78]
    rdx = t202;

    // 0x141051680: sub r8, rax
    r8 = t203;

    // 0x141051683: sub r8, rdx
    r8 = t204;

    // 0x141051686: mov rdi, r8
    rdi = v6020;

    // 0x141051693: add r8, rdi
    r8 = t205;

    // 0x1410516a0: imul rdi, r15
    rdi = t206;

    // 0x1410516a4: sub rdi, rsi
    rdi = t207;

    // 0x1410516a7: add rsi, rax
    rsi = t208;

    // 0x1410516aa: sub rdi, rax
    rdi = t209;

    // 0x1410516ad: add rsi, rdx
    rsi = t210;

    // 0x1410516b0: sub rdi, rdx
    rdi = t211;

    // 0x1410516b3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5059;

    // 0x1410516b7: or rdx, qword ptr [rbp - 0x40]
    rdx = t212;

    // 0x1410516bb: imul r8, rdx
    r8 = t213;

    // 0x1410516bf: add rsi, r8
    rsi = t214;

    // 0x1410516c2: sub rdi, r8
    rdi = t215;

    // 0x1410516c5: or r11, qword ptr [rbp - 0x10]
    r11 = v5637;

    // 0x1410516cd: add rdi, rsi
    rdi = v6099;

    // 0x1410516d0: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v5032;

    // 0x1410516d7: or rbx, qword ptr [rbp - 0xa8]
    rbx = t216;

    // 0x1410516de: mov r14, qword ptr [rbp - 0x100]
    r14 = v3030;

    // 0x1410516e5: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3097;

    // 0x1410516ec: sub r14, rcx
    r14 = t217;

    // 0x141051705: or rbx, qword ptr [rbp - 0xb8]
    rbx = t218;

    // 0x14105170c: mov rax, qword ptr [rbp - 0xd8]
    rax = v4070;

    // 0x14105171b: mov r15, qword ptr [rbp - 0x98]
    r15 = v2792;

    // 0x141051722: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5745;

    // 0x14105172d: setne bl
    rbx = t219;

    // 0x141051730: or bl, r9b
    rbx = t219;

    // 0x141051733: and bl, r8b
    rbx = t220;

    // 0x141051736: movzx edi, bl
    rdi = t221;

    // 0x141051739: or rdi, r11
    rdi = v6241;

    // 0x14105173c: imul rdi, r14
    rdi = t222;

    // 0x141051740: add rdi, rcx
    rdi = t223;

    // 0x141051747: mov rdi, qword ptr [rbp - 0x120]
    rdi = v2794;

    // 0x14105174e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5225;

    // 0x141051759: add rcx, rdi
    rcx = v6273;

    // 0x141051760: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3043;

    // 0x141051764: sub r13, rdi
    r13 = t224;

    // 0x14105176b: add r13, rdi
    r13 = v6308;

    // 0x141051772: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5210;

    // 0x141051776: sub rcx, r12
    rcx = t225;

    // 0x14105177d: add rcx, r12
    rcx = v5766;

    // 0x141051791: mov r8, qword ptr [rbp - 0x110]
    r8 = v3084;

    // 0x141051798: imul rdi, r8
    rdi = t226;

    // 0x1410517a0: add rdi, r8
    rdi = v6376;

    // 0x1410517aa: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3110;

    // 0x1410517b1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5180;

    // 0x1410517b8: sub rcx, rdi
    rcx = t227;

    // 0x1410517bf: add rcx, rdi
    rcx = v6405;

    // 0x1410517c9: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3123;

    // 0x1410517d0: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5165;

    // 0x1410517d7: sub rcx, rdi
    rcx = t228;

    // 0x1410517de: add rcx, rdi
    rcx = v6440;

    // 0x1410517e8: mov r9, qword ptr [rbp - 0x138]
    r9 = v2807;

    // 0x1410517ef: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5195;

    // 0x1410517f3: sub rcx, r9
    rcx = t229;

    // 0x1410517fa: add rcx, r9
    rcx = v6475;

    // 0x141051804: or rsi, qword ptr [rbp - 0x108]
    rsi = v2849;

    // 0x14105180b: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3136;

    // 0x141051812: sub rbx, r9
    rbx = t230;

    // 0x141051815: mov r14, qword ptr [rbp - 0x78]
    r14 = v4606;

    // 0x141051819: or rsi, r14
    rsi = v6527;

    // 0x14105181c: imul rsi, rbx
    rsi = t231;

    // 0x14105182a: mov r12, qword ptr [rbp - 0x50]
    r12 = v2809;

    // 0x141051831: sub rdi, r9
    rdi = t232;

    // 0x141051834: sub rdi, rsi
    rdi = t233;

    // 0x141051841: add r8, rdi
    r8 = t234;

    // 0x141051844: imul r8, rdx
    r8 = t235;

    // 0x141051848: lea rdx, [rsi + r9]
    rdx = t236;

    // 0x14105184c: mov rdi, rbx
    rdi = v6519;

    // 0x14105184f: sub rdi, rsi
    rdi = t237;

    // 0x141051852: add rdx, r8
    rdx = t238;

    // 0x141051855: sub rdi, r8
    rdi = t239;

    // 0x14105185c: add rdi, rdx
    rdi = v6593;

    // 0x141051866: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4085;

    // 0x14105186d: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4635;

    // 0x141051874: sub rsi, rcx
    rsi = t240;

    // 0x141051881: add rdx, rsi
    rdx = t241;

    // 0x141051884: imul rdx, r14
    rdx = t242;

    // 0x141051888: add rdx, rcx
    rdx = t243;

    // 0x14105188b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5141;

    // 0x14105188f: sub rcx, rdx
    rcx = t244;

    // 0x14105189c: add rsi, rcx
    rsi = t245;

    // 0x14105189f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5059;

    // 0x1410518a3: imul rsi, rcx
    rsi = t246;

    // 0x1410518a7: sub rax, rdx
    rax = t247;

    // 0x1410518aa: mov r8, qword ptr [rbp - 0x90]
    r8 = v3000;

    // 0x1410518b1: sub rax, rsi
    rax = t248;

    // 0x1410518b4: sub rax, r8
    rax = t249;

    // 0x1410518c1: add rdi, rax
    rdi = t250;

    // 0x1410518c4: add rdx, r8
    rdx = t251;

    // 0x1410518c7: add rdx, rsi
    rdx = t252;

    // 0x1410518d4: add rax, rdx
    rax = t253;

    // 0x1410518db: add rax, rdi
    rax = v6746;

    // 0x141051918: mov rbx, qword ptr [rbp - 0x140]
    rbx = v3071;

    // 0x14105192f: add rdx, rax
    rdx = v6833;

    // 0x14105194d: mov r8, qword ptr [rbp - 0x80]
    r8 = v4262;

    // 0x141051951: imul rsi, r8
    rsi = t254;

    // 0x14105195f: add rdx, rsi
    rdx = t255;

    // 0x141051962: imul rdx, qword ptr [rbp - 0x88]
    rdx = v6872;

    // 0x14105196a: sub rsi, rdx
    rsi = t256;

    // 0x14105196d: lea rdi, [rsi + rax]
    rdi = t257;

    // 0x141051971: imul rdi, r14
    rdi = t258;

    // 0x141051975: sub rsi, rdi
    rsi = t259;

    // 0x141051982: add r9, rsi
    r9 = t260;

    // 0x141051985: imul r9, qword ptr [rbp - 0x40]
    r9 = v6908;

    // 0x14105198a: imul r8, rax
    r8 = t261;

    // 0x14105198e: sub rsi, r9
    rsi = t262;

    // 0x141051991: add rax, rsi
    rax = t263;

    // 0x141051994: imul rax, rcx
    rax = t264;

    // 0x141051998: sub rsi, rax
    rsi = t265;

    // 0x1410519a5: add r10, rsi
    r10 = t266;

    // 0x1410519ac: add r8, rbx
    r8 = t267;

    // 0x1410519af: add r8, rdx
    r8 = t268;

    // 0x1410519b2: add r8, rdi
    r8 = t269;

    // 0x1410519b5: add r8, r9
    r8 = t270;

    // 0x1410519b8: add r8, rax
    r8 = t271;

    // 0x1410519bb: add r8, r10
    r8 = v6998;

    // 0x1410519c8: add rax, r8
    rax = t272;

    // 0x1410519cb: add rax, qword ptr [rbp - 0x18]
    rax = t273;

    // 0x1410519cf: mov r12, r15
    r12 = v6197;

    // 0x1410519d9: pop rbp
    rbp = v2057;

    // 0x1403e7cfb: mov rsp, r12
    rsp = v7032;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6126;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6254;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6289;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6322;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6355;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6386;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6421;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6456;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6491;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6613;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e7d0b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t274;
    *(uint8_t*)0x7fff001fee4e = t275;
    *(uint8_t*)0x7fff001fee4d = t276;
    *(uint8_t*)0x7fff001fee4c = t277;
    *(uint8_t*)0x7fff001fee4b = t278;
    *(uint8_t*)0x7fff001fee4a = t279;
    *(uint8_t*)0x7fff001fee49 = t280;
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
    *(uint8_t*)0x7fff001fee77 = t281;
    *(uint8_t*)0x7fff001fee76 = t282;
    *(uint8_t*)0x7fff001fee75 = t283;
    *(uint8_t*)0x7fff001fee74 = t284;
    *(uint8_t*)0x7fff001fee73 = t285;
    *(uint8_t*)0x7fff001fee72 = t286;
    *(uint8_t*)0x7fff001fee71 = t287;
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
    *(uint8_t*)0x7fff001fee97 = t288;
    *(uint8_t*)0x7fff001fee96 = t289;
    *(uint8_t*)0x7fff001fee95 = t290;
    *(uint8_t*)0x7fff001fee94 = t291;
    *(uint8_t*)0x7fff001fee93 = t292;
    *(uint8_t*)0x7fff001fee92 = t293;
    *(uint8_t*)0x7fff001fee91 = t294;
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
    *(uint8_t*)0x7fff001feecf = t295;
    *(uint8_t*)0x7fff001feece = t296;
    *(uint8_t*)0x7fff001feecd = t297;
    *(uint8_t*)0x7fff001feecc = t298;
    *(uint8_t*)0x7fff001feecb = t299;
    *(uint8_t*)0x7fff001feeca = t300;
    *(uint8_t*)0x7fff001feec9 = t301;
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
    *(uint8_t*)0x7fff001fee27 = t302;
    *(uint8_t*)0x7fff001fee26 = t303;
    *(uint8_t*)0x7fff001fee25 = t304;
    *(uint8_t*)0x7fff001fee24 = t305;
    *(uint8_t*)0x7fff001fee23 = t306;
    *(uint8_t*)0x7fff001fee22 = t307;
    *(uint8_t*)0x7fff001fee21 = t308;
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
    *(uint8_t*)0x7fff001fef2f = t309;
    *(uint8_t*)0x7fff001fef2e = t310;
    *(uint8_t*)0x7fff001fef2d = t311;
    *(uint8_t*)0x7fff001fef2c = t312;
    *(uint8_t*)0x7fff001fef2b = t313;
    *(uint8_t*)0x7fff001fef2a = t314;
    *(uint8_t*)0x7fff001fef29 = t315;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t316;
    *(uint8_t*)0x7fff001fef3e = t317;
    *(uint8_t*)0x7fff001fef3d = t318;
    *(uint8_t*)0x7fff001fef3c = t319;
    *(uint8_t*)0x7fff001fef3b = t320;
    *(uint8_t*)0x7fff001fef3a = t321;
    *(uint8_t*)0x7fff001fef39 = t322;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t323;
    *(uint8_t*)0x7fff001fef46 = t324;
    *(uint8_t*)0x7fff001fef45 = t325;
    *(uint8_t*)0x7fff001fef44 = t326;
    *(uint8_t*)0x7fff001fef43 = t327;
    *(uint8_t*)0x7fff001fef42 = t328;
    *(uint8_t*)0x7fff001fef41 = t329;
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
    *(uint8_t*)0x7fff001fef67 = t330;
    *(uint8_t*)0x7fff001fef66 = t331;
    *(uint8_t*)0x7fff001fef65 = t332;
    *(uint8_t*)0x7fff001fef64 = t333;
    *(uint8_t*)0x7fff001fef63 = t334;
    *(uint8_t*)0x7fff001fef62 = t335;
    *(uint8_t*)0x7fff001fef61 = t336;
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
    *(uint8_t*)0x7fff001fef97 = t337;
    *(uint8_t*)0x7fff001fef96 = t338;
    *(uint8_t*)0x7fff001fef95 = t339;
    *(uint8_t*)0x7fff001fef94 = t340;
    *(uint8_t*)0x7fff001fef93 = t341;
    *(uint8_t*)0x7fff001fef92 = t342;
    *(uint8_t*)0x7fff001fef91 = t343;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t344;
    *(uint8_t*)0x7fff001fef9e = t345;
    *(uint8_t*)0x7fff001fef9d = t346;
    *(uint8_t*)0x7fff001fef9c = t347;
    *(uint8_t*)0x7fff001fef9b = t348;
    *(uint8_t*)0x7fff001fef9a = t349;
    *(uint8_t*)0x7fff001fef99 = t350;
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
    *(uint8_t*)0x7fff001fefb7 = t351;
    *(uint8_t*)0x7fff001fefb6 = t352;
    *(uint8_t*)0x7fff001fefb5 = t353;
    *(uint8_t*)0x7fff001fefb4 = t354;
    *(uint8_t*)0x7fff001fefb3 = t355;
    *(uint8_t*)0x7fff001fefb2 = t356;
    *(uint8_t*)0x7fff001fefb1 = t357;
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

    // 0x14040c9a7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414393b4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414393c5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141050be9: push rbp
    *(uint8_t*)0x7fff001fee37 = t330;
    *(uint8_t*)0x7fff001fee36 = t331;
    *(uint8_t*)0x7fff001fee35 = t332;
    *(uint8_t*)0x7fff001fee34 = t333;
    *(uint8_t*)0x7fff001fee33 = t334;
    *(uint8_t*)0x7fff001fee32 = t335;
    *(uint8_t*)0x7fff001fee31 = t336;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141050bfc: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v2794;

    // 0x141050c1a: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t358;
    *(uint8_t*)0x7fff001fecfe = t359;
    *(uint8_t*)0x7fff001fecfd = t360;
    *(uint8_t*)0x7fff001fecfc = t361;
    *(uint8_t*)0x7fff001fecfb = t362;
    *(uint8_t*)0x7fff001fecfa = t363;
    *(uint8_t*)0x7fff001fecf9 = t364;
    *(uint64_t*)0x7fff001fecf8 = v2807;

    // 0x141050c2d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x699d7bbe37691029;

    // 0x141050c36: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2849;

    // 0x141050c4a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x699d7bbe3769102a;

    // 0x141050c54: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2881;

    // 0x141050c6a: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x30c35b937a0797b7;

    // 0x141050c6d: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141050c7e: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x30c35b937a0797b8;

    // 0x141050ca2: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xe9850a391bae757c;

    // 0x141050cb3: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x17;
    *(uint8_t*)0x7fff001feda6 = 0xa2;
    *(uint8_t*)0x7fff001feda5 = 0x68;
    *(uint8_t*)0x7fff001feda4 = 0xda;
    *(uint8_t*)0x7fff001feda3 = 0xf5;
    *(uint8_t*)0x7fff001feda2 = 0x74;
    *(uint8_t*)0x7fff001feda1 = 0x52;
    *(uint64_t*)0x7fff001feda0 = v3000;

    // 0x141050cc2: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t365;
    *(uint8_t*)0x7fff001fed46 = t366;
    *(uint8_t*)0x7fff001fed45 = t367;
    *(uint8_t*)0x7fff001fed44 = t368;
    *(uint8_t*)0x7fff001fed43 = t369;
    *(uint8_t*)0x7fff001fed42 = t370;
    *(uint8_t*)0x7fff001fed41 = t371;
    *(uint64_t*)0x7fff001fed40 = v3017;

    // 0x141050ccd: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t372;
    *(uint8_t*)0x7fff001fed36 = t373;
    *(uint8_t*)0x7fff001fed35 = t374;
    *(uint8_t*)0x7fff001fed34 = t375;
    *(uint8_t*)0x7fff001fed33 = t376;
    *(uint8_t*)0x7fff001fed32 = t377;
    *(uint8_t*)0x7fff001fed31 = t378;
    *(uint64_t*)0x7fff001fed30 = v3030;

    // 0x141050cd8: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t379;
    *(uint8_t*)0x7fff001fedde = t380;
    *(uint8_t*)0x7fff001feddd = t381;
    *(uint8_t*)0x7fff001feddc = t382;
    *(uint8_t*)0x7fff001feddb = t383;
    *(uint8_t*)0x7fff001fedda = t384;
    *(uint8_t*)0x7fff001fedd9 = t385;
    *(uint64_t*)0x7fff001fedd8 = v3043;

    // 0x141050ce3: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t386;
    *(uint8_t*)0x7fff001fedc6 = t387;
    *(uint8_t*)0x7fff001fedc5 = t388;
    *(uint8_t*)0x7fff001fedc4 = t389;
    *(uint8_t*)0x7fff001fedc3 = t390;
    *(uint8_t*)0x7fff001fedc2 = t391;
    *(uint8_t*)0x7fff001fedc1 = t392;
    *(uint64_t*)0x7fff001fedc0 = v3056;

    // 0x141050cf5: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v3071;

    // 0x141050d03: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t393;
    *(uint8_t*)0x7fff001fed26 = t394;
    *(uint8_t*)0x7fff001fed25 = t395;
    *(uint8_t*)0x7fff001fed24 = t396;
    *(uint8_t*)0x7fff001fed23 = t397;
    *(uint8_t*)0x7fff001fed22 = t398;
    *(uint8_t*)0x7fff001fed21 = t399;
    *(uint64_t*)0x7fff001fed20 = v3084;

    // 0x141050d11: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t400;
    *(uint8_t*)0x7fff001fed3e = t401;
    *(uint8_t*)0x7fff001fed3d = t402;
    *(uint8_t*)0x7fff001fed3c = t403;
    *(uint8_t*)0x7fff001fed3b = t404;
    *(uint8_t*)0x7fff001fed3a = t405;
    *(uint8_t*)0x7fff001fed39 = t406;
    *(uint64_t*)0x7fff001fed38 = v3097;

    // 0x141050d1f: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t407;
    *(uint8_t*)0x7fff001fed1e = t408;
    *(uint8_t*)0x7fff001fed1d = t409;
    *(uint8_t*)0x7fff001fed1c = t410;
    *(uint8_t*)0x7fff001fed1b = t411;
    *(uint8_t*)0x7fff001fed1a = t412;
    *(uint8_t*)0x7fff001fed19 = t413;
    *(uint64_t*)0x7fff001fed18 = v3110;

    // 0x141050d2d: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t414;
    *(uint8_t*)0x7fff001fed0e = t415;
    *(uint8_t*)0x7fff001fed0d = t416;
    *(uint8_t*)0x7fff001fed0c = t417;
    *(uint8_t*)0x7fff001fed0b = t418;
    *(uint8_t*)0x7fff001fed0a = t419;
    *(uint8_t*)0x7fff001fed09 = t420;
    *(uint64_t*)0x7fff001fed08 = v3123;

    // 0x141050d3b: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t421;
    *(uint8_t*)0x7fff001fed06 = t422;
    *(uint8_t*)0x7fff001fed05 = t423;
    *(uint8_t*)0x7fff001fed04 = t424;
    *(uint8_t*)0x7fff001fed03 = t425;
    *(uint8_t*)0x7fff001fed02 = t426;
    *(uint8_t*)0x7fff001fed01 = t427;
    *(uint64_t*)0x7fff001fed00 = v3136;

    // 0x141050d46: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = v1039;
    *(uint8_t*)0x7fff001fedee = v1037;
    *(uint8_t*)0x7fff001feded = v1035;
    *(uint8_t*)0x7fff001fedec = v1033;
    *(uint8_t*)0x7fff001fedeb = v1031;
    *(uint8_t*)0x7fff001fedea = v1029;
    *(uint8_t*)0x7fff001fede9 = v1027;
    *(uint64_t*)0x7fff001fede8 = v3149;

    // 0x141050d98: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2933;

    // 0x141050dc3: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v3069;

    // 0x141050e5f: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3472;

    // 0x141050e70: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x77;
    *(uint8_t*)0x7fff001fede6 = 0x92;
    *(uint8_t*)0x7fff001fede5 = 0x22;
    *(uint8_t*)0x7fff001fede4 = 0x74;
    *(uint8_t*)0x7fff001fede3 = 0x56;
    *(uint8_t*)0x7fff001fede2 = 0xc;
    *(uint8_t*)0x7fff001fede1 = 0xb5;
    *(uint64_t*)0x7fff001fede0 = v2809;

    // 0x141050e84: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3521;

    // 0x141050ea5: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3559;

    // 0x141050ec6: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3597;

    // 0x141050ee7: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3635;

    // 0x141050f08: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3673;

    // 0x141050ffd: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2982;

    // 0x14105100c: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3970;

    // 0x141051018: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3987;

    // 0x141051024: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4004;

    // 0x141051030: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4021;

    // 0x14105103c: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4038;

    // 0x141051048: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4055;

    // 0x141051050: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4070;

    // 0x14105105a: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t428;
    *(uint8_t*)0x7fff001fed56 = t429;
    *(uint8_t*)0x7fff001fed55 = t430;
    *(uint8_t*)0x7fff001fed54 = t431;
    *(uint8_t*)0x7fff001fed53 = t432;
    *(uint8_t*)0x7fff001fed52 = t433;
    *(uint8_t*)0x7fff001fed51 = t434;
    *(uint64_t*)0x7fff001fed50 = v4085;

    // 0x1410510a2: mov qword ptr [rcx + rax], r11
    *(uint8_t*)0x7fff001ff00f = t435;
    *(uint8_t*)0x7fff001ff00e = t436;
    *(uint8_t*)0x7fff001ff00d = t437;
    *(uint8_t*)0x7fff001ff00c = t438;
    *(uint8_t*)0x7fff001ff00b = t439;
    *(uint8_t*)0x7fff001ff00a = t440;
    *(uint8_t*)0x7fff001ff009 = t441;
    *(uint64_t*)0x7fff001ff008 = v3433;

    // 0x1410510bc: cmp r15, rax
    *(bytes<0>*)<sym> = t442;

    // 0x1410510ee: and r14d, ebx
    *(bytes<0>*)<sym> = t443;

    // 0x1410510f4: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t444;
    *(uint8_t*)0x7fff001fedb6 = t445;
    *(uint8_t*)0x7fff001fedb5 = t446;
    *(uint8_t*)0x7fff001fedb4 = t447;
    *(uint8_t*)0x7fff001fedb3 = t448;
    *(uint8_t*)0x7fff001fedb2 = t449;
    *(uint8_t*)0x7fff001fedb1 = t450;
    *(uint64_t*)0x7fff001fedb0 = v4262;

    // 0x1410511ce: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4515;

    // 0x141051218: and r10d, ebx
    *(bytes<0>*)<sym> = t451;

    // 0x14105121b: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t452;
    *(uint8_t*)0x7fff001fedbe = t453;
    *(uint8_t*)0x7fff001fedbd = t454;
    *(uint8_t*)0x7fff001fedbc = t455;
    *(uint8_t*)0x7fff001fedbb = t456;
    *(uint8_t*)0x7fff001fedba = t457;
    *(uint8_t*)0x7fff001fedb9 = t458;
    *(uint64_t*)0x7fff001fedb8 = v4606;

    // 0x141051229: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t459;
    *(uint8_t*)0x7fff001fed66 = t460;
    *(uint8_t*)0x7fff001fed65 = t461;
    *(uint8_t*)0x7fff001fed64 = t462;
    *(uint8_t*)0x7fff001fed63 = t463;
    *(uint8_t*)0x7fff001fed62 = t464;
    *(uint8_t*)0x7fff001fed61 = t465;
    *(uint64_t*)0x7fff001fed60 = v4635;

    // 0x1410512e1: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t466;
    *(uint8_t*)0x7fff001fed8e = t467;
    *(uint8_t*)0x7fff001fed8d = t468;
    *(uint8_t*)0x7fff001fed8c = t469;
    *(uint8_t*)0x7fff001fed8b = t470;
    *(uint8_t*)0x7fff001fed8a = t471;
    *(uint8_t*)0x7fff001fed89 = t472;
    *(uint64_t*)0x7fff001fed88 = v4846;

    // 0x1410512ff: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t473;
    *(uint8_t*)0x7fff001fed7e = t474;
    *(uint8_t*)0x7fff001fed7d = t475;
    *(uint8_t*)0x7fff001fed7c = t476;
    *(uint8_t*)0x7fff001fed7b = t477;
    *(uint8_t*)0x7fff001fed7a = t478;
    *(uint8_t*)0x7fff001fed79 = t479;
    *(uint64_t*)0x7fff001fed78 = v4886;

    // 0x141051328: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4937;

    // 0x141051378: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t480;
    *(uint8_t*)0x7fff001fed96 = t481;
    *(uint8_t*)0x7fff001fed95 = t482;
    *(uint8_t*)0x7fff001fed94 = t483;
    *(uint8_t*)0x7fff001fed93 = t484;
    *(uint8_t*)0x7fff001fed92 = t485;
    *(uint8_t*)0x7fff001fed91 = t486;
    *(uint64_t*)0x7fff001fed90 = v5032;

    // 0x141051388: movzx ecx, dl
    *(bytes<0>*)<sym> = t487;
    *(bytes<0>*)<sym> = t488;

    // 0x14105138b: and esi, ecx
    *(bytes<0>*)<sym> = t489;

    // 0x141051390: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t490;
    *(uint8_t*)0x7fff001fedfe = t491;
    *(uint8_t*)0x7fff001fedfd = t492;
    *(uint8_t*)0x7fff001fedfc = t493;
    *(uint8_t*)0x7fff001fedfb = t494;
    *(uint8_t*)0x7fff001fedfa = t495;
    *(uint8_t*)0x7fff001fedf9 = t496;
    *(uint64_t*)0x7fff001fedf8 = v5059;

    // 0x1410513af: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x1410513cd: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t497;
    *(uint8_t*)0x7fff001fedee = t498;
    *(uint8_t*)0x7fff001feded = t499;
    *(uint8_t*)0x7fff001fedec = t500;
    *(uint8_t*)0x7fff001fedeb = t501;
    *(uint8_t*)0x7fff001fedea = t502;
    *(uint8_t*)0x7fff001fede9 = t503;
    *(uint64_t*)0x7fff001fede8 = v5141;

    // 0x1410513dd: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5165;

    // 0x1410513ec: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5180;

    // 0x1410513fb: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5195;

    // 0x141051407: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5210;

    // 0x141051413: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5225;

    // 0x141051547: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9288fc1b8d01f167;

    // 0x141051577: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5637;

    // 0x1410515bc: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t504;
    *(uint8_t*)0x7fff001fee1e = t505;
    *(uint8_t*)0x7fff001fee1d = t506;
    *(uint8_t*)0x7fff001fee1c = t507;
    *(uint8_t*)0x7fff001fee1b = t508;
    *(uint8_t*)0x7fff001fee1a = t509;
    *(uint8_t*)0x7fff001fee19 = t510;
    *(uint64_t*)0x7fff001fee18 = v5745;

    // 0x14105161d: and ebx, 0x1a3ccd0
    *(bytes<0>*)<sym> = t511;

    // 0x141051626: cmp rax, rsi
    *(bytes<0>*)<sym> = t512;

    // 0x14105162d: or r14d, ebx
    *(bytes<0>*)<sym> = t513;

    // 0x141051630: cmp rsi, r8
    *(bytes<0>*)<sym> = t514;

    // 0x141051633: adc r9d, 0
    *(bytes<0>*)<sym> = t515;

    // 0x141051637: sub r9d, r14d
    *(bytes<0>*)<sym> = t516;

    // 0x14105163a: add r9d, 0xd1e668
    *(bytes<0>*)<sym> = t517;

    // 0x141051726: mov qword ptr [r15], rbx
    *(uint8_t*)0x7fff001fee47 = t518;
    *(uint8_t*)0x7fff001fee46 = t519;
    *(uint8_t*)0x7fff001fee45 = t520;
    *(uint8_t*)0x7fff001fee44 = t521;
    *(uint8_t*)0x7fff001fee43 = t522;
    *(uint8_t*)0x7fff001fee42 = t523;
    *(uint8_t*)0x7fff001fee41 = t524;
    *(uint64_t*)0x7fff001fee40 = v6199;

    // 0x141051729: mov qword ptr [r15 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t525;
    *(uint8_t*)0x7fff001fee4e = t526;
    *(uint8_t*)0x7fff001fee4d = t527;
    *(uint8_t*)0x7fff001fee4c = t528;
    *(uint8_t*)0x7fff001fee4b = t529;
    *(uint8_t*)0x7fff001fee4a = t530;
    *(uint8_t*)0x7fff001fee49 = t531;
    *(uint64_t*)0x7fff001fee48 = v6126;

    // 0x141051736: movzx edi, bl
    *(bytes<0>*)<sym> = t532;
    *(bytes<0>*)<sym> = t533;

    // 0x141051743: mov qword ptr [r15 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t534;
    *(uint8_t*)0x7fff001fee76 = t535;
    *(uint8_t*)0x7fff001fee75 = t536;
    *(uint8_t*)0x7fff001fee74 = t537;
    *(uint8_t*)0x7fff001fee73 = t538;
    *(uint8_t*)0x7fff001fee72 = t539;
    *(uint8_t*)0x7fff001fee71 = t540;
    *(uint64_t*)0x7fff001fee70 = v6254;

    // 0x14105175c: mov qword ptr [r15 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6289;

    // 0x14105176e: mov qword ptr [r15 + 0x50], r13
    *(uint8_t*)0x7fff001fee97 = t541;
    *(uint8_t*)0x7fff001fee96 = t542;
    *(uint8_t*)0x7fff001fee95 = t543;
    *(uint8_t*)0x7fff001fee94 = t544;
    *(uint8_t*)0x7fff001fee93 = t545;
    *(uint8_t*)0x7fff001fee92 = t546;
    *(uint8_t*)0x7fff001fee91 = t547;
    *(uint64_t*)0x7fff001fee90 = v6322;

    // 0x141051780: mov qword ptr [r15 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t548;
    *(uint8_t*)0x7fff001feece = t549;
    *(uint8_t*)0x7fff001feecd = t550;
    *(uint8_t*)0x7fff001feecc = t551;
    *(uint8_t*)0x7fff001feecb = t552;
    *(uint8_t*)0x7fff001feeca = t553;
    *(uint8_t*)0x7fff001feec9 = t554;
    *(uint64_t*)0x7fff001feec8 = v6355;

    // 0x1410517a3: mov qword ptr [r15 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t555;
    *(uint8_t*)0x7fff001fef2e = t556;
    *(uint8_t*)0x7fff001fef2d = t557;
    *(uint8_t*)0x7fff001fef2c = t558;
    *(uint8_t*)0x7fff001fef2b = t559;
    *(uint8_t*)0x7fff001fef2a = t560;
    *(uint8_t*)0x7fff001fef29 = t561;
    *(uint64_t*)0x7fff001fef28 = v6386;

    // 0x1410517c2: mov qword ptr [r15 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t562;
    *(uint8_t*)0x7fff001fef66 = t563;
    *(uint8_t*)0x7fff001fef65 = t564;
    *(uint8_t*)0x7fff001fef64 = t565;
    *(uint8_t*)0x7fff001fef63 = t566;
    *(uint8_t*)0x7fff001fef62 = t567;
    *(uint8_t*)0x7fff001fef61 = t568;
    *(uint64_t*)0x7fff001fef60 = v6421;

    // 0x1410517e1: mov qword ptr [r15 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t569;
    *(uint8_t*)0x7fff001fef96 = t570;
    *(uint8_t*)0x7fff001fef95 = t571;
    *(uint8_t*)0x7fff001fef94 = t572;
    *(uint8_t*)0x7fff001fef93 = t573;
    *(uint8_t*)0x7fff001fef92 = t574;
    *(uint8_t*)0x7fff001fef91 = t575;
    *(uint64_t*)0x7fff001fef90 = v6456;

    // 0x1410517fd: mov qword ptr [r15 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t576;
    *(uint8_t*)0x7fff001fef9e = t577;
    *(uint8_t*)0x7fff001fef9d = t578;
    *(uint8_t*)0x7fff001fef9c = t579;
    *(uint8_t*)0x7fff001fef9b = t580;
    *(uint8_t*)0x7fff001fef9a = t581;
    *(uint8_t*)0x7fff001fef99 = t582;
    *(uint64_t*)0x7fff001fef98 = v6491;

    // 0x14105185f: mov qword ptr [r15 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t583;
    *(uint8_t*)0x7fff001fefb6 = t584;
    *(uint8_t*)0x7fff001fefb5 = t585;
    *(uint8_t*)0x7fff001fefb4 = t586;
    *(uint8_t*)0x7fff001fefb3 = t587;
    *(uint8_t*)0x7fff001fefb2 = t588;
    *(uint8_t*)0x7fff001fefb1 = t589;
    *(uint64_t*)0x7fff001fefb0 = v6613;

    // 0x1410518de: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t590;
    *(uint8_t*)0x7fff001fefde = t591;
    *(uint8_t*)0x7fff001fefdd = t592;
    *(uint8_t*)0x7fff001fefdc = t593;
    *(uint8_t*)0x7fff001fefdb = t594;
    *(uint8_t*)0x7fff001fefda = t595;
    *(uint8_t*)0x7fff001fefd9 = t596;
    *(uint64_t*)0x7fff001fefd8 = v6758;

    // 0x1410518ff: mov qword ptr [r15 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x79;
    *(uint8_t*)0x7fff001fefe6 = 0x3e;
    *(uint8_t*)0x7fff001fefe5 = 0xc7;
    *(uint8_t*)0x7fff001fefe4 = 0x43;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0xed;
    *(uint8_t*)0x7fff001fefe1 = 0xee;
    *(uint64_t*)0x7fff001fefe0 = v6788;

    // 0x141051932: mov qword ptr [r15 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3e;
    *(uint8_t*)0x7fff001fefe9 = 0x2f;
    *(uint64_t*)0x7fff001fefe8 = v6841;

    // 0x1403e7cfe: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x7d;
    *(uint64_t*)0x7fff001fee38 = 0x1403e7d03;

    // 0x1403e7d0b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x7d;
    *(uint64_t*)0x7fff001feff8 = 0x1403e7d0f;

    // 0x182c: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
