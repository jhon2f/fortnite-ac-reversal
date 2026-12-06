# Devirtualized pseudocode — chain driver_140416fd7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140416fd7` |
| seed | `0x494a3c00091af5c2` |
| insns_emulated | `3476` |
| expected_insns | `805` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xad130736685fffb7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 765 |
| raw mem_writes | 6294 |
| stmts after lifting | 1925 |
| constant-only writes before fold | 1008 |
| constant-only writes after fold  | 1008 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 457 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0xad130736685feb55
   rcx = 0xad130736685feb55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xad130736685fffb9
```

## CSE common sub-expressions

```
    t1 = (v2842 - v2838)
    t2 = (v2854 - v2796)
    t3 = (v2864 + v2856)
    t4 = (v2796 + v2838)
    t5 = (v2891 + v2874)
    t6 = (v2990 - v2909)
    t7 = (v3000 + v2992)
    t8 = (v2909 + v2838)
    t9 = (v3034 + v3019)
   t10 = (v2846 - v3071)
   t11 = (v3086 + v3078)
   t12 = (v3071 + v2838)
   t13 = (v3100 + v3096)
   t14 = (v3640 ^ v3638)
   t15 = (v3642 * v3638)
   t16 = (v3653 >> 0x3c)
   t17 = (v3662 >> 0x20)
   t18 = (v3664 >> (zext<64>(extract<7:0>(v3655)) & 0x3f))
   t19 = (v3671 ^ v3649)
   t20 = (v3689 ^ v3685)
   t21 = (v3691 * v3685)
   t22 = (v3702 >> 0x3c)
   t23 = (v3711 >> 0x20)
   t24 = (v3713 >> (zext<64>(extract<7:0>(v3704)) & 0x3f))
   t25 = (v3678 * v3638)
   t26 = (v3720 ^ v3698)
   t27 = (v3731 * v3685)
   t28 = (v3744 ^ v3742)
   t29 = (v3746 * v3742)
   t30 = (v3757 >> 0x3c)
   t31 = (v3766 >> 0x20)
   t32 = (v3768 >> (zext<64>(extract<7:0>(v3759)) & 0x3f))
   t33 = (v3775 ^ v3753)
   t34 = (v3782 * v3742)
   t35 = (v3789 ^ v3727)
   t36 = (v3800 ^ v3793)
   t37 = (v3811 ^ v3809)
   t38 = (v3813 * v3809)
   t39 = (v3824 >> 0x3c)
   t40 = (v3833 >> 0x20)
   t41 = (v3835 >> (zext<64>(extract<7:0>(v3826)) & 0x3f))
   t42 = (v3842 ^ v3820)
   t43 = (v3849 * v3809)
   t44 = (v3856 ^ v3727)
   t45 = (v3867 ^ v3860)
   t46 = (v3738 ^ v3727)
   t47 = (v3894 + v3876)
   t48 = (v3869 | v3802)
   t49 = concat(0x0, ((v3916 == 1) ? 0x1 : 0x0))
   t50 = (v4026 ^ v4024)
   t51 = (v4028 * v4024)
   t52 = (v4039 >> 0x3c)
   t53 = (v4048 >> 0x20)
   t54 = (v4050 >> (zext<64>(extract<7:0>(v4041)) & 0x3f))
   t55 = (v4057 ^ v4035)
   t56 = (v4077 * v4024)
   t57 = (v4084 ^ v3727)
   t58 = concat(0x0, ((v4110 == 1) ? 0x1 : 0x0))
   t59 = (v4120 ^ v4116)
   t60 = (v4122 * v4116)
   t61 = (v4133 >> 0x3c)
   t62 = (v4142 >> 0x20)
   t63 = (v4144 >> (zext<64>(extract<7:0>(v4135)) & 0x3f))
   t64 = zext<?>(v4158)
   t65 = (v4151 ^ v4129)
   t66 = (v4177 * v4116)
   t67 = (v3636 ^ v4188)
   t68 = (v4190 * v4188)
   t69 = (v4201 >> 0x3c)
   t70 = (v4210 >> 0x20)
   t71 = (v4212 >> (zext<64>(extract<7:0>(v4203)) & 0x3f))
   t72 = (v4219 ^ v4197)
   t73 = (v4226 * v4188)
   t74 = (v4184 ^ v4233)
   t75 = (v4244 ^ v4237)
   t76 = (v4255 ^ v4253)
   t77 = (v4257 * v4253)
   t78 = (v4268 >> 0x3c)
   t79 = (v4277 >> 0x20)
   t80 = (v4279 >> (zext<64>(extract<7:0>(v4270)) & 0x3f))
   t81 = (v4286 ^ v4264)
   t82 = (v4293 * v4253)
   t83 = (v4300 ^ v4233)
   t84 = (v4313 ^ v4311)
   t85 = (v4328 * v4311)
   t86 = (v4339 >> 0x3c)
   t87 = (v4348 >> 0x20)
   t88 = (v4350 >> (zext<64>(extract<7:0>(v4341)) & 0x3f))
   t89 = (v4364 ^ v4304)
   t90 = (v4366 | v4246)
   t91 = (v4357 ^ v4335)
   t92 = (v4380 * v4311)
   t93 = (v4387 ^ v4233)
   t94 = (v4398 ^ v4391)
   t95 = (v3896 * v4159)
   t96 = (v4446 - v4407)
   t97 = (v4400 | v4373)
   t98 = concat(0x0, ((v4472 == 1) ? 0x1 : 0x0))
   t99 = (v4315 ^ v4482)
  t100 = (v4484 * v4482)
  t101 = (v4495 >> 0x3c)
  t102 = (v4504 >> 0x20)
  t103 = (v4506 >> (zext<64>(extract<7:0>(v4497)) & 0x3f))
  t104 = zext<?>(v4535)
  t105 = (v4513 ^ v4491)
  t106 = (v4554 * v4482)
  t107 = (v4561 ^ v4233)
  t108 = (v4456 + v4407)
  t109 = (v4565 - v4572)
  t110 = (v4588 + v4580)
  t111 = (v4590 * v4536)
  t112 = (v4598 + v4572)
  t113 = (v4806 - v4602)
  t114 = (v5028 - v4602)
  t115 = (v5046 + v5038)
  t116 = (v5058 * v3968)
  t117 = (v5066 ^ v5064)
  t118 = (v5070 * v5064)
  t119 = (v5081 >> 0x3c)
  t120 = (v5090 >> 0x20)
  t121 = (v5092 >> (zext<64>(extract<7:0>(v5083)) & 0x3f))
  t122 = (v5108 ^ v5106)
  t123 = (v5112 * v5106)
  t124 = (v5123 >> 0x3c)
  t125 = (v5132 >> 0x20)
  t126 = (v5134 >> (zext<64>(extract<7:0>(v5125)) & 0x3f))
  t127 = (v5099 ^ v5077)
  t128 = (v5148 * v5064)
  t129 = (v5141 ^ v5119)
  t130 = (v5159 * v5106)
  t131 = (v5166 ^ v5155)
  t132 = (v5177 ^ v5170)
  t133 = (v5190 ^ v5186)
  t134 = (v5192 * v5186)
  t135 = (v5203 >> 0x3c)
  t136 = (v5212 >> 0x20)
  t137 = (v5214 >> (zext<64>(extract<7:0>(v5205)) & 0x3f))
  t138 = (v5221 ^ v5199)
  t139 = (v5228 * v5186)
  t140 = (v5235 ^ v5155)
  t141 = (v5246 ^ v5239)
  t142 = (v5280 - v5272)
  t143 = (v5248 | v5179)
  t144 = concat(0x81ddc3, ((v5312 == 1) ? 0x1 : 0x0))
  t145 = (v5325 ^ v5323)
  t146 = (v5338 * v5323)
  t147 = (v5349 >> 0x3c)
  t148 = (v5358 >> 0x20)
  t149 = (v5360 >> (zext<64>(extract<7:0>(v5351)) & 0x3f))
  t150 = (v5367 ^ v5345)
  t151 = (v5374 * v5323)
  t152 = (v5381 ^ v5155)
  t153 = concat(0x0, ((v5407 == 1) ? 0x1 : 0x0))
  t154 = (v5413 ^ v5411)
  t155 = (v5415 * v5411)
  t156 = (v5426 >> 0x3c)
  t157 = (v5435 >> 0x20)
  t158 = (v5437 >> (zext<64>(extract<7:0>(v5428)) & 0x3f))
  t159 = (v5444 ^ v5422)
  t160 = (v5460 * v5411)
  t161 = (v5467 ^ v5155)
  t162 = (v5478 - v4602)
  t163 = (v5512 + v5504)
  t164 = (v5272 + v3929)
  t165 = (v5594 - v5585)
  t166 = (v5596 + v5622)
  t167 = (v5624 * v5615)
  t168 = (v5622 - v5626)
  t169 = (v5632 + v5596)
  t170 = (v5471 - v5010)
  t171 = (v5658 + v5650)
  t172 = (v5670 * v4159)
  t173 = (v5676 + v5672)
  t174 = (v5672 - v5686)
  t175 = (v5709 + v5701)
  t176 = (v5711 * v5613)
  t177 = (v5701 - v5719)
  t178 = (v5742 + v5734)
  t179 = (v5769 + v5777)
  t180 = (v5806 + v5798)
  t181 = (v5833 + v5777)
  t182 = (v5640 - v5585)
  t183 = (v5903 + v5895)
  t184 = (v5895 + v4118)
  t185 = (v5626 + v5585)
  t186 = (v5979 + v5971)
  t187 = (v6001 + v6003)
  t188 = (v6005 + 0x37628)
  t189 = (v6072 + v6074)
  t190 = (v6084 - v6074)
  t191 = (v6076 + v6098)
  t192 = (v6086 - v6098)
  t193 = (v6121 + v6113)
  t194 = (v6190 * v6171)
  t195 = (v6163 + v6105)
  t196 = zext<?>(v6232)
  t197 = zext<?>(v6266)
  t198 = (v6271 - v6169)
  t199 = (v6273 - v6192)
  t200 = (v6295 | v4159)
  t201 = (v6302 | v4536)
  t202 = (v6325 * v6064)
  t203 = zext<?>(v6382)
  t204 = (v6383 | v6359)
  t205 = (v6406 - v6390)
  t206 = (v6433 * v6431)
  t207 = (v6443 - v6390)
  t208 = (v6445 - v6416)
  t209 = (v6476 + v6474)
  t210 = (v6486 - v6474)
  t211 = (v6565 + v6390)
  t212 = (v6594 + v3876)
  t213 = (v6596 * v6604)
  t214 = (v6606 + v6610)
  t215 = (v6620 - v6612)
  t216 = (v6634 + v6612)
  t217 = (v6001 * v6604)
  t218 = (v6728 + v3535)
  t219 = (v6732 + v5686)
  t220 = (v6740 + v5719)
  t221 = (v6788 + v6780)
  t222 = (v6790 + v6007)
  t223 = extract<63:56>(v2048)
  t224 = extract<55:48>(v2048)
  t225 = extract<47:40>(v2048)
  t226 = extract<39:32>(v2048)
  t227 = extract<31:24>(v2048)
  t228 = extract<23:16>(v2048)
  t229 = extract<15:8>(v2048)
  t230 = extract<63:56>(v2050)
  t231 = extract<55:48>(v2050)
  t232 = extract<47:40>(v2050)
  t233 = extract<39:32>(v2050)
  t234 = extract<31:24>(v2050)
  t235 = extract<23:16>(v2050)
  t236 = extract<15:8>(v2050)
  t237 = extract<63:56>(v2054)
  t238 = extract<55:48>(v2054)
  t239 = extract<47:40>(v2054)
  t240 = extract<39:32>(v2054)
  t241 = extract<31:24>(v2054)
  t242 = extract<23:16>(v2054)
  t243 = extract<15:8>(v2054)
  t244 = extract<63:56>(v2058)
  t245 = extract<55:48>(v2058)
  t246 = extract<47:40>(v2058)
  t247 = extract<39:32>(v2058)
  t248 = extract<31:24>(v2058)
  t249 = extract<23:16>(v2058)
  t250 = extract<15:8>(v2058)
  t251 = extract<63:56>(v2056)
  t252 = extract<55:48>(v2056)
  t253 = extract<47:40>(v2056)
  t254 = extract<39:32>(v2056)
  t255 = extract<31:24>(v2056)
  t256 = extract<23:16>(v2056)
  t257 = extract<15:8>(v2056)
  t258 = extract<63:56>(v2051)
  t259 = extract<55:48>(v2051)
  t260 = extract<47:40>(v2051)
  t261 = extract<39:32>(v2051)
  t262 = extract<31:24>(v2051)
  t263 = extract<23:16>(v2051)
  t264 = extract<15:8>(v2051)
  t265 = extract<63:56>(v2053)
  t266 = extract<55:48>(v2053)
  t267 = extract<47:40>(v2053)
  t268 = extract<39:32>(v2053)
  t269 = extract<31:24>(v2053)
  t270 = extract<23:16>(v2053)
  t271 = extract<15:8>(v2053)
  t272 = extract<63:56>(v2055)
  t273 = extract<55:48>(v2055)
  t274 = extract<47:40>(v2055)
  t275 = extract<39:32>(v2055)
  t276 = extract<31:24>(v2055)
  t277 = extract<23:16>(v2055)
  t278 = extract<15:8>(v2055)
  t279 = extract<63:56>(v2057)
  t280 = extract<55:48>(v2057)
  t281 = extract<47:40>(v2057)
  t282 = extract<39:32>(v2057)
  t283 = extract<31:24>(v2057)
  t284 = extract<23:16>(v2057)
  t285 = extract<15:8>(v2057)
  t286 = extract<63:56>(v2403)
  t287 = extract<55:48>(v2403)
  t288 = extract<47:40>(v2403)
  t289 = extract<39:32>(v2403)
  t290 = extract<31:24>(v2403)
  t291 = extract<23:16>(v2403)
  t292 = extract<15:8>(v2403)
  t293 = extract<63:56>(v2059)
  t294 = extract<55:48>(v2059)
  t295 = extract<47:40>(v2059)
  t296 = extract<39:32>(v2059)
  t297 = extract<31:24>(v2059)
  t298 = extract<23:16>(v2059)
  t299 = extract<15:8>(v2059)
  t300 = extract<63:56>(v2049)
  t301 = extract<55:48>(v2049)
  t302 = extract<47:40>(v2049)
  t303 = extract<39:32>(v2049)
  t304 = extract<31:24>(v2049)
  t305 = extract<23:16>(v2049)
  t306 = extract<15:8>(v2049)
  t307 = extract<63:56>(v2838)
  t308 = extract<55:48>(v2838)
  t309 = extract<47:40>(v2838)
  t310 = extract<39:32>(v2838)
  t311 = extract<31:24>(v2838)
  t312 = extract<23:16>(v2838)
  t313 = extract<15:8>(v2838)
  t314 = extract<63:56>(v3108)
  t315 = extract<55:48>(v3108)
  t316 = extract<47:40>(v3108)
  t317 = extract<39:32>(v3108)
  t318 = extract<31:24>(v3108)
  t319 = extract<23:16>(v3108)
  t320 = extract<15:8>(v3108)
  t321 = extract<63:56>(v3876)
  t322 = extract<55:48>(v3876)
  t323 = extract<47:40>(v3876)
  t324 = extract<39:32>(v3876)
  t325 = extract<31:24>(v3876)
  t326 = extract<23:16>(v3876)
  t327 = extract<15:8>(v3876)
  t328 = extract<63:56>(v3942)
  t329 = extract<55:48>(v3942)
  t330 = extract<47:40>(v3942)
  t331 = extract<39:32>(v3942)
  t332 = extract<31:24>(v3942)
  t333 = extract<23:16>(v3942)
  t334 = extract<15:8>(v3942)
  t335 = extract<63:56>(v3968)
  t336 = extract<55:48>(v3968)
  t337 = extract<47:40>(v3968)
  t338 = extract<39:32>(v3968)
  t339 = extract<31:24>(v3968)
  t340 = extract<23:16>(v3968)
  t341 = extract<15:8>(v3968)
  t342 = extract<63:56>(v3981)
  t343 = extract<55:48>(v3981)
  t344 = extract<47:40>(v3981)
  t345 = extract<39:32>(v3981)
  t346 = extract<31:24>(v3981)
  t347 = extract<23:16>(v3981)
  t348 = extract<15:8>(v3981)
  t349 = extract<63:56>(v3994)
  t350 = extract<55:48>(v3994)
  t351 = extract<47:40>(v3994)
  t352 = extract<39:32>(v3994)
  t353 = extract<31:24>(v3994)
  t354 = extract<23:16>(v3994)
  t355 = extract<15:8>(v3994)
  t356 = (v4088 - v4095)
  t357 = (extract<31:0>(v4114) & extract<31:0>(v4022))
  t358 = extract<63:56>(v4159)
  t359 = extract<55:48>(v4159)
  t360 = extract<47:40>(v4159)
  t361 = extract<39:32>(v4159)
  t362 = extract<31:24>(v4158)
  t363 = extract<23:16>(v4158)
  t364 = extract<15:8>(v4158)
  t365 = extract<63:56>(v4118)
  t366 = extract<55:48>(v4118)
  t367 = extract<47:40>(v4118)
  t368 = extract<39:32>(v4118)
  t369 = extract<31:24>(v4118)
  t370 = extract<23:16>(v4118)
  t371 = extract<15:8>(v4118)
  t372 = (extract<31:0>(v4480) & 0x1)
  t373 = extract<63:56>(v4536)
  t374 = extract<55:48>(v4536)
  t375 = extract<47:40>(v4536)
  t376 = extract<39:32>(v4536)
  t377 = extract<31:24>(v4535)
  t378 = extract<23:16>(v4535)
  t379 = extract<15:8>(v4535)
  t380 = extract<63:56>(v5188)
  t381 = extract<55:48>(v5188)
  t382 = extract<47:40>(v5188)
  t383 = extract<39:32>(v5188)
  t384 = extract<31:24>(v5188)
  t385 = extract<23:16>(v5188)
  t386 = extract<15:8>(v5188)
  t387 = (v5385 - v5392)
  t388 = extract<63:56>(v5542)
  t389 = extract<55:48>(v5542)
  t390 = extract<47:40>(v5542)
  t391 = extract<39:32>(v5542)
  t392 = extract<31:24>(v5542)
  t393 = extract<23:16>(v5542)
  t394 = extract<15:8>(v5542)
  t395 = extract<63:56>(v5686)
  t396 = extract<55:48>(v5686)
  t397 = extract<47:40>(v5686)
  t398 = extract<39:32>(v5686)
  t399 = extract<31:24>(v5686)
  t400 = extract<23:16>(v5686)
  t401 = extract<15:8>(v5686)
  t402 = extract<63:56>(v5719)
  t403 = extract<55:48>(v5719)
  t404 = extract<47:40>(v5719)
  t405 = extract<39:32>(v5719)
  t406 = extract<31:24>(v5719)
  t407 = extract<23:16>(v5719)
  t408 = extract<15:8>(v5719)
  t409 = extract<63:56>(v6007)
  t410 = extract<55:48>(v6007)
  t411 = extract<47:40>(v6007)
  t412 = extract<39:32>(v6007)
  t413 = extract<31:24>(v6007)
  t414 = extract<23:16>(v6007)
  t415 = extract<15:8>(v6007)
  t416 = extract<63:56>(v5993)
  t417 = extract<55:48>(v5993)
  t418 = extract<47:40>(v5993)
  t419 = extract<39:32>(v5993)
  t420 = extract<31:24>(v5993)
  t421 = extract<23:16>(v5993)
  t422 = extract<15:8>(v5993)
  t423 = extract<63:56>(v6192)
  t424 = extract<55:48>(v6192)
  t425 = extract<47:40>(v6192)
  t426 = extract<39:32>(v6192)
  t427 = extract<31:24>(v6192)
  t428 = extract<23:16>(v6192)
  t429 = extract<15:8>(v6192)
  t430 = (extract<31:0>(v6105) >> 0x6)
  t431 = (0xe5320b4d * v6232)
  t432 = extract<63:56>(v6336)
  t433 = extract<55:48>(v6336)
  t434 = extract<47:40>(v6336)
  t435 = extract<39:32>(v6336)
  t436 = extract<31:24>(v6336)
  t437 = extract<23:16>(v6336)
  t438 = extract<15:8>(v6336)
  t439 = (v6266 & 0xe76e6f3a)
  t440 = extract<63:56>(v6416)
  t441 = extract<55:48>(v6416)
  t442 = extract<47:40>(v6416)
  t443 = extract<39:32>(v6416)
  t444 = extract<31:24>(v6416)
  t445 = extract<23:16>(v6416)
  t446 = extract<15:8>(v6416)
  t447 = extract<63:56>(v6516)
  t448 = extract<55:48>(v6516)
  t449 = extract<47:40>(v6516)
  t450 = extract<39:32>(v6516)
  t451 = extract<31:24>(v6516)
  t452 = extract<23:16>(v6516)
  t453 = extract<15:8>(v6516)
  t454 = extract<63:56>(v6535)
  t455 = extract<55:48>(v6535)
  t456 = extract<47:40>(v6535)
  t457 = extract<39:32>(v6535)
  t458 = extract<31:24>(v6535)
  t459 = extract<23:16>(v6535)
  t460 = extract<15:8>(v6535)
  t461 = extract<63:56>(v6224)
  t462 = extract<55:48>(v6224)
  t463 = extract<47:40>(v6224)
  t464 = extract<39:32>(v6224)
  t465 = extract<31:24>(v6224)
  t466 = extract<23:16>(v6224)
  t467 = extract<15:8>(v6224)
  t468 = extract<63:56>(v6575)
  t469 = extract<55:48>(v6575)
  t470 = extract<47:40>(v6575)
  t471 = extract<39:32>(v6575)
  t472 = extract<31:24>(v6575)
  t473 = extract<23:16>(v6575)
  t474 = extract<15:8>(v6575)
  t475 = extract<63:56>(v6644)
  t476 = extract<55:48>(v6644)
  t477 = extract<47:40>(v6644)
  t478 = extract<39:32>(v6644)
  t479 = extract<31:24>(v6644)
  t480 = extract<23:16>(v6644)
  t481 = extract<15:8>(v6644)
  t482 = extract<7:0>(v6866)
  t483 = (0x2 * extract<7:0>(v6866))
  t484 = (0x3 * extract<7:0>(v6866))
  t485 = (0x4 * extract<7:0>(v6866))
  t486 = (0x5 * extract<7:0>(v6866))
  t487 = (0x6 * extract<7:0>(v6866))
  t488 = (0x7 * extract<7:0>(v6866))
  t489 = (0x8 * extract<7:0>(v6866))
  t490 = (0x9 * extract<7:0>(v6866))
  t491 = (0xa * extract<7:0>(v6866))
  t492 = (0xb * extract<7:0>(v6866))
  t493 = (0xc * extract<7:0>(v6866))
  t494 = (0xd * extract<7:0>(v6866))
  t495 = (0xe * extract<7:0>(v6866))
  t496 = (0xf * extract<7:0>(v6866))
  t497 = (0x10 * extract<7:0>(v6866))
  t498 = (0x11 * extract<7:0>(v6866))
  t499 = (0x12 * extract<7:0>(v6866))
  t500 = (0x13 * extract<7:0>(v6866))
  t501 = (0x14 * extract<7:0>(v6866))
  t502 = (0x15 * extract<7:0>(v6866))
  t503 = (0x16 * extract<7:0>(v6866))
  t504 = (0x17 * extract<7:0>(v6866))
  t505 = (0x18 * extract<7:0>(v6866))
  t506 = (0x19 * extract<7:0>(v6866))
  t507 = (0x1a * extract<7:0>(v6866))
  t508 = (0x1b * extract<7:0>(v6866))
  t509 = (0x1c * extract<7:0>(v6866))
  t510 = (0x1d * extract<7:0>(v6866))
  t511 = (0x1e * extract<7:0>(v6866))
  t512 = (0x1f * extract<7:0>(v6866))
  t513 = (0x20 * extract<7:0>(v6866))
  t514 = (0x21 * extract<7:0>(v6866))
  t515 = (0x22 * extract<7:0>(v6866))
  t516 = (0x23 * extract<7:0>(v6866))
  t517 = (0x24 * extract<7:0>(v6866))
  t518 = (0x25 * extract<7:0>(v6866))
  t519 = (0x26 * extract<7:0>(v6866))
  t520 = (0x27 * extract<7:0>(v6866))
  t521 = (0x28 * extract<7:0>(v6866))
  t522 = (0x29 * extract<7:0>(v6866))
  t523 = (0x2a * extract<7:0>(v6866))
  t524 = (0x2b * extract<7:0>(v6866))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14294c29a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e240f2: mov rbp, rsp
    rbp = v2770;

    // 0x140e240fc: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140e24134: mov r8, rcx
    r8 = v2834;

    // 0x140e24137: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x140e24146: mov rax, rcx
    rax = v2840;

    // 0x140e24149: mov r11, rcx
    r11 = v2840;

    // 0x140e2414c: sub rax, rdi
    rax = t1;

    // 0x140e2414f: mov rcx, rax
    rcx = v2846;

    // 0x140e24152: sub rcx, r15
    rcx = t2;

    // 0x140e2415f: add rdx, rcx
    rdx = t3;

    // 0x140e24162: imul rdx, r8
    rdx = v2866;

    // 0x140e24166: mov rbx, r8
    rbx = v2836;

    // 0x140e2416d: add r15, rdi
    r15 = t4;

    // 0x140e24170: add r15, rdx
    r15 = t5;

    // 0x140e24192: mov r8, rdx
    r8 = v2933;

    // 0x140e241a7: mov r9, rdx
    r9 = v2954;

    // 0x140e241bc: mov rsi, rdx
    rsi = v2975;

    // 0x140e241c3: mov rcx, rax
    rcx = v2846;

    // 0x140e241c6: sub rcx, r10
    rcx = t6;

    // 0x140e241d3: add rdx, rcx
    rdx = t7;

    // 0x140e241d6: mov rcx, rsi
    rcx = v2977;

    // 0x140e241d9: or rcx, r8
    rcx = v3010;

    // 0x140e241dc: imul rdx, rcx
    rdx = v3002;

    // 0x140e241e7: add r10, rdi
    r10 = t8;

    // 0x140e241ea: add r10, rdx
    r10 = t9;

    // 0x140e24214: sub rax, rsi
    rax = t10;

    // 0x140e24221: add rdx, rax
    rdx = t11;

    // 0x140e24224: imul rdx, rcx
    rdx = v3088;

    // 0x140e24228: add rsi, rdi
    rsi = t12;

    // 0x140e2422b: add rsi, rdx
    rsi = t13;

    // 0x140e24232: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140e2425a: imul rdx, rbx
    rdx = v3156;

    // 0x140e24299: add r11, rdx
    r11 = v3168;

    // 0x140e242a0: sub rcx, rdx
    rcx = v3220;

    // 0x140e242bc: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140e242c8: mov rax, rdi
    rax = v3306;

    // 0x140e242dc: mov rcx, rax
    rcx = v3330;

    // 0x140e242df: mov rsi, rdx
    rsi = v3331;

    // 0x140e242fc: add rax, rcx
    rax = v3335;

    // 0x140e2430e: add rdi, rdi
    rdi = v3373;

    // 0x140e2431b: lea rcx, [rax + rsi]
    rcx = v3388;

    // 0x140e2431f: mov rbx, rcx
    rbx = v3390;

    // 0x140e24322: sub rcx, rdi
    rcx = v3390;

    // 0x140e24328: mov rdi, rax
    rdi = v3355;

    // 0x140e2437f: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140e24391: mov rsi, rdx
    rsi = v3509;

    // 0x140e243b2: sub rdx, rcx
    rdx = v3586;

    // 0x140e243c2: add rcx, rsi
    rcx = v3556;

    // 0x140e243c9: add r11, rcx
    r11 = v3616;

    // 0x140e243cc: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x140e243de: mov rbx, r9
    rbx = v3636;

    // 0x140e243e1: xor rbx, rdx
    rbx = t14;

    // 0x140e243e4: imul rbx, rdx
    rbx = t15;

    // 0x140e243e8: mov rcx, rbx
    rcx = v3649;

    // 0x140e243eb: shr rcx, 0x3c
    rcx = t16;

    // 0x140e243ef: mov rsi, rbx
    rsi = v3649;

    // 0x140e243f2: shr rsi, 0x20
    rsi = t17;

    // 0x140e243f6: shr rsi, cl
    rsi = t18;

    // 0x140e243f9: xor rsi, rbx
    rsi = t19;

    // 0x140e24406: mov r8, r12
    r8 = v2673;

    // 0x140e24409: mov r12, r9
    r12 = v3636;

    // 0x140e2440c: xor r12, rbx
    r12 = t20;

    // 0x140e2440f: imul r12, rbx
    r12 = t21;

    // 0x140e24413: mov rcx, r12
    rcx = v3698;

    // 0x140e24416: shr rcx, 0x3c
    rcx = t22;

    // 0x140e2441a: mov rdi, r12
    rdi = v3698;

    // 0x140e2441d: shr rdi, 0x20
    rdi = t23;

    // 0x140e24421: shr rdi, cl
    rdi = t24;

    // 0x140e24424: imul rsi, rdx
    rsi = t25;

    // 0x140e24428: xor rdi, r12
    rdi = t26;

    // 0x140e2442b: imul rdi, rbx
    rdi = t27;

    // 0x140e24439: mov r12, r9
    r12 = v3636;

    // 0x140e2443c: xor r12, rdx
    r12 = t28;

    // 0x140e2443f: imul r12, rdx
    r12 = t29;

    // 0x140e24443: mov rcx, r12
    rcx = v3753;

    // 0x140e24446: shr rcx, 0x3c
    rcx = t30;

    // 0x140e2444a: mov rbx, r12
    rbx = v3753;

    // 0x140e2444d: shr rbx, 0x20
    rbx = t31;

    // 0x140e24451: shr rbx, cl
    rbx = t32;

    // 0x140e24454: xor rbx, r12
    rbx = t33;

    // 0x140e24457: imul rbx, rdx
    rbx = t34;

    // 0x140e2445b: xor rbx, rsi
    rbx = t35;

    // 0x140e24468: xor r12, rbx
    r12 = t36;

    // 0x140e24475: mov rax, r9
    rax = v3636;

    // 0x140e24478: xor rax, rdx
    rax = t37;

    // 0x140e2447b: imul rax, rdx
    rax = t38;

    // 0x140e2447f: mov rcx, rax
    rcx = v3820;

    // 0x140e24482: shr rcx, 0x3c
    rcx = t39;

    // 0x140e24486: mov rbx, rax
    rbx = v3820;

    // 0x140e24489: shr rbx, 0x20
    rbx = t40;

    // 0x140e2448d: shr rbx, cl
    rbx = t41;

    // 0x140e24490: xor rbx, rax
    rbx = t42;

    // 0x140e24493: imul rbx, rdx
    rbx = t43;

    // 0x140e24497: xor rbx, rsi
    rbx = t44;

    // 0x140e244a4: xor rax, rbx
    rax = t45;

    // 0x140e244a7: xor rdi, rsi
    rdi = t46;

    // 0x140e244bb: add rdx, rdi
    rdx = t47;

    // 0x140e244c0: or rax, r12
    rax = t48;

    // 0x140e244c7: mov rax, qword ptr [r8]
    rax = v2710;

    // 0x140e244d1: mov rax, qword ptr [r8 + 8]
    rax = v2048;

    // 0x140e244e4: mov rax, qword ptr [r8 + 0x100]
    rax = v2055;

    // 0x140e244f2: mov rax, qword ptr [r8 + 0x158]
    rax = v2059;

    // 0x140e24500: mov rax, qword ptr [r8 + 0x170]
    rax = v2049;

    // 0x140e24520: sete bl
    rbx = t49;

    // 0x140e2452d: mov r15, r9
    r15 = v3636;

    // 0x140e24530: xor r15, rax
    r15 = t50;

    // 0x140e24533: imul r15, rax
    r15 = t51;

    // 0x140e24537: mov rcx, r15
    rcx = v4035;

    // 0x140e2453a: shr rcx, 0x3c
    rcx = t52;

    // 0x140e2453e: mov r12, r15
    r12 = v4035;

    // 0x140e24541: shr r12, 0x20
    r12 = t53;

    // 0x140e24545: shr r12, cl
    r12 = t54;

    // 0x140e24556: xor r12, r15
    r12 = t55;

    // 0x140e24559: imul r12, rax
    r12 = t56;

    // 0x140e2455d: xor r12, rsi
    r12 = t57;

    // 0x140e2456f: sete cl
    rcx = t58;

    // 0x140e24572: mov r8, rcx
    r8 = v4112;

    // 0x140e2457f: mov rdi, r9
    rdi = v3636;

    // 0x140e24582: mov rsi, r9
    rsi = v3636;

    // 0x140e24585: xor rsi, rax
    rsi = t59;

    // 0x140e24588: imul rsi, rax
    rsi = t60;

    // 0x140e2458c: mov rcx, rsi
    rcx = v4129;

    // 0x140e2458f: shr rcx, 0x3c
    rcx = t61;

    // 0x140e24593: mov r14, rsi
    r14 = v4129;

    // 0x140e24596: shr r14, 0x20
    r14 = t62;

    // 0x140e2459a: shr r14, cl
    r14 = t63;

    // 0x140e2459d: and r8d, ebx
    r8 = t64;

    // 0x140e245a4: xor r14, rsi
    r14 = t65;

    // 0x140e245a7: imul r14, rax
    r14 = t66;

    // 0x140e245b5: xor r9, rax
    r9 = t67;

    // 0x140e245b8: imul r9, rax
    r9 = t68;

    // 0x140e245bc: mov rcx, r9
    rcx = v4197;

    // 0x140e245bf: shr rcx, 0x3c
    rcx = t69;

    // 0x140e245c3: mov rsi, r9
    rsi = v4197;

    // 0x140e245c6: shr rsi, 0x20
    rsi = t70;

    // 0x140e245ca: shr rsi, cl
    rsi = t71;

    // 0x140e245cd: xor rsi, r9
    rsi = t72;

    // 0x140e245d0: imul rsi, rax
    rsi = t73;

    // 0x140e245d4: xor r14, rsi
    r14 = t74;

    // 0x140e245e1: xor r9, r14
    r9 = t75;

    // 0x140e245ee: mov r14, rdi
    r14 = v4118;

    // 0x140e245f1: xor r14, rax
    r14 = t76;

    // 0x140e245f4: imul r14, rax
    r14 = t77;

    // 0x140e245f8: mov rcx, r14
    rcx = v4264;

    // 0x140e245fb: shr rcx, 0x3c
    rcx = t78;

    // 0x140e245ff: mov rbx, r14
    rbx = v4264;

    // 0x140e24602: shr rbx, 0x20
    rbx = t79;

    // 0x140e24606: shr rbx, cl
    rbx = t80;

    // 0x140e24609: xor rbx, r14
    rbx = t81;

    // 0x140e2460c: imul rbx, rax
    rbx = t82;

    // 0x140e24610: xor rbx, rsi
    rbx = t83;

    // 0x140e2461d: mov r14, rdi
    r14 = v4118;

    // 0x140e24620: mov r10, rdi
    r10 = v4118;

    // 0x140e24627: xor r14, rax
    r14 = t84;

    // 0x140e2462a: imul r14, rax
    r14 = t85;

    // 0x140e2462e: mov rcx, r14
    rcx = v4335;

    // 0x140e24631: shr rcx, 0x3c
    rcx = t86;

    // 0x140e24635: mov r15, r14
    r15 = v4335;

    // 0x140e24638: shr r15, 0x20
    r15 = t87;

    // 0x140e2463c: shr r15, cl
    r15 = t88;

    // 0x140e24649: xor rcx, rbx
    rcx = t89;

    // 0x140e2464c: or rcx, r9
    rcx = t90;

    // 0x140e2464f: xor r15, r14
    r15 = t91;

    // 0x140e24652: imul r15, rax
    r15 = t92;

    // 0x140e24656: xor r15, rsi
    r15 = t93;

    // 0x140e24663: xor rax, r15
    rax = t94;

    // 0x140e24666: imul rdx, r8
    rdx = t95;

    // 0x140e24676: mov r8, qword ptr [rbp - 0x18]
    r8 = v2836;

    // 0x140e2468b: sub r9, rdx
    r9 = t96;

    // 0x140e2468e: imul r9, rdi
    r9 = v4448;

    // 0x140e24694: or rax, rcx
    rax = t97;

    // 0x140e246a1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3108;

    // 0x140e246a5: mov r15, qword ptr [rax + rcx]
    r15 = v3061;

    // 0x140e246a9: sete dil
    rdi = t98;

    // 0x140e246b7: xor r10, rax
    r10 = t99;

    // 0x140e246ba: imul r10, rax
    r10 = t100;

    // 0x140e246be: mov rcx, r10
    rcx = v4491;

    // 0x140e246c1: shr rcx, 0x3c
    rcx = t101;

    // 0x140e246c5: mov rbx, r10
    rbx = v4491;

    // 0x140e246c8: shr rbx, 0x20
    rbx = t102;

    // 0x140e246cc: shr rbx, cl
    rbx = t103;

    // 0x140e246cf: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3243;

    // 0x140e246d3: mov r14, qword ptr [rbp - 8]
    r14 = v3280;

    // 0x140e246db: and edi, r8d
    rdi = t104;

    // 0x140e246e2: xor rbx, r10
    rbx = t105;

    // 0x140e246e5: imul rbx, rax
    rbx = t106;

    // 0x140e246e9: xor rbx, rsi
    rbx = t107;

    // 0x140e246ec: add r9, rdx
    r9 = t108;

    // 0x140e246ef: sub rbx, r9
    rbx = t109;

    // 0x140e246fc: add r14, rbx
    r14 = t110;

    // 0x140e246ff: imul r14, rdi
    r14 = t111;

    // 0x140e24703: add r14, r9
    r14 = t112;

    // 0x140e24710: mov rax, r15
    rax = v4478;

    // 0x140e2471a: mov rcx, rax
    rcx = v4621;

    // 0x140e24721: mov rdx, rax
    rdx = v4621;

    // 0x140e24738: mov r8, r15
    r8 = v4478;

    // 0x140e24742: mov rcx, r8
    rcx = v4668;

    // 0x140e24749: mov rax, r8
    rax = v4668;

    // 0x140e2476b: mov rdi, r15
    rdi = v4478;

    // 0x140e24775: mov rcx, rdi
    rcx = v4730;

    // 0x140e2477c: mov r8, rdi
    r8 = v4730;

    // 0x140e247ad: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2956;

    // 0x140e247be: sub rdx, r14
    rdx = t113;

    // 0x140e247e0: mov rdi, r15
    rdi = v4478;

    // 0x140e247e3: mov r10, r15
    r10 = v4478;

    // 0x140e247f4: mov rcx, rdi
    rcx = v4873;

    // 0x140e247fb: mov r8, rdi
    r8 = v4873;

    // 0x140e2482d: mov rdi, r10
    rdi = v4853;

    // 0x140e24837: mov rcx, rdi
    rcx = v4950;

    // 0x140e2483e: mov r8, rdi
    r8 = v4950;

    // 0x140e24860: mov rax, r8
    rax = v5010;

    // 0x140e24863: sub rax, r14
    rax = t114;

    // 0x140e24866: sub rax, rdx
    rax = v5030;

    // 0x140e24873: add rsi, rax
    rsi = t115;

    // 0x140e24884: imul rcx, qword ptr [rbp - 0x88]
    rcx = t116;

    // 0x140e24896: mov r8, rcx
    r8 = v5060;

    // 0x140e24899: mov r11, rcx
    r11 = v5060;

    // 0x140e2489c: xor r8, rax
    r8 = t117;

    // 0x140e2489f: imul r8, rax
    r8 = t118;

    // 0x140e248a3: mov rcx, r8
    rcx = v5077;

    // 0x140e248a6: shr rcx, 0x3c
    rcx = t119;

    // 0x140e248aa: mov rdi, r8
    rdi = v5077;

    // 0x140e248ad: shr rdi, 0x20
    rdi = t120;

    // 0x140e248b1: shr rdi, cl
    rdi = t121;

    // 0x140e248be: mov r10, r11
    r10 = v5068;

    // 0x140e248c1: mov rbx, r11
    rbx = v5068;

    // 0x140e248c4: xor r10, r9
    r10 = t122;

    // 0x140e248c7: imul r10, r9
    r10 = t123;

    // 0x140e248cb: mov rcx, r10
    rcx = v5119;

    // 0x140e248ce: shr rcx, 0x3c
    rcx = t124;

    // 0x140e248d2: mov r11, r10
    r11 = v5119;

    // 0x140e248d5: shr r11, 0x20
    r11 = t125;

    // 0x140e248d9: shr r11, cl
    r11 = t126;

    // 0x140e248dc: xor rdi, r8
    rdi = t127;

    // 0x140e248df: imul rdi, rax
    rdi = t128;

    // 0x140e248e3: xor r11, r10
    r11 = t129;

    // 0x140e248e6: imul r11, r9
    r11 = t130;

    // 0x140e248ea: xor r11, rdi
    r11 = t131;

    // 0x140e248f7: xor rax, r11
    rax = t132;

    // 0x140e24904: mov r11, rbx
    r11 = v5110;

    // 0x140e24907: mov r9, rbx
    r9 = v5110;

    // 0x140e2490a: xor r9, r8
    r9 = t133;

    // 0x140e2490d: imul r9, r8
    r9 = t134;

    // 0x140e24911: mov rcx, r9
    rcx = v5199;

    // 0x140e24914: shr rcx, 0x3c
    rcx = t135;

    // 0x140e24918: mov r10, r9
    r10 = v5199;

    // 0x140e2491b: shr r10, 0x20
    r10 = t136;

    // 0x140e2491f: shr r10, cl
    r10 = t137;

    // 0x140e24922: xor r10, r9
    r10 = t138;

    // 0x140e24925: imul r10, r8
    r10 = t139;

    // 0x140e24929: xor r10, rdi
    r10 = t140;

    // 0x140e24936: xor rcx, r10
    rcx = t141;

    // 0x140e24940: mov r9, qword ptr [rbp - 0x38]
    r9 = v2935;

    // 0x140e2494b: add r15, r14
    r15 = v4602;

    // 0x140e24958: sub r8, r15
    r8 = t142;

    // 0x140e2496a: or rcx, rax
    rcx = t143;

    // 0x140e2496d: sete bl
    rbx = t144;

    // 0x140e2497d: mov r9, r11
    r9 = v5188;

    // 0x140e24984: xor r9, rax
    r9 = t145;

    // 0x140e24987: imul r9, rax
    r9 = t146;

    // 0x140e2498b: mov rcx, r9
    rcx = v5345;

    // 0x140e2498e: shr rcx, 0x3c
    rcx = t147;

    // 0x140e24992: mov r10, r9
    r10 = v5345;

    // 0x140e24995: shr r10, 0x20
    r10 = t148;

    // 0x140e24999: shr r10, cl
    r10 = t149;

    // 0x140e2499c: xor r10, r9
    r10 = t150;

    // 0x140e2499f: imul r10, rax
    r10 = t151;

    // 0x140e249a3: xor r10, rdi
    r10 = t152;

    // 0x140e249b6: sete r12b
    r12 = t153;

    // 0x140e249c4: mov r10, r11
    r10 = v5188;

    // 0x140e249c7: xor r10, r9
    r10 = t154;

    // 0x140e249ca: imul r10, r9
    r10 = t155;

    // 0x140e249ce: mov rcx, r10
    rcx = v5422;

    // 0x140e249d1: shr rcx, 0x3c
    rcx = t156;

    // 0x140e249d5: mov rax, r10
    rax = v5422;

    // 0x140e249d8: shr rax, 0x20
    rax = t157;

    // 0x140e249dc: shr rax, cl
    rax = t158;

    // 0x140e249e5: xor rax, r10
    rax = t159;

    // 0x140e249e8: imul rax, r9
    rax = t160;

    // 0x140e249ec: xor rax, rdi
    rax = t161;

    // 0x140e249ef: mov rcx, rax
    rcx = v5471;

    // 0x140e249f2: sub rcx, r14
    rcx = t162;

    // 0x140e249f5: sub rcx, rdx
    rcx = v5480;

    // 0x140e249f8: sub rcx, rsi
    rcx = v5488;

    // 0x140e249fb: sub rcx, r8
    rcx = v5496;

    // 0x140e24a08: add rdx, rcx
    rdx = t163;

    // 0x140e24a0b: add r15, qword ptr [rbp - 0x90]
    r15 = t164;

    // 0x140e24a12: add r15, r8
    r15 = v5522;

    // 0x140e24a19: add r15, rdx
    r15 = v5530;

    // 0x140e24a3d: mov r11, r13
    r11 = v2792;

    // 0x140e24a40: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3942;

    // 0x140e24a44: sub rdi, r9
    rdi = t165;

    // 0x140e24a4d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4536;

    // 0x140e24a51: or rcx, rsi
    rcx = v5613;

    // 0x140e24a5e: lea r10, [rdi + rdx]
    r10 = t166;

    // 0x140e24a62: imul r10, rcx
    r10 = t167;

    // 0x140e24a66: mov rbx, rcx
    rbx = v5615;

    // 0x140e24a69: sub rdx, r10
    rdx = t168;

    // 0x140e24a6c: mov rcx, rdx
    rcx = v5632;

    // 0x140e24a6f: add rdx, rdi
    rdx = t169;

    // 0x140e24a72: sub rax, qword ptr [rbp - 8]
    rax = t170;

    // 0x140e24a80: add rdi, rax
    rdi = t171;

    // 0x140e24a83: mov r15, rdi
    r15 = v5660;

    // 0x140e24a90: imul rdi, qword ptr [rbp - 0x60]
    rdi = t172;

    // 0x140e24a9f: add rax, rdi
    rax = t173;

    // 0x140e24aa2: imul rax, qword ptr [rbp - 0x78]
    rax = v5678;

    // 0x140e24aab: sub rdi, rax
    rdi = t174;

    // 0x140e24ab8: add rax, rdi
    rax = t175;

    // 0x140e24abb: imul rax, rsi
    rax = t176;

    // 0x140e24ac3: sub rdi, rax
    rdi = t177;

    // 0x140e24ad0: add rax, rdi
    rax = t178;

    // 0x140e24ad3: mov r14, qword ptr [rbp - 0x20]
    r14 = v4816;

    // 0x140e24adf: sub rdi, rax
    rdi = v5734;

    // 0x140e24aec: lea rax, [rdi + rsi]
    rax = t179;

    // 0x140e24af0: mov r13, qword ptr [rbp - 0x18]
    r13 = v4981;

    // 0x140e24aff: sub rdi, rax
    rdi = v5769;

    // 0x140e24b0c: add rax, rdi
    rax = t180;

    // 0x140e24b0f: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5290;

    // 0x140e24b21: sub rdi, rax
    rdi = v5798;

    // 0x140e24b24: add rdi, rsi
    rdi = t181;

    // 0x140e24b27: mov rax, r13
    rax = v5781;

    // 0x140e24b2a: or rax, r12
    rax = v5453;

    // 0x140e24b43: or r12, r8
    r12 = v5816;

    // 0x140e24b46: sub rcx, r9
    rcx = t182;

    // 0x140e24b49: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4478;

    // 0x140e24b50: add r15, rcx
    r15 = t183;

    // 0x140e24b53: add rcx, qword ptr [rbp - 0x48]
    rcx = t184;

    // 0x140e24b57: add r10, r9
    r10 = t185;

    // 0x140e24b5e: sub rdx, r15
    rdx = v5642;

    // 0x140e24b61: sub rcx, r15
    rcx = v5913;

    // 0x140e24b64: add r10, r15
    r10 = v5921;

    // 0x140e24b6b: mov r8, r13
    r8 = v5781;

    // 0x140e24b6e: sub rcx, rdx
    rcx = v5941;

    // 0x140e24b71: add r10, rdx
    r10 = v5949;

    // 0x140e24b7e: add rdx, r10
    rdx = t186;

    // 0x140e24b85: add rdx, rcx
    rdx = v5981;

    // 0x140e24b92: mov rax, qword ptr [rbp - 0xc0]
    rax = v5542;

    // 0x140e24b99: lea rcx, [r10 + rax]
    rcx = t187;

    // 0x140e24b9d: add rcx, 0x37628
    rcx = t188;

    // 0x140e24ba8: mov rax, qword ptr [rbp - 0x80]
    rax = v3687;

    // 0x140e24bbd: mov rax, qword ptr [rbp - 0xd8]
    rax = v4009;

    // 0x140e24bd6: add r14, qword ptr [rbp - 0xe0]
    r14 = v3955;

    // 0x140e24be7: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2838;

    // 0x140e24bee: add rax, rcx
    rax = t189;

    // 0x140e24bf1: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3981;

    // 0x140e24bf8: sub rdx, rcx
    rdx = t190;

    // 0x140e24c05: mov rsi, r11
    rsi = v5592;

    // 0x140e24c0b: add rax, rcx
    rax = t191;

    // 0x140e24c0e: sub rdx, rcx
    rdx = t192;

    // 0x140e24c1b: add rcx, rdx
    rcx = t193;

    // 0x140e24c1e: mov r15, qword ptr [rbp - 0x38]
    r15 = v5563;

    // 0x140e24c26: or r15, qword ptr [rbp - 0x58]
    r15 = v2975;

    // 0x140e24c2a: mov r9, r12
    r9 = v5888;

    // 0x140e24c2d: or r9, r15
    r9 = v6140;

    // 0x140e24c30: or r9, r8
    r9 = v6149;

    // 0x140e24c33: imul r9, rcx
    r9 = v6123;

    // 0x140e24c37: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3306;

    // 0x140e24c3b: mov r11, qword ptr [rbp - 0x98]
    r11 = v3509;

    // 0x140e24c49: mov r8, rbx
    r8 = v5630;

    // 0x140e24c4c: imul r8, rcx
    r8 = t194;

    // 0x140e24c5c: add r9, rax
    r9 = t195;

    // 0x140e24c5f: shr eax, cl
    rax = t196;

    // 0x140e24c7c: imul esi, eax
    rsi = t197;

    // 0x140e24c7f: mov rcx, rax
    rcx = v6233;

    // 0x140e24c82: sub rcx, r11
    rcx = t198;

    // 0x140e24c85: sub rcx, r8
    rcx = t199;

    // 0x140e24c88: mov rax, qword ptr [rbp - 0x20]
    rax = v4816;

    // 0x140e24c90: or rax, qword ptr [rbp - 0x78]
    rax = v4428;

    // 0x140e24c94: or rax, qword ptr [rbp - 0x60]
    rax = t200;

    // 0x140e24c98: or rax, qword ptr [rbp - 0x10]
    rax = t201;

    // 0x140e24c9c: or rax, r12
    rax = v6309;

    // 0x140e24c9f: mov r11, qword ptr [rbp - 0x18]
    r11 = v4981;

    // 0x140e24ca3: or rax, r11
    rax = v6316;

    // 0x140e24ca6: imul rax, r14
    rax = t202;

    // 0x140e24caa: add rax, r13
    rax = v6332;

    // 0x140e24cad: mov r8, qword ptr [rbp - 0x80]
    r8 = v3687;

    // 0x140e24cce: and esi, edx
    rsi = t203;

    // 0x140e24cd0: or rsi, rax
    rsi = t204;

    // 0x140e24cd3: or r15, r11
    r15 = v6140;

    // 0x140e24cd6: mov r13, r11
    r13 = v6323;

    // 0x140e24cd9: mov rax, qword ptr [rbp - 0x68]
    rax = v3994;

    // 0x140e24cdd: sub rax, rsi
    rax = t205;

    // 0x140e24ce0: imul rax, r15
    rax = v6408;

    // 0x140e24ce8: mov r15, qword ptr [rbp - 0x88]
    r15 = v3968;

    // 0x140e24cf9: imul rbx, r15
    rbx = t206;

    // 0x140e24d01: mov r14, qword ptr [rbp - 0x30]
    r14 = v5188;

    // 0x140e24d05: sub r14, rsi
    r14 = t207;

    // 0x140e24d08: sub r14, rax
    r14 = t208;

    // 0x140e24d0f: mov r11, r12
    r11 = v5888;

    // 0x140e24d12: or r11, r13
    r11 = v6404;

    // 0x140e24d15: mov r12, qword ptr [rbp - 0x58]
    r12 = v6192;

    // 0x140e24d19: mov rax, qword ptr [rbp - 0x98]
    rax = v3509;

    // 0x140e24d20: add rax, r12
    rax = t209;

    // 0x140e24d23: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6171;

    // 0x140e24d27: sub rdx, r12
    rdx = t210;

    // 0x140e24d2a: add rax, rcx
    rax = v6478;

    // 0x140e24d2d: sub rdx, rcx
    rdx = v6488;

    // 0x140e24d34: add rdx, rax
    rdx = v6496;

    // 0x140e24d3e: add rbx, r15
    rbx = v6431;

    // 0x140e24d4f: mov rax, qword ptr [rbp - 0x68]
    rax = v6416;

    // 0x140e24d53: add rax, rsi
    rax = t211;

    // 0x140e24d56: add r14, rax
    r14 = v6567;

    // 0x140e24d6a: add rax, qword ptr [rbp - 0xf0]
    rax = t212;

    // 0x140e24d71: mov r9, qword ptr [rbp - 0x60]
    r9 = v4159;

    // 0x140e24d75: imul rax, r9
    rax = t213;

    // 0x140e24d79: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3929;

    // 0x140e24d80: add rax, rsi
    rax = t214;

    // 0x140e24d8d: sub rcx, rax
    rcx = t215;

    // 0x140e24da2: add rdx, rax
    rdx = t216;

    // 0x140e24da5: add rdx, rcx
    rdx = v6636;

    // 0x140e24dd1: mov rcx, qword ptr [rbp - 8]
    rcx = v5010;

    // 0x140e24de5: add rax, qword ptr [rbp - 0xa8]
    rax = v6701;

    // 0x140e24df3: imul r10, r9
    r10 = t217;

    // 0x140e24df7: add r10, qword ptr [rbp - 0xf8]
    r10 = t218;

    // 0x140e24dfe: add r10, qword ptr [rbp - 0x50]
    r10 = t219;

    // 0x140e24e02: add r10, qword ptr [rbp - 0x40]
    r10 = t220;

    // 0x140e24e06: add r10, qword ptr [rbp - 0x28]
    r10 = v6748;

    // 0x140e24e0a: add r10, qword ptr [rbp - 0xb8]
    r10 = v6756;

    // 0x140e24e11: add r10, qword ptr [rbp - 0xb0]
    r10 = v6764;

    // 0x140e24e18: add r10, rdi
    r10 = v6772;

    // 0x140e24e25: add rax, r10
    rax = t221;

    // 0x140e24e28: add rax, qword ptr [rbp - 0x48]
    rax = t222;

    // 0x140e24e2c: mov r12, r8
    r12 = v6344;

    // 0x140e24e36: pop rbp
    rbp = v2057;

    // 0x14043daf6: mov rsp, r12
    rsp = v6806;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5993;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6336;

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
    rax = v6516;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6535;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6224;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6575;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043db06: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t223;
    *(uint8_t*)0x7fff001fee4e = t224;
    *(uint8_t*)0x7fff001fee4d = t225;
    *(uint8_t*)0x7fff001fee4c = t226;
    *(uint8_t*)0x7fff001fee4b = t227;
    *(uint8_t*)0x7fff001fee4a = t228;
    *(uint8_t*)0x7fff001fee49 = t229;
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
    *(uint8_t*)0x7fff001fee77 = t230;
    *(uint8_t*)0x7fff001fee76 = t231;
    *(uint8_t*)0x7fff001fee75 = t232;
    *(uint8_t*)0x7fff001fee74 = t233;
    *(uint8_t*)0x7fff001fee73 = t234;
    *(uint8_t*)0x7fff001fee72 = t235;
    *(uint8_t*)0x7fff001fee71 = t236;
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
    *(uint8_t*)0x7fff001fee97 = t237;
    *(uint8_t*)0x7fff001fee96 = t238;
    *(uint8_t*)0x7fff001fee95 = t239;
    *(uint8_t*)0x7fff001fee94 = t240;
    *(uint8_t*)0x7fff001fee93 = t241;
    *(uint8_t*)0x7fff001fee92 = t242;
    *(uint8_t*)0x7fff001fee91 = t243;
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
    *(uint8_t*)0x7fff001feecf = t244;
    *(uint8_t*)0x7fff001feece = t245;
    *(uint8_t*)0x7fff001feecd = t246;
    *(uint8_t*)0x7fff001feecc = t247;
    *(uint8_t*)0x7fff001feecb = t248;
    *(uint8_t*)0x7fff001feeca = t249;
    *(uint8_t*)0x7fff001feec9 = t250;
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
    *(uint8_t*)0x7fff001fee27 = t251;
    *(uint8_t*)0x7fff001fee26 = t252;
    *(uint8_t*)0x7fff001fee25 = t253;
    *(uint8_t*)0x7fff001fee24 = t254;
    *(uint8_t*)0x7fff001fee23 = t255;
    *(uint8_t*)0x7fff001fee22 = t256;
    *(uint8_t*)0x7fff001fee21 = t257;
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
    *(uint8_t*)0x7fff001fef2f = t258;
    *(uint8_t*)0x7fff001fef2e = t259;
    *(uint8_t*)0x7fff001fef2d = t260;
    *(uint8_t*)0x7fff001fef2c = t261;
    *(uint8_t*)0x7fff001fef2b = t262;
    *(uint8_t*)0x7fff001fef2a = t263;
    *(uint8_t*)0x7fff001fef29 = t264;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t265;
    *(uint8_t*)0x7fff001fef3e = t266;
    *(uint8_t*)0x7fff001fef3d = t267;
    *(uint8_t*)0x7fff001fef3c = t268;
    *(uint8_t*)0x7fff001fef3b = t269;
    *(uint8_t*)0x7fff001fef3a = t270;
    *(uint8_t*)0x7fff001fef39 = t271;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t272;
    *(uint8_t*)0x7fff001fef46 = t273;
    *(uint8_t*)0x7fff001fef45 = t274;
    *(uint8_t*)0x7fff001fef44 = t275;
    *(uint8_t*)0x7fff001fef43 = t276;
    *(uint8_t*)0x7fff001fef42 = t277;
    *(uint8_t*)0x7fff001fef41 = t278;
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
    *(uint8_t*)0x7fff001fef67 = t279;
    *(uint8_t*)0x7fff001fef66 = t280;
    *(uint8_t*)0x7fff001fef65 = t281;
    *(uint8_t*)0x7fff001fef64 = t282;
    *(uint8_t*)0x7fff001fef63 = t283;
    *(uint8_t*)0x7fff001fef62 = t284;
    *(uint8_t*)0x7fff001fef61 = t285;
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
    *(uint8_t*)0x7fff001fef97 = t286;
    *(uint8_t*)0x7fff001fef96 = t287;
    *(uint8_t*)0x7fff001fef95 = t288;
    *(uint8_t*)0x7fff001fef94 = t289;
    *(uint8_t*)0x7fff001fef93 = t290;
    *(uint8_t*)0x7fff001fef92 = t291;
    *(uint8_t*)0x7fff001fef91 = t292;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t293;
    *(uint8_t*)0x7fff001fef9e = t294;
    *(uint8_t*)0x7fff001fef9d = t295;
    *(uint8_t*)0x7fff001fef9c = t296;
    *(uint8_t*)0x7fff001fef9b = t297;
    *(uint8_t*)0x7fff001fef9a = t298;
    *(uint8_t*)0x7fff001fef99 = t299;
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
    *(uint8_t*)0x7fff001fefb7 = t300;
    *(uint8_t*)0x7fff001fefb6 = t301;
    *(uint8_t*)0x7fff001fefb5 = t302;
    *(uint8_t*)0x7fff001fefb4 = t303;
    *(uint8_t*)0x7fff001fefb3 = t304;
    *(uint8_t*)0x7fff001fefb2 = t305;
    *(uint8_t*)0x7fff001fefb1 = t306;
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

    // 0x140416fee: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14294c2ab: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14294c2bc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e240f1: push rbp
    *(uint8_t*)0x7fff001fee37 = t279;
    *(uint8_t*)0x7fff001fee36 = t280;
    *(uint8_t*)0x7fff001fee35 = t281;
    *(uint8_t*)0x7fff001fee34 = t282;
    *(uint8_t*)0x7fff001fee33 = t283;
    *(uint8_t*)0x7fff001fee32 = t284;
    *(uint8_t*)0x7fff001fee31 = t285;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e2411b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x53c847b5d6cef53;

    // 0x140e2412e: cmp r13, rax
    *(bytes<0>*)<sym> = 0x53c847b5d6cef54;

    // 0x140e24169: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2836;

    // 0x140e2418c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xab57842abefc0e56;

    // 0x140e241a1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf1bd7303901e0460;

    // 0x140e241b6: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf1bd7303901e045f;

    // 0x140e241bf: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2975;

    // 0x140e241e0: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t307;
    *(uint8_t*)0x7fff001fed36 = t308;
    *(uint8_t*)0x7fff001fed35 = t309;
    *(uint8_t*)0x7fff001fed34 = t310;
    *(uint8_t*)0x7fff001fed33 = t311;
    *(uint8_t*)0x7fff001fed32 = t312;
    *(uint8_t*)0x7fff001fed31 = t313;
    *(uint64_t*)0x7fff001fed30 = v2838;

    // 0x140e2422e: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t314;
    *(uint8_t*)0x7fff001fee16 = t315;
    *(uint8_t*)0x7fff001fee15 = t316;
    *(uint8_t*)0x7fff001fee14 = t317;
    *(uint8_t*)0x7fff001fee13 = t318;
    *(uint8_t*)0x7fff001fee12 = t319;
    *(uint8_t*)0x7fff001fee11 = t320;
    *(uint64_t*)0x7fff001fee10 = v3108;

    // 0x140e24295: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2956;

    // 0x140e2429c: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3243;

    // 0x140e242b4: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3280;

    // 0x140e242b8: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2935;

    // 0x140e242c4: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3306;

    // 0x140e2434a: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e24353: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e24387: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3535;

    // 0x140e24394: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xad;
    *(uint8_t*)0x7fff001fed9e = 0x13;
    *(uint8_t*)0x7fff001fed9d = 0x7;
    *(uint8_t*)0x7fff001fed9c = 0x36;
    *(uint8_t*)0x7fff001fed9b = 0x68;
    *(uint8_t*)0x7fff001fed9a = 0x5f;
    *(uint8_t*)0x7fff001fed99 = 0xeb;
    *(uint64_t*)0x7fff001fed98 = v3509;

    // 0x140e244aa: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t321;
    *(uint8_t*)0x7fff001fed46 = t322;
    *(uint8_t*)0x7fff001fed45 = t323;
    *(uint8_t*)0x7fff001fed44 = t324;
    *(uint8_t*)0x7fff001fed43 = t325;
    *(uint8_t*)0x7fff001fed42 = t326;
    *(uint8_t*)0x7fff001fed41 = t327;
    *(uint64_t*)0x7fff001fed40 = v3876;

    // 0x140e244c3: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v3687;

    // 0x140e244ca: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x60;
    *(uint8_t*)0x7fff001feda6 = 0xa9;
    *(uint8_t*)0x7fff001feda5 = 0x4;
    *(uint8_t*)0x7fff001feda4 = 0xbd;
    *(uint8_t*)0x7fff001feda3 = 0x51;
    *(uint8_t*)0x7fff001feda2 = 0x38;
    *(uint8_t*)0x7fff001feda1 = 0x21;
    *(uint64_t*)0x7fff001feda0 = v3929;

    // 0x140e244d5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t328;
    *(uint8_t*)0x7fff001fedf6 = t329;
    *(uint8_t*)0x7fff001fedf5 = t330;
    *(uint8_t*)0x7fff001fedf4 = t331;
    *(uint8_t*)0x7fff001fedf3 = t332;
    *(uint8_t*)0x7fff001fedf2 = t333;
    *(uint8_t*)0x7fff001fedf1 = t334;
    *(uint64_t*)0x7fff001fedf0 = v3942;

    // 0x140e244dd: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v3955;

    // 0x140e244eb: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t335;
    *(uint8_t*)0x7fff001fedae = t336;
    *(uint8_t*)0x7fff001fedad = t337;
    *(uint8_t*)0x7fff001fedac = t338;
    *(uint8_t*)0x7fff001fedab = t339;
    *(uint8_t*)0x7fff001fedaa = t340;
    *(uint8_t*)0x7fff001feda9 = t341;
    *(uint64_t*)0x7fff001feda8 = v3968;

    // 0x140e244f9: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t342;
    *(uint8_t*)0x7fff001fed4e = t343;
    *(uint8_t*)0x7fff001fed4d = t344;
    *(uint8_t*)0x7fff001fed4c = t345;
    *(uint8_t*)0x7fff001fed4b = t346;
    *(uint8_t*)0x7fff001fed4a = t347;
    *(uint8_t*)0x7fff001fed49 = t348;
    *(uint64_t*)0x7fff001fed48 = v3981;

    // 0x140e24507: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t349;
    *(uint8_t*)0x7fff001fedce = t350;
    *(uint8_t*)0x7fff001fedcd = t351;
    *(uint8_t*)0x7fff001fedcc = t352;
    *(uint8_t*)0x7fff001fedcb = t353;
    *(uint8_t*)0x7fff001fedca = t354;
    *(uint8_t*)0x7fff001fedc9 = t355;
    *(uint64_t*)0x7fff001fedc8 = v3994;

    // 0x140e24519: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4009;

    // 0x140e24552: mov qword ptr [rcx + r10], r14
    *(uint8_t*)0x7fff001fed2f = 0xd8;
    *(uint8_t*)0x7fff001fed2e = 0xaa;
    *(uint8_t*)0x7fff001fed2d = 0x3;
    *(uint8_t*)0x7fff001fed2c = 0x3e;
    *(uint8_t*)0x7fff001fed2b = 0xfa;
    *(uint8_t*)0x7fff001fed2a = 0x71;
    *(uint8_t*)0x7fff001fed29 = 0xb0;
    *(uint64_t*)0x7fff001fed28 = v3061;

    // 0x140e2456c: cmp r12, rax
    *(bytes<0>*)<sym> = t356;

    // 0x140e2459d: and r8d, ebx
    *(bytes<0>*)<sym> = t357;

    // 0x140e245a0: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t358;
    *(uint8_t*)0x7fff001fedd6 = t359;
    *(uint8_t*)0x7fff001fedd5 = t360;
    *(uint8_t*)0x7fff001fedd4 = t361;
    *(uint8_t*)0x7fff001fedd3 = t362;
    *(uint8_t*)0x7fff001fedd2 = t363;
    *(uint8_t*)0x7fff001fedd1 = t364;
    *(uint64_t*)0x7fff001fedd0 = v4159;

    // 0x140e24623: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t365;
    *(uint8_t*)0x7fff001fedee = t366;
    *(uint8_t*)0x7fff001feded = t367;
    *(uint8_t*)0x7fff001fedec = t368;
    *(uint8_t*)0x7fff001fedeb = t369;
    *(uint8_t*)0x7fff001fedea = t370;
    *(uint8_t*)0x7fff001fede9 = t371;
    *(uint64_t*)0x7fff001fede8 = v4118;

    // 0x140e2467d: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4428;

    // 0x140e246d7: mov qword ptr [r14 + rcx], r11
    *(uint8_t*)0x7fff001ff00f = 0xad;
    *(uint8_t*)0x7fff001ff00e = 0x13;
    *(uint8_t*)0x7fff001ff00d = 0x7;
    *(uint8_t*)0x7fff001ff00c = 0x36;
    *(uint8_t*)0x7fff001ff00b = 0x68;
    *(uint8_t*)0x7fff001ff00a = 0x5f;
    *(uint8_t*)0x7fff001ff009 = 0xeb;
    *(uint64_t*)0x7fff001ff008 = v3628;

    // 0x140e246db: and edi, r8d
    *(bytes<0>*)<sym> = t372;

    // 0x140e246de: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t373;
    *(uint8_t*)0x7fff001fee26 = t374;
    *(uint8_t*)0x7fff001fee25 = t375;
    *(uint8_t*)0x7fff001fee24 = t376;
    *(uint8_t*)0x7fff001fee23 = t377;
    *(uint8_t*)0x7fff001fee22 = t378;
    *(uint8_t*)0x7fff001fee21 = t379;
    *(uint64_t*)0x7fff001fee20 = v4536;

    // 0x140e247c5: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4816;

    // 0x140e247e6: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0xd8;
    *(uint8_t*)0x7fff001fed66 = 0xaa;
    *(uint8_t*)0x7fff001fed65 = 0x3;
    *(uint8_t*)0x7fff001fed64 = 0x3e;
    *(uint8_t*)0x7fff001fed63 = 0xfa;
    *(uint8_t*)0x7fff001fed62 = 0x71;
    *(uint8_t*)0x7fff001fed61 = 0xb0;
    *(uint64_t*)0x7fff001fed60 = v4478;

    // 0x140e2481c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xdfe9527ff15a0dbe;

    // 0x140e2484e: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4981;

    // 0x140e2485c: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x80;
    *(uint8_t*)0x7fff001fee2e = 0xc0;
    *(uint8_t*)0x7fff001fee2d = 0xb0;
    *(uint8_t*)0x7fff001fee2c = 0xa7;
    *(uint8_t*)0x7fff001fee2b = 0x7d;
    *(uint8_t*)0x7fff001fee2a = 0x2c;
    *(uint8_t*)0x7fff001fee29 = 0x1;
    *(uint64_t*)0x7fff001fee28 = v5010;

    // 0x140e2495f: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5290;

    // 0x140e24980: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t380;
    *(uint8_t*)0x7fff001fee06 = t381;
    *(uint8_t*)0x7fff001fee05 = t382;
    *(uint8_t*)0x7fff001fee04 = t383;
    *(uint8_t*)0x7fff001fee03 = t384;
    *(uint8_t*)0x7fff001fee02 = t385;
    *(uint8_t*)0x7fff001fee01 = t386;
    *(uint64_t*)0x7fff001fee00 = v5188;

    // 0x140e249b3: cmp r10, rax
    *(bytes<0>*)<sym> = t387;

    // 0x140e24a1c: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t388;
    *(uint8_t*)0x7fff001fed76 = t389;
    *(uint8_t*)0x7fff001fed75 = t390;
    *(uint8_t*)0x7fff001fed74 = t391;
    *(uint8_t*)0x7fff001fed73 = t392;
    *(uint8_t*)0x7fff001fed72 = t393;
    *(uint8_t*)0x7fff001fed71 = t394;
    *(uint64_t*)0x7fff001fed70 = v5542;

    // 0x140e24a29: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5563;

    // 0x140e24aa7: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t395;
    *(uint8_t*)0x7fff001fede6 = t396;
    *(uint8_t*)0x7fff001fede5 = t397;
    *(uint8_t*)0x7fff001fede4 = t398;
    *(uint8_t*)0x7fff001fede3 = t399;
    *(uint8_t*)0x7fff001fede2 = t400;
    *(uint8_t*)0x7fff001fede1 = t401;
    *(uint64_t*)0x7fff001fede0 = v5686;

    // 0x140e24abf: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t402;
    *(uint8_t*)0x7fff001fedf6 = t403;
    *(uint8_t*)0x7fff001fedf5 = t404;
    *(uint8_t*)0x7fff001fedf4 = t405;
    *(uint8_t*)0x7fff001fedf3 = t406;
    *(uint8_t*)0x7fff001fedf2 = t407;
    *(uint8_t*)0x7fff001fedf1 = t408;
    *(uint64_t*)0x7fff001fedf0 = v5719;

    // 0x140e24adb: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5754;

    // 0x140e24af8: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5783;

    // 0x140e24b1a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5818;

    // 0x140e24b2d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5851;

    // 0x140e24b38: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5869;

    // 0x140e24ba4: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t409;
    *(uint8_t*)0x7fff001fedee = t410;
    *(uint8_t*)0x7fff001feded = t411;
    *(uint8_t*)0x7fff001fedec = t412;
    *(uint8_t*)0x7fff001fedeb = t413;
    *(uint8_t*)0x7fff001fedea = t414;
    *(uint8_t*)0x7fff001fede9 = t415;
    *(uint64_t*)0x7fff001fede8 = v6007;

    // 0x140e24bac: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t409;
    *(uint8_t*)0x7fff001fee46 = t410;
    *(uint8_t*)0x7fff001fee45 = t411;
    *(uint8_t*)0x7fff001fee44 = t412;
    *(uint8_t*)0x7fff001fee43 = t413;
    *(uint8_t*)0x7fff001fee42 = t414;
    *(uint8_t*)0x7fff001fee41 = t415;
    *(uint64_t*)0x7fff001fee40 = v6007;

    // 0x140e24baf: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t416;
    *(uint8_t*)0x7fff001fee4e = t417;
    *(uint8_t*)0x7fff001fee4d = t418;
    *(uint8_t*)0x7fff001fee4c = t419;
    *(uint8_t*)0x7fff001fee4b = t420;
    *(uint8_t*)0x7fff001fee4a = t421;
    *(uint8_t*)0x7fff001fee49 = t422;
    *(uint64_t*)0x7fff001fee48 = v5993;

    // 0x140e24c45: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x52;
    *(uint8_t*)0x7fff001fedc6 = 0xec;
    *(uint8_t*)0x7fff001fedc5 = 0xf8;
    *(uint8_t*)0x7fff001fedc4 = 0xc9;
    *(uint8_t*)0x7fff001fedc3 = 0x97;
    *(uint8_t*)0x7fff001fedc2 = 0xa0;
    *(uint8_t*)0x7fff001fedc1 = 0x14;
    *(uint64_t*)0x7fff001fedc0 = v6171;

    // 0x140e24c50: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t423;
    *(uint8_t*)0x7fff001fedde = t424;
    *(uint8_t*)0x7fff001feddd = t425;
    *(uint8_t*)0x7fff001feddc = t426;
    *(uint8_t*)0x7fff001feddb = t427;
    *(uint8_t*)0x7fff001fedda = t428;
    *(uint8_t*)0x7fff001fedd9 = t429;
    *(uint64_t*)0x7fff001fedd8 = v6192;

    // 0x140e24c5f: shr eax, cl
    *(bytes<0>*)<sym> = t430;

    // 0x140e24c7c: imul esi, eax
    *(bytes<0>*)<sym> = t431;

    // 0x140e24cb1: mov qword ptr [r8 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t432;
    *(uint8_t*)0x7fff001fee8e = t433;
    *(uint8_t*)0x7fff001fee8d = t434;
    *(uint8_t*)0x7fff001fee8c = t435;
    *(uint8_t*)0x7fff001fee8b = t436;
    *(uint8_t*)0x7fff001fee8a = t437;
    *(uint8_t*)0x7fff001fee89 = t438;
    *(uint64_t*)0x7fff001fee88 = v6336;

    // 0x140e24cce: and esi, edx
    *(bytes<0>*)<sym> = t439;

    // 0x140e24ce4: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t440;
    *(uint8_t*)0x7fff001fedce = t441;
    *(uint8_t*)0x7fff001fedcd = t442;
    *(uint8_t*)0x7fff001fedcc = t443;
    *(uint8_t*)0x7fff001fedcb = t444;
    *(uint8_t*)0x7fff001fedca = t445;
    *(uint8_t*)0x7fff001fedc9 = t446;
    *(uint64_t*)0x7fff001fedc8 = v6416;

    // 0x140e24d37: mov qword ptr [r8 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t447;
    *(uint8_t*)0x7fff001fef36 = t448;
    *(uint8_t*)0x7fff001fef35 = t449;
    *(uint8_t*)0x7fff001fef34 = t450;
    *(uint8_t*)0x7fff001fef33 = t451;
    *(uint8_t*)0x7fff001fef32 = t452;
    *(uint8_t*)0x7fff001fef31 = t453;
    *(uint64_t*)0x7fff001fef30 = v6516;

    // 0x140e24d41: mov qword ptr [r8 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t454;
    *(uint8_t*)0x7fff001fef46 = t455;
    *(uint8_t*)0x7fff001fef45 = t456;
    *(uint8_t*)0x7fff001fef44 = t457;
    *(uint8_t*)0x7fff001fef43 = t458;
    *(uint8_t*)0x7fff001fef42 = t459;
    *(uint8_t*)0x7fff001fef41 = t460;
    *(uint64_t*)0x7fff001fef40 = v6535;

    // 0x140e24d48: mov qword ptr [r8 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t461;
    *(uint8_t*)0x7fff001fef9e = t462;
    *(uint8_t*)0x7fff001fef9d = t463;
    *(uint8_t*)0x7fff001fef9c = t464;
    *(uint8_t*)0x7fff001fef9b = t465;
    *(uint8_t*)0x7fff001fef9a = t466;
    *(uint8_t*)0x7fff001fef99 = t467;
    *(uint64_t*)0x7fff001fef98 = v6224;

    // 0x140e24d59: mov qword ptr [r8 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t468;
    *(uint8_t*)0x7fff001fefb6 = t469;
    *(uint8_t*)0x7fff001fefb5 = t470;
    *(uint8_t*)0x7fff001fefb4 = t471;
    *(uint8_t*)0x7fff001fefb3 = t472;
    *(uint8_t*)0x7fff001fefb2 = t473;
    *(uint8_t*)0x7fff001fefb1 = t474;
    *(uint64_t*)0x7fff001fefb0 = v6575;

    // 0x140e24da8: mov qword ptr [r8 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t475;
    *(uint8_t*)0x7fff001fefde = t476;
    *(uint8_t*)0x7fff001fefdd = t477;
    *(uint8_t*)0x7fff001fefdc = t478;
    *(uint8_t*)0x7fff001fefdb = t479;
    *(uint8_t*)0x7fff001fefda = t480;
    *(uint8_t*)0x7fff001fefd9 = t481;
    *(uint64_t*)0x7fff001fefd8 = v6644;

    // 0x140e24db9: mov qword ptr [r8 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xaf;
    *(uint8_t*)0x7fff001fefe6 = 0xe1;
    *(uint8_t*)0x7fff001fefe5 = 0x25;
    *(uint8_t*)0x7fff001fefe4 = 0xbb;
    *(uint8_t*)0x7fff001fefe3 = 0x16;
    *(uint8_t*)0x7fff001fefe2 = 0x6d;
    *(uint8_t*)0x7fff001fefe1 = 0x34;
    *(uint64_t*)0x7fff001fefe0 = v6663;

    // 0x140e24dca: mov qword ptr [r8 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x2a;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0xfd;
    *(uint8_t*)0x7fff001fefec = 0xd5;
    *(uint8_t*)0x7fff001fefeb = 0xe6;
    *(uint8_t*)0x7fff001fefea = 0x13;
    *(uint8_t*)0x7fff001fefe9 = 0xc1;
    *(uint64_t*)0x7fff001fefe8 = v6676;

    // 0x140e24dec: mov qword ptr [r8 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0x1;
    *(uint8_t*)0x7fff001feff6 = 0x2b;
    *(uint8_t*)0x7fff001feff5 = 0xc3;
    *(uint8_t*)0x7fff001feff4 = 0xf1;
    *(uint8_t*)0x7fff001feff3 = 0x24;
    *(uint8_t*)0x7fff001feff2 = 0xc0;
    *(uint8_t*)0x7fff001feff1 = 0xaa;
    *(uint64_t*)0x7fff001feff0 = v6709;

    // 0x14043daf9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xda;
    *(uint64_t*)0x7fff001fee38 = 0x14043dafe;

    // 0x14043db06: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xdb;
    *(uint64_t*)0x7fff001feff8 = 0x14043db0a;

    // 0xad130736685feb55: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t482;
    *(uint8_t*)0xad130736685feb55 = t482;

    // 0xad130736685feb57: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t483;
    *(uint8_t*)0xad130736685feb55 = t483;

    // 0xad130736685feb59: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t484;
    *(uint8_t*)0xad130736685feb55 = t484;

    // 0xad130736685feb5b: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t485;
    *(uint8_t*)0xad130736685feb55 = t485;

    // 0xad130736685feb5d: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t486;
    *(uint8_t*)0xad130736685feb55 = t486;

    // 0xad130736685feb5f: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t487;
    *(uint8_t*)0xad130736685feb55 = t487;

    // 0xad130736685feb61: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t488;
    *(uint8_t*)0xad130736685feb55 = t488;

    // 0xad130736685feb63: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t489;
    *(uint8_t*)0xad130736685feb55 = t489;

    // 0xad130736685feb65: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t490;
    *(uint8_t*)0xad130736685feb55 = t490;

    // 0xad130736685feb67: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t491;
    *(uint8_t*)0xad130736685feb55 = t491;

    // 0xad130736685feb69: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t492;
    *(uint8_t*)0xad130736685feb55 = t492;

    // 0xad130736685feb6b: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t493;
    *(uint8_t*)0xad130736685feb55 = t493;

    // 0xad130736685feb6d: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t494;
    *(uint8_t*)0xad130736685feb55 = t494;

    // 0xad130736685feb6f: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t495;
    *(uint8_t*)0xad130736685feb55 = t495;

    // 0xad130736685feb71: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t496;
    *(uint8_t*)0xad130736685feb55 = t496;

    // 0xad130736685feb73: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t497;
    *(uint8_t*)0xad130736685feb55 = t497;

    // 0xad130736685feb75: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t498;
    *(uint8_t*)0xad130736685feb55 = t498;

    // 0xad130736685feb77: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t499;
    *(uint8_t*)0xad130736685feb55 = t499;

    // 0xad130736685feb79: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t500;
    *(uint8_t*)0xad130736685feb55 = t500;

    // 0xad130736685feb7b: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t501;
    *(uint8_t*)0xad130736685feb55 = t501;

    // 0xad130736685feb7d: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t502;
    *(uint8_t*)0xad130736685feb55 = t502;

    // 0xad130736685feb7f: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t503;
    *(uint8_t*)0xad130736685feb55 = t503;

    // 0xad130736685feb81: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t504;
    *(uint8_t*)0xad130736685feb55 = t504;

    // 0xad130736685feb83: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t505;
    *(uint8_t*)0xad130736685feb55 = t505;

    // 0xad130736685feb85: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t506;
    *(uint8_t*)0xad130736685feb55 = t506;

    // 0xad130736685feb87: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t507;
    *(uint8_t*)0xad130736685feb55 = t507;

    // 0xad130736685feb89: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t508;
    *(uint8_t*)0xad130736685feb55 = t508;

    // 0xad130736685feb8b: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t509;
    *(uint8_t*)0xad130736685feb55 = t509;

    // 0xad130736685feb8d: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t510;
    *(uint8_t*)0xad130736685feb55 = t510;

    // 0xad130736685feb8f: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t511;
    *(uint8_t*)0xad130736685feb55 = t511;

    // 0xad130736685feb91: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t512;
    *(uint8_t*)0xad130736685feb55 = t512;

    // 0xad130736685feb93: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t513;
    *(uint8_t*)0xad130736685feb55 = t513;

    // 0xad130736685feb95: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t514;
    *(uint8_t*)0xad130736685feb55 = t514;

    // 0xad130736685feb97: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t515;
    *(uint8_t*)0xad130736685feb55 = t515;

    // 0xad130736685feb99: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t516;
    *(uint8_t*)0xad130736685feb55 = t516;

    // 0xad130736685feb9b: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t517;
    *(uint8_t*)0xad130736685feb55 = t517;

    // 0xad130736685feb9d: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t518;
    *(uint8_t*)0xad130736685feb55 = t518;

    // 0xad130736685feb9f: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t519;
    *(uint8_t*)0xad130736685feb55 = t519;

    // 0xad130736685feba1: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t520;
    *(uint8_t*)0xad130736685feb55 = t520;

    // 0xad130736685feba3: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t521;
    *(uint8_t*)0xad130736685feb55 = t521;

    // 0xad130736685feba5: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t522;
    *(uint8_t*)0xad130736685feb55 = t522;

    // 0xad130736685feba7: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t523;
    *(uint8_t*)0xad130736685feb55 = t523;

    // 0xad130736685feba9: add byte ptr [rax], al
    *(uint8_t*)0xad130736685feb55 = t524;
    *(uint8_t*)0xad130736685feb55 = t524;
```
