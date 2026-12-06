# Devirtualized pseudocode — chain driver_140413a9b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140413a9b` |
| seed | `0xae3b07ec043e3773` |
| insns_emulated | `3746` |
| expected_insns | `799` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb86a5ffbd15cdae4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 921 |
| raw mem_writes | 7401 |
| stmts after lifting | 3208 |
| constant-only writes before fold | 1764 |
| constant-only writes after fold  | 1764 |
| byte-stores coalesced | 234 |
| stmts killed by DCE | 1161 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0xd705e45cd4b0149c
   rcx = 0xbfa2b3795ad8fe9c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef68
   rip = 0xb86a5ffbd15cdae6
```

## CSE common sub-expressions

```
    t1 = (v3073 ^ v3071)
    t2 = (v3077 * v3071)
    t3 = (v3088 >> 0x3c)
    t4 = (v3097 >> 0x20)
    t5 = (v3099 >> (zext<64>(extract<7:0>(v3090)) & 0x3f))
    t6 = (v3106 ^ v3084)
    t7 = (v3124 ^ v3122)
    t8 = (v3128 * v3122)
    t9 = (v3139 >> 0x3c)
   t10 = (v3148 >> 0x20)
   t11 = (v3150 >> (zext<64>(extract<7:0>(v3141)) & 0x3f))
   t12 = (v3120 * v3071)
   t13 = (v3157 ^ v3135)
   t14 = (v3168 * v3122)
   t15 = (v3175 ^ v3164)
   t16 = (v3188 ^ v3179)
   t17 = concat(0x0, ((v3202 == 0) ? 0x1 : 0x0))
   t18 = (v3241 ^ v3228)
   t19 = (v3243 * v3228)
   t20 = (v3254 >> 0x3c)
   t21 = (v3263 >> 0x20)
   t22 = (v3265 >> (zext<64>(extract<7:0>(v3256)) & 0x3f))
   t23 = (v3272 ^ v3250)
   t24 = (v3279 * v3228)
   t25 = (v3286 ^ v3186)
   t26 = (v3308 ^ v3290)
   t27 = concat(0x0, ((v3322 == 0) ? 0x1 : 0x0))
   t28 = (v3339 ^ v3337)
   t29 = (v3341 * v3337)
   t30 = (v3352 >> 0x3c)
   t31 = (v3361 >> 0x20)
   t32 = (v3363 >> (zext<64>(extract<7:0>(v3354)) & 0x3f))
   t33 = (v3370 ^ v3348)
   t34 = (v3377 * v3337)
   t35 = (v3384 ^ v3186)
   t36 = concat(0x0, ((v3417 == 1) ? 0x1 : 0x0))
   t37 = concat(0x0, ((v3417 == 0) ? 0x1 : 0x0))
   t38 = (v3449 ^ v3447)
   t39 = (v3451 * v3447)
   t40 = (v3462 >> 0x3c)
   t41 = (v3471 >> 0x20)
   t42 = (v3473 >> (zext<64>(extract<7:0>(v3464)) & 0x3f))
   t43 = (v3489 ^ v3487)
   t44 = (v3491 * v3487)
   t45 = (v3502 >> 0x3c)
   t46 = (v3511 >> 0x20)
   t47 = (v3513 >> (zext<64>(extract<7:0>(v3504)) & 0x3f))
   t48 = (v3480 ^ v3458)
   t49 = (v3527 * v3447)
   t50 = (v3520 ^ v3498)
   t51 = (v3538 * v3487)
   t52 = (v3545 ^ v3534)
   t53 = (v3556 ^ v3549)
   t54 = (v3567 ^ v3565)
   t55 = (v3569 * v3565)
   t56 = (v3580 >> 0x3c)
   t57 = (v3589 >> 0x20)
   t58 = (v3591 >> (zext<64>(extract<7:0>(v3582)) & 0x3f))
   t59 = (v3598 ^ v3576)
   t60 = (v3605 * v3565)
   t61 = (v3612 ^ v3534)
   t62 = (v3623 ^ v3616)
   t63 = (v3625 | v3558)
   t64 = concat(extract<63:8>(v3558), ((v3659 == 1) ? 0x1 : 0x0))
   t65 = (v3665 ^ v3663)
   t66 = (v3669 * v3663)
   t67 = (v3680 >> 0x3c)
   t68 = (v3689 >> 0x20)
   t69 = (v3691 >> (zext<64>(extract<7:0>(v3682)) & 0x3f))
   t70 = (v3698 ^ v3676)
   t71 = (v3705 * v3663)
   t72 = concat(extract<63:8>(v3558), (((v3659 == 1) ? 0x1 : 0x0) & 0x1))
   t73 = (v3712 ^ v3534)
   t74 = concat(0x0, ((v3738 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v3745)
   t76 = zext<?>(v3748)
   t77 = (v3771 ^ v3769)
   t78 = (v3773 * v3769)
   t79 = (v3784 >> 0x3c)
   t80 = (v3793 >> 0x20)
   t81 = (v3795 >> (zext<64>(extract<7:0>(v3786)) & 0x3f))
   t82 = (v3811 ^ v3809)
   t83 = (v3813 * v3809)
   t84 = (v3824 >> 0x3c)
   t85 = (v3844 >> 0x20)
   t86 = (v3846 >> (zext<64>(extract<7:0>(v3826)) & 0x3f))
   t87 = (v3802 ^ v3780)
   t88 = (v3860 * v3769)
   t89 = (v3853 ^ v3820)
   t90 = (v3871 * v3809)
   t91 = (v3867 ^ v3878)
   t92 = (v3889 ^ v3882)
   t93 = (v3900 ^ v3898)
   t94 = (v3913 * v3898)
   t95 = (v3924 >> 0x3c)
   t96 = (v3933 >> 0x20)
   t97 = (v3935 >> (zext<64>(extract<7:0>(v3926)) & 0x3f))
   t98 = (v3942 ^ v3920)
   t99 = (v3949 * v3898)
  t100 = (v3956 ^ v3878)
  t101 = (v3978 ^ v3960)
  t102 = (v3980 | v3891)
  t103 = concat(0xe3235d76b319a8, ((v4014 == 1) ? 0x1 : 0x0))
  t104 = (v4020 ^ v4018)
  t105 = (v4022 * v4018)
  t106 = (v4033 >> 0x3c)
  t107 = (v4042 >> 0x20)
  t108 = (v4044 >> (zext<64>(extract<7:0>(v4035)) & 0x3f))
  t109 = (v4051 ^ v4029)
  t110 = (v4058 * v4018)
  t111 = concat(0xe3235d76b319a8, (((v4014 == 1) ? 0x1 : 0x0) & 0x1))
  t112 = (v4065 ^ v3878)
  t113 = concat(0x0, ((v4098 == 1) ? 0x1 : 0x0))
  t114 = (v4106 ^ v4102)
  t115 = (v4108 * v4102)
  t116 = (v4119 >> 0x3c)
  t117 = (v4128 >> 0x20)
  t118 = (v4130 >> (zext<64>(extract<7:0>(v4121)) & 0x3f))
  t119 = zext<?>(v4145)
  t120 = zext<?>(v4148)
  t121 = (v4137 ^ v4115)
  t122 = (v4167 * v4102)
  t123 = (v4180 ^ v4178)
  t124 = (v4182 * v4178)
  t125 = (v4193 >> 0x3c)
  t126 = (v4202 >> 0x20)
  t127 = (v4204 >> (zext<64>(extract<7:0>(v4195)) & 0x3f))
  t128 = (v4211 ^ v4189)
  t129 = (v4218 * v4178)
  t130 = (v4225 ^ v4174)
  t131 = concat(extract<63:8>(v3878), ((v4255 == 1) ? 0x1 : 0x0))
  t132 = (v4265 ^ v4263)
  t133 = (v4278 * v4263)
  t134 = (v4289 >> 0x3c)
  t135 = (v4298 >> 0x20)
  t136 = (v4300 >> (zext<64>(extract<7:0>(v4291)) & 0x3f))
  t137 = (v4307 ^ v4285)
  t138 = (v4314 * v4263)
  t139 = (v4321 ^ v4174)
  t140 = concat(0x0, ((v4347 == 1) ? 0x1 : 0x0))
  t141 = (v4104 ^ v4364)
  t142 = (v4366 * v4364)
  t143 = (v4377 >> 0x3c)
  t144 = (v4386 >> 0x20)
  t145 = (v4388 >> (zext<64>(extract<7:0>(v4379)) & 0x3f))
  t146 = (v4395 ^ v4373)
  t147 = (v4402 * v4364)
  t148 = zext<?>(v4413)
  t149 = concat(extract<63:8>(v4414), (((v4255 == 1) ? 0x1 : 0x0) & ((v4347 == 1) ? 0x1 : 0x0)))
  t150 = concat(extract<63:8>(v4414), 0x0)
  t151 = (v4409 ^ v4174)
  t152 = concat(0x0, ((v4452 == 1) ? 0x1 : 0x0))
  t153 = (v4463 | v3432)
  t154 = (v3335 | v4465)
  t155 = (v4532 | v4149)
  t156 = (v4557 | v4539)
  t157 = (v4564 | v3749)
  t158 = (v4578 * v4571)
  t159 = (v4584 + v4580)
  t160 = (v4586 * 0x600000000400)
  t161 = (v5128 ^ v5126)
  t162 = (v5130 * v5126)
  t163 = (v5141 >> 0x3c)
  t164 = (v5150 >> 0x20)
  t165 = (v5152 >> (zext<64>(extract<7:0>(v5143)) & 0x3f))
  t166 = (v5159 ^ v5137)
  t167 = (v5166 * v5126)
  t168 = (v5173 ^ v3186)
  t169 = (v5184 + v5177)
  t170 = (v5201 | v3197)
  t171 = concat(0x0, ((v5208 == 1) ? 0x1 : 0x0))
  t172 = (v5214 ^ v5212)
  t173 = (v5216 * v5212)
  t174 = (v5227 >> 0x3c)
  t175 = (v5236 >> 0x20)
  t176 = (v5238 >> (zext<64>(extract<7:0>(v5229)) & 0x3f))
  t177 = zext<?>(v5267)
  t178 = (v5245 ^ v5223)
  t179 = (v5286 * v5212)
  t180 = (v5293 ^ v3534)
  t181 = (v5186 * v5268)
  t182 = (v5308 - v5304)
  t183 = (v5320 + v5304)
  t184 = (v5332 - v5324)
  t185 = (v5342 + v5334)
  t186 = (v5344 * v5352)
  t187 = (v5354 + v5324)
  t188 = (v5368 ^ v5366)
  t189 = (v5370 * v5366)
  t190 = (v5381 >> 0x3c)
  t191 = (v5390 >> 0x20)
  t192 = (v5392 >> (zext<64>(extract<7:0>(v5383)) & 0x3f))
  t193 = (v5399 ^ v5377)
  t194 = (v5406 * v5366)
  t195 = (v5413 ^ v3878)
  t196 = (v5424 - v5358)
  t197 = (v5438 - v5358)
  t198 = (v5440 - v5434)
  t199 = (v5458 ^ v5456)
  t200 = (v5460 * v5456)
  t201 = (v5471 >> 0x3c)
  t202 = (v5480 >> 0x20)
  t203 = (v5482 >> (zext<64>(extract<7:0>(v5473)) & 0x3f))
  t204 = (v5496 + v5448)
  t205 = (v5489 ^ v5467)
  t206 = (v5506 * v5456)
  t207 = (v5513 ^ v4174)
  t208 = (v5498 * v4149)
  t209 = (v5434 + v5535)
  t210 = (v5539 + v5358)
  t211 = (v5517 - v5358)
  t212 = (v5549 - v5434)
  t213 = (v5557 - v5535)
  t214 = (v5573 - v5541)
  t215 = (v5595 + v5587)
  t216 = (v5541 + v4644)
  t217 = (v5621 + v5613)
  t218 = (v5656 + v5654)
  t219 = (v5658 * v5268)
  t220 = (v5666 - v5660)
  t221 = (v5681 + v5673)
  t222 = (v5352 | v5318)
  t223 = (v5683 * v5691)
  t224 = (v5706 & v5702)
  t225 = (v5708 + v5708)
  t226 = (v5702 + v5704)
  t227 = (v5723 - v5715)
  t228 = (v5743 & v5741)
  t229 = (v5731 & v5741)
  t230 = (v5733 & v5741)
  t231 = (v5766 >> 0x24)
  t232 = (v5704 >> 0x23)
  t233 = zext<?>(v5782)
  t234 = concat(0x0, (((~(v5801) & ~(v5805)) == 1) ? 0x1 : 0x0))
  t235 = zext<?>(v5809)
  t236 = zext<?>(v5825)
  t237 = zext<?>(v5849)
  t238 = (v5698 + v5660)
  t239 = zext<?>(v5866)
  t240 = (v5867 << 0x24)
  t241 = (v5875 + v5759)
  t242 = (v5654 - v5858)
  t243 = (v5882 + v5890)
  t244 = (v5890 + v5656)
  t245 = (v5906 - v5914)
  t246 = (v5918 * v5926)
  t247 = (v5936 - v5858)
  t248 = (v5943 - v5914)
  t249 = (v5951 - v5928)
  t250 = (v5967 + v5959)
  t251 = (v5914 + v5858)
  t252 = (v5977 + v5928)
  t253 = (v5993 + v5985)
  t254 = (v6104 | v4539)
  t255 = (v6092 * v6118)
  t256 = (v6124 - v6120)
  t257 = (v6134 + v6126)
  t258 = (v6120 + v6080)
  t259 = (v6152 + v6144)
  t260 = (v6136 * v6111)
  t261 = (v6154 + v6162)
  t262 = zext<?>(v6252)
  t263 = concat(extract<63:8>(v6253), (((v4452 == 1) ? 0x1 : 0x0) & ((v4255 == 1) ? 0x1 : 0x0)))
  t264 = concat(extract<63:8>(v6253), 0x0)
  t265 = zext<?>(v6280)
  t266 = zext<?>(v6295)
  t267 = (v6296 * v6198)
  t268 = extract<127:64>((zext<?>(v6296) * 0x6b0b1f5765704f18))
  t269 = (v6307 + v2971)
  t270 = ((v6312 + v2990) + zext<?>(v6322))
  t271 = (v6358 - v4791)
  t272 = (v6368 + v6360)
  t273 = (v6370 * v6111)
  t274 = (v6378 + v4811)
  t275 = (v6401 + v5177)
  t276 = (v6403 * v6118)
  t277 = (v6417 * v6118)
  t278 = (v6419 + v6423)
  t279 = (v6423 - v6413)
  t280 = (v6433 + v6441)
  t281 = (v6443 + 0xb79f0)
  t282 = (v5297 + v6433)
  t283 = (v6459 - v6455)
  t284 = (v6475 + v6467)
  t285 = (v5417 - v6413)
  t286 = (v6485 - v6455)
  t287 = (v6477 * v6102)
  t288 = (v6493 - v6501)
  t289 = (v6513 + v6505)
  t290 = (v6515 * v5926)
  t291 = (v6455 + v6501)
  t292 = (v6529 - v6527)
  t293 = (v6531 - v6523)
  t294 = (v6539 + v6441)
  t295 = (v6433 + v5517)
  t296 = (v6559 - v6455)
  t297 = (v6567 - v6501)
  t298 = (v6575 - v6523)
  t299 = (v6599 + v6591)
  t300 = (v6413 + v4644)
  t301 = (v6613 + v6527)
  t302 = (v6621 + v6523)
  t303 = (v6645 + v6637)
  t304 = (v6674 * v6411)
  t305 = (v6680 + v6676)
  t306 = (v6676 - v6690)
  t307 = (v6702 + v6694)
  t308 = (v6704 * v6102)
  t309 = (v6694 - v6712)
  t310 = (v6724 + v6716)
  t311 = (v6716 - v6734)
  t312 = (v6746 + v6738)
  t313 = (v6748 * v5926)
  t314 = (v6738 - v6756)
  t315 = (v6768 + v6760)
  t316 = (v6425 + v6690)
  t317 = (v6782 + v6712)
  t318 = (v6790 + v6734)
  t319 = (v6798 + v6756)
  t320 = (v6822 + v6814)
  t321 = (v6824 + v5635)
  t322 = zext<?>(v6922)
  t323 = zext<?>(v7649)
  t324 = zext<?>(v7726)
  t325 = zext<?>(v7803)
  t326 = zext<?>(v7956)
  t327 = zext<?>(v8185)
  t328 = zext<?>(v8224)
  t329 = zext<?>(v8301)
  t330 = zext<?>(v8416)
  t331 = zext<?>(v8455)
  t332 = zext<?>(v8494)
  t333 = (v8636 ^ v8634)
  t334 = zext<?>(v8790)
  t335 = (v8865 * v8863)
  t336 = (v8871 >> 0x20)
  t337 = (v8880 >> 0x3c)
  t338 = (v8873 >> (zext<64>(extract<7:0>(v8882)) & 0x3f))
  t339 = (v8889 ^ v8867)
  t340 = (v8896 * v8863)
  t341 = (v8903 ^ v8861)
  t342 = (v8914 * v8907)
  t343 = (v8920 ^ v8861)
  t344 = (v8922 ^ v8916)
  t345 = (v8936 * v8907)
  t346 = (v8942 ^ v8938)
  t347 = (v8951 * v8907)
  t348 = (v8957 - v8953)
  t349 = extract<63:56>(v2048)
  t350 = extract<55:48>(v2048)
  t351 = extract<47:40>(v2048)
  t352 = extract<39:32>(v2048)
  t353 = extract<31:24>(v2048)
  t354 = extract<23:16>(v2048)
  t355 = extract<15:8>(v2048)
  t356 = extract<63:56>(v2050)
  t357 = extract<55:48>(v2050)
  t358 = extract<47:40>(v2050)
  t359 = extract<39:32>(v2050)
  t360 = extract<31:24>(v2050)
  t361 = extract<23:16>(v2050)
  t362 = extract<15:8>(v2050)
  t363 = extract<63:56>(v2054)
  t364 = extract<55:48>(v2054)
  t365 = extract<47:40>(v2054)
  t366 = extract<39:32>(v2054)
  t367 = extract<31:24>(v2054)
  t368 = extract<23:16>(v2054)
  t369 = extract<15:8>(v2054)
  t370 = extract<63:56>(v2058)
  t371 = extract<55:48>(v2058)
  t372 = extract<47:40>(v2058)
  t373 = extract<39:32>(v2058)
  t374 = extract<31:24>(v2058)
  t375 = extract<23:16>(v2058)
  t376 = extract<15:8>(v2058)
  t377 = extract<63:56>(v2056)
  t378 = extract<55:48>(v2056)
  t379 = extract<47:40>(v2056)
  t380 = extract<39:32>(v2056)
  t381 = extract<31:24>(v2056)
  t382 = extract<23:16>(v2056)
  t383 = extract<15:8>(v2056)
  t384 = extract<63:56>(v2051)
  t385 = extract<55:48>(v2051)
  t386 = extract<47:40>(v2051)
  t387 = extract<39:32>(v2051)
  t388 = extract<31:24>(v2051)
  t389 = extract<23:16>(v2051)
  t390 = extract<15:8>(v2051)
  t391 = extract<63:56>(v2053)
  t392 = extract<55:48>(v2053)
  t393 = extract<47:40>(v2053)
  t394 = extract<39:32>(v2053)
  t395 = extract<31:24>(v2053)
  t396 = extract<23:16>(v2053)
  t397 = extract<15:8>(v2053)
  t398 = extract<63:56>(v2055)
  t399 = extract<55:48>(v2055)
  t400 = extract<47:40>(v2055)
  t401 = extract<39:32>(v2055)
  t402 = extract<31:24>(v2055)
  t403 = extract<23:16>(v2055)
  t404 = extract<15:8>(v2055)
  t405 = extract<63:56>(v2057)
  t406 = extract<55:48>(v2057)
  t407 = extract<47:40>(v2057)
  t408 = extract<39:32>(v2057)
  t409 = extract<31:24>(v2057)
  t410 = extract<23:16>(v2057)
  t411 = extract<15:8>(v2057)
  t412 = extract<63:56>(v2403)
  t413 = extract<55:48>(v2403)
  t414 = extract<47:40>(v2403)
  t415 = extract<39:32>(v2403)
  t416 = extract<31:24>(v2403)
  t417 = extract<23:16>(v2403)
  t418 = extract<15:8>(v2403)
  t419 = extract<63:56>(v2059)
  t420 = extract<55:48>(v2059)
  t421 = extract<47:40>(v2059)
  t422 = extract<39:32>(v2059)
  t423 = extract<31:24>(v2059)
  t424 = extract<23:16>(v2059)
  t425 = extract<15:8>(v2059)
  t426 = extract<63:56>(v2049)
  t427 = extract<55:48>(v2049)
  t428 = extract<47:40>(v2049)
  t429 = extract<39:32>(v2049)
  t430 = extract<31:24>(v2049)
  t431 = extract<23:16>(v2049)
  t432 = extract<15:8>(v2049)
  t433 = extract<63:56>(v3197)
  t434 = extract<55:48>(v3197)
  t435 = extract<47:40>(v3197)
  t436 = extract<39:32>(v3197)
  t437 = extract<31:24>(v3197)
  t438 = extract<23:16>(v3197)
  t439 = extract<15:8>(v3197)
  t440 = extract<63:56>(v3126)
  t441 = extract<55:48>(v3126)
  t442 = extract<47:40>(v3126)
  t443 = extract<39:32>(v3126)
  t444 = extract<31:24>(v3126)
  t445 = extract<23:16>(v3126)
  t446 = extract<15:8>(v3126)
  t447 = extract<63:56>(v3186)
  t448 = extract<55:48>(v3186)
  t449 = extract<47:40>(v3186)
  t450 = extract<39:32>(v3186)
  t451 = extract<31:24>(v3186)
  t452 = extract<23:16>(v3186)
  t453 = extract<15:8>(v3186)
  t454 = extract<63:56>(v3317)
  t455 = extract<55:48>(v3317)
  t456 = extract<47:40>(v3317)
  t457 = extract<39:32>(v3317)
  t458 = extract<31:24>(v3317)
  t459 = extract<23:16>(v3317)
  t460 = extract<15:8>(v3317)
  t461 = (v3388 - v3395)
  t462 = (v3723 - v3730)
  t463 = (((v3659 == 1) ? 0x1 : 0x0) & 0x1)
  t464 = zext<?>(v3744)
  t465 = (extract<31:0>(v3742) & v3745)
  t466 = extract<63:56>(v3749)
  t467 = extract<55:48>(v3749)
  t468 = extract<47:40>(v3749)
  t469 = extract<39:32>(v3749)
  t470 = extract<31:24>(v3748)
  t471 = extract<23:16>(v3748)
  t472 = extract<15:8>(v3748)
  t473 = extract<63:56>(v3767)
  t474 = extract<55:48>(v3767)
  t475 = extract<47:40>(v3767)
  t476 = extract<39:32>(v3767)
  t477 = extract<31:24>(v3767)
  t478 = extract<23:16>(v3767)
  t479 = extract<15:8>(v3767)
  t480 = extract<63:56>(v3878)
  t481 = extract<55:48>(v3878)
  t482 = extract<47:40>(v3878)
  t483 = extract<39:32>(v3878)
  t484 = extract<31:24>(v3878)
  t485 = extract<23:16>(v3878)
  t486 = extract<15:8>(v3878)
  t487 = (v4076 - v4083)
  t488 = (((v4014 == 1) ? 0x1 : 0x0) & 0x1)
  t489 = zext<?>(v4144)
  t490 = (extract<31:0>(v4100) & v4145)
  t491 = extract<63:56>(v4149)
  t492 = extract<55:48>(v4149)
  t493 = extract<47:40>(v4149)
  t494 = extract<39:32>(v4149)
  t495 = extract<31:24>(v4148)
  t496 = extract<23:16>(v4148)
  t497 = extract<15:8>(v4148)
  t498 = (v4240 - v4247)
  t499 = ((v4255 == 1) ? 0x1 : 0x0)
  t500 = extract<63:56>(v3667)
  t501 = extract<55:48>(v3667)
  t502 = extract<47:40>(v3667)
  t503 = extract<39:32>(v3667)
  t504 = extract<31:24>(v3667)
  t505 = extract<23:16>(v3667)
  t506 = extract<15:8>(v3667)
  t507 = (v4325 - v4332)
  t508 = extract<31:0>(v4257)
  t509 = (v4430 - v4437)
  t510 = ((v4452 == 1) ? 0x1 : 0x0)
  t511 = extract<31:0>(v4454)
  t512 = extract<63:56>(v4539)
  t513 = extract<55:48>(v4539)
  t514 = extract<47:40>(v4539)
  t515 = extract<39:32>(v4539)
  t516 = extract<31:24>(v4539)
  t517 = extract<23:16>(v4539)
  t518 = extract<15:8>(v4539)
  t519 = extract<63:56>(v4600)
  t520 = extract<55:48>(v4600)
  t521 = extract<47:40>(v4600)
  t522 = extract<39:32>(v4600)
  t523 = extract<31:24>(v4600)
  t524 = extract<23:16>(v4600)
  t525 = extract<15:8>(v4600)
  t526 = extract<63:56>(v4657)
  t527 = extract<55:48>(v4657)
  t528 = extract<47:40>(v4657)
  t529 = extract<39:32>(v4657)
  t530 = extract<31:24>(v4657)
  t531 = extract<23:16>(v4657)
  t532 = extract<15:8>(v4657)
  t533 = extract<63:56>(v4698)
  t534 = extract<55:48>(v4698)
  t535 = extract<47:40>(v4698)
  t536 = extract<39:32>(v4698)
  t537 = extract<31:24>(v4698)
  t538 = extract<23:16>(v4698)
  t539 = extract<15:8>(v4698)
  t540 = (extract<31:0>(v5265) & extract<31:0>(v5210))
  t541 = extract<63:56>(v5268)
  t542 = extract<55:48>(v5268)
  t543 = extract<47:40>(v5268)
  t544 = extract<39:32>(v5268)
  t545 = extract<31:24>(v5267)
  t546 = extract<23:16>(v5267)
  t547 = extract<15:8>(v5267)
  t548 = extract<63:56>(v5517)
  t549 = extract<55:48>(v5517)
  t550 = extract<47:40>(v5517)
  t551 = extract<39:32>(v5517)
  t552 = extract<31:24>(v5517)
  t553 = extract<23:16>(v5517)
  t554 = extract<15:8>(v5517)
  t555 = extract<63:56>(v5635)
  t556 = extract<55:48>(v5635)
  t557 = extract<47:40>(v5635)
  t558 = extract<39:32>(v5635)
  t559 = extract<31:24>(v5635)
  t560 = extract<23:16>(v5635)
  t561 = extract<15:8>(v5635)
  t562 = (extract<31:0>(v5775) & 0xd80e808)
  t563 = (v5759 - v5752)
  t564 = (extract<31:0>(v5807) | v5782)
  t565 = (v5752 - v5745)
  t566 = (extract<31:0>(v5768) + zext<?>(v5819))
  t567 = (v5825 - v5809)
  t568 = (v5849 + 0x6c07404)
  t569 = extract<63:56>(v6039)
  t570 = extract<55:48>(v6039)
  t571 = extract<47:40>(v6039)
  t572 = extract<39:32>(v6039)
  t573 = extract<31:24>(v6039)
  t574 = extract<23:16>(v6039)
  t575 = extract<15:8>(v6039)
  t576 = extract<63:56>(v6029)
  t577 = extract<55:48>(v6029)
  t578 = extract<47:40>(v6029)
  t579 = extract<39:32>(v6029)
  t580 = extract<31:24>(v6029)
  t581 = extract<23:16>(v6029)
  t582 = extract<15:8>(v6029)
  t583 = extract<63:56>(v6063)
  t584 = extract<55:48>(v6063)
  t585 = extract<47:40>(v6063)
  t586 = extract<39:32>(v6063)
  t587 = extract<31:24>(v6063)
  t588 = extract<23:16>(v6063)
  t589 = extract<15:8>(v6063)
  t590 = extract<63:56>(v6166)
  t591 = extract<55:48>(v6166)
  t592 = extract<47:40>(v6166)
  t593 = extract<39:32>(v6166)
  t594 = extract<31:24>(v6166)
  t595 = extract<23:16>(v6166)
  t596 = extract<15:8>(v6166)
  t597 = (0x1 | v4148)
  t598 = (v3748 | v6280)
  t599 = extract<63:56>(v6328)
  t600 = extract<55:48>(v6328)
  t601 = extract<47:40>(v6328)
  t602 = extract<39:32>(v6328)
  t603 = extract<31:24>(v6328)
  t604 = extract<23:16>(v6328)
  t605 = extract<15:8>(v6328)
  t606 = extract<63:56>(v6320)
  t607 = extract<55:48>(v6320)
  t608 = extract<47:40>(v6320)
  t609 = extract<39:32>(v6320)
  t610 = extract<31:24>(v6320)
  t611 = extract<23:16>(v6320)
  t612 = extract<15:8>(v6320)
  t613 = extract<63:56>(v6382)
  t614 = extract<55:48>(v6382)
  t615 = extract<47:40>(v6382)
  t616 = extract<39:32>(v6382)
  t617 = extract<31:24>(v6382)
  t618 = extract<23:16>(v6382)
  t619 = extract<15:8>(v6382)
  t620 = extract<63:56>(v6655)
  t621 = extract<55:48>(v6655)
  t622 = extract<47:40>(v6655)
  t623 = extract<39:32>(v6655)
  t624 = extract<31:24>(v6655)
  t625 = extract<23:16>(v6655)
  t626 = extract<15:8>(v6655)
  t627 = concat(v6337, v6338, v6339, v6340, v6341, v6342, v6343, v6344, v6348, v6349, v6350, v6351, v6352, v6353, v6354, v6355)
  t628 = extract<63:56>(v6868)
  t629 = extract<55:48>(v6868)
  t630 = extract<47:40>(v6868)
  t631 = extract<39:32>(v6868)
  t632 = extract<31:24>(v6868)
  t633 = extract<23:16>(v6868)
  t634 = extract<15:8>(v6868)
  t635 = extract<63:56>(v6874)
  t636 = extract<55:48>(v6874)
  t637 = extract<47:40>(v6874)
  t638 = extract<39:32>(v6874)
  t639 = extract<31:24>(v6874)
  t640 = extract<23:16>(v6874)
  t641 = extract<15:8>(v6874)
  t642 = extract<63:56>(v6878)
  t643 = extract<55:48>(v6878)
  t644 = extract<47:40>(v6878)
  t645 = extract<39:32>(v6878)
  t646 = extract<31:24>(v6878)
  t647 = extract<23:16>(v6878)
  t648 = extract<15:8>(v6878)
  t649 = extract<63:56>(v6880)
  t650 = extract<55:48>(v6880)
  t651 = extract<47:40>(v6880)
  t652 = extract<39:32>(v6880)
  t653 = extract<31:24>(v6880)
  t654 = extract<23:16>(v6880)
  t655 = extract<15:8>(v6880)
  t656 = extract<63:56>(v6888)
  t657 = extract<55:48>(v6888)
  t658 = extract<47:40>(v6888)
  t659 = extract<39:32>(v6888)
  t660 = extract<31:24>(v6888)
  t661 = extract<23:16>(v6888)
  t662 = extract<15:8>(v6888)
  t663 = extract<63:56>(v6900)
  t664 = extract<55:48>(v6900)
  t665 = extract<47:40>(v6900)
  t666 = extract<39:32>(v6900)
  t667 = extract<31:24>(v6900)
  t668 = extract<23:16>(v6900)
  t669 = extract<15:8>(v6900)
  t670 = extract<63:56>(v7169)
  t671 = extract<55:48>(v7169)
  t672 = extract<47:40>(v7169)
  t673 = extract<39:32>(v7169)
  t674 = extract<31:24>(v7169)
  t675 = extract<23:16>(v7169)
  t676 = extract<15:8>(v7169)
  t677 = extract<63:56>(v7216)
  t678 = extract<55:48>(v7216)
  t679 = extract<47:40>(v7216)
  t680 = extract<39:32>(v7216)
  t681 = extract<31:24>(v7216)
  t682 = extract<23:16>(v7216)
  t683 = extract<15:8>(v7216)
  t684 = extract<63:56>(v6918)
  t685 = extract<55:48>(v6918)
  t686 = extract<47:40>(v6918)
  t687 = extract<39:32>(v6918)
  t688 = extract<31:24>(v6918)
  t689 = extract<23:16>(v6918)
  t690 = extract<15:8>(v6918)
  t691 = extract<63:56>(v6898)
  t692 = extract<55:48>(v6898)
  t693 = extract<47:40>(v6898)
  t694 = extract<39:32>(v6898)
  t695 = extract<31:24>(v6898)
  t696 = extract<23:16>(v6898)
  t697 = extract<15:8>(v6898)
  t698 = extract<63:56>(v7294)
  t699 = extract<55:48>(v7294)
  t700 = extract<47:40>(v7294)
  t701 = extract<39:32>(v7294)
  t702 = extract<31:24>(v7294)
  t703 = extract<23:16>(v7294)
  t704 = extract<15:8>(v7294)
  t705 = extract<63:56>(v6902)
  t706 = extract<55:48>(v6902)
  t707 = extract<47:40>(v6902)
  t708 = extract<39:32>(v6902)
  t709 = extract<31:24>(v6902)
  t710 = extract<23:16>(v6902)
  t711 = extract<15:8>(v6902)
  t712 = extract<63:56>(v6904)
  t713 = extract<55:48>(v6904)
  t714 = extract<47:40>(v6904)
  t715 = extract<39:32>(v6904)
  t716 = extract<31:24>(v6904)
  t717 = extract<23:16>(v6904)
  t718 = extract<15:8>(v6904)
  t719 = extract<63:56>(v6910)
  t720 = extract<55:48>(v6910)
  t721 = extract<47:40>(v6910)
  t722 = extract<39:32>(v6910)
  t723 = extract<31:24>(v6910)
  t724 = extract<23:16>(v6910)
  t725 = extract<15:8>(v6910)
  t726 = extract<63:56>(v7291)
  t727 = extract<55:48>(v7291)
  t728 = extract<47:40>(v7291)
  t729 = extract<39:32>(v7291)
  t730 = extract<31:24>(v7291)
  t731 = extract<23:16>(v7291)
  t732 = extract<15:8>(v7291)
  t733 = extract<63:56>(v6920)
  t734 = extract<55:48>(v6920)
  t735 = extract<47:40>(v6920)
  t736 = extract<39:32>(v6920)
  t737 = extract<31:24>(v6920)
  t738 = extract<23:16>(v6920)
  t739 = extract<15:8>(v6920)
  t740 = extract<63:56>(v6925)
  t741 = extract<55:48>(v6925)
  t742 = extract<47:40>(v6925)
  t743 = extract<39:32>(v6925)
  t744 = extract<31:24>(v6925)
  t745 = extract<23:16>(v6925)
  t746 = extract<15:8>(v6925)
  t747 = concat(v6982, v6983, v6984, v6985, v6986, v6987, v6988, v6989, v6963, v6964, v6965, v6966, v6967, v6968, v6969, v6970)
  t748 = concat(v7012, v7013, v7014, v7015, v7016, v7017, v7018, v7019, v6993, v6994, v6995, v6996, v6997, v6998, v6999, v7000)
  t749 = concat(v7053, v7054, v7055, v7056, v7057, v7058, v7059, v7060, v7042, v7043, v7044, v7045, v7046, v7047, v7048, v7049)
  t750 = concat(v7159, v7160, v7161, v7162, v7163, v7164, v7165, v7166, v7121, v7122, v7123, v7124, v7125, v7126, v7127, v7128)
  t751 = concat(v7349, v7350, v7351, v7352, v7353, v7354, v7355, v7356, v7338, v7339, v7340, v7341, v7342, v7343, v7344, v7345)
  t752 = concat(v7371, v7372, v7373, v7374, v7375, v7376, v7377, v7378, v7360, v7361, v7362, v7363, v7364, v7365, v7366, v7367)
  t753 = concat(v7412, v7413, v7414, v7415, v7416, v7417, v7418, v7419, v7393, v7394, v7395, v7396, v7397, v7398, v7399, v7400)
  t754 = concat(v7472, v7473, v7474, v7475, v7476, v7477, v7478, v7479, v7453, v7454, v7455, v7456, v7457, v7458, v7459, v7460)
  t755 = concat(v7502, v7503, v7504, v7505, v7506, v7507, v7508, v7509, v7483, v7484, v7485, v7486, v7487, v7488, v7489, v7490)
  t756 = concat(v7513, v7514, v7515, v7516, v7517, v7518, v7519, v7520, v7494, v7495, v7496, v7497, v7498, v7499, v7500, v7501)
  t757 = extract<63:56>(v8638)
  t758 = extract<55:48>(v8638)
  t759 = extract<47:40>(v8638)
  t760 = extract<39:32>(v8638)
  t761 = extract<31:24>(v8638)
  t762 = extract<23:16>(v8638)
  t763 = extract<15:8>(v8638)
  t764 = concat(v8506, v8507, v8508, v8509, v8510, v8511, v8512, v8513, v8459, v8460, v8461, v8462, v8463, v8464, v8465, v8466)
  t765 = extract<63:56>(v8756)
  t766 = extract<55:48>(v8756)
  t767 = extract<47:40>(v8756)
  t768 = extract<39:32>(v8756)
  t769 = extract<31:24>(v8756)
  t770 = extract<23:16>(v8756)
  t771 = extract<15:8>(v8756)
  t772 = extract<63:56>(v8788)
  t773 = extract<55:48>(v8788)
  t774 = extract<47:40>(v8788)
  t775 = extract<39:32>(v8788)
  t776 = extract<31:24>(v8788)
  t777 = extract<23:16>(v8788)
  t778 = extract<15:8>(v8788)
  t779 = extract<63:56>(v8786)
  t780 = extract<55:48>(v8786)
  t781 = extract<47:40>(v8786)
  t782 = extract<39:32>(v8786)
  t783 = extract<31:24>(v8786)
  t784 = extract<23:16>(v8786)
  t785 = extract<15:8>(v8786)
  t786 = extract<7:0>(v8953)
  t787 = (0x2 * extract<7:0>(v8953))
  t788 = (0x3 * extract<7:0>(v8953))
  t789 = (0x4 * extract<7:0>(v8953))
  t790 = (0x5 * extract<7:0>(v8953))
  t791 = (0x6 * extract<7:0>(v8953))
  t792 = (0x7 * extract<7:0>(v8953))
  t793 = (0x8 * extract<7:0>(v8953))
  t794 = (0x9 * extract<7:0>(v8953))
  t795 = (0xa * extract<7:0>(v8953))
  t796 = (0xb * extract<7:0>(v8953))
  t797 = (0xc * extract<7:0>(v8953))
  t798 = (0xd * extract<7:0>(v8953))
  t799 = (0xe * extract<7:0>(v8953))
  t800 = (0xf * extract<7:0>(v8953))
  t801 = (0x10 * extract<7:0>(v8953))
  t802 = (0x11 * extract<7:0>(v8953))
  t803 = (0x12 * extract<7:0>(v8953))
  t804 = (0x13 * extract<7:0>(v8953))
  t805 = (0x14 * extract<7:0>(v8953))
  t806 = (0x15 * extract<7:0>(v8953))
  t807 = (0x16 * extract<7:0>(v8953))
  t808 = (0x17 * extract<7:0>(v8953))
  t809 = (0x18 * extract<7:0>(v8953))
  t810 = (0x19 * extract<7:0>(v8953))
  t811 = (0x1a * extract<7:0>(v8953))
  t812 = (0x1b * extract<7:0>(v8953))
  t813 = (0x1c * extract<7:0>(v8953))
  t814 = (0x1d * extract<7:0>(v8953))
  t815 = (0x1e * extract<7:0>(v8953))
  t816 = (0x1f * extract<7:0>(v8953))
  t817 = (0x20 * extract<7:0>(v8953))
  t818 = (0x21 * extract<7:0>(v8953))
  t819 = (0x22 * extract<7:0>(v8953))
  t820 = (0x23 * extract<7:0>(v8953))
  t821 = (0x24 * extract<7:0>(v8953))
  t822 = (0x25 * extract<7:0>(v8953))
  t823 = (0x26 * extract<7:0>(v8953))
  t824 = (0x27 * extract<7:0>(v8953))
  t825 = (0x28 * extract<7:0>(v8953))
  t826 = (0x29 * extract<7:0>(v8953))
  t827 = (0x2a * extract<7:0>(v8953))
  t828 = (0x2b * extract<7:0>(v8953))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428d7137: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14242e398: mov rbp, rsp
    rbp = v2770;

    // 0x14242e3a2: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14242e3aa: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14242e3bf: mov r8, rax
    r8 = v2798;

    // 0x14242e405: imul rcx, rsi
    rcx = v2890;

    // 0x14242e482: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14242e491: mov rdx, rcx
    rdx = v3069;

    // 0x14242e494: mov rdi, rcx
    rdi = v3069;

    // 0x14242e497: xor rdx, rax
    rdx = t1;

    // 0x14242e49a: imul rdx, rax
    rdx = t2;

    // 0x14242e49e: mov rcx, rdx
    rcx = v3084;

    // 0x14242e4a1: shr rcx, 0x3c
    rcx = t3;

    // 0x14242e4a5: mov rsi, rdx
    rsi = v3084;

    // 0x14242e4a8: shr rsi, 0x20
    rsi = t4;

    // 0x14242e4ac: shr rsi, cl
    rsi = t5;

    // 0x14242e4af: xor rsi, rdx
    rsi = t6;

    // 0x14242e4b2: mov r9, rsi
    r9 = v3113;

    // 0x14242e4bf: mov rsi, rdi
    rsi = v3075;

    // 0x14242e4c2: mov r8, rdi
    r8 = v3075;

    // 0x14242e4c5: xor rsi, rdx
    rsi = t7;

    // 0x14242e4c8: imul rsi, rdx
    rsi = t8;

    // 0x14242e4cc: mov rcx, rsi
    rcx = v3135;

    // 0x14242e4cf: shr rcx, 0x3c
    rcx = t9;

    // 0x14242e4d3: mov rdi, rsi
    rdi = v3135;

    // 0x14242e4d6: shr rdi, 0x20
    rdi = t10;

    // 0x14242e4da: shr rdi, cl
    rdi = t11;

    // 0x14242e4dd: imul r9, rax
    r9 = t12;

    // 0x14242e4e1: xor rdi, rsi
    rdi = t13;

    // 0x14242e4e4: imul rdi, rdx
    rdi = t14;

    // 0x14242e4e8: xor rdi, r9
    rdi = t15;

    // 0x14242e4eb: mov r10, r9
    r10 = v3164;

    // 0x14242e4fa: xor rax, rdi
    rax = t16;

    // 0x14242e504: setne cl
    rcx = t17;

    // 0x14242e51c: mov rsi, r8
    rsi = v3126;

    // 0x14242e51f: xor rsi, rdx
    rsi = t18;

    // 0x14242e522: imul rsi, rdx
    rsi = t19;

    // 0x14242e526: mov rcx, rsi
    rcx = v3250;

    // 0x14242e529: shr rcx, 0x3c
    rcx = t20;

    // 0x14242e52d: mov r9, rsi
    r9 = v3250;

    // 0x14242e530: shr r9, 0x20
    r9 = t21;

    // 0x14242e534: shr r9, cl
    r9 = t22;

    // 0x14242e537: xor r9, rsi
    r9 = t23;

    // 0x14242e53a: imul r9, rdx
    r9 = t24;

    // 0x14242e53e: xor r9, r10
    r9 = t25;

    // 0x14242e555: xor rcx, r9
    rcx = t26;

    // 0x14242e55f: setne r14b
    r14 = t27;

    // 0x14242e56d: mov rsi, r8
    rsi = v3126;

    // 0x14242e570: xor rsi, rdx
    rsi = t28;

    // 0x14242e573: imul rsi, rdx
    rsi = t29;

    // 0x14242e577: mov rcx, rsi
    rcx = v3348;

    // 0x14242e57a: shr rcx, 0x3c
    rcx = t30;

    // 0x14242e57e: mov r9, rsi
    r9 = v3348;

    // 0x14242e581: shr r9, 0x20
    r9 = t31;

    // 0x14242e585: shr r9, cl
    r9 = t32;

    // 0x14242e588: xor r9, rsi
    r9 = t33;

    // 0x14242e58b: imul r9, rdx
    r9 = t34;

    // 0x14242e58f: xor r9, r10
    r9 = t35;

    // 0x14242e5a3: sete al
    rax = t36;

    // 0x14242e5aa: setne dl
    rdx = t37;

    // 0x14242e5b1: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14242e5c3: mov rsi, rax
    rsi = v3445;

    // 0x14242e5c6: xor rsi, rdx
    rsi = t38;

    // 0x14242e5c9: imul rsi, rdx
    rsi = t39;

    // 0x14242e5cd: mov rcx, rsi
    rcx = v3458;

    // 0x14242e5d0: shr rcx, 0x3c
    rcx = t40;

    // 0x14242e5d4: mov r9, rsi
    r9 = v3458;

    // 0x14242e5d7: shr r9, 0x20
    r9 = t41;

    // 0x14242e5db: shr r9, cl
    r9 = t42;

    // 0x14242e5e8: mov rbx, rax
    rbx = v3445;

    // 0x14242e5eb: xor rbx, r11
    rbx = t43;

    // 0x14242e5ee: imul rbx, r11
    rbx = t44;

    // 0x14242e5f2: mov rcx, rbx
    rcx = v3498;

    // 0x14242e5f5: shr rcx, 0x3c
    rcx = t45;

    // 0x14242e5f9: mov r15, rbx
    r15 = v3498;

    // 0x14242e5fc: shr r15, 0x20
    r15 = t46;

    // 0x14242e600: shr r15, cl
    r15 = t47;

    // 0x14242e603: xor r9, rsi
    r9 = t48;

    // 0x14242e606: imul r9, rdx
    r9 = t49;

    // 0x14242e60a: xor r15, rbx
    r15 = t50;

    // 0x14242e60d: imul r15, r11
    r15 = t51;

    // 0x14242e611: xor r15, r9
    r15 = t52;

    // 0x14242e61e: xor rdx, r15
    rdx = t53;

    // 0x14242e62b: mov r11, rax
    r11 = v3445;

    // 0x14242e62e: xor r11, rsi
    r11 = t54;

    // 0x14242e631: imul r11, rsi
    r11 = t55;

    // 0x14242e635: mov rcx, r11
    rcx = v3576;

    // 0x14242e638: shr rcx, 0x3c
    rcx = t56;

    // 0x14242e63c: mov rbx, r11
    rbx = v3576;

    // 0x14242e63f: shr rbx, 0x20
    rbx = t57;

    // 0x14242e643: shr rbx, cl
    rbx = t58;

    // 0x14242e646: xor rbx, r11
    rbx = t59;

    // 0x14242e649: imul rbx, rsi
    rbx = t60;

    // 0x14242e64d: xor rbx, r9
    rbx = t61;

    // 0x14242e65a: xor rcx, rbx
    rcx = t62;

    // 0x14242e660: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2824;

    // 0x14242e66a: or rcx, rdx
    rcx = t63;

    // 0x14242e66d: sete dl
    rdx = t64;

    // 0x14242e67a: mov r11, rax
    r11 = v3445;

    // 0x14242e67d: mov r8, rax
    r8 = v3445;

    // 0x14242e680: xor r11, rsi
    r11 = t65;

    // 0x14242e683: imul r11, rsi
    r11 = t66;

    // 0x14242e687: mov rcx, r11
    rcx = v3676;

    // 0x14242e68a: shr rcx, 0x3c
    rcx = t67;

    // 0x14242e68e: mov rbx, r11
    rbx = v3676;

    // 0x14242e691: shr rbx, 0x20
    rbx = t68;

    // 0x14242e695: shr rbx, cl
    rbx = t69;

    // 0x14242e698: xor rbx, r11
    rbx = t70;

    // 0x14242e69b: imul rbx, rsi
    rbx = t71;

    // 0x14242e69f: and dl, dil
    rdx = t72;

    // 0x14242e6a2: xor rbx, r9
    rbx = t73;

    // 0x14242e6b7: sete al
    rax = t74;

    // 0x14242e6ba: movzx ecx, dl
    rcx = t75;

    // 0x14242e6bd: and eax, ecx
    rax = t76;

    // 0x14242e6c3: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14242e6d5: mov r11, rax
    r11 = v3767;

    // 0x14242e6d8: xor r11, rsi
    r11 = t77;

    // 0x14242e6db: imul r11, rsi
    r11 = t78;

    // 0x14242e6df: mov rcx, r11
    rcx = v3780;

    // 0x14242e6e2: shr rcx, 0x3c
    rcx = t79;

    // 0x14242e6e6: mov rdx, r11
    rdx = v3780;

    // 0x14242e6e9: shr rdx, 0x20
    rdx = t80;

    // 0x14242e6ed: shr rdx, cl
    rdx = t81;

    // 0x14242e6fa: mov rbx, rax
    rbx = v3767;

    // 0x14242e6fd: xor rbx, r15
    rbx = t82;

    // 0x14242e700: imul rbx, r15
    rbx = t83;

    // 0x14242e704: mov rcx, rbx
    rcx = v3820;

    // 0x14242e707: shr rcx, 0x3c
    rcx = t84;

    // 0x14242e712: mov r12, rbx
    r12 = v3820;

    // 0x14242e715: shr r12, 0x20
    r12 = t85;

    // 0x14242e719: shr r12, cl
    r12 = t86;

    // 0x14242e71c: xor rdx, r11
    rdx = t87;

    // 0x14242e71f: imul rdx, rsi
    rdx = t88;

    // 0x14242e723: xor r12, rbx
    r12 = t89;

    // 0x14242e726: imul r12, r15
    r12 = t90;

    // 0x14242e72a: xor rdx, r12
    rdx = t91;

    // 0x14242e737: xor rsi, rdx
    rsi = t92;

    // 0x14242e744: mov r11, rax
    r11 = v3767;

    // 0x14242e74b: xor r11, rdx
    r11 = t93;

    // 0x14242e74e: imul r11, rdx
    r11 = t94;

    // 0x14242e752: mov rcx, r11
    rcx = v3920;

    // 0x14242e755: shr rcx, 0x3c
    rcx = t95;

    // 0x14242e759: mov rbx, r11
    rbx = v3920;

    // 0x14242e75c: shr rbx, 0x20
    rbx = t96;

    // 0x14242e760: shr rbx, cl
    rbx = t97;

    // 0x14242e763: xor rbx, r11
    rbx = t98;

    // 0x14242e766: imul rbx, rdx
    rbx = t99;

    // 0x14242e76a: xor rbx, r12
    rbx = t100;

    // 0x14242e77e: xor rcx, rbx
    rcx = t101;

    // 0x14242e788: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3026;

    // 0x14242e78f: or rcx, rsi
    rcx = t102;

    // 0x14242e792: sete dl
    rdx = t103;

    // 0x14242e79f: mov rbx, rax
    rbx = v3767;

    // 0x14242e7a2: xor rbx, rsi
    rbx = t104;

    // 0x14242e7a5: imul rbx, rsi
    rbx = t105;

    // 0x14242e7a9: mov rcx, rbx
    rcx = v4029;

    // 0x14242e7ac: shr rcx, 0x3c
    rcx = t106;

    // 0x14242e7b0: mov r15, rbx
    r15 = v4029;

    // 0x14242e7b3: shr r15, 0x20
    r15 = t107;

    // 0x14242e7b7: shr r15, cl
    r15 = t108;

    // 0x14242e7ba: xor r15, rbx
    r15 = t109;

    // 0x14242e7bd: imul r15, rsi
    r15 = t110;

    // 0x14242e7c1: and dl, dil
    rdx = t111;

    // 0x14242e7c4: xor r15, r12
    r15 = t112;

    // 0x14242e7d7: sete r10b
    r10 = t113;

    // 0x14242e7e5: mov rax, r8
    rax = v3667;

    // 0x14242e7e8: mov rbx, r8
    rbx = v3667;

    // 0x14242e7eb: xor rbx, rsi
    rbx = t114;

    // 0x14242e7ee: imul rbx, rsi
    rbx = t115;

    // 0x14242e7f2: mov rcx, rbx
    rcx = v4115;

    // 0x14242e7f5: shr rcx, 0x3c
    rcx = t116;

    // 0x14242e7f9: mov r15, rbx
    r15 = v4115;

    // 0x14242e7fc: shr r15, 0x20
    r15 = t117;

    // 0x14242e800: shr r15, cl
    r15 = t118;

    // 0x14242e803: movzx ecx, dl
    rcx = t119;

    // 0x14242e806: and r10d, ecx
    r10 = t120;

    // 0x14242e810: xor r15, rbx
    r15 = t121;

    // 0x14242e813: imul r15, rsi
    r15 = t122;

    // 0x14242e821: mov rsi, r8
    rsi = v3667;

    // 0x14242e824: xor rsi, rdx
    rsi = t123;

    // 0x14242e827: imul rsi, rdx
    rsi = t124;

    // 0x14242e82b: mov rcx, rsi
    rcx = v4189;

    // 0x14242e82e: shr rcx, 0x3c
    rcx = t125;

    // 0x14242e832: mov rbx, rsi
    rbx = v4189;

    // 0x14242e835: shr rbx, 0x20
    rbx = t126;

    // 0x14242e839: shr rbx, cl
    rbx = t127;

    // 0x14242e83c: xor rbx, rsi
    rbx = t128;

    // 0x14242e83f: imul rbx, rdx
    rbx = t129;

    // 0x14242e846: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3056;

    // 0x14242e84d: xor rbx, r15
    rbx = t130;

    // 0x14242e85d: sete r12b
    r12 = t131;

    // 0x14242e86f: mov r13, r8
    r13 = v3667;

    // 0x14242e876: xor r13, rsi
    r13 = t132;

    // 0x14242e879: imul r13, rsi
    r13 = t133;

    // 0x14242e87d: mov rcx, r13
    rcx = v4285;

    // 0x14242e880: shr rcx, 0x3c
    rcx = t134;

    // 0x14242e884: mov rbx, r13
    rbx = v4285;

    // 0x14242e887: shr rbx, 0x20
    rbx = t135;

    // 0x14242e88b: shr rbx, cl
    rbx = t136;

    // 0x14242e88e: xor rbx, r13
    rbx = t137;

    // 0x14242e891: imul rbx, rsi
    rbx = t138;

    // 0x14242e895: xor rbx, r15
    rbx = t139;

    // 0x14242e8a7: sete sil
    rsi = t140;

    // 0x14242e8ab: mov r8, rsi
    r8 = v4349;

    // 0x14242e8bf: xor rax, rsi
    rax = t141;

    // 0x14242e8c2: imul rax, rsi
    rax = t142;

    // 0x14242e8c6: mov rcx, rax
    rcx = v4373;

    // 0x14242e8c9: shr rcx, 0x3c
    rcx = t143;

    // 0x14242e8cd: mov r13, rax
    r13 = v4373;

    // 0x14242e8d0: shr r13, 0x20
    r13 = t144;

    // 0x14242e8d4: shr r13, cl
    r13 = t145;

    // 0x14242e8d7: xor r13, rax
    r13 = t146;

    // 0x14242e8da: imul r13, rsi
    r13 = t147;

    // 0x14242e8de: mov ecx, r12d
    rcx = t148;

    // 0x14242e8e1: and cl, r8b
    rcx = t149;

    // 0x14242e8e4: and cl, dl
    rcx = t150;

    // 0x14242e8e6: xor r13, r15
    r13 = t151;

    // 0x14242e8f8: sete al
    rax = t152;

    // 0x14242e901: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3215;

    // 0x14242e905: or rsi, qword ptr [rbp - 0x18]
    rsi = t153;

    // 0x14242e909: or r14, rsi
    r14 = t154;

    // 0x14242e925: or rdx, rax
    rdx = v4499;

    // 0x14242e92c: or rdx, r10
    rdx = t155;

    // 0x14242e936: or r14, rcx
    r14 = v4472;

    // 0x14242e939: or r14, rdx
    r14 = t156;

    // 0x14242e93c: or r14, qword ptr [rbp - 0x70]
    r14 = t157;

    // 0x14242e94a: imul rax, r14
    rax = t158;

    // 0x14242e958: add rcx, rax
    rcx = t159;

    // 0x14242e96b: mov rax, qword ptr [rbp - 0x98]
    rax = v2673;

    // 0x14242e972: imul rcx, qword ptr [rax + 0x48]
    rcx = t160;

    // 0x14242e988: mov r13, qword ptr [rbp - 0xa0]
    r13 = v2792;

    // 0x14242e993: add rcx, qword ptr [rax + 0xf0]
    rcx = v4619;

    // 0x14242e9a4: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x14242e9ae: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x14242e9b9: mov r8, qword ptr [rax + 0xc0]
    r8 = v2390;

    // 0x14242e9dc: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x14242e9ea: mov r12, qword ptr [rbp - 0x38]
    r12 = v2923;

    // 0x14242e9ee: mov rax, qword ptr [rbp - 0x40]
    rax = v2898;

    // 0x14242ea01: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2794;

    // 0x14242ea08: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2850;

    // 0x14242ea0f: mov rcx, r14
    rcx = v4745;

    // 0x14242ea22: mov r10, qword ptr [rbp - 0x60]
    r10 = v2824;

    // 0x14242ea26: imul rdx, r10
    rdx = v4759;

    // 0x14242ea70: mov rax, r14
    rax = v4745;

    // 0x14242ea83: imul rcx, r10
    rcx = v4864;

    // 0x14242eabe: mov rax, r14
    rax = v4745;

    // 0x14242ead1: mov rax, rcx
    rax = v4951;

    // 0x14242ead4: imul rax, r10
    rax = v4959;

    // 0x14242eae5: mov r10, rbx
    r10 = v4736;

    // 0x14242eb04: mov r14, qword ptr [rbp - 0x58]
    r14 = v3026;

    // 0x14242eb08: imul rbx, r14
    rbx = v4994;

    // 0x14242eb17: add r11, rcx
    r11 = v5040;

    // 0x14242eb3e: imul rax, r14
    rax = v5095;

    // 0x14242eb53: mov r8, qword ptr [rbp - 0x118]
    r8 = v3126;

    // 0x14242eb5a: xor r8, rax
    r8 = t161;

    // 0x14242eb5d: imul r8, rax
    r8 = t162;

    // 0x14242eb61: mov rcx, r8
    rcx = v5137;

    // 0x14242eb64: shr rcx, 0x3c
    rcx = t163;

    // 0x14242eb68: mov r14, r8
    r14 = v5137;

    // 0x14242eb6b: shr r14, 0x20
    r14 = t164;

    // 0x14242eb6f: shr r14, cl
    r14 = t165;

    // 0x14242eb72: xor r14, r8
    r14 = t166;

    // 0x14242eb75: imul r14, rax
    r14 = t167;

    // 0x14242eb79: xor r14, qword ptr [rbp - 0x110]
    r14 = t168;

    // 0x14242eb8a: add r10, r14
    r10 = t169;

    // 0x14242eb8f: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3317;

    // 0x14242eb96: or rcx, qword ptr [rbp - 0x138]
    rcx = t170;

    // 0x14242eb9d: sete al
    rax = t171;

    // 0x14242ebaa: mov r13, qword ptr [rbp - 0x10]
    r13 = v3667;

    // 0x14242ebae: xor r13, rbx
    r13 = t172;

    // 0x14242ebb1: imul r13, rbx
    r13 = t173;

    // 0x14242ebb5: mov rcx, r13
    rcx = v5223;

    // 0x14242ebb8: shr rcx, 0x3c
    rcx = t174;

    // 0x14242ebbc: mov r8, r13
    r8 = v5223;

    // 0x14242ebbf: shr r8, 0x20
    r8 = t175;

    // 0x14242ebc3: shr r8, cl
    r8 = t176;

    // 0x14242ebd4: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3419;

    // 0x14242ebd8: and ecx, eax
    rcx = t177;

    // 0x14242ebde: xor r8, r13
    r8 = t178;

    // 0x14242ebe1: imul r8, rbx
    r8 = t179;

    // 0x14242ebe5: xor r8, r9
    r8 = t180;

    // 0x14242ebe8: imul r10, rcx
    r10 = t181;

    // 0x14242ebf6: sub rcx, r10
    rcx = t182;

    // 0x14242ebf9: mov r13, qword ptr [rbp - 0x78]
    r13 = v3636;

    // 0x14242ebfd: imul rcx, r13
    rcx = v5310;

    // 0x14242ec01: add rcx, r10
    rcx = t183;

    // 0x14242ec04: mov rdx, r8
    rdx = v5297;

    // 0x14242ec07: sub rdx, rcx
    rdx = t184;

    // 0x14242ec14: add rax, rdx
    rax = t185;

    // 0x14242ec17: mov r12, qword ptr [rbp - 0x70]
    r12 = v3749;

    // 0x14242ec1b: imul rax, r12
    rax = t186;

    // 0x14242ec1f: add rax, rcx
    rax = t187;

    // 0x14242ec2c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3767;

    // 0x14242ec30: xor rsi, rdx
    rsi = t188;

    // 0x14242ec33: imul rsi, rdx
    rsi = t189;

    // 0x14242ec37: mov rcx, rsi
    rcx = v5377;

    // 0x14242ec3a: shr rcx, 0x3c
    rcx = t190;

    // 0x14242ec3e: mov r9, rsi
    r9 = v5377;

    // 0x14242ec41: shr r9, 0x20
    r9 = t191;

    // 0x14242ec45: shr r9, cl
    r9 = t192;

    // 0x14242ec48: xor r9, rsi
    r9 = t193;

    // 0x14242ec4b: imul r9, rdx
    r9 = t194;

    // 0x14242ec4f: xor r9, qword ptr [rbp - 0xd0]
    r9 = t195;

    // 0x14242ec60: sub rdx, rax
    rdx = t196;

    // 0x14242ec63: imul rdx, qword ptr [rbp - 0x20]
    rdx = v5426;

    // 0x14242ec68: mov rsi, r9
    rsi = v5417;

    // 0x14242ec6b: sub rsi, rax
    rsi = t197;

    // 0x14242ec6e: sub rsi, rdx
    rsi = t198;

    // 0x14242ec7b: mov r10, qword ptr [rbp - 0x10]
    r10 = v3667;

    // 0x14242ec7f: xor r10, rdi
    r10 = t199;

    // 0x14242ec82: imul r10, rdi
    r10 = t200;

    // 0x14242ec86: mov rcx, r10
    rcx = v5467;

    // 0x14242ec89: shr rcx, 0x3c
    rcx = t201;

    // 0x14242ec8d: mov rbx, r10
    rbx = v5467;

    // 0x14242ec90: shr rbx, 0x20
    rbx = t202;

    // 0x14242ec94: shr rbx, cl
    rbx = t203;

    // 0x14242eca1: add rcx, rsi
    rcx = t204;

    // 0x14242eca4: xor rbx, r10
    rbx = t205;

    // 0x14242eca7: imul rbx, rdi
    rbx = t206;

    // 0x14242ecab: xor rbx, r15
    rbx = t207;

    // 0x14242ecb2: imul rcx, qword ptr [rbp - 0x90]
    rcx = t208;

    // 0x14242ecba: lea rsi, [rdx + rcx]
    rsi = t209;

    // 0x14242ecbe: add rsi, rax
    rsi = t210;

    // 0x14242ecc1: sub rbx, rax
    rbx = t211;

    // 0x14242ecc4: sub rbx, rdx
    rbx = t212;

    // 0x14242ecc7: sub rbx, rcx
    rbx = t213;

    // 0x14242ecd4: sub rax, rsi
    rax = t214;

    // 0x14242ecdc: sub rbx, rax
    rbx = v5565;

    // 0x14242ece9: add rdx, rbx
    rdx = t215;

    // 0x14242ecec: add rsi, qword ptr [rbp - 0xa8]
    rsi = t216;

    // 0x14242ecf3: add rsi, rax
    rsi = v5605;

    // 0x14242ed00: add rax, rsi
    rax = t217;

    // 0x14242ed08: add rax, rdx
    rax = v5623;

    // 0x14242ed19: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4657;

    // 0x14242ed20: lea rbx, [rdi + rcx]
    rbx = t218;

    // 0x14242ed24: imul rbx, qword ptr [rbp - 0x30]
    rbx = t219;

    // 0x14242ed37: sub rsi, rbx
    rsi = t220;

    // 0x14242ed44: add rdx, rsi
    rdx = t221;

    // 0x14242ed47: or r12, r13
    r12 = t222;

    // 0x14242ed4a: imul rdx, r12
    rdx = t223;

    // 0x14242ed58: mov rax, qword ptr [rbp - 0x28]
    rax = v3767;

    // 0x14242ed5c: mov r15, rax
    r15 = v5704;

    // 0x14242ed5f: and r15, r12
    r15 = t224;

    // 0x14242ed62: add r15, r15
    r15 = t225;

    // 0x14242ed65: add r12, rax
    r12 = t226;

    // 0x14242ed68: mov rsi, r12
    rsi = v5723;

    // 0x14242ed6b: sub r12, r15
    r12 = t227;

    // 0x14242ed78: mov r13, rax
    r13 = v5704;

    // 0x14242ed7b: and r13, r15
    r13 = t228;

    // 0x14242ed7e: and rsi, r15
    rsi = t229;

    // 0x14242ed81: and r12, r15
    r12 = t230;

    // 0x14242ed84: mov r15, rax
    r15 = v5704;

    // 0x14242ed87: shr r15, 0x24
    r15 = t231;

    // 0x14242ed8b: shr rax, 0x23
    rax = t232;

    // 0x14242ed8f: and eax, 0xd80e808
    rax = t233;

    // 0x14242ed94: mov r10, rax
    r10 = v5783;

    // 0x14242ed9c: seta al
    rax = t234;

    // 0x14242ed9f: or eax, r10d
    rax = t235;

    // 0x14242eda5: adc r15d, 0
    r15 = t236;

    // 0x14242edb3: mov r10, qword ptr [rbp - 0x38]
    r10 = v5107;

    // 0x14242edbb: sub r15d, eax
    r15 = t237;

    // 0x14242edbe: add rdx, rbx
    rdx = t238;

    // 0x14242edc1: add r15d, 0x6c07404
    r15 = t239;

    // 0x14242edc8: shl r15, 0x24
    r15 = t240;

    // 0x14242edcc: add r15, r12
    r15 = t241;

    // 0x14242edcf: sub rcx, rdx
    rcx = t242;

    // 0x14242edd2: add r15, rcx
    r15 = t243;

    // 0x14242edd5: add rcx, rdi
    rcx = t244;

    // 0x14242edd8: imul r15, qword ptr [rbp - 0x20]
    r15 = v5898;

    // 0x14242eddd: sub rcx, r15
    rcx = t245;

    // 0x14242ede0: mov r13, qword ptr [rbp - 0x90]
    r13 = v4149;

    // 0x14242ede7: imul rcx, r13
    rcx = t246;

    // 0x14242edf5: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2794;

    // 0x14242edfc: sub rax, rdx
    rax = t247;

    // 0x14242edff: sub rax, r15
    rax = t248;

    // 0x14242ee02: sub rax, rcx
    rax = t249;

    // 0x14242ee0f: add rsi, rax
    rsi = t250;

    // 0x14242ee12: add r15, rdx
    r15 = t251;

    // 0x14242ee15: add r15, rcx
    r15 = t252;

    // 0x14242ee22: add rax, r15
    rax = t253;

    // 0x14242ee25: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4481;

    // 0x14242ee29: mov rcx, rdi
    rcx = v6003;

    // 0x14242ee2c: or rcx, qword ptr [rbp - 0x18]
    rcx = v4512;

    // 0x14242ee38: add rax, rsi
    rax = v5995;

    // 0x14242ee3b: mov r11, qword ptr [rbp - 0x98]
    r11 = v2673;

    // 0x14242ee42: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5635;

    // 0x14242ee4d: mov rax, qword ptr [rbp - 0xd8]
    rax = v4600;

    // 0x14242ee62: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2792;

    // 0x14242ee88: mov rsi, rdi
    rsi = v6003;

    // 0x14242ee8b: mov r12, qword ptr [rbp - 0x70]
    r12 = v3749;

    // 0x14242ee8f: or rsi, r12
    rsi = v6102;

    // 0x14242ee92: or rsi, qword ptr [rbp - 0xf0]
    rsi = t254;

    // 0x14242ee99: mov r15, qword ptr [rbp - 0x30]
    r15 = v5268;

    // 0x14242ee9d: imul rdx, r15
    rdx = t255;

    // 0x14242eea1: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4623;

    // 0x14242eea8: sub rdi, rdx
    rdi = t256;

    // 0x14242eeb5: add rcx, rdi
    rcx = t257;

    // 0x14242eeb8: add rdx, rax
    rdx = t258;

    // 0x14242eec5: add rax, rdx
    rax = t259;

    // 0x14242eec8: imul rcx, rsi
    rcx = t260;

    // 0x14242eecc: add rax, rcx
    rax = t261;

    // 0x14242eecf: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4685;

    // 0x14242eee7: mov r10, qword ptr [rbp - 0xf8]
    r10 = v4672;

    // 0x14242ef08: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3056;

    // 0x14242ef0c: mov rax, qword ptr [rbp - 0x58]
    rax = v3026;

    // 0x14242ef1a: mov eax, dword ptr [rbp - 0x84]
    rax = t262;

    // 0x14242ef20: and al, byte ptr [rbp - 1]
    rax = t263;

    // 0x14242ef23: and al, cl
    rax = t264;

    // 0x14242ef28: mov rax, qword ptr [rbp - 0x128]
    rax = v4349;

    // 0x14242ef31: or edi, r13d
    rdi = t265;

    // 0x14242ef34: or eax, r12d
    rax = t76;

    // 0x14242ef37: or eax, edi
    rax = t266;

    // 0x14242ef3d: mul rdx
    rax = t267;
    rdx = t268;

    // 0x14242ef40: add rdx, r10
    rdx = v6308;

    // 0x14242ef43: add rax, qword ptr [rbp - 0xb8]
    rax = t269;

    // 0x14242ef4a: adc rdx, qword ptr [rbp - 0xb0]
    rdx = t270;

    // 0x14242ef5f: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4698;

    // 0x14242ef66: sub rcx, qword ptr [rbp - 0x100]
    rcx = t271;

    // 0x14242ef77: add rax, rcx
    rax = t272;

    // 0x14242ef7a: imul rax, rsi
    rax = t273;

    // 0x14242ef7e: add rax, qword ptr [rbp - 0x40]
    rax = t274;

    // 0x14242ef93: add rax, r14
    rax = t275;

    // 0x14242ef96: mov r10, r15
    r10 = v6118;

    // 0x14242ef99: imul rax, r15
    rax = t276;

    // 0x14242efa7: imul rdx, r15
    rdx = t277;

    // 0x14242efab: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4670;

    // 0x14242efb2: add rdx, rcx
    rdx = t278;

    // 0x14242efb5: sub rcx, rax
    rcx = t279;

    // 0x14242efc2: lea rdi, [rcx + rsi]
    rdi = t280;

    // 0x14242efc6: add rdi, 0xb79f0
    rdi = t281;

    // 0x14242efcd: mov r15, qword ptr [rbp - 0x78]
    r15 = v3636;

    // 0x14242efd1: imul rdi, r15
    rdi = v6445;

    // 0x14242efd5: add r8, rcx
    r8 = t282;

    // 0x14242efd8: sub r8, rdi
    r8 = t283;

    // 0x14242efe5: add rbx, r8
    rbx = t284;

    // 0x14242efe8: sub r9, rax
    r9 = t285;

    // 0x14242efeb: sub r9, rdi
    r9 = t286;

    // 0x14242efee: imul rbx, r12
    rbx = t287;

    // 0x14242eff2: sub r9, rbx
    r9 = t288;

    // 0x14242efff: add r8, r9
    r8 = t289;

    // 0x14242f002: imul r8, r13
    r8 = t290;

    // 0x14242f006: lea r9, [rdi + rbx]
    r9 = t291;

    // 0x14242f00a: mov r14, rcx
    r14 = v6433;

    // 0x14242f00d: sub r14, r9
    r14 = t292;

    // 0x14242f010: sub r14, r8
    r14 = t293;

    // 0x14242f013: add r14, rsi
    r14 = t294;

    // 0x14242f01b: add rcx, qword ptr [rbp - 0x48]
    rcx = t295;

    // 0x14242f01f: sub rcx, rdi
    rcx = t296;

    // 0x14242f022: sub rcx, rbx
    rcx = t297;

    // 0x14242f025: sub rcx, r8
    rcx = t298;

    // 0x14242f028: sub rcx, r14
    rcx = v6583;

    // 0x14242f035: add rsi, rcx
    rsi = t299;

    // 0x14242f03d: add rax, qword ptr [rbp - 0xa8]
    rax = t300;

    // 0x14242f044: add rax, r9
    rax = t301;

    // 0x14242f047: add rax, r8
    rax = t302;

    // 0x14242f04a: add rax, r14
    rax = v6629;

    // 0x14242f057: add rcx, rax
    rcx = t303;

    // 0x14242f05a: add rcx, rsi
    rcx = v6647;

    // 0x14242f06e: imul rax, r10
    rax = t304;

    // 0x14242f07c: add rcx, rax
    rcx = t305;

    // 0x14242f07f: imul rcx, r15
    rcx = v6682;

    // 0x14242f083: sub rax, rcx
    rax = t306;

    // 0x14242f090: add rsi, rax
    rsi = t307;

    // 0x14242f093: imul rsi, r12
    rsi = t308;

    // 0x14242f097: sub rax, rsi
    rax = t309;

    // 0x14242f0a4: add rdi, rax
    rdi = t310;

    // 0x14242f0a7: imul rdi, qword ptr [rbp - 0x20]
    rdi = v6726;

    // 0x14242f0ac: sub rax, rdi
    rax = t311;

    // 0x14242f0b9: add r8, rax
    r8 = t312;

    // 0x14242f0bc: imul r8, r13
    r8 = t313;

    // 0x14242f0c0: sub rax, r8
    rax = t314;

    // 0x14242f0cd: add r9, rax
    r9 = t315;

    // 0x14242f0d5: add rdx, rcx
    rdx = t316;

    // 0x14242f0d8: add rdx, rsi
    rdx = t317;

    // 0x14242f0db: add rdx, rdi
    rdx = t318;

    // 0x14242f0de: add rdx, r8
    rdx = t319;

    // 0x14242f0e1: add rdx, r9
    rdx = v6806;

    // 0x14242f0ee: add rax, rdx
    rax = t320;

    // 0x14242f0f1: add rax, qword ptr [rbp - 0x10]
    rax = t321;

    // 0x14242f0f5: mov r12, r11
    r12 = v6037;

    // 0x14242f0ff: pop rbp
    rbp = v2057;

    // 0x14049d9f6: mov rsp, r12
    rsp = v6840;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6029;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6063;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6166;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t322;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6382;

    // 0x14038d2f8: pop rax
    rax = v6900;

    // 0x14038d313: pop rax
    rax = v7169;

    // 0x14038d3d5: pop rbx
    rbx = v6918;

    // 0x14038d3d6: pop rax
    rax = v7216;

    // 0x141bfb73e: mov rax, qword ptr [r12 + 0xb8]
    rax = v7278;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v7594;

    // 0x14038efcd: mov rsp, r12
    rsp = v7561;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t323;
    zmm0 = t324;
    zmm0 = t325;
    zmm0 = t326;
    zmm0 = t327;
    zmm0 = t328;
    zmm0 = t329;
    zmm0 = t330;
    zmm0 = t331;
    zmm0 = t332;

    // 0x14038f004: mov r12, rsp
    r12 = v7634;

    // 0x140218c09: mov rdi, qword ptr [r12]
    rdi = v6868;

    // 0x140218c0d: xor rdi, rsi
    rdi = t333;

    // 0x14049d59d: mov rsp, r12
    rsp = v8609;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v8638;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v6874;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v6878;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v6880;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v6888;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v6898;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v8634;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v6902;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v6904;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v6910;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v7291;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v6920;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = t334;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v8793;

    // 0x1401b0888: mov rdi, rcx
    rdi = v8736;

    // 0x1401b0895: mov rdx, rcx
    rdx = v8736;

    // 0x1401b0898: imul rdx, rax
    rdx = t335;

    // 0x1401b089c: mov rbx, rdx
    rbx = v8867;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t336;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v8867;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t337;

    // 0x1401b08aa: shr rbx, cl
    rbx = t338;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t339;

    // 0x1401b08b0: imul rbx, rax
    rbx = t340;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t341;

    // 0x1401b08c1: imul rax, rbx
    rax = t342;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t343;

    // 0x1401b08d2: xor rcx, rax
    rcx = t344;

    // 0x1401b08df: imul rax, rbx
    rax = t345;

    // 0x1401b08ed: xor r8, rax
    r8 = t346;

    // 0x1401b08fa: imul rax, rbx
    rax = t347;

    // 0x1401b0905: sub r9, rax
    r9 = t348;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fef68;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t349;
    *(uint8_t*)0x7fff001fee4e = t350;
    *(uint8_t*)0x7fff001fee4d = t351;
    *(uint8_t*)0x7fff001fee4c = t352;
    *(uint8_t*)0x7fff001fee4b = t353;
    *(uint8_t*)0x7fff001fee4a = t354;
    *(uint8_t*)0x7fff001fee49 = t355;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t356;
    *(uint8_t*)0x7fff001fee76 = t357;
    *(uint8_t*)0x7fff001fee75 = t358;
    *(uint8_t*)0x7fff001fee74 = t359;
    *(uint8_t*)0x7fff001fee73 = t360;
    *(uint8_t*)0x7fff001fee72 = t361;
    *(uint8_t*)0x7fff001fee71 = t362;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t363;
    *(uint8_t*)0x7fff001fee96 = t364;
    *(uint8_t*)0x7fff001fee95 = t365;
    *(uint8_t*)0x7fff001fee94 = t366;
    *(uint8_t*)0x7fff001fee93 = t367;
    *(uint8_t*)0x7fff001fee92 = t368;
    *(uint8_t*)0x7fff001fee91 = t369;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t370;
    *(uint8_t*)0x7fff001feece = t371;
    *(uint8_t*)0x7fff001feecd = t372;
    *(uint8_t*)0x7fff001feecc = t373;
    *(uint8_t*)0x7fff001feecb = t374;
    *(uint8_t*)0x7fff001feeca = t375;
    *(uint8_t*)0x7fff001feec9 = t376;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t377;
    *(uint8_t*)0x7fff001fee26 = t378;
    *(uint8_t*)0x7fff001fee25 = t379;
    *(uint8_t*)0x7fff001fee24 = t380;
    *(uint8_t*)0x7fff001fee23 = t381;
    *(uint8_t*)0x7fff001fee22 = t382;
    *(uint8_t*)0x7fff001fee21 = t383;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t384;
    *(uint8_t*)0x7fff001fef2e = t385;
    *(uint8_t*)0x7fff001fef2d = t386;
    *(uint8_t*)0x7fff001fef2c = t387;
    *(uint8_t*)0x7fff001fef2b = t388;
    *(uint8_t*)0x7fff001fef2a = t389;
    *(uint8_t*)0x7fff001fef29 = t390;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t391;
    *(uint8_t*)0x7fff001fef3e = t392;
    *(uint8_t*)0x7fff001fef3d = t393;
    *(uint8_t*)0x7fff001fef3c = t394;
    *(uint8_t*)0x7fff001fef3b = t395;
    *(uint8_t*)0x7fff001fef3a = t396;
    *(uint8_t*)0x7fff001fef39 = t397;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t398;
    *(uint8_t*)0x7fff001fef46 = t399;
    *(uint8_t*)0x7fff001fef45 = t400;
    *(uint8_t*)0x7fff001fef44 = t401;
    *(uint8_t*)0x7fff001fef43 = t402;
    *(uint8_t*)0x7fff001fef42 = t403;
    *(uint8_t*)0x7fff001fef41 = t404;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t405;
    *(uint8_t*)0x7fff001fef66 = t406;
    *(uint8_t*)0x7fff001fef65 = t407;
    *(uint8_t*)0x7fff001fef64 = t408;
    *(uint8_t*)0x7fff001fef63 = t409;
    *(uint8_t*)0x7fff001fef62 = t410;
    *(uint8_t*)0x7fff001fef61 = t411;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t412;
    *(uint8_t*)0x7fff001fef96 = t413;
    *(uint8_t*)0x7fff001fef95 = t414;
    *(uint8_t*)0x7fff001fef94 = t415;
    *(uint8_t*)0x7fff001fef93 = t416;
    *(uint8_t*)0x7fff001fef92 = t417;
    *(uint8_t*)0x7fff001fef91 = t418;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t419;
    *(uint8_t*)0x7fff001fef9e = t420;
    *(uint8_t*)0x7fff001fef9d = t421;
    *(uint8_t*)0x7fff001fef9c = t422;
    *(uint8_t*)0x7fff001fef9b = t423;
    *(uint8_t*)0x7fff001fef9a = t424;
    *(uint8_t*)0x7fff001fef99 = t425;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t426;
    *(uint8_t*)0x7fff001fefb6 = t427;
    *(uint8_t*)0x7fff001fefb5 = t428;
    *(uint8_t*)0x7fff001fefb4 = t429;
    *(uint8_t*)0x7fff001fefb3 = t430;
    *(uint8_t*)0x7fff001fefb2 = t431;
    *(uint8_t*)0x7fff001fefb1 = t432;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140413ab2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428d7148: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428d7159: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14242e397: push rbp
    *(uint8_t*)0x7fff001fee37 = t405;
    *(uint8_t*)0x7fff001fee36 = t406;
    *(uint8_t*)0x7fff001fee35 = t407;
    *(uint8_t*)0x7fff001fee34 = t408;
    *(uint8_t*)0x7fff001fee33 = t409;
    *(uint8_t*)0x7fff001fee32 = t410;
    *(uint8_t*)0x7fff001fee31 = t411;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14242e3ce: cmp r13, rax
    *(bytes<0>*)<sym> = 0x53a6af7c59183fca;

    // 0x14242e3d5: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2824;

    // 0x14242e3e0: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x14242e3ea: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xff;
    *(uint8_t*)0x7fff001fed6e = 0xff;
    *(uint8_t*)0x7fff001fed6d = 0xff;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0xff;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xfc;
    *(uint64_t*)0x7fff001fed68 = v2850;

    // 0x14242e3f1: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x14242e409: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2898;

    // 0x14242e41d: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2923;

    // 0x14242e42e: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x4c;
    *(uint8_t*)0x7fff001fecf6 = 0xf9;
    *(uint8_t*)0x7fff001fecf5 = 0x10;
    *(uint8_t*)0x7fff001fecf4 = 0xca;
    *(uint8_t*)0x7fff001fecf3 = 0x2d;
    *(uint8_t*)0x7fff001fecf2 = 0x2d;
    *(uint8_t*)0x7fff001fecf1 = 0xf7;
    *(uint64_t*)0x7fff001fecf0 = v2944;

    // 0x14242e444: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x94;
    *(uint8_t*)0x7fff001fed7e = 0xf4;
    *(uint8_t*)0x7fff001fed7d = 0xe0;
    *(uint8_t*)0x7fff001fed7c = 0xa8;
    *(uint8_t*)0x7fff001fed7b = 0x9a;
    *(uint8_t*)0x7fff001fed7a = 0x8f;
    *(uint8_t*)0x7fff001fed79 = 0xb0;
    *(uint64_t*)0x7fff001fed78 = v2971;

    // 0x14242e44f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xff;
    *(uint8_t*)0x7fff001fed86 = 0xff;
    *(uint8_t*)0x7fff001fed85 = 0xff;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0xff;
    *(uint8_t*)0x7fff001fed82 = 0xff;
    *(uint8_t*)0x7fff001fed81 = 0xff;
    *(uint64_t*)0x7fff001fed80 = v2990;

    // 0x14242e462: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1333b7158dc3c642;

    // 0x14242e468: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3026;

    // 0x14242e478: cmp r13, rax
    *(bytes<0>*)<sym> = 0xbe591d77eb41d9e0;

    // 0x14242e47e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3056;

    // 0x14242e4fd: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t433;
    *(uint8_t*)0x7fff001fecfe = t434;
    *(uint8_t*)0x7fff001fecfd = t435;
    *(uint8_t*)0x7fff001fecfc = t436;
    *(uint8_t*)0x7fff001fecfb = t437;
    *(uint8_t*)0x7fff001fecfa = t438;
    *(uint8_t*)0x7fff001fecf9 = t439;
    *(uint64_t*)0x7fff001fecf8 = v3197;

    // 0x14242e507: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3215;

    // 0x14242e515: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t440;
    *(uint8_t*)0x7fff001fed1e = t441;
    *(uint8_t*)0x7fff001fed1d = t442;
    *(uint8_t*)0x7fff001fed1c = t443;
    *(uint8_t*)0x7fff001fed1b = t444;
    *(uint8_t*)0x7fff001fed1a = t445;
    *(uint8_t*)0x7fff001fed19 = t446;
    *(uint64_t*)0x7fff001fed18 = v3126;

    // 0x14242e541: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t447;
    *(uint8_t*)0x7fff001fed26 = t448;
    *(uint8_t*)0x7fff001fed25 = t449;
    *(uint8_t*)0x7fff001fed24 = t450;
    *(uint8_t*)0x7fff001fed23 = t451;
    *(uint8_t*)0x7fff001fed22 = t452;
    *(uint8_t*)0x7fff001fed21 = t453;
    *(uint64_t*)0x7fff001fed20 = v3186;

    // 0x14242e558: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t454;
    *(uint8_t*)0x7fff001fed06 = t455;
    *(uint8_t*)0x7fff001fed05 = t456;
    *(uint8_t*)0x7fff001fed04 = t457;
    *(uint8_t*)0x7fff001fed03 = t458;
    *(uint8_t*)0x7fff001fed02 = t459;
    *(uint8_t*)0x7fff001fed01 = t460;
    *(uint64_t*)0x7fff001fed00 = v3317;

    // 0x14242e5a0: cmp r9, rcx
    *(bytes<0>*)<sym> = t461;

    // 0x14242e5a6: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3419;

    // 0x14242e5ad: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3432;

    // 0x14242e666: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3636;

    // 0x14242e6af: cmp rbx, rcx
    *(bytes<0>*)<sym> = t462;

    // 0x14242e6ba: movzx ecx, dl
    *(bytes<0>*)<sym> = t463;
    *(bytes<0>*)<sym> = t464;

    // 0x14242e6bd: and eax, ecx
    *(bytes<0>*)<sym> = t465;

    // 0x14242e6bf: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t466;
    *(uint8_t*)0x7fff001fedc6 = t467;
    *(uint8_t*)0x7fff001fedc5 = t468;
    *(uint8_t*)0x7fff001fedc4 = t469;
    *(uint8_t*)0x7fff001fedc3 = t470;
    *(uint8_t*)0x7fff001fedc2 = t471;
    *(uint8_t*)0x7fff001fedc1 = t472;
    *(uint64_t*)0x7fff001fedc0 = v3749;

    // 0x14242e70b: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x14242e747: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t473;
    *(uint8_t*)0x7fff001fee0e = t474;
    *(uint8_t*)0x7fff001fee0d = t475;
    *(uint8_t*)0x7fff001fee0c = t476;
    *(uint8_t*)0x7fff001fee0b = t477;
    *(uint8_t*)0x7fff001fee0a = t478;
    *(uint8_t*)0x7fff001fee09 = t479;
    *(uint64_t*)0x7fff001fee08 = v3767;

    // 0x14242e76d: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = t480;
    *(uint8_t*)0x7fff001fed66 = t481;
    *(uint8_t*)0x7fff001fed65 = t482;
    *(uint8_t*)0x7fff001fed64 = t483;
    *(uint8_t*)0x7fff001fed63 = t484;
    *(uint8_t*)0x7fff001fed62 = t485;
    *(uint8_t*)0x7fff001fed61 = t486;
    *(uint64_t*)0x7fff001fed60 = v3878;

    // 0x14242e784: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0xac;
    *(uint8_t*)0x7fff001fede6 = 0xae;
    *(uint8_t*)0x7fff001fede5 = 0x77;
    *(uint8_t*)0x7fff001fede4 = 0xf9;
    *(uint8_t*)0x7fff001fede3 = 0xe3;
    *(uint8_t*)0x7fff001fede2 = 0x51;
    *(uint8_t*)0x7fff001fede1 = 0x9e;
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x14242e7d4: cmp r15, rcx
    *(bytes<0>*)<sym> = t487;

    // 0x14242e803: movzx ecx, dl
    *(bytes<0>*)<sym> = t488;
    *(bytes<0>*)<sym> = t489;

    // 0x14242e806: and r10d, ecx
    *(bytes<0>*)<sym> = t490;

    // 0x14242e809: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t491;
    *(uint8_t*)0x7fff001feda6 = t492;
    *(uint8_t*)0x7fff001feda5 = t493;
    *(uint8_t*)0x7fff001feda4 = t494;
    *(uint8_t*)0x7fff001feda3 = t495;
    *(uint8_t*)0x7fff001feda2 = t496;
    *(uint8_t*)0x7fff001feda1 = t497;
    *(uint64_t*)0x7fff001feda0 = v4149;

    // 0x14242e85a: cmp rbx, rcx
    *(bytes<0>*)<sym> = t498;

    // 0x14242e861: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = t499;
    *(uint8_t*)0x7fff001fee2f = t499;

    // 0x14242e872: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t500;
    *(uint8_t*)0x7fff001fee26 = t501;
    *(uint8_t*)0x7fff001fee25 = t502;
    *(uint8_t*)0x7fff001fee24 = t503;
    *(uint8_t*)0x7fff001fee23 = t504;
    *(uint8_t*)0x7fff001fee22 = t505;
    *(uint8_t*)0x7fff001fee21 = t506;
    *(uint64_t*)0x7fff001fee20 = v3667;

    // 0x14242e8a4: cmp rbx, rcx
    *(bytes<0>*)<sym> = t507;

    // 0x14242e8ae: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4349;

    // 0x14242e8de: mov ecx, r12d
    *(bytes<0>*)<sym> = t508;

    // 0x14242e8f5: cmp r13, rsi
    *(bytes<0>*)<sym> = t509;

    // 0x14242e8fb: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = t510;
    *(uint32_t*)0x7fff001fedac = t511;

    // 0x14242e911: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4481;

    // 0x14242e919: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4499;

    // 0x14242e921: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4512;

    // 0x14242e92f: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t512;
    *(uint8_t*)0x7fff001fed46 = t513;
    *(uint8_t*)0x7fff001fed45 = t514;
    *(uint8_t*)0x7fff001fed44 = t515;
    *(uint8_t*)0x7fff001fed43 = t516;
    *(uint8_t*)0x7fff001fed42 = t517;
    *(uint8_t*)0x7fff001fed41 = t518;
    *(uint64_t*)0x7fff001fed40 = v4539;

    // 0x14242e977: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t519;
    *(uint8_t*)0x7fff001fed5e = t520;
    *(uint8_t*)0x7fff001fed5d = t521;
    *(uint8_t*)0x7fff001fed5c = t522;
    *(uint8_t*)0x7fff001fed5b = t523;
    *(uint8_t*)0x7fff001fed5a = t524;
    *(uint8_t*)0x7fff001fed59 = t525;
    *(uint64_t*)0x7fff001fed58 = v4600;

    // 0x14242e99a: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x69;
    *(uint8_t*)0x7fff001fed56 = 0x25;
    *(uint8_t*)0x7fff001fed55 = 0x72;
    *(uint8_t*)0x7fff001fed54 = 0xa7;
    *(uint8_t*)0x7fff001fed53 = 0x3a;
    *(uint8_t*)0x7fff001fed52 = 0x3a;
    *(uint8_t*)0x7fff001fed51 = 0x10;
    *(uint64_t*)0x7fff001fed50 = v4623;

    // 0x14242e9a7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xc3;
    *(uint8_t*)0x7fff001fed8e = 0xd2;
    *(uint8_t*)0x7fff001fed8d = 0xac;
    *(uint8_t*)0x7fff001fed8c = 0x1f;
    *(uint8_t*)0x7fff001fed8b = 0xa1;
    *(uint8_t*)0x7fff001fed8a = 0x6d;
    *(uint8_t*)0x7fff001fed89 = 0xe6;
    *(uint64_t*)0x7fff001fed88 = v4644;

    // 0x14242e9b2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t526;
    *(uint8_t*)0x7fff001fed76 = t527;
    *(uint8_t*)0x7fff001fed75 = t528;
    *(uint8_t*)0x7fff001fed74 = t529;
    *(uint8_t*)0x7fff001fed73 = t530;
    *(uint8_t*)0x7fff001fed72 = t531;
    *(uint8_t*)0x7fff001fed71 = t532;
    *(uint64_t*)0x7fff001fed70 = v4657;

    // 0x14242e9c7: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4672;

    // 0x14242e9d5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4685;

    // 0x14242e9e3: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t533;
    *(uint8_t*)0x7fff001fed2e = t534;
    *(uint8_t*)0x7fff001fed2d = t535;
    *(uint8_t*)0x7fff001fed2c = t536;
    *(uint8_t*)0x7fff001fed2b = t537;
    *(uint8_t*)0x7fff001fed2a = t538;
    *(uint8_t*)0x7fff001fed29 = t539;
    *(uint64_t*)0x7fff001fed28 = v4698;

    // 0x14242e9f2: movups xmmword ptr [rax + r12], xmm0
    *(uint8_t*)0x7fff001fecef = 0xff;
    *(uint8_t*)0x7fff001fecee = 0xff;
    *(uint8_t*)0x7fff001feced = 0xff;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0xff;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xff;
    *(uint8_t*)0x7fff001fece8 = 0xff;
    *(uint128_t*)0x7fff001fece0 = 0xffffffffffffffff94f4e0a89a8fb0e8;

    // 0x14242ea3d: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x75;
    *(uint8_t*)0x7fff001fed36 = 0x4d;
    *(uint8_t*)0x7fff001fed35 = 0x5c;
    *(uint8_t*)0x7fff001fed34 = 0x14;
    *(uint8_t*)0x7fff001fed33 = 0x1a;
    *(uint8_t*)0x7fff001fed32 = 0x98;
    *(uint8_t*)0x7fff001fed31 = 0x44;
    *(uint64_t*)0x7fff001fed30 = v4791;

    // 0x14242ea51: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4811;

    // 0x14242ea5f: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fece0 = v4811;

    // 0x14242eaa7: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v4670;

    // 0x14242eb45: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5107;

    // 0x14242ebd0: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001fece7 = 0x8c;
    *(uint8_t*)0x7fff001fece6 = 0x94;
    *(uint8_t*)0x7fff001fece5 = 0xdf;
    *(uint8_t*)0x7fff001fece4 = 0xa9;
    *(uint8_t*)0x7fff001fece3 = 0xfa;
    *(uint8_t*)0x7fff001fece2 = 0xc1;
    *(uint8_t*)0x7fff001fece1 = 0xcd;
    *(uint64_t*)0x7fff001fece0 = v4922;

    // 0x14242ebd8: and ecx, eax
    *(bytes<0>*)<sym> = t540;

    // 0x14242ebda: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t541;
    *(uint8_t*)0x7fff001fee06 = t542;
    *(uint8_t*)0x7fff001fee05 = t543;
    *(uint8_t*)0x7fff001fee04 = t544;
    *(uint8_t*)0x7fff001fee03 = t545;
    *(uint8_t*)0x7fff001fee02 = t546;
    *(uint8_t*)0x7fff001fee01 = t547;
    *(uint64_t*)0x7fff001fee00 = v5268;

    // 0x14242ecae: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t548;
    *(uint8_t*)0x7fff001fedee = t549;
    *(uint8_t*)0x7fff001feded = t550;
    *(uint8_t*)0x7fff001fedec = t551;
    *(uint8_t*)0x7fff001fedeb = t552;
    *(uint8_t*)0x7fff001fedea = t553;
    *(uint8_t*)0x7fff001fede9 = t554;
    *(uint64_t*)0x7fff001fede8 = v5517;

    // 0x14242ed0b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t555;
    *(uint8_t*)0x7fff001fee26 = t556;
    *(uint8_t*)0x7fff001fee25 = t557;
    *(uint8_t*)0x7fff001fee24 = t558;
    *(uint8_t*)0x7fff001fee23 = t559;
    *(uint8_t*)0x7fff001fee22 = t560;
    *(uint8_t*)0x7fff001fee21 = t561;
    *(uint64_t*)0x7fff001fee20 = v5635;

    // 0x14242ed8f: and eax, 0xd80e808
    *(bytes<0>*)<sym> = t562;

    // 0x14242ed99: cmp r12, rsi
    *(bytes<0>*)<sym> = t563;

    // 0x14242ed9f: or eax, r10d
    *(bytes<0>*)<sym> = t564;

    // 0x14242eda2: cmp rsi, r13
    *(bytes<0>*)<sym> = t565;

    // 0x14242eda5: adc r15d, 0
    *(bytes<0>*)<sym> = t566;

    // 0x14242edb7: mov qword ptr [rsi + r11], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x83;
    *(uint64_t*)0x7fff001ff008 = v5836;

    // 0x14242edbb: sub r15d, eax
    *(bytes<0>*)<sym> = t567;

    // 0x14242edc1: add r15d, 0x6c07404
    *(bytes<0>*)<sym> = t568;

    // 0x14242ee30: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6007;

    // 0x14242ee46: mov qword ptr [r11], rcx
    *(uint8_t*)0x7fff001fee47 = t569;
    *(uint8_t*)0x7fff001fee46 = t570;
    *(uint8_t*)0x7fff001fee45 = t571;
    *(uint8_t*)0x7fff001fee44 = t572;
    *(uint8_t*)0x7fff001fee43 = t573;
    *(uint8_t*)0x7fff001fee42 = t574;
    *(uint8_t*)0x7fff001fee41 = t575;
    *(uint64_t*)0x7fff001fee40 = v6039;

    // 0x14242ee49: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t576;
    *(uint8_t*)0x7fff001fee4e = t577;
    *(uint8_t*)0x7fff001fee4d = t578;
    *(uint8_t*)0x7fff001fee4c = t579;
    *(uint8_t*)0x7fff001fee4b = t580;
    *(uint8_t*)0x7fff001fee4a = t581;
    *(uint8_t*)0x7fff001fee49 = t582;
    *(uint64_t*)0x7fff001fee48 = v6029;

    // 0x14242ee54: mov qword ptr [r11 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t583;
    *(uint8_t*)0x7fff001fee8e = t584;
    *(uint8_t*)0x7fff001fee8d = t585;
    *(uint8_t*)0x7fff001fee8c = t586;
    *(uint8_t*)0x7fff001fee8b = t587;
    *(uint8_t*)0x7fff001fee8a = t588;
    *(uint8_t*)0x7fff001fee89 = t589;
    *(uint64_t*)0x7fff001fee88 = v6063;

    // 0x14242ef01: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t590;
    *(uint8_t*)0x7fff001fef36 = t591;
    *(uint8_t*)0x7fff001fef35 = t592;
    *(uint8_t*)0x7fff001fef34 = t593;
    *(uint8_t*)0x7fff001fef33 = t594;
    *(uint8_t*)0x7fff001fef32 = t595;
    *(uint8_t*)0x7fff001fef31 = t596;
    *(uint64_t*)0x7fff001fef30 = v6166;

    // 0x14242ef1a: mov eax, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t511;

    // 0x14242ef31: or edi, r13d
    *(bytes<0>*)<sym> = t597;

    // 0x14242ef37: or eax, edi
    *(bytes<0>*)<sym> = t598;

    // 0x14242ef51: mov qword ptr [r11 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t599;
    *(uint8_t*)0x7fff001fefae = t600;
    *(uint8_t*)0x7fff001fefad = t601;
    *(uint8_t*)0x7fff001fefac = t602;
    *(uint8_t*)0x7fff001fefab = t603;
    *(uint8_t*)0x7fff001fefaa = t604;
    *(uint8_t*)0x7fff001fefa9 = t605;
    *(uint64_t*)0x7fff001fefa8 = v6328;

    // 0x14242ef58: mov qword ptr [r11 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t606;
    *(uint8_t*)0x7fff001fefa6 = t607;
    *(uint8_t*)0x7fff001fefa5 = t608;
    *(uint8_t*)0x7fff001fefa4 = t609;
    *(uint8_t*)0x7fff001fefa3 = t610;
    *(uint8_t*)0x7fff001fefa2 = t611;
    *(uint8_t*)0x7fff001fefa1 = t612;
    *(uint64_t*)0x7fff001fefa0 = v6320;

    // 0x14242ef82: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t613;
    *(uint8_t*)0x7fff001fefb6 = t614;
    *(uint8_t*)0x7fff001fefb5 = t615;
    *(uint8_t*)0x7fff001fefb4 = t616;
    *(uint8_t*)0x7fff001fefb3 = t617;
    *(uint8_t*)0x7fff001fefb2 = t618;
    *(uint8_t*)0x7fff001fefb1 = t619;
    *(uint64_t*)0x7fff001fefb0 = v6382;

    // 0x14242f05d: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t620;
    *(uint8_t*)0x7fff001fefde = t621;
    *(uint8_t*)0x7fff001fefdd = t622;
    *(uint8_t*)0x7fff001fefdc = t623;
    *(uint8_t*)0x7fff001fefdb = t624;
    *(uint8_t*)0x7fff001fefda = t625;
    *(uint8_t*)0x7fff001fefd9 = t626;
    *(uint64_t*)0x7fff001fefd8 = v6655;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t627;

    // 0x14049da06: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xda;
    *(uint64_t*)0x7fff001feff8 = 0x14049da0a;

    // 0x1404366aa: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x1404366af;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t628;
    *(uint8_t*)0x7fff001fee3e = t629;
    *(uint8_t*)0x7fff001fee3d = t630;
    *(uint8_t*)0x7fff001fee3c = t631;
    *(uint8_t*)0x7fff001fee3b = t632;
    *(uint8_t*)0x7fff001fee3a = t633;
    *(uint8_t*)0x7fff001fee39 = t634;
    *(uint64_t*)0x7fff001fee38 = v6868;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t635;
    *(uint8_t*)0x7fff001fee66 = t636;
    *(uint8_t*)0x7fff001fee65 = t637;
    *(uint8_t*)0x7fff001fee64 = t638;
    *(uint8_t*)0x7fff001fee63 = t639;
    *(uint8_t*)0x7fff001fee62 = t640;
    *(uint8_t*)0x7fff001fee61 = t641;
    *(uint64_t*)0x7fff001fee60 = v6874;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fee7f = t642;
    *(uint8_t*)0x7fff001fee7e = t643;
    *(uint8_t*)0x7fff001fee7d = t644;
    *(uint8_t*)0x7fff001fee7c = t645;
    *(uint8_t*)0x7fff001fee7b = t646;
    *(uint8_t*)0x7fff001fee7a = t647;
    *(uint8_t*)0x7fff001fee79 = t648;
    *(uint64_t*)0x7fff001fee78 = v6878;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t649;
    *(uint8_t*)0x7fff001fee86 = t650;
    *(uint8_t*)0x7fff001fee85 = t651;
    *(uint8_t*)0x7fff001fee84 = t652;
    *(uint8_t*)0x7fff001fee83 = t653;
    *(uint8_t*)0x7fff001fee82 = t654;
    *(uint8_t*)0x7fff001fee81 = t655;
    *(uint64_t*)0x7fff001fee80 = v6880;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t656;
    *(uint8_t*)0x7fff001feebe = t657;
    *(uint8_t*)0x7fff001feebd = t658;
    *(uint8_t*)0x7fff001feebc = t659;
    *(uint8_t*)0x7fff001feebb = t660;
    *(uint8_t*)0x7fff001feeba = t661;
    *(uint8_t*)0x7fff001feeb9 = t662;
    *(uint64_t*)0x7fff001feeb8 = v6888;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t663;
    *(uint8_t*)0x7fff001fee2e = t664;
    *(uint8_t*)0x7fff001fee2d = t665;
    *(uint8_t*)0x7fff001fee2c = t666;
    *(uint8_t*)0x7fff001fee2b = t667;
    *(uint8_t*)0x7fff001fee2a = t668;
    *(uint8_t*)0x7fff001fee29 = t669;
    *(uint64_t*)0x7fff001fee28 = v6900;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v7155;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t670;
    *(uint8_t*)0x7fff001fee2e = t671;
    *(uint8_t*)0x7fff001fee2d = t672;
    *(uint8_t*)0x7fff001fee2c = t673;
    *(uint8_t*)0x7fff001fee2b = t674;
    *(uint8_t*)0x7fff001fee2a = t675;
    *(uint8_t*)0x7fff001fee29 = t676;
    *(uint64_t*)0x7fff001fee28 = v7169;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v7203;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t677;
    *(uint8_t*)0x7fff001fee26 = t678;
    *(uint8_t*)0x7fff001fee25 = t679;
    *(uint8_t*)0x7fff001fee24 = t680;
    *(uint8_t*)0x7fff001fee23 = t681;
    *(uint8_t*)0x7fff001fee22 = t682;
    *(uint8_t*)0x7fff001fee21 = t683;
    *(uint64_t*)0x7fff001fee20 = v7216;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t684;
    *(uint8_t*)0x7fff001fee1e = t685;
    *(uint8_t*)0x7fff001fee1d = t686;
    *(uint8_t*)0x7fff001fee1c = t687;
    *(uint8_t*)0x7fff001fee1b = t688;
    *(uint8_t*)0x7fff001fee1a = t689;
    *(uint8_t*)0x7fff001fee19 = t690;
    *(uint64_t*)0x7fff001fee18 = v6918;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v7278;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t691;
    *(uint8_t*)0x7fff001fef1e = t692;
    *(uint8_t*)0x7fff001fef1d = t693;
    *(uint8_t*)0x7fff001fef1c = t694;
    *(uint8_t*)0x7fff001fef1b = t695;
    *(uint8_t*)0x7fff001fef1a = t696;
    *(uint8_t*)0x7fff001fef19 = t697;
    *(uint64_t*)0x7fff001fef18 = v6898;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t698;
    *(uint8_t*)0x7fff001fef26 = t699;
    *(uint8_t*)0x7fff001fef25 = t700;
    *(uint8_t*)0x7fff001fef24 = t701;
    *(uint8_t*)0x7fff001fef23 = t702;
    *(uint8_t*)0x7fff001fef22 = t703;
    *(uint8_t*)0x7fff001fef21 = t704;
    *(uint64_t*)0x7fff001fef20 = v7294;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t705;
    *(uint8_t*)0x7fff001fef2e = t706;
    *(uint8_t*)0x7fff001fef2d = t707;
    *(uint8_t*)0x7fff001fef2c = t708;
    *(uint8_t*)0x7fff001fef2b = t709;
    *(uint8_t*)0x7fff001fef2a = t710;
    *(uint8_t*)0x7fff001fef29 = t711;
    *(uint64_t*)0x7fff001fef28 = v6902;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t712;
    *(uint8_t*)0x7fff001fef36 = t713;
    *(uint8_t*)0x7fff001fef35 = t714;
    *(uint8_t*)0x7fff001fef34 = t715;
    *(uint8_t*)0x7fff001fef33 = t716;
    *(uint8_t*)0x7fff001fef32 = t717;
    *(uint8_t*)0x7fff001fef31 = t718;
    *(uint64_t*)0x7fff001fef30 = v6904;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v6906;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t719;
    *(uint8_t*)0x7fff001fef56 = t720;
    *(uint8_t*)0x7fff001fef55 = t721;
    *(uint8_t*)0x7fff001fef54 = t722;
    *(uint8_t*)0x7fff001fef53 = t723;
    *(uint8_t*)0x7fff001fef52 = t724;
    *(uint8_t*)0x7fff001fef51 = t725;
    *(uint64_t*)0x7fff001fef50 = v6910;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v6912;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t726;
    *(uint8_t*)0x7fff001fef86 = t727;
    *(uint8_t*)0x7fff001fef85 = t728;
    *(uint8_t*)0x7fff001fef84 = t729;
    *(uint8_t*)0x7fff001fef83 = t730;
    *(uint8_t*)0x7fff001fef82 = t731;
    *(uint8_t*)0x7fff001fef81 = t732;
    *(uint64_t*)0x7fff001fef80 = v7291;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t733;
    *(uint8_t*)0x7fff001fef8e = t734;
    *(uint8_t*)0x7fff001fef8d = t735;
    *(uint8_t*)0x7fff001fef8c = t736;
    *(uint8_t*)0x7fff001fef8b = t737;
    *(uint8_t*)0x7fff001fef8a = t738;
    *(uint8_t*)0x7fff001fef89 = t739;
    *(uint64_t*)0x7fff001fef88 = v6920;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = v6337;
    *(uint8_t*)0x7fff001fef9e = v6338;
    *(uint8_t*)0x7fff001fef9d = v6339;
    *(uint8_t*)0x7fff001fef9c = v6340;
    *(uint8_t*)0x7fff001fef9b = v6341;
    *(uint8_t*)0x7fff001fef9a = v6342;
    *(uint8_t*)0x7fff001fef99 = v6343;
    *(uint8_t*)0x7fff001fef97 = v6348;
    *(uint8_t*)0x7fff001fef96 = v6349;
    *(uint8_t*)0x7fff001fef95 = v6350;
    *(uint8_t*)0x7fff001fef94 = v6351;
    *(uint8_t*)0x7fff001fef93 = v6352;
    *(uint8_t*)0x7fff001fef92 = v6353;
    *(uint8_t*)0x7fff001fef91 = v6354;
    *(uint128_t*)0x7fff001fef90 = v6922;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t740;
    *(uint8_t*)0x7fff001fefa6 = t741;
    *(uint8_t*)0x7fff001fefa5 = t742;
    *(uint8_t*)0x7fff001fefa4 = t743;
    *(uint8_t*)0x7fff001fefa3 = t744;
    *(uint8_t*)0x7fff001fefa2 = t745;
    *(uint8_t*)0x7fff001fefa1 = t746;
    *(uint64_t*)0x7fff001fefa0 = v6925;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x141bfb746: mov qword ptr [r12 + 0x190], 0xffffffffffffffb8
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffffb8;

    // 0x141bfb759: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x40;
    *(uint8_t*)0x7fff001fefd2 = 0x3d;
    *(uint8_t*)0x7fff001fefd1 = 0x1e;
    *(uint64_t*)0x7fff001fefd0 = v7594;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v7616;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t747;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v6982;
    *(uint8_t*)0x7fff001fedfe = v6983;
    *(uint8_t*)0x7fff001fedfd = v6984;
    *(uint8_t*)0x7fff001fedfc = v6985;
    *(uint8_t*)0x7fff001fedfb = v6986;
    *(uint8_t*)0x7fff001fedfa = v6987;
    *(uint8_t*)0x7fff001fedf9 = v6988;
    *(uint8_t*)0x7fff001fedf7 = v6963;
    *(uint8_t*)0x7fff001fedf6 = v6964;
    *(uint8_t*)0x7fff001fedf5 = v6965;
    *(uint8_t*)0x7fff001fedf4 = v6966;
    *(uint8_t*)0x7fff001fedf3 = v6967;
    *(uint8_t*)0x7fff001fedf2 = v6968;
    *(uint8_t*)0x7fff001fedf1 = v6969;
    *(uint128_t*)0x7fff001fedf0 = v7649;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t748;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v7012;
    *(uint8_t*)0x7fff001fee1e = v7013;
    *(uint8_t*)0x7fff001fee1d = v7014;
    *(uint8_t*)0x7fff001fee1c = v7015;
    *(uint8_t*)0x7fff001fee1b = v7016;
    *(uint8_t*)0x7fff001fee1a = v7017;
    *(uint8_t*)0x7fff001fee19 = v7018;
    *(uint8_t*)0x7fff001fee17 = v6993;
    *(uint8_t*)0x7fff001fee16 = v6994;
    *(uint8_t*)0x7fff001fee15 = v6995;
    *(uint8_t*)0x7fff001fee14 = v6996;
    *(uint8_t*)0x7fff001fee13 = v6997;
    *(uint8_t*)0x7fff001fee12 = v6998;
    *(uint8_t*)0x7fff001fee11 = v6999;
    *(uint128_t*)0x7fff001fee10 = v7726;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t749;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = v7053;
    *(uint8_t*)0x7fff001fee3e = v7054;
    *(uint8_t*)0x7fff001fee3d = v7055;
    *(uint8_t*)0x7fff001fee3c = v7056;
    *(uint8_t*)0x7fff001fee3b = v7057;
    *(uint8_t*)0x7fff001fee3a = v7058;
    *(uint8_t*)0x7fff001fee39 = v7059;
    *(uint8_t*)0x7fff001fee37 = v7042;
    *(uint8_t*)0x7fff001fee36 = v7043;
    *(uint8_t*)0x7fff001fee35 = v7044;
    *(uint8_t*)0x7fff001fee34 = v7045;
    *(uint8_t*)0x7fff001fee33 = v7046;
    *(uint8_t*)0x7fff001fee32 = v7047;
    *(uint8_t*)0x7fff001fee31 = v7048;
    *(uint128_t*)0x7fff001fee30 = v7803;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t750;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = v7159;
    *(uint8_t*)0x7fff001fee7e = v7160;
    *(uint8_t*)0x7fff001fee7d = v7161;
    *(uint8_t*)0x7fff001fee7c = v7162;
    *(uint8_t*)0x7fff001fee7b = v7163;
    *(uint8_t*)0x7fff001fee7a = v7164;
    *(uint8_t*)0x7fff001fee79 = v7165;
    *(uint8_t*)0x7fff001fee77 = v7121;
    *(uint8_t*)0x7fff001fee76 = v7122;
    *(uint8_t*)0x7fff001fee75 = v7123;
    *(uint8_t*)0x7fff001fee74 = v7124;
    *(uint8_t*)0x7fff001fee73 = v7125;
    *(uint8_t*)0x7fff001fee72 = v7126;
    *(uint8_t*)0x7fff001fee71 = v7127;
    *(uint128_t*)0x7fff001fee70 = v7956;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x7f;
    *(uint8_t*)0x7fff001fee94 = 0xff;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x1f;
    *(uint8_t*)0x7fff001fee91 = 0xef;
    *(uint128_t*)0x7fff001fee90 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x1;
    *(uint8_t*)0x7fff001feeab = 0x40;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x3d;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t751;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = v7349;
    *(uint8_t*)0x7fff001feede = v7350;
    *(uint8_t*)0x7fff001feedd = v7351;
    *(uint8_t*)0x7fff001feedc = v7352;
    *(uint8_t*)0x7fff001feedb = v7353;
    *(uint8_t*)0x7fff001feeda = v7354;
    *(uint8_t*)0x7fff001feed9 = v7355;
    *(uint8_t*)0x7fff001feed7 = v7338;
    *(uint8_t*)0x7fff001feed6 = v7339;
    *(uint8_t*)0x7fff001feed5 = v7340;
    *(uint8_t*)0x7fff001feed4 = v7341;
    *(uint8_t*)0x7fff001feed3 = v7342;
    *(uint8_t*)0x7fff001feed2 = v7343;
    *(uint8_t*)0x7fff001feed1 = v7344;
    *(uint128_t*)0x7fff001feed0 = v8185;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t752;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v7371;
    *(uint8_t*)0x7fff001feeee = v7372;
    *(uint8_t*)0x7fff001feeed = v7373;
    *(uint8_t*)0x7fff001feeec = v7374;
    *(uint8_t*)0x7fff001feeeb = v7375;
    *(uint8_t*)0x7fff001feeea = v7376;
    *(uint8_t*)0x7fff001feee9 = v7377;
    *(uint8_t*)0x7fff001feee7 = v7360;
    *(uint8_t*)0x7fff001feee6 = v7361;
    *(uint8_t*)0x7fff001feee5 = v7362;
    *(uint8_t*)0x7fff001feee4 = v7363;
    *(uint8_t*)0x7fff001feee3 = v7364;
    *(uint8_t*)0x7fff001feee2 = v7365;
    *(uint8_t*)0x7fff001feee1 = v7366;
    *(uint128_t*)0x7fff001feee0 = v8224;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t753;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = v7412;
    *(uint8_t*)0x7fff001fef0e = v7413;
    *(uint8_t*)0x7fff001fef0d = v7414;
    *(uint8_t*)0x7fff001fef0c = v7415;
    *(uint8_t*)0x7fff001fef0b = v7416;
    *(uint8_t*)0x7fff001fef0a = v7417;
    *(uint8_t*)0x7fff001fef09 = v7418;
    *(uint8_t*)0x7fff001fef07 = v7393;
    *(uint8_t*)0x7fff001fef06 = v7394;
    *(uint8_t*)0x7fff001fef05 = v7395;
    *(uint8_t*)0x7fff001fef04 = v7396;
    *(uint8_t*)0x7fff001fef03 = v7397;
    *(uint8_t*)0x7fff001fef02 = v7398;
    *(uint8_t*)0x7fff001fef01 = v7399;
    *(uint128_t*)0x7fff001fef00 = v8301;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t754;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef3f = v7472;
    *(uint8_t*)0x7fff001fef3e = v7473;
    *(uint8_t*)0x7fff001fef3d = v7474;
    *(uint8_t*)0x7fff001fef3c = v7475;
    *(uint8_t*)0x7fff001fef3b = v7476;
    *(uint8_t*)0x7fff001fef3a = v7477;
    *(uint8_t*)0x7fff001fef39 = v7478;
    *(uint8_t*)0x7fff001fef37 = v7453;
    *(uint8_t*)0x7fff001fef36 = v7454;
    *(uint8_t*)0x7fff001fef35 = v7455;
    *(uint8_t*)0x7fff001fef34 = v7456;
    *(uint8_t*)0x7fff001fef33 = v7457;
    *(uint8_t*)0x7fff001fef32 = v7458;
    *(uint8_t*)0x7fff001fef31 = v7459;
    *(uint128_t*)0x7fff001fef30 = v8416;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t755;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef4f = v7502;
    *(uint8_t*)0x7fff001fef4e = v7503;
    *(uint8_t*)0x7fff001fef4d = v7504;
    *(uint8_t*)0x7fff001fef4c = v7505;
    *(uint8_t*)0x7fff001fef4b = v7506;
    *(uint8_t*)0x7fff001fef4a = v7507;
    *(uint8_t*)0x7fff001fef49 = v7508;
    *(uint8_t*)0x7fff001fef47 = v7483;
    *(uint8_t*)0x7fff001fef46 = v7484;
    *(uint8_t*)0x7fff001fef45 = v7485;
    *(uint8_t*)0x7fff001fef44 = v7486;
    *(uint8_t*)0x7fff001fef43 = v7487;
    *(uint8_t*)0x7fff001fef42 = v7488;
    *(uint8_t*)0x7fff001fef41 = v7489;
    *(uint128_t*)0x7fff001fef40 = v8455;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t756;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef5f = v7513;
    *(uint8_t*)0x7fff001fef5e = v7514;
    *(uint8_t*)0x7fff001fef5d = v7515;
    *(uint8_t*)0x7fff001fef5c = v7516;
    *(uint8_t*)0x7fff001fef5b = v7517;
    *(uint8_t*)0x7fff001fef5a = v7518;
    *(uint8_t*)0x7fff001fef59 = v7519;
    *(uint8_t*)0x7fff001fef57 = v7494;
    *(uint8_t*)0x7fff001fef56 = v7495;
    *(uint8_t*)0x7fff001fef55 = v7496;
    *(uint8_t*)0x7fff001fef54 = v7497;
    *(uint8_t*)0x7fff001fef53 = v7498;
    *(uint8_t*)0x7fff001fef52 = v7499;
    *(uint8_t*)0x7fff001fef51 = v7500;
    *(uint128_t*)0x7fff001fef50 = v8494;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140218c10: mov qword ptr [rax - 8], 0xeac2070
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0xe;
    *(uint8_t*)0x7fff001feff2 = 0xac;
    *(uint8_t*)0x7fff001feff1 = 0x20;
    *(uint64_t*)0x7fff001feff0 = 0xeac2070;

    // 0x140218c18: mov qword ptr [rcx + 0x373f55], rdx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v8632;

    // 0x140218c26: mov qword ptr [rax - 0x40], rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x8;
    *(uint64_t*)0x7fff001fefb8 = v8667;

    // 0x140218c2a: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fedf7 = t757;
    *(uint8_t*)0x7fff001fedf6 = t758;
    *(uint8_t*)0x7fff001fedf5 = t759;
    *(uint8_t*)0x7fff001fedf4 = t760;
    *(uint8_t*)0x7fff001fedf3 = t761;
    *(uint8_t*)0x7fff001fedf2 = t762;
    *(uint8_t*)0x7fff001fedf1 = t763;
    *(uint64_t*)0x7fff001fedf0 = v8638;

    // 0x140218c2e: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001feedf = 0xf2;
    *(uint8_t*)0x7fff001feede = 0x96;
    *(uint8_t*)0x7fff001feedd = 0x5e;
    *(uint8_t*)0x7fff001feedc = 0x93;
    *(uint8_t*)0x7fff001feedb = 0xf9;
    *(uint8_t*)0x7fff001feeda = 0xed;
    *(uint8_t*)0x7fff001feed9 = 0x6f;
    *(uint64_t*)0x7fff001feed8 = v8634;

    // 0x140218c36: mov qword ptr [r12 + 0x168], 0x30
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = 0x30;

    // 0x14049d5a0: call 0x14038d3d8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x49;
    *(uint8_t*)0x7fff001fede9 = 0xd5;
    *(uint64_t*)0x7fff001fede8 = 0x14049d5a5;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    *(bytes<0>*)<sym> = t764;

    // 0x14049d5ad: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x49;
    *(uint8_t*)0x7fff001fefa9 = 0xd5;
    *(uint64_t*)0x7fff001fefa8 = 0x14049d5b1;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t765;
    *(uint8_t*)0x7fff001fefa6 = t766;
    *(uint8_t*)0x7fff001fefa5 = t767;
    *(uint8_t*)0x7fff001fefa4 = t768;
    *(uint8_t*)0x7fff001fefa3 = t769;
    *(uint8_t*)0x7fff001fefa2 = t770;
    *(uint8_t*)0x7fff001fefa1 = t771;
    *(uint64_t*)0x7fff001fefa0 = v8756;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fef9f = t772;
    *(uint8_t*)0x7fff001fef9e = t773;
    *(uint8_t*)0x7fff001fef9d = t774;
    *(uint8_t*)0x7fff001fef9c = t775;
    *(uint8_t*)0x7fff001fef9b = t776;
    *(uint8_t*)0x7fff001fef9a = t777;
    *(uint8_t*)0x7fff001fef99 = t778;
    *(uint64_t*)0x7fff001fef98 = v8788;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fef97 = t779;
    *(uint8_t*)0x7fff001fef96 = t780;
    *(uint8_t*)0x7fff001fef95 = t781;
    *(uint8_t*)0x7fff001fef94 = t782;
    *(uint8_t*)0x7fff001fef93 = t783;
    *(uint8_t*)0x7fff001fef92 = t784;
    *(uint8_t*)0x7fff001fef91 = t785;
    *(uint64_t*)0x7fff001fef90 = v8786;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0x1b;
    *(uint8_t*)0x7fff001fef69 = 0x9;
    *(uint64_t*)0x7fff001fef68 = 0x1401b090d;

    // 0xb86a5ffbd15cc696: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t786;
    *(uint8_t*)0xd705e45cd4b0149c = t786;

    // 0xb86a5ffbd15cc698: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t787;
    *(uint8_t*)0xd705e45cd4b0149c = t787;

    // 0xb86a5ffbd15cc69a: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t788;
    *(uint8_t*)0xd705e45cd4b0149c = t788;

    // 0xb86a5ffbd15cc69c: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t789;
    *(uint8_t*)0xd705e45cd4b0149c = t789;

    // 0xb86a5ffbd15cc69e: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t790;
    *(uint8_t*)0xd705e45cd4b0149c = t790;

    // 0xb86a5ffbd15cc6a0: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t791;
    *(uint8_t*)0xd705e45cd4b0149c = t791;

    // 0xb86a5ffbd15cc6a2: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t792;
    *(uint8_t*)0xd705e45cd4b0149c = t792;

    // 0xb86a5ffbd15cc6a4: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t793;
    *(uint8_t*)0xd705e45cd4b0149c = t793;

    // 0xb86a5ffbd15cc6a6: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t794;
    *(uint8_t*)0xd705e45cd4b0149c = t794;

    // 0xb86a5ffbd15cc6a8: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t795;
    *(uint8_t*)0xd705e45cd4b0149c = t795;

    // 0xb86a5ffbd15cc6aa: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t796;
    *(uint8_t*)0xd705e45cd4b0149c = t796;

    // 0xb86a5ffbd15cc6ac: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t797;
    *(uint8_t*)0xd705e45cd4b0149c = t797;

    // 0xb86a5ffbd15cc6ae: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t798;
    *(uint8_t*)0xd705e45cd4b0149c = t798;

    // 0xb86a5ffbd15cc6b0: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t799;
    *(uint8_t*)0xd705e45cd4b0149c = t799;

    // 0xb86a5ffbd15cc6b2: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t800;
    *(uint8_t*)0xd705e45cd4b0149c = t800;

    // 0xb86a5ffbd15cc6b4: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t801;
    *(uint8_t*)0xd705e45cd4b0149c = t801;

    // 0xb86a5ffbd15cc6b6: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t802;
    *(uint8_t*)0xd705e45cd4b0149c = t802;

    // 0xb86a5ffbd15cc6b8: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t803;
    *(uint8_t*)0xd705e45cd4b0149c = t803;

    // 0xb86a5ffbd15cc6ba: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t804;
    *(uint8_t*)0xd705e45cd4b0149c = t804;

    // 0xb86a5ffbd15cc6bc: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t805;
    *(uint8_t*)0xd705e45cd4b0149c = t805;

    // 0xb86a5ffbd15cc6be: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t806;
    *(uint8_t*)0xd705e45cd4b0149c = t806;

    // 0xb86a5ffbd15cc6c0: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t807;
    *(uint8_t*)0xd705e45cd4b0149c = t807;

    // 0xb86a5ffbd15cc6c2: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t808;
    *(uint8_t*)0xd705e45cd4b0149c = t808;

    // 0xb86a5ffbd15cc6c4: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t809;
    *(uint8_t*)0xd705e45cd4b0149c = t809;

    // 0xb86a5ffbd15cc6c6: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t810;
    *(uint8_t*)0xd705e45cd4b0149c = t810;

    // 0xb86a5ffbd15cc6c8: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t811;
    *(uint8_t*)0xd705e45cd4b0149c = t811;

    // 0xb86a5ffbd15cc6ca: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t812;
    *(uint8_t*)0xd705e45cd4b0149c = t812;

    // 0xb86a5ffbd15cc6cc: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t813;
    *(uint8_t*)0xd705e45cd4b0149c = t813;

    // 0xb86a5ffbd15cc6ce: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t814;
    *(uint8_t*)0xd705e45cd4b0149c = t814;

    // 0xb86a5ffbd15cc6d0: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t815;
    *(uint8_t*)0xd705e45cd4b0149c = t815;

    // 0xb86a5ffbd15cc6d2: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t816;
    *(uint8_t*)0xd705e45cd4b0149c = t816;

    // 0xb86a5ffbd15cc6d4: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t817;
    *(uint8_t*)0xd705e45cd4b0149c = t817;

    // 0xb86a5ffbd15cc6d6: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t818;
    *(uint8_t*)0xd705e45cd4b0149c = t818;

    // 0xb86a5ffbd15cc6d8: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t819;
    *(uint8_t*)0xd705e45cd4b0149c = t819;

    // 0xb86a5ffbd15cc6da: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t820;
    *(uint8_t*)0xd705e45cd4b0149c = t820;

    // 0xb86a5ffbd15cc6dc: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t821;
    *(uint8_t*)0xd705e45cd4b0149c = t821;

    // 0xb86a5ffbd15cc6de: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t822;
    *(uint8_t*)0xd705e45cd4b0149c = t822;

    // 0xb86a5ffbd15cc6e0: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t823;
    *(uint8_t*)0xd705e45cd4b0149c = t823;

    // 0xb86a5ffbd15cc6e2: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t824;
    *(uint8_t*)0xd705e45cd4b0149c = t824;

    // 0xb86a5ffbd15cc6e4: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t825;
    *(uint8_t*)0xd705e45cd4b0149c = t825;

    // 0xb86a5ffbd15cc6e6: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t826;
    *(uint8_t*)0xd705e45cd4b0149c = t826;

    // 0xb86a5ffbd15cc6e8: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t827;
    *(uint8_t*)0xd705e45cd4b0149c = t827;

    // 0xb86a5ffbd15cc6ea: add byte ptr [rax], al
    *(uint8_t*)0xd705e45cd4b0149c = t828;
    *(uint8_t*)0xd705e45cd4b0149c = t828;
```
