# Devirtualized pseudocode — chain driver_1404755cd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404755cd` |
| seed | `0xbff271db6b95a309` |
| insns_emulated | `3525` |
| expected_insns | `841` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeb884b3eae536972` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 803 |
| raw mem_writes | 6250 |
| stmts after lifting | 1893 |
| constant-only writes before fold | 950 |
| constant-only writes after fold  | 950 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 448 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.32 |

## Final register state (meta.final_regs)

```
   rax = 0xeb884b3eae5354f6
   rcx = 0x0
   rdx = 0xc0000001
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xeb884b3eae536974
```

## CSE common sub-expressions

```
    t1 = (v3078 >> 0x27)
    t2 = zext<?>(v3114)
    t3 = zext<?>(v3117)
    t4 = (v3138 & v3129)
    t5 = zext<?>(v3203)
    t6 = (v3222 >> 0x1e)
    t7 = zext<?>(v3247)
    t8 = zext<?>(v3255)
    t9 = (v3263 >> 0x1f)
   t10 = zext<?>(v3281)
   t11 = zext<?>(v3284)
   t12 = zext<?>(v3336)
   t13 = zext<?>(v3362)
   t14 = (v3352 << 0x1f)
   t15 = (v3370 | v3256)
   t16 = (v3395 >> 0x3e)
   t17 = concat(extract<63:8>(v3285), (((~(v3429) & ~(v3433)) == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, (((~(v3429) & ~(v3433)) == 1) ? 0x1 : 0x0))
   t19 = concat(extract<63:8>(v3363), 0x0)
   t20 = concat(0x0, extract<7:0>(v3397))
   t21 = concat(0x0, (extract<7:0>(v3397) + (((~(v3429) & ~(v3433)) == 1) ? 0x1 : 0x0)))
   t22 = (v3551 & v3377)
   t23 = zext<?>(v3561)
   t24 = (v3562 << 0x3e)
   t25 = (v3553 | v3564)
   t26 = (v3821 ^ v3819)
   t27 = (v3825 * v3819)
   t28 = (v3836 >> 0x3c)
   t29 = (v3845 >> 0x20)
   t30 = (v3847 >> (zext<64>(extract<7:0>(v3838)) & 0x3f))
   t31 = (v3854 ^ v3832)
   t32 = (v3868 * v3819)
   t33 = (v3881 ^ v3879)
   t34 = (v3885 * v3879)
   t35 = (v3896 >> 0x3c)
   t36 = (v3905 >> 0x20)
   t37 = (v3907 >> (zext<64>(extract<7:0>(v3898)) & 0x3f))
   t38 = (v3914 ^ v3892)
   t39 = (v3921 * v3879)
   t40 = (v3928 ^ v3875)
   t41 = (v3939 ^ v3932)
   t42 = (v3950 ^ v3948)
   t43 = (v3954 * v3948)
   t44 = (v3965 >> 0x3c)
   t45 = (v3974 >> 0x20)
   t46 = (v3976 >> (zext<64>(extract<7:0>(v3967)) & 0x3f))
   t47 = (v3983 ^ v3961)
   t48 = (v3990 * v3948)
   t49 = (v3997 ^ v3875)
   t50 = (v4008 ^ v4001)
   t51 = (v4028 - v3571)
   t52 = (v4049 + v3571)
   t53 = (v4010 | v3941)
   t54 = concat(0x0, ((v4073 == 1) ? 0x1 : 0x0))
   t55 = (v4079 ^ v4077)
   t56 = (v4092 * v4077)
   t57 = (v4103 >> 0x3c)
   t58 = (v4112 >> 0x20)
   t59 = (v4114 >> (zext<64>(extract<7:0>(v4105)) & 0x3f))
   t60 = (v4121 ^ v4099)
   t61 = (v4128 * v4077)
   t62 = (v4135 ^ v3875)
   t63 = concat(0x0, ((v4154 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v4160)
   t65 = (v4192 * v4168)
   t66 = (v4194 + v2390)
   t67 = (v4319 ^ v4317)
   t68 = (v4321 * v4317)
   t69 = (v4332 >> 0x3c)
   t70 = (v4341 >> 0x20)
   t71 = (v4343 >> (zext<64>(extract<7:0>(v4334)) & 0x3f))
   t72 = (v4350 ^ v4328)
   t73 = (v4385 ^ v4383)
   t74 = (v4389 * v4383)
   t75 = (v4400 >> 0x3c)
   t76 = (v4409 >> 0x20)
   t77 = (v4411 >> (zext<64>(extract<7:0>(v4402)) & 0x3f))
   t78 = (v4374 * v4317)
   t79 = (v4425 ^ v3875)
   t80 = (v4418 ^ v4396)
   t81 = (v4447 * v4383)
   t82 = (v4460 ^ v4458)
   t83 = (v4464 * v4458)
   t84 = (v4475 >> 0x3c)
   t85 = (v4484 >> 0x20)
   t86 = (v4486 >> (zext<64>(extract<7:0>(v4477)) & 0x3f))
   t87 = (v4493 ^ v4471)
   t88 = (v4500 * v4458)
   t89 = (v4534 + v4429)
   t90 = (v4536 * v4198)
   t91 = (v4559 - v4544)
   t92 = (v4454 ^ v4507)
   t93 = (v4593 ^ v4586)
   t94 = concat(0x0, ((v4607 == 0) ? 0x1 : 0x0))
   t95 = (v4624 ^ v4622)
   t96 = (v4628 * v4622)
   t97 = (v4639 >> 0x3c)
   t98 = (v4648 >> 0x20)
   t99 = (v4650 >> (zext<64>(extract<7:0>(v4641)) & 0x3f))
  t100 = (v4657 ^ v4635)
  t101 = (v4664 * v4622)
  t102 = (v4671 ^ v4507)
  t103 = (v4682 ^ v4675)
  t104 = concat(0x0, ((v4696 == 0) ? 0x1 : 0x0))
  t105 = (v4691 | v4602)
  t106 = concat(extract<63:8>(v4602), ((v4716 == 1) ? 0x1 : 0x0))
  t107 = (v4722 ^ v4720)
  t108 = (v4737 * v4720)
  t109 = (v4748 >> 0x3c)
  t110 = (v4757 >> 0x20)
  t111 = (v4759 >> (zext<64>(extract<7:0>(v4750)) & 0x3f))
  t112 = concat(extract<63:8>(v4602), (((v4716 == 1) ? 0x1 : 0x0) & 0x1))
  t113 = (v4766 ^ v4744)
  t114 = (v4832 * v4720)
  t115 = (v4839 ^ v4507)
  t116 = concat(0x0, ((v4872 == 0) ? 0x1 : 0x0))
  t117 = concat(0x0, ((v4872 == 1) ? 0x1 : 0x0))
  t118 = (v4893 ^ v4891)
  t119 = (v4895 * v4891)
  t120 = (v4906 >> 0x3c)
  t121 = (v4915 >> 0x20)
  t122 = (v4917 >> (zext<64>(extract<7:0>(v4908)) & 0x3f))
  t123 = zext<?>(v4932)
  t124 = zext<?>(v4935)
  t125 = (v4924 ^ v4902)
  t126 = (v4954 * v4891)
  t127 = (v4961 ^ v4507)
  t128 = (v4582 + v4544)
  t129 = (v4965 - v4983)
  t130 = (v4999 + v4991)
  t131 = (v5001 * v4936)
  t132 = (v5009 + v4983)
  t133 = (v5221 - v5021)
  t134 = (v5419 - v5021)
  t135 = (v5434 - v5244)
  t136 = (v5501 + v5442)
  t137 = (v5675 + v5421)
  t138 = (v5685 - v5677)
  t139 = (v5877 - v5021)
  t140 = (v5884 - v5244)
  t141 = (v5900 - v5708)
  t142 = (v5916 + v5908)
  t143 = (v5677 + v4773)
  t144 = (v5926 + v5708)
  t145 = (v5942 + v5934)
  t146 = (v5977 - v5979)
  t147 = (v5991 + v5979)
  t148 = (v6003 - v5995)
  t149 = (v6013 + v6005)
  t150 = (v6015 * v6023)
  t151 = (v5995 + v6025)
  t152 = (v6044 - v6029)
  t153 = (v5412 - v5995)
  t154 = (v6071 - v6031)
  t155 = (v6079 - v6056)
  t156 = (v6095 + v6087)
  t157 = (v6146 & 0xffffffffffffff00)
  t158 = (v6157 | v6150)
  t159 = (v6166 * v6159)
  t160 = (v6148 - v6172)
  t161 = (v6182 | v6186)
  t162 = (v6188 | v6023)
  t163 = (v6195 * v6174)
  t164 = (v6168 - v6172)
  t165 = (v6206 - v6202)
  t166 = (v6222 + v6202)
  t167 = (v6172 + v6226)
  t168 = (v6174 - v6226)
  t169 = -(v6226)
  t170 = (v6234 + v6260)
  t171 = (v6242 - v6260)
  t172 = (v6318 | v4874)
  t173 = (v6327 | v6320)
  t174 = (v6336 * v6186)
  t175 = (v6344 + v6338)
  t176 = (v6184 | v6023)
  t177 = (v6358 | v6122)
  t178 = (v6338 - v6354)
  t179 = (v6380 + v6372)
  t180 = (v6382 * v6023)
  t181 = (v6372 - v6390)
  t182 = (v6402 + v6394)
  t183 = (v6423 | v6258)
  t184 = (v6432 | v6416)
  t185 = (v6457 * v6439)
  t186 = (v6463 + v6459)
  t187 = (v6465 * v3186)
  t188 = (v6365 | v6342)
  t189 = -(v6497)
  t190 = (v6488 * v6499)
  t191 = (v6497 + v6507)
  t192 = (v6519 - v6507)
  t193 = (v6499 - v6507)
  t194 = (v6511 + v6537)
  t195 = (v6529 - v6537)
  t196 = (v6582 * v6439)
  t197 = (v6588 + v6584)
  t198 = (v6590 * v3030)
  t199 = (v6646 | v4936)
  t200 = (v6660 | v6416)
  t201 = (v6674 * v6667)
  t202 = (v6680 + v6676)
  t203 = (v6682 * v3952)
  t204 = (v6705 - v6617)
  t205 = (v6715 + v6707)
  t206 = (v5995 + v4773)
  t207 = (v6767 + v6025)
  t208 = (v6775 + v6056)
  t209 = (v6791 + v6783)
  t210 = (v6394 - v6412)
  t211 = (v6828 + v6820)
  t212 = (v6820 - v6838)
  t213 = (v6850 + v6842)
  t214 = (v6354 + v4211)
  t215 = (v6864 + v6390)
  t216 = (v6872 + v6412)
  t217 = (v6880 + v6838)
  t218 = (v6904 + v6896)
  t219 = (v6906 + v5956)
  t220 = extract<63:56>(v2048)
  t221 = extract<55:48>(v2048)
  t222 = extract<47:40>(v2048)
  t223 = extract<39:32>(v2048)
  t224 = extract<31:24>(v2048)
  t225 = extract<23:16>(v2048)
  t226 = extract<15:8>(v2048)
  t227 = extract<63:56>(v2050)
  t228 = extract<55:48>(v2050)
  t229 = extract<47:40>(v2050)
  t230 = extract<39:32>(v2050)
  t231 = extract<31:24>(v2050)
  t232 = extract<23:16>(v2050)
  t233 = extract<15:8>(v2050)
  t234 = extract<63:56>(v2054)
  t235 = extract<55:48>(v2054)
  t236 = extract<47:40>(v2054)
  t237 = extract<39:32>(v2054)
  t238 = extract<31:24>(v2054)
  t239 = extract<23:16>(v2054)
  t240 = extract<15:8>(v2054)
  t241 = extract<63:56>(v2058)
  t242 = extract<55:48>(v2058)
  t243 = extract<47:40>(v2058)
  t244 = extract<39:32>(v2058)
  t245 = extract<31:24>(v2058)
  t246 = extract<23:16>(v2058)
  t247 = extract<15:8>(v2058)
  t248 = extract<63:56>(v2056)
  t249 = extract<55:48>(v2056)
  t250 = extract<47:40>(v2056)
  t251 = extract<39:32>(v2056)
  t252 = extract<31:24>(v2056)
  t253 = extract<23:16>(v2056)
  t254 = extract<15:8>(v2056)
  t255 = extract<63:56>(v2051)
  t256 = extract<55:48>(v2051)
  t257 = extract<47:40>(v2051)
  t258 = extract<39:32>(v2051)
  t259 = extract<31:24>(v2051)
  t260 = extract<23:16>(v2051)
  t261 = extract<15:8>(v2051)
  t262 = extract<63:56>(v2053)
  t263 = extract<55:48>(v2053)
  t264 = extract<47:40>(v2053)
  t265 = extract<39:32>(v2053)
  t266 = extract<31:24>(v2053)
  t267 = extract<23:16>(v2053)
  t268 = extract<15:8>(v2053)
  t269 = extract<63:56>(v2055)
  t270 = extract<55:48>(v2055)
  t271 = extract<47:40>(v2055)
  t272 = extract<39:32>(v2055)
  t273 = extract<31:24>(v2055)
  t274 = extract<23:16>(v2055)
  t275 = extract<15:8>(v2055)
  t276 = extract<63:56>(v2057)
  t277 = extract<55:48>(v2057)
  t278 = extract<47:40>(v2057)
  t279 = extract<39:32>(v2057)
  t280 = extract<31:24>(v2057)
  t281 = extract<23:16>(v2057)
  t282 = extract<15:8>(v2057)
  t283 = extract<63:56>(v2403)
  t284 = extract<55:48>(v2403)
  t285 = extract<47:40>(v2403)
  t286 = extract<39:32>(v2403)
  t287 = extract<31:24>(v2403)
  t288 = extract<23:16>(v2403)
  t289 = extract<15:8>(v2403)
  t290 = extract<63:56>(v2059)
  t291 = extract<55:48>(v2059)
  t292 = extract<47:40>(v2059)
  t293 = extract<39:32>(v2059)
  t294 = extract<31:24>(v2059)
  t295 = extract<23:16>(v2059)
  t296 = extract<15:8>(v2059)
  t297 = extract<63:56>(v2049)
  t298 = extract<55:48>(v2049)
  t299 = extract<47:40>(v2049)
  t300 = extract<39:32>(v2049)
  t301 = extract<31:24>(v2049)
  t302 = extract<23:16>(v2049)
  t303 = extract<15:8>(v2049)
  t304 = extract<63:56>(v3030)
  t305 = extract<55:48>(v3030)
  t306 = extract<47:40>(v3030)
  t307 = extract<39:32>(v3030)
  t308 = extract<31:24>(v3030)
  t309 = extract<23:16>(v3030)
  t310 = extract<15:8>(v3030)
  t311 = extract<31:0>(v2972)
  t312 = (v3114 & 0x7fffffff)
  t313 = (v3203 & 0x7fffffff)
  t314 = extract<31:0>(v3265)
  t315 = (extract<31:0>(v3265) & 0x7fffffff)
  t316 = (v3281 & 0x7fffffff)
  t317 = extract<63:56>(v3186)
  t318 = extract<55:48>(v3186)
  t319 = extract<47:40>(v3186)
  t320 = extract<39:32>(v3186)
  t321 = extract<31:24>(v3186)
  t322 = extract<23:16>(v3186)
  t323 = extract<15:8>(v3186)
  t324 = (v3284 - v3336)
  t325 = (extract<7:0>(v3397) + (((~(v3429) & ~(v3433)) == 1) ? 0x1 : 0x0))
  t326 = zext<?>(v3560)
  t327 = extract<63:56>(v3571)
  t328 = extract<55:48>(v3571)
  t329 = extract<47:40>(v3571)
  t330 = extract<39:32>(v3571)
  t331 = extract<31:24>(v3571)
  t332 = extract<23:16>(v3571)
  t333 = extract<15:8>(v3571)
  t334 = extract<63:56>(v4030)
  t335 = extract<55:48>(v4030)
  t336 = extract<47:40>(v4030)
  t337 = extract<39:32>(v4030)
  t338 = extract<31:24>(v4030)
  t339 = extract<23:16>(v4030)
  t340 = extract<15:8>(v4030)
  t341 = extract<63:56>(v3952)
  t342 = extract<55:48>(v3952)
  t343 = extract<47:40>(v3952)
  t344 = extract<39:32>(v3952)
  t345 = extract<31:24>(v3952)
  t346 = extract<23:16>(v3952)
  t347 = extract<15:8>(v3952)
  t348 = (v4139 - v4146)
  t349 = (extract<31:0>(v4158) & extract<31:0>(v4075))
  t350 = extract<63:56>(v4168)
  t351 = extract<55:48>(v4168)
  t352 = extract<47:40>(v4168)
  t353 = extract<39:32>(v4168)
  t354 = extract<31:24>(v4160)
  t355 = extract<23:16>(v4160)
  t356 = extract<15:8>(v4160)
  t357 = extract<63:56>(v4211)
  t358 = extract<55:48>(v4211)
  t359 = extract<47:40>(v4211)
  t360 = extract<39:32>(v4211)
  t361 = extract<31:24>(v4211)
  t362 = extract<23:16>(v4211)
  t363 = extract<15:8>(v4211)
  t364 = extract<63:56>(v4429)
  t365 = extract<55:48>(v4429)
  t366 = extract<47:40>(v4429)
  t367 = extract<39:32>(v4429)
  t368 = extract<31:24>(v4429)
  t369 = extract<23:16>(v4429)
  t370 = extract<15:8>(v4429)
  t371 = extract<63:56>(v4626)
  t372 = extract<55:48>(v4626)
  t373 = extract<47:40>(v4626)
  t374 = extract<39:32>(v4626)
  t375 = extract<31:24>(v4626)
  t376 = extract<23:16>(v4626)
  t377 = extract<15:8>(v4626)
  t378 = extract<63:56>(v4786)
  t379 = extract<55:48>(v4786)
  t380 = extract<47:40>(v4786)
  t381 = extract<39:32>(v4786)
  t382 = extract<31:24>(v4786)
  t383 = extract<23:16>(v4786)
  t384 = extract<15:8>(v4786)
  t385 = extract<63:56>(v4799)
  t386 = extract<55:48>(v4799)
  t387 = extract<47:40>(v4799)
  t388 = extract<39:32>(v4799)
  t389 = extract<31:24>(v4799)
  t390 = extract<23:16>(v4799)
  t391 = extract<15:8>(v4799)
  t392 = extract<63:56>(v4053)
  t393 = extract<55:48>(v4053)
  t394 = extract<47:40>(v4053)
  t395 = extract<39:32>(v4053)
  t396 = extract<31:24>(v4053)
  t397 = extract<23:16>(v4053)
  t398 = extract<15:8>(v4053)
  t399 = (v4843 - v4850)
  t400 = (((v4716 == 1) ? 0x1 : 0x0) & 0x1)
  t401 = zext<?>(v4931)
  t402 = (extract<31:0>(v4889) & v4932)
  t403 = extract<63:56>(v4936)
  t404 = extract<55:48>(v4936)
  t405 = extract<47:40>(v4936)
  t406 = extract<39:32>(v4936)
  t407 = extract<31:24>(v4935)
  t408 = extract<23:16>(v4935)
  t409 = extract<15:8>(v4935)
  t410 = extract<63:56>(v4965)
  t411 = extract<55:48>(v4965)
  t412 = extract<47:40>(v4965)
  t413 = extract<39:32>(v4965)
  t414 = extract<31:24>(v4965)
  t415 = extract<23:16>(v4965)
  t416 = extract<15:8>(v4965)
  t417 = extract<63:56>(v5021)
  t418 = extract<55:48>(v5021)
  t419 = extract<47:40>(v5021)
  t420 = extract<39:32>(v5021)
  t421 = extract<31:24>(v5021)
  t422 = extract<23:16>(v5021)
  t423 = extract<15:8>(v5021)
  t424 = extract<63:56>(v5244)
  t425 = extract<55:48>(v5244)
  t426 = extract<47:40>(v5244)
  t427 = extract<39:32>(v5244)
  t428 = extract<31:24>(v5244)
  t429 = extract<23:16>(v5244)
  t430 = extract<15:8>(v5244)
  t431 = extract<63:56>(v5956)
  t432 = extract<55:48>(v5956)
  t433 = extract<47:40>(v5956)
  t434 = extract<39:32>(v5956)
  t435 = extract<31:24>(v5956)
  t436 = extract<23:16>(v5956)
  t437 = extract<15:8>(v5956)
  t438 = extract<63:56>(v6025)
  t439 = extract<55:48>(v6025)
  t440 = extract<47:40>(v6025)
  t441 = extract<39:32>(v6025)
  t442 = extract<31:24>(v6025)
  t443 = extract<23:16>(v6025)
  t444 = extract<15:8>(v6025)
  t445 = extract<63:56>(v6056)
  t446 = extract<55:48>(v6056)
  t447 = extract<47:40>(v6056)
  t448 = extract<39:32>(v6056)
  t449 = extract<31:24>(v6056)
  t450 = extract<23:16>(v6056)
  t451 = extract<15:8>(v6056)
  t452 = extract<63:56>(v5964)
  t453 = extract<55:48>(v5964)
  t454 = extract<47:40>(v5964)
  t455 = extract<39:32>(v5964)
  t456 = extract<31:24>(v5964)
  t457 = extract<23:16>(v5964)
  t458 = extract<15:8>(v5964)
  t459 = extract<63:56>(v6286)
  t460 = extract<55:48>(v6286)
  t461 = extract<47:40>(v6286)
  t462 = extract<39:32>(v6286)
  t463 = extract<31:24>(v6286)
  t464 = extract<23:16>(v6286)
  t465 = extract<15:8>(v6286)
  t466 = extract<63:56>(v6439)
  t467 = extract<55:48>(v6439)
  t468 = extract<47:40>(v6439)
  t469 = extract<39:32>(v6439)
  t470 = extract<31:24>(v6439)
  t471 = extract<23:16>(v6439)
  t472 = extract<15:8>(v6439)
  t473 = extract<63:56>(v6473)
  t474 = extract<55:48>(v6473)
  t475 = extract<47:40>(v6473)
  t476 = extract<39:32>(v6473)
  t477 = extract<31:24>(v6473)
  t478 = extract<23:16>(v6473)
  t479 = extract<15:8>(v6473)
  t480 = extract<63:56>(v6563)
  t481 = extract<55:48>(v6563)
  t482 = extract<47:40>(v6563)
  t483 = extract<39:32>(v6563)
  t484 = extract<31:24>(v6563)
  t485 = extract<23:16>(v6563)
  t486 = extract<15:8>(v6563)
  t487 = extract<63:56>(v6598)
  t488 = extract<55:48>(v6598)
  t489 = extract<47:40>(v6598)
  t490 = extract<39:32>(v6598)
  t491 = extract<31:24>(v6598)
  t492 = extract<23:16>(v6598)
  t493 = extract<15:8>(v6598)
  t494 = extract<63:56>(v6690)
  t495 = extract<55:48>(v6690)
  t496 = extract<47:40>(v6690)
  t497 = extract<39:32>(v6690)
  t498 = extract<31:24>(v6690)
  t499 = extract<23:16>(v6690)
  t500 = extract<15:8>(v6690)
  t501 = extract<63:56>(v6801)
  t502 = extract<55:48>(v6801)
  t503 = extract<47:40>(v6801)
  t504 = extract<39:32>(v6801)
  t505 = extract<31:24>(v6801)
  t506 = extract<23:16>(v6801)
  t507 = extract<15:8>(v6801)
  t508 = extract<7:0>(v6982)
  t509 = (0x2 * extract<7:0>(v6982))
  t510 = (0x3 * extract<7:0>(v6982))
  t511 = (0x4 * extract<7:0>(v6982))
  t512 = (0x5 * extract<7:0>(v6982))
  t513 = (0x6 * extract<7:0>(v6982))
  t514 = (0x7 * extract<7:0>(v6982))
  t515 = (0x8 * extract<7:0>(v6982))
  t516 = (0x9 * extract<7:0>(v6982))
  t517 = (0xa * extract<7:0>(v6982))
  t518 = (0xb * extract<7:0>(v6982))
  t519 = (0xc * extract<7:0>(v6982))
  t520 = (0xd * extract<7:0>(v6982))
  t521 = (0xe * extract<7:0>(v6982))
  t522 = (0xf * extract<7:0>(v6982))
  t523 = (0x10 * extract<7:0>(v6982))
  t524 = (0x11 * extract<7:0>(v6982))
  t525 = (0x12 * extract<7:0>(v6982))
  t526 = (0x13 * extract<7:0>(v6982))
  t527 = (0x14 * extract<7:0>(v6982))
  t528 = (0x15 * extract<7:0>(v6982))
  t529 = (0x16 * extract<7:0>(v6982))
  t530 = (0x17 * extract<7:0>(v6982))
  t531 = (0x18 * extract<7:0>(v6982))
  t532 = (0x19 * extract<7:0>(v6982))
  t533 = (0x1a * extract<7:0>(v6982))
  t534 = (0x1b * extract<7:0>(v6982))
  t535 = (0x1c * extract<7:0>(v6982))
  t536 = (0x1d * extract<7:0>(v6982))
  t537 = (0x1e * extract<7:0>(v6982))
  t538 = (0x1f * extract<7:0>(v6982))
  t539 = (0x20 * extract<7:0>(v6982))
  t540 = (0x21 * extract<7:0>(v6982))
  t541 = (0x22 * extract<7:0>(v6982))
  t542 = (0x23 * extract<7:0>(v6982))
  t543 = (0x24 * extract<7:0>(v6982))
  t544 = (0x25 * extract<7:0>(v6982))
  t545 = (0x26 * extract<7:0>(v6982))
  t546 = (0x27 * extract<7:0>(v6982))
  t547 = (0x28 * extract<7:0>(v6982))
  t548 = (0x29 * extract<7:0>(v6982))
  t549 = (0x2a * extract<7:0>(v6982))
  t550 = (0x2b * extract<7:0>(v6982))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f39a3e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1418f8bd9: mov rbp, rsp
    rbp = v2770;

    // 0x1418f8be3: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1418f8beb: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1418f8bf3: mov r9, r12
    r9 = v2673;

    // 0x1418f8c4f: imul rcx, rsi
    rcx = v2898;

    // 0x1418f8c80: mov r8, rsi
    r8 = v2957;

    // 0x1418f8c87: mov r10, qword ptr [r9 + 0x50]
    r10 = v2054;

    // 0x1418f8caf: mov rdi, qword ptr [r9 + 0xf0]
    rdi = v2406;

    // 0x1418f8cb9: mov rdx, qword ptr [r9 + 0x100]
    rdx = v2055;

    // 0x1418f8cc0: imul rsi, r8
    rsi = v3001;

    // 0x1418f8cca: mov rsi, rdi
    rsi = v3020;

    // 0x1418f8cd1: mov rax, rdi
    rax = v3020;

    // 0x1418f8cdc: mov rcx, rdx
    rcx = v3030;

    // 0x1418f8cdf: mov rdi, rdx
    rdi = v3030;

    // 0x1418f8ce9: shr rcx, 0x27
    rcx = t1;

    // 0x1418f8cf1: add rcx, rax
    rcx = v3074;

    // 0x1418f8cfa: mov r9d, r10d
    r9 = t2;

    // 0x1418f8cfd: and r9d, r11d
    r9 = t3;

    // 0x1418f8d0a: mov rdx, rsi
    rdx = v3052;

    // 0x1418f8d0d: mov rsi, rax
    rsi = v3125;

    // 0x1418f8d13: mov rax, rdi
    rax = v3080;

    // 0x1418f8d16: and rax, rsi
    rax = t4;

    // 0x1418f8d1c: mov rdi, rcx
    rdi = v3104;

    // 0x1418f8d27: add rcx, rax
    rcx = v3147;

    // 0x1418f8d2e: mov r8, r10
    r8 = v2972;

    // 0x1418f8d36: add r10d, ecx
    r10 = t5;

    // 0x1418f8d39: mov r13d, r10d
    r13 = t5;

    // 0x1418f8d3c: sub r10d, eax
    r10 = t5;

    // 0x1418f8d3f: mov rax, r8
    rax = v3186;

    // 0x1418f8d42: shr rax, 0x1e
    rax = t6;

    // 0x1418f8d46: mov rdx, rcx
    rdx = v3168;

    // 0x1418f8d4f: and r13d, r11d
    r13 = t7;

    // 0x1418f8d52: and r10d, r11d
    r10 = t8;

    // 0x1418f8d55: mov r15, r8
    r15 = v3186;

    // 0x1418f8d58: shr r15, 0x1f
    r15 = t9;

    // 0x1418f8d5c: mov r14, rcx
    r14 = v3168;

    // 0x1418f8d63: lea eax, [r14 + r15]
    rax = t10;

    // 0x1418f8d67: and r15d, r11d
    r15 = t11;

    // 0x1418f8d7c: add eax, ebx
    rax = t10;

    // 0x1418f8d7e: mov r13d, eax
    r13 = t10;

    // 0x1418f8d81: and r13d, r11d
    r13 = t12;

    // 0x1418f8d84: sub eax, edx
    rax = t10;

    // 0x1418f8d86: sub eax, r9d
    rax = t10;

    // 0x1418f8d89: mov esi, eax
    rsi = t10;

    // 0x1418f8d8b: and esi, r11d
    rsi = t13;

    // 0x1418f8d8e: shl rax, 0x1f
    rax = t14;

    // 0x1418f8d92: or rax, r10
    rax = t15;

    // 0x1418f8d9c: mov r11, r8
    r11 = v3186;

    // 0x1418f8d9f: shr r11, 0x3e
    r11 = t16;

    // 0x1418f8da3: mov r10, rcx
    r10 = v3168;

    // 0x1418f8db4: seta r15b
    r15 = t17;

    // 0x1418f8dc9: or bl, r15b
    rbx = t18;

    // 0x1418f8dcf: seta sil
    rsi = t19;

    // 0x1418f8dee: add dil, r11b
    rdi = t20;

    // 0x1418f8df1: add dil, bl
    rdi = t21;

    // 0x1418f8df4: sub dil, r9b
    rdi = t21;

    // 0x1418f8e01: and r9, rax
    r9 = t22;

    // 0x1418f8e04: movzx eax, dil
    rax = t23;

    // 0x1418f8e08: shl rax, 0x3e
    rax = t24;

    // 0x1418f8e0c: or r9, rax
    r9 = t25;

    // 0x1418f8e0f: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3020;

    // 0x1418f8e13: mov rcx, rdi
    rcx = v3578;

    // 0x1418f8e24: mov rax, rcx
    rax = v3582;

    // 0x1418f8e2a: mov rsi, rax
    rsi = v3593;

    // 0x1418f8e4e: add rax, rsi
    rax = v3598;

    // 0x1418f8e5d: mov rsi, rax
    rsi = v3634;

    // 0x1418f8e63: add rsi, rsi
    rsi = v3654;

    // 0x1418f8e66: lea r8, [rax + rcx]
    r8 = v3650;

    // 0x1418f8e6a: mov rcx, r8
    rcx = v3669;

    // 0x1418f8e6d: sub r8, rsi
    r8 = v3669;

    // 0x1418f8e76: mov rdi, rax
    rdi = v3634;

    // 0x1418f8e7f: mov rdx, rax
    rdx = v3634;

    // 0x1418f8ebb: mov r11, rdi
    r11 = v3806;

    // 0x1418f8ebe: mov r14, qword ptr [rbp - 0x58]
    r14 = v2796;

    // 0x1418f8ec2: mov rcx, qword ptr [r14 + 0x158]
    rcx = v2059;

    // 0x1418f8ed3: mov rdx, rcx
    rdx = v3817;

    // 0x1418f8ed6: mov rdi, rcx
    rdi = v3817;

    // 0x1418f8ed9: xor rdx, rax
    rdx = t26;

    // 0x1418f8edc: imul rdx, rax
    rdx = t27;

    // 0x1418f8ee0: mov rcx, rdx
    rcx = v3832;

    // 0x1418f8ee3: shr rcx, 0x3c
    rcx = t28;

    // 0x1418f8ee7: mov rsi, rdx
    rsi = v3832;

    // 0x1418f8eea: shr rsi, 0x20
    rsi = t29;

    // 0x1418f8eee: shr rsi, cl
    rsi = t30;

    // 0x1418f8ef4: xor rsi, rdx
    rsi = t31;

    // 0x1418f8ef7: imul rsi, rax
    rsi = t32;

    // 0x1418f8f05: mov rdx, rdi
    rdx = v3823;

    // 0x1418f8f08: mov r10, rdi
    r10 = v3823;

    // 0x1418f8f0b: xor rdx, rax
    rdx = t33;

    // 0x1418f8f0e: imul rdx, rax
    rdx = t34;

    // 0x1418f8f12: mov rcx, rdx
    rcx = v3892;

    // 0x1418f8f15: shr rcx, 0x3c
    rcx = t35;

    // 0x1418f8f19: mov r8, rdx
    r8 = v3892;

    // 0x1418f8f1c: shr r8, 0x20
    r8 = t36;

    // 0x1418f8f20: shr r8, cl
    r8 = t37;

    // 0x1418f8f23: xor r8, rdx
    r8 = t38;

    // 0x1418f8f26: imul r8, rax
    r8 = t39;

    // 0x1418f8f2a: xor r8, rsi
    r8 = t40;

    // 0x1418f8f37: xor rdi, r8
    rdi = t41;

    // 0x1418f8f44: mov rdx, r10
    rdx = v3883;

    // 0x1418f8f47: mov rbx, r10
    rbx = v3883;

    // 0x1418f8f4a: xor rdx, rax
    rdx = t42;

    // 0x1418f8f4d: imul rdx, rax
    rdx = t43;

    // 0x1418f8f51: mov rcx, rdx
    rcx = v3961;

    // 0x1418f8f54: shr rcx, 0x3c
    rcx = t44;

    // 0x1418f8f58: mov r8, rdx
    r8 = v3961;

    // 0x1418f8f5b: shr r8, 0x20
    r8 = t45;

    // 0x1418f8f5f: shr r8, cl
    r8 = t46;

    // 0x1418f8f62: xor r8, rdx
    r8 = t47;

    // 0x1418f8f65: imul r8, rax
    r8 = t48;

    // 0x1418f8f69: xor r8, rsi
    r8 = t49;

    // 0x1418f8f76: xor rcx, r8
    rcx = t50;

    // 0x1418f8f80: mov r10, r11
    r10 = v3861;

    // 0x1418f8f83: sub r10, r9
    r10 = t51;

    // 0x1418f8f8d: imul r10, qword ptr [rbp - 0x20]
    r10 = v4030;

    // 0x1418f8f92: add r10, r9
    r10 = t52;

    // 0x1418f8f97: or rcx, rdi
    rcx = t53;

    // 0x1418f8f9a: sete al
    rax = t54;

    // 0x1418f8fa7: mov r8, rbx
    r8 = v3952;

    // 0x1418f8fb1: xor r8, rdi
    r8 = t55;

    // 0x1418f8fb4: imul r8, rdi
    r8 = t56;

    // 0x1418f8fb8: mov rcx, r8
    rcx = v4099;

    // 0x1418f8fbb: shr rcx, 0x3c
    rcx = t57;

    // 0x1418f8fbf: mov r9, r8
    r9 = v4099;

    // 0x1418f8fc2: shr r9, 0x20
    r9 = t58;

    // 0x1418f8fc6: shr r9, cl
    r9 = t59;

    // 0x1418f8fc9: xor r9, r8
    r9 = t60;

    // 0x1418f8fcc: imul r9, rdi
    r9 = t61;

    // 0x1418f8fd0: xor r9, rsi
    r9 = t62;

    // 0x1418f8fe5: sete cl
    rcx = t63;

    // 0x1418f8fe8: and ecx, eax
    rcx = t64;

    // 0x1418f8fea: mov rdx, rcx
    rdx = v4161;

    // 0x1418f8ffb: mov rcx, r11
    rcx = v4170;

    // 0x1418f9012: imul rax, rdx
    rax = t65;

    // 0x1418f9016: mov r9, rdx
    r9 = v4168;

    // 0x1418f9020: add rax, qword ptr [r14 + 0xc0]
    rax = t66;

    // 0x1418f904e: mov r13, qword ptr [rbp - 0x10]
    r13 = v2794;

    // 0x1418f905b: mov rax, qword ptr [rbp - 0x68]
    rax = v2824;

    // 0x1418f9078: mov r8, rbx
    r8 = v3952;

    // 0x1418f907b: xor r8, rax
    r8 = t67;

    // 0x1418f907e: imul r8, rax
    r8 = t68;

    // 0x1418f9082: mov rcx, r8
    rcx = v4328;

    // 0x1418f9085: shr rcx, 0x3c
    rcx = t69;

    // 0x1418f9089: mov r11, r8
    r11 = v4328;

    // 0x1418f908c: shr r11, 0x20
    r11 = t70;

    // 0x1418f9090: shr r11, cl
    r11 = t71;

    // 0x1418f9097: imul rdx, rcx
    rdx = v4309;

    // 0x1418f909f: xor r11, r8
    r11 = t72;

    // 0x1418f90a2: mov rcx, qword ptr [r14 + 0x88]
    rcx = v2058;

    // 0x1418f90b3: mov r15, rcx
    r15 = v4381;

    // 0x1418f90b6: mov rdx, rcx
    rdx = v4381;

    // 0x1418f90b9: xor r15, r8
    r15 = t73;

    // 0x1418f90bc: imul r15, r8
    r15 = t74;

    // 0x1418f90c0: mov rcx, r15
    rcx = v4396;

    // 0x1418f90c3: shr rcx, 0x3c
    rcx = t75;

    // 0x1418f90c7: mov rdi, r15
    rdi = v4396;

    // 0x1418f90ca: shr rdi, 0x20
    rdi = t76;

    // 0x1418f90ce: shr rdi, cl
    rdi = t77;

    // 0x1418f90d1: imul r11, rax
    r11 = t78;

    // 0x1418f90d5: xor r11, rsi
    r11 = t79;

    // 0x1418f90dc: xor rdi, r15
    rdi = t80;

    // 0x1418f90df: imul rdi, r8
    rdi = t81;

    // 0x1418f90ed: mov rsi, rdx
    rsi = v4387;

    // 0x1418f90f0: mov r8, rdx
    r8 = v4387;

    // 0x1418f90f3: xor rsi, rax
    rsi = t82;

    // 0x1418f90f6: imul rsi, rax
    rsi = t83;

    // 0x1418f90fa: mov rcx, rsi
    rcx = v4471;

    // 0x1418f90fd: shr rcx, 0x3c
    rcx = t84;

    // 0x1418f9101: mov r15, rsi
    r15 = v4471;

    // 0x1418f9104: shr r15, 0x20
    r15 = t85;

    // 0x1418f9108: shr r15, cl
    r15 = t86;

    // 0x1418f910b: xor r15, rsi
    r15 = t87;

    // 0x1418f910e: imul r15, rax
    r15 = t88;

    // 0x1418f9112: mov rax, r13
    rax = v4280;

    // 0x1418f912a: add rdx, r11
    rdx = t89;

    // 0x1418f912d: imul rdx, r9
    rdx = t90;

    // 0x1418f9131: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2865;

    // 0x1418f9143: sub r13, rdx
    r13 = t91;

    // 0x1418f9150: imul r13, rax
    r13 = v4561;

    // 0x1418f9154: xor rdi, r15
    rdi = t92;

    // 0x1418f9163: xor rsi, rdi
    rsi = t93;

    // 0x1418f9166: setne al
    rax = t94;

    // 0x1418f9177: mov rax, r8
    rax = v4462;

    // 0x1418f917a: mov r11, r8
    r11 = v4462;

    // 0x1418f917d: xor rax, rdi
    rax = t95;

    // 0x1418f9180: imul rax, rdi
    rax = t96;

    // 0x1418f9184: mov rcx, rax
    rcx = v4635;

    // 0x1418f9187: shr rcx, 0x3c
    rcx = t97;

    // 0x1418f918b: mov r8, rax
    r8 = v4635;

    // 0x1418f918e: shr r8, 0x20
    r8 = t98;

    // 0x1418f9192: shr r8, cl
    r8 = t99;

    // 0x1418f9195: xor r8, rax
    r8 = t100;

    // 0x1418f9198: imul r8, rdi
    r8 = t101;

    // 0x1418f919c: xor r8, r15
    r8 = t102;

    // 0x1418f91ab: xor rax, r8
    rax = t103;

    // 0x1418f91ae: setne cl
    rcx = t104;

    // 0x1418f91b8: or rax, rsi
    rax = t105;

    // 0x1418f91bb: sete sil
    rsi = t106;

    // 0x1418f91c9: mov rdi, r11
    rdi = v4626;

    // 0x1418f91cc: mov rax, r11
    rax = v4626;

    // 0x1418f91d6: xor rdi, r9
    rdi = t107;

    // 0x1418f91d9: imul rdi, r9
    rdi = t108;

    // 0x1418f91dd: mov rcx, rdi
    rcx = v4744;

    // 0x1418f91e0: shr rcx, 0x3c
    rcx = t109;

    // 0x1418f91e4: mov r8, rdi
    r8 = v4744;

    // 0x1418f91e7: shr r8, 0x20
    r8 = t110;

    // 0x1418f91eb: shr r8, cl
    r8 = t111;

    // 0x1418f91ee: mov r11, qword ptr [r14]
    r11 = v2710;

    // 0x1418f91f5: mov r11, qword ptr [r14 + 8]
    r11 = v2048;

    // 0x1418f9200: mov r11, qword ptr [r14 + 0x170]
    r11 = v2049;

    // 0x1418f921c: and sil, bl
    rsi = t112;

    // 0x1418f921f: xor r8, rdi
    r8 = t113;

    // 0x1418f9222: imul r8, r9
    r8 = t114;

    // 0x1418f9226: xor r8, r15
    r8 = t115;

    // 0x1418f923b: setne r9b
    r9 = t116;

    // 0x1418f9246: sete cl
    rcx = t117;

    // 0x1418f9249: mov r9, rcx
    r9 = v4887;

    // 0x1418f9256: mov rdi, rax
    rdi = v4724;

    // 0x1418f9259: xor rdi, r8
    rdi = t118;

    // 0x1418f925c: imul rdi, r8
    rdi = t119;

    // 0x1418f9260: mov rcx, rdi
    rcx = v4902;

    // 0x1418f9263: shr rcx, 0x3c
    rcx = t120;

    // 0x1418f9267: mov rax, rdi
    rax = v4902;

    // 0x1418f926a: shr rax, 0x20
    rax = t121;

    // 0x1418f926e: shr rax, cl
    rax = t122;

    // 0x1418f9271: movzx ecx, sil
    rcx = t123;

    // 0x1418f9275: and r9d, ecx
    r9 = t124;

    // 0x1418f927c: xor rax, rdi
    rax = t125;

    // 0x1418f927f: imul rax, r8
    rax = t126;

    // 0x1418f9283: xor rax, r15
    rax = t127;

    // 0x1418f928a: add r13, rdx
    r13 = t128;

    // 0x1418f928d: sub rax, r13
    rax = t129;

    // 0x1418f929a: add rcx, rax
    rcx = t130;

    // 0x1418f929d: imul rcx, r9
    rcx = t131;

    // 0x1418f92a1: add rcx, r13
    rcx = t132;

    // 0x1418f92a4: mov r10, rcx
    r10 = v5013;

    // 0x1418f92b1: mov r8, qword ptr [rbp - 0x48]
    r8 = v3020;

    // 0x1418f92b5: mov rdx, r8
    rdx = v5025;

    // 0x1418f92b8: xor rdx, rax
    rdx = v5023;

    // 0x1418f92bf: mov rcx, rdx
    rcx = v5036;

    // 0x1418f92c6: mov r15, rdx
    r15 = v5036;

    // 0x1418f92dd: mov rdi, r8
    rdi = v5025;

    // 0x1418f92e0: xor rdi, rsi
    rdi = v5072;

    // 0x1418f92e7: mov rcx, rdi
    rcx = v5083;

    // 0x1418f92ee: mov rdx, rdi
    rdx = v5083;

    // 0x1418f9310: mov rsi, r8
    rsi = v5025;

    // 0x1418f9313: xor rsi, rax
    rsi = v5134;

    // 0x1418f931a: mov rcx, rsi
    rcx = v5145;

    // 0x1418f9321: mov rdi, rsi
    rdi = v5145;

    // 0x1418f9361: sub r14, r10
    r14 = t133;

    // 0x1418f936e: imul r14, rdx
    r14 = v5223;

    // 0x1418f9382: mov rsi, r8
    rsi = v5025;

    // 0x1418f9385: xor rsi, rdx
    rsi = v5257;

    // 0x1418f938c: mov rcx, rsi
    rcx = v5268;

    // 0x1418f9393: mov rdi, rsi
    rdi = v5268;

    // 0x1418f939a: shr rdi, cl
    rdi = v5283;

    // 0x1418f93c7: mov rsi, r8
    rsi = v5025;

    // 0x1418f93ca: xor rsi, rdx
    rsi = v5341;

    // 0x1418f93d1: mov rcx, rsi
    rcx = v5352;

    // 0x1418f93d8: mov r13, rsi
    r13 = v5352;

    // 0x1418f93f9: mov rax, r13
    rax = v5412;

    // 0x1418f93fc: mov rbx, r10
    rbx = v5021;

    // 0x1418f9403: sub rax, r10
    rax = t134;

    // 0x1418f9406: sub rax, r14
    rax = t135;

    // 0x1418f9417: mov r10, r8
    r10 = v5025;

    // 0x1418f941a: xor r10, rsi
    r10 = v5461;

    // 0x1418f9421: mov rcx, r10
    rcx = v5472;

    // 0x1418f9428: mov rdx, r10
    rdx = v5472;

    // 0x1418f943c: add r15, rax
    r15 = t136;

    // 0x1418f9450: mov r11, r8
    r11 = v5025;

    // 0x1418f9453: mov r10, r8
    r10 = v5025;

    // 0x1418f9456: xor r10, rsi
    r10 = v5522;

    // 0x1418f945d: mov rcx, r10
    rcx = v5535;

    // 0x1418f9464: mov rdi, r10
    rdi = v5535;

    // 0x1418f948f: mov r12, r8
    r12 = v5025;

    // 0x1418f9492: xor r12, rdx
    r12 = v5591;

    // 0x1418f9499: mov rcx, r12
    rcx = v5602;

    // 0x1418f94a0: mov rsi, r12
    rsi = v5602;

    // 0x1418f94c5: mov rax, qword ptr [rbp - 0x10]
    rax = v2794;

    // 0x1418f94cc: mov r9, qword ptr [rbp - 0x20]
    r9 = v2957;

    // 0x1418f94d3: lea rsi, [r14 + r15]
    rsi = v5244;

    // 0x1418f94d7: add rsi, rbx
    rsi = t137;

    // 0x1418f94e4: sub r8, rsi
    r8 = t138;

    // 0x1418f94ef: imul r8, rax
    r8 = v5687;

    // 0x1418f9504: mov rdx, r11
    rdx = v5524;

    // 0x1418f9507: mov r10, r11
    r10 = v5524;

    // 0x1418f950a: xor rdx, rbx
    rdx = v5721;

    // 0x1418f9511: mov rcx, rdx
    rcx = v5734;

    // 0x1418f9518: mov rax, rdx
    rax = v5734;

    // 0x1418f9522: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4359;

    // 0x1418f952a: mov r14, qword ptr [rbp - 0x80]
    r14 = v4260;

    // 0x1418f9557: mov r12, rdx
    r12 = v5819;

    // 0x1418f9564: xor r10, rax
    r10 = v5828;

    // 0x1418f956b: mov rcx, r10
    rcx = v5837;

    // 0x1418f9572: mov r14, r10
    r14 = v5837;

    // 0x1418f9586: sub r14, qword ptr [rbp - 0x70]
    r14 = t139;

    // 0x1418f958a: sub r14, qword ptr [rbp - 0x78]
    r14 = t140;

    // 0x1418f958e: sub r14, r15
    r14 = v5892;

    // 0x1418f9591: sub r14, r8
    r14 = t141;

    // 0x1418f959e: add rax, r14
    rax = t142;

    // 0x1418f95a1: add rsi, qword ptr [rbp - 0x60]
    rsi = t143;

    // 0x1418f95a5: add rsi, r8
    rsi = t144;

    // 0x1418f95b2: add rcx, rsi
    rcx = t145;

    // 0x1418f95b9: add rcx, rax
    rcx = v5944;

    // 0x1418f95bc: mov r15, rcx
    r15 = v5956;

    // 0x1418f95cd: mov rax, qword ptr [rbp - 0x40]
    rax = v4429;

    // 0x1418f95d1: sub rbx, rax
    rbx = t146;

    // 0x1418f95d4: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4569;

    // 0x1418f95db: imul rbx, rcx
    rbx = v5981;

    // 0x1418f95df: add rbx, rax
    rbx = t147;

    // 0x1418f95e2: mov rax, qword ptr [rbp - 0x38]
    rax = v4965;

    // 0x1418f95e6: sub rax, rbx
    rax = t148;

    // 0x1418f95f3: add rdx, rax
    rdx = t149;

    // 0x1418f95f6: mov r8, qword ptr [rbp - 0x18]
    r8 = v4936;

    // 0x1418f95fa: imul rdx, r8
    rdx = t150;

    // 0x1418f95fe: lea rax, [rbx + rdx]
    rax = t151;

    // 0x1418f9602: mov rsi, rdx
    rsi = v6025;

    // 0x1418f9613: sub rdx, rax
    rdx = t152;

    // 0x1418f9616: mov rax, qword ptr [rbp - 0x90]
    rax = v5231;

    // 0x1418f961d: imul rdx, rax
    rdx = v6046;

    // 0x1418f9625: sub r13, rbx
    r13 = t153;

    // 0x1418f9628: sub r13, rsi
    r13 = t154;

    // 0x1418f962b: sub r13, rdx
    r13 = t155;

    // 0x1418f9638: add rdx, r13
    rdx = t156;

    // 0x1418f963b: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5383;

    // 0x1418f964a: or rdi, rax
    rdi = v6054;

    // 0x1418f964d: mov rax, qword ptr [rbp - 0x10]
    rax = v2794;

    // 0x1418f9655: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4786;

    // 0x1418f965c: mov rsi, r9
    rsi = v6146;

    // 0x1418f965f: and r9, 0xffffffffffffff00
    r9 = t157;

    // 0x1418f9669: or rax, r9
    rax = t158;

    // 0x1418f9676: imul r9, rax
    r9 = t159;

    // 0x1418f967a: mov r11, qword ptr [rbp - 0x98]
    r11 = v4626;

    // 0x1418f9681: sub rsi, r11
    rsi = t160;

    // 0x1418f9684: mov rax, rcx
    rax = v5989;

    // 0x1418f9687: mov r14, rcx
    r14 = v5989;

    // 0x1418f968a: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4168;

    // 0x1418f9691: or rax, rcx
    rax = t161;

    // 0x1418f9694: or rax, r8
    rax = t162;

    // 0x1418f9697: imul rax, rsi
    rax = t163;

    // 0x1418f969b: sub r9, r11
    r9 = t164;

    // 0x1418f969e: sub r9, rax
    r9 = t165;

    // 0x1418f96a1: imul r9, rdi
    r9 = v6214;

    // 0x1418f96a5: add r9, rax
    r9 = t166;

    // 0x1418f96a8: add r11, r9
    r11 = t167;

    // 0x1418f96ab: sub rsi, r9
    rsi = t168;

    // 0x1418f96ae: neg r9
    r9 = t169;

    // 0x1418f96b1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5695;

    // 0x1418f96b5: imul r9, rdx
    r9 = v6250;

    // 0x1418f96b9: add r11, r9
    r11 = t170;

    // 0x1418f96bc: sub rsi, r9
    rsi = t171;

    // 0x1418f96bf: mov r13, r12
    r13 = v5826;

    // 0x1418f96c6: add rsi, r11
    rsi = v6264;

    // 0x1418f96c9: mov r10, qword ptr [rbp - 0x58]
    r10 = v2796;

    // 0x1418f96d4: mov rax, qword ptr [rbp - 0xb8]
    rax = v4698;

    // 0x1418f96db: or rax, qword ptr [rbp - 0xa8]
    rax = t172;

    // 0x1418f96e2: mov r12, qword ptr [rbp - 0x50]
    r12 = v4609;

    // 0x1418f96e6: or r12, rax
    r12 = t173;

    // 0x1418f96f3: imul rsi, rcx
    rsi = t174;

    // 0x1418f96f7: mov rax, rcx
    rax = v6186;

    // 0x1418f9704: add rcx, rsi
    rcx = t175;

    // 0x1418f9707: imul rcx, r14
    rcx = v6346;

    // 0x1418f970b: or r14, r8
    r14 = t176;

    // 0x1418f970e: or r14, rdi
    r14 = t177;

    // 0x1418f9711: sub rsi, rcx
    rsi = t178;

    // 0x1418f971e: add r11, rsi
    r11 = t179;

    // 0x1418f9721: imul r11, r8
    r11 = t180;

    // 0x1418f9725: sub rsi, r11
    rsi = t181;

    // 0x1418f9732: add r15, rsi
    r15 = t182;

    // 0x1418f9735: imul r15, rdi
    r15 = v6404;

    // 0x1418f9739: or rdi, qword ptr [rbp - 0x68]
    rdi = v6122;

    // 0x1418f973d: mov r8, r12
    r8 = v6329;

    // 0x1418f9740: or r8, rdx
    r8 = t183;

    // 0x1418f9743: or r8, r13
    r8 = v6425;

    // 0x1418f9746: or r8, rdi
    r8 = t184;

    // 0x1418f9757: imul r9, r8
    r9 = t185;

    // 0x1418f9765: add r12, r9
    r12 = t186;

    // 0x1418f9768: imul r12, qword ptr [rbp - 0xf0]
    r12 = t187;

    // 0x1418f9774: or r14, rax
    r14 = t188;

    // 0x1418f9777: mov r9, qword ptr [rbp - 0x48]
    r9 = v3020;

    // 0x1418f977b: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3571;

    // 0x1418f9782: sub r9, r12
    r9 = t189;

    // 0x1418f9785: imul r14, r9
    r14 = t190;

    // 0x1418f9789: add r12, r14
    r12 = t191;

    // 0x1418f978c: mov rax, qword ptr [rbp - 0xe0]
    rax = v4030;

    // 0x1418f9793: sub rax, r14
    rax = t192;

    // 0x1418f9796: sub r9, r14
    r9 = t193;

    // 0x1418f9799: imul rax, rdx
    rax = v6521;

    // 0x1418f979d: mov r8, rdx
    r8 = v6258;

    // 0x1418f97a0: add r12, rax
    r12 = t194;

    // 0x1418f97a3: sub r9, rax
    r9 = t195;

    // 0x1418f97aa: add r9, r12
    r9 = v6543;

    // 0x1418f97be: imul r9, qword ptr [rbp - 0x50]
    r9 = t196;

    // 0x1418f97cd: add r14, r9
    r14 = t197;

    // 0x1418f97d0: imul r14, qword ptr [rbp - 0xf8]
    r14 = t198;

    // 0x1418f97e9: mov rax, qword ptr [rbp - 0x10]
    rax = v2794;

    // 0x1418f97fe: mov r12, qword ptr [rbp - 0x100]
    r12 = v2927;

    // 0x1418f9805: or r12, r14
    r12 = v6630;

    // 0x1418f9808: or r14, rdx
    r14 = v6258;

    // 0x1418f980b: or r14, qword ptr [rbp - 0x18]
    r14 = t199;

    // 0x1418f980f: or r14, r13
    r14 = v6653;

    // 0x1418f9812: or r14, rdi
    r14 = t200;

    // 0x1418f981f: imul rdi, r14
    rdi = t201;

    // 0x1418f982d: add r14, rdi
    r14 = t202;

    // 0x1418f9830: imul r14, qword ptr [rbp - 0xd0]
    r14 = t203;

    // 0x1418f983f: mov rax, qword ptr [rbp - 0xc8]
    rax = v4799;

    // 0x1418f9846: sub rax, r9
    rax = t204;

    // 0x1418f9853: add rdi, rax
    rdi = t205;

    // 0x1418f9856: mov r14, r12
    r14 = v6639;

    // 0x1418f9859: or r14, r13
    r14 = v6280;

    // 0x1418f986d: add rdi, r14
    rdi = v6740;

    // 0x1418f9877: add rbx, qword ptr [rbp - 0x60]
    rbx = t206;

    // 0x1418f987b: add rbx, qword ptr [rbp - 0x20]
    rbx = t207;

    // 0x1418f987f: add rbx, qword ptr [rbp - 0x40]
    rbx = t208;

    // 0x1418f988d: add rdi, rbx
    rdi = t209;

    // 0x1418f9890: add rdi, qword ptr [rbp - 0x38]
    rdi = v6793;

    // 0x1418f989b: sub rsi, r15
    rsi = t210;

    // 0x1418f98a8: add rdx, rsi
    rdx = t211;

    // 0x1418f98ab: imul rdx, r8
    rdx = v6830;

    // 0x1418f98af: sub rsi, rdx
    rsi = t212;

    // 0x1418f98bc: add rdi, rsi
    rdi = t213;

    // 0x1418f98c3: add rcx, qword ptr [rbp - 0xe8]
    rcx = t214;

    // 0x1418f98ca: add rcx, r11
    rcx = t215;

    // 0x1418f98cd: add rcx, r15
    rcx = t216;

    // 0x1418f98d0: add rcx, rdx
    rcx = t217;

    // 0x1418f98d3: add rcx, rdi
    rcx = v6888;

    // 0x1418f98e0: add rdx, rcx
    rdx = t218;

    // 0x1418f98e3: add rdx, qword ptr [rbp - 0x30]
    rdx = t219;

    // 0x1418f98e7: mov r12, r10
    r12 = v6294;

    // 0x1418f98f1: pop rbp
    rbp = v2057;

    // 0x1403f2004: mov rsp, r12
    rsp = v6922;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6286;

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
    r14 = v6473;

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
    rax = v6563;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6598;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6690;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6748;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f2014: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t220;
    *(uint8_t*)0x7fff001fee4e = t221;
    *(uint8_t*)0x7fff001fee4d = t222;
    *(uint8_t*)0x7fff001fee4c = t223;
    *(uint8_t*)0x7fff001fee4b = t224;
    *(uint8_t*)0x7fff001fee4a = t225;
    *(uint8_t*)0x7fff001fee49 = t226;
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
    *(uint8_t*)0x7fff001fee77 = t227;
    *(uint8_t*)0x7fff001fee76 = t228;
    *(uint8_t*)0x7fff001fee75 = t229;
    *(uint8_t*)0x7fff001fee74 = t230;
    *(uint8_t*)0x7fff001fee73 = t231;
    *(uint8_t*)0x7fff001fee72 = t232;
    *(uint8_t*)0x7fff001fee71 = t233;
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
    *(uint8_t*)0x7fff001fee97 = t234;
    *(uint8_t*)0x7fff001fee96 = t235;
    *(uint8_t*)0x7fff001fee95 = t236;
    *(uint8_t*)0x7fff001fee94 = t237;
    *(uint8_t*)0x7fff001fee93 = t238;
    *(uint8_t*)0x7fff001fee92 = t239;
    *(uint8_t*)0x7fff001fee91 = t240;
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
    *(uint8_t*)0x7fff001feecf = t241;
    *(uint8_t*)0x7fff001feece = t242;
    *(uint8_t*)0x7fff001feecd = t243;
    *(uint8_t*)0x7fff001feecc = t244;
    *(uint8_t*)0x7fff001feecb = t245;
    *(uint8_t*)0x7fff001feeca = t246;
    *(uint8_t*)0x7fff001feec9 = t247;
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
    *(uint8_t*)0x7fff001fee27 = t248;
    *(uint8_t*)0x7fff001fee26 = t249;
    *(uint8_t*)0x7fff001fee25 = t250;
    *(uint8_t*)0x7fff001fee24 = t251;
    *(uint8_t*)0x7fff001fee23 = t252;
    *(uint8_t*)0x7fff001fee22 = t253;
    *(uint8_t*)0x7fff001fee21 = t254;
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
    *(uint8_t*)0x7fff001fef2f = t255;
    *(uint8_t*)0x7fff001fef2e = t256;
    *(uint8_t*)0x7fff001fef2d = t257;
    *(uint8_t*)0x7fff001fef2c = t258;
    *(uint8_t*)0x7fff001fef2b = t259;
    *(uint8_t*)0x7fff001fef2a = t260;
    *(uint8_t*)0x7fff001fef29 = t261;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t262;
    *(uint8_t*)0x7fff001fef3e = t263;
    *(uint8_t*)0x7fff001fef3d = t264;
    *(uint8_t*)0x7fff001fef3c = t265;
    *(uint8_t*)0x7fff001fef3b = t266;
    *(uint8_t*)0x7fff001fef3a = t267;
    *(uint8_t*)0x7fff001fef39 = t268;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t269;
    *(uint8_t*)0x7fff001fef46 = t270;
    *(uint8_t*)0x7fff001fef45 = t271;
    *(uint8_t*)0x7fff001fef44 = t272;
    *(uint8_t*)0x7fff001fef43 = t273;
    *(uint8_t*)0x7fff001fef42 = t274;
    *(uint8_t*)0x7fff001fef41 = t275;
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
    *(uint8_t*)0x7fff001fef67 = t276;
    *(uint8_t*)0x7fff001fef66 = t277;
    *(uint8_t*)0x7fff001fef65 = t278;
    *(uint8_t*)0x7fff001fef64 = t279;
    *(uint8_t*)0x7fff001fef63 = t280;
    *(uint8_t*)0x7fff001fef62 = t281;
    *(uint8_t*)0x7fff001fef61 = t282;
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
    *(uint8_t*)0x7fff001fef97 = t283;
    *(uint8_t*)0x7fff001fef96 = t284;
    *(uint8_t*)0x7fff001fef95 = t285;
    *(uint8_t*)0x7fff001fef94 = t286;
    *(uint8_t*)0x7fff001fef93 = t287;
    *(uint8_t*)0x7fff001fef92 = t288;
    *(uint8_t*)0x7fff001fef91 = t289;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t290;
    *(uint8_t*)0x7fff001fef9e = t291;
    *(uint8_t*)0x7fff001fef9d = t292;
    *(uint8_t*)0x7fff001fef9c = t293;
    *(uint8_t*)0x7fff001fef9b = t294;
    *(uint8_t*)0x7fff001fef9a = t295;
    *(uint8_t*)0x7fff001fef99 = t296;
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
    *(uint8_t*)0x7fff001fefb7 = t297;
    *(uint8_t*)0x7fff001fefb6 = t298;
    *(uint8_t*)0x7fff001fefb5 = t299;
    *(uint8_t*)0x7fff001fefb4 = t300;
    *(uint8_t*)0x7fff001fefb3 = t301;
    *(uint8_t*)0x7fff001fefb2 = t302;
    *(uint8_t*)0x7fff001fefb1 = t303;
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

    // 0x1404755e4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f39a4f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f39a60: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1418f8bd8: push rbp
    *(uint8_t*)0x7fff001fee37 = t276;
    *(uint8_t*)0x7fff001fee36 = t277;
    *(uint8_t*)0x7fff001fee35 = t278;
    *(uint8_t*)0x7fff001fee34 = t279;
    *(uint8_t*)0x7fff001fee33 = t280;
    *(uint8_t*)0x7fff001fee32 = t281;
    *(uint8_t*)0x7fff001fee31 = t282;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1418f8c0f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x78ce376a98797fd5;

    // 0x1418f8c16: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2824;

    // 0x1418f8c26: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x78ce376a98797fd6;

    // 0x1418f8c29: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0xd9;
    *(uint8_t*)0x7fff001fee26 = 0xed;
    *(uint8_t*)0x7fff001fee25 = 0x2;
    *(uint8_t*)0x7fff001fee24 = 0x91;
    *(uint8_t*)0x7fff001fee23 = 0x9b;
    *(uint8_t*)0x7fff001fee22 = 0x6b;
    *(uint8_t*)0x7fff001fee21 = 0x42;
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x1418f8c31: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2865;

    // 0x1418f8c5f: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x183b371822e5d301;

    // 0x1418f8c66: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2927;

    // 0x1418f8c79: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x183b371822e5d302;

    // 0x1418f8c83: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2957;

    // 0x1418f8cab: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2796;

    // 0x1418f8ccd: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3020;

    // 0x1418f8ce2: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t304;
    *(uint8_t*)0x7fff001fed3e = t305;
    *(uint8_t*)0x7fff001fed3d = t306;
    *(uint8_t*)0x7fff001fed3c = t307;
    *(uint8_t*)0x7fff001fed3b = t308;
    *(uint8_t*)0x7fff001fed3a = t309;
    *(uint8_t*)0x7fff001fed39 = t310;
    *(uint64_t*)0x7fff001fed38 = v3030;

    // 0x1418f8cfa: mov r9d, r10d
    *(bytes<0>*)<sym> = t311;

    // 0x1418f8cfd: and r9d, r11d
    *(bytes<0>*)<sym> = t312;

    // 0x1418f8d36: add r10d, ecx
    *(bytes<0>*)<sym> = t311;

    // 0x1418f8d4f: and r13d, r11d
    *(bytes<0>*)<sym> = t313;

    // 0x1418f8d52: and r10d, r11d
    *(bytes<0>*)<sym> = t313;

    // 0x1418f8d63: lea eax, [r14 + r15]
    *(bytes<0>*)<sym> = t314;

    // 0x1418f8d67: and r15d, r11d
    *(bytes<0>*)<sym> = t315;

    // 0x1418f8d6c: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418f8d75: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418f8d81: and r13d, r11d
    *(bytes<0>*)<sym> = t316;

    // 0x1418f8d8b: and esi, r11d
    *(bytes<0>*)<sym> = t316;

    // 0x1418f8d95: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t317;
    *(uint8_t*)0x7fff001fed46 = t318;
    *(uint8_t*)0x7fff001fed45 = t319;
    *(uint8_t*)0x7fff001fed44 = t320;
    *(uint8_t*)0x7fff001fed43 = t321;
    *(uint8_t*)0x7fff001fed42 = t322;
    *(uint8_t*)0x7fff001fed41 = t323;
    *(uint64_t*)0x7fff001fed40 = v3186;

    // 0x1418f8db1: cmp r15d, r13d
    *(bytes<0>*)<sym> = t324;

    // 0x1418f8dbb: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418f8dcc: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418f8ddc: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418f8e04: movzx eax, dil
    *(bytes<0>*)<sym> = t325;
    *(bytes<0>*)<sym> = t326;

    // 0x1418f8ea0: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418f8ea9: cmp rcx, rdx
    *(bytes<0>*)<sym> = v3722;

    // 0x1418f8f79: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t327;
    *(uint8_t*)0x7fff001fed5e = t328;
    *(uint8_t*)0x7fff001fed5d = t329;
    *(uint8_t*)0x7fff001fed5c = t330;
    *(uint8_t*)0x7fff001fed5b = t331;
    *(uint8_t*)0x7fff001fed5a = t332;
    *(uint8_t*)0x7fff001fed59 = t333;
    *(uint64_t*)0x7fff001fed58 = v3571;

    // 0x1418f8f86: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t334;
    *(uint8_t*)0x7fff001fed56 = t335;
    *(uint8_t*)0x7fff001fed55 = t336;
    *(uint8_t*)0x7fff001fed54 = t337;
    *(uint8_t*)0x7fff001fed53 = t338;
    *(uint8_t*)0x7fff001fed52 = t339;
    *(uint8_t*)0x7fff001fed51 = t340;
    *(uint64_t*)0x7fff001fed50 = v4030;

    // 0x1418f8faa: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t341;
    *(uint8_t*)0x7fff001fed66 = t342;
    *(uint8_t*)0x7fff001fed65 = t343;
    *(uint8_t*)0x7fff001fed64 = t344;
    *(uint8_t*)0x7fff001fed63 = t345;
    *(uint8_t*)0x7fff001fed62 = t346;
    *(uint8_t*)0x7fff001fed61 = t347;
    *(uint64_t*)0x7fff001fed60 = v3952;

    // 0x1418f8fdd: cmp r9, rcx
    *(bytes<0>*)<sym> = t348;

    // 0x1418f8fe8: and ecx, eax
    *(bytes<0>*)<sym> = t349;

    // 0x1418f9019: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t350;
    *(uint8_t*)0x7fff001fed76 = t351;
    *(uint8_t*)0x7fff001fed75 = t352;
    *(uint8_t*)0x7fff001fed74 = t353;
    *(uint8_t*)0x7fff001fed73 = t354;
    *(uint8_t*)0x7fff001fed72 = t355;
    *(uint8_t*)0x7fff001fed71 = t356;
    *(uint64_t*)0x7fff001fed70 = v4168;

    // 0x1418f9027: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t357;
    *(uint8_t*)0x7fff001fed4e = t358;
    *(uint8_t*)0x7fff001fed4d = t359;
    *(uint8_t*)0x7fff001fed4c = t360;
    *(uint8_t*)0x7fff001fed4b = t361;
    *(uint8_t*)0x7fff001fed4a = t362;
    *(uint8_t*)0x7fff001fed49 = t363;
    *(uint64_t*)0x7fff001fed48 = v4211;

    // 0x1418f9032: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x58;

    // 0x1418f9040: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
    *(uint64_t*)0x7fff001fedb0 = v4260;

    // 0x1418f9052: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3b15f63fa1f2b566;

    // 0x1418f909b: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4359;

    // 0x1418f90d8: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t364;
    *(uint8_t*)0x7fff001fedf6 = t365;
    *(uint8_t*)0x7fff001fedf5 = t366;
    *(uint8_t*)0x7fff001fedf4 = t367;
    *(uint8_t*)0x7fff001fedf3 = t368;
    *(uint8_t*)0x7fff001fedf2 = t369;
    *(uint8_t*)0x7fff001fedf1 = t370;
    *(uint64_t*)0x7fff001fedf0 = v4429;

    // 0x1418f911d: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x70;

    // 0x1418f9149: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4569;

    // 0x1418f9169: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4609;

    // 0x1418f91b1: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4698;

    // 0x1418f91cf: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t371;
    *(uint8_t*)0x7fff001fed9e = t372;
    *(uint8_t*)0x7fff001fed9d = t373;
    *(uint8_t*)0x7fff001fed9c = t374;
    *(uint8_t*)0x7fff001fed9b = t375;
    *(uint8_t*)0x7fff001fed9a = t376;
    *(uint8_t*)0x7fff001fed99 = t377;
    *(uint64_t*)0x7fff001fed98 = v4626;

    // 0x1418f91f1: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0xe4;
    *(uint8_t*)0x7fff001fedd6 = 0xee;
    *(uint8_t*)0x7fff001fedd5 = 0xc1;
    *(uint8_t*)0x7fff001fedd4 = 0xa4;
    *(uint8_t*)0x7fff001fedd3 = 0x1a;
    *(uint8_t*)0x7fff001fedd2 = 0x4a;
    *(uint8_t*)0x7fff001fedd1 = 0xb6;
    *(uint64_t*)0x7fff001fedd0 = v4773;

    // 0x1418f91f9: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t378;
    *(uint8_t*)0x7fff001fed96 = t379;
    *(uint8_t*)0x7fff001fed95 = t380;
    *(uint8_t*)0x7fff001fed94 = t381;
    *(uint8_t*)0x7fff001fed93 = t382;
    *(uint8_t*)0x7fff001fed92 = t383;
    *(uint8_t*)0x7fff001fed91 = t384;
    *(uint64_t*)0x7fff001fed90 = v4786;

    // 0x1418f9207: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t385;
    *(uint8_t*)0x7fff001fed6e = t386;
    *(uint8_t*)0x7fff001fed6d = t387;
    *(uint8_t*)0x7fff001fed6c = t388;
    *(uint8_t*)0x7fff001fed6b = t389;
    *(uint8_t*)0x7fff001fed6a = t390;
    *(uint8_t*)0x7fff001fed69 = t391;
    *(uint64_t*)0x7fff001fed68 = v4799;

    // 0x1418f9218: mov qword ptr [rcx + r12], r10
    *(uint8_t*)0x7fff001ff00f = t392;
    *(uint8_t*)0x7fff001ff00e = t393;
    *(uint8_t*)0x7fff001ff00d = t394;
    *(uint8_t*)0x7fff001ff00c = t395;
    *(uint8_t*)0x7fff001ff00b = t396;
    *(uint8_t*)0x7fff001ff00a = t397;
    *(uint8_t*)0x7fff001ff009 = t398;
    *(uint64_t*)0x7fff001ff008 = v4053;

    // 0x1418f9238: cmp r8, rdi
    *(bytes<0>*)<sym> = t399;

    // 0x1418f923f: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4874;

    // 0x1418f9271: movzx ecx, sil
    *(bytes<0>*)<sym> = t400;
    *(bytes<0>*)<sym> = t401;

    // 0x1418f9275: and r9d, ecx
    *(bytes<0>*)<sym> = t402;

    // 0x1418f9278: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t403;
    *(uint8_t*)0x7fff001fee1e = t404;
    *(uint8_t*)0x7fff001fee1d = t405;
    *(uint8_t*)0x7fff001fee1c = t406;
    *(uint8_t*)0x7fff001fee1b = t407;
    *(uint8_t*)0x7fff001fee1a = t408;
    *(uint8_t*)0x7fff001fee19 = t409;
    *(uint64_t*)0x7fff001fee18 = v4936;

    // 0x1418f9286: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t410;
    *(uint8_t*)0x7fff001fedfe = t411;
    *(uint8_t*)0x7fff001fedfd = t412;
    *(uint8_t*)0x7fff001fedfc = t413;
    *(uint8_t*)0x7fff001fedfb = t414;
    *(uint8_t*)0x7fff001fedfa = t415;
    *(uint8_t*)0x7fff001fedf9 = t416;
    *(uint64_t*)0x7fff001fedf8 = v4965;

    // 0x1418f9367: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5231;

    // 0x1418f93b6: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd84f737e422317f1;

    // 0x1418f93e8: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5383;

    // 0x1418f93ff: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t417;
    *(uint8_t*)0x7fff001fedc6 = t418;
    *(uint8_t*)0x7fff001fedc5 = t419;
    *(uint8_t*)0x7fff001fedc4 = t420;
    *(uint8_t*)0x7fff001fedc3 = t421;
    *(uint8_t*)0x7fff001fedc2 = t422;
    *(uint8_t*)0x7fff001fedc1 = t423;
    *(uint64_t*)0x7fff001fedc0 = v5021;

    // 0x1418f9409: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t424;
    *(uint8_t*)0x7fff001fedbe = t425;
    *(uint8_t*)0x7fff001fedbd = t426;
    *(uint8_t*)0x7fff001fedbc = t427;
    *(uint8_t*)0x7fff001fedbb = t428;
    *(uint8_t*)0x7fff001fedba = t429;
    *(uint8_t*)0x7fff001fedb9 = t430;
    *(uint64_t*)0x7fff001fedb8 = v5244;

    // 0x1418f94eb: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5695;

    // 0x1418f952e: mov byte ptr [rcx + r14], r11b
    *(uint8_t*)0x7fff001fed28 = 0x70;

    // 0x1418f954b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x13223f20be920835;

    // 0x1418f95bf: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t431;
    *(uint8_t*)0x7fff001fee06 = t432;
    *(uint8_t*)0x7fff001fee05 = t433;
    *(uint8_t*)0x7fff001fee04 = t434;
    *(uint8_t*)0x7fff001fee03 = t435;
    *(uint8_t*)0x7fff001fee02 = t436;
    *(uint8_t*)0x7fff001fee01 = t437;
    *(uint64_t*)0x7fff001fee00 = v5956;

    // 0x1418f9605: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t438;
    *(uint8_t*)0x7fff001fee16 = t439;
    *(uint8_t*)0x7fff001fee15 = t440;
    *(uint8_t*)0x7fff001fee14 = t441;
    *(uint8_t*)0x7fff001fee13 = t442;
    *(uint8_t*)0x7fff001fee12 = t443;
    *(uint8_t*)0x7fff001fee11 = t444;
    *(uint64_t*)0x7fff001fee10 = v6025;

    // 0x1418f9621: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t445;
    *(uint8_t*)0x7fff001fedf6 = t446;
    *(uint8_t*)0x7fff001fedf5 = t447;
    *(uint8_t*)0x7fff001fedf4 = t448;
    *(uint8_t*)0x7fff001fedf3 = t449;
    *(uint8_t*)0x7fff001fedf2 = t450;
    *(uint8_t*)0x7fff001fedf1 = t451;
    *(uint64_t*)0x7fff001fedf0 = v6056;

    // 0x1418f9646: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6107;

    // 0x1418f96cd: mov qword ptr [r10], r15
    *(uint8_t*)0x7fff001fee47 = t452;
    *(uint8_t*)0x7fff001fee46 = t453;
    *(uint8_t*)0x7fff001fee45 = t454;
    *(uint8_t*)0x7fff001fee44 = t455;
    *(uint8_t*)0x7fff001fee43 = t456;
    *(uint8_t*)0x7fff001fee42 = t457;
    *(uint8_t*)0x7fff001fee41 = t458;
    *(uint64_t*)0x7fff001fee40 = v5964;

    // 0x1418f96d0: mov qword ptr [r10 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t459;
    *(uint8_t*)0x7fff001fee4e = t460;
    *(uint8_t*)0x7fff001fee4d = t461;
    *(uint8_t*)0x7fff001fee4c = t462;
    *(uint8_t*)0x7fff001fee4b = t463;
    *(uint8_t*)0x7fff001fee4a = t464;
    *(uint8_t*)0x7fff001fee49 = t465;
    *(uint64_t*)0x7fff001fee48 = v6286;

    // 0x1418f9749: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t466;
    *(uint8_t*)0x7fff001fede6 = t467;
    *(uint8_t*)0x7fff001fede5 = t468;
    *(uint8_t*)0x7fff001fede4 = t469;
    *(uint8_t*)0x7fff001fede3 = t470;
    *(uint8_t*)0x7fff001fede2 = t471;
    *(uint8_t*)0x7fff001fede1 = t472;
    *(uint64_t*)0x7fff001fede0 = v6439;

    // 0x1418f9770: mov qword ptr [r10 + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t473;
    *(uint8_t*)0x7fff001fee96 = t474;
    *(uint8_t*)0x7fff001fee95 = t475;
    *(uint8_t*)0x7fff001fee94 = t476;
    *(uint8_t*)0x7fff001fee93 = t477;
    *(uint8_t*)0x7fff001fee92 = t478;
    *(uint8_t*)0x7fff001fee91 = t479;
    *(uint64_t*)0x7fff001fee90 = v6473;

    // 0x1418f97ad: mov qword ptr [r10 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t480;
    *(uint8_t*)0x7fff001fef36 = t481;
    *(uint8_t*)0x7fff001fef35 = t482;
    *(uint8_t*)0x7fff001fef34 = t483;
    *(uint8_t*)0x7fff001fef33 = t484;
    *(uint8_t*)0x7fff001fef32 = t485;
    *(uint8_t*)0x7fff001fef31 = t486;
    *(uint64_t*)0x7fff001fef30 = v6563;

    // 0x1418f97d8: mov qword ptr [r10 + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t487;
    *(uint8_t*)0x7fff001fef46 = t488;
    *(uint8_t*)0x7fff001fef45 = t489;
    *(uint8_t*)0x7fff001fef44 = t490;
    *(uint8_t*)0x7fff001fef43 = t491;
    *(uint8_t*)0x7fff001fef42 = t492;
    *(uint8_t*)0x7fff001fef41 = t493;
    *(uint64_t*)0x7fff001fef40 = v6598;

    // 0x1418f9838: mov qword ptr [r10 + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t494;
    *(uint8_t*)0x7fff001fef9e = t495;
    *(uint8_t*)0x7fff001fef9d = t496;
    *(uint8_t*)0x7fff001fef9c = t497;
    *(uint8_t*)0x7fff001fef9b = t498;
    *(uint8_t*)0x7fff001fef9a = t499;
    *(uint8_t*)0x7fff001fef99 = t500;
    *(uint64_t*)0x7fff001fef98 = v6690;

    // 0x1418f9870: mov qword ptr [r10 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xc0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6748;

    // 0x1418f9894: mov qword ptr [r10 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t501;
    *(uint8_t*)0x7fff001fefde = t502;
    *(uint8_t*)0x7fff001fefdd = t503;
    *(uint8_t*)0x7fff001fefdc = t504;
    *(uint8_t*)0x7fff001fefdb = t505;
    *(uint8_t*)0x7fff001fefda = t506;
    *(uint8_t*)0x7fff001fefd9 = t507;
    *(uint64_t*)0x7fff001fefd8 = v6801;

    // 0x1403f2007: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x20;
    *(uint64_t*)0x7fff001fee38 = 0x1403f200c;

    // 0x1403f2014: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x20;
    *(uint64_t*)0x7fff001feff8 = 0x1403f2018;

    // 0xeb884b3eae5354f6: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t508;
    *(uint8_t*)0xeb884b3eae5354f6 = t508;

    // 0xeb884b3eae5354f8: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t509;
    *(uint8_t*)0xeb884b3eae5354f6 = t509;

    // 0xeb884b3eae5354fa: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t510;
    *(uint8_t*)0xeb884b3eae5354f6 = t510;

    // 0xeb884b3eae5354fc: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t511;
    *(uint8_t*)0xeb884b3eae5354f6 = t511;

    // 0xeb884b3eae5354fe: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t512;
    *(uint8_t*)0xeb884b3eae5354f6 = t512;

    // 0xeb884b3eae535500: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t513;
    *(uint8_t*)0xeb884b3eae5354f6 = t513;

    // 0xeb884b3eae535502: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t514;
    *(uint8_t*)0xeb884b3eae5354f6 = t514;

    // 0xeb884b3eae535504: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t515;
    *(uint8_t*)0xeb884b3eae5354f6 = t515;

    // 0xeb884b3eae535506: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t516;
    *(uint8_t*)0xeb884b3eae5354f6 = t516;

    // 0xeb884b3eae535508: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t517;
    *(uint8_t*)0xeb884b3eae5354f6 = t517;

    // 0xeb884b3eae53550a: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t518;
    *(uint8_t*)0xeb884b3eae5354f6 = t518;

    // 0xeb884b3eae53550c: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t519;
    *(uint8_t*)0xeb884b3eae5354f6 = t519;

    // 0xeb884b3eae53550e: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t520;
    *(uint8_t*)0xeb884b3eae5354f6 = t520;

    // 0xeb884b3eae535510: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t521;
    *(uint8_t*)0xeb884b3eae5354f6 = t521;

    // 0xeb884b3eae535512: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t522;
    *(uint8_t*)0xeb884b3eae5354f6 = t522;

    // 0xeb884b3eae535514: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t523;
    *(uint8_t*)0xeb884b3eae5354f6 = t523;

    // 0xeb884b3eae535516: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t524;
    *(uint8_t*)0xeb884b3eae5354f6 = t524;

    // 0xeb884b3eae535518: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t525;
    *(uint8_t*)0xeb884b3eae5354f6 = t525;

    // 0xeb884b3eae53551a: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t526;
    *(uint8_t*)0xeb884b3eae5354f6 = t526;

    // 0xeb884b3eae53551c: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t527;
    *(uint8_t*)0xeb884b3eae5354f6 = t527;

    // 0xeb884b3eae53551e: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t528;
    *(uint8_t*)0xeb884b3eae5354f6 = t528;

    // 0xeb884b3eae535520: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t529;
    *(uint8_t*)0xeb884b3eae5354f6 = t529;

    // 0xeb884b3eae535522: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t530;
    *(uint8_t*)0xeb884b3eae5354f6 = t530;

    // 0xeb884b3eae535524: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t531;
    *(uint8_t*)0xeb884b3eae5354f6 = t531;

    // 0xeb884b3eae535526: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t532;
    *(uint8_t*)0xeb884b3eae5354f6 = t532;

    // 0xeb884b3eae535528: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t533;
    *(uint8_t*)0xeb884b3eae5354f6 = t533;

    // 0xeb884b3eae53552a: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t534;
    *(uint8_t*)0xeb884b3eae5354f6 = t534;

    // 0xeb884b3eae53552c: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t535;
    *(uint8_t*)0xeb884b3eae5354f6 = t535;

    // 0xeb884b3eae53552e: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t536;
    *(uint8_t*)0xeb884b3eae5354f6 = t536;

    // 0xeb884b3eae535530: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t537;
    *(uint8_t*)0xeb884b3eae5354f6 = t537;

    // 0xeb884b3eae535532: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t538;
    *(uint8_t*)0xeb884b3eae5354f6 = t538;

    // 0xeb884b3eae535534: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t539;
    *(uint8_t*)0xeb884b3eae5354f6 = t539;

    // 0xeb884b3eae535536: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t540;
    *(uint8_t*)0xeb884b3eae5354f6 = t540;

    // 0xeb884b3eae535538: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t541;
    *(uint8_t*)0xeb884b3eae5354f6 = t541;

    // 0xeb884b3eae53553a: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t542;
    *(uint8_t*)0xeb884b3eae5354f6 = t542;

    // 0xeb884b3eae53553c: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t543;
    *(uint8_t*)0xeb884b3eae5354f6 = t543;

    // 0xeb884b3eae53553e: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t544;
    *(uint8_t*)0xeb884b3eae5354f6 = t544;

    // 0xeb884b3eae535540: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t545;
    *(uint8_t*)0xeb884b3eae5354f6 = t545;

    // 0xeb884b3eae535542: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t546;
    *(uint8_t*)0xeb884b3eae5354f6 = t546;

    // 0xeb884b3eae535544: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t547;
    *(uint8_t*)0xeb884b3eae5354f6 = t547;

    // 0xeb884b3eae535546: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t548;
    *(uint8_t*)0xeb884b3eae5354f6 = t548;

    // 0xeb884b3eae535548: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t549;
    *(uint8_t*)0xeb884b3eae5354f6 = t549;

    // 0xeb884b3eae53554a: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t550;
    *(uint8_t*)0xeb884b3eae5354f6 = t550;
```
