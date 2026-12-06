# Devirtualized pseudocode — chain bdll_1803a9b2a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a9b2a` |
| seed | `0x41f3260a07de6925` |
| insns_emulated | `3123` |
| expected_insns | `747` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8d9d311a5808860` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 783 |
| raw mem_writes | 5522 |
| stmts after lifting | 1883 |
| constant-only writes before fold | 964 |
| constant-only writes after fold  | 964 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 458 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.88 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf8d9d311a5808862
```

## CSE common sub-expressions

```
    t1 = (v3299 ^ v3286)
    t2 = (v3446 ^ v3444)
    t3 = (v3450 * v3444)
    t4 = (v3461 >> 0x3c)
    t5 = (v3470 >> 0x20)
    t6 = (v3472 >> (zext<64>(extract<7:0>(v3463)) & 0x3f))
    t7 = (v3479 ^ v3457)
    t8 = (v3506 * v3444)
    t9 = (v3517 ^ v3519)
   t10 = (v3521 * v3519)
   t11 = (v3532 >> 0x3c)
   t12 = (v3541 >> 0x20)
   t13 = (v3543 >> (zext<64>(extract<7:0>(v3534)) & 0x3f))
   t14 = (v3550 ^ v3528)
   t15 = (v3557 * v3519)
   t16 = (v3564 ^ v3513)
   t17 = (v3575 ^ v3568)
   t18 = (v3584 ^ v3586)
   t19 = (v3588 * v3586)
   t20 = (v3599 >> 0x3c)
   t21 = (v3608 >> 0x20)
   t22 = (v3610 >> (zext<64>(extract<7:0>(v3601)) & 0x3f))
   t23 = (v3617 ^ v3595)
   t24 = (v3624 * v3586)
   t25 = (v3631 ^ v3513)
   t26 = (v3642 ^ v3657)
   t27 = (v3659 * v3657)
   t28 = (v3670 >> 0x3c)
   t29 = (v3679 >> 0x20)
   t30 = (v3681 >> (zext<64>(extract<7:0>(v3672)) & 0x3f))
   t31 = (v3695 ^ v3635)
   t32 = (v3697 | v3577)
   t33 = (v3688 ^ v3666)
   t34 = (v3711 * v3657)
   t35 = (v3718 ^ v3513)
   t36 = (v3729 ^ v3722)
   t37 = (v3731 | v3704)
   t38 = concat(0x0, ((v3790 == 1) ? 0x1 : 0x0))
   t39 = (v3796 ^ v3798)
   t40 = (v3800 * v3798)
   t41 = (v3811 >> 0x3c)
   t42 = (v3820 >> 0x20)
   t43 = (v3822 >> (zext<64>(extract<7:0>(v3813)) & 0x3f))
   t44 = zext<?>(v3836)
   t45 = (v3829 ^ v3807)
   t46 = (v3855 * v3798)
   t47 = (v3862 ^ v3513)
   t48 = (v3892 - v3884)
   t49 = (v3902 + v3894)
   t50 = (v3904 * v3837)
   t51 = (v3916 + v3884)
   t52 = (v3955 ^ v3953)
   t53 = (v3959 * v3953)
   t54 = (v3970 >> 0x3c)
   t55 = (v3979 >> 0x20)
   t56 = (v3981 >> (zext<64>(extract<7:0>(v3972)) & 0x3f))
   t57 = (v3988 ^ v3966)
   t58 = (v4004 ^ v4002)
   t59 = (v4006 * v4002)
   t60 = (v4017 >> 0x3c)
   t61 = (v4026 >> 0x20)
   t62 = (v4028 >> (zext<64>(extract<7:0>(v4019)) & 0x3f))
   t63 = (v3995 * v3953)
   t64 = (v4035 ^ v4013)
   t65 = (v4046 * v4002)
   t66 = (v4053 ^ v4042)
   t67 = (v4066 ^ v4064)
   t68 = (v4068 * v4064)
   t69 = (v4079 >> 0x3c)
   t70 = (v4088 >> 0x20)
   t71 = (v4090 >> (zext<64>(extract<7:0>(v4081)) & 0x3f))
   t72 = (v4104 ^ v4057)
   t73 = (v4097 ^ v4075)
   t74 = (v4113 * v4064)
   t75 = (v4120 ^ v4042)
   t76 = (v4131 ^ v4124)
   t77 = (v4133 | v4106)
   t78 = (v4149 ^ v4147)
   t79 = (v4162 * v4147)
   t80 = (v4173 >> 0x3c)
   t81 = (v4182 >> 0x20)
   t82 = (v4184 >> (zext<64>(extract<7:0>(v4175)) & 0x3f))
   t83 = (v4191 ^ v4169)
   t84 = (v4198 * v4147)
   t85 = (v4205 ^ v4042)
   t86 = (v4216 ^ v4209)
   t87 = (v4236 - v3949)
   t88 = (v4218 | v4140)
   t89 = concat(0x0, ((v4275 == 1) ? 0x1 : 0x0))
   t90 = (v4299 ^ v4297)
   t91 = (v4301 * v4297)
   t92 = (v4312 >> 0x3c)
   t93 = (v4321 >> 0x20)
   t94 = (v4323 >> (zext<64>(extract<7:0>(v4314)) & 0x3f))
   t95 = (v4330 ^ v4308)
   t96 = (v4337 * v4297)
   t97 = (v4344 ^ v4042)
   t98 = (v4366 - v3949)
   t99 = (v4397 + v4389)
  t100 = concat(extract<63:8>(v4348), 0x0)
  t101 = (v4642 - v4634)
  t102 = (v4914 - v3949)
  t103 = (v4953 + v4945)
  t104 = (v4634 + v4771)
  t105 = (v4979 + v4971)
  t106 = (v5029 >> 0x9)
  t107 = (v5090 - v5082)
  t108 = (v5161 * v5100)
  t109 = (v5168 + v5098)
  t110 = zext<?>(v5223)
  t111 = (v5215 ^ v3286)
  t112 = (v5247 | v5245)
  t113 = -(v5249)
  t114 = (v5256 + v5224)
  t115 = (v5264 + 0x1ff)
  t116 = (v5224 + v5245)
  t117 = concat(0x0, ((v5297 == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v5313)
  t119 = (v5322 & v5272)
  t120 = (v5314 << 0x27)
  t121 = (v5324 | v5331)
  t122 = -(v5226)
  t123 = (v5359 * v5338)
  t124 = (v5338 + v5351)
  t125 = (v5361 + v5351)
  t126 = (v5381 + v5351)
  t127 = (v5393 + v5351)
  t128 = (v5373 - v5408)
  t129 = (v5412 * v5159)
  t130 = (v5383 - v5408)
  t131 = (v5424 - v5420)
  t132 = (v5400 - v5408)
  t133 = (v5448 - v5420)
  t134 = (v5472 + v5464)
  t135 = (v5482 + v5408)
  t136 = (v5490 + v5420)
  t137 = (v5582 ^ v5668)
  t138 = (v5668 - v5677)
  t139 = (v5703 * v5679)
  t140 = (v5714 * v5677)
  t141 = (v5710 + v5677)
  t142 = (v5716 - v5744)
  t143 = (v5752 * v5687)
  t144 = (v4784 - v5744)
  t145 = (v5670 - v5744)
  t146 = (v5744 + v5760)
  t147 = (v5764 - v5760)
  t148 = (v5772 - v5760)
  t149 = (v5897 - v3319)
  t150 = (v5907 + v5899)
  t151 = (v5917 * v5919)
  t152 = (v5919 - v5925)
  t153 = (v5921 - v5925)
  t154 = (v5939 - v5935)
  t155 = (v5947 * v5687)
  t156 = (v5909 * v5687)
  t157 = (v5993 * v5687)
  t158 = (v5687 | v5738)
  t159 = (v6005 * v5889)
  t160 = (v6024 - v6016)
  t161 = (v6040 - v6016)
  t162 = (v6058 + v6050)
  t163 = (v5955 + v5935)
  t164 = (v5925 + v6142)
  t165 = -(v6142)
  t166 = (v6195 - v5959)
  t167 = (v6205 - v6203)
  t168 = (v6221 + v6213)
  t169 = (v6231 + v5959)
  t170 = (v6249 + v6241)
  t171 = (v6282 + v4348)
  t172 = (v5983 - v6001)
  t173 = (v6349 + v6341)
  t174 = (v6371 + v6363)
  t175 = (v6393 + v6001)
  t176 = (v6425 + v6417)
  t177 = (v6427 + v5049)
  t178 = (v6647 * v6645)
  t179 = (v6653 >> 0x20)
  t180 = (v6662 >> 0x3c)
  t181 = zext<?>(v6673)
  t182 = (v6671 >> (zext<64>(extract<7:0>(v6664)) & 0x3f))
  t183 = (v6676 ^ v6649)
  t184 = (v6683 * v6645)
  t185 = (v6690 ^ v6643)
  t186 = (v6641 << 0x9)
  t187 = (v6701 | v6477)
  t188 = zext<?>(v6716)
  t189 = (v6655 >> (zext<64>(extract<7:0>(v6664)) & 0x3f))
  t190 = (v6649 ^ v6719)
  t191 = (v6726 * v6645)
  t192 = (v6733 ^ v6643)
  t193 = (v6744 * v6694)
  t194 = -(v6746)
  t195 = (v6762 * v6694)
  t196 = -(v6764)
  t197 = (v6780 * v6694)
  t198 = -(v6782)
  t199 = (v6798 * v6694)
  t200 = -(v6800)
  t201 = (v6816 * v6737)
  t202 = (v6822 ^ v6643)
  t203 = (v6824 ^ v6818)
  t204 = (v6838 * v6694)
  t205 = (v6844 - v6840)
  t206 = extract<63:56>(v2059)
  t207 = extract<55:48>(v2059)
  t208 = extract<47:40>(v2059)
  t209 = extract<39:32>(v2059)
  t210 = extract<31:24>(v2059)
  t211 = extract<23:16>(v2059)
  t212 = extract<15:8>(v2059)
  t213 = extract<63:56>(v2050)
  t214 = extract<55:48>(v2050)
  t215 = extract<47:40>(v2050)
  t216 = extract<39:32>(v2050)
  t217 = extract<31:24>(v2050)
  t218 = extract<23:16>(v2050)
  t219 = extract<15:8>(v2050)
  t220 = extract<63:56>(v2056)
  t221 = extract<55:48>(v2056)
  t222 = extract<47:40>(v2056)
  t223 = extract<39:32>(v2056)
  t224 = extract<31:24>(v2056)
  t225 = extract<23:16>(v2056)
  t226 = extract<15:8>(v2056)
  t227 = extract<63:56>(v2048)
  t228 = extract<55:48>(v2048)
  t229 = extract<47:40>(v2048)
  t230 = extract<39:32>(v2048)
  t231 = extract<31:24>(v2048)
  t232 = extract<23:16>(v2048)
  t233 = extract<15:8>(v2048)
  t234 = extract<63:56>(v2049)
  t235 = extract<55:48>(v2049)
  t236 = extract<47:40>(v2049)
  t237 = extract<39:32>(v2049)
  t238 = extract<31:24>(v2049)
  t239 = extract<23:16>(v2049)
  t240 = extract<15:8>(v2049)
  t241 = extract<63:56>(v2055)
  t242 = extract<55:48>(v2055)
  t243 = extract<47:40>(v2055)
  t244 = extract<39:32>(v2055)
  t245 = extract<31:24>(v2055)
  t246 = extract<23:16>(v2055)
  t247 = extract<15:8>(v2055)
  t248 = extract<63:56>(v2054)
  t249 = extract<55:48>(v2054)
  t250 = extract<47:40>(v2054)
  t251 = extract<39:32>(v2054)
  t252 = extract<31:24>(v2054)
  t253 = extract<23:16>(v2054)
  t254 = extract<15:8>(v2054)
  t255 = extract<63:56>(v2051)
  t256 = extract<55:48>(v2051)
  t257 = extract<47:40>(v2051)
  t258 = extract<39:32>(v2051)
  t259 = extract<31:24>(v2051)
  t260 = extract<23:16>(v2051)
  t261 = extract<15:8>(v2051)
  t262 = extract<63:56>(v2247)
  t263 = extract<55:48>(v2247)
  t264 = extract<47:40>(v2247)
  t265 = extract<39:32>(v2247)
  t266 = extract<31:24>(v2247)
  t267 = extract<23:16>(v2247)
  t268 = extract<15:8>(v2247)
  t269 = extract<63:56>(v2058)
  t270 = extract<55:48>(v2058)
  t271 = extract<47:40>(v2058)
  t272 = extract<39:32>(v2058)
  t273 = extract<31:24>(v2058)
  t274 = extract<23:16>(v2058)
  t275 = extract<15:8>(v2058)
  t276 = extract<63:56>(v2053)
  t277 = extract<55:48>(v2053)
  t278 = extract<47:40>(v2053)
  t279 = extract<39:32>(v2053)
  t280 = extract<31:24>(v2053)
  t281 = extract<23:16>(v2053)
  t282 = extract<15:8>(v2053)
  t283 = extract<63:56>(v2057)
  t284 = extract<55:48>(v2057)
  t285 = extract<47:40>(v2057)
  t286 = extract<39:32>(v2057)
  t287 = extract<31:24>(v2057)
  t288 = extract<23:16>(v2057)
  t289 = extract<15:8>(v2057)
  t290 = extract<63:56>(v3286)
  t291 = extract<55:48>(v3286)
  t292 = extract<47:40>(v3286)
  t293 = extract<39:32>(v3286)
  t294 = extract<31:24>(v3286)
  t295 = extract<23:16>(v3286)
  t296 = extract<15:8>(v3286)
  t297 = extract<63:56>(v3301)
  t298 = extract<55:48>(v3301)
  t299 = extract<47:40>(v3301)
  t300 = extract<39:32>(v3301)
  t301 = extract<31:24>(v3301)
  t302 = extract<23:16>(v3301)
  t303 = extract<15:8>(v3301)
  t304 = extract<63:56>(v3448)
  t305 = extract<55:48>(v3448)
  t306 = extract<47:40>(v3448)
  t307 = extract<39:32>(v3448)
  t308 = extract<31:24>(v3448)
  t309 = extract<23:16>(v3448)
  t310 = extract<15:8>(v3448)
  t311 = (extract<31:0>(v3794) & 0x1)
  t312 = extract<63:56>(v3837)
  t313 = extract<55:48>(v3837)
  t314 = extract<47:40>(v3837)
  t315 = extract<39:32>(v3837)
  t316 = extract<31:24>(v3836)
  t317 = extract<23:16>(v3836)
  t318 = extract<15:8>(v3836)
  t319 = extract<63:56>(v3866)
  t320 = extract<55:48>(v3866)
  t321 = extract<47:40>(v3866)
  t322 = extract<39:32>(v3866)
  t323 = extract<31:24>(v3866)
  t324 = extract<23:16>(v3866)
  t325 = extract<15:8>(v3866)
  t326 = extract<63:56>(v3957)
  t327 = extract<55:48>(v3957)
  t328 = extract<47:40>(v3957)
  t329 = extract<39:32>(v3957)
  t330 = extract<31:24>(v3957)
  t331 = extract<23:16>(v3957)
  t332 = extract<15:8>(v3957)
  t333 = extract<63:56>(v4348)
  t334 = extract<55:48>(v4348)
  t335 = extract<47:40>(v4348)
  t336 = extract<39:32>(v4348)
  t337 = extract<31:24>(v4348)
  t338 = extract<23:16>(v4348)
  t339 = extract<15:8>(v4348)
  t340 = extract<63:56>(v3949)
  t341 = extract<55:48>(v3949)
  t342 = extract<47:40>(v3949)
  t343 = extract<39:32>(v3949)
  t344 = extract<31:24>(v3949)
  t345 = extract<23:16>(v3949)
  t346 = extract<15:8>(v3949)
  t347 = extract<63:56>(v4786)
  t348 = extract<55:48>(v4786)
  t349 = extract<47:40>(v4786)
  t350 = extract<39:32>(v4786)
  t351 = extract<31:24>(v4786)
  t352 = extract<23:16>(v4786)
  t353 = extract<15:8>(v4786)
  t354 = extract<63:56>(v4799)
  t355 = extract<55:48>(v4799)
  t356 = extract<47:40>(v4799)
  t357 = extract<39:32>(v4799)
  t358 = extract<31:24>(v4799)
  t359 = extract<23:16>(v4799)
  t360 = extract<15:8>(v4799)
  t361 = extract<63:56>(v5031)
  t362 = extract<55:48>(v5031)
  t363 = extract<47:40>(v5031)
  t364 = extract<39:32>(v5031)
  t365 = extract<31:24>(v5031)
  t366 = extract<23:16>(v5031)
  t367 = extract<15:8>(v5031)
  t368 = extract<63:56>(v5049)
  t369 = extract<55:48>(v5049)
  t370 = extract<47:40>(v5049)
  t371 = extract<39:32>(v5049)
  t372 = extract<31:24>(v5049)
  t373 = extract<23:16>(v5049)
  t374 = extract<15:8>(v5049)
  t375 = extract<63:56>(v5057)
  t376 = extract<55:48>(v5057)
  t377 = extract<47:40>(v5057)
  t378 = extract<39:32>(v5057)
  t379 = extract<31:24>(v5057)
  t380 = extract<23:16>(v5057)
  t381 = extract<15:8>(v5057)
  t382 = extract<63:56>(v5172)
  t383 = extract<55:48>(v5172)
  t384 = extract<47:40>(v5172)
  t385 = extract<39:32>(v5172)
  t386 = extract<31:24>(v5172)
  t387 = extract<23:16>(v5172)
  t388 = extract<15:8>(v5172)
  t389 = extract<31:0>(v5088)
  t390 = (v5280 - v5245)
  t391 = (v5280 - v5272)
  t392 = (extract<31:0>(v5303) - zext<?>(v5307))
  t393 = extract<63:56>(v5552)
  t394 = extract<55:48>(v5552)
  t395 = extract<47:40>(v5552)
  t396 = extract<39:32>(v5552)
  t397 = extract<31:24>(v5552)
  t398 = extract<23:16>(v5552)
  t399 = extract<15:8>(v5552)
  t400 = extract<63:56>(v5858)
  t401 = extract<55:48>(v5858)
  t402 = extract<47:40>(v5858)
  t403 = extract<39:32>(v5858)
  t404 = extract<31:24>(v5858)
  t405 = extract<23:16>(v5858)
  t406 = extract<15:8>(v5858)
  t407 = extract<63:56>(v6116)
  t408 = extract<55:48>(v6116)
  t409 = extract<47:40>(v6116)
  t410 = extract<39:32>(v6116)
  t411 = extract<31:24>(v6116)
  t412 = extract<23:16>(v6116)
  t413 = extract<15:8>(v6116)
  t414 = extract<63:56>(v5720)
  t415 = extract<55:48>(v5720)
  t416 = extract<47:40>(v5720)
  t417 = extract<39:32>(v5720)
  t418 = extract<31:24>(v5720)
  t419 = extract<23:16>(v5720)
  t420 = extract<15:8>(v5720)
  t421 = extract<63:56>(v6170)
  t422 = extract<55:48>(v6170)
  t423 = extract<47:40>(v6170)
  t424 = extract<39:32>(v6170)
  t425 = extract<31:24>(v6170)
  t426 = extract<23:16>(v6170)
  t427 = extract<15:8>(v6170)
  t428 = extract<63:56>(v6263)
  t429 = extract<55:48>(v6263)
  t430 = extract<47:40>(v6263)
  t431 = extract<39:32>(v6263)
  t432 = extract<31:24>(v6263)
  t433 = extract<23:16>(v6263)
  t434 = extract<15:8>(v6263)
  t435 = extract<63:56>(v6493)
  t436 = extract<55:48>(v6493)
  t437 = extract<47:40>(v6493)
  t438 = extract<39:32>(v6493)
  t439 = extract<31:24>(v6493)
  t440 = extract<23:16>(v6493)
  t441 = extract<15:8>(v6493)
  t442 = extract<63:56>(v6497)
  t443 = extract<55:48>(v6497)
  t444 = extract<47:40>(v6497)
  t445 = extract<39:32>(v6497)
  t446 = extract<31:24>(v6497)
  t447 = extract<23:16>(v6497)
  t448 = extract<15:8>(v6497)
  t449 = extract<63:56>(v6517)
  t450 = extract<55:48>(v6517)
  t451 = extract<47:40>(v6517)
  t452 = extract<39:32>(v6517)
  t453 = extract<31:24>(v6517)
  t454 = extract<23:16>(v6517)
  t455 = extract<15:8>(v6517)
  t456 = extract<63:56>(v6513)
  t457 = extract<55:48>(v6513)
  t458 = extract<47:40>(v6513)
  t459 = extract<39:32>(v6513)
  t460 = extract<31:24>(v6513)
  t461 = extract<23:16>(v6513)
  t462 = extract<15:8>(v6513)
  t463 = extract<63:56>(v6471)
  t464 = extract<55:48>(v6471)
  t465 = extract<47:40>(v6471)
  t466 = extract<39:32>(v6471)
  t467 = extract<31:24>(v6471)
  t468 = extract<23:16>(v6471)
  t469 = extract<15:8>(v6471)
  t470 = extract<63:56>(v6505)
  t471 = extract<55:48>(v6505)
  t472 = extract<47:40>(v6505)
  t473 = extract<39:32>(v6505)
  t474 = extract<31:24>(v6505)
  t475 = extract<23:16>(v6505)
  t476 = extract<15:8>(v6505)
  t477 = extract<31:0>(v6664)
  t478 = extract<7:0>(v6840)
  t479 = (0x2 * extract<7:0>(v6840))
  t480 = (0x3 * extract<7:0>(v6840))
  t481 = (0x4 * extract<7:0>(v6840))
  t482 = (0x5 * extract<7:0>(v6840))
  t483 = (0x6 * extract<7:0>(v6840))
  t484 = (0x7 * extract<7:0>(v6840))
  t485 = (0x8 * extract<7:0>(v6840))
  t486 = (0x9 * extract<7:0>(v6840))
  t487 = (0xa * extract<7:0>(v6840))
  t488 = (0xb * extract<7:0>(v6840))
  t489 = (0xc * extract<7:0>(v6840))
  t490 = (0xd * extract<7:0>(v6840))
  t491 = (0xe * extract<7:0>(v6840))
  t492 = (0xf * extract<7:0>(v6840))
  t493 = (0x10 * extract<7:0>(v6840))
  t494 = (0x11 * extract<7:0>(v6840))
  t495 = (0x12 * extract<7:0>(v6840))
  t496 = (0x13 * extract<7:0>(v6840))
  t497 = (0x14 * extract<7:0>(v6840))
  t498 = (0x15 * extract<7:0>(v6840))
  t499 = (0x16 * extract<7:0>(v6840))
  t500 = (0x17 * extract<7:0>(v6840))
  t501 = (0x18 * extract<7:0>(v6840))
  t502 = (0x19 * extract<7:0>(v6840))
  t503 = (0x1a * extract<7:0>(v6840))
  t504 = (0x1b * extract<7:0>(v6840))
  t505 = (0x1c * extract<7:0>(v6840))
  t506 = (0x1d * extract<7:0>(v6840))
  t507 = (0x1e * extract<7:0>(v6840))
  t508 = (0x1f * extract<7:0>(v6840))
  t509 = (0x20 * extract<7:0>(v6840))
  t510 = (0x21 * extract<7:0>(v6840))
  t511 = (0x22 * extract<7:0>(v6840))
  t512 = (0x23 * extract<7:0>(v6840))
  t513 = (0x24 * extract<7:0>(v6840))
  t514 = (0x25 * extract<7:0>(v6840))
  t515 = (0x26 * extract<7:0>(v6840))
  t516 = (0x27 * extract<7:0>(v6840))
  t517 = (0x28 * extract<7:0>(v6840))
  t518 = (0x29 * extract<7:0>(v6840))
  t519 = (0x2a * extract<7:0>(v6840))
  t520 = (0x2b * extract<7:0>(v6840))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d9ea76: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805b961f: mov rbp, rsp
    rbp = v2770;

    // 0x1805b9629: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x1805b962e: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x1805b9636: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1805b9680: mov rdx, rcx
    rdx = v2858;

    // 0x1805b9693: imul rsi, rax
    rsi = v2878;

    // 0x1805b96b5: mov rdx, rcx
    rdx = v2858;

    // 0x1805b96c8: imul rsi, rax
    rsi = v2949;

    // 0x1805b96f3: imul rdx, rax
    rdx = v3007;

    // 0x1805b96fa: mov r9, rsi
    r9 = v3019;

    // 0x1805b9707: mov r8, r15
    r8 = v2794;

    // 0x1805b970a: xor r8, rdi
    r8 = v3029;

    // 0x1805b9711: mov rcx, r8
    rcx = v3040;

    // 0x1805b9718: mov rsi, r8
    rsi = v3040;

    // 0x1805b973a: mov rdi, r15
    rdi = v2794;

    // 0x1805b973d: xor rdi, rdx
    rdi = v3099;

    // 0x1805b9744: mov rcx, rdi
    rcx = v3110;

    // 0x1805b974b: mov r8, rdi
    r8 = v3110;

    // 0x1805b9758: mov r10, r8
    r10 = v3139;

    // 0x1805b9765: mov r9, r15
    r9 = v2794;

    // 0x1805b9768: xor r9, r8
    r9 = v3148;

    // 0x1805b976f: mov rcx, r9
    rcx = v3159;

    // 0x1805b9776: mov rdi, r9
    rdi = v3159;

    // 0x1805b9798: mov r8, r15
    r8 = v2794;

    // 0x1805b979b: xor r8, rdx
    r8 = v3210;

    // 0x1805b97a2: mov rcx, r8
    rcx = v3221;

    // 0x1805b97a9: mov r9, r8
    r9 = v3221;

    // 0x1805b97d7: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v2055;

    // 0x1805b97e3: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x1805b97eb: xor rdx, rdi
    rdx = t1;

    // 0x1805b981c: mov r9, r15
    r9 = v2794;

    // 0x1805b981f: xor r9, r8
    r9 = v3363;

    // 0x1805b9826: mov rcx, r9
    rcx = v3374;

    // 0x1805b982d: mov r10, r9
    r10 = v3374;

    // 0x1805b9854: mov r10, rsi
    r10 = v3438;

    // 0x1805b9857: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1805b9866: mov r9, rcx
    r9 = v3442;

    // 0x1805b9869: mov r11, rcx
    r11 = v3442;

    // 0x1805b986c: xor r9, r8
    r9 = t2;

    // 0x1805b986f: imul r9, r8
    r9 = t3;

    // 0x1805b9873: mov rcx, r9
    rcx = v3457;

    // 0x1805b9876: shr rcx, 0x3c
    rcx = t4;

    // 0x1805b987a: mov rsi, r9
    rsi = v3457;

    // 0x1805b987d: shr rsi, 0x20
    rsi = t5;

    // 0x1805b9881: shr rsi, cl
    rsi = t6;

    // 0x1805b9887: mov rbx, r10
    rbx = v3486;

    // 0x1805b988e: xor rsi, r9
    rsi = t7;

    // 0x1805b9891: imul rsi, r8
    rsi = t8;

    // 0x1805b9895: mov rdi, r11
    rdi = v3448;

    // 0x1805b98a2: xor rdi, r8
    rdi = t9;

    // 0x1805b98a5: imul rdi, r8
    rdi = t10;

    // 0x1805b98a9: mov rcx, rdi
    rcx = v3528;

    // 0x1805b98ac: shr rcx, 0x3c
    rcx = t11;

    // 0x1805b98b0: mov r9, rdi
    r9 = v3528;

    // 0x1805b98b3: shr r9, 0x20
    r9 = t12;

    // 0x1805b98b7: shr r9, cl
    r9 = t13;

    // 0x1805b98ba: xor r9, rdi
    r9 = t14;

    // 0x1805b98bd: imul r9, r8
    r9 = t15;

    // 0x1805b98c1: xor r9, rsi
    r9 = t16;

    // 0x1805b98ce: xor rdi, r9
    rdi = t17;

    // 0x1805b98d1: mov r9, r11
    r9 = v3448;

    // 0x1805b98de: xor r9, r10
    r9 = t18;

    // 0x1805b98e1: imul r9, r10
    r9 = t19;

    // 0x1805b98e5: mov rcx, r9
    rcx = v3595;

    // 0x1805b98e8: shr rcx, 0x3c
    rcx = t20;

    // 0x1805b98ec: mov r8, r9
    r8 = v3595;

    // 0x1805b98ef: shr r8, 0x20
    r8 = t21;

    // 0x1805b98f3: shr r8, cl
    r8 = t22;

    // 0x1805b98f6: xor r8, r9
    r8 = t23;

    // 0x1805b98f9: imul r8, r10
    r8 = t24;

    // 0x1805b98fd: xor r8, rsi
    r8 = t25;

    // 0x1805b9900: mov r9, r11
    r9 = v3448;

    // 0x1805b9903: mov r13, r11
    r13 = v3448;

    // 0x1805b9914: xor r9, r10
    r9 = t26;

    // 0x1805b9917: imul r9, r10
    r9 = t27;

    // 0x1805b991b: mov rcx, r9
    rcx = v3666;

    // 0x1805b991e: shr rcx, 0x3c
    rcx = t28;

    // 0x1805b9922: mov r11, r9
    r11 = v3666;

    // 0x1805b9925: shr r11, 0x20
    r11 = t29;

    // 0x1805b9929: shr r11, cl
    r11 = t30;

    // 0x1805b9936: xor rcx, r8
    rcx = t31;

    // 0x1805b9939: or rcx, rdi
    rcx = t32;

    // 0x1805b993c: xor r11, r9
    r11 = t33;

    // 0x1805b993f: imul r11, r10
    r11 = t34;

    // 0x1805b9943: xor r11, rsi
    r11 = t35;

    // 0x1805b9950: xor r8, r11
    r8 = t36;

    // 0x1805b9957: mov rbx, r14
    rbx = v2796;

    // 0x1805b996e: sub rdi, rdx
    rdi = v3764;

    // 0x1805b9971: imul rdi, r9
    rdi = v3766;

    // 0x1805b9978: or r8, rcx
    r8 = t37;

    // 0x1805b997b: sete r9b
    r9 = t38;

    // 0x1805b997f: mov r11, r9
    r11 = v3792;

    // 0x1805b9982: mov r8, r13
    r8 = v3644;

    // 0x1805b998f: xor r8, r9
    r8 = t39;

    // 0x1805b9992: imul r8, r9
    r8 = t40;

    // 0x1805b9996: mov rcx, r8
    rcx = v3807;

    // 0x1805b9999: shr rcx, 0x3c
    rcx = t41;

    // 0x1805b999d: mov r10, r8
    r10 = v3807;

    // 0x1805b99a0: shr r10, 0x20
    r10 = t42;

    // 0x1805b99a4: shr r10, cl
    r10 = t43;

    // 0x1805b99a7: and r11d, eax
    r11 = t44;

    // 0x1805b99ae: xor r10, r8
    r10 = t45;

    // 0x1805b99b1: imul r10, r9
    r10 = t46;

    // 0x1805b99b5: xor r10, rsi
    r10 = t47;

    // 0x1805b99bf: add rdi, rdx
    rdi = v3774;

    // 0x1805b99c2: mov rax, r10
    rax = v3866;

    // 0x1805b99c5: sub rax, rdi
    rax = t48;

    // 0x1805b99d2: add rcx, rax
    rcx = t49;

    // 0x1805b99d5: imul rcx, r11
    rcx = t50;

    // 0x1805b99d9: mov rdx, rcx
    rdx = v3912;

    // 0x1805b99eb: mov r11, r14
    r11 = v2796;

    // 0x1805b99f1: mov r10, rcx
    r10 = v3937;

    // 0x1805b99f4: add rdx, rdi
    rdx = t51;

    // 0x1805b99f7: mov r13, rdx
    r13 = v3941;

    // 0x1805b99fa: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1805b9a09: mov rsi, rcx
    rsi = v3951;

    // 0x1805b9a0c: mov r8, rcx
    r8 = v3951;

    // 0x1805b9a0f: xor rsi, rax
    rsi = t52;

    // 0x1805b9a12: imul rsi, rax
    rsi = t53;

    // 0x1805b9a16: mov rcx, rsi
    rcx = v3966;

    // 0x1805b9a19: shr rcx, 0x3c
    rcx = t54;

    // 0x1805b9a1d: mov rdx, rsi
    rdx = v3966;

    // 0x1805b9a20: shr rdx, 0x20
    rdx = t55;

    // 0x1805b9a24: shr rdx, cl
    rdx = t56;

    // 0x1805b9a27: xor rdx, rsi
    rdx = t57;

    // 0x1805b9a34: mov r9, r8
    r9 = v3957;

    // 0x1805b9a37: xor r9, rdi
    r9 = t58;

    // 0x1805b9a3a: imul r9, rdi
    r9 = t59;

    // 0x1805b9a3e: mov rcx, r9
    rcx = v4013;

    // 0x1805b9a41: shr rcx, 0x3c
    rcx = t60;

    // 0x1805b9a45: mov rsi, r9
    rsi = v4013;

    // 0x1805b9a48: shr rsi, 0x20
    rsi = t61;

    // 0x1805b9a4c: shr rsi, cl
    rsi = t62;

    // 0x1805b9a4f: imul rdx, rax
    rdx = t63;

    // 0x1805b9a53: xor rsi, r9
    rsi = t64;

    // 0x1805b9a56: imul rsi, rdi
    rsi = t65;

    // 0x1805b9a5a: xor rsi, rdx
    rsi = t66;

    // 0x1805b9a67: mov rdi, r8
    rdi = v3957;

    // 0x1805b9a6a: xor rdi, rax
    rdi = t67;

    // 0x1805b9a6d: imul rdi, rax
    rdi = t68;

    // 0x1805b9a71: mov rcx, rdi
    rcx = v4075;

    // 0x1805b9a74: shr rcx, 0x3c
    rcx = t69;

    // 0x1805b9a78: mov r9, rdi
    r9 = v4075;

    // 0x1805b9a7b: shr r9, 0x20
    r9 = t70;

    // 0x1805b9a7f: shr r9, cl
    r9 = t71;

    // 0x1805b9a8c: xor rcx, rsi
    rcx = t72;

    // 0x1805b9a8f: xor r9, rdi
    r9 = t73;

    // 0x1805b9a92: imul r9, rax
    r9 = t74;

    // 0x1805b9a96: xor r9, rdx
    r9 = t75;

    // 0x1805b9aa3: xor rax, r9
    rax = t76;

    // 0x1805b9aa6: or rax, rcx
    rax = t77;

    // 0x1805b9ab3: mov rdi, r8
    rdi = v3957;

    // 0x1805b9aba: xor rdi, rsi
    rdi = t78;

    // 0x1805b9abd: imul rdi, rsi
    rdi = t79;

    // 0x1805b9ac1: mov rcx, rdi
    rcx = v4169;

    // 0x1805b9ac4: shr rcx, 0x3c
    rcx = t80;

    // 0x1805b9ac8: mov r9, rdi
    r9 = v4169;

    // 0x1805b9acb: shr r9, 0x20
    r9 = t81;

    // 0x1805b9acf: shr r9, cl
    r9 = t82;

    // 0x1805b9ad2: xor r9, rdi
    r9 = t83;

    // 0x1805b9ad5: imul r9, rsi
    r9 = t84;

    // 0x1805b9ad9: xor r9, rdx
    r9 = t85;

    // 0x1805b9ae6: xor rcx, r9
    rcx = t86;

    // 0x1805b9aec: mov rdi, r10
    rdi = v3939;

    // 0x1805b9afc: sub r14, r13
    r14 = t87;

    // 0x1805b9b0c: or rcx, rax
    rcx = t88;

    // 0x1805b9b0f: sete sil
    rsi = t89;

    // 0x1805b9b23: mov rsi, r8
    rsi = v3957;

    // 0x1805b9b26: xor rsi, rax
    rsi = t90;

    // 0x1805b9b29: imul rsi, rax
    rsi = t91;

    // 0x1805b9b2d: mov rcx, rsi
    rcx = v4308;

    // 0x1805b9b30: shr rcx, 0x3c
    rcx = t92;

    // 0x1805b9b34: mov r9, rsi
    r9 = v4308;

    // 0x1805b9b37: shr r9, 0x20
    r9 = t93;

    // 0x1805b9b3b: shr r9, cl
    r9 = t94;

    // 0x1805b9b3e: xor r9, rsi
    r9 = t95;

    // 0x1805b9b41: imul r9, rax
    r9 = t96;

    // 0x1805b9b45: xor r9, rdx
    r9 = t97;

    // 0x1805b9b4f: mov rax, r9
    rax = v4348;

    // 0x1805b9b52: mov r8, r13
    r8 = v3949;

    // 0x1805b9b59: sub rax, r13
    rax = t98;

    // 0x1805b9b5c: sub rax, r14
    rax = v4381;

    // 0x1805b9b69: add r10, rax
    r10 = t99;

    // 0x1805b9b7a: mov rdi, r11
    rdi = v3935;

    // 0x1805b9b84: seta r9b
    r9 = t100;

    // 0x1805b9b92: mov r13, r15
    r13 = v2794;

    // 0x1805b9b95: mov rsi, r15
    rsi = v2794;

    // 0x1805b9b98: xor rsi, rax
    rsi = v4436;

    // 0x1805b9b9f: mov rcx, rsi
    rcx = v4449;

    // 0x1805b9ba6: mov rdx, rsi
    rdx = v4449;

    // 0x1805b9bc1: mov r11, r15
    r11 = v2794;

    // 0x1805b9bc4: xor r11, rsi
    r11 = v4489;

    // 0x1805b9bcb: mov rcx, r11
    rcx = v4500;

    // 0x1805b9bd2: mov rax, r11
    rax = v4500;

    // 0x1805b9bfd: mov rsi, r15
    rsi = v2794;

    // 0x1805b9c00: xor rsi, rdx
    rsi = v4556;

    // 0x1805b9c07: mov rcx, rsi
    rcx = v4567;

    // 0x1805b9c0e: mov rbx, rsi
    rbx = v4567;

    // 0x1805b9c38: add rdx, r8
    rdx = v4368;

    // 0x1805b9c45: sub r8, rdx
    r8 = t101;

    // 0x1805b9c63: xor r15, r11
    r15 = v4678;

    // 0x1805b9c6a: mov rcx, r15
    rcx = v4687;

    // 0x1805b9c71: mov rdi, r12
    rdi = v2673;

    // 0x1805b9c74: mov r12, r15
    r12 = v4687;

    // 0x1805b9c9e: mov r9, qword ptr [rdi]
    r9 = v2710;

    // 0x1805b9ca8: mov r11, qword ptr [rdi + 0x78]
    r11 = v2048;

    // 0x1805b9cac: mov rcx, qword ptr [rdi + 0x80]
    rcx = v2049;

    // 0x1805b9cba: mov rcx, qword ptr [rdi + 0xc8]
    rcx = v2051;

    // 0x1805b9cd2: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2909;

    // 0x1805b9ceb: mov rdi, qword ptr [rbp - 8]
    rdi = v2969;

    // 0x1805b9cfd: mov r15, qword ptr [rbp - 0x30]
    r15 = v3069;

    // 0x1805b9d1a: mov r12, r13
    r12 = v4438;

    // 0x1805b9d1d: xor r12, r15
    r12 = v4854;

    // 0x1805b9d24: mov rcx, r12
    rcx = v4865;

    // 0x1805b9d2b: mov r13, r12
    r13 = v4865;

    // 0x1805b9d44: sub r13, qword ptr [rbp - 0x28]
    r13 = t102;

    // 0x1805b9d48: sub r13, r14
    r13 = v4921;

    // 0x1805b9d4b: sub r13, r10
    r13 = v4929;

    // 0x1805b9d4e: sub r13, r8
    r13 = v4937;

    // 0x1805b9d5b: add rax, r13
    rax = t103;

    // 0x1805b9d5e: add rdx, r9
    rdx = t104;

    // 0x1805b9d61: add rdx, r8
    rdx = v4963;

    // 0x1805b9d6e: add rcx, rdx
    rcx = t105;

    // 0x1805b9d71: mov r9, rcx
    r9 = v4981;

    // 0x1805b9d74: mov r8, rsi
    r8 = v4896;

    // 0x1805b9d7f: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3935;

    // 0x1805b9d8b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3448;

    // 0x1805b9d8f: mov r10, rsi
    r10 = v5027;

    // 0x1805b9d92: shr r10, cl
    r10 = t106;

    // 0x1805b9d9c: add r9, rax
    r9 = v4989;

    // 0x1805b9d9f: mov rbx, r9
    rbx = v5049;

    // 0x1805b9da6: mov rax, r10
    rax = v5031;

    // 0x1805b9da9: sub rax, rdi
    rax = v5070;

    // 0x1805b9dac: mov r12, qword ptr [rbp - 0x60]
    r12 = v3746;

    // 0x1805b9db0: imul rax, r12
    rax = v5072;

    // 0x1805b9db4: mov rcx, rsi
    rcx = v5027;

    // 0x1805b9db7: mov r10, rsi
    r10 = v5027;

    // 0x1805b9dba: sub rcx, rdi
    rcx = v5086;

    // 0x1805b9dbd: lea rsi, [rax + rdi]
    rsi = v5082;

    // 0x1805b9dc1: sub rcx, rax
    rcx = t107;

    // 0x1805b9dc4: mov rax, r8
    rax = v4991;

    // 0x1805b9dc7: or rax, qword ptr [rbp - 0x38]
    rax = v4652;

    // 0x1805b9dcf: mov r15, qword ptr [rbp - 0x48]
    r15 = v4279;

    // 0x1805b9dd3: or r15, qword ptr [rbp - 0x68]
    r15 = v4246;

    // 0x1805b9dd7: mov r8, r15
    r8 = v5130;

    // 0x1805b9dda: or r8, rax
    r8 = v5110;

    // 0x1805b9de1: mov rax, r8
    rax = v5139;

    // 0x1805b9de4: mov r9, qword ptr [rbp - 0x58]
    r9 = v3837;

    // 0x1805b9de8: or rax, r9
    rax = v5159;

    // 0x1805b9deb: imul rax, rcx
    rax = t108;

    // 0x1805b9def: add rax, rsi
    rax = t109;

    // 0x1805b9df2: mov r13, qword ptr [rbp - 0x50]
    r13 = v4700;

    // 0x1805b9e18: mov edi, r10d
    rdi = t110;

    // 0x1805b9e1b: xor rax, qword ptr [rbp - 0x70]
    rax = t111;

    // 0x1805b9e1f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3486;

    // 0x1805b9e3b: mov rbx, rdi
    rbx = v5224;

    // 0x1805b9e3e: or rbx, r10
    rbx = t112;

    // 0x1805b9e41: neg rbx
    rbx = t113;

    // 0x1805b9e44: add rbx, rdi
    rbx = t114;

    // 0x1805b9e47: add rbx, 0x1ff
    rbx = t115;

    // 0x1805b9e4e: add rdi, r10
    rdi = t116;

    // 0x1805b9e57: setb r14b
    r14 = t117;

    // 0x1805b9e5e: sbb r14d, 0
    r14 = t118;

    // 0x1805b9e6c: and rdi, rbx
    rdi = t119;

    // 0x1805b9e6f: shl r14, 0x27
    r14 = t120;

    // 0x1805b9e73: or rdi, r14
    rdi = t121;

    // 0x1805b9e84: sub r10, rax
    r10 = t122;

    // 0x1805b9e91: imul rsi, rdi
    rsi = t123;

    // 0x1805b9e95: add rdi, r10
    rdi = t124;

    // 0x1805b9e98: add rsi, r10
    rsi = t125;

    // 0x1805b9e9b: mov r8, qword ptr [rbp - 0x18]
    r8 = v3957;

    // 0x1805b9e9f: add r8, r10
    r8 = t126;

    // 0x1805b9eaf: add rbx, r10
    rbx = t127;

    // 0x1805b9eb2: imul rdi, r12
    rdi = v5365;

    // 0x1805b9eb6: sub rsi, rdi
    rsi = t128;

    // 0x1805b9eb9: imul rsi, r9
    rsi = t129;

    // 0x1805b9ebd: sub r8, rdi
    r8 = t130;

    // 0x1805b9ec0: sub r8, rsi
    r8 = t131;

    // 0x1805b9ec3: mov r10, r8
    r10 = v5432;

    // 0x1805b9eca: mov r12, r15
    r12 = v5130;

    // 0x1805b9ecd: sub rbx, rdi
    rbx = t132;

    // 0x1805b9ed0: sub rbx, rsi
    rbx = t133;

    // 0x1805b9ed3: sub rbx, r10
    rbx = v5456;

    // 0x1805b9ee0: add r14, rbx
    r14 = t134;

    // 0x1805b9ee3: add rcx, rax
    rcx = v5226;

    // 0x1805b9ee6: add rcx, rdi
    rcx = t135;

    // 0x1805b9ee9: add rcx, rsi
    rcx = t136;

    // 0x1805b9eec: mov rax, r8
    rax = v5432;

    // 0x1805b9eef: sub rax, r10
    rax = v5506;

    // 0x1805b9ef2: add rcx, r10
    rcx = v5498;

    // 0x1805b9ef5: mov r9, qword ptr [rbp - 0x38]
    r9 = v4652;

    // 0x1805b9efd: sub rax, r14
    rax = v5508;

    // 0x1805b9f00: add rcx, r14
    rcx = v5516;

    // 0x1805b9f03: mov r14, qword ptr [rbp - 8]
    r14 = v4896;

    // 0x1805b9f0b: add rcx, rax
    rcx = v5538;

    // 0x1805b9f36: mov rdi, rdx
    rdi = v5008;

    // 0x1805b9f68: or rbx, qword ptr [rbp - 0xd0]
    rbx = v2824;

    // 0x1805b9f6f: or rbx, qword ptr [rbp - 0x68]
    rbx = v4246;

    // 0x1805b9f73: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3286;

    // 0x1805b9f77: xor rsi, rdx
    rsi = t137;

    // 0x1805b9f7a: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3301;

    // 0x1805b9f81: sub rdx, r10
    rdx = t138;

    // 0x1805b9f84: mov r15, qword ptr [rbp - 0x58]
    r15 = v3837;

    // 0x1805b9f88: or rbx, r15
    rbx = v5687;

    // 0x1805b9f8b: or rbx, qword ptr [rbp - 0x10]
    rbx = v5689;

    // 0x1805b9f8f: or rbx, qword ptr [rbp - 0x48]
    rbx = v5696;

    // 0x1805b9f93: imul rbx, rdx
    rbx = t139;

    // 0x1805b9fa1: imul rdi, r10
    rdi = t140;

    // 0x1805b9fa5: add rbx, r10
    rbx = t141;

    // 0x1805b9fa8: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4816;

    // 0x1805b9faf: sub r10, rcx
    r10 = v5677;

    // 0x1805b9fb2: mov rax, qword ptr [rbp - 0x60]
    rax = v3746;

    // 0x1805b9fb6: imul r10, rax
    r10 = v5730;

    // 0x1805b9fba: add r10, rcx
    r10 = v5740;

    // 0x1805b9fbd: sub rdi, r10
    rdi = t142;

    // 0x1805b9fc0: imul rdi, r15
    rdi = t143;

    // 0x1805b9fc4: sub r11, r10
    r11 = t144;

    // 0x1805b9fc7: sub rsi, r10
    rsi = t145;

    // 0x1805b9fca: add r10, rdi
    r10 = t146;

    // 0x1805b9fcd: sub r11, rdi
    r11 = t147;

    // 0x1805b9fd0: sub rsi, rdi
    rsi = t148;

    // 0x1805b9fd3: mov rdi, r11
    rdi = v5788;

    // 0x1805b9fda: add r10, rdi
    r10 = v5780;

    // 0x1805b9fdd: sub rsi, rdi
    rsi = v5796;

    // 0x1805b9fe0: sub r11, rdi
    r11 = v5788;

    // 0x1805b9fe7: add r10, rsi
    r10 = v5810;

    // 0x1805b9fea: sub r11, rsi
    r11 = v5826;

    // 0x1805b9ff1: add r11, r10
    r11 = v5838;

    // 0x1805b9ff8: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4839;

    // 0x1805b9fff: sub r8, rdx
    r8 = v5594;

    // 0x1805ba00f: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3866;

    // 0x1805ba016: sub rdi, qword ptr [rbp - 0x78]
    rdi = t149;

    // 0x1805ba024: add rsi, rdi
    rsi = t150;

    // 0x1805ba031: mov r11, qword ptr [rbp - 0x88]
    r11 = v5031;

    // 0x1805ba038: imul rdi, r11
    rdi = t151;

    // 0x1805ba03c: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4799;

    // 0x1805ba043: sub r11, rcx
    r11 = t152;

    // 0x1805ba046: imul r11, rax
    r11 = v5927;

    // 0x1805ba04a: sub rdi, rcx
    rdi = t153;

    // 0x1805ba04d: sub rdi, r11
    rdi = t154;

    // 0x1805ba050: imul rdi, r15
    rdi = t155;

    // 0x1805ba054: imul rsi, r15
    rsi = t156;

    // 0x1805ba071: add r8, r9
    r8 = v5969;

    // 0x1805ba074: imul r8, rax
    r8 = v5971;

    // 0x1805ba088: imul r10, r15
    r10 = t157;

    // 0x1805ba08c: or r15, rax
    r15 = t158;

    // 0x1805ba08f: imul r15, r14
    r15 = t159;

    // 0x1805ba093: add r15, rdx
    r15 = v6012;

    // 0x1805ba096: mov rax, qword ptr [rbp - 0xb0]
    rax = v4786;

    // 0x1805ba09d: sub rax, r15
    rax = t160;

    // 0x1805ba0a0: mov r14, rax
    r14 = v6026;

    // 0x1805ba0a7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5603;

    // 0x1805ba0ab: sub rdx, r15
    rdx = t161;

    // 0x1805ba0ae: sub rdx, r14
    rdx = v6042;

    // 0x1805ba0bb: add r13, rdx
    r13 = t162;

    // 0x1805ba0c3: add r15, r14
    r15 = v6016;

    // 0x1805ba0c6: sub rax, r14
    rax = v6026;

    // 0x1805ba0c9: add r15, r13
    r15 = v6072;

    // 0x1805ba0cc: sub rax, r13
    rax = v6080;

    // 0x1805ba0d4: add rax, r15
    rax = v6088;

    // 0x1805ba0d7: mov r14, rax
    r14 = v6108;

    // 0x1805ba0da: mov rax, qword ptr [rbp - 0x50]
    rax = v4700;

    // 0x1805ba0ec: add rdi, r11
    rdi = t163;

    // 0x1805ba0ef: add rcx, rdi
    rcx = t164;

    // 0x1805ba0f2: neg rdi
    rdi = t165;

    // 0x1805ba0fa: add rdi, rcx
    rdi = v6150;

    // 0x1805ba104: mov r11, rax
    r11 = v6118;

    // 0x1805ba107: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3319;

    // 0x1805ba10b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5623;

    // 0x1805ba112: mov rax, qword ptr [rbp - 0xa8]
    rax = v4771;

    // 0x1805ba119: sub rdx, rsi
    rdx = t166;

    // 0x1805ba11c: sub rdx, rax
    rdx = t167;

    // 0x1805ba129: add rcx, rdx
    rcx = t168;

    // 0x1805ba12f: mov rdx, rax
    rdx = v6203;

    // 0x1805ba132: add rdi, rsi
    rdi = t169;

    // 0x1805ba13f: add rax, rdi
    rax = t170;

    // 0x1805ba146: add rax, rcx
    rax = v6251;

    // 0x1805ba15a: add rax, qword ptr [rbp - 0xb8]
    rax = t171;

    // 0x1805ba166: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2792;

    // 0x1805ba17d: add rcx, rax
    rcx = v6308;

    // 0x1805ba196: sub r9, r10
    r9 = t172;

    // 0x1805ba1a3: add rcx, r9
    rcx = t173;

    // 0x1805ba1aa: sub r9, rcx
    r9 = v6341;

    // 0x1805ba1b7: add rdx, r9
    rdx = t174;

    // 0x1805ba1bf: add rax, rsi
    rax = v6296;

    // 0x1805ba1c5: add rax, r10
    rax = t175;

    // 0x1805ba1c8: add rax, rcx
    rax = v6401;

    // 0x1805ba1cb: add rax, rdx
    rax = v6409;

    // 0x1805ba1d8: add rcx, rax
    rcx = t176;

    // 0x1805ba1db: add rcx, qword ptr [rbp - 0x30]
    rcx = t177;

    // 0x1805ba1df: mov r12, r11
    r12 = v6189;

    // 0x1805ba1e9: pop rbp
    rbp = v2057;

    // 0x1803f8a39: mov rsp, r12
    rsp = v6443;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5172;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5552;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5858;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6116;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5720;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6170;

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
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185f47: mov rsi, r9
    rsi = v6499;

    // 0x180185f4a: mov rdi, rcx
    rdi = v6485;

    // 0x180185f57: mov r15, rcx
    r15 = v6485;

    // 0x180185f5a: imul r15, r14
    r15 = t178;

    // 0x180185f5e: mov r13, r15
    r13 = v6649;

    // 0x180185f61: shr r13, 0x20
    r13 = t179;

    // 0x180185f65: mov rbx, r15
    rbx = v6649;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t180;

    // 0x180185f6c: mov r12, r13
    r12 = v6655;

    // 0x180185f6f: mov ecx, ebx
    rcx = t181;

    // 0x180185f71: shr r12, cl
    r12 = t182;

    // 0x180185f74: xor r12, r15
    r12 = t183;

    // 0x180185f77: imul r12, r14
    r12 = t184;

    // 0x180185f7b: xor r12, rdi
    r12 = t185;

    // 0x180185f7e: shl rsi, 9
    rsi = t186;

    // 0x180185f82: or rsi, r8
    rsi = t187;

    // 0x180185f97: mov ecx, ebx
    rcx = t188;

    // 0x180185f99: shr r13, cl
    r13 = t189;

    // 0x180185f9c: xor r15, r13
    r15 = t190;

    // 0x180185f9f: imul r15, r14
    r15 = t191;

    // 0x180185fa3: xor r15, rdi
    r15 = t192;

    // 0x180185fb0: imul rax, r12
    rax = t193;

    // 0x180185fbb: neg rax
    rax = t194;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t195;

    // 0x180185fd7: neg rax
    rax = t196;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t197;

    // 0x180185ff3: neg rax
    rax = t198;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t199;

    // 0x18018600f: neg rax
    rax = t200;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t201;

    // 0x18018602e: xor r8, rdi
    r8 = t202;

    // 0x180186031: xor r8, rax
    r8 = t203;

    // 0x18018603e: imul rax, r12
    rax = t204;

    // 0x180186049: sub r9, rax
    r9 = t205;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t206;
    *(uint8_t*)0x7fff001fee4e = t207;
    *(uint8_t*)0x7fff001fee4d = t208;
    *(uint8_t*)0x7fff001fee4c = t209;
    *(uint8_t*)0x7fff001fee4b = t210;
    *(uint8_t*)0x7fff001fee4a = t211;
    *(uint8_t*)0x7fff001fee49 = t212;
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
    *(uint8_t*)0x7fff001fee7f = t213;
    *(uint8_t*)0x7fff001fee7e = t214;
    *(uint8_t*)0x7fff001fee7d = t215;
    *(uint8_t*)0x7fff001fee7c = t216;
    *(uint8_t*)0x7fff001fee7b = t217;
    *(uint8_t*)0x7fff001fee7a = t218;
    *(uint8_t*)0x7fff001fee79 = t219;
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
    *(uint8_t*)0x7fff001fee27 = t220;
    *(uint8_t*)0x7fff001fee26 = t221;
    *(uint8_t*)0x7fff001fee25 = t222;
    *(uint8_t*)0x7fff001fee24 = t223;
    *(uint8_t*)0x7fff001fee23 = t224;
    *(uint8_t*)0x7fff001fee22 = t225;
    *(uint8_t*)0x7fff001fee21 = t226;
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
    *(uint8_t*)0x7fff001feebf = t227;
    *(uint8_t*)0x7fff001feebe = t228;
    *(uint8_t*)0x7fff001feebd = t229;
    *(uint8_t*)0x7fff001feebc = t230;
    *(uint8_t*)0x7fff001feebb = t231;
    *(uint8_t*)0x7fff001feeba = t232;
    *(uint8_t*)0x7fff001feeb9 = t233;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t234;
    *(uint8_t*)0x7fff001feec6 = t235;
    *(uint8_t*)0x7fff001feec5 = t236;
    *(uint8_t*)0x7fff001feec4 = t237;
    *(uint8_t*)0x7fff001feec3 = t238;
    *(uint8_t*)0x7fff001feec2 = t239;
    *(uint8_t*)0x7fff001feec1 = t240;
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
    *(uint8_t*)0x7fff001feee7 = t241;
    *(uint8_t*)0x7fff001feee6 = t242;
    *(uint8_t*)0x7fff001feee5 = t243;
    *(uint8_t*)0x7fff001feee4 = t244;
    *(uint8_t*)0x7fff001feee3 = t245;
    *(uint8_t*)0x7fff001feee2 = t246;
    *(uint8_t*)0x7fff001feee1 = t247;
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
    *(uint8_t*)0x7fff001feeff = t248;
    *(uint8_t*)0x7fff001feefe = t249;
    *(uint8_t*)0x7fff001feefd = t250;
    *(uint8_t*)0x7fff001feefc = t251;
    *(uint8_t*)0x7fff001feefb = t252;
    *(uint8_t*)0x7fff001feefa = t253;
    *(uint8_t*)0x7fff001feef9 = t254;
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
    *(uint8_t*)0x7fff001fef0f = t255;
    *(uint8_t*)0x7fff001fef0e = t256;
    *(uint8_t*)0x7fff001fef0d = t257;
    *(uint8_t*)0x7fff001fef0c = t258;
    *(uint8_t*)0x7fff001fef0b = t259;
    *(uint8_t*)0x7fff001fef0a = t260;
    *(uint8_t*)0x7fff001fef09 = t261;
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
    *(uint8_t*)0x7fff001fef37 = t262;
    *(uint8_t*)0x7fff001fef36 = t263;
    *(uint8_t*)0x7fff001fef35 = t264;
    *(uint8_t*)0x7fff001fef34 = t265;
    *(uint8_t*)0x7fff001fef33 = t266;
    *(uint8_t*)0x7fff001fef32 = t267;
    *(uint8_t*)0x7fff001fef31 = t268;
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
    *(uint8_t*)0x7fff001fef67 = t269;
    *(uint8_t*)0x7fff001fef66 = t270;
    *(uint8_t*)0x7fff001fef65 = t271;
    *(uint8_t*)0x7fff001fef64 = t272;
    *(uint8_t*)0x7fff001fef63 = t273;
    *(uint8_t*)0x7fff001fef62 = t274;
    *(uint8_t*)0x7fff001fef61 = t275;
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
    *(uint8_t*)0x7fff001fef7f = t276;
    *(uint8_t*)0x7fff001fef7e = t277;
    *(uint8_t*)0x7fff001fef7d = t278;
    *(uint8_t*)0x7fff001fef7c = t279;
    *(uint8_t*)0x7fff001fef7b = t280;
    *(uint8_t*)0x7fff001fef7a = t281;
    *(uint8_t*)0x7fff001fef79 = t282;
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
    *(uint8_t*)0x7fff001fefbf = t283;
    *(uint8_t*)0x7fff001fefbe = t284;
    *(uint8_t*)0x7fff001fefbd = t285;
    *(uint8_t*)0x7fff001fefbc = t286;
    *(uint8_t*)0x7fff001fefbb = t287;
    *(uint8_t*)0x7fff001fefba = t288;
    *(uint8_t*)0x7fff001fefb9 = t289;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a9b41: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d9ea87: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d9ea98: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805b961e: push rbp
    *(uint8_t*)0x7fff001fee37 = t283;
    *(uint8_t*)0x7fff001fee36 = t284;
    *(uint8_t*)0x7fff001fee35 = t285;
    *(uint8_t*)0x7fff001fee34 = t286;
    *(uint8_t*)0x7fff001fee33 = t287;
    *(uint8_t*)0x7fff001fee32 = t288;
    *(uint8_t*)0x7fff001fee31 = t289;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805b9657: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2e30539ec0c3cf99;

    // 0x1805b965d: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2824;

    // 0x1805b9670: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2e30539ec0c3cf9a;

    // 0x1805b969a: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x1805b96a4: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2909;

    // 0x1805b96d2: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v2969;

    // 0x1805b9725: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3069;

    // 0x1805b97df: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t290;
    *(uint8_t*)0x7fff001fedc6 = t291;
    *(uint8_t*)0x7fff001fedc5 = t292;
    *(uint8_t*)0x7fff001fedc4 = t293;
    *(uint8_t*)0x7fff001fedc3 = t294;
    *(uint8_t*)0x7fff001fedc2 = t295;
    *(uint8_t*)0x7fff001fedc1 = t296;
    *(uint64_t*)0x7fff001fedc0 = v3286;

    // 0x1805b97ee: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t297;
    *(uint8_t*)0x7fff001fed6e = t298;
    *(uint8_t*)0x7fff001fed6d = t299;
    *(uint8_t*)0x7fff001fed6c = t300;
    *(uint8_t*)0x7fff001fed6b = t301;
    *(uint8_t*)0x7fff001fed6a = t302;
    *(uint8_t*)0x7fff001fed69 = t303;
    *(uint64_t*)0x7fff001fed68 = v3301;

    // 0x1805b97f8: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x6f;
    *(uint8_t*)0x7fff001fedbe = 0x33;
    *(uint8_t*)0x7fff001fedbd = 0x2e;
    *(uint8_t*)0x7fff001fedbc = 0x4b;
    *(uint8_t*)0x7fff001fedbb = 0x34;
    *(uint8_t*)0x7fff001fedba = 0xc9;
    *(uint8_t*)0x7fff001fedb9 = 0xa0;
    *(uint64_t*)0x7fff001fedb8 = v3319;

    // 0x1805b984d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8a80350ca631b22;

    // 0x1805b988a: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3486;

    // 0x1805b9906: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t304;
    *(uint8_t*)0x7fff001fee16 = t305;
    *(uint8_t*)0x7fff001fee15 = t306;
    *(uint8_t*)0x7fff001fee14 = t307;
    *(uint8_t*)0x7fff001fee13 = t308;
    *(uint8_t*)0x7fff001fee12 = t309;
    *(uint8_t*)0x7fff001fee11 = t310;
    *(uint64_t*)0x7fff001fee10 = v3448;

    // 0x1805b9960: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3746;

    // 0x1805b99a7: and r11d, eax
    *(bytes<0>*)<sym> = t311;

    // 0x1805b99aa: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t312;
    *(uint8_t*)0x7fff001fedde = t313;
    *(uint8_t*)0x7fff001feddd = t314;
    *(uint8_t*)0x7fff001feddc = t315;
    *(uint8_t*)0x7fff001feddb = t316;
    *(uint8_t*)0x7fff001fedda = t317;
    *(uint8_t*)0x7fff001fedd9 = t318;
    *(uint64_t*)0x7fff001fedd8 = v3837;

    // 0x1805b99b8: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t319;
    *(uint8_t*)0x7fff001fed76 = t320;
    *(uint8_t*)0x7fff001fed75 = t321;
    *(uint8_t*)0x7fff001fed74 = t322;
    *(uint8_t*)0x7fff001fed73 = t323;
    *(uint8_t*)0x7fff001fed72 = t324;
    *(uint8_t*)0x7fff001fed71 = t325;
    *(uint64_t*)0x7fff001fed70 = v3866;

    // 0x1805b99e8: cmp r14, rax
    *(bytes<0>*)<sym> = 0xdf5a7f53d69a6abe;

    // 0x1805b9ab6: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t326;
    *(uint8_t*)0x7fff001fee1e = t327;
    *(uint8_t*)0x7fff001fee1d = t328;
    *(uint8_t*)0x7fff001fee1c = t329;
    *(uint8_t*)0x7fff001fee1b = t330;
    *(uint8_t*)0x7fff001fee1a = t331;
    *(uint8_t*)0x7fff001fee19 = t332;
    *(uint64_t*)0x7fff001fee18 = v3957;

    // 0x1805b9b02: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4246;

    // 0x1805b9b15: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4279;

    // 0x1805b9b48: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t333;
    *(uint8_t*)0x7fff001fed7e = t334;
    *(uint8_t*)0x7fff001fed7d = t335;
    *(uint8_t*)0x7fff001fed7c = t336;
    *(uint8_t*)0x7fff001fed7b = t337;
    *(uint8_t*)0x7fff001fed7a = t338;
    *(uint8_t*)0x7fff001fed79 = t339;
    *(uint64_t*)0x7fff001fed78 = v4348;

    // 0x1805b9b55: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t340;
    *(uint8_t*)0x7fff001fee0e = t341;
    *(uint8_t*)0x7fff001fee0d = t342;
    *(uint8_t*)0x7fff001fee0c = t343;
    *(uint8_t*)0x7fff001fee0b = t344;
    *(uint8_t*)0x7fff001fee0a = t345;
    *(uint8_t*)0x7fff001fee09 = t346;
    *(uint64_t*)0x7fff001fee08 = v3949;

    // 0x1805b9b7d: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x7a;
    *(uint8_t*)0x7fff001fedb6 = 0xaf;
    *(uint8_t*)0x7fff001fedb5 = 0x85;
    *(uint8_t*)0x7fff001fedb4 = 0xd1;
    *(uint8_t*)0x7fff001fedb3 = 0x21;
    *(uint8_t*)0x7fff001fedb2 = 0xce;
    *(uint8_t*)0x7fff001fedb1 = 0x57;
    *(uint64_t*)0x7fff001fedb0 = v3935;

    // 0x1805b9b81: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd0556cf550389cd2;

    // 0x1805b9c4b: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4652;

    // 0x1805b9c97: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x55a1e0c1005d61b0;

    // 0x1805b9c9a: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v4700;

    // 0x1805b9ca1: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x65;
    *(uint8_t*)0x7fff001fed8e = 0xa8;
    *(uint8_t*)0x7fff001fed8d = 0x23;
    *(uint8_t*)0x7fff001fed8c = 0xdb;
    *(uint8_t*)0x7fff001fed8b = 0x84;
    *(uint8_t*)0x7fff001fed8a = 0x26;
    *(uint8_t*)0x7fff001fed89 = 0x2a;
    *(uint64_t*)0x7fff001fed88 = v4771;

    // 0x1805b9cb3: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t347;
    *(uint8_t*)0x7fff001fed86 = t348;
    *(uint8_t*)0x7fff001fed85 = t349;
    *(uint8_t*)0x7fff001fed84 = t350;
    *(uint8_t*)0x7fff001fed83 = t351;
    *(uint8_t*)0x7fff001fed82 = t352;
    *(uint8_t*)0x7fff001fed81 = t353;
    *(uint64_t*)0x7fff001fed80 = v4786;

    // 0x1805b9cc1: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t354;
    *(uint8_t*)0x7fff001fed96 = t355;
    *(uint8_t*)0x7fff001fed95 = t356;
    *(uint8_t*)0x7fff001fed94 = t357;
    *(uint8_t*)0x7fff001fed93 = t358;
    *(uint8_t*)0x7fff001fed92 = t359;
    *(uint8_t*)0x7fff001fed91 = t360;
    *(uint64_t*)0x7fff001fed90 = v4799;

    // 0x1805b9cda: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4816;

    // 0x1805b9d05: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4839;

    // 0x1805b9d77: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4896;

    // 0x1805b9d95: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t361;
    *(uint8_t*)0x7fff001fedae = t362;
    *(uint8_t*)0x7fff001fedad = t363;
    *(uint8_t*)0x7fff001fedac = t364;
    *(uint8_t*)0x7fff001fedab = t365;
    *(uint8_t*)0x7fff001fedaa = t366;
    *(uint8_t*)0x7fff001feda9 = t367;
    *(uint64_t*)0x7fff001feda8 = v5031;

    // 0x1805b9da2: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t368;
    *(uint8_t*)0x7fff001fee06 = t369;
    *(uint8_t*)0x7fff001fee05 = t370;
    *(uint8_t*)0x7fff001fee04 = t371;
    *(uint8_t*)0x7fff001fee03 = t372;
    *(uint8_t*)0x7fff001fee02 = t373;
    *(uint8_t*)0x7fff001fee01 = t374;
    *(uint64_t*)0x7fff001fee00 = v5049;

    // 0x1805b9dcb: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5110;

    // 0x1805b9ddd: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5139;

    // 0x1805b9df6: mov qword ptr [r13], rbx
    *(uint8_t*)0x7fff001fee47 = t375;
    *(uint8_t*)0x7fff001fee46 = t376;
    *(uint8_t*)0x7fff001fee45 = t377;
    *(uint8_t*)0x7fff001fee44 = t378;
    *(uint8_t*)0x7fff001fee43 = t379;
    *(uint8_t*)0x7fff001fee42 = t380;
    *(uint8_t*)0x7fff001fee41 = t381;
    *(uint64_t*)0x7fff001fee40 = v5057;

    // 0x1805b9dfa: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t382;
    *(uint8_t*)0x7fff001fee4e = t383;
    *(uint8_t*)0x7fff001fee4d = t384;
    *(uint8_t*)0x7fff001fee4c = t385;
    *(uint8_t*)0x7fff001fee4b = t386;
    *(uint8_t*)0x7fff001fee4a = t387;
    *(uint8_t*)0x7fff001fee49 = t388;
    *(uint64_t*)0x7fff001fee48 = v5172;

    // 0x1805b9e18: mov edi, r10d
    *(bytes<0>*)<sym> = t389;

    // 0x1805b9e54: cmp rdi, r10
    *(bytes<0>*)<sym> = t390;

    // 0x1805b9e5b: cmp rdi, rbx
    *(bytes<0>*)<sym> = t391;

    // 0x1805b9e5e: sbb r14d, 0
    *(bytes<0>*)<sym> = t392;

    // 0x1805b9f0e: mov qword ptr [r13 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t393;
    *(uint8_t*)0x7fff001fee7e = t394;
    *(uint8_t*)0x7fff001fee7d = t395;
    *(uint8_t*)0x7fff001fee7c = t396;
    *(uint8_t*)0x7fff001fee7b = t397;
    *(uint8_t*)0x7fff001fee7a = t398;
    *(uint8_t*)0x7fff001fee79 = t399;
    *(uint64_t*)0x7fff001fee78 = v5552;

    // 0x1805b9f49: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xc;
    *(uint8_t*)0x7fff001fee16 = 0x1d;
    *(uint8_t*)0x7fff001fee15 = 0x78;
    *(uint8_t*)0x7fff001fee14 = 0x52;
    *(uint8_t*)0x7fff001fee13 = 0xfa;
    *(uint8_t*)0x7fff001fee12 = 0x5d;
    *(uint8_t*)0x7fff001fee11 = 0x9e;
    *(uint64_t*)0x7fff001fee10 = v5603;

    // 0x1805b9f5a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x3;
    *(uint8_t*)0x7fff001fee1e = 0x90;
    *(uint8_t*)0x7fff001fee1d = 0xd3;
    *(uint8_t*)0x7fff001fee1c = 0xfb;
    *(uint8_t*)0x7fff001fee1b = 0x73;
    *(uint8_t*)0x7fff001fee1a = 0x51;
    *(uint8_t*)0x7fff001fee19 = 0x70;
    *(uint64_t*)0x7fff001fee18 = v5623;

    // 0x1805b9ff4: mov qword ptr [r13 + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t400;
    *(uint8_t*)0x7fff001feebe = t401;
    *(uint8_t*)0x7fff001feebd = t402;
    *(uint8_t*)0x7fff001feebc = t403;
    *(uint8_t*)0x7fff001feebb = t404;
    *(uint8_t*)0x7fff001feeba = t405;
    *(uint8_t*)0x7fff001feeb9 = t406;
    *(uint64_t*)0x7fff001feeb8 = v5858;

    // 0x1805ba0de: mov qword ptr [rax + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t407;
    *(uint8_t*)0x7fff001feec6 = t408;
    *(uint8_t*)0x7fff001feec5 = t409;
    *(uint8_t*)0x7fff001feec4 = t410;
    *(uint8_t*)0x7fff001feec3 = t411;
    *(uint8_t*)0x7fff001feec2 = t412;
    *(uint8_t*)0x7fff001feec1 = t413;
    *(uint64_t*)0x7fff001feec0 = v6116;

    // 0x1805ba0e5: mov qword ptr [rax + 0xa0], rbx
    *(uint8_t*)0x7fff001feee7 = t414;
    *(uint8_t*)0x7fff001feee6 = t415;
    *(uint8_t*)0x7fff001feee5 = t416;
    *(uint8_t*)0x7fff001feee4 = t417;
    *(uint8_t*)0x7fff001feee3 = t418;
    *(uint8_t*)0x7fff001feee2 = t419;
    *(uint8_t*)0x7fff001feee1 = t420;
    *(uint64_t*)0x7fff001feee0 = v5720;

    // 0x1805ba0fd: mov qword ptr [rax + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t421;
    *(uint8_t*)0x7fff001fef0e = t422;
    *(uint8_t*)0x7fff001fef0d = t423;
    *(uint8_t*)0x7fff001fef0c = t424;
    *(uint8_t*)0x7fff001fef0b = t425;
    *(uint8_t*)0x7fff001fef0a = t426;
    *(uint8_t*)0x7fff001fef09 = t427;
    *(uint64_t*)0x7fff001fef08 = v6170;

    // 0x1805ba149: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t428;
    *(uint8_t*)0x7fff001fefde = t429;
    *(uint8_t*)0x7fff001fefdd = t430;
    *(uint8_t*)0x7fff001fefdc = t431;
    *(uint8_t*)0x7fff001fefdb = t432;
    *(uint8_t*)0x7fff001fefda = t433;
    *(uint8_t*)0x7fff001fefd9 = t434;
    *(uint64_t*)0x7fff001fefd8 = v6263;

    // 0x1805ba180: mov qword ptr [r11 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6316;

    // 0x1803f8a3c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x8a;
    *(uint64_t*)0x7fff001fee38 = 0x1803f8a41;

    // 0x1803f8a49: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x8a;
    *(uint64_t*)0x7fff001feff8 = 0x1803f8a4e;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t435;
    *(uint8_t*)0x7fff001feff6 = t436;
    *(uint8_t*)0x7fff001feff5 = t437;
    *(uint8_t*)0x7fff001feff4 = t438;
    *(uint8_t*)0x7fff001feff3 = t439;
    *(uint8_t*)0x7fff001feff2 = t440;
    *(uint8_t*)0x7fff001feff1 = t441;
    *(uint64_t*)0x7fff001feff0 = v6493;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t442;
    *(uint8_t*)0x7fff001fefee = t443;
    *(uint8_t*)0x7fff001fefed = t444;
    *(uint8_t*)0x7fff001fefec = t445;
    *(uint8_t*)0x7fff001fefeb = t446;
    *(uint8_t*)0x7fff001fefea = t447;
    *(uint8_t*)0x7fff001fefe9 = t448;
    *(uint64_t*)0x7fff001fefe8 = v6497;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t449;
    *(uint8_t*)0x7fff001fefe6 = t450;
    *(uint8_t*)0x7fff001fefe5 = t451;
    *(uint8_t*)0x7fff001fefe4 = t452;
    *(uint8_t*)0x7fff001fefe3 = t453;
    *(uint8_t*)0x7fff001fefe2 = t454;
    *(uint8_t*)0x7fff001fefe1 = t455;
    *(uint64_t*)0x7fff001fefe0 = v6517;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6507;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t456;
    *(uint8_t*)0x7fff001fefd6 = t457;
    *(uint8_t*)0x7fff001fefd5 = t458;
    *(uint8_t*)0x7fff001fefd4 = t459;
    *(uint8_t*)0x7fff001fefd3 = t460;
    *(uint8_t*)0x7fff001fefd2 = t461;
    *(uint8_t*)0x7fff001fefd1 = t462;
    *(uint64_t*)0x7fff001fefd0 = v6513;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t463;
    *(uint8_t*)0x7fff001fefce = t464;
    *(uint8_t*)0x7fff001fefcd = t465;
    *(uint8_t*)0x7fff001fefcc = t466;
    *(uint8_t*)0x7fff001fefcb = t467;
    *(uint8_t*)0x7fff001fefca = t468;
    *(uint8_t*)0x7fff001fefc9 = t469;
    *(uint64_t*)0x7fff001fefc8 = v6471;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t470;
    *(uint8_t*)0x7fff001fefc6 = t471;
    *(uint8_t*)0x7fff001fefc5 = t472;
    *(uint8_t*)0x7fff001fefc4 = t473;
    *(uint8_t*)0x7fff001fefc3 = t474;
    *(uint8_t*)0x7fff001fefc2 = t475;
    *(uint8_t*)0x7fff001fefc1 = t476;
    *(uint64_t*)0x7fff001fefc0 = v6505;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t477;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t477;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0xf8d9d311a58076c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0xf8d9d311a58076c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0xf8d9d311a58076ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0xf8d9d311a58076cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0xf8d9d311a58076ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0xf8d9d311a58076d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0xf8d9d311a58076d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0xf8d9d311a58076d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0xf8d9d311a58076d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0xf8d9d311a58076d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0xf8d9d311a58076da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0xf8d9d311a58076dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0xf8d9d311a58076de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0xf8d9d311a58076e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0xf8d9d311a58076e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0xf8d9d311a58076e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0xf8d9d311a58076e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0xf8d9d311a58076e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0xf8d9d311a58076ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0xf8d9d311a58076ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0xf8d9d311a58076ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0xf8d9d311a58076f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0xf8d9d311a58076f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0xf8d9d311a58076f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0xf8d9d311a58076f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0xf8d9d311a58076f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0xf8d9d311a58076fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0xf8d9d311a58076fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0xf8d9d311a58076fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0xf8d9d311a5807700: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0xf8d9d311a5807702: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0xf8d9d311a5807704: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0xf8d9d311a5807706: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0xf8d9d311a5807708: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0xf8d9d311a580770a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0xf8d9d311a580770c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0xf8d9d311a580770e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0xf8d9d311a5807710: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0xf8d9d311a5807712: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0xf8d9d311a5807714: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0xf8d9d311a5807716: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0xf8d9d311a5807718: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0xf8d9d311a580771a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;
```
