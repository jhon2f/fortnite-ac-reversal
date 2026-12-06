# Devirtualized pseudocode — chain driver_1403b332a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b332a` |
| seed | `0x22c90233867e9ced` |
| insns_emulated | `3876` |
| expected_insns | `1422` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9831cae27ba338cc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1345 |
| raw mem_writes | 6132 |
| stmts after lifting | 2777 |
| constant-only writes before fold | 1475 |
| constant-only writes after fold  | 1475 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 858 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.83 |

## Final register state (meta.final_regs)

```
   rax = 0x9831cae27ba3261c
   rcx = 0x7fff001ff050
   rdx = 0x7fff001ff060
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x9831cae27ba338ce
```

## CSE common sub-expressions

```
    t1 = (v5437 * v3078)
    t2 = (v5445 ^ v5443)
    t3 = (v5449 * v5443)
    t4 = (v5460 >> 0x3c)
    t5 = zext<?>(v5482)
    t6 = (v5475 >> (zext<64>(extract<7:0>(v5462)) & 0x3f))
    t7 = (v5501 ^ v5499)
    t8 = (v5505 * v5499)
    t9 = (v5516 >> 0x3c)
   t10 = zext<?>(v5536)
   t11 = (v5529 >> (zext<64>(extract<7:0>(v5518)) & 0x3f))
   t12 = (v5485 ^ v5456)
   t13 = (v5546 * v5443)
   t14 = (v5539 ^ v5512)
   t15 = (v5557 * v5499)
   t16 = (v5564 ^ v5553)
   t17 = (v5577 ^ v5575)
   t18 = (v5579 * v5575)
   t19 = (v5590 >> 0x3c)
   t20 = zext<?>(v5610)
   t21 = (v5603 >> (zext<64>(extract<7:0>(v5592)) & 0x3f))
   t22 = (v5620 ^ v5568)
   t23 = (v5613 ^ v5586)
   t24 = (v5629 * v5575)
   t25 = (v5636 ^ v5553)
   t26 = (v5647 ^ v5640)
   t27 = (v5649 | v5622)
   t28 = concat(0x0, ((v5682 == 1) ? 0x1 : 0x0))
   t29 = (v5688 ^ v5686)
   t30 = (v5703 * v5686)
   t31 = (v5714 >> 0x3c)
   t32 = zext<?>(v5734)
   t33 = (v5727 >> (zext<64>(extract<7:0>(v5716)) & 0x3f))
   t34 = (v5737 ^ v5710)
   t35 = (v5744 * v5686)
   t36 = (v5751 ^ v5553)
   t37 = concat(0x0, ((v5777 == 1) ? 0x1 : 0x0))
   t38 = (v5690 ^ v5783)
   t39 = (v5785 * v5783)
   t40 = (v5796 >> 0x3c)
   t41 = zext<?>(v5816)
   t42 = (v5809 >> (zext<64>(extract<7:0>(v5798)) & 0x3f))
   t43 = zext<?>(v5826)
   t44 = (v5819 ^ v5792)
   t45 = (v5845 * v5783)
   t46 = (v5852 ^ v5553)
   t47 = (v5882 - v5874)
   t48 = (v5892 + v5884)
   t49 = concat(extract<63:8>(v5553), 0x52)
   t50 = zext<?>(v5930)
   t51 = (v5894 * v5827)
   t52 = (v5949 + v5874)
   t53 = (v6001 - v5953)
   t54 = (v6039 - v5953)
   t55 = (v6041 - v6024)
   t56 = (v6070 + v6062)
   t57 = (v6084 ^ v6080)
   t58 = (v6086 * v6080)
   t59 = (v6097 >> 0x3c)
   t60 = zext<?>(v6108)
   t61 = zext<?>(v6111)
   t62 = (v6106 >> 0x12)
   t63 = zext<?>(v6121)
   t64 = (v6114 >> (zext<64>(extract<7:0>(v6099)) & 0x3f))
   t65 = (v6124 ^ v6093)
   t66 = (v6131 * v6080)
   t67 = (v6144 ^ v6142)
   t68 = (v6148 * v6142)
   t69 = (v6159 >> 0x3c)
   t70 = (v6168 >> 0x12)
   t71 = zext<?>(v6179)
   t72 = (v6172 >> (zext<64>(extract<7:0>(v6161)) & 0x3f))
   t73 = (v6182 ^ v6155)
   t74 = (v6189 * v6142)
   t75 = (v6138 ^ v6196)
   t76 = (v6207 ^ v6200)
   t77 = (v6231 ^ v6229)
   t78 = (v6233 * v6229)
   t79 = (v6244 >> 0x3c)
   t80 = (v6253 >> 0x12)
   t81 = zext<?>(v6264)
   t82 = (v6257 >> (zext<64>(extract<7:0>(v6246)) & 0x3f))
   t83 = (v6267 ^ v6240)
   t84 = (v6274 * v6229)
   t85 = (v6281 ^ v6196)
   t86 = (v6316 ^ v6309)
   t87 = concat(0x0, ((v6330 == 1) ? 0x1 : 0x0))
   t88 = (v6343 ^ v6341)
   t89 = (v6345 * v6341)
   t90 = (v6356 >> 0x3c)
   t91 = (v6365 >> 0x12)
   t92 = zext<?>(v6376)
   t93 = (v6369 >> (zext<64>(extract<7:0>(v6358)) & 0x3f))
   t94 = (v6379 ^ v6352)
   t95 = (v6401 * v6341)
   t96 = (v6408 ^ v6196)
   t97 = (v6419 ^ v6412)
   t98 = (v6325 | v6216)
   t99 = (v6439 | v6421)
  t100 = concat(0x0, ((v6451 == 0) ? 0x1 : 0x0))
  t101 = zext<?>(v6457)
  t102 = (v6565 - v6049)
  t103 = (v6567 - v6575)
  t104 = (v6604 + v6596)
  t105 = (v6618 ^ v6614)
  t106 = (v6620 * v6614)
  t107 = (v6631 >> 0x3c)
  t108 = (v6659 >> 0x20)
  t109 = zext<?>(v6670)
  t110 = (v6663 >> (zext<64>(extract<7:0>(v6633)) & 0x3f))
  t111 = (v6673 ^ v6627)
  t112 = (v6680 * v6614)
  t113 = (v6693 ^ v6691)
  t114 = (v6695 * v6691)
  t115 = (v6706 >> 0x3c)
  t116 = (v6715 >> 0x20)
  t117 = zext<?>(v6726)
  t118 = (v6719 >> (zext<64>(extract<7:0>(v6708)) & 0x3f))
  t119 = (v6729 ^ v6702)
  t120 = (v6736 * v6691)
  t121 = (v6687 ^ v6743)
  t122 = (v6754 ^ v6747)
  t123 = (v6765 ^ v6763)
  t124 = (v6767 * v6763)
  t125 = (v6778 >> 0x3c)
  t126 = (v6787 >> 0x20)
  t127 = zext<?>(v6798)
  t128 = (v6791 >> (zext<64>(extract<7:0>(v6780)) & 0x3f))
  t129 = (v6801 ^ v6774)
  t130 = (v6808 * v6763)
  t131 = (v6815 ^ v6743)
  t132 = (v6826 ^ v6819)
  t133 = (v6850 + v6852)
  t134 = (v6870 - v6862)
  t135 = (v6828 | v6756)
  t136 = concat(extract<63:8>(v6774), ((v6902 == 1) ? 0x1 : 0x0))
  t137 = (v6908 ^ v6906)
  t138 = (v6910 * v6906)
  t139 = (v6921 >> 0x3c)
  t140 = (v6930 >> 0x20)
  t141 = zext<?>(v6941)
  t142 = (v6934 >> (zext<64>(extract<7:0>(v6923)) & 0x3f))
  t143 = concat(extract<63:8>(v6774), (((v6902 == 1) ? 0x1 : 0x0) & 0x1))
  t144 = (v6944 ^ v6917)
  t145 = (v6958 * v6906)
  t146 = (v6965 ^ v6743)
  t147 = concat(0x0, ((v6991 == 1) ? 0x1 : 0x0))
  t148 = (v6616 ^ v6997)
  t149 = (v6999 * v6997)
  t150 = (v7010 >> 0x3c)
  t151 = (v7019 >> 0x20)
  t152 = zext<?>(v7030)
  t153 = (v7023 >> (zext<64>(extract<7:0>(v7012)) & 0x3f))
  t154 = zext<?>(v7041)
  t155 = zext<?>(v7044)
  t156 = (v7033 ^ v7006)
  t157 = (v7063 * v6997)
  t158 = (v7070 ^ v6743)
  t159 = (v7092 - v6852)
  t160 = (v7094 - v6024)
  t161 = (v7118 - v6893)
  t162 = (v7134 + v7126)
  t163 = (v6862 + v2792)
  t164 = (v7144 + v6893)
  t165 = (v7160 + v7152)
  t166 = (v7136 * v7045)
  t167 = (v7170 + v7200)
  t168 = (v7703 & v7705)
  t169 = (v7707 + v7707)
  t170 = (v7701 + v7705)
  t171 = (v7722 - v7714)
  t172 = (v7705 >> 0x25)
  t173 = (v7745 >> 0x25)
  t174 = zext<?>(v7754)
  t175 = (v7792 - v7782)
  t176 = (v7802 * v7794)
  t177 = (v7734 & v7808)
  t178 = (v7724 & v7808)
  t179 = (v7736 >> 0x26)
  t180 = (v7701 >> 0x26)
  t181 = zext<?>(v7846)
  t182 = (v7726 & v7808)
  t183 = zext<?>(v7870)
  t184 = (v7871 << 0x26)
  t185 = (v7855 - v7782)
  t186 = (v7886 + v7879)
  t187 = (v7894 - v7804)
  t188 = (v7794 - v7804)
  t189 = (v7916 - v7912)
  t190 = (v7953 - v7804)
  t191 = (v7993 - v7912)
  t192 = (v8009 + v8001)
  t193 = (v7790 * v8019)
  t194 = (v8021 - v7782)
  t195 = (v8025 - v7804)
  t196 = (v8041 + v7778)
  t197 = (v8057 - v7912)
  t198 = (v8049 + v7912)
  t199 = (v8065 - v8091)
  t200 = (v8081 + v8091)
  t201 = (v8095 * v8111)
  t202 = (v8103 + v8113)
  t203 = (v8125 * v8127)
  t204 = (v8151 | v8153)
  t205 = (v8177 - v8169)
  t206 = (v8179 * v8162)
  t207 = (v8127 & v8208)
  t208 = (v8210 - v8169)
  t209 = (v8217 + v8225)
  t210 = (v8169 + v8187)
  t211 = (v8227 - v8187)
  t212 = (v8187 + v8147)
  t213 = (v8135 - v8251)
  t214 = (v8235 + v8267)
  t215 = (v8259 - v8267)
  t216 = (v8279 * v8111)
  t217 = (v8287 + v8271)
  t218 = (v8353 | v8153)
  t219 = (v8384 * v8375)
  t220 = (v8401 - v8386)
  t221 = (v8417 * v8111)
  t222 = (v8425 + v8409)
  t223 = (v8462 & v8464)
  t224 = (v8452 & v8464)
  t225 = (v8480 >> 0x26)
  t226 = zext<?>(v8500)
  t227 = zext<?>(v8516)
  t228 = zext<?>(v8542)
  t229 = (v8543 << 0x26)
  t230 = (v8576 | v8111)
  t231 = (v8578 | v3568)
  t232 = (v8594 | v8364)
  t233 = (v8673 * v5827)
  t234 = (v8712 - v8675)
  t235 = (v8657 + v8675)
  t236 = (v8745 - v8675)
  t237 = (v8753 - v8675)
  t238 = (v8761 + v8728)
  t239 = (v8769 - v8728)
  t240 = (v8777 - v8728)
  t241 = (v8785 + v8811)
  t242 = (v8801 - v8811)
  t243 = (v8823 * v8111)
  t244 = (v8831 + v8815)
  t245 = (v8843 | v8111)
  t246 = (v8870 * v8852)
  t247 = (v8876 + v8872)
  t248 = (v8878 * v3039)
  t249 = (v8899 - v8901)
  t250 = (v8903 * v8601)
  t251 = (v8911 + v8901)
  t252 = (v8925 | v8809)
  t253 = (v8979 | v6209)
  t254 = concat(0x0, ((v8986 == 1) ? 0x1 : 0x0))
  t255 = zext<?>(v9071)
  t256 = zext<?>(v9074)
  t257 = zext<?>(v9091)
  t258 = zext<?>(v9108)
  t259 = (v9132 * v9125)
  t260 = (v9140 + v9134)
  t261 = (v8482 - v8901)
  t262 = (v9165 * v8601)
  t263 = (v9173 + v8901)
  t264 = (v9196 * v3078)
  t265 = (v9198 * v8852)
  t266 = (v9202 + v5503)
  t267 = (v9225 * v9138)
  t268 = (v9231 + v9227)
  t269 = (v9233 * v3091)
  t270 = (v9256 * v9258)
  t271 = (v9276 | v9278)
  t272 = (v9280 * v9266)
  t273 = -(v9291)
  t274 = (v9322 - v9291)
  t275 = (v9324 + v9315)
  t276 = (v9260 - v9291)
  t277 = (v9340 - v9309)
  t278 = (v9332 - v9309)
  t279 = (v9378 + v9370)
  t280 = (v9291 + v9309)
  t281 = (v9309 + v9287)
  t282 = (v9266 - v9390)
  t283 = (v9406 + v9424)
  t284 = (v9414 - v9424)
  t285 = (v9436 * v9444)
  t286 = (v9446 + v9428)
  t287 = (v9469 + v5856)
  t288 = (v9471 * v9278)
  t289 = (v9483 - v9479)
  t290 = (v9493 + v9485)
  t291 = (v9515 - v9507)
  t292 = (v9525 + v9517)
  t293 = (v9539 - v9507)
  t294 = (v9559 + v9557)
  t295 = (v9507 + v2792)
  t296 = (v9585 + v9577)
  t297 = (v9561 * v9444)
  t298 = (v9587 + v9595)
  t299 = (v9630 * v9278)
  t300 = (v9613 - v9638)
  t301 = (v9650 + v9642)
  t302 = (v9642 - v9660)
  t303 = (v9672 + v9664)
  t304 = (v9694 + v9686)
  t305 = (v9686 - v9704)
  t306 = (v9714 + v9708)
  t307 = (v9722 * v9599)
  t308 = (v9734 + v9638)
  t309 = (v9742 + v9660)
  t310 = (v9758 + v9704)
  t311 = (v9766 + v9730)
  t312 = (v9782 + v9774)
  t313 = (v9784 + v7252)
  t314 = extract<63:56>(v2048)
  t315 = extract<55:48>(v2048)
  t316 = extract<47:40>(v2048)
  t317 = extract<39:32>(v2048)
  t318 = extract<31:24>(v2048)
  t319 = extract<23:16>(v2048)
  t320 = extract<15:8>(v2048)
  t321 = extract<63:56>(v2050)
  t322 = extract<55:48>(v2050)
  t323 = extract<47:40>(v2050)
  t324 = extract<39:32>(v2050)
  t325 = extract<31:24>(v2050)
  t326 = extract<23:16>(v2050)
  t327 = extract<15:8>(v2050)
  t328 = extract<63:56>(v2054)
  t329 = extract<55:48>(v2054)
  t330 = extract<47:40>(v2054)
  t331 = extract<39:32>(v2054)
  t332 = extract<31:24>(v2054)
  t333 = extract<23:16>(v2054)
  t334 = extract<15:8>(v2054)
  t335 = extract<63:56>(v2058)
  t336 = extract<55:48>(v2058)
  t337 = extract<47:40>(v2058)
  t338 = extract<39:32>(v2058)
  t339 = extract<31:24>(v2058)
  t340 = extract<23:16>(v2058)
  t341 = extract<15:8>(v2058)
  t342 = extract<63:56>(v2056)
  t343 = extract<55:48>(v2056)
  t344 = extract<47:40>(v2056)
  t345 = extract<39:32>(v2056)
  t346 = extract<31:24>(v2056)
  t347 = extract<23:16>(v2056)
  t348 = extract<15:8>(v2056)
  t349 = extract<63:56>(v2051)
  t350 = extract<55:48>(v2051)
  t351 = extract<47:40>(v2051)
  t352 = extract<39:32>(v2051)
  t353 = extract<31:24>(v2051)
  t354 = extract<23:16>(v2051)
  t355 = extract<15:8>(v2051)
  t356 = extract<63:56>(v2053)
  t357 = extract<55:48>(v2053)
  t358 = extract<47:40>(v2053)
  t359 = extract<39:32>(v2053)
  t360 = extract<31:24>(v2053)
  t361 = extract<23:16>(v2053)
  t362 = extract<15:8>(v2053)
  t363 = extract<63:56>(v2055)
  t364 = extract<55:48>(v2055)
  t365 = extract<47:40>(v2055)
  t366 = extract<39:32>(v2055)
  t367 = extract<31:24>(v2055)
  t368 = extract<23:16>(v2055)
  t369 = extract<15:8>(v2055)
  t370 = extract<63:56>(v2057)
  t371 = extract<55:48>(v2057)
  t372 = extract<47:40>(v2057)
  t373 = extract<39:32>(v2057)
  t374 = extract<31:24>(v2057)
  t375 = extract<23:16>(v2057)
  t376 = extract<15:8>(v2057)
  t377 = extract<63:56>(v2403)
  t378 = extract<55:48>(v2403)
  t379 = extract<47:40>(v2403)
  t380 = extract<39:32>(v2403)
  t381 = extract<31:24>(v2403)
  t382 = extract<23:16>(v2403)
  t383 = extract<15:8>(v2403)
  t384 = extract<63:56>(v2059)
  t385 = extract<55:48>(v2059)
  t386 = extract<47:40>(v2059)
  t387 = extract<39:32>(v2059)
  t388 = extract<31:24>(v2059)
  t389 = extract<23:16>(v2059)
  t390 = extract<15:8>(v2059)
  t391 = extract<63:56>(v2049)
  t392 = extract<55:48>(v2049)
  t393 = extract<47:40>(v2049)
  t394 = extract<39:32>(v2049)
  t395 = extract<31:24>(v2049)
  t396 = extract<23:16>(v2049)
  t397 = extract<15:8>(v2049)
  t398 = extract<63:56>(v2805)
  t399 = extract<55:48>(v2805)
  t400 = extract<47:40>(v2805)
  t401 = extract<39:32>(v2805)
  t402 = extract<31:24>(v2805)
  t403 = extract<23:16>(v2805)
  t404 = extract<15:8>(v2805)
  t405 = extract<63:56>(v2818)
  t406 = extract<55:48>(v2818)
  t407 = extract<47:40>(v2818)
  t408 = extract<39:32>(v2818)
  t409 = extract<31:24>(v2818)
  t410 = extract<23:16>(v2818)
  t411 = extract<15:8>(v2818)
  t412 = extract<63:56>(v2987)
  t413 = extract<55:48>(v2987)
  t414 = extract<47:40>(v2987)
  t415 = extract<39:32>(v2987)
  t416 = extract<31:24>(v2987)
  t417 = extract<23:16>(v2987)
  t418 = extract<15:8>(v2987)
  t419 = extract<63:56>(v3013)
  t420 = extract<55:48>(v3013)
  t421 = extract<47:40>(v3013)
  t422 = extract<39:32>(v3013)
  t423 = extract<31:24>(v3013)
  t424 = extract<23:16>(v3013)
  t425 = extract<15:8>(v3013)
  t426 = extract<63:56>(v3039)
  t427 = extract<55:48>(v3039)
  t428 = extract<47:40>(v3039)
  t429 = extract<39:32>(v3039)
  t430 = extract<31:24>(v3039)
  t431 = extract<23:16>(v3039)
  t432 = extract<15:8>(v3039)
  t433 = extract<63:56>(v3065)
  t434 = extract<55:48>(v3065)
  t435 = extract<47:40>(v3065)
  t436 = extract<39:32>(v3065)
  t437 = extract<31:24>(v3065)
  t438 = extract<23:16>(v3065)
  t439 = extract<15:8>(v3065)
  t440 = extract<63:56>(v3078)
  t441 = extract<55:48>(v3078)
  t442 = extract<47:40>(v3078)
  t443 = extract<39:32>(v3078)
  t444 = extract<31:24>(v3078)
  t445 = extract<23:16>(v3078)
  t446 = extract<15:8>(v3078)
  t447 = extract<63:56>(v3091)
  t448 = extract<55:48>(v3091)
  t449 = extract<47:40>(v3091)
  t450 = extract<39:32>(v3091)
  t451 = extract<31:24>(v3091)
  t452 = extract<23:16>(v3091)
  t453 = extract<15:8>(v3091)
  t454 = extract<63:56>(v3104)
  t455 = extract<55:48>(v3104)
  t456 = extract<47:40>(v3104)
  t457 = extract<39:32>(v3104)
  t458 = extract<31:24>(v3104)
  t459 = extract<23:16>(v3104)
  t460 = extract<15:8>(v3104)
  t461 = extract<31:0>(v5462)
  t462 = extract<31:0>(v5518)
  t463 = extract<31:0>(v5592)
  t464 = extract<63:56>(v5503)
  t465 = extract<55:48>(v5503)
  t466 = extract<47:40>(v5503)
  t467 = extract<39:32>(v5503)
  t468 = extract<31:24>(v5503)
  t469 = extract<23:16>(v5503)
  t470 = extract<15:8>(v5503)
  t471 = extract<31:0>(v5716)
  t472 = (v5755 - v5762)
  t473 = extract<31:0>(v5798)
  t474 = (extract<31:0>(v5781) & extract<31:0>(v5684))
  t475 = extract<63:56>(v5827)
  t476 = extract<55:48>(v5827)
  t477 = extract<47:40>(v5827)
  t478 = extract<39:32>(v5827)
  t479 = extract<31:24>(v5826)
  t480 = extract<23:16>(v5826)
  t481 = extract<15:8>(v5826)
  t482 = extract<63:56>(v5856)
  t483 = extract<55:48>(v5856)
  t484 = extract<47:40>(v5856)
  t485 = extract<39:32>(v5856)
  t486 = extract<31:24>(v5856)
  t487 = extract<23:16>(v5856)
  t488 = extract<15:8>(v5856)
  t489 = extract<31:0>(v5928)
  t490 = extract<63:56>(v6024)
  t491 = extract<55:48>(v6024)
  t492 = extract<47:40>(v6024)
  t493 = extract<39:32>(v6024)
  t494 = extract<31:24>(v6024)
  t495 = extract<23:16>(v6024)
  t496 = extract<15:8>(v6024)
  t497 = extract<63:56>(v5953)
  t498 = extract<55:48>(v5953)
  t499 = extract<47:40>(v5953)
  t500 = extract<39:32>(v5953)
  t501 = extract<31:24>(v5953)
  t502 = extract<23:16>(v5953)
  t503 = extract<15:8>(v5953)
  t504 = extract<31:0>(v6099)
  t505 = extract<31:0>(v6161)
  t506 = extract<63:56>(v6209)
  t507 = extract<55:48>(v6209)
  t508 = extract<47:40>(v6209)
  t509 = extract<39:32>(v6209)
  t510 = extract<31:24>(v6209)
  t511 = extract<23:16>(v6209)
  t512 = extract<15:8>(v6209)
  t513 = extract<31:0>(v6246)
  t514 = ((v6330 == 1) ? 0x1 : 0x0)
  t515 = extract<31:0>(v6332)
  t516 = extract<31:0>(v6358)
  t517 = extract<63:56>(v6421)
  t518 = extract<55:48>(v6421)
  t519 = extract<47:40>(v6421)
  t520 = extract<39:32>(v6421)
  t521 = extract<31:24>(v6421)
  t522 = extract<23:16>(v6421)
  t523 = extract<15:8>(v6421)
  t524 = (extract<31:0>(v6455) & 0x1)
  t525 = extract<31:0>(v6633)
  t526 = extract<31:0>(v6708)
  t527 = extract<31:0>(v6780)
  t528 = extract<31:0>(v6923)
  t529 = (v6969 - v6976)
  t530 = extract<31:0>(v7012)
  t531 = (((v6902 == 1) ? 0x1 : 0x0) & 0x1)
  t532 = zext<?>(v7040)
  t533 = (extract<31:0>(v6995) & v7041)
  t534 = extract<63:56>(v7045)
  t535 = extract<55:48>(v7045)
  t536 = extract<47:40>(v7045)
  t537 = extract<39:32>(v7045)
  t538 = extract<31:24>(v7044)
  t539 = extract<23:16>(v7044)
  t540 = extract<15:8>(v7044)
  t541 = extract<63:56>(v7074)
  t542 = extract<55:48>(v7074)
  t543 = extract<47:40>(v7074)
  t544 = extract<39:32>(v7074)
  t545 = extract<31:24>(v7074)
  t546 = extract<23:16>(v7074)
  t547 = extract<15:8>(v7074)
  t548 = extract<63:56>(v7252)
  t549 = extract<55:48>(v7252)
  t550 = extract<47:40>(v7252)
  t551 = extract<39:32>(v7252)
  t552 = extract<31:24>(v7252)
  t553 = extract<23:16>(v7252)
  t554 = extract<15:8>(v7252)
  t555 = (extract<31:0>(v7747) & extract<31:0>(v7738))
  t556 = (v7817 - v7810)
  t557 = ((extract<31:0>(v7831) + extract<31:0>(v7824)) + zext<?>(v7840))
  t558 = (v7817 - v7855)
  t559 = (v7846 - (v7754 + zext<?>(v7864)))
  t560 = extract<31:0>(v8484)
  t561 = (v8473 - v8466)
  t562 = (extract<31:0>(v8484) + zext<?>(v8510))
  t563 = (v8516 - (v8500 + zext<?>(v8536)))
  t564 = extract<63:56>(v8558)
  t565 = extract<55:48>(v8558)
  t566 = extract<47:40>(v8558)
  t567 = extract<39:32>(v8558)
  t568 = extract<31:24>(v8558)
  t569 = extract<23:16>(v8558)
  t570 = extract<15:8>(v8558)
  t571 = extract<63:56>(v8601)
  t572 = extract<55:48>(v8601)
  t573 = extract<47:40>(v8601)
  t574 = extract<39:32>(v8601)
  t575 = extract<31:24>(v8601)
  t576 = extract<23:16>(v8601)
  t577 = extract<15:8>(v8601)
  t578 = extract<63:56>(v8852)
  t579 = extract<55:48>(v8852)
  t580 = extract<47:40>(v8852)
  t581 = extract<39:32>(v8852)
  t582 = extract<31:24>(v8852)
  t583 = extract<23:16>(v8852)
  t584 = extract<15:8>(v8852)
  t585 = extract<63:56>(v8990)
  t586 = extract<55:48>(v8990)
  t587 = extract<47:40>(v8990)
  t588 = extract<39:32>(v8990)
  t589 = extract<31:24>(v8990)
  t590 = extract<23:16>(v8990)
  t591 = extract<15:8>(v8990)
  t592 = extract<63:56>(v8117)
  t593 = extract<55:48>(v8117)
  t594 = extract<47:40>(v8117)
  t595 = extract<39:32>(v8117)
  t596 = extract<31:24>(v8117)
  t597 = extract<23:16>(v8117)
  t598 = extract<15:8>(v8117)
  t599 = extract<63:56>(v8291)
  t600 = extract<55:48>(v8291)
  t601 = extract<47:40>(v8291)
  t602 = extract<39:32>(v8291)
  t603 = extract<31:24>(v8291)
  t604 = extract<23:16>(v8291)
  t605 = extract<15:8>(v8291)
  t606 = extract<63:56>(v8429)
  t607 = extract<55:48>(v8429)
  t608 = extract<47:40>(v8429)
  t609 = extract<39:32>(v8429)
  t610 = extract<31:24>(v8429)
  t611 = extract<23:16>(v8429)
  t612 = extract<15:8>(v8429)
  t613 = extract<63:56>(v8923)
  t614 = extract<55:48>(v8923)
  t615 = extract<47:40>(v8923)
  t616 = extract<39:32>(v8923)
  t617 = extract<31:24>(v8923)
  t618 = extract<23:16>(v8923)
  t619 = extract<15:8>(v8923)
  t620 = extract<63:56>(v8835)
  t621 = extract<55:48>(v8835)
  t622 = extract<47:40>(v8835)
  t623 = extract<39:32>(v8835)
  t624 = extract<31:24>(v8835)
  t625 = extract<23:16>(v8835)
  t626 = extract<15:8>(v8835)
  t627 = extract<63:56>(v8886)
  t628 = extract<55:48>(v8886)
  t629 = extract<47:40>(v8886)
  t630 = extract<39:32>(v8886)
  t631 = extract<31:24>(v8886)
  t632 = extract<23:16>(v8886)
  t633 = extract<15:8>(v8886)
  t634 = (v9071 & extract<31:0>(v9069))
  t635 = (0x1 | v9074)
  t636 = (0x1 | v9091)
  t637 = extract<63:56>(v9177)
  t638 = extract<55:48>(v9177)
  t639 = extract<47:40>(v9177)
  t640 = extract<39:32>(v9177)
  t641 = extract<31:24>(v9177)
  t642 = extract<23:16>(v9177)
  t643 = extract<15:8>(v9177)
  t644 = extract<63:56>(v9206)
  t645 = extract<55:48>(v9206)
  t646 = extract<47:40>(v9206)
  t647 = extract<39:32>(v9206)
  t648 = extract<31:24>(v9206)
  t649 = extract<23:16>(v9206)
  t650 = extract<15:8>(v9206)
  t651 = extract<63:56>(v9241)
  t652 = extract<55:48>(v9241)
  t653 = extract<47:40>(v9241)
  t654 = extract<39:32>(v9241)
  t655 = extract<31:24>(v9241)
  t656 = extract<23:16>(v9241)
  t657 = extract<15:8>(v9241)
  t658 = extract<63:56>(v9450)
  t659 = extract<55:48>(v9450)
  t660 = extract<47:40>(v9450)
  t661 = extract<39:32>(v9450)
  t662 = extract<31:24>(v9450)
  t663 = extract<23:16>(v9450)
  t664 = extract<15:8>(v9450)
  t665 = extract<63:56>(v9601)
  t666 = extract<55:48>(v9601)
  t667 = extract<47:40>(v9601)
  t668 = extract<39:32>(v9601)
  t669 = extract<31:24>(v9601)
  t670 = extract<23:16>(v9601)
  t671 = extract<15:8>(v9601)
  t672 = extract<7:0>(v9860)
  t673 = (0x2 * extract<7:0>(v9860))
  t674 = (0x3 * extract<7:0>(v9860))
  t675 = (0x4 * extract<7:0>(v9860))
  t676 = (0x5 * extract<7:0>(v9860))
  t677 = (0x6 * extract<7:0>(v9860))
  t678 = (0x7 * extract<7:0>(v9860))
  t679 = (0x8 * extract<7:0>(v9860))
  t680 = (0x9 * extract<7:0>(v9860))
  t681 = (0xa * extract<7:0>(v9860))
  t682 = (0xb * extract<7:0>(v9860))
  t683 = (0xc * extract<7:0>(v9860))
  t684 = (0xd * extract<7:0>(v9860))
  t685 = (0xe * extract<7:0>(v9860))
  t686 = (0xf * extract<7:0>(v9860))
  t687 = (0x10 * extract<7:0>(v9860))
  t688 = (0x11 * extract<7:0>(v9860))
  t689 = (0x12 * extract<7:0>(v9860))
  t690 = (0x13 * extract<7:0>(v9860))
  t691 = (0x14 * extract<7:0>(v9860))
  t692 = (0x15 * extract<7:0>(v9860))
  t693 = (0x16 * extract<7:0>(v9860))
  t694 = (0x17 * extract<7:0>(v9860))
  t695 = (0x18 * extract<7:0>(v9860))
  t696 = (0x19 * extract<7:0>(v9860))
  t697 = (0x1a * extract<7:0>(v9860))
  t698 = (0x1b * extract<7:0>(v9860))
  t699 = (0x1c * extract<7:0>(v9860))
  t700 = (0x1d * extract<7:0>(v9860))
  t701 = (0x1e * extract<7:0>(v9860))
  t702 = (0x1f * extract<7:0>(v9860))
  t703 = (0x20 * extract<7:0>(v9860))
  t704 = (0x21 * extract<7:0>(v9860))
  t705 = (0x22 * extract<7:0>(v9860))
  t706 = (0x23 * extract<7:0>(v9860))
  t707 = (0x24 * extract<7:0>(v9860))
  t708 = (0x25 * extract<7:0>(v9860))
  t709 = (0x26 * extract<7:0>(v9860))
  t710 = (0x27 * extract<7:0>(v9860))
  t711 = (0x28 * extract<7:0>(v9860))
  t712 = (0x29 * extract<7:0>(v9860))
  t713 = (0x2a * extract<7:0>(v9860))
  t714 = (0x2b * extract<7:0>(v9860))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425e31b6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c52de1: mov rbp, rsp
    rbp = v2770;

    // 0x141c52deb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141c52df6: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141c52e02: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141c52e0e: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141c52e4c: mov r8, rsi
    r8 = v2885;

    // 0x141c52e53: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141c52e66: mov rcx, r13
    rcx = v2913;

    // 0x141c52e8c: imul rdx, r8
    rdx = v2946;

    // 0x141c52e96: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141c52ea2: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141c52eb1: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141c52ec0: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141c52ecf: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141c52eed: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141c52efc: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141c52f0b: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141c52f1a: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141c52f3a: mov rcx, rax
    rcx = v3119;

    // 0x141c52f4a: or rcx, rax
    rcx = v3141;

    // 0x141c52f64: mov r8, rcx
    r8 = v3163;

    // 0x141c52f67: mov rsi, rcx
    rsi = v3163;

    // 0x141c52f71: mov rax, r8
    rax = v3183;

    // 0x141c52f87: mov rdx, r8
    rdx = v3183;

    // 0x141c52f8d: shr rdx, cl
    rdx = v3224;

    // 0x141c52fa2: mov rbx, rsi
    rbx = v3174;

    // 0x141c52fa5: mov r9, rsi
    r9 = v3174;

    // 0x141c52faf: mov rax, rbx
    rax = v3264;

    // 0x141c52fb6: mov r14, rbx
    r14 = v3264;

    // 0x141c52fbc: shr r14, cl
    r14 = v3277;

    // 0x141c52fdc: mov r8, rsi
    r8 = v3174;

    // 0x141c52fea: mov rax, r8
    rax = v3341;

    // 0x141c52ff1: mov rbx, r8
    rbx = v3341;

    // 0x141c52ffb: shr rbx, cl
    rbx = v3354;

    // 0x141c5301a: mov rdi, r14
    rdi = v3308;

    // 0x141c53042: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3000;

    // 0x141c5307a: mov rax, r9
    rax = v3494;

    // 0x141c53088: mov r12, r9
    r12 = v3494;

    // 0x141c5308e: shr r12, cl
    r12 = v3518;

    // 0x141c530bc: mov rcx, rsi
    rcx = v3472;

    // 0x141c530c6: imul rax, rcx
    rax = v3590;

    // 0x141c530ca: mov rsi, rcx
    rsi = v3583;

    // 0x141c530dc: mov rdi, qword ptr [rbp - 8]
    rdi = v2885;

    // 0x141c530e0: imul rbx, rdi
    rbx = v3614;

    // 0x141c53106: mov r8, qword ptr [rbp - 0x10]
    r8 = v2831;

    // 0x141c53120: imul rdx, rsi
    rdx = v3688;

    // 0x141c53124: mov rbx, rsi
    rbx = v3596;

    // 0x141c53134: imul rcx, rdi
    rcx = v3721;

    // 0x141c5315a: mov rsi, r8
    rsi = v3669;

    // 0x141c53160: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2917;

    // 0x141c53194: imul rcx, rdx
    rcx = v3795;

    // 0x141c53198: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2900;

    // 0x141c531cb: mov r12, rcx
    r12 = v3872;

    // 0x141c531ce: mov r11, rcx
    r11 = v3872;

    // 0x141c531e2: mov r8, rax
    r8 = v3868;

    // 0x141c531e5: mov rdx, rax
    rdx = v3868;

    // 0x141c531e8: xor r8, rdi
    r8 = v3923;

    // 0x141c531ef: mov rax, r8
    rax = v3936;

    // 0x141c53201: mov r9, r8
    r9 = v3936;

    // 0x141c5322a: mov rax, rdx
    rax = v3927;

    // 0x141c5322d: mov r15, rdx
    r15 = v3927;

    // 0x141c53230: xor rax, r12
    rax = v4000;

    // 0x141c53237: mov rdx, rax
    rdx = v4013;

    // 0x141c5323e: mov r13, rax
    r13 = v4013;

    // 0x141c53278: imul r10, rbx
    r10 = v4087;

    // 0x141c5327f: mov r11, r9
    r11 = v4053;

    // 0x141c532ab: mov rsi, r15
    rsi = v4004;

    // 0x141c532b2: xor rsi, r13
    rsi = v4137;

    // 0x141c532b9: mov r9, rsi
    r9 = v4159;

    // 0x141c532c0: mov rax, rsi
    rax = v4159;

    // 0x141c5330a: mov r9, r15
    r9 = v4004;

    // 0x141c5330d: xor r9, rsi
    r9 = v4258;

    // 0x141c53314: mov rax, r9
    rax = v4269;

    // 0x141c5331b: mov r13, r9
    r13 = v4269;

    // 0x141c53376: add rax, r14
    rax = v4388;

    // 0x141c5337c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3882;

    // 0x141c5338d: imul rax, qword ptr [rbp - 8]
    rax = v4416;

    // 0x141c5339c: imul rdi, qword ptr [rbp - 0x30]
    rdi = v4444;

    // 0x141c533bc: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2831;

    // 0x141c533c3: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3872;

    // 0x141c533c7: mov rax, rsi
    rax = v4495;

    // 0x141c533ea: mov r10, rsi
    r10 = v4526;

    // 0x141c533f7: mov r9, r13
    r9 = v4482;

    // 0x141c533fa: xor r9, rsi
    r9 = v4536;

    // 0x141c53401: mov rax, r9
    rax = v4547;

    // 0x141c53408: mov r11, r9
    r11 = v4547;

    // 0x141c53436: mov r10, r13
    r10 = v4482;

    // 0x141c53439: xor r10, r9
    r10 = v4603;

    // 0x141c53440: mov rax, r10
    rax = v4614;

    // 0x141c53447: mov rbx, r10
    rbx = v4614;

    // 0x141c5347e: mov r10, r13
    r10 = v4482;

    // 0x141c53485: xor r10, r9
    r10 = v4687;

    // 0x141c5348c: mov rax, r10
    rax = v4709;

    // 0x141c53493: mov r11, r10
    r11 = v4709;

    // 0x141c534be: imul r15, qword ptr [rbp - 0x48]
    r15 = v4509;

    // 0x141c534d7: mov r10, r13
    r10 = v4482;

    // 0x141c534da: xor r10, r9
    r10 = v4800;

    // 0x141c534e1: mov rax, r10
    rax = v4811;

    // 0x141c534e8: mov r13, r10
    r13 = v4811;

    // 0x141c5353c: add rax, r8
    rax = v4933;

    // 0x141c5353f: mov r10, qword ptr [rbp - 8]
    r10 = v2885;

    // 0x141c53543: imul rax, r10
    rax = v4941;

    // 0x141c53551: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2831;

    // 0x141c53572: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3820;

    // 0x141c53576: imul rdx, rsi
    rdx = v4984;

    // 0x141c5359a: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3026;

    // 0x141c535a1: mov rcx, rdi
    rcx = v5048;

    // 0x141c535b2: mov rax, rcx
    rax = v5052;

    // 0x141c535b8: mov r8, rax
    r8 = v5063;

    // 0x141c535d0: imul r12, r10
    r12 = v5072;

    // 0x141c535ee: add rax, r8
    rax = v5068;

    // 0x141c535f3: mov rcx, rax
    rcx = v5112;

    // 0x141c53607: add rcx, rcx
    rcx = v5153;

    // 0x141c53610: lea r8, [rax + r10]
    r8 = v5168;

    // 0x141c53624: add rcx, rax
    rcx = v5112;

    // 0x141c5364a: mov rax, rdx
    rax = v5144;

    // 0x141c5368d: mov rdi, rax
    rdi = v5345;

    // 0x141c53690: imul r8, rsi
    r8 = v5335;

    // 0x141c5369e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3174;

    // 0x141c536a9: mov rax, rcx
    rax = v5370;

    // 0x141c536b0: mov r12, rcx
    r12 = v5370;

    // 0x141c536b3: mov rsi, rcx
    rsi = v5370;

    // 0x141c536bb: shr r12, cl
    r12 = v5383;

    // 0x141c536de: imul rax, qword ptr [rbp - 0xb0]
    rax = t1;

    // 0x141c536f0: mov r14, rax
    r14 = v5439;

    // 0x141c536f3: mov r9, rax
    r9 = v5439;

    // 0x141c536f6: xor r14, r8
    r14 = t2;

    // 0x141c536f9: imul r14, r8
    r14 = t3;

    // 0x141c536fd: mov rax, r14
    rax = v5456;

    // 0x141c53700: shr rax, 0x3c
    rax = t4;

    // 0x141c53704: mov r10, r14
    r10 = v5456;

    // 0x141c5370b: shr r10, cl
    r10 = v5469;

    // 0x141c5370e: mov ecx, eax
    rcx = t5;

    // 0x141c53710: shr r10, cl
    r10 = t6;

    // 0x141c53721: mov rax, r9
    rax = v5447;

    // 0x141c53724: mov r11, r9
    r11 = v5447;

    // 0x141c53727: xor rax, r13
    rax = t7;

    // 0x141c5372a: imul rax, r13
    rax = t8;

    // 0x141c5372e: mov rdx, rax
    rdx = v5512;

    // 0x141c53731: shr rdx, 0x3c
    rdx = t9;

    // 0x141c53735: mov r9, rax
    r9 = v5512;

    // 0x141c5373a: shr r9, cl
    r9 = v5525;

    // 0x141c5373d: mov ecx, edx
    rcx = t10;

    // 0x141c5373f: shr r9, cl
    r9 = t11;

    // 0x141c53742: xor r10, r14
    r10 = t12;

    // 0x141c53745: imul r10, r8
    r10 = t13;

    // 0x141c53749: xor r9, rax
    r9 = t14;

    // 0x141c5374c: imul r9, r13
    r9 = t15;

    // 0x141c53750: xor r9, r10
    r9 = t16;

    // 0x141c5375d: mov r8, r11
    r8 = v5503;

    // 0x141c53760: xor r8, rdx
    r8 = t17;

    // 0x141c53763: imul r8, rdx
    r8 = t18;

    // 0x141c53767: mov rax, r8
    rax = v5586;

    // 0x141c5376a: shr rax, 0x3c
    rax = t19;

    // 0x141c5376e: mov r14, r8
    r14 = v5586;

    // 0x141c53773: shr r14, cl
    r14 = v5599;

    // 0x141c53776: mov ecx, eax
    rcx = t20;

    // 0x141c53778: shr r14, cl
    r14 = t21;

    // 0x141c53785: xor rax, r9
    rax = t22;

    // 0x141c53788: xor r14, r8
    r14 = t23;

    // 0x141c5378b: imul r14, rdx
    r14 = t24;

    // 0x141c5378f: xor r14, r10
    r14 = t25;

    // 0x141c5379c: xor rcx, r14
    rcx = t26;

    // 0x141c537ac: imul r14, qword ptr [rbp - 0x48]
    r14 = v5658;

    // 0x141c537b4: or rcx, rax
    rcx = t27;

    // 0x141c537b7: sete r8b
    r8 = t28;

    // 0x141c537c5: mov r9, r11
    r9 = v5503;

    // 0x141c537c8: mov rdx, r11
    rdx = v5503;

    // 0x141c537d2: xor r9, rdi
    r9 = t29;

    // 0x141c537d5: imul r9, rdi
    r9 = t30;

    // 0x141c537d9: mov rax, r9
    rax = v5710;

    // 0x141c537dc: shr rax, 0x3c
    rax = t31;

    // 0x141c537e0: mov r13, r9
    r13 = v5710;

    // 0x141c537e5: shr r13, cl
    r13 = v5723;

    // 0x141c537e8: mov ecx, eax
    rcx = t32;

    // 0x141c537ea: shr r13, cl
    r13 = t33;

    // 0x141c537ed: xor r13, r9
    r13 = t34;

    // 0x141c537f0: imul r13, rdi
    r13 = t35;

    // 0x141c537f4: xor r13, r10
    r13 = t36;

    // 0x141c53806: sete cl
    rcx = t37;

    // 0x141c53809: mov r11, rcx
    r11 = v5779;

    // 0x141c53816: xor rdx, rdi
    rdx = t38;

    // 0x141c53819: imul rdx, rdi
    rdx = t39;

    // 0x141c5381d: mov rax, rdx
    rax = v5792;

    // 0x141c53820: shr rax, 0x3c
    rax = t40;

    // 0x141c53824: mov r13, rdx
    r13 = v5792;

    // 0x141c53829: shr r13, cl
    r13 = v5805;

    // 0x141c5382c: mov ecx, eax
    rcx = t41;

    // 0x141c5382e: shr r13, cl
    r13 = t42;

    // 0x141c53831: and r11d, r8d
    r11 = t43;

    // 0x141c53838: xor r13, rdx
    r13 = t44;

    // 0x141c5383b: imul r13, rdi
    r13 = t45;

    // 0x141c5383f: xor r13, r10
    r13 = t46;

    // 0x141c5384c: mov rax, r13
    rax = v5856;

    // 0x141c5384f: sub rax, r14
    rax = t47;

    // 0x141c5385c: add rsi, rax
    rsi = t48;

    // 0x141c53869: mov r8, qword ptr [rbp - 0x58]
    r8 = v4482;

    // 0x141c5386d: xor r8, rdx
    r8 = v5902;

    // 0x141c53874: mov rax, r8
    rax = v5913;

    // 0x141c5387b: mov r9, r8
    r9 = v5913;

    // 0x141c5387e: mov r10b, byte ptr [rbp - 0x28]
    r10 = t49;

    // 0x141c53882: mov ecx, r10d
    rcx = t50;

    // 0x141c5388d: imul rsi, r11
    rsi = t51;

    // 0x141c53891: add rsi, r14
    rsi = t52;

    // 0x141c538a5: mov rdi, qword ptr [rbp - 8]
    rdi = v2885;

    // 0x141c538b8: sub rcx, rsi
    rcx = t53;

    // 0x141c538c2: imul rcx, rax
    rcx = v6003;

    // 0x141c538ca: mov rax, r9
    rax = v5972;

    // 0x141c538cd: sub rax, rsi
    rax = t54;

    // 0x141c538d0: mov r12, rsi
    r12 = v5953;

    // 0x141c538da: sub rax, rcx
    rax = t55;

    // 0x141c538e7: add r11, rax
    r11 = t56;

    // 0x141c538f4: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2805;

    // 0x141c538fb: mov rsi, r9
    rsi = v6082;

    // 0x141c538fe: xor rsi, rdx
    rsi = t57;

    // 0x141c53901: imul rsi, rdx
    rsi = t58;

    // 0x141c53905: mov rax, rsi
    rax = v6093;

    // 0x141c53908: shr rax, 0x3c
    rax = t59;

    // 0x141c5390c: mov r8, rsi
    r8 = v6093;

    // 0x141c5390f: mov ecx, r10d
    rcx = t60;

    // 0x141c53912: mov ebx, r10d
    rbx = t61;

    // 0x141c53915: shr r8, cl
    r8 = t62;

    // 0x141c53918: mov ecx, eax
    rcx = t63;

    // 0x141c5391a: shr r8, cl
    r8 = t64;

    // 0x141c5391d: xor r8, rsi
    r8 = t65;

    // 0x141c53920: imul r8, rdx
    r8 = t66;

    // 0x141c5392e: mov r14, r9
    r14 = v6082;

    // 0x141c53931: mov r10, r9
    r10 = v6082;

    // 0x141c53934: xor r14, rdx
    r14 = t67;

    // 0x141c53937: imul r14, rdx
    r14 = t68;

    // 0x141c5393b: mov rax, r14
    rax = v6155;

    // 0x141c5393e: shr rax, 0x3c
    rax = t69;

    // 0x141c53942: mov rsi, r14
    rsi = v6155;

    // 0x141c53945: mov ecx, ebx
    rcx = t61;

    // 0x141c53947: shr rsi, cl
    rsi = t70;

    // 0x141c5394a: mov ecx, eax
    rcx = t71;

    // 0x141c5394c: shr rsi, cl
    rsi = t72;

    // 0x141c5394f: xor rsi, r14
    rsi = t73;

    // 0x141c53952: imul rsi, rdx
    rsi = t74;

    // 0x141c53956: xor r8, rsi
    r8 = t75;

    // 0x141c53963: xor rax, r8
    rax = t76;

    // 0x141c53966: mov r9, rax
    r9 = v6209;

    // 0x141c5397a: mov r8, r10
    r8 = v6146;

    // 0x141c5397d: xor r8, rdx
    r8 = t77;

    // 0x141c53980: imul r8, rdx
    r8 = t78;

    // 0x141c53984: mov rax, r8
    rax = v6240;

    // 0x141c53987: shr rax, 0x3c
    rax = t79;

    // 0x141c5398b: mov r14, r8
    r14 = v6240;

    // 0x141c5398e: mov ecx, ebx
    rcx = t61;

    // 0x141c53990: shr r14, cl
    r14 = t80;

    // 0x141c53993: mov ecx, eax
    rcx = t81;

    // 0x141c53995: shr r14, cl
    r14 = t82;

    // 0x141c53998: xor r14, r8
    r14 = t83;

    // 0x141c5399b: imul r14, rdx
    r14 = t84;

    // 0x141c5399f: mov rax, qword ptr [rbp - 0x18]
    rax = v4886;

    // 0x141c539ad: xor r14, rsi
    r14 = t85;

    // 0x141c539bc: xor r8, r14
    r8 = t86;

    // 0x141c539bf: sete al
    rax = t87;

    // 0x141c539d2: mov r14, r10
    r14 = v6146;

    // 0x141c539d5: xor r14, rdx
    r14 = t88;

    // 0x141c539d8: imul r14, rdx
    r14 = t89;

    // 0x141c539dc: mov rax, r14
    rax = v6352;

    // 0x141c539df: shr rax, 0x3c
    rax = t90;

    // 0x141c539e3: mov r13, r14
    r13 = v6352;

    // 0x141c539e6: mov ecx, ebx
    rcx = t61;

    // 0x141c539e8: shr r13, cl
    r13 = t91;

    // 0x141c539eb: mov ecx, eax
    rcx = t92;

    // 0x141c539ed: shr r13, cl
    r13 = t93;

    // 0x141c539fa: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5407;

    // 0x141c53a05: xor r13, r14
    r13 = t94;

    // 0x141c53a08: imul r13, rdx
    r13 = t95;

    // 0x141c53a0c: xor r13, rsi
    r13 = t96;

    // 0x141c53a19: xor rax, r13
    rax = t97;

    // 0x141c53a23: or r8, r9
    r8 = t98;

    // 0x141c53a26: or r8, rax
    r8 = t99;

    // 0x141c53a2e: setne al
    rax = t100;

    // 0x141c53a31: and eax, edi
    rax = t101;

    // 0x141c53a4d: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4004;

    // 0x141c53a51: xor rcx, rdx
    rcx = v6490;

    // 0x141c53a58: mov rax, rcx
    rax = v6501;

    // 0x141c53a5f: mov rsi, rcx
    rsi = v6501;

    // 0x141c53a62: mov rdi, rcx
    rdi = v6501;

    // 0x141c53a65: mov ecx, ebx
    rcx = t61;

    // 0x141c53a84: mov rax, rsi
    rax = v6547;

    // 0x141c53a87: sub rax, r12
    rax = t102;

    // 0x141c53a8a: mov r10, qword ptr [rbp - 0x20]
    r10 = v6024;

    // 0x141c53a8e: sub rax, r10
    rax = t103;

    // 0x141c53a98: sub rax, r11
    rax = v6577;

    // 0x141c53aa5: add rbx, rax
    rbx = t104;

    // 0x141c53ab2: mov r12, qword ptr [rbp - 0x50]
    r12 = v2987;

    // 0x141c53ab6: mov r8, r12
    r8 = v6616;

    // 0x141c53ab9: xor r8, rdi
    r8 = t105;

    // 0x141c53abc: imul r8, rdi
    r8 = t106;

    // 0x141c53ac0: mov rsi, r8
    rsi = v6627;

    // 0x141c53ac3: shr rsi, 0x3c
    rsi = t107;

    // 0x141c53ac7: mov r13, qword ptr [rbp - 0x10]
    r13 = v2831;

    // 0x141c53ad2: mov rdx, r8
    rdx = v6627;

    // 0x141c53ad7: shr rdx, cl
    rdx = t108;

    // 0x141c53ada: mov ecx, esi
    rcx = t109;

    // 0x141c53adc: shr rdx, cl
    rdx = t110;

    // 0x141c53adf: xor rdx, r8
    rdx = t111;

    // 0x141c53ae2: imul rdx, rdi
    rdx = t112;

    // 0x141c53af0: mov r8, r12
    r8 = v6616;

    // 0x141c53af3: xor r8, rdi
    r8 = t113;

    // 0x141c53af6: imul r8, rdi
    r8 = t114;

    // 0x141c53afa: mov rsi, r8
    rsi = v6702;

    // 0x141c53afd: shr rsi, 0x3c
    rsi = t115;

    // 0x141c53b01: mov r14, r8
    r14 = v6702;

    // 0x141c53b06: shr r14, cl
    r14 = t116;

    // 0x141c53b09: mov ecx, esi
    rcx = t117;

    // 0x141c53b0b: shr r14, cl
    r14 = t118;

    // 0x141c53b0e: xor r14, r8
    r14 = t119;

    // 0x141c53b11: imul r14, rdi
    r14 = t120;

    // 0x141c53b15: xor rdx, r14
    rdx = t121;

    // 0x141c53b22: xor rdi, rdx
    rdi = t122;

    // 0x141c53b2f: mov r8, r12
    r8 = v6616;

    // 0x141c53b32: xor r8, rdx
    r8 = t123;

    // 0x141c53b35: imul r8, rdx
    r8 = t124;

    // 0x141c53b39: mov rsi, r8
    rsi = v6774;

    // 0x141c53b3c: shr rsi, 0x3c
    rsi = t125;

    // 0x141c53b40: mov r15, r8
    r15 = v6774;

    // 0x141c53b45: shr r15, cl
    r15 = t126;

    // 0x141c53b48: mov ecx, esi
    rcx = t127;

    // 0x141c53b4a: shr r15, cl
    r15 = t128;

    // 0x141c53b4d: xor r15, r8
    r15 = t129;

    // 0x141c53b50: imul r15, rdx
    r15 = t130;

    // 0x141c53b54: xor r15, r14
    r15 = t131;

    // 0x141c53b61: xor rcx, r15
    rcx = t132;

    // 0x141c53b69: mov r9, qword ptr [rbp - 0x30]
    r9 = v3820;

    // 0x141c53b73: lea r13, [r10 + r11]
    r13 = v6575;

    // 0x141c53b77: mov r11, qword ptr [rbp - 0xf0]
    r11 = v5953;

    // 0x141c53b7e: add r13, r11
    r13 = t133;

    // 0x141c53b81: add r13, rbx
    r13 = v6854;

    // 0x141c53b8e: sub rdx, r13
    rdx = t134;

    // 0x141c53b99: imul rdx, rsi
    rdx = v6872;

    // 0x141c53b9d: or rcx, rdi
    rcx = t135;

    // 0x141c53ba0: sete r8b
    r8 = t136;

    // 0x141c53bae: mov rsi, r12
    rsi = v6616;

    // 0x141c53bb1: xor rsi, r10
    rsi = t137;

    // 0x141c53bb4: imul rsi, r10
    rsi = t138;

    // 0x141c53bb8: mov rdi, rsi
    rdi = v6917;

    // 0x141c53bbb: shr rdi, 0x3c
    rdi = t139;

    // 0x141c53bbf: mov r15, rsi
    r15 = v6917;

    // 0x141c53bc4: shr r15, cl
    r15 = t140;

    // 0x141c53bc7: mov ecx, edi
    rcx = t141;

    // 0x141c53bc9: shr r15, cl
    r15 = t142;

    // 0x141c53bcc: and r8b, r9b
    r8 = t143;

    // 0x141c53bcf: xor r15, rsi
    r15 = t144;

    // 0x141c53bd2: imul r15, r10
    r15 = t145;

    // 0x141c53bd6: xor r15, r14
    r15 = t146;

    // 0x141c53be8: sete sil
    rsi = t147;

    // 0x141c53bec: mov r15, rsi
    r15 = v6993;

    // 0x141c53bf9: xor r12, rdi
    r12 = t148;

    // 0x141c53bfc: imul r12, rdi
    r12 = t149;

    // 0x141c53c00: mov rsi, r12
    rsi = v7006;

    // 0x141c53c03: shr rsi, 0x3c
    rsi = t150;

    // 0x141c53c07: mov r10, r12
    r10 = v7006;

    // 0x141c53c0c: shr r10, cl
    r10 = t151;

    // 0x141c53c0f: mov ecx, esi
    rcx = t152;

    // 0x141c53c11: shr r10, cl
    r10 = t153;

    // 0x141c53c14: movzx eax, r8b
    rax = t154;

    // 0x141c53c18: and r15d, eax
    r15 = t155;

    // 0x141c53c1f: xor r10, r12
    r10 = t156;

    // 0x141c53c22: imul r10, rdi
    r10 = t157;

    // 0x141c53c26: xor r10, r14
    r10 = t158;

    // 0x141c53c30: mov rax, r10
    rax = v7074;

    // 0x141c53c33: sub rax, r11
    rax = t159;

    // 0x141c53c36: sub rax, qword ptr [rbp - 0x20]
    rax = t160;

    // 0x141c53c3a: sub rax, qword ptr [rbp - 0xe8]
    rax = v7102;

    // 0x141c53c41: sub rax, rbx
    rax = v7110;

    // 0x141c53c44: sub rax, rdx
    rax = t161;

    // 0x141c53c51: add r8, rax
    r8 = t162;

    // 0x141c53c54: add r13, qword ptr [rbp - 0xe0]
    r13 = t163;

    // 0x141c53c5b: add r13, rdx
    r13 = t164;

    // 0x141c53c68: add rax, r13
    rax = t165;

    // 0x141c53c6b: mov rdx, rax
    rdx = v7162;

    // 0x141c53c6e: mov rax, qword ptr [rbp - 0x10]
    rax = v2831;

    // 0x141c53c7a: mov r12, qword ptr [rbp - 0x88]
    r12 = v3654;

    // 0x141c53c84: imul r8, r15
    r8 = t166;

    // 0x141c53c92: mov r11, qword ptr [rbp - 0x120]
    r11 = v3141;

    // 0x141c53c99: mov r10, r11
    r10 = v7206;

    // 0x141c53ca3: mov rax, r10
    rax = v7217;

    // 0x141c53caa: mov rsi, r10
    rsi = v7217;

    // 0x141c53cb2: shr rsi, cl
    rsi = v7230;

    // 0x141c53cba: add rdx, r8
    rdx = t167;

    // 0x141c53ccb: mov r8, r11
    r8 = v7206;

    // 0x141c53cd5: mov rax, r8
    rax = v7282;

    // 0x141c53cdc: mov rdx, r8
    rdx = v7282;

    // 0x141c53ce1: shr rdx, cl
    rdx = v7295;

    // 0x141c53d04: mov r10, r11
    r10 = v7206;

    // 0x141c53d0e: mov rax, r10
    rax = v7355;

    // 0x141c53d15: mov r8, r10
    r8 = v7355;

    // 0x141c53d1a: shr r8, cl
    r8 = v7368;

    // 0x141c53d43: mov rcx, r11
    rcx = v7206;

    // 0x141c53d4d: mov rax, rcx
    rax = v7426;

    // 0x141c53d54: mov rdi, rcx
    rdi = v7426;

    // 0x141c53d57: mov r11, rcx
    r11 = v7426;

    // 0x141c53d5c: shr rdi, cl
    rdi = v7439;

    // 0x141c53d8b: mov r13, qword ptr [rbp - 0x80]
    r13 = v3119;

    // 0x141c53dbb: mov r9, rdi
    r9 = v7553;

    // 0x141c53e00: or rdi, rcx
    rdi = v7692;

    // 0x141c53e03: mov rax, qword ptr [rbp - 0xb0]
    rax = v3078;

    // 0x141c53e0a: mov rcx, rax
    rcx = v7701;

    // 0x141c53e0d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2987;

    // 0x141c53e11: and rcx, rdx
    rcx = t168;

    // 0x141c53e14: add rcx, rcx
    rcx = t169;

    // 0x141c53e17: lea r14, [rax + rdx]
    r14 = t170;

    // 0x141c53e1b: mov rsi, r14
    rsi = v7722;

    // 0x141c53e1e: sub r14, rcx
    r14 = t171;

    // 0x141c53e21: mov rcx, rdx
    rcx = v7705;

    // 0x141c53e24: mov r10, rdx
    r10 = v7705;

    // 0x141c53e27: shr rdx, 0x25
    rdx = t172;

    // 0x141c53e2b: mov r11, rax
    r11 = v7701;

    // 0x141c53e2e: shr r11, 0x25
    r11 = t173;

    // 0x141c53e32: and r11d, edx
    r11 = t174;

    // 0x141c53e3f: imul rdi, rdx
    rdi = v7762;

    // 0x141c53e43: mov r15, r12
    r15 = v7193;

    // 0x141c53e46: sub rdi, r12
    rdi = v7764;

    // 0x141c53e49: imul rdi, qword ptr [rbp - 0x48]
    rdi = v7770;

    // 0x141c53e4e: add r12, rdi
    r12 = v7778;

    // 0x141c53e51: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2805;

    // 0x141c53e58: mov rdx, r8
    rdx = v7790;

    // 0x141c53e5b: sub rdx, r12
    rdx = t175;

    // 0x141c53e5e: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5827;

    // 0x141c53e62: imul rbx, rdx
    rbx = t176;

    // 0x141c53e70: and rcx, r9
    rcx = t177;

    // 0x141c53e73: and rsi, r9
    rsi = t178;

    // 0x141c53e76: shr r10, 0x26
    r10 = t179;

    // 0x141c53e7a: shr rax, 0x26
    rax = t180;

    // 0x141c53e81: adc eax, r10d
    rax = t181;

    // 0x141c53e84: and r14, r9
    r14 = t182;

    // 0x141c53e8a: sbb eax, r11d
    rax = t183;

    // 0x141c53e8d: shl rax, 0x26
    rax = t184;

    // 0x141c53e91: sub r14, r12
    r14 = t185;

    // 0x141c53e94: add r14, rax
    r14 = t186;

    // 0x141c53e97: sub r14, rbx
    r14 = t187;

    // 0x141c53e9a: mov r11, qword ptr [rbp - 0x38]
    r11 = v6011;

    // 0x141c53e9e: imul r14, r11
    r14 = v7902;

    // 0x141c53ea2: sub rdx, rbx
    rdx = t188;

    // 0x141c53ea5: sub rdx, r14
    rdx = t189;

    // 0x141c53eb2: mov r9, qword ptr [rbp - 0x10]
    r9 = v2831;

    // 0x141c53eb9: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2900;

    // 0x141c53ec3: mov r13, qword ptr [rbp - 8]
    r13 = v6472;

    // 0x141c53ec7: or r13, qword ptr [rbp - 0x18]
    r13 = v6287;

    // 0x141c53ed3: sub rcx, rbx
    rcx = t190;

    // 0x141c53ed6: sub rcx, rdx
    rcx = v7985;

    // 0x141c53ed9: sub rcx, r14
    rcx = t191;

    // 0x141c53ee6: add r10, rcx
    r10 = t192;

    // 0x141c53ef3: imul r8, rcx
    r8 = t193;

    // 0x141c53ef7: sub r8, r12
    r8 = t194;

    // 0x141c53efa: sub r8, rbx
    r8 = t195;

    // 0x141c53efd: add rbx, r15
    rbx = v7804;

    // 0x141c53f00: add rbx, rdi
    rbx = t196;

    // 0x141c53f03: sub r8, rdx
    r8 = v8033;

    // 0x141c53f06: sub r8, r14
    r8 = t197;

    // 0x141c53f09: add rbx, r14
    rbx = t198;

    // 0x141c53f0c: add rbx, rdx
    rbx = v8073;

    // 0x141c53f0f: mov r14, qword ptr [rbp - 0x28]
    r14 = v6880;

    // 0x141c53f13: imul r10, r14
    r10 = v8011;

    // 0x141c53f17: sub r8, r10
    r8 = t199;

    // 0x141c53f1a: add rbx, r10
    rbx = t200;

    // 0x141c53f1d: mov r15, qword ptr [rbp - 0x70]
    r15 = v7045;

    // 0x141c53f21: imul r8, r15
    r8 = t201;

    // 0x141c53f25: add rbx, r8
    rbx = t202;

    // 0x141c53f32: mov r8, qword ptr [rbp - 0x150]
    r8 = v2818;

    // 0x141c53f39: imul r12, r8
    r12 = t203;

    // 0x141c53f3d: mov rax, qword ptr [rbp - 0x58]
    rax = v4482;

    // 0x141c53f41: sub r12, rax
    r12 = v8129;

    // 0x141c53f44: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3596;

    // 0x141c53f48: mov rdx, rsi
    rdx = v8143;

    // 0x141c53f4b: imul rdx, r12
    rdx = v8135;

    // 0x141c53f4f: mov rdi, r11
    rdi = v7910;

    // 0x141c53f52: mov r10, qword ptr [rbp - 0x40]
    r10 = v5827;

    // 0x141c53f56: or rdi, r10
    rdi = t204;

    // 0x141c53f59: or rdi, r13
    rdi = v8155;

    // 0x141c53f5c: add rax, rdx
    rax = v8147;

    // 0x141c53f5f: mov rcx, r8
    rcx = v8127;

    // 0x141c53f62: sub rcx, rax
    rcx = t205;

    // 0x141c53f65: imul rcx, rdi
    rcx = t206;

    // 0x141c53f7b: and r8, r9
    r8 = t207;

    // 0x141c53f7e: sub r8, rax
    r8 = t208;

    // 0x141c53f85: add r8, rdi
    r8 = t209;

    // 0x141c53f88: add rax, rcx
    rax = t210;

    // 0x141c53f8b: sub r8, rcx
    r8 = t211;

    // 0x141c53f8e: add rcx, rdx
    rcx = t212;

    // 0x141c53f91: sub r12, rcx
    r12 = t213;

    // 0x141c53f94: imul r8, r14
    r8 = v8243;

    // 0x141c53f98: add rax, r8
    rax = t214;

    // 0x141c53f9b: sub r12, r8
    r12 = t215;

    // 0x141c53f9e: imul r12, r15
    r12 = t216;

    // 0x141c53fa2: add r12, rax
    r12 = t217;

    // 0x141c53fa5: mov rcx, rsi
    rcx = v8143;

    // 0x141c53fa8: mov rax, qword ptr [rbp - 0x80]
    rax = v3119;

    // 0x141c53fcc: add rcx, rax
    rcx = v8301;

    // 0x141c53fcf: sub rdi, rax
    rdi = v8309;

    // 0x141c53fda: mov rdx, r14
    rdx = v8335;

    // 0x141c53fdd: or rdx, r10
    rdx = t218;

    // 0x141c53fe0: mov r13, qword ptr [rbp - 0x18]
    r13 = v6287;

    // 0x141c53fe4: or rdx, r13
    rdx = v8355;

    // 0x141c53fe7: mov r14, qword ptr [rbp - 8]
    r14 = v6472;

    // 0x141c53feb: mov r8, r14
    r8 = v8371;

    // 0x141c53fee: or r8, rdx
    r8 = v8364;

    // 0x141c53ff1: mov rax, qword ptr [rbp - 0x158]
    rax = v2954;

    // 0x141c53ff8: lea r10, [rdi + rax]
    r10 = v8382;

    // 0x141c53ffc: imul r10, r8
    r10 = t219;

    // 0x141c54007: add r9, rdi
    r9 = v8397;

    // 0x141c5400a: add rcx, r10
    rcx = v8386;

    // 0x141c5400d: sub r9, r10
    r9 = t220;

    // 0x141c54010: imul r9, r15
    r9 = t221;

    // 0x141c54014: add r9, rcx
    r9 = t222;

    // 0x141c54017: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3654;

    // 0x141c5401e: mov rsi, rcx
    rsi = v8437;

    // 0x141c54021: mov r11, qword ptr [rbp - 0x160]
    r11 = v3065;

    // 0x141c54028: or rsi, r11
    rsi = v8441;

    // 0x141c5402b: lea rdi, [rcx + r11]
    rdi = v8441;

    // 0x141c5402f: mov r8, rdi
    r8 = v8450;

    // 0x141c54035: mov rax, r11
    rax = v8441;

    // 0x141c54042: and rax, rsi
    rax = t223;

    // 0x141c54045: and r8, rsi
    r8 = t224;

    // 0x141c54048: mov r10, r11
    r10 = v8441;

    // 0x141c5404b: mov rsi, r11
    rsi = v8441;

    // 0x141c5404e: shr r10, 0x26
    r10 = t225;

    // 0x141c54059: or r11d, r10d
    r11 = t226;

    // 0x141c5405f: adc ecx, r10d
    rcx = t227;

    // 0x141c54072: sbb ecx, r11d
    rcx = t228;

    // 0x141c54075: shl rcx, 0x26
    rcx = t229;

    // 0x141c54079: or rcx, rdi
    rcx = v8551;

    // 0x141c54083: mov rax, qword ptr [rbp - 0x90]
    rax = v3472;

    // 0x141c5408a: or rax, r15
    rax = t230;

    // 0x141c5408d: or rax, qword ptr [rbp - 0x148]
    rax = t231;

    // 0x141c54094: mov r11, r14
    r11 = v8371;

    // 0x141c54097: or rax, r14
    rax = v8585;

    // 0x141c5409a: or rax, rdx
    rax = t232;

    // 0x141c540a4: mov rax, qword ptr [rbp - 0xd8]
    rax = v3026;

    // 0x141c540b5: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7553;

    // 0x141c540b9: or rcx, rdx
    rcx = v8630;

    // 0x141c540bc: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3596;

    // 0x141c540c0: imul rdx, rcx
    rdx = v8632;

    // 0x141c540ce: imul r8, rdx
    r8 = v8645;

    // 0x141c540dc: imul rdx, r14
    rdx = v8651;

    // 0x141c540e6: lea r10, [r8 + rax]
    r10 = v8665;

    // 0x141c540ea: imul r10, qword ptr [rbp - 0x40]
    r10 = t233;

    // 0x141c540ef: or r13, qword ptr [rbp - 0x38]
    r13 = v6011;

    // 0x141c540f7: mov rcx, r11
    rcx = v8592;

    // 0x141c540fa: or rcx, r13
    rcx = v8679;

    // 0x141c5410b: add r13, r8
    r13 = v8665;

    // 0x141c5410e: sub r13, r10
    r13 = t234;

    // 0x141c54111: imul r13, rcx
    r13 = v8720;

    // 0x141c5411c: mov rax, qword ptr [rbp - 0x110]
    rax = v5291;

    // 0x141c54126: add r14, r8
    r14 = v8665;

    // 0x141c54129: add rdx, r10
    rdx = t235;

    // 0x141c5412c: sub rax, r10
    rax = t236;

    // 0x141c5412f: sub r14, r10
    r14 = t237;

    // 0x141c54132: add rdx, r13
    rdx = t238;

    // 0x141c54135: sub rax, r13
    rax = t239;

    // 0x141c54138: sub r14, r13
    r14 = t240;

    // 0x141c5413b: mov r10, qword ptr [rbp - 0x28]
    r10 = v6880;

    // 0x141c5413f: imul rax, r10
    rax = v8793;

    // 0x141c54143: add rdx, rax
    rdx = t241;

    // 0x141c54146: sub r14, rax
    r14 = t242;

    // 0x141c54149: imul r14, r15
    r14 = t243;

    // 0x141c5414d: add r14, rdx
    r14 = t244;

    // 0x141c54150: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8335;

    // 0x141c54154: or rdi, r15
    rdi = t245;

    // 0x141c54157: or rdi, qword ptr [rbp - 0x50]
    rdi = v8845;

    // 0x141c54169: imul rcx, rdi
    rcx = t246;

    // 0x141c54177: add r8, rcx
    r8 = t247;

    // 0x141c5417a: imul r8, qword ptr [rbp - 0x178]
    r8 = t248;

    // 0x141c54182: mov rax, qword ptr [rbp - 0x128]
    rax = v4864;

    // 0x141c54190: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3013;

    // 0x141c54197: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8558;

    // 0x141c5419e: sub rcx, rdi
    rcx = t249;

    // 0x141c541a1: imul rcx, qword ptr [rbp - 0x90]
    rcx = t250;

    // 0x141c541a9: add rcx, rdi
    rcx = t251;

    // 0x141c541ac: mov r13, rcx
    r13 = v8915;

    // 0x141c541af: mov rdx, r15
    rdx = v8111;

    // 0x141c541b2: or rdx, r10
    rdx = t252;

    // 0x141c541b5: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2831;

    // 0x141c541d8: mov rax, qword ptr [rbp - 0xa0]
    rax = v6421;

    // 0x141c541df: or rax, qword ptr [rbp - 0xf8]
    rax = t253;

    // 0x141c541e6: mov r11, qword ptr [rbp - 0x168]
    r11 = v2673;

    // 0x141c541ed: mov rax, qword ptr [rbp - 0x20]
    rax = v7252;

    // 0x141c54215: sete cl
    rcx = t254;

    // 0x141c54218: mov eax, dword ptr [rbp - 0xc0]
    rax = t255;

    // 0x141c5421e: and eax, ecx
    rax = t256;

    // 0x141c54220: or r15d, eax
    r15 = t256;

    // 0x141c54229: or eax, r15d
    rax = t257;

    // 0x141c5422c: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4351;

    // 0x141c54239: or ecx, eax
    rcx = t258;

    // 0x141c54241: or rcx, rdx
    rcx = v8927;

    // 0x141c5424e: imul rax, rcx
    rax = t259;

    // 0x141c54252: mov rdx, rcx
    rdx = v9125;

    // 0x141c5425f: add rcx, rax
    rcx = t260;

    // 0x141c54271: sub rsi, rdi
    rsi = t261;

    // 0x141c54274: imul rsi, qword ptr [rbp - 0x90]
    rsi = t262;

    // 0x141c5427c: add rsi, rdi
    rsi = t263;

    // 0x141c54290: imul rax, qword ptr [rbp - 0xb0]
    rax = t264;

    // 0x141c54298: imul rax, qword ptr [rbp - 0x30]
    rax = t265;

    // 0x141c5429d: add rax, qword ptr [rbp - 0x100]
    rax = t266;

    // 0x141c542b5: imul rax, rdx
    rax = t267;

    // 0x141c542c3: add rcx, rax
    rcx = t268;

    // 0x141c542c6: imul rcx, qword ptr [rbp - 0x190]
    rcx = t269;

    // 0x141c542df: mov rax, qword ptr [rbp - 0x198]
    rax = v3104;

    // 0x141c542e6: imul rcx, rax
    rcx = t270;

    // 0x141c542ea: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3759;

    // 0x141c542f1: sub rax, rsi
    rax = v9258;

    // 0x141c542f4: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3596;

    // 0x141c542f8: mov rdx, rbx
    rdx = v9274;

    // 0x141c542fb: mov r10, qword ptr [rbp - 0x40]
    r10 = v5827;

    // 0x141c542ff: or rdx, r10
    rdx = t271;

    // 0x141c54302: imul rdx, rax
    rdx = t272;

    // 0x141c54306: add rsi, rdx
    rsi = v9287;

    // 0x141c54309: mov r9, qword ptr [rbp - 0x58]
    r9 = v4482;

    // 0x141c5430d: sub r9, rsi
    r9 = t273;

    // 0x141c54310: imul r9, qword ptr [rbp - 0x80]
    r9 = v9301;

    // 0x141c54323: mov r8, qword ptr [rbp - 0x60]
    r8 = v2900;

    // 0x141c54327: sub r8, rsi
    r8 = t274;

    // 0x141c5432a: add r8, rdi
    r8 = t275;

    // 0x141c5432d: sub rcx, rsi
    rcx = t276;

    // 0x141c54330: sub rcx, r9
    rcx = t277;

    // 0x141c54333: mov r14, qword ptr [rbp - 8]
    r14 = v6472;

    // 0x141c5433b: sub r8, r9
    r8 = t278;

    // 0x141c5433e: sub r8, rcx
    r8 = v9362;

    // 0x141c5434b: add rdi, r8
    rdi = t279;

    // 0x141c5434e: lea r8, [rsi + r9]
    r8 = t280;

    // 0x141c54352: add r9, rdx
    r9 = t281;

    // 0x141c54355: sub rax, r9
    rax = t282;

    // 0x141c54358: add r8, rcx
    r8 = v9388;

    // 0x141c5435b: sub rax, rcx
    rax = v9398;

    // 0x141c5435e: mov r15, qword ptr [rbp - 0x28]
    r15 = v6880;

    // 0x141c54362: imul rdi, r15
    rdi = v9380;

    // 0x141c54366: add r8, rdi
    r8 = t283;

    // 0x141c54369: sub rax, rdi
    rax = t284;

    // 0x141c5436c: mov r9, qword ptr [rbp - 0x70]
    r9 = v7045;

    // 0x141c54370: imul rax, r9
    rax = t285;

    // 0x141c54374: add rax, r8
    rax = t286;

    // 0x141c54388: add rcx, qword ptr [rbp - 0x118]
    rcx = t287;

    // 0x141c5438f: imul rcx, r10
    rcx = t288;

    // 0x141c54393: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5972;

    // 0x141c5439a: sub rdx, rcx
    rdx = t289;

    // 0x141c543a7: add rax, rdx
    rax = t290;

    // 0x141c543af: add rax, rcx
    rax = v9479;

    // 0x141c543b2: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6547;

    // 0x141c543b9: sub rdx, rax
    rdx = t291;

    // 0x141c543c6: add rcx, rdx
    rcx = t292;

    // 0x141c543cd: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7074;

    // 0x141c543d4: sub rdx, rax
    rdx = t293;

    // 0x141c543d7: sub rdx, rcx
    rdx = v9541;

    // 0x141c543da: mov rsi, rdx
    rsi = v9549;

    // 0x141c543e7: add rdx, rsi
    rdx = t294;

    // 0x141c543ea: add rax, qword ptr [rbp - 0xe0]
    rax = t295;

    // 0x141c543f1: add rax, rcx
    rax = v9569;

    // 0x141c543fe: add rdi, rax
    rdi = t296;

    // 0x141c54401: imul rdx, r9
    rdx = t297;

    // 0x141c54405: mov r14, r9
    r14 = v9444;

    // 0x141c54408: add rdi, rdx
    rdi = t298;

    // 0x141c54415: mov rcx, rbx
    rcx = v9274;

    // 0x141c54418: imul rax, rbx
    rax = v9609;

    // 0x141c54430: imul rdx, r10
    rdx = t299;

    // 0x141c54434: sub rax, rdx
    rax = t300;

    // 0x141c54441: add r8, rax
    r8 = t301;

    // 0x141c54444: imul r8, qword ptr [rbp - 0x38]
    r8 = v9652;

    // 0x141c54449: sub rax, r8
    rax = t302;

    // 0x141c54456: add rdi, rax
    rdi = t303;

    // 0x141c5445e: sub rax, rdi
    rax = v9664;

    // 0x141c5446b: add rsi, rax
    rsi = t304;

    // 0x141c5446e: imul rsi, r15
    rsi = v9696;

    // 0x141c5447c: imul rcx, r9
    rcx = v9708;

    // 0x141c54480: sub rax, rsi
    rax = t305;

    // 0x141c54483: add rax, r9
    rax = t306;

    // 0x141c54486: imul rax, r14
    rax = t307;

    // 0x141c54491: add rcx, rdx
    rcx = t308;

    // 0x141c54494: add rcx, r8
    rcx = t309;

    // 0x141c54497: add rcx, rdi
    rcx = v9750;

    // 0x141c5449a: add rcx, rsi
    rcx = t310;

    // 0x141c5449d: add rcx, rax
    rcx = t311;

    // 0x141c544aa: add rax, rcx
    rax = t312;

    // 0x141c544ad: add rax, qword ptr [rbp - 0x20]
    rax = t313;

    // 0x141c544b1: mov r12, r11
    r12 = v8988;

    // 0x141c544bb: pop rbp
    rbp = v2057;

    // 0x1403e7a82: mov rsp, r12
    rsp = v9800;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8117;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8291;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8429;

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
    r9 = v8923;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8835;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8886;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9150;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9177;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9206;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9241;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9450;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e7a92: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t314;
    *(uint8_t*)0x7fff001fee4e = t315;
    *(uint8_t*)0x7fff001fee4d = t316;
    *(uint8_t*)0x7fff001fee4c = t317;
    *(uint8_t*)0x7fff001fee4b = t318;
    *(uint8_t*)0x7fff001fee4a = t319;
    *(uint8_t*)0x7fff001fee49 = t320;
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
    *(uint8_t*)0x7fff001fee77 = t321;
    *(uint8_t*)0x7fff001fee76 = t322;
    *(uint8_t*)0x7fff001fee75 = t323;
    *(uint8_t*)0x7fff001fee74 = t324;
    *(uint8_t*)0x7fff001fee73 = t325;
    *(uint8_t*)0x7fff001fee72 = t326;
    *(uint8_t*)0x7fff001fee71 = t327;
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
    *(uint8_t*)0x7fff001fee97 = t328;
    *(uint8_t*)0x7fff001fee96 = t329;
    *(uint8_t*)0x7fff001fee95 = t330;
    *(uint8_t*)0x7fff001fee94 = t331;
    *(uint8_t*)0x7fff001fee93 = t332;
    *(uint8_t*)0x7fff001fee92 = t333;
    *(uint8_t*)0x7fff001fee91 = t334;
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
    *(uint8_t*)0x7fff001feecf = t335;
    *(uint8_t*)0x7fff001feece = t336;
    *(uint8_t*)0x7fff001feecd = t337;
    *(uint8_t*)0x7fff001feecc = t338;
    *(uint8_t*)0x7fff001feecb = t339;
    *(uint8_t*)0x7fff001feeca = t340;
    *(uint8_t*)0x7fff001feec9 = t341;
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
    *(uint8_t*)0x7fff001fee27 = t342;
    *(uint8_t*)0x7fff001fee26 = t343;
    *(uint8_t*)0x7fff001fee25 = t344;
    *(uint8_t*)0x7fff001fee24 = t345;
    *(uint8_t*)0x7fff001fee23 = t346;
    *(uint8_t*)0x7fff001fee22 = t347;
    *(uint8_t*)0x7fff001fee21 = t348;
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
    *(uint8_t*)0x7fff001fef2f = t349;
    *(uint8_t*)0x7fff001fef2e = t350;
    *(uint8_t*)0x7fff001fef2d = t351;
    *(uint8_t*)0x7fff001fef2c = t352;
    *(uint8_t*)0x7fff001fef2b = t353;
    *(uint8_t*)0x7fff001fef2a = t354;
    *(uint8_t*)0x7fff001fef29 = t355;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t356;
    *(uint8_t*)0x7fff001fef3e = t357;
    *(uint8_t*)0x7fff001fef3d = t358;
    *(uint8_t*)0x7fff001fef3c = t359;
    *(uint8_t*)0x7fff001fef3b = t360;
    *(uint8_t*)0x7fff001fef3a = t361;
    *(uint8_t*)0x7fff001fef39 = t362;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t363;
    *(uint8_t*)0x7fff001fef46 = t364;
    *(uint8_t*)0x7fff001fef45 = t365;
    *(uint8_t*)0x7fff001fef44 = t366;
    *(uint8_t*)0x7fff001fef43 = t367;
    *(uint8_t*)0x7fff001fef42 = t368;
    *(uint8_t*)0x7fff001fef41 = t369;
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
    *(uint8_t*)0x7fff001fef67 = t370;
    *(uint8_t*)0x7fff001fef66 = t371;
    *(uint8_t*)0x7fff001fef65 = t372;
    *(uint8_t*)0x7fff001fef64 = t373;
    *(uint8_t*)0x7fff001fef63 = t374;
    *(uint8_t*)0x7fff001fef62 = t375;
    *(uint8_t*)0x7fff001fef61 = t376;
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
    *(uint8_t*)0x7fff001fef97 = t377;
    *(uint8_t*)0x7fff001fef96 = t378;
    *(uint8_t*)0x7fff001fef95 = t379;
    *(uint8_t*)0x7fff001fef94 = t380;
    *(uint8_t*)0x7fff001fef93 = t381;
    *(uint8_t*)0x7fff001fef92 = t382;
    *(uint8_t*)0x7fff001fef91 = t383;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t384;
    *(uint8_t*)0x7fff001fef9e = t385;
    *(uint8_t*)0x7fff001fef9d = t386;
    *(uint8_t*)0x7fff001fef9c = t387;
    *(uint8_t*)0x7fff001fef9b = t388;
    *(uint8_t*)0x7fff001fef9a = t389;
    *(uint8_t*)0x7fff001fef99 = t390;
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
    *(uint8_t*)0x7fff001fefb7 = t391;
    *(uint8_t*)0x7fff001fefb6 = t392;
    *(uint8_t*)0x7fff001fefb5 = t393;
    *(uint8_t*)0x7fff001fefb4 = t394;
    *(uint8_t*)0x7fff001fefb3 = t395;
    *(uint8_t*)0x7fff001fefb2 = t396;
    *(uint8_t*)0x7fff001fefb1 = t397;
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

    // 0x1403b3341: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425e31c7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425e31d8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c52de0: push rbp
    *(uint8_t*)0x7fff001fee37 = t370;
    *(uint8_t*)0x7fff001fee36 = t371;
    *(uint8_t*)0x7fff001fee35 = t372;
    *(uint8_t*)0x7fff001fee34 = t373;
    *(uint8_t*)0x7fff001fee33 = t374;
    *(uint8_t*)0x7fff001fee32 = t375;
    *(uint8_t*)0x7fff001fee31 = t376;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c52def: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xf3;
    *(uint8_t*)0x7fff001fed56 = 0xd7;
    *(uint8_t*)0x7fff001fed55 = 0xc0;
    *(uint8_t*)0x7fff001fed54 = 0x4f;
    *(uint8_t*)0x7fff001fed53 = 0xb3;
    *(uint8_t*)0x7fff001fed52 = 0x1d;
    *(uint8_t*)0x7fff001fed51 = 0x65;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x141c52dfb: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t398;
    *(uint8_t*)0x7fff001fed66 = t399;
    *(uint8_t*)0x7fff001fed65 = t400;
    *(uint8_t*)0x7fff001fed64 = t401;
    *(uint8_t*)0x7fff001fed63 = t402;
    *(uint8_t*)0x7fff001fed62 = t403;
    *(uint8_t*)0x7fff001fed61 = t404;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x141c52e07: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t405;
    *(uint8_t*)0x7fff001fece6 = t406;
    *(uint8_t*)0x7fff001fece5 = t407;
    *(uint8_t*)0x7fff001fece4 = t408;
    *(uint8_t*)0x7fff001fece3 = t409;
    *(uint8_t*)0x7fff001fece2 = t410;
    *(uint8_t*)0x7fff001fece1 = t411;
    *(uint64_t*)0x7fff001fece0 = v2818;

    // 0x141c52e2f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x464f035c79aaf5ad;

    // 0x141c52e36: mov dword ptr [rbp - 0x64], esi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x141c52e45: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x464f035c79aaf5ae;

    // 0x141c52e4f: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2885;

    // 0x141c52e5b: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v2900;

    // 0x141c52e6c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2917;

    // 0x141c52e85: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x60;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x4;
    *(uint64_t*)0x7fff001fecd8 = v2954;

    // 0x141c52e9e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t412;
    *(uint8_t*)0x7fff001fede6 = t413;
    *(uint8_t*)0x7fff001fede5 = t414;
    *(uint8_t*)0x7fff001fede4 = t415;
    *(uint8_t*)0x7fff001fede3 = t416;
    *(uint8_t*)0x7fff001fede2 = t417;
    *(uint8_t*)0x7fff001fede1 = t418;
    *(uint64_t*)0x7fff001fede0 = v2987;

    // 0x141c52eaa: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3000;

    // 0x141c52eb9: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t419;
    *(uint8_t*)0x7fff001fecb6 = t420;
    *(uint8_t*)0x7fff001fecb5 = t421;
    *(uint8_t*)0x7fff001fecb4 = t422;
    *(uint8_t*)0x7fff001fecb3 = t423;
    *(uint8_t*)0x7fff001fecb2 = t424;
    *(uint8_t*)0x7fff001fecb1 = t425;
    *(uint64_t*)0x7fff001fecb0 = v3013;

    // 0x141c52ec8: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3026;

    // 0x141c52ed7: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t426;
    *(uint8_t*)0x7fff001fecbe = t427;
    *(uint8_t*)0x7fff001fecbd = t428;
    *(uint8_t*)0x7fff001fecbc = t429;
    *(uint8_t*)0x7fff001fecbb = t430;
    *(uint8_t*)0x7fff001fecba = t431;
    *(uint8_t*)0x7fff001fecb9 = t432;
    *(uint64_t*)0x7fff001fecb8 = v3039;

    // 0x141c52ee6: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3052;

    // 0x141c52ef5: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t433;
    *(uint8_t*)0x7fff001fecd6 = t434;
    *(uint8_t*)0x7fff001fecd5 = t435;
    *(uint8_t*)0x7fff001fecd4 = t436;
    *(uint8_t*)0x7fff001fecd3 = t437;
    *(uint8_t*)0x7fff001fecd2 = t438;
    *(uint8_t*)0x7fff001fecd1 = t439;
    *(uint64_t*)0x7fff001fecd0 = v3065;

    // 0x141c52f04: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t440;
    *(uint8_t*)0x7fff001fed86 = t441;
    *(uint8_t*)0x7fff001fed85 = t442;
    *(uint8_t*)0x7fff001fed84 = t443;
    *(uint8_t*)0x7fff001fed83 = t444;
    *(uint8_t*)0x7fff001fed82 = t445;
    *(uint8_t*)0x7fff001fed81 = t446;
    *(uint64_t*)0x7fff001fed80 = v3078;

    // 0x141c52f13: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t447;
    *(uint8_t*)0x7fff001feca6 = t448;
    *(uint8_t*)0x7fff001feca5 = t449;
    *(uint8_t*)0x7fff001feca4 = t450;
    *(uint8_t*)0x7fff001feca3 = t451;
    *(uint8_t*)0x7fff001feca2 = t452;
    *(uint8_t*)0x7fff001feca1 = t453;
    *(uint64_t*)0x7fff001feca0 = v3091;

    // 0x141c52f22: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t454;
    *(uint8_t*)0x7fff001fec9e = t455;
    *(uint8_t*)0x7fff001fec9d = t456;
    *(uint8_t*)0x7fff001fec9c = t457;
    *(uint8_t*)0x7fff001fec9b = t458;
    *(uint8_t*)0x7fff001fec9a = t459;
    *(uint8_t*)0x7fff001fec99 = t460;
    *(uint64_t*)0x7fff001fec98 = v3104;

    // 0x141c52f36: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3119;

    // 0x141c52f43: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v3141;

    // 0x141c52f7b: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x9c;
    *(uint8_t*)0x7fff001fee26 = 0x7b;
    *(uint8_t*)0x7fff001fee25 = 0xff;
    *(uint8_t*)0x7fff001fee24 = 0xe1;
    *(uint8_t*)0x7fff001fee23 = 0x33;
    *(uint8_t*)0x7fff001fee22 = 0x21;
    *(uint8_t*)0x7fff001fee21 = 0x9f;
    *(uint64_t*)0x7fff001fee20 = v2831;

    // 0x141c52fdf: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3174;

    // 0x141c5301d: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3308;

    // 0x141c53062: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3472;

    // 0x141c53081: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v2673;

    // 0x141c530aa: cmp r12, rax
    *(bytes<0>*)<sym> = 0x695e6b6876ca6939;

    // 0x141c530b5: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3568;

    // 0x141c530f5: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3654;

    // 0x141c53127: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3596;

    // 0x141c53149: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3759;

    // 0x141c53180: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x8648773c4cfbc94;

    // 0x141c53187: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3820;

    // 0x141c531c7: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3882;

    // 0x141c531d1: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3872;

    // 0x141c53291: cmp r13, rax
    *(bytes<0>*)<sym> = 0x15b135ff2e914c91;

    // 0x141c53297: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x1;
    *(uint32_t*)0x7fff001fed68 = 0x1;

    // 0x141c532ae: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v4004;

    // 0x141c532d8: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v4100;

    // 0x141c532f0: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xe8c714d8f354b4c2;

    // 0x141c532f7: mov dword ptr [rbp - 0xc4], esi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint32_t*)0x7fff001fed6c = 0x1;

    // 0x141c5332b: mov dword ptr [rbp - 0x98], ebx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x141c53347: cmp r13, rax
    *(bytes<0>*)<sym> = 0xbfb892cb14bca213;

    // 0x141c5334d: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4351;

    // 0x141c5335c: mov dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x141c5346d: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x63;
    *(uint8_t*)0x7fff001fecfe = 0x3b;
    *(uint8_t*)0x7fff001fecfd = 0xa7;
    *(uint8_t*)0x7fff001fecfc = 0xbe;
    *(uint8_t*)0x7fff001fecfb = 0x5c;
    *(uint8_t*)0x7fff001fecfa = 0x2;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v4669;

    // 0x141c53481: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4482;

    // 0x141c534b7: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x9c;
    *(uint8_t*)0x7fff001fed06 = 0x5a;
    *(uint8_t*)0x7fff001fed05 = 0x26;
    *(uint8_t*)0x7fff001fed04 = 0xe3;
    *(uint8_t*)0x7fff001fed03 = 0xc;
    *(uint8_t*)0x7fff001fed02 = 0x8b;
    *(uint8_t*)0x7fff001fed01 = 0x58;
    *(uint64_t*)0x7fff001fed00 = v4762;

    // 0x141c5350c: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x1a;
    *(uint8_t*)0x7fff001fed0e = 0x9b;
    *(uint8_t*)0x7fff001fed0d = 0xe9;
    *(uint8_t*)0x7fff001fed0c = 0xc2;
    *(uint8_t*)0x7fff001fed0b = 0x8e;
    *(uint8_t*)0x7fff001fed0a = 0x43;
    *(uint8_t*)0x7fff001fed09 = 0x63;
    *(uint64_t*)0x7fff001fed08 = v4864;

    // 0x141c5351e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4886;

    // 0x141c5363d: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c53647: cmp r8, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c5365f: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x98;
    *(uint8_t*)0x7fff001fed26 = 0x31;
    *(uint8_t*)0x7fff001fed25 = 0xca;
    *(uint8_t*)0x7fff001fed24 = 0xe2;
    *(uint8_t*)0x7fff001fed23 = 0x7b;
    *(uint8_t*)0x7fff001fed22 = 0xa3;
    *(uint8_t*)0x7fff001fed21 = 0x26;
    *(uint64_t*)0x7fff001fed20 = v5291;

    // 0x141c536c6: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v5407;

    // 0x141c5370e: mov ecx, eax
    *(bytes<0>*)<sym> = t461;

    // 0x141c5373d: mov ecx, edx
    *(bytes<0>*)<sym> = t462;

    // 0x141c53776: mov ecx, eax
    *(bytes<0>*)<sym> = t463;

    // 0x141c537cb: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t464;
    *(uint8_t*)0x7fff001fed36 = t465;
    *(uint8_t*)0x7fff001fed35 = t466;
    *(uint8_t*)0x7fff001fed34 = t467;
    *(uint8_t*)0x7fff001fed33 = t468;
    *(uint8_t*)0x7fff001fed32 = t469;
    *(uint8_t*)0x7fff001fed31 = t470;
    *(uint64_t*)0x7fff001fed30 = v5503;

    // 0x141c537e8: mov ecx, eax
    *(bytes<0>*)<sym> = t471;

    // 0x141c53803: cmp r13, rax
    *(bytes<0>*)<sym> = t472;

    // 0x141c5382c: mov ecx, eax
    *(bytes<0>*)<sym> = t473;

    // 0x141c53831: and r11d, r8d
    *(bytes<0>*)<sym> = t474;

    // 0x141c53834: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t475;
    *(uint8_t*)0x7fff001fedf6 = t476;
    *(uint8_t*)0x7fff001fedf5 = t477;
    *(uint8_t*)0x7fff001fedf4 = t478;
    *(uint8_t*)0x7fff001fedf3 = t479;
    *(uint8_t*)0x7fff001fedf2 = t480;
    *(uint8_t*)0x7fff001fedf1 = t481;
    *(uint64_t*)0x7fff001fedf0 = v5827;

    // 0x141c53842: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = t482;
    *(uint8_t*)0x7fff001fed1e = t483;
    *(uint8_t*)0x7fff001fed1d = t484;
    *(uint8_t*)0x7fff001fed1c = t485;
    *(uint8_t*)0x7fff001fed1b = t486;
    *(uint8_t*)0x7fff001fed1a = t487;
    *(uint8_t*)0x7fff001fed19 = t488;
    *(uint64_t*)0x7fff001fed18 = v5856;

    // 0x141c53882: mov ecx, r10d
    *(bytes<0>*)<sym> = t489;

    // 0x141c5389e: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x6d;
    *(uint8_t*)0x7fff001fed2e = 0xc1;
    *(uint8_t*)0x7fff001fed2d = 0x4c;
    *(uint8_t*)0x7fff001fed2c = 0x36;
    *(uint8_t*)0x7fff001fed2b = 0x74;
    *(uint8_t*)0x7fff001fed2a = 0xea;
    *(uint8_t*)0x7fff001fed29 = 0x6;
    *(uint64_t*)0x7fff001fed28 = v5972;

    // 0x141c538be: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6011;

    // 0x141c538c6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t490;
    *(uint8_t*)0x7fff001fee16 = t491;
    *(uint8_t*)0x7fff001fee15 = t492;
    *(uint8_t*)0x7fff001fee14 = t493;
    *(uint8_t*)0x7fff001fee13 = t494;
    *(uint8_t*)0x7fff001fee12 = t495;
    *(uint8_t*)0x7fff001fee11 = t496;
    *(uint64_t*)0x7fff001fee10 = v6024;

    // 0x141c538d3: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t497;
    *(uint8_t*)0x7fff001fed46 = t498;
    *(uint8_t*)0x7fff001fed45 = t499;
    *(uint8_t*)0x7fff001fed44 = t500;
    *(uint8_t*)0x7fff001fed43 = t501;
    *(uint8_t*)0x7fff001fed42 = t502;
    *(uint8_t*)0x7fff001fed41 = t503;
    *(uint64_t*)0x7fff001fed40 = v5953;

    // 0x141c5390f: mov ecx, r10d
    *(bytes<0>*)<sym> = t489;

    // 0x141c53912: mov ebx, r10d
    *(bytes<0>*)<sym> = t489;

    // 0x141c53918: mov ecx, eax
    *(bytes<0>*)<sym> = t504;

    // 0x141c5394a: mov ecx, eax
    *(bytes<0>*)<sym> = t505;

    // 0x141c53969: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t506;
    *(uint8_t*)0x7fff001fed3e = t507;
    *(uint8_t*)0x7fff001fed3d = t508;
    *(uint8_t*)0x7fff001fed3c = t509;
    *(uint8_t*)0x7fff001fed3b = t510;
    *(uint8_t*)0x7fff001fed3a = t511;
    *(uint8_t*)0x7fff001fed39 = t512;
    *(uint64_t*)0x7fff001fed38 = v6209;

    // 0x141c53993: mov ecx, eax
    *(bytes<0>*)<sym> = t513;

    // 0x141c539a5: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6287;

    // 0x141c539c2: mov dword ptr [rbp - 0xc0], eax
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = t514;
    *(uint32_t*)0x7fff001fed70 = t515;

    // 0x141c539eb: mov ecx, eax
    *(bytes<0>*)<sym> = t516;

    // 0x141c53a01: mov qword ptr [rax + r15], rcx
    *(uint8_t*)0x7fff001ff00f = 0x98;
    *(uint8_t*)0x7fff001ff00e = 0x31;
    *(uint8_t*)0x7fff001ff00d = 0xca;
    *(uint8_t*)0x7fff001ff00c = 0xe2;
    *(uint8_t*)0x7fff001ff00b = 0x7b;
    *(uint8_t*)0x7fff001ff00a = 0xa3;
    *(uint8_t*)0x7fff001ff009 = 0x26;
    *(uint64_t*)0x7fff001ff008 = v6388;

    // 0x141c53a1c: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t517;
    *(uint8_t*)0x7fff001fed96 = t518;
    *(uint8_t*)0x7fff001fed95 = t519;
    *(uint8_t*)0x7fff001fed94 = t520;
    *(uint8_t*)0x7fff001fed93 = t521;
    *(uint8_t*)0x7fff001fed92 = t522;
    *(uint8_t*)0x7fff001fed91 = t523;
    *(uint64_t*)0x7fff001fed90 = v6421;

    // 0x141c53a31: and eax, edi
    *(bytes<0>*)<sym> = t524;

    // 0x141c53a3f: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6472;

    // 0x141c53a7d: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0xc8;
    *(uint8_t*)0x7fff001fed8e = 0x9c;
    *(uint8_t*)0x7fff001fed8d = 0x23;
    *(uint8_t*)0x7fff001fed8c = 0x19;
    *(uint8_t*)0x7fff001fed8b = 0xfb;
    *(uint8_t*)0x7fff001fed8a = 0x8;
    *(uint8_t*)0x7fff001fed89 = 0xe9;
    *(uint64_t*)0x7fff001fed88 = v6547;

    // 0x141c53a91: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6305;

    // 0x141c53ada: mov ecx, esi
    *(bytes<0>*)<sym> = t525;

    // 0x141c53b09: mov ecx, esi
    *(bytes<0>*)<sym> = t526;

    // 0x141c53b48: mov ecx, esi
    *(bytes<0>*)<sym> = t527;

    // 0x141c53b95: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6880;

    // 0x141c53bc7: mov ecx, edi
    *(bytes<0>*)<sym> = t528;

    // 0x141c53be5: cmp r15, rcx
    *(bytes<0>*)<sym> = t529;

    // 0x141c53c0f: mov ecx, esi
    *(bytes<0>*)<sym> = t530;

    // 0x141c53c14: movzx eax, r8b
    *(bytes<0>*)<sym> = t531;
    *(bytes<0>*)<sym> = t532;

    // 0x141c53c18: and r15d, eax
    *(bytes<0>*)<sym> = t533;

    // 0x141c53c1b: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t534;
    *(uint8_t*)0x7fff001fedc6 = t535;
    *(uint8_t*)0x7fff001fedc5 = t536;
    *(uint8_t*)0x7fff001fedc4 = t537;
    *(uint8_t*)0x7fff001fedc3 = t538;
    *(uint8_t*)0x7fff001fedc2 = t539;
    *(uint8_t*)0x7fff001fedc1 = t540;
    *(uint64_t*)0x7fff001fedc0 = v7045;

    // 0x141c53c29: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t541;
    *(uint8_t*)0x7fff001fed9e = t542;
    *(uint8_t*)0x7fff001fed9d = t543;
    *(uint8_t*)0x7fff001fed9c = t544;
    *(uint8_t*)0x7fff001fed9b = t545;
    *(uint8_t*)0x7fff001fed9a = t546;
    *(uint8_t*)0x7fff001fed99 = t547;
    *(uint64_t*)0x7fff001fed98 = v7074;

    // 0x141c53cbd: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t548;
    *(uint8_t*)0x7fff001fee16 = t549;
    *(uint8_t*)0x7fff001fee15 = t550;
    *(uint8_t*)0x7fff001fee14 = t551;
    *(uint8_t*)0x7fff001fee13 = t552;
    *(uint8_t*)0x7fff001fee12 = t553;
    *(uint8_t*)0x7fff001fee11 = t554;
    *(uint64_t*)0x7fff001fee10 = v7252;

    // 0x141c53dbe: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7553;

    // 0x141c53dd9: cmp al, dil
    *(bytes<0>*)<sym> = 0xff;

    // 0x141c53de0: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x1;

    // 0x141c53de6: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c53e32: and r11d, edx
    *(bytes<0>*)<sym> = t555;

    // 0x141c53e7e: cmp rsi, rcx
    *(bytes<0>*)<sym> = t556;

    // 0x141c53e81: adc eax, r10d
    *(bytes<0>*)<sym> = t557;

    // 0x141c53e87: cmp rsi, r14
    *(bytes<0>*)<sym> = t558;

    // 0x141c53e8a: sbb eax, r11d
    *(bytes<0>*)<sym> = t559;

    // 0x141c53ecf: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7963;

    // 0x141c53fd6: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v8335;

    // 0x141c54059: or r11d, r10d
    *(bytes<0>*)<sym> = t560;

    // 0x141c5405c: cmp r8, rax
    *(bytes<0>*)<sym> = t561;

    // 0x141c5405f: adc ecx, r10d
    *(bytes<0>*)<sym> = t562;

    // 0x141c5406f: cmp r8, rdi
    *(bytes<0>*)<sym> = v8473;

    // 0x141c54072: sbb ecx, r11d
    *(bytes<0>*)<sym> = t563;

    // 0x141c5407c: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t564;
    *(uint8_t*)0x7fff001fedae = t565;
    *(uint8_t*)0x7fff001fedad = t566;
    *(uint8_t*)0x7fff001fedac = t567;
    *(uint8_t*)0x7fff001fedab = t568;
    *(uint8_t*)0x7fff001fedaa = t569;
    *(uint8_t*)0x7fff001feda9 = t570;
    *(uint64_t*)0x7fff001feda8 = v8558;

    // 0x141c5409d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t571;
    *(uint8_t*)0x7fff001feda6 = t572;
    *(uint8_t*)0x7fff001feda5 = t573;
    *(uint8_t*)0x7fff001feda4 = t574;
    *(uint8_t*)0x7fff001feda3 = t575;
    *(uint8_t*)0x7fff001feda2 = t576;
    *(uint8_t*)0x7fff001feda1 = t577;
    *(uint64_t*)0x7fff001feda0 = v8601;

    // 0x141c540f3: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8679;

    // 0x141c5415b: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t578;
    *(uint8_t*)0x7fff001fee06 = t579;
    *(uint8_t*)0x7fff001fee05 = t580;
    *(uint8_t*)0x7fff001fee04 = t581;
    *(uint8_t*)0x7fff001fee03 = t582;
    *(uint8_t*)0x7fff001fee02 = t583;
    *(uint8_t*)0x7fff001fee01 = t584;
    *(uint64_t*)0x7fff001fee00 = v8852;

    // 0x141c541f1: mov qword ptr [r11], rax
    *(uint8_t*)0x7fff001fee47 = t585;
    *(uint8_t*)0x7fff001fee46 = t586;
    *(uint8_t*)0x7fff001fee45 = t587;
    *(uint8_t*)0x7fff001fee44 = t588;
    *(uint8_t*)0x7fff001fee43 = t589;
    *(uint8_t*)0x7fff001fee42 = t590;
    *(uint8_t*)0x7fff001fee41 = t591;
    *(uint64_t*)0x7fff001fee40 = v8990;

    // 0x141c541f4: mov qword ptr [r11 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t592;
    *(uint8_t*)0x7fff001fee4e = t593;
    *(uint8_t*)0x7fff001fee4d = t594;
    *(uint8_t*)0x7fff001fee4c = t595;
    *(uint8_t*)0x7fff001fee4b = t596;
    *(uint8_t*)0x7fff001fee4a = t597;
    *(uint8_t*)0x7fff001fee49 = t598;
    *(uint64_t*)0x7fff001fee48 = v8117;

    // 0x141c541f8: mov qword ptr [r11 + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t599;
    *(uint8_t*)0x7fff001fee76 = t600;
    *(uint8_t*)0x7fff001fee75 = t601;
    *(uint8_t*)0x7fff001fee74 = t602;
    *(uint8_t*)0x7fff001fee73 = t603;
    *(uint8_t*)0x7fff001fee72 = t604;
    *(uint8_t*)0x7fff001fee71 = t605;
    *(uint64_t*)0x7fff001fee70 = v8291;

    // 0x141c541fc: mov qword ptr [r11 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t606;
    *(uint8_t*)0x7fff001fee8e = t607;
    *(uint8_t*)0x7fff001fee8d = t608;
    *(uint8_t*)0x7fff001fee8c = t609;
    *(uint8_t*)0x7fff001fee8b = t610;
    *(uint8_t*)0x7fff001fee8a = t611;
    *(uint8_t*)0x7fff001fee89 = t612;
    *(uint64_t*)0x7fff001fee88 = v8429;

    // 0x141c54200: mov qword ptr [r11 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t613;
    *(uint8_t*)0x7fff001fef2e = t614;
    *(uint8_t*)0x7fff001fef2d = t615;
    *(uint8_t*)0x7fff001fef2c = t616;
    *(uint8_t*)0x7fff001fef2b = t617;
    *(uint8_t*)0x7fff001fef2a = t618;
    *(uint8_t*)0x7fff001fef29 = t619;
    *(uint64_t*)0x7fff001fef28 = v8923;

    // 0x141c54207: mov qword ptr [r11 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t620;
    *(uint8_t*)0x7fff001fef36 = t621;
    *(uint8_t*)0x7fff001fef35 = t622;
    *(uint8_t*)0x7fff001fef34 = t623;
    *(uint8_t*)0x7fff001fef33 = t624;
    *(uint8_t*)0x7fff001fef32 = t625;
    *(uint8_t*)0x7fff001fef31 = t626;
    *(uint64_t*)0x7fff001fef30 = v8835;

    // 0x141c5420e: mov qword ptr [r11 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t627;
    *(uint8_t*)0x7fff001fef3e = t628;
    *(uint8_t*)0x7fff001fef3d = t629;
    *(uint8_t*)0x7fff001fef3c = t630;
    *(uint8_t*)0x7fff001fef3b = t631;
    *(uint8_t*)0x7fff001fef3a = t632;
    *(uint8_t*)0x7fff001fef39 = t633;
    *(uint64_t*)0x7fff001fef38 = v8886;

    // 0x141c54218: mov eax, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t515;

    // 0x141c5421e: and eax, ecx
    *(bytes<0>*)<sym> = t634;

    // 0x141c54229: or eax, r15d
    *(bytes<0>*)<sym> = t635;

    // 0x141c54239: or ecx, eax
    *(bytes<0>*)<sym> = t636;

    // 0x141c5426a: mov qword ptr [r11 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v9150;

    // 0x141c5427f: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t637;
    *(uint8_t*)0x7fff001fef66 = t638;
    *(uint8_t*)0x7fff001fef65 = t639;
    *(uint8_t*)0x7fff001fef64 = t640;
    *(uint8_t*)0x7fff001fef63 = t641;
    *(uint8_t*)0x7fff001fef62 = t642;
    *(uint8_t*)0x7fff001fef61 = t643;
    *(uint64_t*)0x7fff001fef60 = v9177;

    // 0x141c542a4: mov qword ptr [r11 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t644;
    *(uint8_t*)0x7fff001fef96 = t645;
    *(uint8_t*)0x7fff001fef95 = t646;
    *(uint8_t*)0x7fff001fef94 = t647;
    *(uint8_t*)0x7fff001fef93 = t648;
    *(uint8_t*)0x7fff001fef92 = t649;
    *(uint8_t*)0x7fff001fef91 = t650;
    *(uint64_t*)0x7fff001fef90 = v9206;

    // 0x141c542ce: mov qword ptr [r11 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t651;
    *(uint8_t*)0x7fff001fef9e = t652;
    *(uint8_t*)0x7fff001fef9d = t653;
    *(uint8_t*)0x7fff001fef9c = t654;
    *(uint8_t*)0x7fff001fef9b = t655;
    *(uint8_t*)0x7fff001fef9a = t656;
    *(uint8_t*)0x7fff001fef99 = t657;
    *(uint64_t*)0x7fff001fef98 = v9241;

    // 0x141c54377: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t658;
    *(uint8_t*)0x7fff001fefb6 = t659;
    *(uint8_t*)0x7fff001fefb5 = t660;
    *(uint8_t*)0x7fff001fefb4 = t661;
    *(uint8_t*)0x7fff001fefb3 = t662;
    *(uint8_t*)0x7fff001fefb2 = t663;
    *(uint8_t*)0x7fff001fefb1 = t664;
    *(uint64_t*)0x7fff001fefb0 = v9450;

    // 0x141c5441c: mov qword ptr [r11 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t665;
    *(uint8_t*)0x7fff001fefde = t666;
    *(uint8_t*)0x7fff001fefdd = t667;
    *(uint8_t*)0x7fff001fefdc = t668;
    *(uint8_t*)0x7fff001fefdb = t669;
    *(uint8_t*)0x7fff001fefda = t670;
    *(uint8_t*)0x7fff001fefd9 = t671;
    *(uint64_t*)0x7fff001fefd8 = v9601;

    // 0x1403e7a85: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x7a;
    *(uint64_t*)0x7fff001fee38 = 0x1403e7a8a;

    // 0x1403e7a92: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x7a;
    *(uint64_t*)0x7fff001feff8 = 0x1403e7a96;

    // 0x9831cae27ba3261c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t672;
    *(uint8_t*)0x9831cae27ba3261c = t672;

    // 0x9831cae27ba3261e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t673;
    *(uint8_t*)0x9831cae27ba3261c = t673;

    // 0x9831cae27ba32620: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t674;
    *(uint8_t*)0x9831cae27ba3261c = t674;

    // 0x9831cae27ba32622: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t675;
    *(uint8_t*)0x9831cae27ba3261c = t675;

    // 0x9831cae27ba32624: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t676;
    *(uint8_t*)0x9831cae27ba3261c = t676;

    // 0x9831cae27ba32626: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t677;
    *(uint8_t*)0x9831cae27ba3261c = t677;

    // 0x9831cae27ba32628: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t678;
    *(uint8_t*)0x9831cae27ba3261c = t678;

    // 0x9831cae27ba3262a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t679;
    *(uint8_t*)0x9831cae27ba3261c = t679;

    // 0x9831cae27ba3262c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t680;
    *(uint8_t*)0x9831cae27ba3261c = t680;

    // 0x9831cae27ba3262e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t681;
    *(uint8_t*)0x9831cae27ba3261c = t681;

    // 0x9831cae27ba32630: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t682;
    *(uint8_t*)0x9831cae27ba3261c = t682;

    // 0x9831cae27ba32632: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t683;
    *(uint8_t*)0x9831cae27ba3261c = t683;

    // 0x9831cae27ba32634: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t684;
    *(uint8_t*)0x9831cae27ba3261c = t684;

    // 0x9831cae27ba32636: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t685;
    *(uint8_t*)0x9831cae27ba3261c = t685;

    // 0x9831cae27ba32638: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t686;
    *(uint8_t*)0x9831cae27ba3261c = t686;

    // 0x9831cae27ba3263a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t687;
    *(uint8_t*)0x9831cae27ba3261c = t687;

    // 0x9831cae27ba3263c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t688;
    *(uint8_t*)0x9831cae27ba3261c = t688;

    // 0x9831cae27ba3263e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t689;
    *(uint8_t*)0x9831cae27ba3261c = t689;

    // 0x9831cae27ba32640: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t690;
    *(uint8_t*)0x9831cae27ba3261c = t690;

    // 0x9831cae27ba32642: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t691;
    *(uint8_t*)0x9831cae27ba3261c = t691;

    // 0x9831cae27ba32644: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t692;
    *(uint8_t*)0x9831cae27ba3261c = t692;

    // 0x9831cae27ba32646: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t693;
    *(uint8_t*)0x9831cae27ba3261c = t693;

    // 0x9831cae27ba32648: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t694;
    *(uint8_t*)0x9831cae27ba3261c = t694;

    // 0x9831cae27ba3264a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t695;
    *(uint8_t*)0x9831cae27ba3261c = t695;

    // 0x9831cae27ba3264c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t696;
    *(uint8_t*)0x9831cae27ba3261c = t696;

    // 0x9831cae27ba3264e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t697;
    *(uint8_t*)0x9831cae27ba3261c = t697;

    // 0x9831cae27ba32650: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t698;
    *(uint8_t*)0x9831cae27ba3261c = t698;

    // 0x9831cae27ba32652: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t699;
    *(uint8_t*)0x9831cae27ba3261c = t699;

    // 0x9831cae27ba32654: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t700;
    *(uint8_t*)0x9831cae27ba3261c = t700;

    // 0x9831cae27ba32656: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t701;
    *(uint8_t*)0x9831cae27ba3261c = t701;

    // 0x9831cae27ba32658: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t702;
    *(uint8_t*)0x9831cae27ba3261c = t702;

    // 0x9831cae27ba3265a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t703;
    *(uint8_t*)0x9831cae27ba3261c = t703;

    // 0x9831cae27ba3265c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t704;
    *(uint8_t*)0x9831cae27ba3261c = t704;

    // 0x9831cae27ba3265e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t705;
    *(uint8_t*)0x9831cae27ba3261c = t705;

    // 0x9831cae27ba32660: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t706;
    *(uint8_t*)0x9831cae27ba3261c = t706;

    // 0x9831cae27ba32662: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t707;
    *(uint8_t*)0x9831cae27ba3261c = t707;

    // 0x9831cae27ba32664: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t708;
    *(uint8_t*)0x9831cae27ba3261c = t708;

    // 0x9831cae27ba32666: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t709;
    *(uint8_t*)0x9831cae27ba3261c = t709;

    // 0x9831cae27ba32668: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t710;
    *(uint8_t*)0x9831cae27ba3261c = t710;

    // 0x9831cae27ba3266a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t711;
    *(uint8_t*)0x9831cae27ba3261c = t711;

    // 0x9831cae27ba3266c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t712;
    *(uint8_t*)0x9831cae27ba3261c = t712;

    // 0x9831cae27ba3266e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t713;
    *(uint8_t*)0x9831cae27ba3261c = t713;

    // 0x9831cae27ba32670: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t714;
    *(uint8_t*)0x9831cae27ba3261c = t714;
```
