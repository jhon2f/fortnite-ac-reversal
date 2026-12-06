# Devirtualized pseudocode — chain driver_14041ac50

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041ac50` |
| seed | `0xf408676f4f119801` |
| insns_emulated | `3907` |
| expected_insns | `1213` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cef82` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1173 |
| raw mem_writes | 6585 |
| stmts after lifting | 2642 |
| constant-only writes before fold | 1351 |
| constant-only writes after fold  | 1351 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 727 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cef84
```

## CSE common sub-expressions

```
    t1 = (v2878 - v2794)
    t2 = (v2880 - v2811)
    t3 = (v2907 + v2899)
    t4 = (v2811 + v2794)
    t5 = (v3744 ^ v3742)
    t6 = (v3746 * v3742)
    t7 = (v3757 >> 0x3c)
    t8 = (v3766 >> 0x20)
    t9 = (v3768 >> (zext<64>(extract<7:0>(v3759)) & 0x3f))
   t10 = (v3775 ^ v3753)
   t11 = (v3782 * v3742)
   t12 = (v3795 ^ v3793)
   t13 = (v3797 * v3793)
   t14 = (v3808 >> 0x3c)
   t15 = (v3817 >> 0x20)
   t16 = (v3819 >> (zext<64>(extract<7:0>(v3810)) & 0x3f))
   t17 = (v3826 ^ v3804)
   t18 = (v3833 * v3793)
   t19 = (v3789 ^ v3840)
   t20 = (v3853 ^ v3851)
   t21 = (v3866 * v3851)
   t22 = (v3877 >> 0x3c)
   t23 = (v3886 >> 0x20)
   t24 = (v3888 >> (zext<64>(extract<7:0>(v3879)) & 0x3f))
   t25 = (v3902 ^ v3844)
   t26 = (v3895 ^ v3873)
   t27 = (v3911 * v3851)
   t28 = (v3918 ^ v3840)
   t29 = (v3929 ^ v3922)
   t30 = (v3931 | v3904)
   t31 = (v3740 ^ v3945)
   t32 = (v3947 * v3945)
   t33 = (v3958 >> 0x3c)
   t34 = (v3967 >> 0x20)
   t35 = (v3969 >> (zext<64>(extract<7:0>(v3960)) & 0x3f))
   t36 = (v3976 ^ v3954)
   t37 = (v3983 * v3945)
   t38 = (v3990 ^ v3840)
   t39 = (v4001 ^ v3994)
   t40 = (v4003 | v3938)
   t41 = concat(extract<63:8>(v3994), ((v4015 == 0) ? 0x1 : 0x0))
   t42 = (v4023 ^ v4021)
   t43 = (v4025 * v4021)
   t44 = (v4036 >> 0x3c)
   t45 = (v4045 >> 0x20)
   t46 = (v4047 >> (zext<64>(extract<7:0>(v4038)) & 0x3f))
   t47 = (v4054 ^ v4032)
   t48 = (v4070 ^ v4068)
   t49 = (v4072 * v4068)
   t50 = (v4083 >> 0x3c)
   t51 = (v4092 >> 0x20)
   t52 = (v4094 >> (zext<64>(extract<7:0>(v4085)) & 0x3f))
   t53 = (v4061 * v4021)
   t54 = (v4101 ^ v4079)
   t55 = (v4112 * v4068)
   t56 = (v4108 ^ v4119)
   t57 = (v4143 ^ v4130)
   t58 = (v4145 * v4130)
   t59 = (v4156 >> 0x3c)
   t60 = (v4165 >> 0x20)
   t61 = (v4167 >> (zext<64>(extract<7:0>(v4158)) & 0x3f))
   t62 = (v4181 ^ v4123)
   t63 = (v4174 ^ v4152)
   t64 = (v4190 * v4130)
   t65 = (v4197 ^ v4119)
   t66 = (v4219 ^ v4201)
   t67 = (v4221 | v4183)
   t68 = (v4019 ^ v4235)
   t69 = (v4237 * v4235)
   t70 = (v4248 >> 0x3c)
   t71 = (v4257 >> 0x20)
   t72 = (v4259 >> (zext<64>(extract<7:0>(v4250)) & 0x3f))
   t73 = (v4266 ^ v4244)
   t74 = (v4273 * v4235)
   t75 = (v4280 ^ v4119)
   t76 = (v4291 ^ v4284)
   t77 = concat(extract<63:8>(v3994), 0x0)
   t78 = (v4293 | v4228)
   t79 = concat(0x0, ((v4354 == 1) ? 0x1 : 0x0))
   t80 = (v4484 * v4471)
   t81 = (v4486 + 0x600000000400)
   t82 = (v4739 - v4732)
   t83 = (v4749 + v4741)
   t84 = (v4732 + v2794)
   t85 = concat(extract<63:8>(v4773), 0x0)
   t86 = (v5535 ^ v5533)
   t87 = (v5537 * v5533)
   t88 = (v5548 >> 0x3c)
   t89 = (v5557 >> 0x20)
   t90 = (v5559 >> (zext<64>(extract<7:0>(v5550)) & 0x3f))
   t91 = (v5575 ^ v5573)
   t92 = (v5577 * v5573)
   t93 = (v5588 >> 0x3c)
   t94 = (v5597 >> 0x20)
   t95 = (v5599 >> (zext<64>(extract<7:0>(v5590)) & 0x3f))
   t96 = (v5566 ^ v5544)
   t97 = (v5613 * v5533)
   t98 = (v5606 ^ v5584)
   t99 = (v5624 * v5573)
  t100 = (v5637 ^ v5635)
  t101 = (v5639 * v5635)
  t102 = (v5650 >> 0x3c)
  t103 = (v5659 >> 0x20)
  t104 = (v5661 >> (zext<64>(extract<7:0>(v5652)) & 0x3f))
  t105 = (v5668 ^ v5646)
  t106 = (v5675 * v5635)
  t107 = (v5682 ^ v5620)
  t108 = (v5695 ^ v5693)
  t109 = (v5697 * v5693)
  t110 = (v5708 >> 0x3c)
  t111 = (v5717 >> 0x20)
  t112 = (v5719 >> (zext<64>(extract<7:0>(v5710)) & 0x3f))
  t113 = (v5733 ^ v5686)
  t114 = (v5726 ^ v5704)
  t115 = (v5742 * v5693)
  t116 = (v5749 ^ v5620)
  t117 = (v5760 ^ v5753)
  t118 = (v5631 ^ v5620)
  t119 = (v5787 + v5769)
  t120 = (v5762 | v5735)
  t121 = concat(0x0, ((v5809 == 1) ? 0x1 : 0x0))
  t122 = (v4646 ^ v5813)
  t123 = (v5815 * v5813)
  t124 = (v5826 >> 0x3c)
  t125 = (v5835 >> 0x20)
  t126 = (v5837 >> (zext<64>(extract<7:0>(v5828)) & 0x3f))
  t127 = (v5844 ^ v5822)
  t128 = (v5864 * v5813)
  t129 = (v5871 ^ v5620)
  t130 = concat(0x0, ((v5890 == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v5896)
  t132 = (v5789 * v5897)
  t133 = (v5926 - v5913)
  t134 = (v6044 - v6036)
  t135 = (v6054 + v6046)
  t136 = (v6163 - v6108)
  t137 = (v6134 - v6108)
  t138 = (v6195 ^ v6212)
  t139 = (v6214 * v6212)
  t140 = (v6225 >> 0x3c)
  t141 = (v6234 >> 0x20)
  t142 = (v6236 >> (zext<64>(extract<7:0>(v6227)) & 0x3f))
  t143 = (v6250 + v6187)
  t144 = (v6243 ^ v6221)
  t145 = (v6260 * v6212)
  t146 = (v6267 ^ v4119)
  t147 = (v6305 - v6108)
  t148 = (v6331 - v6297)
  t149 = (v6355 + v6347)
  t150 = (v6297 + v4620)
  t151 = (v6381 + v6373)
  t152 = (v6416 * v6418)
  t153 = (v6424 * v6418)
  t154 = (v6418 - v6441)
  t155 = (v6451 * v6443)
  t156 = (v6441 + v6453)
  t157 = (v6496 - v6457)
  t158 = (v6443 - v6510)
  t159 = -(v6457)
  t160 = (v6420 - v6457)
  t161 = (v6663 - v6670)
  t162 = (v6680 + v6672)
  t163 = (v6696 - v6694)
  t164 = (v6746 - v6670)
  t165 = (v6762 + v6754)
  t166 = (v6772 * v6670)
  t167 = (v6778 * v6670)
  t168 = (v6784 * v6670)
  t169 = (v7090 * v7033)
  t170 = -(v7097)
  t171 = (v7033 - v7097)
  t172 = (v7311 * v7059)
  t173 = (v7313 + v7256)
  t174 = -(v7317)
  t175 = (v7303 - v7335)
  t176 = concat(extract<63:8>(v7589), 0x0)
  t177 = (v7595 * v7587)
  t178 = (v7587 - v7593)
  t179 = (v7609 * v7611)
  t180 = (v7597 - v7593)
  t181 = (v7617 - v7613)
  t182 = (v7593 + v7613)
  t183 = (v7601 - v7613)
  t184 = (v7700 - v7216)
  t185 = (v7702 + v7710)
  t186 = (v7720 * v7611)
  t187 = zext<?>(v7750)
  t188 = zext<?>(v7753)
  t189 = zext<?>(v7768)
  t190 = concat(extract<63:16>(v7769), (extract<15:0>(v7768) + zext<?>(v7778)))
  t191 = zext<?>(v7792)
  t192 = zext<?>(v7800)
  t193 = zext<?>(v7808)
  t194 = zext<?>(v7818)
  t195 = (v7819 + (v7819 * 0x2))
  t196 = zext<?>(v7830)
  t197 = zext<?>(v7849)
  t198 = (v7850 + (v7850 * 0x2))
  t199 = (v7859 << 0x11)
  t200 = (v7861 + v7826)
  t201 = (v7876 & v7868)
  t202 = (v7887 & v7895)
  t203 = zext<?>(v7913)
  t204 = (v7014 + v7681)
  t205 = zext<?>(v8070)
  t206 = zext<?>(v8087)
  t207 = (v8088 << 0x22)
  t208 = (v8096 | v7897)
  t209 = (v8110 + v7722)
  t210 = (v7710 - v8112)
  t211 = (v8120 + v8103)
  t212 = (v7712 - v7722)
  t213 = (v7722 + v7237)
  t214 = (v7809 + (v7809 * 0x2))
  t215 = (v8268 + (v8268 * 0x2))
  t216 = (v8270 << 0x11)
  t217 = (v8272 + v8266)
  t218 = (v8279 & v8287)
  t219 = concat(0x0, (((~(v8305) & ~(v8309)) == 1) ? 0x1 : 0x0))
  t220 = (v8311 << 0x22)
  t221 = (v8313 | v8289)
  t222 = (v8327 * v8320)
  t223 = (v8320 - v8333)
  t224 = (v8329 - v8347)
  t225 = -(v8333)
  t226 = (v8419 * v8333)
  t227 = (v8568 - v8561)
  t228 = (v8578 * v8582)
  t229 = (v8561 + v8584)
  t230 = (v8596 * v8103)
  t231 = (v8103 - v8588)
  t232 = (v8598 - v8588)
  t233 = (v8532 - v8588)
  t234 = (v8658 + v8650)
  t235 = (v8684 - v8676)
  t236 = (v8755 - v8753)
  t237 = (v8765 + v8757)
  t238 = (v8787 - v8779)
  t239 = (v8797 + v8789)
  t240 = (v8813 - v8779)
  t241 = (v8839 - v8823)
  t242 = (v8865 + v8863)
  t243 = (v8823 + v4620)
  t244 = (v8891 + v8883)
  t245 = (v8926 * v8582)
  t246 = (v8932 * v8582)
  t247 = (v8938 + v8934)
  t248 = (v8960 + v8952)
  t249 = (v8982 + v8974)
  t250 = (v9004 + v8996)
  t251 = (v9026 + v9018)
  t252 = (v9048 + v9040)
  t253 = (v8928 + v4650)
  t254 = (v9118 + v9110)
  t255 = (v9120 + v6397)
  t256 = (v9292 * v9290)
  t257 = (v9298 >> 0x20)
  t258 = (v9307 >> 0x3c)
  t259 = (v9300 >> (zext<64>(extract<7:0>(v9309)) & 0x3f))
  t260 = (v9316 ^ v9294)
  t261 = (v9323 * v9290)
  t262 = (v9330 ^ v9288)
  t263 = (v9341 * v9334)
  t264 = (v9347 ^ v9288)
  t265 = (v9349 ^ v9343)
  t266 = (v9363 * v9334)
  t267 = (v9369 ^ v9365)
  t268 = (v9378 * v9334)
  t269 = (v9384 - v9380)
  t270 = extract<63:56>(v2048)
  t271 = extract<55:48>(v2048)
  t272 = extract<47:40>(v2048)
  t273 = extract<39:32>(v2048)
  t274 = extract<31:24>(v2048)
  t275 = extract<23:16>(v2048)
  t276 = extract<15:8>(v2048)
  t277 = extract<63:56>(v2050)
  t278 = extract<55:48>(v2050)
  t279 = extract<47:40>(v2050)
  t280 = extract<39:32>(v2050)
  t281 = extract<31:24>(v2050)
  t282 = extract<23:16>(v2050)
  t283 = extract<15:8>(v2050)
  t284 = extract<63:56>(v2054)
  t285 = extract<55:48>(v2054)
  t286 = extract<47:40>(v2054)
  t287 = extract<39:32>(v2054)
  t288 = extract<31:24>(v2054)
  t289 = extract<23:16>(v2054)
  t290 = extract<15:8>(v2054)
  t291 = extract<63:56>(v2058)
  t292 = extract<55:48>(v2058)
  t293 = extract<47:40>(v2058)
  t294 = extract<39:32>(v2058)
  t295 = extract<31:24>(v2058)
  t296 = extract<23:16>(v2058)
  t297 = extract<15:8>(v2058)
  t298 = extract<63:56>(v2056)
  t299 = extract<55:48>(v2056)
  t300 = extract<47:40>(v2056)
  t301 = extract<39:32>(v2056)
  t302 = extract<31:24>(v2056)
  t303 = extract<23:16>(v2056)
  t304 = extract<15:8>(v2056)
  t305 = extract<63:56>(v2051)
  t306 = extract<55:48>(v2051)
  t307 = extract<47:40>(v2051)
  t308 = extract<39:32>(v2051)
  t309 = extract<31:24>(v2051)
  t310 = extract<23:16>(v2051)
  t311 = extract<15:8>(v2051)
  t312 = extract<63:56>(v2053)
  t313 = extract<55:48>(v2053)
  t314 = extract<47:40>(v2053)
  t315 = extract<39:32>(v2053)
  t316 = extract<31:24>(v2053)
  t317 = extract<23:16>(v2053)
  t318 = extract<15:8>(v2053)
  t319 = extract<63:56>(v2055)
  t320 = extract<55:48>(v2055)
  t321 = extract<47:40>(v2055)
  t322 = extract<39:32>(v2055)
  t323 = extract<31:24>(v2055)
  t324 = extract<23:16>(v2055)
  t325 = extract<15:8>(v2055)
  t326 = extract<63:56>(v2057)
  t327 = extract<55:48>(v2057)
  t328 = extract<47:40>(v2057)
  t329 = extract<39:32>(v2057)
  t330 = extract<31:24>(v2057)
  t331 = extract<23:16>(v2057)
  t332 = extract<15:8>(v2057)
  t333 = extract<63:56>(v2403)
  t334 = extract<55:48>(v2403)
  t335 = extract<47:40>(v2403)
  t336 = extract<39:32>(v2403)
  t337 = extract<31:24>(v2403)
  t338 = extract<23:16>(v2403)
  t339 = extract<15:8>(v2403)
  t340 = extract<63:56>(v2059)
  t341 = extract<55:48>(v2059)
  t342 = extract<47:40>(v2059)
  t343 = extract<39:32>(v2059)
  t344 = extract<31:24>(v2059)
  t345 = extract<23:16>(v2059)
  t346 = extract<15:8>(v2059)
  t347 = extract<63:56>(v2049)
  t348 = extract<55:48>(v2049)
  t349 = extract<47:40>(v2049)
  t350 = extract<39:32>(v2049)
  t351 = extract<31:24>(v2049)
  t352 = extract<23:16>(v2049)
  t353 = extract<15:8>(v2049)
  t354 = extract<63:56>(v2794)
  t355 = extract<55:48>(v2794)
  t356 = extract<47:40>(v2794)
  t357 = extract<39:32>(v2794)
  t358 = extract<31:24>(v2794)
  t359 = extract<23:16>(v2794)
  t360 = extract<15:8>(v2794)
  t361 = extract<63:56>(v2880)
  t362 = extract<55:48>(v2880)
  t363 = extract<47:40>(v2880)
  t364 = extract<39:32>(v2880)
  t365 = extract<31:24>(v2880)
  t366 = extract<23:16>(v2880)
  t367 = extract<15:8>(v2880)
  t368 = extract<63:56>(v3740)
  t369 = extract<55:48>(v3740)
  t370 = extract<47:40>(v3740)
  t371 = extract<39:32>(v3740)
  t372 = extract<31:24>(v3740)
  t373 = extract<23:16>(v3740)
  t374 = extract<15:8>(v3740)
  t375 = extract<63:56>(v4019)
  t376 = extract<55:48>(v4019)
  t377 = extract<47:40>(v4019)
  t378 = extract<39:32>(v4019)
  t379 = extract<31:24>(v4019)
  t380 = extract<23:16>(v4019)
  t381 = extract<15:8>(v4019)
  t382 = extract<63:56>(v4119)
  t383 = extract<55:48>(v4119)
  t384 = extract<47:40>(v4119)
  t385 = extract<39:32>(v4119)
  t386 = extract<31:24>(v4119)
  t387 = extract<23:16>(v4119)
  t388 = extract<15:8>(v4119)
  t389 = extract<63:56>(v4471)
  t390 = extract<55:48>(v4471)
  t391 = extract<47:40>(v4471)
  t392 = extract<39:32>(v4471)
  t393 = extract<31:24>(v4471)
  t394 = extract<23:16>(v4471)
  t395 = extract<15:8>(v4471)
  t396 = extract<63:56>(v4490)
  t397 = extract<55:48>(v4490)
  t398 = extract<47:40>(v4490)
  t399 = extract<39:32>(v4490)
  t400 = extract<31:24>(v4490)
  t401 = extract<23:16>(v4490)
  t402 = extract<15:8>(v4490)
  t403 = extract<63:56>(v4633)
  t404 = extract<55:48>(v4633)
  t405 = extract<47:40>(v4633)
  t406 = extract<39:32>(v4633)
  t407 = extract<31:24>(v4633)
  t408 = extract<23:16>(v4633)
  t409 = extract<15:8>(v4633)
  t410 = extract<63:56>(v4663)
  t411 = extract<55:48>(v4663)
  t412 = extract<47:40>(v4663)
  t413 = extract<39:32>(v4663)
  t414 = extract<31:24>(v4663)
  t415 = extract<23:16>(v4663)
  t416 = extract<15:8>(v4663)
  t417 = extract<63:56>(v4676)
  t418 = extract<55:48>(v4676)
  t419 = extract<47:40>(v4676)
  t420 = extract<39:32>(v4676)
  t421 = extract<31:24>(v4676)
  t422 = extract<23:16>(v4676)
  t423 = extract<15:8>(v4676)
  t424 = extract<63:56>(v4689)
  t425 = extract<55:48>(v4689)
  t426 = extract<47:40>(v4689)
  t427 = extract<39:32>(v4689)
  t428 = extract<31:24>(v4689)
  t429 = extract<23:16>(v4689)
  t430 = extract<15:8>(v4689)
  t431 = extract<63:56>(v4702)
  t432 = extract<55:48>(v4702)
  t433 = extract<47:40>(v4702)
  t434 = extract<39:32>(v4702)
  t435 = extract<31:24>(v4702)
  t436 = extract<23:16>(v4702)
  t437 = extract<15:8>(v4702)
  t438 = extract<63:56>(v5769)
  t439 = extract<55:48>(v5769)
  t440 = extract<47:40>(v5769)
  t441 = extract<39:32>(v5769)
  t442 = extract<31:24>(v5769)
  t443 = extract<23:16>(v5769)
  t444 = extract<15:8>(v5769)
  t445 = (v5875 - v5882)
  t446 = (extract<31:0>(v5894) & extract<31:0>(v5811))
  t447 = extract<63:56>(v6197)
  t448 = extract<55:48>(v6197)
  t449 = extract<47:40>(v6197)
  t450 = extract<39:32>(v6197)
  t451 = extract<31:24>(v6197)
  t452 = extract<23:16>(v6197)
  t453 = extract<15:8>(v6197)
  t454 = extract<63:56>(v6271)
  t455 = extract<55:48>(v6271)
  t456 = extract<47:40>(v6271)
  t457 = extract<39:32>(v6271)
  t458 = extract<31:24>(v6271)
  t459 = extract<23:16>(v6271)
  t460 = extract<15:8>(v6271)
  t461 = extract<63:56>(v6397)
  t462 = extract<55:48>(v6397)
  t463 = extract<47:40>(v6397)
  t464 = extract<39:32>(v6397)
  t465 = extract<31:24>(v6397)
  t466 = extract<23:16>(v6397)
  t467 = extract<15:8>(v6397)
  t468 = extract<63:56>(v6426)
  t469 = extract<55:48>(v6426)
  t470 = extract<47:40>(v6426)
  t471 = extract<39:32>(v6426)
  t472 = extract<31:24>(v6426)
  t473 = extract<23:16>(v6426)
  t474 = extract<15:8>(v6426)
  t475 = extract<63:56>(v6640)
  t476 = extract<55:48>(v6640)
  t477 = extract<47:40>(v6640)
  t478 = extract<39:32>(v6640)
  t479 = extract<31:24>(v6640)
  t480 = extract<23:16>(v6640)
  t481 = extract<15:8>(v6640)
  t482 = extract<63:56>(v7014)
  t483 = extract<55:48>(v7014)
  t484 = extract<47:40>(v7014)
  t485 = extract<39:32>(v7014)
  t486 = extract<31:24>(v7014)
  t487 = extract<23:16>(v7014)
  t488 = extract<15:8>(v7014)
  t489 = extract<63:56>(v5897)
  t490 = extract<55:48>(v5897)
  t491 = extract<47:40>(v5897)
  t492 = extract<39:32>(v5897)
  t493 = extract<31:24>(v5896)
  t494 = extract<23:16>(v5896)
  t495 = extract<15:8>(v5896)
  t496 = extract<63:56>(v7163)
  t497 = extract<55:48>(v7163)
  t498 = extract<47:40>(v7163)
  t499 = extract<39:32>(v7163)
  t500 = extract<31:24>(v7163)
  t501 = extract<23:16>(v7163)
  t502 = extract<15:8>(v7163)
  t503 = extract<63:56>((v7014 + v7681))
  t504 = extract<55:48>((v7014 + v7681))
  t505 = extract<47:40>((v7014 + v7681))
  t506 = extract<39:32>((v7014 + v7681))
  t507 = extract<31:24>((v7014 + v7681))
  t508 = extract<23:16>((v7014 + v7681))
  t509 = extract<15:8>((v7014 + v7681))
  t510 = extract<31:0>(v7681)
  t511 = (0x3ffff & v7750)
  t512 = (extract<31:0>(v7681) >> 0x12)
  t513 = (extract<31:0>(v7784) << 0x12)
  t514 = (v7792 | v7753)
  t515 = (v7750 & 0x1ffff)
  t516 = (v7808 << 0x3)
  t517 = (v7800 >> 0x11)
  t518 = extract<63:56>(v7831)
  t519 = extract<55:48>(v7831)
  t520 = extract<47:40>(v7831)
  t521 = extract<39:32>(v7831)
  t522 = extract<31:24>(v7830)
  t523 = extract<23:16>(v7830)
  t524 = extract<15:8>(v7830)
  t525 = (v7830 << 0x3)
  t526 = (extract<31:0>(v7857) >> 0x11)
  t527 = (v7878 - v7826)
  t528 = extract<63:56>(v7931)
  t529 = extract<55:48>(v7931)
  t530 = extract<47:40>(v7931)
  t531 = extract<39:32>(v7931)
  t532 = extract<31:24>(v7931)
  t533 = extract<23:16>(v7931)
  t534 = extract<15:8>(v7931)
  t535 = extract<63:56>(v7944)
  t536 = extract<55:48>(v7944)
  t537 = extract<47:40>(v7944)
  t538 = extract<39:32>(v7944)
  t539 = extract<31:24>(v7944)
  t540 = extract<23:16>(v7944)
  t541 = extract<15:8>(v7944)
  t542 = extract<63:56>(v6908)
  t543 = extract<55:48>(v6908)
  t544 = extract<47:40>(v6908)
  t545 = extract<39:32>(v6908)
  t546 = extract<31:24>(v6908)
  t547 = extract<23:16>(v6908)
  t548 = extract<15:8>(v6908)
  t549 = extract<63:56>(v7968)
  t550 = extract<55:48>(v7968)
  t551 = extract<47:40>(v7968)
  t552 = extract<39:32>(v7968)
  t553 = extract<31:24>(v7968)
  t554 = extract<23:16>(v7968)
  t555 = extract<15:8>(v7968)
  t556 = extract<63:56>(v7981)
  t557 = extract<55:48>(v7981)
  t558 = extract<47:40>(v7981)
  t559 = extract<39:32>(v7981)
  t560 = extract<31:24>(v7981)
  t561 = extract<23:16>(v7981)
  t562 = extract<15:8>(v7981)
  t563 = extract<63:56>(v8007)
  t564 = extract<55:48>(v8007)
  t565 = extract<47:40>(v8007)
  t566 = extract<39:32>(v8007)
  t567 = extract<31:24>(v8007)
  t568 = extract<23:16>(v8007)
  t569 = extract<15:8>(v8007)
  t570 = extract<63:56>(v7579)
  t571 = extract<55:48>(v7579)
  t572 = extract<47:40>(v7579)
  t573 = extract<39:32>(v7579)
  t574 = extract<31:24>(v7579)
  t575 = extract<23:16>(v7579)
  t576 = extract<15:8>(v7579)
  t577 = extract<63:56>(v7673)
  t578 = extract<55:48>(v7673)
  t579 = extract<47:40>(v7673)
  t580 = extract<39:32>(v7673)
  t581 = extract<31:24>(v7673)
  t582 = extract<23:16>(v7673)
  t583 = extract<15:8>(v7673)
  t584 = (v7913 + zext<?>(v7923))
  t585 = (v8070 + zext<?>(v8081))
  t586 = extract<63:56>(v8247)
  t587 = extract<55:48>(v8247)
  t588 = extract<47:40>(v8247)
  t589 = extract<39:32>(v8247)
  t590 = extract<31:24>(v8247)
  t591 = extract<23:16>(v8247)
  t592 = extract<15:8>(v8247)
  t593 = (v8266 - v8289)
  t594 = extract<63:56>(v8467)
  t595 = extract<55:48>(v8467)
  t596 = extract<47:40>(v8467)
  t597 = extract<39:32>(v8467)
  t598 = extract<31:24>(v8467)
  t599 = extract<23:16>(v8467)
  t600 = extract<15:8>(v8467)
  t601 = extract<63:56>(v8734)
  t602 = extract<55:48>(v8734)
  t603 = extract<47:40>(v8734)
  t604 = extract<39:32>(v8734)
  t605 = extract<31:24>(v8734)
  t606 = extract<23:16>(v8734)
  t607 = extract<15:8>(v8734)
  t608 = extract<63:56>(v8907)
  t609 = extract<55:48>(v8907)
  t610 = extract<47:40>(v8907)
  t611 = extract<39:32>(v8907)
  t612 = extract<31:24>(v8907)
  t613 = extract<23:16>(v8907)
  t614 = extract<15:8>(v8907)
  t615 = extract<63:56>(v9184)
  t616 = extract<55:48>(v9184)
  t617 = extract<47:40>(v9184)
  t618 = extract<39:32>(v9184)
  t619 = extract<31:24>(v9184)
  t620 = extract<23:16>(v9184)
  t621 = extract<15:8>(v9184)
  t622 = extract<63:56>(v9216)
  t623 = extract<55:48>(v9216)
  t624 = extract<47:40>(v9216)
  t625 = extract<39:32>(v9216)
  t626 = extract<31:24>(v9216)
  t627 = extract<23:16>(v9216)
  t628 = extract<15:8>(v9216)
  t629 = extract<63:56>(v9214)
  t630 = extract<55:48>(v9214)
  t631 = extract<47:40>(v9214)
  t632 = extract<39:32>(v9214)
  t633 = extract<31:24>(v9214)
  t634 = extract<23:16>(v9214)
  t635 = extract<15:8>(v9214)
  t636 = extract<7:0>(v9380)
  t637 = (0x2 * extract<7:0>(v9380))
  t638 = (0x3 * extract<7:0>(v9380))
  t639 = (0x4 * extract<7:0>(v9380))
  t640 = (0x5 * extract<7:0>(v9380))
  t641 = (0x6 * extract<7:0>(v9380))
  t642 = (0x7 * extract<7:0>(v9380))
  t643 = (0x8 * extract<7:0>(v9380))
  t644 = (0x9 * extract<7:0>(v9380))
  t645 = (0xa * extract<7:0>(v9380))
  t646 = (0xb * extract<7:0>(v9380))
  t647 = (0xc * extract<7:0>(v9380))
  t648 = (0xd * extract<7:0>(v9380))
  t649 = (0xe * extract<7:0>(v9380))
  t650 = (0xf * extract<7:0>(v9380))
  t651 = (0x10 * extract<7:0>(v9380))
  t652 = (0x11 * extract<7:0>(v9380))
  t653 = (0x12 * extract<7:0>(v9380))
  t654 = (0x13 * extract<7:0>(v9380))
  t655 = (0x14 * extract<7:0>(v9380))
  t656 = (0x15 * extract<7:0>(v9380))
  t657 = (0x16 * extract<7:0>(v9380))
  t658 = (0x17 * extract<7:0>(v9380))
  t659 = (0x18 * extract<7:0>(v9380))
  t660 = (0x19 * extract<7:0>(v9380))
  t661 = (0x1a * extract<7:0>(v9380))
  t662 = (0x1b * extract<7:0>(v9380))
  t663 = (0x1c * extract<7:0>(v9380))
  t664 = (0x1d * extract<7:0>(v9380))
  t665 = (0x1e * extract<7:0>(v9380))
  t666 = (0x1f * extract<7:0>(v9380))
  t667 = (0x20 * extract<7:0>(v9380))
  t668 = (0x21 * extract<7:0>(v9380))
  t669 = (0x22 * extract<7:0>(v9380))
  t670 = (0x23 * extract<7:0>(v9380))
  t671 = (0x24 * extract<7:0>(v9380))
  t672 = (0x25 * extract<7:0>(v9380))
  t673 = (0x26 * extract<7:0>(v9380))
  t674 = (0x27 * extract<7:0>(v9380))
  t675 = (0x28 * extract<7:0>(v9380))
  t676 = (0x29 * extract<7:0>(v9380))
  t677 = (0x2a * extract<7:0>(v9380))
  t678 = (0x2b * extract<7:0>(v9380))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142240d62: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14201d64d: mov rbp, rsp
    rbp = v2770;

    // 0x14201d657: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x14201d65f: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x14201d66e: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x14201d6bb: sub rax, rdx
    rax = t1;

    // 0x14201d6c2: sub rax, r11
    rax = t2;

    // 0x14201d6cf: add rcx, rax
    rcx = t3;

    // 0x14201d6d6: add r11, rdx
    r11 = t4;

    // 0x14201d6d9: add r11, rcx
    r11 = v2921;

    // 0x14201d701: mov r9, rdi
    r9 = v2807;

    // 0x14201d72b: mov rsi, r13
    rsi = v2792;

    // 0x14201d72e: xor rsi, rdx
    rsi = v3029;

    // 0x14201d735: mov rcx, rsi
    rcx = v3040;

    // 0x14201d73c: mov rax, rsi
    rax = v3040;

    // 0x14201d753: mov rdi, r13
    rdi = v2792;

    // 0x14201d756: xor rdi, rsi
    rdi = v3076;

    // 0x14201d75d: mov rcx, rdi
    rcx = v3087;

    // 0x14201d764: mov r10, rdi
    r10 = v3087;

    // 0x14201d76b: shr r10, cl
    r10 = v3102;

    // 0x14201d77c: mov rdx, r10
    rdx = v3127;

    // 0x14201d79d: mov rsi, r13
    rsi = v2792;

    // 0x14201d7a0: xor rsi, rax
    rsi = v3158;

    // 0x14201d7a7: mov rcx, rsi
    rcx = v3169;

    // 0x14201d7ae: mov r10, rsi
    r10 = v3169;

    // 0x14201d7df: or rcx, rdi
    rcx = v3149;

    // 0x14201d7f0: mov r10, r13
    r10 = v2792;

    // 0x14201d7f3: xor r10, rdi
    r10 = v3261;

    // 0x14201d7fa: mov rcx, r10
    rcx = v3272;

    // 0x14201d801: mov rbx, r10
    rbx = v3272;

    // 0x14201d843: mov rsi, r13
    rsi = v2792;

    // 0x14201d846: xor rsi, rbx
    rsi = v3371;

    // 0x14201d84d: mov rcx, rsi
    rcx = v3382;

    // 0x14201d854: mov r10, rsi
    r10 = v3382;

    // 0x14201d86b: mov rdi, r12
    rdi = v2673;

    // 0x14201d86e: mov r12, r13
    r12 = v2792;

    // 0x14201d871: xor r12, r15
    r12 = v3418;

    // 0x14201d878: mov rcx, r12
    rcx = v3431;

    // 0x14201d87f: mov rax, r12
    rax = v3431;

    // 0x14201d8bf: mov rbx, r13
    rbx = v2792;

    // 0x14201d8c2: xor rbx, r10
    rbx = v3522;

    // 0x14201d8c9: mov rcx, rbx
    rcx = v3544;

    // 0x14201d8d0: mov r15, rbx
    r15 = v3544;

    // 0x14201d912: mov rbx, r13
    rbx = v2792;

    // 0x14201d915: xor rbx, r10
    rbx = v3642;

    // 0x14201d91c: mov rcx, rbx
    rcx = v3653;

    // 0x14201d923: mov r15, rbx
    r15 = v3653;

    // 0x14201d954: mov rax, qword ptr [rdi + 0x50]
    rax = v2054;

    // 0x14201d962: mov r15, rax
    r15 = v3740;

    // 0x14201d965: xor r15, r10
    r15 = t5;

    // 0x14201d968: imul r15, r10
    r15 = t6;

    // 0x14201d96c: mov rcx, r15
    rcx = v3753;

    // 0x14201d96f: shr rcx, 0x3c
    rcx = t7;

    // 0x14201d973: mov rbx, r15
    rbx = v3753;

    // 0x14201d976: shr rbx, 0x20
    rbx = t8;

    // 0x14201d97a: shr rbx, cl
    rbx = t9;

    // 0x14201d97d: xor rbx, r15
    rbx = t10;

    // 0x14201d980: imul rbx, r10
    rbx = t11;

    // 0x14201d98e: mov r12, rax
    r12 = v3740;

    // 0x14201d991: xor r12, r15
    r12 = t12;

    // 0x14201d994: imul r12, r15
    r12 = t13;

    // 0x14201d998: mov rcx, r12
    rcx = v3804;

    // 0x14201d99b: shr rcx, 0x3c
    rcx = t14;

    // 0x14201d99f: mov r10, r12
    r10 = v3804;

    // 0x14201d9a2: shr r10, 0x20
    r10 = t15;

    // 0x14201d9a6: shr r10, cl
    r10 = t16;

    // 0x14201d9a9: xor r10, r12
    r10 = t17;

    // 0x14201d9ac: imul r10, r15
    r10 = t18;

    // 0x14201d9b0: xor rbx, r10
    rbx = t19;

    // 0x14201d9bd: mov r12, rax
    r12 = v3740;

    // 0x14201d9c4: xor r12, r15
    r12 = t20;

    // 0x14201d9c7: imul r12, r15
    r12 = t21;

    // 0x14201d9cb: mov rcx, r12
    rcx = v3873;

    // 0x14201d9ce: shr rcx, 0x3c
    rcx = t22;

    // 0x14201d9d2: mov r13, r12
    r13 = v3873;

    // 0x14201d9d5: shr r13, 0x20
    r13 = t23;

    // 0x14201d9d9: shr r13, cl
    r13 = t24;

    // 0x14201d9e6: xor rcx, rbx
    rcx = t25;

    // 0x14201d9e9: xor r13, r12
    r13 = t26;

    // 0x14201d9ec: imul r13, r15
    r13 = t27;

    // 0x14201d9f0: xor r13, r10
    r13 = t28;

    // 0x14201d9fd: xor rbx, r13
    rbx = t29;

    // 0x14201da00: or rbx, rcx
    rbx = t30;

    // 0x14201da0d: xor rax, r15
    rax = t31;

    // 0x14201da10: imul rax, r15
    rax = t32;

    // 0x14201da14: mov rcx, rax
    rcx = v3954;

    // 0x14201da17: shr rcx, 0x3c
    rcx = t33;

    // 0x14201da1b: mov r13, rax
    r13 = v3954;

    // 0x14201da1e: shr r13, 0x20
    r13 = t34;

    // 0x14201da22: shr r13, cl
    r13 = t35;

    // 0x14201da25: xor r13, rax
    r13 = t36;

    // 0x14201da28: imul r13, r15
    r13 = t37;

    // 0x14201da2c: xor r13, r10
    r13 = t38;

    // 0x14201da39: xor rcx, r13
    rcx = t39;

    // 0x14201da3c: or rcx, rbx
    rcx = t40;

    // 0x14201da3f: setne r13b
    r13 = t41;

    // 0x14201da43: mov rsi, qword ptr [rdi + 0xe8]
    rsi = v2051;

    // 0x14201da54: mov rbx, rsi
    rbx = v4019;

    // 0x14201da57: xor rbx, r15
    rbx = t42;

    // 0x14201da5a: imul rbx, r15
    rbx = t43;

    // 0x14201da5e: mov rcx, rbx
    rcx = v4032;

    // 0x14201da61: shr rcx, 0x3c
    rcx = t44;

    // 0x14201da65: mov r10, rbx
    r10 = v4032;

    // 0x14201da68: shr r10, 0x20
    r10 = t45;

    // 0x14201da6c: shr r10, cl
    r10 = t46;

    // 0x14201da6f: xor r10, rbx
    r10 = t47;

    // 0x14201da7c: mov rbx, rsi
    rbx = v4019;

    // 0x14201da7f: xor rbx, r12
    rbx = t48;

    // 0x14201da82: imul rbx, r12
    rbx = t49;

    // 0x14201da86: mov rcx, rbx
    rcx = v4079;

    // 0x14201da89: shr rcx, 0x3c
    rcx = t50;

    // 0x14201da8d: mov rdx, rbx
    rdx = v4079;

    // 0x14201da90: shr rdx, 0x20
    rdx = t51;

    // 0x14201da94: shr rdx, cl
    rdx = t52;

    // 0x14201da97: imul r10, r15
    r10 = t53;

    // 0x14201da9b: xor rdx, rbx
    rdx = t54;

    // 0x14201da9e: imul rdx, r12
    rdx = t55;

    // 0x14201daa2: xor r10, rdx
    r10 = t56;

    // 0x14201dab6: mov r15, rsi
    r15 = v4019;

    // 0x14201dab9: xor r15, rbx
    r15 = t57;

    // 0x14201dabc: imul r15, rbx
    r15 = t58;

    // 0x14201dac0: mov rcx, r15
    rcx = v4152;

    // 0x14201dac3: shr rcx, 0x3c
    rcx = t59;

    // 0x14201dac7: mov r12, r15
    r12 = v4152;

    // 0x14201daca: shr r12, 0x20
    r12 = t60;

    // 0x14201dace: shr r12, cl
    r12 = t61;

    // 0x14201dadb: xor rcx, r10
    rcx = t62;

    // 0x14201dade: xor r12, r15
    r12 = t63;

    // 0x14201dae1: imul r12, rbx
    r12 = t64;

    // 0x14201dae5: xor r12, rdx
    r12 = t65;

    // 0x14201daf9: xor r10, r12
    r10 = t66;

    // 0x14201dafc: or r10, rcx
    r10 = t67;

    // 0x14201db09: xor rsi, rbx
    rsi = t68;

    // 0x14201db0c: imul rsi, rbx
    rsi = t69;

    // 0x14201db10: mov rcx, rsi
    rcx = v4244;

    // 0x14201db13: shr rcx, 0x3c
    rcx = t70;

    // 0x14201db17: mov r12, rsi
    r12 = v4244;

    // 0x14201db1a: shr r12, 0x20
    r12 = t71;

    // 0x14201db1e: shr r12, cl
    r12 = t72;

    // 0x14201db21: xor r12, rsi
    r12 = t73;

    // 0x14201db24: imul r12, rbx
    r12 = t74;

    // 0x14201db28: xor r12, rdx
    r12 = t75;

    // 0x14201db35: xor rbx, r12
    rbx = t76;

    // 0x14201db38: mov rax, qword ptr [rbp - 0x30]
    rax = v2986;

    // 0x14201db3c: and r13b, al
    r13 = t77;

    // 0x14201db3f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3353;

    // 0x14201db45: mov rdx, rcx
    rdx = v4311;

    // 0x14201db4f: mov rax, qword ptr [rbp - 0x28]
    rax = v3016;

    // 0x14201db5b: or rbx, r10
    rbx = t78;

    // 0x14201db5e: sete r15b
    r15 = t79;

    // 0x14201db62: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3629;

    // 0x14201db6a: mov r10, qword ptr [rbp - 0x60]
    r10 = v3727;

    // 0x14201db71: or r14, qword ptr [rbp - 0x20]
    r14 = v3336;

    // 0x14201db75: or r8, r14
    r8 = v4376;

    // 0x14201db8c: mov rbx, r15
    rbx = v4390;

    // 0x14201db8f: or rbx, rax
    rbx = v4408;

    // 0x14201db92: or r8, qword ptr [rbp - 0x18]
    r8 = v2954;

    // 0x14201db96: or r8, rbx
    r8 = v4430;

    // 0x14201dbaa: imul rcx, r8
    rcx = v4455;

    // 0x14201dbbb: mov rsi, qword ptr [rdi + 8]
    rsi = v2048;

    // 0x14201dbcd: imul rcx, rsi
    rcx = t80;

    // 0x14201dbd1: add rcx, qword ptr [rdi + 0x48]
    rcx = t81;

    // 0x14201dbdc: mov r8, qword ptr [rbp - 0x50]
    r8 = v2835;

    // 0x14201dbeb: or r10, rcx
    r10 = v4511;

    // 0x14201dbee: or r10, rbx
    r10 = v4531;

    // 0x14201dc00: or r10, rdx
    r10 = v4538;

    // 0x14201dc11: imul rax, r10
    rax = v4578;

    // 0x14201dc38: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x14201dc42: mov rax, qword ptr [rdi + 0x30]
    rax = v2050;

    // 0x14201dc4d: mov r10, qword ptr [rdi + 0x88]
    r10 = v2058;

    // 0x14201dc54: mov rsi, qword ptr [rdi + 0xa8]
    rsi = v2315;

    // 0x14201dc5b: mov rax, qword ptr [rdi + 0xc0]
    rax = v2390;

    // 0x14201dc69: mov rcx, qword ptr [rdi + 0xf8]
    rcx = v2053;

    // 0x14201dc77: mov rcx, qword ptr [rdi + 0x120]
    rcx = v2057;

    // 0x14201dc85: mov rcx, qword ptr [rdi + 0x158]
    rcx = v2059;

    // 0x14201dc93: mov rcx, qword ptr [rdi + 0x170]
    rcx = v2049;

    // 0x14201dcc3: mov rax, qword ptr [rbp - 0x58]
    rax = v2880;

    // 0x14201dcc7: sub rax, rcx
    rax = t82;

    // 0x14201dcd4: add rdx, rax
    rdx = t83;

    // 0x14201dcd7: mov r13, qword ptr [rbp - 0x108]
    r13 = v2865;

    // 0x14201dce2: add rcx, qword ptr [rbp - 0x100]
    rcx = t84;

    // 0x14201dce9: add rcx, rdx
    rcx = v4765;

    // 0x14201dcf6: mov cl, byte ptr [rdx + rcx]
    rcx = t85;

    // 0x14201dd13: mov rdx, rax
    rdx = v4800;

    // 0x14201dd2d: add rcx, r11
    rcx = v4832;

    // 0x14201dd3a: mov r15, r9
    r15 = v2984;

    // 0x14201dd68: mov rcx, rax
    rcx = v4800;

    // 0x14201dd7b: mov rcx, r8
    rcx = v4509;

    // 0x14201dd7e: mov r12, qword ptr [rbp - 0x30]
    r12 = v2986;

    // 0x14201dd82: or rcx, r12
    rcx = v4911;

    // 0x14201dd85: imul r11, rcx
    r11 = v4903;

    // 0x14201ddaf: mov r8, qword ptr [rbp - 0x28]
    r8 = v3016;

    // 0x14201ddb7: add rdx, r14
    rdx = v4969;

    // 0x14201ddd9: mov r11, rax
    r11 = v4800;

    // 0x14201ddec: imul rbx, rcx
    rbx = v5027;

    // 0x14201de1a: add rdx, r11
    rdx = v5082;

    // 0x14201de5a: mov r9, qword ptr [rbp - 0x10]
    r9 = v3353;

    // 0x14201de5e: imul rbx, r9
    rbx = v5146;

    // 0x14201de62: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2954;

    // 0x14201de66: or rdi, r8
    rdi = v5154;

    // 0x14201de6f: imul r11, rdi
    r11 = v5171;

    // 0x14201dee7: imul r14, r9
    r14 = v5299;

    // 0x14201deef: add rdx, r11
    rdx = v5246;

    // 0x14201df0c: sub rax, rcx
    rax = v5353;

    // 0x14201df23: add rdx, rcx
    rdx = v5383;

    // 0x14201df26: add rdx, rdi
    rdx = v5391;

    // 0x14201df64: mov r8, r15
    r8 = v4850;

    // 0x14201df71: sub rdi, r9
    rdi = v5469;

    // 0x14201df8c: add rcx, r9
    rcx = v5499;

    // 0x14201df9c: add rdi, r11
    rdi = v5517;

    // 0x14201dfa9: mov r14, r10
    r14 = v4646;

    // 0x14201dfac: xor r14, r11
    r14 = t86;

    // 0x14201dfaf: imul r14, r11
    r14 = t87;

    // 0x14201dfb3: mov rcx, r14
    rcx = v5544;

    // 0x14201dfb6: shr rcx, 0x3c
    rcx = t88;

    // 0x14201dfba: mov r9, r14
    r9 = v5544;

    // 0x14201dfbd: shr r9, 0x20
    r9 = t89;

    // 0x14201dfc1: shr r9, cl
    r9 = t90;

    // 0x14201dfce: mov r15, r10
    r15 = v4646;

    // 0x14201dfd1: xor r15, rbx
    r15 = t91;

    // 0x14201dfd4: imul r15, rbx
    r15 = t92;

    // 0x14201dfd8: mov rcx, r15
    rcx = v5584;

    // 0x14201dfdb: shr rcx, 0x3c
    rcx = t93;

    // 0x14201dfdf: mov rsi, r15
    rsi = v5584;

    // 0x14201dfe2: shr rsi, 0x20
    rsi = t94;

    // 0x14201dfe6: shr rsi, cl
    rsi = t95;

    // 0x14201dfe9: xor r9, r14
    r9 = t96;

    // 0x14201dfec: imul r9, r11
    r9 = t97;

    // 0x14201dff0: xor rsi, r15
    rsi = t98;

    // 0x14201dff3: imul rsi, rbx
    rsi = t99;

    // 0x14201e001: mov r14, r10
    r14 = v4646;

    // 0x14201e004: xor r14, rbx
    r14 = t100;

    // 0x14201e007: imul r14, rbx
    r14 = t101;

    // 0x14201e00b: mov rcx, r14
    rcx = v5646;

    // 0x14201e00e: shr rcx, 0x3c
    rcx = t102;

    // 0x14201e012: mov r11, r14
    r11 = v5646;

    // 0x14201e015: shr r11, 0x20
    r11 = t103;

    // 0x14201e019: shr r11, cl
    r11 = t104;

    // 0x14201e01c: xor r11, r14
    r11 = t105;

    // 0x14201e01f: imul r11, rbx
    r11 = t106;

    // 0x14201e023: xor r11, r9
    r11 = t107;

    // 0x14201e030: mov r14, r10
    r14 = v4646;

    // 0x14201e033: xor r14, rbx
    r14 = t108;

    // 0x14201e036: imul r14, rbx
    r14 = t109;

    // 0x14201e03a: mov rcx, r14
    rcx = v5704;

    // 0x14201e03d: shr rcx, 0x3c
    rcx = t110;

    // 0x14201e041: mov r15, r14
    r15 = v5704;

    // 0x14201e044: shr r15, 0x20
    r15 = t111;

    // 0x14201e048: shr r15, cl
    r15 = t112;

    // 0x14201e055: xor rcx, r11
    rcx = t113;

    // 0x14201e058: xor r15, r14
    r15 = t114;

    // 0x14201e05b: imul r15, rbx
    r15 = t115;

    // 0x14201e05f: xor r15, r9
    r15 = t116;

    // 0x14201e06c: xor rbx, r15
    rbx = t117;

    // 0x14201e06f: xor rsi, r9
    rsi = t118;

    // 0x14201e083: add r11, rsi
    r11 = t119;

    // 0x14201e089: or rbx, rcx
    rbx = t120;

    // 0x14201e08c: sete r14b
    r14 = t121;

    // 0x14201e09a: xor r10, rbx
    r10 = t122;

    // 0x14201e09d: imul r10, rbx
    r10 = t123;

    // 0x14201e0a1: mov rcx, r10
    rcx = v5822;

    // 0x14201e0a4: shr rcx, 0x3c
    rcx = t124;

    // 0x14201e0a8: mov r15, r10
    r15 = v5822;

    // 0x14201e0ab: shr r15, 0x20
    r15 = t125;

    // 0x14201e0af: shr r15, cl
    r15 = t126;

    // 0x14201e0c0: xor r15, r10
    r15 = t127;

    // 0x14201e0c3: imul r15, rbx
    r15 = t128;

    // 0x14201e0c7: xor r15, r9
    r15 = t129;

    // 0x14201e0dc: sete bl
    rbx = t130;

    // 0x14201e0df: and ebx, r14d
    rbx = t131;

    // 0x14201e0e2: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3611;

    // 0x14201e0ed: imul r11, rbx
    r11 = t132;

    // 0x14201e101: sub rdx, r11
    rdx = t133;

    // 0x14201e108: mov r14, rax
    r14 = v5919;

    // 0x14201e126: mov r8, qword ptr [rbp - 0x68]
    r8 = v2792;

    // 0x14201e12a: mov rdi, r8
    rdi = v5967;

    // 0x14201e12d: xor rdi, rax
    rdi = v5965;

    // 0x14201e134: mov rcx, rdi
    rcx = v5978;

    // 0x14201e13b: mov rsi, rdi
    rsi = v5978;

    // 0x14201e15a: add rdx, r11
    rdx = v5913;

    // 0x14201e15d: mov rcx, rsi
    rcx = v6018;

    // 0x14201e160: sub rcx, rdx
    rcx = t134;

    // 0x14201e16d: add rax, rcx
    rax = t135;

    // 0x14201e17a: mov rdi, r8
    rdi = v5967;

    // 0x14201e17d: xor rdi, rsi
    rdi = v6064;

    // 0x14201e184: mov rcx, rdi
    rcx = v6075;

    // 0x14201e18b: mov r8, rdi
    r8 = v6075;

    // 0x14201e199: add rax, rdx
    rax = v6036;

    // 0x14201e1aa: mov rsi, r8
    rsi = v6127;

    // 0x14201e1be: imul rcx, qword ptr [rbp - 0x78]
    rcx = v6147;

    // 0x14201e1da: sub rdx, rax
    rdx = t136;

    // 0x14201e1dd: mov r11, qword ptr [rbp - 0x20]
    r11 = v4518;

    // 0x14201e1e5: sub rsi, rax
    rsi = t137;

    // 0x14201e1e8: sub rsi, rdx
    rsi = v6179;

    // 0x14201e1eb: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4019;

    // 0x14201e1f2: imul r8, rdi
    r8 = v6195;

    // 0x14201e204: xor rdi, r9
    rdi = t138;

    // 0x14201e207: imul rdi, r9
    rdi = t139;

    // 0x14201e20b: mov rcx, rdi
    rcx = v6221;

    // 0x14201e20e: shr rcx, 0x3c
    rcx = t140;

    // 0x14201e212: mov r8, rdi
    r8 = v6221;

    // 0x14201e215: shr r8, 0x20
    r8 = t141;

    // 0x14201e219: shr r8, cl
    r8 = t142;

    // 0x14201e226: add rcx, rsi
    rcx = t143;

    // 0x14201e229: xor r8, rdi
    r8 = t144;

    // 0x14201e22c: imul r8, r9
    r8 = t145;

    // 0x14201e230: xor r8, qword ptr [rbp - 0x90]
    r8 = t146;

    // 0x14201e23e: mov r12, qword ptr [rbp - 0xc0]
    r12 = v4311;

    // 0x14201e24d: add rsi, rax
    rsi = v6108;

    // 0x14201e250: mov rdi, r8
    rdi = v6271;

    // 0x14201e253: sub rdi, rax
    rdi = t147;

    // 0x14201e256: sub rdi, rdx
    rdi = v6307;

    // 0x14201e259: sub rdi, rcx
    rdi = v6315;

    // 0x14201e266: sub rax, rsi
    rax = t148;

    // 0x14201e269: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4408;

    // 0x14201e274: sub rdi, rax
    rdi = v6323;

    // 0x14201e281: add rcx, rdi
    rcx = t149;

    // 0x14201e284: add rsi, qword ptr [rbp - 0xe8]
    rsi = t150;

    // 0x14201e28b: add rsi, rax
    rsi = v6365;

    // 0x14201e298: add rax, rsi
    rax = t151;

    // 0x14201e29b: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4390;

    // 0x14201e2a6: add rax, rcx
    rax = v6383;

    // 0x14201e2b7: mov rax, qword ptr [rbp - 0x80]
    rax = v4471;

    // 0x14201e2bb: imul r9, rax
    r9 = t152;

    // 0x14201e2c9: imul rcx, rax
    rcx = t153;

    // 0x14201e2d1: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4663;

    // 0x14201e2d8: sub rax, rsi
    rax = t154;

    // 0x14201e2db: mov rcx, rbx
    rcx = v5897;

    // 0x14201e2de: imul rcx, rax
    rcx = t155;

    // 0x14201e2e2: add rsi, rcx
    rsi = t156;

    // 0x14201e2e5: mov rdi, r15
    rdi = v5958;

    // 0x14201e2ec: or rdi, r14
    rdi = v5940;

    // 0x14201e2f6: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3740;

    // 0x14201e2fa: sub rdx, rsi
    rdx = t157;

    // 0x14201e301: add rcx, rdx
    rcx = v6453;

    // 0x14201e304: sub rax, rcx
    rax = t158;

    // 0x14201e307: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2792;

    // 0x14201e30b: sub rcx, rsi
    rcx = t159;

    // 0x14201e30e: sub r9, rsi
    r9 = t160;

    // 0x14201e311: add rsi, rdx
    rsi = v6457;

    // 0x14201e314: sub rcx, rdx
    rcx = v6528;

    // 0x14201e317: sub r9, rdx
    r9 = v6536;

    // 0x14201e31e: add rsi, rcx
    rsi = v6544;

    // 0x14201e321: sub rax, rcx
    rax = v6518;

    // 0x14201e324: sub r9, rcx
    r9 = v6560;

    // 0x14201e327: mov rcx, r12
    rcx = v6289;

    // 0x14201e32a: or rcx, r10
    rcx = v6341;

    // 0x14201e335: add rsi, rax
    rsi = v6572;

    // 0x14201e338: sub r9, rax
    r9 = v6588;

    // 0x14201e33f: add r9, rsi
    r9 = v6620;

    // 0x14201e350: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4850;

    // 0x14201e35a: mov r11, qword ptr [rbp - 0x88]
    r11 = v4633;

    // 0x14201e361: sub rax, r11
    rax = t161;

    // 0x14201e36e: add rcx, rax
    rcx = t162;

    // 0x14201e375: lea rax, [rcx + r11]
    rax = v6670;

    // 0x14201e383: sub rdx, rax
    rdx = t163;

    // 0x14201e38e: add rax, rdx
    rax = v6694;

    // 0x14201e391: add rdx, rcx
    rdx = v6690;

    // 0x14201e3a1: sub rcx, rdx
    rcx = v6739;

    // 0x14201e3a4: sub rcx, r11
    rcx = t164;

    // 0x14201e3b1: add rsi, rcx
    rsi = t165;

    // 0x14201e3be: imul rcx, r11
    rcx = t166;

    // 0x14201e3cc: imul rdi, r11
    rdi = t167;

    // 0x14201e3da: imul r13, r11
    r13 = t168;

    // 0x14201e3de: sub rcx, rdx
    rcx = v6774;

    // 0x14201e3e1: sub rdi, rdx
    rdi = v6780;

    // 0x14201e3e4: sub r13, rdx
    r13 = v6786;

    // 0x14201e3e7: mov r14, qword ptr [rbp - 0x20]
    r14 = v4518;

    // 0x14201e3ef: add rax, rsi
    rax = v6721;

    // 0x14201e3f2: sub rcx, rsi
    rcx = v6790;

    // 0x14201e3f5: sub rdi, rsi
    rdi = v6798;

    // 0x14201e3f8: sub r13, rsi
    r13 = v6806;

    // 0x14201e3ff: add rax, rcx
    rax = v6820;

    // 0x14201e402: sub rdi, rcx
    rdi = v6836;

    // 0x14201e405: sub r13, rcx
    r13 = v6844;

    // 0x14201e408: mov rsi, r10
    rsi = v6341;

    // 0x14201e40f: add rax, rdi
    rax = v6856;

    // 0x14201e412: sub r13, rdi
    r13 = v6872;

    // 0x14201e415: mov rcx, r8
    rcx = v6391;

    // 0x14201e41c: add r13, rax
    r13 = v6886;

    // 0x14201e41f: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3629;

    // 0x14201e42a: mov r11, r9
    r11 = v6661;

    // 0x14201e42f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2835;

    // 0x14201e435: mov r8, qword ptr [rbp - 0x60]
    r8 = v3727;

    // 0x14201e442: mov rax, qword ptr [rbp - 0x18]
    rax = v6598;

    // 0x14201e446: or rax, rcx
    rax = v6902;

    // 0x14201e44d: mov r9, rcx
    r9 = v6902;

    // 0x14201e450: mov rdx, rax
    rdx = v6965;

    // 0x14201e453: or rdx, r14
    rdx = v6814;

    // 0x14201e461: or rcx, rdx
    rcx = v7005;

    // 0x14201e464: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v4490;

    // 0x14201e470: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3740;

    // 0x14201e474: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4717;

    // 0x14201e47b: sub rdi, rdx
    rdi = v7029;

    // 0x14201e47e: or r12, r14
    r12 = v6814;

    // 0x14201e485: mov r14, rbx
    r14 = v5897;

    // 0x14201e48f: mov rax, rbx
    rax = v5897;

    // 0x14201e492: mov r10, qword ptr [rbp - 0x48]
    r10 = v5940;

    // 0x14201e496: or rax, r10
    rax = v7072;

    // 0x14201e499: or rax, r15
    rax = v7076;

    // 0x14201e49c: or rax, r12
    rax = v7083;

    // 0x14201e49f: imul rax, rdi
    rax = t169;

    // 0x14201e4a3: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v5104;

    // 0x14201e4aa: mov rcx, rbx
    rcx = v7101;

    // 0x14201e4ad: sub rcx, rdx
    rcx = v7103;

    // 0x14201e4b0: add rdx, rax
    rdx = v7097;

    // 0x14201e4b3: sub rcx, rax
    rcx = t170;

    // 0x14201e4b6: sub rdi, rax
    rdi = t171;

    // 0x14201e4bd: mov r12, rsi
    r12 = v6880;

    // 0x14201e4c0: add rdx, rcx
    rdx = v7113;

    // 0x14201e4c3: sub rdi, rcx
    rdi = v7129;

    // 0x14201e4ca: add rdi, rdx
    rdi = v7143;

    // 0x14201e4db: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4648;

    // 0x14201e521: mov r15, r9
    r15 = v6983;

    // 0x14201e524: add r8, rdx
    r8 = v7184;

    // 0x14201e52e: mov r8, qword ptr [rbp - 0x68]
    r8 = v2792;

    // 0x14201e532: mov rdx, r8
    rdx = v7299;

    // 0x14201e538: mov rax, rdx
    rax = v7303;

    // 0x14201e53b: imul rax, r14
    rax = t172;

    // 0x14201e53f: lea r9, [rax + rsi]
    r9 = t173;

    // 0x14201e543: mov r14, rbx
    r14 = v7101;

    // 0x14201e546: mov rdi, rbx
    rdi = v7101;

    // 0x14201e549: sub rdi, r9
    rdi = t174;

    // 0x14201e550: add rax, rdi
    rax = v7313;

    // 0x14201e553: sub rdx, rax
    rdx = t175;

    // 0x14201e564: sub rcx, r9
    rcx = t174;

    // 0x14201e575: sub r10, r9
    r10 = t174;

    // 0x14201e586: sub rax, r9
    rax = t174;

    // 0x14201e597: sub rsi, r9
    rsi = t174;

    // 0x14201e59a: add r9, rdi
    r9 = v7317;

    // 0x14201e59d: sub rcx, rdi
    rcx = v7357;

    // 0x14201e5a0: sub r10, rdi
    r10 = v7371;

    // 0x14201e5a3: sub rax, rdi
    rax = v7385;

    // 0x14201e5a6: sub rsi, rdi
    rsi = v7399;

    // 0x14201e5ae: add r9, rcx
    r9 = v7407;

    // 0x14201e5b1: sub rdx, rcx
    rdx = v7343;

    // 0x14201e5b4: sub r10, rcx
    r10 = v7423;

    // 0x14201e5b7: sub rax, rcx
    rax = v7431;

    // 0x14201e5ba: sub rsi, rcx
    rsi = v7439;

    // 0x14201e5c2: add r9, rdx
    r9 = v7451;

    // 0x14201e5c5: sub r10, rdx
    r10 = v7467;

    // 0x14201e5c8: sub rax, rdx
    rax = v7475;

    // 0x14201e5cb: sub rsi, rdx
    rsi = v7483;

    // 0x14201e5d6: add r9, r10
    r9 = v7495;

    // 0x14201e5d9: sub rax, r10
    rax = v7511;

    // 0x14201e5dc: sub rsi, r10
    rsi = v7519;

    // 0x14201e5e3: add r9, rax
    r9 = v7531;

    // 0x14201e5e6: sub rsi, rax
    rsi = v7547;

    // 0x14201e5ed: add rsi, r9
    rsi = v7559;

    // 0x14201e5f0: mov r8, qword ptr [rbp - 0x138]
    r8 = v4676;

    // 0x14201e5f7: mov rax, r8
    rax = v7587;

    // 0x14201e5fd: mov al, dl
    rax = t176;

    // 0x14201e609: imul rdx, r8
    rdx = t177;

    // 0x14201e60d: sub r8, rax
    r8 = t178;

    // 0x14201e610: mov rdi, r8
    rdi = v7601;

    // 0x14201e613: mov r10, qword ptr [rbp - 0xd8]
    r10 = v5897;

    // 0x14201e61a: imul rdi, r10
    rdi = t179;

    // 0x14201e61e: sub rdx, rax
    rdx = t180;

    // 0x14201e621: sub rdx, rdi
    rdx = t181;

    // 0x14201e62c: add rax, rdi
    rax = t182;

    // 0x14201e62f: sub r8, rdi
    r8 = t183;

    // 0x14201e632: add rax, rdx
    rax = v7637;

    // 0x14201e635: sub r8, rdx
    r8 = v7645;

    // 0x14201e640: add r8, rax
    r8 = v7653;

    // 0x14201e643: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6426;

    // 0x14201e64b: mov r11, qword ptr [rbp - 0x100]
    r11 = v2794;

    // 0x14201e652: sub r11, qword ptr [rbp - 0x38]
    r11 = t184;

    // 0x14201e660: add r11, r9
    r11 = t185;

    // 0x14201e663: mov r15, r11
    r15 = v7712;

    // 0x14201e666: imul r15, r10
    r15 = t186;

    // 0x14201e674: mov r12, r14
    r12 = v7319;

    // 0x14201e67f: mov rax, qword ptr [rbp - 0x58]
    rax = v4993;

    // 0x14201e687: lea r14d, [rax + rbx]
    r14 = t187;

    // 0x14201e68b: and edx, r14d
    rdx = t188;

    // 0x14201e691: shr ebx, 0x12
    rbx = t189;

    // 0x14201e696: adc bx, ax
    rbx = t190;

    // 0x14201e699: shl ebx, 0x12
    rbx = t191;

    // 0x14201e69c: or ebx, edx
    rbx = t192;

    // 0x14201e69e: and r14d, 0x1ffff
    r14 = t193;

    // 0x14201e6a5: mov eax, r14d
    rax = t193;

    // 0x14201e6a8: shl eax, 3
    rax = t194;

    // 0x14201e6ab: lea r10, [rax + rax*2]
    r10 = t195;

    // 0x14201e6af: mov rdx, rbx
    rdx = v7801;

    // 0x14201e6b2: shr edx, 0x11
    rdx = t196;

    // 0x14201e6b9: shl edx, 3
    rdx = t197;

    // 0x14201e6bc: lea rdx, [rdx + rdx*2]
    rdx = t198;

    // 0x14201e6c0: mov rdi, rdx
    rdi = v7857;

    // 0x14201e6c3: shl rdi, 0x11
    rdi = t199;

    // 0x14201e6c7: add rdi, r10
    rdi = t200;

    // 0x14201e6d4: and rcx, rdi
    rcx = t201;

    // 0x14201e6d7: mov rax, qword ptr [rbp - 0xf0]
    rax = v5104;

    // 0x14201e6de: add rdi, rax
    rdi = v7868;

    // 0x14201e6eb: and rdi, rbx
    rdi = t202;

    // 0x14201e6f2: mov rbx, rax
    rbx = v7904;

    // 0x14201e6f5: shr edx, 0x11
    rdx = t203;

    // 0x14201e6fb: mov rax, qword ptr [rbp - 0x140]
    rax = v3420;

    // 0x14201e702: mov r10, qword ptr [rbp - 0x30]
    r10 = v6397;

    // 0x14201e709: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6640;

    // 0x14201e715: mov r10, qword ptr [rbp - 0x40]
    r10 = t204;

    // 0x14201e71d: mov r10, qword ptr [rbp - 0x70]
    r10 = v7163;

    // 0x14201e725: mov r10, qword ptr [rbp - 0xa0]
    r10 = v7280;

    // 0x14201e733: mov r10, qword ptr [rbp - 0x78]
    r10 = v6197;

    // 0x14201e745: mov rsi, qword ptr [rbp - 0x150]
    rsi = v4545;

    // 0x14201e75a: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4605;

    // 0x14201e768: mov r13, rax
    r13 = v7929;

    // 0x14201e76b: adc edx, 0
    rdx = t205;

    // 0x14201e771: adc edx, ebx
    rdx = t206;

    // 0x14201e773: shl rdx, 0x22
    rdx = t207;

    // 0x14201e777: or rdx, rdi
    rdx = t208;

    // 0x14201e77a: mov rax, qword ptr [rbp - 0x38]
    rax = v7216;

    // 0x14201e77e: add rax, r15
    rax = t209;

    // 0x14201e781: sub r9, rax
    r9 = t210;

    // 0x14201e784: lea rcx, [r9 + rdx]
    rcx = t211;

    // 0x14201e788: mov r12, qword ptr [rbp - 0x48]
    r12 = v5940;

    // 0x14201e790: sub r11, r15
    r11 = t212;

    // 0x14201e793: sub r11, rcx
    r11 = v8136;

    // 0x14201e796: add r9, qword ptr [rbp - 0x58]
    r9 = v8120;

    // 0x14201e79a: add r15, qword ptr [rbp - 0xb0]
    r15 = t213;

    // 0x14201e7a1: mov r10, qword ptr [rbp - 0x28]
    r10 = v5958;

    // 0x14201e7a5: mov rax, qword ptr [rbp - 0x50]
    rax = v7041;

    // 0x14201e7a9: or rax, r10
    rax = v8168;

    // 0x14201e7b0: sub r9, rax
    r9 = v8152;

    // 0x14201e7b3: sub r9, rcx
    r9 = v8183;

    // 0x14201e7b6: add r15, rcx
    r15 = v8160;

    // 0x14201e7b9: sub r11, rax
    r11 = v8144;

    // 0x14201e7bc: add r15, rax
    r15 = v8199;

    // 0x14201e7c7: sub r11, r9
    r11 = v8207;

    // 0x14201e7ca: add r15, r9
    r15 = v8215;

    // 0x14201e7d5: add r15, r11
    r15 = v8235;

    // 0x14201e7df: lea rax, [r14 + r14*2]
    rax = t214;

    // 0x14201e7e3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7831;

    // 0x14201e7e7: lea rcx, [rcx + rcx*2]
    rcx = t215;

    // 0x14201e7eb: shl rcx, 0x11
    rcx = t216;

    // 0x14201e7ef: add rcx, rax
    rcx = t217;

    // 0x14201e7fc: and rcx, rsi
    rcx = t218;

    // 0x14201e804: seta sil
    rsi = t219;

    // 0x14201e808: shl rsi, 0x22
    rsi = t220;

    // 0x14201e80c: or rsi, rcx
    rsi = t221;

    // 0x14201e819: imul rcx, rsi
    rcx = t222;

    // 0x14201e81d: mov rdi, qword ptr [rbp - 0x158]
    rdi = v4689;

    // 0x14201e824: sub rsi, rdi
    rsi = t223;

    // 0x14201e82b: lea rax, [rsi + rdi]
    rax = v8333;

    // 0x14201e82f: sub rcx, rax
    rcx = t224;

    // 0x14201e836: mov r11, r10
    r11 = v8168;

    // 0x14201e839: add rax, rcx
    rax = v8347;

    // 0x14201e83c: add rcx, rsi
    rcx = v8343;

    // 0x14201e83f: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2792;

    // 0x14201e843: sub rsi, rcx
    rsi = v8379;

    // 0x14201e846: sub rsi, rdi
    rsi = t225;

    // 0x14201e849: mov r14, qword ptr [rbp - 0x20]
    r14 = v4518;

    // 0x14201e851: add rax, rsi
    rax = v8363;

    // 0x14201e854: add rsi, rcx
    rsi = v8371;

    // 0x14201e861: imul rcx, rdi
    rcx = t226;

    // 0x14201e865: sub rcx, rsi
    rcx = v8421;

    // 0x14201e86b: mov r15, qword ptr [rbp - 0xc0]
    r15 = v4311;

    // 0x14201e876: add rax, rsi
    rax = v8403;

    // 0x14201e879: sub rcx, rsi
    rcx = v8425;

    // 0x14201e884: add rcx, rax
    rcx = v8447;

    // 0x14201e898: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4850;

    // 0x14201e8b1: mov rdi, rsi
    rdi = v8488;

    // 0x14201e8e0: mov rdi, qword ptr [rbp - 0x168]
    rdi = v4702;

    // 0x14201e8e7: sub rdi, rax
    rdi = t227;

    // 0x14201e8ea: mov rcx, rdi
    rcx = v8570;

    // 0x14201e8ed: mov r9, rdi
    r9 = v8570;

    // 0x14201e8f0: mov r10, qword ptr [rbp - 0xd8]
    r10 = v5897;

    // 0x14201e8f7: imul rcx, r10
    rcx = t228;

    // 0x14201e8fb: add rax, rcx
    rax = t229;

    // 0x14201e908: imul rdi, rdx
    rdi = t230;

    // 0x14201e90c: sub rdx, rax
    rdx = t231;

    // 0x14201e913: sub rdi, rax
    rdi = t232;

    // 0x14201e916: sub rdi, rdx
    rdi = v8614;

    // 0x14201e91d: sub rsi, rax
    rsi = t233;

    // 0x14201e920: sub rsi, rdx
    rsi = v8634;

    // 0x14201e923: sub rsi, rdi
    rsi = v8642;

    // 0x14201e930: add r8, rsi
    r8 = t234;

    // 0x14201e933: add rax, rdx
    rax = v8588;

    // 0x14201e936: add rdx, rcx
    rdx = v8584;

    // 0x14201e939: mov rcx, r9
    rcx = v8580;

    // 0x14201e93c: sub rcx, rdx
    rcx = t235;

    // 0x14201e93f: add rax, rdi
    rax = v8668;

    // 0x14201e942: sub rcx, rdi
    rcx = v8686;

    // 0x14201e949: add rax, r8
    rax = v8694;

    // 0x14201e94c: sub rcx, r8
    rcx = v8702;

    // 0x14201e954: add rcx, rax
    rcx = v8714;

    // 0x14201e95e: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5769;

    // 0x14201e965: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6018;

    // 0x14201e96c: sub rdx, rcx
    rdx = t236;

    // 0x14201e979: add rax, rdx
    rax = t237;

    // 0x14201e980: add rax, rcx
    rax = v8753;

    // 0x14201e983: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6127;

    // 0x14201e98a: sub rdx, rax
    rdx = t238;

    // 0x14201e997: add rcx, rdx
    rcx = t239;

    // 0x14201e99a: mov r9, r15
    r9 = v8441;

    // 0x14201e9a1: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6271;

    // 0x14201e9a8: sub rdx, rax
    rdx = t240;

    // 0x14201e9ab: add rax, rcx
    rax = v8779;

    // 0x14201e9ae: sub rdx, rcx
    rdx = v8815;

    // 0x14201e9bb: sub rcx, rax
    rcx = t241;

    // 0x14201e9be: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4408;

    // 0x14201e9c9: sub rdx, rcx
    rdx = v8831;

    // 0x14201e9cc: mov rsi, rdx
    rsi = v8855;

    // 0x14201e9d9: add rdx, rsi
    rdx = t242;

    // 0x14201e9dc: add rax, qword ptr [rbp - 0xe8]
    rax = t243;

    // 0x14201e9e3: add rax, rcx
    rax = v8875;

    // 0x14201e9f0: add rcx, rax
    rcx = t244;

    // 0x14201e9f3: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4390;

    // 0x14201e9fe: add rcx, rdx
    rcx = v8893;

    // 0x14201ea12: imul rax, r10
    rax = t245;

    // 0x14201ea20: imul rdx, r10
    rdx = t246;

    // 0x14201ea2e: add rcx, rdx
    rcx = t247;

    // 0x14201ea35: sub rdx, rcx
    rdx = v8934;

    // 0x14201ea42: add rsi, rdx
    rsi = t248;

    // 0x14201ea49: sub rdx, rsi
    rdx = v8952;

    // 0x14201ea56: add rdi, rdx
    rdi = t249;

    // 0x14201ea5d: sub rdx, rdi
    rdx = v8974;

    // 0x14201ea6a: add r8, rdx
    r8 = t250;

    // 0x14201ea71: sub rdx, r8
    rdx = v8996;

    // 0x14201ea7e: add r9, rdx
    r9 = t251;

    // 0x14201ea85: sub rdx, r9
    rdx = v9018;

    // 0x14201ea92: add r10, rdx
    r10 = t252;

    // 0x14201ea99: add rax, qword ptr [rbp - 0xf8]
    rax = t253;

    // 0x14201eaa0: add rax, rcx
    rax = v9062;

    // 0x14201eaa3: add rax, rsi
    rax = v9070;

    // 0x14201eaa6: add rax, rdi
    rax = v9078;

    // 0x14201eaa9: add rax, r8
    rax = v9086;

    // 0x14201eaac: add rax, r9
    rax = v9094;

    // 0x14201eaaf: add rax, r10
    rax = v9102;

    // 0x14201eabc: add rcx, rax
    rcx = t254;

    // 0x14201eabf: add rcx, qword ptr [rbp - 0x30]
    rcx = t255;

    // 0x14201eac3: mov r12, r13
    r12 = v8068;

    // 0x14201eacd: pop rbp
    rbp = v2057;

    // 0x1403fd8be: mov rsp, r12
    rsp = v9136;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7944;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6908;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7968;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7981;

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
    r9 = v8007;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7579;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8031;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7673;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8055;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8247;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8467;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8734;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v9220;

    // 0x1401b0888: mov rdi, rcx
    rdi = v9164;

    // 0x1401b0895: mov rdx, rcx
    rdx = v9164;

    // 0x1401b0898: imul rdx, rax
    rdx = t256;

    // 0x1401b089c: mov rbx, rdx
    rbx = v9294;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t257;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v9294;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t258;

    // 0x1401b08aa: shr rbx, cl
    rbx = t259;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t260;

    // 0x1401b08b0: imul rbx, rax
    rbx = t261;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t262;

    // 0x1401b08c1: imul rax, rbx
    rax = t263;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t264;

    // 0x1401b08d2: xor rcx, rax
    rcx = t265;

    // 0x1401b08df: imul rax, rbx
    rax = t266;

    // 0x1401b08ed: xor r8, rax
    r8 = t267;

    // 0x1401b08fa: imul rax, rbx
    rax = t268;

    // 0x1401b0905: sub r9, rax
    r9 = t269;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t270;
    *(uint8_t*)0x7fff001fee4e = t271;
    *(uint8_t*)0x7fff001fee4d = t272;
    *(uint8_t*)0x7fff001fee4c = t273;
    *(uint8_t*)0x7fff001fee4b = t274;
    *(uint8_t*)0x7fff001fee4a = t275;
    *(uint8_t*)0x7fff001fee49 = t276;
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
    *(uint8_t*)0x7fff001fee77 = t277;
    *(uint8_t*)0x7fff001fee76 = t278;
    *(uint8_t*)0x7fff001fee75 = t279;
    *(uint8_t*)0x7fff001fee74 = t280;
    *(uint8_t*)0x7fff001fee73 = t281;
    *(uint8_t*)0x7fff001fee72 = t282;
    *(uint8_t*)0x7fff001fee71 = t283;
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
    *(uint8_t*)0x7fff001fee97 = t284;
    *(uint8_t*)0x7fff001fee96 = t285;
    *(uint8_t*)0x7fff001fee95 = t286;
    *(uint8_t*)0x7fff001fee94 = t287;
    *(uint8_t*)0x7fff001fee93 = t288;
    *(uint8_t*)0x7fff001fee92 = t289;
    *(uint8_t*)0x7fff001fee91 = t290;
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
    *(uint8_t*)0x7fff001feecf = t291;
    *(uint8_t*)0x7fff001feece = t292;
    *(uint8_t*)0x7fff001feecd = t293;
    *(uint8_t*)0x7fff001feecc = t294;
    *(uint8_t*)0x7fff001feecb = t295;
    *(uint8_t*)0x7fff001feeca = t296;
    *(uint8_t*)0x7fff001feec9 = t297;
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
    *(uint8_t*)0x7fff001fee27 = t298;
    *(uint8_t*)0x7fff001fee26 = t299;
    *(uint8_t*)0x7fff001fee25 = t300;
    *(uint8_t*)0x7fff001fee24 = t301;
    *(uint8_t*)0x7fff001fee23 = t302;
    *(uint8_t*)0x7fff001fee22 = t303;
    *(uint8_t*)0x7fff001fee21 = t304;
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
    *(uint8_t*)0x7fff001fef2f = t305;
    *(uint8_t*)0x7fff001fef2e = t306;
    *(uint8_t*)0x7fff001fef2d = t307;
    *(uint8_t*)0x7fff001fef2c = t308;
    *(uint8_t*)0x7fff001fef2b = t309;
    *(uint8_t*)0x7fff001fef2a = t310;
    *(uint8_t*)0x7fff001fef29 = t311;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t312;
    *(uint8_t*)0x7fff001fef3e = t313;
    *(uint8_t*)0x7fff001fef3d = t314;
    *(uint8_t*)0x7fff001fef3c = t315;
    *(uint8_t*)0x7fff001fef3b = t316;
    *(uint8_t*)0x7fff001fef3a = t317;
    *(uint8_t*)0x7fff001fef39 = t318;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t319;
    *(uint8_t*)0x7fff001fef46 = t320;
    *(uint8_t*)0x7fff001fef45 = t321;
    *(uint8_t*)0x7fff001fef44 = t322;
    *(uint8_t*)0x7fff001fef43 = t323;
    *(uint8_t*)0x7fff001fef42 = t324;
    *(uint8_t*)0x7fff001fef41 = t325;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t326;
    *(uint8_t*)0x7fff001fef66 = t327;
    *(uint8_t*)0x7fff001fef65 = t328;
    *(uint8_t*)0x7fff001fef64 = t329;
    *(uint8_t*)0x7fff001fef63 = t330;
    *(uint8_t*)0x7fff001fef62 = t331;
    *(uint8_t*)0x7fff001fef61 = t332;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t333;
    *(uint8_t*)0x7fff001fef96 = t334;
    *(uint8_t*)0x7fff001fef95 = t335;
    *(uint8_t*)0x7fff001fef94 = t336;
    *(uint8_t*)0x7fff001fef93 = t337;
    *(uint8_t*)0x7fff001fef92 = t338;
    *(uint8_t*)0x7fff001fef91 = t339;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t340;
    *(uint8_t*)0x7fff001fef9e = t341;
    *(uint8_t*)0x7fff001fef9d = t342;
    *(uint8_t*)0x7fff001fef9c = t343;
    *(uint8_t*)0x7fff001fef9b = t344;
    *(uint8_t*)0x7fff001fef9a = t345;
    *(uint8_t*)0x7fff001fef99 = t346;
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
    *(uint8_t*)0x7fff001fefb7 = t347;
    *(uint8_t*)0x7fff001fefb6 = t348;
    *(uint8_t*)0x7fff001fefb5 = t349;
    *(uint8_t*)0x7fff001fefb4 = t350;
    *(uint8_t*)0x7fff001fefb3 = t351;
    *(uint8_t*)0x7fff001fefb2 = t352;
    *(uint8_t*)0x7fff001fefb1 = t353;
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

    // 0x14041ac67: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142240d73: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142240d84: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14201d64c: push rbp
    *(uint8_t*)0x7fff001fee37 = t326;
    *(uint8_t*)0x7fff001fee36 = t327;
    *(uint8_t*)0x7fff001fee35 = t328;
    *(uint8_t*)0x7fff001fee34 = t329;
    *(uint8_t*)0x7fff001fee33 = t330;
    *(uint8_t*)0x7fff001fee32 = t331;
    *(uint8_t*)0x7fff001fee31 = t332;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14201d667: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t354;
    *(uint8_t*)0x7fff001fed36 = t355;
    *(uint8_t*)0x7fff001fed35 = t356;
    *(uint8_t*)0x7fff001fed34 = t357;
    *(uint8_t*)0x7fff001fed33 = t358;
    *(uint8_t*)0x7fff001fed32 = t359;
    *(uint8_t*)0x7fff001fed31 = t360;
    *(uint64_t*)0x7fff001fed30 = v2794;

    // 0x14201d68f: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xb91f43f13c9b0217;

    // 0x14201d696: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2835;

    // 0x14201d6a6: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xb91f43f13c9b0218;

    // 0x14201d6ad: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2865;

    // 0x14201d6be: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t361;
    *(uint8_t*)0x7fff001fedde = t362;
    *(uint8_t*)0x7fff001feddd = t363;
    *(uint8_t*)0x7fff001feddc = t364;
    *(uint8_t*)0x7fff001feddb = t365;
    *(uint8_t*)0x7fff001fedda = t366;
    *(uint8_t*)0x7fff001fedd9 = t367;
    *(uint64_t*)0x7fff001fedd8 = v2880;

    // 0x14201d6e8: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9e32b7fd535350b1;

    // 0x14201d6ee: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2954;

    // 0x14201d6fe: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9e32b7fd535350b2;

    // 0x14201d707: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2986;

    // 0x14201d717: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6c839c6db5c9be12;

    // 0x14201d71d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3016;

    // 0x14201d7bf: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3138;

    // 0x14201d821: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14201d827: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3336;

    // 0x14201d835: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3353;

    // 0x14201d8a6: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3491;

    // 0x14201d8ad: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3509;

    // 0x14201d8bb: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x14201d8e4: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3471;

    // 0x14201d8fa: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x3a;
    *(uint8_t*)0x7fff001fed16 = 0xbf;
    *(uint8_t*)0x7fff001fed15 = 0x12;
    *(uint8_t*)0x7fff001fed14 = 0x50;
    *(uint8_t*)0x7fff001fed13 = 0x61;
    *(uint8_t*)0x7fff001fed12 = 0x71;
    *(uint8_t*)0x7fff001fed11 = 0x3a;
    *(uint64_t*)0x7fff001fed10 = v3611;

    // 0x14201d904: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3629;

    // 0x14201d946: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x34;
    *(uint8_t*)0x7fff001fed1e = 0x12;
    *(uint8_t*)0x7fff001fed1d = 0xfe;
    *(uint8_t*)0x7fff001fed1c = 0x8b;
    *(uint8_t*)0x7fff001fed1b = 0x5e;
    *(uint8_t*)0x7fff001fed1a = 0x65;
    *(uint8_t*)0x7fff001fed19 = 0x25;
    *(uint64_t*)0x7fff001fed18 = v3709;

    // 0x14201d950: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3727;

    // 0x14201d9c0: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t368;
    *(uint8_t*)0x7fff001fedc6 = t369;
    *(uint8_t*)0x7fff001fedc5 = t370;
    *(uint8_t*)0x7fff001fedc4 = t371;
    *(uint8_t*)0x7fff001fedc3 = t372;
    *(uint8_t*)0x7fff001fedc2 = t373;
    *(uint8_t*)0x7fff001fedc1 = t374;
    *(uint64_t*)0x7fff001fedc0 = v3740;

    // 0x14201daaf: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t375;
    *(uint8_t*)0x7fff001fed9e = t376;
    *(uint8_t*)0x7fff001fed9d = t377;
    *(uint8_t*)0x7fff001fed9c = t378;
    *(uint8_t*)0x7fff001fed9b = t379;
    *(uint8_t*)0x7fff001fed9a = t380;
    *(uint8_t*)0x7fff001fed99 = t381;
    *(uint64_t*)0x7fff001fed98 = v4019;

    // 0x14201dae8: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t382;
    *(uint8_t*)0x7fff001feda6 = t383;
    *(uint8_t*)0x7fff001feda5 = t384;
    *(uint8_t*)0x7fff001feda4 = t385;
    *(uint8_t*)0x7fff001feda3 = t386;
    *(uint8_t*)0x7fff001feda2 = t387;
    *(uint8_t*)0x7fff001feda1 = t388;
    *(uint64_t*)0x7fff001feda0 = v4119;

    // 0x14201db48: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4311;

    // 0x14201db7b: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4390;

    // 0x14201db85: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4408;

    // 0x14201db99: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4423;

    // 0x14201dbbf: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t389;
    *(uint8_t*)0x7fff001fedb6 = t390;
    *(uint8_t*)0x7fff001fedb5 = t391;
    *(uint8_t*)0x7fff001fedb4 = t392;
    *(uint8_t*)0x7fff001fedb3 = t393;
    *(uint8_t*)0x7fff001fedb2 = t394;
    *(uint8_t*)0x7fff001fedb1 = t395;
    *(uint64_t*)0x7fff001fedb0 = v4471;

    // 0x14201dbd5: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t396;
    *(uint8_t*)0x7fff001fed86 = t397;
    *(uint8_t*)0x7fff001fed85 = t398;
    *(uint8_t*)0x7fff001fed84 = t399;
    *(uint8_t*)0x7fff001fed83 = t400;
    *(uint8_t*)0x7fff001fed82 = t401;
    *(uint8_t*)0x7fff001fed81 = t402;
    *(uint64_t*)0x7fff001fed80 = v4490;

    // 0x14201dbe7: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4518;

    // 0x14201dbf9: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4545;

    // 0x14201dc03: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v4560;

    // 0x14201dc22: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v3420;

    // 0x14201dc31: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4605;

    // 0x14201dc3b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x2c;
    *(uint8_t*)0x7fff001fed4e = 0x7a;
    *(uint8_t*)0x7fff001fed4d = 0x46;
    *(uint8_t*)0x7fff001fed4c = 0x24;
    *(uint8_t*)0x7fff001fed4b = 0xa1;
    *(uint8_t*)0x7fff001fed4a = 0xe1;
    *(uint8_t*)0x7fff001fed49 = 0x2c;
    *(uint64_t*)0x7fff001fed48 = v4620;

    // 0x14201dc46: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t403;
    *(uint8_t*)0x7fff001fedae = t404;
    *(uint8_t*)0x7fff001fedad = t405;
    *(uint8_t*)0x7fff001fedac = t406;
    *(uint8_t*)0x7fff001fedab = t407;
    *(uint8_t*)0x7fff001fedaa = t408;
    *(uint8_t*)0x7fff001feda9 = t409;
    *(uint64_t*)0x7fff001feda8 = v4633;

    // 0x14201dc62: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v4650;

    // 0x14201dc70: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t410;
    *(uint8_t*)0x7fff001fed0e = t411;
    *(uint8_t*)0x7fff001fed0d = t412;
    *(uint8_t*)0x7fff001fed0c = t413;
    *(uint8_t*)0x7fff001fed0b = t414;
    *(uint8_t*)0x7fff001fed0a = t415;
    *(uint8_t*)0x7fff001fed09 = t416;
    *(uint64_t*)0x7fff001fed08 = v4663;

    // 0x14201dc7e: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t417;
    *(uint8_t*)0x7fff001fecfe = t418;
    *(uint8_t*)0x7fff001fecfd = t419;
    *(uint8_t*)0x7fff001fecfc = t420;
    *(uint8_t*)0x7fff001fecfb = t421;
    *(uint8_t*)0x7fff001fecfa = t422;
    *(uint8_t*)0x7fff001fecf9 = t423;
    *(uint64_t*)0x7fff001fecf8 = v4676;

    // 0x14201dc8c: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t424;
    *(uint8_t*)0x7fff001fecde = t425;
    *(uint8_t*)0x7fff001fecdd = t426;
    *(uint8_t*)0x7fff001fecdc = t427;
    *(uint8_t*)0x7fff001fecdb = t428;
    *(uint8_t*)0x7fff001fecda = t429;
    *(uint8_t*)0x7fff001fecd9 = t430;
    *(uint64_t*)0x7fff001fecd8 = v4689;

    // 0x14201dc9a: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t431;
    *(uint8_t*)0x7fff001fecce = t432;
    *(uint8_t*)0x7fff001feccd = t433;
    *(uint8_t*)0x7fff001feccc = t434;
    *(uint8_t*)0x7fff001feccb = t435;
    *(uint8_t*)0x7fff001fecca = t436;
    *(uint8_t*)0x7fff001fecc9 = t437;
    *(uint64_t*)0x7fff001fecc8 = v4702;

    // 0x14201dcaf: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4717;

    // 0x14201dcf9: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14201dd57: mov qword ptr [rdx + rcx], r11
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint64_t*)0x7fff001ff038 = v4861;

    // 0x14201ddc8: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4993;

    // 0x14201de2b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5104;

    // 0x14201de76: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v4648;

    // 0x14201de9c: mov dword ptr [r11 + rdx], ebx
    *(uint8_t*)0x7fff001fecc3 = 0x38;
    *(uint8_t*)0x7fff001fecc2 = 0x38;
    *(uint8_t*)0x7fff001fecc1 = 0x4b;
    *(uint8_t*)0x7fff001fecc0 = 0x5a;
    *(uint32_t*)0x7fff001fecc0 = 0x38384b5a;

    // 0x14201df67: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x2e;
    *(uint8_t*)0x7fff001fed56 = 0xb7;
    *(uint8_t*)0x7fff001fed55 = 0x72;
    *(uint8_t*)0x7fff001fed54 = 0xdf;
    *(uint8_t*)0x7fff001fed53 = 0x99;
    *(uint8_t*)0x7fff001fed52 = 0x7e;
    *(uint8_t*)0x7fff001fed51 = 0x5a;
    *(uint64_t*)0x7fff001fed50 = v4850;

    // 0x14201e072: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t438;
    *(uint8_t*)0x7fff001fed06 = t439;
    *(uint8_t*)0x7fff001fed05 = t440;
    *(uint8_t*)0x7fff001fed04 = t441;
    *(uint8_t*)0x7fff001fed03 = t442;
    *(uint8_t*)0x7fff001fed02 = t443;
    *(uint8_t*)0x7fff001fed01 = t444;
    *(uint64_t*)0x7fff001fed00 = v5769;

    // 0x14201e0bc: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v5525;

    // 0x14201e0d4: cmp r15, rax
    *(bytes<0>*)<sym> = t445;

    // 0x14201e0df: and ebx, r14d
    *(bytes<0>*)<sym> = t446;

    // 0x14201e153: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x6a;
    *(uint8_t*)0x7fff001fed7e = 0x66;
    *(uint8_t*)0x7fff001fed7d = 0x9e;
    *(uint8_t*)0x7fff001fed7c = 0xaa;
    *(uint8_t*)0x7fff001fed7b = 0x95;
    *(uint8_t*)0x7fff001fed7a = 0x73;
    *(uint8_t*)0x7fff001fed79 = 0x2;
    *(uint64_t*)0x7fff001fed78 = v6018;

    // 0x14201e1ad: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x1b;
    *(uint8_t*)0x7fff001fed8e = 0xb9;
    *(uint8_t*)0x7fff001fed8d = 0xba;
    *(uint8_t*)0x7fff001fed8c = 0x5b;
    *(uint8_t*)0x7fff001fed8b = 0xaf;
    *(uint8_t*)0x7fff001fed8a = 0xd1;
    *(uint8_t*)0x7fff001fed89 = 0xfc;
    *(uint64_t*)0x7fff001fed88 = v6127;

    // 0x14201e1f6: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t447;
    *(uint8_t*)0x7fff001fedbe = t448;
    *(uint8_t*)0x7fff001fedbd = t449;
    *(uint8_t*)0x7fff001fedbc = t450;
    *(uint8_t*)0x7fff001fedbb = t451;
    *(uint8_t*)0x7fff001fedba = t452;
    *(uint8_t*)0x7fff001fedb9 = t453;
    *(uint64_t*)0x7fff001fedb8 = v6197;

    // 0x14201e237: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t454;
    *(uint8_t*)0x7fff001fed9e = t455;
    *(uint8_t*)0x7fff001fed9d = t456;
    *(uint8_t*)0x7fff001fed9c = t457;
    *(uint8_t*)0x7fff001fed9b = t458;
    *(uint8_t*)0x7fff001fed9a = t459;
    *(uint8_t*)0x7fff001fed99 = t460;
    *(uint64_t*)0x7fff001fed98 = v6271;

    // 0x14201e2a9: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t461;
    *(uint8_t*)0x7fff001fee06 = t462;
    *(uint8_t*)0x7fff001fee05 = t463;
    *(uint8_t*)0x7fff001fee04 = t464;
    *(uint8_t*)0x7fff001fee03 = t465;
    *(uint8_t*)0x7fff001fee02 = t466;
    *(uint8_t*)0x7fff001fee01 = t467;
    *(uint64_t*)0x7fff001fee00 = v6397;

    // 0x14201e2cd: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t468;
    *(uint8_t*)0x7fff001fee26 = t469;
    *(uint8_t*)0x7fff001fee25 = t470;
    *(uint8_t*)0x7fff001fee24 = t471;
    *(uint8_t*)0x7fff001fee23 = t472;
    *(uint8_t*)0x7fff001fee22 = t473;
    *(uint8_t*)0x7fff001fee21 = t474;
    *(uint64_t*)0x7fff001fee20 = v6426;

    // 0x14201e2e8: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5940;

    // 0x14201e2ef: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6478;

    // 0x14201e32d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6598;

    // 0x14201e342: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t475;
    *(uint8_t*)0x7fff001fedb6 = t476;
    *(uint8_t*)0x7fff001fedb5 = t477;
    *(uint8_t*)0x7fff001fedb4 = t478;
    *(uint8_t*)0x7fff001fedb3 = t479;
    *(uint8_t*)0x7fff001fedb2 = t480;
    *(uint8_t*)0x7fff001fedb1 = t481;
    *(uint64_t*)0x7fff001fedb0 = v6640;

    // 0x14201e38a: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5958;

    // 0x14201e449: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6965;

    // 0x14201e456: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6987;

    // 0x14201e46c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t482;
    *(uint8_t*)0x7fff001fedf6 = t483;
    *(uint8_t*)0x7fff001fedf5 = t484;
    *(uint8_t*)0x7fff001fedf4 = t485;
    *(uint8_t*)0x7fff001fedf3 = t486;
    *(uint8_t*)0x7fff001fedf2 = t487;
    *(uint8_t*)0x7fff001fedf1 = t488;
    *(uint64_t*)0x7fff001fedf0 = v7014;

    // 0x14201e481: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7041;

    // 0x14201e488: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t489;
    *(uint8_t*)0x7fff001fed5e = t490;
    *(uint8_t*)0x7fff001fed5d = t491;
    *(uint8_t*)0x7fff001fed5c = t492;
    *(uint8_t*)0x7fff001fed5b = t493;
    *(uint8_t*)0x7fff001fed5a = t494;
    *(uint8_t*)0x7fff001fed59 = t495;
    *(uint64_t*)0x7fff001fed58 = v5897;

    // 0x14201e4cd: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t496;
    *(uint8_t*)0x7fff001fedc6 = t497;
    *(uint8_t*)0x7fff001fedc5 = t498;
    *(uint8_t*)0x7fff001fedc4 = t499;
    *(uint8_t*)0x7fff001fedc3 = t500;
    *(uint8_t*)0x7fff001fedc2 = t501;
    *(uint8_t*)0x7fff001fedc1 = t502;
    *(uint64_t*)0x7fff001fedc0 = v7163;

    // 0x14201e4ff: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0xae;
    *(uint8_t*)0x7fff001fedfe = 0xdc;
    *(uint8_t*)0x7fff001fedfd = 0x23;
    *(uint8_t*)0x7fff001fedfc = 0x35;
    *(uint8_t*)0x7fff001fedfb = 0x7b;
    *(uint8_t*)0x7fff001fedfa = 0x19;
    *(uint8_t*)0x7fff001fedf9 = 0x66;
    *(uint64_t*)0x7fff001fedf8 = v7216;

    // 0x14201e510: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v7237;

    // 0x14201e519: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1;
    *(uint8_t*)0x7fff001fedd1 = 0xff;
    *(uint64_t*)0x7fff001fedd0 = v7256;

    // 0x14201e527: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v7280;

    // 0x14201e647: add qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t503;
    *(uint8_t*)0x7fff001fedf6 = t504;
    *(uint8_t*)0x7fff001fedf5 = t505;
    *(uint8_t*)0x7fff001fedf4 = t506;
    *(uint8_t*)0x7fff001fedf3 = t507;
    *(uint8_t*)0x7fff001fedf2 = t508;
    *(uint8_t*)0x7fff001fedf1 = t509;
    *(uint64_t*)0x7fff001fedf0 = t204;

    // 0x14201e687: lea r14d, [rax + rbx]
    *(bytes<0>*)<sym> = t510;

    // 0x14201e68b: and edx, r14d
    *(bytes<0>*)<sym> = t511;

    // 0x14201e691: shr ebx, 0x12
    *(bytes<0>*)<sym> = t512;

    // 0x14201e694: cmp edx, edi
    *(bytes<0>*)<sym> = v7753;

    // 0x14201e699: shl ebx, 0x12
    *(bytes<0>*)<sym> = t513;

    // 0x14201e69c: or ebx, edx
    *(bytes<0>*)<sym> = t514;

    // 0x14201e69e: and r14d, 0x1ffff
    *(bytes<0>*)<sym> = t515;

    // 0x14201e6a8: shl eax, 3
    *(bytes<0>*)<sym> = t516;

    // 0x14201e6b2: shr edx, 0x11
    *(bytes<0>*)<sym> = t517;

    // 0x14201e6b5: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t518;
    *(uint8_t*)0x7fff001fee26 = t519;
    *(uint8_t*)0x7fff001fee25 = t520;
    *(uint8_t*)0x7fff001fee24 = t521;
    *(uint8_t*)0x7fff001fee23 = t522;
    *(uint8_t*)0x7fff001fee22 = t523;
    *(uint8_t*)0x7fff001fee21 = t524;
    *(uint64_t*)0x7fff001fee20 = v7831;

    // 0x14201e6b9: shl edx, 3
    *(bytes<0>*)<sym> = t525;

    // 0x14201e6f5: shr edx, 0x11
    *(bytes<0>*)<sym> = t526;

    // 0x14201e6f8: cmp rcx, r10
    *(bytes<0>*)<sym> = t527;

    // 0x14201e706: mov qword ptr [rax], r10
    *(uint8_t*)0x7fff001fee47 = t528;
    *(uint8_t*)0x7fff001fee46 = t529;
    *(uint8_t*)0x7fff001fee45 = t530;
    *(uint8_t*)0x7fff001fee44 = t531;
    *(uint8_t*)0x7fff001fee43 = t532;
    *(uint8_t*)0x7fff001fee42 = t533;
    *(uint8_t*)0x7fff001fee41 = t534;
    *(uint64_t*)0x7fff001fee40 = v7931;

    // 0x14201e70d: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t535;
    *(uint8_t*)0x7fff001fee4e = t536;
    *(uint8_t*)0x7fff001fee4d = t537;
    *(uint8_t*)0x7fff001fee4c = t538;
    *(uint8_t*)0x7fff001fee4b = t539;
    *(uint8_t*)0x7fff001fee4a = t540;
    *(uint8_t*)0x7fff001fee49 = t541;
    *(uint64_t*)0x7fff001fee48 = v7944;

    // 0x14201e711: mov qword ptr [rax + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t542;
    *(uint8_t*)0x7fff001fee76 = t543;
    *(uint8_t*)0x7fff001fee75 = t544;
    *(uint8_t*)0x7fff001fee74 = t545;
    *(uint8_t*)0x7fff001fee73 = t546;
    *(uint8_t*)0x7fff001fee72 = t547;
    *(uint8_t*)0x7fff001fee71 = t548;
    *(uint64_t*)0x7fff001fee70 = v6908;

    // 0x14201e719: mov qword ptr [rax + 0x48], r10
    *(uint8_t*)0x7fff001fee8f = t549;
    *(uint8_t*)0x7fff001fee8e = t550;
    *(uint8_t*)0x7fff001fee8d = t551;
    *(uint8_t*)0x7fff001fee8c = t552;
    *(uint8_t*)0x7fff001fee8b = t553;
    *(uint8_t*)0x7fff001fee8a = t554;
    *(uint8_t*)0x7fff001fee89 = t555;
    *(uint64_t*)0x7fff001fee88 = v7968;

    // 0x14201e721: mov qword ptr [rax + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t556;
    *(uint8_t*)0x7fff001fee96 = t557;
    *(uint8_t*)0x7fff001fee95 = t558;
    *(uint8_t*)0x7fff001fee94 = t559;
    *(uint8_t*)0x7fff001fee93 = t560;
    *(uint8_t*)0x7fff001fee92 = t561;
    *(uint8_t*)0x7fff001fee91 = t562;
    *(uint64_t*)0x7fff001fee90 = v7981;

    // 0x14201e72c: mov qword ptr [rax + 0xa8], r10
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7994;

    // 0x14201e737: mov qword ptr [rax + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t563;
    *(uint8_t*)0x7fff001fef2e = t564;
    *(uint8_t*)0x7fff001fef2d = t565;
    *(uint8_t*)0x7fff001fef2c = t566;
    *(uint8_t*)0x7fff001fef2b = t567;
    *(uint8_t*)0x7fff001fef2a = t568;
    *(uint8_t*)0x7fff001fef29 = t569;
    *(uint64_t*)0x7fff001fef28 = v8007;

    // 0x14201e73e: mov qword ptr [rax + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t570;
    *(uint8_t*)0x7fff001fef36 = t571;
    *(uint8_t*)0x7fff001fef35 = t572;
    *(uint8_t*)0x7fff001fef34 = t573;
    *(uint8_t*)0x7fff001fef33 = t574;
    *(uint8_t*)0x7fff001fef32 = t575;
    *(uint8_t*)0x7fff001fef31 = t576;
    *(uint64_t*)0x7fff001fef30 = v7579;

    // 0x14201e74c: mov qword ptr [rax + 0x108], rsi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8031;

    // 0x14201e753: mov qword ptr [rax + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t577;
    *(uint8_t*)0x7fff001fef66 = t578;
    *(uint8_t*)0x7fff001fef65 = t579;
    *(uint8_t*)0x7fff001fef64 = t580;
    *(uint8_t*)0x7fff001fef63 = t581;
    *(uint8_t*)0x7fff001fef62 = t582;
    *(uint8_t*)0x7fff001fef61 = t583;
    *(uint64_t*)0x7fff001fef60 = v7673;

    // 0x14201e761: mov qword ptr [rax + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8055;

    // 0x14201e76b: adc edx, 0
    *(bytes<0>*)<sym> = t584;

    // 0x14201e76e: cmp rdi, r12
    *(bytes<0>*)<sym> = v7897;

    // 0x14201e771: adc edx, ebx
    *(bytes<0>*)<sym> = t585;

    // 0x14201e7d8: mov qword ptr [r13 + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t586;
    *(uint8_t*)0x7fff001fef96 = t587;
    *(uint8_t*)0x7fff001fef95 = t588;
    *(uint8_t*)0x7fff001fef94 = t589;
    *(uint8_t*)0x7fff001fef93 = t590;
    *(uint8_t*)0x7fff001fef92 = t591;
    *(uint8_t*)0x7fff001fef91 = t592;
    *(uint64_t*)0x7fff001fef90 = v8247;

    // 0x14201e801: cmp rax, rcx
    *(bytes<0>*)<sym> = t593;

    // 0x14201e887: mov qword ptr [r13 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t594;
    *(uint8_t*)0x7fff001fef9e = t595;
    *(uint8_t*)0x7fff001fef9d = t596;
    *(uint8_t*)0x7fff001fef9c = t597;
    *(uint8_t*)0x7fff001fef9b = t598;
    *(uint8_t*)0x7fff001fef9a = t599;
    *(uint8_t*)0x7fff001fef99 = t600;
    *(uint64_t*)0x7fff001fef98 = v8467;

    // 0x14201e957: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t601;
    *(uint8_t*)0x7fff001fefb6 = t602;
    *(uint8_t*)0x7fff001fefb5 = t603;
    *(uint8_t*)0x7fff001fefb4 = t604;
    *(uint8_t*)0x7fff001fefb3 = t605;
    *(uint8_t*)0x7fff001fefb2 = t606;
    *(uint8_t*)0x7fff001fefb1 = t607;
    *(uint64_t*)0x7fff001fefb0 = v8734;

    // 0x14201ea01: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t608;
    *(uint8_t*)0x7fff001fefde = t609;
    *(uint8_t*)0x7fff001fefdd = t610;
    *(uint8_t*)0x7fff001fefdc = t611;
    *(uint8_t*)0x7fff001fefdb = t612;
    *(uint8_t*)0x7fff001fefda = t613;
    *(uint8_t*)0x7fff001fefd9 = t614;
    *(uint64_t*)0x7fff001fefd8 = v8907;

    // 0x1403fd8c1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xd8;
    *(uint64_t*)0x7fff001fee38 = 0x1403fd8c6;

    // 0x1403fd8ce: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xd8;
    *(uint64_t*)0x7fff001feff8 = 0x1403fd8d2;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t615;
    *(uint8_t*)0x7fff001feff6 = t616;
    *(uint8_t*)0x7fff001feff5 = t617;
    *(uint8_t*)0x7fff001feff4 = t618;
    *(uint8_t*)0x7fff001feff3 = t619;
    *(uint8_t*)0x7fff001feff2 = t620;
    *(uint8_t*)0x7fff001feff1 = t621;
    *(uint64_t*)0x7fff001feff0 = v9184;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t622;
    *(uint8_t*)0x7fff001fefee = t623;
    *(uint8_t*)0x7fff001fefed = t624;
    *(uint8_t*)0x7fff001fefec = t625;
    *(uint8_t*)0x7fff001fefeb = t626;
    *(uint8_t*)0x7fff001fefea = t627;
    *(uint8_t*)0x7fff001fefe9 = t628;
    *(uint64_t*)0x7fff001fefe8 = v9216;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t629;
    *(uint8_t*)0x7fff001fefe6 = t630;
    *(uint8_t*)0x7fff001fefe5 = t631;
    *(uint8_t*)0x7fff001fefe4 = t632;
    *(uint8_t*)0x7fff001fefe3 = t633;
    *(uint8_t*)0x7fff001fefe2 = t634;
    *(uint8_t*)0x7fff001fefe1 = t635;
    *(uint64_t*)0x7fff001fefe0 = v9214;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x8f704458a60cdb84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x8f704458a60cdb86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;
```
