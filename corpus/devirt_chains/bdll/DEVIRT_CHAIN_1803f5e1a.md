# Devirtualized pseudocode — chain bdll_1803f5e1a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f5e1a` |
| seed | `0x2b1cc8394725e1f0` |
| insns_emulated | `3594` |
| expected_insns | `921` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1466` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 872 |
| raw mem_writes | 6363 |
| stmts after lifting | 2097 |
| constant-only writes before fold | 1161 |
| constant-only writes after fold  | 1161 |
| byte-stores coalesced | 193 |
| stmts killed by DCE | 468 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff070
   rcx = 0x0
   rdx = 0x7fff001ff04c
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1468
```

## CSE common sub-expressions

```
    t1 = (v3068 + v3192)
    t2 = zext<?>(v3283)
    t3 = zext<?>(v3286)
    t4 = zext<?>(v3294)
    t5 = zext<?>(v3297)
    t6 = (v3003 >> 0x16)
    t7 = zext<?>(v3312)
    t8 = zext<?>(v3315)
    t9 = zext<?>(v3331)
   t10 = zext<?>(v3334)
   t11 = (v3335 << 0x16)
   t12 = (v3298 | v3352)
   t13 = zext<?>(v3366)
   t14 = (v3374 >> 0x2c)
   t15 = zext<?>(v3402)
   t16 = zext<?>(v3405)
   t17 = (v3406 << 0x2c)
   t18 = (v3359 & v3421)
   t19 = (v3423 | v3414)
   t20 = (v3437 - v3430)
   t21 = zext<?>(v3451)
   t22 = zext<?>(v3454)
   t23 = zext<?>(v3470)
   t24 = (v3471 << 0x16)
   t25 = (v3455 | v3481)
   t26 = zext<?>(v3495)
   t27 = zext<?>(v3524)
   t28 = (v3525 << 0x2c)
   t29 = (v3488 & v3421)
   t30 = (v3540 | v3533)
   t31 = (v3554 - v3547)
   t32 = (v3581 - v3583)
   t33 = (v3585 - v3603)
   t34 = (v3618 + v3610)
   t35 = (v3603 + v3583)
   t36 = (v3663 - v3665)
   t37 = (v3667 - v3656)
   t38 = (v3689 + v3681)
   t39 = (v3656 + v3665)
   t40 = (v4420 ^ v4416)
   t41 = (v4422 * v4416)
   t42 = (v4433 >> 0x3c)
   t43 = (v4442 >> 0x20)
   t44 = (v4444 >> (zext<64>(extract<7:0>(v4435)) & 0x3f))
   t45 = (v4451 ^ v4429)
   t46 = (v4467 ^ v4465)
   t47 = (v4471 * v4465)
   t48 = (v4482 >> 0x3c)
   t49 = (v4491 >> 0x20)
   t50 = (v4493 >> (zext<64>(extract<7:0>(v4484)) & 0x3f))
   t51 = (v4458 * v4416)
   t52 = (v4500 ^ v4478)
   t53 = (v4511 * v4465)
   t54 = (v4524 ^ v4522)
   t55 = (v4528 * v4522)
   t56 = (v4539 >> 0x3c)
   t57 = (v4548 >> 0x20)
   t58 = (v4550 >> (zext<64>(extract<7:0>(v4541)) & 0x3f))
   t59 = (v4557 ^ v4535)
   t60 = (v4564 * v4522)
   t61 = (v4571 ^ v4507)
   t62 = (v4582 ^ v4575)
   t63 = (v4593 ^ v4591)
   t64 = (v4597 * v4591)
   t65 = (v4608 >> 0x3c)
   t66 = (v4617 >> 0x20)
   t67 = (v4619 >> (zext<64>(extract<7:0>(v4610)) & 0x3f))
   t68 = (v4626 ^ v4604)
   t69 = (v4633 * v4591)
   t70 = (v4640 ^ v4507)
   t71 = (v4651 ^ v4644)
   t72 = (v4518 ^ v4507)
   t73 = (v4678 + v4660)
   t74 = (v4653 | v4584)
   t75 = concat(0x0, ((v4700 == 1) ? 0x1 : 0x0))
   t76 = (v4706 ^ v4704)
   t77 = (v4708 * v4704)
   t78 = (v4719 >> 0x3c)
   t79 = (v4728 >> 0x20)
   t80 = (v4730 >> (zext<64>(extract<7:0>(v4721)) & 0x3f))
   t81 = (v4737 ^ v4715)
   t82 = (v4759 * v4704)
   t83 = (v4766 ^ v4507)
   t84 = concat(0x0, ((v4792 == 1) ? 0x1 : 0x0))
   t85 = (v4802 ^ v4798)
   t86 = (v4804 * v4798)
   t87 = (v4815 >> 0x3c)
   t88 = (v4824 >> 0x20)
   t89 = (v4826 >> (zext<64>(extract<7:0>(v4817)) & 0x3f))
   t90 = (v4842 ^ v4840)
   t91 = (v4846 * v4840)
   t92 = (v4857 >> 0x3c)
   t93 = (v4866 >> 0x20)
   t94 = (v4868 >> (zext<64>(extract<7:0>(v4859)) & 0x3f))
   t95 = zext<?>(v4882)
   t96 = (v4833 ^ v4811)
   t97 = (v4875 ^ v4853)
   t98 = (v4908 * v4840)
   t99 = (v4901 * v4798)
  t100 = (v4919 ^ v4915)
  t101 = (v4930 ^ v4923)
  t102 = (v4941 ^ v4939)
  t103 = (v4943 * v4939)
  t104 = (v4954 >> 0x3c)
  t105 = (v4963 >> 0x20)
  t106 = (v4965 >> (zext<64>(extract<7:0>(v4956)) & 0x3f))
  t107 = (v4972 ^ v4950)
  t108 = (v4979 * v4939)
  t109 = (v4986 ^ v4915)
  t110 = (v4999 ^ v4997)
  t111 = (v5001 * v4997)
  t112 = (v5012 >> 0x3c)
  t113 = (v5021 >> 0x20)
  t114 = (v5023 >> (zext<64>(extract<7:0>(v5014)) & 0x3f))
  t115 = (v5037 ^ v4990)
  t116 = (v5039 | v4932)
  t117 = (v5030 ^ v5008)
  t118 = (v5053 * v4997)
  t119 = (v5060 ^ v4915)
  t120 = (v5071 ^ v5064)
  t121 = (v4680 * v4883)
  t122 = (v5104 - v5080)
  t123 = (v5073 | v5046)
  t124 = concat(0x0, ((v5130 == 1) ? 0x1 : 0x0))
  t125 = (v5138 ^ v5136)
  t126 = (v5140 * v5136)
  t127 = (v5151 >> 0x3c)
  t128 = (v5160 >> 0x20)
  t129 = (v5162 >> (zext<64>(extract<7:0>(v5153)) & 0x3f))
  t130 = (v5169 ^ v5147)
  t131 = (v5194 * v5136)
  t132 = (v5201 ^ v4915)
  t133 = (v5231 - v5223)
  t134 = (v5241 + v5233)
  t135 = (v5288 ^ v5284)
  t136 = (v5290 * v5284)
  t137 = (v5301 >> 0x3c)
  t138 = (v5310 >> 0x20)
  t139 = (v5312 >> (zext<64>(extract<7:0>(v5303)) & 0x3f))
  t140 = (v5328 ^ v5326)
  t141 = (v5330 * v5326)
  t142 = (v5341 >> 0x3c)
  t143 = (v5350 >> 0x20)
  t144 = (v5352 >> (zext<64>(extract<7:0>(v5343)) & 0x3f))
  t145 = (v5319 ^ v5297)
  t146 = (v5366 * v5284)
  t147 = (v5359 ^ v5337)
  t148 = (v5377 * v5326)
  t149 = (v5384 ^ v5373)
  t150 = (v5395 ^ v4798)
  t151 = (v5397 * v4798)
  t152 = (v5408 >> 0x3c)
  t153 = (v5417 >> 0x20)
  t154 = (v5419 >> (zext<64>(extract<7:0>(v5410)) & 0x3f))
  t155 = (v5433 ^ v5388)
  t156 = (v5426 ^ v5404)
  t157 = (v5442 * v4798)
  t158 = (v5449 ^ v5373)
  t159 = (v5460 ^ v5453)
  t160 = (v5462 | v5435)
  t161 = (v5478 ^ v5476)
  t162 = (v5480 * v5476)
  t163 = (v5491 >> 0x3c)
  t164 = (v5500 >> 0x20)
  t165 = (v5502 >> (zext<64>(extract<7:0>(v5493)) & 0x3f))
  t166 = (v5509 ^ v5487)
  t167 = (v5516 * v5476)
  t168 = (v5523 ^ v5373)
  t169 = (v5534 ^ v5527)
  t170 = (v5565 - v5276)
  t171 = (v5536 | v5469)
  t172 = concat(0x0, ((v5591 == 1) ? 0x1 : 0x0))
  t173 = (v5599 ^ v5597)
  t174 = (v5601 * v5597)
  t175 = (v5612 >> 0x3c)
  t176 = (v5621 >> 0x20)
  t177 = (v5623 >> (zext<64>(extract<7:0>(v5614)) & 0x3f))
  t178 = (v5630 ^ v5608)
  t179 = (v5670 * v5597)
  t180 = (v5677 ^ v5373)
  t181 = (v5688 - v5276)
  t182 = (v5706 + v5698)
  t183 = (v5758 ^ v5754)
  t184 = (v5760 * v5754)
  t185 = (v5771 >> 0x3c)
  t186 = (v5780 >> 0x20)
  t187 = (v5782 >> (zext<64>(extract<7:0>(v5773)) & 0x3f))
  t188 = (v5798 ^ v5796)
  t189 = (v5800 * v5796)
  t190 = (v5811 >> 0x3c)
  t191 = (v5820 >> 0x20)
  t192 = (v5822 >> (zext<64>(extract<7:0>(v5813)) & 0x3f))
  t193 = (v5789 ^ v5767)
  t194 = (v5836 * v5754)
  t195 = (v5829 ^ v5807)
  t196 = (v5847 * v5796)
  t197 = (v5854 ^ v5843)
  t198 = (v5865 ^ v5858)
  t199 = (v5876 ^ v5874)
  t200 = (v5878 * v5874)
  t201 = (v5889 >> 0x3c)
  t202 = (v5898 >> 0x20)
  t203 = (v5900 >> (zext<64>(extract<7:0>(v5891)) & 0x3f))
  t204 = (v5907 ^ v5885)
  t205 = (v5914 * v5874)
  t206 = (v5921 ^ v5843)
  t207 = (v5932 ^ v5925)
  t208 = (v5943 ^ v5941)
  t209 = (v5945 * v5941)
  t210 = (v5956 >> 0x3c)
  t211 = (v5965 >> 0x20)
  t212 = (v5967 >> (zext<64>(extract<7:0>(v5958)) & 0x3f))
  t213 = (v5934 | v5867)
  t214 = (v5974 ^ v5952)
  t215 = (v5988 * v5941)
  t216 = (v5995 ^ v5843)
  t217 = (v6006 ^ v5999)
  t218 = (v6034 - v6026)
  t219 = (v6008 | v5981)
  t220 = concat(0x0, ((v6075 == 1) ? 0x1 : 0x0))
  t221 = (v6081 ^ v6079)
  t222 = (v6083 * v6079)
  t223 = (v6094 >> 0x3c)
  t224 = (v6090 >> 0x20)
  t225 = (v6105 >> (zext<64>(extract<7:0>(v6098)) & 0x3f))
  t226 = (v6112 ^ v6096)
  t227 = (v6126 * v6079)
  t228 = (v6133 ^ v5843)
  t229 = (v6144 - v5276)
  t230 = (v6178 + v6170)
  t231 = (v6026 + v2792)
  t232 = (v6204 + v6196)
  t233 = (v6331 - v6324)
  t234 = (v6341 + v6333)
  t235 = (v6408 - v2844)
  t236 = (v6818 & 0xffffffffffffff00)
  t237 = (v6834 - v6827)
  t238 = (v6955 * v2941)
  t239 = (v6962 + v2912)
  t240 = (v7013 + v7015)
  t241 = (v7006 - v7017)
  t242 = (v7027 + v7019)
  t243 = (v7060 - v7052)
  t244 = (v7092 - v7084)
  t245 = (v7102 + v7084)
  t246 = (v7144 + v5205)
  t247 = (v5681 - v7160)
  t248 = (v7176 + v7168)
  t249 = (v6137 - v7160)
  t250 = (v7230 + v7222)
  t251 = (v7291 * v6953)
  t252 = (v7305 + v7301)
  t253 = (v7299 * v7319)
  t254 = (v7319 + v7325)
  t255 = (v7355 + v7353)
  t256 = (v7321 + v7158)
  t257 = (v7401 + v7393)
  t258 = (v7403 + v6231)
  t259 = extract<63:56>(v2059)
  t260 = extract<55:48>(v2059)
  t261 = extract<47:40>(v2059)
  t262 = extract<39:32>(v2059)
  t263 = extract<31:24>(v2059)
  t264 = extract<23:16>(v2059)
  t265 = extract<15:8>(v2059)
  t266 = extract<63:56>(v2050)
  t267 = extract<55:48>(v2050)
  t268 = extract<47:40>(v2050)
  t269 = extract<39:32>(v2050)
  t270 = extract<31:24>(v2050)
  t271 = extract<23:16>(v2050)
  t272 = extract<15:8>(v2050)
  t273 = extract<63:56>(v2056)
  t274 = extract<55:48>(v2056)
  t275 = extract<47:40>(v2056)
  t276 = extract<39:32>(v2056)
  t277 = extract<31:24>(v2056)
  t278 = extract<23:16>(v2056)
  t279 = extract<15:8>(v2056)
  t280 = extract<63:56>(v2048)
  t281 = extract<55:48>(v2048)
  t282 = extract<47:40>(v2048)
  t283 = extract<39:32>(v2048)
  t284 = extract<31:24>(v2048)
  t285 = extract<23:16>(v2048)
  t286 = extract<15:8>(v2048)
  t287 = extract<63:56>(v2049)
  t288 = extract<55:48>(v2049)
  t289 = extract<47:40>(v2049)
  t290 = extract<39:32>(v2049)
  t291 = extract<31:24>(v2049)
  t292 = extract<23:16>(v2049)
  t293 = extract<15:8>(v2049)
  t294 = extract<63:56>(v2055)
  t295 = extract<55:48>(v2055)
  t296 = extract<47:40>(v2055)
  t297 = extract<39:32>(v2055)
  t298 = extract<31:24>(v2055)
  t299 = extract<23:16>(v2055)
  t300 = extract<15:8>(v2055)
  t301 = extract<63:56>(v2054)
  t302 = extract<55:48>(v2054)
  t303 = extract<47:40>(v2054)
  t304 = extract<39:32>(v2054)
  t305 = extract<31:24>(v2054)
  t306 = extract<23:16>(v2054)
  t307 = extract<15:8>(v2054)
  t308 = extract<63:56>(v2051)
  t309 = extract<55:48>(v2051)
  t310 = extract<47:40>(v2051)
  t311 = extract<39:32>(v2051)
  t312 = extract<31:24>(v2051)
  t313 = extract<23:16>(v2051)
  t314 = extract<15:8>(v2051)
  t315 = extract<63:56>(v2247)
  t316 = extract<55:48>(v2247)
  t317 = extract<47:40>(v2247)
  t318 = extract<39:32>(v2247)
  t319 = extract<31:24>(v2247)
  t320 = extract<23:16>(v2247)
  t321 = extract<15:8>(v2247)
  t322 = extract<63:56>(v2058)
  t323 = extract<55:48>(v2058)
  t324 = extract<47:40>(v2058)
  t325 = extract<39:32>(v2058)
  t326 = extract<31:24>(v2058)
  t327 = extract<23:16>(v2058)
  t328 = extract<15:8>(v2058)
  t329 = extract<63:56>(v2053)
  t330 = extract<55:48>(v2053)
  t331 = extract<47:40>(v2053)
  t332 = extract<39:32>(v2053)
  t333 = extract<31:24>(v2053)
  t334 = extract<23:16>(v2053)
  t335 = extract<15:8>(v2053)
  t336 = extract<63:56>(v2057)
  t337 = extract<55:48>(v2057)
  t338 = extract<47:40>(v2057)
  t339 = extract<39:32>(v2057)
  t340 = extract<31:24>(v2057)
  t341 = extract<23:16>(v2057)
  t342 = extract<15:8>(v2057)
  t343 = extract<63:56>(v2805)
  t344 = extract<55:48>(v2805)
  t345 = extract<47:40>(v2805)
  t346 = extract<39:32>(v2805)
  t347 = extract<31:24>(v2805)
  t348 = extract<23:16>(v2805)
  t349 = extract<15:8>(v2805)
  t350 = extract<63:56>(v2818)
  t351 = extract<55:48>(v2818)
  t352 = extract<47:40>(v2818)
  t353 = extract<39:32>(v2818)
  t354 = extract<31:24>(v2818)
  t355 = extract<23:16>(v2818)
  t356 = extract<15:8>(v2818)
  t357 = extract<63:56>(v2964)
  t358 = extract<55:48>(v2964)
  t359 = extract<47:40>(v2964)
  t360 = extract<39:32>(v2964)
  t361 = extract<31:24>(v2964)
  t362 = extract<23:16>(v2964)
  t363 = extract<15:8>(v2964)
  t364 = extract<63:56>(v2990)
  t365 = extract<55:48>(v2990)
  t366 = extract<47:40>(v2990)
  t367 = extract<39:32>(v2990)
  t368 = extract<31:24>(v2990)
  t369 = extract<23:16>(v2990)
  t370 = extract<15:8>(v2990)
  t371 = extract<63:56>(v3005)
  t372 = extract<55:48>(v3005)
  t373 = extract<47:40>(v3005)
  t374 = extract<39:32>(v3005)
  t375 = extract<31:24>(v3005)
  t376 = extract<23:16>(v3005)
  t377 = extract<15:8>(v3005)
  t378 = extract<63:56>(v3018)
  t379 = extract<55:48>(v3018)
  t380 = extract<47:40>(v3018)
  t381 = extract<39:32>(v3018)
  t382 = extract<31:24>(v3018)
  t383 = extract<23:16>(v3018)
  t384 = extract<15:8>(v3018)
  t385 = extract<63:56>(v3231)
  t386 = extract<55:48>(v3231)
  t387 = extract<47:40>(v3231)
  t388 = extract<39:32>(v3231)
  t389 = extract<31:24>(v3231)
  t390 = extract<23:16>(v3231)
  t391 = extract<15:8>(v3231)
  t392 = extract<31:0>(v3281)
  t393 = (v3283 & 0x3fffff)
  t394 = extract<31:0>((0x10 + v3003))
  t395 = (v3294 & 0x3fffff)
  t396 = extract<31:0>(v3305)
  t397 = (v3312 & 0x3fffff)
  t398 = (v3297 - v3286)
  t399 = (v3331 + zext<?>(v3325))
  t400 = (v3334 & 0x3fffff)
  t401 = extract<63:56>(v3281)
  t402 = extract<55:48>(v3281)
  t403 = extract<47:40>(v3281)
  t404 = extract<39:32>(v3281)
  t405 = extract<31:24>(v3281)
  t406 = extract<23:16>(v3281)
  t407 = extract<15:8>(v3281)
  t408 = (v3366 - v3315)
  t409 = extract<31:0>(v3387)
  t410 = (v3402 + zext<?>(v3396))
  t411 = extract<31:0>((0xc + v3281))
  t412 = (v3451 & 0x3fffff)
  t413 = (v3454 - v3286)
  t414 = (extract<31:0>(v3305) + zext<?>(v3464))
  t415 = (v3470 & 0x3fffff)
  t416 = (v3495 - v3315)
  t417 = (extract<31:0>(v3387) + zext<?>(v3505))
  t418 = extract<63:56>(v4660)
  t419 = extract<55:48>(v4660)
  t420 = extract<47:40>(v4660)
  t421 = extract<39:32>(v4660)
  t422 = extract<31:24>(v4660)
  t423 = extract<23:16>(v4660)
  t424 = extract<15:8>(v4660)
  t425 = (v4770 - v4777)
  t426 = (extract<31:0>(v4796) & extract<31:0>(v4702))
  t427 = extract<63:56>(v4883)
  t428 = extract<55:48>(v4883)
  t429 = extract<47:40>(v4883)
  t430 = extract<39:32>(v4883)
  t431 = extract<31:24>(v4882)
  t432 = extract<23:16>(v4882)
  t433 = extract<15:8>(v4882)
  t434 = extract<63:56>(v5205)
  t435 = extract<55:48>(v5205)
  t436 = extract<47:40>(v5205)
  t437 = extract<39:32>(v5205)
  t438 = extract<31:24>(v5205)
  t439 = extract<23:16>(v5205)
  t440 = extract<15:8>(v5205)
  t441 = extract<63:56>(v6231)
  t442 = extract<55:48>(v6231)
  t443 = extract<47:40>(v6231)
  t444 = extract<39:32>(v6231)
  t445 = extract<31:24>(v6231)
  t446 = extract<23:16>(v6231)
  t447 = extract<15:8>(v6231)
  t448 = extract<63:56>(v6740)
  t449 = extract<55:48>(v6740)
  t450 = extract<47:40>(v6740)
  t451 = extract<39:32>(v6740)
  t452 = extract<31:24>(v6740)
  t453 = extract<23:16>(v6740)
  t454 = extract<15:8>(v6740)
  t455 = extract<63:56>(v6848)
  t456 = extract<55:48>(v6848)
  t457 = extract<47:40>(v6848)
  t458 = extract<39:32>(v6848)
  t459 = extract<31:24>(v6848)
  t460 = extract<23:16>(v6848)
  t461 = extract<15:8>(v6848)
  t462 = extract<63:56>(v6966)
  t463 = extract<55:48>(v6966)
  t464 = extract<47:40>(v6966)
  t465 = extract<39:32>(v6966)
  t466 = extract<31:24>(v6966)
  t467 = extract<23:16>(v6966)
  t468 = extract<15:8>(v6966)
  t469 = extract<63:56>(v7125)
  t470 = extract<55:48>(v7125)
  t471 = extract<47:40>(v7125)
  t472 = extract<39:32>(v7125)
  t473 = extract<31:24>(v7125)
  t474 = extract<23:16>(v7125)
  t475 = extract<15:8>(v7125)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1809702fd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a9aceb: mov rbp, rsp
    rbp = v2770;

    // 0x180a9acf5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180a9acfd: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180a9ad06: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180a9ad12: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180a9ad1e: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x180a9ad2f: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180a9ad4e: mov rdi, r12
    rdi = v2673;

    // 0x180a9ad62: mov r12, rcx
    r12 = v2880;

    // 0x180a9ad90: add rax, qword ptr [rdi + 0x170]
    rax = v2933;

    // 0x180a9ada2: mov rax, qword ptr [rdi + 0x78]
    rax = v2048;

    // 0x180a9adb8: mov rax, qword ptr [rdi + 0xa0]
    rax = v2055;

    // 0x180a9adc3: mov r11, qword ptr [rdi + 0xb8]
    r11 = v2054;

    // 0x180a9adca: mov rax, qword ptr [rdi + 0xc8]
    rax = v2051;

    // 0x180a9add8: mov rax, qword ptr [rdi + 0xf0]
    rax = v2247;

    // 0x180a9ae06: mov rax, qword ptr [rdi + 0x80]
    rax = v2049;

    // 0x180a9ae1e: mov rsi, r12
    rsi = v2884;

    // 0x180a9ae3c: add rdx, rdi
    rdx = v3122;

    // 0x180a9ae91: mov r9, rdi
    r9 = v3210;

    // 0x180a9ae9b: add rax, rsi
    rax = t1;

    // 0x180a9aebf: mov rax, r11
    rax = v3003;

    // 0x180a9aec2: mov r14d, eax
    r14 = t2;

    // 0x180a9aec5: and r14d, edi
    r14 = t3;

    // 0x180a9aec8: lea edx, [r11 + 0x10]
    rdx = t4;

    // 0x180a9aecc: and edx, edi
    rdx = t5;

    // 0x180a9aece: shr r11, 0x16
    r11 = t6;

    // 0x180a9aed2: mov ebx, r11d
    rbx = t7;

    // 0x180a9aed5: and ebx, edi
    rbx = t8;

    // 0x180a9aeda: mov r13d, r11d
    r13 = t9;

    // 0x180a9aedd: adc r13d, 0
    r13 = t10;

    // 0x180a9aee5: mov esi, r13d
    rsi = t10;

    // 0x180a9aee8: shl r13, 0x16
    r13 = t11;

    // 0x180a9aeec: or rdx, r13
    rdx = t12;

    // 0x180a9aeef: and esi, edi
    rsi = t13;

    // 0x180a9aef1: mov r15, rax
    r15 = v3281;

    // 0x180a9aef8: shr r15, 0x2c
    r15 = t14;

    // 0x180a9aefe: mov r13d, r15d
    r13 = t15;

    // 0x180a9af01: adc r13d, 0
    r13 = t16;

    // 0x180a9af05: shl r13, 0x2c
    r13 = t17;

    // 0x180a9af13: and rdx, rsi
    rdx = t18;

    // 0x180a9af16: or rdx, r13
    rdx = t19;

    // 0x180a9af19: mov r9, rcx
    r9 = v2880;

    // 0x180a9af1c: sub r9, rdx
    r9 = t20;

    // 0x180a9af23: lea r13d, [rax + 0xc]
    r13 = t21;

    // 0x180a9af27: and r13d, edi
    r13 = t22;

    // 0x180a9af2d: adc r11d, 0
    r11 = t23;

    // 0x180a9af31: mov r14d, r11d
    r14 = t23;

    // 0x180a9af34: shl r11, 0x16
    r11 = t24;

    // 0x180a9af38: or r13, r11
    r13 = t25;

    // 0x180a9af3b: and r14d, edi
    r14 = t26;

    // 0x180a9af49: adc r15d, 0
    r15 = t27;

    // 0x180a9af4d: shl r15, 0x2c
    r15 = t28;

    // 0x180a9af51: and r13, rsi
    r13 = t29;

    // 0x180a9af54: or r13, r15
    r13 = t30;

    // 0x180a9af57: mov r9, rcx
    r9 = v2880;

    // 0x180a9af5a: sub r9, r13
    r9 = t31;

    // 0x180a9af6c: mov r9, rcx
    r9 = v2880;

    // 0x180a9af6f: mov rax, qword ptr [rbp - 0x58]
    rax = v3018;

    // 0x180a9af73: sub r9, rax
    r9 = t32;

    // 0x180a9af76: mov r11, r8
    r11 = v2878;

    // 0x180a9af79: mov rsi, r8
    rsi = v2878;

    // 0x180a9af8d: sub r9, rbx
    r9 = t33;

    // 0x180a9af9a: add r14, r9
    r14 = t34;

    // 0x180a9afa1: add rbx, rax
    rbx = t35;

    // 0x180a9afa4: add rbx, r14
    rbx = v3632;

    // 0x180a9afc6: mov r11, rcx
    r11 = v2880;

    // 0x180a9afc9: mov r8, qword ptr [rbp - 0x20]
    r8 = v2990;

    // 0x180a9afcd: sub r11, r8
    r11 = t36;

    // 0x180a9afd0: mov rbx, rsi
    rbx = v3595;

    // 0x180a9afd7: sub r11, r9
    r11 = t37;

    // 0x180a9afe4: add r14, r11
    r14 = t38;

    // 0x180a9afeb: add r9, r8
    r9 = t39;

    // 0x180a9afee: add r9, r14
    r9 = v3703;

    // 0x180a9b01f: mov r9, r12
    r9 = v2884;

    // 0x180a9b036: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2844;

    // 0x180a9b03d: add r8, r11
    r8 = v3782;

    // 0x180a9b040: mov r9, qword ptr [rbp - 0x10]
    r9 = v3511;

    // 0x180a9b044: sub rcx, r9
    rcx = v2880;

    // 0x180a9b071: mov r8, r12
    r8 = v2884;

    // 0x180a9b088: mov rdx, rsi
    rdx = v3595;

    // 0x180a9b08f: mov rsi, rbx
    rsi = v3780;

    // 0x180a9b095: add rcx, r9
    rcx = v3882;

    // 0x180a9b0b3: mov rcx, r12
    rcx = v2884;

    // 0x180a9b0cd: add r8, r9
    r8 = v3944;

    // 0x180a9b0de: mov r11, rax
    r11 = v3652;

    // 0x180a9b0e1: mov r15, rax
    r15 = v3652;

    // 0x180a9b0ef: mov r9, r13
    r9 = v3648;

    // 0x180a9b11e: or rdx, rcx
    rdx = v4097;

    // 0x180a9b178: or rdx, rdi
    rdx = v4274;

    // 0x180a9b19d: mov rax, r12
    rax = v2884;

    // 0x180a9b1b0: mov r9, qword ptr [rbp - 0x18]
    r9 = v3595;

    // 0x180a9b1b8: mov rdx, rsi
    rdx = v3880;

    // 0x180a9b1be: add r8, rcx
    r8 = v4349;

    // 0x180a9b1ce: mov r14, r10
    r14 = v2848;

    // 0x180a9b1e5: mov r12, r9
    r12 = v4341;

    // 0x180a9b1eb: add rsi, rax
    rsi = v4400;

    // 0x180a9b1f8: mov rdx, qword ptr [rbp - 8]
    rdx = v3281;

    // 0x180a9b1fc: mov rax, rdx
    rax = v4418;

    // 0x180a9b1ff: xor rax, rdi
    rax = t40;

    // 0x180a9b202: imul rax, rdi
    rax = t41;

    // 0x180a9b206: mov rcx, rax
    rcx = v4429;

    // 0x180a9b209: shr rcx, 0x3c
    rcx = t42;

    // 0x180a9b20d: mov r9, rax
    r9 = v4429;

    // 0x180a9b210: shr r9, 0x20
    r9 = t43;

    // 0x180a9b214: shr r9, cl
    r9 = t44;

    // 0x180a9b217: xor r9, rax
    r9 = t45;

    // 0x180a9b224: mov r10, rdx
    r10 = v4418;

    // 0x180a9b227: mov r11, rdx
    r11 = v4418;

    // 0x180a9b22a: xor r10, rax
    r10 = t46;

    // 0x180a9b22d: imul r10, rax
    r10 = t47;

    // 0x180a9b231: mov rcx, r10
    rcx = v4478;

    // 0x180a9b234: shr rcx, 0x3c
    rcx = t48;

    // 0x180a9b238: mov rdx, r10
    rdx = v4478;

    // 0x180a9b23b: shr rdx, 0x20
    rdx = t49;

    // 0x180a9b23f: shr rdx, cl
    rdx = t50;

    // 0x180a9b242: imul r9, rdi
    r9 = t51;

    // 0x180a9b246: xor rdx, r10
    rdx = t52;

    // 0x180a9b249: imul rdx, rax
    rdx = t53;

    // 0x180a9b257: mov rdi, r11
    rdi = v4469;

    // 0x180a9b25a: mov rbx, r11
    rbx = v4469;

    // 0x180a9b25d: xor rdi, rax
    rdi = t54;

    // 0x180a9b260: imul rdi, rax
    rdi = t55;

    // 0x180a9b264: mov rcx, rdi
    rcx = v4535;

    // 0x180a9b267: shr rcx, 0x3c
    rcx = t56;

    // 0x180a9b26b: mov r10, rdi
    r10 = v4535;

    // 0x180a9b26e: shr r10, 0x20
    r10 = t57;

    // 0x180a9b272: shr r10, cl
    r10 = t58;

    // 0x180a9b275: xor r10, rdi
    r10 = t59;

    // 0x180a9b278: imul r10, rax
    r10 = t60;

    // 0x180a9b27c: xor r10, r9
    r10 = t61;

    // 0x180a9b289: xor r11, r10
    r11 = t62;

    // 0x180a9b296: mov rdi, rbx
    rdi = v4526;

    // 0x180a9b299: mov r15, rbx
    r15 = v4526;

    // 0x180a9b29c: xor rdi, rax
    rdi = t63;

    // 0x180a9b29f: imul rdi, rax
    rdi = t64;

    // 0x180a9b2a3: mov rcx, rdi
    rcx = v4604;

    // 0x180a9b2a6: shr rcx, 0x3c
    rcx = t65;

    // 0x180a9b2aa: mov r10, rdi
    r10 = v4604;

    // 0x180a9b2ad: shr r10, 0x20
    r10 = t66;

    // 0x180a9b2b1: shr r10, cl
    r10 = t67;

    // 0x180a9b2b4: xor r10, rdi
    r10 = t68;

    // 0x180a9b2b7: imul r10, rax
    r10 = t69;

    // 0x180a9b2bb: xor r10, r9
    r10 = t70;

    // 0x180a9b2c8: xor rax, r10
    rax = t71;

    // 0x180a9b2cb: xor rdx, r9
    rdx = t72;

    // 0x180a9b2df: add rdi, rdx
    rdi = t73;

    // 0x180a9b2e4: or rax, r11
    rax = t74;

    // 0x180a9b2e7: sete bl
    rbx = t75;

    // 0x180a9b2f4: mov r10, r15
    r10 = v4595;

    // 0x180a9b2f7: xor r10, rax
    r10 = t76;

    // 0x180a9b2fa: imul r10, rax
    r10 = t77;

    // 0x180a9b2fe: mov rcx, r10
    rcx = v4715;

    // 0x180a9b301: shr rcx, 0x3c
    rcx = t78;

    // 0x180a9b305: mov r11, r10
    r11 = v4715;

    // 0x180a9b308: shr r11, 0x20
    r11 = t79;

    // 0x180a9b30c: shr r11, cl
    r11 = t80;

    // 0x180a9b319: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3511;

    // 0x180a9b321: xor r11, r10
    r11 = t81;

    // 0x180a9b324: imul r11, rax
    r11 = t82;

    // 0x180a9b328: xor r11, r9
    r11 = t83;

    // 0x180a9b33a: sete cl
    rcx = t84;

    // 0x180a9b33d: mov r15, rcx
    r15 = v4794;

    // 0x180a9b34a: mov r8, qword ptr [rbp - 0x28]
    r8 = v2964;

    // 0x180a9b34e: mov r9, r8
    r9 = v4800;

    // 0x180a9b351: xor r9, rdx
    r9 = t85;

    // 0x180a9b354: imul r9, rdx
    r9 = t86;

    // 0x180a9b358: mov rcx, r9
    rcx = v4811;

    // 0x180a9b35b: shr rcx, 0x3c
    rcx = t87;

    // 0x180a9b35f: mov r11, r9
    r11 = v4811;

    // 0x180a9b362: shr r11, 0x20
    r11 = t88;

    // 0x180a9b366: shr r11, cl
    r11 = t89;

    // 0x180a9b373: mov r10, r8
    r10 = v4800;

    // 0x180a9b376: mov r13, r8
    r13 = v4800;

    // 0x180a9b379: xor r10, rax
    r10 = t90;

    // 0x180a9b37c: imul r10, rax
    r10 = t91;

    // 0x180a9b380: mov rcx, r10
    rcx = v4853;

    // 0x180a9b383: shr rcx, 0x3c
    rcx = t92;

    // 0x180a9b387: mov r8, r10
    r8 = v4853;

    // 0x180a9b38a: shr r8, 0x20
    r8 = t93;

    // 0x180a9b38e: shr r8, cl
    r8 = t94;

    // 0x180a9b391: and r15d, ebx
    r15 = t95;

    // 0x180a9b398: xor r11, r9
    r11 = t96;

    // 0x180a9b39b: xor r8, r10
    r8 = t97;

    // 0x180a9b39e: imul r8, rax
    r8 = t98;

    // 0x180a9b3a2: imul r11, rdx
    r11 = t99;

    // 0x180a9b3a6: xor r11, r8
    r11 = t100;

    // 0x180a9b3b3: xor r9, r11
    r9 = t101;

    // 0x180a9b3c0: mov r10, r13
    r10 = v4844;

    // 0x180a9b3c3: xor r10, rax
    r10 = t102;

    // 0x180a9b3c6: imul r10, rax
    r10 = t103;

    // 0x180a9b3ca: mov rcx, r10
    rcx = v4950;

    // 0x180a9b3cd: shr rcx, 0x3c
    rcx = t104;

    // 0x180a9b3d1: mov r11, r10
    r11 = v4950;

    // 0x180a9b3d4: shr r11, 0x20
    r11 = t105;

    // 0x180a9b3d8: shr r11, cl
    r11 = t106;

    // 0x180a9b3db: xor r11, r10
    r11 = t107;

    // 0x180a9b3de: imul r11, rax
    r11 = t108;

    // 0x180a9b3e2: xor r11, r8
    r11 = t109;

    // 0x180a9b3ef: mov r10, r13
    r10 = v4844;

    // 0x180a9b3f2: xor r10, rax
    r10 = t110;

    // 0x180a9b3f5: imul r10, rax
    r10 = t111;

    // 0x180a9b3f9: mov rcx, r10
    rcx = v5008;

    // 0x180a9b3fc: shr rcx, 0x3c
    rcx = t112;

    // 0x180a9b400: mov rbx, r10
    rbx = v5008;

    // 0x180a9b403: shr rbx, 0x20
    rbx = t113;

    // 0x180a9b407: shr rbx, cl
    rbx = t114;

    // 0x180a9b414: xor rcx, r11
    rcx = t115;

    // 0x180a9b417: or rcx, r9
    rcx = t116;

    // 0x180a9b41a: xor rbx, r10
    rbx = t117;

    // 0x180a9b41d: imul rbx, rax
    rbx = t118;

    // 0x180a9b421: xor rbx, r8
    rbx = t119;

    // 0x180a9b42e: xor rax, rbx
    rax = t120;

    // 0x180a9b431: imul rdi, r15
    rdi = t121;

    // 0x180a9b449: sub r9, rdi
    r9 = t122;

    // 0x180a9b453: or rax, rcx
    rax = t123;

    // 0x180a9b456: sete r10b
    r10 = t124;

    // 0x180a9b45a: mov r11, r10
    r11 = v5132;

    // 0x180a9b467: mov r10, r13
    r10 = v4844;

    // 0x180a9b46a: xor r10, rax
    r10 = t125;

    // 0x180a9b46d: imul r10, rax
    r10 = t126;

    // 0x180a9b471: mov rcx, r10
    rcx = v5147;

    // 0x180a9b474: shr rcx, 0x3c
    rcx = t127;

    // 0x180a9b478: mov rbx, r10
    rbx = v5147;

    // 0x180a9b47b: shr rbx, 0x20
    rbx = t128;

    // 0x180a9b47f: shr rbx, cl
    rbx = t129;

    // 0x180a9b489: xor rbx, r10
    rbx = t130;

    // 0x180a9b48c: imul rbx, rax
    rbx = t131;

    // 0x180a9b490: xor rbx, r8
    rbx = t132;

    // 0x180a9b49a: add r9, rdi
    r9 = v5080;

    // 0x180a9b49d: mov rax, rbx
    rax = v5205;

    // 0x180a9b4a0: sub rax, r9
    rax = t133;

    // 0x180a9b4ad: add r8, rax
    r8 = t134;

    // 0x180a9b4c3: mov r12, r14
    r12 = v4374;

    // 0x180a9b4c9: add r8, r9
    r8 = v5223;

    // 0x180a9b4d6: mov r14, qword ptr [rbp - 0x30]
    r14 = v2805;

    // 0x180a9b4da: mov r11, r14
    r11 = v5286;

    // 0x180a9b4dd: xor r11, rdi
    r11 = t135;

    // 0x180a9b4e0: imul r11, rdi
    r11 = t136;

    // 0x180a9b4e4: mov rcx, r11
    rcx = v5297;

    // 0x180a9b4e7: shr rcx, 0x3c
    rcx = t137;

    // 0x180a9b4eb: mov r15, r11
    r15 = v5297;

    // 0x180a9b4ee: shr r15, 0x20
    r15 = t138;

    // 0x180a9b4f2: shr r15, cl
    r15 = t139;

    // 0x180a9b4ff: mov rbx, r14
    rbx = v5286;

    // 0x180a9b502: xor rbx, r10
    rbx = t140;

    // 0x180a9b505: imul rbx, r10
    rbx = t141;

    // 0x180a9b509: mov rcx, rbx
    rcx = v5337;

    // 0x180a9b50c: shr rcx, 0x3c
    rcx = t142;

    // 0x180a9b510: mov r9, rbx
    r9 = v5337;

    // 0x180a9b513: shr r9, 0x20
    r9 = t143;

    // 0x180a9b517: shr r9, cl
    r9 = t144;

    // 0x180a9b51a: xor r15, r11
    r15 = t145;

    // 0x180a9b51d: imul r15, rdi
    r15 = t146;

    // 0x180a9b521: xor r9, rbx
    r9 = t147;

    // 0x180a9b524: imul r9, r10
    r9 = t148;

    // 0x180a9b528: xor r9, r15
    r9 = t149;

    // 0x180a9b52b: mov rdi, r14
    rdi = v5286;

    // 0x180a9b52e: xor rdi, rdx
    rdi = t150;

    // 0x180a9b531: imul rdi, rdx
    rdi = t151;

    // 0x180a9b535: mov rcx, rdi
    rcx = v5404;

    // 0x180a9b538: shr rcx, 0x3c
    rcx = t152;

    // 0x180a9b53c: mov r10, rdi
    r10 = v5404;

    // 0x180a9b53f: shr r10, 0x20
    r10 = t153;

    // 0x180a9b543: shr r10, cl
    r10 = t154;

    // 0x180a9b550: xor rcx, r9
    rcx = t155;

    // 0x180a9b553: xor r10, rdi
    r10 = t156;

    // 0x180a9b556: imul r10, rdx
    r10 = t157;

    // 0x180a9b55a: xor r10, r15
    r10 = t158;

    // 0x180a9b567: xor rdx, r10
    rdx = t159;

    // 0x180a9b56a: or rdx, rcx
    rdx = t160;

    // 0x180a9b577: mov r9, r14
    r9 = v5286;

    // 0x180a9b57a: xor r9, rdi
    r9 = t161;

    // 0x180a9b57d: imul r9, rdi
    r9 = t162;

    // 0x180a9b581: mov rcx, r9
    rcx = v5487;

    // 0x180a9b584: shr rcx, 0x3c
    rcx = t163;

    // 0x180a9b588: mov r10, r9
    r10 = v5487;

    // 0x180a9b58b: shr r10, 0x20
    r10 = t164;

    // 0x180a9b58f: shr r10, cl
    r10 = t165;

    // 0x180a9b592: xor r10, r9
    r10 = t166;

    // 0x180a9b595: imul r10, rdi
    r10 = t167;

    // 0x180a9b599: xor r10, r15
    r10 = t168;

    // 0x180a9b5a6: xor rcx, r10
    rcx = t169;

    // 0x180a9b5c0: sub r11, r8
    r11 = t170;

    // 0x180a9b5c9: or rcx, rdx
    rcx = t171;

    // 0x180a9b5cc: sete dil
    rdi = t172;

    // 0x180a9b5d0: mov r9, rdi
    r9 = v5593;

    // 0x180a9b5dd: mov rdi, r14
    rdi = v5286;

    // 0x180a9b5e0: xor rdi, rdx
    rdi = t173;

    // 0x180a9b5e3: imul rdi, rdx
    rdi = t174;

    // 0x180a9b5e7: mov rcx, rdi
    rcx = v5608;

    // 0x180a9b5ea: shr rcx, 0x3c
    rcx = t175;

    // 0x180a9b5ee: mov r13, rdi
    r13 = v5608;

    // 0x180a9b5f1: shr r13, 0x20
    r13 = t176;

    // 0x180a9b5f5: shr r13, cl
    r13 = t177;

    // 0x180a9b602: mov r10, qword ptr [rbp - 0x60]
    r10 = v2912;

    // 0x180a9b611: xor r13, rdi
    r13 = t178;

    // 0x180a9b614: imul r13, rdx
    r13 = t179;

    // 0x180a9b618: xor r13, r15
    r13 = t180;

    // 0x180a9b61b: mov rax, r13
    rax = v5681;

    // 0x180a9b61e: sub rax, r8
    rax = t181;

    // 0x180a9b621: sub rax, r11
    rax = v5690;

    // 0x180a9b62e: add rdi, rax
    rdi = t182;

    // 0x180a9b644: mov r14, r12
    r14 = v5272;

    // 0x180a9b64e: mov rbx, rcx
    rbx = v5750;

    // 0x180a9b65b: mov r9, qword ptr [rbp - 8]
    r9 = v3281;

    // 0x180a9b65f: mov rdx, r9
    rdx = v5756;

    // 0x180a9b662: xor rdx, rax
    rdx = t183;

    // 0x180a9b665: imul rdx, rax
    rdx = t184;

    // 0x180a9b669: mov rcx, rdx
    rcx = v5767;

    // 0x180a9b66c: shr rcx, 0x3c
    rcx = t185;

    // 0x180a9b670: mov r15, rdx
    r15 = v5767;

    // 0x180a9b673: shr r15, 0x20
    r15 = t186;

    // 0x180a9b677: shr r15, cl
    r15 = t187;

    // 0x180a9b684: mov r10, r9
    r10 = v5756;

    // 0x180a9b687: xor r10, rsi
    r10 = t188;

    // 0x180a9b68a: imul r10, rsi
    r10 = t189;

    // 0x180a9b68e: mov rcx, r10
    rcx = v5807;

    // 0x180a9b691: shr rcx, 0x3c
    rcx = t190;

    // 0x180a9b695: mov r12, r10
    r12 = v5807;

    // 0x180a9b698: shr r12, 0x20
    r12 = t191;

    // 0x180a9b69c: shr r12, cl
    r12 = t192;

    // 0x180a9b69f: xor r15, rdx
    r15 = t193;

    // 0x180a9b6a2: imul r15, rax
    r15 = t194;

    // 0x180a9b6a6: xor r12, r10
    r12 = t195;

    // 0x180a9b6a9: imul r12, rsi
    r12 = t196;

    // 0x180a9b6ad: xor r12, r15
    r12 = t197;

    // 0x180a9b6ba: xor rax, r12
    rax = t198;

    // 0x180a9b6c7: mov rsi, r9
    rsi = v5756;

    // 0x180a9b6ca: xor rsi, rdx
    rsi = t199;

    // 0x180a9b6cd: imul rsi, rdx
    rsi = t200;

    // 0x180a9b6d1: mov rcx, rsi
    rcx = v5885;

    // 0x180a9b6d4: shr rcx, 0x3c
    rcx = t201;

    // 0x180a9b6d8: mov r10, rsi
    r10 = v5885;

    // 0x180a9b6db: shr r10, 0x20
    r10 = t202;

    // 0x180a9b6df: shr r10, cl
    r10 = t203;

    // 0x180a9b6e2: xor r10, rsi
    r10 = t204;

    // 0x180a9b6e5: imul r10, rdx
    r10 = t205;

    // 0x180a9b6e9: xor r10, r15
    r10 = t206;

    // 0x180a9b6f6: xor rsi, r10
    rsi = t207;

    // 0x180a9b703: mov r10, r9
    r10 = v5756;

    // 0x180a9b706: xor r10, rdx
    r10 = t208;

    // 0x180a9b709: imul r10, rdx
    r10 = t209;

    // 0x180a9b70d: mov rcx, r10
    rcx = v5952;

    // 0x180a9b710: shr rcx, 0x3c
    rcx = t210;

    // 0x180a9b714: mov r12, r10
    r12 = v5952;

    // 0x180a9b717: shr r12, 0x20
    r12 = t211;

    // 0x180a9b71b: shr r12, cl
    r12 = t212;

    // 0x180a9b71e: or rsi, rax
    rsi = t213;

    // 0x180a9b721: xor r12, r10
    r12 = t214;

    // 0x180a9b724: imul r12, rdx
    r12 = t215;

    // 0x180a9b728: xor r12, r15
    r12 = t216;

    // 0x180a9b735: xor rcx, r12
    rcx = t217;

    // 0x180a9b742: add rax, r8
    rax = v5276;

    // 0x180a9b74f: sub rdx, rax
    rdx = t218;

    // 0x180a9b75a: mov r14, r10
    r14 = v6044;

    // 0x180a9b764: or rcx, rsi
    rcx = t219;

    // 0x180a9b767: sete r10b
    r10 = t220;

    // 0x180a9b775: mov rsi, r9
    rsi = v5756;

    // 0x180a9b778: xor rsi, r12
    rsi = t221;

    // 0x180a9b77b: imul rsi, r12
    rsi = t222;

    // 0x180a9b77f: mov rcx, rsi
    rcx = v6090;

    // 0x180a9b782: mov r9, rsi
    r9 = v6090;

    // 0x180a9b785: shr rcx, 0x3c
    rcx = t223;

    // 0x180a9b789: shr rsi, 0x20
    rsi = t224;

    // 0x180a9b78d: shr rsi, cl
    rsi = t225;

    // 0x180a9b793: xor rsi, r9
    rsi = t226;

    // 0x180a9b796: imul rsi, r12
    rsi = t227;

    // 0x180a9b79a: xor rsi, r15
    rsi = t228;

    // 0x180a9b79d: mov rcx, rsi
    rcx = v6137;

    // 0x180a9b7a0: sub rcx, r8
    rcx = t229;

    // 0x180a9b7a3: sub rcx, r11
    rcx = v6146;

    // 0x180a9b7a6: sub rcx, rdi
    rcx = v6154;

    // 0x180a9b7a9: sub rcx, rdx
    rcx = v6162;

    // 0x180a9b7b6: add rdi, rcx
    rdi = t230;

    // 0x180a9b7b9: add rax, qword ptr [rbp - 0x68]
    rax = t231;

    // 0x180a9b7bd: add rax, rdx
    rax = v6188;

    // 0x180a9b7ca: add rcx, rax
    rcx = t232;

    // 0x180a9b7cd: mov r15, rbx
    r15 = v6119;

    // 0x180a9b7d8: add rcx, rdi
    rcx = v6206;

    // 0x180a9b7df: mov rax, qword ptr [rbp - 0x30]
    rax = v2805;

    // 0x180a9b7e3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3648;

    // 0x180a9b7ea: sub rax, rcx
    rax = v6250;

    // 0x180a9b7ed: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5086;

    // 0x180a9b7f1: or rdi, r14
    rdi = v6050;

    // 0x180a9b7f4: or rdi, qword ptr [rbp - 0x18]
    rdi = v5552;

    // 0x180a9b7f8: or r15, qword ptr [rbp - 0x48]
    r15 = v5652;

    // 0x180a9b7fc: or rdi, qword ptr [rbp - 0x20]
    rdi = v5176;

    // 0x180a9b800: or rdi, r15
    rdi = v6278;

    // 0x180a9b807: add rax, rcx
    rax = v6252;

    // 0x180a9b81c: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2818;

    // 0x180a9b823: sub rdx, rax
    rdx = t233;

    // 0x180a9b830: add rcx, rdx
    rcx = t234;

    // 0x180a9b844: add rbx, rcx
    rbx = v6353;

    // 0x180a9b847: mov rax, qword ptr [rbp - 0x28]
    rax = v2964;

    // 0x180a9b84b: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3721;

    // 0x180a9b852: sub rax, rcx
    rax = v6373;

    // 0x180a9b859: add rax, rcx
    rax = v6375;

    // 0x180a9b860: mov rax, qword ptr [rbp - 0x38]
    rax = v3231;

    // 0x180a9b864: sub rax, qword ptr [rbp - 0x50]
    rax = t235;

    // 0x180a9b86c: add rax, qword ptr [rbp - 0xd0]
    rax = v3210;

    // 0x180a9b877: mov r14, qword ptr [rbp - 0xd8]
    r14 = v2977;

    // 0x180a9b87e: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3734;

    // 0x180a9b885: sub r14, rdx
    r14 = v6441;

    // 0x180a9b896: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3568;

    // 0x180a9b89d: mov r8, r10
    r8 = v6459;

    // 0x180a9b8a0: xor r8, rax
    r8 = v6457;

    // 0x180a9b8a7: mov rcx, r8
    rcx = v6470;

    // 0x180a9b8ae: mov r11, r8
    r11 = v6470;

    // 0x180a9b8b8: add r14, rdx
    r14 = v6443;

    // 0x180a9b8cc: mov r12, r10
    r12 = v6459;

    // 0x180a9b8cf: xor r12, rax
    r12 = v6518;

    // 0x180a9b8d6: mov rcx, r12
    rcx = v6529;

    // 0x180a9b8dd: mov r8, r12
    r8 = v6529;

    // 0x180a9b8e4: shr r8, cl
    r8 = v6544;

    // 0x180a9b908: mov rax, r10
    rax = v6459;

    // 0x180a9b90b: xor rax, r11
    rax = v6585;

    // 0x180a9b912: mov rcx, rax
    rcx = v6596;

    // 0x180a9b919: mov r12, rax
    r12 = v6596;

    // 0x180a9b944: xor r10, r9
    r10 = v6652;

    // 0x180a9b94b: mov rcx, r10
    rcx = v6661;

    // 0x180a9b952: mov r12, r10
    r12 = v6661;

    // 0x180a9b97b: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2861;

    // 0x180a9b982: mov rax, qword ptr [rbp - 8]
    rax = v6231;

    // 0x180a9b98a: mov rax, qword ptr [rbp - 0x30]
    rax = v6303;

    // 0x180a9b998: mov rax, qword ptr [rbp - 0x28]
    rax = v6389;

    // 0x180a9b9a1: mov rax, qword ptr [rbp - 0x38]
    rax = v6422;

    // 0x180a9b9b8: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3005;

    // 0x180a9b9bf: mov rax, rdx
    rax = v6816;

    // 0x180a9b9c2: and rax, 0xffffffffffffff00
    rax = t236;

    // 0x180a9b9c8: or rcx, rax
    rcx = v6820;

    // 0x180a9b9cb: mov rax, rdx
    rax = v6816;

    // 0x180a9b9ce: sub rax, rcx
    rax = t237;

    // 0x180a9b9d5: add rax, rcx
    rax = v6827;

    // 0x180a9b9e0: mov rax, qword ptr [rbp - 0x58]
    rax = v3018;

    // 0x180a9b9e4: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3652;

    // 0x180a9b9eb: sub rax, rcx
    rax = v6867;

    // 0x180a9b9f2: add rax, rcx
    rax = v6869;

    // 0x180a9b9fd: mov rax, qword ptr [rbp - 0xf8]
    rax = v3031;

    // 0x180a9ba04: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3812;

    // 0x180a9ba0b: sub rax, rcx
    rax = v6902;

    // 0x180a9ba12: add rax, rcx
    rax = v6904;

    // 0x180a9ba1d: mov rax, qword ptr [rbp - 0x100]
    rax = v3055;

    // 0x180a9ba24: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4281;

    // 0x180a9ba2b: sub rax, rcx
    rax = v6937;

    // 0x180a9ba32: mov r11, qword ptr [rbp - 0x80]
    r11 = v4883;

    // 0x180a9ba36: or rdi, r11
    rdi = v6953;

    // 0x180a9ba39: imul rdi, qword ptr [rbp - 0x108]
    rdi = t238;

    // 0x180a9ba41: add rdi, qword ptr [rbp - 0x60]
    rdi = t239;

    // 0x180a9ba4d: add rax, rcx
    rax = v6939;

    // 0x180a9ba66: mov r10, qword ptr [rbp - 0x68]
    r10 = v2792;

    // 0x180a9ba6a: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4660;

    // 0x180a9ba71: lea rcx, [r10 + rdi]
    rcx = t240;

    // 0x180a9ba75: sub rax, rcx
    rax = t241;

    // 0x180a9ba82: add rdx, rax
    rdx = t242;

    // 0x180a9ba85: mov r9, qword ptr [rbp - 0x10]
    r9 = v5086;

    // 0x180a9ba89: mov r8, qword ptr [rbp - 0x20]
    r8 = v5176;

    // 0x180a9ba8d: or r9, r8
    r9 = v7039;

    // 0x180a9ba94: add rdi, rdx
    rdi = v7015;

    // 0x180a9baa1: sub rax, rdi
    rax = t243;

    // 0x180a9baa4: add rdx, rcx
    rdx = v7017;

    // 0x180a9baa7: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5552;

    // 0x180a9baaf: add rdx, rax
    rdx = v7070;

    // 0x180a9babc: sub rax, rdx
    rax = t244;

    // 0x180a9bac9: add rcx, rdx
    rcx = t245;

    // 0x180a9bacc: mov r14, qword ptr [rbp - 0x70]
    r14 = v6044;

    // 0x180a9bad0: or r15, r14
    r15 = v7112;

    // 0x180a9bad7: add rcx, rax
    rcx = v7104;

    // 0x180a9baec: add rax, qword ptr [rbp - 0x88]
    rax = t246;

    // 0x180a9baf7: mov r8, qword ptr [rbp - 0x110]
    r8 = v2831;

    // 0x180a9bafe: add rax, r8
    rax = v7158;

    // 0x180a9bb01: sub r13, rax
    r13 = t247;

    // 0x180a9bb0e: add rcx, r13
    rcx = t248;

    // 0x180a9bb16: lea rdx, [rax + rcx]
    rdx = v7160;

    // 0x180a9bb2b: sub rsi, rax
    rsi = t249;

    // 0x180a9bb2e: sub rsi, rcx
    rsi = v7206;

    // 0x180a9bb31: sub rsi, rdi
    rsi = v7214;

    // 0x180a9bb3e: add rax, rsi
    rax = t250;

    // 0x180a9bb49: add rdx, rdi
    rdx = v7244;

    // 0x180a9bb59: add rcx, rax
    rcx = v7262;

    // 0x180a9bb75: mov rdx, r11
    rdx = v6953;

    // 0x180a9bb78: imul rsi, r11
    rsi = t251;

    // 0x180a9bb86: add rax, rsi
    rax = t252;

    // 0x180a9bb97: imul rdx, rcx
    rdx = t253;

    // 0x180a9bb9b: sub rsi, rax
    rsi = v7301;

    // 0x180a9bb9e: add rcx, rsi
    rcx = t254;

    // 0x180a9bba5: sub rsi, rcx
    rsi = v7325;

    // 0x180a9bba8: mov rdi, rsi
    rdi = v7345;

    // 0x180a9bbb5: add rsi, rdi
    rsi = t255;

    // 0x180a9bbbc: add rdx, r8
    rdx = t256;

    // 0x180a9bbbf: add rdx, rax
    rdx = v7369;

    // 0x180a9bbc2: add rdx, rcx
    rdx = v7377;

    // 0x180a9bbc5: add rdx, rsi
    rdx = v7385;

    // 0x180a9bbd2: add rax, rdx
    rax = t257;

    // 0x180a9bbd5: add rax, qword ptr [rbp - 8]
    rax = t258;

    // 0x180a9bbe0: pop rbp
    rbp = v2057;

    // 0x1803c5928: mov rsp, r12
    rsp = v6738;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6753;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6365;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6777;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6790;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6499;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6848;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6883;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6918;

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
    rax = v6966;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6985;

    // 0x1803c5938: call qword ptr [r12 + 0x38]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t259;
    *(uint8_t*)0x7fff001fee4e = t260;
    *(uint8_t*)0x7fff001fee4d = t261;
    *(uint8_t*)0x7fff001fee4c = t262;
    *(uint8_t*)0x7fff001fee4b = t263;
    *(uint8_t*)0x7fff001fee4a = t264;
    *(uint8_t*)0x7fff001fee49 = t265;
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
    *(uint8_t*)0x7fff001fee7f = t266;
    *(uint8_t*)0x7fff001fee7e = t267;
    *(uint8_t*)0x7fff001fee7d = t268;
    *(uint8_t*)0x7fff001fee7c = t269;
    *(uint8_t*)0x7fff001fee7b = t270;
    *(uint8_t*)0x7fff001fee7a = t271;
    *(uint8_t*)0x7fff001fee79 = t272;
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
    *(uint8_t*)0x7fff001fee27 = t273;
    *(uint8_t*)0x7fff001fee26 = t274;
    *(uint8_t*)0x7fff001fee25 = t275;
    *(uint8_t*)0x7fff001fee24 = t276;
    *(uint8_t*)0x7fff001fee23 = t277;
    *(uint8_t*)0x7fff001fee22 = t278;
    *(uint8_t*)0x7fff001fee21 = t279;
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
    *(uint8_t*)0x7fff001feebf = t280;
    *(uint8_t*)0x7fff001feebe = t281;
    *(uint8_t*)0x7fff001feebd = t282;
    *(uint8_t*)0x7fff001feebc = t283;
    *(uint8_t*)0x7fff001feebb = t284;
    *(uint8_t*)0x7fff001feeba = t285;
    *(uint8_t*)0x7fff001feeb9 = t286;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t287;
    *(uint8_t*)0x7fff001feec6 = t288;
    *(uint8_t*)0x7fff001feec5 = t289;
    *(uint8_t*)0x7fff001feec4 = t290;
    *(uint8_t*)0x7fff001feec3 = t291;
    *(uint8_t*)0x7fff001feec2 = t292;
    *(uint8_t*)0x7fff001feec1 = t293;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t294;
    *(uint8_t*)0x7fff001feee6 = t295;
    *(uint8_t*)0x7fff001feee5 = t296;
    *(uint8_t*)0x7fff001feee4 = t297;
    *(uint8_t*)0x7fff001feee3 = t298;
    *(uint8_t*)0x7fff001feee2 = t299;
    *(uint8_t*)0x7fff001feee1 = t300;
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
    *(uint8_t*)0x7fff001feeff = t301;
    *(uint8_t*)0x7fff001feefe = t302;
    *(uint8_t*)0x7fff001feefd = t303;
    *(uint8_t*)0x7fff001feefc = t304;
    *(uint8_t*)0x7fff001feefb = t305;
    *(uint8_t*)0x7fff001feefa = t306;
    *(uint8_t*)0x7fff001feef9 = t307;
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
    *(uint8_t*)0x7fff001fef0f = t308;
    *(uint8_t*)0x7fff001fef0e = t309;
    *(uint8_t*)0x7fff001fef0d = t310;
    *(uint8_t*)0x7fff001fef0c = t311;
    *(uint8_t*)0x7fff001fef0b = t312;
    *(uint8_t*)0x7fff001fef0a = t313;
    *(uint8_t*)0x7fff001fef09 = t314;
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
    *(uint8_t*)0x7fff001fef37 = t315;
    *(uint8_t*)0x7fff001fef36 = t316;
    *(uint8_t*)0x7fff001fef35 = t317;
    *(uint8_t*)0x7fff001fef34 = t318;
    *(uint8_t*)0x7fff001fef33 = t319;
    *(uint8_t*)0x7fff001fef32 = t320;
    *(uint8_t*)0x7fff001fef31 = t321;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t322;
    *(uint8_t*)0x7fff001fef66 = t323;
    *(uint8_t*)0x7fff001fef65 = t324;
    *(uint8_t*)0x7fff001fef64 = t325;
    *(uint8_t*)0x7fff001fef63 = t326;
    *(uint8_t*)0x7fff001fef62 = t327;
    *(uint8_t*)0x7fff001fef61 = t328;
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
    *(uint8_t*)0x7fff001fef7f = t329;
    *(uint8_t*)0x7fff001fef7e = t330;
    *(uint8_t*)0x7fff001fef7d = t331;
    *(uint8_t*)0x7fff001fef7c = t332;
    *(uint8_t*)0x7fff001fef7b = t333;
    *(uint8_t*)0x7fff001fef7a = t334;
    *(uint8_t*)0x7fff001fef79 = t335;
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
    *(uint8_t*)0x7fff001fefbf = t336;
    *(uint8_t*)0x7fff001fefbe = t337;
    *(uint8_t*)0x7fff001fefbd = t338;
    *(uint8_t*)0x7fff001fefbc = t339;
    *(uint8_t*)0x7fff001fefbb = t340;
    *(uint8_t*)0x7fff001fefba = t341;
    *(uint8_t*)0x7fff001fefb9 = t342;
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

    // 0x1803f5e31: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18097030e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18097031f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a9acea: push rbp
    *(uint8_t*)0x7fff001fee37 = t336;
    *(uint8_t*)0x7fff001fee36 = t337;
    *(uint8_t*)0x7fff001fee35 = t338;
    *(uint8_t*)0x7fff001fee34 = t339;
    *(uint8_t*)0x7fff001fee33 = t340;
    *(uint8_t*)0x7fff001fee32 = t341;
    *(uint8_t*)0x7fff001fee31 = t342;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a9acf9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x9b;
    *(uint8_t*)0x7fff001fedce = 0x65;
    *(uint8_t*)0x7fff001fedcd = 0xdf;
    *(uint8_t*)0x7fff001fedcc = 0x20;
    *(uint8_t*)0x7fff001fedcb = 0xf6;
    *(uint8_t*)0x7fff001fedca = 0x9e;
    *(uint8_t*)0x7fff001fedc9 = 0xe7;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x180a9ad02: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t343;
    *(uint8_t*)0x7fff001fee06 = t344;
    *(uint8_t*)0x7fff001fee05 = t345;
    *(uint8_t*)0x7fff001fee04 = t346;
    *(uint8_t*)0x7fff001fee03 = t347;
    *(uint8_t*)0x7fff001fee02 = t348;
    *(uint8_t*)0x7fff001fee01 = t349;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x180a9ad0b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t350;
    *(uint8_t*)0x7fff001fed56 = t351;
    *(uint8_t*)0x7fff001fed55 = t352;
    *(uint8_t*)0x7fff001fed54 = t353;
    *(uint8_t*)0x7fff001fed53 = t354;
    *(uint8_t*)0x7fff001fed52 = t355;
    *(uint8_t*)0x7fff001fed51 = t356;
    *(uint64_t*)0x7fff001fed50 = v2818;

    // 0x180a9ad17: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v2831;

    // 0x180a9ad54: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xee606fbfe2e085d0;

    // 0x180a9ad85: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v2912;

    // 0x180a9ad97: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xff;
    *(uint8_t*)0x7fff001fed2e = 0xff;
    *(uint8_t*)0x7fff001fed2d = 0x80;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0xe0;
    *(uint8_t*)0x7fff001fed29 = 0xf;
    *(uint64_t*)0x7fff001fed28 = v2941;

    // 0x180a9ada6: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t357;
    *(uint8_t*)0x7fff001fee0e = t358;
    *(uint8_t*)0x7fff001fee0d = t359;
    *(uint8_t*)0x7fff001fee0c = t360;
    *(uint8_t*)0x7fff001fee0b = t361;
    *(uint8_t*)0x7fff001fee0a = t362;
    *(uint8_t*)0x7fff001fee09 = t363;
    *(uint64_t*)0x7fff001fee08 = v2964;

    // 0x180a9adb1: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2977;

    // 0x180a9adbf: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t364;
    *(uint8_t*)0x7fff001fee16 = t365;
    *(uint8_t*)0x7fff001fee15 = t366;
    *(uint8_t*)0x7fff001fee14 = t367;
    *(uint8_t*)0x7fff001fee13 = t368;
    *(uint8_t*)0x7fff001fee12 = t369;
    *(uint8_t*)0x7fff001fee11 = t370;
    *(uint64_t*)0x7fff001fee10 = v2990;

    // 0x180a9add1: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t371;
    *(uint8_t*)0x7fff001fed46 = t372;
    *(uint8_t*)0x7fff001fed45 = t373;
    *(uint8_t*)0x7fff001fed44 = t374;
    *(uint8_t*)0x7fff001fed43 = t375;
    *(uint8_t*)0x7fff001fed42 = t376;
    *(uint8_t*)0x7fff001fed41 = t377;
    *(uint64_t*)0x7fff001fed40 = v3005;

    // 0x180a9addf: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t378;
    *(uint8_t*)0x7fff001fedde = t379;
    *(uint8_t*)0x7fff001feddd = t380;
    *(uint8_t*)0x7fff001feddc = t381;
    *(uint8_t*)0x7fff001feddb = t382;
    *(uint8_t*)0x7fff001fedda = t383;
    *(uint8_t*)0x7fff001fedd9 = t384;
    *(uint64_t*)0x7fff001fedd8 = v3018;

    // 0x180a9adea: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v3031;

    // 0x180a9adf1: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2861;

    // 0x180a9adff: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3055;

    // 0x180a9ae0d: movups xmmword ptr [rdx + rsi], xmm0
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint8_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint128_t*)0x7fff001ff070 = 0x0;

    // 0x180a9ae38: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v2844;

    // 0x180a9ae63: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint64_t*)0x7fff001ff080 = v3160;

    // 0x180a9ae94: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v3210;

    // 0x180a9ae9e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t385;
    *(uint8_t*)0x7fff001fedfe = t386;
    *(uint8_t*)0x7fff001fedfd = t387;
    *(uint8_t*)0x7fff001fedfc = t388;
    *(uint8_t*)0x7fff001fedfb = t389;
    *(uint8_t*)0x7fff001fedfa = t390;
    *(uint8_t*)0x7fff001fedf9 = t391;
    *(uint64_t*)0x7fff001fedf8 = v3231;

    // 0x180a9aec2: mov r14d, eax
    *(bytes<0>*)<sym> = t392;

    // 0x180a9aec5: and r14d, edi
    *(bytes<0>*)<sym> = t393;

    // 0x180a9aec8: lea edx, [r11 + 0x10]
    *(bytes<0>*)<sym> = t394;

    // 0x180a9aecc: and edx, edi
    *(bytes<0>*)<sym> = t395;

    // 0x180a9aed2: mov ebx, r11d
    *(bytes<0>*)<sym> = t396;

    // 0x180a9aed5: and ebx, edi
    *(bytes<0>*)<sym> = t397;

    // 0x180a9aed7: cmp edx, r14d
    *(bytes<0>*)<sym> = t398;

    // 0x180a9aeda: mov r13d, r11d
    *(bytes<0>*)<sym> = t396;

    // 0x180a9aedd: adc r13d, 0
    *(bytes<0>*)<sym> = t399;

    // 0x180a9aee1: mov dword ptr [rsi + r9], r15d
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint32_t*)0x7fff001ff04c = 0x0;

    // 0x180a9aeef: and esi, edi
    *(bytes<0>*)<sym> = t400;

    // 0x180a9aef4: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t401;
    *(uint8_t*)0x7fff001fee2e = t402;
    *(uint8_t*)0x7fff001fee2d = t403;
    *(uint8_t*)0x7fff001fee2c = t404;
    *(uint8_t*)0x7fff001fee2b = t405;
    *(uint8_t*)0x7fff001fee2a = t406;
    *(uint8_t*)0x7fff001fee29 = t407;
    *(uint64_t*)0x7fff001fee28 = v3281;

    // 0x180a9aefc: cmp esi, ebx
    *(bytes<0>*)<sym> = t408;

    // 0x180a9aefe: mov r13d, r15d
    *(bytes<0>*)<sym> = t409;

    // 0x180a9af01: adc r13d, 0
    *(bytes<0>*)<sym> = t410;

    // 0x180a9af23: lea r13d, [rax + 0xc]
    *(bytes<0>*)<sym> = t411;

    // 0x180a9af27: and r13d, edi
    *(bytes<0>*)<sym> = t412;

    // 0x180a9af2a: cmp r13d, r14d
    *(bytes<0>*)<sym> = t413;

    // 0x180a9af2d: adc r11d, 0
    *(bytes<0>*)<sym> = t414;

    // 0x180a9af3b: and r14d, edi
    *(bytes<0>*)<sym> = t415;

    // 0x180a9af3e: cmp r14d, ebx
    *(bytes<0>*)<sym> = t416;

    // 0x180a9af45: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3511;

    // 0x180a9af49: adc r15d, 0
    *(bytes<0>*)<sym> = t417;

    // 0x180a9af65: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3568;

    // 0x180a9b000: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3721;

    // 0x180a9b00b: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3734;

    // 0x180a9b04f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3812;

    // 0x180a9b060: mov dword ptr [rcx + r8], edx
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint32_t*)0x7fff001ff040 = 0x0;

    // 0x180a9b08b: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3595;

    // 0x180a9b0a2: mov qword ptr [r8 + rcx], r13
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint64_t*)0x7fff001ff038 = v3648;

    // 0x180a9b0e4: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3652;

    // 0x180a9b0f2: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3648;

    // 0x180a9b100: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a9b108: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a9b136: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a9b13e: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a9b152: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a9b17b: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4281;

    // 0x180a9b18c: mov qword ptr [rax + r8], rdx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v4281;

    // 0x180a9b2ce: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t418;
    *(uint8_t*)0x7fff001fed9e = t419;
    *(uint8_t*)0x7fff001fed9d = t420;
    *(uint8_t*)0x7fff001fed9c = t421;
    *(uint8_t*)0x7fff001fed9b = t422;
    *(uint8_t*)0x7fff001fed9a = t423;
    *(uint8_t*)0x7fff001fed99 = t424;
    *(uint64_t*)0x7fff001fed98 = v4660;

    // 0x180a9b31d: mov qword ptr [rcx + r8], rdx
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v4746;

    // 0x180a9b337: cmp r11, rax
    *(bytes<0>*)<sym> = t425;

    // 0x180a9b391: and r15d, ebx
    *(bytes<0>*)<sym> = t426;

    // 0x180a9b394: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t427;
    *(uint8_t*)0x7fff001fedb6 = t428;
    *(uint8_t*)0x7fff001fedb5 = t429;
    *(uint8_t*)0x7fff001fedb4 = t430;
    *(uint8_t*)0x7fff001fedb3 = t431;
    *(uint8_t*)0x7fff001fedb2 = t432;
    *(uint8_t*)0x7fff001fedb1 = t433;
    *(uint64_t*)0x7fff001fedb0 = v4883;

    // 0x180a9b43b: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5086;

    // 0x180a9b485: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5176;

    // 0x180a9b493: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t434;
    *(uint8_t*)0x7fff001fedae = t435;
    *(uint8_t*)0x7fff001fedad = t436;
    *(uint8_t*)0x7fff001fedac = t437;
    *(uint8_t*)0x7fff001fedab = t438;
    *(uint8_t*)0x7fff001fedaa = t439;
    *(uint8_t*)0x7fff001feda9 = t440;
    *(uint64_t*)0x7fff001feda8 = v5205;

    // 0x180a9b4c0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd11fcb3cf33cba1a;

    // 0x180a9b5b2: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5552;

    // 0x180a9b606: mov qword ptr [rcx + rsi], r10
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v5639;

    // 0x180a9b60d: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5652;

    // 0x180a9b641: cmp r12, rax
    *(bytes<0>*)<sym> = 0xaa035d269d5069e4;

    // 0x180a9b647: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x2f;
    *(uint8_t*)0x7fff001fedf6 = 0xea;
    *(uint8_t*)0x7fff001fedf5 = 0x56;
    *(uint8_t*)0x7fff001fedf4 = 0x35;
    *(uint8_t*)0x7fff001fedf3 = 0x26;
    *(uint8_t*)0x7fff001fedf2 = 0x3f;
    *(uint8_t*)0x7fff001fedf1 = 0xc4;
    *(uint64_t*)0x7fff001fedf0 = v5272;

    // 0x180a9b75d: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6044;

    // 0x180a9b7d0: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6119;

    // 0x180a9b7db: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t441;
    *(uint8_t*)0x7fff001fee2e = t442;
    *(uint8_t*)0x7fff001fee2d = t443;
    *(uint8_t*)0x7fff001fee2c = t444;
    *(uint8_t*)0x7fff001fee2b = t445;
    *(uint8_t*)0x7fff001fee2a = t446;
    *(uint8_t*)0x7fff001fee29 = t447;
    *(uint64_t*)0x7fff001fee28 = v6231;

    // 0x180a9b80a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6303;

    // 0x180a9b85c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6389;

    // 0x180a9b873: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v6422;

    // 0x180a9b986: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t448;
    *(uint8_t*)0x7fff001fee46 = t449;
    *(uint8_t*)0x7fff001fee45 = t450;
    *(uint8_t*)0x7fff001fee44 = t451;
    *(uint8_t*)0x7fff001fee43 = t452;
    *(uint8_t*)0x7fff001fee42 = t453;
    *(uint8_t*)0x7fff001fee41 = t454;
    *(uint64_t*)0x7fff001fee40 = v6740;

    // 0x180a9b98e: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6753;

    // 0x180a9b993: mov qword ptr [r12 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = 0xb4;
    *(uint8_t*)0x7fff001fee7e = 0x3e;
    *(uint8_t*)0x7fff001fee7d = 0x18;
    *(uint8_t*)0x7fff001fee7c = 0xf3;
    *(uint8_t*)0x7fff001fee7b = 0xb1;
    *(uint8_t*)0x7fff001fee7a = 0xd6;
    *(uint8_t*)0x7fff001fee79 = 0xab;
    *(uint64_t*)0x7fff001fee78 = v6365;

    // 0x180a9b99c: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v6777;

    // 0x180a9b9a5: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xf0;
    *(uint64_t*)0x7fff001feec0 = v6790;

    // 0x180a9b9ad: mov qword ptr [r12 + 0x88], r14
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6499;

    // 0x180a9b9d8: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t455;
    *(uint8_t*)0x7fff001fef0e = t456;
    *(uint8_t*)0x7fff001fef0d = t457;
    *(uint8_t*)0x7fff001fef0c = t458;
    *(uint8_t*)0x7fff001fef0b = t459;
    *(uint8_t*)0x7fff001fef0a = t460;
    *(uint8_t*)0x7fff001fef09 = t461;
    *(uint64_t*)0x7fff001fef08 = v6848;

    // 0x180a9b9f5: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6883;

    // 0x180a9ba15: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v6918;

    // 0x180a9ba45: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t462;
    *(uint8_t*)0x7fff001fefb6 = t463;
    *(uint8_t*)0x7fff001fefb5 = t464;
    *(uint8_t*)0x7fff001fefb4 = t465;
    *(uint8_t*)0x7fff001fefb3 = t466;
    *(uint8_t*)0x7fff001fefb2 = t467;
    *(uint8_t*)0x7fff001fefb1 = t468;
    *(uint64_t*)0x7fff001fefb0 = v6966;

    // 0x180a9ba50: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v6985;

    // 0x180a9bada: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t469;
    *(uint8_t*)0x7fff001fefde = t470;
    *(uint8_t*)0x7fff001fefdd = t471;
    *(uint8_t*)0x7fff001fefdc = t472;
    *(uint8_t*)0x7fff001fefdb = t473;
    *(uint8_t*)0x7fff001fefda = t474;
    *(uint8_t*)0x7fff001fefd9 = t475;
    *(uint64_t*)0x7fff001fefd8 = v7125;

    // 0x180a9bb5c: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x80;
    *(uint8_t*)0x7fff001fefe2 = 0x40;
    *(uint8_t*)0x7fff001fefe1 = 0x5d;
    *(uint64_t*)0x7fff001fefe0 = v7270;

    // 0x1803c592b: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x59;
    *(uint64_t*)0x7fff001fee38 = 0x1803c5930;

    // 0x1803c5938: call qword ptr [r12 + 0x38]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x59;
    *(uint64_t*)0x7fff001feff8 = 0x1803c593d;
```
