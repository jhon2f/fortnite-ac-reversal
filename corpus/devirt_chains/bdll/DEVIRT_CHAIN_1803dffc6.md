# Devirtualized pseudocode — chain bdll_1803dffc6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803dffc6` |
| seed | `0xcd054d25fae434a6` |
| insns_emulated | `3586` |
| expected_insns | `933` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x415f93bcff9298d1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 883 |
| raw mem_writes | 6289 |
| stmts after lifting | 2074 |
| constant-only writes before fold | 825 |
| constant-only writes after fold  | 825 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 366 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x415f93bcff928493
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x415f93bcff9298d3
```

## CSE common sub-expressions

```
    t1 = (v2835 * v2818)
    t2 = zext<?>(v2841)
    t3 = zext<?>(v2846)
    t4 = (v2854 >> 0x19)
    t5 = concat(0x0, ((v2885 == 1) ? 0x1 : 0x0))
    t6 = zext<?>(v2893)
    t7 = (v2902 << 0x19)
    t8 = (v2847 | v2904)
    t9 = (v2918 >> 0x32)
   t10 = concat(0x0, ((v2939 == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v2943)
   t12 = zext<?>(v2951)
   t13 = (v2952 << 0x32)
   t14 = (v2911 & v2967)
   t15 = (v2969 | v2960)
   t16 = (v3015 - v2976)
   t17 = (v3463 ^ v3461)
   t18 = (v3465 * v3461)
   t19 = (v3476 >> 0x3c)
   t20 = (v3485 >> 0x20)
   t21 = (v3487 >> (zext<64>(extract<7:0>(v3478)) & 0x3f))
   t22 = (v3494 ^ v3472)
   t23 = (v3521 * v3461)
   t24 = (v3534 ^ v3532)
   t25 = (v3536 * v3532)
   t26 = (v3547 >> 0x3c)
   t27 = (v3556 >> 0x20)
   t28 = (v3558 >> (zext<64>(extract<7:0>(v3549)) & 0x3f))
   t29 = (v3565 ^ v3543)
   t30 = (v3572 * v3532)
   t31 = (v3579 ^ v3528)
   t32 = (v3590 ^ v3583)
   t33 = (v3601 ^ v3599)
   t34 = (v3614 * v3599)
   t35 = (v3625 >> 0x3c)
   t36 = (v3634 >> 0x20)
   t37 = (v3636 >> (zext<64>(extract<7:0>(v3627)) & 0x3f))
   t38 = (v3643 ^ v3621)
   t39 = (v3650 * v3599)
   t40 = (v3657 ^ v3528)
   t41 = (v3668 ^ v3661)
   t42 = (v3670 | v3592)
   t43 = concat(0x0, ((v3689 == 1) ? 0x1 : 0x0))
   t44 = (v3070 ^ v3693)
   t45 = (v3695 * v3693)
   t46 = (v3706 >> 0x3c)
   t47 = (v3715 >> 0x20)
   t48 = (v3717 >> (zext<64>(extract<7:0>(v3708)) & 0x3f))
   t49 = (v3724 ^ v3702)
   t50 = (v3731 * v3693)
   t51 = (v3738 ^ v3528)
   t52 = concat(0x0, ((v3764 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v3810)
   t54 = (v3974 | v3811)
   t55 = (v3358 * v3976)
   t56 = (v4018 - v3994)
   t57 = concat(extract<63:8>(v3811), 0x0)
   t58 = (v4028 + v3994)
   t59 = (v4202 - v4209)
   t60 = (v4225 + v4217)
   t61 = (v4275 ^ v4273)
   t62 = (v4277 * v4273)
   t63 = (v4288 >> 0x3c)
   t64 = (v4297 >> 0x20)
   t65 = (v4299 >> (zext<64>(extract<7:0>(v4290)) & 0x3f))
   t66 = (v4306 ^ v4284)
   t67 = (v4322 ^ v4320)
   t68 = (v4324 * v4320)
   t69 = (v4335 >> 0x3c)
   t70 = (v4344 >> 0x20)
   t71 = (v4346 >> (zext<64>(extract<7:0>(v4337)) & 0x3f))
   t72 = (v4313 * v4273)
   t73 = (v4353 ^ v4331)
   t74 = (v4364 * v4320)
   t75 = (v4360 ^ v4371)
   t76 = (v4384 ^ v4382)
   t77 = (v4386 * v4382)
   t78 = (v4397 >> 0x3c)
   t79 = (v4406 >> 0x20)
   t80 = (v4408 >> (zext<64>(extract<7:0>(v4399)) & 0x3f))
   t81 = (v4422 ^ v4375)
   t82 = (v4415 ^ v4393)
   t83 = (v4444 * v4382)
   t84 = (v4451 ^ v4371)
   t85 = (v4462 ^ v4455)
   t86 = (v4491 - v4265)
   t87 = (v4518 | v4464)
   t88 = concat(extract<63:8>(v4431), ((v4525 == 1) ? 0x1 : 0x0))
   t89 = (v4542 ^ v4529)
   t90 = (v4544 * v4529)
   t91 = (v4555 >> 0x3c)
   t92 = (v4564 >> 0x20)
   t93 = (v4566 >> (zext<64>(extract<7:0>(v4557)) & 0x3f))
   t94 = (v4573 ^ v4551)
   t95 = (v4580 * v4529)
   t96 = concat(extract<63:8>(v4431), (((v4525 == 1) ? 0x1 : 0x0) & 0x1))
   t97 = (v4587 ^ v4371)
   t98 = (v4605 ^ v4598)
   t99 = concat(0x0, ((v4619 == 1) ? 0x1 : 0x0))
  t100 = (v3068 ^ v4636)
  t101 = (v4638 * v4636)
  t102 = (v4649 >> 0x3c)
  t103 = (v4669 >> 0x20)
  t104 = (v4671 >> (zext<64>(extract<7:0>(v4651)) & 0x3f))
  t105 = zext<?>(v4686)
  t106 = zext<?>(v4689)
  t107 = (v4678 ^ v4645)
  t108 = (v4708 * v4636)
  t109 = (v4715 ^ v4371)
  t110 = (v4719 - v4265)
  t111 = (v4726 - v4514)
  t112 = (v4742 + v4734)
  t113 = (v4744 * v4690)
  t114 = (v4779 ^ v4775)
  t115 = (v4781 * v4775)
  t116 = (v4792 >> 0x3c)
  t117 = (v4801 >> 0x20)
  t118 = (v4803 >> (zext<64>(extract<7:0>(v4794)) & 0x3f))
  t119 = (v4810 ^ v4788)
  t120 = (v4826 ^ v4824)
  t121 = (v4828 * v4824)
  t122 = (v4839 >> 0x3c)
  t123 = (v4848 >> 0x20)
  t124 = (v4850 >> (zext<64>(extract<7:0>(v4841)) & 0x3f))
  t125 = (v4817 * v4775)
  t126 = (v4857 ^ v4835)
  t127 = (v4868 * v4824)
  t128 = (v4864 ^ v4875)
  t129 = (v4888 ^ v4886)
  t130 = (v4890 * v4886)
  t131 = (v4901 >> 0x3c)
  t132 = (v4910 >> 0x20)
  t133 = (v4912 >> (zext<64>(extract<7:0>(v4903)) & 0x3f))
  t134 = (v4926 ^ v4879)
  t135 = (v4919 ^ v4897)
  t136 = (v4935 * v4886)
  t137 = (v4942 ^ v4875)
  t138 = (v4953 ^ v4946)
  t139 = (v4955 | v4928)
  t140 = (v4971 ^ v4969)
  t141 = (v4973 * v4969)
  t142 = (v4984 >> 0x3c)
  t143 = (v4993 >> 0x20)
  t144 = (v4995 >> (zext<64>(extract<7:0>(v4986)) & 0x3f))
  t145 = (v5002 ^ v4980)
  t146 = (v5009 * v4969)
  t147 = (v5016 ^ v4875)
  t148 = (v5027 ^ v5020)
  t149 = (v4514 + v4752)
  t150 = (v5049 + v4265)
  t151 = (v5059 - v5051)
  t152 = (v5029 | v4962)
  t153 = concat(0x0, ((v5085 == 1) ? 0x1 : 0x0))
  t154 = (v5091 ^ v5089)
  t155 = (v5093 * v5089)
  t156 = (v5104 >> 0x3c)
  t157 = (v5113 >> 0x20)
  t158 = (v5115 >> (zext<64>(extract<7:0>(v5106)) & 0x3f))
  t159 = zext<?>(v5129)
  t160 = (v5122 ^ v5100)
  t161 = (v5137 * v5089)
  t162 = (v5144 ^ v4875)
  t163 = (v5148 - v4265)
  t164 = (v5166 - v4514)
  t165 = (v5174 - v4752)
  t166 = (v5182 - v5069)
  t167 = (v5198 + v5190)
  t168 = (v5051 + v2792)
  t169 = (v5208 + v5069)
  t170 = (v5224 + v5216)
  t171 = (v5200 * v5130)
  t172 = (v5226 + v5245)
  t173 = (v5270 - v5268)
  t174 = (v5280 | v4501)
  t175 = (v5272 * v5282)
  t176 = zext<?>(v5304)
  t177 = (v5305 - v5268)
  t178 = (v5268 + v5300)
  t179 = (v5307 - v5300)
  t180 = (v5130 | v5047)
  t181 = (v5323 * v5331)
  t182 = (v5362 + v5315)
  t183 = zext<?>(v5387)
  t184 = zext<?>(v5390)
  t185 = zext<?>(v5400)
  t186 = zext<?>(v5403)
  t187 = zext<?>(v5411)
  t188 = zext<?>(v5420)
  t189 = zext<?>(v5429)
  t190 = zext<?>(v5437)
  t191 = zext<?>(v5446)
  t192 = zext<?>(v5455)
  t193 = zext<?>(v5464)
  t194 = (v5472 >> 0x17)
  t195 = zext<?>(v5481)
  t196 = zext<?>(v5484)
  t197 = (v5492 >> 0x16)
  t198 = zext<?>(v5501)
  t199 = concat(0x0, (((~(v5518) & ~(v5522)) == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v5534)
  t201 = zext<?>(v5545)
  t202 = zext<?>(v5554)
  t203 = (v5555 << 0x17)
  t204 = (v5465 | v5565)
  t205 = zext<?>(v5579)
  t206 = zext<?>(v5587)
  t207 = (v5595 >> 0x2e)
  t208 = (v4777 >> 0x2d)
  t209 = zext<?>(v5611)
  t210 = zext<?>(v5626)
  t211 = concat(0x0, ((v5632 == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v5636)
  t213 = concat(0x0, (((~(v5653) & ~(v5657)) == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v5661)
  t215 = zext<?>(v5669)
  t216 = zext<?>(v5685)
  t217 = zext<?>(v5694)
  t218 = (v5703 & v5572)
  t219 = zext<?>(v5712)
  t220 = (v5713 << 0x2e)
  t221 = (v5705 | v5721)
  t222 = (v5735 | v4464)
  t223 = concat(extract<63:8>(v4514), 0x0)
  t224 = (v5737 | v4424)
  t225 = concat(extract<63:8>(v5485), ((v5762 == 0) ? 0x1 : 0x0))
  t226 = (v5787 * v5785)
  t227 = (v5789 + v2837)
  t228 = (v5781 * v5801)
  t229 = concat(extract<63:8>(v5485), (((v5762 == 0) ? 0x1 : 0x0) & 0xfc))
  t230 = zext<?>(v5822)
  t231 = (v5823 | v5825)
  t232 = (v5845 - v5728)
  t233 = (v5847 * v5827)
  t234 = (v5855 + v5728)
  t235 = (v5878 * v5779)
  t236 = (v5880 + v5728)
  t237 = (v5779 * v5785)
  t238 = (v5884 + v5803)
  t239 = (v5892 + v5803)
  t240 = (v5896 * v5282)
  t241 = (v5793 + v5914)
  t242 = (v5912 - v5914)
  t243 = (v5926 * v5825)
  t244 = (v5934 + v5918)
  t245 = (v5966 | v5130)
  t246 = (v5982 | v5973)
  t247 = (v5996 | v5989)
  t248 = (v5998 | v3501)
  t249 = (v6007 * v6018)
  t250 = (v6032 * v6005)
  t251 = (v6038 + v6034)
  t252 = (v6052 >> 0x16)
  t253 = zext<?>(v6106)
  t254 = (v6118 << 0x16)
  t255 = zext<?>(v6135)
  t256 = zext<?>(v6138)
  t257 = (v6139 | v6128)
  t258 = (v6048 * v6050)
  t259 = zext<?>(v6237)
  t260 = zext<?>(v6245)
  t261 = (v6218 >> 0x2c)
  t262 = zext<?>(v6293)
  t263 = (v6310 << 0x2c)
  t264 = (v6146 & v6327)
  t265 = (v6329 | v6320)
  t266 = (v6345 & v6343)
  t267 = (v6336 >> 0x19)
  t268 = (v6354 & v6343)
  t269 = (v6361 * 0x552011)
  t270 = (v6372 << 0x19)
  t271 = (v6347 * 0x1f00334)
  t272 = (v6385 << 0x19)
  t273 = (v6347 * 0x552011)
  t274 = (v6387 + v6394)
  t275 = (v6409 + v6374)
  t276 = zext<?>(v6427)
  t277 = (v6417 & v6435)
  t278 = (v6444 & v6435)
  t279 = zext<?>(v6453)
  t280 = zext<?>(v6456)
  t281 = zext<?>(v6466)
  t282 = zext<?>(v6469)
  t283 = zext<?>(v6477)
  t284 = zext<?>(v6486)
  t285 = zext<?>(v6495)
  t286 = zext<?>(v6503)
  t287 = zext<?>(v6512)
  t288 = zext<?>(v6521)
  t289 = zext<?>(v6530)
  t290 = (v6538 >> 0x16)
  t291 = zext<?>(v6547)
  t292 = zext<?>(v6550)
  t293 = (v6419 >> 0x15)
  t294 = zext<?>(v6572)
  t295 = concat(0x0, (((~(v6589) & ~(v6593)) == 1) ? 0x1 : 0x0))
  t296 = zext<?>(v6605)
  t297 = zext<?>(v6616)
  t298 = zext<?>(v6625)
  t299 = (v6626 << 0x16)
  t300 = (v6531 | v6636)
  t301 = zext<?>(v6650)
  t302 = zext<?>(v6658)
  t303 = zext<?>(v6666)
  t304 = zext<?>(v6674)
  t305 = zext<?>(v6679)
  t306 = zext<?>(v6684)
  t307 = zext<?>(v6693)
  t308 = zext<?>(v6698)
  t309 = (v6368 >> 0x19)
  t310 = zext<?>(v6714)
  t311 = (v6381 >> 0x19)
  t312 = zext<?>(v6730)
  t313 = (v6739 >> 0x2c)
  t314 = concat(0x0, (((~(v6757) & ~(v6761)) == 1) ? 0x1 : 0x0))
  t315 = zext<?>(v6773)
  t316 = (v6446 >> 0x2b)
  t317 = zext<?>(v6791)
  t318 = zext<?>(v6799)
  t319 = zext<?>(v6807)
  t320 = zext<?>(v6815)
  t321 = concat(0x0, (((~(v6832) & ~(v6836)) == 1) ? 0x1 : 0x0))
  t322 = zext<?>(v6840)
  t323 = zext<?>(v6848)
  t324 = concat(0x0, ((v6869 == 1) ? 0x1 : 0x0))
  t325 = zext<?>(v6873)
  t326 = zext<?>(v6881)
  t327 = zext<?>(v6889)
  t328 = zext<?>(v6897)
  t329 = zext<?>(v6913)
  t330 = zext<?>(v6922)
  t331 = (v6643 & v6931)
  t332 = zext<?>(v6940)
  t333 = (v6941 << 0x2c)
  t334 = (v6958 + v6949)
  t335 = (v6966 * v5331)
  t336 = (v6990 * v5827)
  t337 = (v7263 * v7271)
  t338 = (v7232 + v7273)
  t339 = (v7243 - v7273)
  t340 = (v7293 + v7285)
  t341 = (v7305 + v7277)
  t342 = (v7317 - v7309)
  t343 = (v7319 * v7327)
  t344 = (v7329 + v7309)
  t345 = (v7354 - v7352)
  t346 = (v7364 + v7356)
  t347 = (v7366 * v7327)
  t348 = (v7386 + v7394)
  t349 = (v7417 * v7271)
  t350 = (v7423 * v7271)
  t351 = (v7429 + v7425)
  t352 = (v7425 - v7439)
  t353 = (v7451 + v7443)
  t354 = (v7473 + v7465)
  t355 = (v7475 * v5282)
  t356 = (v7465 - v7483)
  t357 = (v7495 + v7487)
  t358 = (v7487 - v7505)
  t359 = (v7517 + v7509)
  t360 = (v7519 * v7327)
  t361 = (v7419 + v7352)
  t362 = (v7531 + v7439)
  t363 = (v7547 + v7483)
  t364 = (v7555 + v7505)
  t365 = (v7563 + v7527)
  t366 = (v7579 + v7571)
  t367 = (v7581 + v7106)
  t368 = extract<63:56>(v2059)
  t369 = extract<55:48>(v2059)
  t370 = extract<47:40>(v2059)
  t371 = extract<39:32>(v2059)
  t372 = extract<31:24>(v2059)
  t373 = extract<23:16>(v2059)
  t374 = extract<15:8>(v2059)
  t375 = extract<63:56>(v2050)
  t376 = extract<55:48>(v2050)
  t377 = extract<47:40>(v2050)
  t378 = extract<39:32>(v2050)
  t379 = extract<31:24>(v2050)
  t380 = extract<23:16>(v2050)
  t381 = extract<15:8>(v2050)
  t382 = extract<63:56>(v2056)
  t383 = extract<55:48>(v2056)
  t384 = extract<47:40>(v2056)
  t385 = extract<39:32>(v2056)
  t386 = extract<31:24>(v2056)
  t387 = extract<23:16>(v2056)
  t388 = extract<15:8>(v2056)
  t389 = extract<63:56>(v2048)
  t390 = extract<55:48>(v2048)
  t391 = extract<47:40>(v2048)
  t392 = extract<39:32>(v2048)
  t393 = extract<31:24>(v2048)
  t394 = extract<23:16>(v2048)
  t395 = extract<15:8>(v2048)
  t396 = extract<63:56>(v2049)
  t397 = extract<55:48>(v2049)
  t398 = extract<47:40>(v2049)
  t399 = extract<39:32>(v2049)
  t400 = extract<31:24>(v2049)
  t401 = extract<23:16>(v2049)
  t402 = extract<15:8>(v2049)
  t403 = extract<63:56>(v2055)
  t404 = extract<55:48>(v2055)
  t405 = extract<47:40>(v2055)
  t406 = extract<39:32>(v2055)
  t407 = extract<31:24>(v2055)
  t408 = extract<23:16>(v2055)
  t409 = extract<15:8>(v2055)
  t410 = extract<63:56>(v2054)
  t411 = extract<55:48>(v2054)
  t412 = extract<47:40>(v2054)
  t413 = extract<39:32>(v2054)
  t414 = extract<31:24>(v2054)
  t415 = extract<23:16>(v2054)
  t416 = extract<15:8>(v2054)
  t417 = extract<63:56>(v2051)
  t418 = extract<55:48>(v2051)
  t419 = extract<47:40>(v2051)
  t420 = extract<39:32>(v2051)
  t421 = extract<31:24>(v2051)
  t422 = extract<23:16>(v2051)
  t423 = extract<15:8>(v2051)
  t424 = extract<63:56>(v2247)
  t425 = extract<55:48>(v2247)
  t426 = extract<47:40>(v2247)
  t427 = extract<39:32>(v2247)
  t428 = extract<31:24>(v2247)
  t429 = extract<23:16>(v2247)
  t430 = extract<15:8>(v2247)
  t431 = extract<63:56>(v2058)
  t432 = extract<55:48>(v2058)
  t433 = extract<47:40>(v2058)
  t434 = extract<39:32>(v2058)
  t435 = extract<31:24>(v2058)
  t436 = extract<23:16>(v2058)
  t437 = extract<15:8>(v2058)
  t438 = extract<63:56>(v2053)
  t439 = extract<55:48>(v2053)
  t440 = extract<47:40>(v2053)
  t441 = extract<39:32>(v2053)
  t442 = extract<31:24>(v2053)
  t443 = extract<23:16>(v2053)
  t444 = extract<15:8>(v2053)
  t445 = extract<63:56>(v2057)
  t446 = extract<55:48>(v2057)
  t447 = extract<47:40>(v2057)
  t448 = extract<39:32>(v2057)
  t449 = extract<31:24>(v2057)
  t450 = extract<23:16>(v2057)
  t451 = extract<15:8>(v2057)
  t452 = extract<63:56>(v2805)
  t453 = extract<55:48>(v2805)
  t454 = extract<47:40>(v2805)
  t455 = extract<39:32>(v2805)
  t456 = extract<31:24>(v2805)
  t457 = extract<23:16>(v2805)
  t458 = extract<15:8>(v2805)
  t459 = extract<63:56>(v2818)
  t460 = extract<55:48>(v2818)
  t461 = extract<47:40>(v2818)
  t462 = extract<39:32>(v2818)
  t463 = extract<31:24>(v2818)
  t464 = extract<23:16>(v2818)
  t465 = extract<15:8>(v2818)
  t466 = extract<31:0>((0x10 + v2837))
  t467 = (v2841 & 0x1ffffff)
  t468 = extract<63:56>(v2837)
  t469 = extract<55:48>(v2837)
  t470 = extract<47:40>(v2837)
  t471 = extract<39:32>(v2837)
  t472 = extract<31:24>(v2837)
  t473 = extract<23:16>(v2837)
  t474 = extract<15:8>(v2837)
  t475 = (v2846 - 0x10)
  t476 = (extract<31:0>(v2869) + extract<31:0>(v2891))
  t477 = (v2893 & 0x1ffffff)
  t478 = (extract<31:0>(v2941) & extract<31:0>(v2891))
  t479 = (v2943 + extract<31:0>(v2920))
  t480 = extract<63:56>(v3029)
  t481 = extract<55:48>(v3029)
  t482 = extract<47:40>(v3029)
  t483 = extract<39:32>(v3029)
  t484 = extract<31:24>(v3029)
  t485 = extract<23:16>(v3029)
  t486 = extract<15:8>(v3029)
  t487 = extract<63:56>(v3042)
  t488 = extract<55:48>(v3042)
  t489 = extract<47:40>(v3042)
  t490 = extract<39:32>(v3042)
  t491 = extract<31:24>(v3042)
  t492 = extract<23:16>(v3042)
  t493 = extract<15:8>(v3042)
  t494 = extract<63:56>(v3055)
  t495 = extract<55:48>(v3055)
  t496 = extract<47:40>(v3055)
  t497 = extract<39:32>(v3055)
  t498 = extract<31:24>(v3055)
  t499 = extract<23:16>(v3055)
  t500 = extract<15:8>(v3055)
  t501 = extract<63:56>(v3074)
  t502 = extract<55:48>(v3074)
  t503 = extract<47:40>(v3074)
  t504 = extract<39:32>(v3074)
  t505 = extract<31:24>(v3074)
  t506 = extract<23:16>(v3074)
  t507 = extract<15:8>(v3074)
  t508 = extract<63:56>(v3070)
  t509 = extract<55:48>(v3070)
  t510 = extract<47:40>(v3070)
  t511 = extract<39:32>(v3070)
  t512 = extract<31:24>(v3070)
  t513 = extract<23:16>(v3070)
  t514 = extract<15:8>(v3070)
  t515 = (v3742 - v3749)
  t516 = (extract<31:0>(v3768) & extract<31:0>(v3691))
  t517 = extract<63:56>(v3811)
  t518 = extract<55:48>(v3811)
  t519 = extract<47:40>(v3811)
  t520 = extract<39:32>(v3811)
  t521 = extract<31:24>(v3810)
  t522 = extract<23:16>(v3810)
  t523 = extract<15:8>(v3810)
  t524 = extract<63:56>(v3976)
  t525 = extract<55:48>(v3976)
  t526 = extract<47:40>(v3976)
  t527 = extract<39:32>(v3976)
  t528 = extract<31:24>(v3976)
  t529 = extract<23:16>(v3976)
  t530 = extract<15:8>(v3976)
  t531 = extract<63:56>(v4424)
  t532 = extract<55:48>(v4424)
  t533 = extract<47:40>(v4424)
  t534 = extract<39:32>(v4424)
  t535 = extract<31:24>(v4424)
  t536 = extract<23:16>(v4424)
  t537 = extract<15:8>(v4424)
  t538 = extract<63:56>(v4464)
  t539 = extract<55:48>(v4464)
  t540 = extract<47:40>(v4464)
  t541 = extract<39:32>(v4464)
  t542 = extract<31:24>(v4464)
  t543 = extract<23:16>(v4464)
  t544 = extract<15:8>(v4464)
  t545 = extract<63:56>(v3068)
  t546 = extract<55:48>(v3068)
  t547 = extract<47:40>(v3068)
  t548 = extract<39:32>(v3068)
  t549 = extract<31:24>(v3068)
  t550 = extract<23:16>(v3068)
  t551 = extract<15:8>(v3068)
  t552 = extract<63:56>(v4614)
  t553 = extract<55:48>(v4614)
  t554 = extract<47:40>(v4614)
  t555 = extract<39:32>(v4614)
  t556 = extract<31:24>(v4614)
  t557 = extract<23:16>(v4614)
  t558 = extract<15:8>(v4614)
  t559 = (((v4525 == 1) ? 0x1 : 0x0) & 0x1)
  t560 = zext<?>(v4685)
  t561 = (extract<31:0>(v4634) & v4686)
  t562 = extract<63:56>(v4690)
  t563 = extract<55:48>(v4690)
  t564 = extract<47:40>(v4690)
  t565 = extract<39:32>(v4690)
  t566 = extract<31:24>(v4689)
  t567 = extract<23:16>(v4689)
  t568 = extract<15:8>(v4689)
  t569 = (0x1 & extract<31:0>(v5087))
  t570 = extract<63:56>(v5148)
  t571 = extract<55:48>(v5148)
  t572 = extract<47:40>(v5148)
  t573 = extract<39:32>(v5148)
  t574 = extract<31:24>(v5148)
  t575 = extract<23:16>(v5148)
  t576 = extract<15:8>(v5148)
  t577 = extract<63:56>(v5130)
  t578 = extract<55:48>(v5130)
  t579 = extract<47:40>(v5130)
  t580 = extract<39:32>(v5130)
  t581 = extract<31:24>(v5129)
  t582 = extract<23:16>(v5129)
  t583 = extract<15:8>(v5129)
  t584 = extract<63:56>(v5249)
  t585 = extract<55:48>(v5249)
  t586 = extract<47:40>(v5249)
  t587 = extract<39:32>(v5249)
  t588 = extract<31:24>(v5249)
  t589 = extract<23:16>(v5249)
  t590 = extract<15:8>(v5249)
  t591 = extract<63:56>(v5282)
  t592 = extract<55:48>(v5282)
  t593 = extract<47:40>(v5282)
  t594 = extract<39:32>(v5282)
  t595 = extract<31:24>(v5282)
  t596 = extract<23:16>(v5282)
  t597 = extract<15:8>(v5282)
  t598 = extract<31:0>(v3074)
  t599 = extract<63:56>(v5331)
  t600 = extract<55:48>(v5331)
  t601 = extract<47:40>(v5331)
  t602 = extract<39:32>(v5331)
  t603 = extract<31:24>(v5331)
  t604 = extract<23:16>(v5331)
  t605 = extract<15:8>(v5331)
  t606 = extract<63:56>(v5366)
  t607 = extract<55:48>(v5366)
  t608 = extract<47:40>(v5366)
  t609 = extract<39:32>(v5366)
  t610 = extract<31:24>(v5366)
  t611 = extract<23:16>(v5366)
  t612 = extract<15:8>(v5366)
  t613 = extract<31:0>(v4777)
  t614 = (v5387 & 0x7fffff)
  t615 = (v5400 & 0x125c7b)
  t616 = (v5403 + v5403)
  t617 = (0x125c7b + extract<31:0>(v4777))
  t618 = (v5420 & 0x7fffff)
  t619 = -(v5411)
  t620 = (v5437 + extract<31:0>(v4777))
  t621 = (v5446 + 0x125c7b)
  t622 = (v5455 & 0x7fffff)
  t623 = extract<31:0>(v5474)
  t624 = (v5481 & 0x7fffff)
  t625 = (extract<31:0>(v5494) & 0x12ee2e)
  t626 = (v5464 - v5429)
  t627 = (v5429 - v5390)
  t628 = ((extract<31:0>(v5474) + 0x97717) + zext<?>(v5528))
  t629 = (v5534 - v5501)
  t630 = (v5545 - extract<31:0>(v5524))
  t631 = (v5554 & 0x7fffff)
  t632 = (v5534 & 0x7fffff)
  t633 = (extract<31:0>(v5604) & 0x3f40c)
  t634 = (v5501 | extract<31:0>(v5524))
  t635 = (extract<31:0>(v5634) & extract<31:0>(v5524))
  t636 = (v5579 - v5587)
  t637 = (extract<31:0>(v5659) | v5636)
  t638 = (v5661 | v5611)
  t639 = (v5587 - v5484)
  t640 = (extract<31:0>(v5597) + zext<?>(v5679))
  t641 = (v5685 - v5669)
  t642 = (v5694 + 0x3fa06)
  t643 = (((v5762 == 0) ? 0x1 : 0x0) & 0xfc)
  t644 = zext<?>(v5821)
  t645 = extract<63:56>(v5827)
  t646 = extract<55:48>(v5827)
  t647 = extract<47:40>(v5827)
  t648 = extract<39:32>(v5827)
  t649 = extract<31:24>(v5827)
  t650 = extract<23:16>(v5827)
  t651 = extract<15:8>(v5827)
  t652 = extract<63:56>(v5859)
  t653 = extract<55:48>(v5859)
  t654 = extract<47:40>(v5859)
  t655 = extract<39:32>(v5859)
  t656 = extract<31:24>(v5859)
  t657 = extract<23:16>(v5859)
  t658 = extract<15:8>(v5859)
  t659 = extract<63:56>(v5938)
  t660 = extract<55:48>(v5938)
  t661 = extract<47:40>(v5938)
  t662 = extract<39:32>(v5938)
  t663 = extract<31:24>(v5938)
  t664 = extract<23:16>(v5938)
  t665 = extract<15:8>(v5938)
  t666 = extract<31:0>(v6054)
  t667 = extract<31:0>(v6050)
  t668 = (v6135 & 0x3fffff)
  t669 = extract<63:56>(v6199)
  t670 = extract<55:48>(v6199)
  t671 = extract<47:40>(v6199)
  t672 = extract<39:32>(v6199)
  t673 = extract<31:24>(v6199)
  t674 = extract<23:16>(v6199)
  t675 = extract<15:8>(v6199)
  t676 = extract<63:56>(v6220)
  t677 = extract<55:48>(v6220)
  t678 = extract<47:40>(v6220)
  t679 = extract<39:32>(v6220)
  t680 = extract<31:24>(v6220)
  t681 = extract<23:16>(v6220)
  t682 = extract<15:8>(v6220)
  t683 = (v6106 & 0x3fffff)
  t684 = (extract<31:0>(v6253) + zext<?>(v6287))
  t685 = extract<63:56>(v6394)
  t686 = extract<55:48>(v6394)
  t687 = extract<47:40>(v6394)
  t688 = extract<39:32>(v6394)
  t689 = extract<31:24>(v6394)
  t690 = extract<23:16>(v6394)
  t691 = extract<15:8>(v6394)
  t692 = (v6293 & 0xfffc0)
  t693 = extract<31:0>(v6419)
  t694 = (v6453 & 0x3fffff)
  t695 = (v6466 & 0x128493)
  t696 = (v6469 + v6469)
  t697 = (0x128493 + extract<31:0>(v6419))
  t698 = (v6486 & 0x3fffff)
  t699 = -(v6477)
  t700 = (v6503 + extract<31:0>(v6419))
  t701 = (v6512 + 0x128493)
  t702 = (v6521 & 0x3fffff)
  t703 = extract<31:0>(v6540)
  t704 = (v6547 & 0x3fffff)
  t705 = extract<31:24>(v6550)
  t706 = extract<23:16>(v6550)
  t707 = extract<15:8>(v6550)
  t708 = (extract<31:0>(v6565) & 0x1de7fc)
  t709 = (v6530 - v6495)
  t710 = (v6495 - v6456)
  t711 = ((extract<31:0>(v6540) + 0xef3fe) + zext<?>(v6599))
  t712 = (v6605 - v6572)
  t713 = (v6616 - extract<31:0>(v6595))
  t714 = (v6625 & 0x3fffff)
  t715 = (v6605 & 0x3fffff)
  t716 = (v6427 >> 0x6)
  t717 = (v6666 * 0x552011)
  t718 = (extract<31:0>(v6347) * 0x1fff1d2)
  t719 = (v6679 + v6674)
  t720 = (extract<31:0>(v6361) * 0x1f00334)
  t721 = (v6693 + v6684)
  t722 = (extract<31:0>(v6707) + v6698)
  t723 = (extract<31:0>(v6723) + v6714)
  t724 = (v6394 - v6437)
  t725 = (v6446 - v6437)
  t726 = ((extract<31:0>(v6763) + v6730) + zext<?>(v6767))
  t727 = (v6773 << 0x7)
  t728 = (extract<31:0>(v6782) | v6791)
  t729 = (v6773 << 0x6)
  t730 = (v6799 & 0x82bf2)
  t731 = (v6650 - v6658)
  t732 = (v6572 | extract<31:0>(v6595))
  t733 = -(v6840)
  t734 = (v6848 & 0x3fffff)
  t735 = (extract<31:0>(v6871) & extract<31:0>(v6595))
  t736 = (v6873 | extract<31:0>(v6838))
  t737 = (v6881 | v6815)
  t738 = (extract<31:0>(v6741) | v6807)
  t739 = (v6658 - v6550)
  t740 = (v6897 + zext<?>(v6907))
  t741 = (v6913 - v6889)
  t742 = (v6922 + 0x415f9)
  t743 = extract<63:56>(v7106)
  t744 = extract<55:48>(v7106)
  t745 = extract<47:40>(v7106)
  t746 = extract<39:32>(v7106)
  t747 = extract<31:24>(v7106)
  t748 = extract<23:16>(v7106)
  t749 = extract<15:8>(v7106)
  t750 = extract<63:56>(v7119)
  t751 = extract<55:48>(v7119)
  t752 = extract<47:40>(v7119)
  t753 = extract<39:32>(v7119)
  t754 = extract<31:24>(v7119)
  t755 = extract<23:16>(v7119)
  t756 = extract<15:8>(v7119)
  t757 = extract<63:56>(v7132)
  t758 = extract<55:48>(v7132)
  t759 = extract<47:40>(v7132)
  t760 = extract<39:32>(v7132)
  t761 = extract<31:24>(v7132)
  t762 = extract<23:16>(v7132)
  t763 = extract<15:8>(v7132)
  t764 = extract<63:56>(v7145)
  t765 = extract<55:48>(v7145)
  t766 = extract<47:40>(v7145)
  t767 = extract<39:32>(v7145)
  t768 = extract<31:24>(v7145)
  t769 = extract<23:16>(v7145)
  t770 = extract<15:8>(v7145)
  t771 = extract<63:56>(v7158)
  t772 = extract<55:48>(v7158)
  t773 = extract<47:40>(v7158)
  t774 = extract<39:32>(v7158)
  t775 = extract<31:24>(v7158)
  t776 = extract<23:16>(v7158)
  t777 = extract<15:8>(v7158)
  t778 = extract<63:56>(v7171)
  t779 = extract<55:48>(v7171)
  t780 = extract<47:40>(v7171)
  t781 = extract<39:32>(v7171)
  t782 = extract<31:24>(v7171)
  t783 = extract<23:16>(v7171)
  t784 = extract<15:8>(v7171)
  t785 = extract<63:56>(v6978)
  t786 = extract<55:48>(v6978)
  t787 = extract<47:40>(v6978)
  t788 = extract<39:32>(v6978)
  t789 = extract<31:24>(v6978)
  t790 = extract<23:16>(v6978)
  t791 = extract<15:8>(v6978)
  t792 = extract<63:56>(v7002)
  t793 = extract<55:48>(v7002)
  t794 = extract<47:40>(v7002)
  t795 = extract<39:32>(v7002)
  t796 = extract<31:24>(v7002)
  t797 = extract<23:16>(v7002)
  t798 = extract<15:8>(v7002)
  t799 = extract<63:56>(v7333)
  t800 = extract<55:48>(v7333)
  t801 = extract<47:40>(v7333)
  t802 = extract<39:32>(v7333)
  t803 = extract<31:24>(v7333)
  t804 = extract<23:16>(v7333)
  t805 = extract<15:8>(v7333)
  t806 = extract<63:56>(v7398)
  t807 = extract<55:48>(v7398)
  t808 = extract<47:40>(v7398)
  t809 = extract<39:32>(v7398)
  t810 = extract<31:24>(v7398)
  t811 = extract<23:16>(v7398)
  t812 = extract<15:8>(v7398)
  t813 = extract<7:0>(v7677)
  t814 = (0x2 * extract<7:0>(v7677))
  t815 = (0x3 * extract<7:0>(v7677))
  t816 = (0x4 * extract<7:0>(v7677))
  t817 = (0x5 * extract<7:0>(v7677))
  t818 = (0x6 * extract<7:0>(v7677))
  t819 = (0x7 * extract<7:0>(v7677))
  t820 = (0x8 * extract<7:0>(v7677))
  t821 = (0x9 * extract<7:0>(v7677))
  t822 = (0xa * extract<7:0>(v7677))
  t823 = (0xb * extract<7:0>(v7677))
  t824 = (0xc * extract<7:0>(v7677))
  t825 = (0xd * extract<7:0>(v7677))
  t826 = (0xe * extract<7:0>(v7677))
  t827 = (0xf * extract<7:0>(v7677))
  t828 = (0x10 * extract<7:0>(v7677))
  t829 = (0x11 * extract<7:0>(v7677))
  t830 = (0x12 * extract<7:0>(v7677))
  t831 = (0x13 * extract<7:0>(v7677))
  t832 = (0x14 * extract<7:0>(v7677))
  t833 = (0x15 * extract<7:0>(v7677))
  t834 = (0x16 * extract<7:0>(v7677))
  t835 = (0x17 * extract<7:0>(v7677))
  t836 = (0x18 * extract<7:0>(v7677))
  t837 = (0x19 * extract<7:0>(v7677))
  t838 = (0x1a * extract<7:0>(v7677))
  t839 = (0x1b * extract<7:0>(v7677))
  t840 = (0x1c * extract<7:0>(v7677))
  t841 = (0x1d * extract<7:0>(v7677))
  t842 = (0x1e * extract<7:0>(v7677))
  t843 = (0x1f * extract<7:0>(v7677))
  t844 = (0x20 * extract<7:0>(v7677))
  t845 = (0x21 * extract<7:0>(v7677))
  t846 = (0x22 * extract<7:0>(v7677))
  t847 = (0x23 * extract<7:0>(v7677))
  t848 = (0x24 * extract<7:0>(v7677))
  t849 = (0x25 * extract<7:0>(v7677))
  t850 = (0x26 * extract<7:0>(v7677))
  t851 = (0x27 * extract<7:0>(v7677))
  t852 = (0x28 * extract<7:0>(v7677))
  t853 = (0x29 * extract<7:0>(v7677))
  t854 = (0x2a * extract<7:0>(v7677))
  t855 = (0x2b * extract<7:0>(v7677))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181789ef1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1813f7e4f: mov rbp, rsp
    rbp = v2770;

    // 0x1813f7e59: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1813f7e64: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1813f7e70: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1813f7e7c: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1813f7e92: imul rdx, rcx
    rdx = t1;

    // 0x1813f7e96: lea ecx, [rdx + 0x10]
    rcx = t2;

    // 0x1813f7e9e: and ecx, eax
    rcx = t3;

    // 0x1813f7ea0: mov rax, rdx
    rax = v2837;

    // 0x1813f7ea3: mov rdi, rdx
    rdi = v2837;

    // 0x1813f7eaa: shr rax, 0x19
    rax = t4;

    // 0x1813f7eb3: setb dl
    rdx = t5;

    // 0x1813f7eb6: add eax, edx
    rax = t6;

    // 0x1813f7eb8: mov rsi, rax
    rsi = v2894;

    // 0x1813f7ebb: shl rsi, 0x19
    rsi = t7;

    // 0x1813f7ebf: or rcx, rsi
    rcx = t8;

    // 0x1813f7ec2: mov rsi, rdi
    rsi = v2856;

    // 0x1813f7ec5: shr rsi, 0x32
    rsi = t9;

    // 0x1813f7ed0: sete dil
    rdi = t10;

    // 0x1813f7ed4: and edi, edx
    rdi = t11;

    // 0x1813f7ed6: add edi, esi
    rdi = t12;

    // 0x1813f7ed8: shl rdi, 0x32
    rdi = t13;

    // 0x1813f7ee6: and rcx, rax
    rcx = t14;

    // 0x1813f7ee9: or rcx, rdi
    rcx = t15;

    // 0x1813f7efe: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x1813f7f11: sub rdx, rcx
    rdx = t16;

    // 0x1813f7f14: imul rdx, rax
    rdx = v3017;

    // 0x1813f7f18: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x1813f7f21: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x1813f7f2d: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x1813f7f39: mov r13, qword ptr [r12 + 0x120]
    r13 = v2058;

    // 0x1813f7f41: mov rbx, qword ptr [r12 + 0x138]
    rbx = v2053;

    // 0x1813f7f49: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x1813f7f51: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x1813f7f6b: mov rdi, rcx
    rdi = v3087;

    // 0x1813f7f6e: mov r11, rcx
    r11 = v3087;

    // 0x1813f7f71: xor rdi, rsi
    rdi = v3089;

    // 0x1813f7f78: mov rcx, rdi
    rcx = v3102;

    // 0x1813f7f7f: mov rdx, rdi
    rdx = v3102;

    // 0x1813f7f86: shr rdx, cl
    rdx = v3117;

    // 0x1813f7f93: mov r9, r11
    r9 = v3093;

    // 0x1813f7f96: xor r9, r8
    r9 = v3131;

    // 0x1813f7f9d: mov rcx, r9
    rcx = v3142;

    // 0x1813f7fa4: mov r10, r9
    r10 = v3142;

    // 0x1813f7fc6: mov r8, r11
    r8 = v3093;

    // 0x1813f7fc9: xor r8, rdi
    r8 = v3193;

    // 0x1813f7fd0: mov rcx, r8
    rcx = v3204;

    // 0x1813f7fd7: mov rsi, r8
    rsi = v3204;

    // 0x1813f7ff5: mov r8, r11
    r8 = v3093;

    // 0x1813f7ffc: xor r8, rdi
    r8 = v3251;

    // 0x1813f8003: mov rcx, r8
    rcx = v3273;

    // 0x1813f800a: mov r9, r8
    r9 = v3273;

    // 0x1813f8051: or r8, rcx
    r8 = v3304;

    // 0x1813f8062: mov r9, r11
    r9 = v3093;

    // 0x1813f8065: xor r9, r8
    r9 = v3382;

    // 0x1813f806c: mov rcx, r9
    rcx = v3393;

    // 0x1813f8073: mov r10, r9
    r10 = v3393;

    // 0x1813f8099: mov r10, rdx
    r10 = v3457;

    // 0x1813f80a6: mov r9, rbx
    r9 = v3070;

    // 0x1813f80a9: xor r9, r8
    r9 = t17;

    // 0x1813f80ac: imul r9, r8
    r9 = t18;

    // 0x1813f80b0: mov rcx, r9
    rcx = v3472;

    // 0x1813f80b3: shr rcx, 0x3c
    rcx = t19;

    // 0x1813f80b7: mov rdx, r9
    rdx = v3472;

    // 0x1813f80ba: shr rdx, 0x20
    rdx = t20;

    // 0x1813f80be: shr rdx, cl
    rdx = t21;

    // 0x1813f80c4: mov r11, r10
    r11 = v3501;

    // 0x1813f80ce: xor rdx, r9
    rdx = t22;

    // 0x1813f80d1: imul rdx, r8
    rdx = t23;

    // 0x1813f80df: mov r8, rbx
    r8 = v3070;

    // 0x1813f80e2: xor r8, rdi
    r8 = t24;

    // 0x1813f80e5: imul r8, rdi
    r8 = t25;

    // 0x1813f80e9: mov rcx, r8
    rcx = v3543;

    // 0x1813f80ec: shr rcx, 0x3c
    rcx = t26;

    // 0x1813f80f0: mov r9, r8
    r9 = v3543;

    // 0x1813f80f3: shr r9, 0x20
    r9 = t27;

    // 0x1813f80f7: shr r9, cl
    r9 = t28;

    // 0x1813f80fa: xor r9, r8
    r9 = t29;

    // 0x1813f80fd: imul r9, rdi
    r9 = t30;

    // 0x1813f8101: xor r9, rdx
    r9 = t31;

    // 0x1813f810e: xor r8, r9
    r8 = t32;

    // 0x1813f811b: mov r9, rbx
    r9 = v3070;

    // 0x1813f8122: xor r9, rdi
    r9 = t33;

    // 0x1813f8125: imul r9, rdi
    r9 = t34;

    // 0x1813f8129: mov rcx, r9
    rcx = v3621;

    // 0x1813f812c: shr rcx, 0x3c
    rcx = t35;

    // 0x1813f8130: mov r10, r9
    r10 = v3621;

    // 0x1813f8133: shr r10, 0x20
    r10 = t36;

    // 0x1813f8137: shr r10, cl
    r10 = t37;

    // 0x1813f813a: xor r10, r9
    r10 = t38;

    // 0x1813f813d: imul r10, rdi
    r10 = t39;

    // 0x1813f8141: xor r10, rdx
    r10 = t40;

    // 0x1813f814e: xor rcx, r10
    rcx = t41;

    // 0x1813f8153: or rcx, r8
    rcx = t42;

    // 0x1813f8156: sete dil
    rdi = t43;

    // 0x1813f8164: xor rbx, r8
    rbx = t44;

    // 0x1813f8167: imul rbx, r8
    rbx = t45;

    // 0x1813f816b: mov rcx, rbx
    rcx = v3702;

    // 0x1813f816e: shr rcx, 0x3c
    rcx = t46;

    // 0x1813f8172: mov r10, rbx
    r10 = v3702;

    // 0x1813f8175: shr r10, 0x20
    r10 = t47;

    // 0x1813f8179: shr r10, cl
    r10 = t48;

    // 0x1813f817c: xor r10, rbx
    r10 = t49;

    // 0x1813f817f: imul r10, r8
    r10 = t50;

    // 0x1813f8183: xor r10, rdx
    r10 = t51;

    // 0x1813f8195: sete dl
    rdx = t52;

    // 0x1813f8198: mov rbx, rdx
    rbx = v3766;

    // 0x1813f81a5: mov r9, r15
    r9 = v3072;

    // 0x1813f81a8: xor r9, r8
    r9 = v3770;

    // 0x1813f81af: mov rcx, r9
    rcx = v3781;

    // 0x1813f81b6: mov rdx, r9
    rdx = v3781;

    // 0x1813f81c0: and ebx, edi
    rbx = t53;

    // 0x1813f81d7: mov r9, r15
    r9 = v3072;

    // 0x1813f81da: xor r9, r8
    r9 = v3840;

    // 0x1813f81e1: mov rcx, r9
    rcx = v3851;

    // 0x1813f81e8: mov rdi, r9
    rdi = v3851;

    // 0x1813f8206: mov r9, r15
    r9 = v3072;

    // 0x1813f8209: xor r9, r8
    r9 = v3898;

    // 0x1813f8210: mov rcx, r9
    rcx = v3909;

    // 0x1813f8217: mov r10, r9
    r10 = v3909;

    // 0x1813f8245: mov rdi, r11
    rdi = v3508;

    // 0x1813f8248: or rdi, rbx
    rdi = t54;

    // 0x1813f8252: imul rsi, rdi
    rsi = t55;

    // 0x1813f826a: sub rdi, rsi
    rdi = t56;

    // 0x1813f826d: imul rdi, r9
    rdi = v4020;

    // 0x1813f8274: sete bl
    rbx = t57;

    // 0x1813f8281: mov r9, r15
    r9 = v3072;

    // 0x1813f8288: xor r9, r8
    r9 = v4041;

    // 0x1813f828f: mov rcx, r9
    rcx = v4063;

    // 0x1813f8296: mov r10, r9
    r10 = v4063;

    // 0x1813f829d: shr r10, cl
    r10 = v4078;

    // 0x1813f82c6: mov r11, rcx
    r11 = v4133;

    // 0x1813f82d7: xor r15, rax
    r15 = v4153;

    // 0x1813f82de: mov rcx, r15
    rcx = v4162;

    // 0x1813f82e5: mov r9, r15
    r9 = v4162;

    // 0x1813f82f9: add rdi, rsi
    rdi = t58;

    // 0x1813f82fc: sub r9, rdi
    r9 = t59;

    // 0x1813f8309: add r10, r9
    r10 = t60;

    // 0x1813f8331: add r10, rdi
    r10 = v4209;

    // 0x1813f833e: mov rdi, r13
    rdi = v3068;

    // 0x1813f8341: xor rdi, rsi
    rdi = t61;

    // 0x1813f8344: imul rdi, rsi
    rdi = t62;

    // 0x1813f8348: mov rcx, rdi
    rcx = v4284;

    // 0x1813f834b: shr rcx, 0x3c
    rcx = t63;

    // 0x1813f834f: mov rdx, rdi
    rdx = v4284;

    // 0x1813f8352: shr rdx, 0x20
    rdx = t64;

    // 0x1813f8356: shr rdx, cl
    rdx = t65;

    // 0x1813f8359: xor rdx, rdi
    rdx = t66;

    // 0x1813f8366: mov r8, r13
    r8 = v3068;

    // 0x1813f8369: xor r8, rdi
    r8 = t67;

    // 0x1813f836c: imul r8, rdi
    r8 = t68;

    // 0x1813f8370: mov rcx, r8
    rcx = v4331;

    // 0x1813f8373: shr rcx, 0x3c
    rcx = t69;

    // 0x1813f8377: mov rbx, r8
    rbx = v4331;

    // 0x1813f837a: shr rbx, 0x20
    rbx = t70;

    // 0x1813f837e: shr rbx, cl
    rbx = t71;

    // 0x1813f8381: imul rdx, rsi
    rdx = t72;

    // 0x1813f8385: xor rbx, r8
    rbx = t73;

    // 0x1813f8388: imul rbx, rdi
    rbx = t74;

    // 0x1813f838c: xor rdx, rbx
    rdx = t75;

    // 0x1813f8399: mov rdi, r13
    rdi = v3068;

    // 0x1813f839c: xor rdi, rsi
    rdi = t76;

    // 0x1813f839f: imul rdi, rsi
    rdi = t77;

    // 0x1813f83a3: mov rcx, rdi
    rcx = v4393;

    // 0x1813f83a6: shr rcx, 0x3c
    rcx = t78;

    // 0x1813f83aa: mov r8, rdi
    r8 = v4393;

    // 0x1813f83ad: shr r8, 0x20
    r8 = t79;

    // 0x1813f83b1: shr r8, cl
    r8 = t80;

    // 0x1813f83be: xor rcx, rdx
    rcx = t81;

    // 0x1813f83c1: mov rdx, rcx
    rdx = v4424;

    // 0x1813f83cb: xor r8, rdi
    r8 = t82;

    // 0x1813f83ce: imul r8, rsi
    r8 = t83;

    // 0x1813f83d2: xor r8, rbx
    r8 = t84;

    // 0x1813f83df: xor rsi, r8
    rsi = t85;

    // 0x1813f83f8: sub r11, r10
    r11 = t86;

    // 0x1813f8402: imul r11, rcx
    r11 = v4493;

    // 0x1813f8406: mov rcx, rdx
    rcx = v4431;

    // 0x1813f8409: or rcx, rsi
    rcx = t87;

    // 0x1813f840c: sete dl
    rdx = t88;

    // 0x1813f8420: mov r9, r13
    r9 = v3068;

    // 0x1813f8423: xor r9, rdi
    r9 = t89;

    // 0x1813f8426: imul r9, rdi
    r9 = t90;

    // 0x1813f842a: mov rcx, r9
    rcx = v4551;

    // 0x1813f842d: shr rcx, 0x3c
    rcx = t91;

    // 0x1813f8431: mov r15, r9
    r15 = v4551;

    // 0x1813f8434: shr r15, 0x20
    r15 = t92;

    // 0x1813f8438: shr r15, cl
    r15 = t93;

    // 0x1813f843b: xor r15, r9
    r15 = t94;

    // 0x1813f843e: imul r15, rdi
    r15 = t95;

    // 0x1813f8442: and dl, al
    rdx = t96;

    // 0x1813f8444: xor r15, rbx
    r15 = t97;

    // 0x1813f8453: xor rcx, r15
    rcx = t98;

    // 0x1813f845d: sete al
    rax = t99;

    // 0x1813f8460: mov rdi, rax
    rdi = v4632;

    // 0x1813f846d: xor r13, rax
    r13 = t100;

    // 0x1813f8470: imul r13, rax
    r13 = t101;

    // 0x1813f8474: mov rcx, r13
    rcx = v4645;

    // 0x1813f8477: shr rcx, 0x3c
    rcx = t102;

    // 0x1813f8482: mov r12, r13
    r12 = v4645;

    // 0x1813f8485: shr r12, 0x20
    r12 = t103;

    // 0x1813f8489: shr r12, cl
    r12 = t104;

    // 0x1813f848c: movzx ecx, dl
    rcx = t105;

    // 0x1813f848f: and edi, ecx
    rdi = t106;

    // 0x1813f8495: xor r12, r13
    r12 = t107;

    // 0x1813f8498: imul r12, rax
    r12 = t108;

    // 0x1813f849c: xor r12, rbx
    r12 = t109;

    // 0x1813f849f: sub r12, r10
    r12 = t110;

    // 0x1813f84a2: sub r12, r11
    r12 = t111;

    // 0x1813f84af: add r9, r12
    r9 = t112;

    // 0x1813f84b2: imul r9, rdi
    r9 = t113;

    // 0x1813f84d3: mov r13, qword ptr [rbp - 0xd8]
    r13 = v2805;

    // 0x1813f84da: mov rax, r13
    rax = v4777;

    // 0x1813f84dd: xor rax, r15
    rax = t114;

    // 0x1813f84e0: imul rax, r15
    rax = t115;

    // 0x1813f84e4: mov rcx, rax
    rcx = v4788;

    // 0x1813f84e7: shr rcx, 0x3c
    rcx = t116;

    // 0x1813f84eb: mov rbx, rax
    rbx = v4788;

    // 0x1813f84ee: shr rbx, 0x20
    rbx = t117;

    // 0x1813f84f2: shr rbx, cl
    rbx = t118;

    // 0x1813f84f5: xor rbx, rax
    rbx = t119;

    // 0x1813f8502: mov rax, r13
    rax = v4777;

    // 0x1813f8505: xor rax, r12
    rax = t120;

    // 0x1813f8508: imul rax, r12
    rax = t121;

    // 0x1813f850c: mov rcx, rax
    rcx = v4835;

    // 0x1813f850f: shr rcx, 0x3c
    rcx = t122;

    // 0x1813f8513: mov rdx, rax
    rdx = v4835;

    // 0x1813f8516: shr rdx, 0x20
    rdx = t123;

    // 0x1813f851a: shr rdx, cl
    rdx = t124;

    // 0x1813f851d: imul rbx, r15
    rbx = t125;

    // 0x1813f8521: xor rdx, rax
    rdx = t126;

    // 0x1813f8524: imul rdx, r12
    rdx = t127;

    // 0x1813f8528: xor rbx, rdx
    rbx = t128;

    // 0x1813f8535: mov r12, r13
    r12 = v4777;

    // 0x1813f8538: xor r12, rax
    r12 = t129;

    // 0x1813f853b: imul r12, rax
    r12 = t130;

    // 0x1813f853f: mov rcx, r12
    rcx = v4897;

    // 0x1813f8542: shr rcx, 0x3c
    rcx = t131;

    // 0x1813f8546: mov r15, r12
    r15 = v4897;

    // 0x1813f8549: shr r15, 0x20
    r15 = t132;

    // 0x1813f854d: shr r15, cl
    r15 = t133;

    // 0x1813f855a: xor rcx, rbx
    rcx = t134;

    // 0x1813f855d: xor r15, r12
    r15 = t135;

    // 0x1813f8560: imul r15, rax
    r15 = t136;

    // 0x1813f8564: xor r15, rdx
    r15 = t137;

    // 0x1813f8571: xor r12, r15
    r12 = t138;

    // 0x1813f8574: or r12, rcx
    r12 = t139;

    // 0x1813f8581: mov rbx, r13
    rbx = v4777;

    // 0x1813f8584: xor rbx, rax
    rbx = t140;

    // 0x1813f8587: imul rbx, rax
    rbx = t141;

    // 0x1813f858b: mov rcx, rbx
    rcx = v4980;

    // 0x1813f858e: shr rcx, 0x3c
    rcx = t142;

    // 0x1813f8592: mov r15, rbx
    r15 = v4980;

    // 0x1813f8595: shr r15, 0x20
    r15 = t143;

    // 0x1813f8599: shr r15, cl
    r15 = t144;

    // 0x1813f859c: xor r15, rbx
    r15 = t145;

    // 0x1813f859f: imul r15, rax
    r15 = t146;

    // 0x1813f85a3: xor r15, rdx
    r15 = t147;

    // 0x1813f85b0: xor rax, r15
    rax = t148;

    // 0x1813f85be: lea r14, [r11 + r9]
    r14 = t149;

    // 0x1813f85c2: add r14, r10
    r14 = t150;

    // 0x1813f85cf: sub r15, r14
    r15 = t151;

    // 0x1813f85d2: imul r15, rbx
    r15 = v5061;

    // 0x1813f85d8: or rax, r12
    rax = t152;

    // 0x1813f85db: sete dil
    rdi = t153;

    // 0x1813f85e9: mov r12, r13
    r12 = v4777;

    // 0x1813f85ec: xor r12, r8
    r12 = t154;

    // 0x1813f85ef: imul r12, r8
    r12 = t155;

    // 0x1813f85f3: mov rcx, r12
    rcx = v5100;

    // 0x1813f85f6: shr rcx, 0x3c
    rcx = t156;

    // 0x1813f85fa: mov rax, r12
    rax = v5100;

    // 0x1813f85fd: shr rax, 0x20
    rax = t157;

    // 0x1813f8601: shr rax, cl
    rax = t158;

    // 0x1813f8604: and esi, edi
    rsi = t159;

    // 0x1813f8606: xor rax, r12
    rax = t160;

    // 0x1813f8609: imul rax, r8
    rax = t161;

    // 0x1813f860d: xor rax, rdx
    rax = t162;

    // 0x1813f8617: sub rax, r10
    rax = t163;

    // 0x1813f861a: sub rax, r11
    rax = t164;

    // 0x1813f861d: sub rax, r9
    rax = t165;

    // 0x1813f8620: sub rax, r15
    rax = t166;

    // 0x1813f862d: add rcx, rax
    rcx = t167;

    // 0x1813f8630: add r14, qword ptr [rbp - 0x88]
    r14 = t168;

    // 0x1813f8637: add r14, r15
    r14 = t169;

    // 0x1813f8644: add rax, r14
    rax = t170;

    // 0x1813f864b: imul rcx, rsi
    rcx = t171;

    // 0x1813f864f: add rax, rcx
    rax = t172;

    // 0x1813f8659: mov rax, qword ptr [rbp - 0x10]
    rax = v3029;

    // 0x1813f865d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3070;

    // 0x1813f8661: sub rcx, rax
    rcx = t173;

    // 0x1813f8664: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4690;

    // 0x1813f8668: or rdx, qword ptr [rbp - 0x20]
    rdx = t174;

    // 0x1813f8670: imul rcx, rdx
    rcx = t175;

    // 0x1813f8674: mov edx, dword ptr [rbp - 0x80]
    rdx = t176;

    // 0x1813f8677: sub rdx, rax
    rdx = t177;

    // 0x1813f867a: add rax, rcx
    rax = t178;

    // 0x1813f867d: sub rdx, rcx
    rdx = t179;

    // 0x1813f8680: or rsi, rbx
    rsi = t180;

    // 0x1813f8687: mov r9, rbx
    r9 = v5047;

    // 0x1813f8691: imul rdx, rsi
    rdx = t181;

    // 0x1813f8695: add rdx, rax
    rdx = t182;

    // 0x1813f86a4: mov r15d, r13d
    r15 = t183;

    // 0x1813f86a7: and r15d, edx
    r15 = t184;

    // 0x1813f86b0: mov eax, r13d
    rax = t185;

    // 0x1813f86b3: and eax, r12d
    rax = t186;

    // 0x1813f86b6: add eax, eax
    rax = t187;

    // 0x1813f86b8: add r12d, r13d
    r12 = t188;

    // 0x1813f86bb: and r12d, edx
    r12 = t189;

    // 0x1813f86be: neg eax
    rax = t190;

    // 0x1813f86c0: add eax, r13d
    rax = t191;

    // 0x1813f86c3: add eax, 0x125c7b
    rax = t192;

    // 0x1813f86c8: and eax, edx
    rax = t193;

    // 0x1813f86ca: mov rcx, r13
    rcx = v4777;

    // 0x1813f86cd: shr rcx, 0x17
    rcx = t194;

    // 0x1813f86d1: mov esi, ecx
    rsi = t195;

    // 0x1813f86d3: and esi, edx
    rsi = t196;

    // 0x1813f86d5: mov r10, r13
    r10 = v4777;

    // 0x1813f86d8: shr r10, 0x16
    r10 = t197;

    // 0x1813f86dc: and r10d, 0x12ee2e
    r10 = t198;

    // 0x1813f86e9: seta r14b
    r14 = t199;

    // 0x1813f86f0: adc ecx, 0x97717
    rcx = t200;

    // 0x1813f86f6: mov edi, ecx
    rdi = t200;

    // 0x1813f86f8: sub edi, r10d
    rdi = t201;

    // 0x1813f86fb: sub edi, r14d
    rdi = t202;

    // 0x1813f86fe: mov r15d, edi
    r15 = t202;

    // 0x1813f8701: shl rdi, 0x17
    rdi = t203;

    // 0x1813f8705: or rax, rdi
    rax = t204;

    // 0x1813f8708: and r15d, edx
    r15 = t205;

    // 0x1813f870b: and ecx, edx
    rcx = t206;

    // 0x1813f870d: mov rdx, r13
    rdx = v4777;

    // 0x1813f8710: shr rdx, 0x2e
    rdx = t207;

    // 0x1813f8714: shr r13, 0x2d
    r13 = t208;

    // 0x1813f8718: and r13d, 0x3f40c
    r13 = t209;

    // 0x1813f8721: or r10d, r14d
    r10 = t210;

    // 0x1813f8724: sete dil
    rdi = t211;

    // 0x1813f8728: and edi, r14d
    rdi = t212;

    // 0x1813f8731: seta r8b
    r8 = t213;

    // 0x1813f8735: or r8d, edi
    r8 = t214;

    // 0x1813f8738: or r8d, r13d
    r8 = t215;

    // 0x1813f873d: adc edx, 0
    rdx = t216;

    // 0x1813f8740: sub edx, r8d
    rdx = t217;

    // 0x1813f874d: and rcx, rax
    rcx = t218;

    // 0x1813f8750: add edx, 0x3fa06
    rdx = t219;

    // 0x1813f8756: shl rdx, 0x2e
    rdx = t220;

    // 0x1813f875a: or rcx, rdx
    rcx = t221;

    // 0x1813f875d: mov rax, qword ptr [rbp - 0x90]
    rax = v4614;

    // 0x1813f8764: or rax, qword ptr [rbp - 0x98]
    rax = t222;

    // 0x1813f8770: mov r11b, byte ptr [rbp - 2]
    r11 = t223;

    // 0x1813f8777: or rax, qword ptr [rbp - 0xa0]
    rax = t224;

    // 0x1813f877e: setne sil
    rsi = t225;

    // 0x1813f8782: mov r15, qword ptr [rbp - 0x58]
    r15 = v4133;

    // 0x1813f8786: mov rdx, r15
    rdx = v5766;

    // 0x1813f8789: mov r8, qword ptr [rbp - 0x60]
    r8 = v4000;

    // 0x1813f878d: or rdx, r8
    rdx = v5770;

    // 0x1813f8790: mov r10, qword ptr [rbp - 0x50]
    r10 = v2818;

    // 0x1813f8794: imul rdx, r10
    rdx = v5779;

    // 0x1813f87a2: mov rax, rdx
    rax = v5781;

    // 0x1813f87a5: imul rax, rdi
    rax = t226;

    // 0x1813f87a9: add rax, qword ptr [rbp - 0x30]
    rax = t227;

    // 0x1813f87b7: imul rdx, r14
    rdx = t228;

    // 0x1813f87bb: or sil, r11b
    rsi = t225;

    // 0x1813f87be: and sil, bl
    rsi = t229;

    // 0x1813f87c1: movzx ebx, sil
    rbx = t230;

    // 0x1813f87c5: mov r11, qword ptr [rbp - 0x10]
    r11 = v5331;

    // 0x1813f87c9: or rbx, r11
    rbx = t231;

    // 0x1813f87d0: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3042;

    // 0x1813f87d4: sub rsi, rcx
    rsi = t232;

    // 0x1813f87d7: imul rsi, rbx
    rsi = t233;

    // 0x1813f87db: add rsi, rcx
    rsi = t234;

    // 0x1813f87e6: imul rsi, r10
    rsi = t235;

    // 0x1813f87ea: add rsi, rcx
    rsi = t236;

    // 0x1813f87ed: imul r10, rdi
    r10 = t237;

    // 0x1813f87f1: add rsi, rdx
    rsi = t238;

    // 0x1813f87f4: add r10, rdx
    r10 = t239;

    // 0x1813f87f7: mov rcx, r10
    rcx = v5904;

    // 0x1813f87fa: imul rsi, qword ptr [rbp - 0x28]
    rsi = t240;

    // 0x1813f87ff: add rax, rsi
    rax = t241;

    // 0x1813f8802: sub rcx, rsi
    rcx = t242;

    // 0x1813f8805: imul rcx, r11
    rcx = t243;

    // 0x1813f8809: add rcx, rax
    rcx = t244;

    // 0x1813f8810: mov rax, qword ptr [rbp - 0x20]
    rax = v4501;

    // 0x1813f8814: or rax, r9
    rax = v5957;

    // 0x1813f881a: or rax, qword ptr [rbp - 0x68]
    rax = t245;

    // 0x1813f881e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4690;

    // 0x1813f8822: or rcx, r15
    rcx = v5980;

    // 0x1813f8825: or rcx, rax
    rcx = t246;

    // 0x1813f8828: mov rax, qword ptr [rbp - 0x40]
    rax = v3811;

    // 0x1813f882c: or rax, rcx
    rax = t247;

    // 0x1813f882f: mov rdx, rcx
    rdx = v5989;

    // 0x1813f8832: or rax, qword ptr [rbp - 0xd0]
    rax = t248;

    // 0x1813f8839: mov r10, qword ptr [rbp - 0x78]
    r10 = v3093;

    // 0x1813f883d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3055;

    // 0x1813f8841: sub rcx, r10
    rcx = v6016;

    // 0x1813f8844: imul rax, rcx
    rax = t249;

    // 0x1813f8848: mov r11, rax
    r11 = v6026;

    // 0x1813f8855: imul rax, rdx
    rax = t250;

    // 0x1813f8863: add rcx, rax
    rcx = t251;

    // 0x1813f8866: mov r14, rcx
    r14 = v6040;

    // 0x1813f8869: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3068;

    // 0x1813f8870: mov rdi, r9
    rdi = v6050;

    // 0x1813f8873: shr rdi, 0x16
    rdi = t252;

    // 0x1813f887c: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3072;

    // 0x1813f8889: mov r15, rdx
    r15 = v6063;

    // 0x1813f8896: lea r8d, [rax + rdi]
    r8 = t253;

    // 0x1813f889c: mov edx, r8d
    rdx = t253;

    // 0x1813f889f: sub r8d, edi
    r8 = t253;

    // 0x1813f88a2: mov ebx, r8d
    rbx = t253;

    // 0x1813f88a5: shl r8, 0x16
    r8 = t254;

    // 0x1813f88a9: mov edi, r9d
    rdi = t255;

    // 0x1813f88ac: and edi, 0x3fffff
    rdi = t256;

    // 0x1813f88b2: or rdi, r8
    rdi = t257;

    // 0x1813f88b5: mov r8, r15
    r8 = v6083;

    // 0x1813f88d2: add r11, r10
    r11 = v6030;

    // 0x1813f88d9: mov r8, r9
    r8 = v6050;

    // 0x1813f88dc: imul r14, r9
    r14 = t258;

    // 0x1813f88ea: and edx, r13d
    rdx = t259;

    // 0x1813f88ed: and ebx, r13d
    rbx = t260;

    // 0x1813f88f0: shr r8, 0x2c
    r8 = t261;

    // 0x1813f8900: adc esi, r8d
    rsi = t262;

    // 0x1813f8905: sbb esi, ecx
    rsi = t262;

    // 0x1813f8907: mov r15d, esi
    r15 = t262;

    // 0x1813f890a: shl rsi, 0x2c
    rsi = t263;

    // 0x1813f8918: and rdi, rax
    rdi = t264;

    // 0x1813f891b: or rdi, rsi
    rdi = t265;

    // 0x1813f8923: mov r9, rdi
    r9 = v6336;

    // 0x1813f8926: and r9, rax
    r9 = t266;

    // 0x1813f8929: shr rdi, 0x19
    rdi = t267;

    // 0x1813f892d: and rdi, rax
    rdi = t268;

    // 0x1813f8930: imul rcx, rdi, 0x552011
    rcx = t269;

    // 0x1813f8937: mov rax, rcx
    rax = v6368;

    // 0x1813f893a: shl rax, 0x19
    rax = t270;

    // 0x1813f893e: imul rsi, r9, 0x1f00334
    rsi = t271;

    // 0x1813f8945: mov r11, rsi
    r11 = v6381;

    // 0x1813f8948: shl r11, 0x19
    r11 = t272;

    // 0x1813f894c: imul rdx, r9, 0x552011
    rdx = t273;

    // 0x1813f8957: add r11, rdx
    r11 = t274;

    // 0x1813f895a: mov r12, r11
    r12 = v6409;

    // 0x1813f895d: add r11, rax
    r11 = t275;

    // 0x1813f8960: and r15d, 0xfffc0
    r15 = t276;

    // 0x1813f8971: and r12, rax
    r12 = t277;

    // 0x1813f8974: mov rbx, r11
    rbx = v6419;

    // 0x1813f8977: and rbx, rax
    rbx = t278;

    // 0x1813f897a: mov r14d, r11d
    r14 = t279;

    // 0x1813f897d: and r14d, r13d
    r14 = t280;

    // 0x1813f8985: mov edx, r11d
    rdx = t281;

    // 0x1813f8988: and edx, eax
    rdx = t282;

    // 0x1813f898a: add edx, edx
    rdx = t283;

    // 0x1813f898c: add eax, r11d
    rax = t284;

    // 0x1813f898f: and eax, r13d
    rax = t285;

    // 0x1813f8992: neg edx
    rdx = t286;

    // 0x1813f8994: add edx, r11d
    rdx = t287;

    // 0x1813f8997: add edx, 0x128493
    rdx = t288;

    // 0x1813f899d: and edx, r13d
    rdx = t289;

    // 0x1813f89a0: mov r8, rbx
    r8 = v6446;

    // 0x1813f89a3: shr r8, 0x16
    r8 = t290;

    // 0x1813f89a7: mov r10d, r8d
    r10 = t291;

    // 0x1813f89aa: and r10d, r13d
    r10 = t292;

    // 0x1813f89b1: shr r11, 0x15
    r11 = t293;

    // 0x1813f89b5: and r11d, 0x1de7fc
    r11 = t294;

    // 0x1813f89c1: seta r10b
    r10 = t295;

    // 0x1813f89c8: adc r8d, 0xef3fe
    r8 = t296;

    // 0x1813f89cf: mov eax, r8d
    rax = t296;

    // 0x1813f89d2: sub eax, r11d
    rax = t297;

    // 0x1813f89d5: sub eax, r10d
    rax = t298;

    // 0x1813f89d8: mov r14d, eax
    r14 = t298;

    // 0x1813f89db: shl rax, 0x16
    rax = t299;

    // 0x1813f89df: or rdx, rax
    rdx = t300;

    // 0x1813f89e2: and r14d, r13d
    r14 = t301;

    // 0x1813f89e5: and r8d, r13d
    r8 = t302;

    // 0x1813f89e8: shr r15d, 6
    r15 = t303;

    // 0x1813f89ec: imul eax, r15d, 0x552011
    rax = t304;

    // 0x1813f89f3: imul r9d, r9d, 0x1fff1d2
    r9 = t305;

    // 0x1813f89fa: add r9d, eax
    r9 = t306;

    // 0x1813f89fd: imul eax, edi, 0x1f00334
    rax = t307;

    // 0x1813f8a03: add eax, r9d
    rax = t308;

    // 0x1813f8a06: shr rcx, 0x19
    rcx = t309;

    // 0x1813f8a0a: add ecx, eax
    rcx = t310;

    // 0x1813f8a0c: shr rsi, 0x19
    rsi = t311;

    // 0x1813f8a10: add esi, ecx
    rsi = t312;

    // 0x1813f8a12: mov rax, rbx
    rax = v6446;

    // 0x1813f8a15: shr rax, 0x2c
    rax = t313;

    // 0x1813f8a1f: seta dil
    rdi = t314;

    // 0x1813f8a26: adc edi, esi
    rdi = t315;

    // 0x1813f8a28: shr rbx, 0x2b
    rbx = t316;

    // 0x1813f8a2c: mov ecx, edi
    rcx = t315;

    // 0x1813f8a2e: shl edi, 7
    rdi = t317;

    // 0x1813f8a31: or ebx, edi
    rbx = t318;

    // 0x1813f8a33: shl ecx, 6
    rcx = t319;

    // 0x1813f8a36: and ebx, 0x82bf2
    rbx = t320;

    // 0x1813f8a41: seta sil
    rsi = t321;

    // 0x1813f8a45: or r11d, r10d
    r11 = t322;

    // 0x1813f8a48: neg r11d
    r11 = t323;

    // 0x1813f8a54: sete dil
    rdi = t324;

    // 0x1813f8a58: and edi, r10d
    rdi = t325;

    // 0x1813f8a5b: or edi, esi
    rdi = t326;

    // 0x1813f8a5d: or edi, ebx
    rdi = t327;

    // 0x1813f8a5f: or eax, ecx
    rax = t328;

    // 0x1813f8a65: adc eax, 0
    rax = t329;

    // 0x1813f8a68: sub eax, edi
    rax = t330;

    // 0x1813f8a74: and rdx, rcx
    rdx = t331;

    // 0x1813f8a77: add eax, 0x415f9
    rax = t332;

    // 0x1813f8a7c: shl rax, 0x2c
    rax = t333;

    // 0x1813f8a80: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3072;

    // 0x1813f8a84: sub rdx, rcx
    rdx = v6933;

    // 0x1813f8a87: add rdx, rax
    rdx = t334;

    // 0x1813f8a8a: imul rdx, qword ptr [rbp - 0x10]
    rdx = t335;

    // 0x1813f8a8f: add rdx, rcx
    rdx = v6974;

    // 0x1813f8a94: mov r9, qword ptr [rbp - 0x80]
    r9 = v3074;

    // 0x1813f8a98: sub r9, rax
    r9 = v6988;

    // 0x1813f8a9b: imul r9, qword ptr [rbp - 0x30]
    r9 = t336;

    // 0x1813f8aa0: add r9, rax
    r9 = v6998;

    // 0x1813f8aa3: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3093;

    // 0x1813f8ab5: mov rsi, rdi
    rsi = v7010;

    // 0x1813f8ab8: mov r8, rdi
    r8 = v7010;

    // 0x1813f8ace: or rax, rsi
    rax = v7025;

    // 0x1813f8ad7: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x1813f8ade: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v5249;

    // 0x1813f8ae9: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5366;

    // 0x1813f8af5: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5859;

    // 0x1813f8b01: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5938;

    // 0x1813f8b0d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6199;

    // 0x1813f8b19: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6220;

    // 0x1813f8b4f: or rax, rcx
    rax = v7216;

    // 0x1813f8b52: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2792;

    // 0x1813f8b59: mov rcx, rsi
    rcx = v7239;

    // 0x1813f8b5f: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3338;

    // 0x1813f8b76: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3976;

    // 0x1813f8b7d: imul rdx, rdi
    rdx = t337;

    // 0x1813f8b81: add rax, rdx
    rax = t338;

    // 0x1813f8b84: sub rcx, rdx
    rcx = t339;

    // 0x1813f8b91: add rdx, rcx
    rdx = t340;

    // 0x1813f8b94: mov r8, qword ptr [rbp - 0x60]
    r8 = v4000;

    // 0x1813f8b98: imul rdx, r8
    rdx = v7295;

    // 0x1813f8b9c: add rdx, rax
    rdx = t341;

    // 0x1813f8ba9: sub rax, rdx
    rax = t342;

    // 0x1813f8bac: mov r11, qword ptr [rbp - 0x68]
    r11 = v5130;

    // 0x1813f8bb0: imul rax, r11
    rax = t343;

    // 0x1813f8bb4: add rax, rdx
    rax = t344;

    // 0x1813f8bbf: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3002;

    // 0x1813f8bc6: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5148;

    // 0x1813f8bcd: sub rcx, r10
    rcx = t345;

    // 0x1813f8bda: add rax, rcx
    rax = t346;

    // 0x1813f8bdd: mov rdx, rsi
    rdx = v7239;

    // 0x1813f8bf0: imul rax, r11
    rax = t347;

    // 0x1813f8bf4: add rcx, rax
    rcx = t348;

    // 0x1813f8c09: imul rax, rdi
    rax = t349;

    // 0x1813f8c17: imul rdx, rdi
    rdx = t350;

    // 0x1813f8c25: add rcx, rdx
    rcx = t351;

    // 0x1813f8c28: imul rcx, r8
    rcx = v7431;

    // 0x1813f8c2c: sub rdx, rcx
    rdx = t352;

    // 0x1813f8c39: add rsi, rdx
    rsi = t353;

    // 0x1813f8c41: sub rdx, rsi
    rdx = v7443;

    // 0x1813f8c4e: add rdi, rdx
    rdi = t354;

    // 0x1813f8c51: imul rdi, qword ptr [rbp - 0x28]
    rdi = t355;

    // 0x1813f8c56: sub rdx, rdi
    rdx = t356;

    // 0x1813f8c63: add r8, rdx
    r8 = t357;

    // 0x1813f8c66: imul r8, qword ptr [rbp - 0xa8]
    r8 = v7497;

    // 0x1813f8c6e: sub rdx, r8
    rdx = t358;

    // 0x1813f8c7b: add r9, rdx
    r9 = t359;

    // 0x1813f8c7e: imul r9, r11
    r9 = t360;

    // 0x1813f8c82: add rax, r10
    rax = t361;

    // 0x1813f8c85: add rax, rcx
    rax = t362;

    // 0x1813f8c88: add rax, rsi
    rax = v7539;

    // 0x1813f8c8b: add rax, rdi
    rax = t363;

    // 0x1813f8c8e: add rax, r8
    rax = t364;

    // 0x1813f8c91: add rax, r9
    rax = t365;

    // 0x1813f8c9e: add rcx, rax
    rcx = t366;

    // 0x1813f8ca1: add rcx, rbx
    rcx = t367;

    // 0x1813f8cab: pop rbp
    rbp = v2057;

    // 0x1803d17bf: mov rsp, r12
    rsp = v7104;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7119;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7132;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7145;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7158;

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
    rsi = v7171;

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
    rax = v6978;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7002;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803d17cf: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t368;
    *(uint8_t*)0x7fff001fee4e = t369;
    *(uint8_t*)0x7fff001fee4d = t370;
    *(uint8_t*)0x7fff001fee4c = t371;
    *(uint8_t*)0x7fff001fee4b = t372;
    *(uint8_t*)0x7fff001fee4a = t373;
    *(uint8_t*)0x7fff001fee49 = t374;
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
    *(uint8_t*)0x7fff001fee7f = t375;
    *(uint8_t*)0x7fff001fee7e = t376;
    *(uint8_t*)0x7fff001fee7d = t377;
    *(uint8_t*)0x7fff001fee7c = t378;
    *(uint8_t*)0x7fff001fee7b = t379;
    *(uint8_t*)0x7fff001fee7a = t380;
    *(uint8_t*)0x7fff001fee79 = t381;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t382;
    *(uint8_t*)0x7fff001fee26 = t383;
    *(uint8_t*)0x7fff001fee25 = t384;
    *(uint8_t*)0x7fff001fee24 = t385;
    *(uint8_t*)0x7fff001fee23 = t386;
    *(uint8_t*)0x7fff001fee22 = t387;
    *(uint8_t*)0x7fff001fee21 = t388;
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
    *(uint8_t*)0x7fff001feebf = t389;
    *(uint8_t*)0x7fff001feebe = t390;
    *(uint8_t*)0x7fff001feebd = t391;
    *(uint8_t*)0x7fff001feebc = t392;
    *(uint8_t*)0x7fff001feebb = t393;
    *(uint8_t*)0x7fff001feeba = t394;
    *(uint8_t*)0x7fff001feeb9 = t395;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t396;
    *(uint8_t*)0x7fff001feec6 = t397;
    *(uint8_t*)0x7fff001feec5 = t398;
    *(uint8_t*)0x7fff001feec4 = t399;
    *(uint8_t*)0x7fff001feec3 = t400;
    *(uint8_t*)0x7fff001feec2 = t401;
    *(uint8_t*)0x7fff001feec1 = t402;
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
    *(uint8_t*)0x7fff001feee7 = t403;
    *(uint8_t*)0x7fff001feee6 = t404;
    *(uint8_t*)0x7fff001feee5 = t405;
    *(uint8_t*)0x7fff001feee4 = t406;
    *(uint8_t*)0x7fff001feee3 = t407;
    *(uint8_t*)0x7fff001feee2 = t408;
    *(uint8_t*)0x7fff001feee1 = t409;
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
    *(uint8_t*)0x7fff001feeff = t410;
    *(uint8_t*)0x7fff001feefe = t411;
    *(uint8_t*)0x7fff001feefd = t412;
    *(uint8_t*)0x7fff001feefc = t413;
    *(uint8_t*)0x7fff001feefb = t414;
    *(uint8_t*)0x7fff001feefa = t415;
    *(uint8_t*)0x7fff001feef9 = t416;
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
    *(uint8_t*)0x7fff001fef0f = t417;
    *(uint8_t*)0x7fff001fef0e = t418;
    *(uint8_t*)0x7fff001fef0d = t419;
    *(uint8_t*)0x7fff001fef0c = t420;
    *(uint8_t*)0x7fff001fef0b = t421;
    *(uint8_t*)0x7fff001fef0a = t422;
    *(uint8_t*)0x7fff001fef09 = t423;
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
    *(uint8_t*)0x7fff001fef37 = t424;
    *(uint8_t*)0x7fff001fef36 = t425;
    *(uint8_t*)0x7fff001fef35 = t426;
    *(uint8_t*)0x7fff001fef34 = t427;
    *(uint8_t*)0x7fff001fef33 = t428;
    *(uint8_t*)0x7fff001fef32 = t429;
    *(uint8_t*)0x7fff001fef31 = t430;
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
    *(uint8_t*)0x7fff001fef67 = t431;
    *(uint8_t*)0x7fff001fef66 = t432;
    *(uint8_t*)0x7fff001fef65 = t433;
    *(uint8_t*)0x7fff001fef64 = t434;
    *(uint8_t*)0x7fff001fef63 = t435;
    *(uint8_t*)0x7fff001fef62 = t436;
    *(uint8_t*)0x7fff001fef61 = t437;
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
    *(uint8_t*)0x7fff001fef7f = t438;
    *(uint8_t*)0x7fff001fef7e = t439;
    *(uint8_t*)0x7fff001fef7d = t440;
    *(uint8_t*)0x7fff001fef7c = t441;
    *(uint8_t*)0x7fff001fef7b = t442;
    *(uint8_t*)0x7fff001fef7a = t443;
    *(uint8_t*)0x7fff001fef79 = t444;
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
    *(uint8_t*)0x7fff001fefbf = t445;
    *(uint8_t*)0x7fff001fefbe = t446;
    *(uint8_t*)0x7fff001fefbd = t447;
    *(uint8_t*)0x7fff001fefbc = t448;
    *(uint8_t*)0x7fff001fefbb = t449;
    *(uint8_t*)0x7fff001fefba = t450;
    *(uint8_t*)0x7fff001fefb9 = t451;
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

    // 0x1803dffdd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181789f02: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181789f13: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1813f7e4e: push rbp
    *(uint8_t*)0x7fff001fee37 = t445;
    *(uint8_t*)0x7fff001fee36 = t446;
    *(uint8_t*)0x7fff001fee35 = t447;
    *(uint8_t*)0x7fff001fee34 = t448;
    *(uint8_t*)0x7fff001fee33 = t449;
    *(uint8_t*)0x7fff001fee32 = t450;
    *(uint8_t*)0x7fff001fee31 = t451;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1813f7e5d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xb;
    *(uint8_t*)0x7fff001fedae = 0xa4;
    *(uint8_t*)0x7fff001fedad = 0x22;
    *(uint8_t*)0x7fff001fedac = 0xc;
    *(uint8_t*)0x7fff001fedab = 0x89;
    *(uint8_t*)0x7fff001fedaa = 0x8a;
    *(uint8_t*)0x7fff001feda9 = 0x89;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x1813f7e69: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t452;
    *(uint8_t*)0x7fff001fed5e = t453;
    *(uint8_t*)0x7fff001fed5d = t454;
    *(uint8_t*)0x7fff001fed5c = t455;
    *(uint8_t*)0x7fff001fed5b = t456;
    *(uint8_t*)0x7fff001fed5a = t457;
    *(uint8_t*)0x7fff001fed59 = t458;
    *(uint64_t*)0x7fff001fed58 = v2805;

    // 0x1813f7e78: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t459;
    *(uint8_t*)0x7fff001fede6 = t460;
    *(uint8_t*)0x7fff001fede5 = t461;
    *(uint8_t*)0x7fff001fede4 = t462;
    *(uint8_t*)0x7fff001fede3 = t463;
    *(uint8_t*)0x7fff001fede2 = t464;
    *(uint8_t*)0x7fff001fede1 = t465;
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x1813f7e96: lea ecx, [rdx + 0x10]
    *(bytes<0>*)<sym> = t466;

    // 0x1813f7e9e: and ecx, eax
    *(bytes<0>*)<sym> = t467;

    // 0x1813f7ea6: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t468;
    *(uint8_t*)0x7fff001fee06 = t469;
    *(uint8_t*)0x7fff001fee05 = t470;
    *(uint8_t*)0x7fff001fee04 = t471;
    *(uint8_t*)0x7fff001fee03 = t472;
    *(uint8_t*)0x7fff001fee02 = t473;
    *(uint8_t*)0x7fff001fee01 = t474;
    *(uint64_t*)0x7fff001fee00 = v2837;

    // 0x1813f7eb0: cmp ecx, 0x10
    *(bytes<0>*)<sym> = t475;

    // 0x1813f7eb6: add eax, edx
    *(bytes<0>*)<sym> = t476;

    // 0x1813f7ecb: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = t477;

    // 0x1813f7ed4: and edi, edx
    *(bytes<0>*)<sym> = t478;

    // 0x1813f7ed6: add edi, esi
    *(bytes<0>*)<sym> = t479;

    // 0x1813f7ef8: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x7479e703ff90987c;

    // 0x1813f7f03: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v3002;

    // 0x1813f7f1d: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t480;
    *(uint8_t*)0x7fff001fee26 = t481;
    *(uint8_t*)0x7fff001fee25 = t482;
    *(uint8_t*)0x7fff001fee24 = t483;
    *(uint8_t*)0x7fff001fee23 = t484;
    *(uint8_t*)0x7fff001fee22 = t485;
    *(uint8_t*)0x7fff001fee21 = t486;
    *(uint64_t*)0x7fff001fee20 = v3029;

    // 0x1813f7f29: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t487;
    *(uint8_t*)0x7fff001fedee = t488;
    *(uint8_t*)0x7fff001feded = t489;
    *(uint8_t*)0x7fff001fedec = t490;
    *(uint8_t*)0x7fff001fedeb = t491;
    *(uint8_t*)0x7fff001fedea = t492;
    *(uint8_t*)0x7fff001fede9 = t493;
    *(uint64_t*)0x7fff001fede8 = v3042;

    // 0x1813f7f35: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t494;
    *(uint8_t*)0x7fff001fedfe = t495;
    *(uint8_t*)0x7fff001fedfd = t496;
    *(uint8_t*)0x7fff001fedfc = t497;
    *(uint8_t*)0x7fff001fedfb = t498;
    *(uint8_t*)0x7fff001fedfa = t499;
    *(uint8_t*)0x7fff001fedf9 = t500;
    *(uint64_t*)0x7fff001fedf8 = v3055;

    // 0x1813f7f59: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t501;
    *(uint8_t*)0x7fff001fedb6 = t502;
    *(uint8_t*)0x7fff001fedb5 = t503;
    *(uint8_t*)0x7fff001fedb4 = t504;
    *(uint8_t*)0x7fff001fedb3 = t505;
    *(uint8_t*)0x7fff001fedb2 = t506;
    *(uint8_t*)0x7fff001fedb1 = t507;
    *(uint64_t*)0x7fff001fedb0 = v3074;

    // 0x1813f7ff8: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3093;

    // 0x1813f803b: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0xd3;
    *(uint8_t*)0x7fff001fed46 = 0x4;
    *(uint8_t*)0x7fff001fed45 = 0x9b;
    *(uint8_t*)0x7fff001fed44 = 0x6c;
    *(uint8_t*)0x7fff001fed43 = 0x39;
    *(uint8_t*)0x7fff001fed42 = 0xcb;
    *(uint8_t*)0x7fff001fed41 = 0x5c;
    *(uint64_t*)0x7fff001fed40 = v3338;

    // 0x1813f8093: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813f80c7: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3501;

    // 0x1813f811e: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t508;
    *(uint8_t*)0x7fff001fee0e = t509;
    *(uint8_t*)0x7fff001fee0d = t510;
    *(uint8_t*)0x7fff001fee0c = t511;
    *(uint8_t*)0x7fff001fee0b = t512;
    *(uint8_t*)0x7fff001fee0a = t513;
    *(uint8_t*)0x7fff001fee09 = t514;
    *(uint64_t*)0x7fff001fee08 = v3070;

    // 0x1813f8192: cmp r10, rcx
    *(bytes<0>*)<sym> = t515;

    // 0x1813f81c0: and ebx, edi
    *(bytes<0>*)<sym> = t516;

    // 0x1813f81c2: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t517;
    *(uint8_t*)0x7fff001fedf6 = t518;
    *(uint8_t*)0x7fff001fedf5 = t519;
    *(uint8_t*)0x7fff001fedf4 = t520;
    *(uint8_t*)0x7fff001fedf3 = t521;
    *(uint8_t*)0x7fff001fedf2 = t522;
    *(uint8_t*)0x7fff001fedf1 = t523;
    *(uint64_t*)0x7fff001fedf0 = v3811;

    // 0x1813f824b: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t524;
    *(uint8_t*)0x7fff001fed4e = t525;
    *(uint8_t*)0x7fff001fed4d = t526;
    *(uint8_t*)0x7fff001fed4c = t527;
    *(uint8_t*)0x7fff001fed4b = t528;
    *(uint8_t*)0x7fff001fed4a = t529;
    *(uint8_t*)0x7fff001fed49 = t530;
    *(uint64_t*)0x7fff001fed48 = v3976;

    // 0x1813f825c: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4000;

    // 0x1813f8284: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3072;

    // 0x1813f82b6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x221e497a8cea7751;

    // 0x1813f82c9: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4133;

    // 0x1813f831a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x498ce4283724b1b9;

    // 0x1813f831d: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1813f832b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x498ce4283724b1ba;

    // 0x1813f83c4: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t531;
    *(uint8_t*)0x7fff001fed96 = t532;
    *(uint8_t*)0x7fff001fed95 = t533;
    *(uint8_t*)0x7fff001fed94 = t534;
    *(uint8_t*)0x7fff001fed93 = t535;
    *(uint8_t*)0x7fff001fed92 = t536;
    *(uint8_t*)0x7fff001fed91 = t537;
    *(uint64_t*)0x7fff001fed90 = v4424;

    // 0x1813f83e2: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t538;
    *(uint8_t*)0x7fff001fed9e = t539;
    *(uint8_t*)0x7fff001fed9d = t540;
    *(uint8_t*)0x7fff001fed9c = t541;
    *(uint8_t*)0x7fff001fed9b = t542;
    *(uint8_t*)0x7fff001fed9a = t543;
    *(uint8_t*)0x7fff001fed99 = t544;
    *(uint64_t*)0x7fff001fed98 = v4464;

    // 0x1813f83fe: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4501;

    // 0x1813f8419: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t545;
    *(uint8_t*)0x7fff001fed86 = t546;
    *(uint8_t*)0x7fff001fed85 = t547;
    *(uint8_t*)0x7fff001fed84 = t548;
    *(uint8_t*)0x7fff001fed83 = t549;
    *(uint8_t*)0x7fff001fed82 = t550;
    *(uint8_t*)0x7fff001fed81 = t551;
    *(uint64_t*)0x7fff001fed80 = v3068;

    // 0x1813f8456: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t552;
    *(uint8_t*)0x7fff001feda6 = t553;
    *(uint8_t*)0x7fff001feda5 = t554;
    *(uint8_t*)0x7fff001feda4 = t555;
    *(uint8_t*)0x7fff001feda3 = t556;
    *(uint8_t*)0x7fff001feda2 = t557;
    *(uint8_t*)0x7fff001feda1 = t558;
    *(uint64_t*)0x7fff001feda0 = v4614;

    // 0x1813f847b: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x1813f848c: movzx ecx, dl
    *(bytes<0>*)<sym> = t559;
    *(bytes<0>*)<sym> = t560;

    // 0x1813f848f: and edi, ecx
    *(bytes<0>*)<sym> = t561;

    // 0x1813f8491: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t562;
    *(uint8_t*)0x7fff001fee1e = t563;
    *(uint8_t*)0x7fff001fee1d = t564;
    *(uint8_t*)0x7fff001fee1c = t565;
    *(uint8_t*)0x7fff001fee1b = t566;
    *(uint8_t*)0x7fff001fee1a = t567;
    *(uint8_t*)0x7fff001fee19 = t568;
    *(uint64_t*)0x7fff001fee18 = v4690;

    // 0x1813f84c2: cmp r14, rax
    *(bytes<0>*)<sym> = 0x28d3393841820d46;

    // 0x1813f85b3: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = 0x3;

    // 0x1813f8604: and esi, edi
    *(bytes<0>*)<sym> = t569;

    // 0x1813f8610: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t570;
    *(uint8_t*)0x7fff001fed6e = t571;
    *(uint8_t*)0x7fff001fed6d = t572;
    *(uint8_t*)0x7fff001fed6c = t573;
    *(uint8_t*)0x7fff001fed6b = t574;
    *(uint8_t*)0x7fff001fed6a = t575;
    *(uint8_t*)0x7fff001fed69 = t576;
    *(uint64_t*)0x7fff001fed68 = v5148;

    // 0x1813f8647: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t577;
    *(uint8_t*)0x7fff001fedce = t578;
    *(uint8_t*)0x7fff001fedcd = t579;
    *(uint8_t*)0x7fff001fedcc = t580;
    *(uint8_t*)0x7fff001fedcb = t581;
    *(uint8_t*)0x7fff001fedca = t582;
    *(uint8_t*)0x7fff001fedc9 = t583;
    *(uint64_t*)0x7fff001fedc8 = v5130;

    // 0x1813f8652: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t584;
    *(uint8_t*)0x7fff001fed76 = t585;
    *(uint8_t*)0x7fff001fed75 = t586;
    *(uint8_t*)0x7fff001fed74 = t587;
    *(uint8_t*)0x7fff001fed73 = t588;
    *(uint8_t*)0x7fff001fed72 = t589;
    *(uint8_t*)0x7fff001fed71 = t590;
    *(uint64_t*)0x7fff001fed70 = v5249;

    // 0x1813f866c: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t591;
    *(uint8_t*)0x7fff001fee0e = t592;
    *(uint8_t*)0x7fff001fee0d = t593;
    *(uint8_t*)0x7fff001fee0c = t594;
    *(uint8_t*)0x7fff001fee0b = t595;
    *(uint8_t*)0x7fff001fee0a = t596;
    *(uint8_t*)0x7fff001fee09 = t597;
    *(uint64_t*)0x7fff001fee08 = v5282;

    // 0x1813f8674: mov edx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t598;

    // 0x1813f8683: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t599;
    *(uint8_t*)0x7fff001fee26 = t600;
    *(uint8_t*)0x7fff001fee25 = t601;
    *(uint8_t*)0x7fff001fee24 = t602;
    *(uint8_t*)0x7fff001fee23 = t603;
    *(uint8_t*)0x7fff001fee22 = t604;
    *(uint8_t*)0x7fff001fee21 = t605;
    *(uint64_t*)0x7fff001fee20 = v5331;

    // 0x1813f868a: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5047;

    // 0x1813f8698: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t606;
    *(uint8_t*)0x7fff001fed7e = t607;
    *(uint8_t*)0x7fff001fed7d = t608;
    *(uint8_t*)0x7fff001fed7c = t609;
    *(uint8_t*)0x7fff001fed7b = t610;
    *(uint8_t*)0x7fff001fed7a = t611;
    *(uint8_t*)0x7fff001fed79 = t612;
    *(uint64_t*)0x7fff001fed78 = v5366;

    // 0x1813f86a4: mov r15d, r13d
    *(bytes<0>*)<sym> = t613;

    // 0x1813f86a7: and r15d, edx
    *(bytes<0>*)<sym> = t614;

    // 0x1813f86b0: mov eax, r13d
    *(bytes<0>*)<sym> = t613;

    // 0x1813f86b3: and eax, r12d
    *(bytes<0>*)<sym> = t615;

    // 0x1813f86b6: add eax, eax
    *(bytes<0>*)<sym> = t616;

    // 0x1813f86b8: add r12d, r13d
    *(bytes<0>*)<sym> = t617;

    // 0x1813f86bb: and r12d, edx
    *(bytes<0>*)<sym> = t618;

    // 0x1813f86be: neg eax
    *(bytes<0>*)<sym> = t619;

    // 0x1813f86c0: add eax, r13d
    *(bytes<0>*)<sym> = t620;

    // 0x1813f86c3: add eax, 0x125c7b
    *(bytes<0>*)<sym> = t621;

    // 0x1813f86c8: and eax, edx
    *(bytes<0>*)<sym> = t622;

    // 0x1813f86d1: mov esi, ecx
    *(bytes<0>*)<sym> = t623;

    // 0x1813f86d3: and esi, edx
    *(bytes<0>*)<sym> = t624;

    // 0x1813f86dc: and r10d, 0x12ee2e
    *(bytes<0>*)<sym> = t625;

    // 0x1813f86e6: cmp eax, r12d
    *(bytes<0>*)<sym> = t626;

    // 0x1813f86ed: cmp r12d, r15d
    *(bytes<0>*)<sym> = t627;

    // 0x1813f86f0: adc ecx, 0x97717
    *(bytes<0>*)<sym> = t628;

    // 0x1813f86f8: sub edi, r10d
    *(bytes<0>*)<sym> = t629;

    // 0x1813f86fb: sub edi, r14d
    *(bytes<0>*)<sym> = t630;

    // 0x1813f8708: and r15d, edx
    *(bytes<0>*)<sym> = t631;

    // 0x1813f870b: and ecx, edx
    *(bytes<0>*)<sym> = t632;

    // 0x1813f8718: and r13d, 0x3f40c
    *(bytes<0>*)<sym> = t633;

    // 0x1813f8721: or r10d, r14d
    *(bytes<0>*)<sym> = t634;

    // 0x1813f8728: and edi, r14d
    *(bytes<0>*)<sym> = t635;

    // 0x1813f872e: cmp r15d, ecx
    *(bytes<0>*)<sym> = t636;

    // 0x1813f8735: or r8d, edi
    *(bytes<0>*)<sym> = t637;

    // 0x1813f8738: or r8d, r13d
    *(bytes<0>*)<sym> = t638;

    // 0x1813f873b: cmp ecx, esi
    *(bytes<0>*)<sym> = t639;

    // 0x1813f873d: adc edx, 0
    *(bytes<0>*)<sym> = t640;

    // 0x1813f8740: sub edx, r8d
    *(bytes<0>*)<sym> = t641;

    // 0x1813f8750: add edx, 0x3fa06
    *(bytes<0>*)<sym> = t642;

    // 0x1813f87c1: movzx ebx, sil
    *(bytes<0>*)<sym> = t643;
    *(bytes<0>*)<sym> = t644;

    // 0x1813f87cc: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t645;
    *(uint8_t*)0x7fff001fee06 = t646;
    *(uint8_t*)0x7fff001fee05 = t647;
    *(uint8_t*)0x7fff001fee04 = t648;
    *(uint8_t*)0x7fff001fee03 = t649;
    *(uint8_t*)0x7fff001fee02 = t650;
    *(uint8_t*)0x7fff001fee01 = t651;
    *(uint64_t*)0x7fff001fee00 = v5827;

    // 0x1813f87de: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t652;
    *(uint8_t*)0x7fff001fedee = t653;
    *(uint8_t*)0x7fff001feded = t654;
    *(uint8_t*)0x7fff001fedec = t655;
    *(uint8_t*)0x7fff001fedeb = t656;
    *(uint8_t*)0x7fff001fedea = t657;
    *(uint8_t*)0x7fff001fede9 = t658;
    *(uint64_t*)0x7fff001fede8 = v5859;

    // 0x1813f880c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t659;
    *(uint8_t*)0x7fff001fede6 = t660;
    *(uint8_t*)0x7fff001fede5 = t661;
    *(uint8_t*)0x7fff001fede4 = t662;
    *(uint8_t*)0x7fff001fede3 = t663;
    *(uint8_t*)0x7fff001fede2 = t664;
    *(uint8_t*)0x7fff001fede1 = t665;
    *(uint64_t*)0x7fff001fede0 = v5938;

    // 0x1813f8896: lea r8d, [rax + rdi]
    *(bytes<0>*)<sym> = t666;

    // 0x1813f88a9: mov edi, r9d
    *(bytes<0>*)<sym> = t667;

    // 0x1813f88ac: and edi, 0x3fffff
    *(bytes<0>*)<sym> = t668;

    // 0x1813f88d5: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t669;
    *(uint8_t*)0x7fff001fedf6 = t670;
    *(uint8_t*)0x7fff001fedf5 = t671;
    *(uint8_t*)0x7fff001fedf4 = t672;
    *(uint8_t*)0x7fff001fedf3 = t673;
    *(uint8_t*)0x7fff001fedf2 = t674;
    *(uint8_t*)0x7fff001fedf1 = t675;
    *(uint64_t*)0x7fff001fedf0 = v6199;

    // 0x1813f88e0: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t676;
    *(uint8_t*)0x7fff001fee16 = t677;
    *(uint8_t*)0x7fff001fee15 = t678;
    *(uint8_t*)0x7fff001fee14 = t679;
    *(uint8_t*)0x7fff001fee13 = t680;
    *(uint8_t*)0x7fff001fee12 = t681;
    *(uint8_t*)0x7fff001fee11 = t682;
    *(uint64_t*)0x7fff001fee10 = v6220;

    // 0x1813f88ea: and edx, r13d
    *(bytes<0>*)<sym> = t683;

    // 0x1813f88ed: and ebx, r13d
    *(bytes<0>*)<sym> = t683;

    // 0x1813f88f4: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813f88fe: cmp edx, eax
    *(bytes<0>*)<sym> = v6237;

    // 0x1813f8900: adc esi, r8d
    *(bytes<0>*)<sym> = t684;

    // 0x1813f8903: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813f8953: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t685;
    *(uint8_t*)0x7fff001fedfe = t686;
    *(uint8_t*)0x7fff001fedfd = t687;
    *(uint8_t*)0x7fff001fedfc = t688;
    *(uint8_t*)0x7fff001fedfb = t689;
    *(uint8_t*)0x7fff001fedfa = t690;
    *(uint8_t*)0x7fff001fedf9 = t691;
    *(uint64_t*)0x7fff001fedf8 = v6394;

    // 0x1813f8960: and r15d, 0xfffc0
    *(bytes<0>*)<sym> = t692;

    // 0x1813f897a: mov r14d, r11d
    *(bytes<0>*)<sym> = t693;

    // 0x1813f897d: and r14d, r13d
    *(bytes<0>*)<sym> = t694;

    // 0x1813f8985: mov edx, r11d
    *(bytes<0>*)<sym> = t693;

    // 0x1813f8988: and edx, eax
    *(bytes<0>*)<sym> = t695;

    // 0x1813f898a: add edx, edx
    *(bytes<0>*)<sym> = t696;

    // 0x1813f898c: add eax, r11d
    *(bytes<0>*)<sym> = t697;

    // 0x1813f898f: and eax, r13d
    *(bytes<0>*)<sym> = t698;

    // 0x1813f8992: neg edx
    *(bytes<0>*)<sym> = t699;

    // 0x1813f8994: add edx, r11d
    *(bytes<0>*)<sym> = t700;

    // 0x1813f8997: add edx, 0x128493
    *(bytes<0>*)<sym> = t701;

    // 0x1813f899d: and edx, r13d
    *(bytes<0>*)<sym> = t702;

    // 0x1813f89a7: mov r10d, r8d
    *(bytes<0>*)<sym> = t703;

    // 0x1813f89aa: and r10d, r13d
    *(bytes<0>*)<sym> = t704;

    // 0x1813f89ad: mov dword ptr [rbp - 0x18], r10d
    *(uint8_t*)0x7fff001fee1b = t705;
    *(uint8_t*)0x7fff001fee1a = t706;
    *(uint8_t*)0x7fff001fee19 = t707;
    *(uint32_t*)0x7fff001fee18 = v6550;

    // 0x1813f89b5: and r11d, 0x1de7fc
    *(bytes<0>*)<sym> = t708;

    // 0x1813f89bf: cmp edx, eax
    *(bytes<0>*)<sym> = t709;

    // 0x1813f89c5: cmp eax, r14d
    *(bytes<0>*)<sym> = t710;

    // 0x1813f89c8: adc r8d, 0xef3fe
    *(bytes<0>*)<sym> = t711;

    // 0x1813f89d2: sub eax, r11d
    *(bytes<0>*)<sym> = t712;

    // 0x1813f89d5: sub eax, r10d
    *(bytes<0>*)<sym> = t713;

    // 0x1813f89e2: and r14d, r13d
    *(bytes<0>*)<sym> = t714;

    // 0x1813f89e5: and r8d, r13d
    *(bytes<0>*)<sym> = t715;

    // 0x1813f89e8: shr r15d, 6
    *(bytes<0>*)<sym> = t716;

    // 0x1813f89ec: imul eax, r15d, 0x552011
    *(bytes<0>*)<sym> = t717;

    // 0x1813f89f3: imul r9d, r9d, 0x1fff1d2
    *(bytes<0>*)<sym> = t718;

    // 0x1813f89fa: add r9d, eax
    *(bytes<0>*)<sym> = t719;

    // 0x1813f89fd: imul eax, edi, 0x1f00334
    *(bytes<0>*)<sym> = t720;

    // 0x1813f8a03: add eax, r9d
    *(bytes<0>*)<sym> = t721;

    // 0x1813f8a0a: add ecx, eax
    *(bytes<0>*)<sym> = t722;

    // 0x1813f8a10: add esi, ecx
    *(bytes<0>*)<sym> = t723;

    // 0x1813f8a1b: cmp qword ptr [rbp - 0x38], r12
    *(bytes<0>*)<sym> = t724;

    // 0x1813f8a23: cmp rbx, r12
    *(bytes<0>*)<sym> = t725;

    // 0x1813f8a26: adc edi, esi
    *(bytes<0>*)<sym> = t726;

    // 0x1813f8a2e: shl edi, 7
    *(bytes<0>*)<sym> = t727;

    // 0x1813f8a31: or ebx, edi
    *(bytes<0>*)<sym> = t728;

    // 0x1813f8a33: shl ecx, 6
    *(bytes<0>*)<sym> = t729;

    // 0x1813f8a36: and ebx, 0x82bf2
    *(bytes<0>*)<sym> = t730;

    // 0x1813f8a3e: cmp r14d, r8d
    *(bytes<0>*)<sym> = t731;

    // 0x1813f8a45: or r11d, r10d
    *(bytes<0>*)<sym> = t732;

    // 0x1813f8a48: neg r11d
    *(bytes<0>*)<sym> = t733;

    // 0x1813f8a4d: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = t734;

    // 0x1813f8a58: and edi, r10d
    *(bytes<0>*)<sym> = t735;

    // 0x1813f8a5b: or edi, esi
    *(bytes<0>*)<sym> = t736;

    // 0x1813f8a5d: or edi, ebx
    *(bytes<0>*)<sym> = t737;

    // 0x1813f8a5f: or eax, ecx
    *(bytes<0>*)<sym> = t738;

    // 0x1813f8a61: cmp r8d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t739;

    // 0x1813f8a65: adc eax, 0
    *(bytes<0>*)<sym> = t740;

    // 0x1813f8a68: sub eax, edi
    *(bytes<0>*)<sym> = t741;

    // 0x1813f8a77: add eax, 0x415f9
    *(bytes<0>*)<sym> = t742;

    // 0x1813f8ac3: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x8;

    // 0x1813f8ad5: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813f8ae5: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t743;
    *(uint8_t*)0x7fff001fee46 = t744;
    *(uint8_t*)0x7fff001fee45 = t745;
    *(uint8_t*)0x7fff001fee44 = t746;
    *(uint8_t*)0x7fff001fee43 = t747;
    *(uint8_t*)0x7fff001fee42 = t748;
    *(uint8_t*)0x7fff001fee41 = t749;
    *(uint64_t*)0x7fff001fee40 = v7106;

    // 0x1813f8af0: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t750;
    *(uint8_t*)0x7fff001feebe = t751;
    *(uint8_t*)0x7fff001feebd = t752;
    *(uint8_t*)0x7fff001feebc = t753;
    *(uint8_t*)0x7fff001feebb = t754;
    *(uint8_t*)0x7fff001feeba = t755;
    *(uint8_t*)0x7fff001feeb9 = t756;
    *(uint64_t*)0x7fff001feeb8 = v7119;

    // 0x1813f8af9: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t757;
    *(uint8_t*)0x7fff001feec6 = t758;
    *(uint8_t*)0x7fff001feec5 = t759;
    *(uint8_t*)0x7fff001feec4 = t760;
    *(uint8_t*)0x7fff001feec3 = t761;
    *(uint8_t*)0x7fff001feec2 = t762;
    *(uint8_t*)0x7fff001feec1 = t763;
    *(uint64_t*)0x7fff001feec0 = v7132;

    // 0x1813f8b05: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t764;
    *(uint8_t*)0x7fff001feee6 = t765;
    *(uint8_t*)0x7fff001feee5 = t766;
    *(uint8_t*)0x7fff001feee4 = t767;
    *(uint8_t*)0x7fff001feee3 = t768;
    *(uint8_t*)0x7fff001feee2 = t769;
    *(uint8_t*)0x7fff001feee1 = t770;
    *(uint64_t*)0x7fff001feee0 = v7145;

    // 0x1813f8b11: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t771;
    *(uint8_t*)0x7fff001feefe = t772;
    *(uint8_t*)0x7fff001feefd = t773;
    *(uint8_t*)0x7fff001feefc = t774;
    *(uint8_t*)0x7fff001feefb = t775;
    *(uint8_t*)0x7fff001feefa = t776;
    *(uint8_t*)0x7fff001feef9 = t777;
    *(uint64_t*)0x7fff001feef8 = v7158;

    // 0x1813f8b1d: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t778;
    *(uint8_t*)0x7fff001fef66 = t779;
    *(uint8_t*)0x7fff001fef65 = t780;
    *(uint8_t*)0x7fff001fef64 = t781;
    *(uint8_t*)0x7fff001fef63 = t782;
    *(uint8_t*)0x7fff001fef62 = t783;
    *(uint8_t*)0x7fff001fef61 = t784;
    *(uint64_t*)0x7fff001fef60 = v7171;

    // 0x1813f8b25: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t785;
    *(uint8_t*)0x7fff001fefb6 = t786;
    *(uint8_t*)0x7fff001fefb5 = t787;
    *(uint8_t*)0x7fff001fefb4 = t788;
    *(uint8_t*)0x7fff001fefb3 = t789;
    *(uint8_t*)0x7fff001fefb2 = t790;
    *(uint8_t*)0x7fff001fefb1 = t791;
    *(uint64_t*)0x7fff001fefb0 = v6978;

    // 0x1813f8b32: mov qword ptr [r12 + 0x178], r9
    *(uint8_t*)0x7fff001fefbf = t792;
    *(uint8_t*)0x7fff001fefbe = t793;
    *(uint8_t*)0x7fff001fefbd = t794;
    *(uint8_t*)0x7fff001fefbc = t795;
    *(uint8_t*)0x7fff001fefbb = t796;
    *(uint8_t*)0x7fff001fefba = t797;
    *(uint8_t*)0x7fff001fefb9 = t798;
    *(uint64_t*)0x7fff001fefb8 = v7002;

    // 0x1813f8bb7: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t799;
    *(uint8_t*)0x7fff001fefde = t800;
    *(uint8_t*)0x7fff001fefdd = t801;
    *(uint8_t*)0x7fff001fefdc = t802;
    *(uint8_t*)0x7fff001fefdb = t803;
    *(uint8_t*)0x7fff001fefda = t804;
    *(uint8_t*)0x7fff001fefd9 = t805;
    *(uint64_t*)0x7fff001fefd8 = v7333;

    // 0x1813f8bf7: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t806;
    *(uint8_t*)0x7fff001fefe6 = t807;
    *(uint8_t*)0x7fff001fefe5 = t808;
    *(uint8_t*)0x7fff001fefe4 = t809;
    *(uint8_t*)0x7fff001fefe3 = t810;
    *(uint8_t*)0x7fff001fefe2 = t811;
    *(uint8_t*)0x7fff001fefe1 = t812;
    *(uint64_t*)0x7fff001fefe0 = v7398;

    // 0x1803d17c2: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x17;
    *(uint64_t*)0x7fff001fee38 = 0x1803d17c7;

    // 0x1803d17cf: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x17;
    *(uint64_t*)0x7fff001feff8 = 0x1803d17d1;

    // 0x415f93bcff928493: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t813;
    *(uint8_t*)0x415f93bcff928493 = t813;

    // 0x415f93bcff928495: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t814;
    *(uint8_t*)0x415f93bcff928493 = t814;

    // 0x415f93bcff928497: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t815;
    *(uint8_t*)0x415f93bcff928493 = t815;

    // 0x415f93bcff928499: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t816;
    *(uint8_t*)0x415f93bcff928493 = t816;

    // 0x415f93bcff92849b: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t817;
    *(uint8_t*)0x415f93bcff928493 = t817;

    // 0x415f93bcff92849d: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t818;
    *(uint8_t*)0x415f93bcff928493 = t818;

    // 0x415f93bcff92849f: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t819;
    *(uint8_t*)0x415f93bcff928493 = t819;

    // 0x415f93bcff9284a1: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t820;
    *(uint8_t*)0x415f93bcff928493 = t820;

    // 0x415f93bcff9284a3: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t821;
    *(uint8_t*)0x415f93bcff928493 = t821;

    // 0x415f93bcff9284a5: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t822;
    *(uint8_t*)0x415f93bcff928493 = t822;

    // 0x415f93bcff9284a7: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t823;
    *(uint8_t*)0x415f93bcff928493 = t823;

    // 0x415f93bcff9284a9: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t824;
    *(uint8_t*)0x415f93bcff928493 = t824;

    // 0x415f93bcff9284ab: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t825;
    *(uint8_t*)0x415f93bcff928493 = t825;

    // 0x415f93bcff9284ad: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t826;
    *(uint8_t*)0x415f93bcff928493 = t826;

    // 0x415f93bcff9284af: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t827;
    *(uint8_t*)0x415f93bcff928493 = t827;

    // 0x415f93bcff9284b1: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t828;
    *(uint8_t*)0x415f93bcff928493 = t828;

    // 0x415f93bcff9284b3: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t829;
    *(uint8_t*)0x415f93bcff928493 = t829;

    // 0x415f93bcff9284b5: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t830;
    *(uint8_t*)0x415f93bcff928493 = t830;

    // 0x415f93bcff9284b7: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t831;
    *(uint8_t*)0x415f93bcff928493 = t831;

    // 0x415f93bcff9284b9: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t832;
    *(uint8_t*)0x415f93bcff928493 = t832;

    // 0x415f93bcff9284bb: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t833;
    *(uint8_t*)0x415f93bcff928493 = t833;

    // 0x415f93bcff9284bd: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t834;
    *(uint8_t*)0x415f93bcff928493 = t834;

    // 0x415f93bcff9284bf: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t835;
    *(uint8_t*)0x415f93bcff928493 = t835;

    // 0x415f93bcff9284c1: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t836;
    *(uint8_t*)0x415f93bcff928493 = t836;

    // 0x415f93bcff9284c3: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t837;
    *(uint8_t*)0x415f93bcff928493 = t837;

    // 0x415f93bcff9284c5: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t838;
    *(uint8_t*)0x415f93bcff928493 = t838;

    // 0x415f93bcff9284c7: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t839;
    *(uint8_t*)0x415f93bcff928493 = t839;

    // 0x415f93bcff9284c9: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t840;
    *(uint8_t*)0x415f93bcff928493 = t840;

    // 0x415f93bcff9284cb: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t841;
    *(uint8_t*)0x415f93bcff928493 = t841;

    // 0x415f93bcff9284cd: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t842;
    *(uint8_t*)0x415f93bcff928493 = t842;

    // 0x415f93bcff9284cf: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t843;
    *(uint8_t*)0x415f93bcff928493 = t843;

    // 0x415f93bcff9284d1: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t844;
    *(uint8_t*)0x415f93bcff928493 = t844;

    // 0x415f93bcff9284d3: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t845;
    *(uint8_t*)0x415f93bcff928493 = t845;

    // 0x415f93bcff9284d5: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t846;
    *(uint8_t*)0x415f93bcff928493 = t846;

    // 0x415f93bcff9284d7: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t847;
    *(uint8_t*)0x415f93bcff928493 = t847;

    // 0x415f93bcff9284d9: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t848;
    *(uint8_t*)0x415f93bcff928493 = t848;

    // 0x415f93bcff9284db: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t849;
    *(uint8_t*)0x415f93bcff928493 = t849;

    // 0x415f93bcff9284dd: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t850;
    *(uint8_t*)0x415f93bcff928493 = t850;

    // 0x415f93bcff9284df: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t851;
    *(uint8_t*)0x415f93bcff928493 = t851;

    // 0x415f93bcff9284e1: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t852;
    *(uint8_t*)0x415f93bcff928493 = t852;

    // 0x415f93bcff9284e3: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t853;
    *(uint8_t*)0x415f93bcff928493 = t853;

    // 0x415f93bcff9284e5: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t854;
    *(uint8_t*)0x415f93bcff928493 = t854;

    // 0x415f93bcff9284e7: add byte ptr [rax], al
    *(uint8_t*)0x415f93bcff928493 = t855;
    *(uint8_t*)0x415f93bcff928493 = t855;
```
