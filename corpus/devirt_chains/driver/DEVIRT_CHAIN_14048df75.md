# Devirtualized pseudocode — chain driver_14048df75

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048df75` |
| seed | `0x468fbba9a7cc078f` |
| insns_emulated | `3662` |
| expected_insns | `881` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd98dffeea22f43be` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 879 |
| raw mem_writes | 6383 |
| stmts after lifting | 1970 |
| constant-only writes before fold | 1090 |
| constant-only writes after fold  | 1090 |
| byte-stores coalesced | 98 |
| stmts killed by DCE | 525 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.33 |

## Final register state (meta.final_regs)

```
   rax = 0xd98dffeea22f2ebe
   rcx = 0xde546d95bb902e6c
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x7fff001ff058
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xd98dffeea22f43c0
```

## CSE common sub-expressions

```
    t1 = (v3441 ^ v3439)
    t2 = (v3443 * v3439)
    t3 = (v3454 >> 0x3c)
    t4 = (v3463 >> 0x20)
    t5 = (v3465 >> (zext<64>(extract<7:0>(v3456)) & 0x3f))
    t6 = (v3472 ^ v3450)
    t7 = (v3490 ^ v3488)
    t8 = (v3492 * v3488)
    t9 = (v3503 >> 0x3c)
   t10 = (v3512 >> 0x20)
   t11 = (v3514 >> (zext<64>(extract<7:0>(v3505)) & 0x3f))
   t12 = (v3486 * v3439)
   t13 = (v3521 ^ v3499)
   t14 = (v3532 * v3488)
   t15 = (v3545 ^ v3543)
   t16 = (v3547 * v3543)
   t17 = (v3558 >> 0x3c)
   t18 = (v3567 >> 0x20)
   t19 = (v3569 >> (zext<64>(extract<7:0>(v3560)) & 0x3f))
   t20 = (v3576 ^ v3554)
   t21 = (v3583 * v3543)
   t22 = (v3590 ^ v3539)
   t23 = (v3601 ^ v3594)
   t24 = (v3612 ^ v3610)
   t25 = (v3614 * v3610)
   t26 = (v3625 >> 0x3c)
   t27 = (v3634 >> 0x20)
   t28 = (v3636 >> (zext<64>(extract<7:0>(v3627)) & 0x3f))
   t29 = (v3643 ^ v3621)
   t30 = (v3650 * v3610)
   t31 = (v3657 ^ v3539)
   t32 = (v3668 ^ v3661)
   t33 = (v3712 + v2049)
   t34 = (v3528 ^ v3539)
   t35 = (v3789 + v3771)
   t36 = (v3670 | v3603)
   t37 = concat(0x0, ((v3811 == 1) ? 0x1 : 0x0))
   t38 = (v3817 ^ v3815)
   t39 = (v3819 * v3815)
   t40 = (v3830 >> 0x3c)
   t41 = (v3839 >> 0x20)
   t42 = (v3841 >> (zext<64>(extract<7:0>(v3832)) & 0x3f))
   t43 = (v3848 ^ v3826)
   t44 = (v3855 * v3815)
   t45 = (v3862 ^ v3539)
   t46 = concat(0x0, ((v3881 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3887)
   t48 = (v3910 ^ v3908)
   t49 = (v3912 * v3908)
   t50 = (v3923 >> 0x3c)
   t51 = (v3932 >> 0x20)
   t52 = (v3934 >> (zext<64>(extract<7:0>(v3925)) & 0x3f))
   t53 = (v3941 ^ v3919)
   t54 = (v3957 ^ v3955)
   t55 = (v3959 * v3955)
   t56 = (v3970 >> 0x3c)
   t57 = (v3979 >> 0x20)
   t58 = (v3981 >> (zext<64>(extract<7:0>(v3972)) & 0x3f))
   t59 = (v3948 * v3908)
   t60 = (v3988 ^ v3966)
   t61 = (v3999 * v3955)
   t62 = (v3995 ^ v4006)
   t63 = (v4019 ^ v4017)
   t64 = (v4021 * v4017)
   t65 = (v4032 >> 0x3c)
   t66 = (v4041 >> 0x20)
   t67 = (v4043 >> (zext<64>(extract<7:0>(v4034)) & 0x3f))
   t68 = (v4057 ^ v4010)
   t69 = (v4050 ^ v4028)
   t70 = (v4066 * v4017)
   t71 = (v4073 ^ v4006)
   t72 = (v4084 ^ v4077)
   t73 = (v3791 * v3888)
   t74 = (v4117 - v4093)
   t75 = (v4086 | v4059)
   t76 = concat(0x0, ((v4136 == 1) ? 0x1 : 0x0))
   t77 = (v4142 ^ v4140)
   t78 = (v4144 * v4140)
   t79 = (v4155 >> 0x3c)
   t80 = (v4164 >> 0x20)
   t81 = (v4166 >> (zext<64>(extract<7:0>(v4157)) & 0x3f))
   t82 = (v4173 ^ v4151)
   t83 = (v4180 * v4140)
   t84 = (v4187 ^ v4006)
   t85 = concat(0x0, ((v4213 == 1) ? 0x1 : 0x0))
   t86 = (v3906 ^ v4239)
   t87 = (v4241 * v4239)
   t88 = (v4252 >> 0x3c)
   t89 = (v4261 >> 0x20)
   t90 = (v4263 >> (zext<64>(extract<7:0>(v4254)) & 0x3f))
   t91 = (v4270 ^ v4248)
   t92 = (v4277 * v4239)
   t93 = (v4284 ^ v4006)
   t94 = (v4314 - v4306)
   t95 = (v4324 + v4316)
   t96 = (v4336 ^ v4334)
   t97 = (v4338 * v4334)
   t98 = (v4349 >> 0x3c)
   t99 = (v4358 >> 0x20)
  t100 = (v4360 >> (zext<64>(extract<7:0>(v4351)) & 0x3f))
  t101 = (v4367 ^ v4345)
  t102 = (v4386 * v4334)
  t103 = (v4399 ^ v4397)
  t104 = (v4401 * v4397)
  t105 = (v4412 >> 0x3c)
  t106 = (v4421 >> 0x20)
  t107 = (v4423 >> (zext<64>(extract<7:0>(v4414)) & 0x3f))
  t108 = (v4430 ^ v4408)
  t109 = (v4437 * v4397)
  t110 = (v4393 ^ v4444)
  t111 = (v4457 ^ v4455)
  t112 = (v4459 * v4455)
  t113 = (v4470 >> 0x3c)
  t114 = (v4479 >> 0x20)
  t115 = (v4481 >> (zext<64>(extract<7:0>(v4472)) & 0x3f))
  t116 = (v4495 ^ v4448)
  t117 = (v4488 ^ v4466)
  t118 = (v4504 * v4455)
  t119 = (v4511 ^ v4444)
  t120 = (v4522 ^ v4515)
  t121 = (v4542 - v4378)
  t122 = (v4524 | v4497)
  t123 = concat(extract<63:8>(v4569), ((v4574 == 1) ? 0x1 : 0x0))
  t124 = concat(extract<63:8>(v4569), 0x0)
  t125 = (v4587 ^ v4585)
  t126 = (v4589 * v4585)
  t127 = (v4600 >> 0x3c)
  t128 = (v4609 >> 0x20)
  t129 = (v4611 >> (zext<64>(extract<7:0>(v4602)) & 0x3f))
  t130 = (v4618 ^ v4596)
  t131 = (v4625 * v4585)
  t132 = (v4632 ^ v4444)
  t133 = concat(0x0, ((v4651 == 1) ? 0x1 : 0x0))
  t134 = (v4681 ^ v4679)
  t135 = (v4683 * v4679)
  t136 = (v4694 >> 0x3c)
  t137 = (v4703 >> 0x20)
  t138 = (v4705 >> (zext<64>(extract<7:0>(v4696)) & 0x3f))
  t139 = (v4712 ^ v4690)
  t140 = (v4719 * v4679)
  t141 = (v4726 ^ v4444)
  t142 = (v4748 - v4378)
  t143 = (v4766 + v4758)
  t144 = (v4778 ^ v4776)
  t145 = (v4780 * v4776)
  t146 = (v4791 >> 0x3c)
  t147 = (v4800 >> 0x20)
  t148 = (v4802 >> (zext<64>(extract<7:0>(v4793)) & 0x3f))
  t149 = (v4818 ^ v4816)
  t150 = (v4820 * v4816)
  t151 = (v4831 >> 0x3c)
  t152 = (v4840 >> 0x20)
  t153 = (v4842 >> (zext<64>(extract<7:0>(v4833)) & 0x3f))
  t154 = (v4809 ^ v4787)
  t155 = (v4856 * v4776)
  t156 = (v4849 ^ v4827)
  t157 = (v4867 * v4816)
  t158 = (v4874 ^ v4863)
  t159 = (v4885 ^ v4878)
  t160 = (v4896 ^ v4894)
  t161 = (v4898 * v4894)
  t162 = (v4909 >> 0x3c)
  t163 = (v4918 >> 0x20)
  t164 = (v4920 >> (zext<64>(extract<7:0>(v4911)) & 0x3f))
  t165 = (v4927 ^ v4905)
  t166 = (v4934 * v4894)
  t167 = (v4941 ^ v4863)
  t168 = (v4952 ^ v4945)
  t169 = (v4984 - v4976)
  t170 = (v4954 | v4887)
  t171 = concat(0x0, ((v5016 == 1) ? 0x1 : 0x0))
  t172 = (v5029 ^ v5027)
  t173 = (v5031 * v5027)
  t174 = (v5042 >> 0x3c)
  t175 = (v5051 >> 0x20)
  t176 = (v5053 >> (zext<64>(extract<7:0>(v5044)) & 0x3f))
  t177 = (v5060 ^ v5038)
  t178 = (v5067 * v5027)
  t179 = (v5074 ^ v4863)
  t180 = concat(0x0, ((v5093 == 1) ? 0x1 : 0x0))
  t181 = (v3437 ^ v5110)
  t182 = (v5112 * v5110)
  t183 = (v5123 >> 0x3c)
  t184 = (v5132 >> 0x20)
  t185 = (v5134 >> (zext<64>(extract<7:0>(v5125)) & 0x3f))
  t186 = (v5141 ^ v5119)
  t187 = (v5148 * v5110)
  t188 = (v5155 ^ v4863)
  t189 = (v5177 - v4378)
  t190 = (v5211 + v5203)
  t191 = (v4976 + v5223)
  t192 = (v5252 + v5244)
  t193 = (v5318 ^ v5345)
  t194 = (v5354 - v5347)
  t195 = (v5364 * v3888)
  t196 = (v5347 + v5366)
  t197 = (v5337 ^ v5345)
  t198 = (v5378 - v5370)
  t199 = (v5356 - v5397)
  t200 = (v5345 - v5370)
  t201 = (v5851 - v5948)
  t202 = (v6149 * v3888)
  t203 = (v6151 + v5948)
  t204 = (v6368 - v6151)
  t205 = (v6141 - v6151)
  t206 = (v6418 + v4288)
  t207 = (v6699 * v3888)
  t208 = (v6705 + v6701)
  t209 = (v6727 + v6719)
  t210 = (v6749 + v6741)
  t211 = (v6879 * v6881)
  t212 = (v6881 * v6887)
  t213 = (v6554 - v6889)
  t214 = (v6887 - v6889)
  t215 = (v6889 + v6564)
  t216 = (v6967 + v6461)
  t217 = (v6987 + v6985)
  t218 = (v6461 + v5159)
  t219 = (v7025 + v7017)
  t220 = (v7086 + v3771)
  t221 = (v7119 + v7111)
  t222 = (v7133 + v7141)
  t223 = (v6883 + v3355)
  t224 = (v7203 + v7195)
  t225 = (v7205 + v5277)
  t226 = (v7389 * v7387)
  t227 = (v7395 >> 0x20)
  t228 = (v7404 >> 0x3c)
  t229 = (v7397 >> (zext<64>(extract<7:0>(v7406)) & 0x3f))
  t230 = (v7413 ^ v7391)
  t231 = (v7420 * v7387)
  t232 = (v7427 ^ v7383)
  t233 = (v7451 * v7431)
  t234 = (v7457 ^ v7383)
  t235 = (v7459 ^ v7453)
  t236 = (v7431 * v7385)
  t237 = (v7477 - v7473)
  t238 = extract<63:56>(v2048)
  t239 = extract<55:48>(v2048)
  t240 = extract<47:40>(v2048)
  t241 = extract<39:32>(v2048)
  t242 = extract<31:24>(v2048)
  t243 = extract<23:16>(v2048)
  t244 = extract<15:8>(v2048)
  t245 = extract<63:56>(v2050)
  t246 = extract<55:48>(v2050)
  t247 = extract<47:40>(v2050)
  t248 = extract<39:32>(v2050)
  t249 = extract<31:24>(v2050)
  t250 = extract<23:16>(v2050)
  t251 = extract<15:8>(v2050)
  t252 = extract<63:56>(v2054)
  t253 = extract<55:48>(v2054)
  t254 = extract<47:40>(v2054)
  t255 = extract<39:32>(v2054)
  t256 = extract<31:24>(v2054)
  t257 = extract<23:16>(v2054)
  t258 = extract<15:8>(v2054)
  t259 = extract<63:56>(v2058)
  t260 = extract<55:48>(v2058)
  t261 = extract<47:40>(v2058)
  t262 = extract<39:32>(v2058)
  t263 = extract<31:24>(v2058)
  t264 = extract<23:16>(v2058)
  t265 = extract<15:8>(v2058)
  t266 = extract<63:56>(v2056)
  t267 = extract<55:48>(v2056)
  t268 = extract<47:40>(v2056)
  t269 = extract<39:32>(v2056)
  t270 = extract<31:24>(v2056)
  t271 = extract<23:16>(v2056)
  t272 = extract<15:8>(v2056)
  t273 = extract<63:56>(v2051)
  t274 = extract<55:48>(v2051)
  t275 = extract<47:40>(v2051)
  t276 = extract<39:32>(v2051)
  t277 = extract<31:24>(v2051)
  t278 = extract<23:16>(v2051)
  t279 = extract<15:8>(v2051)
  t280 = extract<63:56>(v2053)
  t281 = extract<55:48>(v2053)
  t282 = extract<47:40>(v2053)
  t283 = extract<39:32>(v2053)
  t284 = extract<31:24>(v2053)
  t285 = extract<23:16>(v2053)
  t286 = extract<15:8>(v2053)
  t287 = extract<63:56>(v2055)
  t288 = extract<55:48>(v2055)
  t289 = extract<47:40>(v2055)
  t290 = extract<39:32>(v2055)
  t291 = extract<31:24>(v2055)
  t292 = extract<23:16>(v2055)
  t293 = extract<15:8>(v2055)
  t294 = extract<63:56>(v2057)
  t295 = extract<55:48>(v2057)
  t296 = extract<47:40>(v2057)
  t297 = extract<39:32>(v2057)
  t298 = extract<31:24>(v2057)
  t299 = extract<23:16>(v2057)
  t300 = extract<15:8>(v2057)
  t301 = extract<63:56>(v2403)
  t302 = extract<55:48>(v2403)
  t303 = extract<47:40>(v2403)
  t304 = extract<39:32>(v2403)
  t305 = extract<31:24>(v2403)
  t306 = extract<23:16>(v2403)
  t307 = extract<15:8>(v2403)
  t308 = extract<63:56>(v2059)
  t309 = extract<55:48>(v2059)
  t310 = extract<47:40>(v2059)
  t311 = extract<39:32>(v2059)
  t312 = extract<31:24>(v2059)
  t313 = extract<23:16>(v2059)
  t314 = extract<15:8>(v2059)
  t315 = extract<63:56>(v2049)
  t316 = extract<55:48>(v2049)
  t317 = extract<47:40>(v2049)
  t318 = extract<39:32>(v2049)
  t319 = extract<31:24>(v2049)
  t320 = extract<23:16>(v2049)
  t321 = extract<15:8>(v2049)
  t322 = extract<63:56>(v3741)
  t323 = extract<55:48>(v3741)
  t324 = extract<47:40>(v3741)
  t325 = extract<39:32>(v3741)
  t326 = extract<31:24>(v3741)
  t327 = extract<23:16>(v3741)
  t328 = extract<15:8>(v3741)
  t329 = extract<63:56>(v3771)
  t330 = extract<55:48>(v3771)
  t331 = extract<47:40>(v3771)
  t332 = extract<39:32>(v3771)
  t333 = extract<31:24>(v3771)
  t334 = extract<23:16>(v3771)
  t335 = extract<15:8>(v3771)
  t336 = (v3866 - v3873)
  t337 = (extract<31:0>(v3885) & extract<31:0>(v3813))
  t338 = extract<63:56>(v3888)
  t339 = extract<55:48>(v3888)
  t340 = extract<47:40>(v3888)
  t341 = extract<39:32>(v3888)
  t342 = extract<31:24>(v3887)
  t343 = extract<23:16>(v3887)
  t344 = extract<15:8>(v3887)
  t345 = (v4198 - v4205)
  t346 = extract<63:56>(v4288)
  t347 = extract<55:48>(v4288)
  t348 = extract<47:40>(v4288)
  t349 = extract<39:32>(v4288)
  t350 = extract<31:24>(v4288)
  t351 = extract<23:16>(v4288)
  t352 = extract<15:8>(v4288)
  t353 = (v4636 - v4643)
  t354 = extract<63:56>(v4730)
  t355 = extract<55:48>(v4730)
  t356 = extract<47:40>(v4730)
  t357 = extract<39:32>(v4730)
  t358 = extract<31:24>(v4730)
  t359 = extract<23:16>(v4730)
  t360 = extract<15:8>(v4730)
  t361 = (v5078 - v5085)
  t362 = extract<63:56>(v5159)
  t363 = extract<55:48>(v5159)
  t364 = extract<47:40>(v5159)
  t365 = extract<39:32>(v5159)
  t366 = extract<31:24>(v5159)
  t367 = extract<23:16>(v5159)
  t368 = extract<15:8>(v5159)
  t369 = extract<63:56>(v5277)
  t370 = extract<55:48>(v5277)
  t371 = extract<47:40>(v5277)
  t372 = extract<39:32>(v5277)
  t373 = extract<31:24>(v5277)
  t374 = extract<23:16>(v5277)
  t375 = extract<15:8>(v5277)
  t376 = extract<63:56>(v6322)
  t377 = extract<55:48>(v6322)
  t378 = extract<47:40>(v6322)
  t379 = extract<39:32>(v6322)
  t380 = extract<31:24>(v6322)
  t381 = extract<23:16>(v6322)
  t382 = extract<15:8>(v6322)
  t383 = extract<63:56>(v5525)
  t384 = extract<55:48>(v5525)
  t385 = extract<47:40>(v5525)
  t386 = extract<39:32>(v5525)
  t387 = extract<31:24>(v5525)
  t388 = extract<23:16>(v5525)
  t389 = extract<15:8>(v5525)
  t390 = extract<63:56>(v6512)
  t391 = extract<55:48>(v6512)
  t392 = extract<47:40>(v6512)
  t393 = extract<39:32>(v6512)
  t394 = extract<31:24>(v6512)
  t395 = extract<23:16>(v6512)
  t396 = extract<15:8>(v6512)
  t397 = extract<63:56>(v6948)
  t398 = extract<55:48>(v6948)
  t399 = extract<47:40>(v6948)
  t400 = extract<39:32>(v6948)
  t401 = extract<31:24>(v6948)
  t402 = extract<23:16>(v6948)
  t403 = extract<15:8>(v6948)
  t404 = extract<63:56>(v7088)
  t405 = extract<55:48>(v7088)
  t406 = extract<47:40>(v7088)
  t407 = extract<39:32>(v7088)
  t408 = extract<31:24>(v7088)
  t409 = extract<23:16>(v7088)
  t410 = extract<15:8>(v7088)
  t411 = extract<63:56>(v7259)
  t412 = extract<55:48>(v7259)
  t413 = extract<47:40>(v7259)
  t414 = extract<39:32>(v7259)
  t415 = extract<31:24>(v7259)
  t416 = extract<23:16>(v7259)
  t417 = extract<15:8>(v7259)
  t418 = extract<63:56>(v7267)
  t419 = extract<55:48>(v7267)
  t420 = extract<47:40>(v7267)
  t421 = extract<39:32>(v7267)
  t422 = extract<31:24>(v7267)
  t423 = extract<23:16>(v7267)
  t424 = extract<15:8>(v7267)
  t425 = extract<63:56>(v7299)
  t426 = extract<55:48>(v7299)
  t427 = extract<47:40>(v7299)
  t428 = extract<39:32>(v7299)
  t429 = extract<31:24>(v7299)
  t430 = extract<23:16>(v7299)
  t431 = extract<15:8>(v7299)
  t432 = extract<63:56>(v7297)
  t433 = extract<55:48>(v7297)
  t434 = extract<47:40>(v7297)
  t435 = extract<39:32>(v7297)
  t436 = extract<31:24>(v7297)
  t437 = extract<23:16>(v7297)
  t438 = extract<15:8>(v7297)
  t439 = extract<63:56>(v7253)
  t440 = extract<55:48>(v7253)
  t441 = extract<47:40>(v7253)
  t442 = extract<39:32>(v7253)
  t443 = extract<31:24>(v7253)
  t444 = extract<23:16>(v7253)
  t445 = extract<15:8>(v7253)
  t446 = extract<7:0>(v7479)
  t447 = (0x2 * extract<7:0>(v7479))
  t448 = (0x3 * extract<7:0>(v7479))
  t449 = (0x4 * extract<7:0>(v7479))
  t450 = (0x5 * extract<7:0>(v7479))
  t451 = (0x6 * extract<7:0>(v7479))
  t452 = (0x7 * extract<7:0>(v7479))
  t453 = (0x8 * extract<7:0>(v7479))
  t454 = (0x9 * extract<7:0>(v7479))
  t455 = (0xa * extract<7:0>(v7479))
  t456 = (0xb * extract<7:0>(v7479))
  t457 = (0xc * extract<7:0>(v7479))
  t458 = (0xd * extract<7:0>(v7479))
  t459 = (0xe * extract<7:0>(v7479))
  t460 = (0xf * extract<7:0>(v7479))
  t461 = (0x10 * extract<7:0>(v7479))
  t462 = (0x11 * extract<7:0>(v7479))
  t463 = (0x12 * extract<7:0>(v7479))
  t464 = (0x13 * extract<7:0>(v7479))
  t465 = (0x14 * extract<7:0>(v7479))
  t466 = (0x15 * extract<7:0>(v7479))
  t467 = (0x16 * extract<7:0>(v7479))
  t468 = (0x17 * extract<7:0>(v7479))
  t469 = (0x18 * extract<7:0>(v7479))
  t470 = (0x19 * extract<7:0>(v7479))
  t471 = (0x1a * extract<7:0>(v7479))
  t472 = (0x1b * extract<7:0>(v7479))
  t473 = (0x1c * extract<7:0>(v7479))
  t474 = (0x1d * extract<7:0>(v7479))
  t475 = (0x1e * extract<7:0>(v7479))
  t476 = (0x1f * extract<7:0>(v7479))
  t477 = (0x20 * extract<7:0>(v7479))
  t478 = (0x21 * extract<7:0>(v7479))
  t479 = (0x22 * extract<7:0>(v7479))
  t480 = (0x23 * extract<7:0>(v7479))
  t481 = (0x24 * extract<7:0>(v7479))
  t482 = (0x25 * extract<7:0>(v7479))
  t483 = (0x26 * extract<7:0>(v7479))
  t484 = (0x27 * extract<7:0>(v7479))
  t485 = (0x28 * extract<7:0>(v7479))
  t486 = (0x29 * extract<7:0>(v7479))
  t487 = (0x2a * extract<7:0>(v7479))
  t488 = (0x2b * extract<7:0>(v7479))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414b00ef: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140984100: mov rbp, rsp
    rbp = v2770;

    // 0x14098410a: mov r15, r12
    r15 = v2673;

    // 0x14098410d: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140984136: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140984176: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x14098417e: add r11, rax
    r11 = v2798;

    // 0x1409841d4: sub rcx, rax
    rcx = v2971;

    // 0x1409841eb: mov rbx, rdi
    rbx = v2824;

    // 0x1409841f5: add r11, rax
    r11 = v3001;

    // 0x1409841f8: add r11, rdx
    r11 = v3022;

    // 0x140984229: mov r11, r10
    r11 = v2887;

    // 0x140984245: mov rax, r10
    rax = v3098;

    // 0x14098424b: mov rcx, rax
    rcx = v3120;

    // 0x14098427e: add rax, rcx
    rax = v3125;

    // 0x14098428e: add rcx, rax
    rcx = v3191;

    // 0x14098429e: add r11, r11
    r11 = v3203;

    // 0x1409842a1: mov r10, rcx
    r10 = v3193;

    // 0x1409842a4: sub rcx, r11
    rcx = v3193;

    // 0x1409842a7: mov r11, rax
    r11 = v3175;

    // 0x1409842be: mov r11, rax
    r11 = v3175;

    // 0x1409842f2: mov rax, qword ptr [r15 + 0xc0]
    rax = v2390;

    // 0x140984303: add rdi, r8
    rdi = v3368;

    // 0x140984306: mov rax, rdx
    rax = v3337;

    // 0x14098432a: add rax, rcx
    rax = v3406;

    // 0x140984334: mov r8, qword ptr [r15 + 0x50]
    r8 = v2054;

    // 0x140984342: mov rax, r8
    rax = v3437;

    // 0x140984345: xor rax, rdx
    rax = t1;

    // 0x140984348: imul rax, rdx
    rax = t2;

    // 0x14098434c: mov rcx, rax
    rcx = v3450;

    // 0x14098434f: shr rcx, 0x3c
    rcx = t3;

    // 0x140984353: mov rdi, rax
    rdi = v3450;

    // 0x140984356: shr rdi, 0x20
    rdi = t4;

    // 0x14098435a: shr rdi, cl
    rdi = t5;

    // 0x14098435d: xor rdi, rax
    rdi = t6;

    // 0x140984360: mov r14, rdi
    r14 = v3479;

    // 0x14098436d: mov r10, r8
    r10 = v3437;

    // 0x140984370: xor r10, rdi
    r10 = t7;

    // 0x140984373: imul r10, rdi
    r10 = t8;

    // 0x140984377: mov rcx, r10
    rcx = v3499;

    // 0x14098437a: shr rcx, 0x3c
    rcx = t9;

    // 0x14098437e: mov rax, r10
    rax = v3499;

    // 0x140984381: shr rax, 0x20
    rax = t10;

    // 0x140984385: shr rax, cl
    rax = t11;

    // 0x140984388: imul r14, rdx
    r14 = t12;

    // 0x14098438c: xor rax, r10
    rax = t13;

    // 0x14098438f: imul rax, rdi
    rax = t14;

    // 0x14098439d: mov rdi, r8
    rdi = v3437;

    // 0x1409843a0: xor rdi, rdx
    rdi = t15;

    // 0x1409843a3: imul rdi, rdx
    rdi = t16;

    // 0x1409843a7: mov rcx, rdi
    rcx = v3554;

    // 0x1409843aa: shr rcx, 0x3c
    rcx = t17;

    // 0x1409843ae: mov r10, rdi
    r10 = v3554;

    // 0x1409843b1: shr r10, 0x20
    r10 = t18;

    // 0x1409843b5: shr r10, cl
    r10 = t19;

    // 0x1409843b8: xor r10, rdi
    r10 = t20;

    // 0x1409843bb: imul r10, rdx
    r10 = t21;

    // 0x1409843bf: xor r10, rax
    r10 = t22;

    // 0x1409843cc: xor rdi, r10
    rdi = t23;

    // 0x1409843d9: mov r10, r8
    r10 = v3437;

    // 0x1409843dc: xor r10, rdx
    r10 = t24;

    // 0x1409843df: imul r10, rdx
    r10 = t25;

    // 0x1409843e3: mov rcx, r10
    rcx = v3621;

    // 0x1409843e6: shr rcx, 0x3c
    rcx = t26;

    // 0x1409843ea: mov r11, r10
    r11 = v3621;

    // 0x1409843ed: shr r11, 0x20
    r11 = t27;

    // 0x1409843f1: shr r11, cl
    r11 = t28;

    // 0x1409843f4: xor r11, r10
    r11 = t29;

    // 0x1409843f7: imul r11, rdx
    r11 = t30;

    // 0x1409843fb: xor r11, rax
    r11 = t31;

    // 0x140984408: xor rcx, r11
    rcx = t32;

    // 0x140984445: add rdx, qword ptr [r15 + 0x170]
    rdx = t33;

    // 0x140984457: xor r14, rax
    r14 = t34;

    // 0x14098446b: add rdx, r14
    rdx = t35;

    // 0x140984470: or rcx, rdi
    rcx = t36;

    // 0x140984473: sete bl
    rbx = t37;

    // 0x140984480: mov r10, r8
    r10 = v3437;

    // 0x140984483: xor r10, rdi
    r10 = t38;

    // 0x140984486: imul r10, rdi
    r10 = t39;

    // 0x14098448a: mov rcx, r10
    rcx = v3826;

    // 0x14098448d: shr rcx, 0x3c
    rcx = t40;

    // 0x140984491: mov r11, r10
    r11 = v3826;

    // 0x140984494: shr r11, 0x20
    r11 = t41;

    // 0x140984498: shr r11, cl
    r11 = t42;

    // 0x14098449b: xor r11, r10
    r11 = t43;

    // 0x14098449e: imul r11, rdi
    r11 = t44;

    // 0x1409844a2: xor r11, rax
    r11 = t45;

    // 0x1409844b7: sete sil
    rsi = t46;

    // 0x1409844bb: and esi, ebx
    rsi = t47;

    // 0x1409844c1: mov rdi, qword ptr [r15 + 0x158]
    rdi = v2059;

    // 0x1409844d2: mov rax, rdi
    rax = v3906;

    // 0x1409844d5: xor rax, r11
    rax = t48;

    // 0x1409844d8: imul rax, r11
    rax = t49;

    // 0x1409844dc: mov rcx, rax
    rcx = v3919;

    // 0x1409844df: shr rcx, 0x3c
    rcx = t50;

    // 0x1409844e3: mov r10, rax
    r10 = v3919;

    // 0x1409844e6: shr r10, 0x20
    r10 = t51;

    // 0x1409844ea: shr r10, cl
    r10 = t52;

    // 0x1409844ed: xor r10, rax
    r10 = t53;

    // 0x1409844fa: mov r14, rdi
    r14 = v3906;

    // 0x1409844fd: xor r14, rbx
    r14 = t54;

    // 0x140984500: imul r14, rbx
    r14 = t55;

    // 0x140984504: mov rcx, r14
    rcx = v3966;

    // 0x140984507: shr rcx, 0x3c
    rcx = t56;

    // 0x14098450b: mov rax, r14
    rax = v3966;

    // 0x14098450e: shr rax, 0x20
    rax = t57;

    // 0x140984512: shr rax, cl
    rax = t58;

    // 0x140984515: imul r10, r11
    r10 = t59;

    // 0x140984519: xor rax, r14
    rax = t60;

    // 0x14098451c: imul rax, rbx
    rax = t61;

    // 0x140984520: xor r10, rax
    r10 = t62;

    // 0x14098452d: mov rbx, rdi
    rbx = v3906;

    // 0x140984530: xor rbx, r11
    rbx = t63;

    // 0x140984533: imul rbx, r11
    rbx = t64;

    // 0x140984537: mov rcx, rbx
    rcx = v4028;

    // 0x14098453a: shr rcx, 0x3c
    rcx = t65;

    // 0x14098453e: mov r14, rbx
    r14 = v4028;

    // 0x140984541: shr r14, 0x20
    r14 = t66;

    // 0x140984545: shr r14, cl
    r14 = t67;

    // 0x140984552: xor rcx, r10
    rcx = t68;

    // 0x140984555: xor r14, rbx
    r14 = t69;

    // 0x140984558: imul r14, r11
    r14 = t70;

    // 0x14098455c: xor r14, rax
    r14 = t71;

    // 0x140984569: xor r10, r14
    r10 = t72;

    // 0x14098456c: imul rdx, rsi
    rdx = t73;

    // 0x140984584: sub r11, rdx
    r11 = t74;

    // 0x14098458b: or r10, rcx
    r10 = t75;

    // 0x14098458e: sete bl
    rbx = t76;

    // 0x14098459b: mov r14, rdi
    r14 = v3906;

    // 0x14098459e: xor r14, r10
    r14 = t77;

    // 0x1409845a1: imul r14, r10
    r14 = t78;

    // 0x1409845a5: mov rcx, r14
    rcx = v4151;

    // 0x1409845a8: shr rcx, 0x3c
    rcx = t79;

    // 0x1409845ac: mov r15, r14
    r15 = v4151;

    // 0x1409845af: shr r15, 0x20
    r15 = t80;

    // 0x1409845b3: shr r15, cl
    r15 = t81;

    // 0x1409845b6: xor r15, r14
    r15 = t82;

    // 0x1409845b9: imul r15, r10
    r15 = t83;

    // 0x1409845c0: xor r15, rax
    r15 = t84;

    // 0x1409845d6: sete r10b
    r10 = t85;

    // 0x1409845ef: xor rdi, r9
    rdi = t86;

    // 0x1409845f2: imul rdi, r9
    rdi = t87;

    // 0x1409845f6: mov rcx, rdi
    rcx = v4248;

    // 0x1409845f9: shr rcx, 0x3c
    rcx = t88;

    // 0x1409845fd: mov rbx, rdi
    rbx = v4248;

    // 0x140984600: shr rbx, 0x20
    rbx = t89;

    // 0x140984604: shr rbx, cl
    rbx = t90;

    // 0x140984607: xor rbx, rdi
    rbx = t91;

    // 0x14098460a: imul rbx, r9
    rbx = t92;

    // 0x14098460e: xor rbx, rax
    rbx = t93;

    // 0x140984618: add r11, rdx
    r11 = v4093;

    // 0x14098461b: mov rax, rbx
    rax = v4288;

    // 0x14098461e: sub rax, r11
    rax = t94;

    // 0x14098462b: add rdi, rax
    rdi = t95;

    // 0x140984638: mov r9, r8
    r9 = v3437;

    // 0x14098463b: xor r9, rax
    r9 = t96;

    // 0x14098463e: imul r9, rax
    r9 = t97;

    // 0x140984642: mov rcx, r9
    rcx = v4345;

    // 0x140984645: shr rcx, 0x3c
    rcx = t98;

    // 0x140984649: mov rdx, r9
    rdx = v4345;

    // 0x14098464c: shr rdx, 0x20
    rdx = t99;

    // 0x140984650: shr rdx, cl
    rdx = t100;

    // 0x140984657: add rdi, r11
    rdi = v4306;

    // 0x14098465a: xor rdx, r9
    rdx = t101;

    // 0x14098465d: imul rdx, rax
    rdx = t102;

    // 0x14098466b: mov r10, r8
    r10 = v3437;

    // 0x14098466e: xor r10, r9
    r10 = t103;

    // 0x140984671: imul r10, r9
    r10 = t104;

    // 0x140984675: mov rcx, r10
    rcx = v4408;

    // 0x140984678: shr rcx, 0x3c
    rcx = t105;

    // 0x14098467c: mov rax, r10
    rax = v4408;

    // 0x14098467f: shr rax, 0x20
    rax = t106;

    // 0x140984683: shr rax, cl
    rax = t107;

    // 0x140984686: xor rax, r10
    rax = t108;

    // 0x140984689: imul rax, r9
    rax = t109;

    // 0x14098468d: xor rdx, rax
    rdx = t110;

    // 0x14098469a: mov r10, r8
    r10 = v3437;

    // 0x14098469d: xor r10, r9
    r10 = t111;

    // 0x1409846a0: imul r10, r9
    r10 = t112;

    // 0x1409846a4: mov rcx, r10
    rcx = v4466;

    // 0x1409846a7: shr rcx, 0x3c
    rcx = t113;

    // 0x1409846ab: mov r11, r10
    r11 = v4466;

    // 0x1409846ae: shr r11, 0x20
    r11 = t114;

    // 0x1409846b2: shr r11, cl
    r11 = t115;

    // 0x1409846bf: xor rcx, rdx
    rcx = t116;

    // 0x1409846c2: xor r11, r10
    r11 = t117;

    // 0x1409846c5: imul r11, r9
    r11 = t118;

    // 0x1409846c9: xor r11, rax
    r11 = t119;

    // 0x1409846d6: xor rdx, r11
    rdx = t120;

    // 0x1409846dc: mov rsi, qword ptr [rbp - 8]
    rsi = v2874;

    // 0x1409846ed: sub r9, rdi
    r9 = t121;

    // 0x1409846fc: or rdx, rcx
    rdx = t122;

    // 0x1409846ff: sete dl
    rdx = t123;

    // 0x140984702: and dl, sil
    rdx = t124;

    // 0x14098470f: mov r10, r8
    r10 = v3437;

    // 0x140984712: xor r10, rsi
    r10 = t125;

    // 0x140984715: imul r10, rsi
    r10 = t126;

    // 0x140984719: mov rcx, r10
    rcx = v4596;

    // 0x14098471c: shr rcx, 0x3c
    rcx = t127;

    // 0x140984720: mov r11, r10
    r11 = v4596;

    // 0x140984723: shr r11, 0x20
    r11 = t128;

    // 0x140984727: shr r11, cl
    r11 = t129;

    // 0x14098472a: xor r11, r10
    r11 = t130;

    // 0x14098472d: imul r11, rsi
    r11 = t131;

    // 0x140984731: xor r11, rax
    r11 = t132;

    // 0x140984746: sete sil
    rsi = t133;

    // 0x14098474f: mov r15, rsi
    r15 = v4659;

    // 0x140984760: mov rsi, r8
    rsi = v3437;

    // 0x140984763: xor rsi, rdx
    rsi = t134;

    // 0x140984766: imul rsi, rdx
    rsi = t135;

    // 0x14098476a: mov rcx, rsi
    rcx = v4690;

    // 0x14098476d: shr rcx, 0x3c
    rcx = t136;

    // 0x140984771: mov r10, rsi
    r10 = v4690;

    // 0x140984774: shr r10, 0x20
    r10 = t137;

    // 0x140984778: shr r10, cl
    r10 = t138;

    // 0x14098477b: xor r10, rsi
    r10 = t139;

    // 0x14098477e: imul r10, rdx
    r10 = t140;

    // 0x140984782: xor r10, rax
    r10 = t141;

    // 0x14098478c: mov rax, r10
    rax = v4730;

    // 0x14098478f: sub rax, rdi
    rax = t142;

    // 0x140984792: sub rax, r9
    rax = v4750;

    // 0x14098479f: add rsi, rax
    rsi = t143;

    // 0x1409847ac: mov r10, r8
    r10 = v3437;

    // 0x1409847af: xor r10, rdx
    r10 = t144;

    // 0x1409847b2: imul r10, rdx
    r10 = t145;

    // 0x1409847b6: mov rcx, r10
    rcx = v4787;

    // 0x1409847b9: shr rcx, 0x3c
    rcx = t146;

    // 0x1409847bd: mov rax, r10
    rax = v4787;

    // 0x1409847c0: shr rax, 0x20
    rax = t147;

    // 0x1409847c4: shr rax, cl
    rax = t148;

    // 0x1409847d1: mov rbx, r8
    rbx = v3437;

    // 0x1409847d4: xor rbx, r11
    rbx = t149;

    // 0x1409847d7: imul rbx, r11
    rbx = t150;

    // 0x1409847db: mov rcx, rbx
    rcx = v4827;

    // 0x1409847de: shr rcx, 0x3c
    rcx = t151;

    // 0x1409847e2: mov r14, rbx
    r14 = v4827;

    // 0x1409847e5: shr r14, 0x20
    r14 = t152;

    // 0x1409847e9: shr r14, cl
    r14 = t153;

    // 0x1409847ec: xor rax, r10
    rax = t154;

    // 0x1409847ef: imul rax, rdx
    rax = t155;

    // 0x1409847f3: xor r14, rbx
    r14 = t156;

    // 0x1409847f6: imul r14, r11
    r14 = t157;

    // 0x1409847fa: xor r14, rax
    r14 = t158;

    // 0x140984807: xor r11, r14
    r11 = t159;

    // 0x140984814: mov r10, r8
    r10 = v3437;

    // 0x140984817: xor r10, rdx
    r10 = t160;

    // 0x14098481a: imul r10, rdx
    r10 = t161;

    // 0x14098481e: mov rcx, r10
    rcx = v4905;

    // 0x140984821: shr rcx, 0x3c
    rcx = t162;

    // 0x140984825: mov rbx, r10
    rbx = v4905;

    // 0x140984828: shr rbx, 0x20
    rbx = t163;

    // 0x14098482c: shr rbx, cl
    rbx = t164;

    // 0x14098482f: xor rbx, r10
    rbx = t165;

    // 0x140984832: imul rbx, rdx
    rbx = t166;

    // 0x140984836: xor rbx, rax
    rbx = t167;

    // 0x140984843: xor rcx, rbx
    rcx = t168;

    // 0x140984854: add rdx, rdi
    rdx = v4378;

    // 0x140984861: sub r10, rdx
    r10 = t169;

    // 0x14098486f: or rcx, r11
    rcx = t170;

    // 0x140984872: sete bl
    rbx = t171;

    // 0x140984882: mov r14, r8
    r14 = v3437;

    // 0x140984885: xor r14, r11
    r14 = t172;

    // 0x140984888: imul r14, r11
    r14 = t173;

    // 0x14098488c: mov rcx, r14
    rcx = v5038;

    // 0x14098488f: shr rcx, 0x3c
    rcx = t174;

    // 0x140984893: mov r12, r14
    r12 = v5038;

    // 0x140984896: shr r12, 0x20
    r12 = t175;

    // 0x14098489a: shr r12, cl
    r12 = t176;

    // 0x14098489d: xor r12, r14
    r12 = t177;

    // 0x1409848a0: imul r12, r11
    r12 = t178;

    // 0x1409848a4: xor r12, rax
    r12 = t179;

    // 0x1409848ba: sete r11b
    r11 = t180;

    // 0x1409848c4: mov r14, r11
    r14 = v5101;

    // 0x1409848d1: xor r8, r11
    r8 = t181;

    // 0x1409848d4: imul r8, r11
    r8 = t182;

    // 0x1409848d8: mov rcx, r8
    rcx = v5119;

    // 0x1409848db: shr rcx, 0x3c
    rcx = t183;

    // 0x1409848df: mov rbx, r8
    rbx = v5119;

    // 0x1409848e2: shr rbx, 0x20
    rbx = t184;

    // 0x1409848e6: shr rbx, cl
    rbx = t185;

    // 0x1409848e9: xor rbx, r8
    rbx = t186;

    // 0x1409848ec: imul rbx, r11
    rbx = t187;

    // 0x1409848f0: xor rbx, rax
    rbx = t188;

    // 0x1409848f7: mov rax, rbx
    rax = v5159;

    // 0x1409848fa: sub rax, rdi
    rax = t189;

    // 0x1409848fd: sub rax, r9
    rax = v5179;

    // 0x140984900: sub rax, rsi
    rax = v5187;

    // 0x140984903: sub rax, r10
    rax = v5195;

    // 0x140984910: add rcx, rax
    rcx = t190;

    // 0x140984913: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2792;

    // 0x140984917: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x14098491e: add rdx, rax
    rdx = t191;

    // 0x140984921: add rdx, r10
    rdx = v5236;

    // 0x14098492e: add rax, rdx
    rax = t192;

    // 0x140984939: add rax, rcx
    rax = v5254;

    // 0x140984978: mov rax, qword ptr [rsi + 0x150]
    rax = v2403;

    // 0x14098497f: xor rdx, rax
    rdx = t193;

    // 0x140984982: mov r15, qword ptr [rsi + 8]
    r15 = v2048;

    // 0x140984986: sub r15, rdx
    r15 = t194;

    // 0x140984989: mov rsi, r15
    rsi = v5356;

    // 0x14098498c: imul rsi, qword ptr [rbp - 0x28]
    rsi = t195;

    // 0x140984991: add rdx, rsi
    rdx = t196;

    // 0x140984994: xor rcx, rax
    rcx = t197;

    // 0x140984997: sub rcx, rdx
    rcx = t198;

    // 0x14098499f: add rsi, rcx
    rsi = v5366;

    // 0x1409849a2: sub r15, rsi
    r15 = t199;

    // 0x1409849a5: sub rax, rdx
    rax = t200;

    // 0x1409849a8: lea rdi, [rdx + rcx]
    rdi = v5370;

    // 0x1409849ac: sub rax, rcx
    rax = v5413;

    // 0x1409849af: mov rcx, qword ptr [rbp - 8]
    rcx = v4659;

    // 0x1409849b3: or rcx, qword ptr [rbp - 0x10]
    rcx = v4552;

    // 0x1409849bb: or rcx, qword ptr [rbp - 0x18]
    rcx = v4221;

    // 0x1409849c3: add rdi, rcx
    rdi = v5421;

    // 0x1409849c6: sub rax, rcx
    rax = v5423;

    // 0x1409849c9: sub r15, rcx
    r15 = v5405;

    // 0x1409849d1: add rdi, rax
    rdi = v5462;

    // 0x1409849d4: sub r15, rax
    r15 = v5478;

    // 0x1409849e5: mov r8, qword ptr [rbp - 0x88]
    r8 = v3098;

    // 0x1409849ec: mov rax, r8
    rax = v5512;

    // 0x1409849f2: mov rsi, rax
    rsi = v5516;

    // 0x1409849f5: mov r9, rdx
    r9 = v5517;

    // 0x1409849f8: add r15, rdi
    r15 = v5490;

    // 0x140984a09: mov rax, qword ptr [rbp - 0x90]
    rax = v3150;

    // 0x140984a13: mov rdi, rax
    rdi = v5541;

    // 0x140984a16: mov rax, rdx
    rax = v5542;

    // 0x140984a1c: add rdi, rsi
    rdi = v5521;

    // 0x140984a4c: mov r10, rdi
    r10 = v5558;

    // 0x140984a53: mov rdx, rdi
    rdx = v5558;

    // 0x140984a9a: mov rax, rdi
    rax = v5558;

    // 0x140984ad4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2792;

    // 0x140984ad8: mov r12, qword ptr [rcx + 0x30]
    r12 = v2050;

    // 0x140984ae6: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3030;

    // 0x140984aea: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3418;

    // 0x140984b29: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2887;

    // 0x140984b2d: mov rdi, rcx
    rdi = v5957;

    // 0x140984b33: mov r10, rcx
    r10 = v5957;

    // 0x140984b4b: mov r11, rdi
    r11 = v5988;

    // 0x140984b52: add r11, rdx
    r11 = v5984;

    // 0x140984b5c: mov r13, rax
    r13 = v6009;

    // 0x140984b63: add r13, r11
    r13 = v6001;

    // 0x140984b73: add rbx, rbx
    rbx = v6032;

    // 0x140984b80: add r8, r13
    r8 = v6047;

    // 0x140984b83: mov r9, r8
    r9 = v6049;

    // 0x140984b86: sub r8, rbx
    r8 = v6049;

    // 0x140984ba2: mov r10, rcx
    r10 = v5957;

    // 0x140984bb8: sub r12, rsi
    r12 = t201;

    // 0x140984bbb: mov r10, r12
    r10 = v6141;

    // 0x140984bbe: imul r10, qword ptr [rbp - 0x28]
    r10 = t202;

    // 0x140984bc3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4221;

    // 0x140984bc7: or rcx, qword ptr [rbp - 0x20]
    rcx = v4099;

    // 0x140984bcb: mov rbx, r11
    rbx = v6001;

    // 0x140984bde: mov r14, r13
    r14 = v6022;

    // 0x140984bf1: mov r13, r11
    r13 = v6175;

    // 0x140984c34: mov rax, qword ptr [rbp - 0x40]
    rax = v2792;

    // 0x140984c38: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5277;

    // 0x140984c54: lea rdx, [r10 + rsi]
    rdx = t203;

    // 0x140984c58: sub r13, r10
    r13 = t204;

    // 0x140984c5b: sub r12, r10
    r12 = t205;

    // 0x140984c62: add rdx, r13
    rdx = v6376;

    // 0x140984c65: sub r12, r13
    r12 = v6386;

    // 0x140984c72: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5223;

    // 0x140984c79: add r13, qword ptr [rbp - 0xa0]
    r13 = t206;

    // 0x140984c80: mov r9, qword ptr [rbp - 0x18]
    r9 = v4221;

    // 0x140984c99: sub rbx, r13
    rbx = v6416;

    // 0x140984ca9: mov r14, qword ptr [rbp - 0x10]
    r14 = v4552;

    // 0x140984cb1: or r14, qword ptr [rbp - 0x48]
    r14 = v4994;

    // 0x140984cb5: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5108;

    // 0x140984cb9: or r14, rsi
    r14 = v6492;

    // 0x140984cbc: or r14, qword ptr [rbp - 8]
    r14 = v4659;

    // 0x140984cc4: add r12, rdx
    r12 = v6398;

    // 0x140984cc7: mov r10, rax
    r10 = v6320;

    // 0x140984cd8: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2794;

    // 0x140984d0c: mov rax, qword ptr [rbp - 0xb8]
    rax = v3722;

    // 0x140984d13: sub rax, rcx
    rax = v6587;

    // 0x140984d1a: add rcx, r15
    rcx = v6564;

    // 0x140984d1d: add rcx, rax
    rcx = v6601;

    // 0x140984d24: mov r15, r10
    r15 = v6520;

    // 0x140984d31: mov r10, qword ptr [rbp - 0x70]
    r10 = v5433;

    // 0x140984d47: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2824;

    // 0x140984d56: add rcx, rdx
    rcx = v6668;

    // 0x140984d60: mov rdx, r15
    rdx = v6628;

    // 0x140984d6d: imul rcx, qword ptr [rbp - 0x28]
    rcx = t207;

    // 0x140984d7c: add r11, rcx
    r11 = t208;

    // 0x140984d84: sub rcx, r11
    rcx = v6701;

    // 0x140984d91: add rsi, rcx
    rsi = t209;

    // 0x140984d98: sub rcx, rsi
    rcx = v6719;

    // 0x140984da5: add rax, rcx
    rax = t210;

    // 0x140984da8: mov r9, r10
    r9 = v6643;

    // 0x140984db3: mov rax, qword ptr [rbp - 0x60]
    rax = v2887;

    // 0x140984dc9: mov r12, r15
    r12 = v6784;

    // 0x140984dcc: sub r12, rax
    r12 = v6788;

    // 0x140984dcf: add r12, qword ptr [rbp - 0xe0]
    r12 = v3337;

    // 0x140984de4: add r9, rax
    r9 = v6776;

    // 0x140984deb: add rax, r15
    rax = v6784;

    // 0x140984dee: mov r15, qword ptr [rbp - 0x48]
    r15 = v4994;

    // 0x140984df6: add r9, r12
    r9 = v6834;

    // 0x140984df9: sub rax, r12
    rax = v6824;

    // 0x140984dfc: mov r12, qword ptr [rbp - 0x50]
    r12 = v5108;

    // 0x140984e04: add rax, r9
    rax = v6838;

    // 0x140984e18: mov r9, qword ptr [rbp - 0x28]
    r9 = v3888;

    // 0x140984e1c: imul rax, r9
    rax = t211;

    // 0x140984e20: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3741;

    // 0x140984e27: imul r9, r10
    r9 = t212;

    // 0x140984e2b: sub rdi, r9
    rdi = t213;

    // 0x140984e33: or r14, qword ptr [rbp - 0x18]
    r14 = v4221;

    // 0x140984e37: sub r10, r9
    r10 = t214;

    // 0x140984e3a: sub r10, rdi
    r10 = v6912;

    // 0x140984e41: add r9, qword ptr [rbp - 0x10]
    r9 = t215;

    // 0x140984e45: add r9, rdi
    r9 = v6932;

    // 0x140984e48: add r9, r10
    r9 = v6940;

    // 0x140984e52: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4730;

    // 0x140984e59: add rdi, rbx
    rdi = t216;

    // 0x140984e5c: sub rdi, r8
    rdi = v6969;

    // 0x140984e5f: mov r9, rdi
    r9 = v6977;

    // 0x140984e6c: add rdi, r9
    rdi = t217;

    // 0x140984e74: add rbx, qword ptr [rbp - 0x80]
    rbx = t218;

    // 0x140984e78: sub rbx, r8
    rbx = v7001;

    // 0x140984e7b: sub rbx, rdi
    rbx = v7009;

    // 0x140984e88: add r9, rbx
    r9 = t219;

    // 0x140984e8b: add r8, r13
    r8 = v6436;

    // 0x140984e8e: add r8, rdi
    r8 = v6997;

    // 0x140984e9b: add rdi, r8
    rdi = v7051;

    // 0x140984ea2: mov r8, r12
    r8 = v6854;

    // 0x140984ea5: add rdi, r9
    rdi = v7053;

    // 0x140984eaf: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6442;

    // 0x140984eb3: add rdi, qword ptr [rbp - 0xd8]
    rdi = t220;

    // 0x140984ec1: mov r12, rdx
    r12 = v6697;

    // 0x140984ec4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6761;

    // 0x140984ec8: sub rcx, rdx
    rcx = v6741;

    // 0x140984ed5: add rdi, rcx
    rdi = t221;

    // 0x140984edc: sub rcx, rdi
    rcx = v7111;

    // 0x140984ee9: add rcx, r9
    rcx = t222;

    // 0x140984ef0: add rax, qword ptr [rbp - 0xe8]
    rax = t223;

    // 0x140984ef7: add rax, r11
    rax = v7155;

    // 0x140984efa: add rax, rsi
    rax = v7163;

    // 0x140984efd: add rax, rdx
    rax = v7171;

    // 0x140984f00: add rax, rdi
    rax = v7179;

    // 0x140984f03: add rax, rcx
    rax = v7187;

    // 0x140984f10: add rcx, rax
    rcx = t224;

    // 0x140984f13: add rcx, qword ptr [rbp - 0x58]
    rcx = t225;

    // 0x140984f1e: pop rbp
    rbp = v2057;

    // 0x14044fba3: mov rsp, r12
    rsp = v7107;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5525;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6512;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6609;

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
    rax = v6860;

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
    rdx = v6948;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v7303;

    // 0x14001603c: mov rax, rcx
    rax = v7247;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v7247;

    // 0x140016056: imul r10, r9
    r10 = t226;

    // 0x14001605a: mov rbx, r10
    rbx = v7391;

    // 0x14001605d: shr rbx, 0x20
    rbx = t227;

    // 0x140016061: mov rcx, r10
    rcx = v7391;

    // 0x140016064: shr rcx, 0x3c
    rcx = t228;

    // 0x140016068: shr rbx, cl
    rbx = t229;

    // 0x14001606b: xor rbx, r10
    rbx = t230;

    // 0x14001606e: imul rbx, r9
    rbx = t231;

    // 0x140016072: xor rbx, rax
    rbx = t232;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t233;

    // 0x140016099: xor rdi, rax
    rdi = t234;

    // 0x14001609c: xor rdi, rcx
    rdi = t235;

    // 0x14001609f: imul rbx, rdx
    rbx = t236;

    // 0x1400160aa: sub rax, rbx
    rax = t237;

    // 0x1400160ad: mov rcx, rdi
    rcx = v7466;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t238;
    *(uint8_t*)0x7fff001fee4e = t239;
    *(uint8_t*)0x7fff001fee4d = t240;
    *(uint8_t*)0x7fff001fee4c = t241;
    *(uint8_t*)0x7fff001fee4b = t242;
    *(uint8_t*)0x7fff001fee4a = t243;
    *(uint8_t*)0x7fff001fee49 = t244;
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
    *(uint8_t*)0x7fff001fee77 = t245;
    *(uint8_t*)0x7fff001fee76 = t246;
    *(uint8_t*)0x7fff001fee75 = t247;
    *(uint8_t*)0x7fff001fee74 = t248;
    *(uint8_t*)0x7fff001fee73 = t249;
    *(uint8_t*)0x7fff001fee72 = t250;
    *(uint8_t*)0x7fff001fee71 = t251;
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
    *(uint8_t*)0x7fff001fee97 = t252;
    *(uint8_t*)0x7fff001fee96 = t253;
    *(uint8_t*)0x7fff001fee95 = t254;
    *(uint8_t*)0x7fff001fee94 = t255;
    *(uint8_t*)0x7fff001fee93 = t256;
    *(uint8_t*)0x7fff001fee92 = t257;
    *(uint8_t*)0x7fff001fee91 = t258;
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
    *(uint8_t*)0x7fff001feecf = t259;
    *(uint8_t*)0x7fff001feece = t260;
    *(uint8_t*)0x7fff001feecd = t261;
    *(uint8_t*)0x7fff001feecc = t262;
    *(uint8_t*)0x7fff001feecb = t263;
    *(uint8_t*)0x7fff001feeca = t264;
    *(uint8_t*)0x7fff001feec9 = t265;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t266;
    *(uint8_t*)0x7fff001fee26 = t267;
    *(uint8_t*)0x7fff001fee25 = t268;
    *(uint8_t*)0x7fff001fee24 = t269;
    *(uint8_t*)0x7fff001fee23 = t270;
    *(uint8_t*)0x7fff001fee22 = t271;
    *(uint8_t*)0x7fff001fee21 = t272;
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
    *(uint8_t*)0x7fff001fef2f = t273;
    *(uint8_t*)0x7fff001fef2e = t274;
    *(uint8_t*)0x7fff001fef2d = t275;
    *(uint8_t*)0x7fff001fef2c = t276;
    *(uint8_t*)0x7fff001fef2b = t277;
    *(uint8_t*)0x7fff001fef2a = t278;
    *(uint8_t*)0x7fff001fef29 = t279;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t280;
    *(uint8_t*)0x7fff001fef3e = t281;
    *(uint8_t*)0x7fff001fef3d = t282;
    *(uint8_t*)0x7fff001fef3c = t283;
    *(uint8_t*)0x7fff001fef3b = t284;
    *(uint8_t*)0x7fff001fef3a = t285;
    *(uint8_t*)0x7fff001fef39 = t286;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t287;
    *(uint8_t*)0x7fff001fef46 = t288;
    *(uint8_t*)0x7fff001fef45 = t289;
    *(uint8_t*)0x7fff001fef44 = t290;
    *(uint8_t*)0x7fff001fef43 = t291;
    *(uint8_t*)0x7fff001fef42 = t292;
    *(uint8_t*)0x7fff001fef41 = t293;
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
    *(uint8_t*)0x7fff001fef67 = t294;
    *(uint8_t*)0x7fff001fef66 = t295;
    *(uint8_t*)0x7fff001fef65 = t296;
    *(uint8_t*)0x7fff001fef64 = t297;
    *(uint8_t*)0x7fff001fef63 = t298;
    *(uint8_t*)0x7fff001fef62 = t299;
    *(uint8_t*)0x7fff001fef61 = t300;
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
    *(uint8_t*)0x7fff001fef97 = t301;
    *(uint8_t*)0x7fff001fef96 = t302;
    *(uint8_t*)0x7fff001fef95 = t303;
    *(uint8_t*)0x7fff001fef94 = t304;
    *(uint8_t*)0x7fff001fef93 = t305;
    *(uint8_t*)0x7fff001fef92 = t306;
    *(uint8_t*)0x7fff001fef91 = t307;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t308;
    *(uint8_t*)0x7fff001fef9e = t309;
    *(uint8_t*)0x7fff001fef9d = t310;
    *(uint8_t*)0x7fff001fef9c = t311;
    *(uint8_t*)0x7fff001fef9b = t312;
    *(uint8_t*)0x7fff001fef9a = t313;
    *(uint8_t*)0x7fff001fef99 = t314;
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
    *(uint8_t*)0x7fff001fefb7 = t315;
    *(uint8_t*)0x7fff001fefb6 = t316;
    *(uint8_t*)0x7fff001fefb5 = t317;
    *(uint8_t*)0x7fff001fefb4 = t318;
    *(uint8_t*)0x7fff001fefb3 = t319;
    *(uint8_t*)0x7fff001fefb2 = t320;
    *(uint8_t*)0x7fff001fefb1 = t321;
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

    // 0x14048df8c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414b0100: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414b0111: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1409840ff: push rbp
    *(uint8_t*)0x7fff001fee37 = t294;
    *(uint8_t*)0x7fff001fee36 = t295;
    *(uint8_t*)0x7fff001fee35 = t296;
    *(uint8_t*)0x7fff001fee34 = t297;
    *(uint8_t*)0x7fff001fee33 = t298;
    *(uint8_t*)0x7fff001fee32 = t299;
    *(uint8_t*)0x7fff001fee31 = t300;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14098412f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf815461555c26b90;

    // 0x14098416b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x9f3c117fb2ec4f70;

    // 0x140984172: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2874;

    // 0x1409841a9: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6656ea87f17f6945;

    // 0x1409841bd: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6656ea87f17f6946;

    // 0x1409841ee: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2824;

    // 0x1409841fb: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3030;

    // 0x14098422c: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2887;

    // 0x140984234: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3098;

    // 0x14098426a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3150;

    // 0x1409842d0: cmp r10, r11
    *(bytes<0>*)<sym> = v3262;

    // 0x1409842d9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409842eb: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0xb4;
    *(uint8_t*)0x7fff001fed56 = 0x73;
    *(uint8_t*)0x7fff001fed55 = 0xee;
    *(uint8_t*)0x7fff001fed54 = 0x7a;
    *(uint8_t*)0x7fff001fed53 = 0xc7;
    *(uint8_t*)0x7fff001fed52 = 0xc8;
    *(uint8_t*)0x7fff001fed51 = 0xba;
    *(uint64_t*)0x7fff001fed50 = v3337;

    // 0x1409842f9: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3355;

    // 0x14098432d: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x1;
    *(uint8_t*)0x7fff001fed89 = 0x60;
    *(uint64_t*)0x7fff001fed88 = v3418;

    // 0x140984418: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x4a;
    *(uint8_t*)0x7fff001fed86 = 0x11;
    *(uint8_t*)0x7fff001fed85 = 0xf0;
    *(uint8_t*)0x7fff001fed84 = 0x88;
    *(uint8_t*)0x7fff001fed83 = 0xa5;
    *(uint8_t*)0x7fff001fed82 = 0xf4;
    *(uint8_t*)0x7fff001fed81 = 0x82;
    *(uint64_t*)0x7fff001fed80 = v3679;

    // 0x140984423: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x4a;
    *(uint8_t*)0x7fff001fed76 = 0x12;
    *(uint8_t*)0x7fff001fed75 = 0x70;
    *(uint8_t*)0x7fff001fed74 = 0x87;
    *(uint8_t*)0x7fff001fed73 = 0xa6;
    *(uint8_t*)0x7fff001fed72 = 0x14;
    *(uint8_t*)0x7fff001fed71 = 0x72;
    *(uint64_t*)0x7fff001fed70 = v3697;

    // 0x14098443e: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0xff;
    *(uint8_t*)0x7fff001fed7e = 0xff;
    *(uint8_t*)0x7fff001fed7d = 0xe0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0xff;
    *(uint8_t*)0x7fff001fed7a = 0xe0;
    *(uint8_t*)0x7fff001fed79 = 0x13;
    *(uint64_t*)0x7fff001fed78 = v3722;

    // 0x14098444c: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x140984450: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t322;
    *(uint8_t*)0x7fff001fed66 = t323;
    *(uint8_t*)0x7fff001fed65 = t324;
    *(uint8_t*)0x7fff001fed64 = t325;
    *(uint8_t*)0x7fff001fed63 = t326;
    *(uint8_t*)0x7fff001fed62 = t327;
    *(uint8_t*)0x7fff001fed61 = t328;
    *(uint64_t*)0x7fff001fed60 = v3741;

    // 0x14098445a: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = t329;
    *(uint8_t*)0x7fff001fed5e = t330;
    *(uint8_t*)0x7fff001fed5d = t331;
    *(uint8_t*)0x7fff001fed5c = t332;
    *(uint8_t*)0x7fff001fed5b = t333;
    *(uint8_t*)0x7fff001fed5a = t334;
    *(uint8_t*)0x7fff001fed59 = t335;
    *(uint64_t*)0x7fff001fed58 = v3771;

    // 0x1409844af: cmp r11, rax
    *(bytes<0>*)<sym> = t336;

    // 0x1409844bb: and esi, ebx
    *(bytes<0>*)<sym> = t337;

    // 0x1409844bd: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t338;
    *(uint8_t*)0x7fff001fee0e = t339;
    *(uint8_t*)0x7fff001fee0d = t340;
    *(uint8_t*)0x7fff001fee0c = t341;
    *(uint8_t*)0x7fff001fee0b = t342;
    *(uint8_t*)0x7fff001fee0a = t343;
    *(uint8_t*)0x7fff001fee09 = t344;
    *(uint64_t*)0x7fff001fee08 = v3888;

    // 0x140984576: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4099;

    // 0x1409845cd: cmp r15, rcx
    *(bytes<0>*)<sym> = t345;

    // 0x1409845e1: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4221;

    // 0x140984611: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t346;
    *(uint8_t*)0x7fff001fed96 = t347;
    *(uint8_t*)0x7fff001fed95 = t348;
    *(uint8_t*)0x7fff001fed94 = t349;
    *(uint8_t*)0x7fff001fed93 = t350;
    *(uint8_t*)0x7fff001fed92 = t351;
    *(uint8_t*)0x7fff001fed91 = t352;
    *(uint64_t*)0x7fff001fed90 = v4288;

    // 0x1409846f4: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4552;

    // 0x14098473e: cmp r11, rcx
    *(bytes<0>*)<sym> = t353;

    // 0x140984752: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4659;

    // 0x140984785: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t354;
    *(uint8_t*)0x7fff001fed9e = t355;
    *(uint8_t*)0x7fff001fed9d = t356;
    *(uint8_t*)0x7fff001fed9c = t357;
    *(uint8_t*)0x7fff001fed9b = t358;
    *(uint8_t*)0x7fff001fed9a = t359;
    *(uint8_t*)0x7fff001fed99 = t360;
    *(uint64_t*)0x7fff001fed98 = v4730;

    // 0x140984867: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4994;

    // 0x1409848b1: cmp r12, rcx
    *(bytes<0>*)<sym> = t361;

    // 0x1409848f3: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t362;
    *(uint8_t*)0x7fff001fedb6 = t363;
    *(uint8_t*)0x7fff001fedb5 = t364;
    *(uint8_t*)0x7fff001fedb4 = t365;
    *(uint8_t*)0x7fff001fedb3 = t366;
    *(uint8_t*)0x7fff001fedb2 = t367;
    *(uint8_t*)0x7fff001fedb1 = t368;
    *(uint64_t*)0x7fff001fedb0 = v5159;

    // 0x14098491a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x2f;
    *(uint8_t*)0x7fff001fedce = 0x17;
    *(uint8_t*)0x7fff001fedcd = 0x66;
    *(uint8_t*)0x7fff001fedcc = 0x2f;
    *(uint8_t*)0x7fff001fedcb = 0x46;
    *(uint8_t*)0x7fff001fedca = 0x27;
    *(uint8_t*)0x7fff001fedc9 = 0x6d;
    *(uint64_t*)0x7fff001fedc8 = v5223;

    // 0x140984935: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5108;

    // 0x14098493c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t369;
    *(uint8_t*)0x7fff001fedde = t370;
    *(uint8_t*)0x7fff001feddd = t371;
    *(uint8_t*)0x7fff001feddc = t372;
    *(uint8_t*)0x7fff001feddb = t373;
    *(uint8_t*)0x7fff001fedda = t374;
    *(uint8_t*)0x7fff001fedd9 = t375;
    *(uint64_t*)0x7fff001fedd8 = v5277;

    // 0x14098494a: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x43;
    *(uint8_t*)0x7fff001fedbe = 0xea;
    *(uint8_t*)0x7fff001fedbd = 0x84;
    *(uint8_t*)0x7fff001fedbc = 0xa2;
    *(uint8_t*)0x7fff001fedbb = 0xd9;
    *(uint8_t*)0x7fff001fedba = 0xf5;
    *(uint8_t*)0x7fff001fedb9 = 0xc2;
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x1409849b7: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5433;

    // 0x140984a63: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140984a6d: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140984ab4: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140984abc: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140984ace: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140984af1: mov qword ptr [rsi + rcx], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v5857;

    // 0x140984bfa: cmp rdx, rbx
    *(bytes<0>*)<sym> = v5984;

    // 0x140984c00: cmp r11, rbx
    *(bytes<0>*)<sym> = v6175;

    // 0x140984c1b: cmp r9, r14
    *(bytes<0>*)<sym> = v6193;

    // 0x140984c2e: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140984c3c: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = t376;
    *(uint8_t*)0x7fff001fee46 = t377;
    *(uint8_t*)0x7fff001fee45 = t378;
    *(uint8_t*)0x7fff001fee44 = t379;
    *(uint8_t*)0x7fff001fee43 = t380;
    *(uint8_t*)0x7fff001fee42 = t381;
    *(uint8_t*)0x7fff001fee41 = t382;
    *(uint64_t*)0x7fff001fee40 = v6322;

    // 0x140984c3f: mov qword ptr [rax + 8], r15
    *(uint8_t*)0x7fff001fee4f = t383;
    *(uint8_t*)0x7fff001fee4e = t384;
    *(uint8_t*)0x7fff001fee4d = t385;
    *(uint8_t*)0x7fff001fee4c = t386;
    *(uint8_t*)0x7fff001fee4b = t387;
    *(uint8_t*)0x7fff001fee4a = t388;
    *(uint8_t*)0x7fff001fee49 = t389;
    *(uint64_t*)0x7fff001fee48 = v5525;

    // 0x140984c95: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x68;
    *(uint8_t*)0x7fff001fee06 = 0x47;
    *(uint8_t*)0x7fff001fee05 = 0x15;
    *(uint8_t*)0x7fff001fee04 = 0x52;
    *(uint8_t*)0x7fff001fee03 = 0x53;
    *(uint8_t*)0x7fff001fee02 = 0x29;
    *(uint8_t*)0x7fff001fee01 = 0xaf;
    *(uint64_t*)0x7fff001fee00 = v6442;

    // 0x140984cca: mov qword ptr [rax + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t390;
    *(uint8_t*)0x7fff001fee76 = t391;
    *(uint8_t*)0x7fff001fee75 = t392;
    *(uint8_t*)0x7fff001fee74 = t393;
    *(uint8_t*)0x7fff001fee73 = t394;
    *(uint8_t*)0x7fff001fee72 = t395;
    *(uint8_t*)0x7fff001fee71 = t396;
    *(uint64_t*)0x7fff001fee70 = v6512;

    // 0x140984d04: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xf0;
    *(uint64_t*)0x7fff001fee20 = v6564;

    // 0x140984d20: mov qword ptr [r10 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x7f;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x1f;
    *(uint8_t*)0x7fff001fee89 = 0xf0;
    *(uint64_t*)0x7fff001fee88 = v6609;

    // 0x140984d59: mov qword ptr [r15 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6678;

    // 0x140984daf: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6761;

    // 0x140984e07: mov qword ptr [rdx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6860;

    // 0x140984e4b: mov qword ptr [rdx + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t397;
    *(uint8_t*)0x7fff001fefb6 = t398;
    *(uint8_t*)0x7fff001fefb5 = t399;
    *(uint8_t*)0x7fff001fefb4 = t400;
    *(uint8_t*)0x7fff001fefb3 = t401;
    *(uint8_t*)0x7fff001fefb2 = t402;
    *(uint8_t*)0x7fff001fefb1 = t403;
    *(uint64_t*)0x7fff001fefb0 = v6948;

    // 0x140984ea8: mov qword ptr [rdx + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v7067;

    // 0x140984eba: mov qword ptr [rdx + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t404;
    *(uint8_t*)0x7fff001fefe6 = t405;
    *(uint8_t*)0x7fff001fefe5 = t406;
    *(uint8_t*)0x7fff001fefe4 = t407;
    *(uint8_t*)0x7fff001fefe3 = t408;
    *(uint8_t*)0x7fff001fefe2 = t409;
    *(uint8_t*)0x7fff001fefe1 = t410;
    *(uint64_t*)0x7fff001fefe0 = v7088;

    // 0x14044fba6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xfb;
    *(uint64_t*)0x7fff001fee38 = 0x14044fbab;

    // 0x14044fbb3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xfb;
    *(uint64_t*)0x7fff001feff8 = 0x14044fbb7;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t411;
    *(uint8_t*)0x7fff001feff6 = t412;
    *(uint8_t*)0x7fff001feff5 = t413;
    *(uint8_t*)0x7fff001feff4 = t414;
    *(uint8_t*)0x7fff001feff3 = t415;
    *(uint8_t*)0x7fff001feff2 = t416;
    *(uint8_t*)0x7fff001feff1 = t417;
    *(uint64_t*)0x7fff001feff0 = v7259;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t418;
    *(uint8_t*)0x7fff001fefee = t419;
    *(uint8_t*)0x7fff001fefed = t420;
    *(uint8_t*)0x7fff001fefec = t421;
    *(uint8_t*)0x7fff001fefeb = t422;
    *(uint8_t*)0x7fff001fefea = t423;
    *(uint8_t*)0x7fff001fefe9 = t424;
    *(uint64_t*)0x7fff001fefe8 = v7267;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t425;
    *(uint8_t*)0x7fff001fefe6 = t426;
    *(uint8_t*)0x7fff001fefe5 = t427;
    *(uint8_t*)0x7fff001fefe4 = t428;
    *(uint8_t*)0x7fff001fefe3 = t429;
    *(uint8_t*)0x7fff001fefe2 = t430;
    *(uint8_t*)0x7fff001fefe1 = t431;
    *(uint64_t*)0x7fff001fefe0 = v7299;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t432;
    *(uint8_t*)0x7fff001fefde = t433;
    *(uint8_t*)0x7fff001fefdd = t434;
    *(uint8_t*)0x7fff001fefdc = t435;
    *(uint8_t*)0x7fff001fefdb = t436;
    *(uint8_t*)0x7fff001fefda = t437;
    *(uint8_t*)0x7fff001fefd9 = t438;
    *(uint64_t*)0x7fff001fefd8 = v7297;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff05f = t439;
    *(uint8_t*)0x7fff001ff05e = t440;
    *(uint8_t*)0x7fff001ff05d = t441;
    *(uint8_t*)0x7fff001ff05c = t442;
    *(uint8_t*)0x7fff001ff05b = t443;
    *(uint8_t*)0x7fff001ff05a = t444;
    *(uint8_t*)0x7fff001ff059 = t445;
    *(uint64_t*)0x7fff001ff058 = v7253;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0xd98dffeea22f2ebe: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t446;
    *(uint8_t*)0xd98dffeea22f2ebe = t446;

    // 0xd98dffeea22f2ec0: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t447;
    *(uint8_t*)0xd98dffeea22f2ebe = t447;

    // 0xd98dffeea22f2ec2: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t448;
    *(uint8_t*)0xd98dffeea22f2ebe = t448;

    // 0xd98dffeea22f2ec4: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t449;
    *(uint8_t*)0xd98dffeea22f2ebe = t449;

    // 0xd98dffeea22f2ec6: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t450;
    *(uint8_t*)0xd98dffeea22f2ebe = t450;

    // 0xd98dffeea22f2ec8: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t451;
    *(uint8_t*)0xd98dffeea22f2ebe = t451;

    // 0xd98dffeea22f2eca: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t452;
    *(uint8_t*)0xd98dffeea22f2ebe = t452;

    // 0xd98dffeea22f2ecc: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t453;
    *(uint8_t*)0xd98dffeea22f2ebe = t453;

    // 0xd98dffeea22f2ece: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t454;
    *(uint8_t*)0xd98dffeea22f2ebe = t454;

    // 0xd98dffeea22f2ed0: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t455;
    *(uint8_t*)0xd98dffeea22f2ebe = t455;

    // 0xd98dffeea22f2ed2: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t456;
    *(uint8_t*)0xd98dffeea22f2ebe = t456;

    // 0xd98dffeea22f2ed4: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t457;
    *(uint8_t*)0xd98dffeea22f2ebe = t457;

    // 0xd98dffeea22f2ed6: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t458;
    *(uint8_t*)0xd98dffeea22f2ebe = t458;

    // 0xd98dffeea22f2ed8: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t459;
    *(uint8_t*)0xd98dffeea22f2ebe = t459;

    // 0xd98dffeea22f2eda: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t460;
    *(uint8_t*)0xd98dffeea22f2ebe = t460;

    // 0xd98dffeea22f2edc: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t461;
    *(uint8_t*)0xd98dffeea22f2ebe = t461;

    // 0xd98dffeea22f2ede: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t462;
    *(uint8_t*)0xd98dffeea22f2ebe = t462;

    // 0xd98dffeea22f2ee0: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t463;
    *(uint8_t*)0xd98dffeea22f2ebe = t463;

    // 0xd98dffeea22f2ee2: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t464;
    *(uint8_t*)0xd98dffeea22f2ebe = t464;

    // 0xd98dffeea22f2ee4: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t465;
    *(uint8_t*)0xd98dffeea22f2ebe = t465;

    // 0xd98dffeea22f2ee6: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t466;
    *(uint8_t*)0xd98dffeea22f2ebe = t466;

    // 0xd98dffeea22f2ee8: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t467;
    *(uint8_t*)0xd98dffeea22f2ebe = t467;

    // 0xd98dffeea22f2eea: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t468;
    *(uint8_t*)0xd98dffeea22f2ebe = t468;

    // 0xd98dffeea22f2eec: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t469;
    *(uint8_t*)0xd98dffeea22f2ebe = t469;

    // 0xd98dffeea22f2eee: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t470;
    *(uint8_t*)0xd98dffeea22f2ebe = t470;

    // 0xd98dffeea22f2ef0: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t471;
    *(uint8_t*)0xd98dffeea22f2ebe = t471;

    // 0xd98dffeea22f2ef2: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t472;
    *(uint8_t*)0xd98dffeea22f2ebe = t472;

    // 0xd98dffeea22f2ef4: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t473;
    *(uint8_t*)0xd98dffeea22f2ebe = t473;

    // 0xd98dffeea22f2ef6: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t474;
    *(uint8_t*)0xd98dffeea22f2ebe = t474;

    // 0xd98dffeea22f2ef8: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t475;
    *(uint8_t*)0xd98dffeea22f2ebe = t475;

    // 0xd98dffeea22f2efa: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t476;
    *(uint8_t*)0xd98dffeea22f2ebe = t476;

    // 0xd98dffeea22f2efc: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t477;
    *(uint8_t*)0xd98dffeea22f2ebe = t477;

    // 0xd98dffeea22f2efe: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t478;
    *(uint8_t*)0xd98dffeea22f2ebe = t478;

    // 0xd98dffeea22f2f00: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t479;
    *(uint8_t*)0xd98dffeea22f2ebe = t479;

    // 0xd98dffeea22f2f02: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t480;
    *(uint8_t*)0xd98dffeea22f2ebe = t480;

    // 0xd98dffeea22f2f04: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t481;
    *(uint8_t*)0xd98dffeea22f2ebe = t481;

    // 0xd98dffeea22f2f06: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t482;
    *(uint8_t*)0xd98dffeea22f2ebe = t482;

    // 0xd98dffeea22f2f08: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t483;
    *(uint8_t*)0xd98dffeea22f2ebe = t483;

    // 0xd98dffeea22f2f0a: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t484;
    *(uint8_t*)0xd98dffeea22f2ebe = t484;

    // 0xd98dffeea22f2f0c: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t485;
    *(uint8_t*)0xd98dffeea22f2ebe = t485;

    // 0xd98dffeea22f2f0e: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t486;
    *(uint8_t*)0xd98dffeea22f2ebe = t486;

    // 0xd98dffeea22f2f10: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t487;
    *(uint8_t*)0xd98dffeea22f2ebe = t487;

    // 0xd98dffeea22f2f12: add byte ptr [rax], al
    *(uint8_t*)0xd98dffeea22f2ebe = t488;
    *(uint8_t*)0xd98dffeea22f2ebe = t488;
```
