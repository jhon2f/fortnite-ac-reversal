# Devirtualized pseudocode — chain driver_1403f0b4b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f0b4b` |
| seed | `0xc68b7d0fade42933` |
| insns_emulated | `1391` |
| expected_insns | `1330` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403a6445` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1199 |
| raw mem_writes | 1803 |
| stmts after lifting | 3002 |
| constant-only writes before fold | 1752 |
| constant-only writes after fold  | 1752 |
| byte-stores coalesced | 182 |
| stmts killed by DCE | 1249 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff050
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2957 >> 0x27)
    t2 = zext<?>(v2968)
    t3 = zext<?>(v2971)
    t4 = zext<?>(v2979)
    t5 = zext<?>(v2988)
    t6 = (v2989 << 0x27)
    t7 = (v3004 & v2792)
    t8 = (v3006 | v2997)
    t9 = (v3661 ^ v3657)
   t10 = (v3663 * v3657)
   t11 = (v3674 >> 0x3c)
   t12 = (v3683 >> 0x20)
   t13 = (v3685 >> (zext<64>(extract<7:0>(v3676)) & 0x3f))
   t14 = (v3701 ^ v3699)
   t15 = (v3705 * v3699)
   t16 = (v3716 >> 0x3c)
   t17 = (v3725 >> 0x20)
   t18 = (v3727 >> (zext<64>(extract<7:0>(v3718)) & 0x3f))
   t19 = (v3692 ^ v3670)
   t20 = (v3741 * v3657)
   t21 = (v3734 ^ v3712)
   t22 = (v3752 * v3699)
   t23 = (v3759 ^ v3748)
   t24 = (v3770 ^ v3763)
   t25 = (v3781 ^ v3779)
   t26 = (v3783 * v3779)
   t27 = (v3794 >> 0x3c)
   t28 = (v3803 >> 0x20)
   t29 = (v3805 >> (zext<64>(extract<7:0>(v3796)) & 0x3f))
   t30 = (v3812 ^ v3790)
   t31 = (v3819 * v3779)
   t32 = (v3826 ^ v3748)
   t33 = (v3837 ^ v3830)
   t34 = (v3839 | v3772)
   t35 = concat(extract<63:8>(v3772), ((v3887 == 1) ? 0x1 : 0x0))
   t36 = (v3893 ^ v3891)
   t37 = (v3895 * v3891)
   t38 = (v3906 >> 0x3c)
   t39 = (v3915 >> 0x20)
   t40 = (v3917 >> (zext<64>(extract<7:0>(v3908)) & 0x3f))
   t41 = (v3924 ^ v3902)
   t42 = (v3931 * v3891)
   t43 = (v3938 ^ v3748)
   t44 = concat(0x0, ((v3964 == 1) ? 0x1 : 0x0))
   t45 = (v4009 ^ v4007)
   t46 = (v4011 * v4007)
   t47 = (v4022 >> 0x3c)
   t48 = (v4031 >> 0x20)
   t49 = (v4033 >> (zext<64>(extract<7:0>(v4024)) & 0x3f))
   t50 = (v4040 ^ v4018)
   t51 = (v4047 * v4007)
   t52 = (v4054 ^ v3748)
   t53 = (v4107 + v4086)
   t54 = (v4599 ^ v4595)
   t55 = (v4601 * v4595)
   t56 = (v4612 >> 0x3c)
   t57 = (v4621 >> 0x20)
   t58 = (v4623 >> (zext<64>(extract<7:0>(v4614)) & 0x3f))
   t59 = (v4630 ^ v4608)
   t60 = (v4661 * v4595)
   t61 = (v4674 ^ v4672)
   t62 = (v4676 * v4672)
   t63 = (v4687 >> 0x3c)
   t64 = (v4696 >> 0x20)
   t65 = (v4698 >> (zext<64>(extract<7:0>(v4689)) & 0x3f))
   t66 = (v4705 ^ v4683)
   t67 = (v4712 * v4672)
   t68 = (v4719 ^ v4668)
   t69 = (v4730 ^ v4723)
   t70 = (v4741 ^ v4739)
   t71 = (v4743 * v4739)
   t72 = (v4754 >> 0x3c)
   t73 = (v4763 >> 0x20)
   t74 = (v4765 >> (zext<64>(extract<7:0>(v4756)) & 0x3f))
   t75 = (v4772 ^ v4750)
   t76 = (v4779 * v4739)
   t77 = (v4786 ^ v4668)
   t78 = (v4799 ^ v4797)
   t79 = (v4801 * v4797)
   t80 = (v4812 >> 0x3c)
   t81 = (v4821 >> 0x20)
   t82 = (v4823 >> (zext<64>(extract<7:0>(v4814)) & 0x3f))
   t83 = (v4837 ^ v4790)
   t84 = (v4839 | v4732)
   t85 = (v4830 ^ v4808)
   t86 = (v4853 * v4797)
   t87 = (v4860 ^ v4668)
   t88 = (v4871 ^ v4864)
   t89 = (v4873 | v4846)
   t90 = concat(0x0, ((v4922 == 1) ? 0x1 : 0x0))
   t91 = (v4597 ^ v4933)
   t92 = (v4935 * v4933)
   t93 = (v4946 >> 0x3c)
   t94 = (v4955 >> 0x20)
   t95 = (v4957 >> (zext<64>(extract<7:0>(v4948)) & 0x3f))
   t96 = (v4964 ^ v4942)
   t97 = (v4971 * v4933)
   t98 = (v4978 ^ v4668)
   t99 = (v5023 + v5015)
  t100 = (v5192 + v5184)
  t101 = (v4982 + v5033)
  t102 = (v5226 - v5145)
  t103 = (v5254 + v5246)
  t104 = (v5414 - v5416)
  t105 = (v5416 >> 0x11)
  t106 = (v5438 - v5412)
  t107 = zext<?>(v5489)
  t108 = (v5492 - v5494)
  t109 = (v5375 - v5487)
  t110 = (v5601 + v5593)
  t111 = zext<?>(v5872)
  t112 = zext<?>(v5933)
  t113 = zext<?>(v6024)
  t114 = zext<?>(v6085)
  t115 = zext<?>(v6116)
  t116 = zext<?>(v6147)
  t117 = zext<?>(v6328)
  t118 = zext<?>(v6419)
  t119 = zext<?>(v6480)
  t120 = zext<?>(v6571)
  t121 = (v6873 >> 0x27)
  t122 = zext<?>(v6884)
  t123 = zext<?>(v6887)
  t124 = zext<?>(v6895)
  t125 = zext<?>(v6904)
  t126 = (v6905 << 0x27)
  t127 = (v6920 & v6708)
  t128 = (v6922 | v6913)
  t129 = (v7577 ^ v7573)
  t130 = (v7579 * v7573)
  t131 = (v7590 >> 0x3c)
  t132 = (v7599 >> 0x20)
  t133 = (v7601 >> (zext<64>(extract<7:0>(v7592)) & 0x3f))
  t134 = (v7617 ^ v7615)
  t135 = (v7621 * v7615)
  t136 = (v7632 >> 0x3c)
  t137 = (v7641 >> 0x20)
  t138 = (v7643 >> (zext<64>(extract<7:0>(v7634)) & 0x3f))
  t139 = (v7608 ^ v7586)
  t140 = (v7657 * v7573)
  t141 = (v7650 ^ v7628)
  t142 = (v7668 * v7615)
  t143 = (v7675 ^ v7664)
  t144 = (v7686 ^ v7679)
  t145 = (v7697 ^ v7695)
  t146 = (v7699 * v7695)
  t147 = (v7710 >> 0x3c)
  t148 = (v7719 >> 0x20)
  t149 = (v7721 >> (zext<64>(extract<7:0>(v7712)) & 0x3f))
  t150 = (v7728 ^ v7706)
  t151 = (v7735 * v7695)
  t152 = (v7742 ^ v7664)
  t153 = (v7753 ^ v7746)
  t154 = (v7755 | v7688)
  t155 = concat(extract<63:8>(v7688), ((v7803 == 1) ? 0x1 : 0x0))
  t156 = (v7809 ^ v7807)
  t157 = (v7811 * v7807)
  t158 = (v7822 >> 0x3c)
  t159 = (v7831 >> 0x20)
  t160 = (v7833 >> (zext<64>(extract<7:0>(v7824)) & 0x3f))
  t161 = (v7840 ^ v7818)
  t162 = (v7847 * v7807)
  t163 = concat(0x0, (0x1 & ((v7803 == 1) ? 0x1 : 0x0)))
  t164 = (v7854 ^ v7664)
  t165 = concat(0x0, ((v7880 == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v7902)
  t167 = zext<?>(v7905)
  t168 = (v7928 ^ v7926)
  t169 = (v7930 * v7926)
  t170 = (v7941 >> 0x3c)
  t171 = (v7950 >> 0x20)
  t172 = (v7952 >> (zext<64>(extract<7:0>(v7943)) & 0x3f))
  t173 = (v7959 ^ v7937)
  t174 = (v7966 * v7926)
  t175 = (v7973 ^ v7664)
  t176 = (v8003 - v7796)
  t177 = (v8026 + v8005)
  t178 = (v8028 * v7913)
  t179 = (v8276 + v8036)
  t180 = (v8286 - v8278)
  t181 = (v8481 - v8278)
  t182 = (v8488 - v8309)
  t183 = (v8504 + v8496)
  t184 = (v8518 ^ v8514)
  t185 = (v8520 * v8514)
  t186 = (v8531 >> 0x3c)
  t187 = (v8540 >> 0x20)
  t188 = (v8542 >> (zext<64>(extract<7:0>(v8533)) & 0x3f))
  t189 = (v8562 - v8278)
  t190 = (v8564 - v8560)
  t191 = (v8549 ^ v8527)
  t192 = (v8580 * v8514)
  t193 = (v8593 ^ v8591)
  t194 = (v8595 * v8591)
  t195 = (v8606 >> 0x3c)
  t196 = (v8615 >> 0x20)
  t197 = (v8617 >> (zext<64>(extract<7:0>(v8608)) & 0x3f))
  t198 = (v8624 ^ v8602)
  t199 = (v8631 * v8591)
  t200 = (v8638 ^ v8587)
  t201 = (v8649 ^ v8642)
  t202 = (v8660 ^ v8658)
  t203 = (v8662 * v8658)
  t204 = (v8673 >> 0x3c)
  t205 = (v8682 >> 0x20)
  t206 = (v8684 >> (zext<64>(extract<7:0>(v8675)) & 0x3f))
  t207 = (v8691 ^ v8669)
  t208 = (v8698 * v8658)
  t209 = (v8705 ^ v8587)
  t210 = (v8718 ^ v8716)
  t211 = (v8720 * v8716)
  t212 = (v8731 >> 0x3c)
  t213 = (v8740 >> 0x20)
  t214 = (v8742 >> (zext<64>(extract<7:0>(v8733)) & 0x3f))
  t215 = (v8756 ^ v8709)
  t216 = (v8758 | v8651)
  t217 = (v8749 ^ v8727)
  t218 = (v8772 * v8716)
  t219 = (v8779 ^ v8587)
  t220 = (v8790 ^ v8783)
  t221 = (v8792 | v8765)
  t222 = concat(0x0, ((v8841 == 1) ? 0x1 : 0x0))
  t223 = (v8516 ^ v8852)
  t224 = (v8854 * v8852)
  t225 = (v8865 >> 0x3c)
  t226 = (v8874 >> 0x20)
  t227 = (v8876 >> (zext<64>(extract<7:0>(v8867)) & 0x3f))
  t228 = (v8883 ^ v8861)
  t229 = (v8890 * v8852)
  t230 = (v8897 ^ v8587)
  t231 = (v8908 - v8278)
  t232 = (v8910 - v8309)
  t233 = (v8942 + v8934)
  t234 = (v8971 + v8036)
  t235 = (v8979 + v8560)
  t236 = (v8995 + v9007)
  t237 = (v7984 - v9099)
  t238 = (v9111 + v9103)
  t239 = (v9113 * v9121)
  t240 = (v9121 | v9097)
  t241 = (v8901 + v8952)
  t242 = (v9079 * v9138)
  t243 = (v9145 - v9064)
  t244 = (v9157 - v9153)
  t245 = (v9173 + v9165)
  t246 = (v9192 * v9138)
  t247 = (v9138 * v9198)
  t248 = (v9204 + v9200)
  t249 = (v9200 - v9214)
  t250 = (v9226 + v9218)
  t251 = (v9242 + v9007)
  t252 = (v9250 + 0xaca63)
  t253 = (v9333 - v9335)
  t254 = (v9335 >> 0x15)
  t255 = (v9357 - v9331)
  t256 = zext<?>(v9408)
  t257 = (v9411 - v9413)
  t258 = (v9294 - v9406)
  t259 = (v9520 + v9512)
  t260 = (v9153 + v9040)
  t261 = (v9561 + v9553)
  t262 = (v9614 + v9123)
  t263 = (v9194 + v9590)
  t264 = (v9641 + v9214)
  t265 = (v9673 + v9665)
  t266 = (v9675 + v9017)
  t267 = extract<63:56>(v2048)
  t268 = extract<55:48>(v2048)
  t269 = extract<47:40>(v2048)
  t270 = extract<39:32>(v2048)
  t271 = extract<31:24>(v2048)
  t272 = extract<23:16>(v2048)
  t273 = extract<15:8>(v2048)
  t274 = extract<63:56>(v2050)
  t275 = extract<55:48>(v2050)
  t276 = extract<47:40>(v2050)
  t277 = extract<39:32>(v2050)
  t278 = extract<31:24>(v2050)
  t279 = extract<23:16>(v2050)
  t280 = extract<15:8>(v2050)
  t281 = extract<63:56>(v2054)
  t282 = extract<55:48>(v2054)
  t283 = extract<47:40>(v2054)
  t284 = extract<39:32>(v2054)
  t285 = extract<31:24>(v2054)
  t286 = extract<23:16>(v2054)
  t287 = extract<15:8>(v2054)
  t288 = extract<63:56>(v2058)
  t289 = extract<55:48>(v2058)
  t290 = extract<47:40>(v2058)
  t291 = extract<39:32>(v2058)
  t292 = extract<31:24>(v2058)
  t293 = extract<23:16>(v2058)
  t294 = extract<15:8>(v2058)
  t295 = extract<63:56>(v2056)
  t296 = extract<55:48>(v2056)
  t297 = extract<47:40>(v2056)
  t298 = extract<39:32>(v2056)
  t299 = extract<31:24>(v2056)
  t300 = extract<23:16>(v2056)
  t301 = extract<15:8>(v2056)
  t302 = extract<63:56>(v2051)
  t303 = extract<55:48>(v2051)
  t304 = extract<47:40>(v2051)
  t305 = extract<39:32>(v2051)
  t306 = extract<31:24>(v2051)
  t307 = extract<23:16>(v2051)
  t308 = extract<15:8>(v2051)
  t309 = extract<63:56>(v2053)
  t310 = extract<55:48>(v2053)
  t311 = extract<47:40>(v2053)
  t312 = extract<39:32>(v2053)
  t313 = extract<31:24>(v2053)
  t314 = extract<23:16>(v2053)
  t315 = extract<15:8>(v2053)
  t316 = extract<63:56>(v2055)
  t317 = extract<55:48>(v2055)
  t318 = extract<47:40>(v2055)
  t319 = extract<39:32>(v2055)
  t320 = extract<31:24>(v2055)
  t321 = extract<23:16>(v2055)
  t322 = extract<15:8>(v2055)
  t323 = extract<63:56>(v2057)
  t324 = extract<55:48>(v2057)
  t325 = extract<47:40>(v2057)
  t326 = extract<39:32>(v2057)
  t327 = extract<31:24>(v2057)
  t328 = extract<23:16>(v2057)
  t329 = extract<15:8>(v2057)
  t330 = extract<63:56>(v2403)
  t331 = extract<55:48>(v2403)
  t332 = extract<47:40>(v2403)
  t333 = extract<39:32>(v2403)
  t334 = extract<31:24>(v2403)
  t335 = extract<23:16>(v2403)
  t336 = extract<15:8>(v2403)
  t337 = extract<63:56>(v2059)
  t338 = extract<55:48>(v2059)
  t339 = extract<47:40>(v2059)
  t340 = extract<39:32>(v2059)
  t341 = extract<31:24>(v2059)
  t342 = extract<23:16>(v2059)
  t343 = extract<15:8>(v2059)
  t344 = extract<63:56>(v2049)
  t345 = extract<55:48>(v2049)
  t346 = extract<47:40>(v2049)
  t347 = extract<39:32>(v2049)
  t348 = extract<31:24>(v2049)
  t349 = extract<23:16>(v2049)
  t350 = extract<15:8>(v2049)
  t351 = extract<63:56>(v2792)
  t352 = extract<55:48>(v2792)
  t353 = extract<47:40>(v2792)
  t354 = extract<39:32>(v2792)
  t355 = extract<31:24>(v2792)
  t356 = extract<23:16>(v2792)
  t357 = extract<15:8>(v2792)
  t358 = extract<31:0>(v2959)
  t359 = (v2968 | 0xff)
  t360 = (extract<31:0>(v2959) - v2971)
  t361 = (v2979 + 0xff)
  t362 = extract<63:56>(v3513)
  t363 = extract<55:48>(v3513)
  t364 = extract<47:40>(v3513)
  t365 = extract<39:32>(v3513)
  t366 = extract<31:24>(v3513)
  t367 = extract<23:16>(v3513)
  t368 = extract<15:8>(v3513)
  t369 = extract<63:56>(v3526)
  t370 = extract<55:48>(v3526)
  t371 = extract<47:40>(v3526)
  t372 = extract<39:32>(v3526)
  t373 = extract<31:24>(v3526)
  t374 = extract<23:16>(v3526)
  t375 = extract<15:8>(v3526)
  t376 = extract<63:56>(v3552)
  t377 = extract<55:48>(v3552)
  t378 = extract<47:40>(v3552)
  t379 = extract<39:32>(v3552)
  t380 = extract<31:24>(v3552)
  t381 = extract<23:16>(v3552)
  t382 = extract<15:8>(v3552)
  t383 = extract<63:56>(v3013)
  t384 = extract<55:48>(v3013)
  t385 = extract<47:40>(v3013)
  t386 = extract<39:32>(v3013)
  t387 = extract<31:24>(v3013)
  t388 = extract<23:16>(v3013)
  t389 = extract<15:8>(v3013)
  t390 = (v3949 - v3956)
  t391 = extract<63:56>(v3966)
  t392 = extract<55:48>(v3966)
  t393 = extract<47:40>(v3966)
  t394 = extract<39:32>(v3966)
  t395 = extract<31:24>(v3966)
  t396 = extract<23:16>(v3966)
  t397 = extract<15:8>(v3966)
  t398 = extract<63:56>(v5457)
  t399 = extract<55:48>(v5457)
  t400 = extract<47:40>(v5457)
  t401 = extract<39:32>(v5457)
  t402 = extract<31:24>(v5457)
  t403 = extract<23:16>(v5457)
  t404 = extract<15:8>(v5457)
  t405 = extract<63:56>(v5430)
  t406 = extract<55:48>(v5430)
  t407 = extract<47:40>(v5430)
  t408 = extract<39:32>(v5430)
  t409 = extract<31:24>(v5430)
  t410 = extract<23:16>(v5430)
  t411 = extract<15:8>(v5430)
  t412 = extract<31:0>(v5487)
  t413 = extract<63:56>(v5508)
  t414 = extract<55:48>(v5508)
  t415 = extract<47:40>(v5508)
  t416 = extract<39:32>(v5508)
  t417 = extract<31:24>(v5508)
  t418 = extract<23:16>(v5508)
  t419 = extract<15:8>(v5508)
  t420 = extract<63:56>(v5615)
  t421 = extract<55:48>(v5615)
  t422 = extract<47:40>(v5615)
  t423 = extract<39:32>(v5615)
  t424 = extract<31:24>(v5615)
  t425 = extract<23:16>(v5615)
  t426 = extract<15:8>(v5615)
  t427 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v5624, v5625, v5626, v5627, v5628, v5629, v5630, v5631)
  t428 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t429 = concat(v5583, v5584, v5585, v5586, v5587, v5588, v5589, v5590, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t430 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t431 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5550, v5551, v5552, v5553, v5554, v5555, v5556, v5557)
  t432 = concat(v5517, v5518, v5519, v5520, v5521, v5522, v5523, v5524, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t433 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t434 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t435 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v5477, v5478, v5479, v5480, v5481, v5482, v5483, v5484)
  t436 = concat(v5466, v5467, v5468, v5469, v5470, v5471, v5472, v5473, v5387, v5388, v5389, v5390, v5391, v5392, v5393, v5394)
  t437 = extract<63:56>(v5782)
  t438 = extract<55:48>(v5782)
  t439 = extract<47:40>(v5782)
  t440 = extract<39:32>(v5782)
  t441 = extract<31:24>(v5782)
  t442 = extract<23:16>(v5782)
  t443 = extract<15:8>(v5782)
  t444 = extract<63:56>(v6708)
  t445 = extract<55:48>(v6708)
  t446 = extract<47:40>(v6708)
  t447 = extract<39:32>(v6708)
  t448 = extract<31:24>(v6708)
  t449 = extract<23:16>(v6708)
  t450 = extract<15:8>(v6708)
  t451 = extract<31:0>(v6875)
  t452 = (v6884 | 0xff)
  t453 = (extract<31:0>(v6875) - v6887)
  t454 = (v6895 + 0xff)
  t455 = extract<63:56>(v7429)
  t456 = extract<55:48>(v7429)
  t457 = extract<47:40>(v7429)
  t458 = extract<39:32>(v7429)
  t459 = extract<31:24>(v7429)
  t460 = extract<23:16>(v7429)
  t461 = extract<15:8>(v7429)
  t462 = extract<63:56>(v7442)
  t463 = extract<55:48>(v7442)
  t464 = extract<47:40>(v7442)
  t465 = extract<39:32>(v7442)
  t466 = extract<31:24>(v7442)
  t467 = extract<23:16>(v7442)
  t468 = extract<15:8>(v7442)
  t469 = extract<63:56>(v7468)
  t470 = extract<55:48>(v7468)
  t471 = extract<47:40>(v7468)
  t472 = extract<39:32>(v7468)
  t473 = extract<31:24>(v7468)
  t474 = extract<23:16>(v7468)
  t475 = extract<15:8>(v7468)
  t476 = extract<63:56>(v6929)
  t477 = extract<55:48>(v6929)
  t478 = extract<47:40>(v6929)
  t479 = extract<39:32>(v6929)
  t480 = extract<31:24>(v6929)
  t481 = extract<23:16>(v6929)
  t482 = extract<15:8>(v6929)
  t483 = (v7865 - v7872)
  t484 = extract<63:56>(v7882)
  t485 = extract<55:48>(v7882)
  t486 = extract<47:40>(v7882)
  t487 = extract<39:32>(v7882)
  t488 = extract<31:24>(v7882)
  t489 = extract<23:16>(v7882)
  t490 = extract<15:8>(v7882)
  t491 = (0x1 & ((v7803 == 1) ? 0x1 : 0x0))
  t492 = zext<?>(v7901)
  t493 = (extract<31:0>(v7899) & v7902)
  t494 = extract<63:56>(v7906)
  t495 = extract<55:48>(v7906)
  t496 = extract<47:40>(v7906)
  t497 = extract<39:32>(v7906)
  t498 = extract<31:24>(v7905)
  t499 = extract<23:16>(v7905)
  t500 = extract<15:8>(v7905)
  t501 = extract<63:56>(v8036)
  t502 = extract<55:48>(v8036)
  t503 = extract<47:40>(v8036)
  t504 = extract<39:32>(v8036)
  t505 = extract<31:24>(v8036)
  t506 = extract<23:16>(v8036)
  t507 = extract<15:8>(v8036)
  t508 = extract<63:56>(v9017)
  t509 = extract<55:48>(v9017)
  t510 = extract<47:40>(v9017)
  t511 = extract<39:32>(v9017)
  t512 = extract<31:24>(v9017)
  t513 = extract<23:16>(v9017)
  t514 = extract<15:8>(v9017)
  t515 = extract<63:56>(v9123)
  t516 = extract<55:48>(v9123)
  t517 = extract<47:40>(v9123)
  t518 = extract<39:32>(v9123)
  t519 = extract<31:24>(v9123)
  t520 = extract<23:16>(v9123)
  t521 = extract<15:8>(v9123)
  t522 = extract<63:56>(v9303)
  t523 = extract<55:48>(v9303)
  t524 = extract<47:40>(v9303)
  t525 = extract<39:32>(v9303)
  t526 = extract<31:24>(v9303)
  t527 = extract<23:16>(v9303)
  t528 = extract<15:8>(v9303)
  t529 = extract<63:56>(v9376)
  t530 = extract<55:48>(v9376)
  t531 = extract<47:40>(v9376)
  t532 = extract<39:32>(v9376)
  t533 = extract<31:24>(v9376)
  t534 = extract<23:16>(v9376)
  t535 = extract<15:8>(v9376)
  t536 = extract<63:56>(v9349)
  t537 = extract<55:48>(v9349)
  t538 = extract<47:40>(v9349)
  t539 = extract<39:32>(v9349)
  t540 = extract<31:24>(v9349)
  t541 = extract<23:16>(v9349)
  t542 = extract<15:8>(v9349)
  t543 = extract<31:0>(v9406)
  t544 = extract<63:56>(v9427)
  t545 = extract<55:48>(v9427)
  t546 = extract<47:40>(v9427)
  t547 = extract<39:32>(v9427)
  t548 = extract<31:24>(v9427)
  t549 = extract<23:16>(v9427)
  t550 = extract<15:8>(v9427)
  t551 = extract<63:56>(v9534)
  t552 = extract<55:48>(v9534)
  t553 = extract<47:40>(v9534)
  t554 = extract<39:32>(v9534)
  t555 = extract<31:24>(v9534)
  t556 = extract<23:16>(v9534)
  t557 = extract<15:8>(v9534)
  t558 = extract<63:56>(v9571)
  t559 = extract<55:48>(v9571)
  t560 = extract<47:40>(v9571)
  t561 = extract<39:32>(v9571)
  t562 = extract<31:24>(v9571)
  t563 = extract<23:16>(v9571)
  t564 = extract<15:8>(v9571)
  t565 = extract<63:56>(v9622)
  t566 = extract<55:48>(v9622)
  t567 = extract<47:40>(v9622)
  t568 = extract<39:32>(v9622)
  t569 = extract<31:24>(v9622)
  t570 = extract<23:16>(v9622)
  t571 = extract<15:8>(v9622)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421614d2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c89975: mov rbp, rsp
    rbp = v2770;

    // 0x141c8997f: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141c89984: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141c8998c: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x141c8999b: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141c89a24: mov rax, rdx
    rax = v2792;

    // 0x141c89a27: shr rax, 0x27
    rax = t1;

    // 0x141c89a30: mov ebx, eax
    rbx = t2;

    // 0x141c89a32: or ebx, esi
    rbx = t3;

    // 0x141c89a34: sub eax, ebx
    rax = t4;

    // 0x141c89a36: add eax, esi
    rax = t5;

    // 0x141c89a38: shl rax, 0x27
    rax = t6;

    // 0x141c89a46: and r10, rdx
    r10 = t7;

    // 0x141c89a49: or r10, rax
    r10 = t8;

    // 0x141c89aab: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141c89abd: mov r14, rdx
    r14 = v3123;

    // 0x141c89ac0: xor r14, r11
    r14 = v3125;

    // 0x141c89ac7: mov rcx, r14
    rcx = v3136;

    // 0x141c89ace: mov r9, r14
    r9 = v3136;

    // 0x141c89ae5: mov rsi, r12
    rsi = v2673;

    // 0x141c89ae8: mov r12, rdx
    r12 = v3123;

    // 0x141c89aeb: xor r12, r15
    r12 = v3172;

    // 0x141c89af2: mov rcx, r12
    rcx = v3185;

    // 0x141c89af9: mov r14, r12
    r14 = v3185;

    // 0x141c89b1b: mov r12, rdx
    r12 = v3123;

    // 0x141c89b1e: xor r12, r15
    r12 = v3236;

    // 0x141c89b25: mov rcx, r12
    rcx = v3247;

    // 0x141c89b2c: mov r13, r12
    r13 = v3247;

    // 0x141c89b33: shr r13, cl
    r13 = v3262;

    // 0x141c89b64: mov r12, rdx
    r12 = v3123;

    // 0x141c89b6b: xor r12, r14
    r12 = v3313;

    // 0x141c89b72: mov rcx, r12
    rcx = v3335;

    // 0x141c89b79: mov r13, r12
    r13 = v3335;

    // 0x141c89b9e: mov rax, qword ptr [rbp - 0x20]
    rax = v2859;

    // 0x141c89ba6: mov r14, qword ptr [rbp - 0x18]
    r14 = v2927;

    // 0x141c89bcd: mov r12, rdx
    r12 = v3123;

    // 0x141c89bd0: xor r12, r15
    r12 = v3449;

    // 0x141c89bd7: mov rcx, r12
    rcx = v3460;

    // 0x141c89bde: mov r13, r12
    r13 = v3460;

    // 0x141c89bef: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x141c89bf6: mov rcx, qword ptr [rsi + 8]
    rcx = v2048;

    // 0x141c89bfe: mov rcx, qword ptr [rsi + 0xe8]
    rcx = v2051;

    // 0x141c89c17: mov rcx, qword ptr [rsi + 0x170]
    rcx = v2049;

    // 0x141c89c2c: mov rdx, qword ptr [rbp - 8]
    rdx = v2889;

    // 0x141c89c38: mov rax, rcx
    rax = v3565;

    // 0x141c89c6f: mov r15, qword ptr [rbp - 0x48]
    r15 = v2809;

    // 0x141c89c84: mov r14, qword ptr [rbp - 0x58]
    r14 = v2792;

    // 0x141c89c88: mov r9, r14
    r9 = v3659;

    // 0x141c89c8b: xor r9, r8
    r9 = t9;

    // 0x141c89c8e: imul r9, r8
    r9 = t10;

    // 0x141c89c92: mov rcx, r9
    rcx = v3670;

    // 0x141c89c95: shr rcx, 0x3c
    rcx = t11;

    // 0x141c89c99: mov rdx, r9
    rdx = v3670;

    // 0x141c89c9c: shr rdx, 0x20
    rdx = t12;

    // 0x141c89ca0: shr rdx, cl
    rdx = t13;

    // 0x141c89cad: mov r11, r14
    r11 = v3659;

    // 0x141c89cb0: mov rsi, r14
    rsi = v3659;

    // 0x141c89cb3: xor r11, r10
    r11 = t14;

    // 0x141c89cb6: imul r11, r10
    r11 = t15;

    // 0x141c89cba: mov rcx, r11
    rcx = v3712;

    // 0x141c89cbd: shr rcx, 0x3c
    rcx = t16;

    // 0x141c89cc1: mov r14, r11
    r14 = v3712;

    // 0x141c89cc4: shr r14, 0x20
    r14 = t17;

    // 0x141c89cc8: shr r14, cl
    r14 = t18;

    // 0x141c89ccb: xor rdx, r9
    rdx = t19;

    // 0x141c89cce: imul rdx, r8
    rdx = t20;

    // 0x141c89cd2: xor r14, r11
    r14 = t21;

    // 0x141c89cd5: imul r14, r10
    r14 = t22;

    // 0x141c89cd9: xor r14, rdx
    r14 = t23;

    // 0x141c89ce6: xor r8, r14
    r8 = t24;

    // 0x141c89cf3: mov r10, rsi
    r10 = v3703;

    // 0x141c89cf6: xor r10, r9
    r10 = t25;

    // 0x141c89cf9: imul r10, r9
    r10 = t26;

    // 0x141c89cfd: mov rcx, r10
    rcx = v3790;

    // 0x141c89d00: shr rcx, 0x3c
    rcx = t27;

    // 0x141c89d04: mov r11, r10
    r11 = v3790;

    // 0x141c89d07: shr r11, 0x20
    r11 = t28;

    // 0x141c89d0b: shr r11, cl
    r11 = t29;

    // 0x141c89d0e: xor r11, r10
    r11 = t30;

    // 0x141c89d11: imul r11, r9
    r11 = t31;

    // 0x141c89d15: xor r11, rdx
    r11 = t32;

    // 0x141c89d22: xor rcx, r11
    rcx = t33;

    // 0x141c89d39: sub r9, r12
    r9 = v3866;

    // 0x141c89d40: mov r14, r9
    r14 = v3876;

    // 0x141c89d43: or rcx, r8
    rcx = t34;

    // 0x141c89d46: sete r8b
    r8 = t35;

    // 0x141c89d54: mov r10, rsi
    r10 = v3703;

    // 0x141c89d57: xor r10, r9
    r10 = t36;

    // 0x141c89d5a: imul r10, r9
    r10 = t37;

    // 0x141c89d5e: mov rcx, r10
    rcx = v3902;

    // 0x141c89d61: shr rcx, 0x3c
    rcx = t38;

    // 0x141c89d65: mov r11, r10
    r11 = v3902;

    // 0x141c89d68: shr r11, 0x20
    r11 = t39;

    // 0x141c89d6c: shr r11, cl
    r11 = t40;

    // 0x141c89d6f: xor r11, r10
    r11 = t41;

    // 0x141c89d72: imul r11, r9
    r11 = t42;

    // 0x141c89d79: xor r11, rdx
    r11 = t43;

    // 0x141c89d89: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3526;

    // 0x141c89d8d: mov r10, rax
    r10 = v3591;

    // 0x141c89d99: sete cl
    rcx = t44;

    // 0x141c89da2: mov r8, rcx
    r8 = v3987;

    // 0x141c89db3: mov rdi, rsi
    rdi = v3703;

    // 0x141c89db6: xor rdi, rax
    rdi = t45;

    // 0x141c89db9: imul rdi, rax
    rdi = t46;

    // 0x141c89dbd: mov rcx, rdi
    rcx = v4018;

    // 0x141c89dc0: shr rcx, 0x3c
    rcx = t47;

    // 0x141c89dc4: mov r11, rdi
    r11 = v4018;

    // 0x141c89dc7: shr r11, 0x20
    r11 = t48;

    // 0x141c89dcb: shr r11, cl
    r11 = t49;

    // 0x141c89dce: xor r11, rdi
    r11 = t50;

    // 0x141c89dd1: imul r11, rax
    r11 = t51;

    // 0x141c89dd5: xor r11, rdx
    r11 = t52;

    // 0x141c89dd8: sub r11, r12
    r11 = v4058;

    // 0x141c89ddf: mov rax, r11
    rax = v4065;

    // 0x141c89de2: sub rax, r14
    rax = v4084;

    // 0x141c89de5: mov r9, r14
    r9 = v3880;

    // 0x141c89df6: add rcx, rax
    rcx = t53;

    // 0x141c89e1b: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3123;

    // 0x141c89e1f: mov r8, rbx
    r8 = v4146;

    // 0x141c89e22: xor r8, rdx
    r8 = v4144;

    // 0x141c89e29: mov rcx, r8
    rcx = v4157;

    // 0x141c89e30: mov rdi, r8
    rdi = v4157;

    // 0x141c89e3a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3104;

    // 0x141c89e3e: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3418;

    // 0x141c89e57: mov r8, rbx
    r8 = v4146;

    // 0x141c89e5a: mov r14, rbx
    r14 = v4146;

    // 0x141c89e5d: xor r8, rsi
    r8 = v4212;

    // 0x141c89e64: mov rcx, r8
    rcx = v4225;

    // 0x141c89e6b: mov rdx, r8
    rdx = v4225;

    // 0x141c89e96: mov r8, rbx
    r8 = v4146;

    // 0x141c89e99: xor r8, rdi
    r8 = v4281;

    // 0x141c89ea0: mov rcx, r8
    rcx = v4292;

    // 0x141c89ea7: mov r10, r8
    r10 = v4292;

    // 0x141c89ed1: add r15, qword ptr [rbp - 0x10]
    r15 = v4117;

    // 0x141c89edf: sub r10, r15
    r10 = v4367;

    // 0x141c89efd: mov r8, r14
    r8 = v4216;

    // 0x141c89f00: mov rdi, r14
    rdi = v4216;

    // 0x141c89f03: xor rdi, rsi
    rdi = v4403;

    // 0x141c89f0a: mov rcx, rdi
    rcx = v4416;

    // 0x141c89f11: mov r14, rdi
    r14 = v4416;

    // 0x141c89f39: mov r14, rcx
    r14 = v4487;

    // 0x141c89f46: mov rsi, r8
    rsi = v4405;

    // 0x141c89f49: xor rsi, rax
    rsi = v4491;

    // 0x141c89f50: mov rcx, rsi
    rcx = v4502;

    // 0x141c89f57: mov rdi, rsi
    rdi = v4502;

    // 0x141c89f75: sub rdi, r15
    rdi = v4562;

    // 0x141c89f78: sub rdi, r10
    rdi = v4569;

    // 0x141c89f92: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3513;

    // 0x141c89f96: mov rbx, rsi
    rbx = v4597;

    // 0x141c89f99: xor rbx, rdi
    rbx = t54;

    // 0x141c89f9c: imul rbx, rdi
    rbx = t55;

    // 0x141c89fa0: mov rcx, rbx
    rcx = v4608;

    // 0x141c89fa3: shr rcx, 0x3c
    rcx = t56;

    // 0x141c89fa7: mov rdx, rbx
    rdx = v4608;

    // 0x141c89faa: shr rdx, 0x20
    rdx = t57;

    // 0x141c89fae: shr rdx, cl
    rdx = t58;

    // 0x141c89fc3: sub r8, r15
    r8 = v4643;

    // 0x141c89fc6: sub r8, r13
    r8 = v4645;

    // 0x141c89fc9: xor rdx, rbx
    rdx = t59;

    // 0x141c89fcc: imul rdx, rdi
    rdx = t60;

    // 0x141c89fda: mov rbx, rsi
    rbx = v4597;

    // 0x141c89fdd: xor rbx, rdi
    rbx = t61;

    // 0x141c89fe0: imul rbx, rdi
    rbx = t62;

    // 0x141c89fe4: mov rcx, rbx
    rcx = v4683;

    // 0x141c89fe7: shr rcx, 0x3c
    rcx = t63;

    // 0x141c89feb: mov r14, rbx
    r14 = v4683;

    // 0x141c89fee: shr r14, 0x20
    r14 = t64;

    // 0x141c89ff2: shr r14, cl
    r14 = t65;

    // 0x141c89ff5: xor r14, rbx
    r14 = t66;

    // 0x141c89ff8: imul r14, rdi
    r14 = t67;

    // 0x141c89ffc: xor r14, rdx
    r14 = t68;

    // 0x141c8a009: xor rdi, r14
    rdi = t69;

    // 0x141c8a016: mov r12, rsi
    r12 = v4597;

    // 0x141c8a019: xor r12, r14
    r12 = t70;

    // 0x141c8a01c: imul r12, r14
    r12 = t71;

    // 0x141c8a020: mov rcx, r12
    rcx = v4750;

    // 0x141c8a023: shr rcx, 0x3c
    rcx = t72;

    // 0x141c8a027: mov rbx, r12
    rbx = v4750;

    // 0x141c8a02a: shr rbx, 0x20
    rbx = t73;

    // 0x141c8a02e: shr rbx, cl
    rbx = t74;

    // 0x141c8a031: xor rbx, r12
    rbx = t75;

    // 0x141c8a034: imul rbx, r14
    rbx = t76;

    // 0x141c8a038: xor rbx, rdx
    rbx = t77;

    // 0x141c8a045: mov rax, rsi
    rax = v4597;

    // 0x141c8a048: xor rax, r14
    rax = t78;

    // 0x141c8a04b: imul rax, r14
    rax = t79;

    // 0x141c8a04f: mov rcx, rax
    rcx = v4808;

    // 0x141c8a052: shr rcx, 0x3c
    rcx = t80;

    // 0x141c8a056: mov r12, rax
    r12 = v4808;

    // 0x141c8a059: shr r12, 0x20
    r12 = t81;

    // 0x141c8a05d: shr r12, cl
    r12 = t82;

    // 0x141c8a06a: xor rcx, rbx
    rcx = t83;

    // 0x141c8a06d: or rcx, rdi
    rcx = t84;

    // 0x141c8a070: xor r12, rax
    r12 = t85;

    // 0x141c8a073: imul r12, r14
    r12 = t86;

    // 0x141c8a077: xor r12, rdx
    r12 = t87;

    // 0x141c8a084: xor rax, r12
    rax = t88;

    // 0x141c8a087: mov r14, qword ptr [rbp - 0x38]
    r14 = v2828;

    // 0x141c8a08e: mov r12, qword ptr [rbp - 0x48]
    r12 = v2809;

    // 0x141c8a0a2: or rax, rcx
    rax = t89;

    // 0x141c8a0a5: sete dil
    rdi = t90;

    // 0x141c8a0b6: xor rsi, rax
    rsi = t91;

    // 0x141c8a0b9: imul rsi, rax
    rsi = t92;

    // 0x141c8a0bd: mov rcx, rsi
    rcx = v4942;

    // 0x141c8a0c0: shr rcx, 0x3c
    rcx = t93;

    // 0x141c8a0c4: mov rbx, rsi
    rbx = v4942;

    // 0x141c8a0c7: shr rbx, 0x20
    rbx = t94;

    // 0x141c8a0cb: shr rbx, cl
    rbx = t95;

    // 0x141c8a0ce: xor rbx, rsi
    rbx = t96;

    // 0x141c8a0d1: imul rbx, rax
    rbx = t97;

    // 0x141c8a0d5: xor rbx, rdx
    rbx = t98;

    // 0x141c8a0d8: mov rax, rbx
    rax = v4982;

    // 0x141c8a0db: sub rax, r15
    rax = v4989;

    // 0x141c8a0de: sub rax, r10
    rax = v4991;

    // 0x141c8a0e1: sub rax, r9
    rax = v4999;

    // 0x141c8a0e4: sub rax, r8
    rax = v5007;

    // 0x141c8a0f1: add rdx, rax
    rdx = t99;

    // 0x141c8a0f4: mov r9, qword ptr [rbp - 0x80]
    r9 = v3500;

    // 0x141c8a0f8: mov r10, qword ptr [rbp - 0x70]
    r10 = v3632;

    // 0x141c8a0fc: lea rcx, [r10 + r9]
    rcx = v5033;

    // 0x141c8a104: mov rax, qword ptr [rbp - 8]
    rax = v3880;

    // 0x141c8a108: add rax, rcx
    rax = v5037;

    // 0x141c8a10b: add rax, qword ptr [rbp - 0x10]
    rax = v5052;

    // 0x141c8a10f: add rax, r13
    rax = v5060;

    // 0x141c8a112: add rax, r8
    rax = v5068;

    // 0x141c8a126: add rax, rdx
    rax = v5090;

    // 0x141c8a137: mov rcx, r12
    rcx = v4884;

    // 0x141c8a14d: mov r8, rdx
    r8 = v5121;

    // 0x141c8a168: sub r15, r10
    r15 = v5168;

    // 0x141c8a16b: mov rax, qword ptr [rbp - 0x40]
    rax = v3848;

    // 0x141c8a173: sub r11, r15
    r11 = v4065;

    // 0x141c8a180: add r10, r11
    r10 = t100;

    // 0x141c8a183: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3987;

    // 0x141c8a18f: or rdx, rax
    rdx = v5178;

    // 0x141c8a192: add rbx, r9
    rbx = t101;

    // 0x141c8a199: sub rbx, r8
    rbx = t102;

    // 0x141c8a19c: sub rbx, r14
    rbx = v5238;

    // 0x141c8a1a9: add r13, rbx
    r13 = t103;

    // 0x141c8a1ac: mov r8, qword ptr [rbp - 0x28]
    r8 = v4533;

    // 0x141c8a1b0: or r8, qword ptr [rbp - 0x30]
    r8 = v4377;

    // 0x141c8a1da: add rbx, rdx
    rbx = v5285;

    // 0x141c8a1e1: sub rdx, rbx
    rdx = v5281;

    // 0x141c8a1ee: add r11, rdx
    r11 = v5307;

    // 0x141c8a1f1: mov rax, qword ptr [rbp - 0x68]
    rax = v4893;

    // 0x141c8a1f9: sub rdx, r11
    rdx = v5299;

    // 0x141c8a1fc: add rdx, rsi
    rdx = v5088;

    // 0x141c8a212: or rdi, rax
    rdi = v5317;

    // 0x141c8a222: mov r10, qword ptr [rbp - 0x88]
    r10 = v3174;

    // 0x141c8a229: mov rax, qword ptr [rbp - 8]
    rax = v5098;

    // 0x141c8a236: mov r12, qword ptr [rbp - 0x18]
    r12 = v3513;

    // 0x141c8a23a: mov rdx, r12
    rdx = v5412;

    // 0x141c8a23d: mov rax, qword ptr [rbp - 0x58]
    rax = v2792;

    // 0x141c8a241: sub rdx, rax
    rdx = t104;

    // 0x141c8a248: add rdx, rax
    rdx = v5416;

    // 0x141c8a24b: shr rax, cl
    rax = t105;

    // 0x141c8a24e: sub rax, r12
    rax = t106;

    // 0x141c8a255: add rax, r12
    rax = v5412;

    // 0x141c8a260: mov r8, qword ptr [rbp - 0x90]
    r8 = v3552;

    // 0x141c8a267: mov eax, r8d
    rax = t107;

    // 0x141c8a26a: mov rcx, rax
    rcx = v5490;

    // 0x141c8a26d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3526;

    // 0x141c8a271: sub rcx, rdx
    rcx = t108;

    // 0x141c8a278: add rcx, rdx
    rcx = v5494;

    // 0x141c8a282: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3123;

    // 0x141c8a286: sub rax, rcx
    rax = v5490;

    // 0x141c8a28d: add rax, rcx
    rax = v5527;

    // 0x141c8a297: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3539;

    // 0x141c8a29e: sub r12, rcx
    r12 = v5412;

    // 0x141c8a2a5: add r12, rcx
    r12 = v5560;

    // 0x141c8a2af: sub rsi, r8
    rsi = t109;

    // 0x141c8a2bc: add rax, rsi
    rax = t110;

    // 0x141c8a2c3: add rax, r8
    rax = v5487;

    // 0x141c8a2cd: add r14, qword ptr [rbp - 0x60]
    r14 = v5121;

    // 0x141c8a2de: add rax, r13
    rax = v5644;

    // 0x141c8a2e8: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2796;

    // 0x141c8a2ef: mov rax, qword ptr [rbp - 0x38]
    rax = v5037;

    // 0x141c8a2f6: add rax, r15
    rax = v5675;

    // 0x141c8a2f9: mov rsi, rax
    rsi = v5683;

    // 0x141c8a309: add rax, qword ptr [rbp - 0x10]
    rax = v5695;

    // 0x141c8a314: add r9, rcx
    r9 = v5671;

    // 0x141c8a317: add r9, rbx
    r9 = v5722;

    // 0x141c8a31a: add r9, r11
    r9 = v5730;

    // 0x141c8a31d: add r9, qword ptr [rbp - 0x40]
    r9 = v5738;

    // 0x141c8a332: mov r12, r10
    r12 = v5382;

    // 0x141c8a33c: pop rbp
    rbp = v2057;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v5652;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5703;

    // 0x14038d534: mov rsp, r12
    rsp = v5772;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t111;
    zmm0 = t112;
    zmm0 = t113;
    zmm0 = t114;
    zmm0 = t115;
    zmm0 = t116;
    zmm0 = t117;
    zmm0 = t118;
    zmm0 = t119;
    zmm0 = t120;

    // 0x14038d56b: mov r12, rsp
    r12 = v6594;

    // 0x141c89975: mov rbp, rsp
    rbp = v6686;

    // 0x141c8997f: mov rdx, qword ptr [r12 + 0x30]
    rdx = v5430;

    // 0x141c8999b: mov r14, qword ptr [r12 + 0x198]
    r14 = v6647;

    // 0x141c89a24: mov rax, rdx
    rax = v6708;

    // 0x141c89a27: shr rax, 0x27
    rax = t121;

    // 0x141c89a30: mov ebx, eax
    rbx = t122;

    // 0x141c89a32: or ebx, esi
    rbx = t123;

    // 0x141c89a34: sub eax, ebx
    rax = t124;

    // 0x141c89a36: add eax, esi
    rax = t125;

    // 0x141c89a38: shl rax, 0x27
    rax = t126;

    // 0x141c89a46: and r10, rdx
    r10 = t127;

    // 0x141c89a49: or r10, rax
    r10 = t128;

    // 0x141c89abd: mov r14, rdx
    r14 = v7039;

    // 0x141c89ac0: xor r14, r11
    r14 = v7041;

    // 0x141c89ac7: mov rcx, r14
    rcx = v7052;

    // 0x141c89ace: mov r9, r14
    r9 = v7052;

    // 0x141c89ae5: mov rsi, r12
    rsi = v6603;

    // 0x141c89ae8: mov r12, rdx
    r12 = v7039;

    // 0x141c89aeb: xor r12, r15
    r12 = v7088;

    // 0x141c89af2: mov rcx, r12
    rcx = v7101;

    // 0x141c89af9: mov r14, r12
    r14 = v7101;

    // 0x141c89b1b: mov r12, rdx
    r12 = v7039;

    // 0x141c89b1e: xor r12, r15
    r12 = v7152;

    // 0x141c89b25: mov rcx, r12
    rcx = v7163;

    // 0x141c89b2c: mov r13, r12
    r13 = v7163;

    // 0x141c89b33: shr r13, cl
    r13 = v7178;

    // 0x141c89b64: mov r12, rdx
    r12 = v7039;

    // 0x141c89b6b: xor r12, r14
    r12 = v7229;

    // 0x141c89b72: mov rcx, r12
    rcx = v7251;

    // 0x141c89b79: mov r13, r12
    r13 = v7251;

    // 0x141c89b9e: mov rax, qword ptr [rbp - 0x20]
    rax = v6775;

    // 0x141c89ba6: mov r14, qword ptr [rbp - 0x18]
    r14 = v6843;

    // 0x141c89bcd: mov r12, rdx
    r12 = v7039;

    // 0x141c89bd0: xor r12, r15
    r12 = v7365;

    // 0x141c89bd7: mov rcx, r12
    rcx = v7376;

    // 0x141c89bde: mov r13, r12
    r13 = v7376;

    // 0x141c89bef: mov rcx, qword ptr [rsi]
    rcx = v6626;

    // 0x141c89bf6: mov rcx, qword ptr [rsi + 8]
    rcx = v5457;

    // 0x141c89bfe: mov rcx, qword ptr [rsi + 0xe8]
    rcx = v5508;

    // 0x141c89c17: mov rcx, qword ptr [rsi + 0x170]
    rcx = v5615;

    // 0x141c89c2c: mov rdx, qword ptr [rbp - 8]
    rdx = v6805;

    // 0x141c89c38: mov rax, rcx
    rax = v7481;

    // 0x141c89c6f: mov r15, qword ptr [rbp - 0x48]
    r15 = v6725;

    // 0x141c89c84: mov r14, qword ptr [rbp - 0x58]
    r14 = v6708;

    // 0x141c89c88: mov r9, r14
    r9 = v7575;

    // 0x141c89c8b: xor r9, r8
    r9 = t129;

    // 0x141c89c8e: imul r9, r8
    r9 = t130;

    // 0x141c89c92: mov rcx, r9
    rcx = v7586;

    // 0x141c89c95: shr rcx, 0x3c
    rcx = t131;

    // 0x141c89c99: mov rdx, r9
    rdx = v7586;

    // 0x141c89c9c: shr rdx, 0x20
    rdx = t132;

    // 0x141c89ca0: shr rdx, cl
    rdx = t133;

    // 0x141c89cad: mov r11, r14
    r11 = v7575;

    // 0x141c89cb0: mov rsi, r14
    rsi = v7575;

    // 0x141c89cb3: xor r11, r10
    r11 = t134;

    // 0x141c89cb6: imul r11, r10
    r11 = t135;

    // 0x141c89cba: mov rcx, r11
    rcx = v7628;

    // 0x141c89cbd: shr rcx, 0x3c
    rcx = t136;

    // 0x141c89cc1: mov r14, r11
    r14 = v7628;

    // 0x141c89cc4: shr r14, 0x20
    r14 = t137;

    // 0x141c89cc8: shr r14, cl
    r14 = t138;

    // 0x141c89ccb: xor rdx, r9
    rdx = t139;

    // 0x141c89cce: imul rdx, r8
    rdx = t140;

    // 0x141c89cd2: xor r14, r11
    r14 = t141;

    // 0x141c89cd5: imul r14, r10
    r14 = t142;

    // 0x141c89cd9: xor r14, rdx
    r14 = t143;

    // 0x141c89ce6: xor r8, r14
    r8 = t144;

    // 0x141c89cf3: mov r10, rsi
    r10 = v7619;

    // 0x141c89cf6: xor r10, r9
    r10 = t145;

    // 0x141c89cf9: imul r10, r9
    r10 = t146;

    // 0x141c89cfd: mov rcx, r10
    rcx = v7706;

    // 0x141c89d00: shr rcx, 0x3c
    rcx = t147;

    // 0x141c89d04: mov r11, r10
    r11 = v7706;

    // 0x141c89d07: shr r11, 0x20
    r11 = t148;

    // 0x141c89d0b: shr r11, cl
    r11 = t149;

    // 0x141c89d0e: xor r11, r10
    r11 = t150;

    // 0x141c89d11: imul r11, r9
    r11 = t151;

    // 0x141c89d15: xor r11, rdx
    r11 = t152;

    // 0x141c89d22: xor rcx, r11
    rcx = t153;

    // 0x141c89d39: sub r9, r12
    r9 = v7782;

    // 0x141c89d3c: imul r9, r10
    r9 = v7784;

    // 0x141c89d40: mov r14, r9
    r14 = v7792;

    // 0x141c89d43: or rcx, r8
    rcx = t154;

    // 0x141c89d46: sete r8b
    r8 = t155;

    // 0x141c89d54: mov r10, rsi
    r10 = v7619;

    // 0x141c89d57: xor r10, r9
    r10 = t156;

    // 0x141c89d5a: imul r10, r9
    r10 = t157;

    // 0x141c89d5e: mov rcx, r10
    rcx = v7818;

    // 0x141c89d61: shr rcx, 0x3c
    rcx = t158;

    // 0x141c89d65: mov r11, r10
    r11 = v7818;

    // 0x141c89d68: shr r11, 0x20
    r11 = t159;

    // 0x141c89d6c: shr r11, cl
    r11 = t160;

    // 0x141c89d6f: xor r11, r10
    r11 = t161;

    // 0x141c89d72: imul r11, r9
    r11 = t162;

    // 0x141c89d76: and dil, r8b
    rdi = t163;

    // 0x141c89d79: xor r11, rdx
    r11 = t164;

    // 0x141c89d89: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7442;

    // 0x141c89d8d: mov r10, rax
    r10 = v7507;

    // 0x141c89d99: sete cl
    rcx = t165;

    // 0x141c89d9c: movzx eax, dil
    rax = t166;

    // 0x141c89da0: and ecx, eax
    rcx = t167;

    // 0x141c89da2: mov r8, rcx
    r8 = v7906;

    // 0x141c89db3: mov rdi, rsi
    rdi = v7619;

    // 0x141c89db6: xor rdi, rax
    rdi = t168;

    // 0x141c89db9: imul rdi, rax
    rdi = t169;

    // 0x141c89dbd: mov rcx, rdi
    rcx = v7937;

    // 0x141c89dc0: shr rcx, 0x3c
    rcx = t170;

    // 0x141c89dc4: mov r11, rdi
    r11 = v7937;

    // 0x141c89dc7: shr r11, 0x20
    r11 = t171;

    // 0x141c89dcb: shr r11, cl
    r11 = t172;

    // 0x141c89dce: xor r11, rdi
    r11 = t173;

    // 0x141c89dd1: imul r11, rax
    r11 = t174;

    // 0x141c89dd5: xor r11, rdx
    r11 = t175;

    // 0x141c89dd8: sub r11, r12
    r11 = v7977;

    // 0x141c89ddf: mov rax, r11
    rax = v7984;

    // 0x141c89de2: sub rax, r14
    rax = t176;

    // 0x141c89de5: mov r9, r14
    r9 = v7796;

    // 0x141c89df6: add rcx, rax
    rcx = t177;

    // 0x141c89df9: imul rcx, r8
    rcx = t178;

    // 0x141c89e1b: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7039;

    // 0x141c89e1f: mov r8, rbx
    r8 = v8065;

    // 0x141c89e22: xor r8, rdx
    r8 = v8063;

    // 0x141c89e29: mov rcx, r8
    rcx = v8076;

    // 0x141c89e30: mov rdi, r8
    rdi = v8076;

    // 0x141c89e3a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7020;

    // 0x141c89e3e: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7334;

    // 0x141c89e57: mov r8, rbx
    r8 = v8065;

    // 0x141c89e5a: mov r14, rbx
    r14 = v8065;

    // 0x141c89e5d: xor r8, rsi
    r8 = v8131;

    // 0x141c89e64: mov rcx, r8
    rcx = v8144;

    // 0x141c89e6b: mov rdx, r8
    rdx = v8144;

    // 0x141c89e96: mov r8, rbx
    r8 = v8065;

    // 0x141c89e99: xor r8, rdi
    r8 = v8200;

    // 0x141c89ea0: mov rcx, r8
    rcx = v8211;

    // 0x141c89ea7: mov r10, r8
    r10 = v8211;

    // 0x141c89ecd: lea r15, [r12 + r9]
    r15 = v8013;

    // 0x141c89ed1: add r15, qword ptr [rbp - 0x10]
    r15 = t179;

    // 0x141c89edf: sub r10, r15
    r10 = t180;

    // 0x141c89ee9: imul r10, rdi
    r10 = v8288;

    // 0x141c89efd: mov r8, r14
    r8 = v8135;

    // 0x141c89f00: mov rdi, r14
    rdi = v8135;

    // 0x141c89f03: xor rdi, rsi
    rdi = v8322;

    // 0x141c89f0a: mov rcx, rdi
    rcx = v8335;

    // 0x141c89f11: mov r14, rdi
    r14 = v8335;

    // 0x141c89f39: mov r14, rcx
    r14 = v8406;

    // 0x141c89f46: mov rsi, r8
    rsi = v8324;

    // 0x141c89f49: xor rsi, rax
    rsi = v8410;

    // 0x141c89f50: mov rcx, rsi
    rcx = v8421;

    // 0x141c89f57: mov rdi, rsi
    rdi = v8421;

    // 0x141c89f75: sub rdi, r15
    rdi = t181;

    // 0x141c89f78: sub rdi, r10
    rdi = t182;

    // 0x141c89f85: add r9, rdi
    r9 = t183;

    // 0x141c89f92: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7429;

    // 0x141c89f96: mov rbx, rsi
    rbx = v8516;

    // 0x141c89f99: xor rbx, rdi
    rbx = t184;

    // 0x141c89f9c: imul rbx, rdi
    rbx = t185;

    // 0x141c89fa0: mov rcx, rbx
    rcx = v8527;

    // 0x141c89fa3: shr rcx, 0x3c
    rcx = t186;

    // 0x141c89fa7: mov rdx, rbx
    rdx = v8527;

    // 0x141c89faa: shr rdx, 0x20
    rdx = t187;

    // 0x141c89fae: shr rdx, cl
    rdx = t188;

    // 0x141c89fb5: lea r13, [r10 + r9]
    r13 = v8309;

    // 0x141c89fc3: sub r8, r15
    r8 = t189;

    // 0x141c89fc6: sub r8, r13
    r8 = t190;

    // 0x141c89fc9: xor rdx, rbx
    rdx = t191;

    // 0x141c89fcc: imul rdx, rdi
    rdx = t192;

    // 0x141c89fda: mov rbx, rsi
    rbx = v8516;

    // 0x141c89fdd: xor rbx, rdi
    rbx = t193;

    // 0x141c89fe0: imul rbx, rdi
    rbx = t194;

    // 0x141c89fe4: mov rcx, rbx
    rcx = v8602;

    // 0x141c89fe7: shr rcx, 0x3c
    rcx = t195;

    // 0x141c89feb: mov r14, rbx
    r14 = v8602;

    // 0x141c89fee: shr r14, 0x20
    r14 = t196;

    // 0x141c89ff2: shr r14, cl
    r14 = t197;

    // 0x141c89ff5: xor r14, rbx
    r14 = t198;

    // 0x141c89ff8: imul r14, rdi
    r14 = t199;

    // 0x141c89ffc: xor r14, rdx
    r14 = t200;

    // 0x141c8a009: xor rdi, r14
    rdi = t201;

    // 0x141c8a016: mov r12, rsi
    r12 = v8516;

    // 0x141c8a019: xor r12, r14
    r12 = t202;

    // 0x141c8a01c: imul r12, r14
    r12 = t203;

    // 0x141c8a020: mov rcx, r12
    rcx = v8669;

    // 0x141c8a023: shr rcx, 0x3c
    rcx = t204;

    // 0x141c8a027: mov rbx, r12
    rbx = v8669;

    // 0x141c8a02a: shr rbx, 0x20
    rbx = t205;

    // 0x141c8a02e: shr rbx, cl
    rbx = t206;

    // 0x141c8a031: xor rbx, r12
    rbx = t207;

    // 0x141c8a034: imul rbx, r14
    rbx = t208;

    // 0x141c8a038: xor rbx, rdx
    rbx = t209;

    // 0x141c8a045: mov rax, rsi
    rax = v8516;

    // 0x141c8a048: xor rax, r14
    rax = t210;

    // 0x141c8a04b: imul rax, r14
    rax = t211;

    // 0x141c8a04f: mov rcx, rax
    rcx = v8727;

    // 0x141c8a052: shr rcx, 0x3c
    rcx = t212;

    // 0x141c8a056: mov r12, rax
    r12 = v8727;

    // 0x141c8a059: shr r12, 0x20
    r12 = t213;

    // 0x141c8a05d: shr r12, cl
    r12 = t214;

    // 0x141c8a06a: xor rcx, rbx
    rcx = t215;

    // 0x141c8a06d: or rcx, rdi
    rcx = t216;

    // 0x141c8a070: xor r12, rax
    r12 = t217;

    // 0x141c8a073: imul r12, r14
    r12 = t218;

    // 0x141c8a077: xor r12, rdx
    r12 = t219;

    // 0x141c8a084: xor rax, r12
    rax = t220;

    // 0x141c8a087: mov r14, qword ptr [rbp - 0x38]
    r14 = v6744;

    // 0x141c8a08e: mov r12, qword ptr [rbp - 0x48]
    r12 = v6725;

    // 0x141c8a0a2: or rax, rcx
    rax = t221;

    // 0x141c8a0a5: sete dil
    rdi = t222;

    // 0x141c8a0b6: xor rsi, rax
    rsi = t223;

    // 0x141c8a0b9: imul rsi, rax
    rsi = t224;

    // 0x141c8a0bd: mov rcx, rsi
    rcx = v8861;

    // 0x141c8a0c0: shr rcx, 0x3c
    rcx = t225;

    // 0x141c8a0c4: mov rbx, rsi
    rbx = v8861;

    // 0x141c8a0c7: shr rbx, 0x20
    rbx = t226;

    // 0x141c8a0cb: shr rbx, cl
    rbx = t227;

    // 0x141c8a0ce: xor rbx, rsi
    rbx = t228;

    // 0x141c8a0d1: imul rbx, rax
    rbx = t229;

    // 0x141c8a0d5: xor rbx, rdx
    rbx = t230;

    // 0x141c8a0d8: mov rax, rbx
    rax = v8901;

    // 0x141c8a0db: sub rax, r15
    rax = t231;

    // 0x141c8a0de: sub rax, r10
    rax = t232;

    // 0x141c8a0e1: sub rax, r9
    rax = v8918;

    // 0x141c8a0e4: sub rax, r8
    rax = v8926;

    // 0x141c8a0f1: add rdx, rax
    rdx = t233;

    // 0x141c8a0f4: mov r9, qword ptr [rbp - 0x80]
    r9 = v7416;

    // 0x141c8a0f8: mov r10, qword ptr [rbp - 0x70]
    r10 = v7548;

    // 0x141c8a0fc: lea rcx, [r10 + r9]
    rcx = v8952;

    // 0x141c8a104: mov rax, qword ptr [rbp - 8]
    rax = v7796;

    // 0x141c8a10b: add rax, qword ptr [rbp - 0x10]
    rax = t234;

    // 0x141c8a10f: add rax, r13
    rax = t235;

    // 0x141c8a112: add rax, r8
    rax = v8987;

    // 0x141c8a123: add rax, rsi
    rax = t236;

    // 0x141c8a126: add rax, rdx
    rax = v9009;

    // 0x141c8a137: mov rcx, r12
    rcx = v8803;

    // 0x141c8a14d: mov r8, rdx
    r8 = v9040;

    // 0x141c8a168: sub r15, r10
    r15 = v9087;

    // 0x141c8a16b: mov rax, qword ptr [rbp - 0x40]
    rax = v7764;

    // 0x141c8a16f: imul r15, rax
    r15 = v9089;

    // 0x141c8a173: sub r11, r15
    r11 = t237;

    // 0x141c8a180: add r10, r11
    r10 = t238;

    // 0x141c8a183: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7906;

    // 0x141c8a187: imul r10, rdx
    r10 = t239;

    // 0x141c8a18f: or rdx, rax
    rdx = t240;

    // 0x141c8a192: add rbx, r9
    rbx = t241;

    // 0x141c8a195: imul r14, rdx
    r14 = t242;

    // 0x141c8a199: sub rbx, r8
    rbx = t243;

    // 0x141c8a19c: sub rbx, r14
    rbx = t244;

    // 0x141c8a1a9: add r13, rbx
    r13 = t245;

    // 0x141c8a1ac: mov r8, qword ptr [rbp - 0x28]
    r8 = v8452;

    // 0x141c8a1b0: or r8, qword ptr [rbp - 0x30]
    r8 = v8296;

    // 0x141c8a1be: imul r9, rdx
    r9 = t246;

    // 0x141c8a1cc: imul rdx, rax
    rdx = t247;

    // 0x141c8a1da: add rbx, rdx
    rbx = t248;

    // 0x141c8a1dd: imul rbx, r8
    rbx = v9206;

    // 0x141c8a1e1: sub rdx, rbx
    rdx = t249;

    // 0x141c8a1ee: add r11, rdx
    r11 = t250;

    // 0x141c8a1f1: mov rax, qword ptr [rbp - 0x68]
    rax = v8812;

    // 0x141c8a1f9: sub rdx, r11
    rdx = v9218;

    // 0x141c8a1fc: add rdx, rsi
    rdx = t251;

    // 0x141c8a1ff: add rdx, 0xaca63
    rdx = t252;

    // 0x141c8a212: or rdi, rax
    rdi = v9236;

    // 0x141c8a222: mov r10, qword ptr [rbp - 0x88]
    r10 = v7090;

    // 0x141c8a229: mov rax, qword ptr [rbp - 8]
    rax = v9017;

    // 0x141c8a236: mov r12, qword ptr [rbp - 0x18]
    r12 = v7429;

    // 0x141c8a23a: mov rdx, r12
    rdx = v9331;

    // 0x141c8a23d: mov rax, qword ptr [rbp - 0x58]
    rax = v6708;

    // 0x141c8a241: sub rdx, rax
    rdx = t253;

    // 0x141c8a248: add rdx, rax
    rdx = v9335;

    // 0x141c8a24b: shr rax, cl
    rax = t254;

    // 0x141c8a24e: sub rax, r12
    rax = t255;

    // 0x141c8a255: add rax, r12
    rax = v9331;

    // 0x141c8a260: mov r8, qword ptr [rbp - 0x90]
    r8 = v7468;

    // 0x141c8a267: mov eax, r8d
    rax = t256;

    // 0x141c8a26a: mov rcx, rax
    rcx = v9409;

    // 0x141c8a26d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7442;

    // 0x141c8a271: sub rcx, rdx
    rcx = t257;

    // 0x141c8a278: add rcx, rdx
    rcx = v9413;

    // 0x141c8a282: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7039;

    // 0x141c8a286: sub rax, rcx
    rax = v9409;

    // 0x141c8a28d: add rax, rcx
    rax = v9446;

    // 0x141c8a297: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7455;

    // 0x141c8a29e: sub r12, rcx
    r12 = v9331;

    // 0x141c8a2a5: add r12, rcx
    r12 = v9479;

    // 0x141c8a2af: sub rsi, r8
    rsi = t258;

    // 0x141c8a2bc: add rax, rsi
    rax = t259;

    // 0x141c8a2c3: add rax, r8
    rax = v9406;

    // 0x141c8a2cd: add r14, qword ptr [rbp - 0x60]
    r14 = t260;

    // 0x141c8a2db: add rax, r14
    rax = t261;

    // 0x141c8a2de: add rax, r13
    rax = v9563;

    // 0x141c8a2e8: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6712;

    // 0x141c8a2ef: mov rax, qword ptr [rbp - 0x38]
    rax = v8956;

    // 0x141c8a2f9: mov rsi, rax
    rsi = v9602;

    // 0x141c8a309: add rax, qword ptr [rbp - 0x10]
    rax = t262;

    // 0x141c8a314: add r9, rcx
    r9 = t263;

    // 0x141c8a317: add r9, rbx
    r9 = t264;

    // 0x141c8a31a: add r9, r11
    r9 = v9649;

    // 0x141c8a31d: add r9, qword ptr [rbp - 0x40]
    r9 = v9657;

    // 0x141c8a32b: add rax, r9
    rax = t265;

    // 0x141c8a32e: add rax, qword ptr [rbp - 8]
    rax = t266;

    // 0x141c8a332: mov r12, r10
    r12 = v9301;

    // 0x141c8a33c: pop rbp
    rbp = v5782;

    // 0x1403a6435: mov rsp, r12
    rsp = v9691;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9376;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9349;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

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
    r9 = v9427;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9460;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9493;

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
    rdx = v9534;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a6445: ret
    rsp = 0x7fff001ff050;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t267;
    *(uint8_t*)0x7fff001fee4e = t268;
    *(uint8_t*)0x7fff001fee4d = t269;
    *(uint8_t*)0x7fff001fee4c = t270;
    *(uint8_t*)0x7fff001fee4b = t271;
    *(uint8_t*)0x7fff001fee4a = t272;
    *(uint8_t*)0x7fff001fee49 = t273;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t274;
    *(uint8_t*)0x7fff001fee76 = t275;
    *(uint8_t*)0x7fff001fee75 = t276;
    *(uint8_t*)0x7fff001fee74 = t277;
    *(uint8_t*)0x7fff001fee73 = t278;
    *(uint8_t*)0x7fff001fee72 = t279;
    *(uint8_t*)0x7fff001fee71 = t280;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t281;
    *(uint8_t*)0x7fff001fee96 = t282;
    *(uint8_t*)0x7fff001fee95 = t283;
    *(uint8_t*)0x7fff001fee94 = t284;
    *(uint8_t*)0x7fff001fee93 = t285;
    *(uint8_t*)0x7fff001fee92 = t286;
    *(uint8_t*)0x7fff001fee91 = t287;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t288;
    *(uint8_t*)0x7fff001feece = t289;
    *(uint8_t*)0x7fff001feecd = t290;
    *(uint8_t*)0x7fff001feecc = t291;
    *(uint8_t*)0x7fff001feecb = t292;
    *(uint8_t*)0x7fff001feeca = t293;
    *(uint8_t*)0x7fff001feec9 = t294;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t295;
    *(uint8_t*)0x7fff001fee26 = t296;
    *(uint8_t*)0x7fff001fee25 = t297;
    *(uint8_t*)0x7fff001fee24 = t298;
    *(uint8_t*)0x7fff001fee23 = t299;
    *(uint8_t*)0x7fff001fee22 = t300;
    *(uint8_t*)0x7fff001fee21 = t301;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t302;
    *(uint8_t*)0x7fff001fef2e = t303;
    *(uint8_t*)0x7fff001fef2d = t304;
    *(uint8_t*)0x7fff001fef2c = t305;
    *(uint8_t*)0x7fff001fef2b = t306;
    *(uint8_t*)0x7fff001fef2a = t307;
    *(uint8_t*)0x7fff001fef29 = t308;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t309;
    *(uint8_t*)0x7fff001fef3e = t310;
    *(uint8_t*)0x7fff001fef3d = t311;
    *(uint8_t*)0x7fff001fef3c = t312;
    *(uint8_t*)0x7fff001fef3b = t313;
    *(uint8_t*)0x7fff001fef3a = t314;
    *(uint8_t*)0x7fff001fef39 = t315;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t316;
    *(uint8_t*)0x7fff001fef46 = t317;
    *(uint8_t*)0x7fff001fef45 = t318;
    *(uint8_t*)0x7fff001fef44 = t319;
    *(uint8_t*)0x7fff001fef43 = t320;
    *(uint8_t*)0x7fff001fef42 = t321;
    *(uint8_t*)0x7fff001fef41 = t322;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t323;
    *(uint8_t*)0x7fff001fef66 = t324;
    *(uint8_t*)0x7fff001fef65 = t325;
    *(uint8_t*)0x7fff001fef64 = t326;
    *(uint8_t*)0x7fff001fef63 = t327;
    *(uint8_t*)0x7fff001fef62 = t328;
    *(uint8_t*)0x7fff001fef61 = t329;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t330;
    *(uint8_t*)0x7fff001fef96 = t331;
    *(uint8_t*)0x7fff001fef95 = t332;
    *(uint8_t*)0x7fff001fef94 = t333;
    *(uint8_t*)0x7fff001fef93 = t334;
    *(uint8_t*)0x7fff001fef92 = t335;
    *(uint8_t*)0x7fff001fef91 = t336;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t337;
    *(uint8_t*)0x7fff001fef9e = t338;
    *(uint8_t*)0x7fff001fef9d = t339;
    *(uint8_t*)0x7fff001fef9c = t340;
    *(uint8_t*)0x7fff001fef9b = t341;
    *(uint8_t*)0x7fff001fef9a = t342;
    *(uint8_t*)0x7fff001fef99 = t343;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t344;
    *(uint8_t*)0x7fff001fefb6 = t345;
    *(uint8_t*)0x7fff001fefb5 = t346;
    *(uint8_t*)0x7fff001fefb4 = t347;
    *(uint8_t*)0x7fff001fefb3 = t348;
    *(uint8_t*)0x7fff001fefb2 = t349;
    *(uint8_t*)0x7fff001fefb1 = t350;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403f0b62: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421614e3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421614f4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c89974: push rbp
    *(uint8_t*)0x7fff001fee37 = t323;
    *(uint8_t*)0x7fff001fee36 = t324;
    *(uint8_t*)0x7fff001fee35 = t325;
    *(uint8_t*)0x7fff001fee34 = t326;
    *(uint8_t*)0x7fff001fee33 = t327;
    *(uint8_t*)0x7fff001fee32 = t328;
    *(uint8_t*)0x7fff001fee31 = t329;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c89994: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2796;

    // 0x141c899af: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8305f6236b75ee04;

    // 0x141c899dd: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2859;

    // 0x141c899fb: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2889;

    // 0x141c89a1c: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2927;

    // 0x141c89a20: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t351;
    *(uint8_t*)0x7fff001fedde = t352;
    *(uint8_t*)0x7fff001feddd = t353;
    *(uint8_t*)0x7fff001feddc = t354;
    *(uint8_t*)0x7fff001feddb = t355;
    *(uint8_t*)0x7fff001fedda = t356;
    *(uint8_t*)0x7fff001fedd9 = t357;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x141c89a30: mov ebx, eax
    *(bytes<0>*)<sym> = t358;

    // 0x141c89a32: or ebx, esi
    *(bytes<0>*)<sym> = t359;

    // 0x141c89a34: sub eax, ebx
    *(bytes<0>*)<sym> = t360;

    // 0x141c89a36: add eax, esi
    *(bytes<0>*)<sym> = t361;

    // 0x141c89a73: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v2809;

    // 0x141c89aa7: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3104;

    // 0x141c89b67: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3123;

    // 0x141c89b9a: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2828;

    // 0x141c89bb6: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3418;

    // 0x141c89be8: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v3174;

    // 0x141c89bf2: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xb9;
    *(uint8_t*)0x7fff001fedb6 = 0x9;
    *(uint8_t*)0x7fff001fedb5 = 0xe7;
    *(uint8_t*)0x7fff001fedb4 = 0xa6;
    *(uint8_t*)0x7fff001fedb3 = 0x3c;
    *(uint8_t*)0x7fff001fedb2 = 0xe9;
    *(uint8_t*)0x7fff001fedb1 = 0x77;
    *(uint64_t*)0x7fff001fedb0 = v3500;

    // 0x141c89bfa: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t362;
    *(uint8_t*)0x7fff001fee1e = t363;
    *(uint8_t*)0x7fff001fee1d = t364;
    *(uint8_t*)0x7fff001fee1c = t365;
    *(uint8_t*)0x7fff001fee1b = t366;
    *(uint8_t*)0x7fff001fee1a = t367;
    *(uint8_t*)0x7fff001fee19 = t368;
    *(uint64_t*)0x7fff001fee18 = v3513;

    // 0x141c89c05: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t369;
    *(uint8_t*)0x7fff001fee16 = t370;
    *(uint8_t*)0x7fff001fee15 = t371;
    *(uint8_t*)0x7fff001fee14 = t372;
    *(uint8_t*)0x7fff001fee13 = t373;
    *(uint8_t*)0x7fff001fee12 = t374;
    *(uint8_t*)0x7fff001fee11 = t375;
    *(uint64_t*)0x7fff001fee10 = v3526;

    // 0x141c89c10: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3539;

    // 0x141c89c1e: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t376;
    *(uint8_t*)0x7fff001feda6 = t377;
    *(uint8_t*)0x7fff001feda5 = t378;
    *(uint8_t*)0x7fff001feda4 = t379;
    *(uint8_t*)0x7fff001feda3 = t380;
    *(uint8_t*)0x7fff001feda2 = t381;
    *(uint8_t*)0x7fff001feda1 = t382;
    *(uint64_t*)0x7fff001feda0 = v3552;

    // 0x141c89c30: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fed88 = v3567;

    // 0x141c89c34: mov qword ptr [r14 + rcx], r10
    *(uint8_t*)0x7fff001fed8f = t383;
    *(uint8_t*)0x7fff001fed8e = t384;
    *(uint8_t*)0x7fff001fed8d = t385;
    *(uint8_t*)0x7fff001fed8c = t386;
    *(uint8_t*)0x7fff001fed8b = t387;
    *(uint8_t*)0x7fff001fed8a = t388;
    *(uint8_t*)0x7fff001fed89 = t389;
    *(uint64_t*)0x7fff001fed88 = v3013;

    // 0x141c89c4f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf4cba3970abca348;

    // 0x141c89c73: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbc02c8f3bac38b70;

    // 0x141c89d2b: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3848;

    // 0x141c89d86: cmp r11, rcx
    *(bytes<0>*)<sym> = t390;

    // 0x141c89d90: mov qword ptr [rbx + rax], rcx
    *(uint8_t*)0x7fff001fed8f = t391;
    *(uint8_t*)0x7fff001fed8e = t392;
    *(uint8_t*)0x7fff001fed8d = t393;
    *(uint8_t*)0x7fff001fed8c = t394;
    *(uint8_t*)0x7fff001fed8b = t395;
    *(uint8_t*)0x7fff001fed8a = t396;
    *(uint8_t*)0x7fff001fed89 = t397;
    *(uint64_t*)0x7fff001fed88 = v3966;

    // 0x141c89da5: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3987;

    // 0x141c89ddb: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3632;

    // 0x141c89de8: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v3880;

    // 0x141c89dfd: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4117;

    // 0x141c89e0b: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb1dd6887515ff708;

    // 0x141c89e42: mov qword ptr [rsi + r10], rcx
    *(uint8_t*)0x7fff001fed8f = 0x6c;
    *(uint8_t*)0x7fff001fed8e = 0x51;
    *(uint8_t*)0x7fff001fed8d = 0x44;
    *(uint8_t*)0x7fff001fed8c = 0x78;
    *(uint8_t*)0x7fff001fed8b = 0x2f;
    *(uint8_t*)0x7fff001fed8a = 0xcf;
    *(uint8_t*)0x7fff001fed89 = 0x2e;
    *(uint64_t*)0x7fff001fed88 = v4186;

    // 0x141c89ee5: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4377;

    // 0x141c89f33: cmp r14, rax
    *(bytes<0>*)<sym> = 0xda57721933e9342;

    // 0x141c89f67: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v4533;

    // 0x141c8a098: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v4893;

    // 0x141c8a100: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5037;

    // 0x141c8a129: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5098;

    // 0x141c8a150: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v5121;

    // 0x141c8a18b: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v5204;

    // 0x141c8a20e: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5351;

    // 0x141c8a22d: mov qword ptr [r10], rax
    *(uint64_t*)0x7fff001fee40 = v5384;

    // 0x141c8a258: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t398;
    *(uint8_t*)0x7fff001fee4e = t399;
    *(uint8_t*)0x7fff001fee4d = t400;
    *(uint8_t*)0x7fff001fee4c = t401;
    *(uint8_t*)0x7fff001fee4b = t402;
    *(uint8_t*)0x7fff001fee4a = t403;
    *(uint8_t*)0x7fff001fee49 = t404;
    *(uint64_t*)0x7fff001fee48 = v5457;

    // 0x141c8a25c: mov qword ptr [r10 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t405;
    *(uint8_t*)0x7fff001fee76 = t406;
    *(uint8_t*)0x7fff001fee75 = t407;
    *(uint8_t*)0x7fff001fee74 = t408;
    *(uint8_t*)0x7fff001fee73 = t409;
    *(uint8_t*)0x7fff001fee72 = t410;
    *(uint8_t*)0x7fff001fee71 = t411;
    *(uint64_t*)0x7fff001fee70 = v5430;

    // 0x141c8a267: mov eax, r8d
    *(bytes<0>*)<sym> = t412;

    // 0x141c8a27b: mov qword ptr [r10 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t413;
    *(uint8_t*)0x7fff001fef2e = t414;
    *(uint8_t*)0x7fff001fef2d = t415;
    *(uint8_t*)0x7fff001fef2c = t416;
    *(uint8_t*)0x7fff001fef2b = t417;
    *(uint8_t*)0x7fff001fef2a = t418;
    *(uint8_t*)0x7fff001fef29 = t419;
    *(uint64_t*)0x7fff001fef28 = v5508;

    // 0x141c8a290: mov qword ptr [r10 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v5541;

    // 0x141c8a2a8: mov qword ptr [r10 + 0x128], r12
    *(uint64_t*)0x7fff001fef68 = v5574;

    // 0x141c8a2c6: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t420;
    *(uint8_t*)0x7fff001fefb6 = t421;
    *(uint8_t*)0x7fff001fefb5 = t422;
    *(uint8_t*)0x7fff001fefb4 = t423;
    *(uint8_t*)0x7fff001fefb3 = t424;
    *(uint8_t*)0x7fff001fefb2 = t425;
    *(uint8_t*)0x7fff001fefb1 = t426;
    *(uint64_t*)0x7fff001fefb0 = v5615;

    // 0x141c8a2e1: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5652;

    // 0x141c8a30d: mov qword ptr [r10 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5703;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v5786;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x480000000000000000;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t427;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2644;
    *(uint8_t*)0x7fff001ff006 = v2645;
    *(uint8_t*)0x7fff001ff005 = v2646;
    *(uint8_t*)0x7fff001ff004 = v2647;
    *(uint8_t*)0x7fff001ff003 = v2648;
    *(uint8_t*)0x7fff001ff002 = v2649;
    *(uint8_t*)0x7fff001ff001 = v2650;
    *(uint8_t*)0x7fff001ff000 = v2651;
    *(uint8_t*)0x7fff001fefff = v5624;
    *(uint8_t*)0x7fff001feffe = v5625;
    *(uint8_t*)0x7fff001feffd = v5626;
    *(uint8_t*)0x7fff001feffc = v5627;
    *(uint8_t*)0x7fff001feffb = v5628;
    *(uint8_t*)0x7fff001feffa = v5629;
    *(uint8_t*)0x7fff001feff9 = v5630;
    *(uint128_t*)0x7fff001feff8 = v5872;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t428;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2595;
    *(uint8_t*)0x7fff001fefe6 = v2596;
    *(uint8_t*)0x7fff001fefe5 = v2597;
    *(uint8_t*)0x7fff001fefe4 = v2598;
    *(uint8_t*)0x7fff001fefe3 = v2599;
    *(uint8_t*)0x7fff001fefe2 = v2600;
    *(uint8_t*)0x7fff001fefe1 = v2601;
    *(uint8_t*)0x7fff001fefdf = v2584;
    *(uint8_t*)0x7fff001fefde = v2585;
    *(uint8_t*)0x7fff001fefdd = v2586;
    *(uint8_t*)0x7fff001fefdc = v2587;
    *(uint8_t*)0x7fff001fefdb = v2588;
    *(uint8_t*)0x7fff001fefda = v2589;
    *(uint8_t*)0x7fff001fefd9 = v2590;
    *(uint128_t*)0x7fff001fefd8 = v5933;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t429;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v5583;
    *(uint8_t*)0x7fff001fefb6 = v5584;
    *(uint8_t*)0x7fff001fefb5 = v5585;
    *(uint8_t*)0x7fff001fefb4 = v5586;
    *(uint8_t*)0x7fff001fefb3 = v5587;
    *(uint8_t*)0x7fff001fefb2 = v5588;
    *(uint8_t*)0x7fff001fefb1 = v5589;
    *(uint8_t*)0x7fff001fefaf = v2524;
    *(uint8_t*)0x7fff001fefae = v2525;
    *(uint8_t*)0x7fff001fefad = v2526;
    *(uint8_t*)0x7fff001fefac = v2527;
    *(uint8_t*)0x7fff001fefab = v2528;
    *(uint8_t*)0x7fff001fefaa = v2529;
    *(uint8_t*)0x7fff001fefa9 = v2530;
    *(uint128_t*)0x7fff001fefa8 = v6024;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t430;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2494;
    *(uint8_t*)0x7fff001fef96 = v2495;
    *(uint8_t*)0x7fff001fef95 = v2496;
    *(uint8_t*)0x7fff001fef94 = v2497;
    *(uint8_t*)0x7fff001fef93 = v2498;
    *(uint8_t*)0x7fff001fef92 = v2499;
    *(uint8_t*)0x7fff001fef91 = v2500;
    *(uint8_t*)0x7fff001fef8f = v2483;
    *(uint8_t*)0x7fff001fef8e = v2484;
    *(uint8_t*)0x7fff001fef8d = v2485;
    *(uint8_t*)0x7fff001fef8c = v2486;
    *(uint8_t*)0x7fff001fef8b = v2487;
    *(uint8_t*)0x7fff001fef8a = v2488;
    *(uint8_t*)0x7fff001fef89 = v2489;
    *(uint128_t*)0x7fff001fef88 = v6085;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t431;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2472;
    *(uint8_t*)0x7fff001fef86 = v2473;
    *(uint8_t*)0x7fff001fef85 = v2474;
    *(uint8_t*)0x7fff001fef84 = v2475;
    *(uint8_t*)0x7fff001fef83 = v2476;
    *(uint8_t*)0x7fff001fef82 = v2477;
    *(uint8_t*)0x7fff001fef81 = v2478;
    *(uint8_t*)0x7fff001fef7f = v5550;
    *(uint8_t*)0x7fff001fef7e = v5551;
    *(uint8_t*)0x7fff001fef7d = v5552;
    *(uint8_t*)0x7fff001fef7c = v5553;
    *(uint8_t*)0x7fff001fef7b = v5554;
    *(uint8_t*)0x7fff001fef7a = v5555;
    *(uint8_t*)0x7fff001fef79 = v5556;
    *(uint128_t*)0x7fff001fef78 = v6116;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t432;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v5517;
    *(uint8_t*)0x7fff001fef76 = v5518;
    *(uint8_t*)0x7fff001fef75 = v5519;
    *(uint8_t*)0x7fff001fef74 = v5520;
    *(uint8_t*)0x7fff001fef73 = v5521;
    *(uint8_t*)0x7fff001fef72 = v5522;
    *(uint8_t*)0x7fff001fef71 = v5523;
    *(uint8_t*)0x7fff001fef6f = v2431;
    *(uint8_t*)0x7fff001fef6e = v2432;
    *(uint8_t*)0x7fff001fef6d = v2433;
    *(uint8_t*)0x7fff001fef6c = v2434;
    *(uint8_t*)0x7fff001fef6b = v2435;
    *(uint8_t*)0x7fff001fef6a = v2436;
    *(uint8_t*)0x7fff001fef69 = v2437;
    *(uint128_t*)0x7fff001fef68 = v6147;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x40;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x3d;
    *(uint128_t*)0x7fff001fef48 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xf0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef18 = 0x2;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t433;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v2233;
    *(uint8_t*)0x7fff001fef16 = v2234;
    *(uint8_t*)0x7fff001fef15 = v2235;
    *(uint8_t*)0x7fff001fef14 = v2236;
    *(uint8_t*)0x7fff001fef13 = v2237;
    *(uint8_t*)0x7fff001fef12 = v2238;
    *(uint8_t*)0x7fff001fef11 = v2239;
    *(uint8_t*)0x7fff001fef10 = v2240;
    *(uint8_t*)0x7fff001fef0f = v2214;
    *(uint8_t*)0x7fff001fef0e = v2215;
    *(uint8_t*)0x7fff001fef0d = v2216;
    *(uint8_t*)0x7fff001fef0c = v2217;
    *(uint8_t*)0x7fff001fef0b = v2218;
    *(uint8_t*)0x7fff001fef0a = v2219;
    *(uint8_t*)0x7fff001fef09 = v2220;
    *(uint128_t*)0x7fff001fef08 = v6328;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t434;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feee7 = v2184;
    *(uint8_t*)0x7fff001feee6 = v2185;
    *(uint8_t*)0x7fff001feee5 = v2186;
    *(uint8_t*)0x7fff001feee4 = v2187;
    *(uint8_t*)0x7fff001feee3 = v2188;
    *(uint8_t*)0x7fff001feee2 = v2189;
    *(uint8_t*)0x7fff001feee1 = v2190;
    *(uint8_t*)0x7fff001feee0 = v2191;
    *(uint8_t*)0x7fff001feedf = v2165;
    *(uint8_t*)0x7fff001feede = v2166;
    *(uint8_t*)0x7fff001feedd = v2167;
    *(uint8_t*)0x7fff001feedc = v2168;
    *(uint8_t*)0x7fff001feedb = v2169;
    *(uint8_t*)0x7fff001feeda = v2170;
    *(uint8_t*)0x7fff001feed9 = v2171;
    *(uint128_t*)0x7fff001feed8 = v6419;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x60;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x4;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x6000000004000000000000000000;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t435;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v2143;
    *(uint8_t*)0x7fff001feec6 = v2144;
    *(uint8_t*)0x7fff001feec5 = v2145;
    *(uint8_t*)0x7fff001feec4 = v2146;
    *(uint8_t*)0x7fff001feec3 = v2147;
    *(uint8_t*)0x7fff001feec2 = v2148;
    *(uint8_t*)0x7fff001feec1 = v2149;
    *(uint8_t*)0x7fff001feec0 = v2150;
    *(uint8_t*)0x7fff001feebf = v5477;
    *(uint8_t*)0x7fff001feebe = v5478;
    *(uint8_t*)0x7fff001feebd = v5479;
    *(uint8_t*)0x7fff001feebc = v5480;
    *(uint8_t*)0x7fff001feebb = v5481;
    *(uint8_t*)0x7fff001feeba = v5482;
    *(uint8_t*)0x7fff001feeb9 = v5483;
    *(uint128_t*)0x7fff001feeb8 = v6480;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t436;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee97 = v5466;
    *(uint8_t*)0x7fff001fee96 = v5467;
    *(uint8_t*)0x7fff001fee95 = v5468;
    *(uint8_t*)0x7fff001fee94 = v5469;
    *(uint8_t*)0x7fff001fee93 = v5470;
    *(uint8_t*)0x7fff001fee92 = v5471;
    *(uint8_t*)0x7fff001fee91 = v5472;
    *(uint8_t*)0x7fff001fee8f = v5387;
    *(uint8_t*)0x7fff001fee8e = v5388;
    *(uint8_t*)0x7fff001fee8d = v5389;
    *(uint8_t*)0x7fff001fee8c = v5390;
    *(uint8_t*)0x7fff001fee8b = v5391;
    *(uint8_t*)0x7fff001fee8a = v5392;
    *(uint8_t*)0x7fff001fee89 = v5393;
    *(uint128_t*)0x7fff001fee88 = v6571;

    // 0x142413a27: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee88 = v6626;

    // 0x142413a38: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001ff020 = v6647;

    // 0x141c89974: push rbp
    *(uint8_t*)0x7fff001fee77 = t437;
    *(uint8_t*)0x7fff001fee76 = t438;
    *(uint8_t*)0x7fff001fee75 = t439;
    *(uint8_t*)0x7fff001fee74 = t440;
    *(uint8_t*)0x7fff001fee73 = t441;
    *(uint8_t*)0x7fff001fee72 = t442;
    *(uint8_t*)0x7fff001fee71 = t443;
    *(uint64_t*)0x7fff001fee70 = v5782;

    // 0x141c89994: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v6712;

    // 0x141c899af: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfba1e443b6d6ae48;

    // 0x141c899dd: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee50 = v6775;

    // 0x141c899fb: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee68 = v6805;

    // 0x141c89a1c: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee58 = v6843;

    // 0x141c89a20: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001fee1f = t444;
    *(uint8_t*)0x7fff001fee1e = t445;
    *(uint8_t*)0x7fff001fee1d = t446;
    *(uint8_t*)0x7fff001fee1c = t447;
    *(uint8_t*)0x7fff001fee1b = t448;
    *(uint8_t*)0x7fff001fee1a = t449;
    *(uint8_t*)0x7fff001fee19 = t450;
    *(uint64_t*)0x7fff001fee18 = v6708;

    // 0x141c89a30: mov ebx, eax
    *(bytes<0>*)<sym> = t451;

    // 0x141c89a32: or ebx, esi
    *(bytes<0>*)<sym> = t452;

    // 0x141c89a34: sub eax, ebx
    *(bytes<0>*)<sym> = t453;

    // 0x141c89a36: add eax, esi
    *(bytes<0>*)<sym> = t454;

    // 0x141c89a73: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fee2f = 0xd7;
    *(uint8_t*)0x7fff001fee2e = 0xf8;
    *(uint8_t*)0x7fff001fee2d = 0xa5;
    *(uint8_t*)0x7fff001fee2c = 0xe4;
    *(uint8_t*)0x7fff001fee2b = 0xed;
    *(uint8_t*)0x7fff001fee2a = 0x41;
    *(uint8_t*)0x7fff001fee29 = 0xe6;
    *(uint64_t*)0x7fff001fee28 = v6725;

    // 0x141c89aa7: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee40 = v7020;

    // 0x141c89b67: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7039;

    // 0x141c89b9a: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fee38 = v6744;

    // 0x141c89bb6: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee48 = v7334;

    // 0x141c89be8: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v7090;

    // 0x141c89bf2: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xb9;
    *(uint8_t*)0x7fff001fedf6 = 0x9;
    *(uint8_t*)0x7fff001fedf5 = 0xe7;
    *(uint8_t*)0x7fff001fedf4 = 0xa6;
    *(uint8_t*)0x7fff001fedf3 = 0x3c;
    *(uint8_t*)0x7fff001fedf2 = 0xe9;
    *(uint8_t*)0x7fff001fedf1 = 0x77;
    *(uint64_t*)0x7fff001fedf0 = v7416;

    // 0x141c89bfa: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee5f = t455;
    *(uint8_t*)0x7fff001fee5e = t456;
    *(uint8_t*)0x7fff001fee5d = t457;
    *(uint8_t*)0x7fff001fee5c = t458;
    *(uint8_t*)0x7fff001fee5b = t459;
    *(uint8_t*)0x7fff001fee5a = t460;
    *(uint8_t*)0x7fff001fee59 = t461;
    *(uint64_t*)0x7fff001fee58 = v7429;

    // 0x141c89c05: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee57 = t462;
    *(uint8_t*)0x7fff001fee56 = t463;
    *(uint8_t*)0x7fff001fee55 = t464;
    *(uint8_t*)0x7fff001fee54 = t465;
    *(uint8_t*)0x7fff001fee53 = t466;
    *(uint8_t*)0x7fff001fee52 = t467;
    *(uint8_t*)0x7fff001fee51 = t468;
    *(uint64_t*)0x7fff001fee50 = v7442;

    // 0x141c89c10: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7455;

    // 0x141c89c1e: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fede7 = t469;
    *(uint8_t*)0x7fff001fede6 = t470;
    *(uint8_t*)0x7fff001fede5 = t471;
    *(uint8_t*)0x7fff001fede4 = t472;
    *(uint8_t*)0x7fff001fede3 = t473;
    *(uint8_t*)0x7fff001fede2 = t474;
    *(uint8_t*)0x7fff001fede1 = t475;
    *(uint64_t*)0x7fff001fede0 = v7468;

    // 0x141c89c30: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fedc8 = v7483;

    // 0x141c89c34: mov qword ptr [r14 + rcx], r10
    *(uint8_t*)0x7fff001fedcf = t476;
    *(uint8_t*)0x7fff001fedce = t477;
    *(uint8_t*)0x7fff001fedcd = t478;
    *(uint8_t*)0x7fff001fedcc = t479;
    *(uint8_t*)0x7fff001fedcb = t480;
    *(uint8_t*)0x7fff001fedca = t481;
    *(uint8_t*)0x7fff001fedc9 = t482;
    *(uint64_t*)0x7fff001fedc8 = v6929;

    // 0x141c89c4f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf4cba3970abca348;

    // 0x141c89c73: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x349eb71406244bb4;

    // 0x141c89d2b: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fee30 = v7764;

    // 0x141c89d86: cmp r11, rcx
    *(bytes<0>*)<sym> = t483;

    // 0x141c89d90: mov qword ptr [rbx + rax], rcx
    *(uint8_t*)0x7fff001fedcf = t484;
    *(uint8_t*)0x7fff001fedce = t485;
    *(uint8_t*)0x7fff001fedcd = t486;
    *(uint8_t*)0x7fff001fedcc = t487;
    *(uint8_t*)0x7fff001fedcb = t488;
    *(uint8_t*)0x7fff001fedca = t489;
    *(uint8_t*)0x7fff001fedc9 = t490;
    *(uint64_t*)0x7fff001fedc8 = v7882;

    // 0x141c89d9c: movzx eax, dil
    *(bytes<0>*)<sym> = t491;
    *(bytes<0>*)<sym> = t492;

    // 0x141c89da0: and ecx, eax
    *(bytes<0>*)<sym> = t493;

    // 0x141c89da5: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedff = t494;
    *(uint8_t*)0x7fff001fedfe = t495;
    *(uint8_t*)0x7fff001fedfd = t496;
    *(uint8_t*)0x7fff001fedfc = t497;
    *(uint8_t*)0x7fff001fedfb = t498;
    *(uint8_t*)0x7fff001fedfa = t499;
    *(uint8_t*)0x7fff001fedf9 = t500;
    *(uint64_t*)0x7fff001fedf8 = v7906;

    // 0x141c89ddb: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7548;

    // 0x141c89de8: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee68 = v7796;

    // 0x141c89dfd: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee67 = t501;
    *(uint8_t*)0x7fff001fee66 = t502;
    *(uint8_t*)0x7fff001fee65 = t503;
    *(uint8_t*)0x7fff001fee64 = t504;
    *(uint8_t*)0x7fff001fee63 = t505;
    *(uint8_t*)0x7fff001fee62 = t506;
    *(uint8_t*)0x7fff001fee61 = t507;
    *(uint64_t*)0x7fff001fee60 = v8036;

    // 0x141c89e0b: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2a7956a79cc0b74c;

    // 0x141c89e42: mov qword ptr [rsi + r10], rcx
    *(uint8_t*)0x7fff001fedcf = 0xe4;
    *(uint8_t*)0x7fff001fedce = 0xad;
    *(uint8_t*)0x7fff001fedcd = 0x32;
    *(uint8_t*)0x7fff001fedcc = 0x57;
    *(uint8_t*)0x7fff001fedcb = 0xeb;
    *(uint8_t*)0x7fff001fedca = 0x6f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v8105;

    // 0x141c89ee5: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v8296;

    // 0x141c89f33: cmp r14, rax
    *(bytes<0>*)<sym> = 0xda57721933e9342;

    // 0x141c89f67: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8452;

    // 0x141c8a098: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8812;

    // 0x141c8a100: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fee3f = 0xb9;
    *(uint8_t*)0x7fff001fee3e = 0x9;
    *(uint8_t*)0x7fff001fee3d = 0xe7;
    *(uint8_t*)0x7fff001fee3c = 0xa6;
    *(uint8_t*)0x7fff001fee3b = 0x3c;
    *(uint8_t*)0x7fff001fee3a = 0xe9;
    *(uint8_t*)0x7fff001fee39 = 0x77;
    *(uint64_t*)0x7fff001fee38 = v8956;

    // 0x141c8a129: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee6f = t508;
    *(uint8_t*)0x7fff001fee6e = t509;
    *(uint8_t*)0x7fff001fee6d = t510;
    *(uint8_t*)0x7fff001fee6c = t511;
    *(uint8_t*)0x7fff001fee6b = t512;
    *(uint8_t*)0x7fff001fee6a = t513;
    *(uint8_t*)0x7fff001fee69 = t514;
    *(uint64_t*)0x7fff001fee68 = v9017;

    // 0x141c8a150: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fee17 = 0x82;
    *(uint8_t*)0x7fff001fee16 = 0xdb;
    *(uint8_t*)0x7fff001fee15 = 0x26;
    *(uint8_t*)0x7fff001fee14 = 0x26;
    *(uint8_t*)0x7fff001fee13 = 0xc9;
    *(uint8_t*)0x7fff001fee12 = 0x3e;
    *(uint8_t*)0x7fff001fee11 = 0xd;
    *(uint64_t*)0x7fff001fee10 = v9040;

    // 0x141c8a18b: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee67 = t515;
    *(uint8_t*)0x7fff001fee66 = t516;
    *(uint8_t*)0x7fff001fee65 = t517;
    *(uint8_t*)0x7fff001fee64 = t518;
    *(uint8_t*)0x7fff001fee63 = t519;
    *(uint8_t*)0x7fff001fee62 = t520;
    *(uint8_t*)0x7fff001fee61 = t521;
    *(uint64_t*)0x7fff001fee60 = v9123;

    // 0x141c8a20e: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v9270;

    // 0x141c8a22d: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee8f = t522;
    *(uint8_t*)0x7fff001fee8e = t523;
    *(uint8_t*)0x7fff001fee8d = t524;
    *(uint8_t*)0x7fff001fee8c = t525;
    *(uint8_t*)0x7fff001fee8b = t526;
    *(uint8_t*)0x7fff001fee8a = t527;
    *(uint8_t*)0x7fff001fee89 = t528;
    *(uint64_t*)0x7fff001fee88 = v9303;

    // 0x141c8a258: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee97 = t529;
    *(uint8_t*)0x7fff001fee96 = t530;
    *(uint8_t*)0x7fff001fee95 = t531;
    *(uint8_t*)0x7fff001fee94 = t532;
    *(uint8_t*)0x7fff001fee93 = t533;
    *(uint8_t*)0x7fff001fee92 = t534;
    *(uint8_t*)0x7fff001fee91 = t535;
    *(uint64_t*)0x7fff001fee90 = v9376;

    // 0x141c8a25c: mov qword ptr [r10 + 0x30], rdx
    *(uint8_t*)0x7fff001feebf = t536;
    *(uint8_t*)0x7fff001feebe = t537;
    *(uint8_t*)0x7fff001feebd = t538;
    *(uint8_t*)0x7fff001feebc = t539;
    *(uint8_t*)0x7fff001feebb = t540;
    *(uint8_t*)0x7fff001feeba = t541;
    *(uint8_t*)0x7fff001feeb9 = t542;
    *(uint64_t*)0x7fff001feeb8 = v9349;

    // 0x141c8a267: mov eax, r8d
    *(bytes<0>*)<sym> = t543;

    // 0x141c8a27b: mov qword ptr [r10 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef77 = t544;
    *(uint8_t*)0x7fff001fef76 = t545;
    *(uint8_t*)0x7fff001fef75 = t546;
    *(uint8_t*)0x7fff001fef74 = t547;
    *(uint8_t*)0x7fff001fef73 = t548;
    *(uint8_t*)0x7fff001fef72 = t549;
    *(uint8_t*)0x7fff001fef71 = t550;
    *(uint64_t*)0x7fff001fef70 = v9427;

    // 0x141c8a290: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v9460;

    // 0x141c8a2a8: mov qword ptr [r10 + 0x128], r12
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9493;

    // 0x141c8a2c6: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefff = t551;
    *(uint8_t*)0x7fff001feffe = t552;
    *(uint8_t*)0x7fff001feffd = t553;
    *(uint8_t*)0x7fff001feffc = t554;
    *(uint8_t*)0x7fff001feffb = t555;
    *(uint8_t*)0x7fff001feffa = t556;
    *(uint8_t*)0x7fff001feff9 = t557;
    *(uint64_t*)0x7fff001feff8 = v9534;

    // 0x141c8a2e1: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001ff027 = t558;
    *(uint8_t*)0x7fff001ff026 = t559;
    *(uint8_t*)0x7fff001ff025 = t560;
    *(uint8_t*)0x7fff001ff024 = t561;
    *(uint8_t*)0x7fff001ff023 = t562;
    *(uint8_t*)0x7fff001ff022 = t563;
    *(uint8_t*)0x7fff001ff021 = t564;
    *(uint64_t*)0x7fff001ff020 = v9571;

    // 0x141c8a30d: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff02f = t565;
    *(uint8_t*)0x7fff001ff02e = t566;
    *(uint8_t*)0x7fff001ff02d = t567;
    *(uint8_t*)0x7fff001ff02c = t568;
    *(uint8_t*)0x7fff001ff02b = t569;
    *(uint8_t*)0x7fff001ff02a = t570;
    *(uint8_t*)0x7fff001ff029 = t571;
    *(uint64_t*)0x7fff001ff028 = v9622;

    // 0x1403a6438: call 0x14038d18e
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x40;
    *(uint8_t*)0x7fff001fee82 = 0x3a;
    *(uint8_t*)0x7fff001fee81 = 0x64;
    *(uint64_t*)0x7fff001fee80 = 0x1403a643d;
```
