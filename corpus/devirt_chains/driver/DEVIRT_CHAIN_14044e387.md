# Devirtualized pseudocode — chain driver_14044e387

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044e387` |
| seed | `0x6e1092882cc1deb4` |
| insns_emulated | `3497` |
| expected_insns | `841` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1444` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 803 |
| raw mem_writes | 6191 |
| stmts after lifting | 1890 |
| constant-only writes before fold | 991 |
| constant-only writes after fold  | 991 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 465 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1446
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
   t52 = (v4010 | v3941)
   t53 = concat(0x0, ((v4073 == 1) ? 0x1 : 0x0))
   t54 = (v4079 ^ v4077)
   t55 = (v4092 * v4077)
   t56 = (v4103 >> 0x3c)
   t57 = (v4112 >> 0x20)
   t58 = (v4114 >> (zext<64>(extract<7:0>(v4105)) & 0x3f))
   t59 = (v4121 ^ v4099)
   t60 = (v4128 * v4077)
   t61 = (v4135 ^ v3875)
   t62 = concat(0x0, ((v4154 == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v4160)
   t64 = (v4192 * v4168)
   t65 = (v4194 + v2390)
   t66 = (v4319 ^ v4317)
   t67 = (v4321 * v4317)
   t68 = (v4332 >> 0x3c)
   t69 = (v4341 >> 0x20)
   t70 = (v4343 >> (zext<64>(extract<7:0>(v4334)) & 0x3f))
   t71 = (v4350 ^ v4328)
   t72 = (v4385 ^ v4383)
   t73 = (v4389 * v4383)
   t74 = (v4400 >> 0x3c)
   t75 = (v4409 >> 0x20)
   t76 = (v4411 >> (zext<64>(extract<7:0>(v4402)) & 0x3f))
   t77 = (v4374 * v4317)
   t78 = (v4425 ^ v3875)
   t79 = (v4418 ^ v4396)
   t80 = (v4447 * v4383)
   t81 = (v4460 ^ v4458)
   t82 = (v4464 * v4458)
   t83 = (v4475 >> 0x3c)
   t84 = (v4484 >> 0x20)
   t85 = (v4486 >> (zext<64>(extract<7:0>(v4477)) & 0x3f))
   t86 = (v4493 ^ v4471)
   t87 = (v4500 * v4458)
   t88 = (v4534 + v4429)
   t89 = (v4536 * v4198)
   t90 = (v4559 - v4544)
   t91 = (v4454 ^ v4507)
   t92 = (v4593 ^ v4586)
   t93 = concat(0x0, ((v4607 == 0) ? 0x1 : 0x0))
   t94 = (v4624 ^ v4622)
   t95 = (v4628 * v4622)
   t96 = (v4639 >> 0x3c)
   t97 = (v4648 >> 0x20)
   t98 = (v4650 >> (zext<64>(extract<7:0>(v4641)) & 0x3f))
   t99 = (v4657 ^ v4635)
  t100 = (v4664 * v4622)
  t101 = (v4671 ^ v4507)
  t102 = (v4682 ^ v4675)
  t103 = concat(0x0, ((v4696 == 0) ? 0x1 : 0x0))
  t104 = (v4691 | v4602)
  t105 = concat(extract<63:8>(v4602), ((v4716 == 1) ? 0x1 : 0x0))
  t106 = (v4722 ^ v4720)
  t107 = (v4737 * v4720)
  t108 = (v4748 >> 0x3c)
  t109 = (v4757 >> 0x20)
  t110 = (v4759 >> (zext<64>(extract<7:0>(v4750)) & 0x3f))
  t111 = concat(extract<63:8>(v4602), 0x0)
  t112 = (v4766 ^ v4744)
  t113 = (v4832 * v4720)
  t114 = (v4839 ^ v4507)
  t115 = concat(0x0, ((v4872 == 0) ? 0x1 : 0x0))
  t116 = concat(0x0, ((v4872 == 1) ? 0x1 : 0x0))
  t117 = (v4893 ^ v4891)
  t118 = (v4895 * v4891)
  t119 = (v4906 >> 0x3c)
  t120 = (v4915 >> 0x20)
  t121 = (v4917 >> (zext<64>(extract<7:0>(v4908)) & 0x3f))
  t122 = (v4924 ^ v4902)
  t123 = (v4951 * v4891)
  t124 = (v4958 ^ v4507)
  t125 = (v4962 - v4980)
  t126 = (v4996 + v4988)
  t127 = (v5218 - v5018)
  t128 = (v5416 - v5018)
  t129 = (v5498 + v5439)
  t130 = (v5682 - v5674)
  t131 = (v5874 - v5018)
  t132 = (v5913 + v5905)
  t133 = (v5674 + v4773)
  t134 = (v5939 + v5931)
  t135 = (v5974 - v5976)
  t136 = (v6000 - v5992)
  t137 = (v6010 + v6002)
  t138 = (v6041 - v6026)
  t139 = (v5409 - v5992)
  t140 = (v6092 + v6084)
  t141 = (v6143 & 0xffffffffffffff00)
  t142 = (v6154 | v6147)
  t143 = (v6163 * v6156)
  t144 = (v6145 - v6169)
  t145 = (v6192 * v6171)
  t146 = (v6165 - v6169)
  t147 = (v6203 - v6199)
  t148 = (v6169 + v6223)
  t149 = (v6171 - v6223)
  t150 = -(v6223)
  t151 = (v6315 | v4874)
  t152 = (v6324 | v6317)
  t153 = (v6333 * v6183)
  t154 = (v6341 + v6335)
  t155 = (v6377 + v6369)
  t156 = (v6399 + v6391)
  t157 = (v6429 | v6413)
  t158 = (v6454 * v6436)
  t159 = (v6460 + v6456)
  t160 = (v6462 * v3186)
  t161 = -(v6494)
  t162 = (v6485 * v6496)
  t163 = (v6494 + v6504)
  t164 = (v6516 - v6504)
  t165 = (v6496 - v6504)
  t166 = (v6579 * v6436)
  t167 = (v6585 + v6581)
  t168 = (v6587 * v3030)
  t169 = (v6702 - v6614)
  t170 = (v6712 + v6704)
  t171 = (v6737 + v6731)
  t172 = (v5992 + v4773)
  t173 = (v6788 + v6780)
  t174 = (v6825 + v6817)
  t175 = (v6847 + v6839)
  t176 = (v6901 + v6893)
  t177 = (v6903 + v5953)
  t178 = extract<63:56>(v2048)
  t179 = extract<55:48>(v2048)
  t180 = extract<47:40>(v2048)
  t181 = extract<39:32>(v2048)
  t182 = extract<31:24>(v2048)
  t183 = extract<23:16>(v2048)
  t184 = extract<15:8>(v2048)
  t185 = extract<63:56>(v2050)
  t186 = extract<55:48>(v2050)
  t187 = extract<47:40>(v2050)
  t188 = extract<39:32>(v2050)
  t189 = extract<31:24>(v2050)
  t190 = extract<23:16>(v2050)
  t191 = extract<15:8>(v2050)
  t192 = extract<63:56>(v2054)
  t193 = extract<55:48>(v2054)
  t194 = extract<47:40>(v2054)
  t195 = extract<39:32>(v2054)
  t196 = extract<31:24>(v2054)
  t197 = extract<23:16>(v2054)
  t198 = extract<15:8>(v2054)
  t199 = extract<63:56>(v2058)
  t200 = extract<55:48>(v2058)
  t201 = extract<47:40>(v2058)
  t202 = extract<39:32>(v2058)
  t203 = extract<31:24>(v2058)
  t204 = extract<23:16>(v2058)
  t205 = extract<15:8>(v2058)
  t206 = extract<63:56>(v2056)
  t207 = extract<55:48>(v2056)
  t208 = extract<47:40>(v2056)
  t209 = extract<39:32>(v2056)
  t210 = extract<31:24>(v2056)
  t211 = extract<23:16>(v2056)
  t212 = extract<15:8>(v2056)
  t213 = extract<63:56>(v2051)
  t214 = extract<55:48>(v2051)
  t215 = extract<47:40>(v2051)
  t216 = extract<39:32>(v2051)
  t217 = extract<31:24>(v2051)
  t218 = extract<23:16>(v2051)
  t219 = extract<15:8>(v2051)
  t220 = extract<63:56>(v2053)
  t221 = extract<55:48>(v2053)
  t222 = extract<47:40>(v2053)
  t223 = extract<39:32>(v2053)
  t224 = extract<31:24>(v2053)
  t225 = extract<23:16>(v2053)
  t226 = extract<15:8>(v2053)
  t227 = extract<63:56>(v2055)
  t228 = extract<55:48>(v2055)
  t229 = extract<47:40>(v2055)
  t230 = extract<39:32>(v2055)
  t231 = extract<31:24>(v2055)
  t232 = extract<23:16>(v2055)
  t233 = extract<15:8>(v2055)
  t234 = extract<63:56>(v2057)
  t235 = extract<55:48>(v2057)
  t236 = extract<47:40>(v2057)
  t237 = extract<39:32>(v2057)
  t238 = extract<31:24>(v2057)
  t239 = extract<23:16>(v2057)
  t240 = extract<15:8>(v2057)
  t241 = extract<63:56>(v2403)
  t242 = extract<55:48>(v2403)
  t243 = extract<47:40>(v2403)
  t244 = extract<39:32>(v2403)
  t245 = extract<31:24>(v2403)
  t246 = extract<23:16>(v2403)
  t247 = extract<15:8>(v2403)
  t248 = extract<63:56>(v2059)
  t249 = extract<55:48>(v2059)
  t250 = extract<47:40>(v2059)
  t251 = extract<39:32>(v2059)
  t252 = extract<31:24>(v2059)
  t253 = extract<23:16>(v2059)
  t254 = extract<15:8>(v2059)
  t255 = extract<63:56>(v2049)
  t256 = extract<55:48>(v2049)
  t257 = extract<47:40>(v2049)
  t258 = extract<39:32>(v2049)
  t259 = extract<31:24>(v2049)
  t260 = extract<23:16>(v2049)
  t261 = extract<15:8>(v2049)
  t262 = extract<63:56>(v3030)
  t263 = extract<55:48>(v3030)
  t264 = extract<47:40>(v3030)
  t265 = extract<39:32>(v3030)
  t266 = extract<31:24>(v3030)
  t267 = extract<23:16>(v3030)
  t268 = extract<15:8>(v3030)
  t269 = extract<31:0>(v2972)
  t270 = (v3114 & 0x7fffffff)
  t271 = (v3203 & 0x7fffffff)
  t272 = extract<31:0>(v3265)
  t273 = (extract<31:0>(v3265) & 0x7fffffff)
  t274 = (v3281 & 0x7fffffff)
  t275 = extract<63:56>(v3186)
  t276 = extract<55:48>(v3186)
  t277 = extract<47:40>(v3186)
  t278 = extract<39:32>(v3186)
  t279 = extract<31:24>(v3186)
  t280 = extract<23:16>(v3186)
  t281 = extract<15:8>(v3186)
  t282 = (v3284 - v3336)
  t283 = (extract<7:0>(v3397) + (((~(v3429) & ~(v3433)) == 1) ? 0x1 : 0x0))
  t284 = zext<?>(v3560)
  t285 = extract<63:56>(v3571)
  t286 = extract<55:48>(v3571)
  t287 = extract<47:40>(v3571)
  t288 = extract<39:32>(v3571)
  t289 = extract<31:24>(v3571)
  t290 = extract<23:16>(v3571)
  t291 = extract<15:8>(v3571)
  t292 = extract<63:56>(v4030)
  t293 = extract<55:48>(v4030)
  t294 = extract<47:40>(v4030)
  t295 = extract<39:32>(v4030)
  t296 = extract<31:24>(v4030)
  t297 = extract<23:16>(v4030)
  t298 = extract<15:8>(v4030)
  t299 = extract<63:56>(v3952)
  t300 = extract<55:48>(v3952)
  t301 = extract<47:40>(v3952)
  t302 = extract<39:32>(v3952)
  t303 = extract<31:24>(v3952)
  t304 = extract<23:16>(v3952)
  t305 = extract<15:8>(v3952)
  t306 = (v4139 - v4146)
  t307 = (extract<31:0>(v4158) & extract<31:0>(v4075))
  t308 = extract<63:56>(v4168)
  t309 = extract<55:48>(v4168)
  t310 = extract<47:40>(v4168)
  t311 = extract<39:32>(v4168)
  t312 = extract<31:24>(v4160)
  t313 = extract<23:16>(v4160)
  t314 = extract<15:8>(v4160)
  t315 = extract<63:56>(v4211)
  t316 = extract<55:48>(v4211)
  t317 = extract<47:40>(v4211)
  t318 = extract<39:32>(v4211)
  t319 = extract<31:24>(v4211)
  t320 = extract<23:16>(v4211)
  t321 = extract<15:8>(v4211)
  t322 = extract<63:56>(v4429)
  t323 = extract<55:48>(v4429)
  t324 = extract<47:40>(v4429)
  t325 = extract<39:32>(v4429)
  t326 = extract<31:24>(v4429)
  t327 = extract<23:16>(v4429)
  t328 = extract<15:8>(v4429)
  t329 = extract<63:56>(v4626)
  t330 = extract<55:48>(v4626)
  t331 = extract<47:40>(v4626)
  t332 = extract<39:32>(v4626)
  t333 = extract<31:24>(v4626)
  t334 = extract<23:16>(v4626)
  t335 = extract<15:8>(v4626)
  t336 = extract<63:56>(v4786)
  t337 = extract<55:48>(v4786)
  t338 = extract<47:40>(v4786)
  t339 = extract<39:32>(v4786)
  t340 = extract<31:24>(v4786)
  t341 = extract<23:16>(v4786)
  t342 = extract<15:8>(v4786)
  t343 = extract<63:56>(v4799)
  t344 = extract<55:48>(v4799)
  t345 = extract<47:40>(v4799)
  t346 = extract<39:32>(v4799)
  t347 = extract<31:24>(v4799)
  t348 = extract<23:16>(v4799)
  t349 = extract<15:8>(v4799)
  t350 = extract<63:56>(v4053)
  t351 = extract<55:48>(v4053)
  t352 = extract<47:40>(v4053)
  t353 = extract<39:32>(v4053)
  t354 = extract<31:24>(v4053)
  t355 = extract<23:16>(v4053)
  t356 = extract<15:8>(v4053)
  t357 = (v4843 - v4850)
  t358 = extract<63:56>(v4962)
  t359 = extract<55:48>(v4962)
  t360 = extract<47:40>(v4962)
  t361 = extract<39:32>(v4962)
  t362 = extract<31:24>(v4962)
  t363 = extract<23:16>(v4962)
  t364 = extract<15:8>(v4962)
  t365 = extract<63:56>(v5018)
  t366 = extract<55:48>(v5018)
  t367 = extract<47:40>(v5018)
  t368 = extract<39:32>(v5018)
  t369 = extract<31:24>(v5018)
  t370 = extract<23:16>(v5018)
  t371 = extract<15:8>(v5018)
  t372 = extract<63:56>(v5953)
  t373 = extract<55:48>(v5953)
  t374 = extract<47:40>(v5953)
  t375 = extract<39:32>(v5953)
  t376 = extract<31:24>(v5953)
  t377 = extract<23:16>(v5953)
  t378 = extract<15:8>(v5953)
  t379 = extract<63:56>(v5961)
  t380 = extract<55:48>(v5961)
  t381 = extract<47:40>(v5961)
  t382 = extract<39:32>(v5961)
  t383 = extract<31:24>(v5961)
  t384 = extract<23:16>(v5961)
  t385 = extract<15:8>(v5961)
  t386 = extract<63:56>(v6283)
  t387 = extract<55:48>(v6283)
  t388 = extract<47:40>(v6283)
  t389 = extract<39:32>(v6283)
  t390 = extract<31:24>(v6283)
  t391 = extract<23:16>(v6283)
  t392 = extract<15:8>(v6283)
  t393 = extract<63:56>(v6436)
  t394 = extract<55:48>(v6436)
  t395 = extract<47:40>(v6436)
  t396 = extract<39:32>(v6436)
  t397 = extract<31:24>(v6436)
  t398 = extract<23:16>(v6436)
  t399 = extract<15:8>(v6436)
  t400 = extract<63:56>(v6470)
  t401 = extract<55:48>(v6470)
  t402 = extract<47:40>(v6470)
  t403 = extract<39:32>(v6470)
  t404 = extract<31:24>(v6470)
  t405 = extract<23:16>(v6470)
  t406 = extract<15:8>(v6470)
  t407 = extract<63:56>(v6560)
  t408 = extract<55:48>(v6560)
  t409 = extract<47:40>(v6560)
  t410 = extract<39:32>(v6560)
  t411 = extract<31:24>(v6560)
  t412 = extract<23:16>(v6560)
  t413 = extract<15:8>(v6560)
  t414 = extract<63:56>(v6595)
  t415 = extract<55:48>(v6595)
  t416 = extract<47:40>(v6595)
  t417 = extract<39:32>(v6595)
  t418 = extract<31:24>(v6595)
  t419 = extract<23:16>(v6595)
  t420 = extract<15:8>(v6595)
  t421 = extract<63:56>(v6687)
  t422 = extract<55:48>(v6687)
  t423 = extract<47:40>(v6687)
  t424 = extract<39:32>(v6687)
  t425 = extract<31:24>(v6687)
  t426 = extract<23:16>(v6687)
  t427 = extract<15:8>(v6687)
  t428 = extract<63:56>(v6745)
  t429 = extract<55:48>(v6745)
  t430 = extract<47:40>(v6745)
  t431 = extract<39:32>(v6745)
  t432 = extract<31:24>(v6745)
  t433 = extract<23:16>(v6745)
  t434 = extract<15:8>(v6745)
  t435 = extract<63:56>(v6798)
  t436 = extract<55:48>(v6798)
  t437 = extract<47:40>(v6798)
  t438 = extract<39:32>(v6798)
  t439 = extract<31:24>(v6798)
  t440 = extract<23:16>(v6798)
  t441 = extract<15:8>(v6798)
  t442 = extract<7:0>(v6979)
  t443 = (0x2 * extract<7:0>(v6979))
  t444 = (0x3 * extract<7:0>(v6979))
  t445 = (0x4 * extract<7:0>(v6979))
  t446 = (0x5 * extract<7:0>(v6979))
  t447 = (0x6 * extract<7:0>(v6979))
  t448 = (0x7 * extract<7:0>(v6979))
  t449 = (0x8 * extract<7:0>(v6979))
  t450 = (0x9 * extract<7:0>(v6979))
  t451 = (0xa * extract<7:0>(v6979))
  t452 = (0xb * extract<7:0>(v6979))
  t453 = (0xc * extract<7:0>(v6979))
  t454 = (0xd * extract<7:0>(v6979))
  t455 = (0xe * extract<7:0>(v6979))
  t456 = (0xf * extract<7:0>(v6979))
  t457 = (0x10 * extract<7:0>(v6979))
  t458 = (0x11 * extract<7:0>(v6979))
  t459 = (0x12 * extract<7:0>(v6979))
  t460 = (0x13 * extract<7:0>(v6979))
  t461 = (0x14 * extract<7:0>(v6979))
  t462 = (0x15 * extract<7:0>(v6979))
  t463 = (0x16 * extract<7:0>(v6979))
  t464 = (0x17 * extract<7:0>(v6979))
  t465 = (0x18 * extract<7:0>(v6979))
  t466 = (0x19 * extract<7:0>(v6979))
  t467 = (0x1a * extract<7:0>(v6979))
  t468 = (0x1b * extract<7:0>(v6979))
  t469 = (0x1c * extract<7:0>(v6979))
  t470 = (0x1d * extract<7:0>(v6979))
  t471 = (0x1e * extract<7:0>(v6979))
  t472 = (0x1f * extract<7:0>(v6979))
  t473 = (0x20 * extract<7:0>(v6979))
  t474 = (0x21 * extract<7:0>(v6979))
  t475 = (0x22 * extract<7:0>(v6979))
  t476 = (0x23 * extract<7:0>(v6979))
  t477 = (0x24 * extract<7:0>(v6979))
  t478 = (0x25 * extract<7:0>(v6979))
  t479 = (0x26 * extract<7:0>(v6979))
  t480 = (0x27 * extract<7:0>(v6979))
  t481 = (0x28 * extract<7:0>(v6979))
  t482 = (0x29 * extract<7:0>(v6979))
  t483 = (0x2a * extract<7:0>(v6979))
  t484 = (0x2b * extract<7:0>(v6979))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14158d41c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1418f8bd9: mov rbp, rsp
    rbp = v2770;

    // 0x1418f8be3: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1418f8beb: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1418f8bf3: mov r9, r12
    r9 = v2673;

    // 0x1418f8c80: mov r8, rsi
    r8 = v2957;

    // 0x1418f8c87: mov r10, qword ptr [r9 + 0x50]
    r10 = v2054;

    // 0x1418f8c9b: sub rdx, rcx
    rdx = v2983;

    // 0x1418f8caf: mov rdi, qword ptr [r9 + 0xf0]
    rdi = v2406;

    // 0x1418f8cb9: mov rdx, qword ptr [r9 + 0x100]
    rdx = v2055;

    // 0x1418f8cc4: add r12, rcx
    r12 = v3022;

    // 0x1418f8cc7: add r12, rsi
    r12 = v3036;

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

    // 0x1418f8f92: add r10, r9
    r10 = v3571;

    // 0x1418f8f97: or rcx, rdi
    rcx = t52;

    // 0x1418f8f9a: sete al
    rax = t53;

    // 0x1418f8fa7: mov r8, rbx
    r8 = v3952;

    // 0x1418f8fb1: xor r8, rdi
    r8 = t54;

    // 0x1418f8fb4: imul r8, rdi
    r8 = t55;

    // 0x1418f8fb8: mov rcx, r8
    rcx = v4099;

    // 0x1418f8fbb: shr rcx, 0x3c
    rcx = t56;

    // 0x1418f8fbf: mov r9, r8
    r9 = v4099;

    // 0x1418f8fc2: shr r9, 0x20
    r9 = t57;

    // 0x1418f8fc6: shr r9, cl
    r9 = t58;

    // 0x1418f8fc9: xor r9, r8
    r9 = t59;

    // 0x1418f8fcc: imul r9, rdi
    r9 = t60;

    // 0x1418f8fd0: xor r9, rsi
    r9 = t61;

    // 0x1418f8fe5: sete cl
    rcx = t62;

    // 0x1418f8fe8: and ecx, eax
    rcx = t63;

    // 0x1418f8fea: mov rdx, rcx
    rdx = v4161;

    // 0x1418f8ffb: mov rcx, r11
    rcx = v4170;

    // 0x1418f9012: imul rax, rdx
    rax = t64;

    // 0x1418f9016: mov r9, rdx
    r9 = v4168;

    // 0x1418f9020: add rax, qword ptr [r14 + 0xc0]
    rax = t65;

    // 0x1418f904e: mov r13, qword ptr [rbp - 0x10]
    r13 = v2794;

    // 0x1418f905b: mov rax, qword ptr [rbp - 0x68]
    rax = v2824;

    // 0x1418f9078: mov r8, rbx
    r8 = v3952;

    // 0x1418f907b: xor r8, rax
    r8 = t66;

    // 0x1418f907e: imul r8, rax
    r8 = t67;

    // 0x1418f9082: mov rcx, r8
    rcx = v4328;

    // 0x1418f9085: shr rcx, 0x3c
    rcx = t68;

    // 0x1418f9089: mov r11, r8
    r11 = v4328;

    // 0x1418f908c: shr r11, 0x20
    r11 = t69;

    // 0x1418f9090: shr r11, cl
    r11 = t70;

    // 0x1418f9097: imul rdx, rcx
    rdx = v4309;

    // 0x1418f909f: xor r11, r8
    r11 = t71;

    // 0x1418f90a2: mov rcx, qword ptr [r14 + 0x88]
    rcx = v2058;

    // 0x1418f90b3: mov r15, rcx
    r15 = v4381;

    // 0x1418f90b6: mov rdx, rcx
    rdx = v4381;

    // 0x1418f90b9: xor r15, r8
    r15 = t72;

    // 0x1418f90bc: imul r15, r8
    r15 = t73;

    // 0x1418f90c0: mov rcx, r15
    rcx = v4396;

    // 0x1418f90c3: shr rcx, 0x3c
    rcx = t74;

    // 0x1418f90c7: mov rdi, r15
    rdi = v4396;

    // 0x1418f90ca: shr rdi, 0x20
    rdi = t75;

    // 0x1418f90ce: shr rdi, cl
    rdi = t76;

    // 0x1418f90d1: imul r11, rax
    r11 = t77;

    // 0x1418f90d5: xor r11, rsi
    r11 = t78;

    // 0x1418f90dc: xor rdi, r15
    rdi = t79;

    // 0x1418f90df: imul rdi, r8
    rdi = t80;

    // 0x1418f90ed: mov rsi, rdx
    rsi = v4387;

    // 0x1418f90f0: mov r8, rdx
    r8 = v4387;

    // 0x1418f90f3: xor rsi, rax
    rsi = t81;

    // 0x1418f90f6: imul rsi, rax
    rsi = t82;

    // 0x1418f90fa: mov rcx, rsi
    rcx = v4471;

    // 0x1418f90fd: shr rcx, 0x3c
    rcx = t83;

    // 0x1418f9101: mov r15, rsi
    r15 = v4471;

    // 0x1418f9104: shr r15, 0x20
    r15 = t84;

    // 0x1418f9108: shr r15, cl
    r15 = t85;

    // 0x1418f910b: xor r15, rsi
    r15 = t86;

    // 0x1418f910e: imul r15, rax
    r15 = t87;

    // 0x1418f9112: mov rax, r13
    rax = v4280;

    // 0x1418f912a: add rdx, r11
    rdx = t88;

    // 0x1418f912d: imul rdx, r9
    rdx = t89;

    // 0x1418f9131: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2865;

    // 0x1418f9143: sub r13, rdx
    r13 = t90;

    // 0x1418f9154: xor rdi, r15
    rdi = t91;

    // 0x1418f9163: xor rsi, rdi
    rsi = t92;

    // 0x1418f9166: setne al
    rax = t93;

    // 0x1418f9177: mov rax, r8
    rax = v4462;

    // 0x1418f917a: mov r11, r8
    r11 = v4462;

    // 0x1418f917d: xor rax, rdi
    rax = t94;

    // 0x1418f9180: imul rax, rdi
    rax = t95;

    // 0x1418f9184: mov rcx, rax
    rcx = v4635;

    // 0x1418f9187: shr rcx, 0x3c
    rcx = t96;

    // 0x1418f918b: mov r8, rax
    r8 = v4635;

    // 0x1418f918e: shr r8, 0x20
    r8 = t97;

    // 0x1418f9192: shr r8, cl
    r8 = t98;

    // 0x1418f9195: xor r8, rax
    r8 = t99;

    // 0x1418f9198: imul r8, rdi
    r8 = t100;

    // 0x1418f919c: xor r8, r15
    r8 = t101;

    // 0x1418f91ab: xor rax, r8
    rax = t102;

    // 0x1418f91ae: setne cl
    rcx = t103;

    // 0x1418f91b8: or rax, rsi
    rax = t104;

    // 0x1418f91bb: sete sil
    rsi = t105;

    // 0x1418f91c9: mov rdi, r11
    rdi = v4626;

    // 0x1418f91cc: mov rax, r11
    rax = v4626;

    // 0x1418f91d6: xor rdi, r9
    rdi = t106;

    // 0x1418f91d9: imul rdi, r9
    rdi = t107;

    // 0x1418f91dd: mov rcx, rdi
    rcx = v4744;

    // 0x1418f91e0: shr rcx, 0x3c
    rcx = t108;

    // 0x1418f91e4: mov r8, rdi
    r8 = v4744;

    // 0x1418f91e7: shr r8, 0x20
    r8 = t109;

    // 0x1418f91eb: shr r8, cl
    r8 = t110;

    // 0x1418f91ee: mov r11, qword ptr [r14]
    r11 = v2710;

    // 0x1418f91f5: mov r11, qword ptr [r14 + 8]
    r11 = v2048;

    // 0x1418f9200: mov r11, qword ptr [r14 + 0x170]
    r11 = v2049;

    // 0x1418f921c: and sil, bl
    rsi = t111;

    // 0x1418f921f: xor r8, rdi
    r8 = t112;

    // 0x1418f9222: imul r8, r9
    r8 = t113;

    // 0x1418f9226: xor r8, r15
    r8 = t114;

    // 0x1418f923b: setne r9b
    r9 = t115;

    // 0x1418f9246: sete cl
    rcx = t116;

    // 0x1418f9249: mov r9, rcx
    r9 = v4887;

    // 0x1418f9256: mov rdi, rax
    rdi = v4724;

    // 0x1418f9259: xor rdi, r8
    rdi = t117;

    // 0x1418f925c: imul rdi, r8
    rdi = t118;

    // 0x1418f9260: mov rcx, rdi
    rcx = v4902;

    // 0x1418f9263: shr rcx, 0x3c
    rcx = t119;

    // 0x1418f9267: mov rax, rdi
    rax = v4902;

    // 0x1418f926a: shr rax, 0x20
    rax = t120;

    // 0x1418f926e: shr rax, cl
    rax = t121;

    // 0x1418f927c: xor rax, rdi
    rax = t122;

    // 0x1418f927f: imul rax, r8
    rax = t123;

    // 0x1418f9283: xor rax, r15
    rax = t124;

    // 0x1418f928a: add r13, rdx
    r13 = v4544;

    // 0x1418f928d: sub rax, r13
    rax = t125;

    // 0x1418f929a: add rcx, rax
    rcx = t126;

    // 0x1418f92a1: add rcx, r13
    rcx = v4980;

    // 0x1418f92a4: mov r10, rcx
    r10 = v5010;

    // 0x1418f92b1: mov r8, qword ptr [rbp - 0x48]
    r8 = v3020;

    // 0x1418f92b5: mov rdx, r8
    rdx = v5022;

    // 0x1418f92b8: xor rdx, rax
    rdx = v5020;

    // 0x1418f92bf: mov rcx, rdx
    rcx = v5033;

    // 0x1418f92c6: mov r15, rdx
    r15 = v5033;

    // 0x1418f92dd: mov rdi, r8
    rdi = v5022;

    // 0x1418f92e0: xor rdi, rsi
    rdi = v5069;

    // 0x1418f92e7: mov rcx, rdi
    rcx = v5080;

    // 0x1418f92ee: mov rdx, rdi
    rdx = v5080;

    // 0x1418f9310: mov rsi, r8
    rsi = v5022;

    // 0x1418f9313: xor rsi, rax
    rsi = v5131;

    // 0x1418f931a: mov rcx, rsi
    rcx = v5142;

    // 0x1418f9321: mov rdi, rsi
    rdi = v5142;

    // 0x1418f9361: sub r14, r10
    r14 = t127;

    // 0x1418f9382: mov rsi, r8
    rsi = v5022;

    // 0x1418f9385: xor rsi, rdx
    rsi = v5254;

    // 0x1418f938c: mov rcx, rsi
    rcx = v5265;

    // 0x1418f9393: mov rdi, rsi
    rdi = v5265;

    // 0x1418f939a: shr rdi, cl
    rdi = v5280;

    // 0x1418f93c7: mov rsi, r8
    rsi = v5022;

    // 0x1418f93ca: xor rsi, rdx
    rsi = v5338;

    // 0x1418f93d1: mov rcx, rsi
    rcx = v5349;

    // 0x1418f93d8: mov r13, rsi
    r13 = v5349;

    // 0x1418f93f9: mov rax, r13
    rax = v5409;

    // 0x1418f93fc: mov rbx, r10
    rbx = v5018;

    // 0x1418f9403: sub rax, r10
    rax = t128;

    // 0x1418f9406: sub rax, r14
    rax = v5431;

    // 0x1418f9417: mov r10, r8
    r10 = v5022;

    // 0x1418f941a: xor r10, rsi
    r10 = v5458;

    // 0x1418f9421: mov rcx, r10
    rcx = v5469;

    // 0x1418f9428: mov rdx, r10
    rdx = v5469;

    // 0x1418f943c: add r15, rax
    r15 = t129;

    // 0x1418f9450: mov r11, r8
    r11 = v5022;

    // 0x1418f9453: mov r10, r8
    r10 = v5022;

    // 0x1418f9456: xor r10, rsi
    r10 = v5519;

    // 0x1418f945d: mov rcx, r10
    rcx = v5532;

    // 0x1418f9464: mov rdi, r10
    rdi = v5532;

    // 0x1418f948f: mov r12, r8
    r12 = v5022;

    // 0x1418f9492: xor r12, rdx
    r12 = v5588;

    // 0x1418f9499: mov rcx, r12
    rcx = v5599;

    // 0x1418f94a0: mov rsi, r12
    rsi = v5599;

    // 0x1418f94c5: mov rax, qword ptr [rbp - 0x10]
    rax = v2794;

    // 0x1418f94cc: mov r9, qword ptr [rbp - 0x20]
    r9 = v2957;

    // 0x1418f94d7: add rsi, rbx
    rsi = v5418;

    // 0x1418f94e4: sub r8, rsi
    r8 = t130;

    // 0x1418f9504: mov rdx, r11
    rdx = v5521;

    // 0x1418f9507: mov r10, r11
    r10 = v5521;

    // 0x1418f950a: xor rdx, rbx
    rdx = v5718;

    // 0x1418f9511: mov rcx, rdx
    rcx = v5731;

    // 0x1418f9518: mov rax, rdx
    rax = v5731;

    // 0x1418f9522: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4359;

    // 0x1418f952a: mov r14, qword ptr [rbp - 0x80]
    r14 = v4260;

    // 0x1418f9557: mov r12, rdx
    r12 = v5816;

    // 0x1418f9564: xor r10, rax
    r10 = v5825;

    // 0x1418f956b: mov rcx, r10
    rcx = v5834;

    // 0x1418f9572: mov r14, r10
    r14 = v5834;

    // 0x1418f9586: sub r14, qword ptr [rbp - 0x70]
    r14 = t131;

    // 0x1418f958a: sub r14, qword ptr [rbp - 0x78]
    r14 = v5881;

    // 0x1418f958e: sub r14, r15
    r14 = v5889;

    // 0x1418f9591: sub r14, r8
    r14 = v5897;

    // 0x1418f959e: add rax, r14
    rax = t132;

    // 0x1418f95a1: add rsi, qword ptr [rbp - 0x60]
    rsi = t133;

    // 0x1418f95a5: add rsi, r8
    rsi = v5923;

    // 0x1418f95b2: add rcx, rsi
    rcx = t134;

    // 0x1418f95b9: add rcx, rax
    rcx = v5941;

    // 0x1418f95bc: mov r15, rcx
    r15 = v5953;

    // 0x1418f95cd: mov rax, qword ptr [rbp - 0x40]
    rax = v4429;

    // 0x1418f95d1: sub rbx, rax
    rbx = t135;

    // 0x1418f95d4: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4569;

    // 0x1418f95df: add rbx, rax
    rbx = v5976;

    // 0x1418f95e2: mov rax, qword ptr [rbp - 0x38]
    rax = v4962;

    // 0x1418f95e6: sub rax, rbx
    rax = t136;

    // 0x1418f95f3: add rdx, rax
    rdx = t137;

    // 0x1418f95f6: mov r8, qword ptr [rbp - 0x18]
    r8 = v4933;

    // 0x1418f95fe: lea rax, [rbx + rdx]
    rax = v5992;

    // 0x1418f9602: mov rsi, rdx
    rsi = v6022;

    // 0x1418f9613: sub rdx, rax
    rdx = t138;

    // 0x1418f9616: mov rax, qword ptr [rbp - 0x90]
    rax = v5228;

    // 0x1418f9625: sub r13, rbx
    r13 = t139;

    // 0x1418f9628: sub r13, rsi
    r13 = v6068;

    // 0x1418f962b: sub r13, rdx
    r13 = v6076;

    // 0x1418f9638: add rdx, r13
    rdx = t140;

    // 0x1418f963b: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5380;

    // 0x1418f964a: or rdi, rax
    rdi = v6051;

    // 0x1418f964d: mov rax, qword ptr [rbp - 0x10]
    rax = v2794;

    // 0x1418f9655: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4786;

    // 0x1418f965c: mov rsi, r9
    rsi = v6143;

    // 0x1418f965f: and r9, 0xffffffffffffff00
    r9 = t141;

    // 0x1418f9669: or rax, r9
    rax = t142;

    // 0x1418f9676: imul r9, rax
    r9 = t143;

    // 0x1418f967a: mov r11, qword ptr [rbp - 0x98]
    r11 = v4626;

    // 0x1418f9681: sub rsi, r11
    rsi = t144;

    // 0x1418f9684: mov rax, rcx
    rax = v5986;

    // 0x1418f9687: mov r14, rcx
    r14 = v5986;

    // 0x1418f968a: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4168;

    // 0x1418f9691: or rax, rcx
    rax = v6183;

    // 0x1418f9694: or rax, r8
    rax = v6185;

    // 0x1418f9697: imul rax, rsi
    rax = t145;

    // 0x1418f969b: sub r9, r11
    r9 = t146;

    // 0x1418f969e: sub r9, rax
    r9 = t147;

    // 0x1418f96a5: add r9, rax
    r9 = v6199;

    // 0x1418f96a8: add r11, r9
    r11 = t148;

    // 0x1418f96ab: sub rsi, r9
    rsi = t149;

    // 0x1418f96ae: neg r9
    r9 = t150;

    // 0x1418f96b1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5692;

    // 0x1418f96b9: add r11, r9
    r11 = v6231;

    // 0x1418f96bc: sub rsi, r9
    rsi = v6239;

    // 0x1418f96bf: mov r13, r12
    r13 = v5823;

    // 0x1418f96c6: add rsi, r11
    rsi = v6261;

    // 0x1418f96c9: mov r10, qword ptr [rbp - 0x58]
    r10 = v2796;

    // 0x1418f96d4: mov rax, qword ptr [rbp - 0xb8]
    rax = v4698;

    // 0x1418f96db: or rax, qword ptr [rbp - 0xa8]
    rax = t151;

    // 0x1418f96e2: mov r12, qword ptr [rbp - 0x50]
    r12 = v4609;

    // 0x1418f96e6: or r12, rax
    r12 = t152;

    // 0x1418f96f3: imul rsi, rcx
    rsi = t153;

    // 0x1418f96f7: mov rax, rcx
    rax = v6183;

    // 0x1418f9704: add rcx, rsi
    rcx = t154;

    // 0x1418f970b: or r14, r8
    r14 = v6020;

    // 0x1418f970e: or r14, rdi
    r14 = v6119;

    // 0x1418f9711: sub rsi, rcx
    rsi = v6335;

    // 0x1418f971e: add r11, rsi
    r11 = t155;

    // 0x1418f9725: sub rsi, r11
    rsi = v6369;

    // 0x1418f9732: add r15, rsi
    r15 = t156;

    // 0x1418f9739: or rdi, qword ptr [rbp - 0x68]
    rdi = v2824;

    // 0x1418f973d: mov r8, r12
    r8 = v6326;

    // 0x1418f9740: or r8, rdx
    r8 = v6420;

    // 0x1418f9743: or r8, r13
    r8 = v6422;

    // 0x1418f9746: or r8, rdi
    r8 = t157;

    // 0x1418f9757: imul r9, r8
    r9 = t158;

    // 0x1418f9765: add r12, r9
    r12 = t159;

    // 0x1418f9768: imul r12, qword ptr [rbp - 0xf0]
    r12 = t160;

    // 0x1418f9774: or r14, rax
    r14 = v6339;

    // 0x1418f9777: mov r9, qword ptr [rbp - 0x48]
    r9 = v3020;

    // 0x1418f977b: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3571;

    // 0x1418f9782: sub r9, r12
    r9 = t161;

    // 0x1418f9785: imul r14, r9
    r14 = t162;

    // 0x1418f9789: add r12, r14
    r12 = t163;

    // 0x1418f978c: mov rax, qword ptr [rbp - 0xe0]
    rax = v4030;

    // 0x1418f9793: sub rax, r14
    rax = t164;

    // 0x1418f9796: sub r9, r14
    r9 = t165;

    // 0x1418f979d: mov r8, rdx
    r8 = v6255;

    // 0x1418f97a0: add r12, rax
    r12 = v6508;

    // 0x1418f97a3: sub r9, rax
    r9 = v6526;

    // 0x1418f97aa: add r9, r12
    r9 = v6540;

    // 0x1418f97be: imul r9, qword ptr [rbp - 0x50]
    r9 = t166;

    // 0x1418f97cd: add r14, r9
    r14 = t167;

    // 0x1418f97d0: imul r14, qword ptr [rbp - 0xf8]
    r14 = t168;

    // 0x1418f97e9: mov rax, qword ptr [rbp - 0x10]
    rax = v2794;

    // 0x1418f97fe: mov r12, qword ptr [rbp - 0x100]
    r12 = v2927;

    // 0x1418f9805: or r12, r14
    r12 = v6634;

    // 0x1418f9808: or r14, rdx
    r14 = v6255;

    // 0x1418f980b: or r14, qword ptr [rbp - 0x18]
    r14 = v4933;

    // 0x1418f980f: or r14, r13
    r14 = v6277;

    // 0x1418f9812: or r14, rdi
    r14 = v6413;

    // 0x1418f981f: imul rdi, r14
    rdi = v6671;

    // 0x1418f9830: imul r14, qword ptr [rbp - 0xd0]
    r14 = v3952;

    // 0x1418f983f: mov rax, qword ptr [rbp - 0xc8]
    rax = v4799;

    // 0x1418f9846: sub rax, r9
    rax = t169;

    // 0x1418f9853: add rdi, rax
    rdi = t170;

    // 0x1418f9856: mov r14, r12
    r14 = v6636;

    // 0x1418f9859: or r14, r13
    r14 = v6722;

    // 0x1418f985c: imul r14, rdi
    r14 = v6714;

    // 0x1418f986d: add rdi, r14
    rdi = t171;

    // 0x1418f9877: add rbx, qword ptr [rbp - 0x60]
    rbx = t172;

    // 0x1418f987b: add rbx, qword ptr [rbp - 0x20]
    rbx = v6764;

    // 0x1418f987f: add rbx, qword ptr [rbp - 0x40]
    rbx = v6772;

    // 0x1418f988d: add rdi, rbx
    rdi = t173;

    // 0x1418f9890: add rdi, qword ptr [rbp - 0x38]
    rdi = v6790;

    // 0x1418f989b: sub rsi, r15
    rsi = v6391;

    // 0x1418f98a8: add rdx, rsi
    rdx = t174;

    // 0x1418f98af: sub rsi, rdx
    rsi = v6817;

    // 0x1418f98bc: add rdi, rsi
    rdi = t175;

    // 0x1418f98c3: add rcx, qword ptr [rbp - 0xe8]
    rcx = v4211;

    // 0x1418f98ca: add rcx, r11
    rcx = v6861;

    // 0x1418f98cd: add rcx, r15
    rcx = v6869;

    // 0x1418f98d0: add rcx, rdx
    rcx = v6877;

    // 0x1418f98d3: add rcx, rdi
    rcx = v6885;

    // 0x1418f98e0: add rdx, rcx
    rdx = t176;

    // 0x1418f98e3: add rdx, qword ptr [rbp - 0x30]
    rdx = t177;

    // 0x1418f98e7: mov r12, r10
    r12 = v6291;

    // 0x1418f98f1: pop rbp
    rbp = v2057;

    // 0x1403cde4a: mov rsp, r12
    rsp = v6919;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6283;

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
    r14 = v6470;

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
    rax = v6560;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6595;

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
    rdi = v6687;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6745;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403cde5a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t178;
    *(uint8_t*)0x7fff001fee4e = t179;
    *(uint8_t*)0x7fff001fee4d = t180;
    *(uint8_t*)0x7fff001fee4c = t181;
    *(uint8_t*)0x7fff001fee4b = t182;
    *(uint8_t*)0x7fff001fee4a = t183;
    *(uint8_t*)0x7fff001fee49 = t184;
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
    *(uint8_t*)0x7fff001fee77 = t185;
    *(uint8_t*)0x7fff001fee76 = t186;
    *(uint8_t*)0x7fff001fee75 = t187;
    *(uint8_t*)0x7fff001fee74 = t188;
    *(uint8_t*)0x7fff001fee73 = t189;
    *(uint8_t*)0x7fff001fee72 = t190;
    *(uint8_t*)0x7fff001fee71 = t191;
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
    *(uint8_t*)0x7fff001fee97 = t192;
    *(uint8_t*)0x7fff001fee96 = t193;
    *(uint8_t*)0x7fff001fee95 = t194;
    *(uint8_t*)0x7fff001fee94 = t195;
    *(uint8_t*)0x7fff001fee93 = t196;
    *(uint8_t*)0x7fff001fee92 = t197;
    *(uint8_t*)0x7fff001fee91 = t198;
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
    *(uint8_t*)0x7fff001feecf = t199;
    *(uint8_t*)0x7fff001feece = t200;
    *(uint8_t*)0x7fff001feecd = t201;
    *(uint8_t*)0x7fff001feecc = t202;
    *(uint8_t*)0x7fff001feecb = t203;
    *(uint8_t*)0x7fff001feeca = t204;
    *(uint8_t*)0x7fff001feec9 = t205;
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
    *(uint8_t*)0x7fff001fee27 = t206;
    *(uint8_t*)0x7fff001fee26 = t207;
    *(uint8_t*)0x7fff001fee25 = t208;
    *(uint8_t*)0x7fff001fee24 = t209;
    *(uint8_t*)0x7fff001fee23 = t210;
    *(uint8_t*)0x7fff001fee22 = t211;
    *(uint8_t*)0x7fff001fee21 = t212;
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
    *(uint8_t*)0x7fff001fef2f = t213;
    *(uint8_t*)0x7fff001fef2e = t214;
    *(uint8_t*)0x7fff001fef2d = t215;
    *(uint8_t*)0x7fff001fef2c = t216;
    *(uint8_t*)0x7fff001fef2b = t217;
    *(uint8_t*)0x7fff001fef2a = t218;
    *(uint8_t*)0x7fff001fef29 = t219;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t220;
    *(uint8_t*)0x7fff001fef3e = t221;
    *(uint8_t*)0x7fff001fef3d = t222;
    *(uint8_t*)0x7fff001fef3c = t223;
    *(uint8_t*)0x7fff001fef3b = t224;
    *(uint8_t*)0x7fff001fef3a = t225;
    *(uint8_t*)0x7fff001fef39 = t226;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t227;
    *(uint8_t*)0x7fff001fef46 = t228;
    *(uint8_t*)0x7fff001fef45 = t229;
    *(uint8_t*)0x7fff001fef44 = t230;
    *(uint8_t*)0x7fff001fef43 = t231;
    *(uint8_t*)0x7fff001fef42 = t232;
    *(uint8_t*)0x7fff001fef41 = t233;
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
    *(uint8_t*)0x7fff001fef67 = t234;
    *(uint8_t*)0x7fff001fef66 = t235;
    *(uint8_t*)0x7fff001fef65 = t236;
    *(uint8_t*)0x7fff001fef64 = t237;
    *(uint8_t*)0x7fff001fef63 = t238;
    *(uint8_t*)0x7fff001fef62 = t239;
    *(uint8_t*)0x7fff001fef61 = t240;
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
    *(uint8_t*)0x7fff001fef97 = t241;
    *(uint8_t*)0x7fff001fef96 = t242;
    *(uint8_t*)0x7fff001fef95 = t243;
    *(uint8_t*)0x7fff001fef94 = t244;
    *(uint8_t*)0x7fff001fef93 = t245;
    *(uint8_t*)0x7fff001fef92 = t246;
    *(uint8_t*)0x7fff001fef91 = t247;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t248;
    *(uint8_t*)0x7fff001fef9e = t249;
    *(uint8_t*)0x7fff001fef9d = t250;
    *(uint8_t*)0x7fff001fef9c = t251;
    *(uint8_t*)0x7fff001fef9b = t252;
    *(uint8_t*)0x7fff001fef9a = t253;
    *(uint8_t*)0x7fff001fef99 = t254;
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
    *(uint8_t*)0x7fff001fefb7 = t255;
    *(uint8_t*)0x7fff001fefb6 = t256;
    *(uint8_t*)0x7fff001fefb5 = t257;
    *(uint8_t*)0x7fff001fefb4 = t258;
    *(uint8_t*)0x7fff001fefb3 = t259;
    *(uint8_t*)0x7fff001fefb2 = t260;
    *(uint8_t*)0x7fff001fefb1 = t261;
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

    // 0x14044e39e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14158d42d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14158d43e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1418f8bd8: push rbp
    *(uint8_t*)0x7fff001fee37 = t234;
    *(uint8_t*)0x7fff001fee36 = t235;
    *(uint8_t*)0x7fff001fee35 = t236;
    *(uint8_t*)0x7fff001fee34 = t237;
    *(uint8_t*)0x7fff001fee33 = t238;
    *(uint8_t*)0x7fff001fee32 = t239;
    *(uint8_t*)0x7fff001fee31 = t240;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1418f8c0f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xce70c3ce0f97ef4d;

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
    *(bytes<0>*)<sym> = 0xce70c3ce0f97ef4e;

    // 0x1418f8c29: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x2f;
    *(uint8_t*)0x7fff001fee26 = 0x8f;
    *(uint8_t*)0x7fff001fee25 = 0x8e;
    *(uint8_t*)0x7fff001fee24 = 0xf5;
    *(uint8_t*)0x7fff001fee23 = 0x12;
    *(uint8_t*)0x7fff001fee22 = 0x89;
    *(uint8_t*)0x7fff001fee21 = 0xb2;
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x1418f8c31: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2865;

    // 0x1418f8c5f: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x6dddc37b9a044279;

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
    *(bytes<0>*)<sym> = 0x6dddc37b9a04427a;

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
    *(uint8_t*)0x7fff001fed3f = t262;
    *(uint8_t*)0x7fff001fed3e = t263;
    *(uint8_t*)0x7fff001fed3d = t264;
    *(uint8_t*)0x7fff001fed3c = t265;
    *(uint8_t*)0x7fff001fed3b = t266;
    *(uint8_t*)0x7fff001fed3a = t267;
    *(uint8_t*)0x7fff001fed39 = t268;
    *(uint64_t*)0x7fff001fed38 = v3030;

    // 0x1418f8cfa: mov r9d, r10d
    *(bytes<0>*)<sym> = t269;

    // 0x1418f8cfd: and r9d, r11d
    *(bytes<0>*)<sym> = t270;

    // 0x1418f8d36: add r10d, ecx
    *(bytes<0>*)<sym> = t269;

    // 0x1418f8d4f: and r13d, r11d
    *(bytes<0>*)<sym> = t271;

    // 0x1418f8d52: and r10d, r11d
    *(bytes<0>*)<sym> = t271;

    // 0x1418f8d63: lea eax, [r14 + r15]
    *(bytes<0>*)<sym> = t272;

    // 0x1418f8d67: and r15d, r11d
    *(bytes<0>*)<sym> = t273;

    // 0x1418f8d6c: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418f8d75: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418f8d81: and r13d, r11d
    *(bytes<0>*)<sym> = t274;

    // 0x1418f8d8b: and esi, r11d
    *(bytes<0>*)<sym> = t274;

    // 0x1418f8d95: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t275;
    *(uint8_t*)0x7fff001fed46 = t276;
    *(uint8_t*)0x7fff001fed45 = t277;
    *(uint8_t*)0x7fff001fed44 = t278;
    *(uint8_t*)0x7fff001fed43 = t279;
    *(uint8_t*)0x7fff001fed42 = t280;
    *(uint8_t*)0x7fff001fed41 = t281;
    *(uint64_t*)0x7fff001fed40 = v3186;

    // 0x1418f8db1: cmp r15d, r13d
    *(bytes<0>*)<sym> = t282;

    // 0x1418f8dbb: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418f8dcc: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418f8ddc: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418f8e04: movzx eax, dil
    *(bytes<0>*)<sym> = t283;
    *(bytes<0>*)<sym> = t284;

    // 0x1418f8ea0: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418f8ea9: cmp rcx, rdx
    *(bytes<0>*)<sym> = v3722;

    // 0x1418f8f79: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t285;
    *(uint8_t*)0x7fff001fed5e = t286;
    *(uint8_t*)0x7fff001fed5d = t287;
    *(uint8_t*)0x7fff001fed5c = t288;
    *(uint8_t*)0x7fff001fed5b = t289;
    *(uint8_t*)0x7fff001fed5a = t290;
    *(uint8_t*)0x7fff001fed59 = t291;
    *(uint64_t*)0x7fff001fed58 = v3571;

    // 0x1418f8f86: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t292;
    *(uint8_t*)0x7fff001fed56 = t293;
    *(uint8_t*)0x7fff001fed55 = t294;
    *(uint8_t*)0x7fff001fed54 = t295;
    *(uint8_t*)0x7fff001fed53 = t296;
    *(uint8_t*)0x7fff001fed52 = t297;
    *(uint8_t*)0x7fff001fed51 = t298;
    *(uint64_t*)0x7fff001fed50 = v4030;

    // 0x1418f8faa: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t299;
    *(uint8_t*)0x7fff001fed66 = t300;
    *(uint8_t*)0x7fff001fed65 = t301;
    *(uint8_t*)0x7fff001fed64 = t302;
    *(uint8_t*)0x7fff001fed63 = t303;
    *(uint8_t*)0x7fff001fed62 = t304;
    *(uint8_t*)0x7fff001fed61 = t305;
    *(uint64_t*)0x7fff001fed60 = v3952;

    // 0x1418f8fdd: cmp r9, rcx
    *(bytes<0>*)<sym> = t306;

    // 0x1418f8fe8: and ecx, eax
    *(bytes<0>*)<sym> = t307;

    // 0x1418f9019: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t308;
    *(uint8_t*)0x7fff001fed76 = t309;
    *(uint8_t*)0x7fff001fed75 = t310;
    *(uint8_t*)0x7fff001fed74 = t311;
    *(uint8_t*)0x7fff001fed73 = t312;
    *(uint8_t*)0x7fff001fed72 = t313;
    *(uint8_t*)0x7fff001fed71 = t314;
    *(uint64_t*)0x7fff001fed70 = v4168;

    // 0x1418f9027: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t315;
    *(uint8_t*)0x7fff001fed4e = t316;
    *(uint8_t*)0x7fff001fed4d = t317;
    *(uint8_t*)0x7fff001fed4c = t318;
    *(uint8_t*)0x7fff001fed4b = t319;
    *(uint8_t*)0x7fff001fed4a = t320;
    *(uint8_t*)0x7fff001fed49 = t321;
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
    *(bytes<0>*)<sym> = 0x90b882a3191124de;

    // 0x1418f909b: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4359;

    // 0x1418f90d8: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t322;
    *(uint8_t*)0x7fff001fedf6 = t323;
    *(uint8_t*)0x7fff001fedf5 = t324;
    *(uint8_t*)0x7fff001fedf4 = t325;
    *(uint8_t*)0x7fff001fedf3 = t326;
    *(uint8_t*)0x7fff001fedf2 = t327;
    *(uint8_t*)0x7fff001fedf1 = t328;
    *(uint64_t*)0x7fff001fedf0 = v4429;

    // 0x1418f911d: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x8;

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
    *(uint8_t*)0x7fff001fed9f = t329;
    *(uint8_t*)0x7fff001fed9e = t330;
    *(uint8_t*)0x7fff001fed9d = t331;
    *(uint8_t*)0x7fff001fed9c = t332;
    *(uint8_t*)0x7fff001fed9b = t333;
    *(uint8_t*)0x7fff001fed9a = t334;
    *(uint8_t*)0x7fff001fed99 = t335;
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
    *(uint8_t*)0x7fff001fed97 = t336;
    *(uint8_t*)0x7fff001fed96 = t337;
    *(uint8_t*)0x7fff001fed95 = t338;
    *(uint8_t*)0x7fff001fed94 = t339;
    *(uint8_t*)0x7fff001fed93 = t340;
    *(uint8_t*)0x7fff001fed92 = t341;
    *(uint8_t*)0x7fff001fed91 = t342;
    *(uint64_t*)0x7fff001fed90 = v4786;

    // 0x1418f9207: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t343;
    *(uint8_t*)0x7fff001fed6e = t344;
    *(uint8_t*)0x7fff001fed6d = t345;
    *(uint8_t*)0x7fff001fed6c = t346;
    *(uint8_t*)0x7fff001fed6b = t347;
    *(uint8_t*)0x7fff001fed6a = t348;
    *(uint8_t*)0x7fff001fed69 = t349;
    *(uint64_t*)0x7fff001fed68 = v4799;

    // 0x1418f9218: mov qword ptr [rcx + r12], r10
    *(uint8_t*)0x7fff001ff00f = t350;
    *(uint8_t*)0x7fff001ff00e = t351;
    *(uint8_t*)0x7fff001ff00d = t352;
    *(uint8_t*)0x7fff001ff00c = t353;
    *(uint8_t*)0x7fff001ff00b = t354;
    *(uint8_t*)0x7fff001ff00a = t355;
    *(uint8_t*)0x7fff001ff009 = t356;
    *(uint64_t*)0x7fff001ff008 = v4053;

    // 0x1418f9238: cmp r8, rdi
    *(bytes<0>*)<sym> = t357;

    // 0x1418f923f: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4874;

    // 0x1418f9278: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4933;

    // 0x1418f9286: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t358;
    *(uint8_t*)0x7fff001fedfe = t359;
    *(uint8_t*)0x7fff001fedfd = t360;
    *(uint8_t*)0x7fff001fedfc = t361;
    *(uint8_t*)0x7fff001fedfb = t362;
    *(uint8_t*)0x7fff001fedfa = t363;
    *(uint8_t*)0x7fff001fedf9 = t364;
    *(uint64_t*)0x7fff001fedf8 = v4962;

    // 0x1418f9367: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5228;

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
    *(uint64_t*)0x7fff001feda8 = v5380;

    // 0x1418f93ff: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t365;
    *(uint8_t*)0x7fff001fedc6 = t366;
    *(uint8_t*)0x7fff001fedc5 = t367;
    *(uint8_t*)0x7fff001fedc4 = t368;
    *(uint8_t*)0x7fff001fedc3 = t369;
    *(uint8_t*)0x7fff001fedc2 = t370;
    *(uint8_t*)0x7fff001fedc1 = t371;
    *(uint64_t*)0x7fff001fedc0 = v5018;

    // 0x1418f9409: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5241;

    // 0x1418f94eb: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5692;

    // 0x1418f952e: mov byte ptr [rcx + r14], r11b
    *(uint8_t*)0x7fff001fed28 = 0x8;

    // 0x1418f954b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x13223f20be920835;

    // 0x1418f95bf: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t372;
    *(uint8_t*)0x7fff001fee06 = t373;
    *(uint8_t*)0x7fff001fee05 = t374;
    *(uint8_t*)0x7fff001fee04 = t375;
    *(uint8_t*)0x7fff001fee03 = t376;
    *(uint8_t*)0x7fff001fee02 = t377;
    *(uint8_t*)0x7fff001fee01 = t378;
    *(uint64_t*)0x7fff001fee00 = v5953;

    // 0x1418f9605: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6022;

    // 0x1418f9621: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6053;

    // 0x1418f9646: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6104;

    // 0x1418f96cd: mov qword ptr [r10], r15
    *(uint8_t*)0x7fff001fee47 = t379;
    *(uint8_t*)0x7fff001fee46 = t380;
    *(uint8_t*)0x7fff001fee45 = t381;
    *(uint8_t*)0x7fff001fee44 = t382;
    *(uint8_t*)0x7fff001fee43 = t383;
    *(uint8_t*)0x7fff001fee42 = t384;
    *(uint8_t*)0x7fff001fee41 = t385;
    *(uint64_t*)0x7fff001fee40 = v5961;

    // 0x1418f96d0: mov qword ptr [r10 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t386;
    *(uint8_t*)0x7fff001fee4e = t387;
    *(uint8_t*)0x7fff001fee4d = t388;
    *(uint8_t*)0x7fff001fee4c = t389;
    *(uint8_t*)0x7fff001fee4b = t390;
    *(uint8_t*)0x7fff001fee4a = t391;
    *(uint8_t*)0x7fff001fee49 = t392;
    *(uint64_t*)0x7fff001fee48 = v6283;

    // 0x1418f9749: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t393;
    *(uint8_t*)0x7fff001fede6 = t394;
    *(uint8_t*)0x7fff001fede5 = t395;
    *(uint8_t*)0x7fff001fede4 = t396;
    *(uint8_t*)0x7fff001fede3 = t397;
    *(uint8_t*)0x7fff001fede2 = t398;
    *(uint8_t*)0x7fff001fede1 = t399;
    *(uint64_t*)0x7fff001fede0 = v6436;

    // 0x1418f9770: mov qword ptr [r10 + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t400;
    *(uint8_t*)0x7fff001fee96 = t401;
    *(uint8_t*)0x7fff001fee95 = t402;
    *(uint8_t*)0x7fff001fee94 = t403;
    *(uint8_t*)0x7fff001fee93 = t404;
    *(uint8_t*)0x7fff001fee92 = t405;
    *(uint8_t*)0x7fff001fee91 = t406;
    *(uint64_t*)0x7fff001fee90 = v6470;

    // 0x1418f97ad: mov qword ptr [r10 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t407;
    *(uint8_t*)0x7fff001fef36 = t408;
    *(uint8_t*)0x7fff001fef35 = t409;
    *(uint8_t*)0x7fff001fef34 = t410;
    *(uint8_t*)0x7fff001fef33 = t411;
    *(uint8_t*)0x7fff001fef32 = t412;
    *(uint8_t*)0x7fff001fef31 = t413;
    *(uint64_t*)0x7fff001fef30 = v6560;

    // 0x1418f97d8: mov qword ptr [r10 + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t414;
    *(uint8_t*)0x7fff001fef46 = t415;
    *(uint8_t*)0x7fff001fef45 = t416;
    *(uint8_t*)0x7fff001fef44 = t417;
    *(uint8_t*)0x7fff001fef43 = t418;
    *(uint8_t*)0x7fff001fef42 = t419;
    *(uint8_t*)0x7fff001fef41 = t420;
    *(uint64_t*)0x7fff001fef40 = v6595;

    // 0x1418f9838: mov qword ptr [r10 + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t421;
    *(uint8_t*)0x7fff001fef9e = t422;
    *(uint8_t*)0x7fff001fef9d = t423;
    *(uint8_t*)0x7fff001fef9c = t424;
    *(uint8_t*)0x7fff001fef9b = t425;
    *(uint8_t*)0x7fff001fef9a = t426;
    *(uint8_t*)0x7fff001fef99 = t427;
    *(uint64_t*)0x7fff001fef98 = v6687;

    // 0x1418f9870: mov qword ptr [r10 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t428;
    *(uint8_t*)0x7fff001fefb6 = t429;
    *(uint8_t*)0x7fff001fefb5 = t430;
    *(uint8_t*)0x7fff001fefb4 = t431;
    *(uint8_t*)0x7fff001fefb3 = t432;
    *(uint8_t*)0x7fff001fefb2 = t433;
    *(uint8_t*)0x7fff001fefb1 = t434;
    *(uint64_t*)0x7fff001fefb0 = v6745;

    // 0x1418f9894: mov qword ptr [r10 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t435;
    *(uint8_t*)0x7fff001fefde = t436;
    *(uint8_t*)0x7fff001fefdd = t437;
    *(uint8_t*)0x7fff001fefdc = t438;
    *(uint8_t*)0x7fff001fefdb = t439;
    *(uint8_t*)0x7fff001fefda = t440;
    *(uint8_t*)0x7fff001fefd9 = t441;
    *(uint64_t*)0x7fff001fefd8 = v6798;

    // 0x1403cde4d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xde;
    *(uint64_t*)0x7fff001fee38 = 0x1403cde52;

    // 0x1403cde5a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xde;
    *(uint64_t*)0x7fff001feff8 = 0x1403cde5e;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;
```
