# Devirtualized pseudocode — chain driver_1403a528c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a528c` |
| seed | `0x120770e17fdb06e` |
| insns_emulated | `2834` |
| expected_insns | `848` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd36bd25bbf053510` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 834 |
| raw mem_writes | 4845 |
| stmts after lifting | 1969 |
| constant-only writes before fold | 967 |
| constant-only writes after fold  | 967 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 429 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.89 |

## Final register state (meta.final_regs)

```
   rax = 0xe076a2a09d959d27
   rcx = 0xe78726cf4b92eb44
   rdx = 0xd36bd25bbf05263e
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xd36bd25bbf053512
```

## CSE common sub-expressions

```
    t1 = (v3269 ^ v3267)
    t2 = (v3271 * v3267)
    t3 = (v3282 >> 0x3c)
    t4 = (v3291 >> 0x20)
    t5 = (v3293 >> (zext<64>(extract<7:0>(v3284)) & 0x3f))
    t6 = (v3300 ^ v3278)
    t7 = (v3326 * v3267)
    t8 = (v3339 ^ v3337)
    t9 = (v3341 * v3337)
   t10 = (v3352 >> 0x3c)
   t11 = (v3361 >> 0x20)
   t12 = (v3363 >> (zext<64>(extract<7:0>(v3354)) & 0x3f))
   t13 = (v3370 ^ v3348)
   t14 = (v3377 * v3337)
   t15 = (v3384 ^ v3333)
   t16 = (v3395 + v3388)
   t17 = (v3407 ^ v3405)
   t18 = (v3409 * v3405)
   t19 = (v3420 >> 0x3c)
   t20 = (v3429 >> 0x20)
   t21 = (v3431 >> (zext<64>(extract<7:0>(v3422)) & 0x3f))
   t22 = (v3438 ^ v3416)
   t23 = (v3445 * v3405)
   t24 = (v3452 ^ v3333)
   t25 = (v3465 ^ v3463)
   t26 = (v3467 * v3463)
   t27 = (v3478 >> 0x3c)
   t28 = (v3487 >> 0x20)
   t29 = (v3489 >> (zext<64>(extract<7:0>(v3480)) & 0x3f))
   t30 = (v3503 ^ v3456)
   t31 = (v3496 ^ v3474)
   t32 = (v3512 * v3463)
   t33 = (v3519 ^ v3333)
   t34 = (v3530 ^ v3523)
   t35 = (v3532 | v3505)
   t36 = concat(0x0, ((v3551 == 1) ? 0x1 : 0x0))
   t37 = (v2790 ^ v3555)
   t38 = (v3557 * v3555)
   t39 = (v3568 >> 0x3c)
   t40 = (v3577 >> 0x20)
   t41 = (v3579 >> (zext<64>(extract<7:0>(v3570)) & 0x3f))
   t42 = (v3586 ^ v3564)
   t43 = (v3593 * v3555)
   t44 = (v3600 ^ v3333)
   t45 = concat(0x0, ((v3626 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3676)
   t47 = (v3397 * v3684)
   t48 = (v3855 - v3842)
   t49 = (v3878 + v3842)
   t50 = (v4054 - v4061)
   t51 = (v4077 + v4069)
   t52 = (v4091 ^ v4089)
   t53 = (v4093 * v4089)
   t54 = (v4104 >> 0x3c)
   t55 = (v4113 >> 0x20)
   t56 = (v4115 >> (zext<64>(extract<7:0>(v4106)) & 0x3f))
   t57 = (v4122 ^ v4100)
   t58 = (v4141 * v4089)
   t59 = (v4154 ^ v4152)
   t60 = (v4156 * v4152)
   t61 = (v4167 >> 0x3c)
   t62 = (v4176 >> 0x20)
   t63 = (v4178 >> (zext<64>(extract<7:0>(v4169)) & 0x3f))
   t64 = (v4185 ^ v4163)
   t65 = (v4192 * v4152)
   t66 = (v4148 ^ v4199)
   t67 = (v4212 ^ v4210)
   t68 = (v4214 * v4210)
   t69 = (v4225 >> 0x3c)
   t70 = (v4234 >> 0x20)
   t71 = (v4236 >> (zext<64>(extract<7:0>(v4227)) & 0x3f))
   t72 = (v4250 ^ v4203)
   t73 = (v4243 ^ v4221)
   t74 = (v4272 * v4210)
   t75 = (v4279 ^ v4199)
   t76 = (v4292 ^ v4290)
   t77 = (v4294 * v4290)
   t78 = (v4305 >> 0x3c)
   t79 = (v4314 >> 0x20)
   t80 = (v4316 >> (zext<64>(extract<7:0>(v4307)) & 0x3f))
   t81 = (v4330 ^ v4283)
   t82 = (v4323 ^ v4301)
   t83 = (v4352 * v4290)
   t84 = (v4359 ^ v4199)
   t85 = (v4370 ^ v4363)
   t86 = (v4429 - v4133)
   t87 = (v4456 | v4259)
   t88 = (v4458 | v4379)
   t89 = concat(0x0, ((v4477 == 1) ? 0x1 : 0x0))
   t90 = (v4485 ^ v4483)
   t91 = (v4487 * v4483)
   t92 = (v4498 >> 0x3c)
   t93 = (v4507 >> 0x20)
   t94 = (v4509 >> (zext<64>(extract<7:0>(v4500)) & 0x3f))
   t95 = (v4516 ^ v4494)
   t96 = (v4543 * v4483)
   t97 = (v4550 ^ v4199)
   t98 = (v4554 - v4133)
   t99 = (v4581 ^ v4579)
  t100 = (v4583 * v4579)
  t101 = (v4594 >> 0x3c)
  t102 = (v4603 >> 0x20)
  t103 = (v4605 >> (zext<64>(extract<7:0>(v4596)) & 0x3f))
  t104 = (v4619 + v4569)
  t105 = (v4612 ^ v4590)
  t106 = (v4629 * v4579)
  t107 = (v4642 ^ v4640)
  t108 = (v4646 * v4640)
  t109 = (v4657 >> 0x3c)
  t110 = (v4666 >> 0x20)
  t111 = (v4668 >> (zext<64>(extract<7:0>(v4659)) & 0x3f))
  t112 = (v4675 ^ v4653)
  t113 = (v4682 * v4640)
  t114 = (v4689 ^ v4636)
  t115 = (v4700 ^ v4693)
  t116 = (v4711 ^ v4709)
  t117 = (v4713 * v4709)
  t118 = (v4724 >> 0x3c)
  t119 = (v4733 >> 0x20)
  t120 = (v4735 >> (zext<64>(extract<7:0>(v4726)) & 0x3f))
  t121 = (v4742 ^ v4720)
  t122 = (v4749 * v4709)
  t123 = (v4756 ^ v4636)
  t124 = (v4767 ^ v4760)
  t125 = (v4801 - v4793)
  t126 = (v4769 | v4702)
  t127 = concat(extract<63:8>(v4702), ((v4833 == 1) ? 0x1 : 0x0))
  t128 = (v4841 ^ v4837)
  t129 = (v4856 * v4837)
  t130 = (v4867 >> 0x3c)
  t131 = (v4876 >> 0x20)
  t132 = (v4878 >> (zext<64>(extract<7:0>(v4869)) & 0x3f))
  t133 = concat(extract<63:8>(v4702), 0x0)
  t134 = (v4885 ^ v4863)
  t135 = (v4899 * v4837)
  t136 = (v4906 ^ v4636)
  t137 = concat(0x0, ((v4925 == 1) ? 0x1 : 0x0))
  t138 = (v4843 ^ v4942)
  t139 = (v4944 * v4942)
  t140 = (v4955 >> 0x3c)
  t141 = (v4964 >> 0x20)
  t142 = (v4966 >> (zext<64>(extract<7:0>(v4957)) & 0x3f))
  t143 = (v4973 ^ v4951)
  t144 = (v4980 * v4942)
  t145 = (v4987 ^ v4636)
  t146 = (v5009 - v4133)
  t147 = (v5043 + v5035)
  t148 = (v4793 + v5053)
  t149 = (v5082 + v5074)
  t150 = (v5115 - v5117)
  t151 = (v5140 * v5130)
  t152 = (v5117 + v5142)
  t153 = (v5146 - v5150)
  t154 = (v5142 + v5168)
  t155 = (v5130 - v5172)
  t156 = (v5208 - v5150)
  t157 = (v5229 - v5150)
  t158 = (v5150 + v5168)
  t159 = (v5221 - v5168)
  t160 = (v5231 + v5190)
  t161 = (v5255 - v5168)
  t162 = (v5327 + v5351)
  t163 = (v5419 - v5421)
  t164 = (v5500 + v5421)
  t165 = zext<?>(v5525)
  t166 = zext<?>(v5528)
  t167 = zext<?>(v5536)
  t168 = zext<?>(v5539)
  t169 = zext<?>(v5547)
  t170 = zext<?>(v5556)
  t171 = zext<?>(v5559)
  t172 = zext<?>(v5567)
  t173 = zext<?>(v5576)
  t174 = zext<?>(v5585)
  t175 = zext<?>(v5594)
  t176 = (v5602 >> 0x1e)
  t177 = zext<?>(v5611)
  t178 = zext<?>(v5614)
  t179 = (v5622 >> 0x1d)
  t180 = zext<?>(v5631)
  t181 = concat(0x0, (((~(v5648) & ~(v5652)) == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v5664)
  t183 = zext<?>(v5675)
  t184 = zext<?>(v5684)
  t185 = (v5685 << 0x1e)
  t186 = (v5595 | v5695)
  t187 = zext<?>(v5709)
  t188 = zext<?>(v5717)
  t189 = (v4087 >> 0x3c)
  t190 = concat(extract<63:8>(v5725), (extract<7:0>(v5725) + zext<?>(v5734)))
  t191 = zext<?>(v5748)
  t192 = zext<?>(v5757)
  t193 = concat(0x3fffff, ((v5771 == 1) ? 0x1 : 0x0))
  t194 = concat(0x0, ((((~(v5648) & ~(v5652)) == 1) ? 0x1 : 0x0) & ((v5771 == 1) ? 0x1 : 0x0)))
  t195 = concat(0x3fffff, (((~(v5784) & ~(v5788)) == 1) ? 0x1 : 0x0))
  t196 = concat(0x3fffff, ((((~(v5784) & ~(v5788)) == 1) ? 0x1 : 0x0) | ((((~(v5648) & ~(v5652)) == 1) ? 0x1 : 0x0) & ((v5771 == 1) ? 0x1 : 0x0))))
  t197 = (v5799 & v5702)
  t198 = concat(extract<63:8>(v5725), ((extract<7:0>(v5725) + zext<?>(v5734)) - ((((~(v5784) & ~(v5788)) == 1) ? 0x1 : 0x0) | ((((~(v5648) & ~(v5652)) == 1) ? 0x1 : 0x0) & ((v5771 == 1) ? 0x1 : 0x0)))))
  t199 = zext<?>(v5817)
  t200 = (v5818 << 0x3c)
  t201 = (v5801 | v5820)
  t202 = (v5834 | v5166)
  t203 = (v5886 & v5882)
  t204 = (v5906 >> 0x1b)
  t205 = (v5910 & v5882)
  t206 = (v6042 >> 0x36)
  t207 = (v6057 - v5827)
  t208 = (v6078 * v6070)
  t209 = (v6080 + v5827)
  t210 = (v6344 | v4332)
  t211 = (v6346 | v4252)
  t212 = concat(0x0, ((v6420 == 0) ? 0x1 : 0x0))
  t213 = concat(0x0, (((v6420 == 0) ? 0x1 : 0x0) | 0x1))
  t214 = concat(0x0, ((((v6420 == 0) ? 0x1 : 0x0) | 0x1) & 0x43))
  t215 = zext<?>(v6504)
  t216 = (v6507 * v6383)
  t217 = (v6547 - v6539)
  t218 = (v6557 + v6549)
  t219 = (v6573 + v6567)
  t220 = (v6225 - v6676)
  t221 = (v6686 * v6688)
  t222 = (v6070 - v6690)
  t223 = (v6690 + v6676)
  t224 = (v6710 + v6706)
  t225 = (v6690 + v6706)
  t226 = (v6678 - v6720)
  t227 = (v6694 - v6742)
  t228 = (v6720 + v6676)
  t229 = (v6337 - v6770)
  t230 = (v6857 + v4991)
  t231 = (v6893 * v6688)
  t232 = (v6899 + v6895)
  t233 = (v6895 - v6909)
  t234 = (v6921 + v6913)
  t235 = (v6688 * v6935)
  t236 = (v6935 + v6941)
  t237 = (v6969 + v6961)
  t238 = (v6991 + v6983)
  t239 = (v6937 + v3222)
  t240 = (v7005 + v6909)
  t241 = (v7053 + v7045)
  t242 = (v7055 + v5096)
  t243 = (v7211 * v7209)
  t244 = (v7217 >> 0x20)
  t245 = (v7226 >> 0x3c)
  t246 = (v7219 >> (zext<64>(extract<7:0>(v7228)) & 0x3f))
  t247 = (v7235 ^ v7213)
  t248 = (v7242 * v7209)
  t249 = (v7249 ^ v7153)
  t250 = concat(extract<63:8>(v7147), 0x0)
  t251 = (v7264 * v7253)
  t252 = (v7270 ^ v7153)
  t253 = (v7272 ^ v7266)
  t254 = (v7286 * v7253)
  t255 = (v7292 - v7288)
  t256 = extract<63:56>(v2048)
  t257 = extract<55:48>(v2048)
  t258 = extract<47:40>(v2048)
  t259 = extract<39:32>(v2048)
  t260 = extract<31:24>(v2048)
  t261 = extract<23:16>(v2048)
  t262 = extract<15:8>(v2048)
  t263 = extract<63:56>(v2050)
  t264 = extract<55:48>(v2050)
  t265 = extract<47:40>(v2050)
  t266 = extract<39:32>(v2050)
  t267 = extract<31:24>(v2050)
  t268 = extract<23:16>(v2050)
  t269 = extract<15:8>(v2050)
  t270 = extract<63:56>(v2054)
  t271 = extract<55:48>(v2054)
  t272 = extract<47:40>(v2054)
  t273 = extract<39:32>(v2054)
  t274 = extract<31:24>(v2054)
  t275 = extract<23:16>(v2054)
  t276 = extract<15:8>(v2054)
  t277 = extract<63:56>(v2058)
  t278 = extract<55:48>(v2058)
  t279 = extract<47:40>(v2058)
  t280 = extract<39:32>(v2058)
  t281 = extract<31:24>(v2058)
  t282 = extract<23:16>(v2058)
  t283 = extract<15:8>(v2058)
  t284 = extract<63:56>(v2056)
  t285 = extract<55:48>(v2056)
  t286 = extract<47:40>(v2056)
  t287 = extract<39:32>(v2056)
  t288 = extract<31:24>(v2056)
  t289 = extract<23:16>(v2056)
  t290 = extract<15:8>(v2056)
  t291 = extract<63:56>(v2051)
  t292 = extract<55:48>(v2051)
  t293 = extract<47:40>(v2051)
  t294 = extract<39:32>(v2051)
  t295 = extract<31:24>(v2051)
  t296 = extract<23:16>(v2051)
  t297 = extract<15:8>(v2051)
  t298 = extract<63:56>(v2053)
  t299 = extract<55:48>(v2053)
  t300 = extract<47:40>(v2053)
  t301 = extract<39:32>(v2053)
  t302 = extract<31:24>(v2053)
  t303 = extract<23:16>(v2053)
  t304 = extract<15:8>(v2053)
  t305 = extract<63:56>(v2055)
  t306 = extract<55:48>(v2055)
  t307 = extract<47:40>(v2055)
  t308 = extract<39:32>(v2055)
  t309 = extract<31:24>(v2055)
  t310 = extract<23:16>(v2055)
  t311 = extract<15:8>(v2055)
  t312 = extract<63:56>(v2057)
  t313 = extract<55:48>(v2057)
  t314 = extract<47:40>(v2057)
  t315 = extract<39:32>(v2057)
  t316 = extract<31:24>(v2057)
  t317 = extract<23:16>(v2057)
  t318 = extract<15:8>(v2057)
  t319 = extract<63:56>(v2403)
  t320 = extract<55:48>(v2403)
  t321 = extract<47:40>(v2403)
  t322 = extract<39:32>(v2403)
  t323 = extract<31:24>(v2403)
  t324 = extract<23:16>(v2403)
  t325 = extract<15:8>(v2403)
  t326 = extract<63:56>(v2059)
  t327 = extract<55:48>(v2059)
  t328 = extract<47:40>(v2059)
  t329 = extract<39:32>(v2059)
  t330 = extract<31:24>(v2059)
  t331 = extract<23:16>(v2059)
  t332 = extract<15:8>(v2059)
  t333 = extract<63:56>(v2049)
  t334 = extract<55:48>(v2049)
  t335 = extract<47:40>(v2049)
  t336 = extract<39:32>(v2049)
  t337 = extract<31:24>(v2049)
  t338 = extract<23:16>(v2049)
  t339 = extract<15:8>(v2049)
  t340 = (v3604 - v3611)
  t341 = (extract<31:0>(v3630) & extract<31:0>(v3553))
  t342 = extract<63:56>(v3677)
  t343 = extract<55:48>(v3677)
  t344 = extract<47:40>(v3677)
  t345 = extract<39:32>(v3677)
  t346 = extract<31:24>(v3676)
  t347 = extract<23:16>(v3676)
  t348 = extract<15:8>(v3676)
  t349 = extract<63:56>(v4252)
  t350 = extract<55:48>(v4252)
  t351 = extract<47:40>(v4252)
  t352 = extract<39:32>(v4252)
  t353 = extract<31:24>(v4252)
  t354 = extract<23:16>(v4252)
  t355 = extract<15:8>(v4252)
  t356 = extract<63:56>(v4332)
  t357 = extract<55:48>(v4332)
  t358 = extract<47:40>(v4332)
  t359 = extract<39:32>(v4332)
  t360 = extract<31:24>(v4332)
  t361 = extract<23:16>(v4332)
  t362 = extract<15:8>(v4332)
  t363 = extract<63:56>(v4372)
  t364 = extract<55:48>(v4372)
  t365 = extract<47:40>(v4372)
  t366 = extract<39:32>(v4372)
  t367 = extract<31:24>(v4372)
  t368 = extract<23:16>(v4372)
  t369 = extract<15:8>(v4372)
  t370 = extract<63:56>(v4644)
  t371 = extract<55:48>(v4644)
  t372 = extract<47:40>(v4644)
  t373 = extract<39:32>(v4644)
  t374 = extract<31:24>(v4644)
  t375 = extract<23:16>(v4644)
  t376 = extract<15:8>(v4644)
  t377 = (v4910 - v4917)
  t378 = extract<63:56>(v4991)
  t379 = extract<55:48>(v4991)
  t380 = extract<47:40>(v4991)
  t381 = extract<39:32>(v4991)
  t382 = extract<31:24>(v4991)
  t383 = extract<23:16>(v4991)
  t384 = extract<15:8>(v4991)
  t385 = extract<63:56>(v5096)
  t386 = extract<55:48>(v5096)
  t387 = extract<47:40>(v5096)
  t388 = extract<39:32>(v5096)
  t389 = extract<31:24>(v5096)
  t390 = extract<23:16>(v5096)
  t391 = extract<15:8>(v5096)
  t392 = extract<63:56>(v5117)
  t393 = extract<55:48>(v5117)
  t394 = extract<47:40>(v5117)
  t395 = extract<39:32>(v5117)
  t396 = extract<31:24>(v5117)
  t397 = extract<23:16>(v5117)
  t398 = extract<15:8>(v5117)
  t399 = extract<63:56>(v5208)
  t400 = extract<55:48>(v5208)
  t401 = extract<47:40>(v5208)
  t402 = extract<39:32>(v5208)
  t403 = extract<31:24>(v5208)
  t404 = extract<23:16>(v5208)
  t405 = extract<15:8>(v5208)
  t406 = extract<63:56>(v5389)
  t407 = extract<55:48>(v5389)
  t408 = extract<47:40>(v5389)
  t409 = extract<39:32>(v5389)
  t410 = extract<31:24>(v5389)
  t411 = extract<23:16>(v5389)
  t412 = extract<15:8>(v5389)
  t413 = extract<63:56>(v5504)
  t414 = extract<55:48>(v5504)
  t415 = extract<47:40>(v5504)
  t416 = extract<39:32>(v5504)
  t417 = extract<31:24>(v5504)
  t418 = extract<23:16>(v5504)
  t419 = extract<15:8>(v5504)
  t420 = extract<31:0>(v4087)
  t421 = (v5525 & 0x3fffffff)
  t422 = (v5536 & 0x1476089e)
  t423 = (v5539 + v5539)
  t424 = extract<31:0>((0x3476089e + v4087))
  t425 = (v5556 & 0x3fffffff)
  t426 = -(v5547)
  t427 = (v5567 + extract<31:0>(v4087))
  t428 = (v5576 + 0x3476089e)
  t429 = (v5585 & 0x3fffffff)
  t430 = extract<31:0>(v5604)
  t431 = (v5611 & 0x3fffffff)
  t432 = (extract<31:0>(v5624) & 0x3bacc7fd)
  t433 = (v5594 - v5559)
  t434 = (v5559 - v5528)
  t435 = ((extract<31:0>(v5604) + 0x1dd663fe) + zext<?>(v5658))
  t436 = (v5664 - v5631)
  t437 = (v5675 - extract<31:0>(v5654))
  t438 = (v5684 & 0x3fffffff)
  t439 = (v5664 & 0x3fffffff)
  t440 = (v5717 - v5614)
  t441 = (v5631 + extract<31:0>(v5654))
  t442 = -(v5748)
  t443 = (v5757 & 0x3fffffff)
  t444 = (v5709 - v5717)
  t445 = ((extract<7:0>(v5725) + zext<?>(v5734)) - ((((~(v5784) & ~(v5788)) == 1) ? 0x1 : 0x0) | ((((~(v5648) & ~(v5652)) == 1) ? 0x1 : 0x0) & ((v5771 == 1) ? 0x1 : 0x0))))
  t446 = zext<?>(v5816)
  t447 = extract<63:56>(v5864)
  t448 = extract<55:48>(v5864)
  t449 = extract<47:40>(v5864)
  t450 = extract<39:32>(v5864)
  t451 = extract<31:24>(v5864)
  t452 = extract<23:16>(v5864)
  t453 = extract<15:8>(v5864)
  t454 = extract<63:56>(v5827)
  t455 = extract<55:48>(v5827)
  t456 = extract<47:40>(v5827)
  t457 = extract<39:32>(v5827)
  t458 = extract<31:24>(v5827)
  t459 = extract<23:16>(v5827)
  t460 = extract<15:8>(v5827)
  t461 = extract<63:56>(v6084)
  t462 = extract<55:48>(v6084)
  t463 = extract<47:40>(v6084)
  t464 = extract<39:32>(v6084)
  t465 = extract<31:24>(v6084)
  t466 = extract<23:16>(v6084)
  t467 = extract<15:8>(v6084)
  t468 = extract<63:56>(v6422)
  t469 = extract<55:48>(v6422)
  t470 = extract<47:40>(v6422)
  t471 = extract<39:32>(v6422)
  t472 = extract<31:24>(v6422)
  t473 = extract<23:16>(v6422)
  t474 = extract<15:8>(v6422)
  t475 = extract<63:56>(v6435)
  t476 = extract<55:48>(v6435)
  t477 = extract<47:40>(v6435)
  t478 = extract<39:32>(v6435)
  t479 = extract<31:24>(v6435)
  t480 = extract<23:16>(v6435)
  t481 = extract<15:8>(v6435)
  t482 = extract<63:56>(v6448)
  t483 = extract<55:48>(v6448)
  t484 = extract<47:40>(v6448)
  t485 = extract<39:32>(v6448)
  t486 = extract<31:24>(v6448)
  t487 = extract<23:16>(v6448)
  t488 = extract<15:8>(v6448)
  t489 = extract<63:56>(v6461)
  t490 = extract<55:48>(v6461)
  t491 = extract<47:40>(v6461)
  t492 = extract<39:32>(v6461)
  t493 = extract<31:24>(v6461)
  t494 = extract<23:16>(v6461)
  t495 = extract<15:8>(v6461)
  t496 = ((((v6420 == 0) ? 0x1 : 0x0) | 0x1) & 0x43)
  t497 = zext<?>(v6503)
  t498 = extract<63:56>(v6518)
  t499 = extract<55:48>(v6518)
  t500 = extract<47:40>(v6518)
  t501 = extract<39:32>(v6518)
  t502 = extract<31:24>(v6518)
  t503 = extract<23:16>(v6518)
  t504 = extract<15:8>(v6518)
  t505 = extract<63:56>(v6581)
  t506 = extract<55:48>(v6581)
  t507 = extract<47:40>(v6581)
  t508 = extract<39:32>(v6581)
  t509 = extract<31:24>(v6581)
  t510 = extract<23:16>(v6581)
  t511 = extract<15:8>(v6581)
  t512 = extract<63:56>(v6836)
  t513 = extract<55:48>(v6836)
  t514 = extract<47:40>(v6836)
  t515 = extract<39:32>(v6836)
  t516 = extract<31:24>(v6836)
  t517 = extract<23:16>(v6836)
  t518 = extract<15:8>(v6836)
  t519 = extract<63:56>(v6865)
  t520 = extract<55:48>(v6865)
  t521 = extract<47:40>(v6865)
  t522 = extract<39:32>(v6865)
  t523 = extract<31:24>(v6865)
  t524 = extract<23:16>(v6865)
  t525 = extract<15:8>(v6865)
  t526 = extract<63:56>(v7117)
  t527 = extract<55:48>(v7117)
  t528 = extract<47:40>(v7117)
  t529 = extract<39:32>(v7117)
  t530 = extract<31:24>(v7117)
  t531 = extract<23:16>(v7117)
  t532 = extract<15:8>(v7117)
  t533 = extract<63:56>(v7147)
  t534 = extract<55:48>(v7147)
  t535 = extract<47:40>(v7147)
  t536 = extract<39:32>(v7147)
  t537 = extract<31:24>(v7147)
  t538 = extract<23:16>(v7147)
  t539 = extract<15:8>(v7147)
  t540 = extract<7:0>(v7288)
  t541 = (0x2 * extract<7:0>(v7288))
  t542 = (0x3 * extract<7:0>(v7288))
  t543 = (0x4 * extract<7:0>(v7288))
  t544 = (0x5 * extract<7:0>(v7288))
  t545 = (0x6 * extract<7:0>(v7288))
  t546 = (0x7 * extract<7:0>(v7288))
  t547 = (0x8 * extract<7:0>(v7288))
  t548 = (0x9 * extract<7:0>(v7288))
  t549 = (0xa * extract<7:0>(v7288))
  t550 = (0xb * extract<7:0>(v7288))
  t551 = (0xc * extract<7:0>(v7288))
  t552 = (0xd * extract<7:0>(v7288))
  t553 = (0xe * extract<7:0>(v7288))
  t554 = (0xf * extract<7:0>(v7288))
  t555 = (0x10 * extract<7:0>(v7288))
  t556 = (0x11 * extract<7:0>(v7288))
  t557 = (0x12 * extract<7:0>(v7288))
  t558 = (0x13 * extract<7:0>(v7288))
  t559 = (0x14 * extract<7:0>(v7288))
  t560 = (0x15 * extract<7:0>(v7288))
  t561 = (0x16 * extract<7:0>(v7288))
  t562 = (0x17 * extract<7:0>(v7288))
  t563 = (0x18 * extract<7:0>(v7288))
  t564 = (0x19 * extract<7:0>(v7288))
  t565 = (0x1a * extract<7:0>(v7288))
  t566 = (0x1b * extract<7:0>(v7288))
  t567 = (0x1c * extract<7:0>(v7288))
  t568 = (0x1d * extract<7:0>(v7288))
  t569 = (0x1e * extract<7:0>(v7288))
  t570 = (0x1f * extract<7:0>(v7288))
  t571 = (0x20 * extract<7:0>(v7288))
  t572 = (0x21 * extract<7:0>(v7288))
  t573 = (0x22 * extract<7:0>(v7288))
  t574 = (0x23 * extract<7:0>(v7288))
  t575 = (0x24 * extract<7:0>(v7288))
  t576 = (0x25 * extract<7:0>(v7288))
  t577 = (0x26 * extract<7:0>(v7288))
  t578 = (0x27 * extract<7:0>(v7288))
  t579 = (0x28 * extract<7:0>(v7288))
  t580 = (0x29 * extract<7:0>(v7288))
  t581 = (0x2a * extract<7:0>(v7288))
  t582 = (0x2b * extract<7:0>(v7288))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141eb3ab1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a6e107: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x140a6e10c: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x140a6e14d: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140a6e177: imul r10, rdx
    r10 = v2884;

    // 0x140a6e1c3: mov r11, rax
    r11 = v2927;

    // 0x140a6e1f1: mov r14, rax
    r14 = v3017;

    // 0x140a6e201: mov rax, rbx
    rax = v2792;

    // 0x140a6e207: sub rdi, rcx
    rdi = v3032;

    // 0x140a6e223: add r10, rcx
    r10 = v3073;

    // 0x140a6e226: add r10, r8
    r10 = v3081;

    // 0x140a6e25b: imul rcx, rdx
    rcx = v3136;

    // 0x140a6e293: sub r8, rdi
    r8 = v3196;

    // 0x140a6e2a3: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140a6e2ba: add rcx, rdi
    rcx = v3239;

    // 0x140a6e2ca: mov rbx, rdi
    rbx = v3257;

    // 0x140a6e2d7: mov r10, rsi
    r10 = v2790;

    // 0x140a6e2da: xor r10, rdi
    r10 = t1;

    // 0x140a6e2dd: imul r10, rdi
    r10 = t2;

    // 0x140a6e2e1: mov rcx, r10
    rcx = v3278;

    // 0x140a6e2e4: shr rcx, 0x3c
    rcx = t3;

    // 0x140a6e2e8: mov r8, r10
    r8 = v3278;

    // 0x140a6e2eb: shr r8, 0x20
    r8 = t4;

    // 0x140a6e2ef: shr r8, cl
    r8 = t5;

    // 0x140a6e2f2: add rbx, r9
    rbx = v3265;

    // 0x140a6e2fd: xor r8, r10
    r8 = t6;

    // 0x140a6e300: imul r8, rdi
    r8 = t7;

    // 0x140a6e30e: mov r9, rsi
    r9 = v2790;

    // 0x140a6e311: xor r9, rdi
    r9 = t8;

    // 0x140a6e314: imul r9, rdi
    r9 = t9;

    // 0x140a6e318: mov rcx, r9
    rcx = v3348;

    // 0x140a6e31b: shr rcx, 0x3c
    rcx = t10;

    // 0x140a6e31f: mov r10, r9
    r10 = v3348;

    // 0x140a6e322: shr r10, 0x20
    r10 = t11;

    // 0x140a6e326: shr r10, cl
    r10 = t12;

    // 0x140a6e329: xor r10, r9
    r10 = t13;

    // 0x140a6e32c: imul r10, rdi
    r10 = t14;

    // 0x140a6e330: xor r10, r8
    r10 = t15;

    // 0x140a6e33d: add rdi, r10
    rdi = t16;

    // 0x140a6e34a: mov r10, rsi
    r10 = v2790;

    // 0x140a6e34d: xor r10, r9
    r10 = t17;

    // 0x140a6e350: imul r10, r9
    r10 = t18;

    // 0x140a6e354: mov rcx, r10
    rcx = v3416;

    // 0x140a6e357: shr rcx, 0x3c
    rcx = t19;

    // 0x140a6e35b: mov rbx, r10
    rbx = v3416;

    // 0x140a6e35e: shr rbx, 0x20
    rbx = t20;

    // 0x140a6e362: shr rbx, cl
    rbx = t21;

    // 0x140a6e365: xor rbx, r10
    rbx = t22;

    // 0x140a6e368: imul rbx, r9
    rbx = t23;

    // 0x140a6e36c: xor rbx, r8
    rbx = t24;

    // 0x140a6e379: mov r10, rsi
    r10 = v2790;

    // 0x140a6e37c: xor r10, r9
    r10 = t25;

    // 0x140a6e37f: imul r10, r9
    r10 = t26;

    // 0x140a6e383: mov rcx, r10
    rcx = v3474;

    // 0x140a6e386: shr rcx, 0x3c
    rcx = t27;

    // 0x140a6e38a: mov r15, r10
    r15 = v3474;

    // 0x140a6e38d: shr r15, 0x20
    r15 = t28;

    // 0x140a6e391: shr r15, cl
    r15 = t29;

    // 0x140a6e39e: xor rcx, rbx
    rcx = t30;

    // 0x140a6e3a1: xor r15, r10
    r15 = t31;

    // 0x140a6e3a4: imul r15, r9
    r15 = t32;

    // 0x140a6e3a8: xor r15, r8
    r15 = t33;

    // 0x140a6e3b5: xor r9, r15
    r9 = t34;

    // 0x140a6e3ba: or r9, rcx
    r9 = t35;

    // 0x140a6e3bd: sete bl
    rbx = t36;

    // 0x140a6e3ca: xor rsi, r9
    rsi = t37;

    // 0x140a6e3cd: imul rsi, r9
    rsi = t38;

    // 0x140a6e3d1: mov rcx, rsi
    rcx = v3564;

    // 0x140a6e3d4: shr rcx, 0x3c
    rcx = t39;

    // 0x140a6e3d8: mov r10, rsi
    r10 = v3564;

    // 0x140a6e3db: shr r10, 0x20
    r10 = t40;

    // 0x140a6e3df: shr r10, cl
    r10 = t41;

    // 0x140a6e3e2: xor r10, rsi
    r10 = t42;

    // 0x140a6e3e5: imul r10, r9
    r10 = t43;

    // 0x140a6e3e9: xor r10, r8
    r10 = t44;

    // 0x140a6e3fb: sete sil
    rsi = t45;

    // 0x140a6e3ff: mov r10, rsi
    r10 = v3628;

    // 0x140a6e402: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140a6e414: mov r9, rcx
    r9 = v3632;

    // 0x140a6e417: mov r13, rcx
    r13 = v3632;

    // 0x140a6e41a: xor r9, rsi
    r9 = v3634;

    // 0x140a6e421: mov rcx, r9
    rcx = v3647;

    // 0x140a6e428: mov r8, r9
    r8 = v3647;

    // 0x140a6e432: and r10d, ebx
    r10 = t46;

    // 0x140a6e435: mov r14, r10
    r14 = v3677;

    // 0x140a6e444: mov r9, r13
    r9 = v3638;

    // 0x140a6e451: xor r9, r10
    r9 = v3710;

    // 0x140a6e458: mov rcx, r9
    rcx = v3719;

    // 0x140a6e45f: mov rsi, r9
    rsi = v3719;

    // 0x140a6e480: mov r8, r13
    r8 = v3638;

    // 0x140a6e48d: xor r8, r10
    r8 = v3777;

    // 0x140a6e494: mov rcx, r8
    rcx = v3786;

    // 0x140a6e49b: mov rbx, r8
    rbx = v3786;

    // 0x140a6e4bc: imul rdi, r14
    rdi = t47;

    // 0x140a6e4ce: sub r8, rdi
    r8 = t48;

    // 0x140a6e4da: imul r8, r10
    r8 = v3857;

    // 0x140a6e4e6: mov rdx, r13
    rdx = v3638;

    // 0x140a6e4f8: xor rdx, r9
    rdx = v3911;

    // 0x140a6e4ff: mov rcx, rdx
    rcx = v3920;

    // 0x140a6e506: mov r10, rdx
    r10 = v3920;

    // 0x140a6e534: mov rbx, rdx
    rbx = v3983;

    // 0x140a6e53c: mov rdx, r13
    rdx = v3638;

    // 0x140a6e549: xor rdx, r9
    rdx = v4005;

    // 0x140a6e550: mov rcx, rdx
    rcx = v4014;

    // 0x140a6e557: mov r10, rdx
    r10 = v4014;

    // 0x140a6e55e: shr r10, cl
    r10 = v4029;

    // 0x140a6e56b: add r8, rdi
    r8 = t49;

    // 0x140a6e56e: sub r10, r8
    r10 = t50;

    // 0x140a6e57b: add rsi, r10
    rsi = t51;

    // 0x140a6e57e: mov rbp, qword ptr [r12 + 0x88]
    rbp = v2058;

    // 0x140a6e590: mov r10, rbp
    r10 = v4087;

    // 0x140a6e593: xor r10, r9
    r10 = t52;

    // 0x140a6e596: imul r10, r9
    r10 = t53;

    // 0x140a6e59a: mov rcx, r10
    rcx = v4100;

    // 0x140a6e59d: shr rcx, 0x3c
    rcx = t54;

    // 0x140a6e5a1: mov rdi, r10
    rdi = v4100;

    // 0x140a6e5a4: shr rdi, 0x20
    rdi = t55;

    // 0x140a6e5a8: shr rdi, cl
    rdi = t56;

    // 0x140a6e5af: add rsi, r8
    rsi = v4061;

    // 0x140a6e5b2: xor rdi, r10
    rdi = t57;

    // 0x140a6e5b5: imul rdi, r9
    rdi = t58;

    // 0x140a6e5c3: mov r9, rbp
    r9 = v4087;

    // 0x140a6e5c6: xor r9, r8
    r9 = t59;

    // 0x140a6e5c9: imul r9, r8
    r9 = t60;

    // 0x140a6e5cd: mov rcx, r9
    rcx = v4163;

    // 0x140a6e5d0: shr rcx, 0x3c
    rcx = t61;

    // 0x140a6e5d4: mov r10, r9
    r10 = v4163;

    // 0x140a6e5d7: shr r10, 0x20
    r10 = t62;

    // 0x140a6e5db: shr r10, cl
    r10 = t63;

    // 0x140a6e5de: xor r10, r9
    r10 = t64;

    // 0x140a6e5e1: imul r10, r8
    r10 = t65;

    // 0x140a6e5e5: xor rdi, r10
    rdi = t66;

    // 0x140a6e5f2: mov rbx, rbp
    rbx = v4087;

    // 0x140a6e5f5: xor rbx, r9
    rbx = t67;

    // 0x140a6e5f8: imul rbx, r9
    rbx = t68;

    // 0x140a6e5fc: mov rcx, rbx
    rcx = v4221;

    // 0x140a6e5ff: shr rcx, 0x3c
    rcx = t69;

    // 0x140a6e603: mov r8, rbx
    r8 = v4221;

    // 0x140a6e606: shr r8, 0x20
    r8 = t70;

    // 0x140a6e60a: shr r8, cl
    r8 = t71;

    // 0x140a6e617: xor rcx, rdi
    rcx = t72;

    // 0x140a6e61a: mov r15, rcx
    r15 = v4252;

    // 0x140a6e625: xor r8, rbx
    r8 = t73;

    // 0x140a6e628: imul r8, r9
    r8 = t74;

    // 0x140a6e62c: xor r8, r10
    r8 = t75;

    // 0x140a6e639: mov r9, rbp
    r9 = v4087;

    // 0x140a6e63c: xor r9, rdi
    r9 = t76;

    // 0x140a6e63f: imul r9, rdi
    r9 = t77;

    // 0x140a6e643: mov rcx, r9
    rcx = v4301;

    // 0x140a6e646: shr rcx, 0x3c
    rcx = t78;

    // 0x140a6e64a: mov rbx, r9
    rbx = v4301;

    // 0x140a6e64d: shr rbx, 0x20
    rbx = t79;

    // 0x140a6e651: shr rbx, cl
    rbx = t80;

    // 0x140a6e65e: xor rcx, r8
    rcx = t81;

    // 0x140a6e661: mov r8, rcx
    r8 = v4332;

    // 0x140a6e66c: xor rbx, r9
    rbx = t82;

    // 0x140a6e66f: imul rbx, rdi
    rbx = t83;

    // 0x140a6e673: xor rbx, r10
    rbx = t84;

    // 0x140a6e680: xor rcx, rbx
    rcx = t85;

    // 0x140a6e683: mov r9, rcx
    r9 = v4372;

    // 0x140a6e697: mov rdx, r11
    rdx = v2968;

    // 0x140a6e69e: mov r11, rax
    r11 = v3030;

    // 0x140a6e6b0: sub rdi, rsi
    rdi = t86;

    // 0x140a6e6bf: mov rcx, r8
    rcx = v4339;

    // 0x140a6e6c2: or rcx, r15
    rcx = t87;

    // 0x140a6e6c8: or rcx, r9
    rcx = t88;

    // 0x140a6e6cb: sete r8b
    r8 = t89;

    // 0x140a6e6cf: mov r15, r8
    r15 = v4479;

    // 0x140a6e6dc: mov rbx, rbp
    rbx = v4087;

    // 0x140a6e6df: xor rbx, r9
    rbx = t90;

    // 0x140a6e6e2: imul rbx, r9
    rbx = t91;

    // 0x140a6e6e6: mov rcx, rbx
    rcx = v4494;

    // 0x140a6e6e9: shr rcx, 0x3c
    rcx = t92;

    // 0x140a6e6ed: mov r8, rbx
    r8 = v4494;

    // 0x140a6e6f0: shr r8, 0x20
    r8 = t93;

    // 0x140a6e6f4: shr r8, cl
    r8 = t94;

    // 0x140a6e6fa: mov r14, r15
    r14 = v4523;

    // 0x140a6e702: xor r8, rbx
    r8 = t95;

    // 0x140a6e705: imul r8, r9
    r8 = t96;

    // 0x140a6e709: xor r8, r10
    r8 = t97;

    // 0x140a6e70c: sub r8, rsi
    r8 = t98;

    // 0x140a6e70f: sub r8, rdi
    r8 = v4561;

    // 0x140a6e712: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140a6e724: mov rbx, rax
    rbx = v4577;

    // 0x140a6e727: xor rbx, r9
    rbx = t99;

    // 0x140a6e72a: imul rbx, r9
    rbx = t100;

    // 0x140a6e72e: mov rcx, rbx
    rcx = v4590;

    // 0x140a6e731: shr rcx, 0x3c
    rcx = t101;

    // 0x140a6e735: mov r10, rbx
    r10 = v4590;

    // 0x140a6e738: shr r10, 0x20
    r10 = t102;

    // 0x140a6e73c: shr r10, cl
    r10 = t103;

    // 0x140a6e749: add rdx, r8
    rdx = t104;

    // 0x140a6e74c: xor r10, rbx
    r10 = t105;

    // 0x140a6e74f: imul r10, r9
    r10 = t106;

    // 0x140a6e75d: mov r9, rax
    r9 = v4577;

    // 0x140a6e760: mov r13, rax
    r13 = v4577;

    // 0x140a6e763: xor r9, r8
    r9 = t107;

    // 0x140a6e766: imul r9, r8
    r9 = t108;

    // 0x140a6e76a: mov rcx, r9
    rcx = v4653;

    // 0x140a6e76d: shr rcx, 0x3c
    rcx = t109;

    // 0x140a6e771: mov r15, r9
    r15 = v4653;

    // 0x140a6e774: shr r15, 0x20
    r15 = t110;

    // 0x140a6e778: shr r15, cl
    r15 = t111;

    // 0x140a6e77b: xor r15, r9
    r15 = t112;

    // 0x140a6e77e: imul r15, r8
    r15 = t113;

    // 0x140a6e782: xor r15, r10
    r15 = t114;

    // 0x140a6e78f: xor rbx, r15
    rbx = t115;

    // 0x140a6e79c: mov r9, rax
    r9 = v4577;

    // 0x140a6e79f: xor r9, r8
    r9 = t116;

    // 0x140a6e7a2: imul r9, r8
    r9 = t117;

    // 0x140a6e7a6: mov rcx, r9
    rcx = v4720;

    // 0x140a6e7a9: shr rcx, 0x3c
    rcx = t118;

    // 0x140a6e7ad: mov r15, r9
    r15 = v4720;

    // 0x140a6e7b0: shr r15, 0x20
    r15 = t119;

    // 0x140a6e7b4: shr r15, cl
    r15 = t120;

    // 0x140a6e7b7: xor r15, r9
    r15 = t121;

    // 0x140a6e7ba: imul r15, r8
    r15 = t122;

    // 0x140a6e7be: xor r15, r10
    r15 = t123;

    // 0x140a6e7cb: xor rcx, r15
    rcx = t124;

    // 0x140a6e7d5: mov r11, qword ptr [rsp + 0x18]
    r11 = v3019;

    // 0x140a6e7e1: add r9, rsi
    r9 = v4133;

    // 0x140a6e7ee: sub r8, r9
    r8 = t125;

    // 0x140a6e7fe: or rcx, rbx
    rcx = t126;

    // 0x140a6e801: sete bl
    rbx = t127;

    // 0x140a6e80e: mov r14, r12
    r14 = v2673;

    // 0x140a6e811: mov r12, r13
    r12 = v4644;

    // 0x140a6e814: mov rax, r13
    rax = v4644;

    // 0x140a6e81c: xor r12, r15
    r12 = t128;

    // 0x140a6e81f: imul r12, r15
    r12 = t129;

    // 0x140a6e823: mov rcx, r12
    rcx = v4863;

    // 0x140a6e826: shr rcx, 0x3c
    rcx = t130;

    // 0x140a6e82a: mov r13, r12
    r13 = v4863;

    // 0x140a6e82d: shr r13, 0x20
    r13 = t131;

    // 0x140a6e831: shr r13, cl
    r13 = t132;

    // 0x140a6e834: and bl, r11b
    rbx = t133;

    // 0x140a6e837: xor r13, r12
    r13 = t134;

    // 0x140a6e83a: imul r13, r15
    r13 = t135;

    // 0x140a6e83e: xor r13, r10
    r13 = t136;

    // 0x140a6e854: sete r11b
    r11 = t137;

    // 0x140a6e85e: mov r12, r11
    r12 = v4933;

    // 0x140a6e86b: xor rax, r11
    rax = t138;

    // 0x140a6e86e: imul rax, r11
    rax = t139;

    // 0x140a6e872: mov rcx, rax
    rcx = v4951;

    // 0x140a6e875: shr rcx, 0x3c
    rcx = t140;

    // 0x140a6e879: mov r15, rax
    r15 = v4951;

    // 0x140a6e87c: shr r15, 0x20
    r15 = t141;

    // 0x140a6e880: shr r15, cl
    r15 = t142;

    // 0x140a6e883: xor r15, rax
    r15 = t143;

    // 0x140a6e886: imul r15, r11
    r15 = t144;

    // 0x140a6e88a: xor r15, r10
    r15 = t145;

    // 0x140a6e895: mov rcx, r15
    rcx = v4991;

    // 0x140a6e898: sub rcx, rsi
    rcx = t146;

    // 0x140a6e89b: sub rcx, rdi
    rcx = v5011;

    // 0x140a6e89e: sub rcx, rdx
    rcx = v5019;

    // 0x140a6e8a1: sub rcx, r8
    rcx = v5027;

    // 0x140a6e8ae: add rax, rcx
    rax = t147;

    // 0x140a6e8b1: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x140a6e8bc: add r9, rcx
    r9 = t148;

    // 0x140a6e8bf: add r9, r8
    r9 = v5066;

    // 0x140a6e8cc: add rcx, r9
    rcx = t149;

    // 0x140a6e8d3: add rcx, rax
    rcx = v5084;

    // 0x140a6e8db: mov r9, qword ptr [r14 + 8]
    r9 = v2048;

    // 0x140a6e8df: mov rcx, qword ptr [r14 + 0xf8]
    rcx = v2053;

    // 0x140a6e8ee: sub r9, rcx
    r9 = t150;

    // 0x140a6e8f1: mov r13, qword ptr [rsp + 0x40]
    r13 = v3677;

    // 0x140a6e8f6: mov rsi, r13
    rsi = v5138;

    // 0x140a6e8f9: imul rsi, r9
    rsi = t151;

    // 0x140a6e8fd: mov rax, qword ptr [r14 + 0x150]
    rax = v2403;

    // 0x140a6e904: mov r10, r14
    r10 = v4839;

    // 0x140a6e907: add rcx, rsi
    rcx = t152;

    // 0x140a6e90a: sub rax, rcx
    rax = t153;

    // 0x140a6e90d: mov rdx, qword ptr [rsp + 0x48]
    rdx = v3865;

    // 0x140a6e912: imul rax, rdx
    rax = v5158;

    // 0x140a6e916: add rsi, rax
    rsi = t154;

    // 0x140a6e919: sub r9, rsi
    r9 = t155;

    // 0x140a6e933: mov rdi, qword ptr [r14 + 0x120]
    rdi = v2057;

    // 0x140a6e942: sub rdi, rcx
    rdi = t156;

    // 0x140a6e945: mov rsi, qword ptr [rsp + 0x68]
    rsi = v2852;

    // 0x140a6e94a: sub rsi, rcx
    rsi = t157;

    // 0x140a6e94d: add rcx, rax
    rcx = t158;

    // 0x140a6e950: sub rdi, rax
    rdi = t159;

    // 0x140a6e953: add rsi, r8
    rsi = t160;

    // 0x140a6e956: sub rsi, rax
    rsi = t161;

    // 0x140a6e959: mov r14, qword ptr [rsp + 0x38]
    r14 = v3983;

    // 0x140a6e95e: mov rax, r14
    rax = v5271;

    // 0x140a6e965: mov r8, qword ptr [rsp + 0x50]
    r8 = v4523;

    // 0x140a6e96a: or r8, qword ptr [rsp + 0x60]
    r8 = v4439;

    // 0x140a6e974: sub rdi, rax
    rdi = v5247;

    // 0x140a6e97b: sub rsi, rax
    rsi = v5263;

    // 0x140a6e97e: add rax, rdi
    rax = v5307;

    // 0x140a6e981: sub rsi, rdi
    rsi = v5311;

    // 0x140a6e984: add rcx, rax
    rcx = v5239;

    // 0x140a6e987: sub r9, rax
    r9 = v5180;

    // 0x140a6e994: add rsi, rax
    rsi = t162;

    // 0x140a6e997: mov r15, qword ptr [rsp + 0x28]
    r15 = v4811;

    // 0x140a6e9a0: add rcx, rsi
    rcx = v5335;

    // 0x140a6e9a3: sub r9, rsi
    r9 = v5343;

    // 0x140a6e9a6: mov r11, r12
    r11 = v4940;

    // 0x140a6e9ad: add r9, rcx
    r9 = v5367;

    // 0x140a6e9c0: mov rsi, qword ptr [r10 + 0x30]
    rsi = v2050;

    // 0x140a6e9c4: mov rax, qword ptr [r10 + 0x100]
    rax = v2055;

    // 0x140a6e9cb: sub rsi, rax
    rsi = t163;

    // 0x140a6e9e6: mov rdi, qword ptr [rsp + 0x20]
    rdi = v2987;

    // 0x140a6e9eb: or rdi, rcx
    rdi = v5462;

    // 0x140a6e9ee: or rdi, r12
    rdi = v5464;

    // 0x140a6e9fb: imul rsi, rdi
    rsi = v5423;

    // 0x140a6e9ff: add rsi, rax
    rsi = t164;

    // 0x140a6ea0f: mov r9d, ebp
    r9 = t165;

    // 0x140a6ea12: and r9d, ecx
    r9 = t166;

    // 0x140a6ea15: mov eax, ebp
    rax = t167;

    // 0x140a6ea17: and eax, 0x1476089e
    rax = t168;

    // 0x140a6ea1c: add eax, eax
    rax = t169;

    // 0x140a6ea1e: lea r10d, [rbp + 0x3476089e]
    r10 = t170;

    // 0x140a6ea25: and r10d, ecx
    r10 = t171;

    // 0x140a6ea28: neg eax
    rax = t172;

    // 0x140a6ea2a: add eax, ebp
    rax = t173;

    // 0x140a6ea2c: add eax, 0x3476089e
    rax = t174;

    // 0x140a6ea31: and eax, ecx
    rax = t175;

    // 0x140a6ea33: mov rsi, rbp
    rsi = v4087;

    // 0x140a6ea36: shr rsi, 0x1e
    rsi = t176;

    // 0x140a6ea3a: mov ebx, esi
    rbx = t177;

    // 0x140a6ea3c: and ebx, ecx
    rbx = t178;

    // 0x140a6ea3e: mov r8, rbp
    r8 = v4087;

    // 0x140a6ea41: shr r8, 0x1d
    r8 = t179;

    // 0x140a6ea45: and r8d, 0x3bacc7fd
    r8 = t180;

    // 0x140a6ea51: seta dil
    rdi = t181;

    // 0x140a6ea58: adc esi, 0x1dd663fe
    rsi = t182;

    // 0x140a6ea5e: mov r9d, esi
    r9 = t182;

    // 0x140a6ea61: sub r9d, r8d
    r9 = t183;

    // 0x140a6ea64: sub r9d, edi
    r9 = t184;

    // 0x140a6ea67: mov r10d, r9d
    r10 = t184;

    // 0x140a6ea6a: shl r9, 0x1e
    r9 = t185;

    // 0x140a6ea6e: or rax, r9
    rax = t186;

    // 0x140a6ea71: and r10d, ecx
    r10 = t187;

    // 0x140a6ea74: and esi, ecx
    rsi = t188;

    // 0x140a6ea76: shr rbp, 0x3c
    rbp = t189;

    // 0x140a6ea7c: adc bpl, 0
    rbp = t190;

    // 0x140a6ea80: add r8d, edi
    r8 = t191;

    // 0x140a6ea83: neg r8d
    r8 = t192;

    // 0x140a6ea8d: sete cl
    rcx = t193;

    // 0x140a6ea90: and dil, cl
    rdi = t194;

    // 0x140a6ea96: seta cl
    rcx = t195;

    // 0x140a6ea99: or cl, dil
    rcx = t196;

    // 0x140a6eaa6: and r12, rax
    r12 = t197;

    // 0x140a6eaa9: sub bpl, cl
    rbp = t198;

    // 0x140a6eaac: movzx eax, bpl
    rax = t199;

    // 0x140a6eab0: shl rax, 0x3c
    rax = t200;

    // 0x140a6eab4: or r12, rax
    r12 = t201;

    // 0x140a6eab7: mov rax, r13
    rax = v5138;

    // 0x140a6eaba: or rax, rdx
    rax = t202;

    // 0x140a6eabd: or rax, r15
    rax = v5836;

    // 0x140a6eac0: or rax, qword ptr [rsp + 0x10]
    rax = v5843;

    // 0x140a6eac5: or r14, r11
    r14 = v5383;

    // 0x140a6eac8: or r14, rax
    r14 = v5850;

    // 0x140a6ead5: mov rdx, qword ptr [rsp + 0x30]
    rdx = v4644;

    // 0x140a6eada: mov r9, rdx
    r9 = v5884;

    // 0x140a6eadd: and r9, rcx
    r9 = t203;

    // 0x140a6eae0: mov rsi, qword ptr [rsp + 0x58]
    rsi = v3638;

    // 0x140a6eae5: mov rax, rsi
    rax = v5895;

    // 0x140a6eaeb: mov r10, rdx
    r10 = v5884;

    // 0x140a6eaee: mov r14, rdx
    r14 = v5884;

    // 0x140a6eaf1: shr r10, 0x1b
    r10 = t204;

    // 0x140a6eaf5: and r10, rcx
    r10 = t205;

    // 0x140a6eaf8: mov rdx, rsi
    rdx = v5895;

    // 0x140a6eb0a: mov rdi, r9
    rdi = v5888;

    // 0x140a6eb11: mov r8, r10
    r8 = v5917;

    // 0x140a6eb18: mov rbx, r8
    rbx = v5959;

    // 0x140a6eb1f: add rbx, r9
    rbx = v5953;

    // 0x140a6eb26: mov rbp, rdi
    rbp = v5980;

    // 0x140a6eb2d: add rbp, rbx
    rbp = v5972;

    // 0x140a6eb3a: add r11, r11
    r11 = v6003;

    // 0x140a6eb47: add r15, rbp
    r15 = v6018;

    // 0x140a6eb4a: mov r13, r15
    r13 = v6020;

    // 0x140a6eb4d: sub r15, r11
    r15 = v6020;

    // 0x140a6eb54: mov rdx, r14
    rdx = v5908;

    // 0x140a6eb57: shr rdx, 0x36
    rdx = t206;

    // 0x140a6eb5e: mov r11, qword ptr [rsp + 0x80]
    r11 = v5148;

    // 0x140a6eb6f: sub r14, r12
    r14 = t207;

    // 0x140a6eb72: mov rax, qword ptr [rsp + 8]
    rax = v5864;

    // 0x140a6eb77: imul rax, r14
    rax = t208;

    // 0x140a6eb7b: add rax, r12
    rax = t209;

    // 0x140a6eb93: mov r12, rbp
    r12 = v5993;

    // 0x140a6eba6: mov rbp, rax
    rbp = v6112;

    // 0x140a6ebcd: mov rdx, qword ptr [r11 + 0x170]
    rdx = v2049;

    // 0x140a6ebde: mov rdi, qword ptr [rsp + 0xf0]
    rdi = v3089;

    // 0x140a6ebe6: mov r8, qword ptr [rsp + 0xe8]
    r8 = v3307;

    // 0x140a6ec29: mov r8, qword ptr [rsp + 0xd0]
    r8 = v4372;

    // 0x140a6ec31: or r8, qword ptr [rsp + 0xd8]
    r8 = t210;

    // 0x140a6ec39: mov rcx, qword ptr [rsp + 0x58]
    rcx = v3638;

    // 0x140a6ec3e: mov rax, rcx
    rax = v6353;

    // 0x140a6ec46: mov r10, qword ptr [rsp + 0x20]
    r10 = v5471;

    // 0x140a6ec4b: imul rax, r10
    rax = v6359;

    // 0x140a6ec52: mov r9, qword ptr [rsp + 0xb8]
    r9 = v5117;

    // 0x140a6ec5a: sub r9, rcx
    r9 = v6381;

    // 0x140a6ec5d: mov r15, qword ptr [rsp + 0x78]
    r15 = v4940;

    // 0x140a6ec62: mov rsi, r15
    rsi = v6391;

    // 0x140a6ec65: mov rdi, qword ptr [rsp + 0x28]
    rdi = v4811;

    // 0x140a6ec6a: or rsi, rdi
    rsi = v6395;

    // 0x140a6ec71: mov r13, qword ptr [rsp + 0x90]
    r13 = v5431;

    // 0x140a6ec7c: or r8, qword ptr [rsp + 0xe0]
    r8 = t211;

    // 0x140a6ec84: mov r8, qword ptr [rsp + 0x18]
    r8 = v5096;

    // 0x140a6ec8c: mov r8, qword ptr [rsp + 0x98]
    r8 = v5389;

    // 0x140a6ec98: mov r8, qword ptr [rsp + 0x88]
    r8 = v5504;

    // 0x140a6eca4: mov r8, qword ptr [rsp + 8]
    r8 = v6084;

    // 0x140a6ecb4: mov r12, r11
    r12 = v6055;

    // 0x140a6ecb7: setne al
    rax = t212;

    // 0x140a6ecba: or al, bl
    rax = t213;

    // 0x140a6ecbc: and al, r13b
    rax = t214;

    // 0x140a6ecbf: movzx eax, al
    rax = t215;

    // 0x140a6ecc2: or rax, rsi
    rax = v6505;

    // 0x140a6ecc5: imul rax, r9
    rax = t216;

    // 0x140a6ecc9: add rax, rcx
    rax = v6514;

    // 0x140a6ecd3: mov rsi, qword ptr [rsp + 0xa8]
    rsi = v5190;

    // 0x140a6ece0: mov r8, qword ptr [rsp + 0xb0]
    r8 = v5208;

    // 0x140a6ece8: sub r8, rsi
    r8 = t217;

    // 0x140a6ecf5: add rax, r8
    rax = t218;

    // 0x140a6ecf8: imul rax, r10
    rax = v6559;

    // 0x140a6ed09: add rsi, rax
    rsi = t219;

    // 0x140a6ed13: mov rax, qword ptr [rsp + 0xf8]
    rax = v2820;

    // 0x140a6ed1b: or rax, qword ptr [rsp + 0xa0]
    rax = v5444;

    // 0x140a6ed23: mov rsi, qword ptr [rsp + 0x30]
    rsi = v4644;

    // 0x140a6ed28: sub rsi, rcx
    rsi = v6609;

    // 0x140a6ed2b: or rax, rdi
    rax = v6395;

    // 0x140a6ed2e: mov rbx, rdi
    rbx = v6395;

    // 0x140a6ed31: mov r10, qword ptr [rsp + 0x38]
    r10 = v3983;

    // 0x140a6ed36: or rax, r10
    rax = v6628;

    // 0x140a6ed39: mov r13, qword ptr [rsp + 0x10]
    r13 = v5281;

    // 0x140a6ed3e: or rax, r13
    rax = v6637;

    // 0x140a6ed41: or rax, r15
    rax = v6391;

    // 0x140a6ed48: add rax, rcx
    rax = v6357;

    // 0x140a6ed52: mov r8, qword ptr [rsp + 0x70]
    r8 = v5827;

    // 0x140a6ed57: sub rdx, r8
    rdx = t220;

    // 0x140a6ed5a: mov rcx, rdx
    rcx = v6678;

    // 0x140a6ed5d: mov r11, qword ptr [rsp + 0x40]
    r11 = v3677;

    // 0x140a6ed62: imul rcx, r11
    rcx = t221;

    // 0x140a6ed66: sub r14, rcx
    r14 = t222;

    // 0x140a6ed69: mov rsi, r14
    rsi = v6694;

    // 0x140a6ed6c: mov r9, qword ptr [rsp + 0x48]
    r9 = v3865;

    // 0x140a6ed71: imul rsi, r9
    rsi = v6702;

    // 0x140a6ed75: lea rax, [rcx + r8]
    rax = t223;

    // 0x140a6ed79: add rax, rsi
    rax = t224;

    // 0x140a6ed7c: add rcx, rsi
    rcx = t225;

    // 0x140a6ed7f: sub rdx, rcx
    rdx = t226;

    // 0x140a6ed82: mov rdi, rdx
    rdi = v6728;

    // 0x140a6ed89: add rsi, rdi
    rsi = v6706;

    // 0x140a6ed8c: sub r14, rsi
    r14 = t227;

    // 0x140a6ed93: add rcx, r8
    rcx = t228;

    // 0x140a6ed96: add rcx, rdi
    rcx = v6762;

    // 0x140a6ed99: sub rbp, rcx
    rbp = t229;

    // 0x140a6eda0: sub rbp, r14
    rbp = v6778;

    // 0x140a6eda3: add rax, rcx
    rax = v6712;

    // 0x140a6eda6: sub rdx, rcx
    rdx = v6728;

    // 0x140a6edad: add rax, rbp
    rax = v6796;

    // 0x140a6edb0: sub rdx, rbp
    rdx = v6804;

    // 0x140a6edb7: add rdx, rax
    rdx = v6816;

    // 0x140a6edd4: add rax, qword ptr [rsp + 0xc8]
    rax = t230;

    // 0x140a6ede4: mov rsi, r10
    rsi = v6628;

    // 0x140a6ede7: or rsi, r9
    rsi = v6704;

    // 0x140a6edf4: imul rdx, r11
    rdx = t231;

    // 0x140a6ee02: add rax, rdx
    rax = t232;

    // 0x140a6ee05: imul rax, rsi
    rax = v6901;

    // 0x140a6ee09: sub rdx, rax
    rdx = t233;

    // 0x140a6ee16: add rsi, rdx
    rsi = t234;

    // 0x140a6ee29: imul r11, rdi
    r11 = t235;

    // 0x140a6ee2d: sub rdx, rsi
    rdx = v6913;

    // 0x140a6ee30: add rdi, rdx
    rdi = t236;

    // 0x140a6ee39: sub rdx, rdi
    rdx = v6941;

    // 0x140a6ee46: add r8, rdx
    r8 = t237;

    // 0x140a6ee4d: sub rdx, r8
    rdx = v6961;

    // 0x140a6ee5a: add r9, rdx
    r9 = t238;

    // 0x140a6ee61: add r11, qword ptr [rsp + 0x100]
    r11 = t239;

    // 0x140a6ee69: add r11, rax
    r11 = t240;

    // 0x140a6ee6c: add r11, rsi
    r11 = v7013;

    // 0x140a6ee6f: add r11, rdi
    r11 = v7021;

    // 0x140a6ee72: add r11, r8
    r11 = v7029;

    // 0x140a6ee75: add r11, r9
    r11 = v7037;

    // 0x140a6ee82: add rax, r11
    rax = t241;

    // 0x140a6ee85: add rax, qword ptr [rsp + 0x18]
    rax = t242;

    // 0x140a6ee91: pop rbp
    rbp = v2057;

    // 0x1404042c8: mov rsp, r12
    rsp = v6485;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6435;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6448;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6461;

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
    rax = v6373;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6518;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6581;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6657;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6836;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fc4a: mov rax, rcx
    rax = v7097;

    // 0x14000fc4d: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000fc57: mov r9, rdx
    r9 = v7153;

    // 0x14000fc5a: imul r9, r8
    r9 = t243;

    // 0x14000fc5e: mov r10, r9
    r10 = v7213;

    // 0x14000fc61: shr r10, 0x20
    r10 = t244;

    // 0x14000fc65: mov rcx, r9
    rcx = v7213;

    // 0x14000fc68: shr rcx, 0x3c
    rcx = t245;

    // 0x14000fc6c: shr r10, cl
    r10 = t246;

    // 0x14000fc6f: xor r10, r9
    r10 = t247;

    // 0x14000fc72: imul r10, r8
    r10 = t248;

    // 0x14000fc76: xor r10, rdx
    r10 = t249;

    // 0x14000fc79: mov bl, byte ptr [rax + 8]
    rbx = t250;

    // 0x14000fc7c: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000fc8f: imul rax, r10
    rax = t251;

    // 0x14000fc9d: xor rcx, rdx
    rcx = t252;

    // 0x14000fca0: xor rcx, rax
    rcx = t253;

    // 0x14000fcad: imul rax, r10
    rax = t254;

    // 0x14000fcb8: sub rdx, rax
    rdx = t255;

    // 0x14000fcbb: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t256;
    *(uint8_t*)0x7fff001fee4e = t257;
    *(uint8_t*)0x7fff001fee4d = t258;
    *(uint8_t*)0x7fff001fee4c = t259;
    *(uint8_t*)0x7fff001fee4b = t260;
    *(uint8_t*)0x7fff001fee4a = t261;
    *(uint8_t*)0x7fff001fee49 = t262;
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
    *(uint8_t*)0x7fff001fee77 = t263;
    *(uint8_t*)0x7fff001fee76 = t264;
    *(uint8_t*)0x7fff001fee75 = t265;
    *(uint8_t*)0x7fff001fee74 = t266;
    *(uint8_t*)0x7fff001fee73 = t267;
    *(uint8_t*)0x7fff001fee72 = t268;
    *(uint8_t*)0x7fff001fee71 = t269;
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
    *(uint8_t*)0x7fff001fee97 = t270;
    *(uint8_t*)0x7fff001fee96 = t271;
    *(uint8_t*)0x7fff001fee95 = t272;
    *(uint8_t*)0x7fff001fee94 = t273;
    *(uint8_t*)0x7fff001fee93 = t274;
    *(uint8_t*)0x7fff001fee92 = t275;
    *(uint8_t*)0x7fff001fee91 = t276;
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
    *(uint8_t*)0x7fff001feecf = t277;
    *(uint8_t*)0x7fff001feece = t278;
    *(uint8_t*)0x7fff001feecd = t279;
    *(uint8_t*)0x7fff001feecc = t280;
    *(uint8_t*)0x7fff001feecb = t281;
    *(uint8_t*)0x7fff001feeca = t282;
    *(uint8_t*)0x7fff001feec9 = t283;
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
    *(uint8_t*)0x7fff001fee27 = t284;
    *(uint8_t*)0x7fff001fee26 = t285;
    *(uint8_t*)0x7fff001fee25 = t286;
    *(uint8_t*)0x7fff001fee24 = t287;
    *(uint8_t*)0x7fff001fee23 = t288;
    *(uint8_t*)0x7fff001fee22 = t289;
    *(uint8_t*)0x7fff001fee21 = t290;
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
    *(uint8_t*)0x7fff001fef2f = t291;
    *(uint8_t*)0x7fff001fef2e = t292;
    *(uint8_t*)0x7fff001fef2d = t293;
    *(uint8_t*)0x7fff001fef2c = t294;
    *(uint8_t*)0x7fff001fef2b = t295;
    *(uint8_t*)0x7fff001fef2a = t296;
    *(uint8_t*)0x7fff001fef29 = t297;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t298;
    *(uint8_t*)0x7fff001fef3e = t299;
    *(uint8_t*)0x7fff001fef3d = t300;
    *(uint8_t*)0x7fff001fef3c = t301;
    *(uint8_t*)0x7fff001fef3b = t302;
    *(uint8_t*)0x7fff001fef3a = t303;
    *(uint8_t*)0x7fff001fef39 = t304;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t305;
    *(uint8_t*)0x7fff001fef46 = t306;
    *(uint8_t*)0x7fff001fef45 = t307;
    *(uint8_t*)0x7fff001fef44 = t308;
    *(uint8_t*)0x7fff001fef43 = t309;
    *(uint8_t*)0x7fff001fef42 = t310;
    *(uint8_t*)0x7fff001fef41 = t311;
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
    *(uint8_t*)0x7fff001fef67 = t312;
    *(uint8_t*)0x7fff001fef66 = t313;
    *(uint8_t*)0x7fff001fef65 = t314;
    *(uint8_t*)0x7fff001fef64 = t315;
    *(uint8_t*)0x7fff001fef63 = t316;
    *(uint8_t*)0x7fff001fef62 = t317;
    *(uint8_t*)0x7fff001fef61 = t318;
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
    *(uint8_t*)0x7fff001fef97 = t319;
    *(uint8_t*)0x7fff001fef96 = t320;
    *(uint8_t*)0x7fff001fef95 = t321;
    *(uint8_t*)0x7fff001fef94 = t322;
    *(uint8_t*)0x7fff001fef93 = t323;
    *(uint8_t*)0x7fff001fef92 = t324;
    *(uint8_t*)0x7fff001fef91 = t325;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t326;
    *(uint8_t*)0x7fff001fef9e = t327;
    *(uint8_t*)0x7fff001fef9d = t328;
    *(uint8_t*)0x7fff001fef9c = t329;
    *(uint8_t*)0x7fff001fef9b = t330;
    *(uint8_t*)0x7fff001fef9a = t331;
    *(uint8_t*)0x7fff001fef99 = t332;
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
    *(uint8_t*)0x7fff001fefb7 = t333;
    *(uint8_t*)0x7fff001fefb6 = t334;
    *(uint8_t*)0x7fff001fefb5 = t335;
    *(uint8_t*)0x7fff001fefb4 = t336;
    *(uint8_t*)0x7fff001fefb3 = t337;
    *(uint8_t*)0x7fff001fefb2 = t338;
    *(uint8_t*)0x7fff001fefb1 = t339;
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

    // 0x1403a52a3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141eb3ac2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141eb3ad3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a6e0ff: push rbp
    *(uint8_t*)0x7fff001fee37 = t312;
    *(uint8_t*)0x7fff001fee36 = t313;
    *(uint8_t*)0x7fff001fee35 = t314;
    *(uint8_t*)0x7fff001fee34 = t315;
    *(uint8_t*)0x7fff001fee33 = t316;
    *(uint8_t*)0x7fff001fee32 = t317;
    *(uint8_t*)0x7fff001fee31 = t318;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a6e12d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xdfd16adca201bb9;

    // 0x140a6e133: mov qword ptr [rsp + 0xf8], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v2820;

    // 0x140a6e147: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xdfd16adca201bba;

    // 0x140a6e155: mov qword ptr [rsp + 0x68], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2852;

    // 0x140a6e185: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xeedf3c5918b897a3;

    // 0x140a6e188: setb byte ptr [rsp + 7]
    *(uint8_t*)0x7fff001fed2f = 0x1;

    // 0x140a6e199: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xeedf3c5918b897a4;

    // 0x140a6e1d3: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xe0ed466221f37e4b;

    // 0x140a6e1da: mov qword ptr [rsp + 0x20], r8
    *(uint64_t*)0x7fff001fed48 = v2987;

    // 0x140a6e1eb: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xe0ed466221f37e4c;

    // 0x140a6e21b: mov qword ptr [rsp + 0x18], r14
    *(uint64_t*)0x7fff001fed40 = v3019;

    // 0x140a6e229: mov qword ptr [rsp + 0xf0], r10
    *(uint8_t*)0x7fff001fee1f = 0xc2;
    *(uint8_t*)0x7fff001fee1e = 0x60;
    *(uint8_t*)0x7fff001fee1d = 0x45;
    *(uint8_t*)0x7fff001fee1c = 0x9d;
    *(uint8_t*)0x7fff001fee1b = 0xdd;
    *(uint8_t*)0x7fff001fee1a = 0x8e;
    *(uint8_t*)0x7fff001fee19 = 0x1f;
    *(uint64_t*)0x7fff001fee18 = v3089;

    // 0x140a6e2ab: mov qword ptr [rsp + 0x100], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x3d;
    *(uint64_t*)0x7fff001fee28 = v3222;

    // 0x140a6e2f5: mov qword ptr [rsp + 0xe8], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint8_t*)0x7fff001fee13 = 0x40;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0xfc;
    *(uint64_t*)0x7fff001fee10 = v3307;

    // 0x140a6e3f8: cmp r10, rcx
    *(bytes<0>*)<sym> = t340;

    // 0x140a6e432: and r10d, ebx
    *(bytes<0>*)<sym> = t341;

    // 0x140a6e438: mov qword ptr [rsp + 0x40], r10
    *(uint8_t*)0x7fff001fed6f = t342;
    *(uint8_t*)0x7fff001fed6e = t343;
    *(uint8_t*)0x7fff001fed6d = t344;
    *(uint8_t*)0x7fff001fed6c = t345;
    *(uint8_t*)0x7fff001fed6b = t346;
    *(uint8_t*)0x7fff001fed6a = t347;
    *(uint8_t*)0x7fff001fed69 = t348;
    *(uint64_t*)0x7fff001fed68 = v3677;

    // 0x140a6e4d5: mov qword ptr [rsp + 0x48], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3865;

    // 0x140a6e4e9: mov qword ptr [rsp + 0x58], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3638;

    // 0x140a6e524: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x840baeaddba0d516;

    // 0x140a6e537: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3983;

    // 0x140a6e61d: mov qword ptr [rsp + 0xe0], rcx
    *(uint8_t*)0x7fff001fee0f = t349;
    *(uint8_t*)0x7fff001fee0e = t350;
    *(uint8_t*)0x7fff001fee0d = t351;
    *(uint8_t*)0x7fff001fee0c = t352;
    *(uint8_t*)0x7fff001fee0b = t353;
    *(uint8_t*)0x7fff001fee0a = t354;
    *(uint8_t*)0x7fff001fee09 = t355;
    *(uint64_t*)0x7fff001fee08 = v4252;

    // 0x140a6e664: mov qword ptr [rsp + 0xd8], rcx
    *(uint8_t*)0x7fff001fee07 = t356;
    *(uint8_t*)0x7fff001fee06 = t357;
    *(uint8_t*)0x7fff001fee05 = t358;
    *(uint8_t*)0x7fff001fee04 = t359;
    *(uint8_t*)0x7fff001fee03 = t360;
    *(uint8_t*)0x7fff001fee02 = t361;
    *(uint8_t*)0x7fff001fee01 = t362;
    *(uint64_t*)0x7fff001fee00 = v4332;

    // 0x140a6e686: mov qword ptr [rsp + 0xd0], rcx
    *(uint8_t*)0x7fff001fedff = t363;
    *(uint8_t*)0x7fff001fedfe = t364;
    *(uint8_t*)0x7fff001fedfd = t365;
    *(uint8_t*)0x7fff001fedfc = t366;
    *(uint8_t*)0x7fff001fedfb = t367;
    *(uint8_t*)0x7fff001fedfa = t368;
    *(uint8_t*)0x7fff001fedf9 = t369;
    *(uint64_t*)0x7fff001fedf8 = v4372;

    // 0x140a6e6a1: mov qword ptr [rsp + 0x10], rax
    *(uint64_t*)0x7fff001fed38 = v3030;

    // 0x140a6e6b6: mov qword ptr [rsp + 0x60], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4439;

    // 0x140a6e6fd: mov qword ptr [rsp + 0x50], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4523;

    // 0x140a6e7f5: mov qword ptr [rsp + 0x28], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4811;

    // 0x140a6e817: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fed5f = t370;
    *(uint8_t*)0x7fff001fed5e = t371;
    *(uint8_t*)0x7fff001fed5d = t372;
    *(uint8_t*)0x7fff001fed5c = t373;
    *(uint8_t*)0x7fff001fed5b = t374;
    *(uint8_t*)0x7fff001fed5a = t375;
    *(uint8_t*)0x7fff001fed59 = t376;
    *(uint64_t*)0x7fff001fed58 = v4644;

    // 0x140a6e84b: cmp r13, rcx
    *(bytes<0>*)<sym> = t377;

    // 0x140a6e88d: mov qword ptr [rsp + 0xc8], r15
    *(uint8_t*)0x7fff001fedf7 = t378;
    *(uint8_t*)0x7fff001fedf6 = t379;
    *(uint8_t*)0x7fff001fedf5 = t380;
    *(uint8_t*)0x7fff001fedf4 = t381;
    *(uint8_t*)0x7fff001fedf3 = t382;
    *(uint8_t*)0x7fff001fedf2 = t383;
    *(uint8_t*)0x7fff001fedf1 = t384;
    *(uint64_t*)0x7fff001fedf0 = v4991;

    // 0x140a6e8b4: mov qword ptr [rsp + 0xc0], rcx
    *(uint8_t*)0x7fff001fedef = 0x74;
    *(uint8_t*)0x7fff001fedee = 0x80;
    *(uint8_t*)0x7fff001feded = 0x42;
    *(uint8_t*)0x7fff001fedec = 0x33;
    *(uint8_t*)0x7fff001fedeb = 0xf7;
    *(uint8_t*)0x7fff001fedea = 0xdd;
    *(uint8_t*)0x7fff001fede9 = 0x2b;
    *(uint64_t*)0x7fff001fede8 = v5053;

    // 0x140a6e8d6: mov qword ptr [rsp + 0x18], rcx
    *(uint8_t*)0x7fff001fed47 = t385;
    *(uint8_t*)0x7fff001fed46 = t386;
    *(uint8_t*)0x7fff001fed45 = t387;
    *(uint8_t*)0x7fff001fed44 = t388;
    *(uint8_t*)0x7fff001fed43 = t389;
    *(uint8_t*)0x7fff001fed42 = t390;
    *(uint8_t*)0x7fff001fed41 = t391;
    *(uint64_t*)0x7fff001fed40 = v5096;

    // 0x140a6e8e6: mov qword ptr [rsp + 0xb8], rcx
    *(uint8_t*)0x7fff001fede7 = t392;
    *(uint8_t*)0x7fff001fede6 = t393;
    *(uint8_t*)0x7fff001fede5 = t394;
    *(uint8_t*)0x7fff001fede4 = t395;
    *(uint8_t*)0x7fff001fede3 = t396;
    *(uint8_t*)0x7fff001fede2 = t397;
    *(uint8_t*)0x7fff001fede1 = t398;
    *(uint64_t*)0x7fff001fede0 = v5117;

    // 0x140a6e92b: mov qword ptr [rsp + 0xa8], r8
    *(uint8_t*)0x7fff001fedd7 = 0xa;
    *(uint8_t*)0x7fff001fedd6 = 0x52;
    *(uint8_t*)0x7fff001fedd5 = 0x2e;
    *(uint8_t*)0x7fff001fedd4 = 0x3f;
    *(uint8_t*)0x7fff001fedd3 = 0xa6;
    *(uint8_t*)0x7fff001fedd2 = 0xbf;
    *(uint8_t*)0x7fff001fedd1 = 0x32;
    *(uint64_t*)0x7fff001fedd0 = v5190;

    // 0x140a6e93a: mov qword ptr [rsp + 0xb0], rdi
    *(uint8_t*)0x7fff001feddf = t399;
    *(uint8_t*)0x7fff001fedde = t400;
    *(uint8_t*)0x7fff001feddd = t401;
    *(uint8_t*)0x7fff001feddc = t402;
    *(uint8_t*)0x7fff001feddb = t403;
    *(uint8_t*)0x7fff001fedda = t404;
    *(uint8_t*)0x7fff001fedd9 = t405;
    *(uint64_t*)0x7fff001fedd8 = v5208;

    // 0x140a6e96f: mov qword ptr [rsp + 0x10], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5281;

    // 0x140a6e9b0: mov qword ptr [rsp + 0x98], r9
    *(uint8_t*)0x7fff001fedc7 = t406;
    *(uint8_t*)0x7fff001fedc6 = t407;
    *(uint8_t*)0x7fff001fedc5 = t408;
    *(uint8_t*)0x7fff001fedc4 = t409;
    *(uint8_t*)0x7fff001fedc3 = t410;
    *(uint8_t*)0x7fff001fedc2 = t411;
    *(uint8_t*)0x7fff001fedc1 = t412;
    *(uint64_t*)0x7fff001fedc0 = v5389;

    // 0x140a6e9b8: mov qword ptr [rsp + 0x80], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v5148;

    // 0x140a6e9d3: mov qword ptr [rsp + 0x90], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5431;

    // 0x140a6e9de: mov qword ptr [rsp + 0xa0], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5444;

    // 0x140a6e9f1: mov qword ptr [rsp + 0x20], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5471;

    // 0x140a6e9f6: mov qword ptr [rsp + 0x78], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4940;

    // 0x140a6ea02: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fedb7 = t413;
    *(uint8_t*)0x7fff001fedb6 = t414;
    *(uint8_t*)0x7fff001fedb5 = t415;
    *(uint8_t*)0x7fff001fedb4 = t416;
    *(uint8_t*)0x7fff001fedb3 = t417;
    *(uint8_t*)0x7fff001fedb2 = t418;
    *(uint8_t*)0x7fff001fedb1 = t419;
    *(uint64_t*)0x7fff001fedb0 = v5504;

    // 0x140a6ea0f: mov r9d, ebp
    *(bytes<0>*)<sym> = t420;

    // 0x140a6ea12: and r9d, ecx
    *(bytes<0>*)<sym> = t421;

    // 0x140a6ea15: mov eax, ebp
    *(bytes<0>*)<sym> = t420;

    // 0x140a6ea17: and eax, 0x1476089e
    *(bytes<0>*)<sym> = t422;

    // 0x140a6ea1c: add eax, eax
    *(bytes<0>*)<sym> = t423;

    // 0x140a6ea1e: lea r10d, [rbp + 0x3476089e]
    *(bytes<0>*)<sym> = t424;

    // 0x140a6ea25: and r10d, ecx
    *(bytes<0>*)<sym> = t425;

    // 0x140a6ea28: neg eax
    *(bytes<0>*)<sym> = t426;

    // 0x140a6ea2a: add eax, ebp
    *(bytes<0>*)<sym> = t427;

    // 0x140a6ea2c: add eax, 0x3476089e
    *(bytes<0>*)<sym> = t428;

    // 0x140a6ea31: and eax, ecx
    *(bytes<0>*)<sym> = t429;

    // 0x140a6ea3a: mov ebx, esi
    *(bytes<0>*)<sym> = t430;

    // 0x140a6ea3c: and ebx, ecx
    *(bytes<0>*)<sym> = t431;

    // 0x140a6ea45: and r8d, 0x3bacc7fd
    *(bytes<0>*)<sym> = t432;

    // 0x140a6ea4e: cmp eax, r10d
    *(bytes<0>*)<sym> = t433;

    // 0x140a6ea55: cmp r10d, r9d
    *(bytes<0>*)<sym> = t434;

    // 0x140a6ea58: adc esi, 0x1dd663fe
    *(bytes<0>*)<sym> = t435;

    // 0x140a6ea61: sub r9d, r8d
    *(bytes<0>*)<sym> = t436;

    // 0x140a6ea64: sub r9d, edi
    *(bytes<0>*)<sym> = t437;

    // 0x140a6ea71: and r10d, ecx
    *(bytes<0>*)<sym> = t438;

    // 0x140a6ea74: and esi, ecx
    *(bytes<0>*)<sym> = t439;

    // 0x140a6ea7a: cmp esi, ebx
    *(bytes<0>*)<sym> = t440;

    // 0x140a6ea80: add r8d, edi
    *(bytes<0>*)<sym> = t441;

    // 0x140a6ea83: neg r8d
    *(bytes<0>*)<sym> = t442;

    // 0x140a6ea86: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t443;

    // 0x140a6ea93: cmp r10d, esi
    *(bytes<0>*)<sym> = t444;

    // 0x140a6eaac: movzx eax, bpl
    *(bytes<0>*)<sym> = t445;
    *(bytes<0>*)<sym> = t446;

    // 0x140a6eacb: mov qword ptr [rsp + 8], r14
    *(uint8_t*)0x7fff001fed37 = t447;
    *(uint8_t*)0x7fff001fed36 = t448;
    *(uint8_t*)0x7fff001fed35 = t449;
    *(uint8_t*)0x7fff001fed34 = t450;
    *(uint8_t*)0x7fff001fed33 = t451;
    *(uint8_t*)0x7fff001fed32 = t452;
    *(uint8_t*)0x7fff001fed31 = t453;
    *(uint64_t*)0x7fff001fed30 = v5864;

    // 0x140a6eb6a: mov qword ptr [rsp + 0x70], r12
    *(uint8_t*)0x7fff001fed9f = t454;
    *(uint8_t*)0x7fff001fed9e = t455;
    *(uint8_t*)0x7fff001fed9d = t456;
    *(uint8_t*)0x7fff001fed9c = t457;
    *(uint8_t*)0x7fff001fed9b = t458;
    *(uint8_t*)0x7fff001fed9a = t459;
    *(uint8_t*)0x7fff001fed99 = t460;
    *(uint64_t*)0x7fff001fed98 = v5827;

    // 0x140a6eb7e: mov qword ptr [rsp + 8], rax
    *(uint8_t*)0x7fff001fed37 = t461;
    *(uint8_t*)0x7fff001fed36 = t462;
    *(uint8_t*)0x7fff001fed35 = t463;
    *(uint8_t*)0x7fff001fed34 = t464;
    *(uint8_t*)0x7fff001fed33 = t465;
    *(uint8_t*)0x7fff001fed32 = t466;
    *(uint8_t*)0x7fff001fed31 = t467;
    *(uint64_t*)0x7fff001fed30 = v6084;

    // 0x140a6ebb7: cmp r9, rbx
    *(bytes<0>*)<sym> = v5953;

    // 0x140a6ebc8: cmp rax, rbx
    *(bytes<0>*)<sym> = v6112;

    // 0x140a6ebee: mov qword ptr [rsi + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfc;
    *(uint64_t*)0x7fff001ff008 = v6231;

    // 0x140a6ec05: cmp r13, r12
    *(bytes<0>*)<sym> = v6130;

    // 0x140a6ec17: cmp r13, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6ec89: mov qword ptr [r11], r8
    *(uint8_t*)0x7fff001fee47 = t468;
    *(uint8_t*)0x7fff001fee46 = t469;
    *(uint8_t*)0x7fff001fee45 = t470;
    *(uint8_t*)0x7fff001fee44 = t471;
    *(uint8_t*)0x7fff001fee43 = t472;
    *(uint8_t*)0x7fff001fee42 = t473;
    *(uint8_t*)0x7fff001fee41 = t474;
    *(uint64_t*)0x7fff001fee40 = v6422;

    // 0x140a6ec94: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t475;
    *(uint8_t*)0x7fff001fee4e = t476;
    *(uint8_t*)0x7fff001fee4d = t477;
    *(uint8_t*)0x7fff001fee4c = t478;
    *(uint8_t*)0x7fff001fee4b = t479;
    *(uint8_t*)0x7fff001fee4a = t480;
    *(uint8_t*)0x7fff001fee49 = t481;
    *(uint64_t*)0x7fff001fee48 = v6435;

    // 0x140a6eca0: mov qword ptr [r11 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t482;
    *(uint8_t*)0x7fff001fee76 = t483;
    *(uint8_t*)0x7fff001fee75 = t484;
    *(uint8_t*)0x7fff001fee74 = t485;
    *(uint8_t*)0x7fff001fee73 = t486;
    *(uint8_t*)0x7fff001fee72 = t487;
    *(uint8_t*)0x7fff001fee71 = t488;
    *(uint64_t*)0x7fff001fee70 = v6448;

    // 0x140a6eca9: mov qword ptr [r11 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t489;
    *(uint8_t*)0x7fff001fee8e = t490;
    *(uint8_t*)0x7fff001fee8d = t491;
    *(uint8_t*)0x7fff001fee8c = t492;
    *(uint8_t*)0x7fff001fee8b = t493;
    *(uint8_t*)0x7fff001fee8a = t494;
    *(uint8_t*)0x7fff001fee89 = t495;
    *(uint64_t*)0x7fff001fee88 = v6461;

    // 0x140a6ecad: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6373;

    // 0x140a6ecbf: movzx eax, al
    *(bytes<0>*)<sym> = t496;
    *(bytes<0>*)<sym> = t497;

    // 0x140a6eccc: mov qword ptr [r11 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t498;
    *(uint8_t*)0x7fff001fef3e = t499;
    *(uint8_t*)0x7fff001fef3d = t500;
    *(uint8_t*)0x7fff001fef3c = t501;
    *(uint8_t*)0x7fff001fef3b = t502;
    *(uint8_t*)0x7fff001fef3a = t503;
    *(uint8_t*)0x7fff001fef39 = t504;
    *(uint64_t*)0x7fff001fef38 = v6518;

    // 0x140a6ed0c: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t505;
    *(uint8_t*)0x7fff001fef66 = t506;
    *(uint8_t*)0x7fff001fef65 = t507;
    *(uint8_t*)0x7fff001fef64 = t508;
    *(uint8_t*)0x7fff001fef63 = t509;
    *(uint8_t*)0x7fff001fef62 = t510;
    *(uint8_t*)0x7fff001fef61 = t511;
    *(uint64_t*)0x7fff001fef60 = v6581;

    // 0x140a6ed4b: mov qword ptr [r11 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v6657;

    // 0x140a6edba: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t512;
    *(uint8_t*)0x7fff001fefb6 = t513;
    *(uint8_t*)0x7fff001fefb5 = t514;
    *(uint8_t*)0x7fff001fefb4 = t515;
    *(uint8_t*)0x7fff001fefb3 = t516;
    *(uint8_t*)0x7fff001fefb2 = t517;
    *(uint8_t*)0x7fff001fefb1 = t518;
    *(uint64_t*)0x7fff001fefb0 = v6836;

    // 0x140a6eddc: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t519;
    *(uint8_t*)0x7fff001fefde = t520;
    *(uint8_t*)0x7fff001fefdd = t521;
    *(uint8_t*)0x7fff001fefdc = t522;
    *(uint8_t*)0x7fff001fefdb = t523;
    *(uint8_t*)0x7fff001fefda = t524;
    *(uint8_t*)0x7fff001fefd9 = t525;
    *(uint64_t*)0x7fff001fefd8 = v6865;

    // 0x1404042cb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x42;
    *(uint64_t*)0x7fff001fee38 = 0x1404042d0;

    // 0x1404042d8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x42;
    *(uint64_t*)0x7fff001feff8 = 0x1404042dc;

    // 0x14000fc44: push rsi
    *(uint8_t*)0x7fff001feff7 = t526;
    *(uint8_t*)0x7fff001feff6 = t527;
    *(uint8_t*)0x7fff001feff5 = t528;
    *(uint8_t*)0x7fff001feff4 = t529;
    *(uint8_t*)0x7fff001feff3 = t530;
    *(uint8_t*)0x7fff001feff2 = t531;
    *(uint8_t*)0x7fff001feff1 = t532;
    *(uint64_t*)0x7fff001feff0 = v7117;

    // 0x14000fc45: push rbx
    *(uint8_t*)0x7fff001fefef = t533;
    *(uint8_t*)0x7fff001fefee = t534;
    *(uint8_t*)0x7fff001fefed = t535;
    *(uint8_t*)0x7fff001fefec = t536;
    *(uint8_t*)0x7fff001fefeb = t537;
    *(uint8_t*)0x7fff001fefea = t538;
    *(uint8_t*)0x7fff001fefe9 = t539;
    *(uint64_t*)0x7fff001fefe8 = v7147;

    // 0x14000fcbb: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xfc;
    *(uint64_t*)0x7fff001fefb8 = 0x14000fcbd;

    // 0xd36bd25bbf05263e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t540;
    *(uint8_t*)0xe076a2a09d959d27 = t540;

    // 0xd36bd25bbf052640: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t541;
    *(uint8_t*)0xe076a2a09d959d27 = t541;

    // 0xd36bd25bbf052642: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t542;
    *(uint8_t*)0xe076a2a09d959d27 = t542;

    // 0xd36bd25bbf052644: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t543;
    *(uint8_t*)0xe076a2a09d959d27 = t543;

    // 0xd36bd25bbf052646: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t544;
    *(uint8_t*)0xe076a2a09d959d27 = t544;

    // 0xd36bd25bbf052648: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t545;
    *(uint8_t*)0xe076a2a09d959d27 = t545;

    // 0xd36bd25bbf05264a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t546;
    *(uint8_t*)0xe076a2a09d959d27 = t546;

    // 0xd36bd25bbf05264c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t547;
    *(uint8_t*)0xe076a2a09d959d27 = t547;

    // 0xd36bd25bbf05264e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t548;
    *(uint8_t*)0xe076a2a09d959d27 = t548;

    // 0xd36bd25bbf052650: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t549;
    *(uint8_t*)0xe076a2a09d959d27 = t549;

    // 0xd36bd25bbf052652: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t550;
    *(uint8_t*)0xe076a2a09d959d27 = t550;

    // 0xd36bd25bbf052654: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t551;
    *(uint8_t*)0xe076a2a09d959d27 = t551;

    // 0xd36bd25bbf052656: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t552;
    *(uint8_t*)0xe076a2a09d959d27 = t552;

    // 0xd36bd25bbf052658: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t553;
    *(uint8_t*)0xe076a2a09d959d27 = t553;

    // 0xd36bd25bbf05265a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t554;
    *(uint8_t*)0xe076a2a09d959d27 = t554;

    // 0xd36bd25bbf05265c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t555;
    *(uint8_t*)0xe076a2a09d959d27 = t555;

    // 0xd36bd25bbf05265e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t556;
    *(uint8_t*)0xe076a2a09d959d27 = t556;

    // 0xd36bd25bbf052660: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t557;
    *(uint8_t*)0xe076a2a09d959d27 = t557;

    // 0xd36bd25bbf052662: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t558;
    *(uint8_t*)0xe076a2a09d959d27 = t558;

    // 0xd36bd25bbf052664: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t559;
    *(uint8_t*)0xe076a2a09d959d27 = t559;

    // 0xd36bd25bbf052666: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t560;
    *(uint8_t*)0xe076a2a09d959d27 = t560;

    // 0xd36bd25bbf052668: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t561;
    *(uint8_t*)0xe076a2a09d959d27 = t561;

    // 0xd36bd25bbf05266a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t562;
    *(uint8_t*)0xe076a2a09d959d27 = t562;

    // 0xd36bd25bbf05266c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t563;
    *(uint8_t*)0xe076a2a09d959d27 = t563;

    // 0xd36bd25bbf05266e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t564;
    *(uint8_t*)0xe076a2a09d959d27 = t564;

    // 0xd36bd25bbf052670: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t565;
    *(uint8_t*)0xe076a2a09d959d27 = t565;

    // 0xd36bd25bbf052672: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t566;
    *(uint8_t*)0xe076a2a09d959d27 = t566;

    // 0xd36bd25bbf052674: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t567;
    *(uint8_t*)0xe076a2a09d959d27 = t567;

    // 0xd36bd25bbf052676: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t568;
    *(uint8_t*)0xe076a2a09d959d27 = t568;

    // 0xd36bd25bbf052678: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t569;
    *(uint8_t*)0xe076a2a09d959d27 = t569;

    // 0xd36bd25bbf05267a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t570;
    *(uint8_t*)0xe076a2a09d959d27 = t570;

    // 0xd36bd25bbf05267c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t571;
    *(uint8_t*)0xe076a2a09d959d27 = t571;

    // 0xd36bd25bbf05267e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t572;
    *(uint8_t*)0xe076a2a09d959d27 = t572;

    // 0xd36bd25bbf052680: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t573;
    *(uint8_t*)0xe076a2a09d959d27 = t573;

    // 0xd36bd25bbf052682: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t574;
    *(uint8_t*)0xe076a2a09d959d27 = t574;

    // 0xd36bd25bbf052684: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t575;
    *(uint8_t*)0xe076a2a09d959d27 = t575;

    // 0xd36bd25bbf052686: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t576;
    *(uint8_t*)0xe076a2a09d959d27 = t576;

    // 0xd36bd25bbf052688: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t577;
    *(uint8_t*)0xe076a2a09d959d27 = t577;

    // 0xd36bd25bbf05268a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t578;
    *(uint8_t*)0xe076a2a09d959d27 = t578;

    // 0xd36bd25bbf05268c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t579;
    *(uint8_t*)0xe076a2a09d959d27 = t579;

    // 0xd36bd25bbf05268e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t580;
    *(uint8_t*)0xe076a2a09d959d27 = t580;

    // 0xd36bd25bbf052690: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t581;
    *(uint8_t*)0xe076a2a09d959d27 = t581;

    // 0xd36bd25bbf052692: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t582;
    *(uint8_t*)0xe076a2a09d959d27 = t582;
```
