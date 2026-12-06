# Devirtualized pseudocode — chain driver_1403a78f0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a78f0` |
| seed | `0x7613f4b41106b565` |
| insns_emulated | `10000` |
| expected_insns | `1902` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60d19ba` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1796 |
| raw mem_writes | 17854 |
| stmts after lifting | 19650 |
| constant-only writes before fold | 18141 |
| constant-only writes after fold  | 18141 |
| byte-stores coalesced | 195 |
| stmts killed by DCE | 17440 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.70 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60d19bc
```

## CSE common sub-expressions

```
    t1 = (v2809 + v2792)
    t2 = (v2824 - v2816)
    t3 = (v2834 + v2826)
    t4 = concat(extract<63:8>(v2403), 0x1)
    t5 = (v2963 + v2816)
    t6 = (v3680 ^ v3678)
    t7 = (v3682 * v3678)
    t8 = (v3693 >> 0x3c)
    t9 = (v3702 >> 0x20)
   t10 = (v3704 >> (zext<64>(extract<7:0>(v3695)) & 0x3f))
   t11 = (v3720 ^ v3718)
   t12 = (v3722 * v3718)
   t13 = (v3733 >> 0x3c)
   t14 = (v3742 >> 0x20)
   t15 = (v3744 >> (zext<64>(extract<7:0>(v3735)) & 0x3f))
   t16 = (v3711 ^ v3689)
   t17 = (v3758 * v3678)
   t18 = (v3751 ^ v3729)
   t19 = (v3769 * v3718)
   t20 = (v3765 ^ v3776)
   t21 = (v3789 ^ v3780)
   t22 = (v3813 ^ v3798)
   t23 = (v3815 * v3798)
   t24 = (v3826 >> 0x3c)
   t25 = (v3835 >> 0x20)
   t26 = (v3837 >> (zext<64>(extract<7:0>(v3828)) & 0x3f))
   t27 = (v3844 ^ v3822)
   t28 = (v3851 * v3798)
   t29 = (v3858 ^ v3787)
   t30 = (v3880 ^ v3862)
   t31 = (v3882 | v3791)
   t32 = concat(extract<63:8>(v3791), ((v3905 == 1) ? 0x1 : 0x0))
   t33 = (v3911 ^ v3909)
   t34 = (v3913 * v3909)
   t35 = (v3924 >> 0x3c)
   t36 = (v3933 >> 0x20)
   t37 = (v3935 >> (zext<64>(extract<7:0>(v3926)) & 0x3f))
   t38 = (v3942 ^ v3920)
   t39 = (v3949 * v3909)
   t40 = concat(extract<63:8>(v3791), 0x0)
   t41 = (v3956 ^ v3787)
   t42 = concat(0x0, ((v3984 == 1) ? 0x1 : 0x0))
   t43 = (v4266 - v4182)
   t44 = (v4268 + v4257)
   t45 = (v4284 + v4276)
   t46 = (v4356 - v4303)
   t47 = (v4342 + v4366)
   t48 = (v4386 + v4382)
   t49 = (v4436 + v4428)
   t50 = (v4553 ^ v4551)
   t51 = (v4555 * v4551)
   t52 = (v4566 >> 0x3c)
   t53 = (v4575 >> 0x20)
   t54 = (v4577 >> (zext<64>(extract<7:0>(v4568)) & 0x3f))
   t55 = (v4584 ^ v4562)
   t56 = (v4609 * v4551)
   t57 = (v4622 ^ v4620)
   t58 = (v4624 * v4620)
   t59 = (v4635 >> 0x3c)
   t60 = (v4644 >> 0x20)
   t61 = (v4646 >> (zext<64>(extract<7:0>(v4637)) & 0x3f))
   t62 = (v4653 ^ v4631)
   t63 = (v4660 * v4620)
   t64 = (v4616 ^ v4667)
   t65 = (v4680 ^ v4678)
   t66 = (v4682 * v4678)
   t67 = (v4693 >> 0x3c)
   t68 = (v4702 >> 0x20)
   t69 = (v4704 >> (zext<64>(extract<7:0>(v4695)) & 0x3f))
   t70 = (v4718 + v4671)
   t71 = (v4711 ^ v4689)
   t72 = (v4728 * v4678)
   t73 = (v4735 ^ v4667)
   t74 = (v4748 ^ v4746)
   t75 = (v4750 * v4746)
   t76 = (v4761 >> 0x3c)
   t77 = (v4770 >> 0x20)
   t78 = (v4772 >> (zext<64>(extract<7:0>(v4763)) & 0x3f))
   t79 = (v4786 ^ v4739)
   t80 = (v4779 ^ v4757)
   t81 = (v4795 * v4746)
   t82 = (v4802 ^ v4667)
   t83 = (v4813 ^ v4806)
   t84 = (v4826 - v4828)
   t85 = (v4815 | v4788)
   t86 = concat(0x0, ((v4870 == 1) ? 0x1 : 0x0))
   t87 = (v4180 ^ v4874)
   t88 = (v4876 * v4874)
   t89 = (v4887 >> 0x3c)
   t90 = (v4896 >> 0x20)
   t91 = (v4898 >> (zext<64>(extract<7:0>(v4889)) & 0x3f))
   t92 = (v4905 ^ v4883)
   t93 = (v4912 * v4874)
   t94 = (v4919 ^ v4667)
   t95 = concat(0x0, ((v4938 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v4944)
   t97 = (v4720 * v4945)
   t98 = (v5198 - v5172)
   t99 = (v5405 - v5412)
  t100 = (v5428 + v5420)
  t101 = (v5463 - v5442)
  t102 = (v5602 - v5442)
  t103 = (v5622 ^ v5620)
  t104 = (v5624 * v5620)
  t105 = (v5635 >> 0x3c)
  t106 = (v5644 >> 0x20)
  t107 = (v5646 >> (zext<64>(extract<7:0>(v5637)) & 0x3f))
  t108 = (v5660 + v5612)
  t109 = (v5653 ^ v5631)
  t110 = (v5670 * v5620)
  t111 = (v5677 ^ v3787)
  t112 = (v5713 - v5442)
  t113 = (v5739 - v5705)
  t114 = (v5761 + v5753)
  t115 = (v5705 + v4154)
  t116 = (v5787 + v5779)
  t117 = concat(extract<63:8>(v5801), 0x1)
  t118 = (v5861 * v5829)
  t119 = (v5885 * v5906)
  t120 = (v5957 * v5906)
  t121 = (v5906 * v5963)
  t122 = (v5969 + v5959)
  t123 = (v5963 + v5996)
  t124 = (v6026 + v6018)
  t125 = (v6068 - v6062)
  t126 = (v5835 - v6062)
  t127 = (v6169 - v6177)
  t128 = (v6193 - v6177)
  t129 = (v6295 * v6297)
  t130 = (v6297 - v6303)
  t131 = (v6299 - v6303)
  t132 = (v6303 + v6313)
  t133 = (v6317 - v6313)
  t134 = (v6305 - v6313)
  t135 = (v6529 + v5681)
  t136 = (v6566 + v6558)
  t137 = (v6588 + v6580)
  t138 = (v6610 + v6602)
  t139 = (v5965 + v4197)
  t140 = (v6680 + v6672)
  t141 = (v6682 + v5801)
  t142 = (v6833 - v6774)
  t143 = (v6847 - v6780)
  t144 = (v6857 + v6849)
  t145 = (v6780 + v6837)
  t146 = (v7163 - v6835)
  t147 = (v7165 + v7130)
  t148 = (v7181 + v7173)
  t149 = (v7211 - v7193)
  t150 = (v7221 + v7213)
  t151 = (v7240 - v7150)
  t152 = (v7250 - v7233)
  t153 = (v7271 + v7252)
  t154 = (v7619 + v7627)
  t155 = (v7599 + v7641)
  t156 = (v6839 - v7688)
  t157 = (v7703 + v7695)
  t158 = (v7242 - v7130)
  t159 = (v7721 + v7713)
  t160 = (v7753 + v7761)
  t161 = (v7688 + v7641)
  t162 = (v9495 ^ v9491)
  t163 = (v9497 * v9491)
  t164 = (v9508 >> 0x3c)
  t165 = (v9517 >> 0x20)
  t166 = (v9519 >> (zext<64>(extract<7:0>(v9510)) & 0x3f))
  t167 = (v9526 ^ v9504)
  t168 = (v9541 * v9491)
  t169 = (v9554 ^ v9552)
  t170 = (v9558 * v9552)
  t171 = (v9569 >> 0x3c)
  t172 = (v9578 >> 0x20)
  t173 = (v9580 >> (zext<64>(extract<7:0>(v9571)) & 0x3f))
  t174 = (v9587 ^ v9565)
  t175 = (v9594 * v9552)
  t176 = (v9601 ^ v9548)
  t177 = (v9612 ^ v9605)
  t178 = (v9623 ^ v9621)
  t179 = (v9625 * v9621)
  t180 = (v9636 >> 0x3c)
  t181 = (v9645 >> 0x20)
  t182 = (v9647 >> (zext<64>(extract<7:0>(v9638)) & 0x3f))
  t183 = (v9654 ^ v9632)
  t184 = (v9661 * v9621)
  t185 = (v9668 ^ v9548)
  t186 = (v9681 ^ v9679)
  t187 = (v9683 * v9679)
  t188 = (v9694 >> 0x3c)
  t189 = (v9703 >> 0x20)
  t190 = (v9705 >> (zext<64>(extract<7:0>(v9696)) & 0x3f))
  t191 = (v9719 ^ v9672)
  t192 = (v9721 | v9614)
  t193 = (v9712 ^ v9690)
  t194 = (v9735 * v9679)
  t195 = (v9742 ^ v9548)
  t196 = (v9753 ^ v9746)
  t197 = (v9755 | v9728)
  t198 = concat(0x0, ((v9814 == 1) ? 0x1 : 0x0))
  t199 = (v9822 ^ v9820)
  t200 = (v9824 * v9820)
  t201 = (v9835 >> 0x3c)
  t202 = (v9844 >> 0x20)
  t203 = (v9846 >> (zext<64>(extract<7:0>(v9837)) & 0x3f))
  t204 = (v9853 ^ v9831)
  t205 = (v9869 * v9820)
  t206 = (v9876 ^ v9548)
  t207 = (v9958 + v9908)
  t208 = (v10414 + v10406)
  t209 = (v10835 + v10837)
  t210 = (v10839 + v9441)
  t211 = (v10870 + v10837)
  t212 = (v10899 + v10891)
  t213 = (v11083 + v10909)
  t214 = (v11101 + v11093)
  t215 = (v11315 * v11317)
  t216 = (v11329 * v11323)
  t217 = (v11331 + v11319)
  t218 = (v11323 * v11313)
  t219 = (v11327 * v11317)
  t220 = (v11343 + v11347)
  t221 = (v11317 & 0xffffffffffffff00)
  t222 = (v11501 + v11494)
  t223 = (v11526 | v11494)
  t224 = (v11535 * v11528)
  t225 = (v11503 + v11393)
  t226 = (v11555 + v11537)
  t227 = (v11804 * v11806)
  t228 = (v11932 - v11470)
  t229 = (v11942 + v11934)
  t230 = (v11974 + v11968)
  t231 = (v12021 * v12023)
  t232 = (v12035 * v12033)
  t233 = (v12037 + v12025)
  t234 = (v12029 * v12019)
  t235 = (v12053 * v12023)
  t236 = (v12023 * v12033)
  t237 = (v12055 + v12049)
  t238 = (v12059 + v12049)
  t239 = (v12137 * v12139)
  t240 = (v12286 + v10336)
  t241 = (v12318 + v12316)
  t242 = (v12392 + v8710)
  t243 = (v12517 + v10430)
  t244 = extract<63:56>(v2048)
  t245 = extract<55:48>(v2048)
  t246 = extract<47:40>(v2048)
  t247 = extract<39:32>(v2048)
  t248 = extract<31:24>(v2048)
  t249 = extract<23:16>(v2048)
  t250 = extract<15:8>(v2048)
  t251 = extract<63:56>(v2050)
  t252 = extract<55:48>(v2050)
  t253 = extract<47:40>(v2050)
  t254 = extract<39:32>(v2050)
  t255 = extract<31:24>(v2050)
  t256 = extract<23:16>(v2050)
  t257 = extract<15:8>(v2050)
  t258 = extract<63:56>(v2054)
  t259 = extract<55:48>(v2054)
  t260 = extract<47:40>(v2054)
  t261 = extract<39:32>(v2054)
  t262 = extract<31:24>(v2054)
  t263 = extract<23:16>(v2054)
  t264 = extract<15:8>(v2054)
  t265 = extract<63:56>(v2058)
  t266 = extract<55:48>(v2058)
  t267 = extract<47:40>(v2058)
  t268 = extract<39:32>(v2058)
  t269 = extract<31:24>(v2058)
  t270 = extract<23:16>(v2058)
  t271 = extract<15:8>(v2058)
  t272 = extract<63:56>(v2056)
  t273 = extract<55:48>(v2056)
  t274 = extract<47:40>(v2056)
  t275 = extract<39:32>(v2056)
  t276 = extract<31:24>(v2056)
  t277 = extract<23:16>(v2056)
  t278 = extract<15:8>(v2056)
  t279 = extract<63:56>(v2051)
  t280 = extract<55:48>(v2051)
  t281 = extract<47:40>(v2051)
  t282 = extract<39:32>(v2051)
  t283 = extract<31:24>(v2051)
  t284 = extract<23:16>(v2051)
  t285 = extract<15:8>(v2051)
  t286 = extract<63:56>(v2053)
  t287 = extract<55:48>(v2053)
  t288 = extract<47:40>(v2053)
  t289 = extract<39:32>(v2053)
  t290 = extract<31:24>(v2053)
  t291 = extract<23:16>(v2053)
  t292 = extract<15:8>(v2053)
  t293 = extract<63:56>(v2055)
  t294 = extract<55:48>(v2055)
  t295 = extract<47:40>(v2055)
  t296 = extract<39:32>(v2055)
  t297 = extract<31:24>(v2055)
  t298 = extract<23:16>(v2055)
  t299 = extract<15:8>(v2055)
  t300 = extract<63:56>(v2057)
  t301 = extract<55:48>(v2057)
  t302 = extract<47:40>(v2057)
  t303 = extract<39:32>(v2057)
  t304 = extract<31:24>(v2057)
  t305 = extract<23:16>(v2057)
  t306 = extract<15:8>(v2057)
  t307 = extract<63:56>(v2403)
  t308 = extract<55:48>(v2403)
  t309 = extract<47:40>(v2403)
  t310 = extract<39:32>(v2403)
  t311 = extract<31:24>(v2403)
  t312 = extract<23:16>(v2403)
  t313 = extract<15:8>(v2403)
  t314 = extract<63:56>(v2059)
  t315 = extract<55:48>(v2059)
  t316 = extract<47:40>(v2059)
  t317 = extract<39:32>(v2059)
  t318 = extract<31:24>(v2059)
  t319 = extract<23:16>(v2059)
  t320 = extract<15:8>(v2059)
  t321 = extract<63:56>(v2049)
  t322 = extract<55:48>(v2049)
  t323 = extract<47:40>(v2049)
  t324 = extract<39:32>(v2049)
  t325 = extract<31:24>(v2049)
  t326 = extract<23:16>(v2049)
  t327 = extract<15:8>(v2049)
  t328 = extract<63:56>(v2792)
  t329 = extract<55:48>(v2792)
  t330 = extract<47:40>(v2792)
  t331 = extract<39:32>(v2792)
  t332 = extract<31:24>(v2792)
  t333 = extract<23:16>(v2792)
  t334 = extract<15:8>(v2792)
  t335 = extract<63:56>(v2967)
  t336 = extract<55:48>(v2967)
  t337 = extract<47:40>(v2967)
  t338 = extract<39:32>(v2967)
  t339 = extract<31:24>(v2967)
  t340 = extract<23:16>(v2967)
  t341 = extract<15:8>(v2967)
  t342 = extract<63:56>(v3676)
  t343 = extract<55:48>(v3676)
  t344 = extract<47:40>(v3676)
  t345 = extract<39:32>(v3676)
  t346 = extract<31:24>(v3676)
  t347 = extract<23:16>(v3676)
  t348 = extract<15:8>(v3676)
  t349 = extract<63:56>(v3787)
  t350 = extract<55:48>(v3787)
  t351 = extract<47:40>(v3787)
  t352 = extract<39:32>(v3787)
  t353 = extract<31:24>(v3787)
  t354 = extract<23:16>(v3787)
  t355 = extract<15:8>(v3787)
  t356 = (v3969 - v3976)
  t357 = extract<63:56>(v4167)
  t358 = extract<55:48>(v4167)
  t359 = extract<47:40>(v4167)
  t360 = extract<39:32>(v4167)
  t361 = extract<31:24>(v4167)
  t362 = extract<23:16>(v4167)
  t363 = extract<15:8>(v4167)
  t364 = extract<63:56>(v4182)
  t365 = extract<55:48>(v4182)
  t366 = extract<47:40>(v4182)
  t367 = extract<39:32>(v4182)
  t368 = extract<31:24>(v4182)
  t369 = extract<23:16>(v4182)
  t370 = extract<15:8>(v4182)
  t371 = extract<63:56>(v4210)
  t372 = extract<55:48>(v4210)
  t373 = extract<47:40>(v4210)
  t374 = extract<39:32>(v4210)
  t375 = extract<31:24>(v4210)
  t376 = extract<23:16>(v4210)
  t377 = extract<15:8>(v4210)
  t378 = extract<63:56>(v4223)
  t379 = extract<55:48>(v4223)
  t380 = extract<47:40>(v4223)
  t381 = extract<39:32>(v4223)
  t382 = extract<31:24>(v4223)
  t383 = extract<23:16>(v4223)
  t384 = extract<15:8>(v4223)
  t385 = (v4923 - v4930)
  t386 = (extract<31:0>(v4942) & extract<31:0>(v4872))
  t387 = extract<63:56>(v4945)
  t388 = extract<55:48>(v4945)
  t389 = extract<47:40>(v4945)
  t390 = extract<39:32>(v4945)
  t391 = extract<31:24>(v4944)
  t392 = extract<23:16>(v4944)
  t393 = extract<15:8>(v4944)
  t394 = extract<63:56>(v5681)
  t395 = extract<55:48>(v5681)
  t396 = extract<47:40>(v5681)
  t397 = extract<39:32>(v5681)
  t398 = extract<31:24>(v5681)
  t399 = extract<23:16>(v5681)
  t400 = extract<15:8>(v5681)
  t401 = extract<63:56>(v5801)
  t402 = extract<55:48>(v5801)
  t403 = extract<47:40>(v5801)
  t404 = extract<39:32>(v5801)
  t405 = extract<31:24>(v5801)
  t406 = extract<23:16>(v5801)
  t407 = extract<15:8>(v5801)
  t408 = extract<63:56>(v5885)
  t409 = extract<55:48>(v5885)
  t410 = extract<47:40>(v5885)
  t411 = extract<39:32>(v5885)
  t412 = extract<31:24>(v5885)
  t413 = extract<23:16>(v5885)
  t414 = extract<15:8>(v5885)
  t415 = extract<63:56>(v5908)
  t416 = extract<55:48>(v5908)
  t417 = extract<47:40>(v5908)
  t418 = extract<39:32>(v5908)
  t419 = extract<31:24>(v5908)
  t420 = extract<23:16>(v5908)
  t421 = extract<15:8>(v5908)
  t422 = extract<63:56>(v6136)
  t423 = extract<55:48>(v6136)
  t424 = extract<47:40>(v6136)
  t425 = extract<39:32>(v6136)
  t426 = extract<31:24>(v6136)
  t427 = extract<23:16>(v6136)
  t428 = extract<15:8>(v6136)
  t429 = extract<63:56>(v6126)
  t430 = extract<55:48>(v6126)
  t431 = extract<47:40>(v6126)
  t432 = extract<39:32>(v6126)
  t433 = extract<31:24>(v6126)
  t434 = extract<23:16>(v6126)
  t435 = extract<15:8>(v6126)
  t436 = extract<63:56>(v6232)
  t437 = extract<55:48>(v6232)
  t438 = extract<47:40>(v6232)
  t439 = extract<39:32>(v6232)
  t440 = extract<31:24>(v6232)
  t441 = extract<23:16>(v6232)
  t442 = extract<15:8>(v6232)
  t443 = extract<63:56>(v6373)
  t444 = extract<55:48>(v6373)
  t445 = extract<47:40>(v6373)
  t446 = extract<39:32>(v6373)
  t447 = extract<31:24>(v6373)
  t448 = extract<23:16>(v6373)
  t449 = extract<15:8>(v6373)
  t450 = extract<63:56>(v6537)
  t451 = extract<55:48>(v6537)
  t452 = extract<47:40>(v6537)
  t453 = extract<39:32>(v6537)
  t454 = extract<31:24>(v6537)
  t455 = extract<23:16>(v6537)
  t456 = extract<15:8>(v6537)
  t457 = extract<63:56>(v6708)
  t458 = extract<55:48>(v6708)
  t459 = extract<47:40>(v6708)
  t460 = extract<39:32>(v6708)
  t461 = extract<31:24>(v6708)
  t462 = extract<23:16>(v6708)
  t463 = extract<15:8>(v6708)
  t464 = extract<63:56>(v6735)
  t465 = extract<55:48>(v6735)
  t466 = extract<47:40>(v6735)
  t467 = extract<39:32>(v6735)
  t468 = extract<31:24>(v6735)
  t469 = extract<23:16>(v6735)
  t470 = extract<15:8>(v6735)
  t471 = extract<63:56>(v6748)
  t472 = extract<55:48>(v6748)
  t473 = extract<47:40>(v6748)
  t474 = extract<39:32>(v6748)
  t475 = extract<31:24>(v6748)
  t476 = extract<23:16>(v6748)
  t477 = extract<15:8>(v6748)
  t478 = extract<63:56>(v6761)
  t479 = extract<55:48>(v6761)
  t480 = extract<47:40>(v6761)
  t481 = extract<39:32>(v6761)
  t482 = extract<31:24>(v6761)
  t483 = extract<23:16>(v6761)
  t484 = extract<15:8>(v6761)
  t485 = extract<63:56>(v6921)
  t486 = extract<55:48>(v6921)
  t487 = extract<47:40>(v6921)
  t488 = extract<39:32>(v6921)
  t489 = extract<31:24>(v6921)
  t490 = extract<23:16>(v6921)
  t491 = extract<15:8>(v6921)
  t492 = extract<63:56>(v6973)
  t493 = extract<55:48>(v6973)
  t494 = extract<47:40>(v6973)
  t495 = extract<39:32>(v6973)
  t496 = extract<31:24>(v6973)
  t497 = extract<23:16>(v6973)
  t498 = extract<15:8>(v6973)
  t499 = extract<63:56>(v6986)
  t500 = extract<55:48>(v6986)
  t501 = extract<47:40>(v6986)
  t502 = extract<39:32>(v6986)
  t503 = extract<31:24>(v6986)
  t504 = extract<23:16>(v6986)
  t505 = extract<15:8>(v6986)
  t506 = extract<63:56>(v7012)
  t507 = extract<55:48>(v7012)
  t508 = extract<47:40>(v7012)
  t509 = extract<39:32>(v7012)
  t510 = extract<31:24>(v7012)
  t511 = extract<23:16>(v7012)
  t512 = extract<15:8>(v7012)
  t513 = extract<63:56>(v7025)
  t514 = extract<55:48>(v7025)
  t515 = extract<47:40>(v7025)
  t516 = extract<39:32>(v7025)
  t517 = extract<31:24>(v7025)
  t518 = extract<23:16>(v7025)
  t519 = extract<15:8>(v7025)
  t520 = extract<63:56>(v7038)
  t521 = extract<55:48>(v7038)
  t522 = extract<47:40>(v7038)
  t523 = extract<39:32>(v7038)
  t524 = extract<31:24>(v7038)
  t525 = extract<23:16>(v7038)
  t526 = extract<15:8>(v7038)
  t527 = extract<63:56>(v6879)
  t528 = extract<55:48>(v6879)
  t529 = extract<47:40>(v6879)
  t530 = extract<39:32>(v6879)
  t531 = extract<31:24>(v6879)
  t532 = extract<23:16>(v6879)
  t533 = extract<15:8>(v6879)
  t534 = extract<63:56>(v7665)
  t535 = extract<55:48>(v7665)
  t536 = extract<47:40>(v7665)
  t537 = extract<39:32>(v7665)
  t538 = extract<31:24>(v7665)
  t539 = extract<23:16>(v7665)
  t540 = extract<15:8>(v7665)
  t541 = extract<63:56>(v7804)
  t542 = extract<55:48>(v7804)
  t543 = extract<47:40>(v7804)
  t544 = extract<39:32>(v7804)
  t545 = extract<31:24>(v7804)
  t546 = extract<23:16>(v7804)
  t547 = extract<15:8>(v7804)
  t548 = extract<63:56>(v9880)
  t549 = extract<55:48>(v9880)
  t550 = extract<47:40>(v9880)
  t551 = extract<39:32>(v9880)
  t552 = extract<31:24>(v9880)
  t553 = extract<23:16>(v9880)
  t554 = extract<15:8>(v9880)
  t555 = extract<63:56>(v10430)
  t556 = extract<55:48>(v10430)
  t557 = extract<47:40>(v10430)
  t558 = extract<39:32>(v10430)
  t559 = extract<31:24>(v10430)
  t560 = extract<23:16>(v10430)
  t561 = extract<15:8>(v10430)
  t562 = extract<63:56>(v10872)
  t563 = extract<55:48>(v10872)
  t564 = extract<47:40>(v10872)
  t565 = extract<39:32>(v10872)
  t566 = extract<31:24>(v10872)
  t567 = extract<23:16>(v10872)
  t568 = extract<15:8>(v10872)
  t569 = extract<63:56>(v10891)
  t570 = extract<55:48>(v10891)
  t571 = extract<47:40>(v10891)
  t572 = extract<39:32>(v10891)
  t573 = extract<31:24>(v10891)
  t574 = extract<23:16>(v10891)
  t575 = extract<15:8>(v10891)
  t576 = extract<63:56>(v11218)
  t577 = extract<55:48>(v11218)
  t578 = extract<47:40>(v11218)
  t579 = extract<39:32>(v11218)
  t580 = extract<31:24>(v11218)
  t581 = extract<23:16>(v11218)
  t582 = extract<15:8>(v11218)
  t583 = extract<63:56>(v11585)
  t584 = extract<55:48>(v11585)
  t585 = extract<47:40>(v11585)
  t586 = extract<39:32>(v11585)
  t587 = extract<31:24>(v11585)
  t588 = extract<23:16>(v11585)
  t589 = extract<15:8>(v11585)
  t590 = extract<63:56>(v11818)
  t591 = extract<55:48>(v11818)
  t592 = extract<47:40>(v11818)
  t593 = extract<39:32>(v11818)
  t594 = extract<31:24>(v11818)
  t595 = extract<23:16>(v11818)
  t596 = extract<15:8>(v11818)
  t597 = extract<63:56>(v11853)
  t598 = extract<55:48>(v11853)
  t599 = extract<47:40>(v11853)
  t600 = extract<39:32>(v11853)
  t601 = extract<31:24>(v11853)
  t602 = extract<23:16>(v11853)
  t603 = extract<15:8>(v11853)
  t604 = extract<63:56>(v11884)
  t605 = extract<55:48>(v11884)
  t606 = extract<47:40>(v11884)
  t607 = extract<39:32>(v11884)
  t608 = extract<31:24>(v11884)
  t609 = extract<23:16>(v11884)
  t610 = extract<15:8>(v11884)
  t611 = extract<63:56>(v11982)
  t612 = extract<55:48>(v11982)
  t613 = extract<47:40>(v11982)
  t614 = extract<39:32>(v11982)
  t615 = extract<31:24>(v11982)
  t616 = extract<23:16>(v11982)
  t617 = extract<15:8>(v11982)
  t618 = extract<63:56>(v12103)
  t619 = extract<55:48>(v12103)
  t620 = extract<47:40>(v12103)
  t621 = extract<39:32>(v12103)
  t622 = extract<31:24>(v12103)
  t623 = extract<23:16>(v12103)
  t624 = extract<15:8>(v12103)
  t625 = extract<63:56>(v12394)
  t626 = extract<55:48>(v12394)
  t627 = extract<47:40>(v12394)
  t628 = extract<39:32>(v12394)
  t629 = extract<31:24>(v12394)
  t630 = extract<23:16>(v12394)
  t631 = extract<15:8>(v12394)
  t632 = extract<63:56>(v12579)
  t633 = extract<55:48>(v12579)
  t634 = extract<47:40>(v12579)
  t635 = extract<39:32>(v12579)
  t636 = extract<31:24>(v12579)
  t637 = extract<23:16>(v12579)
  t638 = extract<15:8>(v12579)
  t639 = extract<63:56>(v12611)
  t640 = extract<55:48>(v12611)
  t641 = extract<47:40>(v12611)
  t642 = extract<39:32>(v12611)
  t643 = extract<31:24>(v12611)
  t644 = extract<23:16>(v12611)
  t645 = extract<15:8>(v12611)
  t646 = extract<63:56>(v12609)
  t647 = extract<55:48>(v12609)
  t648 = extract<47:40>(v12609)
  t649 = extract<39:32>(v12609)
  t650 = extract<31:24>(v12609)
  t651 = extract<23:16>(v12609)
  t652 = extract<15:8>(v12609)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140247e51: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1417088b1: mov rbp, rsp
    rbp = v2770;

    // 0x1417088bb: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1417088c7: mov rax, qword ptr [r12 + 0x198]
    rax = v2731;

    // 0x1417088dc: add rcx, rdx
    rcx = t1;

    // 0x1417088e6: sub rdx, rcx
    rdx = t2;

    // 0x1417088f3: add rsi, rdx
    rsi = t3;

    // 0x14170891e: mov r8, rdx
    r8 = v2891;

    // 0x141708925: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x141708950: setb bl
    rbx = t4;

    // 0x141708956: or bl, r8b
    rbx = t4;

    // 0x14170895c: imul rdx, rsi
    rdx = v2836;

    // 0x141708960: add rdx, rcx
    rdx = t5;

    // 0x141708971: mov rdx, rax
    rdx = v2805;

    // 0x1417089af: mov r11, r10
    r11 = v2906;

    // 0x1417089b2: xor r11, rdi
    r11 = v3059;

    // 0x1417089b9: mov rcx, r11
    rcx = v3070;

    // 0x1417089c0: mov rsi, r11
    rsi = v3070;

    // 0x1417089d7: mov rbx, r10
    rbx = v2906;

    // 0x1417089da: xor rbx, r11
    rbx = v3106;

    // 0x1417089e1: mov rcx, rbx
    rcx = v3117;

    // 0x1417089e8: mov rax, rbx
    rax = v3117;

    // 0x141708a07: mov rbx, r10
    rbx = v2906;

    // 0x141708a0a: mov r14, r10
    r14 = v2906;

    // 0x141708a11: xor rbx, r11
    rbx = v3161;

    // 0x141708a18: mov rcx, rbx
    rcx = v3185;

    // 0x141708a1f: mov rdi, rbx
    rdi = v3185;

    // 0x141708a36: xor r14, rbx
    r14 = v3221;

    // 0x141708a3d: mov rcx, r14
    rcx = v3230;

    // 0x141708a44: mov r15, r14
    r15 = v3230;

    // 0x141708ac0: mov rdi, rax
    rdi = v3391;

    // 0x141708aca: mov rcx, rdi
    rcx = v3404;

    // 0x141708ad1: mov r15, rdi
    r15 = v3404;

    // 0x141708ae8: mov rdx, r12
    rdx = v2673;

    // 0x141708aef: mov r12, rax
    r12 = v3391;

    // 0x141708af9: mov rcx, r12
    rcx = v3464;

    // 0x141708b00: mov r13, r12
    r13 = v3464;

    // 0x141708b3d: mov r13, rax
    r13 = v3391;

    // 0x141708b47: mov rcx, r13
    rcx = v3555;

    // 0x141708b4e: mov r12, r13
    r12 = v3555;

    // 0x141708b73: mov rcx, rax
    rcx = v3611;

    // 0x141708b7a: mov r11, rax
    r11 = v3611;

    // 0x141708ba8: mov rdx, qword ptr [rdx + 0x158]
    rdx = v2059;

    // 0x141708bb9: mov r13, rdx
    r13 = v3676;

    // 0x141708bbc: xor r13, r12
    r13 = t6;

    // 0x141708bbf: imul r13, r12
    r13 = t7;

    // 0x141708bc3: mov rcx, r13
    rcx = v3689;

    // 0x141708bc6: shr rcx, 0x3c
    rcx = t8;

    // 0x141708bca: mov r11, r13
    r11 = v3689;

    // 0x141708bcd: shr r11, 0x20
    r11 = t9;

    // 0x141708bd1: shr r11, cl
    r11 = t10;

    // 0x141708bde: mov rax, rdx
    rax = v3676;

    // 0x141708be1: xor rax, rsi
    rax = t11;

    // 0x141708be4: imul rax, rsi
    rax = t12;

    // 0x141708be8: mov rcx, rax
    rcx = v3729;

    // 0x141708beb: shr rcx, 0x3c
    rcx = t13;

    // 0x141708bef: mov r15, rax
    r15 = v3729;

    // 0x141708bf2: shr r15, 0x20
    r15 = t14;

    // 0x141708bf6: shr r15, cl
    r15 = t15;

    // 0x141708bf9: xor r11, r13
    r11 = t16;

    // 0x141708bfc: imul r11, r12
    r11 = t17;

    // 0x141708c00: xor r15, rax
    r15 = t18;

    // 0x141708c03: imul r15, rsi
    r15 = t19;

    // 0x141708c07: xor r11, r15
    r11 = t20;

    // 0x141708c0a: mov rsi, r15
    rsi = v3776;

    // 0x141708c17: xor rax, r11
    rax = t21;

    // 0x141708c24: mov r13, rdx
    r13 = v3676;

    // 0x141708c2e: mov r15, rdx
    r15 = v3676;

    // 0x141708c31: xor r15, r11
    r15 = t22;

    // 0x141708c34: imul r15, r11
    r15 = t23;

    // 0x141708c38: mov rcx, r15
    rcx = v3822;

    // 0x141708c3b: shr rcx, 0x3c
    rcx = t24;

    // 0x141708c3f: mov r12, r15
    r12 = v3822;

    // 0x141708c42: shr r12, 0x20
    r12 = t25;

    // 0x141708c46: shr r12, cl
    r12 = t26;

    // 0x141708c49: xor r12, r15
    r12 = t27;

    // 0x141708c4c: imul r12, r11
    r12 = t28;

    // 0x141708c50: xor r12, rsi
    r12 = t29;

    // 0x141708c64: xor rcx, r12
    rcx = t30;

    // 0x141708c67: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3046;

    // 0x141708c72: or rcx, rax
    rcx = t31;

    // 0x141708c75: sete al
    rax = t32;

    // 0x141708c82: mov r12, r13
    r12 = v3800;

    // 0x141708c85: xor r12, r15
    r12 = t33;

    // 0x141708c88: imul r12, r15
    r12 = t34;

    // 0x141708c8c: mov rcx, r12
    rcx = v3920;

    // 0x141708c8f: shr rcx, 0x3c
    rcx = t35;

    // 0x141708c93: mov r13, r12
    r13 = v3920;

    // 0x141708c96: shr r13, 0x20
    r13 = t36;

    // 0x141708c9a: shr r13, cl
    r13 = t37;

    // 0x141708c9d: xor r13, r12
    r13 = t38;

    // 0x141708ca0: imul r13, r15
    r13 = t39;

    // 0x141708ca4: and al, dl
    rax = t40;

    // 0x141708ca6: mov r12, rdx
    r12 = v3889;

    // 0x141708ca9: xor r13, rsi
    r13 = t41;

    // 0x141708cbe: sete cl
    rcx = t42;

    // 0x141708cd8: or rcx, rax
    rcx = v4010;

    // 0x141708cf1: or r8, qword ptr [rbp - 8]
    r8 = v2861;

    // 0x141708cf5: or r10, r14
    r10 = v3362;

    // 0x141708cf8: or r10, rbx
    r10 = v3385;

    // 0x141708cfb: or r8, rcx
    r8 = v4075;

    // 0x141708cfe: or r10, r8
    r10 = v4096;

    // 0x141708d12: imul rax, r10
    rax = v4121;

    // 0x141708d23: mov r14, qword ptr [rbp - 0x78]
    r14 = v2673;

    // 0x141708d36: mov rax, qword ptr [r14]
    rax = v2710;

    // 0x141708d3d: mov rax, qword ptr [r14 + 8]
    rax = v2048;

    // 0x141708d48: mov rbx, qword ptr [r14 + 0x50]
    rbx = v2054;

    // 0x141708d4c: mov r9, qword ptr [r14 + 0x88]
    r9 = v2058;

    // 0x141708d57: mov rcx, qword ptr [r14 + 0xa8]
    rcx = v2315;

    // 0x141708d5e: mov rsi, qword ptr [r14 + 0xc0]
    rsi = v2390;

    // 0x141708d6c: mov rax, qword ptr [r14 + 0x100]
    rax = v2055;

    // 0x141708d7a: mov rax, qword ptr [r14 + 0x170]
    rax = v2049;

    // 0x141708d92: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3010;

    // 0x141708d99: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2967;

    // 0x141708dab: mov r11, qword ptr [rbp - 0x20]
    r11 = v2805;

    // 0x141708db2: mov r8, qword ptr [rbp - 0x38]
    r8 = v2792;

    // 0x141708db6: mov rdx, r8
    rdx = v4264;

    // 0x141708db9: sub rdx, r9
    rdx = t43;

    // 0x141708dbc: add rdx, rax
    rdx = t44;

    // 0x141708dc9: add r10, rdx
    r10 = t45;

    // 0x141708e0d: mov r9, qword ptr [rbp - 0x28]
    r9 = v2925;

    // 0x141708e15: mov rax, r8
    rax = v4264;

    // 0x141708e18: sub rax, r15
    rax = t46;

    // 0x141708e1b: sub rax, rdx
    rax = v4358;

    // 0x141708e1e: add rcx, rax
    rcx = t47;

    // 0x141708e21: mov rdi, rax
    rdi = v4366;

    // 0x141708e31: add rax, rdi
    rax = t48;

    // 0x141708e34: lea rdi, [rdx + r15]
    rdi = v4303;

    // 0x141708e38: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2891;

    // 0x141708e40: add rdi, rcx
    rdi = v4401;

    // 0x141708e47: sub rax, rcx
    rax = v4393;

    // 0x141708e54: add rcx, rax
    rcx = t49;

    // 0x141708e57: mov r8, rcx
    r8 = v4438;

    // 0x141708e6a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2906;

    // 0x141708e92: sub rcx, rsi
    rcx = v4498;

    // 0x141708eb1: add rsi, rax
    rsi = v4457;

    // 0x141708ebe: mov r12, rbx
    r12 = v4180;

    // 0x141708ec1: xor r12, r8
    r12 = t50;

    // 0x141708ec4: imul r12, r8
    r12 = t51;

    // 0x141708ec8: mov rcx, r12
    rcx = v4562;

    // 0x141708ecb: shr rcx, 0x3c
    rcx = t52;

    // 0x141708ecf: mov rax, r12
    rax = v4562;

    // 0x141708ed2: shr rax, 0x20
    rax = t53;

    // 0x141708ed6: shr rax, cl
    rax = t54;

    // 0x141708ee6: add r15, rdi
    r15 = v4593;

    // 0x141708ee9: xor rax, r12
    rax = t55;

    // 0x141708eec: imul rax, r8
    rax = t56;

    // 0x141708efa: mov r8, rbx
    r8 = v4180;

    // 0x141708efd: xor r8, rsi
    r8 = t57;

    // 0x141708f00: imul r8, rsi
    r8 = t58;

    // 0x141708f04: mov rcx, r8
    rcx = v4631;

    // 0x141708f07: shr rcx, 0x3c
    rcx = t59;

    // 0x141708f0b: mov rdi, r8
    rdi = v4631;

    // 0x141708f0e: shr rdi, 0x20
    rdi = t60;

    // 0x141708f12: shr rdi, cl
    rdi = t61;

    // 0x141708f15: xor rdi, r8
    rdi = t62;

    // 0x141708f18: imul rdi, rsi
    rdi = t63;

    // 0x141708f1c: xor rax, rdi
    rax = t64;

    // 0x141708f29: mov r13, rbx
    r13 = v4180;

    // 0x141708f2c: xor r13, r12
    r13 = t65;

    // 0x141708f2f: imul r13, r12
    r13 = t66;

    // 0x141708f33: mov rcx, r13
    rcx = v4689;

    // 0x141708f36: shr rcx, 0x3c
    rcx = t67;

    // 0x141708f3a: mov r8, r13
    r8 = v4689;

    // 0x141708f3d: shr r8, 0x20
    r8 = t68;

    // 0x141708f41: shr r8, cl
    r8 = t69;

    // 0x141708f4e: add r14, rax
    r14 = t70;

    // 0x141708f51: xor r8, r13
    r8 = t71;

    // 0x141708f54: imul r8, r12
    r8 = t72;

    // 0x141708f58: xor r8, rdi
    r8 = t73;

    // 0x141708f65: mov r12, rbx
    r12 = v4180;

    // 0x141708f68: xor r12, rax
    r12 = t74;

    // 0x141708f6b: imul r12, rax
    r12 = t75;

    // 0x141708f6f: mov rcx, r12
    rcx = v4757;

    // 0x141708f72: shr rcx, 0x3c
    rcx = t76;

    // 0x141708f76: mov r13, r12
    r13 = v4757;

    // 0x141708f79: shr r13, 0x20
    r13 = t77;

    // 0x141708f7d: shr r13, cl
    r13 = t78;

    // 0x141708f8a: xor rcx, r8
    rcx = t79;

    // 0x141708f8d: xor r13, r12
    r13 = t80;

    // 0x141708f90: imul r13, rax
    r13 = t81;

    // 0x141708f94: xor r13, rdi
    r13 = t82;

    // 0x141708fa1: xor r12, r13
    r12 = t83;

    // 0x141708faf: mov rax, qword ptr [rbp - 8]
    rax = v4182;

    // 0x141708fb3: sub r9, rax
    r9 = t84;

    // 0x141708fb6: sub r9, r10
    r9 = v4830;

    // 0x141708fb9: add r10, rax
    r10 = v4828;

    // 0x141708fc3: or r12, rcx
    r12 = t85;

    // 0x141708fc6: sete r8b
    r8 = t86;

    // 0x141708fd4: xor rbx, r12
    rbx = t87;

    // 0x141708fd7: imul rbx, r12
    rbx = t88;

    // 0x141708fdb: mov rcx, rbx
    rcx = v4883;

    // 0x141708fde: shr rcx, 0x3c
    rcx = t89;

    // 0x141708fe2: mov r13, rbx
    r13 = v4883;

    // 0x141708fe5: shr r13, 0x20
    r13 = t90;

    // 0x141708fe9: shr r13, cl
    r13 = t91;

    // 0x141708fec: xor r13, rbx
    r13 = t92;

    // 0x141708fef: imul r13, r12
    r13 = t93;

    // 0x141708ff3: xor r13, rdi
    r13 = t94;

    // 0x141709008: sete sil
    rsi = t95;

    // 0x14170900c: and esi, r8d
    rsi = t96;

    // 0x14170901d: mov rax, qword ptr [rbp - 0x60]
    rax = v2906;

    // 0x141709021: mov r8, rax
    r8 = v4965;

    // 0x141709024: xor r8, rdi
    r8 = v4963;

    // 0x14170902b: mov rcx, r8
    rcx = v4976;

    // 0x141709032: mov rbx, r8
    rbx = v4976;

    // 0x141709049: mov r13, rax
    r13 = v4965;

    // 0x14170904c: xor r13, r8
    r13 = v5012;

    // 0x141709053: mov rcx, r13
    rcx = v5023;

    // 0x14170905a: mov r12, r13
    r12 = v5023;

    // 0x14170907c: mov r8, rax
    r8 = v4965;

    // 0x14170907f: xor rax, rdi
    rax = v5074;

    // 0x141709086: mov rcx, rax
    rcx = v5085;

    // 0x14170908d: mov r13, rax
    r13 = v5085;

    // 0x1417090c9: imul r14, rsi
    r14 = t97;

    // 0x1417090d0: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2925;

    // 0x1417090e4: sub r12, r14
    r12 = t98;

    // 0x1417090eb: mov rax, rcx
    rax = v5116;

    // 0x1417090ff: mov rdx, r8
    rdx = v5076;

    // 0x141709102: xor rdx, r13
    rdx = v5223;

    // 0x141709109: mov rcx, rdx
    rcx = v5234;

    // 0x141709110: mov rax, rdx
    rax = v5234;

    // 0x141709125: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4409;

    // 0x141709129: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4524;

    // 0x141709167: mov rsi, r8
    rsi = v5076;

    // 0x14170916a: xor rsi, rax
    rsi = v5354;

    // 0x141709171: mov rcx, rsi
    rcx = v5365;

    // 0x141709178: mov rdi, rsi
    rdi = v5365;

    // 0x14170918c: add r12, r14
    r12 = v5172;

    // 0x14170918f: sub rdi, r12
    rdi = t99;

    // 0x14170919c: add rax, rdi
    rax = t100;

    // 0x1417091a3: add rax, r12
    rax = v5412;

    // 0x1417091a9: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2891;

    // 0x1417091be: sub rsi, rax
    rsi = t101;

    // 0x1417091c5: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4048;

    // 0x1417091eb: mov r9, r8
    r9 = v5076;

    // 0x1417091ee: xor r9, rdi
    r9 = v5511;

    // 0x1417091f5: mov rcx, r9
    rcx = v5522;

    // 0x1417091fc: mov r8, r9
    r8 = v5522;

    // 0x141709209: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3330;

    // 0x141709222: mov r9, r8
    r9 = v5584;

    // 0x141709225: sub r9, rax
    r9 = t102;

    // 0x141709228: sub r9, rsi
    r9 = v5604;

    // 0x141709235: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3676;

    // 0x14170923c: xor r11, rdi
    r11 = t103;

    // 0x14170923f: imul r11, rdi
    r11 = t104;

    // 0x141709243: mov rcx, r11
    rcx = v5631;

    // 0x141709246: shr rcx, 0x3c
    rcx = t105;

    // 0x14170924a: mov r8, r11
    r8 = v5631;

    // 0x14170924d: shr r8, 0x20
    r8 = t106;

    // 0x141709251: shr r8, cl
    r8 = t107;

    // 0x14170925e: add rcx, r9
    rcx = t108;

    // 0x141709261: xor r8, r11
    r8 = t109;

    // 0x141709264: imul r8, rdi
    r8 = t110;

    // 0x141709268: xor r8, qword ptr [rbp - 0xe0]
    r8 = t111;

    // 0x14170927b: add rdi, rax
    rdi = v5442;

    // 0x14170927e: mov r9, r8
    r9 = v5681;

    // 0x141709281: sub r9, rax
    r9 = t112;

    // 0x141709284: sub r9, rsi
    r9 = v5715;

    // 0x141709287: sub r9, rcx
    r9 = v5723;

    // 0x141709294: sub rax, rdi
    rax = t113;

    // 0x14170929f: sub r9, rax
    r9 = v5731;

    // 0x1417092ac: add rcx, r9
    rcx = t114;

    // 0x1417092af: add rdi, qword ptr [rbp - 0x80]
    rdi = t115;

    // 0x1417092b3: add rdi, rax
    rdi = v5771;

    // 0x1417092c0: add rax, rdi
    rax = t116;

    // 0x1417092cb: add rax, rcx
    rax = v5789;

    // 0x1417092db: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4167;

    // 0x1417092e2: mov rdi, rcx
    rdi = v5829;

    // 0x1417092e5: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5263;

    // 0x1417092ec: sub rdi, rsi
    rdi = v5831;

    // 0x1417092ef: mov al, byte ptr [rbp - 0x58]
    rax = t117;

    // 0x141709308: imul r8, rcx
    r8 = t118;

    // 0x141709312: mov rax, qword ptr [rbp - 8]
    rax = v4182;

    // 0x141709316: sub rax, rsi
    rax = v5883;

    // 0x14170931d: mov r10, rsi
    r10 = v5833;

    // 0x141709320: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4945;

    // 0x141709324: imul rax, rbx
    rax = t119;

    // 0x14170932c: mov r15, qword ptr [rbp - 0x70]
    r15 = v4023;

    // 0x141709330: mov rax, r15
    rax = v5923;

    // 0x141709333: or rax, r14
    rax = v5461;

    // 0x141709360: imul rax, rbx
    rax = t120;

    // 0x14170936e: imul rbx, r11
    rbx = t121;

    // 0x14170937c: add rdx, rax
    rdx = t122;

    // 0x14170937f: mov r12, qword ptr [rbp - 0x38]
    r12 = v5180;

    // 0x14170938b: sub rax, rdx
    rax = v5959;

    // 0x14170938e: add r11, rax
    r11 = t123;

    // 0x141709391: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5336;

    // 0x141709399: sub rax, r11
    rax = v5996;

    // 0x1417093a6: add rsi, rax
    rsi = t124;

    // 0x1417093b8: mov r14, rcx
    r14 = v6058;

    // 0x1417093bb: imul r14, rdi
    r14 = v5835;

    // 0x1417093bf: mov rsi, r10
    rsi = v5904;

    // 0x1417093c2: sub r8, r10
    r8 = v5863;

    // 0x1417093c5: sub r8, r14
    r8 = t125;

    // 0x1417093c8: sub rdi, r14
    rdi = t126;

    // 0x1417093cb: add r14, r10
    r14 = v6062;

    // 0x1417093ce: mov r10, qword ptr [rbp - 0x68]
    r10 = v5555;

    // 0x1417093d6: add r14, r8
    r14 = v6092;

    // 0x1417093d9: sub rdi, r8
    rdi = v6084;

    // 0x1417093e0: add rdi, r14
    rdi = v6106;

    // 0x1417093e3: mov r15, qword ptr [rbp - 0x78]
    r15 = v2673;

    // 0x1417093e7: mov r8, qword ptr [rbp - 0x18]
    r8 = v5801;

    // 0x1417093f2: or rdx, r12
    rdx = v5979;

    // 0x1417093f5: mov r8, qword ptr [rbp - 0x98]
    r8 = v3010;

    // 0x1417093fc: sub r8, rsi
    r8 = v6167;

    // 0x1417093ff: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5908;

    // 0x141709403: sub r8, rdi
    r8 = t127;

    // 0x14170940a: lea rdx, [rdi + rsi]
    rdx = v6177;

    // 0x14170940e: mov r14, qword ptr [rbp - 8]
    r14 = v5885;

    // 0x141709412: sub r14, rdi
    r14 = t128;

    // 0x141709415: add rdx, r8
    rdx = v6191;

    // 0x141709418: sub r14, r8
    r14 = v6195;

    // 0x14170941b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5927;

    // 0x14170941f: or rsi, r10
    rsi = v6100;

    // 0x141709426: add r14, rdx
    r14 = v6203;

    // 0x14170943a: imul rdx, qword ptr [rbp - 0x110]
    rdx = v6251;

    // 0x14170945b: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4139;

    // 0x141709473: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4223;

    // 0x14170947a: imul rdx, r8
    rdx = t129;

    // 0x14170947e: mov r14, qword ptr [rbp - 0x100]
    r14 = v4210;

    // 0x141709485: sub r8, r14
    r8 = t130;

    // 0x141709488: imul rcx, r8
    rcx = v6305;

    // 0x14170948c: sub rdx, r14
    rdx = t131;

    // 0x14170948f: add r14, rcx
    r14 = t132;

    // 0x141709492: sub rdx, rcx
    rdx = t133;

    // 0x141709495: sub r8, rcx
    r8 = t134;

    // 0x14170949c: add r14, rdx
    r14 = v6325;

    // 0x14170949f: sub r8, rdx
    r8 = v6341;

    // 0x1417094a7: add r8, r14
    r8 = v6353;

    // 0x1417094bb: add rcx, r13
    rcx = v6392;

    // 0x1417094c6: sub r13, rcx
    r13 = v5953;

    // 0x1417094d3: add rdx, r13
    rdx = v6422;

    // 0x1417094d6: mov r12, qword ptr [rbp - 0x88]
    r12 = v4010;

    // 0x1417094e1: mov r14, qword ptr [rbp - 0x80]
    r14 = v4154;

    // 0x1417094e5: sub r13, rdx
    r13 = v6414;

    // 0x1417094f8: add r9, r14
    r9 = v6438;

    // 0x1417094fb: mov r13, r14
    r13 = v6438;

    // 0x1417094fe: add r9, rcx
    r9 = v6466;

    // 0x141709501: add r9, rdx
    r9 = v6476;

    // 0x141709511: mov r14, qword ptr [rbp - 0x90]
    r14 = v3992;

    // 0x14170951c: add rcx, r8
    rcx = v6494;

    // 0x141709533: add rcx, qword ptr [rbp - 0x20]
    rcx = t135;

    // 0x14170953e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6036;

    // 0x141709542: sub rax, rsi
    rax = v6018;

    // 0x14170954f: add rcx, rax
    rcx = t136;

    // 0x141709556: sub rax, rcx
    rax = v6558;

    // 0x141709563: add rdx, rax
    rdx = t137;

    // 0x14170956a: sub rax, rdx
    rax = v6580;

    // 0x141709577: add rdi, rax
    rdi = t138;

    // 0x14170957e: add rbx, qword ptr [rbp - 0xf0]
    rbx = t139;

    // 0x141709585: add rbx, qword ptr [rbp - 0x48]
    rbx = v6624;

    // 0x141709589: add rbx, r11
    rbx = v6632;

    // 0x14170958c: add rbx, rsi
    rbx = v6640;

    // 0x14170958f: add rbx, rcx
    rbx = v6648;

    // 0x141709592: add rbx, rdx
    rbx = v6656;

    // 0x141709595: add rbx, rdi
    rbx = v6664;

    // 0x1417095a2: add rax, rbx
    rax = t140;

    // 0x1417095a5: add rax, qword ptr [rbp - 0x18]
    rax = t141;

    // 0x1417095a9: mov r12, r15
    r12 = v6134;

    // 0x1417095b3: pop rbp
    rbp = v2057;

    // 0x140b9cd4b: mov rbp, rsp
    rbp = v6713;

    // 0x140b9cd55: mov rax, qword ptr [r12]
    rax = v6136;

    // 0x140b9cd5d: mov rax, qword ptr [r12 + 8]
    rax = v6126;

    // 0x140b9cd66: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140b9cd72: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140b9cd7a: mov r9, qword ptr [r12 + 0x198]
    r9 = v6508;

    // 0x140b9cdbe: mov r10, rax
    r10 = v6831;

    // 0x140b9cdc1: mov r8, rax
    r8 = v6831;

    // 0x140b9cdc4: mov rax, rdx
    rax = v6774;

    // 0x140b9cdc7: sub r10, rdx
    r10 = t142;

    // 0x140b9cdca: mov rdx, r10
    rdx = v6839;

    // 0x140b9cdcd: sub rdx, rcx
    rdx = t143;

    // 0x140b9cdda: add rsi, rdx
    rsi = t144;

    // 0x140b9cde1: add rcx, rax
    rcx = t145;

    // 0x140b9cde4: mov rdi, rax
    rdi = v6837;

    // 0x140b9cde7: add rcx, rsi
    rcx = v6871;

    // 0x140b9ce10: mov rax, qword ptr [r12 + 0x88]
    rax = v6232;

    // 0x140b9ce1f: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140b9ce2e: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140b9ce3d: mov rax, qword ptr [r12 + 0xf0]
    rax = v6267;

    // 0x140b9ce4c: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140b9ce5b: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140b9ce6a: mov rax, qword ptr [r12 + 0x128]
    rax = v6282;

    // 0x140b9ce79: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140b9ce88: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140b9ce97: mov rax, qword ptr [r12 + 0x170]
    rax = v6373;

    // 0x140b9cec0: mov rdx, r9
    rdx = v6776;

    // 0x140b9cee2: mov r15, rax
    r15 = v7113;

    // 0x140b9cef6: mov rsi, rdx
    rsi = v7073;

    // 0x140b9cf00: mov rax, rdi
    rax = v6879;

    // 0x140b9cf0a: mov rcx, rdi
    rcx = v6879;

    // 0x140b9cf0d: sub rcx, r8
    rcx = t146;

    // 0x140b9cf10: add rcx, r9
    rcx = t147;

    // 0x140b9cf1d: add rdx, rcx
    rdx = t148;

    // 0x140b9cf31: mov rcx, r10
    rcx = v6839;

    // 0x140b9cf34: sub rcx, rdi
    rcx = t149;

    // 0x140b9cf41: add rbx, rcx
    rbx = t150;

    // 0x140b9cf58: sub r11, rax
    r11 = t151;

    // 0x140b9cf5b: mov rcx, r11
    rcx = v7242;

    // 0x140b9cf5e: sub rcx, r14
    rcx = t152;

    // 0x140b9cf72: add r12, rcx
    r12 = t153;

    // 0x140b9cf87: mov r13, rsi
    r13 = v7285;

    // 0x140b9cf8a: xor r13, r8
    r13 = v7287;

    // 0x140b9cf91: mov rcx, r13
    rcx = v7298;

    // 0x140b9cf98: mov rdx, r13
    rdx = v7298;

    // 0x140b9cfac: mov r15, rsi
    r15 = v7285;

    // 0x140b9cfaf: xor r15, rdi
    r15 = v7327;

    // 0x140b9cfb6: mov rcx, r15
    rcx = v7338;

    // 0x140b9cfbd: mov rax, r15
    rax = v7338;

    // 0x140b9cfd8: mov rdi, rax
    rdi = v7385;

    // 0x140b9cff2: mov r8, rsi
    r8 = v7285;

    // 0x140b9cffc: xor rsi, rdx
    rsi = v7407;

    // 0x140b9d003: mov rcx, rsi
    rcx = v7429;

    // 0x140b9d00a: mov r15, rsi
    r15 = v7429;

    // 0x140b9d02f: mov r13, qword ptr [rbp - 8]
    r13 = v6818;

    // 0x140b9d039: or rcx, rax
    rcx = v7400;

    // 0x140b9d049: mov rsi, r8
    rsi = v7409;

    // 0x140b9d04c: xor rsi, rax
    rsi = v7518;

    // 0x140b9d053: mov rcx, rsi
    rcx = v7529;

    // 0x140b9d05a: mov r15, rsi
    r15 = v7529;

    // 0x140b9d085: mov rcx, rax
    rcx = v7590;

    // 0x140b9d088: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7193;

    // 0x140b9d08f: sub r14, rbx
    r14 = v7601;

    // 0x140b9d09f: imul r12, rcx
    r12 = v7273;

    // 0x140b9d0a3: mov r14, rcx
    r14 = v7597;

    // 0x140b9d0a6: add rax, r12
    rax = t154;

    // 0x140b9d0a9: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v6879;

    // 0x140b9d0b0: add rdx, rsi
    rdx = t155;

    // 0x140b9d0b3: add rdx, rbx
    rdx = v7643;

    // 0x140b9d0b6: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7113;

    // 0x140b9d0be: add rdx, rax
    rdx = v7651;

    // 0x140b9d0cf: mov r8, qword ptr [rbp - 0xa8]
    r8 = v7073;

    // 0x140b9d0d9: sub r10, rdi
    r10 = t156;

    // 0x140b9d0e6: add rax, r10
    rax = t157;

    // 0x140b9d0e9: sub r11, r9
    r11 = t158;

    // 0x140b9d0f6: add rcx, r11
    rcx = t159;

    // 0x140b9d100: sub r9, rax
    r9 = v7735;

    // 0x140b9d110: imul rcx, r14
    rcx = v7723;

    // 0x140b9d118: add rdx, rcx
    rdx = t160;

    // 0x140b9d11b: add rdi, rsi
    rdi = t161;

    // 0x140b9d11e: add rdi, rax
    rdi = v7784;

    // 0x140b9d125: add rdi, rdx
    rdi = v7792;

    // 0x140b9d136: mov r9, r8
    r9 = v7686;

    // 0x140b9d188: mov rsi, rdx
    rsi = v7912;

    // 0x140b9d18f: add rdi, rax
    rdi = v7827;

    // 0x140b9d19c: mov r8, qword ptr [rbp - 0xd8]
    r8 = v6934;

    // 0x140b9d1e1: sub rax, rcx
    rax = v8006;

    // 0x140b9d1f1: imul rdx, r14
    rdx = v7994;

    // 0x140b9d1fb: add rdi, rcx
    rdi = v8044;

    // 0x140b9d202: add rdi, rsi
    rdi = v8052;

    // 0x140b9d20e: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6960;

    // 0x140b9d215: mov rsi, rcx
    rsi = v8085;

    // 0x140b9d21b: mov rdx, rcx
    rdx = v8085;

    // 0x140b9d21e: mov r15, rcx
    r15 = v8085;

    // 0x140b9d22f: mov rcx, r10
    rcx = v8114;

    // 0x140b9d23d: mov rax, r14
    rax = v8127;

    // 0x140b9d24b: add rax, r12
    rax = v8140;

    // 0x140b9d24e: mov r13, rax
    r13 = v8144;

    // 0x140b9d251: add rax, rcx
    rax = v8120;

    // 0x140b9d271: add r8, r8
    r8 = v8180;

    // 0x140b9d27e: add rax, rbx
    rax = v8195;

    // 0x140b9d281: mov r11, rax
    r11 = v8197;

    // 0x140b9d284: sub rax, r8
    rax = v8197;

    // 0x140b9d290: mov rsi, r15
    rsi = v8098;

    // 0x140b9d2c8: mov rdx, rcx
    rdx = v8171;

    // 0x140b9d316: mov rax, qword ptr [rbp - 0xe8]
    rax = v6947;

    // 0x140b9d320: mov rcx, rdx
    rcx = v8423;

    // 0x140b9d340: mov r13, r9
    r13 = v7825;

    // 0x140b9d346: mov r9, qword ptr [rbp - 8]
    r9 = v6818;

    // 0x140b9d34e: sub rcx, rdx
    rcx = v8482;

    // 0x140b9d35e: add rdx, rax
    rdx = v8443;

    // 0x140b9d36e: mov rdi, rax
    rdi = v8524;

    // 0x140b9d37b: mov rdx, r15
    rdx = v8098;

    // 0x140b9d37e: xor rdx, rax
    rdx = v8534;

    // 0x140b9d385: mov rcx, rdx
    rcx = v8545;

    // 0x140b9d38c: mov r10, rdx
    r10 = v8545;

    // 0x140b9d39b: add rdi, rsi
    rdi = v8532;

    // 0x140b9d3b3: mov rdx, r15
    rdx = v8098;

    // 0x140b9d3b6: xor rdx, rax
    rdx = v8608;

    // 0x140b9d3bd: mov rcx, rdx
    rcx = v8619;

    // 0x140b9d3c4: mov rbx, rdx
    rbx = v8619;

    // 0x140b9d3d8: mov r8, r15
    r8 = v8098;

    // 0x140b9d3db: xor r8, rsi
    r8 = v8648;

    // 0x140b9d3e2: mov rcx, r8
    rcx = v8659;

    // 0x140b9d3e9: mov r11, r8
    r11 = v8659;

    // 0x140b9d43e: mov r8, r15
    r8 = v8098;

    // 0x140b9d441: xor r8, rsi
    r8 = v8774;

    // 0x140b9d448: mov rcx, r8
    rcx = v8785;

    // 0x140b9d44f: mov r11, r8
    r11 = v8785;

    // 0x140b9d48f: mov rsi, r15
    rsi = v8098;

    // 0x140b9d492: xor rsi, rdx
    rsi = v8877;

    // 0x140b9d499: mov rcx, rsi
    rcx = v8888;

    // 0x140b9d4a0: mov r8, rsi
    r8 = v8888;

    // 0x140b9d4d3: mov rdi, rdx
    rdi = v8972;

    // 0x140b9d4e0: mov r10, qword ptr [rbp - 0xc0]
    r10 = v6908;

    // 0x140b9d4e7: mov r8, r10
    r8 = v8978;

    // 0x140b9d4f1: mov rcx, r8
    rcx = v8989;

    // 0x140b9d4f8: mov rdx, r8
    rdx = v8989;

    // 0x140b9d51c: mov r8, r10
    r8 = v8978;

    // 0x140b9d51f: mov r14, r10
    r14 = v8978;

    // 0x140b9d529: mov rcx, r8
    rcx = v9060;

    // 0x140b9d530: mov r11, r8
    r11 = v9060;

    // 0x140b9d548: mov rdi, r9
    rdi = v8490;

    // 0x140b9d55b: sub r10, rax
    r10 = v9126;

    // 0x140b9d585: mov rsi, r14
    rsi = v9051;

    // 0x140b9d58f: mov rcx, rsi
    rcx = v9187;

    // 0x140b9d596: mov r8, rsi
    r8 = v9187;

    // 0x140b9d5cd: mov r8, r14
    r8 = v9051;

    // 0x140b9d5d0: mov r15, r14
    r15 = v9051;

    // 0x140b9d5da: mov rcx, r8
    rcx = v9276;

    // 0x140b9d5e1: mov r14, r8
    r14 = v9276;

    // 0x140b9d61f: mov rdi, rcx
    rdi = v9370;

    // 0x140b9d633: mov rsi, r15
    rsi = v9267;

    // 0x140b9d63d: mov rcx, rsi
    rcx = v9401;

    // 0x140b9d644: mov r8, rsi
    r8 = v9401;

    // 0x140b9d65c: add r10, rax
    r10 = v9100;

    // 0x140b9d65f: mov rax, r8
    rax = v9441;

    // 0x140b9d662: sub rax, r10
    rax = v9467;

    // 0x140b9d680: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6921;

    // 0x140b9d687: mov rdx, rsi
    rdx = v9493;

    // 0x140b9d68a: xor rdx, rax
    rdx = t162;

    // 0x140b9d68d: imul rdx, rax
    rdx = t163;

    // 0x140b9d691: mov rcx, rdx
    rcx = v9504;

    // 0x140b9d694: shr rcx, 0x3c
    rcx = t164;

    // 0x140b9d698: mov r8, rdx
    r8 = v9504;

    // 0x140b9d69b: shr r8, 0x20
    r8 = t165;

    // 0x140b9d69f: shr r8, cl
    r8 = t166;

    // 0x140b9d6a2: add r12, r10
    r12 = v9459;

    // 0x140b9d6a5: xor r8, rdx
    r8 = t167;

    // 0x140b9d6a8: imul r8, rax
    r8 = t168;

    // 0x140b9d6b6: mov rdx, rsi
    rdx = v9493;

    // 0x140b9d6b9: mov rdi, rsi
    rdi = v9493;

    // 0x140b9d6bc: xor rdx, rax
    rdx = t169;

    // 0x140b9d6bf: imul rdx, rax
    rdx = t170;

    // 0x140b9d6c3: mov rcx, rdx
    rcx = v9565;

    // 0x140b9d6c6: shr rcx, 0x3c
    rcx = t171;

    // 0x140b9d6ca: mov rsi, rdx
    rsi = v9565;

    // 0x140b9d6cd: shr rsi, 0x20
    rsi = t172;

    // 0x140b9d6d1: shr rsi, cl
    rsi = t173;

    // 0x140b9d6d4: xor rsi, rdx
    rsi = t174;

    // 0x140b9d6d7: imul rsi, rax
    rsi = t175;

    // 0x140b9d6db: xor rsi, r8
    rsi = t176;

    // 0x140b9d6e8: xor rax, rsi
    rax = t177;

    // 0x140b9d6f5: mov r10, rdi
    r10 = v9556;

    // 0x140b9d6f8: xor r10, rsi
    r10 = t178;

    // 0x140b9d6fb: imul r10, rsi
    r10 = t179;

    // 0x140b9d6ff: mov rcx, r10
    rcx = v9632;

    // 0x140b9d702: shr rcx, 0x3c
    rcx = t180;

    // 0x140b9d706: mov rdx, r10
    rdx = v9632;

    // 0x140b9d709: shr rdx, 0x20
    rdx = t181;

    // 0x140b9d70d: shr rdx, cl
    rdx = t182;

    // 0x140b9d710: xor rdx, r10
    rdx = t183;

    // 0x140b9d713: imul rdx, rsi
    rdx = t184;

    // 0x140b9d717: xor rdx, r8
    rdx = t185;

    // 0x140b9d724: mov r10, rdi
    r10 = v9556;

    // 0x140b9d727: xor r10, rsi
    r10 = t186;

    // 0x140b9d72a: imul r10, rsi
    r10 = t187;

    // 0x140b9d72e: mov rcx, r10
    rcx = v9690;

    // 0x140b9d731: shr rcx, 0x3c
    rcx = t188;

    // 0x140b9d735: mov r14, r10
    r14 = v9690;

    // 0x140b9d738: shr r14, 0x20
    r14 = t189;

    // 0x140b9d73c: shr r14, cl
    r14 = t190;

    // 0x140b9d749: xor rcx, rdx
    rcx = t191;

    // 0x140b9d74c: or rcx, rax
    rcx = t192;

    // 0x140b9d74f: xor r14, r10
    r14 = t193;

    // 0x140b9d752: imul r14, rsi
    r14 = t194;

    // 0x140b9d756: xor r14, r8
    r14 = t195;

    // 0x140b9d763: xor rdx, r14
    rdx = t196;

    // 0x140b9d766: mov r9, qword ptr [rbp - 0x50]
    r9 = v7912;

    // 0x140b9d76d: mov r11, r13
    r11 = v8480;

    // 0x140b9d77d: sub rax, r12
    rax = v9775;

    // 0x140b9d78e: or rdx, rcx
    rdx = t197;

    // 0x140b9d791: sete sil
    rsi = t198;

    // 0x140b9d795: mov r10, rsi
    r10 = v9816;

    // 0x140b9d7a2: mov rsi, rdi
    rsi = v9556;

    // 0x140b9d7a5: xor rsi, rdx
    rsi = t199;

    // 0x140b9d7a8: imul rsi, rdx
    rsi = t200;

    // 0x140b9d7ac: mov rcx, rsi
    rcx = v9831;

    // 0x140b9d7af: shr rcx, 0x3c
    rcx = t201;

    // 0x140b9d7b3: mov rdi, rsi
    rdi = v9831;

    // 0x140b9d7b6: shr rdi, 0x20
    rdi = t202;

    // 0x140b9d7ba: shr rdi, cl
    rdi = t203;

    // 0x140b9d7c0: mov r14, r10
    r14 = v9860;

    // 0x140b9d7c3: xor rdi, rsi
    rdi = t204;

    // 0x140b9d7c6: imul rdi, rdx
    rdi = t205;

    // 0x140b9d7ca: xor rdi, r8
    rdi = t206;

    // 0x140b9d7d1: mov rdx, rdi
    rdx = v9880;

    // 0x140b9d7d4: sub rdx, r12
    rdx = v9898;

    // 0x140b9d7d7: sub rdx, rax
    rdx = v9900;

    // 0x140b9d7e4: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v7285;

    // 0x140b9d7eb: mov r10, rbx
    r10 = v9918;

    // 0x140b9d7ee: xor r10, rsi
    r10 = v9916;

    // 0x140b9d7f5: mov rcx, r10
    rcx = v9929;

    // 0x140b9d7fc: mov r9, r10
    r9 = v9929;

    // 0x140b9d803: shr r9, cl
    r9 = v9944;

    // 0x140b9d810: add r8, rdx
    r8 = t207;

    // 0x140b9d824: mov rsi, rbx
    rsi = v9918;

    // 0x140b9d827: xor rsi, rdx
    rsi = v9979;

    // 0x140b9d82e: mov rcx, rsi
    rcx = v9990;

    // 0x140b9d835: mov r10, rsi
    r10 = v9990;

    // 0x140b9d860: mov r15, rbx
    r15 = v9918;

    // 0x140b9d863: xor r15, r10
    r15 = v10046;

    // 0x140b9d86a: mov rcx, r15
    rcx = v10057;

    // 0x140b9d871: mov rsi, r15
    rsi = v10057;

    // 0x140b9d88f: mov r15, rbx
    r15 = v9918;

    // 0x140b9d892: xor r15, r10
    r15 = v10104;

    // 0x140b9d899: mov rcx, r15
    rcx = v10115;

    // 0x140b9d8a0: mov r13, r15
    r13 = v10115;

    // 0x140b9d8d1: mov r13, r14
    r13 = v9867;

    // 0x140b9d8df: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7113;

    // 0x140b9d8e5: mov r14, r11
    r14 = v9766;

    // 0x140b9d8ef: add r9, r12
    r9 = v9533;

    // 0x140b9d8fc: sub r10, r9
    r10 = v10227;

    // 0x140b9d918: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7665;

    // 0x140b9d93b: mov r15, rbx
    r15 = v9918;

    // 0x140b9d93e: xor r15, rdx
    r15 = v10285;

    // 0x140b9d945: mov rcx, r15
    rcx = v10296;

    // 0x140b9d94c: mov rdi, r15
    rdi = v10296;

    // 0x140b9d965: mov rcx, rdi
    rcx = v10336;

    // 0x140b9d968: sub rcx, r12
    rcx = v10354;

    // 0x140b9d96b: sub rcx, rax
    rcx = v10356;

    // 0x140b9d96e: sub rcx, r8
    rcx = v10364;

    // 0x140b9d971: sub rcx, r10
    rcx = v10372;

    // 0x140b9d981: add r9, qword ptr [rbp - 0x28]
    r9 = v6735;

    // 0x140b9d985: add r9, r10
    r9 = v10398;

    // 0x140b9d992: add rbx, r9
    rbx = t208;

    // 0x140b9d999: mov r12, r11
    r12 = v10278;

    // 0x140b9d99c: add rbx, rax
    rbx = v10416;

    // 0x140b9d9a3: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6748;

    // 0x140b9d9a7: sub rdi, rsi
    rdi = v10449;

    // 0x140b9d9aa: mov rdx, rdi
    rdx = v10451;

    // 0x140b9d9c6: sub r8, rax
    r8 = v10467;

    // 0x140b9d9db: add rdx, rcx
    rdx = v10494;

    // 0x140b9d9de: sub rdi, rdx
    rdi = v10451;

    // 0x140b9d9eb: mov r8, rsi
    r8 = v10265;

    // 0x140b9d9f1: add r8, r8
    r8 = v10518;

    // 0x140b9d9f4: lea rdx, [rsi + r10]
    rdx = v10514;

    // 0x140b9d9f8: mov r11, rdx
    r11 = v10533;

    // 0x140b9d9fb: sub rdx, r8
    rdx = v10533;

    // 0x140b9da0e: mov r9, r13
    r9 = v10187;

    // 0x140b9da11: or r9, qword ptr [rbp - 0x20]
    r9 = v9785;

    // 0x140b9da19: mov r14, qword ptr [rbp - 0xa0]
    r14 = v9370;

    // 0x140b9da20: or r9, r14
    r9 = v10581;

    // 0x140b9da2b: add r8, r9
    r8 = v10590;

    // 0x140b9da2e: mov r15, rsi
    r15 = v10265;

    // 0x140b9da59: mov r10, qword ptr [rbp - 0x70]
    r10 = v7804;

    // 0x140b9da73: mov r10, qword ptr [rbp - 0x60]
    r10 = v8064;

    // 0x140b9da77: mov r11, qword ptr [rbp - 0x40]
    r11 = v8578;

    // 0x140b9da82: sub rdx, rax
    rdx = v10554;

    // 0x140b9da85: sub rdx, rcx
    rdx = v10709;

    // 0x140b9da93: sub rdx, r9
    rdx = v10717;

    // 0x140b9da99: mov rax, rdi
    rax = v10506;

    // 0x140b9da9c: sub rax, r9
    rax = v10756;

    // 0x140b9da9f: mov rsi, qword ptr [rbp - 8]
    rsi = v10237;

    // 0x140b9daa7: add r8, rdx
    r8 = v10768;

    // 0x140b9daaa: sub rax, rdx
    rax = v10758;

    // 0x140b9dab1: mov rdi, r12
    rdi = v10428;

    // 0x140b9dab4: add rax, r8
    rax = v10772;

    // 0x140b9dab7: mov r8, qword ptr [rbp - 0xc8]
    r8 = v6698;

    // 0x140b9dac5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9163;

    // 0x140b9dada: mov r15, qword ptr [rbp - 0x28]
    r15 = v6735;

    // 0x140b9dade: add rdx, r15
    rdx = t209;

    // 0x140b9dae1: add rdx, qword ptr [rbp - 0x58]
    rdx = t210;

    // 0x140b9daf7: add r9, r15
    r9 = t211;

    // 0x140b9dafe: sub r15, rdx
    r15 = v10837;

    // 0x140b9db0b: add r9, r15
    r9 = t212;

    // 0x140b9db0e: mov r11, r15
    r11 = v10891;

    // 0x140b9db15: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9785;

    // 0x140b9db1d: mov r10, r9
    r10 = v10924;

    // 0x140b9db40: add r9, r15
    r9 = v10947;

    // 0x140b9db4c: sub r15, r9
    r15 = v10943;

    // 0x140b9db59: add r9, r15
    r9 = v10980;

    // 0x140b9db64: sub r15, r9
    r15 = v10972;

    // 0x140b9db71: add rax, r15
    rax = v11013;

    // 0x140b9db78: mov r9, rax
    r9 = v11023;

    // 0x140b9db84: mov r14, rcx
    r14 = v10828;

    // 0x140b9db87: mov r12, qword ptr [rbp - 0x108]
    r12 = v9250;

    // 0x140b9db8e: or r14, r12
    r14 = v11049;

    // 0x140b9db9a: or r12, rcx
    r12 = v11069;

    // 0x140b9db9d: mov rax, qword ptr [rbp - 0x50]
    rax = v9880;

    // 0x140b9dba1: add rax, r11
    rax = t213;

    // 0x140b9dba4: sub rax, r10
    rax = v11085;

    // 0x140b9dbb1: add rcx, rax
    rcx = t214;

    // 0x140b9dbb4: mov rax, qword ptr [rbp - 0x100]
    rax = v9867;

    // 0x140b9dbbb: or r12, rax
    r12 = v11076;

    // 0x140b9dbbe: mov r11, r12
    r11 = v11113;

    // 0x140b9dbc9: sub r15, r9
    r15 = v11005;

    // 0x140b9dbd6: add rcx, r15
    rcx = v11145;

    // 0x140b9dbe1: or rax, rsi
    rax = v10766;

    // 0x140b9dbe4: or r14, rax
    r14 = v11062;

    // 0x140b9dbee: or r14, rdi
    r14 = v11177;

    // 0x140b9dbfb: imul rcx, r14
    rcx = v11202;

    // 0x140b9dc0c: imul r9, qword ptr [rbp - 0x88]
    r9 = v6761;

    // 0x140b9dc18: mov r12, qword ptr [rbp - 0xa8]
    r12 = v7073;

    // 0x140b9dc31: mov rcx, qword ptr [rbp - 0x130]
    rcx = v7882;

    // 0x140b9dc38: or rcx, rsi
    rcx = v11259;

    // 0x140b9dc3b: or rcx, rax
    rcx = v11261;

    // 0x140b9dc3e: or rcx, rdi
    rcx = v11268;

    // 0x140b9dc4b: imul rax, rcx
    rax = v11282;

    // 0x140b9dc5c: imul rcx, qword ptr [rbp - 0xc0]
    rcx = v6908;

    // 0x140b9dc76: mov r10, qword ptr [rbp - 0xb8]
    r10 = v6921;

    // 0x140b9dc7d: imul rax, r10
    rax = t215;

    // 0x140b9dc81: imul r11, r10
    r11 = v11317;

    // 0x140b9dc93: imul rbx, r11
    rbx = t216;

    // 0x140b9dc97: add rbx, rax
    rbx = t217;

    // 0x140b9dc9a: imul r11, rcx
    r11 = t218;

    // 0x140b9dc9e: imul rdi, r10
    rdi = t219;

    // 0x140b9dcac: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7285;

    // 0x140b9dcb3: mov rax, r8
    rax = v11353;

    // 0x140b9dcb6: xor rax, r9
    rax = v11351;

    // 0x140b9dcbd: mov rcx, rax
    rcx = v11364;

    // 0x140b9dcc4: mov rsi, rax
    rsi = v11364;

    // 0x140b9dcce: add r11, rdi
    r11 = t220;

    // 0x140b9dcdb: xor r8, rdi
    r8 = v11401;

    // 0x140b9dce2: mov rcx, r8
    rcx = v11410;

    // 0x140b9dce9: mov rdx, r8
    rdx = v11410;

    // 0x140b9dd17: and r10, 0xffffffffffffff00
    r10 = t221;

    // 0x140b9dd21: add rax, r10
    rax = t222;

    // 0x140b9dd30: or rdx, r10
    rdx = t223;

    // 0x140b9dd3d: imul rsi, rdx
    rsi = t224;

    // 0x140b9dd41: add rax, r11
    rax = t225;

    // 0x140b9dd44: mov r8, qword ptr [rbp - 8]
    r8 = v10237;

    // 0x140b9dd4c: sub r11, rax
    r11 = v11393;

    // 0x140b9dd4f: add r11, rsi
    r11 = t226;

    // 0x140b9dd52: add rax, rbx
    rax = v11335;

    // 0x140b9dd55: mov r9, qword ptr [rbp - 0xf0]
    r9 = v10792;

    // 0x140b9dd60: add rax, r11
    rax = v11571;

    // 0x140b9dd63: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6698;

    // 0x140b9dd71: mov rax, qword ptr [rbp - 0x98]
    rax = v8761;

    // 0x140b9dd86: mov rbx, qword ptr [rbp - 0x110]
    rbx = v8959;

    // 0x140b9dd90: mov r10, qword ptr [rbp - 0x30]
    r10 = v9108;

    // 0x140b9dd94: or rax, r10
    rax = v11628;

    // 0x140b9dd97: or rax, r8
    rax = v11637;

    // 0x140b9dd9a: mov r12, qword ptr [rbp - 0x10]
    r12 = v10563;

    // 0x140b9dd9e: or rax, r12
    rax = v11644;

    // 0x140b9dda1: mov r11, qword ptr [rbp - 0xa0]
    r11 = v9370;

    // 0x140b9dda8: or rax, r11
    rax = v11653;

    // 0x140b9ddab: or rax, r9
    rax = v11662;

    // 0x140b9ddb8: imul rdx, rax
    rdx = v11676;

    // 0x140b9ddc9: imul rsi, qword ptr [rbp - 0xd8]
    rsi = v6934;

    // 0x140b9ddd8: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v6960;

    // 0x140b9dddf: mov rdi, qword ptr [rbp - 0x120]
    rdi = v8423;

    // 0x140b9dde6: sub rdi, rsi
    rdi = v11709;

    // 0x140b9ddfb: sub rdx, rdi
    rdx = v11725;

    // 0x140b9de02: add rdx, rdi
    rdx = v11719;

    // 0x140b9de05: add rsi, rdx
    rsi = v11741;

    // 0x140b9de08: mov r10, r12
    r10 = v11651;

    // 0x140b9de0b: or r10, r8
    r10 = v11549;

    // 0x140b9de0e: or r10, r9
    r10 = v11579;

    // 0x140b9de18: add rdx, rsi
    rdx = v11749;

    // 0x140b9de2c: mov rsi, qword ptr [rbp - 0x138]
    rsi = v6973;

    // 0x140b9de33: imul rdx, rsi
    rdx = t227;

    // 0x140b9de3b: mov r8, r9
    r8 = v11579;

    // 0x140b9de3e: add rdx, rsi
    rdx = v11806;

    // 0x140b9de52: imul rdx, r14
    rdx = v11837;

    // 0x140b9de63: imul rsi, qword ptr [rbp - 0x140]
    rsi = v6986;

    // 0x140b9de7c: imul rdx, rax
    rdx = v11868;

    // 0x140b9de8d: imul rax, qword ptr [rbp - 0xe0]
    rax = v6879;

    // 0x140b9dea6: imul rax, r14
    rax = v11899;

    // 0x140b9dec6: mov r12, rcx
    r12 = v11593;

    // 0x140b9dec9: mov rdx, qword ptr [rbp - 0x158]
    rdx = v7012;

    // 0x140b9ded0: sub rdx, r13
    rdx = t228;

    // 0x140b9dedd: add rax, rdx
    rax = t229;

    // 0x140b9dee0: mov rdx, qword ptr [rbp - 0x148]
    rdx = v7083;

    // 0x140b9dee7: or rdx, qword ptr [rbp - 0x88]
    rdx = v11952;

    // 0x140b9deee: or rdx, r9
    rdx = v11954;

    // 0x140b9def1: imul rdx, rax
    rdx = v11944;

    // 0x140b9df02: add rax, rdx
    rax = t230;

    // 0x140b9df0c: mov r9, rbx
    r9 = v11626;

    // 0x140b9df0f: mov rbx, qword ptr [rbp - 0x30]
    rbx = v9108;

    // 0x140b9df13: or r9, rbx
    r9 = v12001;

    // 0x140b9df2b: mov rdi, qword ptr [rbp - 0x160]
    rdi = v7025;

    // 0x140b9df32: imul rcx, rdi
    rcx = t231;

    // 0x140b9df36: imul r9, rdi
    r9 = v12023;

    // 0x140b9df44: mov rsi, r9
    rsi = v12029;

    // 0x140b9df47: imul rsi, rdx
    rsi = t232;

    // 0x140b9df4b: add rsi, rcx
    rsi = t233;

    // 0x140b9df4e: imul r9, rax
    r9 = t234;

    // 0x140b9df5c: imul rax, rdi
    rax = t235;

    // 0x140b9df60: imul rdi, rdx
    rdi = t236;

    // 0x140b9df64: add rax, r9
    rax = t237;

    // 0x140b9df67: add rdi, r9
    rdi = t238;

    // 0x140b9df6e: add rsi, rax
    rsi = v12041;

    // 0x140b9df71: sub rdi, rax
    rdi = v12071;

    // 0x140b9df78: add rdi, rsi
    rdi = v12083;

    // 0x140b9df8d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9018;

    // 0x140b9df98: or rcx, rbx
    rcx = v12003;

    // 0x140b9dfa5: mov rsi, qword ptr [rbp - 0x168]
    rsi = v7038;

    // 0x140b9dfac: imul rdx, rsi
    rdx = t239;

    // 0x140b9dfb0: mov rdi, qword ptr [rbp - 0x78]
    rdi = v10663;

    // 0x140b9dfb4: sub rsi, rdi
    rsi = v12139;

    // 0x140b9dfbb: sub rdx, rdi
    rdx = v12141;

    // 0x140b9dfbe: sub rdx, rcx
    rdx = v12159;

    // 0x140b9dfc5: add rdx, rcx
    rdx = v12155;

    // 0x140b9dfc8: add rdi, rdx
    rdi = v12179;

    // 0x140b9dfcb: sub rsi, rdx
    rsi = v12147;

    // 0x140b9dfce: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10563;

    // 0x140b9dfd6: add rdi, rcx
    rdi = v12205;

    // 0x140b9dfd9: add rdx, rcx
    rdx = v12205;

    // 0x140b9dfdc: sub rsi, rcx
    rsi = v12195;

    // 0x140b9dfe2: mov r9, qword ptr [rbp - 8]
    r9 = v10237;

    // 0x140b9dfea: add rdi, rdx
    rdi = v12243;

    // 0x140b9dfed: sub rsi, rdx
    rsi = v12225;

    // 0x140b9dff4: add rsi, rdi
    rsi = v12247;

    // 0x140b9dfff: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10891;

    // 0x140b9e003: add rcx, qword ptr [rbp - 0x18]
    rcx = t240;

    // 0x140b9e007: mov rdx, qword ptr [rbp - 0x40]
    rdx = v10924;

    // 0x140b9e00b: sub rcx, rdx
    rcx = v12288;

    // 0x140b9e00e: mov rsi, qword ptr [rbp - 0x80]
    rsi = v11122;

    // 0x140b9e012: sub rcx, rsi
    rcx = v12298;

    // 0x140b9e015: mov rdi, rcx
    rdi = v12308;

    // 0x140b9e022: add rcx, rdi
    rcx = t241;

    // 0x140b9e025: add rdx, qword ptr [rbp - 0x58]
    rdx = v10855;

    // 0x140b9e029: add rdx, rsi
    rdx = v12306;

    // 0x140b9e02c: mov rsi, rdx
    rsi = v12336;

    // 0x140b9e039: add rdx, rsi
    rdx = v12346;

    // 0x140b9e040: add rdx, rcx
    rdx = v12348;

    // 0x140b9e05d: mov rcx, qword ptr [rbp - 0x70]
    rcx = v10872;

    // 0x140b9e061: add rcx, qword ptr [rbp - 0x128]
    rcx = t242;

    // 0x140b9e070: mov rsi, qword ptr [rbp - 0x20]
    rsi = v11155;

    // 0x140b9e074: sub r15, rsi
    r15 = v11137;

    // 0x140b9e081: add rcx, r15
    rcx = v12423;

    // 0x140b9e088: sub r15, rcx
    r15 = v12415;

    // 0x140b9e095: add rdx, r15
    rdx = v12445;

    // 0x140b9e09c: add rax, qword ptr [rbp - 0xe8]
    rax = v6947;

    // 0x140b9e0a3: add rax, qword ptr [rbp - 0x28]
    rax = v12459;

    // 0x140b9e0a7: add rax, qword ptr [rbp - 0x60]
    rax = v12467;

    // 0x140b9e0ab: add rax, qword ptr [rbp - 0x48]
    rax = v12475;

    // 0x140b9e0af: add rax, rsi
    rax = v12483;

    // 0x140b9e0b2: add rax, rcx
    rax = v12491;

    // 0x140b9e0b5: add rax, rdx
    rax = v12499;

    // 0x140b9e0c5: add rcx, qword ptr [rbp - 0x68]
    rcx = t243;

    // 0x140b9e0d0: pop rbp
    rbp = v6708;

    // 0x1403f08b2: mov rsp, r12
    rsp = v11930;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10794;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11218;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11298;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11585;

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
    rax = v11785;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11818;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11853;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11884;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v11915;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11982;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12103;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12267;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v12615;

    // 0x1401b0888: mov rdi, rcx
    rdi = v12559;

    // 0x1401b0895: mov rdx, rcx
    rdx = v12559;

    // 0x1401b089c: mov rbx, rdx
    rbx = v12689;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v12689;

    // 0x1401b08ad: xor rbx, rdx
    rbx = v12711;

    // 0x1401b08b4: xor rbx, rdi
    rbx = v12725;

    // 0x1401b08cf: xor rcx, rdi
    rcx = v12742;

    // 0x1401b08d2: xor rcx, rax
    rcx = v12744;

    // 0x1401b08ed: xor r8, rax
    r8 = v12764;

    // 0x1401b08fa: imul rax, rbx
    rax = 0x0;

    // 0x1401b0905: sub r9, rax
    r9 = v12779;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t244;
    *(uint8_t*)0x7fff001fee4e = t245;
    *(uint8_t*)0x7fff001fee4d = t246;
    *(uint8_t*)0x7fff001fee4c = t247;
    *(uint8_t*)0x7fff001fee4b = t248;
    *(uint8_t*)0x7fff001fee4a = t249;
    *(uint8_t*)0x7fff001fee49 = t250;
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
    *(uint8_t*)0x7fff001fee77 = t251;
    *(uint8_t*)0x7fff001fee76 = t252;
    *(uint8_t*)0x7fff001fee75 = t253;
    *(uint8_t*)0x7fff001fee74 = t254;
    *(uint8_t*)0x7fff001fee73 = t255;
    *(uint8_t*)0x7fff001fee72 = t256;
    *(uint8_t*)0x7fff001fee71 = t257;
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
    *(uint8_t*)0x7fff001fee97 = t258;
    *(uint8_t*)0x7fff001fee96 = t259;
    *(uint8_t*)0x7fff001fee95 = t260;
    *(uint8_t*)0x7fff001fee94 = t261;
    *(uint8_t*)0x7fff001fee93 = t262;
    *(uint8_t*)0x7fff001fee92 = t263;
    *(uint8_t*)0x7fff001fee91 = t264;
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
    *(uint8_t*)0x7fff001feecf = t265;
    *(uint8_t*)0x7fff001feece = t266;
    *(uint8_t*)0x7fff001feecd = t267;
    *(uint8_t*)0x7fff001feecc = t268;
    *(uint8_t*)0x7fff001feecb = t269;
    *(uint8_t*)0x7fff001feeca = t270;
    *(uint8_t*)0x7fff001feec9 = t271;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t272;
    *(uint8_t*)0x7fff001fee26 = t273;
    *(uint8_t*)0x7fff001fee25 = t274;
    *(uint8_t*)0x7fff001fee24 = t275;
    *(uint8_t*)0x7fff001fee23 = t276;
    *(uint8_t*)0x7fff001fee22 = t277;
    *(uint8_t*)0x7fff001fee21 = t278;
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
    *(uint8_t*)0x7fff001fef2f = t279;
    *(uint8_t*)0x7fff001fef2e = t280;
    *(uint8_t*)0x7fff001fef2d = t281;
    *(uint8_t*)0x7fff001fef2c = t282;
    *(uint8_t*)0x7fff001fef2b = t283;
    *(uint8_t*)0x7fff001fef2a = t284;
    *(uint8_t*)0x7fff001fef29 = t285;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t286;
    *(uint8_t*)0x7fff001fef3e = t287;
    *(uint8_t*)0x7fff001fef3d = t288;
    *(uint8_t*)0x7fff001fef3c = t289;
    *(uint8_t*)0x7fff001fef3b = t290;
    *(uint8_t*)0x7fff001fef3a = t291;
    *(uint8_t*)0x7fff001fef39 = t292;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t293;
    *(uint8_t*)0x7fff001fef46 = t294;
    *(uint8_t*)0x7fff001fef45 = t295;
    *(uint8_t*)0x7fff001fef44 = t296;
    *(uint8_t*)0x7fff001fef43 = t297;
    *(uint8_t*)0x7fff001fef42 = t298;
    *(uint8_t*)0x7fff001fef41 = t299;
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
    *(uint8_t*)0x7fff001fef67 = t300;
    *(uint8_t*)0x7fff001fef66 = t301;
    *(uint8_t*)0x7fff001fef65 = t302;
    *(uint8_t*)0x7fff001fef64 = t303;
    *(uint8_t*)0x7fff001fef63 = t304;
    *(uint8_t*)0x7fff001fef62 = t305;
    *(uint8_t*)0x7fff001fef61 = t306;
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
    *(uint8_t*)0x7fff001fef97 = t307;
    *(uint8_t*)0x7fff001fef96 = t308;
    *(uint8_t*)0x7fff001fef95 = t309;
    *(uint8_t*)0x7fff001fef94 = t310;
    *(uint8_t*)0x7fff001fef93 = t311;
    *(uint8_t*)0x7fff001fef92 = t312;
    *(uint8_t*)0x7fff001fef91 = t313;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t314;
    *(uint8_t*)0x7fff001fef9e = t315;
    *(uint8_t*)0x7fff001fef9d = t316;
    *(uint8_t*)0x7fff001fef9c = t317;
    *(uint8_t*)0x7fff001fef9b = t318;
    *(uint8_t*)0x7fff001fef9a = t319;
    *(uint8_t*)0x7fff001fef99 = t320;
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
    *(uint8_t*)0x7fff001fefb7 = t321;
    *(uint8_t*)0x7fff001fefb6 = t322;
    *(uint8_t*)0x7fff001fefb5 = t323;
    *(uint8_t*)0x7fff001fefb4 = t324;
    *(uint8_t*)0x7fff001fefb3 = t325;
    *(uint8_t*)0x7fff001fefb2 = t326;
    *(uint8_t*)0x7fff001fefb1 = t327;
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

    // 0x1403a7907: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140247e62: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140247e73: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1417088b0: push rbp
    *(uint8_t*)0x7fff001fee37 = t300;
    *(uint8_t*)0x7fff001fee36 = t301;
    *(uint8_t*)0x7fff001fee35 = t302;
    *(uint8_t*)0x7fff001fee34 = t303;
    *(uint8_t*)0x7fff001fee33 = t304;
    *(uint8_t*)0x7fff001fee32 = t305;
    *(uint8_t*)0x7fff001fee31 = t306;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1417088c3: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t328;
    *(uint8_t*)0x7fff001fedfe = t329;
    *(uint8_t*)0x7fff001fedfd = t330;
    *(uint8_t*)0x7fff001fedfc = t331;
    *(uint8_t*)0x7fff001fedfb = t332;
    *(uint8_t*)0x7fff001fedfa = t333;
    *(uint8_t*)0x7fff001fedf9 = t334;
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x141708902: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xa41c0a35462a62bb;

    // 0x141708908: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2861;

    // 0x141708918: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xa41c0a35462a62bc;

    // 0x141708921: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2891;

    // 0x141708939: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xfeef9766392b4458;

    // 0x14170893f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2925;

    // 0x14170894d: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xfeef9766392b4457;

    // 0x141708963: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t335;
    *(uint8_t*)0x7fff001fee26 = t336;
    *(uint8_t*)0x7fff001fee25 = t337;
    *(uint8_t*)0x7fff001fee24 = t338;
    *(uint8_t*)0x7fff001fee23 = t339;
    *(uint8_t*)0x7fff001fee22 = t340;
    *(uint8_t*)0x7fff001fee21 = t341;
    *(uint64_t*)0x7fff001fee20 = v2967;

    // 0x141708974: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x141708988: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3010;

    // 0x14170899b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x5c482e38a3070c0a;

    // 0x1417089a1: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3046;

    // 0x141708a0d: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v2906;

    // 0x141708a59: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3157;

    // 0x141708a75: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141708a7b: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3330;

    // 0x141708a90: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141708aa7: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141708aeb: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x141708b28: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3524;

    // 0x141708c27: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t342;
    *(uint8_t*)0x7fff001fed5e = t343;
    *(uint8_t*)0x7fff001fed5d = t344;
    *(uint8_t*)0x7fff001fed5c = t345;
    *(uint8_t*)0x7fff001fed5b = t346;
    *(uint8_t*)0x7fff001fed5a = t347;
    *(uint8_t*)0x7fff001fed59 = t348;
    *(uint64_t*)0x7fff001fed58 = v3676;

    // 0x141708c53: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t349;
    *(uint8_t*)0x7fff001fed56 = t350;
    *(uint8_t*)0x7fff001fed55 = t351;
    *(uint8_t*)0x7fff001fed54 = t352;
    *(uint8_t*)0x7fff001fed53 = t353;
    *(uint8_t*)0x7fff001fed52 = t354;
    *(uint8_t*)0x7fff001fed51 = t355;
    *(uint64_t*)0x7fff001fed50 = v3787;

    // 0x141708cb6: cmp r13, rcx
    *(bytes<0>*)<sym> = t356;

    // 0x141708cc6: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3992;

    // 0x141708cd1: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4010;

    // 0x141708cdb: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4023;

    // 0x141708ce4: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v4048;

    // 0x141708d01: mov qword ptr [rbp - 0x110], r10
    *(uint64_t*)0x7fff001fed20 = v4103;

    // 0x141708d2f: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v4139;

    // 0x141708d39: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4154;

    // 0x141708d41: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t357;
    *(uint8_t*)0x7fff001fed66 = t358;
    *(uint8_t*)0x7fff001fed65 = t359;
    *(uint8_t*)0x7fff001fed64 = t360;
    *(uint8_t*)0x7fff001fed63 = t361;
    *(uint8_t*)0x7fff001fed62 = t362;
    *(uint8_t*)0x7fff001fed61 = t363;
    *(uint64_t*)0x7fff001fed60 = v4167;

    // 0x141708d53: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t364;
    *(uint8_t*)0x7fff001fee2e = t365;
    *(uint8_t*)0x7fff001fee2d = t366;
    *(uint8_t*)0x7fff001fee2c = t367;
    *(uint8_t*)0x7fff001fee2b = t368;
    *(uint8_t*)0x7fff001fee2a = t369;
    *(uint8_t*)0x7fff001fee29 = t370;
    *(uint64_t*)0x7fff001fee28 = v4182;

    // 0x141708d65: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v4197;

    // 0x141708d73: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t371;
    *(uint8_t*)0x7fff001fed36 = t372;
    *(uint8_t*)0x7fff001fed35 = t373;
    *(uint8_t*)0x7fff001fed34 = t374;
    *(uint8_t*)0x7fff001fed33 = t375;
    *(uint8_t*)0x7fff001fed32 = t376;
    *(uint8_t*)0x7fff001fed31 = t377;
    *(uint64_t*)0x7fff001fed30 = v4210;

    // 0x141708d81: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t378;
    *(uint8_t*)0x7fff001fed3e = t379;
    *(uint8_t*)0x7fff001fed3d = t380;
    *(uint8_t*)0x7fff001fed3c = t381;
    *(uint8_t*)0x7fff001fed3b = t382;
    *(uint8_t*)0x7fff001fed3a = t383;
    *(uint8_t*)0x7fff001fed39 = t384;
    *(uint64_t*)0x7fff001fed38 = v4223;

    // 0x141708d9d: mov qword ptr [rax + rdi], rdx
    *(uint64_t*)0x7fff001fed90 = v4238;

    // 0x141708e43: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4409;

    // 0x141708ea6: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v4524;

    // 0x141709000: cmp r13, rcx
    *(bytes<0>*)<sym> = t385;

    // 0x14170900c: and esi, r8d
    *(bytes<0>*)<sym> = t386;

    // 0x14170900f: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t387;
    *(uint8_t*)0x7fff001fee06 = t388;
    *(uint8_t*)0x7fff001fee05 = t389;
    *(uint8_t*)0x7fff001fee04 = t390;
    *(uint8_t*)0x7fff001fee03 = t391;
    *(uint8_t*)0x7fff001fee02 = t392;
    *(uint8_t*)0x7fff001fee01 = t393;
    *(uint64_t*)0x7fff001fee00 = v4945;

    // 0x1417090a4: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v5116;

    // 0x1417090c2: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v5154;

    // 0x1417090d6: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5180;

    // 0x14170911e: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v5263;

    // 0x141709130: mov qword ptr [r9 + rcx], r15
    *(uint64_t*)0x7fff001fed90 = v4601;

    // 0x141709159: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5336;

    // 0x14170920f: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v5555;

    // 0x14170921e: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v5584;

    // 0x14170926f: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t394;
    *(uint8_t*)0x7fff001fee16 = t395;
    *(uint8_t*)0x7fff001fee15 = t396;
    *(uint8_t*)0x7fff001fee14 = t397;
    *(uint8_t*)0x7fff001fee13 = t398;
    *(uint8_t*)0x7fff001fee12 = t399;
    *(uint8_t*)0x7fff001fee11 = t400;
    *(uint64_t*)0x7fff001fee10 = v5681;

    // 0x1417092ce: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t401;
    *(uint8_t*)0x7fff001fee1e = t402;
    *(uint8_t*)0x7fff001fee1d = t403;
    *(uint8_t*)0x7fff001fee1c = t404;
    *(uint8_t*)0x7fff001fee1b = t405;
    *(uint8_t*)0x7fff001fee1a = t406;
    *(uint8_t*)0x7fff001fee19 = t407;
    *(uint64_t*)0x7fff001fee18 = v5801;

    // 0x141709319: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t408;
    *(uint8_t*)0x7fff001fee2e = t409;
    *(uint8_t*)0x7fff001fee2d = t410;
    *(uint8_t*)0x7fff001fee2c = t411;
    *(uint8_t*)0x7fff001fee2b = t412;
    *(uint8_t*)0x7fff001fee2a = t413;
    *(uint8_t*)0x7fff001fee29 = t414;
    *(uint64_t*)0x7fff001fee28 = v5885;

    // 0x141709328: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t415;
    *(uint8_t*)0x7fff001fedde = t416;
    *(uint8_t*)0x7fff001feddd = t417;
    *(uint8_t*)0x7fff001feddc = t418;
    *(uint8_t*)0x7fff001feddb = t419;
    *(uint8_t*)0x7fff001fedda = t420;
    *(uint8_t*)0x7fff001fedd9 = t421;
    *(uint64_t*)0x7fff001fedd8 = v5908;

    // 0x141709336: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5927;

    // 0x141709387: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v5981;

    // 0x1417093ad: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v6036;

    // 0x1417093eb: mov qword ptr [r15], r8
    *(uint8_t*)0x7fff001fee47 = t422;
    *(uint8_t*)0x7fff001fee46 = t423;
    *(uint8_t*)0x7fff001fee45 = t424;
    *(uint8_t*)0x7fff001fee44 = t425;
    *(uint8_t*)0x7fff001fee43 = t426;
    *(uint8_t*)0x7fff001fee42 = t427;
    *(uint8_t*)0x7fff001fee41 = t428;
    *(uint64_t*)0x7fff001fee40 = v6136;

    // 0x1417093ee: mov qword ptr [r15 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t429;
    *(uint8_t*)0x7fff001fee4e = t430;
    *(uint8_t*)0x7fff001fee4d = t431;
    *(uint8_t*)0x7fff001fee4c = t432;
    *(uint8_t*)0x7fff001fee4b = t433;
    *(uint8_t*)0x7fff001fee4a = t434;
    *(uint8_t*)0x7fff001fee49 = t435;
    *(uint64_t*)0x7fff001fee48 = v6126;

    // 0x141709429: mov qword ptr [r15 + 0x88], r14
    *(uint8_t*)0x7fff001feecf = t436;
    *(uint8_t*)0x7fff001feece = t437;
    *(uint8_t*)0x7fff001feecd = t438;
    *(uint8_t*)0x7fff001feecc = t439;
    *(uint8_t*)0x7fff001feecb = t440;
    *(uint8_t*)0x7fff001feeca = t441;
    *(uint8_t*)0x7fff001feec9 = t442;
    *(uint64_t*)0x7fff001feec8 = v6232;

    // 0x141709454: mov qword ptr [r15 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v6267;

    // 0x141709462: mov qword ptr [r15 + 0x128], rdx
    *(uint64_t*)0x7fff001fef68 = v6282;

    // 0x1417094aa: mov qword ptr [r15 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t443;
    *(uint8_t*)0x7fff001fefb6 = t444;
    *(uint8_t*)0x7fff001fefb5 = t445;
    *(uint8_t*)0x7fff001fefb4 = t446;
    *(uint8_t*)0x7fff001fefb3 = t447;
    *(uint8_t*)0x7fff001fefb2 = t448;
    *(uint8_t*)0x7fff001fefb1 = t449;
    *(uint64_t*)0x7fff001fefb0 = v6373;

    // 0x14170951f: mov qword ptr [r15 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6508;

    // 0x141709537: mov qword ptr [r15 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t450;
    *(uint8_t*)0x7fff001fefe6 = t451;
    *(uint8_t*)0x7fff001fefe5 = t452;
    *(uint8_t*)0x7fff001fefe4 = t453;
    *(uint8_t*)0x7fff001fefe3 = t454;
    *(uint8_t*)0x7fff001fefe2 = t455;
    *(uint8_t*)0x7fff001fefe1 = t456;
    *(uint64_t*)0x7fff001fefe0 = v6537;

    // 0x140b9cd4a: push rbp
    *(uint8_t*)0x7fff001fee37 = t457;
    *(uint8_t*)0x7fff001fee36 = t458;
    *(uint8_t*)0x7fff001fee35 = t459;
    *(uint8_t*)0x7fff001fee34 = t460;
    *(uint8_t*)0x7fff001fee33 = t461;
    *(uint8_t*)0x7fff001fee32 = t462;
    *(uint8_t*)0x7fff001fee31 = t463;
    *(uint64_t*)0x7fff001fee30 = v6708;

    // 0x140b9cd59: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t464;
    *(uint8_t*)0x7fff001fee0e = t465;
    *(uint8_t*)0x7fff001fee0d = t466;
    *(uint8_t*)0x7fff001fee0c = t467;
    *(uint8_t*)0x7fff001fee0b = t468;
    *(uint8_t*)0x7fff001fee0a = t469;
    *(uint8_t*)0x7fff001fee09 = t470;
    *(uint64_t*)0x7fff001fee08 = v6735;

    // 0x140b9cd62: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t471;
    *(uint8_t*)0x7fff001fedbe = t472;
    *(uint8_t*)0x7fff001fedbd = t473;
    *(uint8_t*)0x7fff001fedbc = t474;
    *(uint8_t*)0x7fff001fedbb = t475;
    *(uint8_t*)0x7fff001fedba = t476;
    *(uint8_t*)0x7fff001fedb9 = t477;
    *(uint64_t*)0x7fff001fedb8 = v6748;

    // 0x140b9cd6b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t478;
    *(uint8_t*)0x7fff001fedae = t479;
    *(uint8_t*)0x7fff001fedad = t480;
    *(uint8_t*)0x7fff001fedac = t481;
    *(uint8_t*)0x7fff001fedab = t482;
    *(uint8_t*)0x7fff001fedaa = t483;
    *(uint8_t*)0x7fff001feda9 = t484;
    *(uint64_t*)0x7fff001feda8 = v6761;

    // 0x140b9cd99: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfe9c743d9589d371;

    // 0x140b9cdac: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfe9c743d9589d372;

    // 0x140b9cdb3: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v6818;

    // 0x140b9ce09: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v6908;

    // 0x140b9ce18: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t485;
    *(uint8_t*)0x7fff001fed7e = t486;
    *(uint8_t*)0x7fff001fed7d = t487;
    *(uint8_t*)0x7fff001fed7c = t488;
    *(uint8_t*)0x7fff001fed7b = t489;
    *(uint8_t*)0x7fff001fed7a = t490;
    *(uint8_t*)0x7fff001fed79 = t491;
    *(uint64_t*)0x7fff001fed78 = v6921;

    // 0x140b9ce27: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v6934;

    // 0x140b9ce36: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v6947;

    // 0x140b9ce45: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6960;

    // 0x140b9ce54: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t492;
    *(uint8_t*)0x7fff001fecfe = t493;
    *(uint8_t*)0x7fff001fecfd = t494;
    *(uint8_t*)0x7fff001fecfc = t495;
    *(uint8_t*)0x7fff001fecfb = t496;
    *(uint8_t*)0x7fff001fecfa = t497;
    *(uint8_t*)0x7fff001fecf9 = t498;
    *(uint64_t*)0x7fff001fecf8 = v6973;

    // 0x140b9ce63: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t499;
    *(uint8_t*)0x7fff001fecf6 = t500;
    *(uint8_t*)0x7fff001fecf5 = t501;
    *(uint8_t*)0x7fff001fecf4 = t502;
    *(uint8_t*)0x7fff001fecf3 = t503;
    *(uint8_t*)0x7fff001fecf2 = t504;
    *(uint8_t*)0x7fff001fecf1 = t505;
    *(uint64_t*)0x7fff001fecf0 = v6986;

    // 0x140b9ce72: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6999;

    // 0x140b9ce81: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t506;
    *(uint8_t*)0x7fff001fecde = t507;
    *(uint8_t*)0x7fff001fecdd = t508;
    *(uint8_t*)0x7fff001fecdc = t509;
    *(uint8_t*)0x7fff001fecdb = t510;
    *(uint8_t*)0x7fff001fecda = t511;
    *(uint8_t*)0x7fff001fecd9 = t512;
    *(uint64_t*)0x7fff001fecd8 = v7012;

    // 0x140b9ce90: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t513;
    *(uint8_t*)0x7fff001fecd6 = t514;
    *(uint8_t*)0x7fff001fecd5 = t515;
    *(uint8_t*)0x7fff001fecd4 = t516;
    *(uint8_t*)0x7fff001fecd3 = t517;
    *(uint8_t*)0x7fff001fecd2 = t518;
    *(uint8_t*)0x7fff001fecd1 = t519;
    *(uint64_t*)0x7fff001fecd0 = v7025;

    // 0x140b9ce9f: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t520;
    *(uint8_t*)0x7fff001fecce = t521;
    *(uint8_t*)0x7fff001feccd = t522;
    *(uint8_t*)0x7fff001feccc = t523;
    *(uint8_t*)0x7fff001feccb = t524;
    *(uint8_t*)0x7fff001fecca = t525;
    *(uint8_t*)0x7fff001fecc9 = t526;
    *(uint64_t*)0x7fff001fecc8 = v7038;

    // 0x140b9ceb0: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x5bf = 0x0;
    *(uint8_t*)0x5be = 0x0;
    *(uint8_t*)0x5bd = 0x0;
    *(uint8_t*)0x5bc = 0x0;
    *(uint8_t*)0x5bb = 0x0;
    *(uint8_t*)0x5ba = 0x0;
    *(uint8_t*)0x5b9 = 0x0;
    *(uint64_t*)0x5b8 = v6900;

    // 0x140b9cec3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x80d6f0c128b8664d;

    // 0x140b9cec9: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v7083;

    // 0x140b9cedc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x80d6f0c128b8664e;

    // 0x140b9cee5: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7113;

    // 0x140b9cef9: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x23;
    *(uint8_t*)0x7fff001fed8e = 0x69;
    *(uint8_t*)0x7fff001fed8d = 0x81;
    *(uint8_t*)0x7fff001fed8c = 0xd5;
    *(uint8_t*)0x7fff001fed8b = 0x41;
    *(uint8_t*)0x7fff001fed8a = 0xe5;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v7073;

    // 0x140b9cf03: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t527;
    *(uint8_t*)0x7fff001fed56 = t528;
    *(uint8_t*)0x7fff001fed55 = t529;
    *(uint8_t*)0x7fff001fed54 = t530;
    *(uint8_t*)0x7fff001fed53 = t531;
    *(uint8_t*)0x7fff001fed52 = t532;
    *(uint8_t*)0x7fff001fed51 = t533;
    *(uint64_t*)0x7fff001fed50 = v6879;

    // 0x140b9cf2d: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v7193;

    // 0x140b9cf61: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v6698;

    // 0x140b9cff5: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7285;

    // 0x140b9d01e: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v7396;

    // 0x140b9d078: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b9d0c1: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t534;
    *(uint8_t*)0x7fff001fee26 = t535;
    *(uint8_t*)0x7fff001fee25 = t536;
    *(uint8_t*)0x7fff001fee24 = t537;
    *(uint8_t*)0x7fff001fee23 = t538;
    *(uint8_t*)0x7fff001fee22 = t539;
    *(uint8_t*)0x7fff001fee21 = t540;
    *(uint64_t*)0x7fff001fee20 = v7665;

    // 0x140b9d114: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v7631;

    // 0x140b9d128: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t541;
    *(uint8_t*)0x7fff001fedc6 = t542;
    *(uint8_t*)0x7fff001fedc5 = t543;
    *(uint8_t*)0x7fff001fedc4 = t544;
    *(uint8_t*)0x7fff001fedc3 = t545;
    *(uint8_t*)0x7fff001fedc2 = t546;
    *(uint8_t*)0x7fff001fedc1 = t547;
    *(uint64_t*)0x7fff001fedc0 = v7804;

    // 0x140b9d169: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa4a646d1dfbc3ea1;

    // 0x140b9d16f: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7882;

    // 0x140b9d182: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa4a646d1dfbc3ea2;

    // 0x140b9d18b: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v7912;

    // 0x140b9d205: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v8064;

    // 0x140b9d2d1: cmp r12, r13
    *(bytes<0>*)<sym> = v8140;

    // 0x140b9d2d8: cmp rcx, r13
    *(bytes<0>*)<sym> = v8171;

    // 0x140b9d2f4: cmp r11, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b9d2fd: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b9d30f: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0xad;
    *(uint8_t*)0x7fff001fed16 = 0x13;
    *(uint8_t*)0x7fff001fed15 = 0x7;
    *(uint8_t*)0x7fff001fed14 = 0x36;
    *(uint8_t*)0x7fff001fed13 = 0x68;
    *(uint8_t*)0x7fff001fed12 = 0x5f;
    *(uint8_t*)0x7fff001fed11 = 0xeb;
    *(uint64_t*)0x7fff001fed10 = v8423;

    // 0x140b9d39e: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v8578;

    // 0x140b9d404: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0xd6;
    *(uint8_t*)0x7fff001fed0e = 0x2f;
    *(uint8_t*)0x7fff001fed0d = 0xf5;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x1e;
    *(uint8_t*)0x7fff001fed0a = 0xc;
    *(uint8_t*)0x7fff001fed09 = 0xc2;
    *(uint64_t*)0x7fff001fed08 = v8710;

    // 0x140b9d42d: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v8761;

    // 0x140b9d476: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v8848;

    // 0x140b9d4c2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x642c775bf8116f36;

    // 0x140b9d4c9: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8959;

    // 0x140b9d504: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9018;

    // 0x140b9d54d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9108;

    // 0x140b9d577: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v9163;

    // 0x140b9d5bc: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9250;

    // 0x140b9d608: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9339;

    // 0x140b9d622: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9370;

    // 0x140b9d658: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v9441;

    // 0x140b9d784: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v9785;

    // 0x140b9d7cd: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t548;
    *(uint8_t*)0x7fff001fede6 = t549;
    *(uint8_t*)0x7fff001fede5 = t550;
    *(uint8_t*)0x7fff001fede4 = t551;
    *(uint8_t*)0x7fff001fede3 = t552;
    *(uint8_t*)0x7fff001fede2 = t553;
    *(uint8_t*)0x7fff001fede1 = t554;
    *(uint64_t*)0x7fff001fede0 = v9880;

    // 0x140b9d8d4: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9867;

    // 0x140b9d903: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v10237;

    // 0x140b9d961: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0xd7;
    *(uint8_t*)0x7fff001fee1e = 0x3c;
    *(uint8_t*)0x7fff001fee1d = 0x96;
    *(uint8_t*)0x7fff001fee1c = 0x18;
    *(uint8_t*)0x7fff001fee1b = 0x15;
    *(uint8_t*)0x7fff001fee1a = 0x19;
    *(uint8_t*)0x7fff001fee19 = 0xdf;
    *(uint64_t*)0x7fff001fee18 = v10336;

    // 0x140b9d99f: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t555;
    *(uint8_t*)0x7fff001fedce = t556;
    *(uint8_t*)0x7fff001fedcd = t557;
    *(uint8_t*)0x7fff001fedcc = t558;
    *(uint8_t*)0x7fff001fedcb = t559;
    *(uint8_t*)0x7fff001fedca = t560;
    *(uint8_t*)0x7fff001fedc9 = t561;
    *(uint64_t*)0x7fff001fedc8 = v10430;

    // 0x140b9da15: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10563;

    // 0x140b9da42: cmp rdx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b9da4c: cmp r11, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b9da61: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10663;

    // 0x140b9da7b: mov qword ptr [rsi + r10], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v10688;

    // 0x140b9dabe: mov qword ptr [r8], rbx
    *(uint8_t*)0x7fff001fee47 = t555;
    *(uint8_t*)0x7fff001fee46 = t556;
    *(uint8_t*)0x7fff001fee45 = t557;
    *(uint8_t*)0x7fff001fee44 = t558;
    *(uint8_t*)0x7fff001fee43 = t559;
    *(uint8_t*)0x7fff001fee42 = t560;
    *(uint8_t*)0x7fff001fee41 = t561;
    *(uint64_t*)0x7fff001fee40 = v10430;

    // 0x140b9dac1: mov qword ptr [r8 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v10794;

    // 0x140b9dae9: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10855;

    // 0x140b9dafa: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t562;
    *(uint8_t*)0x7fff001fedc6 = t563;
    *(uint8_t*)0x7fff001fedc5 = t564;
    *(uint8_t*)0x7fff001fedc4 = t565;
    *(uint8_t*)0x7fff001fedc3 = t566;
    *(uint8_t*)0x7fff001fedc2 = t567;
    *(uint8_t*)0x7fff001fedc1 = t568;
    *(uint64_t*)0x7fff001fedc0 = v10872;

    // 0x140b9db11: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t569;
    *(uint8_t*)0x7fff001fedfe = t570;
    *(uint8_t*)0x7fff001fedfd = t571;
    *(uint8_t*)0x7fff001fedfc = t572;
    *(uint8_t*)0x7fff001fedfb = t573;
    *(uint8_t*)0x7fff001fedfa = t574;
    *(uint8_t*)0x7fff001fedf9 = t575;
    *(uint64_t*)0x7fff001fedf8 = v10891;

    // 0x140b9db20: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10924;

    // 0x140b9db48: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10957;

    // 0x140b9db60: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10990;

    // 0x140b9db7b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11023;

    // 0x140b9dbc5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11122;

    // 0x140b9dbdd: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11155;

    // 0x140b9dbe7: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v10792;

    // 0x140b9dc14: mov qword ptr [r8 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t576;
    *(uint8_t*)0x7fff001fee76 = t577;
    *(uint8_t*)0x7fff001fee75 = t578;
    *(uint8_t*)0x7fff001fee74 = t579;
    *(uint8_t*)0x7fff001fee73 = t580;
    *(uint8_t*)0x7fff001fee72 = t581;
    *(uint8_t*)0x7fff001fee71 = t582;
    *(uint64_t*)0x7fff001fee70 = v11218;

    // 0x140b9dc2a: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11241;

    // 0x140b9dc64: mov qword ptr [r8 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v11298;

    // 0x140b9dd6a: mov qword ptr [rcx + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t583;
    *(uint8_t*)0x7fff001feece = t584;
    *(uint8_t*)0x7fff001feecd = t585;
    *(uint8_t*)0x7fff001feecc = t586;
    *(uint8_t*)0x7fff001feecb = t587;
    *(uint8_t*)0x7fff001feeca = t588;
    *(uint8_t*)0x7fff001feec9 = t589;
    *(uint64_t*)0x7fff001feec8 = v11585;

    // 0x140b9dd7f: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11608;

    // 0x140b9ddd1: mov qword ptr [rcx + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v11692;

    // 0x140b9de1b: mov qword ptr [rcx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11785;

    // 0x140b9de41: mov qword ptr [rcx + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t590;
    *(uint8_t*)0x7fff001fef3e = t591;
    *(uint8_t*)0x7fff001fef3d = t592;
    *(uint8_t*)0x7fff001fef3c = t593;
    *(uint8_t*)0x7fff001fef3b = t594;
    *(uint8_t*)0x7fff001fef3a = t595;
    *(uint8_t*)0x7fff001fef39 = t596;
    *(uint64_t*)0x7fff001fef38 = v11818;

    // 0x140b9de6b: mov qword ptr [rcx + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t597;
    *(uint8_t*)0x7fff001fef46 = t598;
    *(uint8_t*)0x7fff001fef45 = t599;
    *(uint8_t*)0x7fff001fef44 = t600;
    *(uint8_t*)0x7fff001fef43 = t601;
    *(uint8_t*)0x7fff001fef42 = t602;
    *(uint8_t*)0x7fff001fef41 = t603;
    *(uint64_t*)0x7fff001fef40 = v11853;

    // 0x140b9de95: mov qword ptr [rcx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t604;
    *(uint8_t*)0x7fff001fef66 = t605;
    *(uint8_t*)0x7fff001fef65 = t606;
    *(uint8_t*)0x7fff001fef64 = t607;
    *(uint8_t*)0x7fff001fef63 = t608;
    *(uint8_t*)0x7fff001fef62 = t609;
    *(uint8_t*)0x7fff001fef61 = t610;
    *(uint64_t*)0x7fff001fef60 = v11884;

    // 0x140b9debf: mov qword ptr [rcx + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v11915;

    // 0x140b9df05: mov qword ptr [rcx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t611;
    *(uint8_t*)0x7fff001fef96 = t612;
    *(uint8_t*)0x7fff001fef95 = t613;
    *(uint8_t*)0x7fff001fef94 = t614;
    *(uint8_t*)0x7fff001fef93 = t615;
    *(uint8_t*)0x7fff001fef92 = t616;
    *(uint8_t*)0x7fff001fef91 = t617;
    *(uint64_t*)0x7fff001fef90 = v11982;

    // 0x140b9df7b: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t618;
    *(uint8_t*)0x7fff001fef9e = t619;
    *(uint8_t*)0x7fff001fef9d = t620;
    *(uint8_t*)0x7fff001fef9c = t621;
    *(uint8_t*)0x7fff001fef9b = t622;
    *(uint8_t*)0x7fff001fef9a = t623;
    *(uint8_t*)0x7fff001fef99 = t624;
    *(uint64_t*)0x7fff001fef98 = v12103;

    // 0x140b9dff7: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12267;

    // 0x140b9e043: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xdc;
    *(uint8_t*)0x7fff001fefde = 0xe;
    *(uint8_t*)0x7fff001fefdd = 0x88;
    *(uint8_t*)0x7fff001fefdc = 0xbf;
    *(uint8_t*)0x7fff001fefdb = 0x4e;
    *(uint8_t*)0x7fff001fefda = 0x8c;
    *(uint8_t*)0x7fff001fefd9 = 0x21;
    *(uint64_t*)0x7fff001fefd8 = v12360;

    // 0x140b9e055: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v12379;

    // 0x140b9e068: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t625;
    *(uint8_t*)0x7fff001fefee = t626;
    *(uint8_t*)0x7fff001fefed = t627;
    *(uint8_t*)0x7fff001fefec = t628;
    *(uint8_t*)0x7fff001fefeb = t629;
    *(uint8_t*)0x7fff001fefea = t630;
    *(uint8_t*)0x7fff001fefe9 = t631;
    *(uint64_t*)0x7fff001fefe8 = v12394;

    // 0x1403f08b5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x8;
    *(uint64_t*)0x7fff001fee38 = 0x1403f08ba;

    // 0x1403f08c2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x8;
    *(uint64_t*)0x7fff001feff8 = 0x1403f08c6;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t632;
    *(uint8_t*)0x7fff001feff6 = t633;
    *(uint8_t*)0x7fff001feff5 = t634;
    *(uint8_t*)0x7fff001feff4 = t635;
    *(uint8_t*)0x7fff001feff3 = t636;
    *(uint8_t*)0x7fff001feff2 = t637;
    *(uint8_t*)0x7fff001feff1 = t638;
    *(uint64_t*)0x7fff001feff0 = v12579;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t639;
    *(uint8_t*)0x7fff001fefee = t640;
    *(uint8_t*)0x7fff001fefed = t641;
    *(uint8_t*)0x7fff001fefec = t642;
    *(uint8_t*)0x7fff001fefeb = t643;
    *(uint8_t*)0x7fff001fefea = t644;
    *(uint8_t*)0x7fff001fefe9 = t645;
    *(uint64_t*)0x7fff001fefe8 = v12611;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t646;
    *(uint8_t*)0x7fff001fefe6 = t647;
    *(uint8_t*)0x7fff001fefe5 = t648;
    *(uint8_t*)0x7fff001fefe4 = t649;
    *(uint8_t*)0x7fff001fefe3 = t650;
    *(uint8_t*)0x7fff001fefe2 = t651;
    *(uint8_t*)0x7fff001fefe1 = t652;
    *(uint64_t*)0x7fff001fefe0 = v12609;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60d19ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
