# Devirtualized pseudocode — chain driver_1403ba44e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ba44e` |
| seed | `0x400b38564e8f42d7` |
| insns_emulated | `3034` |
| expected_insns | `778` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x83a88ba30241d7bb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 790 |
| raw mem_writes | 5433 |
| stmts after lifting | 2019 |
| constant-only writes before fold | 992 |
| constant-only writes after fold  | 992 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 524 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.01 |

## Final register state (meta.final_regs)

```
   rax = 0x83a88ba30241c6fb
   rcx = 0x0
   rdx = 0x0
   r12 = 0xe685dd27e072d3a8
   r13 = 0x0
   rsp = 0x7fff001fef58
   rip = 0x83a88ba30241d7bd
```

## CSE common sub-expressions

```
    t1 = (v2850 - v2833)
    t2 = (v2852 - v2841)
    t3 = (v2868 + v2860)
    t4 = concat(extract<63:8>(v2403), 0x0)
    t5 = (v2841 + v2833)
    t6 = (v3376 + v2955)
    t7 = (v3402 - v3383)
    t8 = (v2995 ^ v2055)
    t9 = (v3441 + v3404)
   t10 = (v3600 ^ v3598)
   t11 = (v3602 * v3598)
   t12 = (v3613 >> 0x3c)
   t13 = (v3622 >> 0x20)
   t14 = (v3624 >> (zext<64>(extract<7:0>(v3615)) & 0x3f))
   t15 = (v3640 ^ v3638)
   t16 = (v3642 * v3638)
   t17 = (v3653 >> 0x3c)
   t18 = (v3664 >> 0x20)
   t19 = (v3666 >> (zext<64>(extract<7:0>(v3655)) & 0x3f))
   t20 = (v3631 ^ v3609)
   t21 = (v3680 * v3598)
   t22 = (v3673 ^ v3649)
   t23 = (v3691 * v3638)
   t24 = (v3698 ^ v3687)
   t25 = (v3709 ^ v3702)
   t26 = (v3720 ^ v3718)
   t27 = (v3722 * v3718)
   t28 = (v3733 >> 0x3c)
   t29 = (v3742 >> 0x20)
   t30 = (v3744 >> (zext<64>(extract<7:0>(v3735)) & 0x3f))
   t31 = (v3751 ^ v3729)
   t32 = (v3758 * v3718)
   t33 = (v3765 ^ v3687)
   t34 = (v3776 ^ v3769)
   t35 = (v3778 | v3711)
   t36 = concat(0x0, ((v3801 == 1) ? 0x1 : 0x0))
   t37 = (v3807 ^ v3805)
   t38 = (v3809 * v3805)
   t39 = (v3820 >> 0x3c)
   t40 = (v3829 >> 0x20)
   t41 = (v3831 >> (zext<64>(extract<7:0>(v3822)) & 0x3f))
   t42 = (v3838 ^ v3816)
   t43 = (v3845 * v3805)
   t44 = (v3852 ^ v3687)
   t45 = concat(0x0, ((v3878 == 1) ? 0x1 : 0x0))
   t46 = (v3596 ^ v3884)
   t47 = (v3886 * v3884)
   t48 = (v3897 >> 0x3c)
   t49 = (v3906 >> 0x20)
   t50 = (v3908 >> (zext<64>(extract<7:0>(v3899)) & 0x3f))
   t51 = zext<?>(v3922)
   t52 = (v3915 ^ v3893)
   t53 = (v3941 * v3884)
   t54 = (v3948 ^ v3687)
   t55 = (v3980 + v3972)
   t56 = (v3982 * v3923)
   t57 = (v4006 ^ v4004)
   t58 = (v4008 * v4004)
   t59 = (v4019 >> 0x3c)
   t60 = (v4028 >> 0x20)
   t61 = (v4030 >> (zext<64>(extract<7:0>(v4021)) & 0x3f))
   t62 = (v4046 ^ v4044)
   t63 = (v4048 * v4044)
   t64 = (v4059 >> 0x3c)
   t65 = (v4068 >> 0x20)
   t66 = (v4070 >> (zext<64>(extract<7:0>(v4061)) & 0x3f))
   t67 = (v4037 ^ v4015)
   t68 = (v4084 * v4004)
   t69 = (v4077 ^ v4055)
   t70 = (v4095 * v4044)
   t71 = (v4091 ^ v4102)
   t72 = (v4113 ^ v4106)
   t73 = (v4124 ^ v4122)
   t74 = (v4126 * v4122)
   t75 = (v4137 >> 0x3c)
   t76 = (v4146 >> 0x20)
   t77 = (v4148 >> (zext<64>(extract<7:0>(v4139)) & 0x3f))
   t78 = (v4155 ^ v4133)
   t79 = (v4162 * v4122)
   t80 = (v4169 ^ v4102)
   t81 = (v4180 ^ v4173)
   t82 = (v4191 ^ v4189)
   t83 = (v4193 * v4189)
   t84 = (v4204 >> 0x3c)
   t85 = (v4213 >> 0x20)
   t86 = (v4215 >> (zext<64>(extract<7:0>(v4206)) & 0x3f))
   t87 = (v4182 | v4115)
   t88 = (v4222 ^ v4200)
   t89 = (v4236 * v4189)
   t90 = (v4243 ^ v4102)
   t91 = (v4254 ^ v4247)
   t92 = (v4300 - v3994)
   t93 = (v4256 | v4229)
   t94 = concat(0x0, ((v4321 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v4327)
   t96 = (v4002 ^ v4346)
   t97 = (v4348 * v4346)
   t98 = (v4359 >> 0x3c)
   t99 = (v4368 >> 0x20)
  t100 = (v4370 >> (zext<64>(extract<7:0>(v4361)) & 0x3f))
  t101 = (v4377 ^ v4355)
  t102 = (v4384 * v4346)
  t103 = (v4391 ^ v4102)
  t104 = (v4395 - v3994)
  t105 = (v4413 - v4314)
  t106 = (v4440 + v4432)
  t107 = (v4442 * v4328)
  t108 = (v4314 + v4450)
  t109 = (v4454 + v3994)
  t110 = (v4480 - v4478)
  t111 = (v4494 ^ v4492)
  t112 = (v4496 * v4492)
  t113 = (v4507 >> 0x3c)
  t114 = (v4516 >> 0x20)
  t115 = (v4518 >> (zext<64>(extract<7:0>(v4509)) & 0x3f))
  t116 = (v4534 ^ v4532)
  t117 = (v4536 * v4532)
  t118 = (v4547 >> 0x3c)
  t119 = (v4556 >> 0x20)
  t120 = (v4558 >> (zext<64>(extract<7:0>(v4549)) & 0x3f))
  t121 = (v4525 ^ v4503)
  t122 = (v4572 * v4492)
  t123 = (v4565 ^ v4543)
  t124 = (v4583 * v4532)
  t125 = (v4579 ^ v4590)
  t126 = (v4601 ^ v4594)
  t127 = (v4612 ^ v4610)
  t128 = (v4614 * v4610)
  t129 = (v4625 >> 0x3c)
  t130 = (v4634 >> 0x20)
  t131 = (v4636 >> (zext<64>(extract<7:0>(v4627)) & 0x3f))
  t132 = (v4643 ^ v4621)
  t133 = (v4650 * v4610)
  t134 = (v4657 ^ v4590)
  t135 = (v4668 ^ v4661)
  t136 = (v4670 | v4603)
  t137 = concat(0xaf0d9c, ((v4721 == 1) ? 0x1 : 0x0))
  t138 = (v4794 ^ v4792)
  t139 = (v4796 * v4792)
  t140 = (v4807 >> 0x3c)
  t141 = (v4816 >> 0x20)
  t142 = (v4818 >> (zext<64>(extract<7:0>(v4809)) & 0x3f))
  t143 = (v4825 ^ v4803)
  t144 = (v4849 * v4792)
  t145 = (v4856 ^ v4590)
  t146 = concat(0x0, ((v4882 == 1) ? 0x1 : 0x0))
  t147 = (v4490 ^ v4908)
  t148 = (v4910 * v4908)
  t149 = (v4921 >> 0x3c)
  t150 = (v4930 >> 0x20)
  t151 = (v4932 >> (zext<64>(extract<7:0>(v4923)) & 0x3f))
  t152 = (v4939 ^ v4917)
  t153 = (v4946 * v4908)
  t154 = (v4953 ^ v4590)
  t155 = (v4957 - v3994)
  t156 = (v4964 - v4314)
  t157 = (v4972 - v4450)
  t158 = (v4996 + v4988)
  t159 = (v5434 - v4760)
  t160 = (v5452 * v5436)
  t161 = (v5474 + v4760)
  t162 = (v4760 + v5470)
  t163 = (v5560 - v5414)
  t164 = (v5562 + v5553)
  t165 = (v5543 * v5450)
  t166 = (v5582 - v5578)
  t167 = (v5406 - v5598)
  t168 = (v5606 + v5376)
  t169 = (v5376 - v5622)
  t170 = (v5624 - v4314)
  t171 = (v5632 - v4450)
  t172 = (v5668 + v5660)
  t173 = (v5678 + v5402)
  t174 = (v5680 + v4454)
  t175 = (v5712 + v5704)
  t176 = -(v5512)
  t177 = (v5470 + v5770)
  t178 = (v5436 - v5774)
  t179 = (v5790 * v5794)
  t180 = (v5802 - v5512)
  t181 = (v5809 - v5770)
  t182 = (v5817 - v5796)
  t183 = (v5833 + v5825)
  t184 = (v5843 + v5590)
  t185 = (v5865 + v5857)
  t186 = (v5898 * v3923)
  t187 = -(v5906)
  t188 = (v5929 + v5921)
  t189 = (v5921 - v5939)
  t190 = (v5962 + v5954)
  t191 = (v5964 * v5794)
  t192 = (v5954 - v5972)
  t193 = (v5995 + v5987)
  t194 = (v6019 + v6011)
  t195 = (v6035 + v6043)
  t196 = (v5770 + v5512)
  t197 = (v5792 - v5796)
  t198 = (v6066 + v5796)
  t199 = (v6152 * v6150)
  t200 = (v3423 + v5474)
  t201 = (v6158 - v6154)
  t202 = (v6154 + v6168)
  t203 = (v6150 - v6172)
  t204 = (v6184 * v4328)
  t205 = (v6190 - v6174)
  t206 = (v6192 - v6168)
  t207 = (v6200 - v6186)
  t208 = (v6176 - v6186)
  t209 = (v6244 + v6172)
  t210 = (v6246 + v6186)
  t211 = (v6272 + v6270)
  t212 = (v5598 + v5414)
  t213 = (v6317 + v6309)
  t214 = (v6377 * v6385)
  t215 = (v6395 - v6387)
  t216 = (v6411 + v6403)
  t217 = (v6425 + v6387)
  t218 = (v6441 + v6433)
  t219 = (v6496 * v6385)
  t220 = (v6510 + v6504)
  t221 = (v6472 + v3952)
  t222 = (v6564 + v5906)
  t223 = (v6572 + v5939)
  t224 = (v6580 + v5972)
  t225 = (v6620 + v6612)
  t226 = (v6622 + v5728)
  t227 = (v6720 * v6858)
  t228 = (v6864 >> 0x20)
  t229 = (v6873 >> 0x3c)
  t230 = (v6866 >> (zext<64>(extract<7:0>(v6875)) & 0x3f))
  t231 = (v6882 ^ v6860)
  t232 = (v6893 * v6858)
  t233 = (v6900 ^ v6846)
  t234 = (v6850 * v6904)
  t235 = -(v6911)
  t236 = (v6854 * v6904)
  t237 = -(v6938)
  t238 = (v6965 * v6904)
  t239 = (v6971 ^ v6846)
  t240 = (v6973 ^ v6967)
  t241 = (v6856 * v6904)
  t242 = (v7007 - v7003)
  t243 = extract<63:56>(v2048)
  t244 = extract<55:48>(v2048)
  t245 = extract<47:40>(v2048)
  t246 = extract<39:32>(v2048)
  t247 = extract<31:24>(v2048)
  t248 = extract<23:16>(v2048)
  t249 = extract<15:8>(v2048)
  t250 = extract<63:56>(v2050)
  t251 = extract<55:48>(v2050)
  t252 = extract<47:40>(v2050)
  t253 = extract<39:32>(v2050)
  t254 = extract<31:24>(v2050)
  t255 = extract<23:16>(v2050)
  t256 = extract<15:8>(v2050)
  t257 = extract<63:56>(v2054)
  t258 = extract<55:48>(v2054)
  t259 = extract<47:40>(v2054)
  t260 = extract<39:32>(v2054)
  t261 = extract<31:24>(v2054)
  t262 = extract<23:16>(v2054)
  t263 = extract<15:8>(v2054)
  t264 = extract<63:56>(v2058)
  t265 = extract<55:48>(v2058)
  t266 = extract<47:40>(v2058)
  t267 = extract<39:32>(v2058)
  t268 = extract<31:24>(v2058)
  t269 = extract<23:16>(v2058)
  t270 = extract<15:8>(v2058)
  t271 = extract<63:56>(v2056)
  t272 = extract<55:48>(v2056)
  t273 = extract<47:40>(v2056)
  t274 = extract<39:32>(v2056)
  t275 = extract<31:24>(v2056)
  t276 = extract<23:16>(v2056)
  t277 = extract<15:8>(v2056)
  t278 = extract<63:56>(v2051)
  t279 = extract<55:48>(v2051)
  t280 = extract<47:40>(v2051)
  t281 = extract<39:32>(v2051)
  t282 = extract<31:24>(v2051)
  t283 = extract<23:16>(v2051)
  t284 = extract<15:8>(v2051)
  t285 = extract<63:56>(v2053)
  t286 = extract<55:48>(v2053)
  t287 = extract<47:40>(v2053)
  t288 = extract<39:32>(v2053)
  t289 = extract<31:24>(v2053)
  t290 = extract<23:16>(v2053)
  t291 = extract<15:8>(v2053)
  t292 = extract<63:56>(v2055)
  t293 = extract<55:48>(v2055)
  t294 = extract<47:40>(v2055)
  t295 = extract<39:32>(v2055)
  t296 = extract<31:24>(v2055)
  t297 = extract<23:16>(v2055)
  t298 = extract<15:8>(v2055)
  t299 = extract<63:56>(v2057)
  t300 = extract<55:48>(v2057)
  t301 = extract<47:40>(v2057)
  t302 = extract<39:32>(v2057)
  t303 = extract<31:24>(v2057)
  t304 = extract<23:16>(v2057)
  t305 = extract<15:8>(v2057)
  t306 = extract<63:56>(v2403)
  t307 = extract<55:48>(v2403)
  t308 = extract<47:40>(v2403)
  t309 = extract<39:32>(v2403)
  t310 = extract<31:24>(v2403)
  t311 = extract<23:16>(v2403)
  t312 = extract<15:8>(v2403)
  t313 = extract<63:56>(v2059)
  t314 = extract<55:48>(v2059)
  t315 = extract<47:40>(v2059)
  t316 = extract<39:32>(v2059)
  t317 = extract<31:24>(v2059)
  t318 = extract<23:16>(v2059)
  t319 = extract<15:8>(v2059)
  t320 = extract<63:56>(v2049)
  t321 = extract<55:48>(v2049)
  t322 = extract<47:40>(v2049)
  t323 = extract<39:32>(v2049)
  t324 = extract<31:24>(v2049)
  t325 = extract<23:16>(v2049)
  t326 = extract<15:8>(v2049)
  t327 = extract<63:56>(v2833)
  t328 = extract<55:48>(v2833)
  t329 = extract<47:40>(v2833)
  t330 = extract<39:32>(v2833)
  t331 = extract<31:24>(v2833)
  t332 = extract<23:16>(v2833)
  t333 = extract<15:8>(v2833)
  t334 = extract<63:56>(v3383)
  t335 = extract<55:48>(v3383)
  t336 = extract<47:40>(v3383)
  t337 = extract<39:32>(v3383)
  t338 = extract<31:24>(v3383)
  t339 = extract<23:16>(v3383)
  t340 = extract<15:8>(v3383)
  t341 = extract<63:56>(v3404)
  t342 = extract<55:48>(v3404)
  t343 = extract<47:40>(v3404)
  t344 = extract<39:32>(v3404)
  t345 = extract<31:24>(v3404)
  t346 = extract<23:16>(v3404)
  t347 = extract<15:8>(v3404)
  t348 = extract<63:56>(v3423)
  t349 = extract<55:48>(v3423)
  t350 = extract<47:40>(v3423)
  t351 = extract<39:32>(v3423)
  t352 = extract<31:24>(v3423)
  t353 = extract<23:16>(v3423)
  t354 = extract<15:8>(v3423)
  t355 = extract<63:56>(v3443)
  t356 = extract<55:48>(v3443)
  t357 = extract<47:40>(v3443)
  t358 = extract<39:32>(v3443)
  t359 = extract<31:24>(v3443)
  t360 = extract<23:16>(v3443)
  t361 = extract<15:8>(v3443)
  t362 = (v3856 - v3863)
  t363 = (extract<31:0>(v3882) & extract<31:0>(v3803))
  t364 = extract<63:56>(v3923)
  t365 = extract<55:48>(v3923)
  t366 = extract<47:40>(v3923)
  t367 = extract<39:32>(v3923)
  t368 = extract<31:24>(v3922)
  t369 = extract<23:16>(v3922)
  t370 = extract<15:8>(v3922)
  t371 = extract<63:56>(v3952)
  t372 = extract<55:48>(v3952)
  t373 = extract<47:40>(v3952)
  t374 = extract<39:32>(v3952)
  t375 = extract<31:24>(v3952)
  t376 = extract<23:16>(v3952)
  t377 = extract<15:8>(v3952)
  t378 = (extract<31:0>(v4325) & 0x1)
  t379 = extract<63:56>(v4328)
  t380 = extract<55:48>(v4328)
  t381 = extract<47:40>(v4328)
  t382 = extract<39:32>(v4328)
  t383 = extract<31:24>(v4327)
  t384 = extract<23:16>(v4327)
  t385 = extract<15:8>(v4327)
  t386 = extract<63:56>(v3994)
  t387 = extract<55:48>(v3994)
  t388 = extract<47:40>(v3994)
  t389 = extract<39:32>(v3994)
  t390 = extract<31:24>(v3994)
  t391 = extract<23:16>(v3994)
  t392 = extract<15:8>(v3994)
  t393 = extract<63:56>(v4314)
  t394 = extract<55:48>(v4314)
  t395 = extract<47:40>(v4314)
  t396 = extract<39:32>(v4314)
  t397 = extract<31:24>(v4314)
  t398 = extract<23:16>(v4314)
  t399 = extract<15:8>(v4314)
  t400 = extract<63:56>(v4454)
  t401 = extract<55:48>(v4454)
  t402 = extract<47:40>(v4454)
  t403 = extract<39:32>(v4454)
  t404 = extract<31:24>(v4454)
  t405 = extract<23:16>(v4454)
  t406 = extract<15:8>(v4454)
  t407 = extract<63:56>(v4450)
  t408 = extract<55:48>(v4450)
  t409 = extract<47:40>(v4450)
  t410 = extract<39:32>(v4450)
  t411 = extract<31:24>(v4450)
  t412 = extract<23:16>(v4450)
  t413 = extract<15:8>(v4450)
  t414 = extract<63:56>(v4747)
  t415 = extract<55:48>(v4747)
  t416 = extract<47:40>(v4747)
  t417 = extract<39:32>(v4747)
  t418 = extract<31:24>(v4747)
  t419 = extract<23:16>(v4747)
  t420 = extract<15:8>(v4747)
  t421 = (v4867 - v4874)
  t422 = extract<63:56>(v5452)
  t423 = extract<55:48>(v5452)
  t424 = extract<47:40>(v5452)
  t425 = extract<39:32>(v5452)
  t426 = extract<63:56>((v3423 + v5474))
  t427 = extract<55:48>((v3423 + v5474))
  t428 = extract<47:40>((v3423 + v5474))
  t429 = extract<39:32>((v3423 + v5474))
  t430 = extract<31:24>((v3423 + v5474))
  t431 = extract<23:16>((v3423 + v5474))
  t432 = extract<15:8>((v3423 + v5474))
  t433 = extract<63:56>(v5493)
  t434 = extract<55:48>(v5493)
  t435 = extract<47:40>(v5493)
  t436 = extract<39:32>(v5493)
  t437 = extract<31:24>(v5493)
  t438 = extract<23:16>(v5493)
  t439 = extract<15:8>(v5493)
  t440 = extract<63:56>(v5728)
  t441 = extract<55:48>(v5728)
  t442 = extract<47:40>(v5728)
  t443 = extract<39:32>(v5728)
  t444 = extract<31:24>(v5728)
  t445 = extract<23:16>(v5728)
  t446 = extract<15:8>(v5728)
  t447 = extract<63:56>(v5512)
  t448 = extract<55:48>(v5512)
  t449 = extract<47:40>(v5512)
  t450 = extract<39:32>(v5512)
  t451 = extract<31:24>(v5512)
  t452 = extract<23:16>(v5512)
  t453 = extract<15:8>(v5512)
  t454 = extract<63:56>(v5906)
  t455 = extract<55:48>(v5906)
  t456 = extract<47:40>(v5906)
  t457 = extract<39:32>(v5906)
  t458 = extract<31:24>(v5906)
  t459 = extract<23:16>(v5906)
  t460 = extract<15:8>(v5906)
  t461 = extract<63:56>(v5939)
  t462 = extract<55:48>(v5939)
  t463 = extract<47:40>(v5939)
  t464 = extract<39:32>(v5939)
  t465 = extract<31:24>(v5939)
  t466 = extract<23:16>(v5939)
  t467 = extract<15:8>(v5939)
  t468 = extract<63:56>(v5972)
  t469 = extract<55:48>(v5972)
  t470 = extract<47:40>(v5972)
  t471 = extract<39:32>(v5972)
  t472 = extract<31:24>(v5972)
  t473 = extract<23:16>(v5972)
  t474 = extract<15:8>(v5972)
  t475 = extract<63:56>(v6126)
  t476 = extract<55:48>(v6126)
  t477 = extract<47:40>(v6126)
  t478 = extract<39:32>(v6126)
  t479 = extract<31:24>(v6126)
  t480 = extract<23:16>(v6126)
  t481 = extract<15:8>(v6126)
  t482 = extract<63:56>(v6116)
  t483 = extract<55:48>(v6116)
  t484 = extract<47:40>(v6116)
  t485 = extract<39:32>(v6116)
  t486 = extract<31:24>(v6116)
  t487 = extract<23:16>(v6116)
  t488 = extract<15:8>(v6116)
  t489 = extract<63:56>(v6282)
  t490 = extract<55:48>(v6282)
  t491 = extract<47:40>(v6282)
  t492 = extract<39:32>(v6282)
  t493 = extract<31:24>(v6282)
  t494 = extract<23:16>(v6282)
  t495 = extract<15:8>(v6282)
  t496 = extract<63:56>(v6327)
  t497 = extract<55:48>(v6327)
  t498 = extract<47:40>(v6327)
  t499 = extract<39:32>(v6327)
  t500 = extract<31:24>(v6327)
  t501 = extract<23:16>(v6327)
  t502 = extract<15:8>(v6327)
  t503 = extract<63:56>(v6451)
  t504 = extract<55:48>(v6451)
  t505 = extract<47:40>(v6451)
  t506 = extract<39:32>(v6451)
  t507 = extract<31:24>(v6451)
  t508 = extract<23:16>(v6451)
  t509 = extract<15:8>(v6451)
  t510 = extract<63:56>(v6518)
  t511 = extract<55:48>(v6518)
  t512 = extract<47:40>(v6518)
  t513 = extract<39:32>(v6518)
  t514 = extract<31:24>(v6518)
  t515 = extract<23:16>(v6518)
  t516 = extract<15:8>(v6518)
  t517 = extract<63:56>(v6537)
  t518 = extract<55:48>(v6537)
  t519 = extract<47:40>(v6537)
  t520 = extract<39:32>(v6537)
  t521 = extract<31:24>(v6537)
  t522 = extract<23:16>(v6537)
  t523 = extract<15:8>(v6537)
  t524 = extract<63:56>(v6700)
  t525 = extract<55:48>(v6700)
  t526 = extract<47:40>(v6700)
  t527 = extract<39:32>(v6700)
  t528 = extract<31:24>(v6700)
  t529 = extract<23:16>(v6700)
  t530 = extract<15:8>(v6700)
  t531 = extract<63:56>(v6676)
  t532 = extract<55:48>(v6676)
  t533 = extract<47:40>(v6676)
  t534 = extract<39:32>(v6676)
  t535 = extract<31:24>(v6676)
  t536 = extract<23:16>(v6676)
  t537 = extract<15:8>(v6676)
  t538 = extract<63:56>(v6698)
  t539 = extract<55:48>(v6698)
  t540 = extract<47:40>(v6698)
  t541 = extract<39:32>(v6698)
  t542 = extract<31:24>(v6698)
  t543 = extract<23:16>(v6698)
  t544 = extract<15:8>(v6698)
  t545 = extract<63:56>(v6684)
  t546 = extract<55:48>(v6684)
  t547 = extract<47:40>(v6684)
  t548 = extract<39:32>(v6684)
  t549 = extract<31:24>(v6684)
  t550 = extract<23:16>(v6684)
  t551 = extract<15:8>(v6684)
  t552 = extract<63:56>(v6716)
  t553 = extract<55:48>(v6716)
  t554 = extract<47:40>(v6716)
  t555 = extract<39:32>(v6716)
  t556 = extract<31:24>(v6716)
  t557 = extract<23:16>(v6716)
  t558 = extract<15:8>(v6716)
  t559 = extract<63:56>(v6706)
  t560 = extract<55:48>(v6706)
  t561 = extract<47:40>(v6706)
  t562 = extract<39:32>(v6706)
  t563 = extract<31:24>(v6706)
  t564 = extract<23:16>(v6706)
  t565 = extract<15:8>(v6706)
  t566 = extract<63:56>(v6714)
  t567 = extract<55:48>(v6714)
  t568 = extract<47:40>(v6714)
  t569 = extract<39:32>(v6714)
  t570 = extract<31:24>(v6714)
  t571 = extract<23:16>(v6714)
  t572 = extract<15:8>(v6714)
  t573 = extract<63:56>(v6917)
  t574 = extract<55:48>(v6917)
  t575 = extract<47:40>(v6917)
  t576 = extract<39:32>(v6917)
  t577 = extract<31:24>(v6917)
  t578 = extract<23:16>(v6917)
  t579 = extract<15:8>(v6917)
  t580 = extract<63:56>(v6944)
  t581 = extract<55:48>(v6944)
  t582 = extract<47:40>(v6944)
  t583 = extract<39:32>(v6944)
  t584 = extract<31:24>(v6944)
  t585 = extract<23:16>(v6944)
  t586 = extract<15:8>(v6944)
  t587 = extract<63:56>(v6980)
  t588 = extract<55:48>(v6980)
  t589 = extract<47:40>(v6980)
  t590 = extract<39:32>(v6980)
  t591 = extract<31:24>(v6980)
  t592 = extract<23:16>(v6980)
  t593 = extract<15:8>(v6980)
  t594 = extract<7:0>(v7009)
  t595 = (0x2 * extract<7:0>(v7009))
  t596 = (0x3 * extract<7:0>(v7009))
  t597 = (0x4 * extract<7:0>(v7009))
  t598 = (0x5 * extract<7:0>(v7009))
  t599 = (0x6 * extract<7:0>(v7009))
  t600 = (0x7 * extract<7:0>(v7009))
  t601 = (0x8 * extract<7:0>(v7009))
  t602 = (0x9 * extract<7:0>(v7009))
  t603 = (0xa * extract<7:0>(v7009))
  t604 = (0xb * extract<7:0>(v7009))
  t605 = (0xc * extract<7:0>(v7009))
  t606 = (0xd * extract<7:0>(v7009))
  t607 = (0xe * extract<7:0>(v7009))
  t608 = (0xf * extract<7:0>(v7009))
  t609 = (0x10 * extract<7:0>(v7009))
  t610 = (0x11 * extract<7:0>(v7009))
  t611 = (0x12 * extract<7:0>(v7009))
  t612 = (0x13 * extract<7:0>(v7009))
  t613 = (0x14 * extract<7:0>(v7009))
  t614 = (0x15 * extract<7:0>(v7009))
  t615 = (0x16 * extract<7:0>(v7009))
  t616 = (0x17 * extract<7:0>(v7009))
  t617 = (0x18 * extract<7:0>(v7009))
  t618 = (0x19 * extract<7:0>(v7009))
  t619 = (0x1a * extract<7:0>(v7009))
  t620 = (0x1b * extract<7:0>(v7009))
  t621 = (0x1c * extract<7:0>(v7009))
  t622 = (0x1d * extract<7:0>(v7009))
  t623 = (0x1e * extract<7:0>(v7009))
  t624 = (0x1f * extract<7:0>(v7009))
  t625 = (0x20 * extract<7:0>(v7009))
  t626 = (0x21 * extract<7:0>(v7009))
  t627 = (0x22 * extract<7:0>(v7009))
  t628 = (0x23 * extract<7:0>(v7009))
  t629 = (0x24 * extract<7:0>(v7009))
  t630 = (0x25 * extract<7:0>(v7009))
  t631 = (0x26 * extract<7:0>(v7009))
  t632 = (0x27 * extract<7:0>(v7009))
  t633 = (0x28 * extract<7:0>(v7009))
  t634 = (0x29 * extract<7:0>(v7009))
  t635 = (0x2a * extract<7:0>(v7009))
  t636 = (0x2b * extract<7:0>(v7009))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14015f3b2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1407b3dcd: mov rbp, rsp
    rbp = v2809;

    // 0x1407b3dd7: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1407b3ddf: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x1407b3de7: mov r15, qword ptr [r12 + 0x1a8]
    r15 = v2755;

    // 0x1407b3def: mov rsi, qword ptr [r12 + 0x1b0]
    rsi = v2770;

    // 0x1407b3e0b: mov rax, rcx
    rax = v2848;

    // 0x1407b3e0e: sub rax, r10
    rax = t1;

    // 0x1407b3e11: sub rax, r8
    rax = t2;

    // 0x1407b3e1e: add rdi, rax
    rdi = t3;

    // 0x1407b3e2e: seta bl
    rbx = t4;

    // 0x1407b3e56: mov rdx, rsi
    rdx = v2837;

    // 0x1407b3e65: add r8, r10
    r8 = t5;

    // 0x1407b3e68: mov r13, r10
    r13 = v2833;

    // 0x1407b3e6f: add r8, rdi
    r8 = v2947;

    // 0x1407b3e8c: mov r14, rdi
    r14 = v2987;

    // 0x1407b3eba: add rax, rdi
    rax = v3047;

    // 0x1407b3ecb: mov rax, r15
    rax = v2835;

    // 0x1407b3ece: mov r9, r15
    r9 = v2835;

    // 0x1407b3ed8: mov rcx, r9
    rcx = v3087;

    // 0x1407b3edf: mov rsi, r9
    rsi = v3087;

    // 0x1407b3ef6: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1407b3f2a: mov r9, r15
    r9 = v2835;

    // 0x1407b3f34: mov rcx, r9
    rcx = v3189;

    // 0x1407b3f3b: mov r15, r9
    r15 = v3189;

    // 0x1407b3f4f: mov r11, rax
    r11 = v3076;

    // 0x1407b3f59: mov rcx, r11
    rcx = v3229;

    // 0x1407b3f60: mov rbx, r11
    rbx = v3229;

    // 0x1407b3f92: mov r10, rax
    r10 = v3076;

    // 0x1407b3fa3: mov rcx, r10
    rcx = v3318;

    // 0x1407b3faa: mov r11, r10
    r11 = v3318;

    // 0x1407b3fd8: add rdi, r13
    rdi = t6;

    // 0x1407b3fec: sub r10, rdi
    r10 = t7;

    // 0x1407b3ff3: xor r14, qword ptr [r12 + 0x100]
    r14 = t8;

    // 0x1407b4002: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1407b400a: add rdi, r10
    rdi = t9;

    // 0x1407b403a: mov r10, rax
    r10 = v3076;

    // 0x1407b4044: mov rcx, r10
    rcx = v3517;

    // 0x1407b404b: mov r11, r10
    r11 = v3517;

    // 0x1407b407a: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1407b4089: mov r11, rsi
    r11 = v3596;

    // 0x1407b408c: xor r11, r10
    r11 = t10;

    // 0x1407b408f: imul r11, r10
    r11 = t11;

    // 0x1407b4093: mov rcx, r11
    rcx = v3609;

    // 0x1407b4096: shr rcx, 0x3c
    rcx = t12;

    // 0x1407b409a: mov r9, r11
    r9 = v3609;

    // 0x1407b409d: shr r9, 0x20
    r9 = t13;

    // 0x1407b40a1: shr r9, cl
    r9 = t14;

    // 0x1407b40ae: mov r14, rsi
    r14 = v3596;

    // 0x1407b40b1: xor r14, rbx
    r14 = t15;

    // 0x1407b40b4: imul r14, rbx
    r14 = t16;

    // 0x1407b40b8: mov rcx, r14
    rcx = v3649;

    // 0x1407b40bb: shr rcx, 0x3c
    rcx = t17;

    // 0x1407b40bf: mov r13, r12
    r13 = v2673;

    // 0x1407b40c2: mov r12, r14
    r12 = v3649;

    // 0x1407b40c5: shr r12, 0x20
    r12 = t18;

    // 0x1407b40c9: shr r12, cl
    r12 = t19;

    // 0x1407b40cc: xor r9, r11
    r9 = t20;

    // 0x1407b40cf: imul r9, r10
    r9 = t21;

    // 0x1407b40d3: xor r12, r14
    r12 = t22;

    // 0x1407b40d6: imul r12, rbx
    r12 = t23;

    // 0x1407b40da: xor r12, r9
    r12 = t24;

    // 0x1407b40e7: xor r10, r12
    r10 = t25;

    // 0x1407b40f4: mov rbx, rsi
    rbx = v3596;

    // 0x1407b40f7: xor rbx, r11
    rbx = t26;

    // 0x1407b40fa: imul rbx, r11
    rbx = t27;

    // 0x1407b40fe: mov rcx, rbx
    rcx = v3729;

    // 0x1407b4101: shr rcx, 0x3c
    rcx = t28;

    // 0x1407b4105: mov r14, rbx
    r14 = v3729;

    // 0x1407b4108: shr r14, 0x20
    r14 = t29;

    // 0x1407b410c: shr r14, cl
    r14 = t30;

    // 0x1407b410f: xor r14, rbx
    r14 = t31;

    // 0x1407b4112: imul r14, r11
    r14 = t32;

    // 0x1407b4116: xor r14, r9
    r14 = t33;

    // 0x1407b4123: xor rcx, r14
    rcx = t34;

    // 0x1407b412c: or rcx, r10
    rcx = t35;

    // 0x1407b412f: sete bl
    rbx = t36;

    // 0x1407b413c: mov r11, rsi
    r11 = v3596;

    // 0x1407b413f: xor r11, r10
    r11 = t37;

    // 0x1407b4142: imul r11, r10
    r11 = t38;

    // 0x1407b4146: mov rcx, r11
    rcx = v3816;

    // 0x1407b4149: shr rcx, 0x3c
    rcx = t39;

    // 0x1407b414d: mov r14, r11
    r14 = v3816;

    // 0x1407b4150: shr r14, 0x20
    r14 = t40;

    // 0x1407b4154: shr r14, cl
    r14 = t41;

    // 0x1407b4157: xor r14, r11
    r14 = t42;

    // 0x1407b415a: imul r14, r10
    r14 = t43;

    // 0x1407b415e: xor r14, r9
    r14 = t44;

    // 0x1407b4171: sete r10b
    r10 = t45;

    // 0x1407b4175: mov rax, r10
    rax = v3880;

    // 0x1407b4182: xor rsi, r10
    rsi = t46;

    // 0x1407b4185: imul rsi, r10
    rsi = t47;

    // 0x1407b4189: mov rcx, rsi
    rcx = v3893;

    // 0x1407b418c: shr rcx, 0x3c
    rcx = t48;

    // 0x1407b4190: mov r11, rsi
    r11 = v3893;

    // 0x1407b4193: shr r11, 0x20
    r11 = t49;

    // 0x1407b4197: shr r11, cl
    r11 = t50;

    // 0x1407b419a: and eax, ebx
    rax = t51;

    // 0x1407b41a0: xor r11, rsi
    r11 = t52;

    // 0x1407b41a3: imul r11, r10
    r11 = t53;

    // 0x1407b41a7: xor r11, r9
    r11 = t54;

    // 0x1407b41b1: mov rcx, r11
    rcx = v3952;

    // 0x1407b41b4: sub rcx, rdi
    rcx = v3970;

    // 0x1407b41c1: add rsi, rcx
    rsi = t55;

    // 0x1407b41c4: imul rsi, rax
    rsi = t56;

    // 0x1407b41c8: add rsi, rdi
    rsi = v3990;

    // 0x1407b41cb: mov rdi, qword ptr [r13 + 0x88]
    rdi = v2058;

    // 0x1407b41dc: mov rbx, rdi
    rbx = v4002;

    // 0x1407b41df: xor rbx, r10
    rbx = t57;

    // 0x1407b41e2: imul rbx, r10
    rbx = t58;

    // 0x1407b41e6: mov rcx, rbx
    rcx = v4015;

    // 0x1407b41e9: shr rcx, 0x3c
    rcx = t59;

    // 0x1407b41ed: mov r11, rbx
    r11 = v4015;

    // 0x1407b41f0: shr r11, 0x20
    r11 = t60;

    // 0x1407b41f4: shr r11, cl
    r11 = t61;

    // 0x1407b4201: mov r12, rdi
    r12 = v4002;

    // 0x1407b4204: xor r12, r14
    r12 = t62;

    // 0x1407b4207: imul r12, r14
    r12 = t63;

    // 0x1407b420b: mov rcx, r12
    rcx = v4055;

    // 0x1407b420e: shr rcx, 0x3c
    rcx = t64;

    // 0x1407b4212: mov r9, r12
    r9 = v4055;

    // 0x1407b4215: shr r9, 0x20
    r9 = t65;

    // 0x1407b4219: shr r9, cl
    r9 = t66;

    // 0x1407b421c: xor r11, rbx
    r11 = t67;

    // 0x1407b421f: imul r11, r10
    r11 = t68;

    // 0x1407b4223: xor r9, r12
    r9 = t69;

    // 0x1407b4226: imul r9, r14
    r9 = t70;

    // 0x1407b422a: xor r11, r9
    r11 = t71;

    // 0x1407b4237: xor r10, r11
    r10 = t72;

    // 0x1407b4244: mov rbx, rdi
    rbx = v4002;

    // 0x1407b4247: xor rbx, r11
    rbx = t73;

    // 0x1407b424a: imul rbx, r11
    rbx = t74;

    // 0x1407b424e: mov rcx, rbx
    rcx = v4133;

    // 0x1407b4251: shr rcx, 0x3c
    rcx = t75;

    // 0x1407b4255: mov r14, rbx
    r14 = v4133;

    // 0x1407b4258: shr r14, 0x20
    r14 = t76;

    // 0x1407b425c: shr r14, cl
    r14 = t77;

    // 0x1407b425f: xor r14, rbx
    r14 = t78;

    // 0x1407b4262: imul r14, r11
    r14 = t79;

    // 0x1407b4266: xor r14, r9
    r14 = t80;

    // 0x1407b4273: xor r11, r14
    r11 = t81;

    // 0x1407b4280: mov r14, rdi
    r14 = v4002;

    // 0x1407b4283: xor r14, rbx
    r14 = t82;

    // 0x1407b4286: imul r14, rbx
    r14 = t83;

    // 0x1407b428a: mov rcx, r14
    rcx = v4200;

    // 0x1407b428d: shr rcx, 0x3c
    rcx = t84;

    // 0x1407b4291: mov r12, r14
    r12 = v4200;

    // 0x1407b4294: shr r12, 0x20
    r12 = t85;

    // 0x1407b4298: shr r12, cl
    r12 = t86;

    // 0x1407b429b: or r11, r10
    r11 = t87;

    // 0x1407b429e: xor r12, r14
    r12 = t88;

    // 0x1407b42a1: imul r12, rbx
    r12 = t89;

    // 0x1407b42a5: xor r12, r9
    r12 = t90;

    // 0x1407b42b2: xor rcx, r12
    rcx = t91;

    // 0x1407b42b5: mov r12, rdx
    r12 = v2930;

    // 0x1407b42d8: sub r10, rsi
    r10 = t92;

    // 0x1407b42db: imul r10, rax
    r10 = v4302;

    // 0x1407b42df: mov rbx, r10
    rbx = v4310;

    // 0x1407b42e2: or rcx, r11
    rcx = t93;

    // 0x1407b42ea: sete al
    rax = t94;

    // 0x1407b42ed: and eax, edx
    rax = t95;

    // 0x1407b4300: xor rdi, rdx
    rdi = t96;

    // 0x1407b4303: imul rdi, rdx
    rdi = t97;

    // 0x1407b4307: mov rcx, rdi
    rcx = v4355;

    // 0x1407b430a: shr rcx, 0x3c
    rcx = t98;

    // 0x1407b430e: mov r10, rdi
    r10 = v4355;

    // 0x1407b4311: shr r10, 0x20
    r10 = t99;

    // 0x1407b4315: shr r10, cl
    r10 = t100;

    // 0x1407b4318: xor r10, rdi
    r10 = t101;

    // 0x1407b431b: imul r10, rdx
    r10 = t102;

    // 0x1407b431f: xor r10, r9
    r10 = t103;

    // 0x1407b4326: sub r10, rsi
    r10 = t104;

    // 0x1407b432d: sub r10, rbx
    r10 = t105;

    // 0x1407b433a: add r15, r10
    r15 = t106;

    // 0x1407b433d: imul r15, rax
    r15 = t107;

    // 0x1407b4341: lea rax, [rbx + r15]
    rax = t108;

    // 0x1407b4350: lea rcx, [rax + rsi]
    rcx = t109;

    // 0x1407b435e: sub rsi, rcx
    rsi = t110;

    // 0x1407b4361: mov rdx, qword ptr [r13 + 0x158]
    rdx = v2059;

    // 0x1407b4372: mov r11, rdx
    r11 = v4490;

    // 0x1407b4375: xor r11, r10
    r11 = t111;

    // 0x1407b4378: imul r11, r10
    r11 = t112;

    // 0x1407b437c: mov rcx, r11
    rcx = v4503;

    // 0x1407b437f: shr rcx, 0x3c
    rcx = t113;

    // 0x1407b4383: mov rdi, r11
    rdi = v4503;

    // 0x1407b4386: shr rdi, 0x20
    rdi = t114;

    // 0x1407b438a: shr rdi, cl
    rdi = t115;

    // 0x1407b4397: mov r14, rdx
    r14 = v4490;

    // 0x1407b439a: xor r14, rbx
    r14 = t116;

    // 0x1407b439d: imul r14, rbx
    r14 = t117;

    // 0x1407b43a1: mov rcx, r14
    rcx = v4543;

    // 0x1407b43a4: shr rcx, 0x3c
    rcx = t118;

    // 0x1407b43a8: mov r9, r14
    r9 = v4543;

    // 0x1407b43ab: shr r9, 0x20
    r9 = t119;

    // 0x1407b43af: shr r9, cl
    r9 = t120;

    // 0x1407b43b2: xor rdi, r11
    rdi = t121;

    // 0x1407b43b5: imul rdi, r10
    rdi = t122;

    // 0x1407b43b9: xor r9, r14
    r9 = t123;

    // 0x1407b43bc: imul r9, rbx
    r9 = t124;

    // 0x1407b43c0: xor rdi, r9
    rdi = t125;

    // 0x1407b43cd: xor r10, rdi
    r10 = t126;

    // 0x1407b43da: mov r11, rdx
    r11 = v4490;

    // 0x1407b43dd: xor r11, rdi
    r11 = t127;

    // 0x1407b43e0: imul r11, rdi
    r11 = t128;

    // 0x1407b43e4: mov rcx, r11
    rcx = v4621;

    // 0x1407b43e7: shr rcx, 0x3c
    rcx = t129;

    // 0x1407b43eb: mov rbx, r11
    rbx = v4621;

    // 0x1407b43ee: shr rbx, 0x20
    rbx = t130;

    // 0x1407b43f2: shr rbx, cl
    rbx = t131;

    // 0x1407b43f5: xor rbx, r11
    rbx = t132;

    // 0x1407b43f8: imul rbx, rdi
    rbx = t133;

    // 0x1407b43fc: xor rbx, r9
    rbx = t134;

    // 0x1407b4409: xor rcx, rbx
    rcx = t135;

    // 0x1407b4428: or rcx, r10
    rcx = t136;

    // 0x1407b4432: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x1407b443a: mov rax, qword ptr [r13 + 8]
    rax = v2048;

    // 0x1407b4445: mov rdi, qword ptr [r13 + 0x198]
    rdi = v2729;

    // 0x1407b444c: mov rax, qword ptr [r13 + 0x1a0]
    rax = v2742;

    // 0x1407b446c: sete bl
    rbx = t137;

    // 0x1407b4479: mov r10, rdx
    r10 = v4490;

    // 0x1407b447c: xor r10, r8
    r10 = t138;

    // 0x1407b447f: imul r10, r8
    r10 = t139;

    // 0x1407b4483: mov rcx, r10
    rcx = v4803;

    // 0x1407b4486: shr rcx, 0x3c
    rcx = t140;

    // 0x1407b448a: mov r11, r10
    r11 = v4803;

    // 0x1407b448d: shr r11, 0x20
    r11 = t141;

    // 0x1407b4491: shr r11, cl
    r11 = t142;

    // 0x1407b449e: mov rax, qword ptr [rbp - 0x48]
    rax = v3055;

    // 0x1407b44a2: mov r13, qword ptr [rbp - 0x40]
    r13 = v3148;

    // 0x1407b44aa: xor r11, r10
    r11 = t143;

    // 0x1407b44ad: imul r11, r8
    r11 = t144;

    // 0x1407b44b4: xor r11, r9
    r11 = t145;

    // 0x1407b44ca: sete r14b
    r14 = t146;

    // 0x1407b44e2: xor rdx, rax
    rdx = t147;

    // 0x1407b44e5: imul rdx, rax
    rdx = t148;

    // 0x1407b44e9: mov rcx, rdx
    rcx = v4917;

    // 0x1407b44ec: shr rcx, 0x3c
    rcx = t149;

    // 0x1407b44f0: mov r8, rdx
    r8 = v4917;

    // 0x1407b44f3: shr r8, 0x20
    r8 = t150;

    // 0x1407b44f7: shr r8, cl
    r8 = t151;

    // 0x1407b44fa: xor r8, rdx
    r8 = t152;

    // 0x1407b44fd: imul r8, rax
    r8 = t153;

    // 0x1407b4501: xor r8, r9
    r8 = t154;

    // 0x1407b4504: sub r8, qword ptr [rbp - 0x18]
    r8 = t155;

    // 0x1407b4508: sub r8, qword ptr [rbp - 8]
    r8 = t156;

    // 0x1407b450c: sub r8, r15
    r8 = t157;

    // 0x1407b450f: sub r8, rsi
    r8 = v4980;

    // 0x1407b451c: add rax, r8
    rax = t158;

    // 0x1407b451f: mov rsi, rax
    rsi = v4998;

    // 0x1407b452c: mov r11, qword ptr [rbp - 0x88]
    r11 = v3076;

    // 0x1407b4533: mov r8, r11
    r8 = v5010;

    // 0x1407b453d: mov rcx, r8
    rcx = v5021;

    // 0x1407b4544: mov rdx, r8
    rdx = v5021;

    // 0x1407b4558: mov r10, r11
    r10 = v5010;

    // 0x1407b4562: mov rcx, r10
    rcx = v5061;

    // 0x1407b4569: mov rbx, r10
    rbx = v5061;

    // 0x1407b459b: mov r9, r11
    r9 = v5010;

    // 0x1407b45a5: mov rcx, r9
    rcx = v5139;

    // 0x1407b45ac: mov r10, r9
    r10 = v5139;

    // 0x1407b45e8: mov r8, r11
    r8 = v5010;

    // 0x1407b45f2: mov rcx, r8
    rcx = v5230;

    // 0x1407b45f9: mov r9, r8
    r9 = v5230;

    // 0x1407b4622: mov rsi, rcx
    rsi = v5301;

    // 0x1407b462f: mov r9, r11
    r9 = v5010;

    // 0x1407b4639: mov rcx, r9
    rcx = v5316;

    // 0x1407b4640: mov rax, r9
    rax = v5316;

    // 0x1407b4667: mov r9, qword ptr [rbp - 0x80]
    r9 = v2930;

    // 0x1407b4672: mov r12, qword ptr [rbp - 0x78]
    r12 = v4734;

    // 0x1407b4676: mov rcx, r12
    rcx = v5402;

    // 0x1407b467c: mov rsi, rdx
    rsi = v5394;

    // 0x1407b4690: mov r13, qword ptr [rbp - 0xb8]
    r13 = v4747;

    // 0x1407b4697: sub r13, rdi
    r13 = t159;

    // 0x1407b469a: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3578;

    // 0x1407b46a2: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3923;

    // 0x1407b46a6: or rdx, rbx
    rdx = v5450;

    // 0x1407b46ad: imul rdx, r13
    rdx = t160;

    // 0x1407b46b1: mov r10, qword ptr [rbp - 0x70]
    r10 = v3404;

    // 0x1407b46bc: add r10, rdi
    r10 = t161;

    // 0x1407b46c3: lea r11, [rdi + rdx]
    r11 = t162;

    // 0x1407b46ce: sub rdi, r8
    rdi = v5525;

    // 0x1407b46eb: mov r14, qword ptr [rbp - 0x50]
    r14 = v2833;

    // 0x1407b46ef: sub r14, rsi
    r14 = t163;

    // 0x1407b46f2: add r14, rdi
    r14 = t164;

    // 0x1407b46f5: imul r15, rbx
    r15 = t165;

    // 0x1407b46f9: sub r14, r8
    r14 = v5570;

    // 0x1407b46fc: sub r14, r15
    r14 = t166;

    // 0x1407b46ff: add r15, r8
    r15 = v5578;

    // 0x1407b4702: sub rcx, r15
    rcx = t167;

    // 0x1407b4705: add rcx, rax
    rcx = t168;

    // 0x1407b4708: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3994;

    // 0x1407b470c: sub rax, rsi
    rax = t169;

    // 0x1407b470f: sub rax, qword ptr [rbp - 8]
    rax = t170;

    // 0x1407b4713: sub rax, qword ptr [rbp - 0xb0]
    rax = t171;

    // 0x1407b471a: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4701;

    // 0x1407b4721: sub rax, r8
    rax = v5640;

    // 0x1407b4724: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5195;

    // 0x1407b472b: sub rax, r10
    rax = v5650;

    // 0x1407b4738: add rdi, rax
    rdi = t172;

    // 0x1407b473b: mov rax, rsi
    rax = v5622;

    // 0x1407b473e: add rax, r12
    rax = t173;

    // 0x1407b4741: add rax, qword ptr [rbp - 0x38]
    rax = t174;

    // 0x1407b4745: add rax, r8
    rax = v5688;

    // 0x1407b4748: add rax, r10
    rax = v5696;

    // 0x1407b4755: add rsi, rax
    rsi = t175;

    // 0x1407b4758: mov r8, qword ptr [rbp - 0x10]
    r8 = v5347;

    // 0x1407b4760: add rsi, rdi
    rsi = v5714;

    // 0x1407b4767: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4777;

    // 0x1407b476f: sub rbx, r11
    rbx = t176;

    // 0x1407b4772: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4287;

    // 0x1407b4779: imul rbx, r10
    rbx = v5760;

    // 0x1407b477d: add rdx, rbx
    rdx = t177;

    // 0x1407b4780: sub r13, rdx
    r13 = t178;

    // 0x1407b4783: mov rsi, r13
    rsi = v5782;

    // 0x1407b4786: mov r12, r13
    r12 = v5782;

    // 0x1407b4789: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4328;

    // 0x1407b4790: imul rsi, rdx
    rsi = t179;

    // 0x1407b47a1: sub rax, r11
    rax = t180;

    // 0x1407b47a4: sub rax, rbx
    rax = t181;

    // 0x1407b47a7: sub rax, rsi
    rax = t182;

    // 0x1407b47b4: add r9, rax
    r9 = t183;

    // 0x1407b47c1: add r11, r14
    r11 = t184;

    // 0x1407b47c9: sub rcx, r11
    rcx = v5614;

    // 0x1407b47d6: add rax, rcx
    rax = t185;

    // 0x1407b47fa: add rax, r13
    rax = v5896;

    // 0x1407b47fd: imul rax, qword ptr [rbp - 0x60]
    rax = t186;

    // 0x1407b4806: sub r13, rax
    r13 = t187;

    // 0x1407b4813: add rax, r13
    rax = t188;

    // 0x1407b4816: imul rax, r10
    rax = v5931;

    // 0x1407b481e: sub r13, rax
    r13 = t189;

    // 0x1407b482b: add rax, r13
    rax = t190;

    // 0x1407b482e: imul rax, rdx
    rax = t191;

    // 0x1407b4836: sub r13, rax
    r13 = t192;

    // 0x1407b4843: add r14, r13
    r14 = t193;

    // 0x1407b4846: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4688;

    // 0x1407b484e: sub r13, r14
    r13 = v5987;

    // 0x1407b485b: add r8, r13
    r8 = t194;

    // 0x1407b485e: mov rax, qword ptr [rbp - 0x48]
    rax = v4890;

    // 0x1407b4866: sub r13, r8
    r13 = v6011;

    // 0x1407b4873: add r13, rdx
    r13 = t195;

    // 0x1407b4876: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5347;

    // 0x1407b487e: or rdx, rax
    rdx = v6029;

    // 0x1407b4881: add rbx, qword ptr [rbp - 0x30]
    rbx = t196;

    // 0x1407b4885: sub r12, rsi
    r12 = t197;

    // 0x1407b4888: add rbx, rsi
    rbx = t198;

    // 0x1407b488f: mov rsi, rcx
    rsi = v6005;

    // 0x1407b4892: sub r12, r9
    r12 = v6074;

    // 0x1407b4895: add rbx, r9
    rbx = v6082;

    // 0x1407b489c: add rbx, r12
    rbx = v6104;

    // 0x1407b489f: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3662;

    // 0x1407b48a6: mov rax, qword ptr [rbp - 8]
    rax = v5728;

    // 0x1407b48b3: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3443;

    // 0x1407b48ba: mov rax, qword ptr [rbp - 0x40]
    rax = v5452;

    // 0x1407b48be: imul rax, rbx
    rax = t199;

    // 0x1407b48c2: mov rdi, qword ptr [rbp - 0x98]
    rdi = t200;

    // 0x1407b48c9: sub rdi, rax
    rdi = t201;

    // 0x1407b48cc: imul rdi, r10
    rdi = v6160;

    // 0x1407b48d0: lea r9, [rax + rdi]
    r9 = t202;

    // 0x1407b48d4: mov r10, rax
    r10 = v6154;

    // 0x1407b48d7: sub rbx, r9
    rbx = t203;

    // 0x1407b48da: mov rcx, rbx
    rcx = v6176;

    // 0x1407b48dd: imul rcx, qword ptr [rbp - 0x90]
    rcx = t204;

    // 0x1407b48e5: mov rax, qword ptr [rbp - 0x70]
    rax = v5493;

    // 0x1407b48e9: sub rax, r10
    rax = t205;

    // 0x1407b48ec: sub rax, rdi
    rax = t206;

    // 0x1407b48ef: sub rax, rcx
    rax = t207;

    // 0x1407b48f6: mov rdi, rsi
    rdi = v6094;

    // 0x1407b48f9: sub rbx, rcx
    rbx = t208;

    // 0x1407b48fc: sub rbx, rax
    rbx = v6222;

    // 0x1407b48ff: mov rsi, rax
    rsi = v6216;

    // 0x1407b4906: mov rax, qword ptr [rbp - 0xe8]
    rax = v3383;

    // 0x1407b490d: add rax, r9
    rax = t209;

    // 0x1407b4910: add rax, rcx
    rax = t210;

    // 0x1407b4913: add rax, rsi
    rax = v6254;

    // 0x1407b4916: mov rcx, rax
    rcx = v6262;

    // 0x1407b4923: add rax, rcx
    rax = t211;

    // 0x1407b4926: add rax, rbx
    rax = v6274;

    // 0x1407b4931: add r15, qword ptr [rbp - 0x58]
    r15 = t212;

    // 0x1407b4935: add r15, r11
    r15 = v6301;

    // 0x1407b4942: add rax, r15
    rax = t213;

    // 0x1407b4945: add rax, qword ptr [rbp - 0x38]
    rax = v6319;

    // 0x1407b495f: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3125;

    // 0x1407b4966: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4762;

    // 0x1407b4980: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3923;

    // 0x1407b4984: imul r9, rsi
    r9 = t214;

    // 0x1407b4988: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4734;

    // 0x1407b498c: mov r10, rdx
    r10 = v6391;

    // 0x1407b4992: sub r10, r9
    r10 = t215;

    // 0x1407b499f: add r11, r10
    r11 = t216;

    // 0x1407b49a9: add rax, r9
    rax = t217;

    // 0x1407b49b6: add r9, rax
    r9 = t218;

    // 0x1407b49b9: add r9, r11
    r9 = v6443;

    // 0x1407b49d5: mov rbx, rcx
    rbx = v6355;

    // 0x1407b49d8: mov r11, qword ptr [rbp - 0x88]
    r11 = v3076;

    // 0x1407b49ef: imul r10, rsi
    r10 = t219;

    // 0x1407b4a00: add r11, r10
    r11 = t220;

    // 0x1407b4a0b: add rax, qword ptr [rbp - 0xd8]
    rax = t221;

    // 0x1407b4a1a: mov rax, qword ptr [rbp - 0x68]
    rax = v3578;

    // 0x1407b4a2c: add rax, rbx
    rax = v6482;

    // 0x1407b4a2f: add rax, qword ptr [rbp - 0x18]
    rax = t222;

    // 0x1407b4a33: add rax, qword ptr [rbp - 0x50]
    rax = t223;

    // 0x1407b4a37: add rax, qword ptr [rbp - 0x28]
    rax = t224;

    // 0x1407b4a3b: add rax, r14
    rax = v6588;

    // 0x1407b4a3e: add rax, r8
    rax = v6596;

    // 0x1407b4a41: add rax, r13
    rax = v6604;

    // 0x1407b4a4e: add rcx, rax
    rcx = t225;

    // 0x1407b4a51: add rcx, qword ptr [rbp - 8]
    rcx = t226;

    // 0x1407b4a5c: pop rbp
    rbp = v2057;

    // 0x1403ad442: mov rsp, r12
    rsp = v6124;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6116;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    rdx = v6282;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c11ed: mov rdi, rdx
    rdi = v6720;

    // 0x1401c11f0: mov rsi, rcx
    rsi = v6664;

    // 0x1401c11fd: movabs rbx, 0xd0fcce918b3993b7
    rbx = 0xd0fcce918b3993b7;

    // 0x1401c1225: imul rdx, rax
    rdx = t227;

    // 0x1401c1229: mov r12, rdx
    r12 = v6860;

    // 0x1401c122c: shr r12, 0x20
    r12 = t228;

    // 0x1401c1230: mov rcx, rdx
    rcx = v6860;

    // 0x1401c1233: shr rcx, 0x3c
    rcx = t229;

    // 0x1401c1237: shr r12, cl
    r12 = t230;

    // 0x1401c123a: movabs r15, 0x34b14bc47862bad7
    r15 = 0x34b14bc47862bad7;

    // 0x1401c1244: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c124e: xor r12, rdx
    r12 = t231;

    // 0x1401c1251: imul r12, rax
    r12 = t232;

    // 0x1401c1255: xor r12, rdi
    r12 = t233;

    // 0x1401c1258: imul r8, r12
    r8 = t234;

    // 0x1401c1263: neg r8
    r8 = t235;

    // 0x1401c126f: imul r9, r12
    r9 = t236;

    // 0x1401c127a: neg r9
    r9 = t237;

    // 0x1401c1282: mov rdx, qword ptr [rax + r9]
    rdx = 0x0;

    // 0x1401c1290: imul rax, r12
    rax = t238;

    // 0x1401c129e: xor r8, rdi
    r8 = t239;

    // 0x1401c12a1: xor r8, rax
    r8 = t240;

    // 0x1401c12a4: mov r9, rcx
    r9 = v6936;

    // 0x1401c12a7: and r9, r10
    r9 = 0x0;

    // 0x1401c12aa: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c12ae: imul r14, r12
    r14 = t241;

    // 0x1401c12b9: sub rax, r14
    rax = t242;

    // 0x1401c12c1: call rax
    rsp = 0x7fff001fef58;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t243;
    *(uint8_t*)0x7fff001fee4e = t244;
    *(uint8_t*)0x7fff001fee4d = t245;
    *(uint8_t*)0x7fff001fee4c = t246;
    *(uint8_t*)0x7fff001fee4b = t247;
    *(uint8_t*)0x7fff001fee4a = t248;
    *(uint8_t*)0x7fff001fee49 = t249;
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
    *(uint8_t*)0x7fff001fee77 = t250;
    *(uint8_t*)0x7fff001fee76 = t251;
    *(uint8_t*)0x7fff001fee75 = t252;
    *(uint8_t*)0x7fff001fee74 = t253;
    *(uint8_t*)0x7fff001fee73 = t254;
    *(uint8_t*)0x7fff001fee72 = t255;
    *(uint8_t*)0x7fff001fee71 = t256;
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
    *(uint8_t*)0x7fff001fee97 = t257;
    *(uint8_t*)0x7fff001fee96 = t258;
    *(uint8_t*)0x7fff001fee95 = t259;
    *(uint8_t*)0x7fff001fee94 = t260;
    *(uint8_t*)0x7fff001fee93 = t261;
    *(uint8_t*)0x7fff001fee92 = t262;
    *(uint8_t*)0x7fff001fee91 = t263;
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
    *(uint8_t*)0x7fff001feecf = t264;
    *(uint8_t*)0x7fff001feece = t265;
    *(uint8_t*)0x7fff001feecd = t266;
    *(uint8_t*)0x7fff001feecc = t267;
    *(uint8_t*)0x7fff001feecb = t268;
    *(uint8_t*)0x7fff001feeca = t269;
    *(uint8_t*)0x7fff001feec9 = t270;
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
    *(uint8_t*)0x7fff001fee27 = t271;
    *(uint8_t*)0x7fff001fee26 = t272;
    *(uint8_t*)0x7fff001fee25 = t273;
    *(uint8_t*)0x7fff001fee24 = t274;
    *(uint8_t*)0x7fff001fee23 = t275;
    *(uint8_t*)0x7fff001fee22 = t276;
    *(uint8_t*)0x7fff001fee21 = t277;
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
    *(uint8_t*)0x7fff001fef2f = t278;
    *(uint8_t*)0x7fff001fef2e = t279;
    *(uint8_t*)0x7fff001fef2d = t280;
    *(uint8_t*)0x7fff001fef2c = t281;
    *(uint8_t*)0x7fff001fef2b = t282;
    *(uint8_t*)0x7fff001fef2a = t283;
    *(uint8_t*)0x7fff001fef29 = t284;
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
    *(uint8_t*)0x7fff001fef3f = t285;
    *(uint8_t*)0x7fff001fef3e = t286;
    *(uint8_t*)0x7fff001fef3d = t287;
    *(uint8_t*)0x7fff001fef3c = t288;
    *(uint8_t*)0x7fff001fef3b = t289;
    *(uint8_t*)0x7fff001fef3a = t290;
    *(uint8_t*)0x7fff001fef39 = t291;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t292;
    *(uint8_t*)0x7fff001fef46 = t293;
    *(uint8_t*)0x7fff001fef45 = t294;
    *(uint8_t*)0x7fff001fef44 = t295;
    *(uint8_t*)0x7fff001fef43 = t296;
    *(uint8_t*)0x7fff001fef42 = t297;
    *(uint8_t*)0x7fff001fef41 = t298;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t299;
    *(uint8_t*)0x7fff001fef66 = t300;
    *(uint8_t*)0x7fff001fef65 = t301;
    *(uint8_t*)0x7fff001fef64 = t302;
    *(uint8_t*)0x7fff001fef63 = t303;
    *(uint8_t*)0x7fff001fef62 = t304;
    *(uint8_t*)0x7fff001fef61 = t305;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t306;
    *(uint8_t*)0x7fff001fef96 = t307;
    *(uint8_t*)0x7fff001fef95 = t308;
    *(uint8_t*)0x7fff001fef94 = t309;
    *(uint8_t*)0x7fff001fef93 = t310;
    *(uint8_t*)0x7fff001fef92 = t311;
    *(uint8_t*)0x7fff001fef91 = t312;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t313;
    *(uint8_t*)0x7fff001fef9e = t314;
    *(uint8_t*)0x7fff001fef9d = t315;
    *(uint8_t*)0x7fff001fef9c = t316;
    *(uint8_t*)0x7fff001fef9b = t317;
    *(uint8_t*)0x7fff001fef9a = t318;
    *(uint8_t*)0x7fff001fef99 = t319;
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
    *(uint8_t*)0x7fff001fefb7 = t320;
    *(uint8_t*)0x7fff001fefb6 = t321;
    *(uint8_t*)0x7fff001fefb5 = t322;
    *(uint8_t*)0x7fff001fefb4 = t323;
    *(uint8_t*)0x7fff001fefb3 = t324;
    *(uint8_t*)0x7fff001fefb2 = t325;
    *(uint8_t*)0x7fff001fefb1 = t326;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403ba465: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14015f3c3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14015f3d1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14015f3e3: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14015f3f5: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x14015f40a: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1407b3dcc: push rbp
    *(uint8_t*)0x7fff001fee37 = t299;
    *(uint8_t*)0x7fff001fee36 = t300;
    *(uint8_t*)0x7fff001fee35 = t301;
    *(uint8_t*)0x7fff001fee34 = t302;
    *(uint8_t*)0x7fff001fee33 = t303;
    *(uint8_t*)0x7fff001fee32 = t304;
    *(uint8_t*)0x7fff001fee31 = t305;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1407b3e2b: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf514a86c5f04e886;

    // 0x1407b3e40: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x1361c8ffcdb2d08;

    // 0x1407b3e46: mov dword ptr [rbp - 0x20], edx
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x1407b3e53: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x1361c8ffcdb2d07;

    // 0x1407b3e6b: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t327;
    *(uint8_t*)0x7fff001fede6 = t328;
    *(uint8_t*)0x7fff001fede5 = t329;
    *(uint8_t*)0x7fff001fede4 = t330;
    *(uint8_t*)0x7fff001fede3 = t331;
    *(uint8_t*)0x7fff001fede2 = t332;
    *(uint8_t*)0x7fff001fede1 = t333;
    *(uint64_t*)0x7fff001fede0 = v2833;

    // 0x1407b3e9c: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v2831;

    // 0x1407b3ebd: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3055;

    // 0x1407b3efe: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v3125;

    // 0x1407b3f15: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3148;

    // 0x1407b3f95: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xe2;
    *(uint8_t*)0x7fff001fedae = 0xf5;
    *(uint8_t*)0x7fff001fedad = 0x4;
    *(uint8_t*)0x7fff001fedac = 0x2d;
    *(uint8_t*)0x7fff001fedab = 0x89;
    *(uint8_t*)0x7fff001fedaa = 0x77;
    *(uint8_t*)0x7fff001feda9 = 0xb2;
    *(uint64_t*)0x7fff001feda8 = v3076;

    // 0x1407b3fdb: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t334;
    *(uint8_t*)0x7fff001fed4e = t335;
    *(uint8_t*)0x7fff001fed4d = t336;
    *(uint8_t*)0x7fff001fed4c = t337;
    *(uint8_t*)0x7fff001fed4b = t338;
    *(uint8_t*)0x7fff001fed4a = t339;
    *(uint8_t*)0x7fff001fed49 = t340;
    *(uint64_t*)0x7fff001fed48 = v3383;

    // 0x1407b3fef: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t341;
    *(uint8_t*)0x7fff001fedc6 = t342;
    *(uint8_t*)0x7fff001fedc5 = t343;
    *(uint8_t*)0x7fff001fedc4 = t344;
    *(uint8_t*)0x7fff001fedc3 = t345;
    *(uint8_t*)0x7fff001fedc2 = t346;
    *(uint8_t*)0x7fff001fedc1 = t347;
    *(uint64_t*)0x7fff001fedc0 = v3404;

    // 0x1407b3ffb: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t348;
    *(uint8_t*)0x7fff001fed9e = t349;
    *(uint8_t*)0x7fff001fed9d = t350;
    *(uint8_t*)0x7fff001fed9c = t351;
    *(uint8_t*)0x7fff001fed9b = t352;
    *(uint8_t*)0x7fff001fed9a = t353;
    *(uint8_t*)0x7fff001fed99 = t354;
    *(uint64_t*)0x7fff001fed98 = v3423;

    // 0x1407b400d: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t355;
    *(uint8_t*)0x7fff001fed56 = t356;
    *(uint8_t*)0x7fff001fed55 = t357;
    *(uint8_t*)0x7fff001fed54 = t358;
    *(uint8_t*)0x7fff001fed53 = t359;
    *(uint8_t*)0x7fff001fed52 = t360;
    *(uint8_t*)0x7fff001fed51 = t361;
    *(uint64_t*)0x7fff001fed50 = v3443;

    // 0x1407b4017: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3462;

    // 0x1407b4069: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1d1fa67490b5a4da;

    // 0x1407b4076: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3578;

    // 0x1407b416e: cmp r14, rcx
    *(bytes<0>*)<sym> = t362;

    // 0x1407b419a: and eax, ebx
    *(bytes<0>*)<sym> = t363;

    // 0x1407b419c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t364;
    *(uint8_t*)0x7fff001fedd6 = t365;
    *(uint8_t*)0x7fff001fedd5 = t366;
    *(uint8_t*)0x7fff001fedd4 = t367;
    *(uint8_t*)0x7fff001fedd3 = t368;
    *(uint8_t*)0x7fff001fedd2 = t369;
    *(uint8_t*)0x7fff001fedd1 = t370;
    *(uint64_t*)0x7fff001fedd0 = v3923;

    // 0x1407b41aa: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t371;
    *(uint8_t*)0x7fff001fed5e = t372;
    *(uint8_t*)0x7fff001fed5d = t373;
    *(uint8_t*)0x7fff001fed5c = t374;
    *(uint8_t*)0x7fff001fed5b = t375;
    *(uint8_t*)0x7fff001fed5a = t376;
    *(uint8_t*)0x7fff001fed59 = t377;
    *(uint64_t*)0x7fff001fed58 = v3952;

    // 0x1407b42b8: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0xd3;
    *(uint8_t*)0x7fff001fedb6 = 0x80;
    *(uint8_t*)0x7fff001fedb5 = 0xa8;
    *(uint8_t*)0x7fff001fedb4 = 0xb4;
    *(uint8_t*)0x7fff001fedb3 = 0xaf;
    *(uint8_t*)0x7fff001fedb2 = 0xd;
    *(uint8_t*)0x7fff001fedb1 = 0x9c;
    *(uint64_t*)0x7fff001fedb0 = v2930;

    // 0x1407b42c7: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4287;

    // 0x1407b42ed: and eax, edx
    *(bytes<0>*)<sym> = t378;

    // 0x1407b42ef: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t379;
    *(uint8_t*)0x7fff001feda6 = t380;
    *(uint8_t*)0x7fff001feda5 = t381;
    *(uint8_t*)0x7fff001feda4 = t382;
    *(uint8_t*)0x7fff001feda3 = t383;
    *(uint8_t*)0x7fff001feda2 = t384;
    *(uint8_t*)0x7fff001feda1 = t385;
    *(uint64_t*)0x7fff001feda0 = v4328;

    // 0x1407b4322: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t386;
    *(uint8_t*)0x7fff001fee1e = t387;
    *(uint8_t*)0x7fff001fee1d = t388;
    *(uint8_t*)0x7fff001fee1c = t389;
    *(uint8_t*)0x7fff001fee1b = t390;
    *(uint8_t*)0x7fff001fee1a = t391;
    *(uint8_t*)0x7fff001fee19 = t392;
    *(uint64_t*)0x7fff001fee18 = v3994;

    // 0x1407b4329: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t393;
    *(uint8_t*)0x7fff001fee2e = t394;
    *(uint8_t*)0x7fff001fee2d = t395;
    *(uint8_t*)0x7fff001fee2c = t396;
    *(uint8_t*)0x7fff001fee2b = t397;
    *(uint8_t*)0x7fff001fee2a = t398;
    *(uint8_t*)0x7fff001fee29 = t399;
    *(uint64_t*)0x7fff001fee28 = v4314;

    // 0x1407b4345: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t400;
    *(uint8_t*)0x7fff001fedfe = t401;
    *(uint8_t*)0x7fff001fedfd = t402;
    *(uint8_t*)0x7fff001fedfc = t403;
    *(uint8_t*)0x7fff001fedfb = t404;
    *(uint8_t*)0x7fff001fedfa = t405;
    *(uint8_t*)0x7fff001fedf9 = t406;
    *(uint64_t*)0x7fff001fedf8 = v4454;

    // 0x1407b4349: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t407;
    *(uint8_t*)0x7fff001fed86 = t408;
    *(uint8_t*)0x7fff001fed85 = t409;
    *(uint8_t*)0x7fff001fed84 = t410;
    *(uint8_t*)0x7fff001fed83 = t411;
    *(uint8_t*)0x7fff001fed82 = t412;
    *(uint8_t*)0x7fff001fed81 = t413;
    *(uint64_t*)0x7fff001fed80 = v4450;

    // 0x1407b4419: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4688;

    // 0x1407b4421: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4701;

    // 0x1407b442b: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v3662;

    // 0x1407b4436: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x4a;
    *(uint8_t*)0x7fff001fedbe = 0xe0;
    *(uint8_t*)0x7fff001fedbd = 0xa4;
    *(uint8_t*)0x7fff001fedbc = 0xb8;
    *(uint8_t*)0x7fff001fedbb = 0xd2;
    *(uint8_t*)0x7fff001fedba = 0x92;
    *(uint8_t*)0x7fff001fedb9 = 0x85;
    *(uint64_t*)0x7fff001fedb8 = v4734;

    // 0x1407b443e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t414;
    *(uint8_t*)0x7fff001fed7e = t415;
    *(uint8_t*)0x7fff001fed7d = t416;
    *(uint8_t*)0x7fff001fed7c = t417;
    *(uint8_t*)0x7fff001fed7b = t418;
    *(uint8_t*)0x7fff001fed7a = t419;
    *(uint8_t*)0x7fff001fed79 = t420;
    *(uint64_t*)0x7fff001fed78 = v4747;

    // 0x1407b4453: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x3d;
    *(uint8_t*)0x7fff001fed66 = 0x9;
    *(uint8_t*)0x7fff001fed65 = 0xf;
    *(uint8_t*)0x7fff001fed64 = 0xa2;
    *(uint8_t*)0x7fff001fed63 = 0xd3;
    *(uint8_t*)0x7fff001fed62 = 0xaa;
    *(uint8_t*)0x7fff001fed61 = 0x20;
    *(uint64_t*)0x7fff001fed60 = v4762;

    // 0x1407b4468: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4777;

    // 0x1407b44a6: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x11;
    *(uint64_t*)0x7fff001ff008 = v4836;

    // 0x1407b44c1: cmp r11, rax
    *(bytes<0>*)<sym> = t421;

    // 0x1407b44d4: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4890;

    // 0x1407b45d1: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5195;

    // 0x1407b461c: cmp r9, rax
    *(bytes<0>*)<sym> = 0x9e201ba9fbea268e;

    // 0x1407b464f: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5347;

    // 0x1407b46a9: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t422;
    *(uint8_t*)0x7fff001fedf6 = t423;
    *(uint8_t*)0x7fff001fedf5 = t424;
    *(uint8_t*)0x7fff001fedf4 = t425;
    *(uint8_t*)0x7fff001fedf3 = t368;
    *(uint8_t*)0x7fff001fedf2 = t369;
    *(uint8_t*)0x7fff001fedf1 = t370;
    *(uint64_t*)0x7fff001fedf0 = v5452;

    // 0x1407b46b5: add qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t426;
    *(uint8_t*)0x7fff001fed9e = t427;
    *(uint8_t*)0x7fff001fed9d = t428;
    *(uint8_t*)0x7fff001fed9c = t429;
    *(uint8_t*)0x7fff001fed9b = t430;
    *(uint8_t*)0x7fff001fed9a = t431;
    *(uint8_t*)0x7fff001fed99 = t432;
    *(uint64_t*)0x7fff001fed98 = t200;

    // 0x1407b46bf: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t433;
    *(uint8_t*)0x7fff001fedc6 = t434;
    *(uint8_t*)0x7fff001fedc5 = t435;
    *(uint8_t*)0x7fff001fedc4 = t436;
    *(uint8_t*)0x7fff001fedc3 = t437;
    *(uint8_t*)0x7fff001fedc2 = t438;
    *(uint8_t*)0x7fff001fedc1 = t439;
    *(uint64_t*)0x7fff001fedc0 = v5493;

    // 0x1407b46c7: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x1c;
    *(uint8_t*)0x7fff001fedde = 0x3;
    *(uint8_t*)0x7fff001feddd = 0x78;
    *(uint8_t*)0x7fff001feddc = 0x63;
    *(uint8_t*)0x7fff001feddb = 0x4f;
    *(uint8_t*)0x7fff001fedda = 0x8d;
    *(uint8_t*)0x7fff001fedd9 = 0xf7;
    *(uint64_t*)0x7fff001fedd8 = v5414;

    // 0x1407b4763: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t440;
    *(uint8_t*)0x7fff001fee2e = t441;
    *(uint8_t*)0x7fff001fee2d = t442;
    *(uint8_t*)0x7fff001fee2c = t443;
    *(uint8_t*)0x7fff001fee2b = t444;
    *(uint8_t*)0x7fff001fee2a = t445;
    *(uint8_t*)0x7fff001fee29 = t446;
    *(uint64_t*)0x7fff001fee28 = v5728;

    // 0x1407b476b: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t447;
    *(uint8_t*)0x7fff001fee06 = t448;
    *(uint8_t*)0x7fff001fee05 = t449;
    *(uint8_t*)0x7fff001fee04 = t450;
    *(uint8_t*)0x7fff001fee03 = t451;
    *(uint8_t*)0x7fff001fee02 = t452;
    *(uint8_t*)0x7fff001fee01 = t453;
    *(uint64_t*)0x7fff001fee00 = v5512;

    // 0x1407b47ec: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5881;

    // 0x1407b4802: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t454;
    *(uint8_t*)0x7fff001fee1e = t455;
    *(uint8_t*)0x7fff001fee1d = t456;
    *(uint8_t*)0x7fff001fee1c = t457;
    *(uint8_t*)0x7fff001fee1b = t458;
    *(uint8_t*)0x7fff001fee1a = t459;
    *(uint8_t*)0x7fff001fee19 = t460;
    *(uint64_t*)0x7fff001fee18 = v5906;

    // 0x1407b481a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t461;
    *(uint8_t*)0x7fff001fede6 = t462;
    *(uint8_t*)0x7fff001fede5 = t463;
    *(uint8_t*)0x7fff001fede4 = t464;
    *(uint8_t*)0x7fff001fede3 = t465;
    *(uint8_t*)0x7fff001fede2 = t466;
    *(uint8_t*)0x7fff001fede1 = t467;
    *(uint64_t*)0x7fff001fede0 = v5939;

    // 0x1407b4832: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t468;
    *(uint8_t*)0x7fff001fee0e = t469;
    *(uint8_t*)0x7fff001fee0d = t470;
    *(uint8_t*)0x7fff001fee0c = t471;
    *(uint8_t*)0x7fff001fee0b = t472;
    *(uint8_t*)0x7fff001fee0a = t473;
    *(uint8_t*)0x7fff001fee09 = t474;
    *(uint64_t*)0x7fff001fee08 = v5972;

    // 0x1407b48aa: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t475;
    *(uint8_t*)0x7fff001fee46 = t476;
    *(uint8_t*)0x7fff001fee45 = t477;
    *(uint8_t*)0x7fff001fee44 = t478;
    *(uint8_t*)0x7fff001fee43 = t479;
    *(uint8_t*)0x7fff001fee42 = t480;
    *(uint8_t*)0x7fff001fee41 = t481;
    *(uint64_t*)0x7fff001fee40 = v6126;

    // 0x1407b48ae: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t482;
    *(uint8_t*)0x7fff001fee4e = t483;
    *(uint8_t*)0x7fff001fee4d = t484;
    *(uint8_t*)0x7fff001fee4c = t485;
    *(uint8_t*)0x7fff001fee4b = t486;
    *(uint8_t*)0x7fff001fee4a = t487;
    *(uint8_t*)0x7fff001fee49 = t488;
    *(uint64_t*)0x7fff001fee48 = v6116;

    // 0x1407b4929: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t489;
    *(uint8_t*)0x7fff001fefb6 = t490;
    *(uint8_t*)0x7fff001fefb5 = t491;
    *(uint8_t*)0x7fff001fefb4 = t492;
    *(uint8_t*)0x7fff001fefb3 = t493;
    *(uint8_t*)0x7fff001fefb2 = t494;
    *(uint8_t*)0x7fff001fefb1 = t495;
    *(uint64_t*)0x7fff001fefb0 = v6282;

    // 0x1407b4949: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t496;
    *(uint8_t*)0x7fff001fefde = t497;
    *(uint8_t*)0x7fff001fefdd = t498;
    *(uint8_t*)0x7fff001fefdc = t499;
    *(uint8_t*)0x7fff001fefdb = t500;
    *(uint8_t*)0x7fff001fefda = t501;
    *(uint8_t*)0x7fff001fefd9 = t502;
    *(uint64_t*)0x7fff001fefd8 = v6327;

    // 0x1407b49bc: mov qword ptr [r12 + 0x1a0], r9
    *(uint8_t*)0x7fff001fefe7 = t503;
    *(uint8_t*)0x7fff001fefe6 = t504;
    *(uint8_t*)0x7fff001fefe5 = t505;
    *(uint8_t*)0x7fff001fefe4 = t506;
    *(uint8_t*)0x7fff001fefe3 = t507;
    *(uint8_t*)0x7fff001fefe2 = t508;
    *(uint8_t*)0x7fff001fefe1 = t509;
    *(uint64_t*)0x7fff001fefe0 = v6451;

    // 0x1407b4a03: mov qword ptr [r12 + 0x1a8], r11
    *(uint8_t*)0x7fff001fefef = t510;
    *(uint8_t*)0x7fff001fefee = t511;
    *(uint8_t*)0x7fff001fefed = t512;
    *(uint8_t*)0x7fff001fefec = t513;
    *(uint8_t*)0x7fff001fefeb = t514;
    *(uint8_t*)0x7fff001fefea = t515;
    *(uint8_t*)0x7fff001fefe9 = t516;
    *(uint64_t*)0x7fff001fefe8 = v6518;

    // 0x1407b4a12: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t517;
    *(uint8_t*)0x7fff001feff6 = t518;
    *(uint8_t*)0x7fff001feff5 = t519;
    *(uint8_t*)0x7fff001feff4 = t520;
    *(uint8_t*)0x7fff001feff3 = t521;
    *(uint8_t*)0x7fff001feff2 = t522;
    *(uint8_t*)0x7fff001feff1 = t523;
    *(uint64_t*)0x7fff001feff0 = v6537;

    // 0x1403ad445: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xd4;
    *(uint64_t*)0x7fff001fee38 = 0x1403ad44a;

    // 0x1403ad452: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xd4;
    *(uint64_t*)0x7fff001feff8 = 0x1403ad456;

    // 0x1401c11dd: push r15
    *(uint8_t*)0x7fff001feff7 = t524;
    *(uint8_t*)0x7fff001feff6 = t525;
    *(uint8_t*)0x7fff001feff5 = t526;
    *(uint8_t*)0x7fff001feff4 = t527;
    *(uint8_t*)0x7fff001feff3 = t528;
    *(uint8_t*)0x7fff001feff2 = t529;
    *(uint8_t*)0x7fff001feff1 = t530;
    *(uint64_t*)0x7fff001feff0 = v6700;

    // 0x1401c11df: push r14
    *(uint8_t*)0x7fff001fefef = t531;
    *(uint8_t*)0x7fff001fefee = t532;
    *(uint8_t*)0x7fff001fefed = t533;
    *(uint8_t*)0x7fff001fefec = t534;
    *(uint8_t*)0x7fff001fefeb = t535;
    *(uint8_t*)0x7fff001fefea = t536;
    *(uint8_t*)0x7fff001fefe9 = t537;
    *(uint64_t*)0x7fff001fefe8 = v6676;

    // 0x1401c11e1: push r13
    *(uint8_t*)0x7fff001fefe7 = t538;
    *(uint8_t*)0x7fff001fefe6 = t539;
    *(uint8_t*)0x7fff001fefe5 = t540;
    *(uint8_t*)0x7fff001fefe4 = t541;
    *(uint8_t*)0x7fff001fefe3 = t542;
    *(uint8_t*)0x7fff001fefe2 = t543;
    *(uint8_t*)0x7fff001fefe1 = t544;
    *(uint64_t*)0x7fff001fefe0 = v6698;

    // 0x1401c11e3: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6674;

    // 0x1401c11e5: push rsi
    *(uint8_t*)0x7fff001fefd7 = t545;
    *(uint8_t*)0x7fff001fefd6 = t546;
    *(uint8_t*)0x7fff001fefd5 = t547;
    *(uint8_t*)0x7fff001fefd4 = t548;
    *(uint8_t*)0x7fff001fefd3 = t549;
    *(uint8_t*)0x7fff001fefd2 = t550;
    *(uint8_t*)0x7fff001fefd1 = t551;
    *(uint64_t*)0x7fff001fefd0 = v6684;

    // 0x1401c11e6: push rdi
    *(uint8_t*)0x7fff001fefcf = t552;
    *(uint8_t*)0x7fff001fefce = t553;
    *(uint8_t*)0x7fff001fefcd = t554;
    *(uint8_t*)0x7fff001fefcc = t555;
    *(uint8_t*)0x7fff001fefcb = t556;
    *(uint8_t*)0x7fff001fefca = t557;
    *(uint8_t*)0x7fff001fefc9 = t558;
    *(uint64_t*)0x7fff001fefc8 = v6716;

    // 0x1401c11e7: push rbp
    *(uint8_t*)0x7fff001fefc7 = t559;
    *(uint8_t*)0x7fff001fefc6 = t560;
    *(uint8_t*)0x7fff001fefc5 = t561;
    *(uint8_t*)0x7fff001fefc4 = t562;
    *(uint8_t*)0x7fff001fefc3 = t563;
    *(uint8_t*)0x7fff001fefc2 = t564;
    *(uint8_t*)0x7fff001fefc1 = t565;
    *(uint64_t*)0x7fff001fefc0 = v6706;

    // 0x1401c11e8: push rbx
    *(uint8_t*)0x7fff001fefbf = t566;
    *(uint8_t*)0x7fff001fefbe = t567;
    *(uint8_t*)0x7fff001fefbd = t568;
    *(uint8_t*)0x7fff001fefbc = t569;
    *(uint8_t*)0x7fff001fefbb = t570;
    *(uint8_t*)0x7fff001fefba = t571;
    *(uint8_t*)0x7fff001fefb9 = t572;
    *(uint64_t*)0x7fff001fefb8 = v6714;

    // 0x1401c1266: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef8f = t573;
    *(uint8_t*)0x7fff001fef8e = t574;
    *(uint8_t*)0x7fff001fef8d = t575;
    *(uint8_t*)0x7fff001fef8c = t576;
    *(uint8_t*)0x7fff001fef8b = t577;
    *(uint8_t*)0x7fff001fef8a = t578;
    *(uint8_t*)0x7fff001fef89 = t579;
    *(uint64_t*)0x7fff001fef88 = v6917;

    // 0x1401c127d: mov qword ptr [rsp + 0x20], r9
    *(uint8_t*)0x7fff001fef87 = t580;
    *(uint8_t*)0x7fff001fef86 = t581;
    *(uint8_t*)0x7fff001fef85 = t582;
    *(uint8_t*)0x7fff001fef84 = t583;
    *(uint8_t*)0x7fff001fef83 = t584;
    *(uint8_t*)0x7fff001fef82 = t585;
    *(uint8_t*)0x7fff001fef81 = t586;
    *(uint64_t*)0x7fff001fef80 = v6944;

    // 0x1401c12bc: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fef97 = t587;
    *(uint8_t*)0x7fff001fef96 = t588;
    *(uint8_t*)0x7fff001fef95 = t589;
    *(uint8_t*)0x7fff001fef94 = t590;
    *(uint8_t*)0x7fff001fef93 = t591;
    *(uint8_t*)0x7fff001fef92 = t592;
    *(uint8_t*)0x7fff001fef91 = t593;
    *(uint64_t*)0x7fff001fef90 = v6980;

    // 0x1401c12c1: call rax
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x1c;
    *(uint8_t*)0x7fff001fef59 = 0x12;
    *(uint64_t*)0x7fff001fef58 = 0x1401c12c3;

    // 0x83a88ba30241c6fb: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t594;
    *(uint8_t*)0x83a88ba30241c6fb = t594;

    // 0x83a88ba30241c6fd: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t595;
    *(uint8_t*)0x83a88ba30241c6fb = t595;

    // 0x83a88ba30241c6ff: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t596;
    *(uint8_t*)0x83a88ba30241c6fb = t596;

    // 0x83a88ba30241c701: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t597;
    *(uint8_t*)0x83a88ba30241c6fb = t597;

    // 0x83a88ba30241c703: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t598;
    *(uint8_t*)0x83a88ba30241c6fb = t598;

    // 0x83a88ba30241c705: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t599;
    *(uint8_t*)0x83a88ba30241c6fb = t599;

    // 0x83a88ba30241c707: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t600;
    *(uint8_t*)0x83a88ba30241c6fb = t600;

    // 0x83a88ba30241c709: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t601;
    *(uint8_t*)0x83a88ba30241c6fb = t601;

    // 0x83a88ba30241c70b: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t602;
    *(uint8_t*)0x83a88ba30241c6fb = t602;

    // 0x83a88ba30241c70d: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t603;
    *(uint8_t*)0x83a88ba30241c6fb = t603;

    // 0x83a88ba30241c70f: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t604;
    *(uint8_t*)0x83a88ba30241c6fb = t604;

    // 0x83a88ba30241c711: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t605;
    *(uint8_t*)0x83a88ba30241c6fb = t605;

    // 0x83a88ba30241c713: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t606;
    *(uint8_t*)0x83a88ba30241c6fb = t606;

    // 0x83a88ba30241c715: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t607;
    *(uint8_t*)0x83a88ba30241c6fb = t607;

    // 0x83a88ba30241c717: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t608;
    *(uint8_t*)0x83a88ba30241c6fb = t608;

    // 0x83a88ba30241c719: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t609;
    *(uint8_t*)0x83a88ba30241c6fb = t609;

    // 0x83a88ba30241c71b: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t610;
    *(uint8_t*)0x83a88ba30241c6fb = t610;

    // 0x83a88ba30241c71d: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t611;
    *(uint8_t*)0x83a88ba30241c6fb = t611;

    // 0x83a88ba30241c71f: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t612;
    *(uint8_t*)0x83a88ba30241c6fb = t612;

    // 0x83a88ba30241c721: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t613;
    *(uint8_t*)0x83a88ba30241c6fb = t613;

    // 0x83a88ba30241c723: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t614;
    *(uint8_t*)0x83a88ba30241c6fb = t614;

    // 0x83a88ba30241c725: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t615;
    *(uint8_t*)0x83a88ba30241c6fb = t615;

    // 0x83a88ba30241c727: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t616;
    *(uint8_t*)0x83a88ba30241c6fb = t616;

    // 0x83a88ba30241c729: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t617;
    *(uint8_t*)0x83a88ba30241c6fb = t617;

    // 0x83a88ba30241c72b: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t618;
    *(uint8_t*)0x83a88ba30241c6fb = t618;

    // 0x83a88ba30241c72d: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t619;
    *(uint8_t*)0x83a88ba30241c6fb = t619;

    // 0x83a88ba30241c72f: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t620;
    *(uint8_t*)0x83a88ba30241c6fb = t620;

    // 0x83a88ba30241c731: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t621;
    *(uint8_t*)0x83a88ba30241c6fb = t621;

    // 0x83a88ba30241c733: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t622;
    *(uint8_t*)0x83a88ba30241c6fb = t622;

    // 0x83a88ba30241c735: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t623;
    *(uint8_t*)0x83a88ba30241c6fb = t623;

    // 0x83a88ba30241c737: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t624;
    *(uint8_t*)0x83a88ba30241c6fb = t624;

    // 0x83a88ba30241c739: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t625;
    *(uint8_t*)0x83a88ba30241c6fb = t625;

    // 0x83a88ba30241c73b: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t626;
    *(uint8_t*)0x83a88ba30241c6fb = t626;

    // 0x83a88ba30241c73d: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t627;
    *(uint8_t*)0x83a88ba30241c6fb = t627;

    // 0x83a88ba30241c73f: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t628;
    *(uint8_t*)0x83a88ba30241c6fb = t628;

    // 0x83a88ba30241c741: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t629;
    *(uint8_t*)0x83a88ba30241c6fb = t629;

    // 0x83a88ba30241c743: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t630;
    *(uint8_t*)0x83a88ba30241c6fb = t630;

    // 0x83a88ba30241c745: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t631;
    *(uint8_t*)0x83a88ba30241c6fb = t631;

    // 0x83a88ba30241c747: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t632;
    *(uint8_t*)0x83a88ba30241c6fb = t632;

    // 0x83a88ba30241c749: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t633;
    *(uint8_t*)0x83a88ba30241c6fb = t633;

    // 0x83a88ba30241c74b: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t634;
    *(uint8_t*)0x83a88ba30241c6fb = t634;

    // 0x83a88ba30241c74d: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t635;
    *(uint8_t*)0x83a88ba30241c6fb = t635;

    // 0x83a88ba30241c74f: add byte ptr [rax], al
    *(uint8_t*)0x83a88ba30241c6fb = t636;
    *(uint8_t*)0x83a88ba30241c6fb = t636;
```
