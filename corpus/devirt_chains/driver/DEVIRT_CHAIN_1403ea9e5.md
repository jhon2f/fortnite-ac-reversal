# Devirtualized pseudocode — chain driver_1403ea9e5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ea9e5` |
| seed | `0x8d4a7b4e530f4f42` |
| insns_emulated | `3404` |
| expected_insns | `909` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc0b8359e0e82bcd4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 871 |
| raw mem_writes | 5893 |
| stmts after lifting | 1982 |
| constant-only writes before fold | 998 |
| constant-only writes after fold  | 998 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 489 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0xc0b8359e0e82a9d2
   rcx = 0x0
   rdx = 0x7fff001ff070
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xc0b8359e0e82bcd6
```

## CSE common sub-expressions

```
    t1 = (v3599 ^ v3597)
    t2 = (v3603 * v3597)
    t3 = (v3614 >> 0x3c)
    t4 = (v3623 >> 0x20)
    t5 = (v3625 >> (zext<64>(extract<7:0>(v3616)) & 0x3f))
    t6 = (v3641 ^ v3639)
    t7 = (v3643 * v3639)
    t8 = (v3654 >> 0x3c)
    t9 = (v3663 >> 0x20)
   t10 = (v3665 >> (zext<64>(extract<7:0>(v3656)) & 0x3f))
   t11 = (v3632 ^ v3610)
   t12 = (v3679 * v3597)
   t13 = (v3672 ^ v3650)
   t14 = (v3690 * v3639)
   t15 = (v3686 ^ v3697)
   t16 = (v3708 ^ v3701)
   t17 = (v3719 ^ v3717)
   t18 = (v3721 * v3717)
   t19 = (v3732 >> 0x3c)
   t20 = (v3741 >> 0x20)
   t21 = (v3743 >> (zext<64>(extract<7:0>(v3734)) & 0x3f))
   t22 = (v3750 ^ v3728)
   t23 = (v3757 * v3717)
   t24 = (v3764 ^ v3697)
   t25 = (v3775 ^ v3768)
   t26 = (v3786 ^ v3784)
   t27 = (v3788 * v3784)
   t28 = (v3799 >> 0x3c)
   t29 = (v3808 >> 0x20)
   t30 = (v3810 >> (zext<64>(extract<7:0>(v3801)) & 0x3f))
   t31 = (v3777 | v3710)
   t32 = (v3817 ^ v3795)
   t33 = (v3831 * v3784)
   t34 = (v3838 ^ v3697)
   t35 = (v3849 ^ v3842)
   t36 = concat(0x0, ((v3863 == 1) ? 0x1 : 0x0))
   t37 = (v3858 | v3824)
   t38 = concat(0x0, ((v3890 == 0) ? 0x1 : 0x0))
   t39 = (v3900 ^ v3898)
   t40 = (v3904 * v3898)
   t41 = (v3915 >> 0x3c)
   t42 = (v3924 >> 0x20)
   t43 = (v3926 >> (zext<64>(extract<7:0>(v3917)) & 0x3f))
   t44 = (v3933 ^ v3911)
   t45 = (v3940 * v3898)
   t46 = (v3953 ^ v3951)
   t47 = (v3955 * v3951)
   t48 = (v3966 >> 0x3c)
   t49 = (v3975 >> 0x20)
   t50 = (v3977 >> (zext<64>(extract<7:0>(v3968)) & 0x3f))
   t51 = (v3984 ^ v3962)
   t52 = (v3991 * v3951)
   t53 = (v3947 ^ v3998)
   t54 = (v4009 ^ v4002)
   t55 = (v4020 ^ v4018)
   t56 = (v4033 * v4018)
   t57 = (v4044 >> 0x3c)
   t58 = (v4053 >> 0x20)
   t59 = (v4055 >> (zext<64>(extract<7:0>(v4046)) & 0x3f))
   t60 = (v4062 ^ v4040)
   t61 = (v4069 * v4018)
   t62 = (v4076 ^ v3998)
   t63 = (v4087 ^ v4080)
   t64 = zext<?>(v4098)
   t65 = (v4089 | v4011)
   t66 = concat(extract<63:8>(v4117), ((v4122 == 1) ? 0x1 : 0x0))
   t67 = (v4128 ^ v4126)
   t68 = (v4130 * v4126)
   t69 = (v4141 >> 0x3c)
   t70 = (v4150 >> 0x20)
   t71 = (v4152 >> (zext<64>(extract<7:0>(v4143)) & 0x3f))
   t72 = (v4159 ^ v4137)
   t73 = (v4166 * v4126)
   t74 = concat(0x0, (0x1 & ((v4122 == 1) ? 0x1 : 0x0)))
   t75 = (v4173 ^ v3998)
   t76 = concat(0x0, ((v4201 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v4208)
   t78 = zext<?>(v4211)
   t79 = (v4569 ^ v4567)
   t80 = (v4571 * v4567)
   t81 = (v4582 >> 0x3c)
   t82 = (v4591 >> 0x20)
   t83 = (v4593 >> (zext<64>(extract<7:0>(v4584)) & 0x3f))
   t84 = (v4600 ^ v4578)
   t85 = (v4616 ^ v4614)
   t86 = (v4618 * v4614)
   t87 = (v4629 >> 0x3c)
   t88 = (v4638 >> 0x20)
   t89 = (v4640 >> (zext<64>(extract<7:0>(v4631)) & 0x3f))
   t90 = (v4607 * v4567)
   t91 = (v4647 ^ v4625)
   t92 = (v4658 * v4614)
   t93 = (v4665 ^ v4654)
   t94 = (v4678 ^ v4676)
   t95 = (v4691 * v4676)
   t96 = (v4702 >> 0x3c)
   t97 = (v4711 >> 0x20)
   t98 = (v4713 >> (zext<64>(extract<7:0>(v4704)) & 0x3f))
   t99 = (v4727 ^ v4669)
  t100 = (v4720 ^ v4698)
  t101 = (v4736 * v4676)
  t102 = (v4743 ^ v4654)
  t103 = (v4754 ^ v4747)
  t104 = (v4756 | v4729)
  t105 = (v3601 ^ v4770)
  t106 = (v4772 * v4770)
  t107 = (v4783 >> 0x3c)
  t108 = (v4792 >> 0x20)
  t109 = (v4794 >> (zext<64>(extract<7:0>(v4785)) & 0x3f))
  t110 = (v4801 ^ v4779)
  t111 = (v4808 * v4770)
  t112 = (v4815 ^ v4654)
  t113 = (v4826 ^ v4819)
  t114 = (v4828 | v4763)
  t115 = concat(0x0, ((v4851 == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v4857)
  t117 = (v4889 | v4876)
  t118 = (v4911 | v4099)
  t119 = (v4913 | v4891)
  t120 = (v4953 | v4920)
  t121 = concat(0x0, ((v4979 == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v4985)
  t123 = (v4993 | v4891)
  t124 = (v5000 | v5007)
  t125 = (v5025 | v4951)
  t126 = (v5050 * v5032)
  t127 = (v5056 + v5052)
  t128 = (v5066 * v4960)
  t129 = (v5072 + v5068)
  t130 = (v5058 * v2058)
  t131 = (v5074 * v2059)
  t132 = (v5589 ^ v5587)
  t133 = (v5591 * v5587)
  t134 = (v5602 >> 0x3c)
  t135 = (v5611 >> 0x20)
  t136 = (v5613 >> (zext<64>(extract<7:0>(v5604)) & 0x3f))
  t137 = (v5620 ^ v5598)
  t138 = (v5627 * v5587)
  t139 = (v5634 ^ v3998)
  t140 = (v5664 * v5672)
  t141 = (v5645 - v5678)
  t142 = (v5694 + v5686)
  t143 = (v5696 * v4212)
  t144 = (v5704 + v5678)
  t145 = (v5788 - v5762)
  t146 = (v5781 - v5762)
  t147 = (v5802 - v5798)
  t148 = (v5820 ^ v5818)
  t149 = (v5822 * v5818)
  t150 = (v5833 >> 0x3c)
  t151 = (v5842 >> 0x20)
  t152 = (v5844 >> (zext<64>(extract<7:0>(v5835)) & 0x3f))
  t153 = (v5858 + v5810)
  t154 = (v5851 ^ v5829)
  t155 = (v5868 * v5818)
  t156 = (v5875 ^ v4654)
  t157 = (v5890 + v5762)
  t158 = (v5879 - v5762)
  t159 = (v5900 - v5798)
  t160 = (v5924 - v5892)
  t161 = (v5916 - v5934)
  t162 = (v5946 + v5938)
  t163 = (v5892 + v5114)
  t164 = (v5956 + v5934)
  t165 = (v5972 + v5964)
  t166 = (v5948 * v4858)
  t167 = (v5974 + v5982)
  t168 = (v6014 * v6016)
  t169 = (v6016 - v6007)
  t170 = (v6022 + v6030)
  t171 = (v6032 * v5672)
  t172 = (v6030 - v6034)
  t173 = (v6018 + v6038)
  t174 = (v6046 - v6007)
  t175 = (v6022 + v6038)
  t176 = (v6038 + v5153)
  t177 = (v6070 - v6007)
  t178 = (v6034 + v6007)
  t179 = (v6054 * v6094)
  t180 = (v6062 - v6096)
  t181 = (v6078 - v6096)
  t182 = (v6086 + v6096)
  t183 = (v6108 - v6126)
  t184 = (v6116 + v6126)
  t185 = (v6146 + v6138)
  t186 = (v6130 * v6156)
  t187 = (v6148 + v6158)
  t188 = (v6190 - v6183)
  t189 = (v6200 + v6192)
  t190 = (v6202 * v4960)
  t191 = (v6216 + v6210)
  t192 = (v6328 * v6156)
  t193 = (v6366 * v6368)
  t194 = (v6378 + v6370)
  t195 = (v6393 + v6385)
  t196 = (v6094 | v4099)
  t197 = (v6403 * v6368)
  t198 = (v6410 * v6414)
  t199 = (v6422 * v6368)
  t200 = (v6416 * v6364)
  t201 = (v6368 * v6364)
  t202 = (v6395 + v6418)
  t203 = (v6437 + v6418)
  t204 = (v6433 + v6429)
  t205 = (v6459 + v6467)
  t206 = (v6457 - v6467)
  t207 = (v6479 * v6156)
  t208 = (v6487 + v6471)
  t209 = (v6512 - v6505)
  t210 = (v6522 + v6514)
  t211 = concat(extract<63:8>(v6499), 0x1)
  t212 = concat(extract<63:8>(v6499), 0x0)
  t213 = (v6646 * v6524)
  t214 = (v6661 + v6655)
  t215 = (v6681 & v6677)
  t216 = (0x8 + v6679)
  t217 = (v6690 & v6677)
  t218 = (v6699 >> 0x28)
  t219 = zext<?>(v6716)
  t220 = (v6717 << 0x28)
  t221 = (v6736 | v6692)
  t222 = (v6750 * v6743)
  t223 = (v6756 * v6743)
  t224 = (v6758 + v6679)
  t225 = (v6762 * v5032)
  t226 = (v6770 + v6752)
  t227 = (v6806 * v6808)
  t228 = (v6808 + v6370)
  t229 = (v6820 * v6828)
  t230 = (v6844 * v6828)
  t231 = (v6828 * v6814)
  t232 = (v6429 + v6856)
  t233 = (v6370 - v6856)
  t234 = (v6810 + v6868)
  t235 = (v6876 * v6884)
  t236 = (v6856 + v6886)
  t237 = (v6814 - v6890)
  t238 = (v6919 + v6868)
  t239 = (v6927 - v6906)
  t240 = (v6935 - v6886)
  t241 = (v6951 + v6943)
  t242 = (v6953 * v6653)
  t243 = (v6886 + v6860)
  t244 = (v6965 + v6906)
  t245 = (v6973 + v6961)
  t246 = (v6830 + v6818)
  t247 = (v7008 - v7000)
  t248 = (v7018 + v7010)
  t249 = (v7020 * v6884)
  t250 = (v7028 + v7000)
  t251 = (v7040 - v7032)
  t252 = (v7032 + v5114)
  t253 = (v7058 + v7050)
  t254 = (v7060 + v7070)
  t255 = -(v6852)
  t256 = (v7107 + v7099)
  t257 = (v7109 * v6884)
  t258 = (v7099 - v7117)
  t259 = (v7129 + v7121)
  t260 = (v7121 - v7139)
  t261 = (v7151 + v7143)
  t262 = (v7173 + v7165)
  t263 = (v7165 - v7183)
  t264 = (v7195 + v7187)
  t265 = (v7197 * v4858)
  t266 = (v7209 + v6852)
  t267 = (v7217 + v7117)
  t268 = (v7225 + v7139)
  t269 = (v7241 + v7183)
  t270 = (v7249 + v7205)
  t271 = (v7265 + v7257)
  t272 = (v7267 + v5986)
  t273 = extract<63:56>(v2048)
  t274 = extract<55:48>(v2048)
  t275 = extract<47:40>(v2048)
  t276 = extract<39:32>(v2048)
  t277 = extract<31:24>(v2048)
  t278 = extract<23:16>(v2048)
  t279 = extract<15:8>(v2048)
  t280 = extract<63:56>(v2050)
  t281 = extract<55:48>(v2050)
  t282 = extract<47:40>(v2050)
  t283 = extract<39:32>(v2050)
  t284 = extract<31:24>(v2050)
  t285 = extract<23:16>(v2050)
  t286 = extract<15:8>(v2050)
  t287 = extract<63:56>(v2054)
  t288 = extract<55:48>(v2054)
  t289 = extract<47:40>(v2054)
  t290 = extract<39:32>(v2054)
  t291 = extract<31:24>(v2054)
  t292 = extract<23:16>(v2054)
  t293 = extract<15:8>(v2054)
  t294 = extract<63:56>(v2058)
  t295 = extract<55:48>(v2058)
  t296 = extract<47:40>(v2058)
  t297 = extract<39:32>(v2058)
  t298 = extract<31:24>(v2058)
  t299 = extract<23:16>(v2058)
  t300 = extract<15:8>(v2058)
  t301 = extract<63:56>(v2056)
  t302 = extract<55:48>(v2056)
  t303 = extract<47:40>(v2056)
  t304 = extract<39:32>(v2056)
  t305 = extract<31:24>(v2056)
  t306 = extract<23:16>(v2056)
  t307 = extract<15:8>(v2056)
  t308 = extract<63:56>(v2051)
  t309 = extract<55:48>(v2051)
  t310 = extract<47:40>(v2051)
  t311 = extract<39:32>(v2051)
  t312 = extract<31:24>(v2051)
  t313 = extract<23:16>(v2051)
  t314 = extract<15:8>(v2051)
  t315 = extract<63:56>(v2053)
  t316 = extract<55:48>(v2053)
  t317 = extract<47:40>(v2053)
  t318 = extract<39:32>(v2053)
  t319 = extract<31:24>(v2053)
  t320 = extract<23:16>(v2053)
  t321 = extract<15:8>(v2053)
  t322 = extract<63:56>(v2055)
  t323 = extract<55:48>(v2055)
  t324 = extract<47:40>(v2055)
  t325 = extract<39:32>(v2055)
  t326 = extract<31:24>(v2055)
  t327 = extract<23:16>(v2055)
  t328 = extract<15:8>(v2055)
  t329 = extract<63:56>(v2057)
  t330 = extract<55:48>(v2057)
  t331 = extract<47:40>(v2057)
  t332 = extract<39:32>(v2057)
  t333 = extract<31:24>(v2057)
  t334 = extract<23:16>(v2057)
  t335 = extract<15:8>(v2057)
  t336 = extract<63:56>(v2403)
  t337 = extract<55:48>(v2403)
  t338 = extract<47:40>(v2403)
  t339 = extract<39:32>(v2403)
  t340 = extract<31:24>(v2403)
  t341 = extract<23:16>(v2403)
  t342 = extract<15:8>(v2403)
  t343 = extract<63:56>(v2059)
  t344 = extract<55:48>(v2059)
  t345 = extract<47:40>(v2059)
  t346 = extract<39:32>(v2059)
  t347 = extract<31:24>(v2059)
  t348 = extract<23:16>(v2059)
  t349 = extract<15:8>(v2059)
  t350 = extract<63:56>(v2049)
  t351 = extract<55:48>(v2049)
  t352 = extract<47:40>(v2049)
  t353 = extract<39:32>(v2049)
  t354 = extract<31:24>(v2049)
  t355 = extract<23:16>(v2049)
  t356 = extract<15:8>(v2049)
  t357 = extract<63:56>(v3902)
  t358 = extract<55:48>(v3902)
  t359 = extract<47:40>(v3902)
  t360 = extract<39:32>(v3902)
  t361 = extract<31:24>(v3902)
  t362 = extract<23:16>(v3902)
  t363 = extract<15:8>(v3902)
  t364 = (extract<31:0>(v3894) & 0x1)
  t365 = extract<63:56>(v4099)
  t366 = extract<55:48>(v4099)
  t367 = extract<47:40>(v4099)
  t368 = extract<39:32>(v4099)
  t369 = extract<31:24>(v4098)
  t370 = extract<23:16>(v4098)
  t371 = extract<15:8>(v4098)
  t372 = (v4186 - v4193)
  t373 = (0x1 & ((v4122 == 1) ? 0x1 : 0x0))
  t374 = zext<?>(v4207)
  t375 = (extract<31:0>(v4205) & v4208)
  t376 = extract<63:56>(v4212)
  t377 = extract<55:48>(v4212)
  t378 = extract<47:40>(v4212)
  t379 = extract<39:32>(v4212)
  t380 = extract<31:24>(v4211)
  t381 = extract<23:16>(v4211)
  t382 = extract<15:8>(v4211)
  t383 = extract<63:56>(v3601)
  t384 = extract<55:48>(v3601)
  t385 = extract<47:40>(v3601)
  t386 = extract<39:32>(v3601)
  t387 = extract<31:24>(v3601)
  t388 = extract<23:16>(v3601)
  t389 = extract<15:8>(v3601)
  t390 = (extract<31:0>(v4855) & 0x1)
  t391 = extract<63:56>(v4858)
  t392 = extract<55:48>(v4858)
  t393 = extract<47:40>(v4858)
  t394 = extract<39:32>(v4858)
  t395 = extract<31:24>(v4857)
  t396 = extract<23:16>(v4857)
  t397 = extract<15:8>(v4857)
  t398 = extract<63:56>(v4891)
  t399 = extract<55:48>(v4891)
  t400 = extract<47:40>(v4891)
  t401 = extract<39:32>(v4891)
  t402 = extract<31:24>(v4891)
  t403 = extract<23:16>(v4891)
  t404 = extract<15:8>(v4891)
  t405 = (extract<31:0>(v4983) & extract<31:0>(v4981))
  t406 = extract<63:56>(v5032)
  t407 = extract<55:48>(v5032)
  t408 = extract<47:40>(v5032)
  t409 = extract<39:32>(v5032)
  t410 = extract<31:24>(v5032)
  t411 = extract<23:16>(v5032)
  t412 = extract<15:8>(v5032)
  t413 = extract<63:56>(v5084)
  t414 = extract<55:48>(v5084)
  t415 = extract<47:40>(v5084)
  t416 = extract<39:32>(v5084)
  t417 = extract<31:24>(v5084)
  t418 = extract<23:16>(v5084)
  t419 = extract<15:8>(v5084)
  t420 = extract<63:56>(v5099)
  t421 = extract<55:48>(v5099)
  t422 = extract<47:40>(v5099)
  t423 = extract<39:32>(v5099)
  t424 = extract<31:24>(v5099)
  t425 = extract<23:16>(v5099)
  t426 = extract<15:8>(v5099)
  t427 = extract<63:56>(v5127)
  t428 = extract<55:48>(v5127)
  t429 = extract<47:40>(v5127)
  t430 = extract<39:32>(v5127)
  t431 = extract<31:24>(v5127)
  t432 = extract<23:16>(v5127)
  t433 = extract<15:8>(v5127)
  t434 = extract<63:56>(v5140)
  t435 = extract<55:48>(v5140)
  t436 = extract<47:40>(v5140)
  t437 = extract<39:32>(v5140)
  t438 = extract<31:24>(v5140)
  t439 = extract<23:16>(v5140)
  t440 = extract<15:8>(v5140)
  t441 = extract<63:56>(v5153)
  t442 = extract<55:48>(v5153)
  t443 = extract<47:40>(v5153)
  t444 = extract<39:32>(v5153)
  t445 = extract<31:24>(v5153)
  t446 = extract<23:16>(v5153)
  t447 = extract<15:8>(v5153)
  t448 = extract<63:56>(v5166)
  t449 = extract<55:48>(v5166)
  t450 = extract<47:40>(v5166)
  t451 = extract<39:32>(v5166)
  t452 = extract<31:24>(v5166)
  t453 = extract<23:16>(v5166)
  t454 = extract<15:8>(v5166)
  t455 = extract<63:56>(v5179)
  t456 = extract<55:48>(v5179)
  t457 = extract<47:40>(v5179)
  t458 = extract<39:32>(v5179)
  t459 = extract<31:24>(v5179)
  t460 = extract<23:16>(v5179)
  t461 = extract<15:8>(v5179)
  t462 = extract<63:56>(v5638)
  t463 = extract<55:48>(v5638)
  t464 = extract<47:40>(v5638)
  t465 = extract<39:32>(v5638)
  t466 = extract<31:24>(v5638)
  t467 = extract<23:16>(v5638)
  t468 = extract<15:8>(v5638)
  t469 = extract<63:56>(v5986)
  t470 = extract<55:48>(v5986)
  t471 = extract<47:40>(v5986)
  t472 = extract<39:32>(v5986)
  t473 = extract<31:24>(v5986)
  t474 = extract<23:16>(v5986)
  t475 = extract<15:8>(v5986)
  t476 = extract<63:56>(v6162)
  t477 = extract<55:48>(v6162)
  t478 = extract<47:40>(v6162)
  t479 = extract<39:32>(v6162)
  t480 = extract<31:24>(v6162)
  t481 = extract<23:16>(v6162)
  t482 = extract<15:8>(v6162)
  t483 = extract<63:56>(v6556)
  t484 = extract<55:48>(v6556)
  t485 = extract<47:40>(v6556)
  t486 = extract<39:32>(v6556)
  t487 = extract<31:24>(v6556)
  t488 = extract<23:16>(v6556)
  t489 = extract<15:8>(v6556)
  t490 = extract<63:56>(v6569)
  t491 = extract<55:48>(v6569)
  t492 = extract<47:40>(v6569)
  t493 = extract<39:32>(v6569)
  t494 = extract<31:24>(v6569)
  t495 = extract<23:16>(v6569)
  t496 = extract<15:8>(v6569)
  t497 = extract<63:56>(v6224)
  t498 = extract<55:48>(v6224)
  t499 = extract<47:40>(v6224)
  t500 = extract<39:32>(v6224)
  t501 = extract<31:24>(v6224)
  t502 = extract<23:16>(v6224)
  t503 = extract<15:8>(v6224)
  t504 = extract<63:56>(v6593)
  t505 = extract<55:48>(v6593)
  t506 = extract<47:40>(v6593)
  t507 = extract<39:32>(v6593)
  t508 = extract<31:24>(v6593)
  t509 = extract<23:16>(v6593)
  t510 = extract<15:8>(v6593)
  t511 = extract<63:56>(v6356)
  t512 = extract<55:48>(v6356)
  t513 = extract<47:40>(v6356)
  t514 = extract<39:32>(v6356)
  t515 = extract<31:24>(v6356)
  t516 = extract<23:16>(v6356)
  t517 = extract<15:8>(v6356)
  t518 = extract<63:56>(v6499)
  t519 = extract<55:48>(v6499)
  t520 = extract<47:40>(v6499)
  t521 = extract<39:32>(v6499)
  t522 = extract<31:24>(v6499)
  t523 = extract<23:16>(v6499)
  t524 = extract<15:8>(v6499)
  t525 = (v6692 - v6683)
  t526 = (extract<31:0>(v6701) + zext<?>(v6710))
  t527 = extract<63:56>(v6669)
  t528 = extract<55:48>(v6669)
  t529 = extract<47:40>(v6669)
  t530 = extract<39:32>(v6669)
  t531 = extract<31:24>(v6669)
  t532 = extract<23:16>(v6669)
  t533 = extract<15:8>(v6669)
  t534 = extract<63:56>(v6774)
  t535 = extract<55:48>(v6774)
  t536 = extract<47:40>(v6774)
  t537 = extract<39:32>(v6774)
  t538 = extract<31:24>(v6774)
  t539 = extract<23:16>(v6774)
  t540 = extract<15:8>(v6774)
  t541 = extract<63:56>(v6793)
  t542 = extract<55:48>(v6793)
  t543 = extract<47:40>(v6793)
  t544 = extract<39:32>(v6793)
  t545 = extract<31:24>(v6793)
  t546 = extract<23:16>(v6793)
  t547 = extract<15:8>(v6793)
  t548 = extract<63:56>(v6981)
  t549 = extract<55:48>(v6981)
  t550 = extract<47:40>(v6981)
  t551 = extract<39:32>(v6981)
  t552 = extract<31:24>(v6981)
  t553 = extract<23:16>(v6981)
  t554 = extract<15:8>(v6981)
  t555 = extract<63:56>(v7074)
  t556 = extract<55:48>(v7074)
  t557 = extract<47:40>(v7074)
  t558 = extract<39:32>(v7074)
  t559 = extract<31:24>(v7074)
  t560 = extract<23:16>(v7074)
  t561 = extract<15:8>(v7074)
  t562 = extract<7:0>(v7343)
  t563 = (0x2 * extract<7:0>(v7343))
  t564 = (0x3 * extract<7:0>(v7343))
  t565 = (0x4 * extract<7:0>(v7343))
  t566 = (0x5 * extract<7:0>(v7343))
  t567 = (0x6 * extract<7:0>(v7343))
  t568 = (0x7 * extract<7:0>(v7343))
  t569 = (0x8 * extract<7:0>(v7343))
  t570 = (0x9 * extract<7:0>(v7343))
  t571 = (0xa * extract<7:0>(v7343))
  t572 = (0xb * extract<7:0>(v7343))
  t573 = (0xc * extract<7:0>(v7343))
  t574 = (0xd * extract<7:0>(v7343))
  t575 = (0xe * extract<7:0>(v7343))
  t576 = (0xf * extract<7:0>(v7343))
  t577 = (0x10 * extract<7:0>(v7343))
  t578 = (0x11 * extract<7:0>(v7343))
  t579 = (0x12 * extract<7:0>(v7343))
  t580 = (0x13 * extract<7:0>(v7343))
  t581 = (0x14 * extract<7:0>(v7343))
  t582 = (0x15 * extract<7:0>(v7343))
  t583 = (0x16 * extract<7:0>(v7343))
  t584 = (0x17 * extract<7:0>(v7343))
  t585 = (0x18 * extract<7:0>(v7343))
  t586 = (0x19 * extract<7:0>(v7343))
  t587 = (0x1a * extract<7:0>(v7343))
  t588 = (0x1b * extract<7:0>(v7343))
  t589 = (0x1c * extract<7:0>(v7343))
  t590 = (0x1d * extract<7:0>(v7343))
  t591 = (0x1e * extract<7:0>(v7343))
  t592 = (0x1f * extract<7:0>(v7343))
  t593 = (0x20 * extract<7:0>(v7343))
  t594 = (0x21 * extract<7:0>(v7343))
  t595 = (0x22 * extract<7:0>(v7343))
  t596 = (0x23 * extract<7:0>(v7343))
  t597 = (0x24 * extract<7:0>(v7343))
  t598 = (0x25 * extract<7:0>(v7343))
  t599 = (0x26 * extract<7:0>(v7343))
  t600 = (0x27 * extract<7:0>(v7343))
  t601 = (0x28 * extract<7:0>(v7343))
  t602 = (0x29 * extract<7:0>(v7343))
  t603 = (0x2a * extract<7:0>(v7343))
  t604 = (0x2b * extract<7:0>(v7343))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14136b971: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141db62b1: mov rbp, rsp
    rbp = v2770;

    // 0x141db62bb: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x141db62f5: mov rdx, rcx
    rdx = v2792;

    // 0x141db62fc: mov rdi, rsi
    rdi = v2852;

    // 0x141db6303: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141db632c: imul rcx, rdi
    rcx = v2900;

    // 0x141db6343: mov r10, rdi
    r10 = v2929;

    // 0x141db634a: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141db635f: mov r9, rdx
    r9 = v2850;

    // 0x141db6379: imul rdx, r10
    rdx = v2986;

    // 0x141db639e: mov rsi, rdi
    rsi = v2944;

    // 0x141db63b6: mov rax, rsi
    rax = v3057;

    // 0x141db63bc: mov rdi, rax
    rdi = v3068;

    // 0x141db63d1: mov rax, rcx
    rax = v3050;

    // 0x141db63da: add rax, rdi
    rax = v3073;

    // 0x141db63fd: mov rbx, r12
    rbx = v2673;

    // 0x141db640e: mov r9, rax
    r9 = v3103;

    // 0x141db6415: mov rsi, rax
    rsi = v3103;

    // 0x141db6459: mov r14, rax
    r14 = v3103;

    // 0x141db64b4: mov rax, qword ptr [rbx + 0xc0]
    rax = v2390;

    // 0x141db64ea: mov rax, rdx
    rax = v3503;

    // 0x141db650a: mov rax, qword ptr [rbx + 0x50]
    rax = v2054;

    // 0x141db650e: mov rsi, rbx
    rsi = v3157;

    // 0x141db6515: imul rcx, qword ptr [rbp - 0x18]
    rcx = v3541;

    // 0x141db652b: mov r8, rax
    r8 = v3559;

    // 0x141db652e: mov rbx, rax
    rbx = v3559;

    // 0x141db6531: xor r8, rdx
    r8 = t1;

    // 0x141db6534: imul r8, rdx
    r8 = t2;

    // 0x141db6538: mov rcx, r8
    rcx = v3610;

    // 0x141db653b: shr rcx, 0x3c
    rcx = t3;

    // 0x141db653f: mov rdi, r8
    rdi = v3610;

    // 0x141db6542: shr rdi, 0x20
    rdi = t4;

    // 0x141db6546: shr rdi, cl
    rdi = t5;

    // 0x141db6553: mov r11, rax
    r11 = v3559;

    // 0x141db6556: xor r11, r9
    r11 = t6;

    // 0x141db6559: imul r11, r9
    r11 = t7;

    // 0x141db655d: mov rcx, r11
    rcx = v3650;

    // 0x141db6560: shr rcx, 0x3c
    rcx = t8;

    // 0x141db6564: mov rax, r11
    rax = v3650;

    // 0x141db6567: shr rax, 0x20
    rax = t9;

    // 0x141db656b: shr rax, cl
    rax = t10;

    // 0x141db656e: xor rdi, r8
    rdi = t11;

    // 0x141db6571: imul rdi, rdx
    rdi = t12;

    // 0x141db6575: xor rax, r11
    rax = t13;

    // 0x141db6578: imul rax, r9
    rax = t14;

    // 0x141db657c: xor rdi, rax
    rdi = t15;

    // 0x141db6589: xor rdx, rdi
    rdx = t16;

    // 0x141db6596: mov r8, rbx
    r8 = v3601;

    // 0x141db6599: xor r8, rdi
    r8 = t17;

    // 0x141db659c: imul r8, rdi
    r8 = t18;

    // 0x141db65a0: mov rcx, r8
    rcx = v3728;

    // 0x141db65a3: shr rcx, 0x3c
    rcx = t19;

    // 0x141db65a7: mov r9, r8
    r9 = v3728;

    // 0x141db65aa: shr r9, 0x20
    r9 = t20;

    // 0x141db65ae: shr r9, cl
    r9 = t21;

    // 0x141db65b1: xor r9, r8
    r9 = t22;

    // 0x141db65b4: imul r9, rdi
    r9 = t23;

    // 0x141db65b8: xor r9, rax
    r9 = t24;

    // 0x141db65c5: xor rdi, r9
    rdi = t25;

    // 0x141db65d2: mov r9, rbx
    r9 = v3601;

    // 0x141db65d5: xor r9, r8
    r9 = t26;

    // 0x141db65d8: imul r9, r8
    r9 = t27;

    // 0x141db65dc: mov rcx, r9
    rcx = v3795;

    // 0x141db65df: shr rcx, 0x3c
    rcx = t28;

    // 0x141db65e3: mov r11, r9
    r11 = v3795;

    // 0x141db65e6: shr r11, 0x20
    r11 = t29;

    // 0x141db65ea: shr r11, cl
    r11 = t30;

    // 0x141db65ed: or rdi, rdx
    rdi = t31;

    // 0x141db65f0: xor r11, r9
    r11 = t32;

    // 0x141db65f3: imul r11, r8
    r11 = t33;

    // 0x141db65f7: xor r11, rax
    r11 = t34;

    // 0x141db6606: xor rax, r11
    rax = t35;

    // 0x141db6609: sete cl
    rcx = t36;

    // 0x141db6612: or rax, rdi
    rax = t37;

    // 0x141db6615: setne cl
    rcx = t38;

    // 0x141db6618: mov r10, rcx
    r10 = v3892;

    // 0x141db661b: mov rax, qword ptr [rsi + 0x150]
    rax = v2403;

    // 0x141db662c: mov r8, rax
    r8 = v3896;

    // 0x141db662f: mov rsi, rax
    rsi = v3896;

    // 0x141db6632: xor r8, rdx
    r8 = t39;

    // 0x141db6635: imul r8, rdx
    r8 = t40;

    // 0x141db6639: mov rcx, r8
    rcx = v3911;

    // 0x141db663c: shr rcx, 0x3c
    rcx = t41;

    // 0x141db6640: mov rax, r8
    rax = v3911;

    // 0x141db6643: shr rax, 0x20
    rax = t42;

    // 0x141db6647: shr rax, cl
    rax = t43;

    // 0x141db664a: xor rax, r8
    rax = t44;

    // 0x141db664d: imul rax, rdx
    rax = t45;

    // 0x141db665b: mov r8, rsi
    r8 = v3902;

    // 0x141db665e: xor r8, rdx
    r8 = t46;

    // 0x141db6661: imul r8, rdx
    r8 = t47;

    // 0x141db6665: mov rcx, r8
    rcx = v3962;

    // 0x141db6668: shr rcx, 0x3c
    rcx = t48;

    // 0x141db666c: mov r9, r8
    r9 = v3962;

    // 0x141db666f: shr r9, 0x20
    r9 = t49;

    // 0x141db6673: shr r9, cl
    r9 = t50;

    // 0x141db6676: xor r9, r8
    r9 = t51;

    // 0x141db6679: imul r9, rdx
    r9 = t52;

    // 0x141db667d: xor rax, r9
    rax = t53;

    // 0x141db668a: xor rdx, rax
    rdx = t54;

    // 0x141db6697: mov r8, rsi
    r8 = v3902;

    // 0x141db66a1: xor r8, rax
    r8 = t55;

    // 0x141db66a4: imul r8, rax
    r8 = t56;

    // 0x141db66a8: mov rcx, r8
    rcx = v4040;

    // 0x141db66ab: shr rcx, 0x3c
    rcx = t57;

    // 0x141db66af: mov r11, r8
    r11 = v4040;

    // 0x141db66b2: shr r11, 0x20
    r11 = t58;

    // 0x141db66b6: shr r11, cl
    r11 = t59;

    // 0x141db66b9: xor r11, r8
    r11 = t60;

    // 0x141db66bc: imul r11, rax
    r11 = t61;

    // 0x141db66c0: xor r11, r9
    r11 = t62;

    // 0x141db66cd: xor rax, r11
    rax = t63;

    // 0x141db66d0: mov r14, qword ptr [rbp - 0x10]
    r14 = v2852;

    // 0x141db66d4: and r10d, r14d
    r10 = t64;

    // 0x141db66db: or rax, rdx
    rax = t65;

    // 0x141db66de: sete al
    rax = t66;

    // 0x141db66eb: mov r8, rsi
    r8 = v3902;

    // 0x141db66ee: xor r8, rdx
    r8 = t67;

    // 0x141db66f1: imul r8, rdx
    r8 = t68;

    // 0x141db66f5: mov rcx, r8
    rcx = v4137;

    // 0x141db66f8: shr rcx, 0x3c
    rcx = t69;

    // 0x141db66fc: mov r11, r8
    r11 = v4137;

    // 0x141db66ff: shr r11, 0x20
    r11 = t70;

    // 0x141db6703: shr r11, cl
    r11 = t71;

    // 0x141db6706: xor r11, r8
    r11 = t72;

    // 0x141db6709: imul r11, rdx
    r11 = t73;

    // 0x141db670d: mov rdx, r14
    rdx = v4096;

    // 0x141db6710: and dl, al
    rdx = t74;

    // 0x141db6712: xor r11, r9
    r11 = t75;

    // 0x141db6727: sete cl
    rcx = t76;

    // 0x141db672a: movzx eax, dl
    rax = t77;

    // 0x141db672d: and ecx, eax
    rcx = t78;

    // 0x141db673f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2850;

    // 0x141db6753: mov r8, qword ptr [rbp - 0x68]
    r8 = v2944;

    // 0x141db6757: mov r14, r8
    r14 = v4253;

    // 0x141db675a: xor r14, r11
    r14 = v4251;

    // 0x141db6761: mov rcx, r14
    rcx = v4264;

    // 0x141db6768: mov rax, r14
    rax = v4264;

    // 0x141db677c: mov r12, r8
    r12 = v4253;

    // 0x141db677f: xor r12, r15
    r12 = v4293;

    // 0x141db6786: mov rcx, r12
    rcx = v4304;

    // 0x141db678d: mov r10, r12
    r10 = v4304;

    // 0x141db67bf: mov r14, r8
    r14 = v4253;

    // 0x141db67c2: xor r14, rax
    r14 = v4371;

    // 0x141db67c9: mov rcx, r14
    rcx = v4382;

    // 0x141db67d0: mov r15, r14
    r15 = v4382;

    // 0x141db680e: mov r14, r8
    r14 = v4253;

    // 0x141db6811: xor r14, r11
    r14 = v4467;

    // 0x141db6818: mov rcx, r14
    rcx = v4478;

    // 0x141db681f: mov r15, r14
    r15 = v4478;

    // 0x141db6856: mov r12, rcx
    r12 = v4558;

    // 0x141db6863: mov r11, rbx
    r11 = v3601;

    // 0x141db6866: xor r11, rax
    r11 = t79;

    // 0x141db6869: imul r11, rax
    r11 = t80;

    // 0x141db686d: mov rcx, r11
    rcx = v4578;

    // 0x141db6870: shr rcx, 0x3c
    rcx = t81;

    // 0x141db6874: mov rdx, r11
    rdx = v4578;

    // 0x141db6877: shr rdx, 0x20
    rdx = t82;

    // 0x141db687b: shr rdx, cl
    rdx = t83;

    // 0x141db687e: xor rdx, r11
    rdx = t84;

    // 0x141db688b: mov r15, rbx
    r15 = v3601;

    // 0x141db688e: xor r15, r14
    r15 = t85;

    // 0x141db6891: imul r15, r14
    r15 = t86;

    // 0x141db6895: mov rcx, r15
    rcx = v4625;

    // 0x141db6898: shr rcx, 0x3c
    rcx = t87;

    // 0x141db689c: mov r11, r15
    r11 = v4625;

    // 0x141db689f: shr r11, 0x20
    r11 = t88;

    // 0x141db68a3: shr r11, cl
    r11 = t89;

    // 0x141db68a6: imul rdx, rax
    rdx = t90;

    // 0x141db68aa: xor r11, r15
    r11 = t91;

    // 0x141db68ad: imul r11, r14
    r11 = t92;

    // 0x141db68b1: xor r11, rdx
    r11 = t93;

    // 0x141db68be: mov r14, rbx
    r14 = v3601;

    // 0x141db68c5: xor r14, rax
    r14 = t94;

    // 0x141db68c8: imul r14, rax
    r14 = t95;

    // 0x141db68cc: mov rcx, r14
    rcx = v4698;

    // 0x141db68cf: shr rcx, 0x3c
    rcx = t96;

    // 0x141db68d3: mov r15, r14
    r15 = v4698;

    // 0x141db68d6: shr r15, 0x20
    r15 = t97;

    // 0x141db68da: shr r15, cl
    r15 = t98;

    // 0x141db68e7: xor rcx, r11
    rcx = t99;

    // 0x141db68ea: xor r15, r14
    r15 = t100;

    // 0x141db68ed: imul r15, rax
    r15 = t101;

    // 0x141db68f1: xor r15, rdx
    r15 = t102;

    // 0x141db68fe: xor rax, r15
    rax = t103;

    // 0x141db6901: or rax, rcx
    rax = t104;

    // 0x141db690e: xor rbx, r11
    rbx = t105;

    // 0x141db6911: imul rbx, r11
    rbx = t106;

    // 0x141db6915: mov rcx, rbx
    rcx = v4779;

    // 0x141db6918: shr rcx, 0x3c
    rcx = t107;

    // 0x141db691c: mov r15, rbx
    r15 = v4779;

    // 0x141db691f: shr r15, 0x20
    r15 = t108;

    // 0x141db6923: shr r15, cl
    r15 = t109;

    // 0x141db6926: xor r15, rbx
    r15 = t110;

    // 0x141db6929: imul r15, r11
    r15 = t111;

    // 0x141db692d: xor r15, rdx
    r15 = t112;

    // 0x141db693a: xor rcx, r15
    rcx = t113;

    // 0x141db693d: mov r14, qword ptr [rbp - 0x18]
    r14 = v2929;

    // 0x141db6947: or rcx, rax
    rcx = t114;

    // 0x141db694f: sete al
    rax = t115;

    // 0x141db6952: and eax, r14d
    rax = t116;

    // 0x141db6964: mov r11, rax
    r11 = v4858;

    // 0x141db6967: or r11, rcx
    r11 = t117;

    // 0x141db696a: mov rsi, r13
    rsi = v4440;

    // 0x141db6971: mov rax, r13
    rax = v4440;

    // 0x141db6974: or rax, qword ptr [rbp - 0x38]
    rax = t118;

    // 0x141db6978: or rax, r11
    rax = t119;

    // 0x141db6986: mov r14, r12
    r14 = v4565;

    // 0x141db6989: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4212;

    // 0x141db698d: or r14, rcx
    r14 = v4951;

    // 0x141db6990: or r14, rax
    r14 = t120;

    // 0x141db6998: sete al
    rax = t121;

    // 0x141db699b: mov r13, qword ptr [rbp - 0x50]
    r13 = v3865;

    // 0x141db699f: and r13d, eax
    r13 = t122;

    // 0x141db69a2: or r13, qword ptr [rbp - 0x28]
    r13 = v4986;

    // 0x141db69a6: or r13, r11
    r13 = t123;

    // 0x141db69a9: or rsi, r12
    rsi = v4898;

    // 0x141db69b0: or r13, rsi
    r13 = t124;

    // 0x141db69b3: or r13, rcx
    r13 = t125;

    // 0x141db69c4: imul rax, r13
    rax = t126;

    // 0x141db69d2: add rsi, rax
    rsi = t127;

    // 0x141db69df: imul rax, r14
    rax = t128;

    // 0x141db69ed: add rcx, rax
    rcx = t129;

    // 0x141db69f0: mov r11, qword ptr [rbp - 0x70]
    r11 = v3157;

    // 0x141db69f4: imul rsi, qword ptr [r11 + 0x88]
    rsi = t130;

    // 0x141db6a03: imul rcx, qword ptr [r11 + 0x158]
    rcx = t131;

    // 0x141db6a12: mov rax, qword ptr [r11]
    rax = v2710;

    // 0x141db6a19: mov rax, qword ptr [r11 + 8]
    rax = v2048;

    // 0x141db6a24: mov rax, qword ptr [r11 + 0x30]
    rax = v2050;

    // 0x141db6a2f: mov rax, qword ptr [r11 + 0x100]
    rax = v2055;

    // 0x141db6a3a: mov rax, qword ptr [r11 + 0x120]
    rax = v2057;

    // 0x141db6a48: mov rax, qword ptr [r11 + 0x170]
    rax = v2049;

    // 0x141db6a60: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3014;

    // 0x141db6a64: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3578;

    // 0x141db6a84: mov r12, r15
    r12 = v5211;

    // 0x141db6a87: xor r12, rax
    r12 = v5215;

    // 0x141db6a8e: mov rcx, r12
    rcx = v5226;

    // 0x141db6a95: mov rbx, r12
    rbx = v5226;

    // 0x141db6aa9: mov r11, r15
    r11 = v5211;

    // 0x141db6aac: xor r11, r13
    r11 = v5255;

    // 0x141db6ab3: mov rcx, r11
    rcx = v5266;

    // 0x141db6aba: mov rsi, r11
    rsi = v5266;

    // 0x141db6adc: mov r12, r15
    r12 = v5211;

    // 0x141db6adf: xor r12, r11
    r12 = v5317;

    // 0x141db6ae6: mov rcx, r12
    rcx = v5328;

    // 0x141db6aed: mov rax, r12
    rax = v5328;

    // 0x141db6b0b: mov r12, r15
    r12 = v5211;

    // 0x141db6b0e: xor r12, r11
    r12 = v5375;

    // 0x141db6b15: mov rcx, r12
    rcx = v5386;

    // 0x141db6b1c: mov r13, r12
    r13 = v5386;

    // 0x141db6b72: mov rbx, r15
    rbx = v5211;

    // 0x141db6b75: xor rbx, r11
    rbx = v5495;

    // 0x141db6b7c: mov rcx, rbx
    rcx = v5506;

    // 0x141db6b83: mov r12, rbx
    r12 = v5506;

    // 0x141db6baf: mov rsi, rcx
    rsi = v5567;

    // 0x141db6bc3: mov r12, qword ptr [rbp - 0x90]
    r12 = v3902;

    // 0x141db6bca: xor r12, rbx
    r12 = t132;

    // 0x141db6bcd: imul r12, rbx
    r12 = t133;

    // 0x141db6bd1: mov rcx, r12
    rcx = v5598;

    // 0x141db6bd4: shr rcx, 0x3c
    rcx = t134;

    // 0x141db6bd8: mov rdi, r12
    rdi = v5598;

    // 0x141db6bdb: shr rdi, 0x20
    rdi = t135;

    // 0x141db6bdf: shr rdi, cl
    rdi = t136;

    // 0x141db6be2: xor rdi, r12
    rdi = t137;

    // 0x141db6be5: imul rdi, rbx
    rdi = t138;

    // 0x141db6be9: xor rdi, r9
    rdi = t139;

    // 0x141db6bec: mov rcx, rdi
    rcx = v5638;

    // 0x141db6c04: sub r13, rax
    r13 = v5662;

    // 0x141db6c07: mov r11, qword ptr [rbp - 0x38]
    r11 = v4099;

    // 0x141db6c0b: imul r13, r11
    r13 = t140;

    // 0x141db6c0f: add r13, rax
    r13 = v5674;

    // 0x141db6c12: sub rcx, r13
    rcx = t141;

    // 0x141db6c1f: add rax, rcx
    rax = t142;

    // 0x141db6c22: imul rax, qword ptr [rbp - 0x10]
    rax = t143;

    // 0x141db6c31: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2850;

    // 0x141db6c46: xor r8, rbx
    r8 = v5724;

    // 0x141db6c4d: mov rcx, r8
    rcx = v5733;

    // 0x141db6c54: mov r9, r8
    r9 = v5733;

    // 0x141db6c5e: add rax, r13
    rax = t144;

    // 0x141db6c75: sub r8, rax
    r8 = t145;

    // 0x141db6c78: imul r8, qword ptr [rbp - 0x78]
    r8 = v5790;

    // 0x141db6c7d: sub r9, rax
    r9 = t146;

    // 0x141db6c80: sub r9, r8
    r9 = t147;

    // 0x141db6c8d: mov r10, qword ptr [rbp - 0x40]
    r10 = v3601;

    // 0x141db6c91: xor r10, rbx
    r10 = t148;

    // 0x141db6c94: imul r10, rbx
    r10 = t149;

    // 0x141db6c98: mov rcx, r10
    rcx = v5829;

    // 0x141db6c9b: shr rcx, 0x3c
    rcx = t150;

    // 0x141db6c9f: mov r13, r10
    r13 = v5829;

    // 0x141db6ca2: shr r13, 0x20
    r13 = t151;

    // 0x141db6ca6: shr r13, cl
    r13 = t152;

    // 0x141db6cb3: add rcx, r9
    rcx = t153;

    // 0x141db6cb6: xor r13, r10
    r13 = t154;

    // 0x141db6cb9: imul r13, rbx
    r13 = t155;

    // 0x141db6cbd: xor r13, rdx
    r13 = t156;

    // 0x141db6cc5: lea rdx, [r8 + rcx]
    rdx = v5798;

    // 0x141db6cc9: add rdx, rax
    rdx = t157;

    // 0x141db6ccc: sub r13, rax
    r13 = t158;

    // 0x141db6ccf: sub r13, r8
    r13 = t159;

    // 0x141db6cd2: sub r13, rcx
    r13 = v5908;

    // 0x141db6cdf: sub rax, rdx
    rax = t160;

    // 0x141db6ce2: imul rax, qword ptr [rbp - 0x88]
    rax = v5926;

    // 0x141db6cea: sub r13, rax
    r13 = t161;

    // 0x141db6cf7: add r8, r13
    r8 = t162;

    // 0x141db6cfa: add rdx, qword ptr [rbp - 0x28]
    rdx = t163;

    // 0x141db6cfe: add rdx, rax
    rdx = t164;

    // 0x141db6d0b: add rax, rdx
    rax = t165;

    // 0x141db6d0e: imul r8, qword ptr [rbp - 0x18]
    r8 = t166;

    // 0x141db6d13: add rax, r8
    rax = t167;

    // 0x141db6d31: mov r8, qword ptr [rbp - 0x98]
    r8 = v5127;

    // 0x141db6d38: imul r10, r8
    r10 = t168;

    // 0x141db6d3c: sub r8, rdx
    r8 = t169;

    // 0x141db6d49: lea r9, [r8 + rax]
    r9 = t170;

    // 0x141db6d4d: imul r9, r11
    r9 = t171;

    // 0x141db6d51: sub rax, r9
    rax = t172;

    // 0x141db6d54: add r10, rax
    r10 = t173;

    // 0x141db6d57: sub r10, rdx
    r10 = t174;

    // 0x141db6d5a: add r8, rax
    r8 = t175;

    // 0x141db6d5d: add rax, qword ptr [rbp - 0x58]
    rax = t176;

    // 0x141db6d61: sub rax, rdx
    rax = t177;

    // 0x141db6d64: add r9, rdx
    r9 = t178;

    // 0x141db6d67: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4212;

    // 0x141db6d6b: imul r10, rcx
    r10 = t179;

    // 0x141db6d6f: sub r8, r10
    r8 = t180;

    // 0x141db6d72: sub rax, r10
    rax = t181;

    // 0x141db6d75: add r9, r10
    r9 = t182;

    // 0x141db6d78: mov r13, qword ptr [rbp - 0x60]
    r13 = v5007;

    // 0x141db6d7c: imul r8, r13
    r8 = v6100;

    // 0x141db6d80: sub rax, r8
    rax = t183;

    // 0x141db6d83: add r9, r8
    r9 = t184;

    // 0x141db6d90: add rdx, r9
    rdx = t185;

    // 0x141db6d93: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4891;

    // 0x141db6d9a: imul rax, r10
    rax = t186;

    // 0x141db6d9e: add rdx, rax
    rdx = t187;

    // 0x141db6db2: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5140;

    // 0x141db6db9: sub r8, rax
    r8 = t188;

    // 0x141db6dc6: add rdx, r8
    rdx = t189;

    // 0x141db6dc9: imul rdx, r14
    rdx = t190;

    // 0x141db6dda: add r14, rdx
    r14 = t191;

    // 0x141db6ddd: mov rdx, r11
    rdx = v5672;

    // 0x141db6de0: mov r12, qword ptr [rbp - 0x68]
    r12 = v2944;

    // 0x141db6df6: add rax, r15
    rax = v5211;

    // 0x141db6e2b: add r9, r8
    r9 = v6256;

    // 0x141db6e32: sub r8, r9
    r8 = v6256;

    // 0x141db6e35: add rbx, r8
    rbx = v6290;

    // 0x141db6e38: add r12, r8
    r12 = v6290;

    // 0x141db6e3b: mov rdx, r12
    rdx = v6306;

    // 0x141db6e42: sub rdx, rbx
    rdx = v6314;

    // 0x141db6e45: add rdx, qword ptr [rbp - 0xf0]
    rdx = v3503;

    // 0x141db6e4c: add r9, rax
    r9 = v6246;

    // 0x141db6e4f: add r9, rbx
    r9 = v6316;

    // 0x141db6e52: imul rdx, r10
    rdx = t192;

    // 0x141db6e56: add r9, rdx
    r9 = v6352;

    // 0x141db6e67: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5153;

    // 0x141db6e6b: imul r11, rdi
    r11 = t193;

    // 0x141db6e79: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2850;

    // 0x141db6e80: add r8, r11
    r8 = t194;

    // 0x141db6e8d: add r15, r8
    r15 = t195;

    // 0x141db6e90: or rcx, qword ptr [rbp - 0x38]
    rcx = t196;

    // 0x141db6e94: imul rcx, rdi
    rcx = t197;

    // 0x141db6ea2: mov r12, rcx
    r12 = v6410;

    // 0x141db6ea5: imul rcx, rbx
    rcx = t198;

    // 0x141db6eac: imul rbx, rdi
    rbx = t199;

    // 0x141db6eb0: imul r12, rax
    r12 = t200;

    // 0x141db6eb4: imul rdi, rax
    rdi = t201;

    // 0x141db6eb8: add r15, rcx
    r15 = t202;

    // 0x141db6ebb: add rdi, rcx
    rdi = t203;

    // 0x141db6ebe: mov rax, rdi
    rax = v6449;

    // 0x141db6ec1: add r12, rbx
    r12 = t204;

    // 0x141db6ec4: imul r15, r13
    r15 = v6441;

    // 0x141db6ec8: add r12, r15
    r12 = t205;

    // 0x141db6ecb: sub rax, r15
    rax = t206;

    // 0x141db6ece: imul rax, r10
    rax = t207;

    // 0x141db6ed2: add rax, r12
    rax = t208;

    // 0x141db6ed5: mov rdi, rax
    rdi = v6491;

    // 0x141db6ee2: mov rcx, rsi
    rcx = v6376;

    // 0x141db6ee8: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5166;

    // 0x141db6eef: sub rsi, rax
    rsi = t209;

    // 0x141db6efc: add r8, rsi
    r8 = t210;

    // 0x141db6f0b: mov r12, qword ptr [rbp - 0xe0]
    r12 = v4534;

    // 0x141db6f19: mov r13, qword ptr [rbp - 0x70]
    r13 = v3157;

    // 0x141db6f1d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5986;

    // 0x141db6f25: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6162;

    // 0x141db6f31: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5084;

    // 0x141db6f4d: setne dil
    rdi = t211;

    // 0x141db6f51: or dil, cl
    rdi = t211;

    // 0x141db6f54: and dil, r15b
    rdi = t212;

    // 0x141db6f5b: or rdi, r10
    rdi = v6156;

    // 0x141db6f5e: mov rsi, r10
    rsi = v6156;

    // 0x141db6f61: imul rdi, r8
    rdi = t213;

    // 0x141db6f72: add r8, rdi
    r8 = t214;

    // 0x141db6f7f: mov r10, qword ptr [rbp - 0x90]
    r10 = v3902;

    // 0x141db6f86: mov rdi, r10
    rdi = v6679;

    // 0x141db6f89: and rdi, rax
    rdi = t215;

    // 0x141db6f8c: lea r9, [r10 + 8]
    r9 = t216;

    // 0x141db6f90: and r9, rax
    r9 = t217;

    // 0x141db6f93: mov rax, r10
    rax = v6679;

    // 0x141db6f96: shr rax, 0x28
    rax = t218;

    // 0x141db6f9d: adc eax, 0
    rax = t219;

    // 0x141db6fa7: shl rax, 0x28
    rax = t220;

    // 0x141db6fab: or rax, r9
    rax = t221;

    // 0x141db6fb8: imul rdi, rax
    rdi = t222;

    // 0x141db6fc6: imul r8, rax
    r8 = t223;

    // 0x141db6fca: add r8, r10
    r8 = t224;

    // 0x141db6fcd: imul r8, qword ptr [rbp - 0x50]
    r8 = t225;

    // 0x141db6fd2: add r8, rdi
    r8 = t226;

    // 0x141db6fdc: mov rax, qword ptr [rbp - 0xd0]
    rax = v5099;

    // 0x141db6ff4: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5179;

    // 0x141db6ffb: imul rax, rcx
    rax = t227;

    // 0x141db6fff: lea r8, [rcx + r11]
    r8 = t228;

    // 0x141db700d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5451;

    // 0x141db7014: mov r14, qword ptr [rbp - 0x38]
    r14 = v4099;

    // 0x141db7018: imul r10, r14
    r10 = t229;

    // 0x141db7026: mov r12, qword ptr [rbp - 0xb8]
    r12 = v5567;

    // 0x141db703b: add rdi, r9
    rdi = v6842;

    // 0x141db703e: imul rdi, r14
    rdi = t230;

    // 0x141db7042: imul r14, r8
    r14 = t231;

    // 0x141db7046: add rbx, r14
    rbx = t232;

    // 0x141db7049: sub r11, r14
    r11 = t233;

    // 0x141db704c: add rax, r11
    rax = t234;

    // 0x141db704f: mov r15, qword ptr [rbp - 0x10]
    r15 = v4212;

    // 0x141db7053: imul rax, r15
    rax = t235;

    // 0x141db7057: add r14, rax
    r14 = t236;

    // 0x141db705a: sub r8, r14
    r8 = t237;

    // 0x141db705d: imul r8, qword ptr [rbp - 0x60]
    r8 = v6898;

    // 0x141db7077: add r14, r11
    r14 = t238;

    // 0x141db707a: sub r14, r8
    r14 = t239;

    // 0x141db707d: sub r14, rax
    r14 = t240;

    // 0x141db708a: add rdx, r14
    rdx = t241;

    // 0x141db708d: imul rdx, rsi
    rdx = t242;

    // 0x141db7091: add rax, rbx
    rax = t243;

    // 0x141db7094: add rax, r8
    rax = t244;

    // 0x141db7097: add rax, rdx
    rax = t245;

    // 0x141db70a1: add r10, rcx
    r10 = t246;

    // 0x141db70a4: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5638;

    // 0x141db70ab: sub rcx, r10
    rcx = t247;

    // 0x141db70b8: add rax, rcx
    rax = t248;

    // 0x141db70bb: imul rax, r15
    rax = t249;

    // 0x141db70bf: add rax, r10
    rax = t250;

    // 0x141db70cc: sub rdx, rax
    rdx = t251;

    // 0x141db70cf: add rax, qword ptr [rbp - 0x28]
    rax = t252;

    // 0x141db70dd: add rsi, rax
    rsi = t253;

    // 0x141db70e0: mov r8, qword ptr [rbp - 0x78]
    r8 = v4440;

    // 0x141db70e4: imul rdx, r8
    rdx = v7042;

    // 0x141db70e8: add rsi, rdx
    rsi = t254;

    // 0x141db7100: sub r9, rdi
    r9 = t255;

    // 0x141db710d: add rdx, r9
    rdx = t256;

    // 0x141db7110: imul rdx, r15
    rdx = t257;

    // 0x141db7114: sub r9, rdx
    r9 = t258;

    // 0x141db7121: add rsi, r9
    rsi = t259;

    // 0x141db7124: imul rsi, r8
    rsi = v7131;

    // 0x141db7128: sub r9, rsi
    r9 = t260;

    // 0x141db7135: add r8, r9
    r8 = t261;

    // 0x141db713d: sub r9, r8
    r9 = v7143;

    // 0x141db714a: add r10, r9
    r10 = t262;

    // 0x141db714d: imul r10, qword ptr [rbp - 0x88]
    r10 = v7175;

    // 0x141db7155: sub r9, r10
    r9 = t263;

    // 0x141db7162: add r11, r9
    r11 = t264;

    // 0x141db7165: imul r11, qword ptr [rbp - 0x18]
    r11 = t265;

    // 0x141db716a: add rax, qword ptr [rbp - 0xf8]
    rax = v3458;

    // 0x141db7171: add rax, rdi
    rax = t266;

    // 0x141db7174: add rax, rdx
    rax = t267;

    // 0x141db7177: add rax, rsi
    rax = t268;

    // 0x141db717a: add rax, r8
    rax = v7233;

    // 0x141db717d: add rax, r10
    rax = t269;

    // 0x141db7180: add rax, r11
    rax = t270;

    // 0x141db718d: add rdx, rax
    rdx = t271;

    // 0x141db7190: add rdx, qword ptr [rbp - 0x20]
    rdx = t272;

    // 0x141db7194: mov r12, r13
    r12 = v6554;

    // 0x141db719e: pop rbp
    rbp = v2057;

    // 0x1403e35ea: mov rsp, r12
    rsp = v7283;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6569;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6224;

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
    rsi = v6593;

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
    rax = v6356;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6499;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6669;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6774;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6793;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6981;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e35fa: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t273;
    *(uint8_t*)0x7fff001fee4e = t274;
    *(uint8_t*)0x7fff001fee4d = t275;
    *(uint8_t*)0x7fff001fee4c = t276;
    *(uint8_t*)0x7fff001fee4b = t277;
    *(uint8_t*)0x7fff001fee4a = t278;
    *(uint8_t*)0x7fff001fee49 = t279;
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
    *(uint8_t*)0x7fff001fee77 = t280;
    *(uint8_t*)0x7fff001fee76 = t281;
    *(uint8_t*)0x7fff001fee75 = t282;
    *(uint8_t*)0x7fff001fee74 = t283;
    *(uint8_t*)0x7fff001fee73 = t284;
    *(uint8_t*)0x7fff001fee72 = t285;
    *(uint8_t*)0x7fff001fee71 = t286;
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
    *(uint8_t*)0x7fff001fee97 = t287;
    *(uint8_t*)0x7fff001fee96 = t288;
    *(uint8_t*)0x7fff001fee95 = t289;
    *(uint8_t*)0x7fff001fee94 = t290;
    *(uint8_t*)0x7fff001fee93 = t291;
    *(uint8_t*)0x7fff001fee92 = t292;
    *(uint8_t*)0x7fff001fee91 = t293;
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
    *(uint8_t*)0x7fff001feecf = t294;
    *(uint8_t*)0x7fff001feece = t295;
    *(uint8_t*)0x7fff001feecd = t296;
    *(uint8_t*)0x7fff001feecc = t297;
    *(uint8_t*)0x7fff001feecb = t298;
    *(uint8_t*)0x7fff001feeca = t299;
    *(uint8_t*)0x7fff001feec9 = t300;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t301;
    *(uint8_t*)0x7fff001fee26 = t302;
    *(uint8_t*)0x7fff001fee25 = t303;
    *(uint8_t*)0x7fff001fee24 = t304;
    *(uint8_t*)0x7fff001fee23 = t305;
    *(uint8_t*)0x7fff001fee22 = t306;
    *(uint8_t*)0x7fff001fee21 = t307;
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
    *(uint8_t*)0x7fff001fef2f = t308;
    *(uint8_t*)0x7fff001fef2e = t309;
    *(uint8_t*)0x7fff001fef2d = t310;
    *(uint8_t*)0x7fff001fef2c = t311;
    *(uint8_t*)0x7fff001fef2b = t312;
    *(uint8_t*)0x7fff001fef2a = t313;
    *(uint8_t*)0x7fff001fef29 = t314;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t315;
    *(uint8_t*)0x7fff001fef3e = t316;
    *(uint8_t*)0x7fff001fef3d = t317;
    *(uint8_t*)0x7fff001fef3c = t318;
    *(uint8_t*)0x7fff001fef3b = t319;
    *(uint8_t*)0x7fff001fef3a = t320;
    *(uint8_t*)0x7fff001fef39 = t321;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t322;
    *(uint8_t*)0x7fff001fef46 = t323;
    *(uint8_t*)0x7fff001fef45 = t324;
    *(uint8_t*)0x7fff001fef44 = t325;
    *(uint8_t*)0x7fff001fef43 = t326;
    *(uint8_t*)0x7fff001fef42 = t327;
    *(uint8_t*)0x7fff001fef41 = t328;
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
    *(uint8_t*)0x7fff001fef67 = t329;
    *(uint8_t*)0x7fff001fef66 = t330;
    *(uint8_t*)0x7fff001fef65 = t331;
    *(uint8_t*)0x7fff001fef64 = t332;
    *(uint8_t*)0x7fff001fef63 = t333;
    *(uint8_t*)0x7fff001fef62 = t334;
    *(uint8_t*)0x7fff001fef61 = t335;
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
    *(uint8_t*)0x7fff001fef97 = t336;
    *(uint8_t*)0x7fff001fef96 = t337;
    *(uint8_t*)0x7fff001fef95 = t338;
    *(uint8_t*)0x7fff001fef94 = t339;
    *(uint8_t*)0x7fff001fef93 = t340;
    *(uint8_t*)0x7fff001fef92 = t341;
    *(uint8_t*)0x7fff001fef91 = t342;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t343;
    *(uint8_t*)0x7fff001fef9e = t344;
    *(uint8_t*)0x7fff001fef9d = t345;
    *(uint8_t*)0x7fff001fef9c = t346;
    *(uint8_t*)0x7fff001fef9b = t347;
    *(uint8_t*)0x7fff001fef9a = t348;
    *(uint8_t*)0x7fff001fef99 = t349;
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
    *(uint8_t*)0x7fff001fefb7 = t350;
    *(uint8_t*)0x7fff001fefb6 = t351;
    *(uint8_t*)0x7fff001fefb5 = t352;
    *(uint8_t*)0x7fff001fefb4 = t353;
    *(uint8_t*)0x7fff001fefb3 = t354;
    *(uint8_t*)0x7fff001fefb2 = t355;
    *(uint8_t*)0x7fff001fefb1 = t356;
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

    // 0x1403ea9fc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14136b982: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14136b993: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141db62b0: push rbp
    *(uint8_t*)0x7fff001fee37 = t329;
    *(uint8_t*)0x7fff001fee36 = t330;
    *(uint8_t*)0x7fff001fee35 = t331;
    *(uint8_t*)0x7fff001fee34 = t332;
    *(uint8_t*)0x7fff001fee33 = t333;
    *(uint8_t*)0x7fff001fee32 = t334;
    *(uint8_t*)0x7fff001fee31 = t335;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141db62dc: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x8694782e1874be81;

    // 0x141db62e2: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2820;

    // 0x141db62f2: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x8694782e1874be82;

    // 0x141db62ff: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2852;

    // 0x141db6315: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v2867;

    // 0x141db633c: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x2244938c0d469d1e;

    // 0x141db6346: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2929;

    // 0x141db6362: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0xbe;
    *(uint8_t*)0x7fff001fee06 = 0x13;
    *(uint8_t*)0x7fff001fee05 = 0xef;
    *(uint8_t*)0x7fff001fee04 = 0xc5;
    *(uint8_t*)0x7fff001fee03 = 0xf5;
    *(uint8_t*)0x7fff001fee02 = 0x95;
    *(uint8_t*)0x7fff001fee01 = 0x2;
    *(uint64_t*)0x7fff001fee00 = v2850;

    // 0x141db6386: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3014;

    // 0x141db63a1: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2944;

    // 0x141db6425: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141db642e: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141db6472: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141db647c: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141db6490: cmp r13d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141db649e: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141db64bb: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3458;

    // 0x141db64e0: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xc0;
    *(uint8_t*)0x7fff001fed46 = 0xb8;
    *(uint8_t*)0x7fff001fed45 = 0x35;
    *(uint8_t*)0x7fff001fed44 = 0x9e;
    *(uint8_t*)0x7fff001fed43 = 0xe;
    *(uint8_t*)0x7fff001fed42 = 0x82;
    *(uint8_t*)0x7fff001fed41 = 0xa9;
    *(uint64_t*)0x7fff001fed40 = v3503;

    // 0x141db6511: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v3157;

    // 0x141db651d: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3578;

    // 0x141db660c: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3865;

    // 0x141db669a: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t357;
    *(uint8_t*)0x7fff001feda6 = t358;
    *(uint8_t*)0x7fff001feda5 = t359;
    *(uint8_t*)0x7fff001feda4 = t360;
    *(uint8_t*)0x7fff001feda3 = t361;
    *(uint8_t*)0x7fff001feda2 = t362;
    *(uint8_t*)0x7fff001feda1 = t363;
    *(uint64_t*)0x7fff001feda0 = v3902;

    // 0x141db66d4: and r10d, r14d
    *(bytes<0>*)<sym> = t364;

    // 0x141db66d7: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t365;
    *(uint8_t*)0x7fff001fedfe = t366;
    *(uint8_t*)0x7fff001fedfd = t367;
    *(uint8_t*)0x7fff001fedfc = t368;
    *(uint8_t*)0x7fff001fedfb = t369;
    *(uint8_t*)0x7fff001fedfa = t370;
    *(uint8_t*)0x7fff001fedf9 = t371;
    *(uint64_t*)0x7fff001fedf8 = v4099;

    // 0x141db671f: cmp r11, rax
    *(bytes<0>*)<sym> = t372;

    // 0x141db672a: movzx eax, dl
    *(bytes<0>*)<sym> = t373;
    *(bytes<0>*)<sym> = t374;

    // 0x141db672d: and ecx, eax
    *(bytes<0>*)<sym> = t375;

    // 0x141db672f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t376;
    *(uint8_t*)0x7fff001fee26 = t377;
    *(uint8_t*)0x7fff001fee25 = t378;
    *(uint8_t*)0x7fff001fee24 = t379;
    *(uint8_t*)0x7fff001fee23 = t380;
    *(uint8_t*)0x7fff001fee22 = t381;
    *(uint8_t*)0x7fff001fee21 = t382;
    *(uint64_t*)0x7fff001fee20 = v4212;

    // 0x141db6743: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x3a1499ef343e17ce;

    // 0x141db67fa: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x5b;
    *(uint8_t*)0x7fff001fed4e = 0xf7;
    *(uint8_t*)0x7fff001fed4d = 0xfd;
    *(uint8_t*)0x7fff001fed4c = 0x7e;
    *(uint8_t*)0x7fff001fed4b = 0xef;
    *(uint8_t*)0x7fff001fed4a = 0x7f;
    *(uint8_t*)0x7fff001fed49 = 0xef;
    *(uint64_t*)0x7fff001fed48 = v4447;

    // 0x141db6842: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x4d;
    *(uint8_t*)0x7fff001fed56 = 0x36;
    *(uint8_t*)0x7fff001fed55 = 0xc0;
    *(uint8_t*)0x7fff001fed54 = 0x85;
    *(uint8_t*)0x7fff001fed53 = 0x33;
    *(uint8_t*)0x7fff001fed52 = 0x7a;
    *(uint8_t*)0x7fff001fed51 = 0x20;
    *(uint64_t*)0x7fff001fed50 = v4534;

    // 0x141db68c1: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t383;
    *(uint8_t*)0x7fff001fedf6 = t384;
    *(uint8_t*)0x7fff001fedf5 = t385;
    *(uint8_t*)0x7fff001fedf4 = t386;
    *(uint8_t*)0x7fff001fedf3 = t387;
    *(uint8_t*)0x7fff001fedf2 = t388;
    *(uint8_t*)0x7fff001fedf1 = t389;
    *(uint64_t*)0x7fff001fedf0 = v3601;

    // 0x141db6952: and eax, r14d
    *(bytes<0>*)<sym> = t390;

    // 0x141db6955: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t391;
    *(uint8_t*)0x7fff001fee1e = t392;
    *(uint8_t*)0x7fff001fee1d = t393;
    *(uint8_t*)0x7fff001fee1c = t394;
    *(uint8_t*)0x7fff001fee1b = t395;
    *(uint8_t*)0x7fff001fee1a = t396;
    *(uint8_t*)0x7fff001fee19 = t397;
    *(uint64_t*)0x7fff001fee18 = v4858;

    // 0x141db695d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4876;

    // 0x141db696d: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4440;

    // 0x141db697b: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t398;
    *(uint8_t*)0x7fff001fed86 = t399;
    *(uint8_t*)0x7fff001fed85 = t400;
    *(uint8_t*)0x7fff001fed84 = t401;
    *(uint8_t*)0x7fff001fed83 = t402;
    *(uint8_t*)0x7fff001fed82 = t403;
    *(uint8_t*)0x7fff001fed81 = t404;
    *(uint64_t*)0x7fff001fed80 = v4891;

    // 0x141db6982: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4565;

    // 0x141db6995: test rdi, rdi
    *(bytes<0>*)<sym> = v3824;

    // 0x141db699f: and r13d, eax
    *(bytes<0>*)<sym> = t405;

    // 0x141db69ac: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5007;

    // 0x141db69b6: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t406;
    *(uint8_t*)0x7fff001fede6 = t407;
    *(uint8_t*)0x7fff001fede5 = t408;
    *(uint8_t*)0x7fff001fede4 = t409;
    *(uint8_t*)0x7fff001fede3 = t410;
    *(uint8_t*)0x7fff001fede2 = t411;
    *(uint8_t*)0x7fff001fede1 = t412;
    *(uint64_t*)0x7fff001fede0 = v5032;

    // 0x141db69fc: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t413;
    *(uint8_t*)0x7fff001fed6e = t414;
    *(uint8_t*)0x7fff001fed6d = t415;
    *(uint8_t*)0x7fff001fed6c = t416;
    *(uint8_t*)0x7fff001fed6b = t417;
    *(uint8_t*)0x7fff001fed6a = t418;
    *(uint8_t*)0x7fff001fed69 = t419;
    *(uint64_t*)0x7fff001fed68 = v5084;

    // 0x141db6a0b: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t420;
    *(uint8_t*)0x7fff001fed66 = t421;
    *(uint8_t*)0x7fff001fed65 = t422;
    *(uint8_t*)0x7fff001fed64 = t423;
    *(uint8_t*)0x7fff001fed63 = t424;
    *(uint8_t*)0x7fff001fed62 = t425;
    *(uint8_t*)0x7fff001fed61 = t426;
    *(uint64_t*)0x7fff001fed60 = v5099;

    // 0x141db6a15: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xf;
    *(uint8_t*)0x7fff001fee0e = 0x6e;
    *(uint8_t*)0x7fff001fee0d = 0x5f;
    *(uint8_t*)0x7fff001fee0c = 0xd6;
    *(uint8_t*)0x7fff001fee0b = 0x7c;
    *(uint8_t*)0x7fff001fee0a = 0x93;
    *(uint8_t*)0x7fff001fee09 = 0x74;
    *(uint64_t*)0x7fff001fee08 = v5114;

    // 0x141db6a1d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t427;
    *(uint8_t*)0x7fff001fed9e = t428;
    *(uint8_t*)0x7fff001fed9d = t429;
    *(uint8_t*)0x7fff001fed9c = t430;
    *(uint8_t*)0x7fff001fed9b = t431;
    *(uint8_t*)0x7fff001fed9a = t432;
    *(uint8_t*)0x7fff001fed99 = t433;
    *(uint64_t*)0x7fff001fed98 = v5127;

    // 0x141db6a28: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t434;
    *(uint8_t*)0x7fff001fed8e = t435;
    *(uint8_t*)0x7fff001fed8d = t436;
    *(uint8_t*)0x7fff001fed8c = t437;
    *(uint8_t*)0x7fff001fed8b = t438;
    *(uint8_t*)0x7fff001fed8a = t439;
    *(uint8_t*)0x7fff001fed89 = t440;
    *(uint64_t*)0x7fff001fed88 = v5140;

    // 0x141db6a36: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t441;
    *(uint8_t*)0x7fff001fedde = t442;
    *(uint8_t*)0x7fff001feddd = t443;
    *(uint8_t*)0x7fff001feddc = t444;
    *(uint8_t*)0x7fff001feddb = t445;
    *(uint8_t*)0x7fff001fedda = t446;
    *(uint8_t*)0x7fff001fedd9 = t447;
    *(uint64_t*)0x7fff001fedd8 = v5153;

    // 0x141db6a41: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t448;
    *(uint8_t*)0x7fff001fed76 = t449;
    *(uint8_t*)0x7fff001fed75 = t450;
    *(uint8_t*)0x7fff001fed74 = t451;
    *(uint8_t*)0x7fff001fed73 = t452;
    *(uint8_t*)0x7fff001fed72 = t453;
    *(uint8_t*)0x7fff001fed71 = t454;
    *(uint64_t*)0x7fff001fed70 = v5166;

    // 0x141db6a4f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t455;
    *(uint8_t*)0x7fff001fed5e = t456;
    *(uint8_t*)0x7fff001fed5d = t457;
    *(uint8_t*)0x7fff001fed5c = t458;
    *(uint8_t*)0x7fff001fed5b = t459;
    *(uint8_t*)0x7fff001fed5a = t460;
    *(uint8_t*)0x7fff001fed59 = t461;
    *(uint64_t*)0x7fff001fed58 = v5179;

    // 0x141db6a68: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0xc0;
    *(uint8_t*)0x7fff001ff00e = 0xb8;
    *(uint8_t*)0x7fff001ff00d = 0x35;
    *(uint8_t*)0x7fff001ff00c = 0x9e;
    *(uint8_t*)0x7fff001ff00b = 0xe;
    *(uint8_t*)0x7fff001ff00a = 0x82;
    *(uint8_t*)0x7fff001ff009 = 0xa9;
    *(uint64_t*)0x7fff001ff008 = v5196;

    // 0x141db6b4d: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0xfa;
    *(uint8_t*)0x7fff001fedee = 0x29;
    *(uint8_t*)0x7fff001feded = 0xb0;
    *(uint8_t*)0x7fff001fedec = 0x7d;
    *(uint8_t*)0x7fff001fedeb = 0x9c;
    *(uint8_t*)0x7fff001fedea = 0x5a;
    *(uint8_t*)0x7fff001fede9 = 0xd0;
    *(uint64_t*)0x7fff001fede8 = v5451;

    // 0x141db6ba1: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc9ecd185bed1e784;

    // 0x141db6bb2: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5567;

    // 0x141db6bef: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t462;
    *(uint8_t*)0x7fff001fed96 = t463;
    *(uint8_t*)0x7fff001fed95 = t464;
    *(uint8_t*)0x7fff001fed94 = t465;
    *(uint8_t*)0x7fff001fed93 = t466;
    *(uint8_t*)0x7fff001fed92 = t467;
    *(uint8_t*)0x7fff001fed91 = t468;
    *(uint64_t*)0x7fff001fed90 = v5638;

    // 0x141db6c35: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x3a1499ef343e17cd;

    // 0x141db6c38: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141db6d16: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t469;
    *(uint8_t*)0x7fff001fee16 = t470;
    *(uint8_t*)0x7fff001fee15 = t471;
    *(uint8_t*)0x7fff001fee14 = t472;
    *(uint8_t*)0x7fff001fee13 = t473;
    *(uint8_t*)0x7fff001fee12 = t474;
    *(uint8_t*)0x7fff001fee11 = t475;
    *(uint64_t*)0x7fff001fee10 = v5986;

    // 0x141db6da1: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t476;
    *(uint8_t*)0x7fff001fedf6 = t477;
    *(uint8_t*)0x7fff001fedf5 = t478;
    *(uint8_t*)0x7fff001fedf4 = t479;
    *(uint8_t*)0x7fff001fedf3 = t480;
    *(uint8_t*)0x7fff001fedf2 = t481;
    *(uint8_t*)0x7fff001fedf1 = t482;
    *(uint64_t*)0x7fff001fedf0 = v6162;

    // 0x141db6f21: mov qword ptr [r13], rsi
    *(uint8_t*)0x7fff001fee47 = t483;
    *(uint8_t*)0x7fff001fee46 = t484;
    *(uint8_t*)0x7fff001fee45 = t485;
    *(uint8_t*)0x7fff001fee44 = t486;
    *(uint8_t*)0x7fff001fee43 = t487;
    *(uint8_t*)0x7fff001fee42 = t488;
    *(uint8_t*)0x7fff001fee41 = t489;
    *(uint64_t*)0x7fff001fee40 = v6556;

    // 0x141db6f29: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t490;
    *(uint8_t*)0x7fff001fee4e = t491;
    *(uint8_t*)0x7fff001fee4d = t492;
    *(uint8_t*)0x7fff001fee4c = t493;
    *(uint8_t*)0x7fff001fee4b = t494;
    *(uint8_t*)0x7fff001fee4a = t495;
    *(uint8_t*)0x7fff001fee49 = t496;
    *(uint64_t*)0x7fff001fee48 = v6569;

    // 0x141db6f2d: mov qword ptr [r13 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t497;
    *(uint8_t*)0x7fff001fee76 = t498;
    *(uint8_t*)0x7fff001fee75 = t499;
    *(uint8_t*)0x7fff001fee74 = t500;
    *(uint8_t*)0x7fff001fee73 = t501;
    *(uint8_t*)0x7fff001fee72 = t502;
    *(uint8_t*)0x7fff001fee71 = t503;
    *(uint64_t*)0x7fff001fee70 = v6224;

    // 0x141db6f38: mov qword ptr [r13 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t504;
    *(uint8_t*)0x7fff001feece = t505;
    *(uint8_t*)0x7fff001feecd = t506;
    *(uint8_t*)0x7fff001feecc = t507;
    *(uint8_t*)0x7fff001feecb = t508;
    *(uint8_t*)0x7fff001feeca = t509;
    *(uint8_t*)0x7fff001feec9 = t510;
    *(uint64_t*)0x7fff001feec8 = v6593;

    // 0x141db6f3f: mov qword ptr [r13 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t511;
    *(uint8_t*)0x7fff001fef36 = t512;
    *(uint8_t*)0x7fff001fef35 = t513;
    *(uint8_t*)0x7fff001fef34 = t514;
    *(uint8_t*)0x7fff001fef33 = t515;
    *(uint8_t*)0x7fff001fef32 = t516;
    *(uint8_t*)0x7fff001fef31 = t517;
    *(uint64_t*)0x7fff001fef30 = v6356;

    // 0x141db6f46: mov qword ptr [r13 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t518;
    *(uint8_t*)0x7fff001fef46 = t519;
    *(uint8_t*)0x7fff001fef45 = t520;
    *(uint8_t*)0x7fff001fef44 = t521;
    *(uint8_t*)0x7fff001fef43 = t522;
    *(uint8_t*)0x7fff001fef42 = t523;
    *(uint8_t*)0x7fff001fef41 = t524;
    *(uint64_t*)0x7fff001fef40 = v6499;

    // 0x141db6f9a: cmp r9, rdi
    *(bytes<0>*)<sym> = t525;

    // 0x141db6f9d: adc eax, 0
    *(bytes<0>*)<sym> = t526;

    // 0x141db6fa0: mov qword ptr [r13 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t527;
    *(uint8_t*)0x7fff001fef66 = t528;
    *(uint8_t*)0x7fff001fef65 = t529;
    *(uint8_t*)0x7fff001fef64 = t530;
    *(uint8_t*)0x7fff001fef63 = t531;
    *(uint8_t*)0x7fff001fef62 = t532;
    *(uint8_t*)0x7fff001fef61 = t533;
    *(uint64_t*)0x7fff001fef60 = v6669;

    // 0x141db6fd5: mov qword ptr [r13 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t534;
    *(uint8_t*)0x7fff001fef96 = t535;
    *(uint8_t*)0x7fff001fef95 = t536;
    *(uint8_t*)0x7fff001fef94 = t537;
    *(uint8_t*)0x7fff001fef93 = t538;
    *(uint8_t*)0x7fff001fef92 = t539;
    *(uint8_t*)0x7fff001fef91 = t540;
    *(uint64_t*)0x7fff001fef90 = v6774;

    // 0x141db6fe3: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t541;
    *(uint8_t*)0x7fff001fef9e = t542;
    *(uint8_t*)0x7fff001fef9d = t543;
    *(uint8_t*)0x7fff001fef9c = t544;
    *(uint8_t*)0x7fff001fef9b = t545;
    *(uint8_t*)0x7fff001fef9a = t546;
    *(uint8_t*)0x7fff001fef99 = t547;
    *(uint64_t*)0x7fff001fef98 = v6793;

    // 0x141db709a: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t548;
    *(uint8_t*)0x7fff001fefb6 = t549;
    *(uint8_t*)0x7fff001fefb5 = t550;
    *(uint8_t*)0x7fff001fefb4 = t551;
    *(uint8_t*)0x7fff001fefb3 = t552;
    *(uint8_t*)0x7fff001fefb2 = t553;
    *(uint8_t*)0x7fff001fefb1 = t554;
    *(uint64_t*)0x7fff001fefb0 = v6981;

    // 0x141db70eb: mov qword ptr [r13 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t555;
    *(uint8_t*)0x7fff001fefde = t556;
    *(uint8_t*)0x7fff001fefdd = t557;
    *(uint8_t*)0x7fff001fefdc = t558;
    *(uint8_t*)0x7fff001fefdb = t559;
    *(uint8_t*)0x7fff001fefda = t560;
    *(uint8_t*)0x7fff001fefd9 = t561;
    *(uint64_t*)0x7fff001fefd8 = v7074;

    // 0x1403e35ed: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x35;
    *(uint64_t*)0x7fff001fee38 = 0x1403e35f2;

    // 0x1403e35fa: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x35;
    *(uint64_t*)0x7fff001feff8 = 0x1403e35fe;

    // 0xc0b8359e0e82a9d2: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t562;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t562;

    // 0xc0b8359e0e82a9d4: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t563;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t563;

    // 0xc0b8359e0e82a9d6: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t564;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t564;

    // 0xc0b8359e0e82a9d8: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t565;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t565;

    // 0xc0b8359e0e82a9da: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t566;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t566;

    // 0xc0b8359e0e82a9dc: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t567;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t567;

    // 0xc0b8359e0e82a9de: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t568;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t568;

    // 0xc0b8359e0e82a9e0: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t569;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t569;

    // 0xc0b8359e0e82a9e2: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t570;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t570;

    // 0xc0b8359e0e82a9e4: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t571;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t571;

    // 0xc0b8359e0e82a9e6: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t572;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t572;

    // 0xc0b8359e0e82a9e8: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t573;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t573;

    // 0xc0b8359e0e82a9ea: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t574;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t574;

    // 0xc0b8359e0e82a9ec: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t575;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t575;

    // 0xc0b8359e0e82a9ee: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t576;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t576;

    // 0xc0b8359e0e82a9f0: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t577;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t577;

    // 0xc0b8359e0e82a9f2: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t578;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t578;

    // 0xc0b8359e0e82a9f4: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t579;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t579;

    // 0xc0b8359e0e82a9f6: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t580;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t580;

    // 0xc0b8359e0e82a9f8: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t581;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t581;

    // 0xc0b8359e0e82a9fa: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t582;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t582;

    // 0xc0b8359e0e82a9fc: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t583;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t583;

    // 0xc0b8359e0e82a9fe: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t584;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t584;

    // 0xc0b8359e0e82aa00: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t585;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t585;

    // 0xc0b8359e0e82aa02: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t586;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t586;

    // 0xc0b8359e0e82aa04: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t587;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t587;

    // 0xc0b8359e0e82aa06: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t588;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t588;

    // 0xc0b8359e0e82aa08: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t589;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t589;

    // 0xc0b8359e0e82aa0a: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t590;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t590;

    // 0xc0b8359e0e82aa0c: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t591;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t591;

    // 0xc0b8359e0e82aa0e: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t592;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t592;

    // 0xc0b8359e0e82aa10: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t593;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t593;

    // 0xc0b8359e0e82aa12: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t594;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t594;

    // 0xc0b8359e0e82aa14: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t595;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t595;

    // 0xc0b8359e0e82aa16: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t596;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t596;

    // 0xc0b8359e0e82aa18: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t597;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t597;

    // 0xc0b8359e0e82aa1a: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t598;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t598;

    // 0xc0b8359e0e82aa1c: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t599;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t599;

    // 0xc0b8359e0e82aa1e: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t600;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t600;

    // 0xc0b8359e0e82aa20: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t601;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t601;

    // 0xc0b8359e0e82aa22: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t602;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t602;

    // 0xc0b8359e0e82aa24: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t603;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t603;

    // 0xc0b8359e0e82aa26: add byte ptr [rax], al
    *(uint8_t*)0xc0b8359e0e82a9d2 = t604;
    *(uint8_t*)0xc0b8359e0e82a9d2 = t604;
```
