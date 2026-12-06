# Devirtualized pseudocode — chain driver_1403f0fe3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f0fe3` |
| seed | `0x6b4592a34a7ec365` |
| insns_emulated | `3332` |
| expected_insns | `786` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xdf282a8b72270b4e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 775 |
| raw mem_writes | 5974 |
| stmts after lifting | 1919 |
| constant-only writes before fold | 968 |
| constant-only writes after fold  | 968 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 437 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.77 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xaff23f28a78a3c82
   rdx = 0xdf282a8b7226f81c
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xdf282a8b72270b50
```

## CSE common sub-expressions

```
    t1 = (v3292 ^ v3290)
    t2 = (v3294 * v3290)
    t3 = (v3305 >> 0x3c)
    t4 = (v3314 >> 0x20)
    t5 = (v3316 >> (zext<64>(extract<7:0>(v3307)) & 0x3f))
    t6 = (v3323 ^ v3301)
    t7 = (v3350 * v3290)
    t8 = (v3363 ^ v3361)
    t9 = (v3365 * v3361)
   t10 = (v3376 >> 0x3c)
   t11 = (v3385 >> 0x20)
   t12 = (v3387 >> (zext<64>(extract<7:0>(v3378)) & 0x3f))
   t13 = (v3394 ^ v3372)
   t14 = (v3401 * v3361)
   t15 = (v3357 ^ v3408)
   t16 = (v3423 ^ v3421)
   t17 = (v3436 * v3421)
   t18 = (v3447 >> 0x3c)
   t19 = (v3456 >> 0x20)
   t20 = (v3458 >> (zext<64>(extract<7:0>(v3449)) & 0x3f))
   t21 = (v3472 ^ v3412)
   t22 = (v3465 ^ v3443)
   t23 = (v3481 * v3421)
   t24 = (v3488 ^ v3419)
   t25 = (v3510 ^ v3503)
   t26 = (v3512 | v3474)
   t27 = (v3528 ^ v3526)
   t28 = (v3530 * v3526)
   t29 = (v3541 >> 0x3c)
   t30 = (v3550 >> 0x20)
   t31 = (v3552 >> (zext<64>(extract<7:0>(v3543)) & 0x3f))
   t32 = (v3559 ^ v3537)
   t33 = (v3566 * v3526)
   t34 = (v3573 ^ v3419)
   t35 = (v3584 ^ v3577)
   t36 = (v3586 | v3519)
   t37 = concat(0x0, ((v3607 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3613)
   t39 = (v3656 | v3643)
   t40 = (v3728 * v3721)
   t41 = (v3734 + v3730)
   t42 = (v3736 * v2051)
   t43 = (v4551 ^ v4549)
   t44 = (v4553 * v4549)
   t45 = (v4564 >> 0x3c)
   t46 = (v4573 >> 0x20)
   t47 = (v4575 >> (zext<64>(extract<7:0>(v4566)) & 0x3f))
   t48 = (v4591 ^ v4589)
   t49 = (v4593 * v4589)
   t50 = (v4604 >> 0x3c)
   t51 = (v4613 >> 0x20)
   t52 = (v4615 >> (zext<64>(extract<7:0>(v4606)) & 0x3f))
   t53 = (v4582 ^ v4560)
   t54 = (v4629 * v4549)
   t55 = (v4622 ^ v4600)
   t56 = (v4640 * v4589)
   t57 = (v4647 ^ v4636)
   t58 = (v4658 + v4651)
   t59 = (v4670 ^ v4668)
   t60 = (v4672 * v4668)
   t61 = (v4683 >> 0x3c)
   t62 = (v4692 >> 0x20)
   t63 = (v4694 >> (zext<64>(extract<7:0>(v4685)) & 0x3f))
   t64 = (v4701 ^ v4679)
   t65 = (v4708 * v4668)
   t66 = (v4715 ^ v4636)
   t67 = (v4726 ^ v4719)
   t68 = (v4737 ^ v4735)
   t69 = (v4739 * v4735)
   t70 = (v4750 >> 0x3c)
   t71 = (v4759 >> 0x20)
   t72 = (v4761 >> (zext<64>(extract<7:0>(v4752)) & 0x3f))
   t73 = (v4768 ^ v4746)
   t74 = (v4775 * v4735)
   t75 = (v4782 ^ v4636)
   t76 = (v4793 ^ v4786)
   t77 = (v4795 | v4728)
   t78 = concat(0x0, ((v4814 == 1) ? 0x1 : 0x0))
   t79 = (v4820 ^ v4818)
   t80 = (v4822 * v4818)
   t81 = (v4833 >> 0x3c)
   t82 = (v4842 >> 0x20)
   t83 = (v4844 >> (zext<64>(extract<7:0>(v4835)) & 0x3f))
   t84 = (v4851 ^ v4829)
   t85 = (v4858 * v4818)
   t86 = (v4865 ^ v4636)
   t87 = concat(0x0, ((v4884 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v4890)
   t89 = (v4902 ^ v4900)
   t90 = (v4904 * v4900)
   t91 = (v4915 >> 0x3c)
   t92 = (v4924 >> 0x20)
   t93 = (v4926 >> (zext<64>(extract<7:0>(v4917)) & 0x3f))
   t94 = (v4942 ^ v4940)
   t95 = (v4944 * v4940)
   t96 = (v4955 >> 0x3c)
   t97 = (v4964 >> 0x20)
   t98 = (v4966 >> (zext<64>(extract<7:0>(v4957)) & 0x3f))
   t99 = (v4933 ^ v4911)
  t100 = (v4980 * v4900)
  t101 = (v4973 ^ v4951)
  t102 = (v4991 * v4940)
  t103 = (v4998 ^ v4987)
  t104 = (v5009 ^ v5002)
  t105 = (v5020 ^ v5018)
  t106 = (v5022 * v5018)
  t107 = (v5033 >> 0x3c)
  t108 = (v5042 >> 0x20)
  t109 = (v5044 >> (zext<64>(extract<7:0>(v5035)) & 0x3f))
  t110 = (v5051 ^ v5029)
  t111 = (v5058 * v5018)
  t112 = (v5065 ^ v4987)
  t113 = (v5076 ^ v5069)
  t114 = (v5087 ^ v5085)
  t115 = (v5089 * v5085)
  t116 = (v5100 >> 0x3c)
  t117 = (v5109 >> 0x20)
  t118 = (v5111 >> (zext<64>(extract<7:0>(v5102)) & 0x3f))
  t119 = (v5078 | v5011)
  t120 = (v5118 ^ v5096)
  t121 = (v5132 * v5085)
  t122 = (v5139 ^ v4987)
  t123 = (v5150 ^ v5143)
  t124 = (v4660 * v4898)
  t125 = (v5189 - v5159)
  t126 = (v5152 | v5125)
  t127 = concat(0x0, ((v5226 == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v5234)
  t129 = concat(extract<63:8>(v5125), 0x1)
  t130 = (v5251 | v5182)
  t131 = (v5253 | v5260)
  t132 = (v5262 | v3658)
  t133 = (v5280 | v5269)
  t134 = (v5305 * v5287)
  t135 = (v5311 + v5307)
  t136 = (v5313 * v3787)
  t137 = (v3787 ^ v5325)
  t138 = (v5327 * v5325)
  t139 = (v5338 >> 0x3c)
  t140 = (v5347 >> 0x20)
  t141 = (v5349 >> (zext<64>(extract<7:0>(v5340)) & 0x3f))
  t142 = (v5356 ^ v5334)
  t143 = (v5363 * v5325)
  t144 = (v5370 ^ v4987)
  t145 = (v5199 + v5159)
  t146 = (v5374 - v5381)
  t147 = (v5397 + v5389)
  t148 = (v5399 * v5235)
  t149 = (v5407 + v5381)
  t150 = (v5488 - v5411)
  t151 = (v5502 - v5411)
  t152 = (v5504 - v5498)
  t153 = (v5522 ^ v5520)
  t154 = (v5524 * v5520)
  t155 = (v5535 >> 0x3c)
  t156 = (v5544 >> 0x20)
  t157 = (v5546 >> (zext<64>(extract<7:0>(v5537)) & 0x3f))
  t158 = (v5560 + v5512)
  t159 = (v5553 ^ v5531)
  t160 = (v5570 * v5520)
  t161 = (v5577 ^ v3419)
  t162 = (v5592 + v5411)
  t163 = (v5581 - v5411)
  t164 = (v5602 - v5498)
  t165 = (v5626 - v5594)
  t166 = (v5618 - v5636)
  t167 = (v5648 + v5640)
  t168 = (v5594 + v3761)
  t169 = (v5658 + v5636)
  t170 = (v5674 + v5666)
  t171 = (v5650 * v5684)
  t172 = (v5676 + v5686)
  t173 = (v5713 * v5709)
  t174 = (v5719 * v5711)
  t175 = (v5727 + v5721)
  t176 = (v5721 - v5739)
  t177 = (v5709 + v5754)
  t178 = (v5762 * v5235)
  t179 = (v5235 | v5737)
  t180 = -(v5801)
  t181 = (v5811 * v5785)
  t182 = (v5823 * v5801)
  t183 = (v5825 - v5819)
  t184 = (v5837 + v5819)
  t185 = (v5841 + v5801)
  t186 = -(v5841)
  t187 = (v5859 - v5801)
  t188 = (v5861 + v3815)
  t189 = (v5877 + v5909)
  t190 = (v5901 - v5909)
  t191 = (v5921 * v5684)
  t192 = (v5929 + v5913)
  t193 = concat(extract<63:8>(v5978), 0x0)
  t194 = concat(extract<63:8>(v5801), ((v5226 == 0) ? 0x1 : 0x0))
  t195 = concat(extract<63:8>(v5801), (((v5226 == 0) ? 0x1 : 0x0) & 0xb4))
  t196 = (v5785 | v5725)
  t197 = (v6036 * v6043)
  t198 = (v6027 + v6045)
  t199 = (v6057 + v6049)
  t200 = (v6018 * v6043)
  t201 = (v6067 * v6071)
  t202 = (v6059 + v6075)
  t203 = (v5754 - v5770)
  t204 = (v6113 + v6105)
  t205 = (v6138 | v3658)
  t206 = zext<?>(v6155)
  t207 = (v6147 | v6156)
  t208 = (v6171 * v6158)
  t209 = (v6179 + v6169)
  t210 = (v6202 * v6204)
  t211 = (v6210 + v6206)
  t212 = (v6212 * v6220)
  t213 = (v6237 * v6204)
  t214 = (v6243 + v6239)
  t215 = (v6245 * v3815)
  t216 = (v6270 * v6272)
  t217 = (v6073 * v6278)
  t218 = (v6280 + v6274)
  t219 = (v6302 * v6272)
  t220 = (v6272 * v6278)
  t221 = (v6075 - v6087)
  t222 = (v6304 + v6312)
  t223 = (v6294 + v6312)
  t224 = (v6308 + v6312)
  t225 = (v6087 + v6284)
  t226 = (v6364 - v6382)
  t227 = (v6372 + v6382)
  t228 = (v6386 * v6402)
  t229 = (v6394 + v6404)
  t230 = (v6436 - v6220)
  t231 = (v6446 * v6438)
  t232 = (v6453 + v6220)
  t233 = (v6105 - v6560)
  t234 = (v6570 + v6562)
  t235 = (v6592 + v6584)
  t236 = (v6584 - v6602)
  t237 = (v6614 + v6606)
  t238 = (v6616 * v6402)
  t239 = (v5715 + v3789)
  t240 = (v6628 + v5739)
  t241 = (v6636 + v5770)
  t242 = (v6644 + v6560)
  t243 = (v6660 + v6602)
  t244 = (v6668 + v6624)
  t245 = (v6684 + v6676)
  t246 = (v6686 + v5690)
  t247 = (v6844 * v6842)
  t248 = (v6850 >> 0x20)
  t249 = (v6859 >> 0x3c)
  t250 = (v6852 >> (zext<64>(extract<7:0>(v6861)) & 0x3f))
  t251 = (v6868 ^ v6846)
  t252 = (v6875 * v6842)
  t253 = (v6882 ^ v6840)
  t254 = concat(extract<63:8>(v6780), 0x0)
  t255 = (v6897 * v6886)
  t256 = (v6903 ^ v6840)
  t257 = (v6905 ^ v6899)
  t258 = (v6919 * v6886)
  t259 = (v6925 - v6921)
  t260 = extract<63:56>(v2048)
  t261 = extract<55:48>(v2048)
  t262 = extract<47:40>(v2048)
  t263 = extract<39:32>(v2048)
  t264 = extract<31:24>(v2048)
  t265 = extract<23:16>(v2048)
  t266 = extract<15:8>(v2048)
  t267 = extract<63:56>(v2050)
  t268 = extract<55:48>(v2050)
  t269 = extract<47:40>(v2050)
  t270 = extract<39:32>(v2050)
  t271 = extract<31:24>(v2050)
  t272 = extract<23:16>(v2050)
  t273 = extract<15:8>(v2050)
  t274 = extract<63:56>(v2054)
  t275 = extract<55:48>(v2054)
  t276 = extract<47:40>(v2054)
  t277 = extract<39:32>(v2054)
  t278 = extract<31:24>(v2054)
  t279 = extract<23:16>(v2054)
  t280 = extract<15:8>(v2054)
  t281 = extract<63:56>(v2058)
  t282 = extract<55:48>(v2058)
  t283 = extract<47:40>(v2058)
  t284 = extract<39:32>(v2058)
  t285 = extract<31:24>(v2058)
  t286 = extract<23:16>(v2058)
  t287 = extract<15:8>(v2058)
  t288 = extract<63:56>(v2056)
  t289 = extract<55:48>(v2056)
  t290 = extract<47:40>(v2056)
  t291 = extract<39:32>(v2056)
  t292 = extract<31:24>(v2056)
  t293 = extract<23:16>(v2056)
  t294 = extract<15:8>(v2056)
  t295 = extract<63:56>(v2051)
  t296 = extract<55:48>(v2051)
  t297 = extract<47:40>(v2051)
  t298 = extract<39:32>(v2051)
  t299 = extract<31:24>(v2051)
  t300 = extract<23:16>(v2051)
  t301 = extract<15:8>(v2051)
  t302 = extract<63:56>(v2053)
  t303 = extract<55:48>(v2053)
  t304 = extract<47:40>(v2053)
  t305 = extract<39:32>(v2053)
  t306 = extract<31:24>(v2053)
  t307 = extract<23:16>(v2053)
  t308 = extract<15:8>(v2053)
  t309 = extract<63:56>(v2055)
  t310 = extract<55:48>(v2055)
  t311 = extract<47:40>(v2055)
  t312 = extract<39:32>(v2055)
  t313 = extract<31:24>(v2055)
  t314 = extract<23:16>(v2055)
  t315 = extract<15:8>(v2055)
  t316 = extract<63:56>(v2057)
  t317 = extract<55:48>(v2057)
  t318 = extract<47:40>(v2057)
  t319 = extract<39:32>(v2057)
  t320 = extract<31:24>(v2057)
  t321 = extract<23:16>(v2057)
  t322 = extract<15:8>(v2057)
  t323 = extract<63:56>(v2403)
  t324 = extract<55:48>(v2403)
  t325 = extract<47:40>(v2403)
  t326 = extract<39:32>(v2403)
  t327 = extract<31:24>(v2403)
  t328 = extract<23:16>(v2403)
  t329 = extract<15:8>(v2403)
  t330 = extract<63:56>(v2059)
  t331 = extract<55:48>(v2059)
  t332 = extract<47:40>(v2059)
  t333 = extract<39:32>(v2059)
  t334 = extract<31:24>(v2059)
  t335 = extract<23:16>(v2059)
  t336 = extract<15:8>(v2059)
  t337 = extract<63:56>(v2049)
  t338 = extract<55:48>(v2049)
  t339 = extract<47:40>(v2049)
  t340 = extract<39:32>(v2049)
  t341 = extract<31:24>(v2049)
  t342 = extract<23:16>(v2049)
  t343 = extract<15:8>(v2049)
  t344 = extract<63:56>(v3288)
  t345 = extract<55:48>(v3288)
  t346 = extract<47:40>(v3288)
  t347 = extract<39:32>(v3288)
  t348 = extract<31:24>(v3288)
  t349 = extract<23:16>(v3288)
  t350 = extract<15:8>(v3288)
  t351 = extract<63:56>(v3419)
  t352 = extract<55:48>(v3419)
  t353 = extract<47:40>(v3419)
  t354 = extract<39:32>(v3419)
  t355 = extract<31:24>(v3419)
  t356 = extract<23:16>(v3419)
  t357 = extract<15:8>(v3419)
  t358 = (extract<31:0>(v3611) & 0x1)
  t359 = extract<63:56>(v3614)
  t360 = extract<55:48>(v3614)
  t361 = extract<47:40>(v3614)
  t362 = extract<39:32>(v3614)
  t363 = extract<31:24>(v3613)
  t364 = extract<23:16>(v3613)
  t365 = extract<15:8>(v3613)
  t366 = extract<63:56>(v3658)
  t367 = extract<55:48>(v3658)
  t368 = extract<47:40>(v3658)
  t369 = extract<39:32>(v3658)
  t370 = extract<31:24>(v3658)
  t371 = extract<23:16>(v3658)
  t372 = extract<15:8>(v3658)
  t373 = extract<63:56>(v3746)
  t374 = extract<55:48>(v3746)
  t375 = extract<47:40>(v3746)
  t376 = extract<39:32>(v3746)
  t377 = extract<31:24>(v3746)
  t378 = extract<23:16>(v3746)
  t379 = extract<15:8>(v3746)
  t380 = extract<63:56>(v3774)
  t381 = extract<55:48>(v3774)
  t382 = extract<47:40>(v3774)
  t383 = extract<39:32>(v3774)
  t384 = extract<31:24>(v3774)
  t385 = extract<23:16>(v3774)
  t386 = extract<15:8>(v3774)
  t387 = extract<63:56>(v3802)
  t388 = extract<55:48>(v3802)
  t389 = extract<47:40>(v3802)
  t390 = extract<39:32>(v3802)
  t391 = extract<31:24>(v3802)
  t392 = extract<23:16>(v3802)
  t393 = extract<15:8>(v3802)
  t394 = extract<63:56>(v3815)
  t395 = extract<55:48>(v3815)
  t396 = extract<47:40>(v3815)
  t397 = extract<39:32>(v3815)
  t398 = extract<31:24>(v3815)
  t399 = extract<23:16>(v3815)
  t400 = extract<15:8>(v3815)
  t401 = extract<63:56>(v3828)
  t402 = extract<55:48>(v3828)
  t403 = extract<47:40>(v3828)
  t404 = extract<39:32>(v3828)
  t405 = extract<31:24>(v3828)
  t406 = extract<23:16>(v3828)
  t407 = extract<15:8>(v3828)
  t408 = extract<63:56>(v3841)
  t409 = extract<55:48>(v3841)
  t410 = extract<47:40>(v3841)
  t411 = extract<39:32>(v3841)
  t412 = extract<31:24>(v3841)
  t413 = extract<23:16>(v3841)
  t414 = extract<15:8>(v3841)
  t415 = (v4869 - v4876)
  t416 = (extract<31:0>(v4888) & extract<31:0>(v4816))
  t417 = extract<63:56>(v4898)
  t418 = extract<55:48>(v4898)
  t419 = extract<47:40>(v4898)
  t420 = extract<39:32>(v4898)
  t421 = extract<31:24>(v4890)
  t422 = extract<23:16>(v4890)
  t423 = extract<15:8>(v4890)
  t424 = (extract<31:0>(v5228) & 0x1)
  t425 = extract<63:56>(v5287)
  t426 = extract<55:48>(v5287)
  t427 = extract<47:40>(v5287)
  t428 = extract<39:32>(v5287)
  t429 = extract<31:24>(v5287)
  t430 = extract<23:16>(v5287)
  t431 = extract<15:8>(v5287)
  t432 = extract<63:56>(v5690)
  t433 = extract<55:48>(v5690)
  t434 = extract<47:40>(v5690)
  t435 = extract<39:32>(v5690)
  t436 = extract<31:24>(v5690)
  t437 = extract<23:16>(v5690)
  t438 = extract<15:8>(v5690)
  t439 = extract<63:56>(v5739)
  t440 = extract<55:48>(v5739)
  t441 = extract<47:40>(v5739)
  t442 = extract<39:32>(v5739)
  t443 = extract<31:24>(v5739)
  t444 = extract<23:16>(v5739)
  t445 = extract<15:8>(v5739)
  t446 = extract<63:56>(v5770)
  t447 = extract<55:48>(v5770)
  t448 = extract<47:40>(v5770)
  t449 = extract<39:32>(v5770)
  t450 = extract<31:24>(v5770)
  t451 = extract<23:16>(v5770)
  t452 = extract<15:8>(v5770)
  t453 = extract<63:56>(v5943)
  t454 = extract<55:48>(v5943)
  t455 = extract<47:40>(v5943)
  t456 = extract<39:32>(v5943)
  t457 = extract<31:24>(v5943)
  t458 = extract<23:16>(v5943)
  t459 = extract<15:8>(v5943)
  t460 = extract<63:56>(v5933)
  t461 = extract<55:48>(v5933)
  t462 = extract<47:40>(v5933)
  t463 = extract<39:32>(v5933)
  t464 = extract<31:24>(v5933)
  t465 = extract<23:16>(v5933)
  t466 = extract<15:8>(v5933)
  t467 = extract<63:56>(v5321)
  t468 = extract<55:48>(v5321)
  t469 = extract<47:40>(v5321)
  t470 = extract<39:32>(v5321)
  t471 = extract<31:24>(v5321)
  t472 = extract<23:16>(v5321)
  t473 = extract<15:8>(v5321)
  t474 = extract<63:56>(v5978)
  t475 = extract<55:48>(v5978)
  t476 = extract<47:40>(v5978)
  t477 = extract<39:32>(v5978)
  t478 = extract<31:24>(v5978)
  t479 = extract<23:16>(v5978)
  t480 = extract<15:8>(v5978)
  t481 = extract<63:56>(v6123)
  t482 = extract<55:48>(v6123)
  t483 = extract<47:40>(v6123)
  t484 = extract<39:32>(v6123)
  t485 = extract<31:24>(v6123)
  t486 = extract<23:16>(v6123)
  t487 = extract<15:8>(v6123)
  t488 = (((v5226 == 0) ? 0x1 : 0x0) & 0xb4)
  t489 = zext<?>(v6154)
  t490 = extract<63:56>(v6183)
  t491 = extract<55:48>(v6183)
  t492 = extract<47:40>(v6183)
  t493 = extract<39:32>(v6183)
  t494 = extract<31:24>(v6183)
  t495 = extract<23:16>(v6183)
  t496 = extract<15:8>(v6183)
  t497 = extract<63:56>(v6222)
  t498 = extract<55:48>(v6222)
  t499 = extract<47:40>(v6222)
  t500 = extract<39:32>(v6222)
  t501 = extract<31:24>(v6222)
  t502 = extract<23:16>(v6222)
  t503 = extract<15:8>(v6222)
  t504 = extract<63:56>(v6253)
  t505 = extract<55:48>(v6253)
  t506 = extract<47:40>(v6253)
  t507 = extract<39:32>(v6253)
  t508 = extract<31:24>(v6253)
  t509 = extract<23:16>(v6253)
  t510 = extract<15:8>(v6253)
  t511 = extract<63:56>(v6408)
  t512 = extract<55:48>(v6408)
  t513 = extract<47:40>(v6408)
  t514 = extract<39:32>(v6408)
  t515 = extract<31:24>(v6408)
  t516 = extract<23:16>(v6408)
  t517 = extract<15:8>(v6408)
  t518 = extract<63:56>(v6457)
  t519 = extract<55:48>(v6457)
  t520 = extract<47:40>(v6457)
  t521 = extract<39:32>(v6457)
  t522 = extract<31:24>(v6457)
  t523 = extract<23:16>(v6457)
  t524 = extract<15:8>(v6457)
  t525 = extract<63:56>(v6750)
  t526 = extract<55:48>(v6750)
  t527 = extract<47:40>(v6750)
  t528 = extract<39:32>(v6750)
  t529 = extract<31:24>(v6750)
  t530 = extract<23:16>(v6750)
  t531 = extract<15:8>(v6750)
  t532 = extract<63:56>(v6780)
  t533 = extract<55:48>(v6780)
  t534 = extract<47:40>(v6780)
  t535 = extract<39:32>(v6780)
  t536 = extract<31:24>(v6780)
  t537 = extract<23:16>(v6780)
  t538 = extract<15:8>(v6780)
  t539 = extract<7:0>(v6921)
  t540 = (0x2 * extract<7:0>(v6921))
  t541 = (0x3 * extract<7:0>(v6921))
  t542 = (0x4 * extract<7:0>(v6921))
  t543 = (0x5 * extract<7:0>(v6921))
  t544 = (0x6 * extract<7:0>(v6921))
  t545 = (0x7 * extract<7:0>(v6921))
  t546 = (0x8 * extract<7:0>(v6921))
  t547 = (0x9 * extract<7:0>(v6921))
  t548 = (0xa * extract<7:0>(v6921))
  t549 = (0xb * extract<7:0>(v6921))
  t550 = (0xc * extract<7:0>(v6921))
  t551 = (0xd * extract<7:0>(v6921))
  t552 = (0xe * extract<7:0>(v6921))
  t553 = (0xf * extract<7:0>(v6921))
  t554 = (0x10 * extract<7:0>(v6921))
  t555 = (0x11 * extract<7:0>(v6921))
  t556 = (0x12 * extract<7:0>(v6921))
  t557 = (0x13 * extract<7:0>(v6921))
  t558 = (0x14 * extract<7:0>(v6921))
  t559 = (0x15 * extract<7:0>(v6921))
  t560 = (0x16 * extract<7:0>(v6921))
  t561 = (0x17 * extract<7:0>(v6921))
  t562 = (0x18 * extract<7:0>(v6921))
  t563 = (0x19 * extract<7:0>(v6921))
  t564 = (0x1a * extract<7:0>(v6921))
  t565 = (0x1b * extract<7:0>(v6921))
  t566 = (0x1c * extract<7:0>(v6921))
  t567 = (0x1d * extract<7:0>(v6921))
  t568 = (0x1e * extract<7:0>(v6921))
  t569 = (0x1f * extract<7:0>(v6921))
  t570 = (0x20 * extract<7:0>(v6921))
  t571 = (0x21 * extract<7:0>(v6921))
  t572 = (0x22 * extract<7:0>(v6921))
  t573 = (0x23 * extract<7:0>(v6921))
  t574 = (0x24 * extract<7:0>(v6921))
  t575 = (0x25 * extract<7:0>(v6921))
  t576 = (0x26 * extract<7:0>(v6921))
  t577 = (0x27 * extract<7:0>(v6921))
  t578 = (0x28 * extract<7:0>(v6921))
  t579 = (0x29 * extract<7:0>(v6921))
  t580 = (0x2a * extract<7:0>(v6921))
  t581 = (0x2b * extract<7:0>(v6921))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140faf33e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a672ae: mov rbp, rsp
    rbp = v2770;

    // 0x142a672b8: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x142a672c4: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x142a67300: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x142a67326: imul rsi, rax
    rsi = v2893;

    // 0x142a67376: mov rax, r11
    rax = v2860;

    // 0x142a67379: xor r11, r10
    r11 = v2975;

    // 0x142a67380: mov rcx, r11
    rcx = v2986;

    // 0x142a67387: mov r9, r11
    r9 = v2986;

    // 0x142a67394: mov r11, rax
    r11 = v2977;

    // 0x142a673a1: xor r11, rbx
    r11 = v3024;

    // 0x142a673a8: mov rcx, r11
    rcx = v3033;

    // 0x142a673af: mov r14, r11
    r14 = v3033;

    // 0x142a673c4: mov r10, rax
    r10 = v2977;

    // 0x142a673c7: mov r13, rax
    r13 = v2977;

    // 0x142a673d1: mov rax, r14
    rax = v3073;

    // 0x142a673de: xor r10, r11
    r10 = v3101;

    // 0x142a673e5: mov rcx, r10
    rcx = v3110;

    // 0x142a673ec: mov rbx, r10
    rbx = v3110;

    // 0x142a67426: mov r10, r13
    r10 = v3079;

    // 0x142a67437: xor r10, r11
    r10 = v3206;

    // 0x142a6743e: mov rcx, r10
    rcx = v3215;

    // 0x142a67445: mov r14, r10
    r14 = v3215;

    // 0x142a6746f: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142a67481: mov r14, rax
    r14 = v3288;

    // 0x142a67484: xor r14, r11
    r14 = t1;

    // 0x142a67487: imul r14, r11
    r14 = t2;

    // 0x142a6748b: mov rcx, r14
    rcx = v3301;

    // 0x142a6748e: shr rcx, 0x3c
    rcx = t3;

    // 0x142a67492: mov r10, r14
    r10 = v3301;

    // 0x142a67495: shr r10, 0x20
    r10 = t4;

    // 0x142a67499: shr r10, cl
    r10 = t5;

    // 0x142a674a6: xor r10, r14
    r10 = t6;

    // 0x142a674a9: imul r10, r11
    r10 = t7;

    // 0x142a674b7: mov r11, rax
    r11 = v3288;

    // 0x142a674ba: xor r11, r9
    r11 = t8;

    // 0x142a674bd: imul r11, r9
    r11 = t9;

    // 0x142a674c1: mov rcx, r11
    rcx = v3372;

    // 0x142a674c4: shr rcx, 0x3c
    rcx = t10;

    // 0x142a674c8: mov r14, r11
    r14 = v3372;

    // 0x142a674cb: shr r14, 0x20
    r14 = t11;

    // 0x142a674cf: shr r14, cl
    r14 = t12;

    // 0x142a674d2: xor r14, r11
    r14 = t13;

    // 0x142a674d5: imul r14, r9
    r14 = t14;

    // 0x142a674d9: xor r10, r14
    r10 = t15;

    // 0x142a674dc: mov r13, r14
    r13 = v3408;

    // 0x142a674e9: mov r11, rax
    r11 = v3288;

    // 0x142a674f0: xor r11, r9
    r11 = t16;

    // 0x142a674f3: imul r11, r9
    r11 = t17;

    // 0x142a674f7: mov rcx, r11
    rcx = v3443;

    // 0x142a674fa: shr rcx, 0x3c
    rcx = t18;

    // 0x142a674fe: mov r14, r11
    r14 = v3443;

    // 0x142a67501: shr r14, 0x20
    r14 = t19;

    // 0x142a67505: shr r14, cl
    r14 = t20;

    // 0x142a67512: xor rcx, r10
    rcx = t21;

    // 0x142a67515: xor r14, r11
    r14 = t22;

    // 0x142a67518: imul r14, r9
    r14 = t23;

    // 0x142a67523: xor r14, r13
    r14 = t24;

    // 0x142a67530: xor r9, r14
    r9 = t25;

    // 0x142a67533: or r9, rcx
    r9 = t26;

    // 0x142a67540: mov r11, rax
    r11 = v3288;

    // 0x142a67543: xor r11, r10
    r11 = t27;

    // 0x142a67546: imul r11, r10
    r11 = t28;

    // 0x142a6754a: mov rcx, r11
    rcx = v3537;

    // 0x142a6754d: shr rcx, 0x3c
    rcx = t29;

    // 0x142a67551: mov r14, r11
    r14 = v3537;

    // 0x142a67554: shr r14, 0x20
    r14 = t30;

    // 0x142a67558: shr r14, cl
    r14 = t31;

    // 0x142a6755b: xor r14, r11
    r14 = t32;

    // 0x142a6755e: imul r14, r10
    r14 = t33;

    // 0x142a67562: xor r14, r13
    r14 = t34;

    // 0x142a6756f: xor rcx, r14
    rcx = t35;

    // 0x142a67578: or rcx, r9
    rcx = t36;

    // 0x142a67580: sete al
    rax = t37;

    // 0x142a67583: and eax, r15d
    rax = t38;

    // 0x142a67596: mov r10, rax
    r10 = v3614;

    // 0x142a67599: or r10, r9
    r10 = t39;

    // 0x142a675b4: or rdi, rcx
    rdi = v3689;

    // 0x142a675b7: or rdi, rsi
    rdi = v3332;

    // 0x142a675ba: or rdi, r10
    rdi = v3658;

    // 0x142a675c7: imul rcx, rdi
    rcx = t40;

    // 0x142a675d5: add rdi, rcx
    rdi = t41;

    // 0x142a675e1: imul rdi, qword ptr [r12 + 0xe8]
    rdi = t42;

    // 0x142a675f1: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142a675f9: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x142a67605: mov r13, qword ptr [r12 + 0x50]
    r13 = v2054;

    // 0x142a6760a: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142a67619: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142a67628: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142a67637: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142a67643: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142a6766b: mov rsi, rdx
    rsi = v2805;

    // 0x142a67675: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2864;

    // 0x142a67679: mov rcx, rdx
    rcx = v3897;

    // 0x142a6768c: imul r8, qword ptr [rbp - 8]
    r8 = v3911;

    // 0x142a67691: mov rax, qword ptr [rbp - 0x38]
    rax = v2792;

    // 0x142a676c1: imul rdx, r8
    rdx = v3960;

    // 0x142a67703: imul r10, r15
    r10 = v4040;

    // 0x142a6770a: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2977;

    // 0x142a6770e: mov r15, rdi
    r15 = v4076;

    // 0x142a6771d: mov r12, rdi
    r12 = v4076;

    // 0x142a6772e: mov rax, rdx
    rax = v4116;

    // 0x142a6773c: mov r8, r10
    r8 = v4129;

    // 0x142a6774a: add r8, r14
    r8 = v4142;

    // 0x142a6774d: mov rbx, r8
    rbx = v4146;

    // 0x142a67750: add r8, rax
    r8 = v4122;

    // 0x142a67760: add rax, rax
    rax = v4166;

    // 0x142a6776d: add r11, r8
    r11 = v4181;

    // 0x142a67770: mov rsi, r11
    rsi = v4183;

    // 0x142a67773: sub r11, rax
    r11 = v4183;

    // 0x142a67784: add r15, rax
    r15 = v4201;

    // 0x142a6778b: add r10, r15
    r10 = v4209;

    // 0x142a6779d: add rdx, rax
    rdx = v4239;

    // 0x142a677a0: add rdx, r10
    rdx = v4224;

    // 0x142a677b3: mov r15, r8
    r15 = v4156;

    // 0x142a677c6: mov rdi, r10
    rdi = v4275;

    // 0x142a677f3: mov rax, r10
    rax = v4275;

    // 0x142a67838: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2805;

    // 0x142a67856: imul rdx, qword ptr [rbp - 0x20]
    rdx = v4516;

    // 0x142a67876: mov rsi, r13
    rsi = v3787;

    // 0x142a67879: xor rsi, rdx
    rsi = t43;

    // 0x142a6787c: imul rsi, rdx
    rsi = t44;

    // 0x142a67880: mov rcx, rsi
    rcx = v4560;

    // 0x142a67883: shr rcx, 0x3c
    rcx = t45;

    // 0x142a67887: mov rax, rsi
    rax = v4560;

    // 0x142a6788a: shr rax, 0x20
    rax = t46;

    // 0x142a6788e: shr rax, cl
    rax = t47;

    // 0x142a6789b: mov r9, r13
    r9 = v3787;

    // 0x142a6789e: xor r9, r8
    r9 = t48;

    // 0x142a678a1: imul r9, r8
    r9 = t49;

    // 0x142a678a5: mov rcx, r9
    rcx = v4600;

    // 0x142a678a8: shr rcx, 0x3c
    rcx = t50;

    // 0x142a678ac: mov r11, r9
    r11 = v4600;

    // 0x142a678af: shr r11, 0x20
    r11 = t51;

    // 0x142a678b3: shr r11, cl
    r11 = t52;

    // 0x142a678b6: xor rax, rsi
    rax = t53;

    // 0x142a678b9: imul rax, rdx
    rax = t54;

    // 0x142a678bd: xor r11, r9
    r11 = t55;

    // 0x142a678c0: imul r11, r8
    r11 = t56;

    // 0x142a678c4: xor r11, rax
    r11 = t57;

    // 0x142a678d1: add r14, r11
    r14 = t58;

    // 0x142a678de: mov rsi, r13
    rsi = v3787;

    // 0x142a678e1: xor rsi, rdx
    rsi = t59;

    // 0x142a678e4: imul rsi, rdx
    rsi = t60;

    // 0x142a678e8: mov rcx, rsi
    rcx = v4679;

    // 0x142a678eb: shr rcx, 0x3c
    rcx = t61;

    // 0x142a678ef: mov r8, rsi
    r8 = v4679;

    // 0x142a678f2: shr r8, 0x20
    r8 = t62;

    // 0x142a678f6: shr r8, cl
    r8 = t63;

    // 0x142a678f9: xor r8, rsi
    r8 = t64;

    // 0x142a678fc: imul r8, rdx
    r8 = t65;

    // 0x142a67900: xor r8, rax
    r8 = t66;

    // 0x142a6790d: xor rsi, r8
    rsi = t67;

    // 0x142a6791a: mov r8, r13
    r8 = v3787;

    // 0x142a6791d: xor r8, rdx
    r8 = t68;

    // 0x142a67920: imul r8, rdx
    r8 = t69;

    // 0x142a67924: mov rcx, r8
    rcx = v4746;

    // 0x142a67927: shr rcx, 0x3c
    rcx = t70;

    // 0x142a6792b: mov r9, r8
    r9 = v4746;

    // 0x142a6792e: shr r9, 0x20
    r9 = t71;

    // 0x142a67932: shr r9, cl
    r9 = t72;

    // 0x142a67935: xor r9, r8
    r9 = t73;

    // 0x142a67938: imul r9, rdx
    r9 = t74;

    // 0x142a6793c: xor r9, rax
    r9 = t75;

    // 0x142a67949: xor rcx, r9
    rcx = t76;

    // 0x142a6794e: or rcx, rsi
    rcx = t77;

    // 0x142a67951: sete dl
    rdx = t78;

    // 0x142a6795e: mov r8, r13
    r8 = v3787;

    // 0x142a67961: xor r8, rsi
    r8 = t79;

    // 0x142a67964: imul r8, rsi
    r8 = t80;

    // 0x142a67968: mov rcx, r8
    rcx = v4829;

    // 0x142a6796b: shr rcx, 0x3c
    rcx = t81;

    // 0x142a6796f: mov r9, r8
    r9 = v4829;

    // 0x142a67972: shr r9, 0x20
    r9 = t82;

    // 0x142a67976: shr r9, cl
    r9 = t83;

    // 0x142a67979: xor r9, r8
    r9 = t84;

    // 0x142a6797c: imul r9, rsi
    r9 = t85;

    // 0x142a67980: xor r9, rax
    r9 = t86;

    // 0x142a67995: sete al
    rax = t87;

    // 0x142a67998: and eax, edx
    rax = t88;

    // 0x142a6799a: mov rdi, rax
    rdi = v4891;

    // 0x142a679a7: mov rsi, r13
    rsi = v3787;

    // 0x142a679aa: xor rsi, rdx
    rsi = t89;

    // 0x142a679ad: imul rsi, rdx
    rsi = t90;

    // 0x142a679b1: mov rcx, rsi
    rcx = v4911;

    // 0x142a679b4: shr rcx, 0x3c
    rcx = t91;

    // 0x142a679b8: mov rax, rsi
    rax = v4911;

    // 0x142a679bb: shr rax, 0x20
    rax = t92;

    // 0x142a679bf: shr rax, cl
    rax = t93;

    // 0x142a679cc: mov r9, r13
    r9 = v3787;

    // 0x142a679cf: xor r9, r8
    r9 = t94;

    // 0x142a679d2: imul r9, r8
    r9 = t95;

    // 0x142a679d6: mov rcx, r9
    rcx = v4951;

    // 0x142a679d9: shr rcx, 0x3c
    rcx = t96;

    // 0x142a679dd: mov r11, r9
    r11 = v4951;

    // 0x142a679e0: shr r11, 0x20
    r11 = t97;

    // 0x142a679e4: shr r11, cl
    r11 = t98;

    // 0x142a679e7: xor rax, rsi
    rax = t99;

    // 0x142a679ea: imul rax, rdx
    rax = t100;

    // 0x142a679ee: xor r11, r9
    r11 = t101;

    // 0x142a679f1: imul r11, r8
    r11 = t102;

    // 0x142a679f5: xor r11, rax
    r11 = t103;

    // 0x142a67a02: xor rdx, r11
    rdx = t104;

    // 0x142a67a0f: mov r8, r13
    r8 = v3787;

    // 0x142a67a12: xor r8, rsi
    r8 = t105;

    // 0x142a67a15: imul r8, rsi
    r8 = t106;

    // 0x142a67a19: mov rcx, r8
    rcx = v5029;

    // 0x142a67a1c: shr rcx, 0x3c
    rcx = t107;

    // 0x142a67a20: mov r9, r8
    r9 = v5029;

    // 0x142a67a23: shr r9, 0x20
    r9 = t108;

    // 0x142a67a27: shr r9, cl
    r9 = t109;

    // 0x142a67a2a: xor r9, r8
    r9 = t110;

    // 0x142a67a2d: imul r9, rsi
    r9 = t111;

    // 0x142a67a31: xor r9, rax
    r9 = t112;

    // 0x142a67a3e: xor rsi, r9
    rsi = t113;

    // 0x142a67a4b: mov r9, r13
    r9 = v3787;

    // 0x142a67a4e: xor r9, r8
    r9 = t114;

    // 0x142a67a51: imul r9, r8
    r9 = t115;

    // 0x142a67a55: mov rcx, r9
    rcx = v5096;

    // 0x142a67a58: shr rcx, 0x3c
    rcx = t116;

    // 0x142a67a5c: mov r11, r9
    r11 = v5096;

    // 0x142a67a5f: shr r11, 0x20
    r11 = t117;

    // 0x142a67a63: shr r11, cl
    r11 = t118;

    // 0x142a67a66: or rsi, rdx
    rsi = t119;

    // 0x142a67a69: xor r11, r9
    r11 = t120;

    // 0x142a67a6c: imul r11, r8
    r11 = t121;

    // 0x142a67a70: xor r11, rax
    r11 = t122;

    // 0x142a67a7d: xor rcx, r11
    rcx = t123;

    // 0x142a67a80: imul r14, rdi
    r14 = t124;

    // 0x142a67a84: mov r11, rdi
    r11 = v4898;

    // 0x142a67a8e: mov rdi, rbx
    rdi = v4489;

    // 0x142a67a94: mov r8, qword ptr [rbp - 8]
    r8 = v2847;

    // 0x142a67aa5: sub rdx, r14
    rdx = t125;

    // 0x142a67aa8: imul rdx, r9
    rdx = v5191;

    // 0x142a67ab5: or rcx, rsi
    rcx = t126;

    // 0x142a67ab8: sete bl
    rbx = t127;

    // 0x142a67abf: and ebx, r8d
    rbx = t128;

    // 0x142a67ac2: mov sil, byte ptr [rbp - 0x10]
    rsi = t129;

    // 0x142a67ac6: and sil, dil
    rsi = t129;

    // 0x142a67ac9: mov rcx, r11
    rcx = v5163;

    // 0x142a67acc: or rcx, r9
    rcx = t130;

    // 0x142a67ad3: or rcx, r12
    rcx = t131;

    // 0x142a67ad6: or rcx, qword ptr [rbp - 0x80]
    rcx = t132;

    // 0x142a67ada: mov rsi, rbx
    rsi = v5235;

    // 0x142a67add: mov r9, qword ptr [rbp - 0x68]
    r9 = v3332;

    // 0x142a67ae1: or rsi, r9
    rsi = v5276;

    // 0x142a67ae4: or rsi, rcx
    rsi = t133;

    // 0x142a67af8: imul rcx, rsi
    rcx = t134;

    // 0x142a67b06: add r15, rcx
    r15 = t135;

    // 0x142a67b09: imul r15, r13
    r15 = t136;

    // 0x142a67b17: xor r13, rsi
    r13 = t137;

    // 0x142a67b1a: imul r13, rsi
    r13 = t138;

    // 0x142a67b1e: mov rcx, r13
    rcx = v5334;

    // 0x142a67b21: shr rcx, 0x3c
    rcx = t139;

    // 0x142a67b25: mov r8, r13
    r8 = v5334;

    // 0x142a67b28: shr r8, 0x20
    r8 = t140;

    // 0x142a67b2c: shr r8, cl
    r8 = t141;

    // 0x142a67b2f: xor r8, r13
    r8 = t142;

    // 0x142a67b32: imul r8, rsi
    r8 = t143;

    // 0x142a67b36: xor r8, rax
    r8 = t144;

    // 0x142a67b39: add rdx, r14
    rdx = t145;

    // 0x142a67b3c: sub r8, rdx
    r8 = t146;

    // 0x142a67b49: add rax, r8
    rax = t147;

    // 0x142a67b4c: imul rax, rbx
    rax = t148;

    // 0x142a67b50: add rax, rdx
    rax = t149;

    // 0x142a67b53: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2977;

    // 0x142a67b61: xor rdx, rsi
    rdx = v5421;

    // 0x142a67b68: mov rcx, rdx
    rcx = v5430;

    // 0x142a67b6f: mov rdi, rdx
    rdi = v5430;

    // 0x142a67b92: sub rdx, rax
    rdx = t150;

    // 0x142a67b95: imul rdx, r12
    rdx = v5490;

    // 0x142a67b99: mov rsi, rdi
    rsi = v5470;

    // 0x142a67b9c: sub rsi, rax
    rsi = t151;

    // 0x142a67b9f: sub rsi, rdx
    rsi = t152;

    // 0x142a67bac: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3288;

    // 0x142a67bb0: xor rdi, r8
    rdi = t153;

    // 0x142a67bb3: imul rdi, r8
    rdi = t154;

    // 0x142a67bb7: mov rcx, rdi
    rcx = v5531;

    // 0x142a67bba: shr rcx, 0x3c
    rcx = t155;

    // 0x142a67bbe: mov r11, rdi
    r11 = v5531;

    // 0x142a67bc1: shr r11, 0x20
    r11 = t156;

    // 0x142a67bc5: shr r11, cl
    r11 = t157;

    // 0x142a67bd2: add rcx, rsi
    rcx = t158;

    // 0x142a67bd5: xor r11, rdi
    r11 = t159;

    // 0x142a67bd8: imul r11, r8
    r11 = t160;

    // 0x142a67bdc: xor r11, qword ptr [rbp - 0xb8]
    r11 = t161;

    // 0x142a67be7: lea rsi, [rdx + rcx]
    rsi = v5498;

    // 0x142a67beb: add rsi, rax
    rsi = t162;

    // 0x142a67bee: sub r11, rax
    r11 = t163;

    // 0x142a67bf1: sub r11, rdx
    r11 = t164;

    // 0x142a67bf4: sub r11, rcx
    r11 = v5610;

    // 0x142a67c01: sub rax, rsi
    rax = t165;

    // 0x142a67c04: imul rax, qword ptr [rbp - 0x58]
    rax = v5628;

    // 0x142a67c09: sub r11, rax
    r11 = t166;

    // 0x142a67c16: add rcx, r11
    rcx = t167;

    // 0x142a67c19: add rsi, qword ptr [rbp - 0x50]
    rsi = t168;

    // 0x142a67c1d: add rsi, rax
    rsi = t169;

    // 0x142a67c2a: add rax, rsi
    rax = t170;

    // 0x142a67c2d: mov r14, qword ptr [rbp - 0x70]
    r14 = v3614;

    // 0x142a67c31: imul rcx, r14
    rcx = t171;

    // 0x142a67c35: add rax, rcx
    rax = t172;

    // 0x142a67c46: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4898;

    // 0x142a67c4d: mov r9, rcx
    r9 = v5711;

    // 0x142a67c50: imul r9, rax
    r9 = t173;

    // 0x142a67c5e: imul r13, rcx
    r13 = t174;

    // 0x142a67c62: mov rdi, rcx
    rdi = v5711;

    // 0x142a67c6f: add rsi, r13
    rsi = t175;

    // 0x142a67c72: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5182;

    // 0x142a67c79: imul rsi, rcx
    rsi = v5729;

    // 0x142a67c81: sub r13, rsi
    r13 = t176;

    // 0x142a67c84: add rax, r13
    rax = t177;

    // 0x142a67c87: imul rax, rbx
    rax = t178;

    // 0x142a67c8f: or rbx, rcx
    rbx = t179;

    // 0x142a67c92: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4355;

    // 0x142a67c9d: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3774;

    // 0x142a67ca4: sub r10, rsi
    r10 = t180;

    // 0x142a67ca7: add r10, rcx
    r10 = v5803;

    // 0x142a67caa: imul r10, rbx
    r10 = t181;

    // 0x142a67cb8: imul rcx, rsi
    rcx = t182;

    // 0x142a67cbc: sub rcx, r10
    rcx = t183;

    // 0x142a67cbf: imul rcx, r12
    rcx = v5829;

    // 0x142a67cc3: add rcx, r10
    rcx = t184;

    // 0x142a67cc6: lea rdx, [rcx + rsi]
    rdx = t185;

    // 0x142a67cca: neg rcx
    rcx = t186;

    // 0x142a67ccd: mov r8, rcx
    r8 = v5851;

    // 0x142a67cd0: sub r8, rsi
    r8 = t187;

    // 0x142a67cd3: mov r10, rcx
    r10 = v5851;

    // 0x142a67cd6: mov r11, qword ptr [rbp - 0x68]
    r11 = v3332;

    // 0x142a67cde: add rdx, r10
    rdx = v5849;

    // 0x142a67ce1: add r8, qword ptr [rbp - 0x88]
    r8 = t188;

    // 0x142a67ce8: sub r8, r10
    r8 = v5885;

    // 0x142a67ceb: sub rcx, r10
    rcx = v5851;

    // 0x142a67cee: imul r8, qword ptr [rbp - 0x58]
    r8 = v5893;

    // 0x142a67cf3: add rdx, r8
    rdx = t189;

    // 0x142a67cf6: sub rcx, r8
    rcx = t190;

    // 0x142a67cf9: imul rcx, r14
    rcx = t191;

    // 0x142a67cfd: add rcx, rdx
    rcx = t192;

    // 0x142a67d00: mov r14, qword ptr [rbp - 0x38]
    r14 = v2673;

    // 0x142a67d04: mov rdx, qword ptr [rbp - 8]
    rdx = v5690;

    // 0x142a67d13: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3746;

    // 0x142a67d21: mov cl, byte ptr [rbp - 0x18]
    rcx = t193;

    // 0x142a67d24: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3676;

    // 0x142a67d2d: mov sil, byte ptr [rbp - 0x20]
    rsi = t194;

    // 0x142a67d31: or sil, cl
    rsi = t194;

    // 0x142a67d34: and sil, dl
    rsi = t195;

    // 0x142a67d37: or rbx, rdi
    rbx = t196;

    // 0x142a67d55: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3828;

    // 0x142a67d59: imul rdx, rdi
    rdx = t197;

    // 0x142a67d5d: add rcx, rdx
    rcx = t198;

    // 0x142a67d6a: add r15, rcx
    r15 = t199;

    // 0x142a67d6d: imul rbx, rdi
    rbx = t200;

    // 0x142a67d7b: mov rcx, rbx
    rcx = v6067;

    // 0x142a67d7e: imul rbx, rdi
    rbx = t201;

    // 0x142a67d82: add r15, rbx
    r15 = t202;

    // 0x142a67d85: imul r15, r12
    r15 = v6079;

    // 0x142a67d97: imul r10, r12
    r10 = v6093;

    // 0x142a67d9b: sub r13, rax
    r13 = t203;

    // 0x142a67da8: add rax, r13
    rax = t204;

    // 0x142a67dab: imul rax, r12
    rax = v6115;

    // 0x142a67db3: or r12, r11
    r12 = v5260;

    // 0x142a67db6: mov r8, r11
    r8 = v5871;

    // 0x142a67db9: or r12, qword ptr [rbp - 0x80]
    r12 = t205;

    // 0x142a67dbd: movzx r11d, sil
    r11 = t206;

    // 0x142a67dc1: or r12, r11
    r12 = t207;

    // 0x142a67dc4: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2977;

    // 0x142a67dc8: mov r11, rsi
    r11 = v6165;

    // 0x142a67dcb: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4469;

    // 0x142a67dd5: imul r11, r12
    r11 = t208;

    // 0x142a67dd9: add r11, rdi
    r11 = t209;

    // 0x142a67ded: mov rax, qword ptr [rbp - 0xa8]
    rax = v5287;

    // 0x142a67df4: imul r11, rax
    r11 = t210;

    // 0x142a67e02: add r12, r11
    r12 = t211;

    // 0x142a67e05: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3802;

    // 0x142a67e0c: imul r12, rdi
    r12 = t212;

    // 0x142a67e21: imul r11, rax
    r11 = t213;

    // 0x142a67e2f: add r12, r11
    r12 = t214;

    // 0x142a67e32: imul r12, qword ptr [rbp - 0x88]
    r12 = t215;

    // 0x142a67e4f: mov r12, qword ptr [rbp - 0x78]
    r12 = v3828;

    // 0x142a67e53: imul r11, r12
    r11 = t216;

    // 0x142a67e61: imul rcx, rax
    rcx = t217;

    // 0x142a67e65: add rcx, r11
    rcx = t218;

    // 0x142a67e6b: add r11, rdx
    r11 = v6045;

    // 0x142a67e78: imul rdx, r12
    rdx = t219;

    // 0x142a67e7c: imul r12, rax
    r12 = t220;

    // 0x142a67e80: sub rbx, r15
    rbx = t221;

    // 0x142a67e83: add rdx, rbx
    rdx = t222;

    // 0x142a67e86: add r11, rbx
    r11 = t223;

    // 0x142a67e89: add r12, rbx
    r12 = t224;

    // 0x142a67e8c: add r15, rcx
    r15 = t225;

    // 0x142a67e93: sub r11, rdx
    r11 = v6328;

    // 0x142a67e96: sub r12, rdx
    r12 = v6336;

    // 0x142a67e99: add r15, rdx
    r15 = v6344;

    // 0x142a67e9c: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3643;

    // 0x142a67ea0: imul r11, rbx
    r11 = v6356;

    // 0x142a67ea4: sub r12, r11
    r12 = t226;

    // 0x142a67ea7: add r15, r11
    r15 = t227;

    // 0x142a67eaa: mov r11, qword ptr [rbp - 0x70]
    r11 = v3614;

    // 0x142a67eae: imul r12, r11
    r12 = t228;

    // 0x142a67eb2: add r15, r12
    r15 = t229;

    // 0x142a67ebc: mov r15, qword ptr [rbp - 0x40]
    r15 = v4000;

    // 0x142a67ec0: or r15, qword ptr [rbp - 0xf0]
    r15 = v3689;

    // 0x142a67ec7: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3841;

    // 0x142a67ece: sub rdx, rdi
    rdx = t230;

    // 0x142a67ed1: or r15, r11
    r15 = v6402;

    // 0x142a67ed4: imul r15, rdx
    r15 = t231;

    // 0x142a67ed8: add r15, rdi
    r15 = t232;

    // 0x142a67ee2: mov r15, qword ptr [rbp - 0x50]
    r15 = v3761;

    // 0x142a67ee6: mov rax, qword ptr [rbp - 0x10]
    rax = v5470;

    // 0x142a67f0e: add rdx, rcx
    rdx = v6508;

    // 0x142a67f2c: mov rax, qword ptr [rbp - 0x18]
    rax = v6123;

    // 0x142a67f30: sub r13, rax
    r13 = t233;

    // 0x142a67f3d: add rcx, r13
    rcx = t234;

    // 0x142a67f44: sub r13, rcx
    r13 = v6562;

    // 0x142a67f51: add rdx, r13
    rdx = t235;

    // 0x142a67f54: imul rdx, rbx
    rdx = v6594;

    // 0x142a67f58: sub r13, rdx
    r13 = t236;

    // 0x142a67f65: add rdi, r13
    rdi = t237;

    // 0x142a67f68: imul rdi, r11
    rdi = t238;

    // 0x142a67f6c: add r9, qword ptr [rbp - 0x90]
    r9 = t239;

    // 0x142a67f73: add r9, qword ptr [rbp - 0x30]
    r9 = t240;

    // 0x142a67f77: add r9, qword ptr [rbp - 0x28]
    r9 = t241;

    // 0x142a67f7b: add r9, rax
    r9 = t242;

    // 0x142a67f7e: add r9, rcx
    r9 = v6652;

    // 0x142a67f81: add r9, rdx
    r9 = t243;

    // 0x142a67f84: add r9, rdi
    r9 = t244;

    // 0x142a67f91: add rcx, r9
    rcx = t245;

    // 0x142a67f94: add rcx, qword ptr [rbp - 8]
    rcx = t246;

    // 0x142a67f98: mov r12, r14
    r12 = v5941;

    // 0x142a67fa2: pop rbp
    rbp = v2057;

    // 0x1404889d6: mov rsp, r12
    rsp = v6702;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5933;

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
    r14 = v5321;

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
    r9 = v5978;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6183;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6222;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6253;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6408;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6457;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008fcb8: mov rax, rcx
    rax = v6730;

    // 0x14008fcbb: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14008fcc5: mov r9, rcx
    r9 = v6730;

    // 0x14008fcc8: imul r9, r8
    r9 = t247;

    // 0x14008fccc: mov r10, r9
    r10 = v6846;

    // 0x14008fccf: shr r10, 0x20
    r10 = t248;

    // 0x14008fcd3: mov rcx, r9
    rcx = v6846;

    // 0x14008fcd6: shr rcx, 0x3c
    rcx = t249;

    // 0x14008fcda: shr r10, cl
    r10 = t250;

    // 0x14008fcdd: xor r10, r9
    r10 = t251;

    // 0x14008fce0: imul r10, r8
    r10 = t252;

    // 0x14008fce4: xor r10, rax
    r10 = t253;

    // 0x14008fce7: mov bl, byte ptr [rdx + 8]
    rbx = t254;

    // 0x14008fcea: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14008fcfd: imul rdx, r10
    rdx = t255;

    // 0x14008fd0b: xor rcx, rax
    rcx = t256;

    // 0x14008fd0e: xor rcx, rdx
    rcx = t257;

    // 0x14008fd1b: imul rax, r10
    rax = t258;

    // 0x14008fd26: sub rdx, rax
    rdx = t259;

    // 0x14008fd29: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t260;
    *(uint8_t*)0x7fff001fee4e = t261;
    *(uint8_t*)0x7fff001fee4d = t262;
    *(uint8_t*)0x7fff001fee4c = t263;
    *(uint8_t*)0x7fff001fee4b = t264;
    *(uint8_t*)0x7fff001fee4a = t265;
    *(uint8_t*)0x7fff001fee49 = t266;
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
    *(uint8_t*)0x7fff001fee77 = t267;
    *(uint8_t*)0x7fff001fee76 = t268;
    *(uint8_t*)0x7fff001fee75 = t269;
    *(uint8_t*)0x7fff001fee74 = t270;
    *(uint8_t*)0x7fff001fee73 = t271;
    *(uint8_t*)0x7fff001fee72 = t272;
    *(uint8_t*)0x7fff001fee71 = t273;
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
    *(uint8_t*)0x7fff001fee97 = t274;
    *(uint8_t*)0x7fff001fee96 = t275;
    *(uint8_t*)0x7fff001fee95 = t276;
    *(uint8_t*)0x7fff001fee94 = t277;
    *(uint8_t*)0x7fff001fee93 = t278;
    *(uint8_t*)0x7fff001fee92 = t279;
    *(uint8_t*)0x7fff001fee91 = t280;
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
    *(uint8_t*)0x7fff001feecf = t281;
    *(uint8_t*)0x7fff001feece = t282;
    *(uint8_t*)0x7fff001feecd = t283;
    *(uint8_t*)0x7fff001feecc = t284;
    *(uint8_t*)0x7fff001feecb = t285;
    *(uint8_t*)0x7fff001feeca = t286;
    *(uint8_t*)0x7fff001feec9 = t287;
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
    *(uint8_t*)0x7fff001fee27 = t288;
    *(uint8_t*)0x7fff001fee26 = t289;
    *(uint8_t*)0x7fff001fee25 = t290;
    *(uint8_t*)0x7fff001fee24 = t291;
    *(uint8_t*)0x7fff001fee23 = t292;
    *(uint8_t*)0x7fff001fee22 = t293;
    *(uint8_t*)0x7fff001fee21 = t294;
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
    *(uint8_t*)0x7fff001fef2f = t295;
    *(uint8_t*)0x7fff001fef2e = t296;
    *(uint8_t*)0x7fff001fef2d = t297;
    *(uint8_t*)0x7fff001fef2c = t298;
    *(uint8_t*)0x7fff001fef2b = t299;
    *(uint8_t*)0x7fff001fef2a = t300;
    *(uint8_t*)0x7fff001fef29 = t301;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t302;
    *(uint8_t*)0x7fff001fef3e = t303;
    *(uint8_t*)0x7fff001fef3d = t304;
    *(uint8_t*)0x7fff001fef3c = t305;
    *(uint8_t*)0x7fff001fef3b = t306;
    *(uint8_t*)0x7fff001fef3a = t307;
    *(uint8_t*)0x7fff001fef39 = t308;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t309;
    *(uint8_t*)0x7fff001fef46 = t310;
    *(uint8_t*)0x7fff001fef45 = t311;
    *(uint8_t*)0x7fff001fef44 = t312;
    *(uint8_t*)0x7fff001fef43 = t313;
    *(uint8_t*)0x7fff001fef42 = t314;
    *(uint8_t*)0x7fff001fef41 = t315;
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
    *(uint8_t*)0x7fff001fef67 = t316;
    *(uint8_t*)0x7fff001fef66 = t317;
    *(uint8_t*)0x7fff001fef65 = t318;
    *(uint8_t*)0x7fff001fef64 = t319;
    *(uint8_t*)0x7fff001fef63 = t320;
    *(uint8_t*)0x7fff001fef62 = t321;
    *(uint8_t*)0x7fff001fef61 = t322;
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
    *(uint8_t*)0x7fff001fef97 = t323;
    *(uint8_t*)0x7fff001fef96 = t324;
    *(uint8_t*)0x7fff001fef95 = t325;
    *(uint8_t*)0x7fff001fef94 = t326;
    *(uint8_t*)0x7fff001fef93 = t327;
    *(uint8_t*)0x7fff001fef92 = t328;
    *(uint8_t*)0x7fff001fef91 = t329;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t330;
    *(uint8_t*)0x7fff001fef9e = t331;
    *(uint8_t*)0x7fff001fef9d = t332;
    *(uint8_t*)0x7fff001fef9c = t333;
    *(uint8_t*)0x7fff001fef9b = t334;
    *(uint8_t*)0x7fff001fef9a = t335;
    *(uint8_t*)0x7fff001fef99 = t336;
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
    *(uint8_t*)0x7fff001fefb7 = t337;
    *(uint8_t*)0x7fff001fefb6 = t338;
    *(uint8_t*)0x7fff001fefb5 = t339;
    *(uint8_t*)0x7fff001fefb4 = t340;
    *(uint8_t*)0x7fff001fefb3 = t341;
    *(uint8_t*)0x7fff001fefb2 = t342;
    *(uint8_t*)0x7fff001fefb1 = t343;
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

    // 0x1403f0ffa: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140faf34f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140faf360: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a672ad: push rbp
    *(uint8_t*)0x7fff001fee37 = t316;
    *(uint8_t*)0x7fff001fee36 = t317;
    *(uint8_t*)0x7fff001fee35 = t318;
    *(uint8_t*)0x7fff001fee34 = t319;
    *(uint8_t*)0x7fff001fee33 = t320;
    *(uint8_t*)0x7fff001fee32 = t321;
    *(uint8_t*)0x7fff001fee31 = t322;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a672c0: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x142a672e3: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x74216d8d054cbbe1;

    // 0x142a672f6: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x74216d8d054cbbe2;

    // 0x142a672fc: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2847;

    // 0x142a67312: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2864;

    // 0x142a6733c: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x52216f1975b19ddf;

    // 0x142a6734d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x52216f1975b19de0;

    // 0x142a67365: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1004c9b08d1aecd4;

    // 0x142a673ca: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2977;

    // 0x142a6740d: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v3073;

    // 0x142a67468: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4f00a770912c707e;

    // 0x142a674a2: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3332;

    // 0x142a674ec: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t344;
    *(uint8_t*)0x7fff001fee0e = t345;
    *(uint8_t*)0x7fff001fee0d = t346;
    *(uint8_t*)0x7fff001fee0c = t347;
    *(uint8_t*)0x7fff001fee0b = t348;
    *(uint8_t*)0x7fff001fee0a = t349;
    *(uint8_t*)0x7fff001fee09 = t350;
    *(uint64_t*)0x7fff001fee08 = v3288;

    // 0x142a6751c: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t351;
    *(uint8_t*)0x7fff001fed7e = t352;
    *(uint8_t*)0x7fff001fed7d = t353;
    *(uint8_t*)0x7fff001fed7c = t354;
    *(uint8_t*)0x7fff001fed7b = t355;
    *(uint8_t*)0x7fff001fed7a = t356;
    *(uint8_t*)0x7fff001fed79 = t357;
    *(uint64_t*)0x7fff001fed78 = v3419;

    // 0x142a67583: and eax, r15d
    *(bytes<0>*)<sym> = t358;

    // 0x142a67586: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v2973;

    // 0x142a6758a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t359;
    *(uint8_t*)0x7fff001fedc6 = t360;
    *(uint8_t*)0x7fff001fedc5 = t361;
    *(uint8_t*)0x7fff001fedc4 = t362;
    *(uint8_t*)0x7fff001fedc3 = t363;
    *(uint8_t*)0x7fff001fedc2 = t364;
    *(uint8_t*)0x7fff001fedc1 = t365;
    *(uint64_t*)0x7fff001fedc0 = v3614;

    // 0x142a67592: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3643;

    // 0x142a6759c: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t366;
    *(uint8_t*)0x7fff001fedb6 = t367;
    *(uint8_t*)0x7fff001fedb5 = t368;
    *(uint8_t*)0x7fff001fedb4 = t369;
    *(uint8_t*)0x7fff001fedb3 = t370;
    *(uint8_t*)0x7fff001fedb2 = t371;
    *(uint8_t*)0x7fff001fedb1 = t372;
    *(uint64_t*)0x7fff001fedb0 = v3658;

    // 0x142a675a3: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3676;

    // 0x142a675ad: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3689;

    // 0x142a675ea: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t373;
    *(uint8_t*)0x7fff001fed66 = t374;
    *(uint8_t*)0x7fff001fed65 = t375;
    *(uint8_t*)0x7fff001fed64 = t376;
    *(uint8_t*)0x7fff001fed63 = t377;
    *(uint8_t*)0x7fff001fed62 = t378;
    *(uint8_t*)0x7fff001fed61 = t379;
    *(uint64_t*)0x7fff001fed60 = v3746;

    // 0x142a675f5: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x81;
    *(uint8_t*)0x7fff001fede6 = 0xb5;
    *(uint8_t*)0x7fff001fede5 = 0x39;
    *(uint8_t*)0x7fff001fede4 = 0x4f;
    *(uint8_t*)0x7fff001fede3 = 0x2e;
    *(uint8_t*)0x7fff001fede2 = 0x48;
    *(uint8_t*)0x7fff001fede1 = 0x2d;
    *(uint64_t*)0x7fff001fede0 = v3761;

    // 0x142a675fe: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t380;
    *(uint8_t*)0x7fff001fed6e = t381;
    *(uint8_t*)0x7fff001fed6d = t382;
    *(uint8_t*)0x7fff001fed6c = t383;
    *(uint8_t*)0x7fff001fed6b = t384;
    *(uint8_t*)0x7fff001fed6a = t385;
    *(uint8_t*)0x7fff001fed69 = t386;
    *(uint64_t*)0x7fff001fed68 = v3774;

    // 0x142a67612: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3789;

    // 0x142a67621: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t387;
    *(uint8_t*)0x7fff001fed56 = t388;
    *(uint8_t*)0x7fff001fed55 = t389;
    *(uint8_t*)0x7fff001fed54 = t390;
    *(uint8_t*)0x7fff001fed53 = t391;
    *(uint8_t*)0x7fff001fed52 = t392;
    *(uint8_t*)0x7fff001fed51 = t393;
    *(uint64_t*)0x7fff001fed50 = v3802;

    // 0x142a67630: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t394;
    *(uint8_t*)0x7fff001fedae = t395;
    *(uint8_t*)0x7fff001fedad = t396;
    *(uint8_t*)0x7fff001fedac = t397;
    *(uint8_t*)0x7fff001fedab = t398;
    *(uint8_t*)0x7fff001fedaa = t399;
    *(uint8_t*)0x7fff001feda9 = t400;
    *(uint64_t*)0x7fff001feda8 = v3815;

    // 0x142a6763f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t401;
    *(uint8_t*)0x7fff001fedbe = t402;
    *(uint8_t*)0x7fff001fedbd = t403;
    *(uint8_t*)0x7fff001fedbc = t404;
    *(uint8_t*)0x7fff001fedbb = t405;
    *(uint8_t*)0x7fff001fedba = t406;
    *(uint8_t*)0x7fff001fedb9 = t407;
    *(uint64_t*)0x7fff001fedb8 = v3828;

    // 0x142a6764b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t408;
    *(uint8_t*)0x7fff001fed4e = t409;
    *(uint8_t*)0x7fff001fed4d = t410;
    *(uint8_t*)0x7fff001fed4c = t411;
    *(uint8_t*)0x7fff001fed4b = t412;
    *(uint8_t*)0x7fff001fed4a = t413;
    *(uint8_t*)0x7fff001fed49 = t414;
    *(uint64_t*)0x7fff001fed48 = v3841;

    // 0x142a6766e: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0xdc;
    *(uint8_t*)0x7fff001fedd6 = 0xeb;
    *(uint8_t*)0x7fff001fedd5 = 0x4c;
    *(uint8_t*)0x7fff001fedd4 = 0x63;
    *(uint8_t*)0x7fff001fedd3 = 0x59;
    *(uint8_t*)0x7fff001fedd2 = 0xc9;
    *(uint8_t*)0x7fff001fedd1 = 0xfd;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x142a676d2: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x1004c9b08d1aecd3;

    // 0x142a676d9: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4000;

    // 0x142a67719: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x142a677d0: cmp r14, rbx
    *(bytes<0>*)<sym> = v4142;

    // 0x142a677e1: movups xmmword ptr [rax + r9], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x0;

    // 0x142a677e6: cmp r10, rbx
    *(bytes<0>*)<sym> = v4275;

    // 0x142a677ec: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4355;

    // 0x142a6780d: cmp rsi, r15
    *(bytes<0>*)<sym> = v4293;

    // 0x142a67815: cmp rsi, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a67827: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0xeb;
    *(uint8_t*)0x7fff001fed76 = 0x4b;
    *(uint8_t*)0x7fff001fed75 = 0x40;
    *(uint8_t*)0x7fff001fed74 = 0x64;
    *(uint8_t*)0x7fff001fed73 = 0x2f;
    *(uint8_t*)0x7fff001fed72 = 0x32;
    *(uint8_t*)0x7fff001fed71 = 0x5f;
    *(uint64_t*)0x7fff001fed70 = v4469;

    // 0x142a67868: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xfc;
    *(uint64_t*)0x7fff001ff008 = v4528;

    // 0x142a6798d: cmp r9, rax
    *(bytes<0>*)<sym> = t415;

    // 0x142a67998: and eax, edx
    *(bytes<0>*)<sym> = t416;

    // 0x142a67a87: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t417;
    *(uint8_t*)0x7fff001fed9e = t418;
    *(uint8_t*)0x7fff001fed9d = t419;
    *(uint8_t*)0x7fff001fed9c = t420;
    *(uint8_t*)0x7fff001fed9b = t421;
    *(uint8_t*)0x7fff001fed9a = t422;
    *(uint8_t*)0x7fff001fed99 = t423;
    *(uint64_t*)0x7fff001fed98 = v4898;

    // 0x142a67aac: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5182;

    // 0x142a67abf: and ebx, r8d
    *(bytes<0>*)<sym> = t424;

    // 0x142a67ae7: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t425;
    *(uint8_t*)0x7fff001fed8e = t426;
    *(uint8_t*)0x7fff001fed8d = t427;
    *(uint8_t*)0x7fff001fed8c = t428;
    *(uint8_t*)0x7fff001fed8b = t429;
    *(uint8_t*)0x7fff001fed8a = t430;
    *(uint8_t*)0x7fff001fed89 = t431;
    *(uint64_t*)0x7fff001fed88 = v5287;

    // 0x142a67b84: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0xd2;
    *(uint8_t*)0x7fff001fee26 = 0x2c;
    *(uint8_t*)0x7fff001fee25 = 0xe5;
    *(uint8_t*)0x7fff001fee24 = 0x1e;
    *(uint8_t*)0x7fff001fee23 = 0x42;
    *(uint8_t*)0x7fff001fee22 = 0x4c;
    *(uint8_t*)0x7fff001fee21 = 0xc2;
    *(uint64_t*)0x7fff001fee20 = v5470;

    // 0x142a67c38: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t432;
    *(uint8_t*)0x7fff001fee2e = t433;
    *(uint8_t*)0x7fff001fee2d = t434;
    *(uint8_t*)0x7fff001fee2c = t435;
    *(uint8_t*)0x7fff001fee2b = t436;
    *(uint8_t*)0x7fff001fee2a = t437;
    *(uint8_t*)0x7fff001fee29 = t438;
    *(uint64_t*)0x7fff001fee28 = v5690;

    // 0x142a67c7d: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t439;
    *(uint8_t*)0x7fff001fee06 = t440;
    *(uint8_t*)0x7fff001fee05 = t441;
    *(uint8_t*)0x7fff001fee04 = t442;
    *(uint8_t*)0x7fff001fee03 = t443;
    *(uint8_t*)0x7fff001fee02 = t444;
    *(uint8_t*)0x7fff001fee01 = t445;
    *(uint64_t*)0x7fff001fee00 = v5739;

    // 0x142a67c8b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t446;
    *(uint8_t*)0x7fff001fee0e = t447;
    *(uint8_t*)0x7fff001fee0d = t448;
    *(uint8_t*)0x7fff001fee0c = t449;
    *(uint8_t*)0x7fff001fee0b = t450;
    *(uint8_t*)0x7fff001fee0a = t451;
    *(uint8_t*)0x7fff001fee09 = t452;
    *(uint64_t*)0x7fff001fee08 = v5770;

    // 0x142a67d08: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fee47 = t453;
    *(uint8_t*)0x7fff001fee46 = t454;
    *(uint8_t*)0x7fff001fee45 = t455;
    *(uint8_t*)0x7fff001fee44 = t456;
    *(uint8_t*)0x7fff001fee43 = t457;
    *(uint8_t*)0x7fff001fee42 = t458;
    *(uint8_t*)0x7fff001fee41 = t459;
    *(uint64_t*)0x7fff001fee40 = v5943;

    // 0x142a67d0b: mov qword ptr [r14 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t460;
    *(uint8_t*)0x7fff001fee4e = t461;
    *(uint8_t*)0x7fff001fee4d = t462;
    *(uint8_t*)0x7fff001fee4c = t463;
    *(uint8_t*)0x7fff001fee4b = t464;
    *(uint8_t*)0x7fff001fee4a = t465;
    *(uint8_t*)0x7fff001fee49 = t466;
    *(uint64_t*)0x7fff001fee48 = v5933;

    // 0x142a67d0f: mov qword ptr [r14 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t467;
    *(uint8_t*)0x7fff001fee96 = t468;
    *(uint8_t*)0x7fff001fee95 = t469;
    *(uint8_t*)0x7fff001fee94 = t470;
    *(uint8_t*)0x7fff001fee93 = t471;
    *(uint8_t*)0x7fff001fee92 = t472;
    *(uint8_t*)0x7fff001fee91 = t473;
    *(uint64_t*)0x7fff001fee90 = v5321;

    // 0x142a67d1a: mov qword ptr [r14 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t474;
    *(uint8_t*)0x7fff001fef2e = t475;
    *(uint8_t*)0x7fff001fef2d = t476;
    *(uint8_t*)0x7fff001fef2c = t477;
    *(uint8_t*)0x7fff001fef2b = t478;
    *(uint8_t*)0x7fff001fef2a = t479;
    *(uint8_t*)0x7fff001fef29 = t480;
    *(uint64_t*)0x7fff001fef28 = v5978;

    // 0x142a67daf: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t481;
    *(uint8_t*)0x7fff001fee1e = t482;
    *(uint8_t*)0x7fff001fee1d = t483;
    *(uint8_t*)0x7fff001fee1c = t484;
    *(uint8_t*)0x7fff001fee1b = t485;
    *(uint8_t*)0x7fff001fee1a = t486;
    *(uint8_t*)0x7fff001fee19 = t487;
    *(uint64_t*)0x7fff001fee18 = v6123;

    // 0x142a67dbd: movzx r11d, sil
    *(bytes<0>*)<sym> = t488;
    *(bytes<0>*)<sym> = t489;

    // 0x142a67ddc: mov qword ptr [r14 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t490;
    *(uint8_t*)0x7fff001fef36 = t491;
    *(uint8_t*)0x7fff001fef35 = t492;
    *(uint8_t*)0x7fff001fef34 = t493;
    *(uint8_t*)0x7fff001fef33 = t494;
    *(uint8_t*)0x7fff001fef32 = t495;
    *(uint8_t*)0x7fff001fef31 = t496;
    *(uint64_t*)0x7fff001fef30 = v6183;

    // 0x142a67e10: mov qword ptr [r14 + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t497;
    *(uint8_t*)0x7fff001fef46 = t498;
    *(uint8_t*)0x7fff001fef45 = t499;
    *(uint8_t*)0x7fff001fef44 = t500;
    *(uint8_t*)0x7fff001fef43 = t501;
    *(uint8_t*)0x7fff001fef42 = t502;
    *(uint8_t*)0x7fff001fef41 = t503;
    *(uint64_t*)0x7fff001fef40 = v6222;

    // 0x142a67e3a: mov qword ptr [r14 + 0x120], r12
    *(uint8_t*)0x7fff001fef67 = t504;
    *(uint8_t*)0x7fff001fef66 = t505;
    *(uint8_t*)0x7fff001fef65 = t506;
    *(uint8_t*)0x7fff001fef64 = t507;
    *(uint8_t*)0x7fff001fef63 = t508;
    *(uint8_t*)0x7fff001fef62 = t509;
    *(uint8_t*)0x7fff001fef61 = t510;
    *(uint64_t*)0x7fff001fef60 = v6253;

    // 0x142a67eb5: mov qword ptr [r14 + 0x158], r15
    *(uint8_t*)0x7fff001fef9f = t511;
    *(uint8_t*)0x7fff001fef9e = t512;
    *(uint8_t*)0x7fff001fef9d = t513;
    *(uint8_t*)0x7fff001fef9c = t514;
    *(uint8_t*)0x7fff001fef9b = t515;
    *(uint8_t*)0x7fff001fef9a = t516;
    *(uint8_t*)0x7fff001fef99 = t517;
    *(uint64_t*)0x7fff001fef98 = v6408;

    // 0x142a67edb: mov qword ptr [r14 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t518;
    *(uint8_t*)0x7fff001fefb6 = t519;
    *(uint8_t*)0x7fff001fefb5 = t520;
    *(uint8_t*)0x7fff001fefb4 = t521;
    *(uint8_t*)0x7fff001fefb3 = t522;
    *(uint8_t*)0x7fff001fefb2 = t523;
    *(uint8_t*)0x7fff001fefb1 = t524;
    *(uint64_t*)0x7fff001fefb0 = v6457;

    // 0x142a67f11: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x81;
    *(uint8_t*)0x7fff001fefde = 0xc1;
    *(uint8_t*)0x7fff001fefdd = 0x44;
    *(uint8_t*)0x7fff001fefdc = 0x38;
    *(uint8_t*)0x7fff001fefdb = 0x75;
    *(uint8_t*)0x7fff001fefda = 0x9e;
    *(uint8_t*)0x7fff001fefd9 = 0x2a;
    *(uint64_t*)0x7fff001fefd8 = v6520;

    // 0x142a67f25: mov qword ptr [r14 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xa6;
    *(uint8_t*)0x7fff001fefe6 = 0x80;
    *(uint8_t*)0x7fff001fefe5 = 0x6e;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0xd7;
    *(uint8_t*)0x7fff001fefe2 = 0xea;
    *(uint8_t*)0x7fff001fefe1 = 0x6f;
    *(uint64_t*)0x7fff001fefe0 = v6541;

    // 0x1404889d9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x89;
    *(uint64_t*)0x7fff001fee38 = 0x1404889de;

    // 0x1404889e6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x89;
    *(uint64_t*)0x7fff001feff8 = 0x1404889ea;

    // 0x14008fcb2: push rsi
    *(uint8_t*)0x7fff001feff7 = t525;
    *(uint8_t*)0x7fff001feff6 = t526;
    *(uint8_t*)0x7fff001feff5 = t527;
    *(uint8_t*)0x7fff001feff4 = t528;
    *(uint8_t*)0x7fff001feff3 = t529;
    *(uint8_t*)0x7fff001feff2 = t530;
    *(uint8_t*)0x7fff001feff1 = t531;
    *(uint64_t*)0x7fff001feff0 = v6750;

    // 0x14008fcb3: push rbx
    *(uint8_t*)0x7fff001fefef = t532;
    *(uint8_t*)0x7fff001fefee = t533;
    *(uint8_t*)0x7fff001fefed = t534;
    *(uint8_t*)0x7fff001fefec = t535;
    *(uint8_t*)0x7fff001fefeb = t536;
    *(uint8_t*)0x7fff001fefea = t537;
    *(uint8_t*)0x7fff001fefe9 = t538;
    *(uint64_t*)0x7fff001fefe8 = v6780;

    // 0x14008fd29: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x8;
    *(uint8_t*)0x7fff001fefb9 = 0xfd;
    *(uint64_t*)0x7fff001fefb8 = 0x14008fd2b;

    // 0xdf282a8b7226f81c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0xdf282a8b7226f81e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0xdf282a8b7226f820: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0xdf282a8b7226f822: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0xdf282a8b7226f824: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0xdf282a8b7226f826: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0xdf282a8b7226f828: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0xdf282a8b7226f82a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0xdf282a8b7226f82c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0xdf282a8b7226f82e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0xdf282a8b7226f830: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0xdf282a8b7226f832: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0xdf282a8b7226f834: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0xdf282a8b7226f836: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0xdf282a8b7226f838: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0xdf282a8b7226f83a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0xdf282a8b7226f83c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0xdf282a8b7226f83e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0xdf282a8b7226f840: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0xdf282a8b7226f842: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0xdf282a8b7226f844: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0xdf282a8b7226f846: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0xdf282a8b7226f848: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0xdf282a8b7226f84a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0xdf282a8b7226f84c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0xdf282a8b7226f84e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0xdf282a8b7226f850: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0xdf282a8b7226f852: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0xdf282a8b7226f854: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0xdf282a8b7226f856: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0xdf282a8b7226f858: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0xdf282a8b7226f85a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0xdf282a8b7226f85c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0xdf282a8b7226f85e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0xdf282a8b7226f860: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0xdf282a8b7226f862: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0xdf282a8b7226f864: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0xdf282a8b7226f866: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0xdf282a8b7226f868: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0xdf282a8b7226f86a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0xdf282a8b7226f86c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0xdf282a8b7226f86e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0xdf282a8b7226f870: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;
```
