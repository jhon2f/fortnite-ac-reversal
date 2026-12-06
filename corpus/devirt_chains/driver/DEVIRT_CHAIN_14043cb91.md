# Devirtualized pseudocode — chain driver_14043cb91

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043cb91` |
| seed | `0xc600e35188c092e4` |
| insns_emulated | `3471` |
| expected_insns | `790` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x788e166be7433250` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 766 |
| raw mem_writes | 6367 |
| stmts after lifting | 2033 |
| constant-only writes before fold | 1056 |
| constant-only writes after fold  | 1056 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 529 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x49acc8f2623457d0
   rcx = 0xe7529301df517013
   rdx = 0x788e166be7431e10
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x788e166be7433252
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = concat(extract<63:8>(v2403), 0x1)
    t3 = (v3595 ^ v3593)
    t4 = (v3599 * v3593)
    t5 = (v3610 >> 0x3c)
    t6 = (v3619 >> 0x20)
    t7 = (v3621 >> (zext<64>(extract<7:0>(v3612)) & 0x3f))
    t8 = (v3628 ^ v3606)
    t9 = (v3654 * v3593)
   t10 = (v3667 ^ v3665)
   t11 = (v3669 * v3665)
   t12 = (v3680 >> 0x3c)
   t13 = (v3689 >> 0x20)
   t14 = (v3691 >> (zext<64>(extract<7:0>(v3682)) & 0x3f))
   t15 = (v3698 ^ v3676)
   t16 = (v3705 * v3665)
   t17 = (v3712 ^ v3661)
   t18 = (v3723 + v3716)
   t19 = (v3735 ^ v3733)
   t20 = (v3737 * v3733)
   t21 = (v3748 >> 0x3c)
   t22 = (v3757 >> 0x20)
   t23 = (v3759 >> (zext<64>(extract<7:0>(v3750)) & 0x3f))
   t24 = (v3766 ^ v3744)
   t25 = (v3773 * v3733)
   t26 = (v3780 ^ v3661)
   t27 = (v3793 ^ v3791)
   t28 = (v3795 * v3791)
   t29 = (v3806 >> 0x3c)
   t30 = (v3815 >> 0x20)
   t31 = (v3817 >> (zext<64>(extract<7:0>(v3808)) & 0x3f))
   t32 = (v3831 ^ v3784)
   t33 = (v3824 ^ v3802)
   t34 = (v3840 * v3791)
   t35 = (v3847 ^ v3661)
   t36 = (v3858 ^ v3851)
   t37 = (v3860 | v3833)
   t38 = concat(0x0, ((v3923 == 1) ? 0x1 : 0x0))
   t39 = (v3929 ^ v3927)
   t40 = (v3931 * v3927)
   t41 = (v3942 >> 0x3c)
   t42 = (v3951 >> 0x20)
   t43 = (v3953 >> (zext<64>(extract<7:0>(v3944)) & 0x3f))
   t44 = (v3960 ^ v3938)
   t45 = (v3967 * v3927)
   t46 = (v3974 ^ v3661)
   t47 = concat(0x0, ((v4000 == 1) ? 0x1 : 0x0))
   t48 = (v4006 ^ v4004)
   t49 = (v4008 * v4004)
   t50 = (v4019 >> 0x3c)
   t51 = (v4028 >> 0x20)
   t52 = (v4030 >> (zext<64>(extract<7:0>(v4021)) & 0x3f))
   t53 = zext<?>(v4044)
   t54 = (v4045 * v3725)
   t55 = (v4037 ^ v4015)
   t56 = (v4056 * v4004)
   t57 = (v4069 ^ v4067)
   t58 = (v4071 * v4067)
   t59 = (v4082 >> 0x3c)
   t60 = (v4091 >> 0x20)
   t61 = (v4093 >> (zext<64>(extract<7:0>(v4084)) & 0x3f))
   t62 = (v4100 ^ v4078)
   t63 = (v4107 * v4067)
   t64 = (v4114 ^ v4063)
   t65 = (v4127 ^ v4125)
   t66 = (v4129 * v4125)
   t67 = (v4140 >> 0x3c)
   t68 = (v4149 >> 0x20)
   t69 = (v4151 >> (zext<64>(extract<7:0>(v4142)) & 0x3f))
   t70 = (v4165 ^ v4118)
   t71 = (v4158 ^ v4136)
   t72 = (v4185 * v4125)
   t73 = (v4192 ^ v4063)
   t74 = (v4205 ^ v4203)
   t75 = (v4218 * v4203)
   t76 = (v4229 >> 0x3c)
   t77 = (v4238 >> 0x20)
   t78 = (v4240 >> (zext<64>(extract<7:0>(v4231)) & 0x3f))
   t79 = (v4254 ^ v4196)
   t80 = (v4247 ^ v4225)
   t81 = (v4276 * v4203)
   t82 = (v4283 ^ v4063)
   t83 = (v4294 ^ v4287)
   t84 = (v4362 - v4052)
   t85 = (v4376 | v4167)
   t86 = (v4378 | v4303)
   t87 = concat(0x0, ((v4397 == 1) ? 0x1 : 0x0))
   t88 = (v4405 ^ v4403)
   t89 = (v4407 * v4403)
   t90 = (v4418 >> 0x3c)
   t91 = (v4427 >> 0x20)
   t92 = (v4429 >> (zext<64>(extract<7:0>(v4420)) & 0x3f))
   t93 = zext<?>(v4607)
   t94 = (v4436 ^ v4414)
   t95 = (v4626 * v4403)
   t96 = (v4633 ^ v4063)
   t97 = (v4052 + v4443)
   t98 = (v4666 + v4372)
   t99 = (v4372 + v4052)
  t100 = (v4695 - v4687)
  t101 = (v4705 + v4697)
  t102 = (v4707 * v4608)
  t103 = (v4679 + v4715)
  t104 = (v4715 + v4687)
  t105 = (v5020 - v4729)
  t106 = (v5133 - v4729)
  t107 = (v5140 - v5043)
  t108 = (v5167 + v5159)
  t109 = (v4727 + v5181)
  t110 = (v5181 + v4729)
  t111 = (v5243 - v5193)
  t112 = (v5707 - v4729)
  t113 = (v5714 - v5043)
  t114 = (v5746 + v5738)
  t115 = (v5768 & v5770)
  t116 = (v5772 + v5772)
  t117 = (v5787 + v5770)
  t118 = (v5789 - v5779)
  t119 = (v5809 & v5807)
  t120 = (v5797 & v5807)
  t121 = (v5825 >> 0x24)
  t122 = (v5834 >> 0x23)
  t123 = zext<?>(v5845)
  t124 = zext<?>(v5861)
  t125 = (v5799 & v5807)
  t126 = zext<?>(v5885)
  t127 = zext<?>(v5894)
  t128 = (v5895 << 0x24)
  t129 = (v5903 | v5870)
  t130 = concat(extract<63:8>(v5870), 0x0)
  t131 = concat(extract<63:8>(v5770), 0x1)
  t132 = concat(extract<63:8>(v5818), 0x22)
  t133 = concat(extract<63:8>(v5870), 0x22)
  t134 = zext<?>(v5944)
  t135 = (v5947 - v5910)
  t136 = (v5989 | v4256)
  t137 = concat(extract<63:8>(v5910), 0x0)
  t138 = (v5991 | v4167)
  t139 = concat(extract<63:8>(v5987), ((v6024 == 0) ? 0x1 : 0x0))
  t140 = concat(extract<63:8>(v5987), (((v6024 == 0) ? 0x1 : 0x0) & 0x22))
  t141 = zext<?>(v6074)
  t142 = (v6077 | v6084)
  t143 = (v6100 * v6093)
  t144 = (v6131 * v6093)
  t145 = (v6164 * v6093)
  t146 = zext<?>(v6195)
  t147 = -(v6196)
  t148 = (v6200 * v6093)
  t149 = (v6208 + v6196)
  t150 = (v6235 * v6093)
  t151 = (v6268 - v6266)
  t152 = (v6305 * v6093)
  t153 = (v6340 * v6093)
  t154 = (v6371 - v6373)
  t155 = (v6401 * v6093)
  t156 = (v6443 | v6445)
  t157 = (v5641 * v6447)
  t158 = (v6458 + v6454)
  t159 = (v6490 - v4052)
  t160 = (v6506 + v6498)
  t161 = (v6516 + v4666)
  t162 = (v6508 * v6447)
  t163 = (v6518 + v6526)
  t164 = (v6549 + v4637)
  t165 = (v6551 * v6445)
  t166 = (v6575 + v6559)
  t167 = (v6602 * v6447)
  t168 = (v6610 * v6447)
  t169 = (v6622 + v6618)
  t170 = (v6618 - v6632)
  t171 = (v6646 + v6644)
  t172 = (v6604 + v6563)
  t173 = (v6660 + v6632)
  t174 = (v6676 + v5760)
  t175 = (v6573 + v6684)
  t176 = (v6692 + 0x6a0f2)
  t177 = (v6842 * v6840)
  t178 = (v6848 >> 0x20)
  t179 = (v6857 >> 0x3c)
  t180 = (v6850 >> (zext<64>(extract<7:0>(v6859)) & 0x3f))
  t181 = (v6866 ^ v6844)
  t182 = (v6873 * v6840)
  t183 = (v6880 ^ v6838)
  t184 = concat(extract<63:8>(v6778), 0x0)
  t185 = (v6895 * v6884)
  t186 = (v6901 ^ v6838)
  t187 = (v6903 ^ v6897)
  t188 = (v6917 * v6884)
  t189 = (v6923 - v6919)
  t190 = extract<63:56>(v2048)
  t191 = extract<55:48>(v2048)
  t192 = extract<47:40>(v2048)
  t193 = extract<39:32>(v2048)
  t194 = extract<31:24>(v2048)
  t195 = extract<23:16>(v2048)
  t196 = extract<15:8>(v2048)
  t197 = extract<63:56>(v2050)
  t198 = extract<55:48>(v2050)
  t199 = extract<47:40>(v2050)
  t200 = extract<39:32>(v2050)
  t201 = extract<31:24>(v2050)
  t202 = extract<23:16>(v2050)
  t203 = extract<15:8>(v2050)
  t204 = extract<63:56>(v2054)
  t205 = extract<55:48>(v2054)
  t206 = extract<47:40>(v2054)
  t207 = extract<39:32>(v2054)
  t208 = extract<31:24>(v2054)
  t209 = extract<23:16>(v2054)
  t210 = extract<15:8>(v2054)
  t211 = extract<63:56>(v2058)
  t212 = extract<55:48>(v2058)
  t213 = extract<47:40>(v2058)
  t214 = extract<39:32>(v2058)
  t215 = extract<31:24>(v2058)
  t216 = extract<23:16>(v2058)
  t217 = extract<15:8>(v2058)
  t218 = extract<63:56>(v2056)
  t219 = extract<55:48>(v2056)
  t220 = extract<47:40>(v2056)
  t221 = extract<39:32>(v2056)
  t222 = extract<31:24>(v2056)
  t223 = extract<23:16>(v2056)
  t224 = extract<15:8>(v2056)
  t225 = extract<63:56>(v2051)
  t226 = extract<55:48>(v2051)
  t227 = extract<47:40>(v2051)
  t228 = extract<39:32>(v2051)
  t229 = extract<31:24>(v2051)
  t230 = extract<23:16>(v2051)
  t231 = extract<15:8>(v2051)
  t232 = extract<63:56>(v2053)
  t233 = extract<55:48>(v2053)
  t234 = extract<47:40>(v2053)
  t235 = extract<39:32>(v2053)
  t236 = extract<31:24>(v2053)
  t237 = extract<23:16>(v2053)
  t238 = extract<15:8>(v2053)
  t239 = extract<63:56>(v2055)
  t240 = extract<55:48>(v2055)
  t241 = extract<47:40>(v2055)
  t242 = extract<39:32>(v2055)
  t243 = extract<31:24>(v2055)
  t244 = extract<23:16>(v2055)
  t245 = extract<15:8>(v2055)
  t246 = extract<63:56>(v2057)
  t247 = extract<55:48>(v2057)
  t248 = extract<47:40>(v2057)
  t249 = extract<39:32>(v2057)
  t250 = extract<31:24>(v2057)
  t251 = extract<23:16>(v2057)
  t252 = extract<15:8>(v2057)
  t253 = extract<63:56>(v2403)
  t254 = extract<55:48>(v2403)
  t255 = extract<47:40>(v2403)
  t256 = extract<39:32>(v2403)
  t257 = extract<31:24>(v2403)
  t258 = extract<23:16>(v2403)
  t259 = extract<15:8>(v2403)
  t260 = extract<63:56>(v2059)
  t261 = extract<55:48>(v2059)
  t262 = extract<47:40>(v2059)
  t263 = extract<39:32>(v2059)
  t264 = extract<31:24>(v2059)
  t265 = extract<23:16>(v2059)
  t266 = extract<15:8>(v2059)
  t267 = extract<63:56>(v2049)
  t268 = extract<55:48>(v2049)
  t269 = extract<47:40>(v2049)
  t270 = extract<39:32>(v2049)
  t271 = extract<31:24>(v2049)
  t272 = extract<23:16>(v2049)
  t273 = extract<15:8>(v2049)
  t274 = (v3978 - v3985)
  t275 = (extract<31:0>(v4002) & extract<31:0>(v3925))
  t276 = extract<63:56>(v4167)
  t277 = extract<55:48>(v4167)
  t278 = extract<47:40>(v4167)
  t279 = extract<39:32>(v4167)
  t280 = extract<31:24>(v4167)
  t281 = extract<23:16>(v4167)
  t282 = extract<15:8>(v4167)
  t283 = extract<63:56>(v3597)
  t284 = extract<55:48>(v3597)
  t285 = extract<47:40>(v3597)
  t286 = extract<39:32>(v3597)
  t287 = extract<31:24>(v3597)
  t288 = extract<23:16>(v3597)
  t289 = extract<15:8>(v3597)
  t290 = extract<63:56>(v4256)
  t291 = extract<55:48>(v4256)
  t292 = extract<47:40>(v4256)
  t293 = extract<39:32>(v4256)
  t294 = extract<31:24>(v4256)
  t295 = extract<23:16>(v4256)
  t296 = extract<15:8>(v4256)
  t297 = extract<63:56>(v4296)
  t298 = extract<55:48>(v4296)
  t299 = extract<47:40>(v4296)
  t300 = extract<39:32>(v4296)
  t301 = extract<31:24>(v4296)
  t302 = extract<23:16>(v4296)
  t303 = extract<15:8>(v4296)
  t304 = extract<63:56>(v4456)
  t305 = extract<55:48>(v4456)
  t306 = extract<47:40>(v4456)
  t307 = extract<39:32>(v4456)
  t308 = extract<31:24>(v4456)
  t309 = extract<23:16>(v4456)
  t310 = extract<15:8>(v4456)
  t311 = extract<63:56>(v4482)
  t312 = extract<55:48>(v4482)
  t313 = extract<47:40>(v4482)
  t314 = extract<39:32>(v4482)
  t315 = extract<31:24>(v4482)
  t316 = extract<23:16>(v4482)
  t317 = extract<15:8>(v4482)
  t318 = extract<63:56>(v4497)
  t319 = extract<55:48>(v4497)
  t320 = extract<47:40>(v4497)
  t321 = extract<39:32>(v4497)
  t322 = extract<31:24>(v4497)
  t323 = extract<23:16>(v4497)
  t324 = extract<15:8>(v4497)
  t325 = extract<63:56>(v4510)
  t326 = extract<55:48>(v4510)
  t327 = extract<47:40>(v4510)
  t328 = extract<39:32>(v4510)
  t329 = extract<31:24>(v4510)
  t330 = extract<23:16>(v4510)
  t331 = extract<15:8>(v4510)
  t332 = extract<63:56>(v4523)
  t333 = extract<55:48>(v4523)
  t334 = extract<47:40>(v4523)
  t335 = extract<39:32>(v4523)
  t336 = extract<31:24>(v4523)
  t337 = extract<23:16>(v4523)
  t338 = extract<15:8>(v4523)
  t339 = extract<63:56>(v4536)
  t340 = extract<55:48>(v4536)
  t341 = extract<47:40>(v4536)
  t342 = extract<39:32>(v4536)
  t343 = extract<31:24>(v4536)
  t344 = extract<23:16>(v4536)
  t345 = extract<15:8>(v4536)
  t346 = extract<63:56>(v4549)
  t347 = extract<55:48>(v4549)
  t348 = extract<47:40>(v4549)
  t349 = extract<39:32>(v4549)
  t350 = extract<31:24>(v4549)
  t351 = extract<23:16>(v4549)
  t352 = extract<15:8>(v4549)
  t353 = extract<63:56>(v4562)
  t354 = extract<55:48>(v4562)
  t355 = extract<47:40>(v4562)
  t356 = extract<39:32>(v4562)
  t357 = extract<31:24>(v4562)
  t358 = extract<23:16>(v4562)
  t359 = extract<15:8>(v4562)
  t360 = (extract<31:0>(v4605) & 0x1)
  t361 = extract<63:56>(v4608)
  t362 = extract<55:48>(v4608)
  t363 = extract<47:40>(v4608)
  t364 = extract<39:32>(v4608)
  t365 = extract<31:24>(v4607)
  t366 = extract<23:16>(v4607)
  t367 = extract<15:8>(v4607)
  t368 = extract<63:56>(v4637)
  t369 = extract<55:48>(v4637)
  t370 = extract<47:40>(v4637)
  t371 = extract<39:32>(v4637)
  t372 = extract<31:24>(v4637)
  t373 = extract<23:16>(v4637)
  t374 = extract<15:8>(v4637)
  t375 = extract<63:56>(v4052)
  t376 = extract<55:48>(v4052)
  t377 = extract<47:40>(v4052)
  t378 = extract<39:32>(v4052)
  t379 = extract<31:24>(v4052)
  t380 = extract<23:16>(v4052)
  t381 = extract<15:8>(v4052)
  t382 = extract<63:56>(v4666)
  t383 = extract<55:48>(v4666)
  t384 = extract<47:40>(v4666)
  t385 = extract<39:32>(v4666)
  t386 = extract<31:24>(v4666)
  t387 = extract<23:16>(v4666)
  t388 = extract<15:8>(v4666)
  t389 = extract<63:56>(v5043)
  t390 = extract<55:48>(v5043)
  t391 = extract<47:40>(v5043)
  t392 = extract<39:32>(v5043)
  t393 = extract<31:24>(v5043)
  t394 = extract<23:16>(v5043)
  t395 = extract<15:8>(v5043)
  t396 = (extract<31:0>(v5838) & 0x9d6e043)
  t397 = (v5818 - v5811)
  t398 = (extract<31:0>(v5827) + zext<?>(v5855))
  t399 = (v5818 - v5870)
  t400 = (v5861 - (v5845 + zext<?>(v5879)))
  t401 = (v5885 + 0xceb7021)
  t402 = extract<31:0>(v5937)
  t403 = extract<63:56>(v5760)
  t404 = extract<55:48>(v5760)
  t405 = extract<47:40>(v5760)
  t406 = extract<39:32>(v5760)
  t407 = extract<31:24>(v5760)
  t408 = extract<23:16>(v5760)
  t409 = extract<15:8>(v5760)
  t410 = extract<63:56>(v5987)
  t411 = extract<55:48>(v5987)
  t412 = extract<47:40>(v5987)
  t413 = extract<39:32>(v5987)
  t414 = extract<31:24>(v5987)
  t415 = extract<23:16>(v5987)
  t416 = extract<15:8>(v5987)
  t417 = (((v6024 == 0) ? 0x1 : 0x0) & 0x22)
  t418 = zext<?>(v6073)
  t419 = extract<63:56>(v6106)
  t420 = extract<55:48>(v6106)
  t421 = extract<47:40>(v6106)
  t422 = extract<39:32>(v6106)
  t423 = extract<31:24>(v6106)
  t424 = extract<23:16>(v6106)
  t425 = extract<15:8>(v6106)
  t426 = extract<63:56>(v6143)
  t427 = extract<55:48>(v6143)
  t428 = extract<47:40>(v6143)
  t429 = extract<39:32>(v6143)
  t430 = extract<31:24>(v6143)
  t431 = extract<23:16>(v6143)
  t432 = extract<15:8>(v6143)
  t433 = extract<63:56>(v6176)
  t434 = extract<55:48>(v6176)
  t435 = extract<47:40>(v6176)
  t436 = extract<39:32>(v6176)
  t437 = extract<31:24>(v6176)
  t438 = extract<23:16>(v6176)
  t439 = extract<15:8>(v6176)
  t440 = extract<31:0>(v6125)
  t441 = extract<63:56>(v6212)
  t442 = extract<55:48>(v6212)
  t443 = extract<47:40>(v6212)
  t444 = extract<39:32>(v6212)
  t445 = extract<31:24>(v6212)
  t446 = extract<23:16>(v6212)
  t447 = extract<15:8>(v6212)
  t448 = extract<63:56>(v6247)
  t449 = extract<55:48>(v6247)
  t450 = extract<47:40>(v6247)
  t451 = extract<39:32>(v6247)
  t452 = extract<31:24>(v6247)
  t453 = extract<23:16>(v6247)
  t454 = extract<15:8>(v6247)
  t455 = extract<63:56>(v6282)
  t456 = extract<55:48>(v6282)
  t457 = extract<47:40>(v6282)
  t458 = extract<39:32>(v6282)
  t459 = extract<31:24>(v6282)
  t460 = extract<23:16>(v6282)
  t461 = extract<15:8>(v6282)
  t462 = extract<63:56>(v6317)
  t463 = extract<55:48>(v6317)
  t464 = extract<47:40>(v6317)
  t465 = extract<39:32>(v6317)
  t466 = extract<31:24>(v6317)
  t467 = extract<23:16>(v6317)
  t468 = extract<15:8>(v6317)
  t469 = extract<63:56>(v6352)
  t470 = extract<55:48>(v6352)
  t471 = extract<47:40>(v6352)
  t472 = extract<39:32>(v6352)
  t473 = extract<31:24>(v6352)
  t474 = extract<23:16>(v6352)
  t475 = extract<15:8>(v6352)
  t476 = extract<63:56>(v6413)
  t477 = extract<55:48>(v6413)
  t478 = extract<47:40>(v6413)
  t479 = extract<39:32>(v6413)
  t480 = extract<31:24>(v6413)
  t481 = extract<23:16>(v6413)
  t482 = extract<15:8>(v6413)
  t483 = extract<63:56>(v6395)
  t484 = extract<55:48>(v6395)
  t485 = extract<47:40>(v6395)
  t486 = extract<39:32>(v6395)
  t487 = extract<31:24>(v6395)
  t488 = extract<23:16>(v6395)
  t489 = extract<15:8>(v6395)
  t490 = extract<63:56>(v6460)
  t491 = extract<55:48>(v6460)
  t492 = extract<47:40>(v6460)
  t493 = extract<39:32>(v6460)
  t494 = extract<31:24>(v6460)
  t495 = extract<23:16>(v6460)
  t496 = extract<15:8>(v6460)
  t497 = extract<63:56>(v6530)
  t498 = extract<55:48>(v6530)
  t499 = extract<47:40>(v6530)
  t500 = extract<39:32>(v6530)
  t501 = extract<31:24>(v6530)
  t502 = extract<23:16>(v6530)
  t503 = extract<15:8>(v6530)
  t504 = extract<63:56>(v6583)
  t505 = extract<55:48>(v6583)
  t506 = extract<47:40>(v6583)
  t507 = extract<39:32>(v6583)
  t508 = extract<31:24>(v6583)
  t509 = extract<23:16>(v6583)
  t510 = extract<15:8>(v6583)
  t511 = extract<63:56>(v6748)
  t512 = extract<55:48>(v6748)
  t513 = extract<47:40>(v6748)
  t514 = extract<39:32>(v6748)
  t515 = extract<31:24>(v6748)
  t516 = extract<23:16>(v6748)
  t517 = extract<15:8>(v6748)
  t518 = extract<63:56>(v6778)
  t519 = extract<55:48>(v6778)
  t520 = extract<47:40>(v6778)
  t521 = extract<39:32>(v6778)
  t522 = extract<31:24>(v6778)
  t523 = extract<23:16>(v6778)
  t524 = extract<15:8>(v6778)
  t525 = extract<7:0>(v6919)
  t526 = (0x2 * extract<7:0>(v6919))
  t527 = (0x3 * extract<7:0>(v6919))
  t528 = (0x4 * extract<7:0>(v6919))
  t529 = (0x5 * extract<7:0>(v6919))
  t530 = (0x6 * extract<7:0>(v6919))
  t531 = (0x7 * extract<7:0>(v6919))
  t532 = (0x8 * extract<7:0>(v6919))
  t533 = (0x9 * extract<7:0>(v6919))
  t534 = (0xa * extract<7:0>(v6919))
  t535 = (0xb * extract<7:0>(v6919))
  t536 = (0xc * extract<7:0>(v6919))
  t537 = (0xd * extract<7:0>(v6919))
  t538 = (0xe * extract<7:0>(v6919))
  t539 = (0xf * extract<7:0>(v6919))
  t540 = (0x10 * extract<7:0>(v6919))
  t541 = (0x11 * extract<7:0>(v6919))
  t542 = (0x12 * extract<7:0>(v6919))
  t543 = (0x13 * extract<7:0>(v6919))
  t544 = (0x14 * extract<7:0>(v6919))
  t545 = (0x15 * extract<7:0>(v6919))
  t546 = (0x16 * extract<7:0>(v6919))
  t547 = (0x17 * extract<7:0>(v6919))
  t548 = (0x18 * extract<7:0>(v6919))
  t549 = (0x19 * extract<7:0>(v6919))
  t550 = (0x1a * extract<7:0>(v6919))
  t551 = (0x1b * extract<7:0>(v6919))
  t552 = (0x1c * extract<7:0>(v6919))
  t553 = (0x1d * extract<7:0>(v6919))
  t554 = (0x1e * extract<7:0>(v6919))
  t555 = (0x1f * extract<7:0>(v6919))
  t556 = (0x20 * extract<7:0>(v6919))
  t557 = (0x21 * extract<7:0>(v6919))
  t558 = (0x22 * extract<7:0>(v6919))
  t559 = (0x23 * extract<7:0>(v6919))
  t560 = (0x24 * extract<7:0>(v6919))
  t561 = (0x25 * extract<7:0>(v6919))
  t562 = (0x26 * extract<7:0>(v6919))
  t563 = (0x27 * extract<7:0>(v6919))
  t564 = (0x28 * extract<7:0>(v6919))
  t565 = (0x29 * extract<7:0>(v6919))
  t566 = (0x2a * extract<7:0>(v6919))
  t567 = (0x2b * extract<7:0>(v6919))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14014616f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141aa4929: mov rbp, rsp
    rbp = v2783;

    // 0x141aa4933: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141aa493b: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x141aa4950: setb bl
    rbx = t1;

    // 0x141aa4968: mov r8, rdx
    r8 = v2842;

    // 0x141aa4983: mov rsi, rax
    rsi = v2805;

    // 0x141aa4999: imul rdi, r8
    rdi = v2888;

    // 0x141aa49e2: imul rdx, r13
    rdx = v2960;

    // 0x141aa4a00: mov r14, rdi
    r14 = v3008;

    // 0x141aa4a07: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x141aa4a43: imul r8, r13
    r8 = v3072;

    // 0x141aa4a6b: mov rsi, rcx
    rsi = v3122;

    // 0x141aa4a7e: or bl, r13b
    rbx = t2;

    // 0x141aa4a84: imul rdi, rsi
    rdi = v3142;

    // 0x141aa4a9f: mov rdi, rcx
    rdi = v3122;

    // 0x141aa4ab2: imul r8, rsi
    r8 = v3211;

    // 0x141aa4acd: mov rdi, rcx
    rdi = v3122;

    // 0x141aa4ae0: imul r8, rsi
    r8 = v3271;

    // 0x141aa4afb: mov rdi, rcx
    rdi = v3122;

    // 0x141aa4b0e: imul r8, rsi
    r8 = v3331;

    // 0x141aa4b29: mov rdi, rcx
    rdi = v3122;

    // 0x141aa4b3c: imul r8, rsi
    r8 = v3391;

    // 0x141aa4b57: mov rdi, rcx
    rdi = v3122;

    // 0x141aa4b6a: imul r8, rsi
    r8 = v3451;

    // 0x141aa4b88: mov rdi, rcx
    rdi = v3122;

    // 0x141aa4b9b: imul r8, rsi
    r8 = v3511;

    // 0x141aa4bc9: imul rdi, rsi
    rdi = v3569;

    // 0x141aa4bd0: mov r9, r8
    r9 = v3581;

    // 0x141aa4bd3: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141aa4be5: mov r8, rcx
    r8 = v3591;

    // 0x141aa4be8: mov r15, rcx
    r15 = v3591;

    // 0x141aa4beb: xor r8, rax
    r8 = t3;

    // 0x141aa4bee: imul r8, rax
    r8 = t4;

    // 0x141aa4bf2: mov rcx, r8
    rcx = v3606;

    // 0x141aa4bf5: shr rcx, 0x3c
    rcx = t5;

    // 0x141aa4bf9: mov rsi, r8
    rsi = v3606;

    // 0x141aa4bfc: shr rsi, 0x20
    rsi = t6;

    // 0x141aa4c00: shr rsi, cl
    rsi = t7;

    // 0x141aa4c0d: xor rsi, r8
    rsi = t8;

    // 0x141aa4c10: imul rsi, rax
    rsi = t9;

    // 0x141aa4c1e: mov rdi, r15
    rdi = v3597;

    // 0x141aa4c21: xor rdi, rax
    rdi = t10;

    // 0x141aa4c24: imul rdi, rax
    rdi = t11;

    // 0x141aa4c28: mov rcx, rdi
    rcx = v3676;

    // 0x141aa4c2b: shr rcx, 0x3c
    rcx = t12;

    // 0x141aa4c2f: mov r8, rdi
    r8 = v3676;

    // 0x141aa4c32: shr r8, 0x20
    r8 = t13;

    // 0x141aa4c36: shr r8, cl
    r8 = t14;

    // 0x141aa4c39: xor r8, rdi
    r8 = t15;

    // 0x141aa4c3c: imul r8, rax
    r8 = t16;

    // 0x141aa4c40: xor r8, rsi
    r8 = t17;

    // 0x141aa4c4d: add rdi, r8
    rdi = t18;

    // 0x141aa4c5a: mov r9, r15
    r9 = v3597;

    // 0x141aa4c5d: xor r9, r8
    r9 = t19;

    // 0x141aa4c60: imul r9, r8
    r9 = t20;

    // 0x141aa4c64: mov rcx, r9
    rcx = v3744;

    // 0x141aa4c67: shr rcx, 0x3c
    rcx = t21;

    // 0x141aa4c6b: mov rax, r9
    rax = v3744;

    // 0x141aa4c6e: shr rax, 0x20
    rax = t22;

    // 0x141aa4c72: shr rax, cl
    rax = t23;

    // 0x141aa4c75: xor rax, r9
    rax = t24;

    // 0x141aa4c78: imul rax, r8
    rax = t25;

    // 0x141aa4c7c: xor rax, rsi
    rax = t26;

    // 0x141aa4c89: mov r9, r15
    r9 = v3597;

    // 0x141aa4c8c: xor r9, r8
    r9 = t27;

    // 0x141aa4c8f: imul r9, r8
    r9 = t28;

    // 0x141aa4c93: mov rcx, r9
    rcx = v3802;

    // 0x141aa4c96: shr rcx, 0x3c
    rcx = t29;

    // 0x141aa4c9a: mov r11, r9
    r11 = v3802;

    // 0x141aa4c9d: shr r11, 0x20
    r11 = t30;

    // 0x141aa4ca1: shr r11, cl
    r11 = t31;

    // 0x141aa4cae: xor rcx, rax
    rcx = t32;

    // 0x141aa4cb1: xor r11, r9
    r11 = t33;

    // 0x141aa4cb4: imul r11, r8
    r11 = t34;

    // 0x141aa4cb8: xor r11, rsi
    r11 = t35;

    // 0x141aa4cc5: xor r8, r11
    r8 = t36;

    // 0x141aa4ce3: or r8, rcx
    r8 = t37;

    // 0x141aa4ce6: sete bl
    rbx = t38;

    // 0x141aa4cf3: mov r9, r15
    r9 = v3597;

    // 0x141aa4cf6: xor r9, r8
    r9 = t39;

    // 0x141aa4cf9: imul r9, r8
    r9 = t40;

    // 0x141aa4cfd: mov rcx, r9
    rcx = v3938;

    // 0x141aa4d00: shr rcx, 0x3c
    rcx = t41;

    // 0x141aa4d04: mov r11, r9
    r11 = v3938;

    // 0x141aa4d07: shr r11, 0x20
    r11 = t42;

    // 0x141aa4d0b: shr r11, cl
    r11 = t43;

    // 0x141aa4d0e: xor r11, r9
    r11 = t44;

    // 0x141aa4d11: imul r11, r8
    r11 = t45;

    // 0x141aa4d15: xor r11, rsi
    r11 = t46;

    // 0x141aa4d28: sete r14b
    r14 = t47;

    // 0x141aa4d36: mov r9, r15
    r9 = v3597;

    // 0x141aa4d39: xor r9, r8
    r9 = t48;

    // 0x141aa4d3c: imul r9, r8
    r9 = t49;

    // 0x141aa4d40: mov rcx, r9
    rcx = v4015;

    // 0x141aa4d43: shr rcx, 0x3c
    rcx = t50;

    // 0x141aa4d47: mov rsi, r9
    rsi = v4015;

    // 0x141aa4d4a: shr rsi, 0x20
    rsi = t51;

    // 0x141aa4d4e: shr rsi, cl
    rsi = t52;

    // 0x141aa4d51: and r14d, ebx
    r14 = t53;

    // 0x141aa4d54: imul r14, rdi
    r14 = t54;

    // 0x141aa4d58: xor rsi, r9
    rsi = t55;

    // 0x141aa4d5b: imul rsi, r8
    rsi = t56;

    // 0x141aa4d69: mov r9, r15
    r9 = v3597;

    // 0x141aa4d6c: xor r9, rdi
    r9 = t57;

    // 0x141aa4d6f: imul r9, rdi
    r9 = t58;

    // 0x141aa4d73: mov rcx, r9
    rcx = v4078;

    // 0x141aa4d76: shr rcx, 0x3c
    rcx = t59;

    // 0x141aa4d7a: mov r8, r9
    r8 = v4078;

    // 0x141aa4d7d: shr r8, 0x20
    r8 = t60;

    // 0x141aa4d81: shr r8, cl
    r8 = t61;

    // 0x141aa4d84: xor r8, r9
    r8 = t62;

    // 0x141aa4d87: imul r8, rdi
    r8 = t63;

    // 0x141aa4d8b: xor r8, rsi
    r8 = t64;

    // 0x141aa4d98: mov r11, r15
    r11 = v3597;

    // 0x141aa4d9b: xor r11, r9
    r11 = t65;

    // 0x141aa4d9e: imul r11, r9
    r11 = t66;

    // 0x141aa4da2: mov rcx, r11
    rcx = v4136;

    // 0x141aa4da5: shr rcx, 0x3c
    rcx = t67;

    // 0x141aa4da9: mov rdi, r11
    rdi = v4136;

    // 0x141aa4dac: shr rdi, 0x20
    rdi = t68;

    // 0x141aa4db0: shr rdi, cl
    rdi = t69;

    // 0x141aa4dbd: xor rax, r8
    rax = t70;

    // 0x141aa4dc7: xor rdi, r11
    rdi = t71;

    // 0x141aa4dca: imul rdi, r9
    rdi = t72;

    // 0x141aa4dce: xor rdi, rsi
    rdi = t73;

    // 0x141aa4ddb: mov r9, r15
    r9 = v3597;

    // 0x141aa4de5: xor r9, r8
    r9 = t74;

    // 0x141aa4de8: imul r9, r8
    r9 = t75;

    // 0x141aa4dec: mov rcx, r9
    rcx = v4225;

    // 0x141aa4def: shr rcx, 0x3c
    rcx = t76;

    // 0x141aa4df3: mov r11, r9
    r11 = v4225;

    // 0x141aa4df6: shr r11, 0x20
    r11 = t77;

    // 0x141aa4dfa: shr r11, cl
    r11 = t78;

    // 0x141aa4e07: xor rcx, rdi
    rcx = t79;

    // 0x141aa4e0a: mov rdi, rcx
    rdi = v4256;

    // 0x141aa4e14: xor r11, r9
    r11 = t80;

    // 0x141aa4e17: imul r11, r8
    r11 = t81;

    // 0x141aa4e1b: xor r11, rsi
    r11 = t82;

    // 0x141aa4e28: xor rcx, r11
    rcx = t83;

    // 0x141aa4e2b: mov r9, rcx
    r9 = v4296;

    // 0x141aa4e45: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2842;

    // 0x141aa4e5c: sub r8, r14
    r8 = t84;

    // 0x141aa4e5f: imul r8, rcx
    r8 = v4364;

    // 0x141aa4e63: mov rcx, rdi
    rcx = v4263;

    // 0x141aa4e66: or rcx, rax
    rcx = t85;

    // 0x141aa4e6b: or rcx, r9
    rcx = t86;

    // 0x141aa4e6e: sete dil
    rdi = t87;

    // 0x141aa4e72: mov r10, rdi
    r10 = v4399;

    // 0x141aa4e7f: mov r9, r15
    r9 = v3597;

    // 0x141aa4e82: xor r9, rdi
    r9 = t88;

    // 0x141aa4e85: imul r9, rdi
    r9 = t89;

    // 0x141aa4e89: mov rcx, r9
    rcx = v4414;

    // 0x141aa4e8c: shr rcx, 0x3c
    rcx = t90;

    // 0x141aa4e90: mov rbx, r9
    rbx = v4414;

    // 0x141aa4e93: shr rbx, 0x20
    rbx = t91;

    // 0x141aa4e97: shr rbx, cl
    rbx = t92;

    // 0x141aa4e9a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141aa4ea5: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141aa4ebd: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141aa4ec9: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x141aa4ed1: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141aa4ee0: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141aa4eef: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141aa4efe: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141aa4f0d: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141aa4f1c: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141aa4f2b: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x141aa4f37: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3094;

    // 0x141aa4f3b: mov r15, qword ptr [rbp - 0x28]
    r15 = v3869;

    // 0x141aa4f3f: mov r13, qword ptr [rbp - 0x10]
    r13 = v3896;

    // 0x141aa4f48: mov rcx, r10
    rcx = v4401;

    // 0x141aa4f4b: and ecx, edx
    rcx = t93;

    // 0x141aa4f51: xor rbx, r9
    rbx = t94;

    // 0x141aa4f54: imul rbx, rdi
    rbx = t95;

    // 0x141aa4f58: xor rbx, rsi
    rbx = t96;

    // 0x141aa4f66: lea rdx, [r14 + rax]
    rdx = t97;

    // 0x141aa4f6e: add rdx, r8
    rdx = t98;

    // 0x141aa4f71: add r8, r14
    r8 = t99;

    // 0x141aa4f74: mov rax, rbx
    rax = v4637;

    // 0x141aa4f77: sub rax, r8
    rax = t100;

    // 0x141aa4f84: add r10, rax
    r10 = t101;

    // 0x141aa4f87: imul r10, rcx
    r10 = t102;

    // 0x141aa4f8b: add rdx, r10
    rdx = t103;

    // 0x141aa4f8e: mov r14, rdx
    r14 = v4719;

    // 0x141aa4f91: add r10, r8
    r10 = t104;

    // 0x141aa4f9e: mov rsi, r11
    rsi = v4495;

    // 0x141aa4fa1: xor rsi, rdx
    rsi = v4737;

    // 0x141aa4fa8: mov rcx, rsi
    rcx = v4748;

    // 0x141aa4faf: mov rax, rsi
    rax = v4748;

    // 0x141aa4fc6: mov r9, r11
    r9 = v4495;

    // 0x141aa4fc9: xor r9, r8
    r9 = v4784;

    // 0x141aa4fd0: mov rcx, r9
    rcx = v4795;

    // 0x141aa4fd7: mov rsi, r9
    rsi = v4795;

    // 0x141aa4ff9: mov r8, r11
    r8 = v4495;

    // 0x141aa4ffc: xor r8, rdx
    r8 = v4846;

    // 0x141aa5003: mov rcx, r8
    rcx = v4857;

    // 0x141aa500a: mov r9, r8
    r9 = v4857;

    // 0x141aa5045: mov r8, r11
    r8 = v4495;

    // 0x141aa504f: xor r8, rsi
    r8 = v4929;

    // 0x141aa5056: mov rcx, r8
    rcx = v4951;

    // 0x141aa505d: mov r9, r8
    r9 = v4951;

    // 0x141aa507e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2931;

    // 0x141aa5084: mov r13, qword ptr [rbp - 0x70]
    r13 = v2807;

    // 0x141aa5095: sub r9, r10
    r9 = t105;

    // 0x141aa50a0: imul r9, r8
    r9 = v5022;

    // 0x141aa50b5: mov rbx, rcx
    rbx = v5062;

    // 0x141aa50c6: mov rsi, r11
    rsi = v4495;

    // 0x141aa50c9: xor rsi, rdx
    rsi = v5082;

    // 0x141aa50d0: mov rcx, rsi
    rcx = v5093;

    // 0x141aa50d7: mov r11, rsi
    r11 = v5093;

    // 0x141aa50eb: sub r11, r10
    r11 = t106;

    // 0x141aa50f2: sub r11, r9
    r11 = t107;

    // 0x141aa50ff: add r15, r11
    r15 = t108;

    // 0x141aa5106: lea rdx, [r9 + r15]
    rdx = v5043;

    // 0x141aa510a: add r14, rdx
    r14 = t109;

    // 0x141aa510d: mov r9, r14
    r9 = v5183;

    // 0x141aa5110: add rdx, r10
    rdx = t110;

    // 0x141aa511d: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4575;

    // 0x141aa5121: mov rbx, rdi
    rbx = v5203;

    // 0x141aa512b: mov rcx, rbx
    rcx = v5214;

    // 0x141aa5132: mov rsi, rbx
    rsi = v5214;

    // 0x141aa5146: sub r8, rdx
    r8 = t111;

    // 0x141aa515a: mov r11, rdi
    r11 = v5203;

    // 0x141aa5164: mov rcx, r11
    rcx = v5275;

    // 0x141aa516b: mov rbx, r11
    rbx = v5275;

    // 0x141aa5196: mov rbx, rdi
    rbx = v5203;

    // 0x141aa51a0: mov rcx, rbx
    rcx = v5342;

    // 0x141aa51a7: mov r14, rbx
    r14 = v5342;

    // 0x141aa51cb: mov rax, qword ptr [rbp - 0x18]
    rax = v3008;

    // 0x141aa51d9: add r9, r8
    r9 = v5191;

    // 0x141aa51ec: mov r13, rdi
    r13 = v5203;

    // 0x141aa51f6: mov rcx, r13
    rcx = v5443;

    // 0x141aa51fd: mov r11, r13
    r11 = v5443;

    // 0x141aa522c: mov rax, qword ptr [rbp - 0x60]
    rax = v3171;

    // 0x141aa5242: mov rax, qword ptr [rbp - 0x58]
    rax = v3231;

    // 0x141aa5258: mov rax, qword ptr [rbp - 0x50]
    rax = v3291;

    // 0x141aa526e: mov rax, qword ptr [rbp - 0x48]
    rax = v3351;

    // 0x141aa5284: mov rax, qword ptr [rbp - 0x40]
    rax = v3411;

    // 0x141aa529a: mov rax, qword ptr [rbp - 0x118]
    rax = v3471;

    // 0x141aa52b3: mov rax, qword ptr [rbp - 0x110]
    rax = v3531;

    // 0x141aa52d9: mov rax, qword ptr [rbp - 0x120]
    rax = v3635;

    // 0x141aa52e0: add r11, qword ptr [rcx + rax]
    r11 = v5637;

    // 0x141aa52fa: mov rcx, rdi
    rcx = v5667;

    // 0x141aa5301: mov r13, rdi
    r13 = v5667;

    // 0x141aa5315: sub r13, r10
    r13 = t112;

    // 0x141aa5318: sub r13, qword ptr [rbp - 0x80]
    r13 = t113;

    // 0x141aa531c: sub r13, r15
    r13 = v5722;

    // 0x141aa531f: sub r13, r8
    r13 = v5730;

    // 0x141aa532c: add rcx, r13
    rcx = t114;

    // 0x141aa5333: add rcx, r9
    rcx = v5415;

    // 0x141aa5340: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3597;

    // 0x141aa5347: and rsi, rbx
    rsi = t115;

    // 0x141aa534a: add rsi, rsi
    rsi = t116;

    // 0x141aa5357: add rax, rbx
    rax = t117;

    // 0x141aa535a: mov r8, rax
    r8 = v5789;

    // 0x141aa535d: sub rax, rsi
    rax = t118;

    // 0x141aa536a: mov r9, rbx
    r9 = v5770;

    // 0x141aa536d: and r9, rsi
    r9 = t119;

    // 0x141aa5370: and r8, rsi
    r8 = t120;

    // 0x141aa5373: mov rdi, rbx
    rdi = v5770;

    // 0x141aa5376: shr rdi, 0x24
    rdi = t121;

    // 0x141aa537a: mov r10, rbx
    r10 = v5770;

    // 0x141aa537d: mov r15, rbx
    r15 = v5770;

    // 0x141aa5380: shr r10, 0x23
    r10 = t122;

    // 0x141aa5384: and r10d, 0x9d6e043
    r10 = t123;

    // 0x141aa538e: adc edi, 0
    rdi = t124;

    // 0x141aa5391: and rax, rsi
    rax = t125;

    // 0x141aa5397: sbb edi, r10d
    rdi = t126;

    // 0x141aa539a: add edi, 0xceb7021
    rdi = t127;

    // 0x141aa53a0: shl rdi, 0x24
    rdi = t128;

    // 0x141aa53a4: or rdi, rax
    rdi = t129;

    // 0x141aa53a7: mov al, byte ptr [rbp - 4]
    rax = t130;

    // 0x141aa53aa: mov bl, byte ptr [rbp - 1]
    rbx = t131;

    // 0x141aa53ad: or bl, al
    rbx = t131;

    // 0x141aa53af: mov r8b, byte ptr [rbp - 2]
    r8 = t132;

    // 0x141aa53b3: or al, r8b
    rax = t133;

    // 0x141aa53b6: and al, bl
    rax = t130;

    // 0x141aa53b8: mov ebx, eax
    rbx = t134;

    // 0x141aa53ba: mov r9, qword ptr [rbp - 0x98]
    r9 = v4456;

    // 0x141aa53c1: sub r9, rdi
    r9 = t135;

    // 0x141aa53c4: mov rax, rdx
    rax = v5651;

    // 0x141aa53c7: or rax, r14
    rax = v5409;

    // 0x141aa53cd: or rsi, rax
    rsi = v5959;

    // 0x141aa53d4: add r9, rdi
    r9 = v5910;

    // 0x141aa53d7: mov rbx, r9
    rbx = v5979;

    // 0x141aa53da: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4296;

    // 0x141aa53e1: or r9, qword ptr [rbp - 0xb0]
    r9 = t136;

    // 0x141aa53e8: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4469;

    // 0x141aa53ef: mov r13, qword ptr [rbp - 0x78]
    r13 = v5586;

    // 0x141aa53f3: sub r10, r13
    r10 = v5998;

    // 0x141aa53f6: mov dil, byte ptr [rbp - 3]
    rdi = t137;

    // 0x141aa53fa: or r8b, dil
    r8 = t132;

    // 0x141aa53fd: or r9, qword ptr [rbp - 0xb8]
    r9 = t138;

    // 0x141aa540d: setne bl
    rbx = t139;

    // 0x141aa5410: mov r9, qword ptr [rbp - 0x20]
    r9 = v5062;

    // 0x141aa5414: or r9, qword ptr [rbp - 0x10]
    r9 = v5030;

    // 0x141aa5418: or bl, dil
    rbx = t139;

    // 0x141aa541b: and bl, r8b
    rbx = t140;

    // 0x141aa541e: movzx edi, bl
    rdi = t141;

    // 0x141aa5421: or rdi, rdx
    rdi = v6075;

    // 0x141aa5424: or r14, r9
    r14 = v6052;

    // 0x141aa5427: mov rbx, r9
    rbx = v6052;

    // 0x141aa542a: or rdi, r14
    rdi = t142;

    // 0x141aa542d: mov rdx, r10
    rdx = v6002;

    // 0x141aa5430: imul rdx, rdi
    rdx = t143;

    // 0x141aa5434: add rdx, r13
    rdx = v6102;

    // 0x141aa543c: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4482;

    // 0x141aa5443: mov rdx, r8
    rdx = v6125;

    // 0x141aa5446: mov r9, qword ptr [rbp - 0x40]
    r9 = v5620;

    // 0x141aa544a: sub rdx, r9
    rdx = v6127;

    // 0x141aa544d: imul rdx, rdi
    rdx = t144;

    // 0x141aa5451: add rdx, r9
    rdx = v6139;

    // 0x141aa5459: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5569;

    // 0x141aa545d: sub r15, rdx
    r15 = v5836;

    // 0x141aa5460: imul r15, rdi
    r15 = t145;

    // 0x141aa5464: add r15, rdx
    r15 = v6172;

    // 0x141aa546f: mov edx, r8d
    rdx = t146;

    // 0x141aa5472: mov r8, qword ptr [rbp - 0x90]
    r8 = v4495;

    // 0x141aa5479: sub r8, rdx
    r8 = t147;

    // 0x141aa547c: imul r8, rdi
    r8 = t148;

    // 0x141aa5480: add r8, rdx
    r8 = t149;

    // 0x141aa548b: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4497;

    // 0x141aa5492: mov r8, qword ptr [rbp - 0x50]
    r8 = v5603;

    // 0x141aa5496: sub rdx, r8
    rdx = v6231;

    // 0x141aa5499: imul rdx, rdi
    rdx = t150;

    // 0x141aa549d: add rdx, r8
    rdx = v6243;

    // 0x141aa54a8: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4510;

    // 0x141aa54af: mov r8, qword ptr [rbp - 0x68]
    r8 = v4575;

    // 0x141aa54b3: sub r8, rdx
    r8 = t151;

    // 0x141aa54ba: add r8, rdx
    r8 = v6266;

    // 0x141aa54c5: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4523;

    // 0x141aa54cc: mov r8, qword ptr [rbp - 0x58]
    r8 = v5535;

    // 0x141aa54d0: sub rdx, r8
    rdx = v6301;

    // 0x141aa54d3: imul rdx, rdi
    rdx = t152;

    // 0x141aa54d7: add rdx, r8
    rdx = v6313;

    // 0x141aa54e2: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4536;

    // 0x141aa54e9: mov r8, qword ptr [rbp - 0x18]
    r8 = v5518;

    // 0x141aa54ed: sub rdx, r8
    rdx = v6336;

    // 0x141aa54f0: imul rdx, rdi
    rdx = t153;

    // 0x141aa54f4: add rdx, r8
    rdx = v6348;

    // 0x141aa54ff: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4562;

    // 0x141aa5506: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4549;

    // 0x141aa550d: sub rdx, r8
    rdx = t154;

    // 0x141aa5514: add rdx, r8
    rdx = v6373;

    // 0x141aa5517: mov rsi, rdx
    rsi = v6387;

    // 0x141aa551a: mov rdx, r8
    rdx = v6373;

    // 0x141aa551d: mov r8, qword ptr [rbp - 0x60]
    r8 = v5552;

    // 0x141aa5521: sub rdx, r8
    rdx = v6397;

    // 0x141aa5524: imul rdx, rdi
    rdx = t155;

    // 0x141aa5528: add rdx, r8
    rdx = v6409;

    // 0x141aa553b: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4344;

    // 0x141aa5542: mov r9, qword ptr [rbp - 0x28]
    r9 = v4608;

    // 0x141aa5546: or rdi, r9
    rdi = t156;

    // 0x141aa5549: imul r11, rdi
    r11 = t157;

    // 0x141aa5557: add rdx, r11
    rdx = t158;

    // 0x141aa5570: mov r8, qword ptr [rbp - 0x100]
    r8 = v4443;

    // 0x141aa557a: sub rdx, qword ptr [rbp - 0xf8]
    rdx = t159;

    // 0x141aa558b: add rsi, rdx
    rsi = t160;

    // 0x141aa5598: add rdx, qword ptr [rbp - 0x30]
    rdx = t161;

    // 0x141aa559c: imul rsi, rdi
    rsi = t162;

    // 0x141aa55a0: add rdx, rsi
    rdx = t163;

    // 0x141aa55b5: add rsi, qword ptr [rbp - 0x38]
    rsi = t164;

    // 0x141aa55b9: imul rsi, r9
    rsi = t165;

    // 0x141aa55bd: mov r9, qword ptr [rbp - 0x128]
    r9 = v3023;

    // 0x141aa55d4: add r8, rsi
    r8 = t166;

    // 0x141aa55e9: imul rsi, rdi
    rsi = t167;

    // 0x141aa55fe: imul r8, rdi
    r8 = t168;

    // 0x141aa560c: add rdi, r8
    rdi = t169;

    // 0x141aa560f: imul rdi, rbx
    rdi = v6624;

    // 0x141aa5613: sub r8, rdi
    r8 = t170;

    // 0x141aa5616: mov r10, r8
    r10 = v6636;

    // 0x141aa5623: add r8, r10
    r8 = t171;

    // 0x141aa562a: add rsi, r9
    rsi = t172;

    // 0x141aa562d: add rsi, rdi
    rsi = t173;

    // 0x141aa5630: add rsi, r8
    rsi = v6668;

    // 0x141aa5633: add rsi, rcx
    rsi = t174;

    // 0x141aa5636: lea rax, [rdx + rsi]
    rax = t175;

    // 0x141aa563a: add rax, 0x6a0f2
    rax = t176;

    // 0x141aa5647: pop rbp
    rbp = v2057;

    // 0x14039ba79: mov rsp, r12
    rsp = v2673;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5987;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6106;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6143;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6176;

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
    rax = v6212;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6247;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6282;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6317;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6352;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6413;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6395;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v6728;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v6728;

    // 0x140016112: imul r9, r8
    r9 = t177;

    // 0x140016116: mov r10, r9
    r10 = v6844;

    // 0x140016119: shr r10, 0x20
    r10 = t178;

    // 0x14001611d: mov rcx, r9
    rcx = v6844;

    // 0x140016120: shr rcx, 0x3c
    rcx = t179;

    // 0x140016124: shr r10, cl
    r10 = t180;

    // 0x140016127: xor r10, r9
    r10 = t181;

    // 0x14001612a: imul r10, r8
    r10 = t182;

    // 0x14001612e: xor r10, rax
    r10 = t183;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t184;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t185;

    // 0x140016155: xor rcx, rax
    rcx = t186;

    // 0x140016158: xor rcx, rdx
    rcx = t187;

    // 0x140016165: imul rax, r10
    rax = t188;

    // 0x140016170: sub rdx, rax
    rdx = t189;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t190;
    *(uint8_t*)0x7fff001fee4e = t191;
    *(uint8_t*)0x7fff001fee4d = t192;
    *(uint8_t*)0x7fff001fee4c = t193;
    *(uint8_t*)0x7fff001fee4b = t194;
    *(uint8_t*)0x7fff001fee4a = t195;
    *(uint8_t*)0x7fff001fee49 = t196;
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
    *(uint8_t*)0x7fff001fee77 = t197;
    *(uint8_t*)0x7fff001fee76 = t198;
    *(uint8_t*)0x7fff001fee75 = t199;
    *(uint8_t*)0x7fff001fee74 = t200;
    *(uint8_t*)0x7fff001fee73 = t201;
    *(uint8_t*)0x7fff001fee72 = t202;
    *(uint8_t*)0x7fff001fee71 = t203;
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
    *(uint8_t*)0x7fff001fee97 = t204;
    *(uint8_t*)0x7fff001fee96 = t205;
    *(uint8_t*)0x7fff001fee95 = t206;
    *(uint8_t*)0x7fff001fee94 = t207;
    *(uint8_t*)0x7fff001fee93 = t208;
    *(uint8_t*)0x7fff001fee92 = t209;
    *(uint8_t*)0x7fff001fee91 = t210;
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
    *(uint8_t*)0x7fff001feecf = t211;
    *(uint8_t*)0x7fff001feece = t212;
    *(uint8_t*)0x7fff001feecd = t213;
    *(uint8_t*)0x7fff001feecc = t214;
    *(uint8_t*)0x7fff001feecb = t215;
    *(uint8_t*)0x7fff001feeca = t216;
    *(uint8_t*)0x7fff001feec9 = t217;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t218;
    *(uint8_t*)0x7fff001fee26 = t219;
    *(uint8_t*)0x7fff001fee25 = t220;
    *(uint8_t*)0x7fff001fee24 = t221;
    *(uint8_t*)0x7fff001fee23 = t222;
    *(uint8_t*)0x7fff001fee22 = t223;
    *(uint8_t*)0x7fff001fee21 = t224;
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
    *(uint8_t*)0x7fff001fef2f = t225;
    *(uint8_t*)0x7fff001fef2e = t226;
    *(uint8_t*)0x7fff001fef2d = t227;
    *(uint8_t*)0x7fff001fef2c = t228;
    *(uint8_t*)0x7fff001fef2b = t229;
    *(uint8_t*)0x7fff001fef2a = t230;
    *(uint8_t*)0x7fff001fef29 = t231;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t232;
    *(uint8_t*)0x7fff001fef3e = t233;
    *(uint8_t*)0x7fff001fef3d = t234;
    *(uint8_t*)0x7fff001fef3c = t235;
    *(uint8_t*)0x7fff001fef3b = t236;
    *(uint8_t*)0x7fff001fef3a = t237;
    *(uint8_t*)0x7fff001fef39 = t238;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t239;
    *(uint8_t*)0x7fff001fef46 = t240;
    *(uint8_t*)0x7fff001fef45 = t241;
    *(uint8_t*)0x7fff001fef44 = t242;
    *(uint8_t*)0x7fff001fef43 = t243;
    *(uint8_t*)0x7fff001fef42 = t244;
    *(uint8_t*)0x7fff001fef41 = t245;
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
    *(uint8_t*)0x7fff001fef67 = t246;
    *(uint8_t*)0x7fff001fef66 = t247;
    *(uint8_t*)0x7fff001fef65 = t248;
    *(uint8_t*)0x7fff001fef64 = t249;
    *(uint8_t*)0x7fff001fef63 = t250;
    *(uint8_t*)0x7fff001fef62 = t251;
    *(uint8_t*)0x7fff001fef61 = t252;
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
    *(uint8_t*)0x7fff001fef97 = t253;
    *(uint8_t*)0x7fff001fef96 = t254;
    *(uint8_t*)0x7fff001fef95 = t255;
    *(uint8_t*)0x7fff001fef94 = t256;
    *(uint8_t*)0x7fff001fef93 = t257;
    *(uint8_t*)0x7fff001fef92 = t258;
    *(uint8_t*)0x7fff001fef91 = t259;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t260;
    *(uint8_t*)0x7fff001fef9e = t261;
    *(uint8_t*)0x7fff001fef9d = t262;
    *(uint8_t*)0x7fff001fef9c = t263;
    *(uint8_t*)0x7fff001fef9b = t264;
    *(uint8_t*)0x7fff001fef9a = t265;
    *(uint8_t*)0x7fff001fef99 = t266;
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
    *(uint8_t*)0x7fff001fefb7 = t267;
    *(uint8_t*)0x7fff001fefb6 = t268;
    *(uint8_t*)0x7fff001fefb5 = t269;
    *(uint8_t*)0x7fff001fefb4 = t270;
    *(uint8_t*)0x7fff001fefb3 = t271;
    *(uint8_t*)0x7fff001fefb2 = t272;
    *(uint8_t*)0x7fff001fefb1 = t273;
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

    // 0x14043cba8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140146180: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14014618e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1401461a3: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141aa4928: push rbp
    *(uint8_t*)0x7fff001fee37 = t246;
    *(uint8_t*)0x7fff001fee36 = t247;
    *(uint8_t*)0x7fff001fee35 = t248;
    *(uint8_t*)0x7fff001fee34 = t249;
    *(uint8_t*)0x7fff001fee33 = t250;
    *(uint8_t*)0x7fff001fee32 = t251;
    *(uint8_t*)0x7fff001fee31 = t252;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141aa494d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x65752a616fbed389;

    // 0x141aa4953: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141aa4962: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x65752a616fbed38a;

    // 0x141aa496b: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2842;

    // 0x141aa49a7: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xfab5b24b117da3f;

    // 0x141aa49aa: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x141aa49bb: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xfab5b24b117da40;

    // 0x141aa49e6: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2931;

    // 0x141aa49f9: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xf95f9753b9d8d63e;

    // 0x141aa4a03: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3008;

    // 0x141aa4a0f: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v3023;

    // 0x141aa4a57: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3094;

    // 0x141aa4a8e: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3171;

    // 0x141aa4abc: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3231;

    // 0x141aa4aea: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3291;

    // 0x141aa4b18: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3351;

    // 0x141aa4b46: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3411;

    // 0x141aa4b74: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0xf3;
    *(uint8_t*)0x7fff001fed1e = 0xae;
    *(uint8_t*)0x7fff001fed1d = 0x8b;
    *(uint8_t*)0x7fff001fed1c = 0xef;
    *(uint8_t*)0x7fff001fed1b = 0x7;
    *(uint8_t*)0x7fff001fed1a = 0xa7;
    *(uint8_t*)0x7fff001fed19 = 0x75;
    *(uint64_t*)0x7fff001fed18 = v3471;

    // 0x141aa4ba5: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x65;
    *(uint8_t*)0x7fff001fed26 = 0x54;
    *(uint8_t*)0x7fff001fed25 = 0x6;
    *(uint8_t*)0x7fff001fed24 = 0xba;
    *(uint8_t*)0x7fff001fed23 = 0xda;
    *(uint8_t*)0x7fff001fed22 = 0xdd;
    *(uint8_t*)0x7fff001fed21 = 0xd;
    *(uint64_t*)0x7fff001fed20 = v3531;

    // 0x141aa4c06: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x13;
    *(uint8_t*)0x7fff001fed16 = 0x42;
    *(uint8_t*)0x7fff001fed15 = 0x80;
    *(uint8_t*)0x7fff001fed14 = 0x60;
    *(uint8_t*)0x7fff001fed13 = 0xb;
    *(uint8_t*)0x7fff001fed12 = 0xe;
    *(uint8_t*)0x7fff001fed11 = 0xc7;
    *(uint64_t*)0x7fff001fed10 = v3635;

    // 0x141aa4cd2: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3869;

    // 0x141aa4cdd: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3896;

    // 0x141aa4d25: cmp r11, rcx
    *(bytes<0>*)<sym> = t274;

    // 0x141aa4d51: and r14d, ebx
    *(bytes<0>*)<sym> = t275;

    // 0x141aa4dc0: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t276;
    *(uint8_t*)0x7fff001fed7e = t277;
    *(uint8_t*)0x7fff001fed7d = t278;
    *(uint8_t*)0x7fff001fed7c = t279;
    *(uint8_t*)0x7fff001fed7b = t280;
    *(uint8_t*)0x7fff001fed7a = t281;
    *(uint8_t*)0x7fff001fed79 = t282;
    *(uint64_t*)0x7fff001fed78 = v4167;

    // 0x141aa4dde: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t283;
    *(uint8_t*)0x7fff001fedae = t284;
    *(uint8_t*)0x7fff001fedad = t285;
    *(uint8_t*)0x7fff001fedac = t286;
    *(uint8_t*)0x7fff001fedab = t287;
    *(uint8_t*)0x7fff001fedaa = t288;
    *(uint8_t*)0x7fff001feda9 = t289;
    *(uint64_t*)0x7fff001feda8 = v3597;

    // 0x141aa4e0d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t290;
    *(uint8_t*)0x7fff001fed86 = t291;
    *(uint8_t*)0x7fff001fed85 = t292;
    *(uint8_t*)0x7fff001fed84 = t293;
    *(uint8_t*)0x7fff001fed83 = t294;
    *(uint8_t*)0x7fff001fed82 = t295;
    *(uint8_t*)0x7fff001fed81 = t296;
    *(uint64_t*)0x7fff001fed80 = v4256;

    // 0x141aa4e2e: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t297;
    *(uint8_t*)0x7fff001fed8e = t298;
    *(uint8_t*)0x7fff001fed8d = t299;
    *(uint8_t*)0x7fff001fed8c = t300;
    *(uint8_t*)0x7fff001fed8b = t301;
    *(uint8_t*)0x7fff001fed8a = t302;
    *(uint8_t*)0x7fff001fed89 = t303;
    *(uint64_t*)0x7fff001fed88 = v4296;

    // 0x141aa4e35: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x71;
    *(uint8_t*)0x7fff001fedc6 = 0x21;
    *(uint8_t*)0x7fff001fedc5 = 0xad;
    *(uint8_t*)0x7fff001fedc4 = 0xa6;
    *(uint8_t*)0x7fff001fedc3 = 0x10;
    *(uint8_t*)0x7fff001fedc2 = 0xd8;
    *(uint8_t*)0x7fff001fedc1 = 0x7b;
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x141aa4e3f: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x22;

    // 0x141aa4e4b: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4344;

    // 0x141aa4e9e: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x5f;
    *(uint8_t*)0x7fff001fed36 = 0x92;
    *(uint8_t*)0x7fff001fed35 = 0x3b;
    *(uint8_t*)0x7fff001fed34 = 0x10;
    *(uint8_t*)0x7fff001fed33 = 0x2a;
    *(uint8_t*)0x7fff001fed32 = 0x5c;
    *(uint8_t*)0x7fff001fed31 = 0xfe;
    *(uint64_t*)0x7fff001fed30 = v4443;

    // 0x141aa4eaa: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t304;
    *(uint8_t*)0x7fff001fed9e = t305;
    *(uint8_t*)0x7fff001fed9d = t306;
    *(uint8_t*)0x7fff001fed9c = t307;
    *(uint8_t*)0x7fff001fed9b = t308;
    *(uint8_t*)0x7fff001fed9a = t309;
    *(uint8_t*)0x7fff001fed99 = t310;
    *(uint64_t*)0x7fff001fed98 = v4456;

    // 0x141aa4eb6: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v4469;

    // 0x141aa4ec2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t311;
    *(uint8_t*)0x7fff001fed76 = t312;
    *(uint8_t*)0x7fff001fed75 = t313;
    *(uint8_t*)0x7fff001fed74 = t314;
    *(uint8_t*)0x7fff001fed73 = t315;
    *(uint8_t*)0x7fff001fed72 = t316;
    *(uint8_t*)0x7fff001fed71 = t317;
    *(uint64_t*)0x7fff001fed70 = v4482;

    // 0x141aa4ed9: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t318;
    *(uint8_t*)0x7fff001fed6e = t319;
    *(uint8_t*)0x7fff001fed6d = t320;
    *(uint8_t*)0x7fff001fed6c = t321;
    *(uint8_t*)0x7fff001fed6b = t322;
    *(uint8_t*)0x7fff001fed6a = t323;
    *(uint8_t*)0x7fff001fed69 = t324;
    *(uint64_t*)0x7fff001fed68 = v4497;

    // 0x141aa4ee8: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t325;
    *(uint8_t*)0x7fff001fed66 = t326;
    *(uint8_t*)0x7fff001fed65 = t327;
    *(uint8_t*)0x7fff001fed64 = t328;
    *(uint8_t*)0x7fff001fed63 = t329;
    *(uint8_t*)0x7fff001fed62 = t330;
    *(uint8_t*)0x7fff001fed61 = t331;
    *(uint64_t*)0x7fff001fed60 = v4510;

    // 0x141aa4ef7: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t332;
    *(uint8_t*)0x7fff001fed5e = t333;
    *(uint8_t*)0x7fff001fed5d = t334;
    *(uint8_t*)0x7fff001fed5c = t335;
    *(uint8_t*)0x7fff001fed5b = t336;
    *(uint8_t*)0x7fff001fed5a = t337;
    *(uint8_t*)0x7fff001fed59 = t338;
    *(uint64_t*)0x7fff001fed58 = v4523;

    // 0x141aa4f06: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t339;
    *(uint8_t*)0x7fff001fed56 = t340;
    *(uint8_t*)0x7fff001fed55 = t341;
    *(uint8_t*)0x7fff001fed54 = t342;
    *(uint8_t*)0x7fff001fed53 = t343;
    *(uint8_t*)0x7fff001fed52 = t344;
    *(uint8_t*)0x7fff001fed51 = t345;
    *(uint64_t*)0x7fff001fed50 = v4536;

    // 0x141aa4f15: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t346;
    *(uint8_t*)0x7fff001fed46 = t347;
    *(uint8_t*)0x7fff001fed45 = t348;
    *(uint8_t*)0x7fff001fed44 = t349;
    *(uint8_t*)0x7fff001fed43 = t350;
    *(uint8_t*)0x7fff001fed42 = t351;
    *(uint8_t*)0x7fff001fed41 = t352;
    *(uint64_t*)0x7fff001fed40 = v4549;

    // 0x141aa4f24: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t353;
    *(uint8_t*)0x7fff001fed4e = t354;
    *(uint8_t*)0x7fff001fed4d = t355;
    *(uint8_t*)0x7fff001fed4c = t356;
    *(uint8_t*)0x7fff001fed4b = t357;
    *(uint8_t*)0x7fff001fed4a = t358;
    *(uint8_t*)0x7fff001fed49 = t359;
    *(uint64_t*)0x7fff001fed48 = v4562;

    // 0x141aa4f33: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xde;
    *(uint8_t*)0x7fff001fedce = 0xd4;
    *(uint8_t*)0x7fff001fedcd = 0x3a;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0xe1;
    *(uint8_t*)0x7fff001fedca = 0x9;
    *(uint8_t*)0x7fff001fedc9 = 0x18;
    *(uint64_t*)0x7fff001fedc8 = v4575;

    // 0x141aa4f43: mov qword ptr [r13 + r15], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v4588;

    // 0x141aa4f4b: and ecx, edx
    *(bytes<0>*)<sym> = t360;

    // 0x141aa4f4d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t361;
    *(uint8_t*)0x7fff001fee0e = t362;
    *(uint8_t*)0x7fff001fee0d = t363;
    *(uint8_t*)0x7fff001fee0c = t364;
    *(uint8_t*)0x7fff001fee0b = t365;
    *(uint8_t*)0x7fff001fee0a = t366;
    *(uint8_t*)0x7fff001fee09 = t367;
    *(uint64_t*)0x7fff001fee08 = v4608;

    // 0x141aa4f5b: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t368;
    *(uint8_t*)0x7fff001fedfe = t369;
    *(uint8_t*)0x7fff001fedfd = t370;
    *(uint8_t*)0x7fff001fedfc = t371;
    *(uint8_t*)0x7fff001fedfb = t372;
    *(uint8_t*)0x7fff001fedfa = t373;
    *(uint8_t*)0x7fff001fedf9 = t374;
    *(uint64_t*)0x7fff001fedf8 = v4637;

    // 0x141aa4f5f: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t375;
    *(uint8_t*)0x7fff001fed3e = t376;
    *(uint8_t*)0x7fff001fed3d = t377;
    *(uint8_t*)0x7fff001fed3c = t378;
    *(uint8_t*)0x7fff001fed3b = t379;
    *(uint8_t*)0x7fff001fed3a = t380;
    *(uint8_t*)0x7fff001fed39 = t381;
    *(uint64_t*)0x7fff001fed38 = v4052;

    // 0x141aa4f6a: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t382;
    *(uint8_t*)0x7fff001fee06 = t383;
    *(uint8_t*)0x7fff001fee05 = t384;
    *(uint8_t*)0x7fff001fee04 = t385;
    *(uint8_t*)0x7fff001fee03 = t386;
    *(uint8_t*)0x7fff001fee02 = t387;
    *(uint8_t*)0x7fff001fee01 = t388;
    *(uint64_t*)0x7fff001fee00 = v4666;

    // 0x141aa5048: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4495;

    // 0x141aa509c: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5030;

    // 0x141aa50af: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141aa50b8: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5062;

    // 0x141aa50ee: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t389;
    *(uint8_t*)0x7fff001fedb6 = t390;
    *(uint8_t*)0x7fff001fedb5 = t391;
    *(uint8_t*)0x7fff001fedb4 = t392;
    *(uint8_t*)0x7fff001fedb3 = t393;
    *(uint8_t*)0x7fff001fedb2 = t394;
    *(uint8_t*)0x7fff001fedb1 = t395;
    *(uint64_t*)0x7fff001fedb0 = v5043;

    // 0x141aa521f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5252371d052b4942;

    // 0x141aa5234: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5518;

    // 0x141aa524a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5535;

    // 0x141aa5260: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5552;

    // 0x141aa5276: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5569;

    // 0x141aa528c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5586;

    // 0x141aa52a5: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5603;

    // 0x141aa52be: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5620;

    // 0x141aa5384: and r10d, 0x9d6e043
    *(bytes<0>*)<sym> = t396;

    // 0x141aa538b: cmp r8, r9
    *(bytes<0>*)<sym> = t397;

    // 0x141aa538e: adc edi, 0
    *(bytes<0>*)<sym> = t398;

    // 0x141aa5394: cmp r8, rax
    *(bytes<0>*)<sym> = t399;

    // 0x141aa5397: sbb edi, r10d
    *(bytes<0>*)<sym> = t400;

    // 0x141aa539a: add edi, 0xceb7021
    *(bytes<0>*)<sym> = t401;

    // 0x141aa53b8: mov ebx, eax
    *(bytes<0>*)<sym> = t402;

    // 0x141aa5404: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t403;
    *(uint8_t*)0x7fff001fee46 = t404;
    *(uint8_t*)0x7fff001fee45 = t405;
    *(uint8_t*)0x7fff001fee44 = t406;
    *(uint8_t*)0x7fff001fee43 = t407;
    *(uint8_t*)0x7fff001fee42 = t408;
    *(uint8_t*)0x7fff001fee41 = t409;
    *(uint64_t*)0x7fff001fee40 = v5760;

    // 0x141aa5408: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t410;
    *(uint8_t*)0x7fff001fee4e = t411;
    *(uint8_t*)0x7fff001fee4d = t412;
    *(uint8_t*)0x7fff001fee4c = t413;
    *(uint8_t*)0x7fff001fee4b = t414;
    *(uint8_t*)0x7fff001fee4a = t415;
    *(uint8_t*)0x7fff001fee49 = t416;
    *(uint64_t*)0x7fff001fee48 = v5987;

    // 0x141aa541e: movzx edi, bl
    *(bytes<0>*)<sym> = t417;
    *(bytes<0>*)<sym> = t418;

    // 0x141aa5437: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t419;
    *(uint8_t*)0x7fff001fee8e = t420;
    *(uint8_t*)0x7fff001fee8d = t421;
    *(uint8_t*)0x7fff001fee8c = t422;
    *(uint8_t*)0x7fff001fee8b = t423;
    *(uint8_t*)0x7fff001fee8a = t424;
    *(uint8_t*)0x7fff001fee89 = t425;
    *(uint64_t*)0x7fff001fee88 = v6106;

    // 0x141aa5454: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t426;
    *(uint8_t*)0x7fff001fee96 = t427;
    *(uint8_t*)0x7fff001fee95 = t428;
    *(uint8_t*)0x7fff001fee94 = t429;
    *(uint8_t*)0x7fff001fee93 = t430;
    *(uint8_t*)0x7fff001fee92 = t431;
    *(uint8_t*)0x7fff001fee91 = t432;
    *(uint64_t*)0x7fff001fee90 = v6143;

    // 0x141aa5467: mov qword ptr [r12 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t433;
    *(uint8_t*)0x7fff001feece = t434;
    *(uint8_t*)0x7fff001feecd = t435;
    *(uint8_t*)0x7fff001feecc = t436;
    *(uint8_t*)0x7fff001feecb = t437;
    *(uint8_t*)0x7fff001feeca = t438;
    *(uint8_t*)0x7fff001feec9 = t439;
    *(uint64_t*)0x7fff001feec8 = v6176;

    // 0x141aa546f: mov edx, r8d
    *(bytes<0>*)<sym> = t440;

    // 0x141aa5483: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t441;
    *(uint8_t*)0x7fff001fef36 = t442;
    *(uint8_t*)0x7fff001fef35 = t443;
    *(uint8_t*)0x7fff001fef34 = t444;
    *(uint8_t*)0x7fff001fef33 = t445;
    *(uint8_t*)0x7fff001fef32 = t446;
    *(uint8_t*)0x7fff001fef31 = t447;
    *(uint64_t*)0x7fff001fef30 = v6212;

    // 0x141aa54a0: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t448;
    *(uint8_t*)0x7fff001fef3e = t449;
    *(uint8_t*)0x7fff001fef3d = t450;
    *(uint8_t*)0x7fff001fef3c = t451;
    *(uint8_t*)0x7fff001fef3b = t452;
    *(uint8_t*)0x7fff001fef3a = t453;
    *(uint8_t*)0x7fff001fef39 = t454;
    *(uint64_t*)0x7fff001fef38 = v6247;

    // 0x141aa54bd: mov qword ptr [r12 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t455;
    *(uint8_t*)0x7fff001fef46 = t456;
    *(uint8_t*)0x7fff001fef45 = t457;
    *(uint8_t*)0x7fff001fef44 = t458;
    *(uint8_t*)0x7fff001fef43 = t459;
    *(uint8_t*)0x7fff001fef42 = t460;
    *(uint8_t*)0x7fff001fef41 = t461;
    *(uint64_t*)0x7fff001fef40 = v6282;

    // 0x141aa54da: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t462;
    *(uint8_t*)0x7fff001fef66 = t463;
    *(uint8_t*)0x7fff001fef65 = t464;
    *(uint8_t*)0x7fff001fef64 = t465;
    *(uint8_t*)0x7fff001fef63 = t466;
    *(uint8_t*)0x7fff001fef62 = t467;
    *(uint8_t*)0x7fff001fef61 = t468;
    *(uint64_t*)0x7fff001fef60 = v6317;

    // 0x141aa54f7: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t469;
    *(uint8_t*)0x7fff001fef96 = t470;
    *(uint8_t*)0x7fff001fef95 = t471;
    *(uint8_t*)0x7fff001fef94 = t472;
    *(uint8_t*)0x7fff001fef93 = t473;
    *(uint8_t*)0x7fff001fef92 = t474;
    *(uint8_t*)0x7fff001fef91 = t475;
    *(uint64_t*)0x7fff001fef90 = v6352;

    // 0x141aa552b: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t476;
    *(uint8_t*)0x7fff001fef9e = t477;
    *(uint8_t*)0x7fff001fef9d = t478;
    *(uint8_t*)0x7fff001fef9c = t479;
    *(uint8_t*)0x7fff001fef9b = t480;
    *(uint8_t*)0x7fff001fef9a = t481;
    *(uint8_t*)0x7fff001fef99 = t482;
    *(uint64_t*)0x7fff001fef98 = v6413;

    // 0x141aa5533: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t483;
    *(uint8_t*)0x7fff001fefb6 = t484;
    *(uint8_t*)0x7fff001fefb5 = t485;
    *(uint8_t*)0x7fff001fefb4 = t486;
    *(uint8_t*)0x7fff001fefb3 = t487;
    *(uint8_t*)0x7fff001fefb2 = t488;
    *(uint8_t*)0x7fff001fefb1 = t489;
    *(uint64_t*)0x7fff001fefb0 = v6395;

    // 0x141aa555a: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t490;
    *(uint8_t*)0x7fff001fefde = t491;
    *(uint8_t*)0x7fff001fefdd = t492;
    *(uint8_t*)0x7fff001fefdc = t493;
    *(uint8_t*)0x7fff001fefdb = t494;
    *(uint8_t*)0x7fff001fefda = t495;
    *(uint8_t*)0x7fff001fefd9 = t496;
    *(uint64_t*)0x7fff001fefd8 = v6460;

    // 0x141aa55a3: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t497;
    *(uint8_t*)0x7fff001fefe6 = t498;
    *(uint8_t*)0x7fff001fefe5 = t499;
    *(uint8_t*)0x7fff001fefe4 = t500;
    *(uint8_t*)0x7fff001fefe3 = t501;
    *(uint8_t*)0x7fff001fefe2 = t502;
    *(uint8_t*)0x7fff001fefe1 = t503;
    *(uint64_t*)0x7fff001fefe0 = v6530;

    // 0x141aa55d7: mov qword ptr [r12 + 0x1a8], r8
    *(uint8_t*)0x7fff001fefef = t504;
    *(uint8_t*)0x7fff001fefee = t505;
    *(uint8_t*)0x7fff001fefed = t506;
    *(uint8_t*)0x7fff001fefec = t507;
    *(uint8_t*)0x7fff001fefeb = t508;
    *(uint8_t*)0x7fff001fefea = t509;
    *(uint8_t*)0x7fff001fefe9 = t510;
    *(uint64_t*)0x7fff001fefe8 = v6583;

    // 0x14039ba7c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xba;
    *(uint64_t*)0x7fff001fee38 = 0x14039ba81;

    // 0x14039ba89: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xba;
    *(uint64_t*)0x7fff001feff8 = 0x14039ba8d;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t511;
    *(uint8_t*)0x7fff001feff6 = t512;
    *(uint8_t*)0x7fff001feff5 = t513;
    *(uint8_t*)0x7fff001feff4 = t514;
    *(uint8_t*)0x7fff001feff3 = t515;
    *(uint8_t*)0x7fff001feff2 = t516;
    *(uint8_t*)0x7fff001feff1 = t517;
    *(uint64_t*)0x7fff001feff0 = v6748;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t518;
    *(uint8_t*)0x7fff001fefee = t519;
    *(uint8_t*)0x7fff001fefed = t520;
    *(uint8_t*)0x7fff001fefec = t521;
    *(uint8_t*)0x7fff001fefeb = t522;
    *(uint8_t*)0x7fff001fefea = t523;
    *(uint8_t*)0x7fff001fefe9 = t524;
    *(uint64_t*)0x7fff001fefe8 = v6778;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x788e166be7431e10: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t525;
    *(uint8_t*)0x49acc8f2623457d0 = t525;

    // 0x788e166be7431e12: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t526;
    *(uint8_t*)0x49acc8f2623457d0 = t526;

    // 0x788e166be7431e14: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t527;
    *(uint8_t*)0x49acc8f2623457d0 = t527;

    // 0x788e166be7431e16: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t528;
    *(uint8_t*)0x49acc8f2623457d0 = t528;

    // 0x788e166be7431e18: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t529;
    *(uint8_t*)0x49acc8f2623457d0 = t529;

    // 0x788e166be7431e1a: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t530;
    *(uint8_t*)0x49acc8f2623457d0 = t530;

    // 0x788e166be7431e1c: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t531;
    *(uint8_t*)0x49acc8f2623457d0 = t531;

    // 0x788e166be7431e1e: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t532;
    *(uint8_t*)0x49acc8f2623457d0 = t532;

    // 0x788e166be7431e20: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t533;
    *(uint8_t*)0x49acc8f2623457d0 = t533;

    // 0x788e166be7431e22: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t534;
    *(uint8_t*)0x49acc8f2623457d0 = t534;

    // 0x788e166be7431e24: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t535;
    *(uint8_t*)0x49acc8f2623457d0 = t535;

    // 0x788e166be7431e26: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t536;
    *(uint8_t*)0x49acc8f2623457d0 = t536;

    // 0x788e166be7431e28: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t537;
    *(uint8_t*)0x49acc8f2623457d0 = t537;

    // 0x788e166be7431e2a: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t538;
    *(uint8_t*)0x49acc8f2623457d0 = t538;

    // 0x788e166be7431e2c: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t539;
    *(uint8_t*)0x49acc8f2623457d0 = t539;

    // 0x788e166be7431e2e: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t540;
    *(uint8_t*)0x49acc8f2623457d0 = t540;

    // 0x788e166be7431e30: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t541;
    *(uint8_t*)0x49acc8f2623457d0 = t541;

    // 0x788e166be7431e32: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t542;
    *(uint8_t*)0x49acc8f2623457d0 = t542;

    // 0x788e166be7431e34: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t543;
    *(uint8_t*)0x49acc8f2623457d0 = t543;

    // 0x788e166be7431e36: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t544;
    *(uint8_t*)0x49acc8f2623457d0 = t544;

    // 0x788e166be7431e38: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t545;
    *(uint8_t*)0x49acc8f2623457d0 = t545;

    // 0x788e166be7431e3a: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t546;
    *(uint8_t*)0x49acc8f2623457d0 = t546;

    // 0x788e166be7431e3c: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t547;
    *(uint8_t*)0x49acc8f2623457d0 = t547;

    // 0x788e166be7431e3e: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t548;
    *(uint8_t*)0x49acc8f2623457d0 = t548;

    // 0x788e166be7431e40: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t549;
    *(uint8_t*)0x49acc8f2623457d0 = t549;

    // 0x788e166be7431e42: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t550;
    *(uint8_t*)0x49acc8f2623457d0 = t550;

    // 0x788e166be7431e44: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t551;
    *(uint8_t*)0x49acc8f2623457d0 = t551;

    // 0x788e166be7431e46: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t552;
    *(uint8_t*)0x49acc8f2623457d0 = t552;

    // 0x788e166be7431e48: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t553;
    *(uint8_t*)0x49acc8f2623457d0 = t553;

    // 0x788e166be7431e4a: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t554;
    *(uint8_t*)0x49acc8f2623457d0 = t554;

    // 0x788e166be7431e4c: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t555;
    *(uint8_t*)0x49acc8f2623457d0 = t555;

    // 0x788e166be7431e4e: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t556;
    *(uint8_t*)0x49acc8f2623457d0 = t556;

    // 0x788e166be7431e50: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t557;
    *(uint8_t*)0x49acc8f2623457d0 = t557;

    // 0x788e166be7431e52: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t558;
    *(uint8_t*)0x49acc8f2623457d0 = t558;

    // 0x788e166be7431e54: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t559;
    *(uint8_t*)0x49acc8f2623457d0 = t559;

    // 0x788e166be7431e56: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t560;
    *(uint8_t*)0x49acc8f2623457d0 = t560;

    // 0x788e166be7431e58: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t561;
    *(uint8_t*)0x49acc8f2623457d0 = t561;

    // 0x788e166be7431e5a: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t562;
    *(uint8_t*)0x49acc8f2623457d0 = t562;

    // 0x788e166be7431e5c: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t563;
    *(uint8_t*)0x49acc8f2623457d0 = t563;

    // 0x788e166be7431e5e: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t564;
    *(uint8_t*)0x49acc8f2623457d0 = t564;

    // 0x788e166be7431e60: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t565;
    *(uint8_t*)0x49acc8f2623457d0 = t565;

    // 0x788e166be7431e62: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t566;
    *(uint8_t*)0x49acc8f2623457d0 = t566;

    // 0x788e166be7431e64: add byte ptr [rax], al
    *(uint8_t*)0x49acc8f2623457d0 = t567;
    *(uint8_t*)0x49acc8f2623457d0 = t567;
```
