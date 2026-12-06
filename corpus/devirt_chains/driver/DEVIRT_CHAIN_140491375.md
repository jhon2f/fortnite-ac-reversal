# Devirtualized pseudocode — chain driver_140491375

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140491375` |
| seed | `0x9376420d2ab8d497` |
| insns_emulated | `884` |
| expected_insns | `757` |
| halt_reason | `cpu_fault=3 (disasm='int 0x29' va=0x140222fa1)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140222fa1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 778 |
| raw mem_writes | 1117 |
| stmts after lifting | 1895 |
| constant-only writes before fold | 1002 |
| constant-only writes after fold  | 1002 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 460 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x5d8be0e3aceb3ce
   rcx = 0xa494f9ef
   rdx = 0x812125ec86d218bc
   r12 = 0xbc9a6de37d8121b3
   r13 = 0xaae4d2d805f3691f
   rsp = 0x7fff001fef70
   rip = 0x140222fa1
```

## CSE common sub-expressions

```
    t1 = (v2919 - v2883)
    t2 = (v2929 - v2822)
    t3 = (v2939 + v2931)
    t4 = (v2822 + v2883)
    t5 = (v2975 + v2971)
    t6 = (v2921 - v3121)
    t7 = (v3136 + v3128)
    t8 = (v3121 + v2883)
    t9 = (v3150 + v3146)
   t10 = (v3707 ^ v3703)
   t11 = (v3709 * v3703)
   t12 = (v3720 >> 0x3c)
   t13 = (v3729 >> 0x20)
   t14 = (v3731 >> (zext<64>(extract<7:0>(v3722)) & 0x3f))
   t15 = (v3747 ^ v3745)
   t16 = (v3751 * v3745)
   t17 = (v3762 >> 0x3c)
   t18 = (v3771 >> 0x20)
   t19 = (v3773 >> (zext<64>(extract<7:0>(v3764)) & 0x3f))
   t20 = (v3738 ^ v3716)
   t21 = (v3787 * v3703)
   t22 = (v3780 ^ v3758)
   t23 = (v3798 * v3745)
   t24 = (v3811 ^ v3809)
   t25 = (v3813 * v3809)
   t26 = (v3824 >> 0x3c)
   t27 = (v3833 >> 0x20)
   t28 = (v3835 >> (zext<64>(extract<7:0>(v3826)) & 0x3f))
   t29 = (v3842 ^ v3820)
   t30 = (v3849 * v3809)
   t31 = (v3856 ^ v3805)
   t32 = (v3869 ^ v3867)
   t33 = (v3871 * v3867)
   t34 = (v3882 >> 0x3c)
   t35 = (v3891 >> 0x20)
   t36 = (v3893 >> (zext<64>(extract<7:0>(v3884)) & 0x3f))
   t37 = (v3907 ^ v3860)
   t38 = (v3900 ^ v3878)
   t39 = (v3916 * v3867)
   t40 = (v3923 ^ v3805)
   t41 = (v3934 ^ v3927)
   t42 = (v3794 ^ v3805)
   t43 = (v3961 + v3943)
   t44 = (v3936 | v3909)
   t45 = concat(0x0, ((v3983 == 1) ? 0x1 : 0x0))
   t46 = (v3989 ^ v3987)
   t47 = (v3991 * v3987)
   t48 = (v4002 >> 0x3c)
   t49 = (v4011 >> 0x20)
   t50 = (v4013 >> (zext<64>(extract<7:0>(v4004)) & 0x3f))
   t51 = (v4020 ^ v3998)
   t52 = (v4027 * v3987)
   t53 = (v4034 ^ v3805)
   t54 = concat(0x0, ((v4053 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v4059)
   t56 = (v4082 ^ v4080)
   t57 = (v4084 * v4080)
   t58 = (v4095 >> 0x3c)
   t59 = (v4104 >> 0x20)
   t60 = (v4106 >> (zext<64>(extract<7:0>(v4097)) & 0x3f))
   t61 = (v4122 ^ v4120)
   t62 = (v4124 * v4120)
   t63 = (v4135 >> 0x3c)
   t64 = (v4144 >> 0x20)
   t65 = (v4146 >> (zext<64>(extract<7:0>(v4137)) & 0x3f))
   t66 = (v4113 ^ v4091)
   t67 = (v4160 * v4080)
   t68 = (v4153 ^ v4131)
   t69 = (v4171 * v4120)
   t70 = (v4178 ^ v4167)
   t71 = (v4189 ^ v4182)
   t72 = (v4200 ^ v4198)
   t73 = (v4202 * v4198)
   t74 = (v4213 >> 0x3c)
   t75 = (v4222 >> 0x20)
   t76 = (v4224 >> (zext<64>(extract<7:0>(v4215)) & 0x3f))
   t77 = (v4231 ^ v4209)
   t78 = (v4238 * v4198)
   t79 = (v4245 ^ v4167)
   t80 = (v4256 ^ v4249)
   t81 = (v3963 * v4067)
   t82 = (v4289 - v4265)
   t83 = (v4258 | v4191)
   t84 = concat(extract<63:8>(v4182), ((v4308 == 1) ? 0x1 : 0x0))
   t85 = (v4314 ^ v4312)
   t86 = (v4316 * v4312)
   t87 = (v4327 >> 0x3c)
   t88 = (v4336 >> 0x20)
   t89 = (v4338 >> (zext<64>(extract<7:0>(v4329)) & 0x3f))
   t90 = (v4345 ^ v4323)
   t91 = (v4352 * v4312)
   t92 = (v4359 ^ v4167)
   t93 = concat(0x0, ((v4385 == 1) ? 0x1 : 0x0))
   t94 = (v4415 ^ v4413)
   t95 = (v4417 * v4413)
   t96 = (v4428 >> 0x3c)
   t97 = (v4437 >> 0x20)
   t98 = (v4439 >> (zext<64>(extract<7:0>(v4430)) & 0x3f))
   t99 = (v4446 ^ v4424)
  t100 = (v4453 * v4413)
  t101 = (v4460 ^ v4167)
  t102 = (v4490 - v4482)
  t103 = (v4500 + v4492)
  t104 = (v4768 - v4556)
  t105 = concat(extract<63:8>(v4182), 0x0)
  t106 = (v4977 - v4556)
  t107 = (v5024 ^ v5022)
  t108 = (v5026 * v5022)
  t109 = (v5037 >> 0x3c)
  t110 = (v5046 >> 0x20)
  t111 = (v5048 >> (zext<64>(extract<7:0>(v5039)) & 0x3f))
  t112 = (v5062 + v5003)
  t113 = (v5055 ^ v5033)
  t114 = (v5072 * v5022)
  t115 = (v5085 ^ v5083)
  t116 = (v5087 * v5083)
  t117 = (v5098 >> 0x3c)
  t118 = (v5107 >> 0x20)
  t119 = (v5109 >> (zext<64>(extract<7:0>(v5100)) & 0x3f))
  t120 = (v5116 ^ v5094)
  t121 = (v5123 * v5083)
  t122 = (v5130 ^ v5079)
  t123 = (v5141 ^ v5134)
  t124 = (v5152 ^ v5150)
  t125 = (v5165 * v5150)
  t126 = (v5176 >> 0x3c)
  t127 = (v5185 >> 0x20)
  t128 = (v5187 >> (zext<64>(extract<7:0>(v5178)) & 0x3f))
  t129 = (v5194 ^ v5172)
  t130 = (v5201 * v5150)
  t131 = (v5208 ^ v5079)
  t132 = (v5219 ^ v5212)
  t133 = (v5253 - v5245)
  t134 = (v5221 | v5143)
  t135 = concat(0x7fff001fda, ((v5285 == 1) ? 0x1 : 0x0))
  t136 = (v5301 ^ v5299)
  t137 = (v5303 * v5299)
  t138 = (v5314 >> 0x3c)
  t139 = (v5323 >> 0x20)
  t140 = (v5325 >> (zext<64>(extract<7:0>(v5316)) & 0x3f))
  t141 = (v5332 ^ v5310)
  t142 = (v5363 * v5299)
  t143 = (v5370 ^ v5079)
  t144 = concat(0x0, ((v5396 == 1) ? 0x1 : 0x0))
  t145 = (v5402 ^ v5400)
  t146 = (v5404 * v5400)
  t147 = (v5415 >> 0x3c)
  t148 = (v5424 >> 0x20)
  t149 = (v5426 >> (zext<64>(extract<7:0>(v5417)) & 0x3f))
  t150 = (v5433 ^ v5411)
  t151 = (v5449 * v5400)
  t152 = (v5456 ^ v5079)
  t153 = (v5460 - v4556)
  t154 = (v5499 + v5491)
  t155 = (v5245 + v2805)
  t156 = (v5517 + v5529)
  t157 = zext<?>(v5560)
  t158 = zext<?>(v5563)
  t159 = zext<?>(v5571)
  t160 = (0x7378f441 + v5558)
  t161 = (v5580 - v5572)
  t162 = (v5594 & v5592)
  t163 = (v5582 & v5592)
  t164 = (v5584 & v5592)
  t165 = (v5617 >> 0x22)
  t166 = (v5558 >> 0x21)
  t167 = zext<?>(v5633)
  t168 = concat(0x0, (((~(v5650) & ~(v5654)) == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v5658)
  t170 = zext<?>(v5674)
  t171 = zext<?>(v5683)
  t172 = zext<?>(v5692)
  t173 = (v5693 << 0x22)
  t174 = (v5701 | v5610)
  t175 = (v5724 - v5708)
  t176 = (v5734 * v4060)
  t177 = -(v5708)
  t178 = (v5736 + v5708)
  t179 = (v5740 - v5736)
  t180 = (v5726 - v5736)
  t181 = (v5963 - v5965)
  t182 = concat(extract<63:8>(v5940), 0x1)
  t183 = concat(extract<63:8>(v5955), 0x1)
  t184 = (v6064 + v5965)
  t185 = (v6104 - v6096)
  t186 = (v6106 + v6114)
  t187 = (v6124 * v6126)
  t188 = (v6132 * v6126)
  t189 = (v6126 * v6116)
  t190 = (v6142 - v6138)
  t191 = (v6150 + v6114)
  t192 = (v6116 - v6138)
  t193 = (v6138 + v6096)
  t194 = (v6208 + v6200)
  t195 = (v6237 + v6239)
  t196 = (v6243 - v6241)
  t197 = (v6265 - v6257)
  t198 = (v6283 + v6275)
  t199 = (v6320 + v4464)
  t200 = (v6347 + v6134)
  t201 = (v6369 + v6361)
  t202 = (v6371 + 0x125ce)
  t203 = (v6399 + v6391)
  t204 = (v6421 + v6413)
  t205 = (v6443 + v6435)
  t206 = (v6128 + v3030)
  t207 = (v6505 + v6497)
  t208 = (v6507 + v5993)
  t209 = (v6549 * v6733)
  t210 = (v6739 >> 0x20)
  t211 = (v6735 >> 0x3c)
  t212 = (v6741 >> (zext<64>(extract<7:0>(v6750)) & 0x3f))
  t213 = (v6748 ^ v6757)
  t214 = (v6777 * v6733)
  t215 = (v6784 ^ v6731)
  t216 = (v6795 * v6788)
  t217 = (v6801 ^ v6731)
  t218 = (v6803 ^ v6797)
  t219 = (v6828 * v6788)
  t220 = (v6834 ^ v6830)
  t221 = (v6854 * v6788)
  t222 = (v6860 * v6788)
  t223 = (v6866 ^ v6731)
  t224 = (v6868 ^ v6862)
  t225 = (v6882 ^ v6856)
  t226 = (v6902 * v6788)
  t227 = (v6908 - v6904)
  t228 = (v6918 * v6788)
  t229 = (v6924 - v6920)
  t230 = (v6934 * v6788)
  t231 = (v6940 - v6936)
  t232 = (v6950 * v6788)
  t233 = (v6967 - v6963)
  t234 = zext<?>(v6986)
  t235 = zext<?>(v6991)
  t236 = extract<63:56>(v2048)
  t237 = extract<55:48>(v2048)
  t238 = extract<47:40>(v2048)
  t239 = extract<39:32>(v2048)
  t240 = extract<31:24>(v2048)
  t241 = extract<23:16>(v2048)
  t242 = extract<15:8>(v2048)
  t243 = extract<63:56>(v2050)
  t244 = extract<55:48>(v2050)
  t245 = extract<47:40>(v2050)
  t246 = extract<39:32>(v2050)
  t247 = extract<31:24>(v2050)
  t248 = extract<23:16>(v2050)
  t249 = extract<15:8>(v2050)
  t250 = extract<63:56>(v2054)
  t251 = extract<55:48>(v2054)
  t252 = extract<47:40>(v2054)
  t253 = extract<39:32>(v2054)
  t254 = extract<31:24>(v2054)
  t255 = extract<23:16>(v2054)
  t256 = extract<15:8>(v2054)
  t257 = extract<63:56>(v2058)
  t258 = extract<55:48>(v2058)
  t259 = extract<47:40>(v2058)
  t260 = extract<39:32>(v2058)
  t261 = extract<31:24>(v2058)
  t262 = extract<23:16>(v2058)
  t263 = extract<15:8>(v2058)
  t264 = extract<63:56>(v2056)
  t265 = extract<55:48>(v2056)
  t266 = extract<47:40>(v2056)
  t267 = extract<39:32>(v2056)
  t268 = extract<31:24>(v2056)
  t269 = extract<23:16>(v2056)
  t270 = extract<15:8>(v2056)
  t271 = extract<63:56>(v2051)
  t272 = extract<55:48>(v2051)
  t273 = extract<47:40>(v2051)
  t274 = extract<39:32>(v2051)
  t275 = extract<31:24>(v2051)
  t276 = extract<23:16>(v2051)
  t277 = extract<15:8>(v2051)
  t278 = extract<63:56>(v2053)
  t279 = extract<55:48>(v2053)
  t280 = extract<47:40>(v2053)
  t281 = extract<39:32>(v2053)
  t282 = extract<31:24>(v2053)
  t283 = extract<23:16>(v2053)
  t284 = extract<15:8>(v2053)
  t285 = extract<63:56>(v2055)
  t286 = extract<55:48>(v2055)
  t287 = extract<47:40>(v2055)
  t288 = extract<39:32>(v2055)
  t289 = extract<31:24>(v2055)
  t290 = extract<23:16>(v2055)
  t291 = extract<15:8>(v2055)
  t292 = extract<63:56>(v2057)
  t293 = extract<55:48>(v2057)
  t294 = extract<47:40>(v2057)
  t295 = extract<39:32>(v2057)
  t296 = extract<31:24>(v2057)
  t297 = extract<23:16>(v2057)
  t298 = extract<15:8>(v2057)
  t299 = extract<63:56>(v2403)
  t300 = extract<55:48>(v2403)
  t301 = extract<47:40>(v2403)
  t302 = extract<39:32>(v2403)
  t303 = extract<31:24>(v2403)
  t304 = extract<23:16>(v2403)
  t305 = extract<15:8>(v2403)
  t306 = extract<63:56>(v2059)
  t307 = extract<55:48>(v2059)
  t308 = extract<47:40>(v2059)
  t309 = extract<39:32>(v2059)
  t310 = extract<31:24>(v2059)
  t311 = extract<23:16>(v2059)
  t312 = extract<15:8>(v2059)
  t313 = extract<63:56>(v2049)
  t314 = extract<55:48>(v2049)
  t315 = extract<47:40>(v2049)
  t316 = extract<39:32>(v2049)
  t317 = extract<31:24>(v2049)
  t318 = extract<23:16>(v2049)
  t319 = extract<15:8>(v2049)
  t320 = extract<63:56>(v2883)
  t321 = extract<55:48>(v2883)
  t322 = extract<47:40>(v2883)
  t323 = extract<39:32>(v2883)
  t324 = extract<31:24>(v2883)
  t325 = extract<23:16>(v2883)
  t326 = extract<15:8>(v2883)
  t327 = extract<63:56>(v3002)
  t328 = extract<55:48>(v3002)
  t329 = extract<47:40>(v3002)
  t330 = extract<39:32>(v3002)
  t331 = extract<31:24>(v3002)
  t332 = extract<23:16>(v3002)
  t333 = extract<15:8>(v3002)
  t334 = extract<63:56>(v3015)
  t335 = extract<55:48>(v3015)
  t336 = extract<47:40>(v3015)
  t337 = extract<39:32>(v3015)
  t338 = extract<31:24>(v3015)
  t339 = extract<23:16>(v3015)
  t340 = extract<15:8>(v3015)
  t341 = extract<63:56>(v3056)
  t342 = extract<55:48>(v3056)
  t343 = extract<47:40>(v3056)
  t344 = extract<39:32>(v3056)
  t345 = extract<31:24>(v3056)
  t346 = extract<23:16>(v3056)
  t347 = extract<15:8>(v3056)
  t348 = extract<63:56>(v3084)
  t349 = extract<55:48>(v3084)
  t350 = extract<47:40>(v3084)
  t351 = extract<39:32>(v3084)
  t352 = extract<31:24>(v3084)
  t353 = extract<23:16>(v3084)
  t354 = extract<15:8>(v3084)
  t355 = extract<63:56>(v3943)
  t356 = extract<55:48>(v3943)
  t357 = extract<47:40>(v3943)
  t358 = extract<39:32>(v3943)
  t359 = extract<31:24>(v3943)
  t360 = extract<23:16>(v3943)
  t361 = extract<15:8>(v3943)
  t362 = (v4038 - v4045)
  t363 = (extract<31:0>(v4057) & extract<31:0>(v3985))
  t364 = extract<63:56>(v4060)
  t365 = extract<55:48>(v4060)
  t366 = extract<47:40>(v4060)
  t367 = extract<39:32>(v4060)
  t368 = extract<31:24>(v4059)
  t369 = extract<23:16>(v4059)
  t370 = extract<15:8>(v4059)
  t371 = (v4370 - v4377)
  t372 = extract<63:56>(v4464)
  t373 = extract<55:48>(v4464)
  t374 = extract<47:40>(v4464)
  t375 = extract<39:32>(v4464)
  t376 = extract<31:24>(v4464)
  t377 = extract<23:16>(v4464)
  t378 = extract<15:8>(v4464)
  t379 = extract<63:56>(v4556)
  t380 = extract<55:48>(v4556)
  t381 = extract<47:40>(v4556)
  t382 = extract<39:32>(v4556)
  t383 = extract<31:24>(v4556)
  t384 = extract<23:16>(v4556)
  t385 = extract<15:8>(v4556)
  t386 = extract<63:56>(v3082)
  t387 = extract<55:48>(v3082)
  t388 = extract<47:40>(v3082)
  t389 = extract<39:32>(v3082)
  t390 = extract<31:24>(v3082)
  t391 = extract<23:16>(v3082)
  t392 = extract<15:8>(v3082)
  t393 = (v5374 - v5381)
  t394 = extract<63:56>(v5539)
  t395 = extract<55:48>(v5539)
  t396 = extract<47:40>(v5539)
  t397 = extract<39:32>(v5539)
  t398 = extract<31:24>(v5539)
  t399 = extract<23:16>(v5539)
  t400 = extract<15:8>(v5539)
  t401 = extract<31:0>(v5558)
  t402 = (v5560 & 0x7378f441)
  t403 = (v5563 + v5563)
  t404 = (extract<31:0>(v5626) & 0x3b414c5e)
  t405 = (v5610 - v5603)
  t406 = (extract<31:0>(v5656) | v5633)
  t407 = (v5603 - v5596)
  t408 = (extract<31:0>(v5619) + zext<?>(v5668))
  t409 = (v5674 - v5658)
  t410 = (v5683 + 0x1da0a62f)
  t411 = extract<63:56>(v5993)
  t412 = extract<55:48>(v5993)
  t413 = extract<47:40>(v5993)
  t414 = extract<39:32>(v5993)
  t415 = extract<31:24>(v5993)
  t416 = extract<23:16>(v5993)
  t417 = extract<15:8>(v5993)
  t418 = extract<63:56>(v5840)
  t419 = extract<55:48>(v5840)
  t420 = extract<47:40>(v5840)
  t421 = extract<39:32>(v5840)
  t422 = extract<31:24>(v5840)
  t423 = extract<23:16>(v5840)
  t424 = extract<15:8>(v5840)
  t425 = extract<63:56>(v5955)
  t426 = extract<55:48>(v5955)
  t427 = extract<47:40>(v5955)
  t428 = extract<39:32>(v5955)
  t429 = extract<31:24>(v5955)
  t430 = extract<23:16>(v5955)
  t431 = extract<15:8>(v5955)
  t432 = extract<63:56>(v6068)
  t433 = extract<55:48>(v6068)
  t434 = extract<47:40>(v6068)
  t435 = extract<39:32>(v6068)
  t436 = extract<31:24>(v6068)
  t437 = extract<23:16>(v6068)
  t438 = extract<15:8>(v6068)
  t439 = extract<63:56>(v6218)
  t440 = extract<55:48>(v6218)
  t441 = extract<47:40>(v6218)
  t442 = extract<39:32>(v6218)
  t443 = extract<31:24>(v6218)
  t444 = extract<23:16>(v6218)
  t445 = extract<15:8>(v6218)
  t446 = extract<63:56>(v6299)
  t447 = extract<55:48>(v6299)
  t448 = extract<47:40>(v6299)
  t449 = extract<39:32>(v6299)
  t450 = extract<31:24>(v6299)
  t451 = extract<23:16>(v6299)
  t452 = extract<15:8>(v6299)
  t453 = extract<63:56>(v6328)
  t454 = extract<55:48>(v6328)
  t455 = extract<47:40>(v6328)
  t456 = extract<39:32>(v6328)
  t457 = extract<31:24>(v6328)
  t458 = extract<23:16>(v6328)
  t459 = extract<15:8>(v6328)
  t460 = extract<63:56>(v6585)
  t461 = extract<55:48>(v6585)
  t462 = extract<47:40>(v6585)
  t463 = extract<39:32>(v6585)
  t464 = extract<31:24>(v6585)
  t465 = extract<23:16>(v6585)
  t466 = extract<15:8>(v6585)
  t467 = extract<63:56>(v6561)
  t468 = extract<55:48>(v6561)
  t469 = extract<47:40>(v6561)
  t470 = extract<39:32>(v6561)
  t471 = extract<31:24>(v6561)
  t472 = extract<23:16>(v6561)
  t473 = extract<15:8>(v6561)
  t474 = extract<63:56>(v6583)
  t475 = extract<55:48>(v6583)
  t476 = extract<47:40>(v6583)
  t477 = extract<39:32>(v6583)
  t478 = extract<31:24>(v6583)
  t479 = extract<23:16>(v6583)
  t480 = extract<15:8>(v6583)
  t481 = extract<63:56>(v6569)
  t482 = extract<55:48>(v6569)
  t483 = extract<47:40>(v6569)
  t484 = extract<39:32>(v6569)
  t485 = extract<31:24>(v6569)
  t486 = extract<23:16>(v6569)
  t487 = extract<15:8>(v6569)
  t488 = extract<63:56>(v6601)
  t489 = extract<55:48>(v6601)
  t490 = extract<47:40>(v6601)
  t491 = extract<39:32>(v6601)
  t492 = extract<31:24>(v6601)
  t493 = extract<23:16>(v6601)
  t494 = extract<15:8>(v6601)
  t495 = extract<63:56>(v6591)
  t496 = extract<55:48>(v6591)
  t497 = extract<47:40>(v6591)
  t498 = extract<39:32>(v6591)
  t499 = extract<31:24>(v6591)
  t500 = extract<23:16>(v6591)
  t501 = extract<15:8>(v6591)
  t502 = extract<63:56>(v6599)
  t503 = extract<55:48>(v6599)
  t504 = extract<47:40>(v6599)
  t505 = extract<39:32>(v6599)
  t506 = extract<31:24>(v6599)
  t507 = extract<23:16>(v6599)
  t508 = extract<15:8>(v6599)
  t509 = -(v6605)
  t510 = extract<63:56>(v6810)
  t511 = extract<55:48>(v6810)
  t512 = extract<47:40>(v6810)
  t513 = extract<39:32>(v6810)
  t514 = extract<31:24>(v6810)
  t515 = extract<23:16>(v6810)
  t516 = extract<15:8>(v6810)
  t517 = extract<63:56>(v6836)
  t518 = extract<55:48>(v6836)
  t519 = extract<47:40>(v6836)
  t520 = extract<39:32>(v6836)
  t521 = extract<31:24>(v6836)
  t522 = extract<23:16>(v6836)
  t523 = extract<15:8>(v6836)
  t524 = extract<63:56>(v6884)
  t525 = extract<55:48>(v6884)
  t526 = extract<47:40>(v6884)
  t527 = extract<39:32>(v6884)
  t528 = extract<31:24>(v6884)
  t529 = extract<23:16>(v6884)
  t530 = extract<15:8>(v6884)
  t531 = extract<63:56>(v6788)
  t532 = extract<55:48>(v6788)
  t533 = extract<47:40>(v6788)
  t534 = extract<39:32>(v6788)
  t535 = extract<31:24>(v6788)
  t536 = extract<23:16>(v6788)
  t537 = extract<15:8>(v6788)
  t538 = -(v6775)
  t539 = (extract<31:0>(v6788) * 0xc87a45c3)
  t540 = (v6986 ^ 0xa1ec6e9c)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14205c9b3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141cfa5e9: mov rbp, rsp
    rbp = v2783;

    // 0x141cfa5f3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141cfa5fb: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x141cfa633: mov r11, rcx
    r11 = v2860;

    // 0x141cfa648: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x141cfa663: mov r10, rdi
    r10 = v2902;

    // 0x141cfa674: mov rdi, rcx
    rdi = v2917;

    // 0x141cfa677: sub rdi, r9
    rdi = t1;

    // 0x141cfa67a: mov rdx, rdi
    rdx = v2921;

    // 0x141cfa67d: sub rdx, rsi
    rdx = t2;

    // 0x141cfa68a: add r8, rdx
    r8 = t3;

    // 0x141cfa68d: mov rdx, r10
    rdx = v2904;

    // 0x141cfa690: or rdx, r11
    rdx = v2949;

    // 0x141cfa693: mov r10, r11
    r10 = v2862;

    // 0x141cfa69a: imul r8, rdx
    r8 = v2941;

    // 0x141cfa69e: add rsi, r9
    rsi = t4;

    // 0x141cfa6a8: add rsi, r8
    rsi = t5;

    // 0x141cfa6ab: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x141cfa6b7: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x141cfa6c0: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141cfa6c8: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x141cfa6d7: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x141cfa6e3: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x141cfa6f2: mov r11, r12
    r11 = v2673;

    // 0x141cfa6fc: mov r12, qword ptr [r12 + 0x158]
    r12 = v2059;

    // 0x141cfa704: mov r8, qword ptr [r11 + 0x170]
    r8 = v2049;

    // 0x141cfa712: mov r8, qword ptr [r11 + 0x198]
    r8 = v2729;

    // 0x141cfa73b: sub rdi, rsi
    rdi = t6;

    // 0x141cfa748: add r8, rdi
    r8 = t7;

    // 0x141cfa74b: imul r8, rdx
    r8 = v3138;

    // 0x141cfa74f: add rsi, r9
    rsi = t8;

    // 0x141cfa752: add rsi, r8
    rsi = t9;

    // 0x141cfa776: mov r8, r9
    r8 = v3168;

    // 0x141cfa779: mov r11, r9
    r11 = v3168;

    // 0x141cfa79a: or rsi, r8
    rsi = v3183;

    // 0x141cfa79d: mov r8, r11
    r8 = v3192;

    // 0x141cfa7bc: or rdi, r8
    rdi = v3285;

    // 0x141cfa7bf: mov r8, rdi
    r8 = v3299;

    // 0x141cfa7d3: mov r9, rcx
    r9 = v2917;

    // 0x141cfa7d9: mov rdi, rcx
    rdi = v3330;

    // 0x141cfa7ef: imul r9, rdx
    r9 = v3358;

    // 0x141cfa7fa: imul rsi, rdx
    rsi = v3350;

    // 0x141cfa82b: mov r8, rdi
    r8 = v3432;

    // 0x141cfa866: add r11, rdi
    r11 = v3501;

    // 0x141cfa89a: sub rcx, rsi
    rcx = v3561;

    // 0x141cfa8ad: add rdi, rsi
    rdi = v3587;

    // 0x141cfa8b4: add rdi, rdx
    rdi = v3595;

    // 0x141cfa8fc: add rdx, rsi
    rdx = v3672;

    // 0x141cfa910: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3015;

    // 0x141cfa914: mov rdi, rsi
    rdi = v3705;

    // 0x141cfa917: xor rdi, rdx
    rdi = t10;

    // 0x141cfa91a: imul rdi, rdx
    rdi = t11;

    // 0x141cfa91e: mov rcx, rdi
    rcx = v3716;

    // 0x141cfa921: shr rcx, 0x3c
    rcx = t12;

    // 0x141cfa925: mov r10, rdi
    r10 = v3716;

    // 0x141cfa928: shr r10, 0x20
    r10 = t13;

    // 0x141cfa92c: shr r10, cl
    r10 = t14;

    // 0x141cfa939: mov r9, rsi
    r9 = v3705;

    // 0x141cfa93c: mov rbx, rsi
    rbx = v3705;

    // 0x141cfa93f: xor r9, r8
    r9 = t15;

    // 0x141cfa942: imul r9, r8
    r9 = t16;

    // 0x141cfa946: mov rcx, r9
    rcx = v3758;

    // 0x141cfa949: shr rcx, 0x3c
    rcx = t17;

    // 0x141cfa94d: mov rsi, r9
    rsi = v3758;

    // 0x141cfa950: shr rsi, 0x20
    rsi = t18;

    // 0x141cfa954: shr rsi, cl
    rsi = t19;

    // 0x141cfa957: xor r10, rdi
    r10 = t20;

    // 0x141cfa95a: imul r10, rdx
    r10 = t21;

    // 0x141cfa95e: xor rsi, r9
    rsi = t22;

    // 0x141cfa961: imul rsi, r8
    rsi = t23;

    // 0x141cfa96f: mov r8, rbx
    r8 = v3749;

    // 0x141cfa972: xor r8, rdi
    r8 = t24;

    // 0x141cfa975: imul r8, rdi
    r8 = t25;

    // 0x141cfa979: mov rcx, r8
    rcx = v3820;

    // 0x141cfa97c: shr rcx, 0x3c
    rcx = t26;

    // 0x141cfa980: mov rdx, r8
    rdx = v3820;

    // 0x141cfa983: shr rdx, 0x20
    rdx = t27;

    // 0x141cfa987: shr rdx, cl
    rdx = t28;

    // 0x141cfa98a: xor rdx, r8
    rdx = t29;

    // 0x141cfa98d: imul rdx, rdi
    rdx = t30;

    // 0x141cfa991: xor rdx, rsi
    rdx = t31;

    // 0x141cfa99e: mov r8, rbx
    r8 = v3749;

    // 0x141cfa9a1: xor r8, rdi
    r8 = t32;

    // 0x141cfa9a4: imul r8, rdi
    r8 = t33;

    // 0x141cfa9a8: mov rcx, r8
    rcx = v3878;

    // 0x141cfa9ab: shr rcx, 0x3c
    rcx = t34;

    // 0x141cfa9af: mov r9, r8
    r9 = v3878;

    // 0x141cfa9b2: shr r9, 0x20
    r9 = t35;

    // 0x141cfa9b6: shr r9, cl
    r9 = t36;

    // 0x141cfa9c3: xor rcx, rdx
    rcx = t37;

    // 0x141cfa9c6: xor r9, r8
    r9 = t38;

    // 0x141cfa9c9: imul r9, rdi
    r9 = t39;

    // 0x141cfa9cd: xor r9, rsi
    r9 = t40;

    // 0x141cfa9da: xor r8, r9
    r8 = t41;

    // 0x141cfa9dd: xor r10, rsi
    r10 = t42;

    // 0x141cfa9f1: add rdx, r10
    rdx = t43;

    // 0x141cfa9f6: or r8, rcx
    r8 = t44;

    // 0x141cfa9f9: sete dil
    rdi = t45;

    // 0x141cfaa07: mov r9, rbx
    r9 = v3749;

    // 0x141cfaa0a: xor r9, r8
    r9 = t46;

    // 0x141cfaa0d: imul r9, r8
    r9 = t47;

    // 0x141cfaa11: mov rcx, r9
    rcx = v3998;

    // 0x141cfaa14: shr rcx, 0x3c
    rcx = t48;

    // 0x141cfaa18: mov r10, r9
    r10 = v3998;

    // 0x141cfaa1b: shr r10, 0x20
    r10 = t49;

    // 0x141cfaa1f: shr r10, cl
    r10 = t50;

    // 0x141cfaa22: xor r10, r9
    r10 = t51;

    // 0x141cfaa25: imul r10, r8
    r10 = t52;

    // 0x141cfaa29: xor r10, rsi
    r10 = t53;

    // 0x141cfaa3e: sete cl
    rcx = t54;

    // 0x141cfaa41: and ecx, edi
    rcx = t55;

    // 0x141cfaa43: mov r15, rcx
    r15 = v4060;

    // 0x141cfaa54: mov r8, r12
    r8 = v3082;

    // 0x141cfaa57: xor r8, rdi
    r8 = t56;

    // 0x141cfaa5a: imul r8, rdi
    r8 = t57;

    // 0x141cfaa5e: mov rcx, r8
    rcx = v4091;

    // 0x141cfaa61: shr rcx, 0x3c
    rcx = t58;

    // 0x141cfaa65: mov rsi, r8
    rsi = v4091;

    // 0x141cfaa68: shr rsi, 0x20
    rsi = t59;

    // 0x141cfaa6c: shr rsi, cl
    rsi = t60;

    // 0x141cfaa79: mov r10, r12
    r10 = v3082;

    // 0x141cfaa7c: xor r10, r9
    r10 = t61;

    // 0x141cfaa7f: imul r10, r9
    r10 = t62;

    // 0x141cfaa83: mov rcx, r10
    rcx = v4131;

    // 0x141cfaa86: shr rcx, 0x3c
    rcx = t63;

    // 0x141cfaa8a: mov rbx, r10
    rbx = v4131;

    // 0x141cfaa8d: shr rbx, 0x20
    rbx = t64;

    // 0x141cfaa91: shr rbx, cl
    rbx = t65;

    // 0x141cfaa94: xor rsi, r8
    rsi = t66;

    // 0x141cfaa97: imul rsi, rdi
    rsi = t67;

    // 0x141cfaa9b: xor rbx, r10
    rbx = t68;

    // 0x141cfaa9e: imul rbx, r9
    rbx = t69;

    // 0x141cfaaa2: xor rbx, rsi
    rbx = t70;

    // 0x141cfaaaf: xor r8, rbx
    r8 = t71;

    // 0x141cfaabc: mov r9, r12
    r9 = v3082;

    // 0x141cfaabf: xor r9, rdi
    r9 = t72;

    // 0x141cfaac2: imul r9, rdi
    r9 = t73;

    // 0x141cfaac6: mov rcx, r9
    rcx = v4209;

    // 0x141cfaac9: shr rcx, 0x3c
    rcx = t74;

    // 0x141cfaacd: mov r10, r9
    r10 = v4209;

    // 0x141cfaad0: shr r10, 0x20
    r10 = t75;

    // 0x141cfaad4: shr r10, cl
    r10 = t76;

    // 0x141cfaad7: xor r10, r9
    r10 = t77;

    // 0x141cfaada: imul r10, rdi
    r10 = t78;

    // 0x141cfaade: xor r10, rsi
    r10 = t79;

    // 0x141cfaaeb: xor rcx, r10
    rcx = t80;

    // 0x141cfaaee: imul rdx, r15
    rdx = t81;

    // 0x141cfab06: sub rdi, rdx
    rdi = t82;

    // 0x141cfab0d: or rcx, r8
    rcx = t83;

    // 0x141cfab10: sete bl
    rbx = t84;

    // 0x141cfab1d: mov r9, r12
    r9 = v3082;

    // 0x141cfab20: xor r9, r8
    r9 = t85;

    // 0x141cfab23: imul r9, r8
    r9 = t86;

    // 0x141cfab27: mov rcx, r9
    rcx = v4323;

    // 0x141cfab2a: shr rcx, 0x3c
    rcx = t87;

    // 0x141cfab2e: mov r10, r9
    r10 = v4323;

    // 0x141cfab31: shr r10, 0x20
    r10 = t88;

    // 0x141cfab35: shr r10, cl
    r10 = t89;

    // 0x141cfab38: xor r10, r9
    r10 = t90;

    // 0x141cfab3b: imul r10, r8
    r10 = t91;

    // 0x141cfab41: xor r10, rsi
    r10 = t92;

    // 0x141cfab56: sete cl
    rcx = t93;

    // 0x141cfab5e: mov r10, rcx
    r10 = v4393;

    // 0x141cfab72: mov r8, r12
    r8 = v3082;

    // 0x141cfab75: xor r8, rax
    r8 = t94;

    // 0x141cfab78: imul r8, rax
    r8 = t95;

    // 0x141cfab7c: mov rcx, r8
    rcx = v4424;

    // 0x141cfab7f: shr rcx, 0x3c
    rcx = t96;

    // 0x141cfab83: mov r9, r8
    r9 = v4424;

    // 0x141cfab86: shr r9, 0x20
    r9 = t97;

    // 0x141cfab8a: shr r9, cl
    r9 = t98;

    // 0x141cfab8d: xor r9, r8
    r9 = t99;

    // 0x141cfab90: imul r9, rax
    r9 = t100;

    // 0x141cfab94: xor r9, rsi
    r9 = t101;

    // 0x141cfab9e: add rdi, rdx
    rdi = v4265;

    // 0x141cfaba1: mov rax, r9
    rax = v4464;

    // 0x141cfaba4: sub rax, rdi
    rax = t102;

    // 0x141cfabb1: add r9, rax
    r9 = t103;

    // 0x141cfabc2: mov r13, qword ptr [rbp - 0x28]
    r13 = v3043;

    // 0x141cfabc6: mov rsi, r13
    rsi = v4516;

    // 0x141cfabc9: xor rsi, rdx
    rsi = v4514;

    // 0x141cfabd0: mov rcx, rsi
    rcx = v4527;

    // 0x141cfabd7: mov rax, rsi
    rax = v4527;

    // 0x141cfabde: shr rax, cl
    rax = v4542;

    // 0x141cfabe1: add r9, rdi
    r9 = v4482;

    // 0x141cfabf5: mov rsi, r13
    rsi = v4516;

    // 0x141cfabf8: xor rsi, rdx
    rsi = v4575;

    // 0x141cfabff: mov rcx, rsi
    rcx = v4586;

    // 0x141cfac06: mov rdi, rsi
    rdi = v4586;

    // 0x141cfac27: mov r8, rcx
    r8 = v4635;

    // 0x141cfac38: mov rsi, r13
    rsi = v4516;

    // 0x141cfac3b: xor rsi, rdx
    rsi = v4655;

    // 0x141cfac42: mov rcx, rsi
    rcx = v4666;

    // 0x141cfac49: mov rdi, rsi
    rdi = v4666;

    // 0x141cfac50: shr rdi, cl
    rdi = v4681;

    // 0x141cfac81: mov r10, qword ptr [rbp - 0x10]
    r10 = v2862;

    // 0x141cfac92: sub rsi, r9
    rsi = t104;

    // 0x141cfaca0: mov r15, rsi
    r15 = v4791;

    // 0x141cfaca3: mov rcx, r8
    rcx = v4642;

    // 0x141cfaca9: sete bl
    rbx = t105;

    // 0x141cfacb6: mov rsi, r13
    rsi = v4516;

    // 0x141cfacb9: xor rsi, rdx
    rsi = v4808;

    // 0x141cfacc0: mov rcx, rsi
    rcx = v4819;

    // 0x141cfacc7: mov rdi, rsi
    rdi = v4819;

    // 0x141cfacd1: and bl, r10b
    rbx = t105;

    // 0x141cfacf4: mov r8, rcx
    r8 = v4900;

    // 0x141cfad01: mov rdi, r13
    rdi = v4516;

    // 0x141cfad04: xor rdi, rsi
    rdi = v4904;

    // 0x141cfad0b: mov rcx, rdi
    rcx = v4915;

    // 0x141cfad12: mov rdx, rdi
    rdx = v4915;

    // 0x141cfad22: mov rbx, r8
    rbx = v4946;

    // 0x141cfad33: sub rdx, r9
    rdx = t106;

    // 0x141cfad3a: sub rdx, r15
    rdx = v4984;

    // 0x141cfad4b: mov rsi, r12
    rsi = v3082;

    // 0x141cfad4e: xor rsi, rax
    rsi = t107;

    // 0x141cfad51: imul rsi, rax
    rsi = t108;

    // 0x141cfad55: mov rcx, rsi
    rcx = v5033;

    // 0x141cfad58: shr rcx, 0x3c
    rcx = t109;

    // 0x141cfad5c: mov r13, rsi
    r13 = v5033;

    // 0x141cfad5f: shr r13, 0x20
    r13 = t110;

    // 0x141cfad63: shr r13, cl
    r13 = t111;

    // 0x141cfad70: add r8, rdx
    r8 = t112;

    // 0x141cfad73: xor r13, rsi
    r13 = t113;

    // 0x141cfad76: imul r13, rax
    r13 = t114;

    // 0x141cfad84: mov rdx, r12
    rdx = v3082;

    // 0x141cfad87: xor rdx, rax
    rdx = t115;

    // 0x141cfad8a: imul rdx, rax
    rdx = t116;

    // 0x141cfad8e: mov rcx, rdx
    rcx = v5094;

    // 0x141cfad91: shr rcx, 0x3c
    rcx = t117;

    // 0x141cfad95: mov rsi, rdx
    rsi = v5094;

    // 0x141cfad98: shr rsi, 0x20
    rsi = t118;

    // 0x141cfad9c: shr rsi, cl
    rsi = t119;

    // 0x141cfad9f: xor rsi, rdx
    rsi = t120;

    // 0x141cfada2: imul rsi, rax
    rsi = t121;

    // 0x141cfada6: xor rsi, r13
    rsi = t122;

    // 0x141cfadb3: xor rdx, rsi
    rdx = t123;

    // 0x141cfadc0: mov rsi, r12
    rsi = v3082;

    // 0x141cfadc7: xor rsi, rax
    rsi = t124;

    // 0x141cfadca: imul rsi, rax
    rsi = t125;

    // 0x141cfadce: mov rcx, rsi
    rcx = v5172;

    // 0x141cfadd1: shr rcx, 0x3c
    rcx = t126;

    // 0x141cfadd5: mov r10, rsi
    r10 = v5172;

    // 0x141cfadd8: shr r10, 0x20
    r10 = t127;

    // 0x141cfaddc: shr r10, cl
    r10 = t128;

    // 0x141cfaddf: xor r10, rsi
    r10 = t129;

    // 0x141cfade2: imul r10, rax
    r10 = t130;

    // 0x141cfade6: xor r10, r13
    r10 = t131;

    // 0x141cfadf3: xor rcx, r10
    rcx = t132;

    // 0x141cfadfd: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3432;

    // 0x141cfae0b: add rdi, r9
    rdi = v4556;

    // 0x141cfae18: sub rax, rdi
    rax = t133;

    // 0x141cfae27: or rcx, rdx
    rcx = t134;

    // 0x141cfae2a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3299;

    // 0x141cfae2e: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3366;

    // 0x141cfae47: sete dl
    rdx = t135;

    // 0x141cfae54: mov r15, r12
    r15 = v3082;

    // 0x141cfae57: xor r15, rbx
    r15 = t136;

    // 0x141cfae5a: imul r15, rbx
    r15 = t137;

    // 0x141cfae5e: mov rcx, r15
    rcx = v5310;

    // 0x141cfae61: shr rcx, 0x3c
    rcx = t138;

    // 0x141cfae65: mov r14, r15
    r14 = v5310;

    // 0x141cfae68: shr r14, 0x20
    r14 = t139;

    // 0x141cfae6c: shr r14, cl
    r14 = t140;

    // 0x141cfae79: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3607;

    // 0x141cfae80: mov r9, qword ptr [rbp - 0x98]
    r9 = v3684;

    // 0x141cfae8e: xor r14, r15
    r14 = t141;

    // 0x141cfae91: imul r14, rbx
    r14 = t142;

    // 0x141cfae95: xor r14, r13
    r14 = t143;

    // 0x141cfaea7: sete bl
    rbx = t144;

    // 0x141cfaeb4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3082;

    // 0x141cfaeb8: xor rsi, r14
    rsi = t145;

    // 0x141cfaebb: imul rsi, r14
    rsi = t146;

    // 0x141cfaebf: mov rcx, rsi
    rcx = v5411;

    // 0x141cfaec2: shr rcx, 0x3c
    rcx = t147;

    // 0x141cfaec6: mov r15, rsi
    r15 = v5411;

    // 0x141cfaec9: shr r15, 0x20
    r15 = t148;

    // 0x141cfaecd: shr r15, cl
    r15 = t149;

    // 0x141cfaed5: xor r15, rsi
    r15 = t150;

    // 0x141cfaed8: imul r15, r14
    r15 = t151;

    // 0x141cfaedc: xor r15, r13
    r15 = t152;

    // 0x141cfaedf: sub r15, qword ptr [rbp - 0x58]
    r15 = t153;

    // 0x141cfaee3: sub r15, qword ptr [rbp - 0x60]
    r15 = v5467;

    // 0x141cfaee7: sub r15, r8
    r15 = v5475;

    // 0x141cfaeea: sub r15, rax
    r15 = v5483;

    // 0x141cfaef7: add rdx, r15
    rdx = t154;

    // 0x141cfaefa: add rdi, qword ptr [rbp - 0x48]
    rdi = t155;

    // 0x141cfaefe: add rdi, rax
    rdi = v5509;

    // 0x141cfaf0f: add rdi, rax
    rdi = t156;

    // 0x141cfaf12: add rdi, rdx
    rdi = v5531;

    // 0x141cfaf19: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3015;

    // 0x141cfaf1d: mov eax, ecx
    rax = t157;

    // 0x141cfaf1f: and eax, 0x7378f441
    rax = t158;

    // 0x141cfaf24: add eax, eax
    rax = t159;

    // 0x141cfaf26: lea rdx, [rcx + 0x7378f441]
    rdx = t160;

    // 0x141cfaf2d: mov rdi, rdx
    rdi = v5580;

    // 0x141cfaf30: sub rdx, rax
    rdx = t161;

    // 0x141cfaf3d: mov r8, rcx
    r8 = v5558;

    // 0x141cfaf40: and r8, rax
    r8 = t162;

    // 0x141cfaf43: and rdi, rax
    rdi = t163;

    // 0x141cfaf46: and rdx, rax
    rdx = t164;

    // 0x141cfaf49: mov rax, rcx
    rax = v5558;

    // 0x141cfaf4c: shr rax, 0x22
    rax = t165;

    // 0x141cfaf50: shr rcx, 0x21
    rcx = t166;

    // 0x141cfaf54: and ecx, 0x3b414c5e
    rcx = t167;

    // 0x141cfaf60: seta r9b
    r9 = t168;

    // 0x141cfaf64: or r9d, ecx
    r9 = t169;

    // 0x141cfaf6a: adc eax, 0
    rax = t170;

    // 0x141cfaf6d: sub eax, r9d
    rax = t171;

    // 0x141cfaf70: add eax, 0x1da0a62f
    rax = t172;

    // 0x141cfaf75: shl rax, 0x22
    rax = t173;

    // 0x141cfaf79: or rax, rdx
    rax = t174;

    // 0x141cfaf7c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4946;

    // 0x141cfaf80: or rcx, qword ptr [rbp - 0x70]
    rcx = v4778;

    // 0x141cfaf84: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3002;

    // 0x141cfaf8b: sub r8, rax
    r8 = t175;

    // 0x141cfaf8e: mov rdx, r8
    rdx = v5726;

    // 0x141cfaf91: imul rdx, qword ptr [rbp - 0x38]
    rdx = t176;

    // 0x141cfaf96: sub r10, rax
    r10 = t177;

    // 0x141cfaf99: lea rdi, [rdx + rax]
    rdi = t178;

    // 0x141cfaf9d: sub r10, rdx
    r10 = t179;

    // 0x141cfafa0: sub r8, rdx
    r8 = t180;

    // 0x141cfafa8: add rdi, r10
    rdi = v5748;

    // 0x141cfafab: sub r8, r10
    r8 = v5758;

    // 0x141cfafae: mov r12, qword ptr [rbp - 0x20]
    r12 = v5263;

    // 0x141cfafb2: mov rdx, r12
    rdx = v5786;

    // 0x141cfafb5: or rdx, rbx
    rdx = v5442;

    // 0x141cfafb8: mov rax, rcx
    rax = v5717;

    // 0x141cfafbb: mov r10, rcx
    r10 = v5717;

    // 0x141cfafc2: or rax, rdx
    rax = v5790;

    // 0x141cfafc5: mov r14, qword ptr [rbp - 0x90]
    r14 = v4393;

    // 0x141cfafcc: or rax, r14
    rax = v5819;

    // 0x141cfafd3: add r8, rdi
    r8 = v5770;

    // 0x141cfafd6: mov rcx, r8
    rcx = v5832;

    // 0x141cfafd9: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3168;

    // 0x141cfafe0: mov r15, qword ptr [rbp - 0x28]
    r15 = v3043;

    // 0x141cfafe4: sub r15, r8
    r15 = v5844;

    // 0x141cfaff0: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2902;

    // 0x141cfaff7: or r9, rdi
    r9 = v5865;

    // 0x141cfaffa: or r9, r12
    r9 = v5867;

    // 0x141cfaffd: or r9, rbx
    r9 = v5874;

    // 0x141cfb000: or r9, r10
    r9 = v5881;

    // 0x141cfb003: or r9, r14
    r9 = v5888;

    // 0x141cfb00a: add r9, r8
    r9 = v5842;

    // 0x141cfb00d: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3402;

    // 0x141cfb014: or r8, rdi
    r8 = v5914;

    // 0x141cfb017: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3056;

    // 0x141cfb01e: sub rdi, r11
    rdi = v5923;

    // 0x141cfb021: or r8, rbx
    r8 = v5916;

    // 0x141cfb024: imul r8, rdi
    r8 = v5925;

    // 0x141cfb028: mov rdi, r8
    rdi = v5940;

    // 0x141cfb02b: mov r12, qword ptr [rbp - 0x78]
    r12 = v4882;

    // 0x141cfb033: add rdi, r11
    rdi = v5944;

    // 0x141cfb036: mov r15, qword ptr [rbp - 0xf0]
    r15 = v2883;

    // 0x141cfb03d: mov r13, qword ptr [rbp - 0x108]
    r13 = v3097;

    // 0x141cfb044: sub r15, r13
    r15 = t181;

    // 0x141cfb047: mov r8b, byte ptr [rbp - 2]
    r8 = t182;

    // 0x141cfb055: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x141cfb05c: mov r10, qword ptr [rbp - 0x18]
    r10 = v5539;

    // 0x141cfb079: setne dil
    rdi = t183;

    // 0x141cfb07d: or dil, r8b
    rdi = t183;

    // 0x141cfb080: and dil, sil
    rdi = t183;

    // 0x141cfb087: or rsi, rdx
    rsi = v6055;

    // 0x141cfb08a: imul rsi, r15
    rsi = v5967;

    // 0x141cfb08e: add rsi, r13
    rsi = t184;

    // 0x141cfb0ae: mov r15, qword ptr [rbp - 0x118]
    r15 = v3084;

    // 0x141cfb0b5: sub r15, rsi
    r15 = t185;

    // 0x141cfb0c2: add r15, r8
    r15 = t186;

    // 0x141cfb0cf: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4060;

    // 0x141cfb0d3: imul rdx, rdi
    rdx = t187;

    // 0x141cfb0e1: imul r9, rdi
    r9 = t188;

    // 0x141cfb0e5: imul rdi, r15
    rdi = t189;

    // 0x141cfb0ec: sub r11, rdi
    r11 = t190;

    // 0x141cfb0ef: add r11, r8
    r11 = t191;

    // 0x141cfb0f2: mov r13, qword ptr [rbp - 0x40]
    r13 = v4271;

    // 0x141cfb0fa: sub r15, rdi
    r15 = t192;

    // 0x141cfb0fd: sub r15, r11
    r15 = v6172;

    // 0x141cfb104: add rdi, rsi
    rdi = t193;

    // 0x141cfb107: add rdi, r11
    rdi = v6192;

    // 0x141cfb114: add rax, rdi
    rax = t194;

    // 0x141cfb117: add rax, r15
    rax = v6210;

    // 0x141cfb122: mov r8, qword ptr [rbp - 0x48]
    r8 = v2805;

    // 0x141cfb126: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3943;

    // 0x141cfb12d: lea rax, [r8 + rcx]
    rax = t195;

    // 0x141cfb13b: sub rsi, rax
    rsi = t196;

    // 0x141cfb142: add rcx, rsi
    rcx = v6239;

    // 0x141cfb14f: sub rdi, rcx
    rdi = t197;

    // 0x141cfb152: add rsi, rax
    rsi = v6241;

    // 0x141cfb15f: add rax, rsi
    rax = t198;

    // 0x141cfb162: mov r11, qword ptr [rbp - 0x20]
    r11 = v5263;

    // 0x141cfb16a: add rax, rdi
    rax = v6285;

    // 0x141cfb182: add rax, qword ptr [rbp - 0xb0]
    rax = t199;

    // 0x141cfb19b: add rax, r9
    rax = t200;

    // 0x141cfb1a2: sub r9, rax
    r9 = v6134;

    // 0x141cfb1af: add rcx, r9
    rcx = t201;

    // 0x141cfb1b2: add rcx, 0x125ce
    rcx = t202;

    // 0x141cfb1bd: sub r9, rcx
    r9 = v6361;

    // 0x141cfb1ca: add rsi, r9
    rsi = t203;

    // 0x141cfb1d2: sub r9, rsi
    r9 = v6391;

    // 0x141cfb1df: add rdi, r9
    rdi = t204;

    // 0x141cfb1e6: sub r9, rdi
    r9 = v6413;

    // 0x141cfb1f3: add r8, r9
    r8 = t205;

    // 0x141cfb1fa: add rdx, qword ptr [rbp - 0x100]
    rdx = t206;

    // 0x141cfb201: add rdx, rax
    rdx = v6457;

    // 0x141cfb204: add rdx, rcx
    rdx = v6465;

    // 0x141cfb207: add rdx, rsi
    rdx = v6473;

    // 0x141cfb20a: add rdx, rdi
    rdx = v6481;

    // 0x141cfb20d: add rdx, r8
    rdx = v6489;

    // 0x141cfb21a: add rax, rdx
    rax = t207;

    // 0x141cfb21d: add rax, r10
    rax = t208;

    // 0x141cfb227: pop rbp
    rbp = v2057;

    // 0x140429bde: mov rsp, r12
    rsp = v5991;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5840;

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
    rax = v5906;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v5955;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6068;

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
    rdx = v6218;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140222df7: sub rsp, 0x48
    rsp = 0x7fff001fef70;

    // 0x140222dfb: mov rax, rcx
    rax = v6549;

    // 0x140222dfe: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140222e08: imul rcx, r8
    rcx = t209;

    // 0x140222e0c: mov r9, rcx
    r9 = v6735;

    // 0x140222e0f: shr r9, 0x20
    r9 = t210;

    // 0x140222e13: mov r10, rcx
    r10 = v6735;

    // 0x140222e16: shr rcx, 0x3c
    rcx = t211;

    // 0x140222e1a: shr r9, cl
    r9 = t212;

    // 0x140222e1d: mov rdi, qword ptr [rdx]
    rdi = 0x0;

    // 0x140222e29: mov rsi, rdx
    rsi = v6605;

    // 0x140222e2c: xor r10, r9
    r10 = t213;

    // 0x140222e2f: imul r10, r8
    r10 = t214;

    // 0x140222e33: xor r10, rax
    r10 = t215;

    // 0x140222e40: imul rcx, r10
    rcx = t216;

    // 0x140222e4e: xor rdx, rax
    rdx = t217;

    // 0x140222e51: xor rdx, rcx
    rdx = t218;

    // 0x140222e63: imul rcx, r10
    rcx = t219;

    // 0x140222e71: xor rdx, rcx
    rdx = t220;

    // 0x140222e83: imul rcx, r10
    rcx = t221;

    // 0x140222e91: imul rdx, r10
    rdx = t222;

    // 0x140222e9f: xor r14, rax
    r14 = t223;

    // 0x140222ea2: xor r14, rdx
    r14 = t224;

    // 0x140222eaf: xor rax, rcx
    rax = t225;

    // 0x140222ec1: imul rax, r10
    rax = t226;

    // 0x140222ecc: sub r12, rax
    r12 = t227;

    // 0x140222ed9: imul rax, r10
    rax = t228;

    // 0x140222ee4: sub r13, rax
    r13 = t229;

    // 0x140222ef1: imul rax, r10
    rax = t230;

    // 0x140222efc: sub rbx, rax
    rbx = t231;

    // 0x140222f0e: imul rax, r10
    rax = t232;

    // 0x140222f19: sub rbp, rax
    rbp = t233;

    // 0x140222f93: imul ecx, dword ptr [rsp + 0x28], 0xc87a45c3
    rcx = t234;

    // 0x140222f9b: xor ecx, 0xa1ec6e9c
    rcx = t235;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t236;
    *(uint8_t*)0x7fff001fee4e = t237;
    *(uint8_t*)0x7fff001fee4d = t238;
    *(uint8_t*)0x7fff001fee4c = t239;
    *(uint8_t*)0x7fff001fee4b = t240;
    *(uint8_t*)0x7fff001fee4a = t241;
    *(uint8_t*)0x7fff001fee49 = t242;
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
    *(uint8_t*)0x7fff001fee77 = t243;
    *(uint8_t*)0x7fff001fee76 = t244;
    *(uint8_t*)0x7fff001fee75 = t245;
    *(uint8_t*)0x7fff001fee74 = t246;
    *(uint8_t*)0x7fff001fee73 = t247;
    *(uint8_t*)0x7fff001fee72 = t248;
    *(uint8_t*)0x7fff001fee71 = t249;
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
    *(uint8_t*)0x7fff001fee97 = t250;
    *(uint8_t*)0x7fff001fee96 = t251;
    *(uint8_t*)0x7fff001fee95 = t252;
    *(uint8_t*)0x7fff001fee94 = t253;
    *(uint8_t*)0x7fff001fee93 = t254;
    *(uint8_t*)0x7fff001fee92 = t255;
    *(uint8_t*)0x7fff001fee91 = t256;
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
    *(uint8_t*)0x7fff001feecf = t257;
    *(uint8_t*)0x7fff001feece = t258;
    *(uint8_t*)0x7fff001feecd = t259;
    *(uint8_t*)0x7fff001feecc = t260;
    *(uint8_t*)0x7fff001feecb = t261;
    *(uint8_t*)0x7fff001feeca = t262;
    *(uint8_t*)0x7fff001feec9 = t263;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t264;
    *(uint8_t*)0x7fff001fee26 = t265;
    *(uint8_t*)0x7fff001fee25 = t266;
    *(uint8_t*)0x7fff001fee24 = t267;
    *(uint8_t*)0x7fff001fee23 = t268;
    *(uint8_t*)0x7fff001fee22 = t269;
    *(uint8_t*)0x7fff001fee21 = t270;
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
    *(uint8_t*)0x7fff001fef2f = t271;
    *(uint8_t*)0x7fff001fef2e = t272;
    *(uint8_t*)0x7fff001fef2d = t273;
    *(uint8_t*)0x7fff001fef2c = t274;
    *(uint8_t*)0x7fff001fef2b = t275;
    *(uint8_t*)0x7fff001fef2a = t276;
    *(uint8_t*)0x7fff001fef29 = t277;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t278;
    *(uint8_t*)0x7fff001fef3e = t279;
    *(uint8_t*)0x7fff001fef3d = t280;
    *(uint8_t*)0x7fff001fef3c = t281;
    *(uint8_t*)0x7fff001fef3b = t282;
    *(uint8_t*)0x7fff001fef3a = t283;
    *(uint8_t*)0x7fff001fef39 = t284;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t285;
    *(uint8_t*)0x7fff001fef46 = t286;
    *(uint8_t*)0x7fff001fef45 = t287;
    *(uint8_t*)0x7fff001fef44 = t288;
    *(uint8_t*)0x7fff001fef43 = t289;
    *(uint8_t*)0x7fff001fef42 = t290;
    *(uint8_t*)0x7fff001fef41 = t291;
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
    *(uint8_t*)0x7fff001fef67 = t292;
    *(uint8_t*)0x7fff001fef66 = t293;
    *(uint8_t*)0x7fff001fef65 = t294;
    *(uint8_t*)0x7fff001fef64 = t295;
    *(uint8_t*)0x7fff001fef63 = t296;
    *(uint8_t*)0x7fff001fef62 = t297;
    *(uint8_t*)0x7fff001fef61 = t298;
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
    *(uint8_t*)0x7fff001fef97 = t299;
    *(uint8_t*)0x7fff001fef96 = t300;
    *(uint8_t*)0x7fff001fef95 = t301;
    *(uint8_t*)0x7fff001fef94 = t302;
    *(uint8_t*)0x7fff001fef93 = t303;
    *(uint8_t*)0x7fff001fef92 = t304;
    *(uint8_t*)0x7fff001fef91 = t305;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t306;
    *(uint8_t*)0x7fff001fef9e = t307;
    *(uint8_t*)0x7fff001fef9d = t308;
    *(uint8_t*)0x7fff001fef9c = t309;
    *(uint8_t*)0x7fff001fef9b = t310;
    *(uint8_t*)0x7fff001fef9a = t311;
    *(uint8_t*)0x7fff001fef99 = t312;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t313;
    *(uint8_t*)0x7fff001fefb6 = t314;
    *(uint8_t*)0x7fff001fefb5 = t315;
    *(uint8_t*)0x7fff001fefb4 = t316;
    *(uint8_t*)0x7fff001fefb3 = t317;
    *(uint8_t*)0x7fff001fefb2 = t318;
    *(uint8_t*)0x7fff001fefb1 = t319;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14049138c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14205c9c4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14205c9d2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14205c9e7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141cfa5e8: push rbp
    *(uint8_t*)0x7fff001fee37 = t292;
    *(uint8_t*)0x7fff001fee36 = t293;
    *(uint8_t*)0x7fff001fee35 = t294;
    *(uint8_t*)0x7fff001fee34 = t295;
    *(uint8_t*)0x7fff001fee33 = t296;
    *(uint8_t*)0x7fff001fee32 = t297;
    *(uint8_t*)0x7fff001fee31 = t298;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141cfa5f7: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xe3;
    *(uint8_t*)0x7fff001fedee = 0xd3;
    *(uint8_t*)0x7fff001feded = 0x97;
    *(uint8_t*)0x7fff001fedec = 0xa0;
    *(uint8_t*)0x7fff001fedeb = 0xdc;
    *(uint8_t*)0x7fff001fedea = 0x2f;
    *(uint8_t*)0x7fff001fede9 = 0xf2;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x141cfa61a: cmp r14, rax
    *(bytes<0>*)<sym> = 0xab0161ce6f6de81d;

    // 0x141cfa61d: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141cfa62d: cmp r14, rax
    *(bytes<0>*)<sym> = 0xab0161ce6f6de81e;

    // 0x141cfa642: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf4db5db67ed333da;

    // 0x141cfa65c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf4db5db67ed333d9;

    // 0x141cfa666: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2902;

    // 0x141cfa696: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2862;

    // 0x141cfa6a1: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t320;
    *(uint8_t*)0x7fff001fed46 = t321;
    *(uint8_t*)0x7fff001fed45 = t322;
    *(uint8_t*)0x7fff001fed44 = t323;
    *(uint8_t*)0x7fff001fed43 = t324;
    *(uint8_t*)0x7fff001fed42 = t325;
    *(uint8_t*)0x7fff001fed41 = t326;
    *(uint64_t*)0x7fff001fed40 = v2883;

    // 0x141cfa6b0: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t327;
    *(uint8_t*)0x7fff001fed56 = t328;
    *(uint8_t*)0x7fff001fed55 = t329;
    *(uint8_t*)0x7fff001fed54 = t330;
    *(uint8_t*)0x7fff001fed53 = t331;
    *(uint8_t*)0x7fff001fed52 = t332;
    *(uint8_t*)0x7fff001fed51 = t333;
    *(uint64_t*)0x7fff001fed50 = v3002;

    // 0x141cfa6bc: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t334;
    *(uint8_t*)0x7fff001fee06 = t335;
    *(uint8_t*)0x7fff001fee05 = t336;
    *(uint8_t*)0x7fff001fee04 = t337;
    *(uint8_t*)0x7fff001fee03 = t338;
    *(uint8_t*)0x7fff001fee02 = t339;
    *(uint8_t*)0x7fff001fee01 = t340;
    *(uint64_t*)0x7fff001fee00 = v3015;

    // 0x141cfa6d0: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v3030;

    // 0x141cfa6df: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3043;

    // 0x141cfa6eb: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t341;
    *(uint8_t*)0x7fff001fed3e = t342;
    *(uint8_t*)0x7fff001fed3d = t343;
    *(uint8_t*)0x7fff001fed3c = t344;
    *(uint8_t*)0x7fff001fed3b = t345;
    *(uint8_t*)0x7fff001fed3a = t346;
    *(uint8_t*)0x7fff001fed39 = t347;
    *(uint64_t*)0x7fff001fed38 = v3056;

    // 0x141cfa6f5: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x141cfa70b: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t348;
    *(uint8_t*)0x7fff001fed1e = t349;
    *(uint8_t*)0x7fff001fed1d = t350;
    *(uint8_t*)0x7fff001fed1c = t351;
    *(uint8_t*)0x7fff001fed1b = t352;
    *(uint8_t*)0x7fff001fed1a = t353;
    *(uint8_t*)0x7fff001fed19 = t354;
    *(uint64_t*)0x7fff001fed18 = v3084;

    // 0x141cfa719: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x73;
    *(uint8_t*)0x7fff001fed2e = 0x3a;
    *(uint8_t*)0x7fff001fed2d = 0xad;
    *(uint8_t*)0x7fff001fed2c = 0xbd;
    *(uint8_t*)0x7fff001fed2b = 0x9a;
    *(uint8_t*)0x7fff001fed2a = 0x3a;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v3097;

    // 0x141cfa72a: mov dword ptr [r8 + rsi], ebx
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint8_t*)0x7fff001fed10 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x141cfa77c: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3168;

    // 0x141cfa78d: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x1240;

    // 0x141cfa7a4: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cfa7c2: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3299;

    // 0x141cfa7f3: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xda;
    *(uint64_t*)0x7fff001fed78 = v3366;

    // 0x141cfa80a: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x556a65e92f8b88fb;

    // 0x141cfa811: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3402;

    // 0x141cfa824: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x556a65e92f8b88fc;

    // 0x141cfa82e: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3432;

    // 0x141cfa858: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v3028;

    // 0x141cfa8b7: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x30;
    *(uint8_t*)0x7fff001fed96 = 0x59;
    *(uint8_t*)0x7fff001fed95 = 0x71;
    *(uint8_t*)0x7fff001fed94 = 0xe7;
    *(uint8_t*)0x7fff001fed93 = 0x14;
    *(uint8_t*)0x7fff001fed92 = 0x13;
    *(uint8_t*)0x7fff001fed91 = 0x62;
    *(uint64_t*)0x7fff001fed90 = v3607;

    // 0x141cfa8ff: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x22;
    *(uint8_t*)0x7fff001fed99 = 0x2d;
    *(uint64_t*)0x7fff001fed98 = v3684;

    // 0x141cfa9e0: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t355;
    *(uint8_t*)0x7fff001fed76 = t356;
    *(uint8_t*)0x7fff001fed75 = t357;
    *(uint8_t*)0x7fff001fed74 = t358;
    *(uint8_t*)0x7fff001fed73 = t359;
    *(uint8_t*)0x7fff001fed72 = t360;
    *(uint8_t*)0x7fff001fed71 = t361;
    *(uint64_t*)0x7fff001fed70 = v3943;

    // 0x141cfaa36: cmp r10, rcx
    *(bytes<0>*)<sym> = t362;

    // 0x141cfaa41: and ecx, edi
    *(bytes<0>*)<sym> = t363;

    // 0x141cfaa46: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t364;
    *(uint8_t*)0x7fff001fedfe = t365;
    *(uint8_t*)0x7fff001fedfd = t366;
    *(uint8_t*)0x7fff001fedfc = t367;
    *(uint8_t*)0x7fff001fedfb = t368;
    *(uint8_t*)0x7fff001fedfa = t369;
    *(uint8_t*)0x7fff001fedf9 = t370;
    *(uint64_t*)0x7fff001fedf8 = v4060;

    // 0x141cfaaf8: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4271;

    // 0x141cfab4e: cmp r10, rcx
    *(bytes<0>*)<sym> = t371;

    // 0x141cfab61: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4393;

    // 0x141cfab97: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t372;
    *(uint8_t*)0x7fff001fed86 = t373;
    *(uint8_t*)0x7fff001fed85 = t374;
    *(uint8_t*)0x7fff001fed84 = t375;
    *(uint8_t*)0x7fff001fed83 = t376;
    *(uint8_t*)0x7fff001fed82 = t377;
    *(uint8_t*)0x7fff001fed81 = t378;
    *(uint64_t*)0x7fff001fed80 = v4464;

    // 0x141cfac2a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xf5;
    *(uint8_t*)0x7fff001fedb6 = 0x49;
    *(uint8_t*)0x7fff001fedb5 = 0xef;
    *(uint8_t*)0x7fff001fedb4 = 0xd3;
    *(uint8_t*)0x7fff001fedb3 = 0x81;
    *(uint8_t*)0x7fff001fedb2 = 0xcc;
    *(uint8_t*)0x7fff001fedb1 = 0x9a;
    *(uint64_t*)0x7fff001fedb0 = v4635;

    // 0x141cfac6a: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x16;
    *(uint8_t*)0x7fff001fedae = 0x92;
    *(uint8_t*)0x7fff001fedad = 0x9b;
    *(uint8_t*)0x7fff001fedac = 0x24;
    *(uint8_t*)0x7fff001fedab = 0x86;
    *(uint8_t*)0x7fff001fedaa = 0x43;
    *(uint8_t*)0x7fff001feda9 = 0xf5;
    *(uint64_t*)0x7fff001feda8 = v4715;

    // 0x141cfac77: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x38;

    // 0x141cfac7d: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x30;
    *(uint8_t*)0x7fff001fedce = 0x30;
    *(uint8_t*)0x7fff001fedcd = 0x75;
    *(uint8_t*)0x7fff001fedcc = 0x3a;
    *(uint8_t*)0x7fff001fedcb = 0x9f;
    *(uint8_t*)0x7fff001fedca = 0xf1;
    *(uint8_t*)0x7fff001fedc9 = 0xc4;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x141cfac98: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4778;

    // 0x141cfaced: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xdd;
    *(uint8_t*)0x7fff001fedbe = 0x95;
    *(uint8_t*)0x7fff001fedbd = 0xc8;
    *(uint8_t*)0x7fff001fedbc = 0xe2;
    *(uint8_t*)0x7fff001fedbb = 0x86;
    *(uint8_t*)0x7fff001fedba = 0xab;
    *(uint8_t*)0x7fff001fedb9 = 0xc1;
    *(uint64_t*)0x7fff001fedb8 = v4882;

    // 0x141cfad25: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4946;

    // 0x141cfad36: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t379;
    *(uint8_t*)0x7fff001fedde = t380;
    *(uint8_t*)0x7fff001feddd = t381;
    *(uint8_t*)0x7fff001feddc = t382;
    *(uint8_t*)0x7fff001feddb = t383;
    *(uint8_t*)0x7fff001fedda = t384;
    *(uint8_t*)0x7fff001fedd9 = t385;
    *(uint64_t*)0x7fff001fedd8 = v4556;

    // 0x141cfad3d: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4795;

    // 0x141cfadc3: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t386;
    *(uint8_t*)0x7fff001fede6 = t387;
    *(uint8_t*)0x7fff001fede5 = t388;
    *(uint8_t*)0x7fff001fede4 = t389;
    *(uint8_t*)0x7fff001fede3 = t390;
    *(uint8_t*)0x7fff001fede2 = t391;
    *(uint8_t*)0x7fff001fede1 = t392;
    *(uint64_t*)0x7fff001fede0 = v3082;

    // 0x141cfae1f: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5263;

    // 0x141cfae87: mov qword ptr [rcx + r12], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x22;
    *(uint8_t*)0x7fff001ff009 = 0x2d;
    *(uint64_t*)0x7fff001ff008 = v5343;

    // 0x141cfaea4: cmp r14, rcx
    *(bytes<0>*)<sym> = t393;

    // 0x141cfaf15: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t394;
    *(uint8_t*)0x7fff001fee1e = t395;
    *(uint8_t*)0x7fff001fee1d = t396;
    *(uint8_t*)0x7fff001fee1c = t397;
    *(uint8_t*)0x7fff001fee1b = t398;
    *(uint8_t*)0x7fff001fee1a = t399;
    *(uint8_t*)0x7fff001fee19 = t400;
    *(uint64_t*)0x7fff001fee18 = v5539;

    // 0x141cfaf1d: mov eax, ecx
    *(bytes<0>*)<sym> = t401;

    // 0x141cfaf1f: and eax, 0x7378f441
    *(bytes<0>*)<sym> = t402;

    // 0x141cfaf24: add eax, eax
    *(bytes<0>*)<sym> = t403;

    // 0x141cfaf54: and ecx, 0x3b414c5e
    *(bytes<0>*)<sym> = t404;

    // 0x141cfaf5d: cmp rdx, rdi
    *(bytes<0>*)<sym> = t405;

    // 0x141cfaf64: or r9d, ecx
    *(bytes<0>*)<sym> = t406;

    // 0x141cfaf67: cmp rdi, r8
    *(bytes<0>*)<sym> = t407;

    // 0x141cfaf6a: adc eax, 0
    *(bytes<0>*)<sym> = t408;

    // 0x141cfaf6d: sub eax, r9d
    *(bytes<0>*)<sym> = t409;

    // 0x141cfaf70: add eax, 0x1da0a62f
    *(bytes<0>*)<sym> = t410;

    // 0x141cfafbe: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5717;

    // 0x141cfb060: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t411;
    *(uint8_t*)0x7fff001fee46 = t412;
    *(uint8_t*)0x7fff001fee45 = t413;
    *(uint8_t*)0x7fff001fee44 = t414;
    *(uint8_t*)0x7fff001fee43 = t415;
    *(uint8_t*)0x7fff001fee42 = t416;
    *(uint8_t*)0x7fff001fee41 = t417;
    *(uint64_t*)0x7fff001fee40 = v5993;

    // 0x141cfb064: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t418;
    *(uint8_t*)0x7fff001fee4e = t419;
    *(uint8_t*)0x7fff001fee4d = t420;
    *(uint8_t*)0x7fff001fee4c = t421;
    *(uint8_t*)0x7fff001fee4b = t422;
    *(uint8_t*)0x7fff001fee4a = t423;
    *(uint8_t*)0x7fff001fee49 = t424;
    *(uint64_t*)0x7fff001fee48 = v5840;

    // 0x141cfb069: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5906;

    // 0x141cfb071: mov qword ptr [r12 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t425;
    *(uint8_t*)0x7fff001fef3e = t426;
    *(uint8_t*)0x7fff001fef3d = t427;
    *(uint8_t*)0x7fff001fef3c = t428;
    *(uint8_t*)0x7fff001fef3b = t429;
    *(uint8_t*)0x7fff001fef3a = t430;
    *(uint8_t*)0x7fff001fef39 = t431;
    *(uint64_t*)0x7fff001fef38 = v5955;

    // 0x141cfb091: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t432;
    *(uint8_t*)0x7fff001fef46 = t433;
    *(uint8_t*)0x7fff001fef45 = t434;
    *(uint8_t*)0x7fff001fef44 = t435;
    *(uint8_t*)0x7fff001fef43 = t436;
    *(uint8_t*)0x7fff001fef42 = t437;
    *(uint8_t*)0x7fff001fef41 = t438;
    *(uint64_t*)0x7fff001fef40 = v6068;

    // 0x141cfb11a: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t439;
    *(uint8_t*)0x7fff001fefb6 = t440;
    *(uint8_t*)0x7fff001fefb5 = t441;
    *(uint8_t*)0x7fff001fefb4 = t442;
    *(uint8_t*)0x7fff001fefb3 = t443;
    *(uint8_t*)0x7fff001fefb2 = t444;
    *(uint8_t*)0x7fff001fefb1 = t445;
    *(uint64_t*)0x7fff001fefb0 = v6218;

    // 0x141cfb16d: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t446;
    *(uint8_t*)0x7fff001fefde = t447;
    *(uint8_t*)0x7fff001fefdd = t448;
    *(uint8_t*)0x7fff001fefdc = t449;
    *(uint8_t*)0x7fff001fefdb = t450;
    *(uint8_t*)0x7fff001fefda = t451;
    *(uint8_t*)0x7fff001fefd9 = t452;
    *(uint64_t*)0x7fff001fefd8 = v6299;

    // 0x141cfb189: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t453;
    *(uint8_t*)0x7fff001fefe6 = t454;
    *(uint8_t*)0x7fff001fefe5 = t455;
    *(uint8_t*)0x7fff001fefe4 = t456;
    *(uint8_t*)0x7fff001fefe3 = t457;
    *(uint8_t*)0x7fff001fefe2 = t458;
    *(uint8_t*)0x7fff001fefe1 = t459;
    *(uint64_t*)0x7fff001fefe0 = v6328;

    // 0x140429be1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x9b;
    *(uint64_t*)0x7fff001fee38 = 0x140429be6;

    // 0x140429bee: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x9b;
    *(uint64_t*)0x7fff001feff8 = 0x140429bf2;

    // 0x140222deb: push r15
    *(uint8_t*)0x7fff001feff7 = t460;
    *(uint8_t*)0x7fff001feff6 = t461;
    *(uint8_t*)0x7fff001feff5 = t462;
    *(uint8_t*)0x7fff001feff4 = t463;
    *(uint8_t*)0x7fff001feff3 = t464;
    *(uint8_t*)0x7fff001feff2 = t465;
    *(uint8_t*)0x7fff001feff1 = t466;
    *(uint64_t*)0x7fff001feff0 = v6585;

    // 0x140222ded: push r14
    *(uint8_t*)0x7fff001fefef = t467;
    *(uint8_t*)0x7fff001fefee = t468;
    *(uint8_t*)0x7fff001fefed = t469;
    *(uint8_t*)0x7fff001fefec = t470;
    *(uint8_t*)0x7fff001fefeb = t471;
    *(uint8_t*)0x7fff001fefea = t472;
    *(uint8_t*)0x7fff001fefe9 = t473;
    *(uint64_t*)0x7fff001fefe8 = v6561;

    // 0x140222def: push r13
    *(uint8_t*)0x7fff001fefe7 = t474;
    *(uint8_t*)0x7fff001fefe6 = t475;
    *(uint8_t*)0x7fff001fefe5 = t476;
    *(uint8_t*)0x7fff001fefe4 = t477;
    *(uint8_t*)0x7fff001fefe3 = t478;
    *(uint8_t*)0x7fff001fefe2 = t479;
    *(uint8_t*)0x7fff001fefe1 = t480;
    *(uint64_t*)0x7fff001fefe0 = v6583;

    // 0x140222df1: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6559;

    // 0x140222df3: push rsi
    *(uint8_t*)0x7fff001fefd7 = t481;
    *(uint8_t*)0x7fff001fefd6 = t482;
    *(uint8_t*)0x7fff001fefd5 = t483;
    *(uint8_t*)0x7fff001fefd4 = t484;
    *(uint8_t*)0x7fff001fefd3 = t485;
    *(uint8_t*)0x7fff001fefd2 = t486;
    *(uint8_t*)0x7fff001fefd1 = t487;
    *(uint64_t*)0x7fff001fefd0 = v6569;

    // 0x140222df4: push rdi
    *(uint8_t*)0x7fff001fefcf = t488;
    *(uint8_t*)0x7fff001fefce = t489;
    *(uint8_t*)0x7fff001fefcd = t490;
    *(uint8_t*)0x7fff001fefcc = t491;
    *(uint8_t*)0x7fff001fefcb = t492;
    *(uint8_t*)0x7fff001fefca = t493;
    *(uint8_t*)0x7fff001fefc9 = t494;
    *(uint64_t*)0x7fff001fefc8 = v6601;

    // 0x140222df5: push rbp
    *(uint8_t*)0x7fff001fefc7 = t495;
    *(uint8_t*)0x7fff001fefc6 = t496;
    *(uint8_t*)0x7fff001fefc5 = t497;
    *(uint8_t*)0x7fff001fefc4 = t498;
    *(uint8_t*)0x7fff001fefc3 = t499;
    *(uint8_t*)0x7fff001fefc2 = t500;
    *(uint8_t*)0x7fff001fefc1 = t501;
    *(uint64_t*)0x7fff001fefc0 = v6591;

    // 0x140222df6: push rbx
    *(uint8_t*)0x7fff001fefbf = t502;
    *(uint8_t*)0x7fff001fefbe = t503;
    *(uint8_t*)0x7fff001fefbd = t504;
    *(uint8_t*)0x7fff001fefbc = t505;
    *(uint8_t*)0x7fff001fefbb = t506;
    *(uint8_t*)0x7fff001fefba = t507;
    *(uint8_t*)0x7fff001fefb9 = t508;
    *(uint64_t*)0x7fff001fefb8 = v6599;

    // 0x140222e20: cmp rdi, rdx
    *(bytes<0>*)<sym> = t509;

    // 0x140222e54: mov qword ptr [rsp + 0x40], rdx
    *(uint8_t*)0x7fff001fefb7 = t510;
    *(uint8_t*)0x7fff001fefb6 = t511;
    *(uint8_t*)0x7fff001fefb5 = t512;
    *(uint8_t*)0x7fff001fefb4 = t513;
    *(uint8_t*)0x7fff001fefb3 = t514;
    *(uint8_t*)0x7fff001fefb2 = t515;
    *(uint8_t*)0x7fff001fefb1 = t516;
    *(uint64_t*)0x7fff001fefb0 = v6810;

    // 0x140222e74: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fefaf = t517;
    *(uint8_t*)0x7fff001fefae = t518;
    *(uint8_t*)0x7fff001fefad = t519;
    *(uint8_t*)0x7fff001fefac = t520;
    *(uint8_t*)0x7fff001fefab = t521;
    *(uint8_t*)0x7fff001fefaa = t522;
    *(uint8_t*)0x7fff001fefa9 = t523;
    *(uint64_t*)0x7fff001fefa8 = v6836;

    // 0x140222eb2: mov qword ptr [rsp + 0x30], rax
    *(uint8_t*)0x7fff001fefa7 = t524;
    *(uint8_t*)0x7fff001fefa6 = t525;
    *(uint8_t*)0x7fff001fefa5 = t526;
    *(uint8_t*)0x7fff001fefa4 = t527;
    *(uint8_t*)0x7fff001fefa3 = t528;
    *(uint8_t*)0x7fff001fefa2 = t529;
    *(uint8_t*)0x7fff001fefa1 = t530;
    *(uint64_t*)0x7fff001fefa0 = v6884;

    // 0x140222f09: mov qword ptr [rsp + 0x28], r10
    *(uint8_t*)0x7fff001fef9f = t531;
    *(uint8_t*)0x7fff001fef9e = t532;
    *(uint8_t*)0x7fff001fef9d = t533;
    *(uint8_t*)0x7fff001fef9c = t534;
    *(uint8_t*)0x7fff001fef9b = t535;
    *(uint8_t*)0x7fff001fef9a = t536;
    *(uint8_t*)0x7fff001fef99 = t537;
    *(uint64_t*)0x7fff001fef98 = v6788;

    // 0x140222f1c: cmp qword ptr [rdi + 8], rsi
    *(bytes<0>*)<sym> = t538;

    // 0x140222f93: imul ecx, dword ptr [rsp + 0x28], 0xc87a45c3
    *(bytes<0>*)<sym> = t539;

    // 0x140222f9b: xor ecx, 0xa1ec6e9c
    *(bytes<0>*)<sym> = t540;
```
