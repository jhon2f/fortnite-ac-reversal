# Devirtualized pseudocode — chain driver_1403ae5f5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ae5f5` |
| seed | `0xc2554a36613c2231` |
| insns_emulated | `3203` |
| expected_insns | `799` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xdcab7ff4e9d92dab` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 801 |
| raw mem_writes | 5635 |
| stmts after lifting | 1902 |
| constant-only writes before fold | 944 |
| constant-only writes after fold  | 944 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 465 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.78 |

## Final register state (meta.final_regs)

```
   rax = 0xdcab7ff4e9d91ba1
   rcx = 0x2dd95f28e51c7361
   rdx = 0xbe5995e0f961e140
   r12 = 0x7fff001ff070
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xdcab7ff4e9d92dad
```

## CSE common sub-expressions

```
    t1 = (v2970 ^ v2403)
    t2 = (v3128 * v3087)
    t3 = (v3134 & v3117)
    t4 = (v3150 >> 0x26)
    t5 = zext<?>(v3167)
    t6 = (v3168 << 0x26)
    t7 = (v3176 | v3136)
    t8 = (v3192 - v3183)
    t9 = (v3279 & v3117)
   t10 = zext<?>(v3309)
   t11 = (v3310 << 0x26)
   t12 = (v3318 | v3287)
   t13 = (v3332 - v3325)
   t14 = (v3691 ^ v3687)
   t15 = (v3693 * v3687)
   t16 = (v3704 >> 0x3c)
   t17 = (v3713 >> 0x20)
   t18 = (v3715 >> (zext<64>(extract<7:0>(v3706)) & 0x3f))
   t19 = (v3731 ^ v3729)
   t20 = (v3733 * v3729)
   t21 = (v3744 >> 0x3c)
   t22 = (v3753 >> 0x20)
   t23 = (v3755 >> (zext<64>(extract<7:0>(v3746)) & 0x3f))
   t24 = (v3722 ^ v3700)
   t25 = (v3769 * v3687)
   t26 = (v3762 ^ v3740)
   t27 = (v3780 * v3729)
   t28 = (v3787 ^ v3776)
   t29 = (v3798 + v3791)
   t30 = (v3810 ^ v3808)
   t31 = (v3812 * v3808)
   t32 = (v3823 >> 0x3c)
   t33 = (v3832 >> 0x20)
   t34 = (v3834 >> (zext<64>(extract<7:0>(v3825)) & 0x3f))
   t35 = (v3841 ^ v3819)
   t36 = (v3848 * v3808)
   t37 = (v3855 ^ v3776)
   t38 = (v3866 ^ v3859)
   t39 = (v3877 ^ v3875)
   t40 = (v3879 * v3875)
   t41 = (v3890 >> 0x3c)
   t42 = (v3899 >> 0x20)
   t43 = (v3901 >> (zext<64>(extract<7:0>(v3892)) & 0x3f))
   t44 = (v3908 ^ v3886)
   t45 = (v3915 * v3875)
   t46 = (v3922 ^ v3776)
   t47 = (v3933 ^ v3926)
   t48 = (v3935 | v3868)
   t49 = concat(0x0, ((v3954 == 1) ? 0x1 : 0x0))
   t50 = (v3960 ^ v3958)
   t51 = (v3962 * v3958)
   t52 = (v3973 >> 0x3c)
   t53 = (v3982 >> 0x20)
   t54 = (v3984 >> (zext<64>(extract<7:0>(v3975)) & 0x3f))
   t55 = (v3991 ^ v3969)
   t56 = (v3998 * v3958)
   t57 = (v4005 ^ v3776)
   t58 = concat(0x0, ((v4031 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v4035)
   t60 = (v4036 * v3800)
   t61 = (v4252 - v4083)
   t62 = (v4254 + v4262)
   t63 = (v4455 + v4083)
   t64 = (v4083 + v4276)
   t65 = (v4448 - v4476)
   t66 = (v4492 + v4484)
   t67 = (v4504 * v3087)
   t68 = (v4512 ^ v4510)
   t69 = (v4514 * v4510)
   t70 = (v4525 >> 0x3c)
   t71 = (v4534 >> 0x20)
   t72 = (v4536 >> (zext<64>(extract<7:0>(v4527)) & 0x3f))
   t73 = (v4543 ^ v4521)
   t74 = (v4559 ^ v4557)
   t75 = (v4561 * v4557)
   t76 = (v4572 >> 0x3c)
   t77 = (v4581 >> 0x20)
   t78 = (v4583 >> (zext<64>(extract<7:0>(v4574)) & 0x3f))
   t79 = (v4550 * v4510)
   t80 = (v4590 ^ v4568)
   t81 = (v4601 * v4557)
   t82 = (v4608 ^ v4597)
   t83 = (v4621 ^ v4619)
   t84 = (v4623 * v4619)
   t85 = (v4634 >> 0x3c)
   t86 = (v4643 >> 0x20)
   t87 = (v4645 >> (zext<64>(extract<7:0>(v4636)) & 0x3f))
   t88 = (v4659 ^ v4612)
   t89 = (v4652 ^ v4630)
   t90 = (v4668 * v4619)
   t91 = (v4675 ^ v4597)
   t92 = (v4686 ^ v4679)
   t93 = (v4688 | v4661)
   t94 = concat(extract<63:8>(v4679), ((v4704 == 1) ? 0x1 : 0x0))
   t95 = concat(extract<63:8>(v4679), (((v4704 == 1) ? 0x1 : 0x0) & 0x1))
   t96 = (v4717 ^ v4715)
   t97 = (v4719 * v4715)
   t98 = (v4730 >> 0x3c)
   t99 = (v4739 >> 0x20)
  t100 = (v4741 >> (zext<64>(extract<7:0>(v4732)) & 0x3f))
  t101 = (v4748 ^ v4726)
  t102 = (v4755 * v4715)
  t103 = (v4762 ^ v4597)
  t104 = concat(0x0, ((v4781 == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v4788)
  t106 = zext<?>(v4791)
  t107 = (v4812 ^ v4810)
  t108 = (v4814 * v4810)
  t109 = (v4825 >> 0x3c)
  t110 = (v4834 >> 0x20)
  t111 = (v4836 >> (zext<64>(extract<7:0>(v4827)) & 0x3f))
  t112 = (v4843 ^ v4821)
  t113 = (v4850 * v4810)
  t114 = (v4857 ^ v4597)
  t115 = (v4887 - v4879)
  t116 = (v4897 + v4889)
  t117 = (v4899 * v4792)
  t118 = (v4911 - v4879)
  t119 = (v4913 - v4907)
  t120 = (v4933 ^ v4929)
  t121 = (v4935 * v4929)
  t122 = (v4946 >> 0x3c)
  t123 = (v4955 >> 0x20)
  t124 = (v4957 >> (zext<64>(extract<7:0>(v4948)) & 0x3f))
  t125 = (v4973 ^ v4971)
  t126 = (v4975 * v4971)
  t127 = (v4986 >> 0x3c)
  t128 = (v4995 >> 0x20)
  t129 = (v4997 >> (zext<64>(extract<7:0>(v4988)) & 0x3f))
  t130 = (v4964 ^ v4942)
  t131 = (v5011 * v4929)
  t132 = (v5004 ^ v4982)
  t133 = (v5022 * v4971)
  t134 = (v5018 ^ v5029)
  t135 = (v5040 ^ v5033)
  t136 = (v5051 ^ v5049)
  t137 = (v5053 * v5049)
  t138 = (v5064 >> 0x3c)
  t139 = (v5073 >> 0x20)
  t140 = (v5075 >> (zext<64>(extract<7:0>(v5066)) & 0x3f))
  t141 = (v5082 ^ v5060)
  t142 = (v5089 * v5049)
  t143 = (v5096 ^ v5029)
  t144 = (v5107 ^ v5100)
  t145 = (v5118 ^ v5116)
  t146 = (v5120 * v5116)
  t147 = (v5131 >> 0x3c)
  t148 = (v5140 >> 0x20)
  t149 = (v5142 >> (zext<64>(extract<7:0>(v5133)) & 0x3f))
  t150 = (v5109 | v5042)
  t151 = (v5149 ^ v5127)
  t152 = (v5163 * v5116)
  t153 = (v5170 ^ v5029)
  t154 = (v5181 ^ v5174)
  t155 = (v5183 | v5156)
  t156 = concat(0x0, ((v5232 == 1) ? 0x1 : 0x0))
  t157 = (v4931 ^ v5236)
  t158 = (v5238 * v5236)
  t159 = (v5249 >> 0x3c)
  t160 = (v5258 >> 0x20)
  t161 = (v5260 >> (zext<64>(extract<7:0>(v5251)) & 0x3f))
  t162 = zext<?>(v5274)
  t163 = (v5267 ^ v5245)
  t164 = (v5282 * v5236)
  t165 = (v5289 ^ v5029)
  t166 = (v5300 - v4879)
  t167 = (v5302 - v4907)
  t168 = (v5310 - v5216)
  t169 = (v5326 + v5318)
  t170 = (v5336 + v4457)
  t171 = (v5346 + v4907)
  t172 = (v5354 + v5216)
  t173 = (v5328 * v5275)
  t174 = (v5362 + v5385)
  t175 = (v5387 + v5381)
  t176 = (v5427 - v5425)
  t177 = (v5453 * v5446)
  t178 = (v5455 + v5425)
  t179 = (v5710 - v5703)
  t180 = (v5712 * v5459)
  t181 = (v5720 + v5703)
  t182 = (v5776 * v5459)
  t183 = (v5813 + v5794)
  t184 = (v5873 - v5866)
  t185 = (v5875 * v5459)
  t186 = (v5883 + v5866)
  t187 = (v5954 ^ v5952)
  t188 = (v5956 * v5952)
  t189 = (v5967 >> 0x3c)
  t190 = (v5976 >> 0x20)
  t191 = (v5978 >> (zext<64>(extract<7:0>(v5969)) & 0x3f))
  t192 = (v4506 ^ v6000)
  t193 = (v6002 * v6000)
  t194 = (v6013 >> 0x3c)
  t195 = (v6022 >> 0x20)
  t196 = (v6024 >> (zext<64>(extract<7:0>(v6015)) & 0x3f))
  t197 = (v5985 ^ v5963)
  t198 = (v6038 * v5952)
  t199 = (v6031 ^ v6009)
  t200 = (v6049 * v6000)
  t201 = (v6056 ^ v6045)
  t202 = (v6067 ^ v6060)
  t203 = (v6069 + v5752)
  t204 = (v6084 * v6076)
  t205 = (v6121 + v6086)
  t206 = (v6123 + v6113)
  t207 = (v6195 + v4861)
  t208 = (v6185 + v5293)
  t209 = (v6203 * v6219)
  t210 = (v6211 - v6221)
  t211 = (v6233 + v6225)
  t212 = (v6312 * v6219)
  t213 = (v6302 - v6320)
  t214 = (v6332 + v6324)
  t215 = (v6324 - v6344)
  t216 = (v6356 + v6348)
  t217 = (v6235 * v6366)
  t218 = (v6358 * v6366)
  t219 = (v6366 | v6342)
  t220 = (v6131 * v6219)
  t221 = (v6398 + v6394)
  t222 = (v6103 - v6394)
  t223 = (v6408 * v6387)
  t224 = (v6416 + v6400)
  t225 = (v6257 + v6441)
  t226 = (v6441 * v6451)
  t227 = (v6453 + v6263)
  t228 = (v6459 * v6466)
  t229 = (v6443 + v6474)
  t230 = (v6263 - v6474)
  t231 = (v6486 * v6387)
  t232 = (v6494 + v6478)
  t233 = (v6543 - v6525)
  t234 = (v6545 * v5459)
  t235 = (v6553 + v6525)
  t236 = (v6576 + v6221)
  t237 = (v6592 + v6584)
  t238 = (v6594 + v6368)
  t239 = (v6625 + v4457)
  t240 = (v6662 + v6320)
  t241 = (v6670 + v6344)
  t242 = (v6678 + v6383)
  t243 = (v6696 + v6694)
  t244 = (v6698 + v5395)
  t245 = (v6882 * v6880)
  t246 = (v6888 >> 0x20)
  t247 = (v6897 >> 0x3c)
  t248 = (v6890 >> (zext<64>(extract<7:0>(v6899)) & 0x3f))
  t249 = (v6906 ^ v6884)
  t250 = (v6915 * v6880)
  t251 = (v6922 ^ v6878)
  t252 = (v6876 << 0x24)
  t253 = (v6933 | v6772)
  t254 = (v6960 * v6926)
  t255 = (v6966 ^ v6878)
  t256 = (v6968 ^ v6962)
  t257 = (v6926 * v6913)
  t258 = (v6986 - v6982)
  t259 = extract<63:56>(v2048)
  t260 = extract<55:48>(v2048)
  t261 = extract<47:40>(v2048)
  t262 = extract<39:32>(v2048)
  t263 = extract<31:24>(v2048)
  t264 = extract<23:16>(v2048)
  t265 = extract<15:8>(v2048)
  t266 = extract<63:56>(v2050)
  t267 = extract<55:48>(v2050)
  t268 = extract<47:40>(v2050)
  t269 = extract<39:32>(v2050)
  t270 = extract<31:24>(v2050)
  t271 = extract<23:16>(v2050)
  t272 = extract<15:8>(v2050)
  t273 = extract<63:56>(v2054)
  t274 = extract<55:48>(v2054)
  t275 = extract<47:40>(v2054)
  t276 = extract<39:32>(v2054)
  t277 = extract<31:24>(v2054)
  t278 = extract<23:16>(v2054)
  t279 = extract<15:8>(v2054)
  t280 = extract<63:56>(v2058)
  t281 = extract<55:48>(v2058)
  t282 = extract<47:40>(v2058)
  t283 = extract<39:32>(v2058)
  t284 = extract<31:24>(v2058)
  t285 = extract<23:16>(v2058)
  t286 = extract<15:8>(v2058)
  t287 = extract<63:56>(v2056)
  t288 = extract<55:48>(v2056)
  t289 = extract<47:40>(v2056)
  t290 = extract<39:32>(v2056)
  t291 = extract<31:24>(v2056)
  t292 = extract<23:16>(v2056)
  t293 = extract<15:8>(v2056)
  t294 = extract<63:56>(v2051)
  t295 = extract<55:48>(v2051)
  t296 = extract<47:40>(v2051)
  t297 = extract<39:32>(v2051)
  t298 = extract<31:24>(v2051)
  t299 = extract<23:16>(v2051)
  t300 = extract<15:8>(v2051)
  t301 = extract<63:56>(v2053)
  t302 = extract<55:48>(v2053)
  t303 = extract<47:40>(v2053)
  t304 = extract<39:32>(v2053)
  t305 = extract<31:24>(v2053)
  t306 = extract<23:16>(v2053)
  t307 = extract<15:8>(v2053)
  t308 = extract<63:56>(v2055)
  t309 = extract<55:48>(v2055)
  t310 = extract<47:40>(v2055)
  t311 = extract<39:32>(v2055)
  t312 = extract<31:24>(v2055)
  t313 = extract<23:16>(v2055)
  t314 = extract<15:8>(v2055)
  t315 = extract<63:56>(v2057)
  t316 = extract<55:48>(v2057)
  t317 = extract<47:40>(v2057)
  t318 = extract<39:32>(v2057)
  t319 = extract<31:24>(v2057)
  t320 = extract<23:16>(v2057)
  t321 = extract<15:8>(v2057)
  t322 = extract<63:56>(v2403)
  t323 = extract<55:48>(v2403)
  t324 = extract<47:40>(v2403)
  t325 = extract<39:32>(v2403)
  t326 = extract<31:24>(v2403)
  t327 = extract<23:16>(v2403)
  t328 = extract<15:8>(v2403)
  t329 = extract<63:56>(v2059)
  t330 = extract<55:48>(v2059)
  t331 = extract<47:40>(v2059)
  t332 = extract<39:32>(v2059)
  t333 = extract<31:24>(v2059)
  t334 = extract<23:16>(v2059)
  t335 = extract<15:8>(v2059)
  t336 = extract<63:56>(v2049)
  t337 = extract<55:48>(v2049)
  t338 = extract<47:40>(v2049)
  t339 = extract<39:32>(v2049)
  t340 = extract<31:24>(v2049)
  t341 = extract<23:16>(v2049)
  t342 = extract<15:8>(v2049)
  t343 = extract<63:56>(v2978)
  t344 = extract<55:48>(v2978)
  t345 = extract<47:40>(v2978)
  t346 = extract<39:32>(v2978)
  t347 = extract<31:24>(v2978)
  t348 = extract<23:16>(v2978)
  t349 = extract<15:8>(v2978)
  t350 = extract<63:56>(v2991)
  t351 = extract<55:48>(v2991)
  t352 = extract<47:40>(v2991)
  t353 = extract<39:32>(v2991)
  t354 = extract<31:24>(v2991)
  t355 = extract<23:16>(v2991)
  t356 = extract<15:8>(v2991)
  t357 = extract<63:56>(v3009)
  t358 = extract<55:48>(v3009)
  t359 = extract<47:40>(v3009)
  t360 = extract<39:32>(v3009)
  t361 = extract<31:24>(v3009)
  t362 = extract<23:16>(v3009)
  t363 = extract<15:8>(v3009)
  t364 = extract<63:56>(v3035)
  t365 = extract<55:48>(v3035)
  t366 = extract<47:40>(v3035)
  t367 = extract<39:32>(v3035)
  t368 = extract<31:24>(v3035)
  t369 = extract<23:16>(v3035)
  t370 = extract<15:8>(v3035)
  t371 = extract<63:56>(v3061)
  t372 = extract<55:48>(v3061)
  t373 = extract<47:40>(v3061)
  t374 = extract<39:32>(v3061)
  t375 = extract<31:24>(v3061)
  t376 = extract<23:16>(v3061)
  t377 = extract<15:8>(v3061)
  t378 = extract<63:56>(v3087)
  t379 = extract<55:48>(v3087)
  t380 = extract<47:40>(v3087)
  t381 = extract<39:32>(v3087)
  t382 = extract<31:24>(v3087)
  t383 = extract<23:16>(v3087)
  t384 = extract<15:8>(v3087)
  t385 = extract<63:56>(v3100)
  t386 = extract<55:48>(v3100)
  t387 = extract<47:40>(v3100)
  t388 = extract<39:32>(v3100)
  t389 = extract<31:24>(v3100)
  t390 = extract<23:16>(v3100)
  t391 = extract<15:8>(v3100)
  t392 = (extract<31:0>(v3152) + zext<?>(v3161))
  t393 = (extract<31:0>(v3152) + zext<?>(v3303))
  t394 = (v4009 - v4016)
  t395 = (extract<31:0>(v4033) & extract<31:0>(v3956))
  t396 = extract<63:56>(v4272)
  t397 = extract<55:48>(v4272)
  t398 = extract<47:40>(v4272)
  t399 = extract<39:32>(v4272)
  t400 = extract<31:24>(v4272)
  t401 = extract<23:16>(v4272)
  t402 = extract<15:8>(v4272)
  t403 = extract<63:56>(v4457)
  t404 = extract<55:48>(v4457)
  t405 = extract<47:40>(v4457)
  t406 = extract<39:32>(v4457)
  t407 = extract<31:24>(v4457)
  t408 = extract<23:16>(v4457)
  t409 = extract<15:8>(v4457)
  t410 = (v4766 - v4773)
  t411 = (((v4704 == 1) ? 0x1 : 0x0) & 0x1)
  t412 = zext<?>(v4787)
  t413 = (extract<31:0>(v4785) & v4788)
  t414 = extract<63:56>(v4792)
  t415 = extract<55:48>(v4792)
  t416 = extract<47:40>(v4792)
  t417 = extract<39:32>(v4792)
  t418 = extract<31:24>(v4791)
  t419 = extract<23:16>(v4791)
  t420 = extract<15:8>(v4791)
  t421 = extract<63:56>(v4861)
  t422 = extract<55:48>(v4861)
  t423 = extract<47:40>(v4861)
  t424 = extract<39:32>(v4861)
  t425 = extract<31:24>(v4861)
  t426 = extract<23:16>(v4861)
  t427 = extract<15:8>(v4861)
  t428 = (extract<31:0>(v5234) & 0x1)
  t429 = extract<63:56>(v5275)
  t430 = extract<55:48>(v5275)
  t431 = extract<47:40>(v5275)
  t432 = extract<39:32>(v5275)
  t433 = extract<31:24>(v5274)
  t434 = extract<23:16>(v5274)
  t435 = extract<15:8>(v5274)
  t436 = extract<63:56>(v5395)
  t437 = extract<55:48>(v5395)
  t438 = extract<47:40>(v5395)
  t439 = extract<39:32>(v5395)
  t440 = extract<31:24>(v5395)
  t441 = extract<23:16>(v5395)
  t442 = extract<15:8>(v5395)
  t443 = extract<63:56>(v5461)
  t444 = extract<55:48>(v5461)
  t445 = extract<47:40>(v5461)
  t446 = extract<39:32>(v5461)
  t447 = extract<31:24>(v5461)
  t448 = extract<23:16>(v5461)
  t449 = extract<15:8>(v5461)
  t450 = extract<63:56>(v5724)
  t451 = extract<55:48>(v5724)
  t452 = extract<47:40>(v5724)
  t453 = extract<39:32>(v5724)
  t454 = extract<31:24>(v5724)
  t455 = extract<23:16>(v5724)
  t456 = extract<15:8>(v5724)
  t457 = extract<63:56>(v5459)
  t458 = extract<55:48>(v5459)
  t459 = extract<47:40>(v5459)
  t460 = extract<39:32>(v5459)
  t461 = extract<63:56>(v5817)
  t462 = extract<55:48>(v5817)
  t463 = extract<47:40>(v5817)
  t464 = extract<39:32>(v5817)
  t465 = extract<31:24>(v5817)
  t466 = extract<23:16>(v5817)
  t467 = extract<15:8>(v5817)
  t468 = extract<63:56>(v5887)
  t469 = extract<55:48>(v5887)
  t470 = extract<47:40>(v5887)
  t471 = extract<39:32>(v5887)
  t472 = extract<31:24>(v5887)
  t473 = extract<23:16>(v5887)
  t474 = extract<15:8>(v5887)
  t475 = extract<63:56>(v6368)
  t476 = extract<55:48>(v6368)
  t477 = extract<47:40>(v6368)
  t478 = extract<39:32>(v6368)
  t479 = extract<31:24>(v6368)
  t480 = extract<23:16>(v6368)
  t481 = extract<15:8>(v6368)
  t482 = extract<63:56>(v6420)
  t483 = extract<55:48>(v6420)
  t484 = extract<47:40>(v6420)
  t485 = extract<39:32>(v6420)
  t486 = extract<31:24>(v6420)
  t487 = extract<23:16>(v6420)
  t488 = extract<15:8>(v6420)
  t489 = extract<63:56>(v6498)
  t490 = extract<55:48>(v6498)
  t491 = extract<47:40>(v6498)
  t492 = extract<39:32>(v6498)
  t493 = extract<31:24>(v6498)
  t494 = extract<23:16>(v6498)
  t495 = extract<15:8>(v6498)
  t496 = extract<63:56>(v6557)
  t497 = extract<55:48>(v6557)
  t498 = extract<47:40>(v6557)
  t499 = extract<39:32>(v6557)
  t500 = extract<31:24>(v6557)
  t501 = extract<23:16>(v6557)
  t502 = extract<15:8>(v6557)
  t503 = extract<63:56>(v6602)
  t504 = extract<55:48>(v6602)
  t505 = extract<47:40>(v6602)
  t506 = extract<39:32>(v6602)
  t507 = extract<31:24>(v6602)
  t508 = extract<23:16>(v6602)
  t509 = extract<15:8>(v6602)
  t510 = extract<63:56>(v6633)
  t511 = extract<55:48>(v6633)
  t512 = extract<47:40>(v6633)
  t513 = extract<39:32>(v6633)
  t514 = extract<31:24>(v6633)
  t515 = extract<23:16>(v6633)
  t516 = extract<15:8>(v6633)
  t517 = extract<63:56>(v6754)
  t518 = extract<55:48>(v6754)
  t519 = extract<47:40>(v6754)
  t520 = extract<39:32>(v6754)
  t521 = extract<31:24>(v6754)
  t522 = extract<23:16>(v6754)
  t523 = extract<15:8>(v6754)
  t524 = extract<63:56>(v6762)
  t525 = extract<55:48>(v6762)
  t526 = extract<47:40>(v6762)
  t527 = extract<39:32>(v6762)
  t528 = extract<31:24>(v6762)
  t529 = extract<23:16>(v6762)
  t530 = extract<15:8>(v6762)
  t531 = extract<63:56>(v6794)
  t532 = extract<55:48>(v6794)
  t533 = extract<47:40>(v6794)
  t534 = extract<39:32>(v6794)
  t535 = extract<31:24>(v6794)
  t536 = extract<23:16>(v6794)
  t537 = extract<15:8>(v6794)
  t538 = extract<63:56>(v6792)
  t539 = extract<55:48>(v6792)
  t540 = extract<47:40>(v6792)
  t541 = extract<39:32>(v6792)
  t542 = extract<31:24>(v6792)
  t543 = extract<23:16>(v6792)
  t544 = extract<15:8>(v6792)
  t545 = extract<63:56>(v6748)
  t546 = extract<55:48>(v6748)
  t547 = extract<47:40>(v6748)
  t548 = extract<39:32>(v6748)
  t549 = extract<31:24>(v6748)
  t550 = extract<23:16>(v6748)
  t551 = extract<15:8>(v6748)
  t552 = extract<7:0>(v6988)
  t553 = (0x2 * extract<7:0>(v6988))
  t554 = (0x3 * extract<7:0>(v6988))
  t555 = (0x4 * extract<7:0>(v6988))
  t556 = (0x5 * extract<7:0>(v6988))
  t557 = (0x6 * extract<7:0>(v6988))
  t558 = (0x7 * extract<7:0>(v6988))
  t559 = (0x8 * extract<7:0>(v6988))
  t560 = (0x9 * extract<7:0>(v6988))
  t561 = (0xa * extract<7:0>(v6988))
  t562 = (0xb * extract<7:0>(v6988))
  t563 = (0xc * extract<7:0>(v6988))
  t564 = (0xd * extract<7:0>(v6988))
  t565 = (0xe * extract<7:0>(v6988))
  t566 = (0xf * extract<7:0>(v6988))
  t567 = (0x10 * extract<7:0>(v6988))
  t568 = (0x11 * extract<7:0>(v6988))
  t569 = (0x12 * extract<7:0>(v6988))
  t570 = (0x13 * extract<7:0>(v6988))
  t571 = (0x14 * extract<7:0>(v6988))
  t572 = (0x15 * extract<7:0>(v6988))
  t573 = (0x16 * extract<7:0>(v6988))
  t574 = (0x17 * extract<7:0>(v6988))
  t575 = (0x18 * extract<7:0>(v6988))
  t576 = (0x19 * extract<7:0>(v6988))
  t577 = (0x1a * extract<7:0>(v6988))
  t578 = (0x1b * extract<7:0>(v6988))
  t579 = (0x1c * extract<7:0>(v6988))
  t580 = (0x1d * extract<7:0>(v6988))
  t581 = (0x1e * extract<7:0>(v6988))
  t582 = (0x1f * extract<7:0>(v6988))
  t583 = (0x20 * extract<7:0>(v6988))
  t584 = (0x21 * extract<7:0>(v6988))
  t585 = (0x22 * extract<7:0>(v6988))
  t586 = (0x23 * extract<7:0>(v6988))
  t587 = (0x24 * extract<7:0>(v6988))
  t588 = (0x25 * extract<7:0>(v6988))
  t589 = (0x26 * extract<7:0>(v6988))
  t590 = (0x27 * extract<7:0>(v6988))
  t591 = (0x28 * extract<7:0>(v6988))
  t592 = (0x29 * extract<7:0>(v6988))
  t593 = (0x2a * extract<7:0>(v6988))
  t594 = (0x2b * extract<7:0>(v6988))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427ade0a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b4d707: mov rbp, rsp
    rbp = v2770;

    // 0x140b4d711: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140b4d719: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140b4d76b: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140b4d78f: mov rsi, rdx
    rsi = v2911;

    // 0x140b4d7a2: imul r9, rcx
    r9 = v2931;

    // 0x140b4d7c6: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x140b4d7cf: xor rax, qword ptr [r12 + 0x150]
    rax = t1;

    // 0x140b4d7de: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140b4d7f0: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140b4d7ff: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x140b4d80e: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140b4d81a: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140b4d829: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x140b4d835: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x140b4d85c: mov rbx, rdi
    rbx = v3115;

    // 0x140b4d86c: imul r9, r11
    r9 = t2;

    // 0x140b4d870: lea r14, [rdi + r9]
    r14 = v3130;

    // 0x140b4d874: and r14, r10
    r14 = t3;

    // 0x140b4d87b: mov r11, r9
    r11 = v3130;

    // 0x140b4d87e: shr r11, 0x26
    r11 = t4;

    // 0x140b4d885: adc edi, r11d
    rdi = t5;

    // 0x140b4d888: shl rdi, 0x26
    rdi = t6;

    // 0x140b4d88c: or rdi, r14
    rdi = t7;

    // 0x140b4d893: mov rbx, rsi
    rbx = v3190;

    // 0x140b4d896: sub rbx, rdi
    rbx = t8;

    // 0x140b4d899: imul rbx, rcx
    rbx = v3194;

    // 0x140b4d8bd: imul r14, rcx
    r14 = v3227;

    // 0x140b4d8dc: mov rbx, rdx
    rbx = v3268;

    // 0x140b4d8e2: add r9, rdx
    r9 = v3130;

    // 0x140b4d8e5: and r9, r10
    r9 = t9;

    // 0x140b4d8ef: adc edx, r11d
    rdx = t10;

    // 0x140b4d8f2: shl rdx, 0x26
    rdx = t11;

    // 0x140b4d8f6: or rdx, r9
    rdx = t12;

    // 0x140b4d8f9: mov r9, rsi
    r9 = v3190;

    // 0x140b4d8fc: sub r9, rdx
    r9 = t13;

    // 0x140b4d8ff: imul r9, rcx
    r9 = v3334;

    // 0x140b4d903: mov rsi, r15
    rsi = v2805;

    // 0x140b4d9b3: mov rax, rsi
    rax = v3346;

    // 0x140b4d9dd: mov r8, rax
    r8 = v3595;

    // 0x140b4d9f4: imul rcx, qword ptr [rbp - 0x10]
    rcx = v3624;

    // 0x140b4da07: mov rsi, qword ptr [rbp - 8]
    rsi = v2978;

    // 0x140b4da0b: mov r9, rsi
    r9 = v3689;

    // 0x140b4da0e: xor r9, rax
    r9 = t14;

    // 0x140b4da11: imul r9, rax
    r9 = t15;

    // 0x140b4da15: mov rcx, r9
    rcx = v3700;

    // 0x140b4da18: shr rcx, 0x3c
    rcx = t16;

    // 0x140b4da1c: mov rdx, r9
    rdx = v3700;

    // 0x140b4da1f: shr rdx, 0x20
    rdx = t17;

    // 0x140b4da23: shr rdx, cl
    rdx = t18;

    // 0x140b4da30: mov r11, rsi
    r11 = v3689;

    // 0x140b4da33: xor r11, r10
    r11 = t19;

    // 0x140b4da36: imul r11, r10
    r11 = t20;

    // 0x140b4da3a: mov rcx, r11
    rcx = v3740;

    // 0x140b4da3d: shr rcx, 0x3c
    rcx = t21;

    // 0x140b4da41: mov rbx, r11
    rbx = v3740;

    // 0x140b4da44: shr rbx, 0x20
    rbx = t22;

    // 0x140b4da48: shr rbx, cl
    rbx = t23;

    // 0x140b4da4b: xor rdx, r9
    rdx = t24;

    // 0x140b4da4e: imul rdx, rax
    rdx = t25;

    // 0x140b4da52: xor rbx, r11
    rbx = t26;

    // 0x140b4da55: imul rbx, r10
    rbx = t27;

    // 0x140b4da59: xor rbx, rdx
    rbx = t28;

    // 0x140b4da66: add rax, rbx
    rax = t29;

    // 0x140b4da73: mov r10, rsi
    r10 = v3689;

    // 0x140b4da76: xor r10, r9
    r10 = t30;

    // 0x140b4da79: imul r10, r9
    r10 = t31;

    // 0x140b4da7d: mov rcx, r10
    rcx = v3819;

    // 0x140b4da80: shr rcx, 0x3c
    rcx = t32;

    // 0x140b4da84: mov r11, r10
    r11 = v3819;

    // 0x140b4da87: shr r11, 0x20
    r11 = t33;

    // 0x140b4da8b: shr r11, cl
    r11 = t34;

    // 0x140b4da8e: xor r11, r10
    r11 = t35;

    // 0x140b4da91: imul r11, r9
    r11 = t36;

    // 0x140b4da95: xor r11, rdx
    r11 = t37;

    // 0x140b4daa2: xor r9, r11
    r9 = t38;

    // 0x140b4daaf: mov r11, rsi
    r11 = v3689;

    // 0x140b4dab2: xor r11, r10
    r11 = t39;

    // 0x140b4dab5: imul r11, r10
    r11 = t40;

    // 0x140b4dab9: mov rcx, r11
    rcx = v3886;

    // 0x140b4dabc: shr rcx, 0x3c
    rcx = t41;

    // 0x140b4dac0: mov rbx, r11
    rbx = v3886;

    // 0x140b4dac3: shr rbx, 0x20
    rbx = t42;

    // 0x140b4dac7: shr rbx, cl
    rbx = t43;

    // 0x140b4daca: xor rbx, r11
    rbx = t44;

    // 0x140b4dacd: imul rbx, r10
    rbx = t45;

    // 0x140b4dad1: xor rbx, rdx
    rbx = t46;

    // 0x140b4dade: xor rcx, rbx
    rcx = t47;

    // 0x140b4dae3: or rcx, r9
    rcx = t48;

    // 0x140b4dae6: sete bl
    rbx = t49;

    // 0x140b4daf3: mov r10, rsi
    r10 = v3689;

    // 0x140b4daf6: xor r10, r9
    r10 = t50;

    // 0x140b4daf9: imul r10, r9
    r10 = t51;

    // 0x140b4dafd: mov rcx, r10
    rcx = v3969;

    // 0x140b4db00: shr rcx, 0x3c
    rcx = t52;

    // 0x140b4db04: mov r11, r10
    r11 = v3969;

    // 0x140b4db07: shr r11, 0x20
    r11 = t53;

    // 0x140b4db0b: shr r11, cl
    r11 = t54;

    // 0x140b4db0e: xor r11, r10
    r11 = t55;

    // 0x140b4db11: imul r11, r9
    r11 = t56;

    // 0x140b4db15: xor r11, rdx
    r11 = t57;

    // 0x140b4db27: sete dl
    rdx = t58;

    // 0x140b4db2a: and edx, ebx
    rdx = t59;

    // 0x140b4db36: mov r11, rdi
    r11 = v3206;

    // 0x140b4db39: xor r11, r9
    r11 = v4043;

    // 0x140b4db40: mov rcx, r11
    rcx = v4054;

    // 0x140b4db47: mov r10, r11
    r10 = v4054;

    // 0x140b4db51: imul rdx, rax
    rdx = t60;

    // 0x140b4db66: mov r11, rdi
    r11 = v3206;

    // 0x140b4db69: xor r11, r9
    r11 = v4098;

    // 0x140b4db70: mov rcx, r11
    rcx = v4109;

    // 0x140b4db77: mov rax, r11
    rax = v4109;

    // 0x140b4db7e: shr rax, cl
    rax = v4124;

    // 0x140b4dba2: mov r11, rdi
    r11 = v3206;

    // 0x140b4dba5: xor r11, r10
    r11 = v4165;

    // 0x140b4dbac: mov rcx, r11
    rcx = v4176;

    // 0x140b4dbb3: mov rbx, r11
    rbx = v4176;

    // 0x140b4dbec: sub r10, rdx
    r10 = t61;

    // 0x140b4dbf4: add r10, rsi
    r10 = t62;

    // 0x140b4dbf7: imul r10, r8
    r10 = v4264;

    // 0x140b4dbfb: mov r15, r10
    r15 = v4272;

    // 0x140b4dc12: mov r10, rdi
    r10 = v3206;

    // 0x140b4dc15: xor r10, r9
    r10 = v4298;

    // 0x140b4dc1c: mov rcx, r10
    rcx = v4309;

    // 0x140b4dc23: mov r11, r10
    r11 = v4309;

    // 0x140b4dc68: xor rdi, r9
    rdi = v4399;

    // 0x140b4dc6f: mov rcx, rdi
    rcx = v4408;

    // 0x140b4dc76: mov r10, rdi
    r10 = v4408;

    // 0x140b4dc8a: mov rax, qword ptr [rbp - 0x18]
    rax = v2792;

    // 0x140b4dc8e: add rax, rdx
    rax = t63;

    // 0x140b4dc95: add rdx, r15
    rdx = t64;

    // 0x140b4dc98: sub r10, rdx
    r10 = t65;

    // 0x140b4dca5: add rdi, r10
    rdi = t66;

    // 0x140b4dcb6: imul r13, qword ptr [rbp - 0x70]
    r13 = t67;

    // 0x140b4dcc5: mov r10, r13
    r10 = v4506;

    // 0x140b4dcc8: xor r10, r9
    r10 = t68;

    // 0x140b4dccb: imul r10, r9
    r10 = t69;

    // 0x140b4dccf: mov rcx, r10
    rcx = v4521;

    // 0x140b4dcd2: shr rcx, 0x3c
    rcx = t70;

    // 0x140b4dcd6: mov rax, r10
    rax = v4521;

    // 0x140b4dcd9: shr rax, 0x20
    rax = t71;

    // 0x140b4dcdd: shr rax, cl
    rax = t72;

    // 0x140b4dce0: xor rax, r10
    rax = t73;

    // 0x140b4dced: mov rbx, r13
    rbx = v4506;

    // 0x140b4dcf0: xor rbx, r11
    rbx = t74;

    // 0x140b4dcf3: imul rbx, r11
    rbx = t75;

    // 0x140b4dcf7: mov rcx, rbx
    rcx = v4568;

    // 0x140b4dcfa: shr rcx, 0x3c
    rcx = t76;

    // 0x140b4dcfe: mov r10, rbx
    r10 = v4568;

    // 0x140b4dd01: shr r10, 0x20
    r10 = t77;

    // 0x140b4dd05: shr r10, cl
    r10 = t78;

    // 0x140b4dd08: imul rax, r9
    rax = t79;

    // 0x140b4dd0c: xor r10, rbx
    r10 = t80;

    // 0x140b4dd0f: imul r10, r11
    r10 = t81;

    // 0x140b4dd13: xor r10, rax
    r10 = t82;

    // 0x140b4dd20: mov r11, r13
    r11 = v4506;

    // 0x140b4dd23: xor r11, r9
    r11 = t83;

    // 0x140b4dd26: imul r11, r9
    r11 = t84;

    // 0x140b4dd2a: mov rcx, r11
    rcx = v4630;

    // 0x140b4dd2d: shr rcx, 0x3c
    rcx = t85;

    // 0x140b4dd31: mov rbx, r11
    rbx = v4630;

    // 0x140b4dd34: shr rbx, 0x20
    rbx = t86;

    // 0x140b4dd38: shr rbx, cl
    rbx = t87;

    // 0x140b4dd45: xor rcx, r10
    rcx = t88;

    // 0x140b4dd48: xor rbx, r11
    rbx = t89;

    // 0x140b4dd4b: imul rbx, r9
    rbx = t90;

    // 0x140b4dd4f: xor rbx, rax
    rbx = t91;

    // 0x140b4dd5c: xor r9, rbx
    r9 = t92;

    // 0x140b4dd63: or r9, rcx
    r9 = t93;

    // 0x140b4dd66: sete bl
    rbx = t94;

    // 0x140b4dd69: and bl, sil
    rbx = t95;

    // 0x140b4dd76: mov r9, r13
    r9 = v4506;

    // 0x140b4dd79: xor r9, r8
    r9 = t96;

    // 0x140b4dd7c: imul r9, r8
    r9 = t97;

    // 0x140b4dd80: mov rcx, r9
    rcx = v4726;

    // 0x140b4dd83: shr rcx, 0x3c
    rcx = t98;

    // 0x140b4dd87: mov r10, r9
    r10 = v4726;

    // 0x140b4dd8a: shr r10, 0x20
    r10 = t99;

    // 0x140b4dd8e: shr r10, cl
    r10 = t100;

    // 0x140b4dd91: xor r10, r9
    r10 = t101;

    // 0x140b4dd94: imul r10, r8
    r10 = t102;

    // 0x140b4dd98: xor r10, rax
    r10 = t103;

    // 0x140b4ddad: sete sil
    rsi = t104;

    // 0x140b4ddb1: movzx ecx, bl
    rcx = t105;

    // 0x140b4ddb4: and esi, ecx
    rsi = t106;

    // 0x140b4ddc4: mov r9, r13
    r9 = v4506;

    // 0x140b4ddc7: xor r9, r8
    r9 = t107;

    // 0x140b4ddca: imul r9, r8
    r9 = t108;

    // 0x140b4ddce: mov rcx, r9
    rcx = v4821;

    // 0x140b4ddd1: shr rcx, 0x3c
    rcx = t109;

    // 0x140b4ddd5: mov r10, r9
    r10 = v4821;

    // 0x140b4ddd8: shr r10, 0x20
    r10 = t110;

    // 0x140b4dddc: shr r10, cl
    r10 = t111;

    // 0x140b4dddf: xor r10, r9
    r10 = t112;

    // 0x140b4dde2: imul r10, r8
    r10 = t113;

    // 0x140b4dde6: xor r10, rax
    r10 = t114;

    // 0x140b4ddf0: add rdx, rdi
    rdx = v4476;

    // 0x140b4ddf3: mov rax, r10
    rax = v4861;

    // 0x140b4ddf6: sub rax, rdx
    rax = t115;

    // 0x140b4de03: add r14, rax
    r14 = t116;

    // 0x140b4de06: imul r14, rsi
    r14 = t117;

    // 0x140b4de14: sub rax, rdx
    rax = t118;

    // 0x140b4de17: sub rax, r14
    rax = t119;

    // 0x140b4de24: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3035;

    // 0x140b4de2b: mov r11, rsi
    r11 = v4931;

    // 0x140b4de2e: xor r11, r9
    r11 = t120;

    // 0x140b4de31: imul r11, r9
    r11 = t121;

    // 0x140b4de35: mov rcx, r11
    rcx = v4942;

    // 0x140b4de38: shr rcx, 0x3c
    rcx = t122;

    // 0x140b4de3c: mov r10, r11
    r10 = v4942;

    // 0x140b4de3f: shr r10, 0x20
    r10 = t123;

    // 0x140b4de43: shr r10, cl
    r10 = t124;

    // 0x140b4de50: mov r12, rsi
    r12 = v4931;

    // 0x140b4de53: xor r12, rbx
    r12 = t125;

    // 0x140b4de56: imul r12, rbx
    r12 = t126;

    // 0x140b4de5a: mov rcx, r12
    rcx = v4982;

    // 0x140b4de5d: shr rcx, 0x3c
    rcx = t127;

    // 0x140b4de61: mov r8, r12
    r8 = v4982;

    // 0x140b4de64: shr r8, 0x20
    r8 = t128;

    // 0x140b4de68: shr r8, cl
    r8 = t129;

    // 0x140b4de6b: xor r10, r11
    r10 = t130;

    // 0x140b4de6e: imul r10, r9
    r10 = t131;

    // 0x140b4de72: xor r8, r12
    r8 = t132;

    // 0x140b4de75: imul r8, rbx
    r8 = t133;

    // 0x140b4de79: xor r10, r8
    r10 = t134;

    // 0x140b4de86: xor r9, r10
    r9 = t135;

    // 0x140b4de93: mov r11, rsi
    r11 = v4931;

    // 0x140b4de96: xor r11, r10
    r11 = t136;

    // 0x140b4de99: imul r11, r10
    r11 = t137;

    // 0x140b4de9d: mov rcx, r11
    rcx = v5060;

    // 0x140b4dea0: shr rcx, 0x3c
    rcx = t138;

    // 0x140b4dea4: mov rbx, r11
    rbx = v5060;

    // 0x140b4dea7: shr rbx, 0x20
    rbx = t139;

    // 0x140b4deab: shr rbx, cl
    rbx = t140;

    // 0x140b4deae: xor rbx, r11
    rbx = t141;

    // 0x140b4deb1: imul rbx, r10
    rbx = t142;

    // 0x140b4deb5: xor rbx, r8
    rbx = t143;

    // 0x140b4dec2: xor r10, rbx
    r10 = t144;

    // 0x140b4decf: mov rbx, rsi
    rbx = v4931;

    // 0x140b4ded2: xor rbx, r11
    rbx = t145;

    // 0x140b4ded5: imul rbx, r11
    rbx = t146;

    // 0x140b4ded9: mov rcx, rbx
    rcx = v5127;

    // 0x140b4dedc: shr rcx, 0x3c
    rcx = t147;

    // 0x140b4dee0: mov r12, rbx
    r12 = v5127;

    // 0x140b4dee3: shr r12, 0x20
    r12 = t148;

    // 0x140b4dee7: shr r12, cl
    r12 = t149;

    // 0x140b4deea: or r10, r9
    r10 = t150;

    // 0x140b4deed: xor r12, rbx
    r12 = t151;

    // 0x140b4def0: imul r12, r11
    r12 = t152;

    // 0x140b4def4: xor r12, r8
    r12 = t153;

    // 0x140b4df01: xor rcx, r12
    rcx = t154;

    // 0x140b4df04: mov r12, qword ptr [rbp - 0x50]
    r12 = v3595;

    // 0x140b4df0b: mov r9, qword ptr [rbp - 0x10]
    r9 = v2847;

    // 0x140b4df1a: imul rax, r11
    rax = v4921;

    // 0x140b4df21: or rcx, r10
    rcx = t155;

    // 0x140b4df24: sete r11b
    r11 = t156;

    // 0x140b4df32: xor rsi, r10
    rsi = t157;

    // 0x140b4df35: imul rsi, r10
    rsi = t158;

    // 0x140b4df39: mov rcx, rsi
    rcx = v5245;

    // 0x140b4df3c: shr rcx, 0x3c
    rcx = t159;

    // 0x140b4df40: mov r15, rsi
    r15 = v5245;

    // 0x140b4df43: shr r15, 0x20
    r15 = t160;

    // 0x140b4df47: shr r15, cl
    r15 = t161;

    // 0x140b4df4a: and r11d, r9d
    r11 = t162;

    // 0x140b4df4d: xor r15, rsi
    r15 = t163;

    // 0x140b4df50: imul r15, r10
    r15 = t164;

    // 0x140b4df54: xor r15, r8
    r15 = t165;

    // 0x140b4df57: mov rcx, r15
    rcx = v5293;

    // 0x140b4df5a: sub rcx, rdx
    rcx = t166;

    // 0x140b4df5d: sub rcx, r14
    rcx = t167;

    // 0x140b4df60: sub rcx, rax
    rcx = t168;

    // 0x140b4df6d: add rdx, rcx
    rdx = t169;

    // 0x140b4df70: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4272;

    // 0x140b4df74: add rsi, qword ptr [rbp - 0x68]
    rsi = t170;

    // 0x140b4df78: add rsi, rdi
    rsi = v5338;

    // 0x140b4df7b: add rsi, r14
    rsi = t171;

    // 0x140b4df7e: add rsi, rax
    rsi = t172;

    // 0x140b4df85: imul rdx, r11
    rdx = t173;

    // 0x140b4df93: add rsi, rax
    rsi = t174;

    // 0x140b4df96: add rsi, rdx
    rsi = t175;

    // 0x140b4dfa5: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2991;

    // 0x140b4dfac: mov rdx, qword ptr [rbp - 8]
    rdx = v2978;

    // 0x140b4dfb0: sub rdx, rcx
    rdx = t176;

    // 0x140b4dfb9: or rdi, r11
    rdi = v5275;

    // 0x140b4dfbc: mov rax, rdx
    rax = v5429;

    // 0x140b4dfbf: imul rax, rdi
    rax = t177;

    // 0x140b4dfc3: mov r10, rdi
    r10 = v5446;

    // 0x140b4dfc6: add rax, rcx
    rax = t178;

    // 0x140b4dfc9: mov r11, qword ptr [rbp - 0x60]
    r11 = v2673;

    // 0x140b4dfd4: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3074;

    // 0x140b4dfdb: mov rcx, rbx
    rcx = v5493;

    // 0x140b4dfec: mov rax, rcx
    rax = v5497;

    // 0x140b4dff2: mov rsi, rax
    rsi = v5508;

    // 0x140b4e016: add rax, rsi
    rax = v5513;

    // 0x140b4e028: add rsi, rsi
    rsi = v5567;

    // 0x140b4e035: lea rcx, [rax + rdi]
    rcx = v5582;

    // 0x140b4e039: mov r8, rcx
    r8 = v5584;

    // 0x140b4e03c: sub rcx, rsi
    rcx = v5584;

    // 0x140b4e045: mov rsi, rax
    rsi = v5549;

    // 0x140b4e07f: mov rax, qword ptr [rbp - 0x30]
    rax = v3009;

    // 0x140b4e083: sub rax, rsi
    rax = t179;

    // 0x140b4e086: imul rax, r10
    rax = t180;

    // 0x140b4e08a: add rax, rsi
    rax = t181;

    // 0x140b4e09e: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2886;

    // 0x140b4e0a5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3022;

    // 0x140b4e0af: mov rdi, rcx
    rdi = v5764;

    // 0x140b4e0d3: imul rcx, r10
    rcx = t182;

    // 0x140b4e0d7: add rcx, rdi
    rcx = t183;

    // 0x140b4e0ff: mov rax, qword ptr [rbp - 0x40]
    rax = v3061;

    // 0x140b4e103: sub rax, rcx
    rax = t184;

    // 0x140b4e106: imul rax, r10
    rax = t185;

    // 0x140b4e10a: add rax, rcx
    rax = t186;

    // 0x140b4e114: mov rax, qword ptr [rbp - 0xb8]
    rax = v3384;

    // 0x140b4e12c: sub rdi, rbx
    rdi = v5914;

    // 0x140b4e12f: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4234;

    // 0x140b4e136: imul rdi, rdx
    rdi = v5918;

    // 0x140b4e14b: mov r11, qword ptr [rbp - 0x58]
    r11 = v4381;

    // 0x140b4e15d: mov r8, r13
    r8 = v4506;

    // 0x140b4e160: xor r8, rax
    r8 = t187;

    // 0x140b4e163: imul r8, rax
    r8 = t188;

    // 0x140b4e167: mov rcx, r8
    rcx = v5963;

    // 0x140b4e16a: shr rcx, 0x3c
    rcx = t189;

    // 0x140b4e16e: mov rsi, r8
    rsi = v5963;

    // 0x140b4e171: shr rsi, 0x20
    rsi = t190;

    // 0x140b4e175: shr rsi, cl
    rsi = t191;

    // 0x140b4e178: add r9, rdi
    r9 = v5928;

    // 0x140b4e185: xor r13, rdi
    r13 = t192;

    // 0x140b4e188: imul r13, rdi
    r13 = t193;

    // 0x140b4e18c: mov rcx, r13
    rcx = v6009;

    // 0x140b4e18f: shr rcx, 0x3c
    rcx = t194;

    // 0x140b4e193: mov r10, r13
    r10 = v6009;

    // 0x140b4e196: shr r10, 0x20
    r10 = t195;

    // 0x140b4e19a: shr r10, cl
    r10 = t196;

    // 0x140b4e19d: xor rsi, r8
    rsi = t197;

    // 0x140b4e1a0: imul rsi, rax
    rsi = t198;

    // 0x140b4e1a4: xor r10, r13
    r10 = t199;

    // 0x140b4e1a7: imul r10, rdi
    r10 = t200;

    // 0x140b4e1ab: xor r10, rsi
    r10 = t201;

    // 0x140b4e1b8: xor rax, r10
    rax = t202;

    // 0x140b4e1bb: add rax, r14
    rax = t203;

    // 0x140b4e1c8: imul rcx, rax
    rcx = t204;

    // 0x140b4e1cc: lea rax, [r9 + rbx]
    rax = v5992;

    // 0x140b4e1d7: mov rax, r9
    rax = v6103;

    // 0x140b4e1da: sub rax, rbx
    rax = v6111;

    // 0x140b4e1e7: add rbx, rcx
    rbx = t205;

    // 0x140b4e1ea: add rbx, rax
    rbx = t206;

    // 0x140b4e1fe: mov rax, qword ptr [rbp - 0x18]
    rax = v2792;

    // 0x140b4e212: mov rcx, rdx
    rcx = v5926;

    // 0x140b4e215: imul r8, rdx
    r8 = v6171;

    // 0x140b4e229: add r13, qword ptr [rbp - 0x88]
    r13 = t207;

    // 0x140b4e230: add rax, r15
    rax = t208;

    // 0x140b4e233: mov r12, qword ptr [rbp - 0x20]
    r12 = v4792;

    // 0x140b4e237: imul r13, r12
    r13 = t209;

    // 0x140b4e23b: sub rax, r13
    rax = t210;

    // 0x140b4e248: add r14, rax
    r14 = t211;

    // 0x140b4e267: imul rdx, rcx
    rdx = v6255;

    // 0x140b4e275: imul rax, rcx
    rax = v6261;

    // 0x140b4e279: imul rsi, rcx
    rsi = v6247;

    // 0x140b4e28b: imul rcx, rsi
    rcx = v6282;

    // 0x140b4e2a0: sub rcx, r15
    rcx = v6284;

    // 0x140b4e2b0: imul r10, r12
    r10 = t212;

    // 0x140b4e2b4: sub rcx, r10
    rcx = t213;

    // 0x140b4e2c1: add rdi, rcx
    rdi = t214;

    // 0x140b4e2c4: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5203;

    // 0x140b4e2c8: imul rdi, rsi
    rdi = v6334;

    // 0x140b4e2cc: sub rcx, rdi
    rcx = t215;

    // 0x140b4e2d9: add r11, rcx
    r11 = t216;

    // 0x140b4e2dc: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5275;

    // 0x140b4e2e0: imul r14, rcx
    r14 = t217;

    // 0x140b4e2e8: imul r11, rcx
    r11 = t218;

    // 0x140b4e2ec: or rcx, rsi
    rcx = t219;

    // 0x140b4e2ef: imul rbx, r12
    rbx = t220;

    // 0x140b4e2f3: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6090;

    // 0x140b4e2f7: add rsi, rbx
    rsi = t221;

    // 0x140b4e2fa: sub r9, rbx
    r9 = t222;

    // 0x140b4e2fd: imul r9, rcx
    r9 = t223;

    // 0x140b4e301: add r9, rsi
    r9 = t224;

    // 0x140b4e304: mov r14, qword ptr [rbp - 0x60]
    r14 = v2673;

    // 0x140b4e30f: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3087;

    // 0x140b4e313: add rdx, rbx
    rdx = t225;

    // 0x140b4e320: imul rbx, r9
    rbx = t226;

    // 0x140b4e324: mov r9, qword ptr [rbp - 0x58]
    r9 = v4381;

    // 0x140b4e328: or r9, r12
    r9 = v6219;

    // 0x140b4e32b: add rbx, rax
    rbx = t227;

    // 0x140b4e32e: imul r9, rbx
    r9 = t228;

    // 0x140b4e332: add rdx, r9
    rdx = t229;

    // 0x140b4e335: sub rax, r9
    rax = t230;

    // 0x140b4e338: imul rax, rcx
    rax = t231;

    // 0x140b4e33c: add rax, rdx
    rax = t232;

    // 0x140b4e33f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3595;

    // 0x140b4e349: mov rsi, qword ptr [rbp - 8]
    rsi = v5794;

    // 0x140b4e357: mov rax, qword ptr [rbp - 0xc8]
    rax = v3100;

    // 0x140b4e35e: sub rax, rsi
    rax = t233;

    // 0x140b4e361: imul rax, qword ptr [rbp - 0x28]
    rax = t234;

    // 0x140b4e366: add rax, rsi
    rax = t235;

    // 0x140b4e374: add r8, r13
    r8 = t236;

    // 0x140b4e381: add rax, r8
    rax = t237;

    // 0x140b4e384: add rax, qword ptr [rbp - 0x30]
    rax = t238;

    // 0x140b4e399: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3048;

    // 0x140b4e3a3: add rax, qword ptr [rbp - 0x68]
    rax = t239;

    // 0x140b4e3ae: mov rax, qword ptr [rbp - 0x18]
    rax = v6267;

    // 0x140b4e3b5: add rax, r15
    rax = v6654;

    // 0x140b4e3b8: add rax, r10
    rax = t240;

    // 0x140b4e3bb: add rax, rdi
    rax = t241;

    // 0x140b4e3be: add rax, r11
    rax = t242;

    // 0x140b4e3c1: mov rcx, rax
    rcx = v6686;

    // 0x140b4e3ce: add rax, rcx
    rax = t243;

    // 0x140b4e3d1: add rax, qword ptr [rbp - 0x48]
    rax = t244;

    // 0x140b4e3d5: mov r12, r14
    r12 = v6428;

    // 0x140b4e3df: pop rbp
    rbp = v2057;

    // 0x14049b38a: mov rsp, r12
    rsp = v6714;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5461;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5724;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5817;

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
    r9 = v5887;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6420;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6498;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6557;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140023595: mov rsi, rdx
    rsi = v6798;

    // 0x140023598: mov rax, rcx
    rax = v6742;

    // 0x1400235a5: mov r10, rcx
    r10 = v6742;

    // 0x1400235a8: imul r10, rdx
    r10 = t245;

    // 0x1400235ac: mov rbx, r10
    rbx = v6884;

    // 0x1400235af: shr rbx, 0x20
    rbx = t246;

    // 0x1400235b3: mov rcx, r10
    rcx = v6884;

    // 0x1400235b6: shr rcx, 0x3c
    rcx = t247;

    // 0x1400235ba: shr rbx, cl
    rbx = t248;

    // 0x1400235c7: xor rbx, r10
    rbx = t249;

    // 0x1400235ca: imul rbx, rdx
    rbx = t250;

    // 0x1400235ce: xor rbx, rax
    rbx = t251;

    // 0x1400235d1: shl rsi, 0x24
    rsi = t252;

    // 0x1400235d5: or rsi, r9
    rsi = t253;

    // 0x1400235db: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x1400235ee: imul rdx, rbx
    rdx = t254;

    // 0x1400235fc: xor rdi, rax
    rdi = t255;

    // 0x1400235ff: xor rdi, rdx
    rdi = t256;

    // 0x140023602: imul rbx, rcx
    rbx = t257;

    // 0x14002360d: sub rax, rbx
    rax = t258;

    // 0x140023610: mov rcx, rdi
    rcx = v6975;

    // 0x140023613: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t259;
    *(uint8_t*)0x7fff001fee4e = t260;
    *(uint8_t*)0x7fff001fee4d = t261;
    *(uint8_t*)0x7fff001fee4c = t262;
    *(uint8_t*)0x7fff001fee4b = t263;
    *(uint8_t*)0x7fff001fee4a = t264;
    *(uint8_t*)0x7fff001fee49 = t265;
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
    *(uint8_t*)0x7fff001fee77 = t266;
    *(uint8_t*)0x7fff001fee76 = t267;
    *(uint8_t*)0x7fff001fee75 = t268;
    *(uint8_t*)0x7fff001fee74 = t269;
    *(uint8_t*)0x7fff001fee73 = t270;
    *(uint8_t*)0x7fff001fee72 = t271;
    *(uint8_t*)0x7fff001fee71 = t272;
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
    *(uint8_t*)0x7fff001fee97 = t273;
    *(uint8_t*)0x7fff001fee96 = t274;
    *(uint8_t*)0x7fff001fee95 = t275;
    *(uint8_t*)0x7fff001fee94 = t276;
    *(uint8_t*)0x7fff001fee93 = t277;
    *(uint8_t*)0x7fff001fee92 = t278;
    *(uint8_t*)0x7fff001fee91 = t279;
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
    *(uint8_t*)0x7fff001feecf = t280;
    *(uint8_t*)0x7fff001feece = t281;
    *(uint8_t*)0x7fff001feecd = t282;
    *(uint8_t*)0x7fff001feecc = t283;
    *(uint8_t*)0x7fff001feecb = t284;
    *(uint8_t*)0x7fff001feeca = t285;
    *(uint8_t*)0x7fff001feec9 = t286;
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
    *(uint8_t*)0x7fff001fee27 = t287;
    *(uint8_t*)0x7fff001fee26 = t288;
    *(uint8_t*)0x7fff001fee25 = t289;
    *(uint8_t*)0x7fff001fee24 = t290;
    *(uint8_t*)0x7fff001fee23 = t291;
    *(uint8_t*)0x7fff001fee22 = t292;
    *(uint8_t*)0x7fff001fee21 = t293;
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
    *(uint8_t*)0x7fff001fef2f = t294;
    *(uint8_t*)0x7fff001fef2e = t295;
    *(uint8_t*)0x7fff001fef2d = t296;
    *(uint8_t*)0x7fff001fef2c = t297;
    *(uint8_t*)0x7fff001fef2b = t298;
    *(uint8_t*)0x7fff001fef2a = t299;
    *(uint8_t*)0x7fff001fef29 = t300;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t301;
    *(uint8_t*)0x7fff001fef3e = t302;
    *(uint8_t*)0x7fff001fef3d = t303;
    *(uint8_t*)0x7fff001fef3c = t304;
    *(uint8_t*)0x7fff001fef3b = t305;
    *(uint8_t*)0x7fff001fef3a = t306;
    *(uint8_t*)0x7fff001fef39 = t307;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t308;
    *(uint8_t*)0x7fff001fef46 = t309;
    *(uint8_t*)0x7fff001fef45 = t310;
    *(uint8_t*)0x7fff001fef44 = t311;
    *(uint8_t*)0x7fff001fef43 = t312;
    *(uint8_t*)0x7fff001fef42 = t313;
    *(uint8_t*)0x7fff001fef41 = t314;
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
    *(uint8_t*)0x7fff001fef67 = t315;
    *(uint8_t*)0x7fff001fef66 = t316;
    *(uint8_t*)0x7fff001fef65 = t317;
    *(uint8_t*)0x7fff001fef64 = t318;
    *(uint8_t*)0x7fff001fef63 = t319;
    *(uint8_t*)0x7fff001fef62 = t320;
    *(uint8_t*)0x7fff001fef61 = t321;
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
    *(uint8_t*)0x7fff001fef97 = t322;
    *(uint8_t*)0x7fff001fef96 = t323;
    *(uint8_t*)0x7fff001fef95 = t324;
    *(uint8_t*)0x7fff001fef94 = t325;
    *(uint8_t*)0x7fff001fef93 = t326;
    *(uint8_t*)0x7fff001fef92 = t327;
    *(uint8_t*)0x7fff001fef91 = t328;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t329;
    *(uint8_t*)0x7fff001fef9e = t330;
    *(uint8_t*)0x7fff001fef9d = t331;
    *(uint8_t*)0x7fff001fef9c = t332;
    *(uint8_t*)0x7fff001fef9b = t333;
    *(uint8_t*)0x7fff001fef9a = t334;
    *(uint8_t*)0x7fff001fef99 = t335;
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
    *(uint8_t*)0x7fff001fefb7 = t336;
    *(uint8_t*)0x7fff001fefb6 = t337;
    *(uint8_t*)0x7fff001fefb5 = t338;
    *(uint8_t*)0x7fff001fefb4 = t339;
    *(uint8_t*)0x7fff001fefb3 = t340;
    *(uint8_t*)0x7fff001fefb2 = t341;
    *(uint8_t*)0x7fff001fefb1 = t342;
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

    // 0x1403ae60c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427ade1b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427ade2c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140b4d706: push rbp
    *(uint8_t*)0x7fff001fee37 = t315;
    *(uint8_t*)0x7fff001fee36 = t316;
    *(uint8_t*)0x7fff001fee35 = t317;
    *(uint8_t*)0x7fff001fee34 = t318;
    *(uint8_t*)0x7fff001fee33 = t319;
    *(uint8_t*)0x7fff001fee32 = t320;
    *(uint8_t*)0x7fff001fee31 = t321;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b4d715: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x140b4d738: cmp r15, rax
    *(bytes<0>*)<sym> = 0x41b6c3cd1f482479;

    // 0x140b4d74b: cmp r15, rax
    *(bytes<0>*)<sym> = 0x41b6c3cd1f48247a;

    // 0x140b4d751: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2847;

    // 0x140b4d761: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8008a3caceef4c9c;

    // 0x140b4d768: mov dword ptr [rbp - 0x20], esi
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x140b4d77d: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8008a3caceef4c9b;

    // 0x140b4d7cb: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t343;
    *(uint8_t*)0x7fff001fee2e = t344;
    *(uint8_t*)0x7fff001fee2d = t345;
    *(uint8_t*)0x7fff001fee2c = t346;
    *(uint8_t*)0x7fff001fee2b = t347;
    *(uint8_t*)0x7fff001fee2a = t348;
    *(uint8_t*)0x7fff001fee29 = t349;
    *(uint64_t*)0x7fff001fee28 = v2978;

    // 0x140b4d7d7: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t350;
    *(uint8_t*)0x7fff001fed86 = t351;
    *(uint8_t*)0x7fff001fed85 = t352;
    *(uint8_t*)0x7fff001fed84 = t353;
    *(uint8_t*)0x7fff001fed83 = t354;
    *(uint8_t*)0x7fff001fed82 = t355;
    *(uint8_t*)0x7fff001fed81 = t356;
    *(uint64_t*)0x7fff001fed80 = v2991;

    // 0x140b4d7e3: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t357;
    *(uint8_t*)0x7fff001fee06 = t358;
    *(uint8_t*)0x7fff001fee05 = t359;
    *(uint8_t*)0x7fff001fee04 = t360;
    *(uint8_t*)0x7fff001fee03 = t361;
    *(uint8_t*)0x7fff001fee02 = t362;
    *(uint8_t*)0x7fff001fee01 = t363;
    *(uint64_t*)0x7fff001fee00 = v3009;

    // 0x140b4d7ec: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3022;

    // 0x140b4d7f8: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t364;
    *(uint8_t*)0x7fff001fed9e = t365;
    *(uint8_t*)0x7fff001fed9d = t366;
    *(uint8_t*)0x7fff001fed9c = t367;
    *(uint8_t*)0x7fff001fed9b = t368;
    *(uint8_t*)0x7fff001fed9a = t369;
    *(uint8_t*)0x7fff001fed99 = t370;
    *(uint64_t*)0x7fff001fed98 = v3035;

    // 0x140b4d807: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3048;

    // 0x140b4d816: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t371;
    *(uint8_t*)0x7fff001fedf6 = t372;
    *(uint8_t*)0x7fff001fedf5 = t373;
    *(uint8_t*)0x7fff001fedf4 = t374;
    *(uint8_t*)0x7fff001fedf3 = t375;
    *(uint8_t*)0x7fff001fedf2 = t376;
    *(uint8_t*)0x7fff001fedf1 = t377;
    *(uint64_t*)0x7fff001fedf0 = v3061;

    // 0x140b4d822: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3074;

    // 0x140b4d831: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t378;
    *(uint8_t*)0x7fff001fedc6 = t379;
    *(uint8_t*)0x7fff001fedc5 = t380;
    *(uint8_t*)0x7fff001fedc4 = t381;
    *(uint8_t*)0x7fff001fedc3 = t382;
    *(uint8_t*)0x7fff001fedc2 = t383;
    *(uint8_t*)0x7fff001fedc1 = t384;
    *(uint64_t*)0x7fff001fedc0 = v3087;

    // 0x140b4d83d: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t385;
    *(uint8_t*)0x7fff001fed6e = t386;
    *(uint8_t*)0x7fff001fed6d = t387;
    *(uint8_t*)0x7fff001fed6c = t388;
    *(uint8_t*)0x7fff001fed6b = t389;
    *(uint8_t*)0x7fff001fed6a = t390;
    *(uint8_t*)0x7fff001fed69 = t391;
    *(uint64_t*)0x7fff001fed68 = v3100;

    // 0x140b4d882: cmp r14, rbx
    *(bytes<0>*)<sym> = v3136;

    // 0x140b4d885: adc edi, r11d
    *(bytes<0>*)<sym> = t392;

    // 0x140b4d8c4: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2886;

    // 0x140b4d8ec: cmp r9, rbx
    *(bytes<0>*)<sym> = v3287;

    // 0x140b4d8ef: adc edx, r11d
    *(bytes<0>*)<sym> = t393;

    // 0x140b4d950: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0xa2;
    *(uint8_t*)0x7fff001fed7a = 0xb5;
    *(uint8_t*)0x7fff001fed79 = 0xb4;
    *(uint64_t*)0x7fff001fed78 = v3384;

    // 0x140b4d97e: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x140b4d989: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b4d994: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b4d9a5: mov dword ptr [r9 + rdx], r15d
    *(uint8_t*)0x7fff001fedbb = 0x7a;
    *(uint8_t*)0x7fff001fedba = 0x2b;
    *(uint8_t*)0x7fff001fedb9 = 0x5b;
    *(uint8_t*)0x7fff001fedb8 = 0x4d;
    *(uint32_t*)0x7fff001fedb8 = 0x7a2b5b4d;

    // 0x140b4d9e0: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xe8;
    *(uint8_t*)0x7fff001fede6 = 0x3;
    *(uint8_t*)0x7fff001fede5 = 0xf0;
    *(uint8_t*)0x7fff001fede4 = 0xf;
    *(uint8_t*)0x7fff001fede3 = 0x38;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0x8;
    *(uint64_t*)0x7fff001fede0 = v3595;

    // 0x140b4d9f9: mov qword ptr [rcx + rsi], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x35;
    *(uint64_t*)0x7fff001ff008 = v3664;

    // 0x140b4db24: cmp r11, rcx
    *(bytes<0>*)<sym> = t394;

    // 0x140b4db2a: and edx, ebx
    *(bytes<0>*)<sym> = t395;

    // 0x140b4dbdb: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4234;

    // 0x140b4dbfe: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t396;
    *(uint8_t*)0x7fff001fedee = t397;
    *(uint8_t*)0x7fff001feded = t398;
    *(uint8_t*)0x7fff001fedec = t399;
    *(uint8_t*)0x7fff001fedeb = t400;
    *(uint8_t*)0x7fff001fedea = t401;
    *(uint8_t*)0x7fff001fede9 = t402;
    *(uint64_t*)0x7fff001fede8 = v4272;

    // 0x140b4dc47: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd31077c1fb35c7d0;

    // 0x140b4dc5a: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4381;

    // 0x140b4dc91: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t403;
    *(uint8_t*)0x7fff001fedce = t404;
    *(uint8_t*)0x7fff001fedcd = t405;
    *(uint8_t*)0x7fff001fedcc = t406;
    *(uint8_t*)0x7fff001fedcb = t407;
    *(uint8_t*)0x7fff001fedca = t408;
    *(uint8_t*)0x7fff001fedc9 = t409;
    *(uint64_t*)0x7fff001fedc8 = v4457;

    // 0x140b4dda5: cmp r10, rcx
    *(bytes<0>*)<sym> = t410;

    // 0x140b4ddb1: movzx ecx, bl
    *(bytes<0>*)<sym> = t411;
    *(bytes<0>*)<sym> = t412;

    // 0x140b4ddb4: and esi, ecx
    *(bytes<0>*)<sym> = t413;

    // 0x140b4ddb6: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t414;
    *(uint8_t*)0x7fff001fee16 = t415;
    *(uint8_t*)0x7fff001fee15 = t416;
    *(uint8_t*)0x7fff001fee14 = t417;
    *(uint8_t*)0x7fff001fee13 = t418;
    *(uint8_t*)0x7fff001fee12 = t419;
    *(uint8_t*)0x7fff001fee11 = t420;
    *(uint64_t*)0x7fff001fee10 = v4792;

    // 0x140b4dde9: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t421;
    *(uint8_t*)0x7fff001fedae = t422;
    *(uint8_t*)0x7fff001fedad = t423;
    *(uint8_t*)0x7fff001fedac = t424;
    *(uint8_t*)0x7fff001fedab = t425;
    *(uint8_t*)0x7fff001fedaa = t426;
    *(uint8_t*)0x7fff001feda9 = t427;
    *(uint64_t*)0x7fff001feda8 = v4861;

    // 0x140b4df16: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5203;

    // 0x140b4df4a: and r11d, r9d
    *(bytes<0>*)<sym> = t428;

    // 0x140b4df81: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t429;
    *(uint8_t*)0x7fff001fee26 = t430;
    *(uint8_t*)0x7fff001fee25 = t431;
    *(uint8_t*)0x7fff001fee24 = t432;
    *(uint8_t*)0x7fff001fee23 = t433;
    *(uint8_t*)0x7fff001fee22 = t434;
    *(uint8_t*)0x7fff001fee21 = t435;
    *(uint64_t*)0x7fff001fee20 = v5275;

    // 0x140b4df99: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t436;
    *(uint8_t*)0x7fff001fedee = t437;
    *(uint8_t*)0x7fff001feded = t438;
    *(uint8_t*)0x7fff001fedec = t439;
    *(uint8_t*)0x7fff001fedeb = t440;
    *(uint8_t*)0x7fff001fedea = t441;
    *(uint8_t*)0x7fff001fede9 = t442;
    *(uint64_t*)0x7fff001fede8 = v5395;

    // 0x140b4dfcd: mov qword ptr [r11], rsi
    *(uint8_t*)0x7fff001fee47 = t436;
    *(uint8_t*)0x7fff001fee46 = t437;
    *(uint8_t*)0x7fff001fee45 = t438;
    *(uint8_t*)0x7fff001fee44 = t439;
    *(uint8_t*)0x7fff001fee43 = t440;
    *(uint8_t*)0x7fff001fee42 = t441;
    *(uint8_t*)0x7fff001fee41 = t442;
    *(uint64_t*)0x7fff001fee40 = v5395;

    // 0x140b4dfd0: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t443;
    *(uint8_t*)0x7fff001fee4e = t444;
    *(uint8_t*)0x7fff001fee4d = t445;
    *(uint8_t*)0x7fff001fee4c = t446;
    *(uint8_t*)0x7fff001fee4b = t447;
    *(uint8_t*)0x7fff001fee4a = t448;
    *(uint8_t*)0x7fff001fee49 = t449;
    *(uint64_t*)0x7fff001fee48 = v5461;

    // 0x140b4e064: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b4e06d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b4e08d: mov qword ptr [r11 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t450;
    *(uint8_t*)0x7fff001fee76 = t451;
    *(uint8_t*)0x7fff001fee75 = t452;
    *(uint8_t*)0x7fff001fee74 = t453;
    *(uint8_t*)0x7fff001fee73 = t454;
    *(uint8_t*)0x7fff001fee72 = t455;
    *(uint8_t*)0x7fff001fee71 = t456;
    *(uint64_t*)0x7fff001fee70 = v5724;

    // 0x140b4e0cf: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t457;
    *(uint8_t*)0x7fff001fee0e = t458;
    *(uint8_t*)0x7fff001fee0d = t459;
    *(uint8_t*)0x7fff001fee0c = t460;
    *(uint8_t*)0x7fff001fee0b = t433;
    *(uint8_t*)0x7fff001fee0a = t434;
    *(uint8_t*)0x7fff001fee09 = t435;
    *(uint64_t*)0x7fff001fee08 = v5459;

    // 0x140b4e0da: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x7f;
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x1f;
    *(uint8_t*)0x7fff001fee29 = 0xf0;
    *(uint64_t*)0x7fff001fee28 = v5794;

    // 0x140b4e0de: mov qword ptr [r11 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t461;
    *(uint8_t*)0x7fff001fee8e = t462;
    *(uint8_t*)0x7fff001fee8d = t463;
    *(uint8_t*)0x7fff001fee8c = t464;
    *(uint8_t*)0x7fff001fee8b = t465;
    *(uint8_t*)0x7fff001fee8a = t466;
    *(uint8_t*)0x7fff001fee89 = t467;
    *(uint64_t*)0x7fff001fee88 = v5817;

    // 0x140b4e10d: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t468;
    *(uint8_t*)0x7fff001fef2e = t469;
    *(uint8_t*)0x7fff001fef2d = t470;
    *(uint8_t*)0x7fff001fef2c = t471;
    *(uint8_t*)0x7fff001fef2b = t472;
    *(uint8_t*)0x7fff001fef2a = t473;
    *(uint8_t*)0x7fff001fef29 = t474;
    *(uint64_t*)0x7fff001fef28 = v5887;

    // 0x140b4e1d0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xc5;
    *(uint8_t*)0x7fff001fedf6 = 0xff;
    *(uint8_t*)0x7fff001fedf5 = 0x9b;
    *(uint8_t*)0x7fff001fedf4 = 0x7a;
    *(uint8_t*)0x7fff001fedf3 = 0x27;
    *(uint8_t*)0x7fff001fedf2 = 0xca;
    *(uint8_t*)0x7fff001fedf1 = 0x39;
    *(uint64_t*)0x7fff001fedf0 = v6090;

    // 0x140b4e1fa: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x33;
    *(uint8_t*)0x7fff001fedfe = 0xed;
    *(uint8_t*)0x7fff001fedfd = 0x4b;
    *(uint8_t*)0x7fff001fedfc = 0x63;
    *(uint8_t*)0x7fff001fedfb = 0xfc;
    *(uint8_t*)0x7fff001fedfa = 0xc3;
    *(uint8_t*)0x7fff001fedf9 = 0x76;
    *(uint64_t*)0x7fff001fedf8 = v6141;

    // 0x140b4e27d: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x51;
    *(uint8_t*)0x7fff001fee1e = 0x83;
    *(uint8_t*)0x7fff001fee1d = 0x79;
    *(uint8_t*)0x7fff001fee1c = 0xf8;
    *(uint8_t*)0x7fff001fee1b = 0x6f;
    *(uint8_t*)0x7fff001fee1a = 0x73;
    *(uint8_t*)0x7fff001fee19 = 0x98;
    *(uint64_t*)0x7fff001fee18 = v6267;

    // 0x140b4e2e4: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t475;
    *(uint8_t*)0x7fff001fee06 = t476;
    *(uint8_t*)0x7fff001fee05 = t477;
    *(uint8_t*)0x7fff001fee04 = t478;
    *(uint8_t*)0x7fff001fee03 = t479;
    *(uint8_t*)0x7fff001fee02 = t480;
    *(uint8_t*)0x7fff001fee01 = t481;
    *(uint64_t*)0x7fff001fee00 = v6368;

    // 0x140b4e308: mov qword ptr [r14 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t482;
    *(uint8_t*)0x7fff001fef36 = t483;
    *(uint8_t*)0x7fff001fef35 = t484;
    *(uint8_t*)0x7fff001fef34 = t485;
    *(uint8_t*)0x7fff001fef33 = t486;
    *(uint8_t*)0x7fff001fef32 = t487;
    *(uint8_t*)0x7fff001fef31 = t488;
    *(uint64_t*)0x7fff001fef30 = v6420;

    // 0x140b4e350: mov qword ptr [r14 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t489;
    *(uint8_t*)0x7fff001fef46 = t490;
    *(uint8_t*)0x7fff001fef45 = t491;
    *(uint8_t*)0x7fff001fef44 = t492;
    *(uint8_t*)0x7fff001fef43 = t493;
    *(uint8_t*)0x7fff001fef42 = t494;
    *(uint8_t*)0x7fff001fef41 = t495;
    *(uint64_t*)0x7fff001fef40 = v6498;

    // 0x140b4e369: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t496;
    *(uint8_t*)0x7fff001fefb6 = t497;
    *(uint8_t*)0x7fff001fefb5 = t498;
    *(uint8_t*)0x7fff001fefb4 = t499;
    *(uint8_t*)0x7fff001fefb3 = t500;
    *(uint8_t*)0x7fff001fefb2 = t501;
    *(uint8_t*)0x7fff001fefb1 = t502;
    *(uint64_t*)0x7fff001fefb0 = v6557;

    // 0x140b4e388: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t503;
    *(uint8_t*)0x7fff001fefde = t504;
    *(uint8_t*)0x7fff001fefdd = t505;
    *(uint8_t*)0x7fff001fefdc = t506;
    *(uint8_t*)0x7fff001fefdb = t507;
    *(uint8_t*)0x7fff001fefda = t508;
    *(uint8_t*)0x7fff001fefd9 = t509;
    *(uint64_t*)0x7fff001fefd8 = v6602;

    // 0x140b4e3a7: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t510;
    *(uint8_t*)0x7fff001fefe6 = t511;
    *(uint8_t*)0x7fff001fefe5 = t512;
    *(uint8_t*)0x7fff001fefe4 = t513;
    *(uint8_t*)0x7fff001fefe3 = t514;
    *(uint8_t*)0x7fff001fefe2 = t515;
    *(uint8_t*)0x7fff001fefe1 = t516;
    *(uint64_t*)0x7fff001fefe0 = v6633;

    // 0x14049b38d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xb3;
    *(uint64_t*)0x7fff001fee38 = 0x14049b392;

    // 0x14049b39a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xb3;
    *(uint64_t*)0x7fff001feff8 = 0x14049b39e;

    // 0x14002358c: push r14
    *(uint8_t*)0x7fff001feff7 = t517;
    *(uint8_t*)0x7fff001feff6 = t518;
    *(uint8_t*)0x7fff001feff5 = t519;
    *(uint8_t*)0x7fff001feff4 = t520;
    *(uint8_t*)0x7fff001feff3 = t521;
    *(uint8_t*)0x7fff001feff2 = t522;
    *(uint8_t*)0x7fff001feff1 = t523;
    *(uint64_t*)0x7fff001feff0 = v6754;

    // 0x14002358e: push rsi
    *(uint8_t*)0x7fff001fefef = t524;
    *(uint8_t*)0x7fff001fefee = t525;
    *(uint8_t*)0x7fff001fefed = t526;
    *(uint8_t*)0x7fff001fefec = t527;
    *(uint8_t*)0x7fff001fefeb = t528;
    *(uint8_t*)0x7fff001fefea = t529;
    *(uint8_t*)0x7fff001fefe9 = t530;
    *(uint64_t*)0x7fff001fefe8 = v6762;

    // 0x14002358f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t531;
    *(uint8_t*)0x7fff001fefe6 = t532;
    *(uint8_t*)0x7fff001fefe5 = t533;
    *(uint8_t*)0x7fff001fefe4 = t534;
    *(uint8_t*)0x7fff001fefe3 = t535;
    *(uint8_t*)0x7fff001fefe2 = t536;
    *(uint8_t*)0x7fff001fefe1 = t537;
    *(uint64_t*)0x7fff001fefe0 = v6794;

    // 0x140023590: push rbx
    *(uint8_t*)0x7fff001fefdf = t538;
    *(uint8_t*)0x7fff001fefde = t539;
    *(uint8_t*)0x7fff001fefdd = t540;
    *(uint8_t*)0x7fff001fefdc = t541;
    *(uint8_t*)0x7fff001fefdb = t542;
    *(uint8_t*)0x7fff001fefda = t543;
    *(uint8_t*)0x7fff001fefd9 = t544;
    *(uint64_t*)0x7fff001fefd8 = v6792;

    // 0x1400235d8: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff077 = t545;
    *(uint8_t*)0x7fff001ff076 = t546;
    *(uint8_t*)0x7fff001ff075 = t547;
    *(uint8_t*)0x7fff001ff074 = t548;
    *(uint8_t*)0x7fff001ff073 = t549;
    *(uint8_t*)0x7fff001ff072 = t550;
    *(uint8_t*)0x7fff001ff071 = t551;
    *(uint64_t*)0x7fff001ff070 = v6748;

    // 0x140023613: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x36;
    *(uint64_t*)0x7fff001fefa8 = 0x140023615;

    // 0xdcab7ff4e9d91ba1: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t552;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t552;

    // 0xdcab7ff4e9d91ba3: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t553;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t553;

    // 0xdcab7ff4e9d91ba5: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t554;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t554;

    // 0xdcab7ff4e9d91ba7: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t555;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t555;

    // 0xdcab7ff4e9d91ba9: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t556;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t556;

    // 0xdcab7ff4e9d91bab: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t557;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t557;

    // 0xdcab7ff4e9d91bad: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t558;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t558;

    // 0xdcab7ff4e9d91baf: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t559;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t559;

    // 0xdcab7ff4e9d91bb1: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t560;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t560;

    // 0xdcab7ff4e9d91bb3: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t561;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t561;

    // 0xdcab7ff4e9d91bb5: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t562;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t562;

    // 0xdcab7ff4e9d91bb7: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t563;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t563;

    // 0xdcab7ff4e9d91bb9: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t564;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t564;

    // 0xdcab7ff4e9d91bbb: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t565;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t565;

    // 0xdcab7ff4e9d91bbd: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t566;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t566;

    // 0xdcab7ff4e9d91bbf: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t567;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t567;

    // 0xdcab7ff4e9d91bc1: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t568;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t568;

    // 0xdcab7ff4e9d91bc3: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t569;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t569;

    // 0xdcab7ff4e9d91bc5: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t570;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t570;

    // 0xdcab7ff4e9d91bc7: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t571;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t571;

    // 0xdcab7ff4e9d91bc9: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t572;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t572;

    // 0xdcab7ff4e9d91bcb: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t573;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t573;

    // 0xdcab7ff4e9d91bcd: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t574;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t574;

    // 0xdcab7ff4e9d91bcf: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t575;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t575;

    // 0xdcab7ff4e9d91bd1: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t576;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t576;

    // 0xdcab7ff4e9d91bd3: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t577;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t577;

    // 0xdcab7ff4e9d91bd5: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t578;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t578;

    // 0xdcab7ff4e9d91bd7: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t579;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t579;

    // 0xdcab7ff4e9d91bd9: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t580;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t580;

    // 0xdcab7ff4e9d91bdb: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t581;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t581;

    // 0xdcab7ff4e9d91bdd: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t582;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t582;

    // 0xdcab7ff4e9d91bdf: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t583;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t583;

    // 0xdcab7ff4e9d91be1: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t584;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t584;

    // 0xdcab7ff4e9d91be3: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t585;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t585;

    // 0xdcab7ff4e9d91be5: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t586;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t586;

    // 0xdcab7ff4e9d91be7: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t587;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t587;

    // 0xdcab7ff4e9d91be9: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t588;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t588;

    // 0xdcab7ff4e9d91beb: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t589;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t589;

    // 0xdcab7ff4e9d91bed: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t590;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t590;

    // 0xdcab7ff4e9d91bef: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t591;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t591;

    // 0xdcab7ff4e9d91bf1: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t592;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t592;

    // 0xdcab7ff4e9d91bf3: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t593;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t593;

    // 0xdcab7ff4e9d91bf5: add byte ptr [rax], al
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t594;
    *(uint8_t*)0xdcab7ff4e9d91ba1 = t594;
```
