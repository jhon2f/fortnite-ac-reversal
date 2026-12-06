# Devirtualized pseudocode — chain bdll_18040baee

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040baee` |
| seed | `0x4c41deef9e1a63b7` |
| insns_emulated | `980` |
| expected_insns | `886` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 875 |
| raw mem_writes | 1019 |
| stmts after lifting | 1894 |
| constant-only writes before fold | 977 |
| constant-only writes after fold  | 977 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 469 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x238ff67e4a219010
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v3355 ^ v3353)
    t2 = (v3357 * v3353)
    t3 = (v3368 >> 0x3c)
    t4 = (v3377 >> 0x20)
    t5 = (v3379 >> (zext<64>(extract<7:0>(v3370)) & 0x3f))
    t6 = (v3395 ^ v3393)
    t7 = (v3397 * v3393)
    t8 = (v3408 >> 0x3c)
    t9 = (v3417 >> 0x20)
   t10 = (v3419 >> (zext<64>(extract<7:0>(v3410)) & 0x3f))
   t11 = (v3386 ^ v3364)
   t12 = (v3433 * v3353)
   t13 = (v3426 ^ v3404)
   t14 = (v3444 * v3393)
   t15 = (v3451 ^ v3440)
   t16 = (v3462 + v3455)
   t17 = (v3474 ^ v3472)
   t18 = (v3476 * v3472)
   t19 = (v3487 >> 0x3c)
   t20 = (v3496 >> 0x20)
   t21 = (v3498 >> (zext<64>(extract<7:0>(v3489)) & 0x3f))
   t22 = (v3505 ^ v3483)
   t23 = (v3512 * v3472)
   t24 = (v3519 ^ v3440)
   t25 = (v3530 ^ v3523)
   t26 = (v3541 ^ v3539)
   t27 = (v3543 * v3539)
   t28 = (v3554 >> 0x3c)
   t29 = (v3563 >> 0x20)
   t30 = (v3565 >> (zext<64>(extract<7:0>(v3556)) & 0x3f))
   t31 = (v3572 ^ v3550)
   t32 = (v3579 * v3539)
   t33 = (v3586 ^ v3440)
   t34 = (v3597 ^ v3590)
   t35 = (v3599 | v3532)
   t36 = concat(0x0, ((v3633 == 1) ? 0x1 : 0x0))
   t37 = (v3349 ^ v3637)
   t38 = (v3639 * v3637)
   t39 = (v3650 >> 0x3c)
   t40 = (v3659 >> 0x20)
   t41 = (v3661 >> (zext<64>(extract<7:0>(v3652)) & 0x3f))
   t42 = (v3668 ^ v3646)
   t43 = (v3675 * v3637)
   t44 = (v3682 ^ v3440)
   t45 = concat(0x0, ((v3708 == 1) ? 0x1 : 0x0))
   t46 = (v3731 ^ v3729)
   t47 = (v3733 * v3729)
   t48 = (v3744 >> 0x3c)
   t49 = (v3753 >> 0x20)
   t50 = (v3755 >> (zext<64>(extract<7:0>(v3746)) & 0x3f))
   t51 = zext<?>(v3769)
   t52 = (v3762 ^ v3740)
   t53 = (v3788 * v3729)
   t54 = (v3801 ^ v3799)
   t55 = (v3803 * v3799)
   t56 = (v3814 >> 0x3c)
   t57 = (v3823 >> 0x20)
   t58 = (v3825 >> (zext<64>(extract<7:0>(v3816)) & 0x3f))
   t59 = (v3832 ^ v3810)
   t60 = (v3839 * v3799)
   t61 = (v3795 ^ v3846)
   t62 = (v3857 ^ v3850)
   t63 = (v3868 ^ v3866)
   t64 = (v3870 * v3866)
   t65 = (v3881 >> 0x3c)
   t66 = (v3890 >> 0x20)
   t67 = (v3892 >> (zext<64>(extract<7:0>(v3883)) & 0x3f))
   t68 = (v3899 ^ v3877)
   t69 = (v3906 * v3866)
   t70 = (v3913 ^ v3846)
   t71 = (v3926 ^ v3924)
   t72 = (v3939 * v3924)
   t73 = (v3950 >> 0x3c)
   t74 = (v3959 >> 0x20)
   t75 = (v3961 >> (zext<64>(extract<7:0>(v3952)) & 0x3f))
   t76 = (v3975 ^ v3917)
   t77 = (v3977 | v3859)
   t78 = (v3968 ^ v3946)
   t79 = (v3991 * v3924)
   t80 = (v3998 ^ v3846)
   t81 = (v4009 ^ v4002)
   t82 = (v3464 * v3770)
   t83 = (v4044 - v4018)
   t84 = (v4011 | v3984)
   t85 = concat(0x0, ((v4070 == 1) ? 0x1 : 0x0))
   t86 = (v3714 ^ v4076)
   t87 = (v4078 * v4076)
   t88 = (v4089 >> 0x3c)
   t89 = (v4098 >> 0x20)
   t90 = (v4100 >> (zext<64>(extract<7:0>(v4091)) & 0x3f))
   t91 = zext<?>(v4114)
   t92 = (v4107 ^ v4085)
   t93 = (v4133 * v4076)
   t94 = (v4140 ^ v3846)
   t95 = (v4054 + v4018)
   t96 = (v4170 - v4162)
   t97 = (v4180 + v4172)
   t98 = (v4182 * v4115)
   t99 = (v4198 ^ v4196)
  t100 = (v4202 * v4196)
  t101 = (v4213 >> 0x3c)
  t102 = (v4222 >> 0x20)
  t103 = (v4224 >> (zext<64>(extract<7:0>(v4215)) & 0x3f))
  t104 = (v4190 + v4162)
  t105 = (v4231 ^ v4209)
  t106 = (v4246 * v4196)
  t107 = (v4259 ^ v4257)
  t108 = (v4261 * v4257)
  t109 = (v4272 >> 0x3c)
  t110 = (v4281 >> 0x20)
  t111 = (v4283 >> (zext<64>(extract<7:0>(v4274)) & 0x3f))
  t112 = (v4290 ^ v4268)
  t113 = (v4297 * v4257)
  t114 = (v4253 ^ v4304)
  t115 = (v4315 ^ v4308)
  t116 = (v4339 ^ v4337)
  t117 = (v4341 * v4337)
  t118 = (v4352 >> 0x3c)
  t119 = (v4361 >> 0x20)
  t120 = (v4363 >> (zext<64>(extract<7:0>(v4354)) & 0x3f))
  t121 = (v4370 ^ v4348)
  t122 = (v4377 * v4337)
  t123 = (v4384 ^ v4304)
  t124 = (v4395 ^ v4388)
  t125 = (v4439 - v4238)
  t126 = (v4468 | v4397)
  t127 = concat(extract<63:8>(v4397), ((v4475 == 1) ? 0x1 : 0x0))
  t128 = concat(extract<63:8>(v4397), (((v4475 == 1) ? 0x1 : 0x0) & 0x1))
  t129 = (v4488 ^ v4486)
  t130 = (v4490 * v4486)
  t131 = (v4501 >> 0x3c)
  t132 = (v4510 >> 0x20)
  t133 = (v4512 >> (zext<64>(extract<7:0>(v4503)) & 0x3f))
  t134 = (v4519 ^ v4497)
  t135 = (v4526 * v4486)
  t136 = (v4533 ^ v4304)
  t137 = (v4544 ^ v4537)
  t138 = concat(0x0, ((v4551 == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v4569)
  t140 = zext<?>(v4572)
  t141 = (v4595 ^ v4593)
  t142 = (v4597 * v4593)
  t143 = (v4608 >> 0x3c)
  t144 = (v4617 >> 0x20)
  t145 = (v4619 >> (zext<64>(extract<7:0>(v4610)) & 0x3f))
  t146 = (v4626 ^ v4604)
  t147 = (v4633 * v4593)
  t148 = (v4640 ^ v4304)
  t149 = (v4644 - v4238)
  t150 = (v4651 - v4466)
  t151 = (v4678 + v4659)
  t152 = (v4692 ^ v4688)
  t153 = (v4694 * v4688)
  t154 = (v4705 >> 0x3c)
  t155 = (v4714 >> 0x20)
  t156 = (v4716 >> (zext<64>(extract<7:0>(v4707)) & 0x3f))
  t157 = (v4723 ^ v4701)
  t158 = (v4739 ^ v4737)
  t159 = (v4741 * v4737)
  t160 = (v4752 >> 0x3c)
  t161 = (v4761 >> 0x20)
  t162 = (v4763 >> (zext<64>(extract<7:0>(v4754)) & 0x3f))
  t163 = (v4730 * v4688)
  t164 = (v4770 ^ v4748)
  t165 = (v4781 * v4737)
  t166 = (v4788 ^ v4777)
  t167 = (v4801 ^ v4799)
  t168 = (v4803 * v4799)
  t169 = (v4814 >> 0x3c)
  t170 = (v4823 >> 0x20)
  t171 = (v4825 >> (zext<64>(extract<7:0>(v4816)) & 0x3f))
  t172 = (v4839 ^ v4792)
  t173 = (v4832 ^ v4810)
  t174 = (v4848 * v4799)
  t175 = (v4855 ^ v4777)
  t176 = (v4866 ^ v4859)
  t177 = (v4680 * v4580)
  t178 = (v4466 + v4875)
  t179 = (v4890 + v4238)
  t180 = (v4900 - v4892)
  t181 = (v4868 | v4841)
  t182 = concat(extract<63:8>(v4927), ((v4932 == 1) ? 0x1 : 0x0))
  t183 = concat(extract<63:8>(v4927), 0x0)
  t184 = (v4945 ^ v4943)
  t185 = (v4958 * v4943)
  t186 = (v4969 >> 0x3c)
  t187 = (v4978 >> 0x20)
  t188 = (v4980 >> (zext<64>(extract<7:0>(v4971)) & 0x3f))
  t189 = (v4987 ^ v4965)
  t190 = (v4994 * v4943)
  t191 = (v5001 ^ v4777)
  t192 = concat(0x0, ((v5027 == 1) ? 0x1 : 0x0))
  t193 = (v4690 ^ v5134)
  t194 = (v5136 * v5134)
  t195 = (v5147 >> 0x3c)
  t196 = (v5156 >> 0x20)
  t197 = (v5158 >> (zext<64>(extract<7:0>(v5149)) & 0x3f))
  t198 = (v5165 ^ v5143)
  t199 = (v5181 * v5134)
  t200 = (v5188 ^ v4777)
  t201 = (v5192 - v4238)
  t202 = (v5199 - v4466)
  t203 = (v5207 - v4875)
  t204 = (v5231 + v5223)
  t205 = (v4892 + v5031)
  t206 = (v5257 + v5249)
  t207 = (v5301 | v4317)
  t208 = concat(extract<63:8>(v4777), 0x0)
  t209 = (v5303 | v4397)
  t210 = concat(0x180340f, ((v5358 == 0) ? 0x1 : 0x0))
  t211 = concat(0x180340f, (((v5358 == 0) ? 0x1 : 0x0) & 0x9e))
  t212 = zext<?>(v5383)
  t213 = (v5386 * v5316)
  t214 = (v5886 | v4026)
  t215 = (v6016 * v5888)
  t216 = (v6024 + v5858)
  t217 = (v6036 & v6038)
  t218 = (v6040 + v6040)
  t219 = (v6038 + v6055)
  t220 = (v6057 - v6047)
  t221 = (v6069 | v4449)
  t222 = (v6059 & v6078)
  t223 = (v6087 >> 0x24)
  t224 = (v6096 >> 0x23)
  t225 = zext<?>(v6105)
  t226 = zext<?>(v6121)
  t227 = zext<?>(v6124)
  t228 = (v6061 & v6078)
  t229 = zext<?>(v6148)
  t230 = zext<?>(v6157)
  t231 = (v6158 << 0x24)
  t232 = (v6133 - v6028)
  t233 = (v6173 + v6166)
  t234 = (v6181 * v6071)
  t235 = (v6195 - v6028)
  t236 = (v6202 - v6189)
  t237 = (v6218 + v6210)
  t238 = (v6228 - v6028)
  t239 = (v6028 + v6189)
  t240 = (v6230 - v6189)
  t241 = (v6459 & v6038)
  t242 = (v6461 + v6461)
  t243 = (v6038 + v6476)
  t244 = (v6478 - v6468)
  t245 = (v6490 - v6451)
  t246 = (v6500 * v4115)
  t247 = (v6508 - v6502)
  t248 = (v6516 * v6071)
  t249 = (v6480 & v6528)
  t250 = (v6038 >> 0x25)
  t251 = zext<?>(v6544)
  t252 = zext<?>(v6560)
  t253 = (v6482 & v6528)
  t254 = zext<?>(v6584)
  t255 = zext<?>(v6593)
  t256 = (v6594 << 0x25)
  t257 = (v6569 - v6451)
  t258 = (v6609 + v6602)
  t259 = (v6617 - v6502)
  t260 = (v6502 + v6524)
  t261 = (v6625 - v6524)
  t262 = (v6451 + v6633)
  t263 = (v6492 - v6633)
  t264 = (v6762 * v6764)
  t265 = (v6770 + v6766)
  t266 = (v6784 - v6754)
  t267 = (v6786 + v6794)
  t268 = (v6766 - v6780)
  t269 = (v6812 + v6804)
  t270 = (v6814 * v6822)
  t271 = (v6822 * v6796)
  t272 = (v6832 - v6828)
  t273 = (v6840 + v6794)
  t274 = (v6848 * v6071)
  t275 = (v6869 - v6828)
  t276 = (v6877 - v6865)
  t277 = (v6893 + v6885)
  t278 = (v6903 - v6828)
  t279 = (v6828 + v6754)
  t280 = (v6905 - v6865)
  t281 = (v6913 + v6865)
  t282 = (v6959 + v6951)
  t283 = (v6994 * v7005)
  t284 = (v7013 + v7001)
  t285 = (v7051 + v4144)
  t286 = (v7078 * v6764)
  t287 = (v6804 - v6824)
  t288 = (v7092 + v7084)
  t289 = (v7084 - v7102)
  t290 = (v7114 + v7106)
  t291 = (v7116 * v4573)
  t292 = (v7106 - v7124)
  t293 = (v7136 + v7128)
  t294 = (v7158 + v7150)
  t295 = (v7080 + v2805)
  t296 = (v7172 + v6780)
  t297 = (v7180 + v6824)
  t298 = (v7188 + v7102)
  t299 = (v7196 + v7124)
  t300 = (v7228 + v7220)
  t301 = (v7230 + v5282)
  t302 = (v7392 * v7390)
  t303 = (v7398 >> 0x20)
  t304 = (v7407 >> 0x3c)
  t305 = (v7400 >> (zext<64>(extract<7:0>(v7409)) & 0x3f))
  t306 = (v7416 ^ v7394)
  t307 = (v7423 * v7390)
  t308 = (v7430 ^ v7278)
  t309 = (v7441 * v7434)
  t310 = (v7447 ^ v7443)
  t311 = (v7456 * v7434)
  t312 = (v7462 ^ v7458)
  t313 = (v7471 * v7434)
  t314 = (v7477 ^ v7473)
  t315 = (v7496 * v7388)
  t316 = extract<127:64>((zext<?>(v7496) * zext<?>(v7388)))
  t317 = extract<63:0>(bvudiv(concat(v7499, v7498), zext<?>(v7386)))
  t318 = extract<63:0>(bvurem(concat(v7499, v7498), zext<?>(v7386)))
  t319 = extract<63:56>(v2059)
  t320 = extract<55:48>(v2059)
  t321 = extract<47:40>(v2059)
  t322 = extract<39:32>(v2059)
  t323 = extract<31:24>(v2059)
  t324 = extract<23:16>(v2059)
  t325 = extract<15:8>(v2059)
  t326 = extract<63:56>(v2050)
  t327 = extract<55:48>(v2050)
  t328 = extract<47:40>(v2050)
  t329 = extract<39:32>(v2050)
  t330 = extract<31:24>(v2050)
  t331 = extract<23:16>(v2050)
  t332 = extract<15:8>(v2050)
  t333 = extract<63:56>(v2056)
  t334 = extract<55:48>(v2056)
  t335 = extract<47:40>(v2056)
  t336 = extract<39:32>(v2056)
  t337 = extract<31:24>(v2056)
  t338 = extract<23:16>(v2056)
  t339 = extract<15:8>(v2056)
  t340 = extract<63:56>(v2048)
  t341 = extract<55:48>(v2048)
  t342 = extract<47:40>(v2048)
  t343 = extract<39:32>(v2048)
  t344 = extract<31:24>(v2048)
  t345 = extract<23:16>(v2048)
  t346 = extract<15:8>(v2048)
  t347 = extract<63:56>(v2049)
  t348 = extract<55:48>(v2049)
  t349 = extract<47:40>(v2049)
  t350 = extract<39:32>(v2049)
  t351 = extract<31:24>(v2049)
  t352 = extract<23:16>(v2049)
  t353 = extract<15:8>(v2049)
  t354 = extract<63:56>(v2055)
  t355 = extract<55:48>(v2055)
  t356 = extract<47:40>(v2055)
  t357 = extract<39:32>(v2055)
  t358 = extract<31:24>(v2055)
  t359 = extract<23:16>(v2055)
  t360 = extract<15:8>(v2055)
  t361 = extract<63:56>(v2054)
  t362 = extract<55:48>(v2054)
  t363 = extract<47:40>(v2054)
  t364 = extract<39:32>(v2054)
  t365 = extract<31:24>(v2054)
  t366 = extract<23:16>(v2054)
  t367 = extract<15:8>(v2054)
  t368 = extract<63:56>(v2051)
  t369 = extract<55:48>(v2051)
  t370 = extract<47:40>(v2051)
  t371 = extract<39:32>(v2051)
  t372 = extract<31:24>(v2051)
  t373 = extract<23:16>(v2051)
  t374 = extract<15:8>(v2051)
  t375 = extract<63:56>(v2247)
  t376 = extract<55:48>(v2247)
  t377 = extract<47:40>(v2247)
  t378 = extract<39:32>(v2247)
  t379 = extract<31:24>(v2247)
  t380 = extract<23:16>(v2247)
  t381 = extract<15:8>(v2247)
  t382 = extract<63:56>(v2058)
  t383 = extract<55:48>(v2058)
  t384 = extract<47:40>(v2058)
  t385 = extract<39:32>(v2058)
  t386 = extract<31:24>(v2058)
  t387 = extract<23:16>(v2058)
  t388 = extract<15:8>(v2058)
  t389 = extract<63:56>(v2053)
  t390 = extract<55:48>(v2053)
  t391 = extract<47:40>(v2053)
  t392 = extract<39:32>(v2053)
  t393 = extract<31:24>(v2053)
  t394 = extract<23:16>(v2053)
  t395 = extract<15:8>(v2053)
  t396 = extract<63:56>(v2057)
  t397 = extract<55:48>(v2057)
  t398 = extract<47:40>(v2057)
  t399 = extract<39:32>(v2057)
  t400 = extract<31:24>(v2057)
  t401 = extract<23:16>(v2057)
  t402 = extract<15:8>(v2057)
  t403 = (v3686 - v3693)
  t404 = (extract<31:0>(v3712) & extract<31:0>(v3635))
  t405 = extract<63:56>(v3770)
  t406 = extract<55:48>(v3770)
  t407 = extract<47:40>(v3770)
  t408 = extract<39:32>(v3770)
  t409 = extract<31:24>(v3769)
  t410 = extract<23:16>(v3769)
  t411 = extract<15:8>(v3769)
  t412 = extract<63:56>(v3714)
  t413 = extract<55:48>(v3714)
  t414 = extract<47:40>(v3714)
  t415 = extract<39:32>(v3714)
  t416 = extract<31:24>(v3714)
  t417 = extract<23:16>(v3714)
  t418 = extract<15:8>(v3714)
  t419 = (extract<31:0>(v4074) & 0x1)
  t420 = extract<63:56>(v4115)
  t421 = extract<55:48>(v4115)
  t422 = extract<47:40>(v4115)
  t423 = extract<39:32>(v4115)
  t424 = extract<31:24>(v4114)
  t425 = extract<23:16>(v4114)
  t426 = extract<15:8>(v4114)
  t427 = extract<63:56>(v4144)
  t428 = extract<55:48>(v4144)
  t429 = extract<47:40>(v4144)
  t430 = extract<39:32>(v4144)
  t431 = extract<31:24>(v4144)
  t432 = extract<23:16>(v4144)
  t433 = extract<15:8>(v4144)
  t434 = extract<63:56>(v4317)
  t435 = extract<55:48>(v4317)
  t436 = extract<47:40>(v4317)
  t437 = extract<39:32>(v4317)
  t438 = extract<31:24>(v4317)
  t439 = extract<23:16>(v4317)
  t440 = extract<15:8>(v4317)
  t441 = extract<63:56>(v4397)
  t442 = extract<55:48>(v4397)
  t443 = extract<47:40>(v4397)
  t444 = extract<39:32>(v4397)
  t445 = extract<31:24>(v4397)
  t446 = extract<23:16>(v4397)
  t447 = extract<15:8>(v4397)
  t448 = extract<63:56>(v4546)
  t449 = extract<55:48>(v4546)
  t450 = extract<47:40>(v4546)
  t451 = extract<39:32>(v4546)
  t452 = extract<31:24>(v4546)
  t453 = extract<23:16>(v4546)
  t454 = extract<15:8>(v4546)
  t455 = (((v4475 == 1) ? 0x1 : 0x0) & 0x1)
  t456 = zext<?>(v4568)
  t457 = (extract<31:0>(v4566) & v4569)
  t458 = extract<63:56>(v4573)
  t459 = extract<55:48>(v4573)
  t460 = extract<47:40>(v4573)
  t461 = extract<39:32>(v4573)
  t462 = extract<31:24>(v4572)
  t463 = extract<23:16>(v4572)
  t464 = extract<15:8>(v4572)
  t465 = extract<63:56>(v4466)
  t466 = extract<55:48>(v4466)
  t467 = extract<47:40>(v4466)
  t468 = extract<39:32>(v4466)
  t469 = extract<31:24>(v4466)
  t470 = extract<23:16>(v4466)
  t471 = extract<15:8>(v4466)
  t472 = extract<63:56>(v4690)
  t473 = extract<55:48>(v4690)
  t474 = extract<47:40>(v4690)
  t475 = extract<39:32>(v4690)
  t476 = extract<31:24>(v4690)
  t477 = extract<23:16>(v4690)
  t478 = extract<15:8>(v4690)
  t479 = (v5005 - v5012)
  t480 = extract<63:56>(v5044)
  t481 = extract<55:48>(v5044)
  t482 = extract<47:40>(v5044)
  t483 = extract<39:32>(v5044)
  t484 = extract<31:24>(v5044)
  t485 = extract<23:16>(v5044)
  t486 = extract<15:8>(v5044)
  t487 = extract<63:56>(v5057)
  t488 = extract<55:48>(v5057)
  t489 = extract<47:40>(v5057)
  t490 = extract<39:32>(v5057)
  t491 = extract<31:24>(v5057)
  t492 = extract<23:16>(v5057)
  t493 = extract<15:8>(v5057)
  t494 = extract<63:56>(v5070)
  t495 = extract<55:48>(v5070)
  t496 = extract<47:40>(v5070)
  t497 = extract<39:32>(v5070)
  t498 = extract<31:24>(v5070)
  t499 = extract<23:16>(v5070)
  t500 = extract<15:8>(v5070)
  t501 = extract<63:56>(v5282)
  t502 = extract<55:48>(v5282)
  t503 = extract<47:40>(v5282)
  t504 = extract<39:32>(v5282)
  t505 = extract<31:24>(v5282)
  t506 = extract<23:16>(v5282)
  t507 = extract<15:8>(v5282)
  t508 = (((v5358 == 0) ? 0x1 : 0x0) & 0x9e)
  t509 = zext<?>(v5382)
  t510 = extract<63:56>(v5397)
  t511 = extract<55:48>(v5397)
  t512 = extract<47:40>(v5397)
  t513 = extract<39:32>(v5397)
  t514 = extract<31:24>(v5397)
  t515 = extract<23:16>(v5397)
  t516 = extract<15:8>(v5397)
  t517 = (extract<31:0>(v6098) & 0x41a50f5)
  t518 = (v6080 - v6055)
  t519 = extract<31:0>(v6089)
  t520 = (v6121 + zext<?>(v6115))
  t521 = (v6080 - v6133)
  t522 = (v6124 - (v6105 + zext<?>(v6142)))
  t523 = (v6148 + 0x20d287a)
  t524 = extract<63:56>(v6342)
  t525 = extract<55:48>(v6342)
  t526 = extract<47:40>(v6342)
  t527 = extract<39:32>(v6342)
  t528 = extract<31:24>(v6342)
  t529 = extract<23:16>(v6342)
  t530 = extract<15:8>(v6342)
  t531 = extract<63:56>(v6355)
  t532 = extract<55:48>(v6355)
  t533 = extract<47:40>(v6355)
  t534 = extract<39:32>(v6355)
  t535 = extract<31:24>(v6355)
  t536 = extract<23:16>(v6355)
  t537 = extract<15:8>(v6355)
  t538 = extract<63:56>(v6274)
  t539 = extract<55:48>(v6274)
  t540 = extract<47:40>(v6274)
  t541 = extract<39:32>(v6274)
  t542 = extract<31:24>(v6274)
  t543 = extract<23:16>(v6274)
  t544 = extract<15:8>(v6274)
  t545 = (extract<31:0>(v6089) & 0x52d90ed)
  t546 = (v6530 - v6476)
  t547 = (extract<31:0>(v6537) + zext<?>(v6554))
  t548 = (v6530 - v6569)
  t549 = (v6560 - (v6544 + zext<?>(v6578)))
  t550 = (v6584 + 0x296c876)
  t551 = extract<63:56>(v6691)
  t552 = extract<55:48>(v6691)
  t553 = extract<47:40>(v6691)
  t554 = extract<39:32>(v6691)
  t555 = extract<31:24>(v6691)
  t556 = extract<23:16>(v6691)
  t557 = extract<15:8>(v6691)
  t558 = extract<63:56>(v6973)
  t559 = extract<55:48>(v6973)
  t560 = extract<47:40>(v6973)
  t561 = extract<39:32>(v6973)
  t562 = extract<31:24>(v6973)
  t563 = extract<23:16>(v6973)
  t564 = extract<15:8>(v6973)
  t565 = extract<63:56>(v7017)
  t566 = extract<55:48>(v7017)
  t567 = extract<47:40>(v7017)
  t568 = extract<39:32>(v7017)
  t569 = extract<31:24>(v7017)
  t570 = extract<23:16>(v7017)
  t571 = extract<15:8>(v7017)
  t572 = extract<63:56>(v7059)
  t573 = extract<55:48>(v7059)
  t574 = extract<47:40>(v7059)
  t575 = extract<39:32>(v7059)
  t576 = extract<31:24>(v7059)
  t577 = extract<23:16>(v7059)
  t578 = extract<15:8>(v7059)
  t579 = extract<63:56>(v7314)
  t580 = extract<55:48>(v7314)
  t581 = extract<47:40>(v7314)
  t582 = extract<39:32>(v7314)
  t583 = extract<31:24>(v7314)
  t584 = extract<23:16>(v7314)
  t585 = extract<15:8>(v7314)
  t586 = extract<63:56>(v7272)
  t587 = extract<55:48>(v7272)
  t588 = extract<47:40>(v7272)
  t589 = extract<39:32>(v7272)
  t590 = extract<31:24>(v7272)
  t591 = extract<23:16>(v7272)
  t592 = extract<15:8>(v7272)
  t593 = extract<63:56>(v7306)
  t594 = extract<55:48>(v7306)
  t595 = extract<47:40>(v7306)
  t596 = extract<39:32>(v7306)
  t597 = extract<31:24>(v7306)
  t598 = extract<23:16>(v7306)
  t599 = extract<15:8>(v7306)
  t600 = (v7464 & v7449)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181003686: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c89773: mov rbp, rsp
    rbp = v2783;

    // 0x180c8977d: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x180c89782: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x180c8979e: mov rax, r14
    rax = v2818;

    // 0x180c897a4: mov rcx, rax
    rcx = v2822;

    // 0x180c897aa: mov r8, rdx
    r8 = v2811;

    // 0x180c897cc: mov r9, qword ptr [r12 + 0x198]
    r9 = v2729;

    // 0x180c897e8: mov r13, r11
    r13 = v2890;

    // 0x180c89812: add r8, rdx
    r8 = v2945;

    // 0x180c8983d: mov r8, rsi
    r8 = v2805;

    // 0x180c89847: add r15, rdx
    r15 = v3003;

    // 0x180c89859: mov rax, r9
    rax = v2871;

    // 0x180c8986a: mov rsi, rax
    rsi = v3080;

    // 0x180c89874: mov rsi, r9
    rsi = v2871;

    // 0x180c898b2: mov r15, r12
    r15 = v2673;

    // 0x180c898bc: mov rdi, r9
    rdi = v2871;

    // 0x180c898e9: add rdi, rcx
    rdi = v3160;

    // 0x180c898f9: mov r12, r10
    r12 = v2807;

    // 0x180c89909: mov rcx, r8
    rcx = v3011;

    // 0x180c89912: imul rdx, r13
    rdx = v3300;

    // 0x180c89923: mov r9, r14
    r9 = v3339;

    // 0x180c89926: mov rdi, qword ptr [r15 + 0xc8]
    rdi = v2051;

    // 0x180c8992d: mov r13, r15
    r13 = v3186;

    // 0x180c8993a: mov rsi, rdi
    rsi = v3349;

    // 0x180c8993d: xor rsi, rdx
    rsi = t1;

    // 0x180c89940: imul rsi, rdx
    rsi = t2;

    // 0x180c89944: mov rcx, rsi
    rcx = v3364;

    // 0x180c89947: shr rcx, 0x3c
    rcx = t3;

    // 0x180c8994b: mov r8, rsi
    r8 = v3364;

    // 0x180c8994e: shr r8, 0x20
    r8 = t4;

    // 0x180c89952: shr r8, cl
    r8 = t5;

    // 0x180c8995f: mov r14, rdi
    r14 = v3349;

    // 0x180c89962: xor r14, r10
    r14 = t6;

    // 0x180c89965: imul r14, r10
    r14 = t7;

    // 0x180c89969: mov rcx, r14
    rcx = v3404;

    // 0x180c8996c: shr rcx, 0x3c
    rcx = t8;

    // 0x180c89970: mov r15, r14
    r15 = v3404;

    // 0x180c89973: shr r15, 0x20
    r15 = t9;

    // 0x180c89977: shr r15, cl
    r15 = t10;

    // 0x180c8997a: xor r8, rsi
    r8 = t11;

    // 0x180c8997d: imul r8, rdx
    r8 = t12;

    // 0x180c89981: xor r15, r14
    r15 = t13;

    // 0x180c89984: imul r15, r10
    r15 = t14;

    // 0x180c89988: xor r15, r8
    r15 = t15;

    // 0x180c89995: add rdx, r15
    rdx = t16;

    // 0x180c899a2: mov r10, rdi
    r10 = v3349;

    // 0x180c899a5: xor r10, rsi
    r10 = t17;

    // 0x180c899a8: imul r10, rsi
    r10 = t18;

    // 0x180c899ac: mov rcx, r10
    rcx = v3483;

    // 0x180c899af: shr rcx, 0x3c
    rcx = t19;

    // 0x180c899b3: mov r14, r10
    r14 = v3483;

    // 0x180c899b6: shr r14, 0x20
    r14 = t20;

    // 0x180c899ba: shr r14, cl
    r14 = t21;

    // 0x180c899bd: xor r14, r10
    r14 = t22;

    // 0x180c899c0: imul r14, rsi
    r14 = t23;

    // 0x180c899c4: xor r14, r8
    r14 = t24;

    // 0x180c899d1: xor r10, r14
    r10 = t25;

    // 0x180c899de: mov r14, rdi
    r14 = v3349;

    // 0x180c899e1: xor r14, rsi
    r14 = t26;

    // 0x180c899e4: imul r14, rsi
    r14 = t27;

    // 0x180c899e8: mov rcx, r14
    rcx = v3550;

    // 0x180c899eb: shr rcx, 0x3c
    rcx = t28;

    // 0x180c899ef: mov r15, r14
    r15 = v3550;

    // 0x180c899f2: shr r15, 0x20
    r15 = t29;

    // 0x180c899f6: shr r15, cl
    r15 = t30;

    // 0x180c899f9: xor r15, r14
    r15 = t31;

    // 0x180c899fc: imul r15, rsi
    r15 = t32;

    // 0x180c89a00: xor r15, r8
    r15 = t33;

    // 0x180c89a0d: xor rcx, r15
    rcx = t34;

    // 0x180c89a1a: or rcx, r10
    rcx = t35;

    // 0x180c89a1d: sete sil
    rsi = t36;

    // 0x180c89a2b: xor rdi, r10
    rdi = t37;

    // 0x180c89a2e: imul rdi, r10
    rdi = t38;

    // 0x180c89a32: mov rcx, rdi
    rcx = v3646;

    // 0x180c89a35: shr rcx, 0x3c
    rcx = t39;

    // 0x180c89a39: mov r14, rdi
    r14 = v3646;

    // 0x180c89a3c: shr r14, 0x20
    r14 = t40;

    // 0x180c89a40: shr r14, cl
    r14 = t41;

    // 0x180c89a43: xor r14, rdi
    r14 = t42;

    // 0x180c89a46: imul r14, r10
    r14 = t43;

    // 0x180c89a4a: xor r14, r8
    r14 = t44;

    // 0x180c89a5c: sete dil
    rdi = t45;

    // 0x180c89a60: mov r9, rdi
    r9 = v3710;

    // 0x180c89a63: mov rax, qword ptr [r13 + 8]
    rax = v2059;

    // 0x180c89a67: mov rbx, r13
    rbx = v3351;

    // 0x180c89a78: mov r10, rax
    r10 = v3714;

    // 0x180c89a7b: xor r10, rdi
    r10 = t46;

    // 0x180c89a7e: imul r10, rdi
    r10 = t47;

    // 0x180c89a82: mov rcx, r10
    rcx = v3740;

    // 0x180c89a85: shr rcx, 0x3c
    rcx = t48;

    // 0x180c89a89: mov r8, r10
    r8 = v3740;

    // 0x180c89a8c: shr r8, 0x20
    r8 = t49;

    // 0x180c89a90: shr r8, cl
    r8 = t50;

    // 0x180c89a93: and r9d, esi
    r9 = t51;

    // 0x180c89a9d: xor r8, r10
    r8 = t52;

    // 0x180c89aa0: imul r8, rdi
    r8 = t53;

    // 0x180c89aae: mov r10, rax
    r10 = v3714;

    // 0x180c89ab1: xor r10, rsi
    r10 = t54;

    // 0x180c89ab4: imul r10, rsi
    r10 = t55;

    // 0x180c89ab8: mov rcx, r10
    rcx = v3810;

    // 0x180c89abb: shr rcx, 0x3c
    rcx = t56;

    // 0x180c89abf: mov rdi, r10
    rdi = v3810;

    // 0x180c89ac2: shr rdi, 0x20
    rdi = t57;

    // 0x180c89ac6: shr rdi, cl
    rdi = t58;

    // 0x180c89ac9: xor rdi, r10
    rdi = t59;

    // 0x180c89acc: imul rdi, rsi
    rdi = t60;

    // 0x180c89ad0: xor r8, rdi
    r8 = t61;

    // 0x180c89add: xor rsi, r8
    rsi = t62;

    // 0x180c89aea: mov r14, rax
    r14 = v3714;

    // 0x180c89aed: xor r14, r10
    r14 = t63;

    // 0x180c89af0: imul r14, r10
    r14 = t64;

    // 0x180c89af4: mov rcx, r14
    rcx = v3877;

    // 0x180c89af7: shr rcx, 0x3c
    rcx = t65;

    // 0x180c89afb: mov r8, r14
    r8 = v3877;

    // 0x180c89afe: shr r8, 0x20
    r8 = t66;

    // 0x180c89b02: shr r8, cl
    r8 = t67;

    // 0x180c89b05: xor r8, r14
    r8 = t68;

    // 0x180c89b08: imul r8, r10
    r8 = t69;

    // 0x180c89b0c: xor r8, rdi
    r8 = t70;

    // 0x180c89b19: mov r14, rax
    r14 = v3714;

    // 0x180c89b20: xor r14, r10
    r14 = t71;

    // 0x180c89b23: imul r14, r10
    r14 = t72;

    // 0x180c89b27: mov rcx, r14
    rcx = v3946;

    // 0x180c89b2a: shr rcx, 0x3c
    rcx = t73;

    // 0x180c89b2e: mov r15, r14
    r15 = v3946;

    // 0x180c89b31: shr r15, 0x20
    r15 = t74;

    // 0x180c89b35: shr r15, cl
    r15 = t75;

    // 0x180c89b42: xor rcx, r8
    rcx = t76;

    // 0x180c89b45: or rcx, rsi
    rcx = t77;

    // 0x180c89b48: xor r15, r14
    r15 = t78;

    // 0x180c89b4b: imul r15, r10
    r15 = t79;

    // 0x180c89b4f: xor r15, rdi
    r15 = t80;

    // 0x180c89b5c: xor r8, r15
    r8 = t81;

    // 0x180c89b5f: imul rdx, r9
    rdx = t82;

    // 0x180c89b63: mov r15, r12
    r15 = v3278;

    // 0x180c89b7a: sub rsi, rdx
    rsi = t83;

    // 0x180c89b7d: imul rsi, r9
    rsi = v4046;

    // 0x180c89b84: or r8, rcx
    r8 = t84;

    // 0x180c89b87: sete r9b
    r9 = t85;

    // 0x180c89b8b: mov r14, r9
    r14 = v4072;

    // 0x180c89b98: xor rax, r8
    rax = t86;

    // 0x180c89b9b: imul rax, r8
    rax = t87;

    // 0x180c89b9f: mov rcx, rax
    rcx = v4085;

    // 0x180c89ba2: shr rcx, 0x3c
    rcx = t88;

    // 0x180c89ba6: mov r9, rax
    r9 = v4085;

    // 0x180c89ba9: shr r9, 0x20
    r9 = t89;

    // 0x180c89bad: shr r9, cl
    r9 = t90;

    // 0x180c89bb0: and r14d, r11d
    r14 = t91;

    // 0x180c89bb7: xor r9, rax
    r9 = t92;

    // 0x180c89bba: imul r9, r8
    r9 = t93;

    // 0x180c89bbe: xor r9, rdi
    r9 = t94;

    // 0x180c89bc8: add rsi, rdx
    rsi = t95;

    // 0x180c89bcb: mov rax, r9
    rax = v4144;

    // 0x180c89bce: sub rax, rsi
    rax = t96;

    // 0x180c89bdb: add r13, rax
    r13 = t97;

    // 0x180c89bde: imul r13, r14
    r13 = t98;

    // 0x180c89be2: mov rcx, qword ptr [rbx + 0x120]
    rcx = v2058;

    // 0x180c89bf3: mov rdi, rcx
    rdi = v4194;

    // 0x180c89bf6: mov r8, rcx
    r8 = v4194;

    // 0x180c89bf9: xor rdi, rax
    rdi = t99;

    // 0x180c89bfc: imul rdi, rax
    rdi = t100;

    // 0x180c89c00: mov rcx, rdi
    rcx = v4209;

    // 0x180c89c03: shr rcx, 0x3c
    rcx = t101;

    // 0x180c89c07: mov rdx, rdi
    rdx = v4209;

    // 0x180c89c0a: shr rdx, 0x20
    rdx = t102;

    // 0x180c89c0e: shr rdx, cl
    rdx = t103;

    // 0x180c89c11: add r13, rsi
    r13 = t104;

    // 0x180c89c14: xor rdx, rdi
    rdx = t105;

    // 0x180c89c17: imul rdx, rax
    rdx = t106;

    // 0x180c89c25: mov rdi, r8
    rdi = v4200;

    // 0x180c89c28: xor rdi, rsi
    rdi = t107;

    // 0x180c89c2b: imul rdi, rsi
    rdi = t108;

    // 0x180c89c2f: mov rcx, rdi
    rcx = v4268;

    // 0x180c89c32: shr rcx, 0x3c
    rcx = t109;

    // 0x180c89c36: mov rax, rdi
    rax = v4268;

    // 0x180c89c39: shr rax, 0x20
    rax = t110;

    // 0x180c89c3d: shr rax, cl
    rax = t111;

    // 0x180c89c40: xor rax, rdi
    rax = t112;

    // 0x180c89c43: imul rax, rsi
    rax = t113;

    // 0x180c89c47: xor rdx, rax
    rdx = t114;

    // 0x180c89c54: xor rcx, rdx
    rcx = t115;

    // 0x180c89c57: mov r9, rcx
    r9 = v4317;

    // 0x180c89c6b: mov rsi, r8
    rsi = v4200;

    // 0x180c89c6e: xor rsi, rdx
    rsi = t116;

    // 0x180c89c71: imul rsi, rdx
    rsi = t117;

    // 0x180c89c75: mov rcx, rsi
    rcx = v4348;

    // 0x180c89c78: shr rcx, 0x3c
    rcx = t118;

    // 0x180c89c7c: mov rdi, rsi
    rdi = v4348;

    // 0x180c89c7f: shr rdi, 0x20
    rdi = t119;

    // 0x180c89c83: shr rdi, cl
    rdi = t120;

    // 0x180c89c86: xor rdi, rsi
    rdi = t121;

    // 0x180c89c89: imul rdi, rdx
    rdi = t122;

    // 0x180c89c8d: xor rdi, rax
    rdi = t123;

    // 0x180c89c9a: xor rdx, rdi
    rdx = t124;

    // 0x180c89ca4: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2890;

    // 0x180c89cad: mov r10, r12
    r10 = v3278;

    // 0x180c89cbe: sub rdi, r13
    rdi = t125;

    // 0x180c89cc8: imul rdi, rcx
    rdi = v4441;

    // 0x180c89ccc: mov rbx, rdi
    rbx = v4462;

    // 0x180c89ccf: mov rcx, r9
    rcx = v4324;

    // 0x180c89cd2: or rcx, rdx
    rcx = t126;

    // 0x180c89cd5: sete dl
    rdx = t127;

    // 0x180c89cd8: and dl, sil
    rdx = t128;

    // 0x180c89ce5: mov rdi, r8
    rdi = v4200;

    // 0x180c89ce8: xor rdi, rsi
    rdi = t129;

    // 0x180c89ceb: imul rdi, rsi
    rdi = t130;

    // 0x180c89cef: mov rcx, rdi
    rcx = v4497;

    // 0x180c89cf2: shr rcx, 0x3c
    rcx = t131;

    // 0x180c89cf6: mov r11, rdi
    r11 = v4497;

    // 0x180c89cf9: shr r11, 0x20
    r11 = t132;

    // 0x180c89cfd: shr r11, cl
    r11 = t133;

    // 0x180c89d00: xor r11, rdi
    r11 = t134;

    // 0x180c89d03: imul r11, rsi
    r11 = t135;

    // 0x180c89d07: xor r11, rax
    r11 = t136;

    // 0x180c89d14: xor rcx, r11
    rcx = t137;

    // 0x180c89d20: sete sil
    rsi = t138;

    // 0x180c89d24: movzx ecx, dl
    rcx = t139;

    // 0x180c89d27: and esi, ecx
    rsi = t140;

    // 0x180c89d29: mov rdi, rsi
    rdi = v4573;

    // 0x180c89d3a: mov rsi, r8
    rsi = v4200;

    // 0x180c89d3d: xor rsi, rdx
    rsi = t141;

    // 0x180c89d40: imul rsi, rdx
    rsi = t142;

    // 0x180c89d44: mov rcx, rsi
    rcx = v4604;

    // 0x180c89d47: shr rcx, 0x3c
    rcx = t143;

    // 0x180c89d4b: mov r11, rsi
    r11 = v4604;

    // 0x180c89d4e: shr r11, 0x20
    r11 = t144;

    // 0x180c89d52: shr r11, cl
    r11 = t145;

    // 0x180c89d55: xor r11, rsi
    r11 = t146;

    // 0x180c89d58: imul r11, rdx
    r11 = t147;

    // 0x180c89d5c: xor r11, rax
    r11 = t148;

    // 0x180c89d5f: sub r11, r13
    r11 = t149;

    // 0x180c89d62: sub r11, rbx
    r11 = t150;

    // 0x180c89d73: add r12, r11
    r12 = t151;

    // 0x180c89d80: mov r9, r8
    r9 = v4200;

    // 0x180c89d83: mov rsi, r8
    rsi = v4200;

    // 0x180c89d86: xor rsi, rax
    rsi = t152;

    // 0x180c89d89: imul rsi, rax
    rsi = t153;

    // 0x180c89d8d: mov rcx, rsi
    rcx = v4701;

    // 0x180c89d90: shr rcx, 0x3c
    rcx = t154;

    // 0x180c89d94: mov rdx, rsi
    rdx = v4701;

    // 0x180c89d97: shr rdx, 0x20
    rdx = t155;

    // 0x180c89d9b: shr rdx, cl
    rdx = t156;

    // 0x180c89d9e: xor rdx, rsi
    rdx = t157;

    // 0x180c89dab: mov r15, r8
    r15 = v4200;

    // 0x180c89dae: xor r15, r11
    r15 = t158;

    // 0x180c89db1: imul r15, r11
    r15 = t159;

    // 0x180c89db5: mov rcx, r15
    rcx = v4748;

    // 0x180c89db8: shr rcx, 0x3c
    rcx = t160;

    // 0x180c89dbc: mov rsi, r15
    rsi = v4748;

    // 0x180c89dbf: shr rsi, 0x20
    rsi = t161;

    // 0x180c89dc3: shr rsi, cl
    rsi = t162;

    // 0x180c89dc6: imul rdx, rax
    rdx = t163;

    // 0x180c89dca: xor rsi, r15
    rsi = t164;

    // 0x180c89dcd: imul rsi, r11
    rsi = t165;

    // 0x180c89dd1: xor rsi, rdx
    rsi = t166;

    // 0x180c89dde: mov r11, r8
    r11 = v4200;

    // 0x180c89de1: xor r11, rax
    r11 = t167;

    // 0x180c89de4: imul r11, rax
    r11 = t168;

    // 0x180c89de8: mov rcx, r11
    rcx = v4810;

    // 0x180c89deb: shr rcx, 0x3c
    rcx = t169;

    // 0x180c89def: mov r15, r11
    r15 = v4810;

    // 0x180c89df2: shr r15, 0x20
    r15 = t170;

    // 0x180c89df6: shr r15, cl
    r15 = t171;

    // 0x180c89e03: xor rcx, rsi
    rcx = t172;

    // 0x180c89e06: xor r15, r11
    r15 = t173;

    // 0x180c89e09: imul r15, rax
    r15 = t174;

    // 0x180c89e0d: xor r15, rdx
    r15 = t175;

    // 0x180c89e1a: xor r11, r15
    r11 = t176;

    // 0x180c89e1d: imul r12, rdi
    r12 = t177;

    // 0x180c89e24: mov rdi, qword ptr [rbp - 8]
    rdi = v2869;

    // 0x180c89e2b: lea rsi, [rbx + r12]
    rsi = t178;

    // 0x180c89e2f: add rsi, r13
    rsi = t179;

    // 0x180c89e3c: sub r8, rsi
    r8 = t180;

    // 0x180c89e4b: or r11, rcx
    r11 = t181;

    // 0x180c89e4e: sete r11b
    r11 = t182;

    // 0x180c89e52: and r11b, dil
    r11 = t183;

    // 0x180c89e5f: mov r14, r9
    r14 = v4690;

    // 0x180c89e69: xor r14, rbx
    r14 = t184;

    // 0x180c89e6c: imul r14, rbx
    r14 = t185;

    // 0x180c89e70: mov rcx, r14
    rcx = v4965;

    // 0x180c89e73: shr rcx, 0x3c
    rcx = t186;

    // 0x180c89e77: mov r15, r14
    r15 = v4965;

    // 0x180c89e7a: shr r15, 0x20
    r15 = t187;

    // 0x180c89e7e: shr r15, cl
    r15 = t188;

    // 0x180c89e81: xor r15, r14
    r15 = t189;

    // 0x180c89e84: imul r15, rbx
    r15 = t190;

    // 0x180c89e88: xor r15, rdx
    r15 = t191;

    // 0x180c89e9a: mov rax, qword ptr [rbp - 0x50]
    rax = v3351;

    // 0x180c89e9e: mov r10, qword ptr [rax]
    r10 = v2710;

    // 0x180c89ea8: mov rcx, qword ptr [rax + 0x38]
    rcx = v2050;

    // 0x180c89eb3: mov rcx, qword ptr [rax + 0x78]
    rcx = v2048;

    // 0x180c89ebe: mov rcx, qword ptr [rax + 0x80]
    rcx = v2049;

    // 0x180c89ecc: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2398;

    // 0x180c89ed7: mov rcx, qword ptr [rax + 0x170]
    rcx = v2411;

    // 0x180c89eef: mov rax, qword ptr [rbp - 0x20]
    rax = v2953;

    // 0x180c89f08: mov rax, qword ptr [rbp - 0x18]
    rax = v3024;

    // 0x180c89f10: sete dil
    rdi = t192;

    // 0x180c89f1e: xor r9, r14
    r9 = t193;

    // 0x180c89f21: imul r9, r14
    r9 = t194;

    // 0x180c89f25: mov rcx, r9
    rcx = v5143;

    // 0x180c89f28: shr rcx, 0x3c
    rcx = t195;

    // 0x180c89f2c: mov r15, r9
    r15 = v5143;

    // 0x180c89f2f: shr r15, 0x20
    r15 = t196;

    // 0x180c89f33: shr r15, cl
    r15 = t197;

    // 0x180c89f3c: xor r15, r9
    r15 = t198;

    // 0x180c89f3f: imul r15, r14
    r15 = t199;

    // 0x180c89f43: xor r15, rdx
    r15 = t200;

    // 0x180c89f46: sub r15, r13
    r15 = t201;

    // 0x180c89f49: sub r15, qword ptr [rbp - 0x78]
    r15 = t202;

    // 0x180c89f4d: sub r15, r12
    r15 = t203;

    // 0x180c89f50: sub r15, r8
    r15 = v5215;

    // 0x180c89f5d: add rax, r15
    rax = t204;

    // 0x180c89f60: add rsi, r10
    rsi = t205;

    // 0x180c89f63: add rsi, r8
    rsi = v5241;

    // 0x180c89f70: add rcx, rsi
    rcx = t206;

    // 0x180c89f7b: add rcx, rax
    rcx = v5259;

    // 0x180c89f82: mov r9, qword ptr [rbp - 0x80]
    r9 = v4546;

    // 0x180c89f86: or r9, qword ptr [rbp - 0x88]
    r9 = t207;

    // 0x180c89f8d: mov rax, qword ptr [rbp - 0x48]
    rax = v3278;

    // 0x180c89f93: mov r8, qword ptr [rbp - 0x28]
    r8 = v3714;

    // 0x180c89f97: sub r8, rbx
    r8 = v5314;

    // 0x180c89f9a: or rdi, qword ptr [rbp - 0x10]
    rdi = v4910;

    // 0x180c89f9e: mov rsi, rdi
    rsi = v5324;

    // 0x180c89fa5: mov dl, byte ptr [rbp - 0x40]
    rdx = t208;

    // 0x180c89faa: or r9, qword ptr [rbp - 0x90]
    r9 = t209;

    // 0x180c89fb1: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3320;

    // 0x180c89fb5: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3606;

    // 0x180c89fbd: setne cl
    rcx = t210;

    // 0x180c89fc0: or cl, dl
    rcx = t210;

    // 0x180c89fc2: and cl, al
    rcx = t211;

    // 0x180c89fc4: movzx eax, cl
    rax = t212;

    // 0x180c89fc7: or rax, rsi
    rax = v5384;

    // 0x180c89fca: imul rax, r8
    rax = t213;

    // 0x180c89fce: add rax, rbx
    rax = v5393;

    // 0x180c89fd5: mov rdx, qword ptr [rbp - 8]
    rdx = v5083;

    // 0x180c89ff1: mov r8, rdx
    r8 = v5416;

    // 0x180c8a00a: mov rsi, r15
    rsi = v5364;

    // 0x180c8a011: mov r12, r8
    r12 = v5463;

    // 0x180c8a014: mov r14, r8
    r14 = v5463;

    // 0x180c8a059: mov r11, rdx
    r11 = v5631;

    // 0x180c8a063: mov r13, r15
    r13 = v5364;

    // 0x180c8a06a: mov r11, r14
    r11 = v5504;

    // 0x180c8a0e9: mov r14, qword ptr [rbp - 0x48]
    r14 = v3278;

    // 0x180c8a0fd: mov rax, qword ptr [rbp - 0x58]
    rax = v4115;

    // 0x180c8a101: or rax, qword ptr [rbp - 0x60]
    rax = t214;

    // 0x180c8a105: mov rcx, r15
    rcx = v5364;

    // 0x180c8a11a: lea rdx, [r8 + r15]
    rdx = v5906;

    // 0x180c8a121: mov rsi, r15
    rsi = v5364;

    // 0x180c8a128: lea rdi, [r8 + r15]
    rdi = v5906;

    // 0x180c8a162: imul r8, rax
    r8 = t215;

    // 0x180c8a166: add r8, r10
    r8 = t216;

    // 0x180c8a173: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4690;

    // 0x180c8a17a: and rax, rbx
    rax = t217;

    // 0x180c8a17d: add rax, rax
    rax = t218;

    // 0x180c8a18a: lea rsi, [rbx + rcx]
    rsi = t219;

    // 0x180c8a18e: mov rdx, rsi
    rdx = v6057;

    // 0x180c8a191: sub rsi, rax
    rsi = t220;

    // 0x180c8a194: mov r10, qword ptr [rbp - 0x68]
    r10 = v4573;

    // 0x180c8a198: or r10, qword ptr [rbp - 0x70]
    r10 = t221;

    // 0x180c8a1a6: and rdx, rax
    rdx = t222;

    // 0x180c8a1a9: mov rdi, rbx
    rdi = v6038;

    // 0x180c8a1ac: shr rdi, 0x24
    rdi = t223;

    // 0x180c8a1b0: mov r9, rbx
    r9 = v6038;

    // 0x180c8a1b3: shr r9, 0x23
    r9 = t224;

    // 0x180c8a1b7: and r9d, 0x41a50f5
    r9 = t225;

    // 0x180c8a1c1: mov ecx, edi
    rcx = t226;

    // 0x180c8a1c3: adc ecx, 0
    rcx = t227;

    // 0x180c8a1c6: and rsi, rax
    rsi = t228;

    // 0x180c8a1cc: sbb ecx, r9d
    rcx = t229;

    // 0x180c8a1cf: add ecx, 0x20d287a
    rcx = t230;

    // 0x180c8a1d5: shl rcx, 0x24
    rcx = t231;

    // 0x180c8a1d9: sub rsi, r8
    rsi = t232;

    // 0x180c8a1dc: add rsi, rcx
    rsi = t233;

    // 0x180c8a1df: imul rsi, r10
    rsi = t234;

    // 0x180c8a1f0: sub rax, r8
    rax = t235;

    // 0x180c8a1f3: sub rax, rsi
    rax = t236;

    // 0x180c8a200: add rcx, rax
    rcx = t237;

    // 0x180c8a203: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5044;

    // 0x180c8a20a: sub rdx, r8
    rdx = t238;

    // 0x180c8a20d: lea rax, [r8 + rsi]
    rax = t239;

    // 0x180c8a211: sub rdx, rsi
    rdx = t240;

    // 0x180c8a214: mov r13, qword ptr [rbp - 0x10]
    r13 = v4910;

    // 0x180c8a21c: add rax, rcx
    rax = v6238;

    // 0x180c8a21f: sub rdx, rcx
    rdx = v6240;

    // 0x180c8a227: add rdx, rax
    rdx = v6254;

    // 0x180c8a22a: mov rsi, qword ptr [rbp - 8]
    rsi = v5083;

    // 0x180c8a24f: mov r8, qword ptr [rbp - 0x50]
    r8 = v3351;

    // 0x180c8a253: mov rax, qword ptr [rbp - 0x20]
    rax = v5282;

    // 0x180c8a25a: mov rax, qword ptr [rbp - 0x40]
    rax = v5397;

    // 0x180c8a29e: mov r12, qword ptr [rbp - 0x60]
    r12 = v4026;

    // 0x180c8a2a2: imul rax, r12
    rax = v6437;

    // 0x180c8a2b3: and rdx, rbx
    rdx = t241;

    // 0x180c8a2b6: add rdx, rdx
    rdx = t242;

    // 0x180c8a2c3: lea rcx, [rbx + r14]
    rcx = t243;

    // 0x180c8a2c7: mov r8, rcx
    r8 = v6478;

    // 0x180c8a2ca: sub rcx, rdx
    rcx = t244;

    // 0x180c8a2cd: mov r11, qword ptr [rbp - 0xb0]
    r11 = v5057;

    // 0x180c8a2d4: sub r11, rax
    r11 = t245;

    // 0x180c8a2d7: mov rdx, r11
    rdx = v6492;

    // 0x180c8a2da: imul rdx, qword ptr [rbp - 0x58]
    rdx = t246;

    // 0x180c8a2df: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5113;

    // 0x180c8a2e9: sub r9, rdx
    r9 = t247;

    // 0x180c8a2ec: imul r9, r10
    r9 = t248;

    // 0x180c8a2fa: and r8, rsi
    r8 = t249;

    // 0x180c8a2fd: shr rbx, 0x25
    rbx = t250;

    // 0x180c8a301: and edi, 0x52d90ed
    rdi = t251;

    // 0x180c8a30a: adc ebx, 0
    rbx = t252;

    // 0x180c8a30d: and rcx, rsi
    rcx = t253;

    // 0x180c8a313: sbb ebx, edi
    rbx = t254;

    // 0x180c8a315: add ebx, 0x296c876
    rbx = t255;

    // 0x180c8a31b: shl rbx, 0x25
    rbx = t256;

    // 0x180c8a31f: sub rcx, rax
    rcx = t257;

    // 0x180c8a322: add rcx, rbx
    rcx = t258;

    // 0x180c8a325: sub rcx, rdx
    rcx = t259;

    // 0x180c8a328: add rdx, r9
    rdx = t260;

    // 0x180c8a32b: sub rcx, r9
    rcx = t261;

    // 0x180c8a32e: add rax, rdx
    rax = t262;

    // 0x180c8a331: sub r11, rdx
    r11 = t263;

    // 0x180c8a338: add rax, rcx
    rax = v6649;

    // 0x180c8a33b: sub r11, rcx
    r11 = v6657;

    // 0x180c8a33e: mov r13, qword ptr [rbp - 0x18]
    r13 = v5174;

    // 0x180c8a346: add r11, rax
    r11 = v6669;

    // 0x180c8a349: mov r14, qword ptr [rbp - 0x50]
    r14 = v3351;

    // 0x180c8a35b: mov r9, qword ptr [rbp - 0x48]
    r9 = v3278;

    // 0x180c8a37f: imul rax, r12
    rax = v6742;

    // 0x180c8a390: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3770;

    // 0x180c8a397: imul rdx, r11
    rdx = t264;

    // 0x180c8a3a5: add rcx, rdx
    rcx = t265;

    // 0x180c8a3a8: imul rcx, r12
    rcx = v6772;

    // 0x180c8a3ac: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v5070;

    // 0x180c8a3b3: sub rbx, rax
    rbx = t266;

    // 0x180c8a3c0: add rbx, rsi
    rbx = t267;

    // 0x180c8a3c3: sub rdx, rcx
    rdx = t268;

    // 0x180c8a3d0: add rdi, rdx
    rdi = t269;

    // 0x180c8a3d3: mov r8, qword ptr [rbp - 0x58]
    r8 = v4115;

    // 0x180c8a3d7: imul rdi, r8
    rdi = t270;

    // 0x180c8a3db: imul r8, rbx
    r8 = t271;

    // 0x180c8a3e2: sub r15, r8
    r15 = t272;

    // 0x180c8a3e5: add r15, rsi
    r15 = t273;

    // 0x180c8a3f5: imul r15, r10
    r15 = t274;

    // 0x180c8a3fc: sub rsi, r8
    rsi = t275;

    // 0x180c8a3ff: sub rsi, r15
    rsi = t276;

    // 0x180c8a40c: add r9, rsi
    r9 = t277;

    // 0x180c8a40f: mov rsi, rbx
    rsi = v6796;

    // 0x180c8a412: sub rsi, r8
    rsi = t278;

    // 0x180c8a415: add r8, rax
    r8 = t279;

    // 0x180c8a418: sub rsi, r15
    rsi = t280;

    // 0x180c8a41b: add r8, r15
    r8 = t281;

    // 0x180c8a41e: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4910;

    // 0x180c8a426: sub rsi, r9
    rsi = v6921;

    // 0x180c8a429: add r8, r9
    r8 = v6929;

    // 0x180c8a436: add rax, r8
    rax = t282;

    // 0x180c8a43d: add rax, rsi
    rax = v6961;

    // 0x180c8a440: mov r12, r14
    r12 = v6699;

    // 0x180c8a44a: or r10, qword ptr [rbp - 0x28]
    r10 = v6071;

    // 0x180c8a44e: mov rax, qword ptr [rbp - 0xe0]
    rax = v2871;

    // 0x180c8a455: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5096;

    // 0x180c8a45f: imul r10, rsi
    r10 = t283;

    // 0x180c8a463: add r10, rax
    r10 = t284;

    // 0x180c8a48f: add rax, qword ptr [rbp - 0xd8]
    rax = t285;

    // 0x180c8a4a7: imul rax, r11
    rax = t286;

    // 0x180c8a4ab: sub rdx, rdi
    rdx = t287;

    // 0x180c8a4b8: add rsi, rdx
    rsi = t288;

    // 0x180c8a4bb: imul rsi, qword ptr [rbp - 0x70]
    rsi = v7094;

    // 0x180c8a4c0: sub rdx, rsi
    rdx = t289;

    // 0x180c8a4cd: add r8, rdx
    r8 = t290;

    // 0x180c8a4d0: imul r8, qword ptr [rbp - 0x68]
    r8 = t291;

    // 0x180c8a4d5: sub rdx, r8
    rdx = t292;

    // 0x180c8a4e2: add r9, rdx
    r9 = t293;

    // 0x180c8a4e9: sub rdx, r9
    rdx = v7128;

    // 0x180c8a4f6: add r10, rdx
    r10 = t294;

    // 0x180c8a4fd: add rax, qword ptr [rbp - 0xe8]
    rax = t295;

    // 0x180c8a504: add rax, rcx
    rax = t296;

    // 0x180c8a507: add rax, rdi
    rax = t297;

    // 0x180c8a50a: add rax, rsi
    rax = t298;

    // 0x180c8a50d: add rax, r8
    rax = t299;

    // 0x180c8a510: add rax, r9
    rax = v7204;

    // 0x180c8a513: add rax, r10
    rax = v7212;

    // 0x180c8a520: add rcx, rax
    rcx = t300;

    // 0x180c8a523: add rcx, qword ptr [rbp - 0x20]
    rcx = t301;

    // 0x180c8a52e: pop rbp
    rbp = v2057;

    // 0x180408423: mov rsp, r12
    rsp = v6981;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6355;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6274;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6691;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6973;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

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
    rax = v7017;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v7288;

    // 0x18000fb7c: mov r9, rcx
    r9 = v7286;

    // 0x18000fb89: mov rdx, r8
    rdx = v7278;

    // 0x18000fb8c: imul rdx, rax
    rdx = t302;

    // 0x18000fb90: mov r10, rdx
    r10 = v7394;

    // 0x18000fb93: shr r10, 0x20
    r10 = t303;

    // 0x18000fb97: mov rcx, rdx
    rcx = v7394;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t304;

    // 0x18000fb9e: shr r10, cl
    r10 = t305;

    // 0x18000fba1: xor r10, rdx
    r10 = t306;

    // 0x18000fba4: imul r10, rax
    r10 = t307;

    // 0x18000fba8: xor r10, r8
    r10 = t308;

    // 0x18000fbb5: imul rax, r10
    rax = t309;

    // 0x18000fbc3: xor rcx, rax
    rcx = t310;

    // 0x18000fbd0: imul rax, r10
    rax = t311;

    // 0x18000fbde: xor r8, rax
    r8 = t312;

    // 0x18000fbeb: imul rax, r10
    rax = t313;

    // 0x18000fbf9: xor rsi, rax
    rsi = t314;

    // 0x18000fbfc: mov r10, rcx
    r10 = v7449;

    // 0x18000fc04: mov rax, r10
    rax = v7486;

    // 0x18000fc07: mul r9
    rax = t315;
    rdx = t316;

    // 0x18000fc0a: div r11
    rax = t317;
    rdx = t318;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t319;
    *(uint8_t*)0x7fff001fee4e = t320;
    *(uint8_t*)0x7fff001fee4d = t321;
    *(uint8_t*)0x7fff001fee4c = t322;
    *(uint8_t*)0x7fff001fee4b = t323;
    *(uint8_t*)0x7fff001fee4a = t324;
    *(uint8_t*)0x7fff001fee49 = t325;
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
    *(uint8_t*)0x7fff001fee7f = t326;
    *(uint8_t*)0x7fff001fee7e = t327;
    *(uint8_t*)0x7fff001fee7d = t328;
    *(uint8_t*)0x7fff001fee7c = t329;
    *(uint8_t*)0x7fff001fee7b = t330;
    *(uint8_t*)0x7fff001fee7a = t331;
    *(uint8_t*)0x7fff001fee79 = t332;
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
    *(uint8_t*)0x7fff001fee27 = t333;
    *(uint8_t*)0x7fff001fee26 = t334;
    *(uint8_t*)0x7fff001fee25 = t335;
    *(uint8_t*)0x7fff001fee24 = t336;
    *(uint8_t*)0x7fff001fee23 = t337;
    *(uint8_t*)0x7fff001fee22 = t338;
    *(uint8_t*)0x7fff001fee21 = t339;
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
    *(uint8_t*)0x7fff001feebf = t340;
    *(uint8_t*)0x7fff001feebe = t341;
    *(uint8_t*)0x7fff001feebd = t342;
    *(uint8_t*)0x7fff001feebc = t343;
    *(uint8_t*)0x7fff001feebb = t344;
    *(uint8_t*)0x7fff001feeba = t345;
    *(uint8_t*)0x7fff001feeb9 = t346;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t347;
    *(uint8_t*)0x7fff001feec6 = t348;
    *(uint8_t*)0x7fff001feec5 = t349;
    *(uint8_t*)0x7fff001feec4 = t350;
    *(uint8_t*)0x7fff001feec3 = t351;
    *(uint8_t*)0x7fff001feec2 = t352;
    *(uint8_t*)0x7fff001feec1 = t353;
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
    *(uint8_t*)0x7fff001feee7 = t354;
    *(uint8_t*)0x7fff001feee6 = t355;
    *(uint8_t*)0x7fff001feee5 = t356;
    *(uint8_t*)0x7fff001feee4 = t357;
    *(uint8_t*)0x7fff001feee3 = t358;
    *(uint8_t*)0x7fff001feee2 = t359;
    *(uint8_t*)0x7fff001feee1 = t360;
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
    *(uint8_t*)0x7fff001feeff = t361;
    *(uint8_t*)0x7fff001feefe = t362;
    *(uint8_t*)0x7fff001feefd = t363;
    *(uint8_t*)0x7fff001feefc = t364;
    *(uint8_t*)0x7fff001feefb = t365;
    *(uint8_t*)0x7fff001feefa = t366;
    *(uint8_t*)0x7fff001feef9 = t367;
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
    *(uint8_t*)0x7fff001fef0f = t368;
    *(uint8_t*)0x7fff001fef0e = t369;
    *(uint8_t*)0x7fff001fef0d = t370;
    *(uint8_t*)0x7fff001fef0c = t371;
    *(uint8_t*)0x7fff001fef0b = t372;
    *(uint8_t*)0x7fff001fef0a = t373;
    *(uint8_t*)0x7fff001fef09 = t374;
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
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t375;
    *(uint8_t*)0x7fff001fef36 = t376;
    *(uint8_t*)0x7fff001fef35 = t377;
    *(uint8_t*)0x7fff001fef34 = t378;
    *(uint8_t*)0x7fff001fef33 = t379;
    *(uint8_t*)0x7fff001fef32 = t380;
    *(uint8_t*)0x7fff001fef31 = t381;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t382;
    *(uint8_t*)0x7fff001fef66 = t383;
    *(uint8_t*)0x7fff001fef65 = t384;
    *(uint8_t*)0x7fff001fef64 = t385;
    *(uint8_t*)0x7fff001fef63 = t386;
    *(uint8_t*)0x7fff001fef62 = t387;
    *(uint8_t*)0x7fff001fef61 = t388;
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
    *(uint8_t*)0x7fff001fef7f = t389;
    *(uint8_t*)0x7fff001fef7e = t390;
    *(uint8_t*)0x7fff001fef7d = t391;
    *(uint8_t*)0x7fff001fef7c = t392;
    *(uint8_t*)0x7fff001fef7b = t393;
    *(uint8_t*)0x7fff001fef7a = t394;
    *(uint8_t*)0x7fff001fef79 = t395;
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
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t396;
    *(uint8_t*)0x7fff001fefbe = t397;
    *(uint8_t*)0x7fff001fefbd = t398;
    *(uint8_t*)0x7fff001fefbc = t399;
    *(uint8_t*)0x7fff001fefbb = t400;
    *(uint8_t*)0x7fff001fefba = t401;
    *(uint8_t*)0x7fff001fefb9 = t402;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x18040bb05: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181003697: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1810036a5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1810036ba: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180c89772: push rbp
    *(uint8_t*)0x7fff001fee37 = t396;
    *(uint8_t*)0x7fff001fee36 = t397;
    *(uint8_t*)0x7fff001fee35 = t398;
    *(uint8_t*)0x7fff001fee34 = t399;
    *(uint8_t*)0x7fff001fee33 = t400;
    *(uint8_t*)0x7fff001fee32 = t401;
    *(uint8_t*)0x7fff001fee31 = t402;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c897c6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc066bfddb7a6f5ba;

    // 0x180c897e1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x42f3a9fc46d3e6be;

    // 0x180c897eb: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2890;

    // 0x180c897f9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x42f3a9fc46d3e6bd;

    // 0x180c89804: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v2869;

    // 0x180c89815: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2953;

    // 0x180c89840: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xb6;
    *(uint64_t*)0x7fff001fed48 = v2805;

    // 0x180c8984a: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3024;

    // 0x180c89862: cmp ecx, 8
    *(bytes<0>*)<sym> = 0x37a9f2;

    // 0x180c8987d: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x313d6;

    // 0x180c898ab: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x55c5c99b8c8bccb4;

    // 0x180c898b5: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0xe5;
    *(uint8_t*)0x7fff001fed56 = 0x15;
    *(uint8_t*)0x7fff001fed55 = 0x40;
    *(uint8_t*)0x7fff001fed54 = 0xc4;
    *(uint8_t*)0x7fff001fed53 = 0xf5;
    *(uint8_t*)0x7fff001fed52 = 0xb7;
    *(uint8_t*)0x7fff001fed51 = 0xa9;
    *(uint64_t*)0x7fff001fed50 = v2871;

    // 0x180c898d4: cmp rdx, 8
    *(bytes<0>*)<sym> = 0xc4f5b7a9f2;

    // 0x180c8991c: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint64_t*)0x7fff001fedf8 = v3320;

    // 0x180c89a14: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3606;

    // 0x180c89a59: cmp r14, rcx
    *(bytes<0>*)<sym> = t403;

    // 0x180c89a6a: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v3351;

    // 0x180c89a93: and r9d, esi
    *(bytes<0>*)<sym> = t404;

    // 0x180c89a96: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t405;
    *(uint8_t*)0x7fff001fed66 = t406;
    *(uint8_t*)0x7fff001fed65 = t407;
    *(uint8_t*)0x7fff001fed64 = t408;
    *(uint8_t*)0x7fff001fed63 = t409;
    *(uint8_t*)0x7fff001fed62 = t410;
    *(uint8_t*)0x7fff001fed61 = t411;
    *(uint64_t*)0x7fff001fed60 = v3770;

    // 0x180c89b1c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t412;
    *(uint8_t*)0x7fff001fee0e = t413;
    *(uint8_t*)0x7fff001fee0d = t414;
    *(uint8_t*)0x7fff001fee0c = t415;
    *(uint8_t*)0x7fff001fee0b = t416;
    *(uint8_t*)0x7fff001fee0a = t417;
    *(uint8_t*)0x7fff001fee09 = t418;
    *(uint64_t*)0x7fff001fee08 = v3714;

    // 0x180c89b6c: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4026;

    // 0x180c89bb0: and r14d, r11d
    *(bytes<0>*)<sym> = t419;

    // 0x180c89bb3: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t420;
    *(uint8_t*)0x7fff001fedde = t421;
    *(uint8_t*)0x7fff001feddd = t422;
    *(uint8_t*)0x7fff001feddc = t423;
    *(uint8_t*)0x7fff001feddb = t424;
    *(uint8_t*)0x7fff001fedda = t425;
    *(uint8_t*)0x7fff001fedd9 = t426;
    *(uint64_t*)0x7fff001fedd8 = v4115;

    // 0x180c89bc1: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t427;
    *(uint8_t*)0x7fff001fed5e = t428;
    *(uint8_t*)0x7fff001fed5d = t429;
    *(uint8_t*)0x7fff001fed5c = t430;
    *(uint8_t*)0x7fff001fed5b = t431;
    *(uint8_t*)0x7fff001fed5a = t432;
    *(uint8_t*)0x7fff001fed59 = t433;
    *(uint64_t*)0x7fff001fed58 = v4144;

    // 0x180c89c5a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t434;
    *(uint8_t*)0x7fff001fedae = t435;
    *(uint8_t*)0x7fff001fedad = t436;
    *(uint8_t*)0x7fff001fedac = t437;
    *(uint8_t*)0x7fff001fedab = t438;
    *(uint8_t*)0x7fff001fedaa = t439;
    *(uint8_t*)0x7fff001feda9 = t440;
    *(uint64_t*)0x7fff001feda8 = v4317;

    // 0x180c89c9d: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t441;
    *(uint8_t*)0x7fff001feda6 = t442;
    *(uint8_t*)0x7fff001feda5 = t443;
    *(uint8_t*)0x7fff001feda4 = t444;
    *(uint8_t*)0x7fff001feda3 = t445;
    *(uint8_t*)0x7fff001feda2 = t446;
    *(uint8_t*)0x7fff001feda1 = t447;
    *(uint64_t*)0x7fff001feda0 = v4397;

    // 0x180c89cb0: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x98;
    *(uint8_t*)0x7fff001fedee = 0xef;
    *(uint8_t*)0x7fff001feded = 0xf2;
    *(uint8_t*)0x7fff001fedec = 0x81;
    *(uint8_t*)0x7fff001fedeb = 0x8c;
    *(uint8_t*)0x7fff001fedea = 0x70;
    *(uint8_t*)0x7fff001fede9 = 0xb8;
    *(uint64_t*)0x7fff001fede8 = v3278;

    // 0x180c89cc4: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4449;

    // 0x180c89d17: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t448;
    *(uint8_t*)0x7fff001fedb6 = t449;
    *(uint8_t*)0x7fff001fedb5 = t450;
    *(uint8_t*)0x7fff001fedb4 = t451;
    *(uint8_t*)0x7fff001fedb3 = t452;
    *(uint8_t*)0x7fff001fedb2 = t453;
    *(uint8_t*)0x7fff001fedb1 = t454;
    *(uint64_t*)0x7fff001fedb0 = v4546;

    // 0x180c89d24: movzx ecx, dl
    *(bytes<0>*)<sym> = t455;
    *(bytes<0>*)<sym> = t456;

    // 0x180c89d27: and esi, ecx
    *(bytes<0>*)<sym> = t457;

    // 0x180c89d2c: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t458;
    *(uint8_t*)0x7fff001fedce = t459;
    *(uint8_t*)0x7fff001fedcd = t460;
    *(uint8_t*)0x7fff001fedcc = t461;
    *(uint8_t*)0x7fff001fedcb = t462;
    *(uint8_t*)0x7fff001fedca = t463;
    *(uint8_t*)0x7fff001fedc9 = t464;
    *(uint64_t*)0x7fff001fedc8 = v4573;

    // 0x180c89d65: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t465;
    *(uint8_t*)0x7fff001fedbe = t466;
    *(uint8_t*)0x7fff001fedbd = t467;
    *(uint8_t*)0x7fff001fedbc = t468;
    *(uint8_t*)0x7fff001fedbb = t469;
    *(uint8_t*)0x7fff001fedba = t470;
    *(uint8_t*)0x7fff001fedb9 = t471;
    *(uint64_t*)0x7fff001fedb8 = v4466;

    // 0x180c89e43: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4910;

    // 0x180c89e62: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t472;
    *(uint8_t*)0x7fff001fed9e = t473;
    *(uint8_t*)0x7fff001fed9d = t474;
    *(uint8_t*)0x7fff001fed9c = t475;
    *(uint8_t*)0x7fff001fed9b = t476;
    *(uint8_t*)0x7fff001fed9a = t477;
    *(uint8_t*)0x7fff001fed99 = t478;
    *(uint64_t*)0x7fff001fed98 = v4690;

    // 0x180c89e97: cmp r15, rcx
    *(bytes<0>*)<sym> = t479;

    // 0x180c89ea1: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x63;
    *(uint8_t*)0x7fff001fed7e = 0xab;
    *(uint8_t*)0x7fff001fed7d = 0x27;
    *(uint8_t*)0x7fff001fed7c = 0x62;
    *(uint8_t*)0x7fff001fed7b = 0x25;
    *(uint8_t*)0x7fff001fed7a = 0x57;
    *(uint8_t*)0x7fff001fed79 = 0x92;
    *(uint64_t*)0x7fff001fed78 = v5031;

    // 0x180c89eac: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t480;
    *(uint8_t*)0x7fff001fed96 = t481;
    *(uint8_t*)0x7fff001fed95 = t482;
    *(uint8_t*)0x7fff001fed94 = t483;
    *(uint8_t*)0x7fff001fed93 = t484;
    *(uint8_t*)0x7fff001fed92 = t485;
    *(uint8_t*)0x7fff001fed91 = t486;
    *(uint64_t*)0x7fff001fed90 = v5044;

    // 0x180c89eb7: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t487;
    *(uint8_t*)0x7fff001fed86 = t488;
    *(uint8_t*)0x7fff001fed85 = t489;
    *(uint8_t*)0x7fff001fed84 = t490;
    *(uint8_t*)0x7fff001fed83 = t491;
    *(uint8_t*)0x7fff001fed82 = t492;
    *(uint8_t*)0x7fff001fed81 = t493;
    *(uint64_t*)0x7fff001fed80 = v5057;

    // 0x180c89ec5: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t494;
    *(uint8_t*)0x7fff001fed76 = t495;
    *(uint8_t*)0x7fff001fed75 = t496;
    *(uint8_t*)0x7fff001fed74 = t497;
    *(uint8_t*)0x7fff001fed73 = t498;
    *(uint8_t*)0x7fff001fed72 = t499;
    *(uint8_t*)0x7fff001fed71 = t500;
    *(uint64_t*)0x7fff001fed70 = v5070;

    // 0x180c89ed3: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x7f;
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x1f;
    *(uint8_t*)0x7fff001fee29 = 0xf0;
    *(uint64_t*)0x7fff001fee28 = v5083;

    // 0x180c89ede: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5096;

    // 0x180c89ef7: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5113;

    // 0x180c89f73: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5174;

    // 0x180c89f7e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t501;
    *(uint8_t*)0x7fff001fee16 = t502;
    *(uint8_t*)0x7fff001fee15 = t503;
    *(uint8_t*)0x7fff001fee14 = t504;
    *(uint8_t*)0x7fff001fee13 = t505;
    *(uint8_t*)0x7fff001fee12 = t506;
    *(uint8_t*)0x7fff001fee11 = t507;
    *(uint64_t*)0x7fff001fee10 = v5282;

    // 0x180c89fa1: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5324;

    // 0x180c89fc4: movzx eax, cl
    *(bytes<0>*)<sym> = t508;
    *(bytes<0>*)<sym> = t509;

    // 0x180c89fd1: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t510;
    *(uint8_t*)0x7fff001fedf6 = t511;
    *(uint8_t*)0x7fff001fedf5 = t512;
    *(uint8_t*)0x7fff001fedf4 = t513;
    *(uint8_t*)0x7fff001fedf3 = t514;
    *(uint8_t*)0x7fff001fedf2 = t515;
    *(uint8_t*)0x7fff001fedf1 = t516;
    *(uint64_t*)0x7fff001fedf0 = v5397;

    // 0x180c89fe2: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint32_t*)0x7fff001fedf8 = 0x1ff000;

    // 0x180c8a021: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x3f;
    *(uint8_t*)0x7fff001fee01 = 0xfc;
    *(uint32_t*)0x7fff001fee00 = 0x3ffc00;

    // 0x180c8a026: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c8a02e: test eax, eax
    *(bytes<0>*)<sym> = 0x201000;

    // 0x180c8a04b: cmp r10d, edx
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x180c8a076: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c8a085: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c8a091: test eax, eax
    *(bytes<0>*)<sym> = 0x3ff;

    // 0x180c8a0a3: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x3ffc00;

    // 0x180c8a0ae: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x400;

    // 0x180c8a139: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xffffff1b91c17000;

    // 0x180c8a14f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffe46e3e9000;

    // 0x180c8a1b7: and r9d, 0x41a50f5
    *(bytes<0>*)<sym> = t517;

    // 0x180c8a1be: cmp rdx, rcx
    *(bytes<0>*)<sym> = t518;

    // 0x180c8a1c1: mov ecx, edi
    *(bytes<0>*)<sym> = t519;

    // 0x180c8a1c3: adc ecx, 0
    *(bytes<0>*)<sym> = t520;

    // 0x180c8a1c9: cmp rdx, rsi
    *(bytes<0>*)<sym> = t521;

    // 0x180c8a1cc: sbb ecx, r9d
    *(bytes<0>*)<sym> = t522;

    // 0x180c8a1cf: add ecx, 0x20d287a
    *(bytes<0>*)<sym> = t523;

    // 0x180c8a23b: cmp ecx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0xd8;

    // 0x180c8a24c: cmp eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c8a257: mov qword ptr [r8], rax
    *(uint8_t*)0x7fff001fee47 = t524;
    *(uint8_t*)0x7fff001fee46 = t525;
    *(uint8_t*)0x7fff001fee45 = t526;
    *(uint8_t*)0x7fff001fee44 = t527;
    *(uint8_t*)0x7fff001fee43 = t528;
    *(uint8_t*)0x7fff001fee42 = t529;
    *(uint8_t*)0x7fff001fee41 = t530;
    *(uint64_t*)0x7fff001fee40 = v6342;

    // 0x180c8a25e: mov qword ptr [r8 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t531;
    *(uint8_t*)0x7fff001fee4e = t532;
    *(uint8_t*)0x7fff001fee4d = t533;
    *(uint8_t*)0x7fff001fee4c = t534;
    *(uint8_t*)0x7fff001fee4b = t535;
    *(uint8_t*)0x7fff001fee4a = t536;
    *(uint8_t*)0x7fff001fee49 = t537;
    *(uint64_t*)0x7fff001fee48 = v6355;

    // 0x180c8a262: mov qword ptr [r8 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t538;
    *(uint8_t*)0x7fff001fee7e = t539;
    *(uint8_t*)0x7fff001fee7d = t540;
    *(uint8_t*)0x7fff001fee7c = t541;
    *(uint8_t*)0x7fff001fee7b = t542;
    *(uint8_t*)0x7fff001fee7a = t543;
    *(uint8_t*)0x7fff001fee79 = t544;
    *(uint64_t*)0x7fff001fee78 = v6274;

    // 0x180c8a301: and edi, 0x52d90ed
    *(bytes<0>*)<sym> = t545;

    // 0x180c8a307: cmp r8, r14
    *(bytes<0>*)<sym> = t546;

    // 0x180c8a30a: adc ebx, 0
    *(bytes<0>*)<sym> = t547;

    // 0x180c8a310: cmp r8, rcx
    *(bytes<0>*)<sym> = t548;

    // 0x180c8a313: sbb ebx, edi
    *(bytes<0>*)<sym> = t549;

    // 0x180c8a315: add ebx, 0x296c876
    *(bytes<0>*)<sym> = t550;

    // 0x180c8a34d: mov qword ptr [r14 + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t551;
    *(uint8_t*)0x7fff001feebe = t552;
    *(uint8_t*)0x7fff001feebd = t553;
    *(uint8_t*)0x7fff001feebc = t554;
    *(uint8_t*)0x7fff001feebb = t555;
    *(uint8_t*)0x7fff001feeba = t556;
    *(uint8_t*)0x7fff001feeb9 = t557;
    *(uint64_t*)0x7fff001feeb8 = v6691;

    // 0x180c8a443: mov qword ptr [r14 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t558;
    *(uint8_t*)0x7fff001feec6 = t559;
    *(uint8_t*)0x7fff001feec5 = t560;
    *(uint8_t*)0x7fff001feec4 = t561;
    *(uint8_t*)0x7fff001feec3 = t562;
    *(uint8_t*)0x7fff001feec2 = t563;
    *(uint8_t*)0x7fff001feec1 = t564;
    *(uint64_t*)0x7fff001feec0 = v6973;

    // 0x180c8a466: mov qword ptr [r14 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t565;
    *(uint8_t*)0x7fff001fefb6 = t566;
    *(uint8_t*)0x7fff001fefb5 = t567;
    *(uint8_t*)0x7fff001fefb4 = t568;
    *(uint8_t*)0x7fff001fefb3 = t569;
    *(uint8_t*)0x7fff001fefb2 = t570;
    *(uint8_t*)0x7fff001fefb1 = t571;
    *(uint64_t*)0x7fff001fefb0 = v7017;

    // 0x180c8a477: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xb4;
    *(uint8_t*)0x7fff001fefde = 0xc6;
    *(uint8_t*)0x7fff001fefdd = 0x82;
    *(uint8_t*)0x7fff001fefdc = 0x63;
    *(uint8_t*)0x7fff001fefdb = 0xa6;
    *(uint8_t*)0x7fff001fefda = 0xb2;
    *(uint8_t*)0x7fff001fefd9 = 0xaf;
    *(uint64_t*)0x7fff001fefd8 = v7036;

    // 0x180c8a496: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t572;
    *(uint8_t*)0x7fff001fefe6 = t573;
    *(uint8_t*)0x7fff001fefe5 = t574;
    *(uint8_t*)0x7fff001fefe4 = t575;
    *(uint8_t*)0x7fff001fefe3 = t576;
    *(uint8_t*)0x7fff001fefe2 = t577;
    *(uint8_t*)0x7fff001fefe1 = t578;
    *(uint64_t*)0x7fff001fefe0 = v7059;

    // 0x180408426: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x84;
    *(uint64_t*)0x7fff001fee38 = 0x18040842b;

    // 0x180408433: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x84;
    *(uint64_t*)0x7fff001feff8 = 0x180408438;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t579;
    *(uint8_t*)0x7fff001feff6 = t580;
    *(uint8_t*)0x7fff001feff5 = t581;
    *(uint8_t*)0x7fff001feff4 = t582;
    *(uint8_t*)0x7fff001feff3 = t583;
    *(uint8_t*)0x7fff001feff2 = t584;
    *(uint8_t*)0x7fff001feff1 = t585;
    *(uint64_t*)0x7fff001feff0 = v7314;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t586;
    *(uint8_t*)0x7fff001fefee = t587;
    *(uint8_t*)0x7fff001fefed = t588;
    *(uint8_t*)0x7fff001fefec = t589;
    *(uint8_t*)0x7fff001fefeb = t590;
    *(uint8_t*)0x7fff001fefea = t591;
    *(uint8_t*)0x7fff001fefe9 = t592;
    *(uint64_t*)0x7fff001fefe8 = v7272;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t593;
    *(uint8_t*)0x7fff001fefe6 = t594;
    *(uint8_t*)0x7fff001fefe5 = t595;
    *(uint8_t*)0x7fff001fefe4 = t596;
    *(uint8_t*)0x7fff001fefe3 = t597;
    *(uint8_t*)0x7fff001fefe2 = t598;
    *(uint8_t*)0x7fff001fefe1 = t599;
    *(uint64_t*)0x7fff001fefe0 = v7306;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t600;
```
