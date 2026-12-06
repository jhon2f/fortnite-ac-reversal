# Devirtualized pseudocode — chain driver_14046642c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046642c` |
| seed | `0xce4d0e5d89cc44e4` |
| insns_emulated | `3536` |
| expected_insns | `837` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc23adf5e49778a44` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 808 |
| raw mem_writes | 6379 |
| stmts after lifting | 2051 |
| constant-only writes before fold | 1019 |
| constant-only writes after fold  | 1019 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 517 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.35 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x157bc917de89a709
   rdx = 0xc23adf5e497775e0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xc23adf5e49778a46
```

## CSE common sub-expressions

```
    t1 = (v2798 + v2057)
    t2 = (v2815 - v2805)
    t3 = (v2825 + v2817)
    t4 = (v3296 ^ v3294)
    t5 = (v3298 * v3294)
    t6 = (v3309 >> 0x3c)
    t7 = (v3318 >> 0x20)
    t8 = (v3320 >> (zext<64>(extract<7:0>(v3311)) & 0x3f))
    t9 = (v3327 ^ v3305)
   t10 = (v3334 * v3294)
   t11 = (v3347 ^ v3345)
   t12 = (v3349 * v3345)
   t13 = (v3360 >> 0x3c)
   t14 = (v3369 >> 0x20)
   t15 = (v3371 >> (zext<64>(extract<7:0>(v3362)) & 0x3f))
   t16 = (v3378 ^ v3356)
   t17 = (v3385 * v3345)
   t18 = (v3341 ^ v3392)
   t19 = (v3407 ^ v3405)
   t20 = (v3420 * v3405)
   t21 = (v3431 >> 0x3c)
   t22 = (v3440 >> 0x20)
   t23 = (v3442 >> (zext<64>(extract<7:0>(v3433)) & 0x3f))
   t24 = (v3456 ^ v3396)
   t25 = (v3449 ^ v3427)
   t26 = (v3465 * v3405)
   t27 = (v3472 ^ v3403)
   t28 = (v3494 ^ v3476)
   t29 = (v3496 | v3458)
   t30 = (v3292 ^ v3510)
   t31 = (v3512 * v3510)
   t32 = (v3523 >> 0x3c)
   t33 = (v3532 >> 0x20)
   t34 = (v3534 >> (zext<64>(extract<7:0>(v3525)) & 0x3f))
   t35 = (v3541 ^ v3519)
   t36 = (v3548 * v3510)
   t37 = (v3555 ^ v3403)
   t38 = (v3566 ^ v3559)
   t39 = (v3568 | v3503)
   t40 = concat(0x0, ((v3596 == 1) ? 0x1 : 0x0))
   t41 = (v4515 ^ v4513)
   t42 = (v4519 * v4513)
   t43 = (v4530 >> 0x3c)
   t44 = (v4539 >> 0x20)
   t45 = (v4541 >> (zext<64>(extract<7:0>(v4532)) & 0x3f))
   t46 = (v4548 ^ v4526)
   t47 = (v4565 * v4513)
   t48 = (v4578 ^ v4576)
   t49 = (v4582 * v4576)
   t50 = (v4593 >> 0x3c)
   t51 = (v4602 >> 0x20)
   t52 = (v4604 >> (zext<64>(extract<7:0>(v4595)) & 0x3f))
   t53 = (v4611 ^ v4589)
   t54 = (v4618 * v4576)
   t55 = (v4625 ^ v4572)
   t56 = (v4638 ^ v4636)
   t57 = (v4640 * v4636)
   t58 = (v4651 >> 0x3c)
   t59 = (v4660 >> 0x20)
   t60 = (v4662 >> (zext<64>(extract<7:0>(v4653)) & 0x3f))
   t61 = (v4676 + v4629)
   t62 = (v4669 ^ v4647)
   t63 = (v4686 * v4636)
   t64 = (v4693 ^ v4572)
   t65 = (v4706 ^ v4704)
   t66 = (v4719 * v4704)
   t67 = (v4730 >> 0x3c)
   t68 = (v4739 >> 0x20)
   t69 = (v4741 >> (zext<64>(extract<7:0>(v4732)) & 0x3f))
   t70 = (v4755 ^ v4697)
   t71 = (v4748 ^ v4726)
   t72 = (v4764 * v4704)
   t73 = (v4771 ^ v4572)
   t74 = (v4782 ^ v4775)
   t75 = (v4784 | v4757)
   t76 = concat(0x0, ((v4815 == 1) ? 0x1 : 0x0))
   t77 = (v4821 ^ v4819)
   t78 = (v4823 * v4819)
   t79 = (v4834 >> 0x3c)
   t80 = (v4843 >> 0x20)
   t81 = (v4845 >> (zext<64>(extract<7:0>(v4836)) & 0x3f))
   t82 = (v4852 ^ v4830)
   t83 = (v4859 * v4819)
   t84 = (v4866 ^ v4572)
   t85 = concat(0x0, ((v4892 == 1) ? 0x1 : 0x0))
   t86 = (v4969 ^ v4967)
   t87 = (v4971 * v4967)
   t88 = (v4982 >> 0x3c)
   t89 = (v4991 >> 0x20)
   t90 = (v4993 >> (zext<64>(extract<7:0>(v4984)) & 0x3f))
   t91 = zext<?>(v5020)
   t92 = (v5000 ^ v4978)
   t93 = (v5028 * v4967)
   t94 = (v5041 ^ v5039)
   t95 = (v5043 * v5039)
   t96 = (v5054 >> 0x3c)
   t97 = (v5063 >> 0x20)
   t98 = (v5065 >> (zext<64>(extract<7:0>(v5056)) & 0x3f))
   t99 = (v5072 ^ v5050)
  t100 = (v5079 * v5039)
  t101 = (v4678 * v5021)
  t102 = (v5118 - v5090)
  t103 = (v5086 ^ v5035)
  t104 = (v5139 ^ v5132)
  t105 = (v5154 ^ v5152)
  t106 = (v5156 * v5152)
  t107 = (v5167 >> 0x3c)
  t108 = (v5176 >> 0x20)
  t109 = (v5178 >> (zext<64>(extract<7:0>(v5169)) & 0x3f))
  t110 = (v5185 ^ v5163)
  t111 = (v5192 * v5152)
  t112 = (v5199 ^ v5035)
  t113 = (v5210 ^ v5203)
  t114 = (v5212 | v5141)
  t115 = concat(0x0, ((v5228 == 1) ? 0x1 : 0x0))
  t116 = (v5234 ^ v5232)
  t117 = (v5236 * v5232)
  t118 = (v5247 >> 0x3c)
  t119 = (v5256 >> 0x20)
  t120 = (v5258 >> (zext<64>(extract<7:0>(v5249)) & 0x3f))
  t121 = (v5265 ^ v5243)
  t122 = (v5272 * v5232)
  t123 = concat(0x0, (0x1 & ((v5228 == 1) ? 0x1 : 0x0)))
  t124 = (v5279 ^ v5035)
  t125 = concat(0x0, ((v5314 == 1) ? 0x1 : 0x0))
  t126 = (v4933 ^ v5322)
  t127 = (v5324 * v5322)
  t128 = (v5335 >> 0x3c)
  t129 = (v5344 >> 0x20)
  t130 = (v5346 >> (zext<64>(extract<7:0>(v5337)) & 0x3f))
  t131 = zext<?>(v5361)
  t132 = zext<?>(v5364)
  t133 = (v5353 ^ v5331)
  t134 = (v5372 * v5322)
  t135 = (v5379 ^ v5035)
  t136 = (v5128 + v5090)
  t137 = (v5409 - v5401)
  t138 = (v5419 + v5411)
  t139 = (v5421 * v5365)
  t140 = (v5429 + v5401)
  t141 = (v5465 - v5433)
  t142 = (v5635 - v5633)
  t143 = (v5653 - v5651)
  t144 = (v5674 * v5021)
  t145 = (v5691 + v5687)
  t146 = (v5701 | v5021)
  t147 = (v5725 | v5365)
  t148 = (v5738 * v5655)
  t149 = -(v5651)
  t150 = (v5751 - v5745)
  t151 = (v5718 | v5463)
  t152 = (v5687 - v5703)
  t153 = (v5808 + v5800)
  t154 = (v5810 * v5365)
  t155 = (v5800 - v5818)
  t156 = (v5841 + v5833)
  t157 = concat(0x0, (0x1 | ((v5217 == 0) ? 0x1 : 0x0)))
  t158 = concat(extract<63:8>(v5767), ((v5314 == 0) ? 0x1 : 0x0))
  t159 = concat(extract<63:8>(v5767), (((v5314 == 0) ? 0x1 : 0x0) | ((v5146 == 0) ? 0x1 : 0x0)))
  t160 = concat(extract<63:8>(v5767), ((((v5314 == 0) ? 0x1 : 0x0) | ((v5146 == 0) ? 0x1 : 0x0)) | (0x1 | ((v5217 == 0) ? 0x1 : 0x0))))
  t161 = (v5898 - v5433)
  t162 = (v5900 - v5908)
  t163 = (v5920 * v5633)
  t164 = zext<?>(v5943)
  t165 = (v5946 * v5633)
  t166 = (v5954 * v5952)
  t167 = (v5971 * v5633)
  t168 = (v5952 * v5633)
  t169 = (v5633 ^ v6000)
  t170 = (v6002 * v6000)
  t171 = (v6013 >> 0x3c)
  t172 = (v6022 >> 0x20)
  t173 = (v6024 >> (zext<64>(extract<7:0>(v6015)) & 0x3f))
  t174 = (v6038 + v5910)
  t175 = (v6031 ^ v6009)
  t176 = (v6048 * v6000)
  t177 = (v6055 ^ v3403)
  t178 = (v6072 + v6076)
  t179 = (v6090 + v6059)
  t180 = (v6059 - v6076)
  t181 = (v6117 - v6074)
  t182 = (v6141 - v6078)
  t183 = (v6165 + v6157)
  t184 = (v6078 + v6088)
  t185 = (v6191 + v6183)
  t186 = (v6226 * v5365)
  t187 = (v6240 - v6236)
  t188 = (v6250 + v6242)
  t189 = (v6272 - v6264)
  t190 = (v6264 + v6234)
  t191 = (v5833 - v5851)
  t192 = (v6312 + v6304)
  t193 = (v6345 + v6337)
  t194 = (v6369 + v6361)
  t195 = (v6379 - v6296)
  t196 = (v6451 + v5745)
  t197 = (v6455 - v5745)
  t198 = (v6453 + v6465)
  t199 = (v6457 - v6465)
  t200 = (v5948 * v6494)
  t201 = (v5973 + v6496)
  t202 = (v5977 + v6496)
  t203 = (v5944 * v6516)
  t204 = (v6518 * v6522)
  t205 = (v6530 * v6516)
  t206 = (v6536 * v6516)
  t207 = (v6538 + v6526)
  t208 = (v6516 * v6550)
  t209 = (v6552 + v6526)
  t210 = (v6656 + v5927)
  t211 = (v6695 | v6584)
  t212 = (v6713 * v6702)
  t213 = (v6721 + v6711)
  t214 = (v6524 * v6757)
  t215 = (v6759 + v6532)
  t216 = (v6811 + v6296)
  t217 = (v6884 + v5383)
  t218 = (v6913 * v5021)
  t219 = (v6915 + v4469)
  t220 = (v6919 + v5703)
  t221 = (v6927 + v5818)
  t222 = (v6935 + v5851)
  t223 = (v6975 + v6967)
  t224 = (v6977 + v6632)
  t225 = (v7133 * v7131)
  t226 = (v7139 >> 0x20)
  t227 = (v7148 >> 0x3c)
  t228 = (v7141 >> (zext<64>(extract<7:0>(v7150)) & 0x3f))
  t229 = (v7157 ^ v7135)
  t230 = (v7164 * v7131)
  t231 = (v7171 ^ v7129)
  t232 = concat(extract<63:8>(v7069), 0x0)
  t233 = (v7186 * v7175)
  t234 = (v7192 ^ v7129)
  t235 = (v7194 ^ v7188)
  t236 = (v7208 * v7175)
  t237 = (v7214 - v7210)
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
  t322 = extract<63:56>(v2927)
  t323 = extract<55:48>(v2927)
  t324 = extract<47:40>(v2927)
  t325 = extract<39:32>(v2927)
  t326 = extract<31:24>(v2927)
  t327 = extract<23:16>(v2927)
  t328 = extract<15:8>(v2927)
  t329 = extract<63:56>(v3292)
  t330 = extract<55:48>(v3292)
  t331 = extract<47:40>(v3292)
  t332 = extract<39:32>(v3292)
  t333 = extract<31:24>(v3292)
  t334 = extract<23:16>(v3292)
  t335 = extract<15:8>(v3292)
  t336 = extract<63:56>(v3403)
  t337 = extract<55:48>(v3403)
  t338 = extract<47:40>(v3403)
  t339 = extract<39:32>(v3403)
  t340 = extract<31:24>(v3403)
  t341 = extract<23:16>(v3403)
  t342 = extract<15:8>(v3403)
  t343 = extract<63:56>(v3695)
  t344 = extract<55:48>(v3695)
  t345 = extract<47:40>(v3695)
  t346 = extract<39:32>(v3695)
  t347 = extract<31:24>(v3695)
  t348 = extract<23:16>(v3695)
  t349 = extract<15:8>(v3695)
  t350 = extract<63:56>(v4580)
  t351 = extract<55:48>(v4580)
  t352 = extract<47:40>(v4580)
  t353 = extract<39:32>(v4580)
  t354 = extract<31:24>(v4580)
  t355 = extract<23:16>(v4580)
  t356 = extract<15:8>(v4580)
  t357 = (v4870 - v4877)
  t358 = extract<63:56>(v4907)
  t359 = extract<55:48>(v4907)
  t360 = extract<47:40>(v4907)
  t361 = extract<39:32>(v4907)
  t362 = extract<31:24>(v4907)
  t363 = extract<23:16>(v4907)
  t364 = extract<15:8>(v4907)
  t365 = extract<63:56>(v4920)
  t366 = extract<55:48>(v4920)
  t367 = extract<47:40>(v4920)
  t368 = extract<39:32>(v4920)
  t369 = extract<31:24>(v4920)
  t370 = extract<23:16>(v4920)
  t371 = extract<15:8>(v4920)
  t372 = extract<63:56>(v4935)
  t373 = extract<55:48>(v4935)
  t374 = extract<47:40>(v4935)
  t375 = extract<39:32>(v4935)
  t376 = extract<31:24>(v4935)
  t377 = extract<23:16>(v4935)
  t378 = extract<15:8>(v4935)
  t379 = (extract<31:0>(v4965) & extract<31:0>(v4817))
  t380 = (v5292 - v5299)
  t381 = ((v5314 == 0) ? 0x1 : 0x0)
  t382 = (0x1 & ((v5228 == 1) ? 0x1 : 0x0))
  t383 = zext<?>(v5360)
  t384 = (extract<31:0>(v5316) & v5361)
  t385 = extract<63:56>(v5383)
  t386 = extract<55:48>(v5383)
  t387 = extract<47:40>(v5383)
  t388 = extract<39:32>(v5383)
  t389 = extract<31:24>(v5383)
  t390 = extract<23:16>(v5383)
  t391 = extract<15:8>(v5383)
  t392 = extract<63:56>(v5433)
  t393 = extract<55:48>(v5433)
  t394 = extract<47:40>(v5433)
  t395 = extract<39:32>(v5433)
  t396 = extract<31:24>(v5433)
  t397 = extract<23:16>(v5433)
  t398 = extract<15:8>(v5433)
  t399 = extract<63:56>(v5475)
  t400 = extract<55:48>(v5475)
  t401 = extract<47:40>(v5475)
  t402 = extract<39:32>(v5475)
  t403 = extract<31:24>(v5475)
  t404 = extract<23:16>(v5475)
  t405 = extract<15:8>(v5475)
  t406 = extract<63:56>(v5655)
  t407 = extract<55:48>(v5655)
  t408 = extract<47:40>(v5655)
  t409 = extract<39:32>(v5655)
  t410 = extract<31:24>(v5655)
  t411 = extract<23:16>(v5655)
  t412 = extract<15:8>(v5655)
  t413 = extract<63:56>(v5021)
  t414 = extract<55:48>(v5021)
  t415 = extract<47:40>(v5021)
  t416 = extract<39:32>(v5021)
  t417 = extract<31:24>(v5020)
  t418 = extract<23:16>(v5020)
  t419 = extract<15:8>(v5020)
  t420 = extract<63:56>(v5703)
  t421 = extract<55:48>(v5703)
  t422 = extract<47:40>(v5703)
  t423 = extract<39:32>(v5703)
  t424 = extract<31:24>(v5703)
  t425 = extract<23:16>(v5703)
  t426 = extract<15:8>(v5703)
  t427 = extract<63:56>(v5365)
  t428 = extract<55:48>(v5365)
  t429 = extract<47:40>(v5365)
  t430 = extract<39:32>(v5365)
  t431 = extract<31:24>(v5364)
  t432 = extract<23:16>(v5364)
  t433 = extract<15:8>(v5364)
  t434 = extract<63:56>(v5767)
  t435 = extract<55:48>(v5767)
  t436 = extract<47:40>(v5767)
  t437 = extract<39:32>(v5767)
  t438 = extract<31:24>(v5767)
  t439 = extract<23:16>(v5767)
  t440 = extract<15:8>(v5767)
  t441 = extract<63:56>(v5782)
  t442 = extract<55:48>(v5782)
  t443 = extract<47:40>(v5782)
  t444 = extract<39:32>(v5782)
  t445 = extract<31:24>(v5782)
  t446 = extract<23:16>(v5782)
  t447 = extract<15:8>(v5782)
  t448 = extract<63:56>(v5818)
  t449 = extract<55:48>(v5818)
  t450 = extract<47:40>(v5818)
  t451 = extract<39:32>(v5818)
  t452 = extract<31:24>(v5818)
  t453 = extract<23:16>(v5818)
  t454 = extract<15:8>(v5818)
  t455 = extract<63:56>(v5851)
  t456 = extract<55:48>(v5851)
  t457 = extract<47:40>(v5851)
  t458 = extract<39:32>(v5851)
  t459 = extract<31:24>(v5851)
  t460 = extract<23:16>(v5851)
  t461 = extract<15:8>(v5851)
  t462 = extract<63:56>(v5927)
  t463 = extract<55:48>(v5927)
  t464 = extract<47:40>(v5927)
  t465 = extract<39:32>(v5927)
  t466 = extract<31:24>(v5927)
  t467 = extract<23:16>(v5927)
  t468 = extract<15:8>(v5927)
  t469 = ((((v5314 == 0) ? 0x1 : 0x0) | ((v5146 == 0) ? 0x1 : 0x0)) | (0x1 | ((v5217 == 0) ? 0x1 : 0x0)))
  t470 = zext<?>(v5942)
  t471 = extract<63:56>(v5956)
  t472 = extract<55:48>(v5956)
  t473 = extract<47:40>(v5956)
  t474 = extract<39:32>(v5956)
  t475 = extract<31:24>(v5956)
  t476 = extract<23:16>(v5956)
  t477 = extract<15:8>(v5956)
  t478 = extract<63:56>(v5981)
  t479 = extract<55:48>(v5981)
  t480 = extract<47:40>(v5981)
  t481 = extract<39:32>(v5981)
  t482 = extract<31:24>(v5981)
  t483 = extract<23:16>(v5981)
  t484 = extract<15:8>(v5981)
  t485 = extract<63:56>(v6098)
  t486 = extract<55:48>(v6098)
  t487 = extract<47:40>(v6098)
  t488 = extract<39:32>(v6098)
  t489 = extract<31:24>(v6098)
  t490 = extract<23:16>(v6098)
  t491 = extract<15:8>(v6098)
  t492 = extract<63:56>(v6205)
  t493 = extract<55:48>(v6205)
  t494 = extract<47:40>(v6205)
  t495 = extract<39:32>(v6205)
  t496 = extract<31:24>(v6205)
  t497 = extract<23:16>(v6205)
  t498 = extract<15:8>(v6205)
  t499 = extract<63:56>(v6475)
  t500 = extract<55:48>(v6475)
  t501 = extract<47:40>(v6475)
  t502 = extract<39:32>(v6475)
  t503 = extract<31:24>(v6475)
  t504 = extract<23:16>(v6475)
  t505 = extract<15:8>(v6475)
  t506 = extract<63:56>(v6632)
  t507 = extract<55:48>(v6632)
  t508 = extract<47:40>(v6632)
  t509 = extract<39:32>(v6632)
  t510 = extract<31:24>(v6632)
  t511 = extract<23:16>(v6632)
  t512 = extract<15:8>(v6632)
  t513 = extract<63:56>(v6628)
  t514 = extract<55:48>(v6628)
  t515 = extract<47:40>(v6628)
  t516 = extract<39:32>(v6628)
  t517 = extract<31:24>(v6628)
  t518 = extract<23:16>(v6628)
  t519 = extract<15:8>(v6628)
  t520 = extract<63:56>(v6674)
  t521 = extract<55:48>(v6674)
  t522 = extract<47:40>(v6674)
  t523 = extract<39:32>(v6674)
  t524 = extract<31:24>(v6674)
  t525 = extract<23:16>(v6674)
  t526 = extract<15:8>(v6674)
  t527 = extract<63:56>(v6725)
  t528 = extract<55:48>(v6725)
  t529 = extract<47:40>(v6725)
  t530 = extract<39:32>(v6725)
  t531 = extract<31:24>(v6725)
  t532 = extract<23:16>(v6725)
  t533 = extract<15:8>(v6725)
  t534 = extract<63:56>(v6744)
  t535 = extract<55:48>(v6744)
  t536 = extract<47:40>(v6744)
  t537 = extract<39:32>(v6744)
  t538 = extract<31:24>(v6744)
  t539 = extract<23:16>(v6744)
  t540 = extract<15:8>(v6744)
  t541 = extract<63:56>(v6779)
  t542 = extract<55:48>(v6779)
  t543 = extract<47:40>(v6779)
  t544 = extract<39:32>(v6779)
  t545 = extract<31:24>(v6779)
  t546 = extract<23:16>(v6779)
  t547 = extract<15:8>(v6779)
  t548 = extract<63:56>(v6798)
  t549 = extract<55:48>(v6798)
  t550 = extract<47:40>(v6798)
  t551 = extract<39:32>(v6798)
  t552 = extract<31:24>(v6798)
  t553 = extract<23:16>(v6798)
  t554 = extract<15:8>(v6798)
  t555 = extract<63:56>(v6821)
  t556 = extract<55:48>(v6821)
  t557 = extract<47:40>(v6821)
  t558 = extract<39:32>(v6821)
  t559 = extract<31:24>(v6821)
  t560 = extract<23:16>(v6821)
  t561 = extract<15:8>(v6821)
  t562 = extract<63:56>(v6892)
  t563 = extract<55:48>(v6892)
  t564 = extract<47:40>(v6892)
  t565 = extract<39:32>(v6892)
  t566 = extract<31:24>(v6892)
  t567 = extract<23:16>(v6892)
  t568 = extract<15:8>(v6892)
  t569 = extract<63:56>(v7039)
  t570 = extract<55:48>(v7039)
  t571 = extract<47:40>(v7039)
  t572 = extract<39:32>(v7039)
  t573 = extract<31:24>(v7039)
  t574 = extract<23:16>(v7039)
  t575 = extract<15:8>(v7039)
  t576 = extract<63:56>(v7069)
  t577 = extract<55:48>(v7069)
  t578 = extract<47:40>(v7069)
  t579 = extract<39:32>(v7069)
  t580 = extract<31:24>(v7069)
  t581 = extract<23:16>(v7069)
  t582 = extract<15:8>(v7069)
  t583 = extract<7:0>(v7210)
  t584 = (0x2 * extract<7:0>(v7210))
  t585 = (0x3 * extract<7:0>(v7210))
  t586 = (0x4 * extract<7:0>(v7210))
  t587 = (0x5 * extract<7:0>(v7210))
  t588 = (0x6 * extract<7:0>(v7210))
  t589 = (0x7 * extract<7:0>(v7210))
  t590 = (0x8 * extract<7:0>(v7210))
  t591 = (0x9 * extract<7:0>(v7210))
  t592 = (0xa * extract<7:0>(v7210))
  t593 = (0xb * extract<7:0>(v7210))
  t594 = (0xc * extract<7:0>(v7210))
  t595 = (0xd * extract<7:0>(v7210))
  t596 = (0xe * extract<7:0>(v7210))
  t597 = (0xf * extract<7:0>(v7210))
  t598 = (0x10 * extract<7:0>(v7210))
  t599 = (0x11 * extract<7:0>(v7210))
  t600 = (0x12 * extract<7:0>(v7210))
  t601 = (0x13 * extract<7:0>(v7210))
  t602 = (0x14 * extract<7:0>(v7210))
  t603 = (0x15 * extract<7:0>(v7210))
  t604 = (0x16 * extract<7:0>(v7210))
  t605 = (0x17 * extract<7:0>(v7210))
  t606 = (0x18 * extract<7:0>(v7210))
  t607 = (0x19 * extract<7:0>(v7210))
  t608 = (0x1a * extract<7:0>(v7210))
  t609 = (0x1b * extract<7:0>(v7210))
  t610 = (0x1c * extract<7:0>(v7210))
  t611 = (0x1d * extract<7:0>(v7210))
  t612 = (0x1e * extract<7:0>(v7210))
  t613 = (0x1f * extract<7:0>(v7210))
  t614 = (0x20 * extract<7:0>(v7210))
  t615 = (0x21 * extract<7:0>(v7210))
  t616 = (0x22 * extract<7:0>(v7210))
  t617 = (0x23 * extract<7:0>(v7210))
  t618 = (0x24 * extract<7:0>(v7210))
  t619 = (0x25 * extract<7:0>(v7210))
  t620 = (0x26 * extract<7:0>(v7210))
  t621 = (0x27 * extract<7:0>(v7210))
  t622 = (0x28 * extract<7:0>(v7210))
  t623 = (0x29 * extract<7:0>(v7210))
  t624 = (0x2a * extract<7:0>(v7210))
  t625 = (0x2b * extract<7:0>(v7210))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14215ac12: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b47e3f: mov rbp, rsp
    rbp = v2770;

    // 0x142b47e49: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x142b47e51: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x142b47e66: add rax, qword ptr [r12 + 0x120]
    rax = t1;

    // 0x142b47e75: mov rcx, rsi
    rcx = v2813;

    // 0x142b47e78: sub rcx, rax
    rcx = t2;

    // 0x142b47e85: add rdi, rcx
    rdi = t3;

    // 0x142b47ec8: mov rcx, rdx
    rcx = v2901;

    // 0x142b47ecb: or rcx, r11
    rcx = v2852;

    // 0x142b47ed2: add rcx, rax
    rcx = v2805;

    // 0x142b47ee3: mov rdi, r9
    rdi = v2792;

    // 0x142b47ee6: xor rdi, rax
    rdi = v2946;

    // 0x142b47eed: mov rcx, rdi
    rcx = v2957;

    // 0x142b47ef4: mov rdx, rdi
    rdx = v2957;

    // 0x142b47f0b: mov r8, r9
    r8 = v2792;

    // 0x142b47f0e: mov r10, r9
    r10 = v2792;

    // 0x142b47f11: xor r8, rdi
    r8 = v2993;

    // 0x142b47f18: mov rcx, r8
    rcx = v3006;

    // 0x142b47f1f: mov r9, r8
    r9 = v3006;

    // 0x142b47f26: shr r9, cl
    r9 = v3021;

    // 0x142b47f58: mov r8, r10
    r8 = v2997;

    // 0x142b47f62: xor r8, rax
    r8 = v3086;

    // 0x142b47f69: mov rcx, r8
    rcx = v3108;

    // 0x142b47f70: mov r9, r8
    r9 = v3108;

    // 0x142b47faa: mov r9, r10
    r9 = v2997;

    // 0x142b47fad: xor r9, rax
    r9 = v3195;

    // 0x142b47fb4: mov rcx, r9
    rcx = v3206;

    // 0x142b47fbb: mov r10, r9
    r10 = v3206;

    // 0x142b47fec: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x142b47ffe: mov rbx, rdx
    rbx = v3292;

    // 0x142b48001: xor rbx, r10
    rbx = t4;

    // 0x142b48004: imul rbx, r10
    rbx = t5;

    // 0x142b48008: mov rcx, rbx
    rcx = v3305;

    // 0x142b4800b: shr rcx, 0x3c
    rcx = t6;

    // 0x142b4800f: mov rax, rbx
    rax = v3305;

    // 0x142b48012: shr rax, 0x20
    rax = t7;

    // 0x142b48016: shr rax, cl
    rax = t8;

    // 0x142b48019: xor rax, rbx
    rax = t9;

    // 0x142b4801c: imul rax, r10
    rax = t10;

    // 0x142b4802a: mov rbx, rdx
    rbx = v3292;

    // 0x142b4802d: xor rbx, r10
    rbx = t11;

    // 0x142b48030: imul rbx, r10
    rbx = t12;

    // 0x142b48034: mov rcx, rbx
    rcx = v3356;

    // 0x142b48037: shr rcx, 0x3c
    rcx = t13;

    // 0x142b4803b: mov r14, rbx
    r14 = v3356;

    // 0x142b4803e: shr r14, 0x20
    r14 = t14;

    // 0x142b48042: shr r14, cl
    r14 = t15;

    // 0x142b48045: xor r14, rbx
    r14 = t16;

    // 0x142b48048: imul r14, r10
    r14 = t17;

    // 0x142b4804c: xor rax, r14
    rax = t18;

    // 0x142b4804f: mov r15, r14
    r15 = v3392;

    // 0x142b4805c: mov rbx, rdx
    rbx = v3292;

    // 0x142b48063: xor rbx, r10
    rbx = t19;

    // 0x142b48066: imul rbx, r10
    rbx = t20;

    // 0x142b4806a: mov rcx, rbx
    rcx = v3427;

    // 0x142b4806d: shr rcx, 0x3c
    rcx = t21;

    // 0x142b48071: mov r14, rbx
    r14 = v3427;

    // 0x142b48074: shr r14, 0x20
    r14 = t22;

    // 0x142b48078: shr r14, cl
    r14 = t23;

    // 0x142b48085: xor rcx, rax
    rcx = t24;

    // 0x142b48088: xor r14, rbx
    r14 = t25;

    // 0x142b4808b: imul r14, r10
    r14 = t26;

    // 0x142b4808f: xor r14, r15
    r14 = t27;

    // 0x142b480a3: xor rax, r14
    rax = t28;

    // 0x142b480a6: or rax, rcx
    rax = t29;

    // 0x142b480b3: xor rdx, r10
    rdx = t30;

    // 0x142b480b6: imul rdx, r10
    rdx = t31;

    // 0x142b480ba: mov rcx, rdx
    rcx = v3519;

    // 0x142b480bd: shr rcx, 0x3c
    rcx = t32;

    // 0x142b480c1: mov r14, rdx
    r14 = v3519;

    // 0x142b480c4: shr r14, 0x20
    r14 = t33;

    // 0x142b480c8: shr r14, cl
    r14 = t34;

    // 0x142b480cb: xor r14, rdx
    r14 = t35;

    // 0x142b480ce: imul r14, r10
    r14 = t36;

    // 0x142b480d2: xor r14, r15
    r14 = t37;

    // 0x142b480df: xor rcx, r14
    rcx = t38;

    // 0x142b480eb: or rcx, rax
    rcx = t39;

    // 0x142b480ee: sete r10b
    r10 = t40;

    // 0x142b480fc: mov rax, qword ptr [rbp - 0x10]
    rax = v2901;

    // 0x142b48100: or rax, rcx
    rax = v3600;

    // 0x142b48107: or r8, rax
    r8 = v3193;

    // 0x142b4810d: or r8, r9
    r8 = v3640;

    // 0x142b4811a: or r8, r10
    r8 = v3647;

    // 0x142b48127: imul rax, r8
    rax = v3679;

    // 0x142b48138: imul rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142b4817c: mov rdx, rcx
    rdx = v3761;

    // 0x142b48183: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142b4819e: mov rsi, rcx
    rsi = v3796;

    // 0x142b481a1: imul rsi, rdx
    rsi = v3804;

    // 0x142b481c5: imul r8, qword ptr [rbp - 0x20]
    r8 = v3837;

    // 0x142b481dd: add r10, rcx
    r10 = v3885;

    // 0x142b481e5: mov r11, qword ptr [rbp - 0x90]
    r11 = v2997;

    // 0x142b481ec: mov rax, r11
    rax = v3903;

    // 0x142b481f9: mov r12, r11
    r12 = v3903;

    // 0x142b4820a: mov r15, r14
    r15 = v3941;

    // 0x142b48218: add r15, rbx
    r15 = v3954;

    // 0x142b48222: mov rcx, r8
    rcx = v3966;

    // 0x142b48229: add rcx, r15
    rcx = v3958;

    // 0x142b48239: mov rsi, rcx
    rsi = v3979;

    // 0x142b4829a: mov r12, rsi
    r12 = v3998;

    // 0x142b4835c: mov r12, qword ptr [rbp - 0x40]
    r12 = v2794;

    // 0x142b48363: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2673;

    // 0x142b4836a: mov rcx, qword ptr [r13 + 0xc0]
    rcx = v2390;

    // 0x142b4837e: mov rbx, rdx
    rbx = v4449;

    // 0x142b48388: mov rcx, qword ptr [r13 + 0x50]
    rcx = v2054;

    // 0x142b48396: mov r8, rcx
    r8 = v4511;

    // 0x142b48399: mov r9, rcx
    r9 = v4511;

    // 0x142b4839c: xor r8, rdi
    r8 = t41;

    // 0x142b4839f: imul r8, rdi
    r8 = t42;

    // 0x142b483a3: mov rcx, r8
    rcx = v4526;

    // 0x142b483a6: shr rcx, 0x3c
    rcx = t43;

    // 0x142b483aa: mov rdx, r8
    rdx = v4526;

    // 0x142b483ad: shr rdx, 0x20
    rdx = t44;

    // 0x142b483b1: shr rdx, cl
    rdx = t45;

    // 0x142b483c1: xor rdx, r8
    rdx = t46;

    // 0x142b483c4: imul rdx, rdi
    rdx = t47;

    // 0x142b483d2: mov rdi, r9
    rdi = v4517;

    // 0x142b483d5: mov r14, r9
    r14 = v4517;

    // 0x142b483d8: xor rdi, rax
    rdi = t48;

    // 0x142b483db: imul rdi, rax
    rdi = t49;

    // 0x142b483df: mov rcx, rdi
    rcx = v4589;

    // 0x142b483e2: shr rcx, 0x3c
    rcx = t50;

    // 0x142b483e6: mov r8, rdi
    r8 = v4589;

    // 0x142b483e9: shr r8, 0x20
    r8 = t51;

    // 0x142b483ed: shr r8, cl
    r8 = t52;

    // 0x142b483f0: xor r8, rdi
    r8 = t53;

    // 0x142b483f3: imul r8, rax
    r8 = t54;

    // 0x142b483f7: xor r8, rdx
    r8 = t55;

    // 0x142b48404: mov r11, r14
    r11 = v4580;

    // 0x142b48407: xor r11, r9
    r11 = t56;

    // 0x142b4840a: imul r11, r9
    r11 = t57;

    // 0x142b4840e: mov rcx, r11
    rcx = v4647;

    // 0x142b48411: shr rcx, 0x3c
    rcx = t58;

    // 0x142b48415: mov rax, r11
    rax = v4647;

    // 0x142b48418: shr rax, 0x20
    rax = t59;

    // 0x142b4841c: shr rax, cl
    rax = t60;

    // 0x142b48429: add rdi, r8
    rdi = t61;

    // 0x142b4842c: xor rax, r11
    rax = t62;

    // 0x142b4842f: imul rax, r9
    rax = t63;

    // 0x142b48433: xor rax, rdx
    rax = t64;

    // 0x142b48440: mov r9, r14
    r9 = v4580;

    // 0x142b4844a: xor r9, r8
    r9 = t65;

    // 0x142b4844d: imul r9, r8
    r9 = t66;

    // 0x142b48451: mov rcx, r9
    rcx = v4726;

    // 0x142b48454: shr rcx, 0x3c
    rcx = t67;

    // 0x142b48458: mov r11, r9
    r11 = v4726;

    // 0x142b4845b: shr r11, 0x20
    r11 = t68;

    // 0x142b4845f: shr r11, cl
    r11 = t69;

    // 0x142b4846c: xor rcx, rax
    rcx = t70;

    // 0x142b4846f: xor r11, r9
    r11 = t71;

    // 0x142b48472: imul r11, r8
    r11 = t72;

    // 0x142b48476: xor r11, rdx
    r11 = t73;

    // 0x142b48483: xor rax, r11
    rax = t74;

    // 0x142b48486: imul rsi, qword ptr [rbp - 0x20]
    rsi = v4557;

    // 0x142b48490: or rax, rcx
    rax = t75;

    // 0x142b48493: sete bl
    rbx = t76;

    // 0x142b484a0: mov r8, r14
    r8 = v4580;

    // 0x142b484a3: xor r8, rax
    r8 = t77;

    // 0x142b484a6: imul r8, rax
    r8 = t78;

    // 0x142b484aa: mov rcx, r8
    rcx = v4830;

    // 0x142b484ad: shr rcx, 0x3c
    rcx = t79;

    // 0x142b484b1: mov r9, r8
    r9 = v4830;

    // 0x142b484b4: shr r9, 0x20
    r9 = t80;

    // 0x142b484b8: shr r9, cl
    r9 = t81;

    // 0x142b484bb: xor r9, r8
    r9 = t82;

    // 0x142b484be: imul r9, rax
    r9 = t83;

    // 0x142b484c2: xor r9, rdx
    r9 = t84;

    // 0x142b484d5: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x142b484e0: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x142b484e8: mov rcx, qword ptr [r13 + 0x150]
    rcx = v2403;

    // 0x142b484f6: mov rdx, qword ptr [r13 + 0x158]
    rdx = v2059;

    // 0x142b484fd: mov rax, qword ptr [r13 + 0x170]
    rax = v2049;

    // 0x142b48515: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2927;

    // 0x142b48521: sete r15b
    r15 = t85;

    // 0x142b4852f: mov r9, rdx
    r9 = v4933;

    // 0x142b48532: xor r9, r8
    r9 = t86;

    // 0x142b48535: imul r9, r8
    r9 = t87;

    // 0x142b48539: mov rcx, r9
    rcx = v4978;

    // 0x142b4853c: shr rcx, 0x3c
    rcx = t88;

    // 0x142b48540: mov rax, r9
    rax = v4978;

    // 0x142b48543: shr rax, 0x20
    rax = t89;

    // 0x142b48547: shr rax, cl
    rax = t90;

    // 0x142b48558: and r15d, ebx
    r15 = t91;

    // 0x142b4855b: xor rax, r9
    rax = t92;

    // 0x142b4855e: imul rax, r8
    rax = t93;

    // 0x142b4856c: mov r8, rdx
    r8 = v4933;

    // 0x142b4856f: xor r8, rsi
    r8 = t94;

    // 0x142b48572: imul r8, rsi
    r8 = t95;

    // 0x142b48576: mov rcx, r8
    rcx = v5050;

    // 0x142b48579: shr rcx, 0x3c
    rcx = t96;

    // 0x142b4857d: mov r9, r8
    r9 = v5050;

    // 0x142b48580: shr r9, 0x20
    r9 = t97;

    // 0x142b48584: shr r9, cl
    r9 = t98;

    // 0x142b48587: xor r9, r8
    r9 = t99;

    // 0x142b4858a: imul r9, rsi
    r9 = t100;

    // 0x142b4858e: imul rdi, r15
    rdi = t101;

    // 0x142b48595: mov r14, r12
    r14 = v4458;

    // 0x142b48598: mov r12, qword ptr [rbp - 0x18]
    r12 = v3761;

    // 0x142b485ad: sub rsi, rdi
    rsi = t102;

    // 0x142b485b0: imul rsi, rcx
    rsi = v5120;

    // 0x142b485b4: xor r9, rax
    r9 = t103;

    // 0x142b485c1: xor r8, r9
    r8 = t104;

    // 0x142b485d2: mov r10, rdx
    r10 = v4933;

    // 0x142b485d5: xor r10, r9
    r10 = t105;

    // 0x142b485d8: imul r10, r9
    r10 = t106;

    // 0x142b485dc: mov rcx, r10
    rcx = v5163;

    // 0x142b485df: shr rcx, 0x3c
    rcx = t107;

    // 0x142b485e3: mov r11, r10
    r11 = v5163;

    // 0x142b485e6: shr r11, 0x20
    r11 = t108;

    // 0x142b485ea: shr r11, cl
    r11 = t109;

    // 0x142b485ed: xor r11, r10
    r11 = t110;

    // 0x142b485f0: imul r11, r9
    r11 = t111;

    // 0x142b485f4: xor r11, rax
    r11 = t112;

    // 0x142b48601: xor rcx, r11
    rcx = t113;

    // 0x142b48608: or rcx, r8
    rcx = t114;

    // 0x142b4860b: sete bl
    rbx = t115;

    // 0x142b48618: mov r9, rdx
    r9 = v4933;

    // 0x142b4861b: xor r9, r8
    r9 = t116;

    // 0x142b4861e: imul r9, r8
    r9 = t117;

    // 0x142b48622: mov rcx, r9
    rcx = v5243;

    // 0x142b48625: shr rcx, 0x3c
    rcx = t118;

    // 0x142b48629: mov r10, r9
    r10 = v5243;

    // 0x142b4862c: shr r10, 0x20
    r10 = t119;

    // 0x142b48630: shr r10, cl
    r10 = t120;

    // 0x142b48633: xor r10, r9
    r10 = t121;

    // 0x142b48636: imul r10, r8
    r10 = t122;

    // 0x142b4863a: mov r11, r12
    r11 = v5098;

    // 0x142b4863d: and r11b, bl
    r11 = t123;

    // 0x142b48640: xor r10, rax
    r10 = t124;

    // 0x142b48652: sete bl
    rbx = t125;

    // 0x142b48663: xor rdx, r8
    rdx = t126;

    // 0x142b48666: imul rdx, r8
    rdx = t127;

    // 0x142b4866a: mov rcx, rdx
    rcx = v5331;

    // 0x142b4866d: shr rcx, 0x3c
    rcx = t128;

    // 0x142b48671: mov r9, rdx
    r9 = v5331;

    // 0x142b48674: shr r9, 0x20
    r9 = t129;

    // 0x142b48678: shr r9, cl
    r9 = t130;

    // 0x142b4867b: movzx ecx, r11b
    rcx = t131;

    // 0x142b4867f: and ebx, ecx
    rbx = t132;

    // 0x142b48681: xor r9, rdx
    r9 = t133;

    // 0x142b48684: imul r9, r8
    r9 = t134;

    // 0x142b48688: xor r9, rax
    r9 = t135;

    // 0x142b48692: add rsi, rdi
    rsi = t136;

    // 0x142b48695: mov rax, r9
    rax = v5383;

    // 0x142b48698: sub rax, rsi
    rax = t137;

    // 0x142b486a5: add rdi, rax
    rdi = t138;

    // 0x142b486a8: imul rdi, rbx
    rdi = t139;

    // 0x142b486ac: add rdi, rsi
    rdi = t140;

    // 0x142b486b6: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2871;

    // 0x142b486cb: sub rax, rdi
    rax = t141;

    // 0x142b486ce: imul rax, r10
    rax = v5467;

    // 0x142b486d6: mov rax, qword ptr [rbp - 0x60]
    rax = v3175;

    // 0x142b486e6: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3277;

    // 0x142b486fa: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2997;

    // 0x142b48701: xor rdi, rax
    rdi = v5530;

    // 0x142b48708: mov rcx, rdi
    rcx = v5541;

    // 0x142b4870f: mov r9, rdi
    r9 = v5541;

    // 0x142b48716: shr r9, cl
    r9 = v5556;

    // 0x142b48733: or rcx, qword ptr [rbp - 0x10]
    rcx = v3615;

    // 0x142b48737: mov rax, rsi
    rax = v5512;

    // 0x142b4873a: or rax, qword ptr [rbp - 0x98]
    rax = v3654;

    // 0x142b48741: or rcx, rax
    rcx = v5619;

    // 0x142b48744: mov r11, qword ptr [rbp - 0x78]
    r11 = v3292;

    // 0x142b48748: mov rax, qword ptr [rbp - 0xd0]
    rax = v4935;

    // 0x142b4874f: sub rax, r11
    rax = t142;

    // 0x142b48756: mov rsi, rcx
    rsi = v5645;

    // 0x142b48759: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4580;

    // 0x142b48760: mov rax, qword ptr [rbp - 0x30]
    rax = v4907;

    // 0x142b48764: sub rax, r14
    rax = t143;

    // 0x142b4877c: imul r8, r15
    r8 = t144;

    // 0x142b4878a: add rdi, r8
    rdi = t145;

    // 0x142b4878d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5100;

    // 0x142b48791: imul rdi, rdx
    rdi = v5693;

    // 0x142b48799: or rdx, r15
    rdx = t146;

    // 0x142b4879c: mov r13, rdx
    r13 = v5718;

    // 0x142b487a6: or r13, rbx
    r13 = t147;

    // 0x142b487a9: imul r13, rax
    r13 = t148;

    // 0x142b487ad: mov rax, qword ptr [rbp - 0x28]
    rax = v4952;

    // 0x142b487b1: sub rax, r14
    rax = t149;

    // 0x142b487b4: sub rax, r13
    rax = t150;

    // 0x142b487b7: imul rax, r10
    rax = v5759;

    // 0x142b487bf: or rdx, r10
    rdx = t151;

    // 0x142b487c6: sub r8, rdi
    r8 = t152;

    // 0x142b487d3: add rcx, r8
    rcx = t153;

    // 0x142b487d6: imul rcx, rbx
    rcx = t154;

    // 0x142b487de: sub r8, rcx
    r8 = t155;

    // 0x142b487eb: add rcx, r8
    rcx = t156;

    // 0x142b487ee: imul rcx, r10
    rcx = v5843;

    // 0x142b487fc: or cl, byte ptr [rbp - 0x48]
    rcx = t157;

    // 0x142b487ff: mov al, byte ptr [rbp - 1]
    rax = t158;

    // 0x142b48802: or al, byte ptr [rbp - 0x58]
    rax = t159;

    // 0x142b48805: or al, cl
    rax = t160;

    // 0x142b48807: mov rdi, r9
    rdi = v5581;

    // 0x142b4880a: sub rdi, qword ptr [rbp - 0x18]
    rdi = t161;

    // 0x142b4880e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5475;

    // 0x142b48812: sub rdi, rdx
    rdi = t162;

    // 0x142b48822: imul rcx, r11
    rcx = t163;

    // 0x142b4882a: movzx r10d, al
    r10 = t164;

    // 0x142b4882e: mov rbx, r10
    rbx = v5944;

    // 0x142b48831: imul rbx, r11
    rbx = t165;

    // 0x142b4883f: mov rax, rbx
    rax = v5948;

    // 0x142b48842: imul rax, r9
    rax = t166;

    // 0x142b48854: imul r12, r11
    r12 = t167;

    // 0x142b48858: imul r9, r11
    r9 = t168;

    // 0x142b4885c: add rsi, r11
    rsi = v5633;

    // 0x142b4886d: xor r11, rax
    r11 = t169;

    // 0x142b48870: imul r11, rax
    r11 = t170;

    // 0x142b48874: mov rcx, r11
    rcx = v6009;

    // 0x142b48877: shr rcx, 0x3c
    rcx = t171;

    // 0x142b4887b: mov r15, r11
    r15 = v6009;

    // 0x142b4887e: shr r15, 0x20
    r15 = t172;

    // 0x142b48882: shr r15, cl
    r15 = t173;

    // 0x142b4888f: add rcx, rdi
    rcx = t174;

    // 0x142b48892: xor r15, r11
    r15 = t175;

    // 0x142b48895: imul r15, rax
    r15 = t176;

    // 0x142b48899: xor r15, qword ptr [rbp - 0x88]
    r15 = t177;

    // 0x142b488a0: mov r14, qword ptr [rbp - 0x38]
    r14 = v5512;

    // 0x142b488a8: lea rdi, [rdx + rcx]
    rdi = v5908;

    // 0x142b488ac: mov rsi, rdx
    rsi = v5908;

    // 0x142b488af: mov r11, qword ptr [rbp - 0x18]
    r11 = v5433;

    // 0x142b488b3: add rdi, r11
    rdi = t178;

    // 0x142b488c0: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4894;

    // 0x142b488ca: add rax, r15
    rax = t179;

    // 0x142b488d1: sub r15, r11
    r15 = t180;

    // 0x142b488d4: sub r15, rsi
    r15 = t181;

    // 0x142b488d7: sub r15, rcx
    r15 = v6125;

    // 0x142b488e4: sub rcx, rdi
    rcx = t182;

    // 0x142b488e7: mov rax, qword ptr [rbp - 0xf8]
    rax = v3600;

    // 0x142b488f2: sub r15, rcx
    r15 = v6133;

    // 0x142b488ff: add r11, r15
    r11 = t183;

    // 0x142b48902: add rdi, rdx
    rdi = t184;

    // 0x142b48905: add rdi, rcx
    rdi = v6175;

    // 0x142b48912: add rcx, rdi
    rcx = t185;

    // 0x142b4891d: add rcx, r11
    rcx = v6193;

    // 0x142b48931: mov r11, rdx
    r11 = v6088;

    // 0x142b48934: imul rdi, qword ptr [rbp - 0xa0]
    rdi = t186;

    // 0x142b4893c: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5581;

    // 0x142b48943: sub rcx, rdi
    rcx = t187;

    // 0x142b48950: add rdx, rcx
    rdx = t188;

    // 0x142b48957: add rdx, rdi
    rdx = v6236;

    // 0x142b48964: sub rsi, rdx
    rsi = t189;

    // 0x142b48967: mov rdi, rax
    rdi = v6151;

    // 0x142b4896e: add rdx, r11
    rdx = t190;

    // 0x142b48971: add rdx, rsi
    rdx = v6288;

    // 0x142b48974: sub r8, qword ptr [rbp - 0x20]
    r8 = t191;

    // 0x142b48982: add rax, r8
    rax = t192;

    // 0x142b4898d: sub r8, rax
    r8 = v6304;

    // 0x142b4899a: add r15, r8
    r15 = t193;

    // 0x142b489a1: mov rsi, rdi
    rsi = v6282;

    // 0x142b489a4: sub r8, r15
    r8 = v6337;

    // 0x142b489b1: add rdi, r8
    rdi = t194;

    // 0x142b489be: sub r14, rdx
    r14 = t195;

    // 0x142b489c1: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3654;

    // 0x142b489de: mov rax, qword ptr [rbp - 0x10]
    rax = v6098;

    // 0x142b489f5: or rcx, rsi
    rcx = v6359;

    // 0x142b489f8: mov rax, qword ptr [rbp - 0xa8]
    rax = v4580;

    // 0x142b489ff: lea r11, [rax + r13]
    r11 = t196;

    // 0x142b48a03: mov rax, qword ptr [rbp - 0x30]
    rax = v5655;

    // 0x142b48a07: sub rax, r13
    rax = t197;

    // 0x142b48a0a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5767;

    // 0x142b48a0e: add r11, rsi
    r11 = t198;

    // 0x142b48a11: sub rax, rsi
    rax = t199;

    // 0x142b48a22: imul rbx, rax
    rbx = t200;

    // 0x142b48a26: add r12, rbx
    r12 = t201;

    // 0x142b48a29: add r9, rbx
    r9 = t202;

    // 0x142b48a2c: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4920;

    // 0x142b48a33: imul r10, rdi
    r10 = t203;

    // 0x142b48a41: mov r8, r10
    r8 = v6518;

    // 0x142b48a44: imul r10, rax
    r10 = t204;

    // 0x142b48a4c: imul r13, rdi
    r13 = t205;

    // 0x142b48a5a: imul rax, rdi
    rax = t206;

    // 0x142b48a5e: add rax, r10
    rax = t207;

    // 0x142b48a6b: imul rdi, rsi
    rdi = t208;

    // 0x142b48a6f: add rdi, r10
    rdi = t209;

    // 0x142b48a72: mov r10, qword ptr [rbp - 0x38]
    r10 = v5512;

    // 0x142b48a7a: sub r9, r12
    r9 = v6508;

    // 0x142b48a81: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5782;

    // 0x142b48a85: or rsi, rcx
    rsi = v6582;

    // 0x142b48a8c: sub rdi, rax
    rdi = v6556;

    // 0x142b48a93: or rcx, r10
    rcx = v6564;

    // 0x142b48a96: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6475;

    // 0x142b48a9e: add rbx, r11
    rbx = v6467;

    // 0x142b48aa1: mov rcx, rbx
    rcx = v6620;

    // 0x142b48aa4: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2673;

    // 0x142b48aab: mov r11, qword ptr [rbp - 0x78]
    r11 = v6205;

    // 0x142b48ab6: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5956;

    // 0x142b48aba: add rcx, qword ptr [rbp - 0x58]
    rcx = t210;

    // 0x142b48abe: add rcx, r12
    rcx = v6658;

    // 0x142b48ac1: add r9, rcx
    r9 = v6666;

    // 0x142b48acb: mov rcx, r10
    rcx = v6564;

    // 0x142b48ace: or rcx, qword ptr [rbp - 0xa0]
    rcx = v5365;

    // 0x142b48ad5: or rcx, rsi
    rcx = t211;

    // 0x142b48ad8: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2997;

    // 0x142b48adf: mov r9, qword ptr [rbp - 0xe8]
    r9 = v4449;

    // 0x142b48ae9: imul rsi, rcx
    rsi = t212;

    // 0x142b48aed: add rsi, r9
    rsi = t213;

    // 0x142b48af7: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3695;

    // 0x142b48b0f: imul r8, rcx
    r8 = t214;

    // 0x142b48b13: add r8, r13
    r8 = t215;

    // 0x142b48b16: add r8, rax
    r8 = v6763;

    // 0x142b48b19: add rdi, r8
    rdi = v6771;

    // 0x142b48b23: mov rax, qword ptr [rbp - 0x80]
    rax = v5981;

    // 0x142b48b38: add rax, rdx
    rax = t216;

    // 0x142b48b3b: add rax, r14
    rax = v6813;

    // 0x142b48b4f: add rax, qword ptr [rbp - 0x48]
    rax = v6840;

    // 0x142b48b64: add rax, qword ptr [rbp - 0x10]
    rax = v6861;

    // 0x142b48b80: add rax, qword ptr [rbp - 0xd8]
    rax = t217;

    // 0x142b48b8e: mov r12, rbx
    r12 = v6630;

    // 0x142b48b9b: imul rax, qword ptr [rbp - 0xc8]
    rax = t218;

    // 0x142b48ba3: add rax, qword ptr [rbp - 0xf0]
    rax = t219;

    // 0x142b48baa: add rax, qword ptr [rbp - 0x70]
    rax = t220;

    // 0x142b48bae: add rax, qword ptr [rbp - 0x68]
    rax = t221;

    // 0x142b48bb2: add rax, qword ptr [rbp - 0x20]
    rax = t222;

    // 0x142b48bb6: add rax, qword ptr [rbp - 0x18]
    rax = v6943;

    // 0x142b48bba: add rax, r15
    rax = v6951;

    // 0x142b48bbd: add rax, qword ptr [rbp - 0x88]
    rax = v6959;

    // 0x142b48bce: add rcx, rax
    rcx = t223;

    // 0x142b48bd1: add rcx, r11
    rcx = t224;

    // 0x142b48bdb: pop rbp
    rbp = v2057;

    // 0x140410eca: mov rsp, r12
    rsp = v6911;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6628;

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
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6674;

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
    rax = v6725;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6744;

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
    rbx = v6779;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6798;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v7019;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v7019;

    // 0x140016112: imul r9, r8
    r9 = t225;

    // 0x140016116: mov r10, r9
    r10 = v7135;

    // 0x140016119: shr r10, 0x20
    r10 = t226;

    // 0x14001611d: mov rcx, r9
    rcx = v7135;

    // 0x140016120: shr rcx, 0x3c
    rcx = t227;

    // 0x140016124: shr r10, cl
    r10 = t228;

    // 0x140016127: xor r10, r9
    r10 = t229;

    // 0x14001612a: imul r10, r8
    r10 = t230;

    // 0x14001612e: xor r10, rax
    r10 = t231;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t232;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t233;

    // 0x140016155: xor rcx, rax
    rcx = t234;

    // 0x140016158: xor rcx, rdx
    rcx = t235;

    // 0x140016165: imul rax, r10
    rax = t236;

    // 0x140016170: sub rdx, rax
    rdx = t237;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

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

    // 0x140466443: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14215ac23: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14215ac34: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142b47e3e: push rbp
    *(uint8_t*)0x7fff001fee37 = t294;
    *(uint8_t*)0x7fff001fee36 = t295;
    *(uint8_t*)0x7fff001fee35 = t296;
    *(uint8_t*)0x7fff001fee34 = t297;
    *(uint8_t*)0x7fff001fee33 = t298;
    *(uint8_t*)0x7fff001fee32 = t299;
    *(uint8_t*)0x7fff001fee31 = t300;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b47e95: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xef1dbce3cdfdfc3e;

    // 0x142b47ea8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2684ed27f4b3b9e8;

    // 0x142b47eae: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2871;

    // 0x142b47ebe: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2684ed27f4b3b9e7;

    // 0x142b47ec4: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2901;

    // 0x142b47ed5: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t322;
    *(uint8_t*)0x7fff001fee0e = t323;
    *(uint8_t*)0x7fff001fee0d = t324;
    *(uint8_t*)0x7fff001fee0c = t325;
    *(uint8_t*)0x7fff001fee0b = t326;
    *(uint8_t*)0x7fff001fee0a = t327;
    *(uint8_t*)0x7fff001fee09 = t328;
    *(uint64_t*)0x7fff001fee08 = v2927;

    // 0x142b47f46: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3066;

    // 0x142b47f5b: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2997;

    // 0x142b47f84: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3035;

    // 0x142b47f98: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3175;

    // 0x142b47fde: cmp r10, rax
    *(bytes<0>*)<sym> = 0x96152ea42466b092;

    // 0x142b47fe4: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3277;

    // 0x142b4805f: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t329;
    *(uint8_t*)0x7fff001fedbe = t330;
    *(uint8_t*)0x7fff001fedbd = t331;
    *(uint8_t*)0x7fff001fedbc = t332;
    *(uint8_t*)0x7fff001fedbb = t333;
    *(uint8_t*)0x7fff001fedba = t334;
    *(uint8_t*)0x7fff001fedb9 = t335;
    *(uint64_t*)0x7fff001fedb8 = v3292;

    // 0x142b48092: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t336;
    *(uint8_t*)0x7fff001fedae = t337;
    *(uint8_t*)0x7fff001fedad = t338;
    *(uint8_t*)0x7fff001fedac = t339;
    *(uint8_t*)0x7fff001fedab = t340;
    *(uint8_t*)0x7fff001fedaa = t341;
    *(uint8_t*)0x7fff001feda9 = t342;
    *(uint64_t*)0x7fff001feda8 = v3403;

    // 0x142b480f5: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3600;

    // 0x142b48103: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3615;

    // 0x142b48113: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3654;

    // 0x142b48141: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t343;
    *(uint8_t*)0x7fff001fed36 = t344;
    *(uint8_t*)0x7fff001fed35 = t345;
    *(uint8_t*)0x7fff001fed34 = t346;
    *(uint8_t*)0x7fff001fed33 = t347;
    *(uint8_t*)0x7fff001fed32 = t348;
    *(uint8_t*)0x7fff001fed31 = t349;
    *(uint64_t*)0x7fff001fed30 = v3695;

    // 0x142b4815f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x751837522d1457cd;

    // 0x142b48172: cmp r13, rax
    *(bytes<0>*)<sym> = 0x751837522d1457ce;

    // 0x142b48175: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v2794;

    // 0x142b4817f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3761;

    // 0x142b481f2: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x142b4826b: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b482a4: cmp rbx, r15
    *(bytes<0>*)<sym> = v3954;

    // 0x142b482ab: cmp rsi, r15
    *(bytes<0>*)<sym> = v3998;

    // 0x142b482c0: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b48300: test r12d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b4830c: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b48313: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b4831e: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b48371: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v4469;

    // 0x142b48381: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xb4;
    *(uint8_t*)0x7fff001fed4e = 0x73;
    *(uint8_t*)0x7fff001fed4d = 0xee;
    *(uint8_t*)0x7fff001fed4c = 0x7a;
    *(uint8_t*)0x7fff001fed4b = 0xc7;
    *(uint8_t*)0x7fff001fed4a = 0xc8;
    *(uint8_t*)0x7fff001fed49 = 0xba;
    *(uint64_t*)0x7fff001fed48 = v4449;

    // 0x142b48443: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t350;
    *(uint8_t*)0x7fff001fed8e = t351;
    *(uint8_t*)0x7fff001fed8d = t352;
    *(uint8_t*)0x7fff001fed8c = t353;
    *(uint8_t*)0x7fff001fed8b = t354;
    *(uint8_t*)0x7fff001fed8a = t355;
    *(uint8_t*)0x7fff001fed89 = t356;
    *(uint64_t*)0x7fff001fed88 = v4580;

    // 0x142b484d2: cmp r9, rax
    *(bytes<0>*)<sym> = t357;

    // 0x142b484d9: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xe7;
    *(uint8_t*)0x7fff001fed86 = 0xb4;
    *(uint8_t*)0x7fff001fed85 = 0xba;
    *(uint8_t*)0x7fff001fed84 = 0x53;
    *(uint8_t*)0x7fff001fed83 = 0x3;
    *(uint8_t*)0x7fff001fed82 = 0x9;
    *(uint8_t*)0x7fff001fed81 = 0x70;
    *(uint64_t*)0x7fff001fed80 = v4894;

    // 0x142b484e4: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t358;
    *(uint8_t*)0x7fff001fee06 = t359;
    *(uint8_t*)0x7fff001fee05 = t360;
    *(uint8_t*)0x7fff001fee04 = t361;
    *(uint8_t*)0x7fff001fee03 = t362;
    *(uint8_t*)0x7fff001fee02 = t363;
    *(uint8_t*)0x7fff001fee01 = t364;
    *(uint64_t*)0x7fff001fee00 = v4907;

    // 0x142b484ef: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t365;
    *(uint8_t*)0x7fff001fed56 = t366;
    *(uint8_t*)0x7fff001fed55 = t367;
    *(uint8_t*)0x7fff001fed54 = t368;
    *(uint8_t*)0x7fff001fed53 = t369;
    *(uint8_t*)0x7fff001fed52 = t370;
    *(uint8_t*)0x7fff001fed51 = t371;
    *(uint64_t*)0x7fff001fed50 = v4920;

    // 0x142b48504: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t372;
    *(uint8_t*)0x7fff001fed66 = t373;
    *(uint8_t*)0x7fff001fed65 = t374;
    *(uint8_t*)0x7fff001fed64 = t375;
    *(uint8_t*)0x7fff001fed63 = t376;
    *(uint8_t*)0x7fff001fed62 = t377;
    *(uint8_t*)0x7fff001fed61 = t378;
    *(uint64_t*)0x7fff001fed60 = v4935;

    // 0x142b4851d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4952;

    // 0x142b48554: mov qword ptr [rcx + r10], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v4795;

    // 0x142b48558: and r15d, ebx
    *(bytes<0>*)<sym> = t379;

    // 0x142b4859f: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5100;

    // 0x142b4864f: cmp r10, rcx
    *(bytes<0>*)<sym> = t380;

    // 0x142b48655: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t381;
    *(uint8_t*)0x7fff001fee2f = t381;

    // 0x142b4867b: movzx ecx, r11b
    *(bytes<0>*)<sym> = t382;
    *(bytes<0>*)<sym> = t383;

    // 0x142b4867f: and ebx, ecx
    *(bytes<0>*)<sym> = t384;

    // 0x142b4868b: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t385;
    *(uint8_t*)0x7fff001fed5e = t386;
    *(uint8_t*)0x7fff001fed5d = t387;
    *(uint8_t*)0x7fff001fed5c = t388;
    *(uint8_t*)0x7fff001fed5b = t389;
    *(uint8_t*)0x7fff001fed5a = t390;
    *(uint8_t*)0x7fff001fed59 = t391;
    *(uint64_t*)0x7fff001fed58 = v5383;

    // 0x142b486af: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t392;
    *(uint8_t*)0x7fff001fee1e = t393;
    *(uint8_t*)0x7fff001fee1d = t394;
    *(uint8_t*)0x7fff001fee1c = t395;
    *(uint8_t*)0x7fff001fee1b = t396;
    *(uint8_t*)0x7fff001fee1a = t397;
    *(uint8_t*)0x7fff001fee19 = t398;
    *(uint64_t*)0x7fff001fee18 = v5433;

    // 0x142b486d2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t399;
    *(uint8_t*)0x7fff001fedf6 = t400;
    *(uint8_t*)0x7fff001fedf5 = t401;
    *(uint8_t*)0x7fff001fedf4 = t402;
    *(uint8_t*)0x7fff001fedf3 = t403;
    *(uint8_t*)0x7fff001fedf2 = t404;
    *(uint8_t*)0x7fff001fedf1 = t405;
    *(uint64_t*)0x7fff001fedf0 = v5475;

    // 0x142b486ec: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5512;

    // 0x142b48724: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0xda;
    *(uint8_t*)0x7fff001fed76 = 0xbe;
    *(uint8_t*)0x7fff001fed75 = 0x2e;
    *(uint8_t*)0x7fff001fed74 = 0x7f;
    *(uint8_t*)0x7fff001fed73 = 0xa2;
    *(uint8_t*)0x7fff001fed72 = 0xe6;
    *(uint8_t*)0x7fff001fed71 = 0x8c;
    *(uint64_t*)0x7fff001fed70 = v5581;

    // 0x142b48767: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t406;
    *(uint8_t*)0x7fff001fee06 = t407;
    *(uint8_t*)0x7fff001fee05 = t408;
    *(uint8_t*)0x7fff001fee04 = t409;
    *(uint8_t*)0x7fff001fee03 = t410;
    *(uint8_t*)0x7fff001fee02 = t411;
    *(uint8_t*)0x7fff001fee01 = t412;
    *(uint64_t*)0x7fff001fee00 = v5655;

    // 0x142b48775: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t413;
    *(uint8_t*)0x7fff001fed6e = t414;
    *(uint8_t*)0x7fff001fed6d = t415;
    *(uint8_t*)0x7fff001fed6c = t416;
    *(uint8_t*)0x7fff001fed6b = t417;
    *(uint8_t*)0x7fff001fed6a = t418;
    *(uint8_t*)0x7fff001fed69 = t419;
    *(uint64_t*)0x7fff001fed68 = v5021;

    // 0x142b48795: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t420;
    *(uint8_t*)0x7fff001fedc6 = t421;
    *(uint8_t*)0x7fff001fedc5 = t422;
    *(uint8_t*)0x7fff001fedc4 = t423;
    *(uint8_t*)0x7fff001fedc3 = t424;
    *(uint8_t*)0x7fff001fedc2 = t425;
    *(uint8_t*)0x7fff001fedc1 = t426;
    *(uint64_t*)0x7fff001fedc0 = v5703;

    // 0x142b4879f: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t427;
    *(uint8_t*)0x7fff001fed96 = t428;
    *(uint8_t*)0x7fff001fed95 = t429;
    *(uint8_t*)0x7fff001fed94 = t430;
    *(uint8_t*)0x7fff001fed93 = t431;
    *(uint8_t*)0x7fff001fed92 = t432;
    *(uint8_t*)0x7fff001fed91 = t433;
    *(uint64_t*)0x7fff001fed90 = v5365;

    // 0x142b487bb: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t434;
    *(uint8_t*)0x7fff001fee0e = t435;
    *(uint8_t*)0x7fff001fee0d = t436;
    *(uint8_t*)0x7fff001fee0c = t437;
    *(uint8_t*)0x7fff001fee0b = t438;
    *(uint8_t*)0x7fff001fee0a = t439;
    *(uint8_t*)0x7fff001fee09 = t440;
    *(uint64_t*)0x7fff001fee08 = v5767;

    // 0x142b487c2: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t441;
    *(uint8_t*)0x7fff001fedd6 = t442;
    *(uint8_t*)0x7fff001fedd5 = t443;
    *(uint8_t*)0x7fff001fedd4 = t444;
    *(uint8_t*)0x7fff001fedd3 = t445;
    *(uint8_t*)0x7fff001fedd2 = t446;
    *(uint8_t*)0x7fff001fedd1 = t447;
    *(uint64_t*)0x7fff001fedd0 = v5782;

    // 0x142b487da: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t448;
    *(uint8_t*)0x7fff001fedce = t449;
    *(uint8_t*)0x7fff001fedcd = t450;
    *(uint8_t*)0x7fff001fedcc = t451;
    *(uint8_t*)0x7fff001fedcb = t452;
    *(uint8_t*)0x7fff001fedca = t453;
    *(uint8_t*)0x7fff001fedc9 = t454;
    *(uint64_t*)0x7fff001fedc8 = v5818;

    // 0x142b487f2: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t455;
    *(uint8_t*)0x7fff001fee16 = t456;
    *(uint8_t*)0x7fff001fee15 = t457;
    *(uint8_t*)0x7fff001fee14 = t458;
    *(uint8_t*)0x7fff001fee13 = t459;
    *(uint8_t*)0x7fff001fee12 = t460;
    *(uint8_t*)0x7fff001fee11 = t461;
    *(uint64_t*)0x7fff001fee10 = v5851;

    // 0x142b48826: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t462;
    *(uint8_t*)0x7fff001fedde = t463;
    *(uint8_t*)0x7fff001feddd = t464;
    *(uint8_t*)0x7fff001feddc = t465;
    *(uint8_t*)0x7fff001feddb = t466;
    *(uint8_t*)0x7fff001fedda = t467;
    *(uint8_t*)0x7fff001fedd9 = t468;
    *(uint64_t*)0x7fff001fedd8 = v5927;

    // 0x142b4882a: movzx r10d, al
    *(bytes<0>*)<sym> = t469;
    *(bytes<0>*)<sym> = t470;

    // 0x142b48846: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t471;
    *(uint8_t*)0x7fff001fede6 = t472;
    *(uint8_t*)0x7fff001fede5 = t473;
    *(uint8_t*)0x7fff001fede4 = t474;
    *(uint8_t*)0x7fff001fede3 = t475;
    *(uint8_t*)0x7fff001fede2 = t476;
    *(uint8_t*)0x7fff001fede1 = t477;
    *(uint64_t*)0x7fff001fede0 = v5956;

    // 0x142b4885f: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t478;
    *(uint8_t*)0x7fff001fedb6 = t479;
    *(uint8_t*)0x7fff001fedb5 = t480;
    *(uint8_t*)0x7fff001fedb4 = t481;
    *(uint8_t*)0x7fff001fedb3 = t482;
    *(uint8_t*)0x7fff001fedb2 = t483;
    *(uint8_t*)0x7fff001fedb1 = t484;
    *(uint64_t*)0x7fff001fedb0 = v5981;

    // 0x142b488cd: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t485;
    *(uint8_t*)0x7fff001fee26 = t486;
    *(uint8_t*)0x7fff001fee25 = t487;
    *(uint8_t*)0x7fff001fee24 = t488;
    *(uint8_t*)0x7fff001fee23 = t489;
    *(uint8_t*)0x7fff001fee22 = t490;
    *(uint8_t*)0x7fff001fee21 = t491;
    *(uint64_t*)0x7fff001fee20 = v6098;

    // 0x142b48920: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t492;
    *(uint8_t*)0x7fff001fedbe = t493;
    *(uint8_t*)0x7fff001fedbd = t494;
    *(uint8_t*)0x7fff001fedbc = t495;
    *(uint8_t*)0x7fff001fedbb = t496;
    *(uint8_t*)0x7fff001fedba = t497;
    *(uint8_t*)0x7fff001fedb9 = t498;
    *(uint64_t*)0x7fff001fedb8 = v6205;

    // 0x142b48989: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6322;

    // 0x142b489da: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6397;

    // 0x142b489e6: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6414;

    // 0x142b489ee: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6429;

    // 0x142b48a14: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t499;
    *(uint8_t*)0x7fff001fee06 = t500;
    *(uint8_t*)0x7fff001fee05 = t501;
    *(uint8_t*)0x7fff001fee04 = t502;
    *(uint8_t*)0x7fff001fee03 = t503;
    *(uint8_t*)0x7fff001fee02 = t504;
    *(uint8_t*)0x7fff001fee01 = t505;
    *(uint64_t*)0x7fff001fee00 = v6475;

    // 0x142b48aaf: mov qword ptr [rbx], r11
    *(uint8_t*)0x7fff001fee47 = t506;
    *(uint8_t*)0x7fff001fee46 = t507;
    *(uint8_t*)0x7fff001fee45 = t508;
    *(uint8_t*)0x7fff001fee44 = t509;
    *(uint8_t*)0x7fff001fee43 = t510;
    *(uint8_t*)0x7fff001fee42 = t511;
    *(uint8_t*)0x7fff001fee41 = t512;
    *(uint64_t*)0x7fff001fee40 = v6632;

    // 0x142b48ab2: mov qword ptr [rbx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t513;
    *(uint8_t*)0x7fff001fee4e = t514;
    *(uint8_t*)0x7fff001fee4d = t515;
    *(uint8_t*)0x7fff001fee4c = t516;
    *(uint8_t*)0x7fff001fee4b = t517;
    *(uint8_t*)0x7fff001fee4a = t518;
    *(uint8_t*)0x7fff001fee49 = t519;
    *(uint64_t*)0x7fff001fee48 = v6628;

    // 0x142b48ac4: mov qword ptr [rbx + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t520;
    *(uint8_t*)0x7fff001feece = t521;
    *(uint8_t*)0x7fff001feecd = t522;
    *(uint8_t*)0x7fff001feecc = t523;
    *(uint8_t*)0x7fff001feecb = t524;
    *(uint8_t*)0x7fff001feeca = t525;
    *(uint8_t*)0x7fff001feec9 = t526;
    *(uint64_t*)0x7fff001feec8 = v6674;

    // 0x142b48af0: mov qword ptr [rbx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t527;
    *(uint8_t*)0x7fff001fef36 = t528;
    *(uint8_t*)0x7fff001fef35 = t529;
    *(uint8_t*)0x7fff001fef34 = t530;
    *(uint8_t*)0x7fff001fef33 = t531;
    *(uint8_t*)0x7fff001fef32 = t532;
    *(uint8_t*)0x7fff001fef31 = t533;
    *(uint64_t*)0x7fff001fef30 = v6725;

    // 0x142b48afe: mov qword ptr [rbx + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t534;
    *(uint8_t*)0x7fff001fef46 = t535;
    *(uint8_t*)0x7fff001fef45 = t536;
    *(uint8_t*)0x7fff001fef44 = t537;
    *(uint8_t*)0x7fff001fef43 = t538;
    *(uint8_t*)0x7fff001fef42 = t539;
    *(uint8_t*)0x7fff001fef41 = t540;
    *(uint64_t*)0x7fff001fef40 = v6744;

    // 0x142b48b1c: mov qword ptr [rbx + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t541;
    *(uint8_t*)0x7fff001fef96 = t542;
    *(uint8_t*)0x7fff001fef95 = t543;
    *(uint8_t*)0x7fff001fef94 = t544;
    *(uint8_t*)0x7fff001fef93 = t545;
    *(uint8_t*)0x7fff001fef92 = t546;
    *(uint8_t*)0x7fff001fef91 = t547;
    *(uint64_t*)0x7fff001fef90 = v6779;

    // 0x142b48b27: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t548;
    *(uint8_t*)0x7fff001fefb6 = t549;
    *(uint8_t*)0x7fff001fefb5 = t550;
    *(uint8_t*)0x7fff001fefb4 = t551;
    *(uint8_t*)0x7fff001fefb3 = t552;
    *(uint8_t*)0x7fff001fefb2 = t553;
    *(uint8_t*)0x7fff001fefb1 = t554;
    *(uint64_t*)0x7fff001fefb0 = v6798;

    // 0x142b48b3e: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t555;
    *(uint8_t*)0x7fff001fefde = t556;
    *(uint8_t*)0x7fff001fefdd = t557;
    *(uint8_t*)0x7fff001fefdc = t558;
    *(uint8_t*)0x7fff001fefdb = t559;
    *(uint8_t*)0x7fff001fefda = t560;
    *(uint8_t*)0x7fff001fefd9 = t561;
    *(uint64_t*)0x7fff001fefd8 = v6821;

    // 0x142b48b53: mov qword ptr [rbx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xd0;
    *(uint8_t*)0x7fff001fefe6 = 0xf6;
    *(uint8_t*)0x7fff001fefe5 = 0xcf;
    *(uint8_t*)0x7fff001fefe4 = 0x6b;
    *(uint8_t*)0x7fff001fefe3 = 0x82;
    *(uint8_t*)0x7fff001fefe2 = 0x9;
    *(uint8_t*)0x7fff001fefe1 = 0x66;
    *(uint64_t*)0x7fff001fefe0 = v6842;

    // 0x142b48b68: mov qword ptr [rbx + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6863;

    // 0x142b48b87: mov qword ptr [rbx + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t562;
    *(uint8_t*)0x7fff001feff6 = t563;
    *(uint8_t*)0x7fff001feff5 = t564;
    *(uint8_t*)0x7fff001feff4 = t565;
    *(uint8_t*)0x7fff001feff3 = t566;
    *(uint8_t*)0x7fff001feff2 = t567;
    *(uint8_t*)0x7fff001feff1 = t568;
    *(uint64_t*)0x7fff001feff0 = v6892;

    // 0x140410ecd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xe;
    *(uint64_t*)0x7fff001fee38 = 0x140410ed2;

    // 0x140410eda: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xe;
    *(uint64_t*)0x7fff001feff8 = 0x140410ede;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t569;
    *(uint8_t*)0x7fff001feff6 = t570;
    *(uint8_t*)0x7fff001feff5 = t571;
    *(uint8_t*)0x7fff001feff4 = t572;
    *(uint8_t*)0x7fff001feff3 = t573;
    *(uint8_t*)0x7fff001feff2 = t574;
    *(uint8_t*)0x7fff001feff1 = t575;
    *(uint64_t*)0x7fff001feff0 = v7039;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t576;
    *(uint8_t*)0x7fff001fefee = t577;
    *(uint8_t*)0x7fff001fefed = t578;
    *(uint8_t*)0x7fff001fefec = t579;
    *(uint8_t*)0x7fff001fefeb = t580;
    *(uint8_t*)0x7fff001fefea = t581;
    *(uint8_t*)0x7fff001fefe9 = t582;
    *(uint64_t*)0x7fff001fefe8 = v7069;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0xc23adf5e497775e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0xc23adf5e497775e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0xc23adf5e497775e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0xc23adf5e497775e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0xc23adf5e497775e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0xc23adf5e497775ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0xc23adf5e497775ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0xc23adf5e497775ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0xc23adf5e497775f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0xc23adf5e497775f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0xc23adf5e497775f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0xc23adf5e497775f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0xc23adf5e497775f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0xc23adf5e497775fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0xc23adf5e497775fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0xc23adf5e497775fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0xc23adf5e49777600: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0xc23adf5e49777602: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0xc23adf5e49777604: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0xc23adf5e49777606: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0xc23adf5e49777608: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0xc23adf5e4977760a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0xc23adf5e4977760c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0xc23adf5e4977760e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0xc23adf5e49777610: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0xc23adf5e49777612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0xc23adf5e49777614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0xc23adf5e49777616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0xc23adf5e49777618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0xc23adf5e4977761a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0xc23adf5e4977761c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0xc23adf5e4977761e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0xc23adf5e49777620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0xc23adf5e49777622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0xc23adf5e49777624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0xc23adf5e49777626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0xc23adf5e49777628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0xc23adf5e4977762a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0xc23adf5e4977762c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0xc23adf5e4977762e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0xc23adf5e49777630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0xc23adf5e49777632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0xc23adf5e49777634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;
```
