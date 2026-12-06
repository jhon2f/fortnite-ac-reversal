# Devirtualized pseudocode — chain bdll_180408937

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180408937` |
| seed | `0x36257b3b1e333696` |
| insns_emulated | `3328` |
| expected_insns | `535` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb854ebd74272e5af` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 622 |
| raw mem_writes | 6253 |
| stmts after lifting | 1729 |
| constant-only writes before fold | 782 |
| constant-only writes after fold  | 782 |
| byte-stores coalesced | 98 |
| stmts killed by DCE | 365 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0xb854ebd74272d141
   rcx = 0x0
   rdx = 0x0
   r12 = 0x62f63896cbb2ede2
   r13 = 0x0
   rsp = 0x7fff001fef08
   rip = 0xb854ebd74272e5b1
```

## CSE common sub-expressions

```
    t1 = (v2896 ^ v2894)
    t2 = (v2898 * v2894)
    t3 = (v2909 >> 0x3c)
    t4 = (v2918 >> 0x20)
    t5 = (v2920 >> (zext<64>(extract<7:0>(v2911)) & 0x3f))
    t6 = (v2927 ^ v2905)
    t7 = (v2943 ^ v2941)
    t8 = (v2947 * v2941)
    t9 = (v2958 >> 0x3c)
   t10 = (v2967 >> 0x20)
   t11 = (v2969 >> (zext<64>(extract<7:0>(v2960)) & 0x3f))
   t12 = (v2934 * v2894)
   t13 = (v2976 ^ v2954)
   t14 = (v2987 * v2941)
   t15 = (v2994 ^ v2983)
   t16 = (v3007 ^ v3005)
   t17 = (v3011 * v3005)
   t18 = (v3022 >> 0x3c)
   t19 = (v3031 >> 0x20)
   t20 = (v3033 >> (zext<64>(extract<7:0>(v3024)) & 0x3f))
   t21 = (v3047 + v2998)
   t22 = (v3040 ^ v3018)
   t23 = (v3057 * v3005)
   t24 = (v3064 ^ v2983)
   t25 = (v3075 ^ v3068)
   t26 = (v3086 ^ v3084)
   t27 = (v3101 * v3084)
   t28 = (v3112 >> 0x3c)
   t29 = (v3121 >> 0x20)
   t30 = (v3123 >> (zext<64>(extract<7:0>(v3114)) & 0x3f))
   t31 = (v3130 ^ v3108)
   t32 = (v3137 * v3084)
   t33 = (v3144 ^ v2983)
   t34 = (v3155 ^ v3148)
   t35 = (v3157 | v3077)
   t36 = concat(0x0, ((v3180 == 1) ? 0x1 : 0x0))
   t37 = (v3186 ^ v3184)
   t38 = (v3188 * v3184)
   t39 = (v3199 >> 0x3c)
   t40 = (v3208 >> 0x20)
   t41 = (v3210 >> (zext<64>(extract<7:0>(v3201)) & 0x3f))
   t42 = (v3217 ^ v3195)
   t43 = (v3224 * v3184)
   t44 = (v3231 ^ v2983)
   t45 = concat(0x0, ((v3250 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3256)
   t47 = (v3257 * v3049)
   t48 = (v3303 ^ v2058)
   t49 = (v3460 + v3268)
   t50 = (v4142 ^ v4140)
   t51 = (v4144 * v4140)
   t52 = (v4155 >> 0x3c)
   t53 = (v4164 >> 0x20)
   t54 = (v4166 >> (zext<64>(extract<7:0>(v4157)) & 0x3f))
   t55 = (v4182 ^ v4180)
   t56 = (v4184 * v4180)
   t57 = (v4195 >> 0x3c)
   t58 = (v4204 >> 0x20)
   t59 = (v4206 >> (zext<64>(extract<7:0>(v4197)) & 0x3f))
   t60 = (v4173 ^ v4151)
   t61 = (v4220 * v4140)
   t62 = (v4213 ^ v4191)
   t63 = (v4231 * v4180)
   t64 = (v4238 ^ v4227)
   t65 = (v4249 ^ v4242)
   t66 = (v4273 ^ v4271)
   t67 = (v4275 * v4271)
   t68 = (v4286 >> 0x3c)
   t69 = (v4295 >> 0x20)
   t70 = (v4297 >> (zext<64>(extract<7:0>(v4288)) & 0x3f))
   t71 = (v4304 ^ v4282)
   t72 = (v4311 * v4271)
   t73 = (v4318 ^ v4227)
   t74 = (v4329 ^ v4322)
   t75 = (v4353 ^ v4351)
   t76 = (v4355 * v4351)
   t77 = (v4366 >> 0x3c)
   t78 = (v4375 >> 0x20)
   t79 = (v4377 >> (zext<64>(extract<7:0>(v4368)) & 0x3f))
   t80 = (v4384 ^ v4362)
   t81 = (v4391 * v4351)
   t82 = (v4398 ^ v4227)
   t83 = (v4409 ^ v4402)
   t84 = -(v4453)
   t85 = (v4463 - v4451)
   t86 = (v4465 + 0x58cc)
   t87 = (v4487 | v4258)
   t88 = (v4489 | v4411)
   t89 = concat(0x0, ((v4508 == 1) ? 0x1 : 0x0))
   t90 = (v3362 ^ v4512)
   t91 = (v4514 * v4512)
   t92 = (v4525 >> 0x3c)
   t93 = (v4534 >> 0x20)
   t94 = (v4536 >> (zext<64>(extract<7:0>(v4527)) & 0x3f))
   t95 = zext<?>(v4550)
   t96 = (v4543 ^ v4521)
   t97 = (v4569 * v4512)
   t98 = (v4576 ^ v4227)
   t99 = (v4587 - v4473)
  t100 = (v4589 - v4483)
  t101 = (v4605 + v4597)
  t102 = (v4607 * v4551)
  t103 = (v4637 - v4483)
  t104 = (v4639 - v4633)
  t105 = (v4655 + v4647)
  t106 = (v4483 + v3502)
  t107 = (v4665 + v4633)
  t108 = (v4681 + v4673)
  t109 = (v4683 + v4700)
  t110 = (v4736 & v4761)
  t111 = (v4761 >> 0x2a)
  t112 = (v4770 - v4777)
  t113 = (v4787 + v4777)
  t114 = (v4801 - v4808)
  t115 = (v4818 + v4810)
  t116 = (v4828 + v4808)
  t117 = (v4763 - v4840)
  t118 = (v4850 + v4840)
  t119 = concat(extract<63:8>(v4840), 0x0)
  t120 = concat(extract<63:8>(v4551), 0x16)
  t121 = concat(extract<63:8>(v4840), 0x16)
  t122 = concat(extract<63:8>(v4840), 0x17)
  t123 = (v4903 - v4910)
  t124 = (v4920 + v4912)
  t125 = (v4930 + v4910)
  t126 = (v4411 | v4251)
  t127 = concat(extract<63:8>(v4912), 0x0)
  t128 = (v4942 | v4331)
  t129 = concat(extract<63:8>(v4832), ((v4967 == 0) ? 0x1 : 0x0))
  t130 = (v4455 - v5048)
  t131 = (v5058 + v5050)
  t132 = (v5050 + v4580)
  t133 = (v5068 - v5078)
  t134 = (v5090 + v5082)
  t135 = (v5092 * v5100)
  t136 = (v5100 | v5076)
  t137 = (v5115 * v5106)
  t138 = (v5127 * v5106)
  t139 = (v5106 * v5133)
  t140 = (v5139 + v5135)
  t141 = concat(extract<63:8>(v4832), (((v4967 == 0) ? 0x1 : 0x0) & 0x16))
  t142 = concat(0x0, (0x1 | (((v4967 == 0) ? 0x1 : 0x0) & 0x16)))
  t143 = zext<?>(v5177)
  t144 = (v5180 * v5178)
  t145 = (v5186 + v5182)
  t146 = (v5188 * v3447)
  t147 = (v5213 + v5123)
  t148 = (v5240 + v5048)
  t149 = (v5242 + v5078)
  t150 = (v5260 + v5258)
  t151 = (v5262 + v5102)
  t152 = (v5129 + v5048)
  t153 = (v5289 + v5163)
  t154 = (v5297 + v4704)
  t155 = (v5313 + v5305)
  t156 = zext<?>(v5540)
  t157 = (v5538 << 0x2a)
  t158 = (v5545 | v5365)
  t159 = (v5561 * v5559)
  t160 = (v5567 >> 0x20)
  t161 = (v5576 >> 0x3c)
  t162 = (v5569 >> (zext<64>(extract<7:0>(v5578)) & 0x3f))
  t163 = (v5585 ^ v5563)
  t164 = (v5592 * v5559)
  t165 = (v5599 ^ v5552)
  t166 = zext<?>(v5610)
  t167 = zext<?>(v5613)
  t168 = zext<?>(v5621)
  t169 = zext<?>(v5630)
  t170 = concat(extract<63:8>(v5631), (extract<7:0>(v5630) ^ 0x57))
  t171 = zext<?>(v5648)
  t172 = zext<?>(v5667)
  t173 = zext<?>(v5672)
  t174 = zext<?>(v5680)
  t175 = zext<?>(v5685)
  t176 = zext<?>(v5693)
  t177 = zext<?>(v5703)
  t178 = zext<?>(v5711)
  t179 = concat(extract<63:8>(v5712), (extract<7:0>(v5711) ^ 0xf4))
  t180 = zext<?>(v5725)
  t181 = zext<?>(v5733)
  t182 = zext<?>(v5738)
  t183 = zext<?>(v5746)
  t184 = zext<?>(v5751)
  t185 = zext<?>(v5763)
  t186 = zext<?>(v5771)
  t187 = zext<?>(v5779)
  t188 = zext<?>(v5787)
  t189 = zext<?>(v5792)
  t190 = zext<?>(v5800)
  t191 = zext<?>(v5808)
  t192 = zext<?>(v5816)
  t193 = zext<?>(v5821)
  t194 = zext<?>(v5829)
  t195 = zext<?>(v5837)
  t196 = concat(extract<63:8>(v5838), ~(extract<7:0>(v5837)))
  t197 = zext<?>(v5846)
  t198 = zext<?>(v5861)
  t199 = zext<?>(v5869)
  t200 = concat(extract<63:8>(v5870), (extract<7:0>(v5869) ^ 0xd2))
  t201 = zext<?>(v5881)
  t202 = zext<?>(v5889)
  t203 = zext<?>(v5897)
  t204 = zext<?>(v5905)
  t205 = zext<?>(v5910)
  t206 = zext<?>(v5933)
  t207 = zext<?>(v5938)
  t208 = zext<?>(v5954)
  t209 = zext<?>(v5959)
  t210 = zext<?>(v5968)
  t211 = (v5983 * v5603)
  t212 = -(v5985)
  t213 = (v6001 * v5603)
  t214 = -(v6003)
  t215 = (v5981 * v5603)
  t216 = -(v6036)
  t217 = (v6048 * v5603)
  t218 = (v6054 ^ v5552)
  t219 = (v6056 ^ v6050)
  t220 = (v5979 * v5603)
  t221 = (v6074 - v6070)
  t222 = extract<63:56>(v2059)
  t223 = extract<55:48>(v2059)
  t224 = extract<47:40>(v2059)
  t225 = extract<39:32>(v2059)
  t226 = extract<31:24>(v2059)
  t227 = extract<23:16>(v2059)
  t228 = extract<15:8>(v2059)
  t229 = extract<63:56>(v2050)
  t230 = extract<55:48>(v2050)
  t231 = extract<47:40>(v2050)
  t232 = extract<39:32>(v2050)
  t233 = extract<31:24>(v2050)
  t234 = extract<23:16>(v2050)
  t235 = extract<15:8>(v2050)
  t236 = extract<63:56>(v2056)
  t237 = extract<55:48>(v2056)
  t238 = extract<47:40>(v2056)
  t239 = extract<39:32>(v2056)
  t240 = extract<31:24>(v2056)
  t241 = extract<23:16>(v2056)
  t242 = extract<15:8>(v2056)
  t243 = extract<63:56>(v2048)
  t244 = extract<55:48>(v2048)
  t245 = extract<47:40>(v2048)
  t246 = extract<39:32>(v2048)
  t247 = extract<31:24>(v2048)
  t248 = extract<23:16>(v2048)
  t249 = extract<15:8>(v2048)
  t250 = extract<63:56>(v2049)
  t251 = extract<55:48>(v2049)
  t252 = extract<47:40>(v2049)
  t253 = extract<39:32>(v2049)
  t254 = extract<31:24>(v2049)
  t255 = extract<23:16>(v2049)
  t256 = extract<15:8>(v2049)
  t257 = extract<63:56>(v2055)
  t258 = extract<55:48>(v2055)
  t259 = extract<47:40>(v2055)
  t260 = extract<39:32>(v2055)
  t261 = extract<31:24>(v2055)
  t262 = extract<23:16>(v2055)
  t263 = extract<15:8>(v2055)
  t264 = extract<63:56>(v2054)
  t265 = extract<55:48>(v2054)
  t266 = extract<47:40>(v2054)
  t267 = extract<39:32>(v2054)
  t268 = extract<31:24>(v2054)
  t269 = extract<23:16>(v2054)
  t270 = extract<15:8>(v2054)
  t271 = extract<63:56>(v2051)
  t272 = extract<55:48>(v2051)
  t273 = extract<47:40>(v2051)
  t274 = extract<39:32>(v2051)
  t275 = extract<31:24>(v2051)
  t276 = extract<23:16>(v2051)
  t277 = extract<15:8>(v2051)
  t278 = extract<63:56>(v2247)
  t279 = extract<55:48>(v2247)
  t280 = extract<47:40>(v2247)
  t281 = extract<39:32>(v2247)
  t282 = extract<31:24>(v2247)
  t283 = extract<23:16>(v2247)
  t284 = extract<15:8>(v2247)
  t285 = extract<63:56>(v2058)
  t286 = extract<55:48>(v2058)
  t287 = extract<47:40>(v2058)
  t288 = extract<39:32>(v2058)
  t289 = extract<31:24>(v2058)
  t290 = extract<23:16>(v2058)
  t291 = extract<15:8>(v2058)
  t292 = extract<63:56>(v2053)
  t293 = extract<55:48>(v2053)
  t294 = extract<47:40>(v2053)
  t295 = extract<39:32>(v2053)
  t296 = extract<31:24>(v2053)
  t297 = extract<23:16>(v2053)
  t298 = extract<15:8>(v2053)
  t299 = extract<63:56>(v2057)
  t300 = extract<55:48>(v2057)
  t301 = extract<47:40>(v2057)
  t302 = extract<39:32>(v2057)
  t303 = extract<31:24>(v2057)
  t304 = extract<23:16>(v2057)
  t305 = extract<15:8>(v2057)
  t306 = extract<63:56>(v3009)
  t307 = extract<55:48>(v3009)
  t308 = extract<47:40>(v3009)
  t309 = extract<39:32>(v3009)
  t310 = extract<31:24>(v3009)
  t311 = extract<23:16>(v3009)
  t312 = extract<15:8>(v3009)
  t313 = (v3235 - v3242)
  t314 = (extract<31:0>(v3254) & extract<31:0>(v3182))
  t315 = extract<63:56>(v3264)
  t316 = extract<55:48>(v3264)
  t317 = extract<47:40>(v3264)
  t318 = extract<39:32>(v3264)
  t319 = extract<31:24>(v3264)
  t320 = extract<23:16>(v3264)
  t321 = extract<15:8>(v3264)
  t322 = extract<63:56>(v3364)
  t323 = extract<55:48>(v3364)
  t324 = extract<47:40>(v3364)
  t325 = extract<39:32>(v3364)
  t326 = extract<31:24>(v3364)
  t327 = extract<23:16>(v3364)
  t328 = extract<15:8>(v3364)
  t329 = extract<63:56>(v3395)
  t330 = extract<55:48>(v3395)
  t331 = extract<47:40>(v3395)
  t332 = extract<39:32>(v3395)
  t333 = extract<31:24>(v3395)
  t334 = extract<23:16>(v3395)
  t335 = extract<15:8>(v3395)
  t336 = extract<63:56>(v3408)
  t337 = extract<55:48>(v3408)
  t338 = extract<47:40>(v3408)
  t339 = extract<39:32>(v3408)
  t340 = extract<31:24>(v3408)
  t341 = extract<23:16>(v3408)
  t342 = extract<15:8>(v3408)
  t343 = extract<63:56>(v3421)
  t344 = extract<55:48>(v3421)
  t345 = extract<47:40>(v3421)
  t346 = extract<39:32>(v3421)
  t347 = extract<31:24>(v3421)
  t348 = extract<23:16>(v3421)
  t349 = extract<15:8>(v3421)
  t350 = extract<63:56>(v3434)
  t351 = extract<55:48>(v3434)
  t352 = extract<47:40>(v3434)
  t353 = extract<39:32>(v3434)
  t354 = extract<31:24>(v3434)
  t355 = extract<23:16>(v3434)
  t356 = extract<15:8>(v3434)
  t357 = extract<63:56>(v3447)
  t358 = extract<55:48>(v3447)
  t359 = extract<47:40>(v3447)
  t360 = extract<39:32>(v3447)
  t361 = extract<31:24>(v3447)
  t362 = extract<23:16>(v3447)
  t363 = extract<15:8>(v3447)
  t364 = extract<63:56>(v3502)
  t365 = extract<55:48>(v3502)
  t366 = extract<47:40>(v3502)
  t367 = extract<39:32>(v3502)
  t368 = extract<31:24>(v3502)
  t369 = extract<23:16>(v3502)
  t370 = extract<15:8>(v3502)
  t371 = extract<63:56>(v4006)
  t372 = extract<55:48>(v4006)
  t373 = extract<47:40>(v4006)
  t374 = extract<39:32>(v4006)
  t375 = extract<31:24>(v4006)
  t376 = extract<23:16>(v4006)
  t377 = extract<15:8>(v4006)
  t378 = extract<63:56>(v4031)
  t379 = extract<55:48>(v4031)
  t380 = extract<47:40>(v4031)
  t381 = extract<39:32>(v4031)
  t382 = extract<31:24>(v4031)
  t383 = extract<23:16>(v4031)
  t384 = extract<15:8>(v4031)
  t385 = extract<63:56>(v4251)
  t386 = extract<55:48>(v4251)
  t387 = extract<47:40>(v4251)
  t388 = extract<39:32>(v4251)
  t389 = extract<31:24>(v4251)
  t390 = extract<23:16>(v4251)
  t391 = extract<15:8>(v4251)
  t392 = extract<63:56>(v4331)
  t393 = extract<55:48>(v4331)
  t394 = extract<47:40>(v4331)
  t395 = extract<39:32>(v4331)
  t396 = extract<31:24>(v4331)
  t397 = extract<23:16>(v4331)
  t398 = extract<15:8>(v4331)
  t399 = (extract<31:0>(v4510) & 0x1)
  t400 = extract<63:56>(v4551)
  t401 = extract<55:48>(v4551)
  t402 = extract<47:40>(v4551)
  t403 = extract<39:32>(v4551)
  t404 = extract<31:24>(v4550)
  t405 = extract<23:16>(v4550)
  t406 = extract<15:8>(v4550)
  t407 = extract<63:56>(v4704)
  t408 = extract<55:48>(v4704)
  t409 = extract<47:40>(v4704)
  t410 = extract<39:32>(v4704)
  t411 = extract<31:24>(v4704)
  t412 = extract<23:16>(v4704)
  t413 = extract<15:8>(v4704)
  t414 = extract<63:56>(v4969)
  t415 = extract<55:48>(v4969)
  t416 = extract<47:40>(v4969)
  t417 = extract<39:32>(v4969)
  t418 = extract<31:24>(v4969)
  t419 = extract<23:16>(v4969)
  t420 = extract<15:8>(v4969)
  t421 = extract<63:56>(v4791)
  t422 = extract<55:48>(v4791)
  t423 = extract<47:40>(v4791)
  t424 = extract<39:32>(v4791)
  t425 = extract<31:24>(v4791)
  t426 = extract<23:16>(v4791)
  t427 = extract<15:8>(v4791)
  t428 = extract<63:56>(v4832)
  t429 = extract<55:48>(v4832)
  t430 = extract<47:40>(v4832)
  t431 = extract<39:32>(v4832)
  t432 = extract<31:24>(v4832)
  t433 = extract<23:16>(v4832)
  t434 = extract<15:8>(v4832)
  t435 = extract<63:56>(v4854)
  t436 = extract<55:48>(v4854)
  t437 = extract<47:40>(v4854)
  t438 = extract<39:32>(v4854)
  t439 = extract<31:24>(v4854)
  t440 = extract<23:16>(v4854)
  t441 = extract<15:8>(v4854)
  t442 = extract<63:56>(v4893)
  t443 = extract<55:48>(v4893)
  t444 = extract<47:40>(v4893)
  t445 = extract<39:32>(v4893)
  t446 = extract<31:24>(v4893)
  t447 = extract<23:16>(v4893)
  t448 = extract<15:8>(v4893)
  t449 = extract<63:56>(v4934)
  t450 = extract<55:48>(v4934)
  t451 = extract<47:40>(v4934)
  t452 = extract<39:32>(v4934)
  t453 = extract<31:24>(v4934)
  t454 = extract<23:16>(v4934)
  t455 = extract<15:8>(v4934)
  t456 = (0x1 | (((v4967 == 0) ? 0x1 : 0x0) & 0x16))
  t457 = zext<?>(v5176)
  t458 = extract<63:56>(v5196)
  t459 = extract<55:48>(v5196)
  t460 = extract<47:40>(v5196)
  t461 = extract<39:32>(v5196)
  t462 = extract<31:24>(v5196)
  t463 = extract<23:16>(v5196)
  t464 = extract<15:8>(v5196)
  t465 = extract<63:56>(v5221)
  t466 = extract<55:48>(v5221)
  t467 = extract<47:40>(v5221)
  t468 = extract<39:32>(v5221)
  t469 = extract<31:24>(v5221)
  t470 = extract<23:16>(v5221)
  t471 = extract<15:8>(v5221)
  t472 = extract<63:56>(v5270)
  t473 = extract<55:48>(v5270)
  t474 = extract<47:40>(v5270)
  t475 = extract<39:32>(v5270)
  t476 = extract<31:24>(v5270)
  t477 = extract<23:16>(v5270)
  t478 = extract<15:8>(v5270)
  t479 = extract<63:56>(v5371)
  t480 = extract<55:48>(v5371)
  t481 = extract<47:40>(v5371)
  t482 = extract<39:32>(v5371)
  t483 = extract<31:24>(v5371)
  t484 = extract<23:16>(v5371)
  t485 = extract<15:8>(v5371)
  t486 = extract<63:56>(v5375)
  t487 = extract<55:48>(v5375)
  t488 = extract<47:40>(v5375)
  t489 = extract<39:32>(v5375)
  t490 = extract<31:24>(v5375)
  t491 = extract<23:16>(v5375)
  t492 = extract<15:8>(v5375)
  t493 = extract<63:56>(v5395)
  t494 = extract<55:48>(v5395)
  t495 = extract<47:40>(v5395)
  t496 = extract<39:32>(v5395)
  t497 = extract<31:24>(v5395)
  t498 = extract<23:16>(v5395)
  t499 = extract<15:8>(v5395)
  t500 = extract<63:56>(v5391)
  t501 = extract<55:48>(v5391)
  t502 = extract<47:40>(v5391)
  t503 = extract<39:32>(v5391)
  t504 = extract<31:24>(v5391)
  t505 = extract<23:16>(v5391)
  t506 = extract<15:8>(v5391)
  t507 = extract<63:56>(v5349)
  t508 = extract<55:48>(v5349)
  t509 = extract<47:40>(v5349)
  t510 = extract<39:32>(v5349)
  t511 = extract<31:24>(v5349)
  t512 = extract<23:16>(v5349)
  t513 = extract<15:8>(v5349)
  t514 = extract<63:56>(v5405)
  t515 = extract<55:48>(v5405)
  t516 = extract<47:40>(v5405)
  t517 = extract<39:32>(v5405)
  t518 = extract<31:24>(v5405)
  t519 = extract<23:16>(v5405)
  t520 = extract<15:8>(v5405)
  t521 = extract<63:56>(v5383)
  t522 = extract<55:48>(v5383)
  t523 = extract<47:40>(v5383)
  t524 = extract<39:32>(v5383)
  t525 = extract<31:24>(v5383)
  t526 = extract<23:16>(v5383)
  t527 = extract<15:8>(v5383)
  t528 = extract<31:24>(v5377)
  t529 = extract<23:16>(v5377)
  t530 = extract<15:8>(v5377)
  t531 = extract<7:0>(v5377)
  t532 = extract<31:0>(v5377)
  t533 = extract<31:0>(v5363)
  t534 = extract<31:0>(v5603)
  t535 = (v5610 << 0x5)
  t536 = (v5613 - extract<31:0>(v5603))
  t537 = (v5621 - extract<31:0>(v5603))
  t538 = (v5540 >> (zext<32>((extract<7:0>(v5630) ^ 0x57)) & 0x1f))
  t539 = (extract<31:0>(v5603) * 0x14781104)
  t540 = (v5667 ^ 0x4142be84)
  t541 = (extract<31:0>(v5603) * 0x2f3e9400)
  t542 = (v5680 ^ 0xe4feb404)
  t543 = (v5685 & v5648)
  t544 = (v5648 & v5672)
  t545 = (extract<31:0>(v5603) * 0xffffffbe)
  t546 = (v5540 >> (zext<32>((extract<7:0>(v5711) ^ 0xf4)) & 0x1f))
  t547 = (extract<31:0>(v5603) * 0xaf7c6fc3)
  t548 = (v5733 ^ 0x157fa9f3)
  t549 = (extract<31:0>(v5603) * 0x124bd7cd)
  t550 = (v5746 ^ 0x78204004)
  t551 = (v5540 >> (zext<32>(extract<7:0>(v5751)) & 0x1f))
  t552 = (v5738 & v5725)
  t553 = (v5771 | v5703)
  t554 = (extract<31:0>(v5603) * 0x136707fe)
  t555 = (v5787 ^ 0x4da8ed2e)
  t556 = (v5792 & v5763)
  t557 = (v5693 | v5800)
  t558 = (extract<31:0>(v5603) * 0xbf1f52f6)
  t559 = (v5816 ^ 0x43951ce6)
  t560 = (v5821 & v5540)
  t561 = (extract<31:0>(v5603) * 0x6d)
  t562 = (v5829 >> (zext<32>(~(extract<7:0>(v5837))) & 0x1f))
  t563 = extract<31:24>(v5846)
  t564 = extract<23:16>(v5846)
  t565 = extract<15:8>(v5846)
  t566 = (v5808 | v5779)
  t567 = (extract<31:0>(v5603) * 0x7c)
  t568 = (v5829 >> (zext<32>((extract<7:0>(v5869) ^ 0xd2)) & 0x1f))
  t569 = (v5881 | v5861)
  t570 = (v5889 ^ v5672)
  t571 = (extract<31:0>(v5603) * 0x52a6c610)
  t572 = (v5905 ^ 0xb4584c90)
  t573 = extract<31:24>(v5363)
  t574 = extract<23:16>(v5363)
  t575 = extract<15:8>(v5363)
  t576 = (v5540 & v5910)
  t577 = (extract<31:0>(v5603) * 0xaa75403a)
  t578 = (v5933 ^ 0x431f71ca)
  t579 = (0x40000000 & v5938)
  t580 = (extract<31:0>(v5603) * 0x89f94019)
  t581 = (v5954 ^ 0xd01cd741)
  t582 = (v5897 | v5959)
  t583 = extract<63:56>(v6019)
  t584 = extract<55:48>(v6019)
  t585 = extract<47:40>(v6019)
  t586 = extract<39:32>(v6019)
  t587 = extract<31:24>(v6019)
  t588 = extract<23:16>(v6019)
  t589 = extract<15:8>(v6019)
  t590 = extract<63:56>(v6070)
  t591 = extract<55:48>(v6070)
  t592 = extract<47:40>(v6070)
  t593 = extract<39:32>(v6070)
  t594 = extract<31:24>(v6070)
  t595 = extract<23:16>(v6070)
  t596 = extract<15:8>(v6070)
  t597 = extract<7:0>(v6087)
  t598 = (0x2 * extract<7:0>(v6087))
  t599 = (0x3 * extract<7:0>(v6087))
  t600 = (0x4 * extract<7:0>(v6087))
  t601 = (0x5 * extract<7:0>(v6087))
  t602 = (0x6 * extract<7:0>(v6087))
  t603 = (0x7 * extract<7:0>(v6087))
  t604 = (0x8 * extract<7:0>(v6087))
  t605 = (0x9 * extract<7:0>(v6087))
  t606 = (0xa * extract<7:0>(v6087))
  t607 = (0xb * extract<7:0>(v6087))
  t608 = (0xc * extract<7:0>(v6087))
  t609 = (0xd * extract<7:0>(v6087))
  t610 = (0xe * extract<7:0>(v6087))
  t611 = (0xf * extract<7:0>(v6087))
  t612 = (0x10 * extract<7:0>(v6087))
  t613 = (0x11 * extract<7:0>(v6087))
  t614 = (0x12 * extract<7:0>(v6087))
  t615 = (0x13 * extract<7:0>(v6087))
  t616 = (0x14 * extract<7:0>(v6087))
  t617 = (0x15 * extract<7:0>(v6087))
  t618 = (0x16 * extract<7:0>(v6087))
  t619 = (0x17 * extract<7:0>(v6087))
  t620 = (0x18 * extract<7:0>(v6087))
  t621 = (0x19 * extract<7:0>(v6087))
  t622 = (0x1a * extract<7:0>(v6087))
  t623 = (0x1b * extract<7:0>(v6087))
  t624 = (0x1c * extract<7:0>(v6087))
  t625 = (0x1d * extract<7:0>(v6087))
  t626 = (0x1e * extract<7:0>(v6087))
  t627 = (0x1f * extract<7:0>(v6087))
  t628 = (0x20 * extract<7:0>(v6087))
  t629 = (0x21 * extract<7:0>(v6087))
  t630 = (0x22 * extract<7:0>(v6087))
  t631 = (0x23 * extract<7:0>(v6087))
  t632 = (0x24 * extract<7:0>(v6087))
  t633 = (0x25 * extract<7:0>(v6087))
  t634 = (0x26 * extract<7:0>(v6087))
  t635 = (0x27 * extract<7:0>(v6087))
  t636 = (0x28 * extract<7:0>(v6087))
  t637 = (0x29 * extract<7:0>(v6087))
  t638 = (0x2a * extract<7:0>(v6087))
  t639 = (0x2b * extract<7:0>(v6087))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1816d8e77: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181322b61: mov rbp, rsp
    rbp = v2770;

    // 0x181322b6b: mov r9, qword ptr [r12 + 0x38]
    r9 = v2050;

    // 0x181322b70: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x181322b78: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x181322ba4: mov r13, rsi
    r13 = v2829;

    // 0x181322bbc: mov rdx, rax
    rdx = v2794;

    // 0x181322be0: mov rsi, r9
    rsi = v2792;

    // 0x181322be3: xor rsi, r8
    rsi = t1;

    // 0x181322be6: imul rsi, r8
    rsi = t2;

    // 0x181322bea: mov rcx, rsi
    rcx = v2905;

    // 0x181322bed: shr rcx, 0x3c
    rcx = t3;

    // 0x181322bf1: mov rdx, rsi
    rdx = v2905;

    // 0x181322bf4: shr rdx, 0x20
    rdx = t4;

    // 0x181322bf8: shr rdx, cl
    rdx = t5;

    // 0x181322bfb: xor rdx, rsi
    rdx = t6;

    // 0x181322c08: mov r10, r9
    r10 = v2792;

    // 0x181322c0b: mov r11, r9
    r11 = v2792;

    // 0x181322c0e: xor r10, rsi
    r10 = t7;

    // 0x181322c11: imul r10, rsi
    r10 = t8;

    // 0x181322c15: mov rcx, r10
    rcx = v2954;

    // 0x181322c18: shr rcx, 0x3c
    rcx = t9;

    // 0x181322c1c: mov r9, r10
    r9 = v2954;

    // 0x181322c1f: shr r9, 0x20
    r9 = t10;

    // 0x181322c23: shr r9, cl
    r9 = t11;

    // 0x181322c26: imul rdx, r8
    rdx = t12;

    // 0x181322c2a: xor r9, r10
    r9 = t13;

    // 0x181322c2d: imul r9, rsi
    r9 = t14;

    // 0x181322c31: xor r9, rdx
    r9 = t15;

    // 0x181322c3e: mov r10, r11
    r10 = v2945;

    // 0x181322c41: mov rbx, r11
    rbx = v2945;

    // 0x181322c44: xor r10, rsi
    r10 = t16;

    // 0x181322c47: imul r10, rsi
    r10 = t17;

    // 0x181322c4b: mov rcx, r10
    rcx = v3018;

    // 0x181322c4e: shr rcx, 0x3c
    rcx = t18;

    // 0x181322c52: mov r11, r10
    r11 = v3018;

    // 0x181322c55: shr r11, 0x20
    r11 = t19;

    // 0x181322c59: shr r11, cl
    r11 = t20;

    // 0x181322c66: add r8, r9
    r8 = t21;

    // 0x181322c69: xor r11, r10
    r11 = t22;

    // 0x181322c6c: imul r11, rsi
    r11 = t23;

    // 0x181322c70: xor r11, rdx
    r11 = t24;

    // 0x181322c7d: xor rsi, r11
    rsi = t25;

    // 0x181322c8a: mov r10, rbx
    r10 = v3009;

    // 0x181322c8d: mov r14, rbx
    r14 = v3009;

    // 0x181322c97: xor r10, r9
    r10 = t26;

    // 0x181322c9a: imul r10, r9
    r10 = t27;

    // 0x181322c9e: mov rcx, r10
    rcx = v3108;

    // 0x181322ca1: shr rcx, 0x3c
    rcx = t28;

    // 0x181322ca5: mov r11, r10
    r11 = v3108;

    // 0x181322ca8: shr r11, 0x20
    r11 = t29;

    // 0x181322cac: shr r11, cl
    r11 = t30;

    // 0x181322caf: xor r11, r10
    r11 = t31;

    // 0x181322cb2: imul r11, r9
    r11 = t32;

    // 0x181322cb6: xor r11, rdx
    r11 = t33;

    // 0x181322cc3: xor rcx, r11
    rcx = t34;

    // 0x181322cc6: imul rdi, r13
    rdi = v2886;

    // 0x181322ccc: or rcx, rsi
    rcx = t35;

    // 0x181322ccf: sete bl
    rbx = t36;

    // 0x181322cdc: mov r9, r14
    r9 = v3088;

    // 0x181322cdf: xor r9, rsi
    r9 = t37;

    // 0x181322ce2: imul r9, rsi
    r9 = t38;

    // 0x181322ce6: mov rcx, r9
    rcx = v3195;

    // 0x181322ce9: shr rcx, 0x3c
    rcx = t39;

    // 0x181322ced: mov r10, r9
    r10 = v3195;

    // 0x181322cf0: shr r10, 0x20
    r10 = t40;

    // 0x181322cf4: shr r10, cl
    r10 = t41;

    // 0x181322cf7: xor r10, r9
    r10 = t42;

    // 0x181322cfa: imul r10, rsi
    r10 = t43;

    // 0x181322cfe: xor r10, rdx
    r10 = t44;

    // 0x181322d13: sete cl
    rcx = t45;

    // 0x181322d16: and ecx, ebx
    rcx = t46;

    // 0x181322d18: imul rcx, r8
    rcx = t47;

    // 0x181322d1c: mov rsi, rcx
    rsi = v3264;

    // 0x181322d6a: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x181322d6f: xor rdx, qword ptr [r12 + 0x120]
    rdx = t48;

    // 0x181322d7b: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x181322d87: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x181322d90: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x181322d9f: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x181322dab: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x181322dba: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x181322dc9: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x181322dd5: mov rax, rdi
    rax = v3464;

    // 0x181322dee: sub r9, rdi
    r9 = v3485;

    // 0x181322df4: add rdx, rsi
    rdx = t49;

    // 0x181322dfb: mov rcx, rdi
    rcx = v3464;

    // 0x181322e17: mov rdx, rdi
    rdx = v3464;

    // 0x181322e2e: mov r10, rdi
    r10 = v3464;

    // 0x181322e31: xor r10, r13
    r10 = v3609;

    // 0x181322e38: mov rcx, r10
    rcx = v3620;

    // 0x181322e3f: mov r15, r10
    r15 = v3620;

    // 0x181322e53: mov r9, rdi
    r9 = v3464;

    // 0x181322e56: xor r9, rsi
    r9 = v3649;

    // 0x181322e5d: mov rcx, r9
    rcx = v3660;

    // 0x181322e64: mov rax, r9
    rax = v3660;

    // 0x181322e96: mov r10, rdi
    r10 = v3464;

    // 0x181322e99: xor r10, r9
    r10 = v3727;

    // 0x181322ea0: mov rcx, r10
    rcx = v3738;

    // 0x181322ea7: mov r15, r10
    r15 = v3738;

    // 0x181322ed5: xor rdi, rsi
    rdi = v3801;

    // 0x181322edc: mov rcx, rdi
    rcx = v3810;

    // 0x181322ee3: mov r9, rdi
    r9 = v3810;

    // 0x181322f0d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2857;

    // 0x181322f2a: imul r14, rax
    r14 = v3354;

    // 0x181322f2e: mov r9, rax
    r9 = v3923;

    // 0x181322f42: mov r15, qword ptr [rbp - 0x48]
    r15 = v2796;

    // 0x181322f59: mov r13, qword ptr [rbp - 0x68]
    r13 = v2829;

    // 0x181322f5d: imul rcx, r13
    rcx = v3942;

    // 0x181322f6d: imul rdx, r13
    rdx = v3971;

    // 0x181322f71: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3421;

    // 0x181322f75: sub rcx, r8
    rcx = v4004;

    // 0x181322f7c: mov rax, r9
    rax = v3929;

    // 0x181322f7f: imul rax, rcx
    rax = v4006;

    // 0x181322f83: add rax, r8
    rax = v4027;

    // 0x181322f94: mov r14, r15
    r14 = v3952;

    // 0x181322faa: imul rcx, r13
    rcx = v4071;

    // 0x181322feb: mov rsi, r11
    rsi = v3362;

    // 0x181322fee: xor rsi, rax
    rsi = t50;

    // 0x181322ff1: imul rsi, rax
    rsi = t51;

    // 0x181322ff5: mov rcx, rsi
    rcx = v4151;

    // 0x181322ff8: shr rcx, 0x3c
    rcx = t52;

    // 0x181322ffc: mov rdx, rsi
    rdx = v4151;

    // 0x181322fff: shr rdx, 0x20
    rdx = t53;

    // 0x181323003: shr rdx, cl
    rdx = t54;

    // 0x181323010: mov r8, r11
    r8 = v3362;

    // 0x181323013: xor r8, rdi
    r8 = t55;

    // 0x181323016: imul r8, rdi
    r8 = t56;

    // 0x18132301a: mov rcx, r8
    rcx = v4191;

    // 0x18132301d: shr rcx, 0x3c
    rcx = t57;

    // 0x181323021: mov r9, r8
    r9 = v4191;

    // 0x181323024: shr r9, 0x20
    r9 = t58;

    // 0x181323028: shr r9, cl
    r9 = t59;

    // 0x18132302b: xor rdx, rsi
    rdx = t60;

    // 0x18132302e: imul rdx, rax
    rdx = t61;

    // 0x181323032: xor r9, r8
    r9 = t62;

    // 0x181323035: imul r9, rdi
    r9 = t63;

    // 0x181323039: xor r9, rdx
    r9 = t64;

    // 0x181323046: xor rax, r9
    rax = t65;

    // 0x181323049: mov r8, rax
    r8 = v4251;

    // 0x18132305a: mov rsi, r11
    rsi = v3362;

    // 0x18132305d: xor rsi, rax
    rsi = t66;

    // 0x181323060: imul rsi, rax
    rsi = t67;

    // 0x181323064: mov rcx, rsi
    rcx = v4282;

    // 0x181323067: shr rcx, 0x3c
    rcx = t68;

    // 0x18132306b: mov rdi, rsi
    rdi = v4282;

    // 0x18132306e: shr rdi, 0x20
    rdi = t69;

    // 0x181323072: shr rdi, cl
    rdi = t70;

    // 0x181323075: xor rdi, rsi
    rdi = t71;

    // 0x181323078: imul rdi, rax
    rdi = t72;

    // 0x18132307c: xor rdi, rdx
    rdi = t73;

    // 0x181323089: xor rax, rdi
    rax = t74;

    // 0x18132308c: mov r10, rax
    r10 = v4331;

    // 0x18132309d: mov rsi, r11
    rsi = v3362;

    // 0x1813230a0: xor rsi, rax
    rsi = t75;

    // 0x1813230a3: imul rsi, rax
    rsi = t76;

    // 0x1813230a7: mov rcx, rsi
    rcx = v4362;

    // 0x1813230aa: shr rcx, 0x3c
    rcx = t77;

    // 0x1813230ae: mov rdi, rsi
    rdi = v4362;

    // 0x1813230b1: shr rdi, 0x20
    rdi = t78;

    // 0x1813230b5: shr rdi, cl
    rdi = t79;

    // 0x1813230b8: xor rdi, rsi
    rdi = t80;

    // 0x1813230bb: imul rdi, rax
    rdi = t81;

    // 0x1813230bf: xor rdi, rdx
    rdi = t82;

    // 0x1813230cc: xor r9, rdi
    r9 = t83;

    // 0x1813230e0: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3264;

    // 0x1813230e4: mov r15, rcx
    r15 = v4451;

    // 0x1813230e7: neg r15
    r15 = t84;

    // 0x1813230f4: sub rax, rcx
    rax = t85;

    // 0x1813230f7: mov rsi, rcx
    rsi = v4451;

    // 0x1813230fa: add rax, 0x58cc
    rax = t86;

    // 0x181323100: imul rax, rdi
    rax = v4475;

    // 0x181323104: mov rcx, r10
    rcx = v4338;

    // 0x181323107: or rcx, r8
    rcx = t87;

    // 0x18132310c: or rcx, r9
    rcx = t88;

    // 0x18132310f: sete dil
    rdi = t89;

    // 0x18132311d: xor r11, r8
    r11 = t90;

    // 0x181323120: imul r11, r8
    r11 = t91;

    // 0x181323124: mov rcx, r11
    rcx = v4521;

    // 0x181323127: shr rcx, 0x3c
    rcx = t92;

    // 0x18132312b: mov r10, r11
    r10 = v4521;

    // 0x18132312e: shr r10, 0x20
    r10 = t93;

    // 0x181323132: shr r10, cl
    r10 = t94;

    // 0x181323135: and edi, ebx
    rdi = t95;

    // 0x18132313b: xor r10, r11
    r10 = t96;

    // 0x18132313e: imul r10, r8
    r10 = t97;

    // 0x181323142: xor r10, rdx
    r10 = t98;

    // 0x181323145: mov rcx, r10
    rcx = v4580;

    // 0x181323148: sub rcx, rsi
    rcx = t99;

    // 0x18132314b: sub rcx, rax
    rcx = t100;

    // 0x181323158: add rdx, rcx
    rdx = t101;

    // 0x181323161: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3923;

    // 0x181323168: imul rdx, rdi
    rdx = t102;

    // 0x18132316c: mov r8, r15
    r8 = v4455;

    // 0x18132316f: sub r8, rax
    r8 = t103;

    // 0x181323172: sub r8, rdx
    r8 = t104;

    // 0x18132317f: add r11, r8
    r11 = t105;

    // 0x181323182: add rax, qword ptr [rbp - 0x28]
    rax = t106;

    // 0x181323186: add rax, rdx
    rax = t107;

    // 0x181323193: add rdx, rax
    rdx = t108;

    // 0x18132319d: imul r11, r8
    r11 = v4657;

    // 0x1813231a1: add rdx, r11
    rdx = t109;

    // 0x1813231b2: mov r13, r14
    r13 = v4052;

    // 0x1813231ce: mov r11, qword ptr [rbp - 0x78]
    r11 = v3364;

    // 0x1813231d2: and rdx, r11
    rdx = t110;

    // 0x1813231d5: shr r11, cl
    r11 = t111;

    // 0x1813231d8: mov rax, qword ptr [rbp - 0x98]
    rax = v3009;

    // 0x1813231df: sub r11, rax
    r11 = t112;

    // 0x1813231e2: imul r11, r8
    r11 = v4779;

    // 0x1813231e6: add r11, rax
    r11 = t113;

    // 0x1813231f6: mov rax, qword ptr [rbp - 0x80]
    rax = v3395;

    // 0x1813231fa: sub rbx, rax
    rbx = t114;

    // 0x181323207: add rcx, rbx
    rcx = t115;

    // 0x18132320a: imul rcx, r8
    rcx = v4820;

    // 0x18132320e: add rcx, rax
    rcx = t116;

    // 0x181323211: mov rax, qword ptr [rbp - 0x88]
    rax = v3408;

    // 0x181323218: sub rdx, rax
    rdx = t117;

    // 0x18132321b: imul rdx, r8
    rdx = v4842;

    // 0x18132321f: add rdx, rax
    rdx = t118;

    // 0x181323222: mov al, byte ptr [rbp - 2]
    rax = t119;

    // 0x181323225: mov dil, byte ptr [rbp - 0x10]
    rdi = t120;

    // 0x181323229: or al, dil
    rax = t121;

    // 0x18132322c: or al, sil
    rax = t122;

    // 0x181323235: imul rbx, qword ptr [rbp - 0x20]
    rbx = v4006;

    // 0x18132323a: add rbx, qword ptr [rbp - 0x70]
    rbx = v4889;

    // 0x18132324b: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3434;

    // 0x181323252: sub r14, rsi
    r14 = t123;

    // 0x18132325f: add rax, r14
    rax = t124;

    // 0x181323262: imul rax, r8
    rax = v4922;

    // 0x181323266: add rax, rsi
    rax = t125;

    // 0x181323269: or r9, qword ptr [rbp - 0x38]
    r9 = t126;

    // 0x18132326d: mov r14b, byte ptr [rbp - 1]
    r14 = t127;

    // 0x181323271: or dil, r14b
    rdi = t120;

    // 0x181323278: or r9, qword ptr [rbp - 0x40]
    r9 = t128;

    // 0x18132327c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4704;

    // 0x1813232a6: setne cl
    rcx = t129;

    // 0x1813232b6: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3382;

    // 0x1813232bd: sub r15, rbx
    r15 = t130;

    // 0x1813232ca: add r9, r15
    r9 = t131;

    // 0x1813232cd: add r15, r10
    r15 = t132;

    // 0x1813232d0: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4433;

    // 0x1813232d4: imul r9, rsi
    r9 = v5060;

    // 0x1813232d8: sub r15, r9
    r15 = t133;

    // 0x1813232e5: add rdi, r15
    rdi = t134;

    // 0x1813232e8: mov rax, qword ptr [rbp - 0x50]
    rax = v4551;

    // 0x1813232ec: imul rdi, rax
    rdi = t135;

    // 0x1813232f0: or rax, rsi
    rax = t136;

    // 0x181323300: imul r10, rax
    r10 = t137;

    // 0x18132330e: imul rsi, rax
    rsi = t138;

    // 0x18132331c: imul rax, r11
    rax = t139;

    // 0x18132332a: add r11, rax
    r11 = t140;

    // 0x18132332d: or cl, r14b
    rcx = t129;

    // 0x181323330: and cl, byte ptr [rbp - 0x10]
    rcx = t141;

    // 0x181323333: imul r11, r8
    r11 = v5141;

    // 0x18132333a: or al, cl
    rax = t142;

    // 0x18132333c: movzx eax, al
    rax = t143;

    // 0x181323349: imul rcx, rax
    rcx = t144;

    // 0x181323357: add rax, rcx
    rax = t145;

    // 0x18132335a: imul rax, qword ptr [rbp - 0xa8]
    rax = t146;

    // 0x181323377: add rax, r10
    rax = t147;

    // 0x181323382: mov rax, qword ptr [rbp - 0x28]
    rax = v3502;

    // 0x181323386: add rax, rbx
    rax = t148;

    // 0x181323389: add rax, r9
    rax = t149;

    // 0x18132338c: mov rdx, rax
    rdx = v5250;

    // 0x181323399: add rax, rdx
    rax = t150;

    // 0x18132339c: add rax, rdi
    rax = t151;

    // 0x1813233a7: add rsi, rbx
    rsi = t152;

    // 0x1813233aa: add rsi, r11
    rsi = t153;

    // 0x1813233ad: add rsi, qword ptr [rbp - 0x18]
    rsi = t154;

    // 0x1813233bb: add rax, rsi
    rax = t155;

    // 0x1813233c5: pop rbp
    rbp = v2057;

    // 0x1803fdee9: mov rsp, r12
    rsp = v2673;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v4791;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v4832;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v4854;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v4893;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v4934;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v5196;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18019c84d: mov r12, r8
    r12 = v5355;

    // 0x18019c850: mov edi, ecx
    rdi = t156;

    // 0x18019c859: shl r12, 0x2a
    r12 = t157;

    // 0x18019c85d: or r12, rdx
    r12 = t158;

    // 0x18019c86a: mov rdx, r12
    rdx = v5552;

    // 0x18019c86d: imul rdx, rax
    rdx = t159;

    // 0x18019c871: mov rsi, rdx
    rsi = v5563;

    // 0x18019c874: shr rsi, 0x20
    rsi = t160;

    // 0x18019c878: mov rcx, rdx
    rcx = v5563;

    // 0x18019c87b: shr rcx, 0x3c
    rcx = t161;

    // 0x18019c87f: shr rsi, cl
    rsi = t162;

    // 0x18019c882: xor rsi, rdx
    rsi = t163;

    // 0x18019c885: imul rsi, rax
    rsi = t164;

    // 0x18019c889: xor rsi, r12
    rsi = t165;

    // 0x18019c88c: mov ecx, esi
    rcx = t166;

    // 0x18019c88e: shl ecx, 5
    rcx = t167;

    // 0x18019c891: sub ecx, esi
    rcx = t168;

    // 0x18019c893: sub ecx, esi
    rcx = t169;

    // 0x18019c895: xor cl, 0x57
    rcx = t170;

    // 0x18019c898: mov eax, edi
    rax = t156;

    // 0x18019c89a: shr eax, cl
    rax = t171;

    // 0x18019c8a5: imul edx, esi, 0x14781104
    rdx = t172;

    // 0x18019c8ab: xor edx, 0x4142be84
    rdx = t173;

    // 0x18019c8b1: imul r8d, esi, 0x2f3e9400
    r8 = t174;

    // 0x18019c8b8: xor r8d, 0xe4feb404
    r8 = t175;

    // 0x18019c8bf: and r8d, eax
    r8 = t176;

    // 0x18019c8c2: mov r9d, eax
    r9 = t171;

    // 0x18019c8c5: and r9d, edx
    r9 = t177;

    // 0x18019c8c8: imul ecx, esi, -0x42
    rcx = t178;

    // 0x18019c8cb: xor cl, 0xf4
    rcx = t179;

    // 0x18019c8ce: mov r10d, edi
    r10 = t156;

    // 0x18019c8d1: shr r10d, cl
    r10 = t180;

    // 0x18019c8d4: imul r11d, esi, 0xaf7c6fc3
    r11 = t181;

    // 0x18019c8db: xor r11d, 0x157fa9f3
    r11 = t182;

    // 0x18019c8e2: imul eax, esi, 0x124bd7cd
    rax = t183;

    // 0x18019c8e8: xor eax, 0x78204004
    rax = t184;

    // 0x18019c8ed: mov ebx, edi
    rbx = t156;

    // 0x18019c8ef: mov ecx, eax
    rcx = t184;

    // 0x18019c8f1: shr ebx, cl
    rbx = t185;

    // 0x18019c8f3: and r11d, r10d
    r11 = t186;

    // 0x18019c8f6: or r11d, r9d
    r11 = t187;

    // 0x18019c8f9: imul ecx, esi, 0x136707fe
    rcx = t188;

    // 0x18019c8ff: xor ecx, 0x4da8ed2e
    rcx = t189;

    // 0x18019c905: and ecx, ebx
    rcx = t190;

    // 0x18019c907: or r8d, ecx
    r8 = t191;

    // 0x18019c90a: imul r14d, esi, 0xbf1f52f6
    r14 = t192;

    // 0x18019c911: xor r14d, 0x43951ce6
    r14 = t193;

    // 0x18019c918: and r14d, edi
    r14 = t194;

    // 0x18019c91b: imul ecx, esi, 0x6d
    rcx = t195;

    // 0x18019c91e: not cl
    rcx = t196;

    // 0x18019c920: mov r9d, r14d
    r9 = t194;

    // 0x18019c923: shr r9d, cl
    r9 = t197;

    // 0x18019c92b: or r8d, r11d
    r8 = t198;

    // 0x18019c92e: imul ecx, esi, 0x7c
    rcx = t199;

    // 0x18019c931: xor cl, 0xd2
    rcx = t200;

    // 0x18019c934: shr r14d, cl
    r14 = t201;

    // 0x18019c937: or r14d, r8d
    r14 = t202;

    // 0x18019c93a: xor r14d, edx
    r14 = t203;

    // 0x18019c93d: imul ecx, esi, 0x52a6c610
    rcx = t204;

    // 0x18019c943: xor ecx, 0xb4584c90
    rcx = t205;

    // 0x18019c951: imul ecx, esi, 0xaa75403a
    rcx = t206;

    // 0x18019c957: xor ecx, 0x431f71ca
    rcx = t207;

    // 0x18019c961: imul eax, esi, 0x89f94019
    rax = t208;

    // 0x18019c967: xor eax, 0xd01cd741
    rax = t209;

    // 0x18019c979: or r14d, eax
    r14 = t210;

    // 0x18019c9ae: movabs rdi, 0xcf33f9fb56559535
    rdi = 0xcf33f9fb56559535;

    // 0x18019c9d6: imul rax, rsi
    rax = t211;

    // 0x18019c9e1: neg rax
    rax = t212;

    // 0x18019c9e4: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019c9f2: imul rax, rsi
    rax = t213;

    // 0x18019c9fd: neg rax
    rax = t214;

    // 0x18019ca00: mov rbp, qword ptr [rdx + rax]
    rbp = 0x0;

    // 0x18019ca04: imul r9, rsi
    r9 = t215;

    // 0x18019ca14: mov rdx, r9
    rdx = v6019;

    // 0x18019ca17: neg rdx
    rdx = t216;

    // 0x18019ca1a: mov rdx, qword ptr [rax + rdx]
    rdx = 0x0;

    // 0x18019ca28: imul rax, rsi
    rax = t217;

    // 0x18019ca36: xor r15, r12
    r15 = t218;

    // 0x18019ca39: xor r15, rax
    r15 = t219;

    // 0x18019ca3c: imul r8, rsi
    r8 = t220;

    // 0x18019ca4c: sub rax, r8
    rax = t221;

    // 0x18019ca4f: mov r8, r15
    r8 = v6063;

    // 0x18019ca52: call rax
    rsp = 0x7fff001fef08;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t222;
    *(uint8_t*)0x7fff001fee4e = t223;
    *(uint8_t*)0x7fff001fee4d = t224;
    *(uint8_t*)0x7fff001fee4c = t225;
    *(uint8_t*)0x7fff001fee4b = t226;
    *(uint8_t*)0x7fff001fee4a = t227;
    *(uint8_t*)0x7fff001fee49 = t228;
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
    *(uint8_t*)0x7fff001fee7f = t229;
    *(uint8_t*)0x7fff001fee7e = t230;
    *(uint8_t*)0x7fff001fee7d = t231;
    *(uint8_t*)0x7fff001fee7c = t232;
    *(uint8_t*)0x7fff001fee7b = t233;
    *(uint8_t*)0x7fff001fee7a = t234;
    *(uint8_t*)0x7fff001fee79 = t235;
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
    *(uint8_t*)0x7fff001fee27 = t236;
    *(uint8_t*)0x7fff001fee26 = t237;
    *(uint8_t*)0x7fff001fee25 = t238;
    *(uint8_t*)0x7fff001fee24 = t239;
    *(uint8_t*)0x7fff001fee23 = t240;
    *(uint8_t*)0x7fff001fee22 = t241;
    *(uint8_t*)0x7fff001fee21 = t242;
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
    *(uint8_t*)0x7fff001feebf = t243;
    *(uint8_t*)0x7fff001feebe = t244;
    *(uint8_t*)0x7fff001feebd = t245;
    *(uint8_t*)0x7fff001feebc = t246;
    *(uint8_t*)0x7fff001feebb = t247;
    *(uint8_t*)0x7fff001feeba = t248;
    *(uint8_t*)0x7fff001feeb9 = t249;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t250;
    *(uint8_t*)0x7fff001feec6 = t251;
    *(uint8_t*)0x7fff001feec5 = t252;
    *(uint8_t*)0x7fff001feec4 = t253;
    *(uint8_t*)0x7fff001feec3 = t254;
    *(uint8_t*)0x7fff001feec2 = t255;
    *(uint8_t*)0x7fff001feec1 = t256;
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
    *(uint8_t*)0x7fff001feee7 = t257;
    *(uint8_t*)0x7fff001feee6 = t258;
    *(uint8_t*)0x7fff001feee5 = t259;
    *(uint8_t*)0x7fff001feee4 = t260;
    *(uint8_t*)0x7fff001feee3 = t261;
    *(uint8_t*)0x7fff001feee2 = t262;
    *(uint8_t*)0x7fff001feee1 = t263;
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
    *(uint8_t*)0x7fff001feeff = t264;
    *(uint8_t*)0x7fff001feefe = t265;
    *(uint8_t*)0x7fff001feefd = t266;
    *(uint8_t*)0x7fff001feefc = t267;
    *(uint8_t*)0x7fff001feefb = t268;
    *(uint8_t*)0x7fff001feefa = t269;
    *(uint8_t*)0x7fff001feef9 = t270;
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
    *(uint8_t*)0x7fff001fef0f = t271;
    *(uint8_t*)0x7fff001fef0e = t272;
    *(uint8_t*)0x7fff001fef0d = t273;
    *(uint8_t*)0x7fff001fef0c = t274;
    *(uint8_t*)0x7fff001fef0b = t275;
    *(uint8_t*)0x7fff001fef0a = t276;
    *(uint8_t*)0x7fff001fef09 = t277;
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
    *(uint8_t*)0x7fff001fef37 = t278;
    *(uint8_t*)0x7fff001fef36 = t279;
    *(uint8_t*)0x7fff001fef35 = t280;
    *(uint8_t*)0x7fff001fef34 = t281;
    *(uint8_t*)0x7fff001fef33 = t282;
    *(uint8_t*)0x7fff001fef32 = t283;
    *(uint8_t*)0x7fff001fef31 = t284;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t285;
    *(uint8_t*)0x7fff001fef66 = t286;
    *(uint8_t*)0x7fff001fef65 = t287;
    *(uint8_t*)0x7fff001fef64 = t288;
    *(uint8_t*)0x7fff001fef63 = t289;
    *(uint8_t*)0x7fff001fef62 = t290;
    *(uint8_t*)0x7fff001fef61 = t291;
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
    *(uint8_t*)0x7fff001fef7f = t292;
    *(uint8_t*)0x7fff001fef7e = t293;
    *(uint8_t*)0x7fff001fef7d = t294;
    *(uint8_t*)0x7fff001fef7c = t295;
    *(uint8_t*)0x7fff001fef7b = t296;
    *(uint8_t*)0x7fff001fef7a = t297;
    *(uint8_t*)0x7fff001fef79 = t298;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t299;
    *(uint8_t*)0x7fff001fefbe = t300;
    *(uint8_t*)0x7fff001fefbd = t301;
    *(uint8_t*)0x7fff001fefbc = t302;
    *(uint8_t*)0x7fff001fefbb = t303;
    *(uint8_t*)0x7fff001fefba = t304;
    *(uint8_t*)0x7fff001fefb9 = t305;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18040894e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1816d8e88: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816d8e99: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181322b60: push rbp
    *(uint8_t*)0x7fff001fee37 = t299;
    *(uint8_t*)0x7fff001fee36 = t300;
    *(uint8_t*)0x7fff001fee35 = t301;
    *(uint8_t*)0x7fff001fee34 = t302;
    *(uint8_t*)0x7fff001fee33 = t303;
    *(uint8_t*)0x7fff001fee32 = t304;
    *(uint8_t*)0x7fff001fee31 = t305;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181322b8a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4fb0504de4b3ad55;

    // 0x181322b8d: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x181322b9d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4fb0504de4b3ad56;

    // 0x181322ba7: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2829;

    // 0x181322bc2: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x2;
    *(uint64_t*)0x7fff001fee20 = v2857;

    // 0x181322c90: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t306;
    *(uint8_t*)0x7fff001fed9e = t307;
    *(uint8_t*)0x7fff001fed9d = t308;
    *(uint8_t*)0x7fff001fed9c = t309;
    *(uint8_t*)0x7fff001fed9b = t310;
    *(uint8_t*)0x7fff001fed9a = t311;
    *(uint8_t*)0x7fff001fed99 = t312;
    *(uint64_t*)0x7fff001fed98 = v3009;

    // 0x181322d0b: cmp r10, rcx
    *(bytes<0>*)<sym> = t313;

    // 0x181322d16: and ecx, ebx
    *(bytes<0>*)<sym> = t314;

    // 0x181322d1f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t315;
    *(uint8_t*)0x7fff001fee1e = t316;
    *(uint8_t*)0x7fff001fee1d = t317;
    *(uint8_t*)0x7fff001fee1c = t318;
    *(uint8_t*)0x7fff001fee1b = t319;
    *(uint8_t*)0x7fff001fee1a = t320;
    *(uint8_t*)0x7fff001fee19 = t321;
    *(uint64_t*)0x7fff001fee18 = v3264;

    // 0x181322d2d: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0xd6;
    *(uint8_t*)0x7fff001fedee = 0xc4;
    *(uint8_t*)0x7fff001feded = 0xda;
    *(uint8_t*)0x7fff001fedec = 0x3;
    *(uint8_t*)0x7fff001fedeb = 0xba;
    *(uint8_t*)0x7fff001fedea = 0x25;
    *(uint8_t*)0x7fff001fede9 = 0x6a;
    *(uint64_t*)0x7fff001fede8 = v2796;

    // 0x181322d77: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t322;
    *(uint8_t*)0x7fff001fedbe = t323;
    *(uint8_t*)0x7fff001fedbd = t324;
    *(uint8_t*)0x7fff001fedbc = t325;
    *(uint8_t*)0x7fff001fedbb = t326;
    *(uint8_t*)0x7fff001fedba = t327;
    *(uint8_t*)0x7fff001fedb9 = t328;
    *(uint64_t*)0x7fff001fedb8 = v3364;

    // 0x181322d80: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x7f;
    *(uint8_t*)0x7fff001fed92 = 0xff;
    *(uint8_t*)0x7fff001fed91 = 0xb6;
    *(uint64_t*)0x7fff001fed90 = v3382;

    // 0x181322d8c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t329;
    *(uint8_t*)0x7fff001fedb6 = t330;
    *(uint8_t*)0x7fff001fedb5 = t331;
    *(uint8_t*)0x7fff001fedb4 = t332;
    *(uint8_t*)0x7fff001fedb3 = t333;
    *(uint8_t*)0x7fff001fedb2 = t334;
    *(uint8_t*)0x7fff001fedb1 = t335;
    *(uint64_t*)0x7fff001fedb0 = v3395;

    // 0x181322d98: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t336;
    *(uint8_t*)0x7fff001fedae = t337;
    *(uint8_t*)0x7fff001fedad = t338;
    *(uint8_t*)0x7fff001fedac = t339;
    *(uint8_t*)0x7fff001fedab = t340;
    *(uint8_t*)0x7fff001fedaa = t341;
    *(uint8_t*)0x7fff001feda9 = t342;
    *(uint64_t*)0x7fff001feda8 = v3408;

    // 0x181322da7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t343;
    *(uint8_t*)0x7fff001fee16 = t344;
    *(uint8_t*)0x7fff001fee15 = t345;
    *(uint8_t*)0x7fff001fee14 = t346;
    *(uint8_t*)0x7fff001fee13 = t347;
    *(uint8_t*)0x7fff001fee12 = t348;
    *(uint8_t*)0x7fff001fee11 = t349;
    *(uint64_t*)0x7fff001fee10 = v3421;

    // 0x181322db3: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t350;
    *(uint8_t*)0x7fff001feda6 = t351;
    *(uint8_t*)0x7fff001feda5 = t352;
    *(uint8_t*)0x7fff001feda4 = t353;
    *(uint8_t*)0x7fff001feda3 = t354;
    *(uint8_t*)0x7fff001feda2 = t355;
    *(uint8_t*)0x7fff001feda1 = t356;
    *(uint64_t*)0x7fff001feda0 = v3434;

    // 0x181322dc2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t357;
    *(uint8_t*)0x7fff001fed8e = t358;
    *(uint8_t*)0x7fff001fed8d = t359;
    *(uint8_t*)0x7fff001fed8c = t360;
    *(uint8_t*)0x7fff001fed8b = t361;
    *(uint8_t*)0x7fff001fed8a = t362;
    *(uint8_t*)0x7fff001fed89 = t363;
    *(uint64_t*)0x7fff001fed88 = v3447;

    // 0x181322df7: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t364;
    *(uint8_t*)0x7fff001fee0e = t365;
    *(uint8_t*)0x7fff001fee0d = t366;
    *(uint8_t*)0x7fff001fee0c = t367;
    *(uint8_t*)0x7fff001fee0b = t368;
    *(uint8_t*)0x7fff001fee0a = t369;
    *(uint8_t*)0x7fff001fee09 = t370;
    *(uint64_t*)0x7fff001fee08 = v3502;

    // 0x181322e02: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x181322e09: cmp r9, rax
    *(bytes<0>*)<sym> = v3495;

    // 0x181322f31: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3923;

    // 0x181322f69: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3987;

    // 0x181322f78: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t371;
    *(uint8_t*)0x7fff001fee16 = t372;
    *(uint8_t*)0x7fff001fee15 = t373;
    *(uint8_t*)0x7fff001fee14 = t374;
    *(uint8_t*)0x7fff001fee13 = t375;
    *(uint8_t*)0x7fff001fee12 = t376;
    *(uint8_t*)0x7fff001fee11 = t377;
    *(uint64_t*)0x7fff001fee10 = v4006;

    // 0x181322f86: mov qword ptr [rdx + rsi], rax
    *(uint8_t*)0x7fff001ff02f = t378;
    *(uint8_t*)0x7fff001ff02e = t379;
    *(uint8_t*)0x7fff001ff02d = t380;
    *(uint8_t*)0x7fff001ff02c = t381;
    *(uint8_t*)0x7fff001ff02b = t382;
    *(uint8_t*)0x7fff001ff02a = t383;
    *(uint8_t*)0x7fff001ff029 = t384;
    *(uint64_t*)0x7fff001ff028 = v4031;

    // 0x181322fbb: mov dword ptr [rcx + rsi], eax
    *(uint8_t*)0x7fff001ff023 = 0x40;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x40000000;

    // 0x181322fc8: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6f35bcb3f3498ccf;

    // 0x181322fcb: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181322fdb: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6f35bcb3f3498cd0;

    // 0x18132304c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t385;
    *(uint8_t*)0x7fff001fedfe = t386;
    *(uint8_t*)0x7fff001fedfd = t387;
    *(uint8_t*)0x7fff001fedfc = t388;
    *(uint8_t*)0x7fff001fedfb = t389;
    *(uint8_t*)0x7fff001fedfa = t390;
    *(uint8_t*)0x7fff001fedf9 = t391;
    *(uint64_t*)0x7fff001fedf8 = v4251;

    // 0x18132308f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t392;
    *(uint8_t*)0x7fff001fedf6 = t393;
    *(uint8_t*)0x7fff001fedf5 = t394;
    *(uint8_t*)0x7fff001fedf4 = t395;
    *(uint8_t*)0x7fff001fedf3 = t396;
    *(uint8_t*)0x7fff001fedf2 = t397;
    *(uint8_t*)0x7fff001fedf1 = t398;
    *(uint64_t*)0x7fff001fedf0 = v4331;

    // 0x1813230dc: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4433;

    // 0x181323135: and edi, ebx
    *(bytes<0>*)<sym> = t399;

    // 0x181323137: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t400;
    *(uint8_t*)0x7fff001fede6 = t401;
    *(uint8_t*)0x7fff001fede5 = t402;
    *(uint8_t*)0x7fff001fede4 = t403;
    *(uint8_t*)0x7fff001fede3 = t404;
    *(uint8_t*)0x7fff001fede2 = t405;
    *(uint8_t*)0x7fff001fede1 = t406;
    *(uint64_t*)0x7fff001fede0 = v4551;

    // 0x1813231a4: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t407;
    *(uint8_t*)0x7fff001fee1e = t408;
    *(uint8_t*)0x7fff001fee1d = t409;
    *(uint8_t*)0x7fff001fee1c = t410;
    *(uint8_t*)0x7fff001fee1b = t411;
    *(uint8_t*)0x7fff001fee1a = t412;
    *(uint8_t*)0x7fff001fee19 = t413;
    *(uint64_t*)0x7fff001fee18 = v4704;

    // 0x181323280: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t414;
    *(uint8_t*)0x7fff001fee46 = t415;
    *(uint8_t*)0x7fff001fee45 = t416;
    *(uint8_t*)0x7fff001fee44 = t417;
    *(uint8_t*)0x7fff001fee43 = t418;
    *(uint8_t*)0x7fff001fee42 = t419;
    *(uint8_t*)0x7fff001fee41 = t420;
    *(uint64_t*)0x7fff001fee40 = v4969;

    // 0x181323284: mov qword ptr [r12 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t421;
    *(uint8_t*)0x7fff001fee7e = t422;
    *(uint8_t*)0x7fff001fee7d = t423;
    *(uint8_t*)0x7fff001fee7c = t424;
    *(uint8_t*)0x7fff001fee7b = t425;
    *(uint8_t*)0x7fff001fee7a = t426;
    *(uint8_t*)0x7fff001fee79 = t427;
    *(uint64_t*)0x7fff001fee78 = v4791;

    // 0x181323289: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t428;
    *(uint8_t*)0x7fff001feebe = t429;
    *(uint8_t*)0x7fff001feebd = t430;
    *(uint8_t*)0x7fff001feebc = t431;
    *(uint8_t*)0x7fff001feebb = t432;
    *(uint8_t*)0x7fff001feeba = t433;
    *(uint8_t*)0x7fff001feeb9 = t434;
    *(uint64_t*)0x7fff001feeb8 = v4832;

    // 0x18132328e: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t435;
    *(uint8_t*)0x7fff001feec6 = t436;
    *(uint8_t*)0x7fff001feec5 = t437;
    *(uint8_t*)0x7fff001feec4 = t438;
    *(uint8_t*)0x7fff001feec3 = t439;
    *(uint8_t*)0x7fff001feec2 = t440;
    *(uint8_t*)0x7fff001feec1 = t441;
    *(uint64_t*)0x7fff001feec0 = v4854;

    // 0x181323296: mov qword ptr [r12 + 0xa0], rbx
    *(uint8_t*)0x7fff001feee7 = t442;
    *(uint8_t*)0x7fff001feee6 = t443;
    *(uint8_t*)0x7fff001feee5 = t444;
    *(uint8_t*)0x7fff001feee4 = t445;
    *(uint8_t*)0x7fff001feee3 = t446;
    *(uint8_t*)0x7fff001feee2 = t447;
    *(uint8_t*)0x7fff001feee1 = t448;
    *(uint64_t*)0x7fff001feee0 = v4893;

    // 0x18132329e: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t449;
    *(uint8_t*)0x7fff001fef0e = t450;
    *(uint8_t*)0x7fff001fef0d = t451;
    *(uint8_t*)0x7fff001fef0c = t452;
    *(uint8_t*)0x7fff001fef0b = t453;
    *(uint8_t*)0x7fff001fef0a = t454;
    *(uint8_t*)0x7fff001fef09 = t455;
    *(uint64_t*)0x7fff001fef08 = v4934;

    // 0x18132333c: movzx eax, al
    *(bytes<0>*)<sym> = t456;
    *(bytes<0>*)<sym> = t457;

    // 0x181323362: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t458;
    *(uint8_t*)0x7fff001fefbe = t459;
    *(uint8_t*)0x7fff001fefbd = t460;
    *(uint8_t*)0x7fff001fefbc = t461;
    *(uint8_t*)0x7fff001fefbb = t462;
    *(uint8_t*)0x7fff001fefba = t463;
    *(uint8_t*)0x7fff001fefb9 = t464;
    *(uint64_t*)0x7fff001fefb8 = v5196;

    // 0x18132337a: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t465;
    *(uint8_t*)0x7fff001fefde = t466;
    *(uint8_t*)0x7fff001fefdd = t467;
    *(uint8_t*)0x7fff001fefdc = t468;
    *(uint8_t*)0x7fff001fefdb = t469;
    *(uint8_t*)0x7fff001fefda = t470;
    *(uint8_t*)0x7fff001fefd9 = t471;
    *(uint64_t*)0x7fff001fefd8 = v5221;

    // 0x18132339f: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t472;
    *(uint8_t*)0x7fff001fefe6 = t473;
    *(uint8_t*)0x7fff001fefe5 = t474;
    *(uint8_t*)0x7fff001fefe4 = t475;
    *(uint8_t*)0x7fff001fefe3 = t476;
    *(uint8_t*)0x7fff001fefe2 = t477;
    *(uint8_t*)0x7fff001fefe1 = t478;
    *(uint64_t*)0x7fff001fefe0 = v5270;

    // 0x1803fdeec: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xde;
    *(uint64_t*)0x7fff001fee38 = 0x1803fdef1;

    // 0x1803fdef9: call 0x18019c835
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xde;
    *(uint64_t*)0x7fff001feff8 = 0x1803fdefe;

    // 0x18019c835: push r15
    *(uint8_t*)0x7fff001feff7 = t479;
    *(uint8_t*)0x7fff001feff6 = t480;
    *(uint8_t*)0x7fff001feff5 = t481;
    *(uint8_t*)0x7fff001feff4 = t482;
    *(uint8_t*)0x7fff001feff3 = t483;
    *(uint8_t*)0x7fff001feff2 = t484;
    *(uint8_t*)0x7fff001feff1 = t485;
    *(uint64_t*)0x7fff001feff0 = v5371;

    // 0x18019c837: push r14
    *(uint8_t*)0x7fff001fefef = t486;
    *(uint8_t*)0x7fff001fefee = t487;
    *(uint8_t*)0x7fff001fefed = t488;
    *(uint8_t*)0x7fff001fefec = t489;
    *(uint8_t*)0x7fff001fefeb = t490;
    *(uint8_t*)0x7fff001fefea = t491;
    *(uint8_t*)0x7fff001fefe9 = t492;
    *(uint64_t*)0x7fff001fefe8 = v5375;

    // 0x18019c839: push r13
    *(uint8_t*)0x7fff001fefe7 = t493;
    *(uint8_t*)0x7fff001fefe6 = t494;
    *(uint8_t*)0x7fff001fefe5 = t495;
    *(uint8_t*)0x7fff001fefe4 = t496;
    *(uint8_t*)0x7fff001fefe3 = t497;
    *(uint8_t*)0x7fff001fefe2 = t498;
    *(uint8_t*)0x7fff001fefe1 = t499;
    *(uint64_t*)0x7fff001fefe0 = v5395;

    // 0x18019c83b: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v5385;

    // 0x18019c83d: push rsi
    *(uint8_t*)0x7fff001fefd7 = t500;
    *(uint8_t*)0x7fff001fefd6 = t501;
    *(uint8_t*)0x7fff001fefd5 = t502;
    *(uint8_t*)0x7fff001fefd4 = t503;
    *(uint8_t*)0x7fff001fefd3 = t504;
    *(uint8_t*)0x7fff001fefd2 = t505;
    *(uint8_t*)0x7fff001fefd1 = t506;
    *(uint64_t*)0x7fff001fefd0 = v5391;

    // 0x18019c83e: push rdi
    *(uint8_t*)0x7fff001fefcf = t507;
    *(uint8_t*)0x7fff001fefce = t508;
    *(uint8_t*)0x7fff001fefcd = t509;
    *(uint8_t*)0x7fff001fefcc = t510;
    *(uint8_t*)0x7fff001fefcb = t511;
    *(uint8_t*)0x7fff001fefca = t512;
    *(uint8_t*)0x7fff001fefc9 = t513;
    *(uint64_t*)0x7fff001fefc8 = v5349;

    // 0x18019c83f: push rbp
    *(uint8_t*)0x7fff001fefc7 = t514;
    *(uint8_t*)0x7fff001fefc6 = t515;
    *(uint8_t*)0x7fff001fefc5 = t516;
    *(uint8_t*)0x7fff001fefc4 = t517;
    *(uint8_t*)0x7fff001fefc3 = t518;
    *(uint8_t*)0x7fff001fefc2 = t519;
    *(uint8_t*)0x7fff001fefc1 = t520;
    *(uint64_t*)0x7fff001fefc0 = v5405;

    // 0x18019c840: push rbx
    *(uint8_t*)0x7fff001fefbf = t521;
    *(uint8_t*)0x7fff001fefbe = t522;
    *(uint8_t*)0x7fff001fefbd = t523;
    *(uint8_t*)0x7fff001fefbc = t524;
    *(uint8_t*)0x7fff001fefbb = t525;
    *(uint8_t*)0x7fff001fefba = t526;
    *(uint8_t*)0x7fff001fefb9 = t527;
    *(uint64_t*)0x7fff001fefb8 = v5383;

    // 0x18019c848: mov dword ptr [rsp + 0x34], r9d
    *(uint8_t*)0x7fff001fef47 = t528;
    *(uint8_t*)0x7fff001fef46 = t529;
    *(uint8_t*)0x7fff001fef45 = t530;
    *(uint8_t*)0x7fff001fef44 = t531;
    *(uint32_t*)0x7fff001fef44 = t532;

    // 0x18019c850: mov edi, ecx
    *(bytes<0>*)<sym> = t533;

    // 0x18019c88c: mov ecx, esi
    *(bytes<0>*)<sym> = t534;

    // 0x18019c88e: shl ecx, 5
    *(bytes<0>*)<sym> = t535;

    // 0x18019c891: sub ecx, esi
    *(bytes<0>*)<sym> = t536;

    // 0x18019c893: sub ecx, esi
    *(bytes<0>*)<sym> = t537;

    // 0x18019c89a: shr eax, cl
    *(bytes<0>*)<sym> = t538;

    // 0x18019c89c: mov qword ptr [rsp + 0x50], 0
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = 0x0;

    // 0x18019c8a5: imul edx, esi, 0x14781104
    *(bytes<0>*)<sym> = t539;

    // 0x18019c8ab: xor edx, 0x4142be84
    *(bytes<0>*)<sym> = t540;

    // 0x18019c8b1: imul r8d, esi, 0x2f3e9400
    *(bytes<0>*)<sym> = t541;

    // 0x18019c8b8: xor r8d, 0xe4feb404
    *(bytes<0>*)<sym> = t542;

    // 0x18019c8bf: and r8d, eax
    *(bytes<0>*)<sym> = t543;

    // 0x18019c8c5: and r9d, edx
    *(bytes<0>*)<sym> = t544;

    // 0x18019c8c8: imul ecx, esi, -0x42
    *(bytes<0>*)<sym> = t545;

    // 0x18019c8d1: shr r10d, cl
    *(bytes<0>*)<sym> = t546;

    // 0x18019c8d4: imul r11d, esi, 0xaf7c6fc3
    *(bytes<0>*)<sym> = t547;

    // 0x18019c8db: xor r11d, 0x157fa9f3
    *(bytes<0>*)<sym> = t548;

    // 0x18019c8e2: imul eax, esi, 0x124bd7cd
    *(bytes<0>*)<sym> = t549;

    // 0x18019c8e8: xor eax, 0x78204004
    *(bytes<0>*)<sym> = t550;

    // 0x18019c8f1: shr ebx, cl
    *(bytes<0>*)<sym> = t551;

    // 0x18019c8f3: and r11d, r10d
    *(bytes<0>*)<sym> = t552;

    // 0x18019c8f6: or r11d, r9d
    *(bytes<0>*)<sym> = t553;

    // 0x18019c8f9: imul ecx, esi, 0x136707fe
    *(bytes<0>*)<sym> = t554;

    // 0x18019c8ff: xor ecx, 0x4da8ed2e
    *(bytes<0>*)<sym> = t555;

    // 0x18019c905: and ecx, ebx
    *(bytes<0>*)<sym> = t556;

    // 0x18019c907: or r8d, ecx
    *(bytes<0>*)<sym> = t557;

    // 0x18019c90a: imul r14d, esi, 0xbf1f52f6
    *(bytes<0>*)<sym> = t558;

    // 0x18019c911: xor r14d, 0x43951ce6
    *(bytes<0>*)<sym> = t559;

    // 0x18019c918: and r14d, edi
    *(bytes<0>*)<sym> = t560;

    // 0x18019c91b: imul ecx, esi, 0x6d
    *(bytes<0>*)<sym> = t561;

    // 0x18019c923: shr r9d, cl
    *(bytes<0>*)<sym> = t562;

    // 0x18019c926: mov dword ptr [rsp + 0x28], r9d
    *(uint8_t*)0x7fff001fef3b = t563;
    *(uint8_t*)0x7fff001fef3a = t564;
    *(uint8_t*)0x7fff001fef39 = t565;
    *(uint32_t*)0x7fff001fef38 = v5846;

    // 0x18019c92b: or r8d, r11d
    *(bytes<0>*)<sym> = t566;

    // 0x18019c92e: imul ecx, esi, 0x7c
    *(bytes<0>*)<sym> = t567;

    // 0x18019c934: shr r14d, cl
    *(bytes<0>*)<sym> = t568;

    // 0x18019c937: or r14d, r8d
    *(bytes<0>*)<sym> = t569;

    // 0x18019c93a: xor r14d, edx
    *(bytes<0>*)<sym> = t570;

    // 0x18019c93d: imul ecx, esi, 0x52a6c610
    *(bytes<0>*)<sym> = t571;

    // 0x18019c943: xor ecx, 0xb4584c90
    *(bytes<0>*)<sym> = t572;

    // 0x18019c949: mov dword ptr [rsp + 0x30], edi
    *(uint8_t*)0x7fff001fef43 = t573;
    *(uint8_t*)0x7fff001fef42 = t574;
    *(uint8_t*)0x7fff001fef41 = t575;
    *(uint32_t*)0x7fff001fef40 = v5540;

    // 0x18019c94d: test edi, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x18019c951: imul ecx, esi, 0xaa75403a
    *(bytes<0>*)<sym> = t577;

    // 0x18019c957: xor ecx, 0x431f71ca
    *(bytes<0>*)<sym> = t578;

    // 0x18019c95d: test ebp, ecx
    *(bytes<0>*)<sym> = t579;

    // 0x18019c961: imul eax, esi, 0x89f94019
    *(bytes<0>*)<sym> = t580;

    // 0x18019c967: xor eax, 0xd01cd741
    *(bytes<0>*)<sym> = t581;

    // 0x18019c979: or r14d, eax
    *(bytes<0>*)<sym> = t582;

    // 0x18019ca0f: mov qword ptr [rsp + 0x38], r9
    *(uint8_t*)0x7fff001fef4f = t583;
    *(uint8_t*)0x7fff001fef4e = t584;
    *(uint8_t*)0x7fff001fef4d = t585;
    *(uint8_t*)0x7fff001fef4c = t586;
    *(uint8_t*)0x7fff001fef4b = t587;
    *(uint8_t*)0x7fff001fef4a = t588;
    *(uint8_t*)0x7fff001fef49 = t589;
    *(uint64_t*)0x7fff001fef48 = v6019;

    // 0x18019ca47: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fef57 = t590;
    *(uint8_t*)0x7fff001fef56 = t591;
    *(uint8_t*)0x7fff001fef55 = t592;
    *(uint8_t*)0x7fff001fef54 = t593;
    *(uint8_t*)0x7fff001fef53 = t594;
    *(uint8_t*)0x7fff001fef52 = t595;
    *(uint8_t*)0x7fff001fef51 = t596;
    *(uint64_t*)0x7fff001fef50 = v6070;

    // 0x18019ca52: call rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x80;
    *(uint8_t*)0x7fff001fef0a = 0x19;
    *(uint8_t*)0x7fff001fef09 = 0xca;
    *(uint64_t*)0x7fff001fef08 = 0x18019ca54;

    // 0xb854ebd74272d141: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t597;
    *(uint8_t*)0xb854ebd74272d141 = t597;

    // 0xb854ebd74272d143: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t598;
    *(uint8_t*)0xb854ebd74272d141 = t598;

    // 0xb854ebd74272d145: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t599;
    *(uint8_t*)0xb854ebd74272d141 = t599;

    // 0xb854ebd74272d147: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t600;
    *(uint8_t*)0xb854ebd74272d141 = t600;

    // 0xb854ebd74272d149: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t601;
    *(uint8_t*)0xb854ebd74272d141 = t601;

    // 0xb854ebd74272d14b: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t602;
    *(uint8_t*)0xb854ebd74272d141 = t602;

    // 0xb854ebd74272d14d: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t603;
    *(uint8_t*)0xb854ebd74272d141 = t603;

    // 0xb854ebd74272d14f: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t604;
    *(uint8_t*)0xb854ebd74272d141 = t604;

    // 0xb854ebd74272d151: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t605;
    *(uint8_t*)0xb854ebd74272d141 = t605;

    // 0xb854ebd74272d153: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t606;
    *(uint8_t*)0xb854ebd74272d141 = t606;

    // 0xb854ebd74272d155: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t607;
    *(uint8_t*)0xb854ebd74272d141 = t607;

    // 0xb854ebd74272d157: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t608;
    *(uint8_t*)0xb854ebd74272d141 = t608;

    // 0xb854ebd74272d159: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t609;
    *(uint8_t*)0xb854ebd74272d141 = t609;

    // 0xb854ebd74272d15b: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t610;
    *(uint8_t*)0xb854ebd74272d141 = t610;

    // 0xb854ebd74272d15d: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t611;
    *(uint8_t*)0xb854ebd74272d141 = t611;

    // 0xb854ebd74272d15f: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t612;
    *(uint8_t*)0xb854ebd74272d141 = t612;

    // 0xb854ebd74272d161: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t613;
    *(uint8_t*)0xb854ebd74272d141 = t613;

    // 0xb854ebd74272d163: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t614;
    *(uint8_t*)0xb854ebd74272d141 = t614;

    // 0xb854ebd74272d165: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t615;
    *(uint8_t*)0xb854ebd74272d141 = t615;

    // 0xb854ebd74272d167: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t616;
    *(uint8_t*)0xb854ebd74272d141 = t616;

    // 0xb854ebd74272d169: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t617;
    *(uint8_t*)0xb854ebd74272d141 = t617;

    // 0xb854ebd74272d16b: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t618;
    *(uint8_t*)0xb854ebd74272d141 = t618;

    // 0xb854ebd74272d16d: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t619;
    *(uint8_t*)0xb854ebd74272d141 = t619;

    // 0xb854ebd74272d16f: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t620;
    *(uint8_t*)0xb854ebd74272d141 = t620;

    // 0xb854ebd74272d171: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t621;
    *(uint8_t*)0xb854ebd74272d141 = t621;

    // 0xb854ebd74272d173: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t622;
    *(uint8_t*)0xb854ebd74272d141 = t622;

    // 0xb854ebd74272d175: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t623;
    *(uint8_t*)0xb854ebd74272d141 = t623;

    // 0xb854ebd74272d177: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t624;
    *(uint8_t*)0xb854ebd74272d141 = t624;

    // 0xb854ebd74272d179: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t625;
    *(uint8_t*)0xb854ebd74272d141 = t625;

    // 0xb854ebd74272d17b: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t626;
    *(uint8_t*)0xb854ebd74272d141 = t626;

    // 0xb854ebd74272d17d: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t627;
    *(uint8_t*)0xb854ebd74272d141 = t627;

    // 0xb854ebd74272d17f: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t628;
    *(uint8_t*)0xb854ebd74272d141 = t628;

    // 0xb854ebd74272d181: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t629;
    *(uint8_t*)0xb854ebd74272d141 = t629;

    // 0xb854ebd74272d183: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t630;
    *(uint8_t*)0xb854ebd74272d141 = t630;

    // 0xb854ebd74272d185: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t631;
    *(uint8_t*)0xb854ebd74272d141 = t631;

    // 0xb854ebd74272d187: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t632;
    *(uint8_t*)0xb854ebd74272d141 = t632;

    // 0xb854ebd74272d189: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t633;
    *(uint8_t*)0xb854ebd74272d141 = t633;

    // 0xb854ebd74272d18b: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t634;
    *(uint8_t*)0xb854ebd74272d141 = t634;

    // 0xb854ebd74272d18d: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t635;
    *(uint8_t*)0xb854ebd74272d141 = t635;

    // 0xb854ebd74272d18f: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t636;
    *(uint8_t*)0xb854ebd74272d141 = t636;

    // 0xb854ebd74272d191: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t637;
    *(uint8_t*)0xb854ebd74272d141 = t637;

    // 0xb854ebd74272d193: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t638;
    *(uint8_t*)0xb854ebd74272d141 = t638;

    // 0xb854ebd74272d195: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t639;
    *(uint8_t*)0xb854ebd74272d141 = t639;
```
