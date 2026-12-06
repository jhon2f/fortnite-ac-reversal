# Devirtualized pseudocode — chain driver_14047815f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047815f` |
| seed | `0x722c22265f8537db` |
| insns_emulated | `4000` |
| expected_insns | `701` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x49fba3c54a80b27c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1846 |
| raw mem_writes | 6176 |
| stmts after lifting | 4260 |
| constant-only writes before fold | 2400 |
| constant-only writes after fold  | 2400 |
| byte-stores coalesced | 233 |
| stmts killed by DCE | 1819 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.73 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001fef38
   rdx = 0x7fff001fef34
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feef8
   rip = 0x49fba3c54a80b27e
```

## CSE common sub-expressions

```
    t1 = (v3824 ^ v3820)
    t2 = (v3826 * v3820)
    t3 = (v3837 >> 0x3c)
    t4 = (v3846 >> 0x20)
    t5 = (v3848 >> (zext<64>(extract<7:0>(v3839)) & 0x3f))
    t6 = (v3864 ^ v3862)
    t7 = (v3868 * v3862)
    t8 = (v3879 >> 0x3c)
    t9 = (v3888 >> 0x20)
   t10 = (v3890 >> (zext<64>(extract<7:0>(v3881)) & 0x3f))
   t11 = (v3855 ^ v3833)
   t12 = (v3904 * v3820)
   t13 = (v3897 ^ v3875)
   t14 = (v3915 * v3862)
   t15 = (v3911 ^ v3922)
   t16 = (v3933 + v3926)
   t17 = (v3945 ^ v3943)
   t18 = (v3947 * v3943)
   t19 = (v3958 >> 0x3c)
   t20 = (v3967 >> 0x20)
   t21 = (v3969 >> (zext<64>(extract<7:0>(v3960)) & 0x3f))
   t22 = (v3976 ^ v3954)
   t23 = (v3983 * v3943)
   t24 = (v3990 ^ v3922)
   t25 = (v4001 ^ v3994)
   t26 = (v4012 ^ v4010)
   t27 = (v4014 * v4010)
   t28 = (v4025 >> 0x3c)
   t29 = (v4034 >> 0x20)
   t30 = (v4036 >> (zext<64>(extract<7:0>(v4027)) & 0x3f))
   t31 = (v4043 ^ v4021)
   t32 = (v4050 * v4010)
   t33 = (v4057 ^ v3922)
   t34 = (v4068 ^ v4061)
   t35 = (v4070 | v4003)
   t36 = concat(0x0, ((v4089 == 1) ? 0x1 : 0x0))
   t37 = (v4095 ^ v4093)
   t38 = (v4097 * v4093)
   t39 = (v4108 >> 0x3c)
   t40 = (v4117 >> 0x20)
   t41 = (v4119 >> (zext<64>(extract<7:0>(v4110)) & 0x3f))
   t42 = (v4126 ^ v4104)
   t43 = (v4133 * v4093)
   t44 = (v4140 ^ v3922)
   t45 = concat(0x0, ((v4159 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4165)
   t47 = (v3935 * v4166)
   t48 = (v4188 - v4184)
   t49 = (v4336 - v4244)
   t50 = (v4650 - v4244)
   t51 = (v4679 + v4671)
   t52 = (v4771 - v4244)
   t53 = (v4839 + v4789)
   t54 = (v5037 - v5029)
   t55 = (v5233 - v4244)
   t56 = (v5277 + v5269)
   t57 = (v5029 + v2792)
   t58 = (v5303 + v5295)
   t59 = (v5439 * v5441)
   t60 = (v5447 * v5441)
   t61 = (v5449 + v5462)
   t62 = (v5489 + v5481)
   t63 = (v5524 + v5516)
   t64 = (v5557 + v5549)
   t65 = (v5462 + v5582)
   t66 = (v5623 + v5615)
   t67 = (v5656 * v5658)
   t68 = (v5707 - v5658)
   t69 = (v5717 * v5709)
   t70 = -(v5658)
   t71 = (v5727 - v5719)
   t72 = (v5709 - v5719)
   t73 = (v5719 + v5658)
   t74 = (v5455 * v5777)
   t75 = -(v5789)
   t76 = (v5777 - v5828)
   t77 = (v5922 - v5915)
   t78 = (v5932 + v5924)
   t79 = (v5934 * v5952)
   t80 = (v5984 - v5982)
   t81 = (v5986 * v5952)
   t82 = (v5994 + v5982)
   t83 = -(v6036)
   t84 = (v5443 + v2983)
   t85 = (v6222 + v5317)
   t86 = (v6238 + v6230)
   t87 = (v6426 * v6424)
   t88 = (v6432 >> 0x20)
   t89 = (v6441 >> 0x3c)
   t90 = (v6434 >> (zext<64>(extract<7:0>(v6443)) & 0x3f))
   t91 = (v7248 & v7246)
   t92 = (0x10 + v7231)
   t93 = (v7257 & v7246)
   t94 = (v7231 >> 0x28)
   t95 = zext<?>(v7281)
   t96 = (v7282 << 0x28)
   t97 = (v7292 | v7259)
   t98 = (v7356 - v7299)
   t99 = (v7439 - v7299)
  t100 = (v7441 + v7432)
  t101 = (v7299 + v7366)
  t102 = (v7449 - v7366)
  t103 = (v7473 + v7465)
  t104 = (v7834 - v7617)
  t105 = (v8001 - v7617)
  t106 = (v8003 + v7956)
  t107 = (v8041 - v8051)
  t108 = (v8063 + v8055)
  t109 = (v7836 - v8051)
  t110 = (v8051 + v7617)
  t111 = (v8081 + v8083)
  t112 = (v8073 - v8083)
  t113 = -(v8788)
  t114 = (v8790 & v8779)
  t115 = -(v7617)
  t116 = (v8822 >> 0x28)
  t117 = zext<?>(v8841)
  t118 = zext<?>(v8850)
  t119 = (v8807 & v8779)
  t120 = zext<?>(v8874)
  t121 = (v8875 << 0x28)
  t122 = (v8883 | v8859)
  t123 = (v8899 ^ v8897)
  t124 = (v8901 * v8897)
  t125 = (v8912 >> 0x3c)
  t126 = (v8921 >> 0x20)
  t127 = (v8923 >> (zext<64>(extract<7:0>(v8914)) & 0x3f))
  t128 = (v8930 ^ v8908)
  t129 = (v8937 * v8897)
  t130 = (v8950 ^ v8948)
  t131 = (v8952 * v8948)
  t132 = (v8963 >> 0x3c)
  t133 = (v8972 >> 0x20)
  t134 = (v8974 >> (zext<64>(extract<7:0>(v8965)) & 0x3f))
  t135 = (v8981 ^ v8959)
  t136 = (v8988 * v8948)
  t137 = (v8944 ^ v8995)
  t138 = (v9008 ^ v9006)
  t139 = (v9010 * v9006)
  t140 = (v9021 >> 0x3c)
  t141 = (v9030 >> 0x20)
  t142 = (v9032 >> (zext<64>(extract<7:0>(v9023)) & 0x3f))
  t143 = (v9046 ^ v8999)
  t144 = (v9039 ^ v9017)
  t145 = (v9055 * v9006)
  t146 = (v9062 ^ v8995)
  t147 = (v9073 ^ v9066)
  t148 = (v9075 | v9048)
  t149 = concat(0x0, ((v9094 == 1) ? 0x1 : 0x0))
  t150 = (v8890 ^ v9098)
  t151 = (v9100 * v9098)
  t152 = (v9111 >> 0x3c)
  t153 = (v9120 >> 0x20)
  t154 = (v9122 >> (zext<64>(extract<7:0>(v9113)) & 0x3f))
  t155 = (v9129 ^ v9107)
  t156 = (v9136 * v9098)
  t157 = (v9143 ^ v8995)
  t158 = concat(0x0, ((v9169 == 1) ? 0x1 : 0x0))
  t159 = (v9179 ^ v9175)
  t160 = (v9181 * v9175)
  t161 = (v9192 >> 0x3c)
  t162 = (v9201 >> 0x20)
  t163 = (v9203 >> (zext<64>(extract<7:0>(v9194)) & 0x3f))
  t164 = zext<?>(v9217)
  t165 = (v9210 ^ v9188)
  t166 = (v9236 * v9175)
  t167 = (v9249 ^ v9247)
  t168 = (v9251 * v9247)
  t169 = (v9262 >> 0x3c)
  t170 = (v9271 >> 0x20)
  t171 = (v9273 >> (zext<64>(extract<7:0>(v9264)) & 0x3f))
  t172 = (v9280 ^ v9258)
  t173 = (v9287 * v9247)
  t174 = (v9243 ^ v9294)
  t175 = (v9307 ^ v9305)
  t176 = (v9311 * v9305)
  t177 = (v9322 >> 0x3c)
  t178 = (v9331 >> 0x20)
  t179 = (v9333 >> (zext<64>(extract<7:0>(v9324)) & 0x3f))
  t180 = (v9347 ^ v9298)
  t181 = (v9340 ^ v9318)
  t182 = (v9356 * v9305)
  t183 = (v9363 ^ v9294)
  t184 = (v9374 ^ v9367)
  t185 = (v9376 | v9349)
  t186 = (v9392 ^ v9390)
  t187 = (v9396 * v9390)
  t188 = (v9407 >> 0x3c)
  t189 = (v9416 >> 0x20)
  t190 = (v9418 >> (zext<64>(extract<7:0>(v9409)) & 0x3f))
  t191 = (v9425 ^ v9403)
  t192 = (v9432 * v9390)
  t193 = (v9439 ^ v9294)
  t194 = (v9450 ^ v9443)
  t195 = (v9459 | v7932)
  t196 = (v9481 * v9479)
  t197 = (v9524 * v9461)
  t198 = (v9530 + v9526)
  t199 = (v9526 - v9540)
  t200 = (v9572 + v9564)
  t201 = (v9452 | v9383)
  t202 = concat(0x0, ((v9613 == 1) ? 0x1 : 0x0))
  t203 = (v9621 ^ v9619)
  t204 = (v9623 * v9619)
  t205 = (v9634 >> 0x3c)
  t206 = (v9643 >> 0x20)
  t207 = (v9645 >> (zext<64>(extract<7:0>(v9636)) & 0x3f))
  t208 = zext<?>(v9659)
  t209 = (v9652 ^ v9630)
  t210 = (v9678 * v9619)
  t211 = (v9685 ^ v9294)
  t212 = (v9564 + v9689)
  t213 = (v9730 + v9722)
  t214 = (v9732 * v9660)
  t215 = (v9779 - v9766)
  t216 = (v9789 + v9781)
  t217 = (v9837 ^ v9835)
  t218 = (v9839 * v9835)
  t219 = (v9850 >> 0x3c)
  t220 = (v9859 >> 0x20)
  t221 = (v9861 >> (zext<64>(extract<7:0>(v9852)) & 0x3f))
  t222 = (v9875 + v9827)
  t223 = (v9868 ^ v9846)
  t224 = (v9896 * v9835)
  t225 = (v9909 ^ v9907)
  t226 = (v9911 * v9907)
  t227 = (v9922 >> 0x3c)
  t228 = (v9931 >> 0x20)
  t229 = (v9933 >> (zext<64>(extract<7:0>(v9924)) & 0x3f))
  t230 = (v9940 ^ v9918)
  t231 = (v9947 * v9907)
  t232 = (v9903 ^ v9954)
  t233 = (v9965 ^ v9958)
  t234 = (v9976 ^ v9974)
  t235 = (v9989 * v9974)
  t236 = (v10000 >> 0x3c)
  t237 = (v10009 >> 0x20)
  t238 = (v10011 >> (zext<64>(extract<7:0>(v10002)) & 0x3f))
  t239 = (v10018 ^ v9996)
  t240 = (v10025 * v9974)
  t241 = (v10032 ^ v9954)
  t242 = (v10045 ^ v10043)
  t243 = (v10047 * v10043)
  t244 = (v10058 >> 0x3c)
  t245 = (v10067 >> 0x20)
  t246 = (v10069 >> (zext<64>(extract<7:0>(v10060)) & 0x3f))
  t247 = (v10083 ^ v10036)
  t248 = (v10085 | v9967)
  t249 = (v10076 ^ v10054)
  t250 = (v10099 * v10043)
  t251 = (v10106 ^ v9954)
  t252 = (v10117 ^ v10110)
  t253 = (v10119 | v10092)
  t254 = concat(extract<63:8>(v10126), ((v10131 == 0) ? 0x1 : 0x0))
  t255 = concat(extract<63:8>(v10126), 0x0)
  t256 = (v9564 + v11374)
  t257 = (v11400 - v9740)
  t258 = (v11442 + v11432)
  t259 = (v11452 + v7483)
  t260 = (v11454 + v9540)
  t261 = (v11462 + v9766)
  t262 = (v11496 + v11494)
  t263 = (v11544 - v11546)
  t264 = zext<?>(v11565)
  t265 = (v11548 * v11566)
  t266 = (v11620 - v11546)
  t267 = (v11622 - v11573)
  t268 = (v11546 + v11644)
  t269 = -(v11644)
  t270 = -(v11728)
  t271 = (v11730 * v11577)
  t272 = (v11728 + v11738)
  t273 = (v11844 - v11742)
  t274 = (v11853 - v11742)
  t275 = -(v11924)
  t276 = (v12068 * v9461)
  t277 = (v12100 + v12085)
  t278 = (v12127 | v9660)
  t279 = (v12141 | v12134)
  t280 = (v12150 | v9218)
  t281 = (v12164 - v12166)
  t282 = (v12157 * v12168)
  t283 = (v12176 + v12166)
  t284 = (v12199 * v12201)
  t285 = (v12290 - v12292)
  t286 = (v12302 + v12294)
  t287 = (v12304 + v12286)
  t288 = (v12330 - v12292)
  t289 = (v12356 + v12348)
  t290 = (v12166 - v11592)
  t291 = (v12608 + v12600)
  t292 = (v12656 + v11612)
  t293 = -(v12679)
  t294 = (v12714 - v12716)
  t295 = (v12718 * v11566)
  t296 = (v11612 - v12716)
  t297 = (v12730 - v12726)
  t298 = (v12716 + v12752)
  t299 = -(v12752)
  t300 = (v12803 * v12811)
  t301 = (v12817 - v12813)
  t302 = (v12829 + v12821)
  t303 = (v12843 + v12821)
  t304 = (v12861 + v12853)
  t305 = (v12871 * v12811)
  t306 = (v12873 + v12887)
  t307 = (v12887 - v12891)
  t308 = (v12907 + v12620)
  t309 = (v12863 * v12923)
  t310 = (v12915 - v12925)
  t311 = (v12937 + v12929)
  t312 = (v12949 - v12925)
  t313 = (v12977 + v12969)
  t314 = (v12821 + v11374)
  t315 = (v12995 - v12925)
  t316 = (v13033 + v13025)
  t317 = (v12891 + v12925)
  t318 = (v13067 + v13059)
  t319 = (v13163 - v13165)
  t320 = (v13175 + v13167)
  t321 = (v13197 + v13189)
  t322 = (v13199 * v12923)
  t323 = (v13189 - v13207)
  t324 = (v13219 + v13211)
  t325 = (v13241 + v13233)
  t326 = (v13263 + v13255)
  t327 = (v13277 + v13165)
  t328 = (v13287 + v13207)
  t329 = (v13329 + v13327)
  t330 = (v13331 + v11510)
  t331 = (v13549 * v13547)
  t332 = (v13555 >> 0x20)
  t333 = (v13564 >> 0x3c)
  t334 = (v13557 >> (zext<64>(extract<7:0>(v13566)) & 0x3f))
  t335 = (v13573 ^ v13551)
  t336 = (v13582 * v13547)
  t337 = (v13589 ^ v13543)
  t338 = (v13600 * v13593)
  t339 = (v13606 ^ v13543)
  t340 = (v13608 ^ v13602)
  t341 = zext<?>(v13622)
  t342 = zext<?>(v13627)
  t343 = (v13635 * v13593)
  t344 = (v13641 - v13637)
  t345 = extract<63:56>(v2048)
  t346 = extract<55:48>(v2048)
  t347 = extract<47:40>(v2048)
  t348 = extract<39:32>(v2048)
  t349 = extract<31:24>(v2048)
  t350 = extract<23:16>(v2048)
  t351 = extract<15:8>(v2048)
  t352 = extract<63:56>(v2050)
  t353 = extract<55:48>(v2050)
  t354 = extract<47:40>(v2050)
  t355 = extract<39:32>(v2050)
  t356 = extract<31:24>(v2050)
  t357 = extract<23:16>(v2050)
  t358 = extract<15:8>(v2050)
  t359 = extract<63:56>(v2054)
  t360 = extract<55:48>(v2054)
  t361 = extract<47:40>(v2054)
  t362 = extract<39:32>(v2054)
  t363 = extract<31:24>(v2054)
  t364 = extract<23:16>(v2054)
  t365 = extract<15:8>(v2054)
  t366 = extract<63:56>(v2058)
  t367 = extract<55:48>(v2058)
  t368 = extract<47:40>(v2058)
  t369 = extract<39:32>(v2058)
  t370 = extract<31:24>(v2058)
  t371 = extract<23:16>(v2058)
  t372 = extract<15:8>(v2058)
  t373 = extract<63:56>(v2056)
  t374 = extract<55:48>(v2056)
  t375 = extract<47:40>(v2056)
  t376 = extract<39:32>(v2056)
  t377 = extract<31:24>(v2056)
  t378 = extract<23:16>(v2056)
  t379 = extract<15:8>(v2056)
  t380 = extract<63:56>(v2051)
  t381 = extract<55:48>(v2051)
  t382 = extract<47:40>(v2051)
  t383 = extract<39:32>(v2051)
  t384 = extract<31:24>(v2051)
  t385 = extract<23:16>(v2051)
  t386 = extract<15:8>(v2051)
  t387 = extract<63:56>(v2053)
  t388 = extract<55:48>(v2053)
  t389 = extract<47:40>(v2053)
  t390 = extract<39:32>(v2053)
  t391 = extract<31:24>(v2053)
  t392 = extract<23:16>(v2053)
  t393 = extract<15:8>(v2053)
  t394 = extract<63:56>(v2055)
  t395 = extract<55:48>(v2055)
  t396 = extract<47:40>(v2055)
  t397 = extract<39:32>(v2055)
  t398 = extract<31:24>(v2055)
  t399 = extract<23:16>(v2055)
  t400 = extract<15:8>(v2055)
  t401 = extract<63:56>(v2057)
  t402 = extract<55:48>(v2057)
  t403 = extract<47:40>(v2057)
  t404 = extract<39:32>(v2057)
  t405 = extract<31:24>(v2057)
  t406 = extract<23:16>(v2057)
  t407 = extract<15:8>(v2057)
  t408 = extract<63:56>(v2403)
  t409 = extract<55:48>(v2403)
  t410 = extract<47:40>(v2403)
  t411 = extract<39:32>(v2403)
  t412 = extract<31:24>(v2403)
  t413 = extract<23:16>(v2403)
  t414 = extract<15:8>(v2403)
  t415 = extract<63:56>(v2059)
  t416 = extract<55:48>(v2059)
  t417 = extract<47:40>(v2059)
  t418 = extract<39:32>(v2059)
  t419 = extract<31:24>(v2059)
  t420 = extract<23:16>(v2059)
  t421 = extract<15:8>(v2059)
  t422 = extract<63:56>(v2049)
  t423 = extract<55:48>(v2049)
  t424 = extract<47:40>(v2049)
  t425 = extract<39:32>(v2049)
  t426 = extract<31:24>(v2049)
  t427 = extract<23:16>(v2049)
  t428 = extract<15:8>(v2049)
  t429 = extract<63:56>(v2805)
  t430 = extract<55:48>(v2805)
  t431 = extract<47:40>(v2805)
  t432 = extract<39:32>(v2805)
  t433 = extract<31:24>(v2805)
  t434 = extract<23:16>(v2805)
  t435 = extract<15:8>(v2805)
  t436 = extract<63:56>(v2818)
  t437 = extract<55:48>(v2818)
  t438 = extract<47:40>(v2818)
  t439 = extract<39:32>(v2818)
  t440 = extract<31:24>(v2818)
  t441 = extract<23:16>(v2818)
  t442 = extract<15:8>(v2818)
  t443 = extract<63:56>(v2957)
  t444 = extract<55:48>(v2957)
  t445 = extract<47:40>(v2957)
  t446 = extract<39:32>(v2957)
  t447 = extract<31:24>(v2957)
  t448 = extract<23:16>(v2957)
  t449 = extract<15:8>(v2957)
  t450 = extract<63:56>(v3023)
  t451 = extract<55:48>(v3023)
  t452 = extract<47:40>(v3023)
  t453 = extract<39:32>(v3023)
  t454 = extract<31:24>(v3023)
  t455 = extract<23:16>(v3023)
  t456 = extract<15:8>(v3023)
  t457 = extract<63:56>(v3049)
  t458 = extract<55:48>(v3049)
  t459 = extract<47:40>(v3049)
  t460 = extract<39:32>(v3049)
  t461 = extract<31:24>(v3049)
  t462 = extract<23:16>(v3049)
  t463 = extract<15:8>(v3049)
  t464 = extract<63:56>(v3062)
  t465 = extract<55:48>(v3062)
  t466 = extract<47:40>(v3062)
  t467 = extract<39:32>(v3062)
  t468 = extract<31:24>(v3062)
  t469 = extract<23:16>(v3062)
  t470 = extract<15:8>(v3062)
  t471 = (v4144 - v4151)
  t472 = (extract<31:0>(v4163) & extract<31:0>(v4091))
  t473 = extract<63:56>(v4166)
  t474 = extract<55:48>(v4166)
  t475 = extract<47:40>(v4166)
  t476 = extract<39:32>(v4166)
  t477 = extract<31:24>(v4165)
  t478 = extract<23:16>(v4165)
  t479 = extract<15:8>(v4165)
  t480 = extract<63:56>(v5317)
  t481 = extract<55:48>(v5317)
  t482 = extract<47:40>(v5317)
  t483 = extract<39:32>(v5317)
  t484 = extract<31:24>(v5317)
  t485 = extract<23:16>(v5317)
  t486 = extract<15:8>(v5317)
  t487 = extract<63:56>(v5789)
  t488 = extract<55:48>(v5789)
  t489 = extract<47:40>(v5789)
  t490 = extract<39:32>(v5789)
  t491 = extract<31:24>(v5789)
  t492 = extract<23:16>(v5789)
  t493 = extract<15:8>(v5789)
  t494 = extract<63:56>(v5889)
  t495 = extract<55:48>(v5889)
  t496 = extract<47:40>(v5889)
  t497 = extract<39:32>(v5889)
  t498 = extract<31:24>(v5889)
  t499 = extract<23:16>(v5889)
  t500 = extract<15:8>(v5889)
  t501 = extract<63:56>(v5879)
  t502 = extract<55:48>(v5879)
  t503 = extract<47:40>(v5879)
  t504 = extract<39:32>(v5879)
  t505 = extract<31:24>(v5879)
  t506 = extract<23:16>(v5879)
  t507 = extract<15:8>(v5879)
  t508 = extract<63:56>(v5963)
  t509 = extract<55:48>(v5963)
  t510 = extract<47:40>(v5963)
  t511 = extract<39:32>(v5963)
  t512 = extract<31:24>(v5963)
  t513 = extract<23:16>(v5963)
  t514 = extract<15:8>(v5963)
  t515 = extract<63:56>(v5998)
  t516 = extract<55:48>(v5998)
  t517 = extract<47:40>(v5998)
  t518 = extract<39:32>(v5998)
  t519 = extract<31:24>(v5998)
  t520 = extract<23:16>(v5998)
  t521 = extract<15:8>(v5998)
  t522 = extract<63:56>(v6017)
  t523 = extract<55:48>(v6017)
  t524 = extract<47:40>(v6017)
  t525 = extract<39:32>(v6017)
  t526 = extract<31:24>(v6017)
  t527 = extract<23:16>(v6017)
  t528 = extract<15:8>(v6017)
  t529 = extract<63:56>(v6110)
  t530 = extract<55:48>(v6110)
  t531 = extract<47:40>(v6110)
  t532 = extract<39:32>(v6110)
  t533 = extract<31:24>(v6110)
  t534 = extract<23:16>(v6110)
  t535 = extract<15:8>(v6110)
  t536 = extract<63:56>(v6312)
  t537 = extract<55:48>(v6312)
  t538 = extract<47:40>(v6312)
  t539 = extract<39:32>(v6312)
  t540 = extract<31:24>(v6312)
  t541 = extract<23:16>(v6312)
  t542 = extract<15:8>(v6312)
  t543 = extract<63:56>(v6288)
  t544 = extract<55:48>(v6288)
  t545 = extract<47:40>(v6288)
  t546 = extract<39:32>(v6288)
  t547 = extract<31:24>(v6288)
  t548 = extract<23:16>(v6288)
  t549 = extract<15:8>(v6288)
  t550 = extract<63:56>(v6296)
  t551 = extract<55:48>(v6296)
  t552 = extract<47:40>(v6296)
  t553 = extract<39:32>(v6296)
  t554 = extract<31:24>(v6296)
  t555 = extract<23:16>(v6296)
  t556 = extract<15:8>(v6296)
  t557 = extract<63:56>(v6328)
  t558 = extract<55:48>(v6328)
  t559 = extract<47:40>(v6328)
  t560 = extract<39:32>(v6328)
  t561 = extract<31:24>(v6328)
  t562 = extract<23:16>(v6328)
  t563 = extract<15:8>(v6328)
  t564 = extract<63:56>(v6326)
  t565 = extract<55:48>(v6326)
  t566 = extract<47:40>(v6326)
  t567 = extract<39:32>(v6326)
  t568 = extract<31:24>(v6326)
  t569 = extract<23:16>(v6326)
  t570 = extract<15:8>(v6326)
  t571 = extract<63:56>(v6443)
  t572 = extract<55:48>(v6443)
  t573 = extract<47:40>(v6443)
  t574 = extract<39:32>(v6443)
  t575 = extract<31:24>(v6443)
  t576 = extract<23:16>(v6443)
  t577 = extract<15:8>(v6443)
  t578 = extract<63:56>(v6282)
  t579 = extract<55:48>(v6282)
  t580 = extract<47:40>(v6282)
  t581 = extract<39:32>(v6282)
  t582 = extract<31:24>(v6282)
  t583 = extract<23:16>(v6282)
  t584 = extract<15:8>(v6282)
  t585 = extract<63:56>(v6491)
  t586 = extract<55:48>(v6491)
  t587 = extract<47:40>(v6491)
  t588 = extract<39:32>(v6491)
  t589 = extract<31:24>(v6491)
  t590 = extract<23:16>(v6491)
  t591 = extract<15:8>(v6491)
  t592 = extract<63:56>(v6488)
  t593 = extract<55:48>(v6488)
  t594 = extract<47:40>(v6488)
  t595 = extract<39:32>(v6488)
  t596 = extract<31:24>(v6488)
  t597 = extract<23:16>(v6488)
  t598 = extract<15:8>(v6488)
  t599 = extract<63:56>(v6482)
  t600 = extract<55:48>(v6482)
  t601 = extract<47:40>(v6482)
  t602 = extract<39:32>(v6482)
  t603 = extract<31:24>(v6482)
  t604 = extract<23:16>(v6482)
  t605 = extract<15:8>(v6482)
  t606 = extract<63:56>(v6306)
  t607 = extract<55:48>(v6306)
  t608 = extract<47:40>(v6306)
  t609 = extract<39:32>(v6306)
  t610 = extract<31:24>(v6306)
  t611 = extract<23:16>(v6306)
  t612 = extract<15:8>(v6306)
  t613 = extract<63:56>(v6310)
  t614 = extract<55:48>(v6310)
  t615 = extract<47:40>(v6310)
  t616 = extract<39:32>(v6310)
  t617 = extract<31:24>(v6310)
  t618 = extract<23:16>(v6310)
  t619 = extract<15:8>(v6310)
  t620 = extract<63:56>(v6494)
  t621 = extract<55:48>(v6494)
  t622 = extract<47:40>(v6494)
  t623 = extract<39:32>(v6494)
  t624 = extract<31:24>(v6494)
  t625 = extract<23:16>(v6494)
  t626 = extract<15:8>(v6494)
  t627 = extract<63:56>(v6318)
  t628 = extract<55:48>(v6318)
  t629 = extract<47:40>(v6318)
  t630 = extract<39:32>(v6318)
  t631 = extract<31:24>(v6318)
  t632 = extract<23:16>(v6318)
  t633 = extract<15:8>(v6318)
  t634 = extract<63:56>(v6450)
  t635 = extract<55:48>(v6450)
  t636 = extract<47:40>(v6450)
  t637 = extract<39:32>(v6450)
  t638 = extract<31:24>(v6450)
  t639 = extract<23:16>(v6450)
  t640 = extract<15:8>(v6450)
  t641 = extract<63:56>(v6842)
  t642 = extract<55:48>(v6842)
  t643 = extract<47:40>(v6842)
  t644 = extract<39:32>(v6842)
  t645 = extract<31:24>(v6842)
  t646 = extract<23:16>(v6842)
  t647 = extract<15:8>(v6842)
  t648 = extract<63:56>(v6485)
  t649 = extract<55:48>(v6485)
  t650 = extract<47:40>(v6485)
  t651 = extract<39:32>(v6485)
  t652 = extract<31:24>(v6485)
  t653 = extract<23:16>(v6485)
  t654 = extract<15:8>(v6485)
  t655 = extract<63:56>(v6332)
  t656 = extract<55:48>(v6332)
  t657 = extract<47:40>(v6332)
  t658 = extract<39:32>(v6332)
  t659 = extract<31:24>(v6332)
  t660 = extract<23:16>(v6332)
  t661 = extract<15:8>(v6332)
  t662 = extract<63:56>(v7231)
  t663 = extract<55:48>(v7231)
  t664 = extract<47:40>(v7231)
  t665 = extract<39:32>(v7231)
  t666 = extract<31:24>(v7231)
  t667 = extract<23:16>(v7231)
  t668 = extract<15:8>(v7231)
  t669 = (v7259 - v7250)
  t670 = (extract<31:0>(v7266) + zext<?>(v7275))
  t671 = extract<63:56>(v7500)
  t672 = extract<55:48>(v7500)
  t673 = extract<47:40>(v7500)
  t674 = extract<39:32>(v7500)
  t675 = extract<31:24>(v7500)
  t676 = extract<23:16>(v7500)
  t677 = extract<15:8>(v7500)
  t678 = extract<63:56>(v7513)
  t679 = extract<55:48>(v7513)
  t680 = extract<47:40>(v7513)
  t681 = extract<39:32>(v7513)
  t682 = extract<31:24>(v7513)
  t683 = extract<23:16>(v7513)
  t684 = extract<15:8>(v7513)
  t685 = extract<63:56>(v7539)
  t686 = extract<55:48>(v7539)
  t687 = extract<47:40>(v7539)
  t688 = extract<39:32>(v7539)
  t689 = extract<31:24>(v7539)
  t690 = extract<23:16>(v7539)
  t691 = extract<15:8>(v7539)
  t692 = extract<63:56>(v7565)
  t693 = extract<55:48>(v7565)
  t694 = extract<47:40>(v7565)
  t695 = extract<39:32>(v7565)
  t696 = extract<31:24>(v7565)
  t697 = extract<23:16>(v7565)
  t698 = extract<15:8>(v7565)
  t699 = extract<63:56>(v7591)
  t700 = extract<55:48>(v7591)
  t701 = extract<47:40>(v7591)
  t702 = extract<39:32>(v7591)
  t703 = extract<31:24>(v7591)
  t704 = extract<23:16>(v7591)
  t705 = extract<15:8>(v7591)
  t706 = extract<63:56>(v7619)
  t707 = extract<55:48>(v7619)
  t708 = extract<47:40>(v7619)
  t709 = extract<39:32>(v7619)
  t710 = extract<31:24>(v7619)
  t711 = extract<23:16>(v7619)
  t712 = extract<15:8>(v7619)
  t713 = extract<63:56>(v7632)
  t714 = extract<55:48>(v7632)
  t715 = extract<47:40>(v7632)
  t716 = extract<39:32>(v7632)
  t717 = extract<31:24>(v7632)
  t718 = extract<23:16>(v7632)
  t719 = extract<15:8>(v7632)
  t720 = (v8798 - 0x1)
  t721 = (0xffffffff + zext<?>(v8835))
  t722 = (v8841 - extract<31:0>(v8826))
  t723 = (v8850 + zext<?>(v8868))
  t724 = (v9147 - v9154)
  t725 = (extract<31:0>(v9173) & extract<31:0>(v9096))
  t726 = extract<63:56>(v9218)
  t727 = extract<55:48>(v9218)
  t728 = extract<47:40>(v9218)
  t729 = extract<39:32>(v9218)
  t730 = extract<31:24>(v9217)
  t731 = extract<23:16>(v9217)
  t732 = extract<15:8>(v9217)
  t733 = extract<63:56>(v9461)
  t734 = extract<55:48>(v9461)
  t735 = extract<47:40>(v9461)
  t736 = extract<39:32>(v9461)
  t737 = extract<31:24>(v9461)
  t738 = extract<23:16>(v9461)
  t739 = extract<15:8>(v9461)
  t740 = extract<63:56>(v9483)
  t741 = extract<55:48>(v9483)
  t742 = extract<47:40>(v9483)
  t743 = extract<39:32>(v9483)
  t744 = extract<31:24>(v9483)
  t745 = extract<23:16>(v9483)
  t746 = extract<15:8>(v9483)
  t747 = extract<63:56>(v9540)
  t748 = extract<55:48>(v9540)
  t749 = extract<47:40>(v9540)
  t750 = extract<39:32>(v9540)
  t751 = extract<31:24>(v9540)
  t752 = extract<23:16>(v9540)
  t753 = extract<15:8>(v9540)
  t754 = (extract<31:0>(v9617) & 0x1)
  t755 = extract<63:56>(v9660)
  t756 = extract<55:48>(v9660)
  t757 = extract<47:40>(v9660)
  t758 = extract<39:32>(v9660)
  t759 = extract<31:24>(v9659)
  t760 = extract<23:16>(v9659)
  t761 = extract<15:8>(v9659)
  t762 = extract<63:56>(v9689)
  t763 = extract<55:48>(v9689)
  t764 = extract<47:40>(v9689)
  t765 = extract<39:32>(v9689)
  t766 = extract<31:24>(v9689)
  t767 = extract<23:16>(v9689)
  t768 = extract<15:8>(v9689)
  t769 = extract<63:56>(v9740)
  t770 = extract<55:48>(v9740)
  t771 = extract<47:40>(v9740)
  t772 = extract<39:32>(v9740)
  t773 = extract<31:24>(v9740)
  t774 = extract<23:16>(v9740)
  t775 = extract<15:8>(v9740)
  t776 = extract<63:56>(v9766)
  t777 = extract<55:48>(v9766)
  t778 = extract<47:40>(v9766)
  t779 = extract<39:32>(v9766)
  t780 = extract<31:24>(v9766)
  t781 = extract<23:16>(v9766)
  t782 = extract<15:8>(v9766)
  t783 = extract<63:56>(v9877)
  t784 = extract<55:48>(v9877)
  t785 = extract<47:40>(v9877)
  t786 = extract<39:32>(v9877)
  t787 = extract<31:24>(v9877)
  t788 = extract<23:16>(v9877)
  t789 = extract<15:8>(v9877)
  t790 = extract<63:56>(v8824)
  t791 = extract<55:48>(v8824)
  t792 = extract<47:40>(v8824)
  t793 = extract<39:32>(v8824)
  t794 = extract<31:24>(v8824)
  t795 = extract<23:16>(v8824)
  t796 = extract<15:8>(v8824)
  t797 = extract<63:56>(v11510)
  t798 = extract<55:48>(v11510)
  t799 = extract<47:40>(v11510)
  t800 = extract<39:32>(v11510)
  t801 = extract<31:24>(v11510)
  t802 = extract<23:16>(v11510)
  t803 = extract<15:8>(v11510)
  t804 = (0x1 | v9659)
  t805 = extract<63:56>(v11566)
  t806 = extract<55:48>(v11566)
  t807 = extract<47:40>(v11566)
  t808 = extract<39:32>(v11566)
  t809 = extract<31:24>(v11565)
  t810 = extract<23:16>(v11565)
  t811 = extract<15:8>(v11565)
  t812 = extract<63:56>(v11518)
  t813 = extract<55:48>(v11518)
  t814 = extract<47:40>(v11518)
  t815 = extract<39:32>(v11518)
  t816 = extract<31:24>(v11518)
  t817 = extract<23:16>(v11518)
  t818 = extract<15:8>(v11518)
  t819 = extract<63:56>(v11692)
  t820 = extract<55:48>(v11692)
  t821 = extract<47:40>(v11692)
  t822 = extract<39:32>(v11692)
  t823 = extract<31:24>(v11692)
  t824 = extract<23:16>(v11692)
  t825 = extract<15:8>(v11692)
  t826 = extract<63:56>(v11944)
  t827 = extract<55:48>(v11944)
  t828 = extract<47:40>(v11944)
  t829 = extract<39:32>(v11944)
  t830 = extract<31:24>(v11944)
  t831 = extract<23:16>(v11944)
  t832 = extract<15:8>(v11944)
  t833 = extract<63:56>(v12085)
  t834 = extract<55:48>(v12085)
  t835 = extract<47:40>(v12085)
  t836 = extract<39:32>(v12085)
  t837 = extract<31:24>(v12085)
  t838 = extract<23:16>(v12085)
  t839 = extract<15:8>(v12085)
  t840 = extract<63:56>(v12112)
  t841 = extract<55:48>(v12112)
  t842 = extract<47:40>(v12112)
  t843 = extract<39:32>(v12112)
  t844 = extract<31:24>(v12112)
  t845 = extract<23:16>(v12112)
  t846 = extract<15:8>(v12112)
  t847 = extract<63:56>(v12180)
  t848 = extract<55:48>(v12180)
  t849 = extract<47:40>(v12180)
  t850 = extract<39:32>(v12180)
  t851 = extract<31:24>(v12180)
  t852 = extract<23:16>(v12180)
  t853 = extract<15:8>(v12180)
  t854 = extract<63:56>(v12211)
  t855 = extract<55:48>(v12211)
  t856 = extract<47:40>(v12211)
  t857 = extract<39:32>(v12211)
  t858 = extract<31:24>(v12211)
  t859 = extract<23:16>(v12211)
  t860 = extract<15:8>(v12211)
  t861 = extract<63:56>(v12400)
  t862 = extract<55:48>(v12400)
  t863 = extract<47:40>(v12400)
  t864 = extract<39:32>(v12400)
  t865 = extract<31:24>(v12400)
  t866 = extract<23:16>(v12400)
  t867 = extract<15:8>(v12400)
  t868 = extract<63:56>(v12660)
  t869 = extract<55:48>(v12660)
  t870 = extract<47:40>(v12660)
  t871 = extract<39:32>(v12660)
  t872 = extract<31:24>(v12660)
  t873 = extract<23:16>(v12660)
  t874 = extract<15:8>(v12660)
  t875 = extract<63:56>(v12695)
  t876 = extract<55:48>(v12695)
  t877 = extract<47:40>(v12695)
  t878 = extract<39:32>(v12695)
  t879 = extract<31:24>(v12695)
  t880 = extract<23:16>(v12695)
  t881 = extract<15:8>(v12695)
  t882 = extract<63:56>(v12780)
  t883 = extract<55:48>(v12780)
  t884 = extract<47:40>(v12780)
  t885 = extract<39:32>(v12780)
  t886 = extract<31:24>(v12780)
  t887 = extract<23:16>(v12780)
  t888 = extract<15:8>(v12780)
  t889 = extract<63:56>(v13083)
  t890 = extract<55:48>(v13083)
  t891 = extract<47:40>(v13083)
  t892 = extract<39:32>(v13083)
  t893 = extract<31:24>(v13083)
  t894 = extract<23:16>(v13083)
  t895 = extract<15:8>(v13083)
  t896 = extract<63:56>(v13409)
  t897 = extract<55:48>(v13409)
  t898 = extract<47:40>(v13409)
  t899 = extract<39:32>(v13409)
  t900 = extract<31:24>(v13409)
  t901 = extract<23:16>(v13409)
  t902 = extract<15:8>(v13409)
  t903 = extract<63:56>(v13385)
  t904 = extract<55:48>(v13385)
  t905 = extract<47:40>(v13385)
  t906 = extract<39:32>(v13385)
  t907 = extract<31:24>(v13385)
  t908 = extract<23:16>(v13385)
  t909 = extract<15:8>(v13385)
  t910 = extract<63:56>(v13407)
  t911 = extract<55:48>(v13407)
  t912 = extract<47:40>(v13407)
  t913 = extract<39:32>(v13407)
  t914 = extract<31:24>(v13407)
  t915 = extract<23:16>(v13407)
  t916 = extract<15:8>(v13407)
  t917 = extract<63:56>(v13393)
  t918 = extract<55:48>(v13393)
  t919 = extract<47:40>(v13393)
  t920 = extract<39:32>(v13393)
  t921 = extract<31:24>(v13393)
  t922 = extract<23:16>(v13393)
  t923 = extract<15:8>(v13393)
  t924 = extract<63:56>(v13425)
  t925 = extract<55:48>(v13425)
  t926 = extract<47:40>(v13425)
  t927 = extract<39:32>(v13425)
  t928 = extract<31:24>(v13425)
  t929 = extract<23:16>(v13425)
  t930 = extract<15:8>(v13425)
  t931 = extract<63:56>(v13423)
  t932 = extract<55:48>(v13423)
  t933 = extract<47:40>(v13423)
  t934 = extract<39:32>(v13423)
  t935 = extract<31:24>(v13423)
  t936 = extract<23:16>(v13423)
  t937 = extract<15:8>(v13423)
  t938 = (extract<31:0>(v13593) * 0x81e98c1a)
  t939 = (v13622 ^ 0x7100a88)
  t940 = extract<63:56>(v13545)
  t941 = extract<55:48>(v13545)
  t942 = extract<47:40>(v13545)
  t943 = extract<39:32>(v13545)
  t944 = extract<31:24>(v13545)
  t945 = extract<23:16>(v13545)
  t946 = extract<15:8>(v13545)
  t947 = extract<7:0>(v13545)
  t948 = (0x2 * extract<7:0>(v13545))
  t949 = (0x3 * extract<7:0>(v13545))
  t950 = (0x4 * extract<7:0>(v13545))
  t951 = (0x5 * extract<7:0>(v13545))
  t952 = (0x6 * extract<7:0>(v13545))
  t953 = (0x7 * extract<7:0>(v13545))
  t954 = (0x8 * extract<7:0>(v13545))
  t955 = (0x9 * extract<7:0>(v13545))
  t956 = (0xa * extract<7:0>(v13545))
  t957 = (0xb * extract<7:0>(v13545))
  t958 = (0xc * extract<7:0>(v13545))
  t959 = (0xd * extract<7:0>(v13545))
  t960 = (0xe * extract<7:0>(v13545))
  t961 = (0xf * extract<7:0>(v13545))
  t962 = (0x10 * extract<7:0>(v13545))
  t963 = (0x11 * extract<7:0>(v13545))
  t964 = (0x12 * extract<7:0>(v13545))
  t965 = (0x13 * extract<7:0>(v13545))
  t966 = (0x14 * extract<7:0>(v13545))
  t967 = (0x15 * extract<7:0>(v13545))
  t968 = (0x16 * extract<7:0>(v13545))
  t969 = (0x17 * extract<7:0>(v13545))
  t970 = (0x18 * extract<7:0>(v13545))
  t971 = (0x19 * extract<7:0>(v13545))
  t972 = (0x1a * extract<7:0>(v13545))
  t973 = (0x1b * extract<7:0>(v13545))
  t974 = (0x1c * extract<7:0>(v13545))
  t975 = (0x1d * extract<7:0>(v13545))
  t976 = (0x1e * extract<7:0>(v13545))
  t977 = (0x1f * extract<7:0>(v13545))
  t978 = (0x20 * extract<7:0>(v13545))
  t979 = (0x21 * extract<7:0>(v13545))
  t980 = (0x22 * extract<7:0>(v13545))
  t981 = (0x23 * extract<7:0>(v13545))
  t982 = (0x24 * extract<7:0>(v13545))
  t983 = (0x25 * extract<7:0>(v13545))
  t984 = (0x26 * extract<7:0>(v13545))
  t985 = (0x27 * extract<7:0>(v13545))
  t986 = (0x28 * extract<7:0>(v13545))
  t987 = (0x29 * extract<7:0>(v13545))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b75a82: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1417e3aaa: mov rbp, rsp
    rbp = v2770;

    // 0x1417e3ab4: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1417e3abc: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1417e3ac8: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1417e3ad4: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1417e3adc: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1417e3b36: mov rdi, r8
    rdi = v2831;

    // 0x1417e3b50: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1417e3b62: imul r8, rcx
    r8 = v2949;

    // 0x1417e3b66: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1417e3b7c: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1417e3b8b: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1417e3b97: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1417e3ba3: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1417e3bdb: mov rax, r8
    rax = v3081;

    // 0x1417e3beb: mov r14, rsi
    r14 = v3077;

    // 0x1417e3bee: xor r14, r11
    r14 = v3119;

    // 0x1417e3bf5: mov rcx, r14
    rcx = v3130;

    // 0x1417e3bfc: mov rbx, r14
    rbx = v3130;

    // 0x1417e3c24: mov r11, rsi
    r11 = v3077;

    // 0x1417e3c27: xor r11, rax
    r11 = v3180;

    // 0x1417e3c2e: mov rcx, r11
    rcx = v3191;

    // 0x1417e3c35: mov r14, r11
    r14 = v3191;

    // 0x1417e3c60: mov r11, rsi
    r11 = v3077;

    // 0x1417e3c67: xor r11, rax
    r11 = v3247;

    // 0x1417e3c6e: mov rcx, r11
    rcx = v3269;

    // 0x1417e3c75: mov r14, r11
    r14 = v3269;

    // 0x1417e3cd0: or rcx, r15
    rcx = v3240;

    // 0x1417e3ce1: xor rsi, r15
    rsi = v3408;

    // 0x1417e3ce8: mov rcx, rsi
    rcx = v3417;

    // 0x1417e3cef: mov r13, rsi
    r13 = v3417;

    // 0x1417e3d1b: mov rcx, rax
    rcx = v3478;

    // 0x1417e3d1e: add rdx, r14
    rdx = v3338;

    // 0x1417e3d24: mov rsi, rdx
    rsi = v3487;

    // 0x1417e3d34: imul r9, rcx
    r9 = v3161;

    // 0x1417e3d38: mov r15, rcx
    r15 = v3485;

    // 0x1417e3d42: mov r10, qword ptr [rbp - 0x30]
    r10 = v2920;

    // 0x1417e3d49: sub r11, r14
    r11 = v3542;

    // 0x1417e3d4c: mov rbx, qword ptr [rbp - 8]
    rbx = v2891;

    // 0x1417e3d54: sub r11, rax
    r11 = v3550;

    // 0x1417e3d57: mov r12, qword ptr [rbp - 0x18]
    r12 = v2918;

    // 0x1417e3d5e: add rsi, rax
    rsi = v3574;

    // 0x1417e3d61: mov r14, qword ptr [rbp - 0x10]
    r14 = v2861;

    // 0x1417e3d69: add rsi, r11
    rsi = v3582;

    // 0x1417e3d76: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2833;

    // 0x1417e3db0: add rdx, r9
    rdx = v3608;

    // 0x1417e3dc3: imul r11, r15
    r11 = v3646;

    // 0x1417e3dcd: sub rcx, r9
    rcx = v3696;

    // 0x1417e3dd7: sub rcx, r8
    rcx = v3704;

    // 0x1417e3dda: add rdx, r8
    rdx = v3712;

    // 0x1417e3de1: add rdx, rcx
    rdx = v3732;

    // 0x1417e3dfe: mov r12, rdi
    r12 = v3606;

    // 0x1417e3e26: add rax, rdi
    rax = v3800;

    // 0x1417e3e33: mov r8, qword ptr [rbp - 0x60]
    r8 = v3049;

    // 0x1417e3e37: mov r11, r8
    r11 = v3822;

    // 0x1417e3e3a: xor r11, rdi
    r11 = t1;

    // 0x1417e3e3d: imul r11, rdi
    r11 = t2;

    // 0x1417e3e41: mov rcx, r11
    rcx = v3833;

    // 0x1417e3e44: shr rcx, 0x3c
    rcx = t3;

    // 0x1417e3e48: mov r9, r11
    r9 = v3833;

    // 0x1417e3e4b: shr r9, 0x20
    r9 = t4;

    // 0x1417e3e4f: shr r9, cl
    r9 = t5;

    // 0x1417e3e5c: mov r14, r8
    r14 = v3822;

    // 0x1417e3e5f: mov r15, r8
    r15 = v3822;

    // 0x1417e3e62: xor r14, r10
    r14 = t6;

    // 0x1417e3e65: imul r14, r10
    r14 = t7;

    // 0x1417e3e69: mov rcx, r14
    rcx = v3875;

    // 0x1417e3e6c: shr rcx, 0x3c
    rcx = t8;

    // 0x1417e3e70: mov r8, r14
    r8 = v3875;

    // 0x1417e3e73: shr r8, 0x20
    r8 = t9;

    // 0x1417e3e77: shr r8, cl
    r8 = t10;

    // 0x1417e3e7a: xor r9, r11
    r9 = t11;

    // 0x1417e3e7d: imul r9, rdi
    r9 = t12;

    // 0x1417e3e81: xor r8, r14
    r8 = t13;

    // 0x1417e3e84: imul r8, r10
    r8 = t14;

    // 0x1417e3e88: xor r9, r8
    r9 = t15;

    // 0x1417e3e95: add rdi, r9
    rdi = t16;

    // 0x1417e3ea2: mov r10, r15
    r10 = v3866;

    // 0x1417e3ea5: xor r10, r9
    r10 = t17;

    // 0x1417e3ea8: imul r10, r9
    r10 = t18;

    // 0x1417e3eac: mov rcx, r10
    rcx = v3954;

    // 0x1417e3eaf: shr rcx, 0x3c
    rcx = t19;

    // 0x1417e3eb3: mov r11, r10
    r11 = v3954;

    // 0x1417e3eb6: shr r11, 0x20
    r11 = t20;

    // 0x1417e3eba: shr r11, cl
    r11 = t21;

    // 0x1417e3ebd: xor r11, r10
    r11 = t22;

    // 0x1417e3ec0: imul r11, r9
    r11 = t23;

    // 0x1417e3ec4: xor r11, r8
    r11 = t24;

    // 0x1417e3ed1: xor r10, r11
    r10 = t25;

    // 0x1417e3ede: mov r11, r15
    r11 = v3866;

    // 0x1417e3ee1: xor r11, r9
    r11 = t26;

    // 0x1417e3ee4: imul r11, r9
    r11 = t27;

    // 0x1417e3ee8: mov rcx, r11
    rcx = v4021;

    // 0x1417e3eeb: shr rcx, 0x3c
    rcx = t28;

    // 0x1417e3eef: mov r14, r11
    r14 = v4021;

    // 0x1417e3ef2: shr r14, 0x20
    r14 = t29;

    // 0x1417e3ef6: shr r14, cl
    r14 = t30;

    // 0x1417e3ef9: xor r14, r11
    r14 = t31;

    // 0x1417e3efc: imul r14, r9
    r14 = t32;

    // 0x1417e3f00: xor r14, r8
    r14 = t33;

    // 0x1417e3f0d: xor rcx, r14
    rcx = t34;

    // 0x1417e3f13: or rcx, r10
    rcx = t35;

    // 0x1417e3f16: sete r9b
    r9 = t36;

    // 0x1417e3f24: mov r11, r15
    r11 = v3866;

    // 0x1417e3f27: xor r11, r10
    r11 = t37;

    // 0x1417e3f2a: imul r11, r10
    r11 = t38;

    // 0x1417e3f2e: mov rcx, r11
    rcx = v4104;

    // 0x1417e3f31: shr rcx, 0x3c
    rcx = t39;

    // 0x1417e3f35: mov r14, r11
    r14 = v4104;

    // 0x1417e3f38: shr r14, 0x20
    r14 = t40;

    // 0x1417e3f3c: shr r14, cl
    r14 = t41;

    // 0x1417e3f3f: xor r14, r11
    r14 = t42;

    // 0x1417e3f42: imul r14, r10
    r14 = t43;

    // 0x1417e3f46: xor r14, r8
    r14 = t44;

    // 0x1417e3f5b: sete cl
    rcx = t45;

    // 0x1417e3f5e: and ecx, r9d
    rcx = t46;

    // 0x1417e3f65: imul rdi, rcx
    rdi = t47;

    // 0x1417e3f73: sub r15, rdi
    r15 = t48;

    // 0x1417e3f80: mov r10, qword ptr [rbp - 0x68]
    r10 = v3077;

    // 0x1417e3f84: mov r9, r10
    r9 = v4200;

    // 0x1417e3f87: xor r9, r8
    r9 = v4198;

    // 0x1417e3f8e: mov rcx, r9
    rcx = v4211;

    // 0x1417e3f95: mov r13, r9
    r13 = v4211;

    // 0x1417e3f9c: shr r13, cl
    r13 = v4226;

    // 0x1417e3fa4: add r15, rdi
    r15 = v4184;

    // 0x1417e3fb8: mov r8, r10
    r8 = v4200;

    // 0x1417e3fbb: mov r14, r10
    r14 = v4200;

    // 0x1417e3fbe: xor r8, rdi
    r8 = v4263;

    // 0x1417e3fc5: mov rcx, r8
    rcx = v4276;

    // 0x1417e3fcc: mov r10, r8
    r10 = v4276;

    // 0x1417e3fdd: mov rcx, r12
    rcx = v3770;

    // 0x1417e3ff3: sub r9, r15
    r9 = t49;

    // 0x1417e401b: mov r10, r14
    r10 = v4267;

    // 0x1417e401e: xor r10, rdi
    r10 = v4376;

    // 0x1417e4025: mov rcx, r10
    rcx = v4387;

    // 0x1417e402c: mov r12, r10
    r12 = v4387;

    // 0x1417e4073: mov rdi, r14
    rdi = v4267;

    // 0x1417e4076: xor rdi, rsi
    rdi = v4475;

    // 0x1417e407d: mov rcx, rdi
    rcx = v4486;

    // 0x1417e4084: mov r10, rdi
    r10 = v4486;

    // 0x1417e40c3: mov rdx, r14
    rdx = v4267;

    // 0x1417e40c6: xor rdx, rax
    rdx = v4565;

    // 0x1417e40cd: mov rcx, rdx
    rcx = v4576;

    // 0x1417e40d4: mov rdi, rdx
    rdi = v4576;

    // 0x1417e40e4: mov r8, rsi
    r8 = v4612;

    // 0x1417e40f5: mov rax, rdi
    rax = v4643;

    // 0x1417e40f8: sub rax, r15
    rax = t50;

    // 0x1417e40ff: sub rax, r9
    rax = v4652;

    // 0x1417e410c: add rsi, rax
    rsi = t51;

    // 0x1417e410f: mov r13, qword ptr [rbp - 0x38]
    r13 = v3485;

    // 0x1417e4124: mov rdx, r14
    rdx = v4267;

    // 0x1417e4127: xor rdx, rax
    rdx = v4709;

    // 0x1417e412e: mov rcx, rdx
    rcx = v4720;

    // 0x1417e4135: mov r10, rdx
    r10 = v4720;

    // 0x1417e414e: mov rdx, r10
    rdx = v4760;

    // 0x1417e4151: sub rdx, r15
    rdx = t52;

    // 0x1417e4154: sub rdx, r9
    rdx = v4773;

    // 0x1417e4157: sub rdx, rsi
    rdx = v4781;

    // 0x1417e4164: mov r14, qword ptr [rbp - 0x48]
    r14 = v3036;

    // 0x1417e4168: mov r11, r14
    r11 = v4799;

    // 0x1417e416b: xor r11, r8
    r11 = v4797;

    // 0x1417e4172: mov rcx, r11
    rcx = v4810;

    // 0x1417e4179: mov rax, r11
    rax = v4810;

    // 0x1417e418d: add rbx, rdx
    rbx = t53;

    // 0x1417e41a1: mov r8, r14
    r8 = v4799;

    // 0x1417e41a4: xor r8, rdx
    r8 = v4860;

    // 0x1417e41ab: mov rcx, r8
    rcx = v4871;

    // 0x1417e41b2: mov r11, r8
    r11 = v4871;

    // 0x1417e41dd: mov r11, r14
    r11 = v4799;

    // 0x1417e41e0: xor r11, rdx
    r11 = v4927;

    // 0x1417e41e7: mov rcx, r11
    rcx = v4938;

    // 0x1417e41ee: mov r12, r11
    r12 = v4938;

    // 0x1417e4213: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2833;

    // 0x1417e421a: mov r9, qword ptr [rbp - 0x10]
    r9 = v2861;

    // 0x1417e4221: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4346;

    // 0x1417e4225: add rdx, rsi
    rdx = v4767;

    // 0x1417e4228: add rdx, r15
    rdx = v4244;

    // 0x1417e422b: add rdx, rbx
    rdx = v5021;

    // 0x1417e4238: sub r12, rdx
    r12 = t54;

    // 0x1417e425c: mov r12, r14
    r12 = v4799;

    // 0x1417e425f: xor r12, r8
    r12 = v5084;

    // 0x1417e4266: mov rcx, r12
    rcx = v5095;

    // 0x1417e426d: mov r13, r12
    r13 = v5095;

    // 0x1417e42a2: xor r14, r8
    r14 = v5168;

    // 0x1417e42a9: mov rcx, r14
    rcx = v5177;

    // 0x1417e42b0: mov r13, r14
    r13 = v5177;

    // 0x1417e42cb: mov rax, r13
    rax = v5226;

    // 0x1417e42ce: sub rax, r15
    rax = t55;

    // 0x1417e42d1: sub rax, qword ptr [rbp - 0x28]
    rax = v5235;

    // 0x1417e42d5: sub rax, rsi
    rax = v5243;

    // 0x1417e42d8: sub rax, rbx
    rax = v5251;

    // 0x1417e42db: mov rsi, qword ptr [rbp - 8]
    rsi = v5060;

    // 0x1417e42df: sub rax, rsi
    rax = v5259;

    // 0x1417e42ec: add rcx, rax
    rcx = t56;

    // 0x1417e42ef: add rdx, qword ptr [rbp - 0x78]
    rdx = t57;

    // 0x1417e42f3: add rdx, rsi
    rdx = v5287;

    // 0x1417e4300: add rax, rdx
    rax = t58;

    // 0x1417e4307: add rax, rcx
    rax = v5305;

    // 0x1417e431b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4612;

    // 0x1417e4323: sub r10, rax
    r10 = v4760;

    // 0x1417e4333: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4691;

    // 0x1417e433b: add r12, rax
    r12 = v5348;

    // 0x1417e433e: mov rax, r12
    rax = v5376;

    // 0x1417e4344: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5047;

    // 0x1417e4350: sub r13, r12
    r13 = v5226;

    // 0x1417e4353: sub r13, rax
    r13 = v5411;

    // 0x1417e4363: mov r14, rax
    r14 = v5429;

    // 0x1417e4370: mov r11, qword ptr [rbp - 0x50]
    r11 = v4166;

    // 0x1417e4374: imul rdi, r11
    rdi = t59;

    // 0x1417e4382: imul rax, r11
    rax = t60;

    // 0x1417e4386: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3347;

    // 0x1417e438a: or r11, rcx
    r11 = v5441;

    // 0x1417e4397: lea r10, [rax + r8]
    r10 = t61;

    // 0x1417e43a3: sub rax, r10
    rax = v5449;

    // 0x1417e43b0: add r10, rax
    r10 = t62;

    // 0x1417e43b3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4318;

    // 0x1417e43c2: sub rax, r10
    rax = v5481;

    // 0x1417e43cf: add r10, rax
    r10 = t63;

    // 0x1417e43da: sub rax, r10
    rax = v5516;

    // 0x1417e43e7: add rdx, rax
    rdx = t64;

    // 0x1417e43f2: sub rax, rdx
    rax = v5549;

    // 0x1417e43f5: add r8, rax
    r8 = t65;

    // 0x1417e43f8: mov rdx, rsi
    rdx = v5394;

    // 0x1417e4406: sub rax, r8
    rax = v5582;

    // 0x1417e4413: add r15, rax
    r15 = t66;

    // 0x1417e4416: or rsi, rcx
    rsi = v5499;

    // 0x1417e4419: mov r10, rcx
    r10 = v5499;

    // 0x1417e441c: or rsi, r11
    rsi = v5455;

    // 0x1417e441f: or rsi, r9
    rsi = v5642;

    // 0x1417e442c: mov r8, qword ptr [rbp - 0x60]
    r8 = v3049;

    // 0x1417e4430: imul rbx, r8
    rbx = t67;

    // 0x1417e444b: mov r13, r9
    r13 = v5208;

    // 0x1417e444e: or r13, rdx
    r13 = v5598;

    // 0x1417e4451: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2805;

    // 0x1417e4458: sub rdx, r8
    rdx = t68;

    // 0x1417e445b: mov rax, r11
    rax = v5455;

    // 0x1417e445e: imul rax, rdx
    rax = t69;

    // 0x1417e4462: mov r9, qword ptr [rbp - 0x18]
    r9 = v4460;

    // 0x1417e4466: mov rcx, r9
    rcx = v5723;

    // 0x1417e4469: sub rcx, r8
    rcx = t70;

    // 0x1417e446c: sub rcx, rax
    rcx = t71;

    // 0x1417e446f: sub rdx, rax
    rdx = t72;

    // 0x1417e4472: lea r15, [rax + r8]
    r15 = t73;

    // 0x1417e447a: add r15, rcx
    r15 = v5751;

    // 0x1417e447d: sub rdx, rcx
    rdx = v5743;

    // 0x1417e4480: mov rcx, rdx
    rcx = v5765;

    // 0x1417e4483: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3062;

    // 0x1417e448a: sub r14, r9
    r14 = v5775;

    // 0x1417e448d: imul r11, r14
    r11 = t74;

    // 0x1417e4491: add r9, r11
    r9 = v5785;

    // 0x1417e44a2: mov rax, qword ptr [rbp - 0x68]
    rax = v3077;

    // 0x1417e44aa: sub rax, r9
    rax = t75;

    // 0x1417e44b1: add r11, rax
    r11 = v5785;

    // 0x1417e44b4: sub r14, r11
    r14 = t76;

    // 0x1417e44b7: mov r11, qword ptr [rbp - 0x30]
    r11 = v4612;

    // 0x1417e44bb: or rsi, r11
    rsi = v5649;

    // 0x1417e44be: mov r10, r14
    r10 = v5836;

    // 0x1417e44c5: or r11, r13
    r11 = v5700;

    // 0x1417e44c8: mov r8, qword ptr [rbp - 0x38]
    r8 = v4691;

    // 0x1417e44cc: or r11, r8
    r11 = v5866;

    // 0x1417e44d3: add rcx, r15
    rcx = v5757;

    // 0x1417e44d6: mov r15, qword ptr [rbp - 0xa0]
    r15 = v2673;

    // 0x1417e44dd: mov r9, qword ptr [rbp - 0x10]
    r9 = v5317;

    // 0x1417e44f6: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2818;

    // 0x1417e44fd: sub rcx, r9
    rcx = t77;

    // 0x1417e450a: add r11, rcx
    r11 = t78;

    // 0x1417e451a: or rsi, r8
    rsi = v5846;

    // 0x1417e451d: imul r11, rsi
    r11 = t79;

    // 0x1417e4521: add rcx, r11
    rcx = v5959;

    // 0x1417e4528: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2957;

    // 0x1417e452f: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3023;

    // 0x1417e4536: sub r9, rcx
    r9 = t80;

    // 0x1417e4539: imul r9, rsi
    r9 = t81;

    // 0x1417e453d: add r9, rcx
    r9 = t82;

    // 0x1417e4547: add rbx, qword ptr [rbp - 0x60]
    rbx = v3049;

    // 0x1417e4552: mov r9, qword ptr [rbp - 0x18]
    r9 = v5789;

    // 0x1417e4556: sub rdx, r9
    rdx = t83;

    // 0x1417e4559: sub rdx, rax
    rdx = v6038;

    // 0x1417e455c: sub rdx, r10
    rdx = v6046;

    // 0x1417e4563: sub r14, r10
    r14 = v5836;

    // 0x1417e4566: sub r14, rdx
    r14 = v6066;

    // 0x1417e456d: add rax, r9
    rax = v6036;

    // 0x1417e4570: add rax, r10
    rax = v6086;

    // 0x1417e4573: add rax, rdx
    rax = v6094;

    // 0x1417e4576: add rax, r14
    rax = v6102;

    // 0x1417e4580: add r12, qword ptr [rbp - 0x78]
    r12 = v2792;

    // 0x1417e4584: add r12, qword ptr [rbp - 0x28]
    r12 = v6129;

    // 0x1417e4595: add rax, qword ptr [rbp - 0x80]
    rax = v6147;

    // 0x1417e45a0: add rdi, qword ptr [rbp - 0x70]
    rdi = t84;

    // 0x1417e45a4: add rdi, qword ptr [rbp - 0x20]
    rdi = v6174;

    // 0x1417e45a8: add rdi, qword ptr [rbp - 0x50]
    rdi = v6182;

    // 0x1417e45ac: add rdi, qword ptr [rbp - 0x48]
    rdi = v6190;

    // 0x1417e45b0: add rdi, qword ptr [rbp - 8]
    rdi = v6198;

    // 0x1417e45b4: add rdi, qword ptr [rbp - 0x90]
    rdi = v6206;

    // 0x1417e45bb: add rdi, qword ptr [rbp - 0x88]
    rdi = v6214;

    // 0x1417e45c2: add rdi, qword ptr [rbp - 0x10]
    rdi = t85;

    // 0x1417e45d0: add rax, rdi
    rax = t86;

    // 0x1417e45d3: mov r12, r15
    r12 = v5887;

    // 0x1417e45dd: pop rbp
    rbp = v2057;

    // 0x140393267: mov rsp, r12
    rsp = v6248;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5879;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5963;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v5998;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6017;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6110;

    // 0x140067bbd: mov rdi, rcx
    rdi = v6276;

    // 0x140067bca: mov r15, rdx
    r15 = v6332;

    // 0x140067bcd: imul r15, rax
    r15 = t87;

    // 0x140067bd1: mov r10, r15
    r10 = v6428;

    // 0x140067bd4: shr r10, 0x20
    r10 = t88;

    // 0x140067bd8: mov rcx, r15
    rcx = v6428;

    // 0x140067bdb: shr rcx, 0x3c
    rcx = t89;

    // 0x140067bdf: shr r10, cl
    r10 = t90;

    // 0x140067cbe: pop rbx
    rbx = v6326;

    // 0x140067cbf: pop rdi
    rdi = v6328;

    // 0x140067cc0: pop rsi
    rsi = v6296;

    // 0x140067cc1: pop r14
    r14 = v6288;

    // 0x140067cc3: pop r15
    r15 = v6312;

    // 0x14038d0ae: pop rax
    rax = v6472;

    // 0x14038d0c9: pop rax
    rax = v6720;

    // 0x14038d18b: pop rbx
    rbx = v6482;

    // 0x14038d18c: pop rax
    rax = v6767;

    // 0x1428c9c73: mov rax, qword ptr [r12]
    rax = v7116;

    // 0x1423f782b: mov rbp, rsp
    rbp = v7209;

    // 0x1423f7835: mov rcx, qword ptr [r12 + 0x50]
    rcx = v6491;

    // 0x1423f7841: mov r9, qword ptr [r12 + 0xa8]
    r9 = v6754;

    // 0x1423f7853: mov rdx, rcx
    rdx = v7231;

    // 0x1423f7856: and rdx, rax
    rdx = t91;

    // 0x1423f7859: lea rdi, [rcx + 0x10]
    rdi = t92;

    // 0x1423f785d: and rdi, rax
    rdi = t93;

    // 0x1423f7860: shr rcx, 0x28
    rcx = t94;

    // 0x1423f7867: adc ecx, 0
    rcx = t95;

    // 0x1423f786a: mov r8, qword ptr [r12 + 0x198]
    r8 = v7170;

    // 0x1423f7872: shl rcx, 0x28
    rcx = t96;

    // 0x1423f7876: or rcx, rdi
    rcx = t97;

    // 0x1423f78ae: sub rdx, rcx
    rdx = t98;

    // 0x1423f78b1: imul rdx, rax
    rdx = v7358;

    // 0x1423f78f3: mov r10, r9
    r10 = v7244;

    // 0x1423f78f6: sub r10, rcx
    r10 = t99;

    // 0x1423f78f9: add r10, rdi
    r10 = t100;

    // 0x1423f78fc: add rcx, rdx
    rcx = t101;

    // 0x1423f78ff: sub r10, rdx
    r10 = t102;

    // 0x1423f790c: add rdx, r10
    rdx = t103;

    // 0x1423f790f: mov rdi, qword ptr [r12]
    rdi = v7149;

    // 0x1423f791e: mov rax, qword ptr [r12 + 8]
    rax = v6443;

    // 0x1423f792a: mov rax, qword ptr [r12 + 0x30]
    rax = v6282;

    // 0x1423f7933: mov rax, qword ptr [r12 + 0x48]
    rax = v6286;

    // 0x1423f793c: mov rax, qword ptr [r12 + 0x88]
    rax = v6488;

    // 0x1423f794b: mov rax, qword ptr [r12 + 0xc0]
    rax = v6829;

    // 0x1423f795a: mov rax, qword ptr [r12 + 0xe8]
    rax = v6306;

    // 0x1423f7969: mov rax, qword ptr [r12 + 0xf0]
    rax = v6845;

    // 0x1423f7978: mov rdi, qword ptr [r12 + 0x100]
    rdi = v6494;

    // 0x1423f7987: mov rdi, qword ptr [r12 + 0x108]
    rdi = v6314;

    // 0x1423f7996: mov r13, qword ptr [r12 + 0x150]
    r13 = v6842;

    // 0x1423f799e: mov rdi, qword ptr [r12 + 0x158]
    rdi = v6485;

    // 0x1423f79ad: mov rdi, qword ptr [r12 + 0x170]
    rdi = v6332;

    // 0x1423f79ca: mov r10, rsi
    r10 = v7645;

    // 0x1423f79cd: xor r10, rdi
    r10 = v7647;

    // 0x1423f79d4: mov rcx, r10
    rcx = v7658;

    // 0x1423f79db: mov rdx, r10
    rdx = v7658;

    // 0x1423f79f6: mov r11, rsi
    r11 = v7645;

    // 0x1423f79f9: xor r11, r10
    r11 = v7698;

    // 0x1423f7a00: mov rcx, r11
    rcx = v7709;

    // 0x1423f7a07: mov rdi, r11
    rdi = v7709;

    // 0x1423f7a32: mov r11, rsi
    r11 = v7645;

    // 0x1423f7a35: xor r11, rdx
    r11 = v7765;

    // 0x1423f7a3c: mov rcx, r11
    rcx = v7776;

    // 0x1423f7a43: mov rbx, r11
    rbx = v7776;

    // 0x1423f7a6b: mov r8, r11
    r8 = v7832;

    // 0x1423f7a6e: sub r8, r13
    r8 = t104;

    // 0x1423f7a73: or rcx, r10
    rcx = v7758;

    // 0x1423f7a83: mov r14, rsi
    r14 = v7645;

    // 0x1423f7a86: xor r14, r10
    r14 = v7860;

    // 0x1423f7a8d: mov rcx, r14
    rcx = v7871;

    // 0x1423f7a94: mov r15, r14
    r15 = v7871;

    // 0x1423f7abf: mov r14, rcx
    r14 = v7932;

    // 0x1423f7ad3: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7290;

    // 0x1423f7ada: mov r10, r9
    r10 = v7244;

    // 0x1423f7ae3: mov rdi, r11
    rdi = v7973;

    // 0x1423f7af6: mov rdi, r9
    rdi = v7244;

    // 0x1423f7af9: sub rdi, r13
    rdi = t105;

    // 0x1423f7afc: add rdi, rcx
    rdi = t106;

    // 0x1423f7b0a: add rdi, rbx
    rdi = v8011;

    // 0x1423f7b0d: mov rcx, r14
    rcx = v7939;

    // 0x1423f7b10: imul rcx, r8
    rcx = v7836;

    // 0x1423f7b14: sub rdi, rcx
    rdi = t107;

    // 0x1423f7b21: add rbx, rdi
    rbx = t108;

    // 0x1423f7b24: sub r8, rcx
    r8 = t109;

    // 0x1423f7b27: lea rdi, [rcx + r13]
    rdi = t110;

    // 0x1423f7b2b: imul rbx, qword ptr [rbp - 0x18]
    rbx = v8065;

    // 0x1423f7b30: add rdi, rbx
    rdi = t111;

    // 0x1423f7b33: sub r8, rbx
    r8 = t112;

    // 0x1423f7b5d: mov rax, qword ptr [rbp - 0x20]
    rax = v7526;

    // 0x1423f7b61: mov rcx, rax
    rcx = v8132;

    // 0x1423f7b67: mov r10, rsi
    r10 = v7645;

    // 0x1423f7b77: mov r14, rax
    r14 = v8132;

    // 0x1423f7b7a: sub r14, rsi
    r14 = v8171;

    // 0x1423f7b85: mov r15, rsi
    r15 = v7645;

    // 0x1423f7bb0: mov r15, rax
    r15 = v8262;

    // 0x1423f7bb3: mov rsi, rax
    rsi = v8262;

    // 0x1423f7bbd: mov rcx, r15
    rcx = v8282;

    // 0x1423f7bc4: mov r10, r15
    r10 = v8282;

    // 0x1423f7bdf: mov r15, rax
    r15 = v8262;

    // 0x1423f7be9: mov rcx, r15
    rcx = v8333;

    // 0x1423f7bf0: mov rdx, r15
    rdx = v8333;

    // 0x1423f7bf7: shr rdx, cl
    rdx = v8348;

    // 0x1423f7c1f: mov r15, rax
    r15 = v8262;

    // 0x1423f7c29: mov rcx, r15
    rcx = v8411;

    // 0x1423f7c37: mov r12, r15
    r12 = v8411;

    // 0x1423f7c77: mov rcx, rsi
    rcx = v8514;

    // 0x1423f7c7e: mov r12, rsi
    r12 = v8514;

    // 0x1423f7cb2: add rbx, r8
    rbx = v8095;

    // 0x1423f7cb5: mov r8, qword ptr [rbp - 0x10]
    r8 = v7417;

    // 0x1423f7ccb: mov rax, qword ptr [rbp - 0x40]
    rax = v7290;

    // 0x1423f7cec: mov r14, qword ptr [rbp - 0x30]
    r14 = v8019;

    // 0x1423f7cfd: sub rcx, r11
    rcx = v8667;

    // 0x1423f7d0a: add rdi, r11
    rdi = v8689;

    // 0x1423f7d0d: add rdi, rcx
    rdi = v8697;

    // 0x1423f7d21: mov r9, rax
    r9 = v8615;

    // 0x1423f7d3f: mov rdx, rsi
    rdx = v8611;

    // 0x1423f7d49: mov rcx, rsi
    rcx = v8611;

    // 0x1423f7d59: mov rsi, r13
    rsi = v7617;

    // 0x1423f7d5c: neg rsi
    rsi = t113;

    // 0x1423f7d5f: and rsi, r10
    rsi = t114;

    // 0x1423f7d62: mov rdi, rdx
    rdi = v8764;

    // 0x1423f7d65: sub rdi, r13
    rdi = t115;

    // 0x1423f7d6c: mov r8, r13
    r8 = v7617;

    // 0x1423f7d6f: mov r11, r13
    r11 = v7617;

    // 0x1423f7d72: shr r8, 0x28
    r8 = t116;

    // 0x1423f7d7a: adc edx, -1
    rdx = t117;

    // 0x1423f7d7d: sub edx, r8d
    rdx = t118;

    // 0x1423f7d80: and rdi, r10
    rdi = t119;

    // 0x1423f7d86: adc edx, 0
    rdx = t120;

    // 0x1423f7d89: shl rdx, 0x28
    rdx = t121;

    // 0x1423f7d8d: or rdx, rdi
    rdx = t122;

    // 0x1423f7d9a: mov rdi, rdx
    rdi = v8890;

    // 0x1423f7d9d: xor rdi, rsi
    rdi = t123;

    // 0x1423f7da0: imul rdi, rsi
    rdi = t124;

    // 0x1423f7da4: mov rcx, rdi
    rcx = v8908;

    // 0x1423f7da7: shr rcx, 0x3c
    rcx = t125;

    // 0x1423f7dab: mov rax, rdi
    rax = v8908;

    // 0x1423f7dae: shr rax, 0x20
    rax = t126;

    // 0x1423f7db2: shr rax, cl
    rax = t127;

    // 0x1423f7db5: xor rax, rdi
    rax = t128;

    // 0x1423f7db8: imul rax, rsi
    rax = t129;

    // 0x1423f7dc6: mov r8, rdx
    r8 = v8890;

    // 0x1423f7dc9: xor r8, rdi
    r8 = t130;

    // 0x1423f7dcc: imul r8, rdi
    r8 = t131;

    // 0x1423f7dd0: mov rcx, r8
    rcx = v8959;

    // 0x1423f7dd3: shr rcx, 0x3c
    rcx = t132;

    // 0x1423f7dd7: mov rsi, r8
    rsi = v8959;

    // 0x1423f7dda: shr rsi, 0x20
    rsi = t133;

    // 0x1423f7dde: shr rsi, cl
    rsi = t134;

    // 0x1423f7de1: xor rsi, r8
    rsi = t135;

    // 0x1423f7de4: imul rsi, rdi
    rsi = t136;

    // 0x1423f7de8: xor rax, rsi
    rax = t137;

    // 0x1423f7df5: mov r8, rdx
    r8 = v8890;

    // 0x1423f7df8: xor r8, rdi
    r8 = t138;

    // 0x1423f7dfb: imul r8, rdi
    r8 = t139;

    // 0x1423f7dff: mov rcx, r8
    rcx = v9017;

    // 0x1423f7e02: shr rcx, 0x3c
    rcx = t140;

    // 0x1423f7e06: mov r10, r8
    r10 = v9017;

    // 0x1423f7e09: shr r10, 0x20
    r10 = t141;

    // 0x1423f7e0d: shr r10, cl
    r10 = t142;

    // 0x1423f7e1a: xor rcx, rax
    rcx = t143;

    // 0x1423f7e1d: xor r10, r8
    r10 = t144;

    // 0x1423f7e20: imul r10, rdi
    r10 = t145;

    // 0x1423f7e24: xor r10, rsi
    r10 = t146;

    // 0x1423f7e31: xor rdi, r10
    rdi = t147;

    // 0x1423f7e36: or rdi, rcx
    rdi = t148;

    // 0x1423f7e39: sete al
    rax = t149;

    // 0x1423f7e46: xor rdx, rdi
    rdx = t150;

    // 0x1423f7e49: imul rdx, rdi
    rdx = t151;

    // 0x1423f7e4d: mov rcx, rdx
    rcx = v9107;

    // 0x1423f7e50: shr rcx, 0x3c
    rcx = t152;

    // 0x1423f7e54: mov r8, rdx
    r8 = v9107;

    // 0x1423f7e57: shr r8, 0x20
    r8 = t153;

    // 0x1423f7e5b: shr r8, cl
    r8 = t154;

    // 0x1423f7e5e: xor r8, rdx
    r8 = t155;

    // 0x1423f7e61: imul r8, rdi
    r8 = t156;

    // 0x1423f7e65: xor r8, rsi
    r8 = t157;

    // 0x1423f7e77: sete dl
    rdx = t158;

    // 0x1423f7e7a: mov r10, rdx
    r10 = v9171;

    // 0x1423f7e87: mov r8, qword ptr [rbp - 0x88]
    r8 = v7231;

    // 0x1423f7e8e: mov rdi, r8
    rdi = v9177;

    // 0x1423f7e91: xor rdi, rsi
    rdi = t159;

    // 0x1423f7e94: imul rdi, rsi
    rdi = t160;

    // 0x1423f7e98: mov rcx, rdi
    rcx = v9188;

    // 0x1423f7e9b: shr rcx, 0x3c
    rcx = t161;

    // 0x1423f7e9f: mov rdx, rdi
    rdx = v9188;

    // 0x1423f7ea2: shr rdx, 0x20
    rdx = t162;

    // 0x1423f7ea6: shr rdx, cl
    rdx = t163;

    // 0x1423f7ea9: and r10d, eax
    r10 = t164;

    // 0x1423f7eb3: xor rdx, rdi
    rdx = t165;

    // 0x1423f7eb6: imul rdx, rsi
    rdx = t166;

    // 0x1423f7ec4: mov rdi, r8
    rdi = v9177;

    // 0x1423f7ec7: xor rdi, rsi
    rdi = t167;

    // 0x1423f7eca: imul rdi, rsi
    rdi = t168;

    // 0x1423f7ece: mov rcx, rdi
    rcx = v9258;

    // 0x1423f7ed1: shr rcx, 0x3c
    rcx = t169;

    // 0x1423f7ed5: mov rax, rdi
    rax = v9258;

    // 0x1423f7ed8: shr rax, 0x20
    rax = t170;

    // 0x1423f7edc: shr rax, cl
    rax = t171;

    // 0x1423f7edf: xor rax, rdi
    rax = t172;

    // 0x1423f7ee2: imul rax, rsi
    rax = t173;

    // 0x1423f7ee6: xor rdx, rax
    rdx = t174;

    // 0x1423f7ef3: mov rdi, r8
    rdi = v9177;

    // 0x1423f7ef6: mov rbx, r8
    rbx = v9177;

    // 0x1423f7ef9: xor rdi, rsi
    rdi = t175;

    // 0x1423f7efc: imul rdi, rsi
    rdi = t176;

    // 0x1423f7f00: mov rcx, rdi
    rcx = v9318;

    // 0x1423f7f03: shr rcx, 0x3c
    rcx = t177;

    // 0x1423f7f07: mov r8, rdi
    r8 = v9318;

    // 0x1423f7f0a: shr r8, 0x20
    r8 = t178;

    // 0x1423f7f0e: shr r8, cl
    r8 = t179;

    // 0x1423f7f1b: xor rcx, rdx
    rcx = t180;

    // 0x1423f7f1e: xor r8, rdi
    r8 = t181;

    // 0x1423f7f21: imul r8, rsi
    r8 = t182;

    // 0x1423f7f25: xor r8, rax
    r8 = t183;

    // 0x1423f7f32: xor rdx, r8
    rdx = t184;

    // 0x1423f7f35: or rdx, rcx
    rdx = t185;

    // 0x1423f7f42: mov rdi, rbx
    rdi = v9309;

    // 0x1423f7f45: mov r15, rbx
    r15 = v9309;

    // 0x1423f7f48: xor rdi, rsi
    rdi = t186;

    // 0x1423f7f4b: imul rdi, rsi
    rdi = t187;

    // 0x1423f7f4f: mov rcx, rdi
    rcx = v9403;

    // 0x1423f7f52: shr rcx, 0x3c
    rcx = t188;

    // 0x1423f7f56: mov r8, rdi
    r8 = v9403;

    // 0x1423f7f59: shr r8, 0x20
    r8 = t189;

    // 0x1423f7f5d: shr r8, cl
    r8 = t190;

    // 0x1423f7f60: xor r8, rdi
    r8 = t191;

    // 0x1423f7f63: imul r8, rsi
    r8 = t192;

    // 0x1423f7f67: xor r8, rax
    r8 = t193;

    // 0x1423f7f74: xor rcx, r8
    rcx = t194;

    // 0x1423f7f77: mov rdi, r10
    rdi = v9218;

    // 0x1423f7f7a: or rdi, qword ptr [rbp - 0x98]
    rdi = t195;

    // 0x1423f7f92: mov r8, rdi
    r8 = v9461;

    // 0x1423f7f95: imul r8, rsi
    r8 = t196;

    // 0x1423f7fa3: mov r13, qword ptr [rbp - 0x18]
    r13 = v7343;

    // 0x1423f7fc2: imul r12, rdi
    r12 = t197;

    // 0x1423f7fd0: add rsi, r12
    rsi = t198;

    // 0x1423f7fd3: imul rsi, r8
    rsi = v9532;

    // 0x1423f7fe4: sub r12, rsi
    r12 = t199;

    // 0x1423f7ff1: add rdi, r12
    rdi = t200;

    // 0x1423f7fff: mov r10, rdi
    r10 = v9595;

    // 0x1423f8004: or rcx, rdx
    rcx = t201;

    // 0x1423f8007: sete sil
    rsi = t202;

    // 0x1423f800b: mov rdi, rsi
    rdi = v9615;

    // 0x1423f8018: mov rsi, r15
    rsi = v9394;

    // 0x1423f801b: xor rsi, rdx
    rsi = t203;

    // 0x1423f801e: imul rsi, rdx
    rsi = t204;

    // 0x1423f8022: mov rcx, rsi
    rcx = v9630;

    // 0x1423f8025: shr rcx, 0x3c
    rcx = t205;

    // 0x1423f8029: mov r8, rsi
    r8 = v9630;

    // 0x1423f802c: shr r8, 0x20
    r8 = t206;

    // 0x1423f8030: shr r8, cl
    r8 = t207;

    // 0x1423f8033: and edi, r13d
    rdi = t208;

    // 0x1423f803a: xor r8, rsi
    r8 = t209;

    // 0x1423f803d: imul r8, rdx
    r8 = t210;

    // 0x1423f8041: xor r8, rax
    r8 = t211;

    // 0x1423f804b: lea rax, [r12 + r8]
    rax = t212;

    // 0x1423f804f: mov rcx, r10
    rcx = v9599;

    // 0x1423f8059: sub rax, r10
    rax = v9707;

    // 0x1423f8066: add rdx, rax
    rdx = t213;

    // 0x1423f8069: imul rdx, rdi
    rdx = t214;

    // 0x1423f8074: mov r10, qword ptr [rbp - 0x10]
    r10 = v7417;

    // 0x1423f807e: lea rsi, [rcx + rdx]
    rsi = v9740;

    // 0x1423f8089: mov rdx, r12
    rdx = v9564;

    // 0x1423f808c: sub rdx, rsi
    rdx = t215;

    // 0x1423f8099: add rcx, rdx
    rcx = t216;

    // 0x1423f80b1: sub rdx, rcx
    rdx = v9781;

    // 0x1423f80be: mov rdi, r11
    rdi = v8824;

    // 0x1423f80c1: xor rdi, rax
    rdi = t217;

    // 0x1423f80c4: imul rdi, rax
    rdi = t218;

    // 0x1423f80c8: mov rcx, rdi
    rcx = v9846;

    // 0x1423f80cb: shr rcx, 0x3c
    rcx = t219;

    // 0x1423f80cf: mov rsi, rdi
    rsi = v9846;

    // 0x1423f80d2: shr rsi, 0x20
    rsi = t220;

    // 0x1423f80d6: shr rsi, cl
    rsi = t221;

    // 0x1423f80e3: add rcx, rdx
    rcx = t222;

    // 0x1423f80ed: xor rsi, rdi
    rsi = t223;

    // 0x1423f80f0: imul rsi, rax
    rsi = t224;

    // 0x1423f80fe: mov rdi, r11
    rdi = v8824;

    // 0x1423f8101: xor rdi, rdx
    rdi = t225;

    // 0x1423f8104: imul rdi, rdx
    rdi = t226;

    // 0x1423f8108: mov rcx, rdi
    rcx = v9918;

    // 0x1423f810b: shr rcx, 0x3c
    rcx = t227;

    // 0x1423f810f: mov rax, rdi
    rax = v9918;

    // 0x1423f8112: shr rax, 0x20
    rax = t228;

    // 0x1423f8116: shr rax, cl
    rax = t229;

    // 0x1423f8119: xor rax, rdi
    rax = t230;

    // 0x1423f811c: imul rax, rdx
    rax = t231;

    // 0x1423f8120: xor rsi, rax
    rsi = t232;

    // 0x1423f812d: xor rdx, rsi
    rdx = t233;

    // 0x1423f813a: mov r8, r11
    r8 = v8824;

    // 0x1423f8144: xor r8, rdi
    r8 = t234;

    // 0x1423f8147: imul r8, rdi
    r8 = t235;

    // 0x1423f814b: mov rcx, r8
    rcx = v9996;

    // 0x1423f814e: shr rcx, 0x3c
    rcx = t236;

    // 0x1423f8152: mov rsi, r8
    rsi = v9996;

    // 0x1423f8155: shr rsi, 0x20
    rsi = t237;

    // 0x1423f8159: shr rsi, cl
    rsi = t238;

    // 0x1423f815c: xor rsi, r8
    rsi = t239;

    // 0x1423f815f: imul rsi, rdi
    rsi = t240;

    // 0x1423f8163: xor rsi, rax
    rsi = t241;

    // 0x1423f8170: mov r8, r11
    r8 = v8824;

    // 0x1423f8173: xor r8, rdi
    r8 = t242;

    // 0x1423f8176: imul r8, rdi
    r8 = t243;

    // 0x1423f817a: mov rcx, r8
    rcx = v10054;

    // 0x1423f817d: shr rcx, 0x3c
    rcx = t244;

    // 0x1423f8181: mov r9, r8
    r9 = v10054;

    // 0x1423f8184: shr r9, 0x20
    r9 = t245;

    // 0x1423f8188: shr r9, cl
    r9 = t246;

    // 0x1423f8195: xor rcx, rsi
    rcx = t247;

    // 0x1423f8198: or rcx, rdx
    rcx = t248;

    // 0x1423f819b: xor r9, r8
    r9 = t249;

    // 0x1423f819e: imul r9, rdi
    r9 = t250;

    // 0x1423f81a2: xor r9, rax
    r9 = t251;

    // 0x1423f81af: xor rax, r9
    rax = t252;

    // 0x1423f81b2: or rax, rcx
    rax = t253;

    // 0x1423f81b5: setne al
    rax = t254;

    // 0x1423f81b8: and al, r10b
    rax = t255;

    // 0x1423f81c4: mov rax, qword ptr [rbp - 0x20]
    rax = v7526;

    // 0x1423f81cd: mov r13, qword ptr [rbp - 0x80]
    r13 = v7645;

    // 0x1423f81e2: mov r9, rax
    r9 = v10148;

    // 0x1423f82b8: mov rdi, r14
    rdi = v10449;

    // 0x1423f82c2: mov rcx, rdi
    rcx = v10548;

    // 0x1423f82c9: mov rax, rdi
    rax = v10548;

    // 0x1423f82dd: mov r9, r14
    r9 = v10449;

    // 0x1423f82e7: mov rcx, r9
    rcx = v10588;

    // 0x1423f82ee: mov r10, r9
    r10 = v10588;

    // 0x1423f8328: mov rdi, r14
    rdi = v10449;

    // 0x1423f8339: mov rcx, rdi
    rcx = v10684;

    // 0x1423f8340: mov r8, rdi
    r8 = v10684;

    // 0x1423f8373: mov rdi, r14
    rdi = v10449;

    // 0x1423f837d: mov rcx, rdi
    rcx = v10758;

    // 0x1423f8384: mov r8, rdi
    r8 = v10758;

    // 0x1423f83ba: imul r10, rsi
    r10 = v10458;

    // 0x1423f84ae: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8705;

    // 0x1423f84b2: mov rsi, qword ptr [rbp - 0x100]
    rsi = v8745;

    // 0x1423f84d0: mov r13, rcx
    r13 = v11305;

    // 0x1423f84d3: mov r8, qword ptr [rbp - 0x60]
    r8 = v8575;

    // 0x1423f84e5: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8262;

    // 0x1423f84f0: mov rcx, rdx
    rcx = v11334;

    // 0x1423f84f7: mov rsi, rdx
    rsi = v11334;

    // 0x1423f8510: add r12, rsi
    r12 = t256;

    // 0x1423f8513: sub r12, qword ptr [rbp - 0xd0]
    r12 = v11392;

    // 0x1423f851a: sub r12, qword ptr [rbp - 0xd8]
    r12 = t257;

    // 0x1423f8521: mov rax, qword ptr [rbp - 0xc0]
    rax = v9877;

    // 0x1423f852c: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v9812;

    // 0x1423f8533: sub r12, rdx
    r12 = v11408;

    // 0x1423f8536: sub r12, rax
    r12 = v11424;

    // 0x1423f8539: mov rsi, rax
    rsi = v11418;

    // 0x1423f8546: add rax, r12
    rax = t258;

    // 0x1423f8549: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v9483;

    // 0x1423f8550: add rcx, qword ptr [rbp - 0xb0]
    rcx = t259;

    // 0x1423f8557: add rcx, qword ptr [rbp - 0xf0]
    rcx = t260;

    // 0x1423f855e: add rcx, qword ptr [rbp - 0xe0]
    rcx = t261;

    // 0x1423f8565: add rcx, rdx
    rcx = v11470;

    // 0x1423f8568: add rcx, rsi
    rcx = v11478;

    // 0x1423f856b: mov rdx, rcx
    rdx = v11486;

    // 0x1423f8578: add rcx, rdx
    rcx = t262;

    // 0x1423f857f: add rcx, rax
    rcx = v11498;

    // 0x1423f8582: mov r9, rcx
    r9 = v11510;

    // 0x1423f8589: mov rax, qword ptr [rbp - 0x30]
    rax = v8019;

    // 0x1423f8592: mov rdx, rax
    rdx = v11535;

    // 0x1423f8595: mov rax, qword ptr [rbp - 0xa8]
    rax = v7619;

    // 0x1423f859c: mov rcx, qword ptr [rbp - 0x130]
    rcx = v7500;

    // 0x1423f85a3: sub rax, rcx
    rax = t263;

    // 0x1423f85ac: or esi, dword ptr [rbp - 0x18]
    rsi = t264;

    // 0x1423f85af: imul rax, rsi
    rax = t265;

    // 0x1423f85b3: mov rdx, rsi
    rdx = v11566;

    // 0x1423f85d9: mov rdi, r15
    rdi = v11612;

    // 0x1423f85dc: sub rdi, rcx
    rdi = t266;

    // 0x1423f85df: sub rdi, rax
    rdi = t267;

    // 0x1423f85e2: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v9799;

    // 0x1423f85ed: add rdi, rax
    rdi = v11573;

    // 0x1423f85f0: add rcx, rdi
    rcx = t268;

    // 0x1423f85f3: neg rdi
    rdi = t269;

    // 0x1423f85f6: mov rax, r13
    rax = v11312;

    // 0x1423f85f9: or rax, r8
    rax = v11316;

    // 0x1423f8604: add rdi, rcx
    rdi = v11652;

    // 0x1423f8607: mov rbx, qword ptr [rbp - 0x118]
    rbx = v7112;

    // 0x1423f8615: mov r9, qword ptr [rbp - 0x110]
    r9 = v8611;

    // 0x1423f861c: mov rax, r9
    rax = v11724;

    // 0x1423f861f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7513;

    // 0x1423f8623: sub rax, rcx
    rax = t270;

    // 0x1423f8626: imul rax, rdx
    rax = t271;

    // 0x1423f862a: add rcx, rax
    rcx = t272;

    // 0x1423f8636: mov r11, rdi
    r11 = v11750;

    // 0x1423f866e: or r11, r14
    r11 = v11830;

    // 0x1423f867f: sub r11, rcx
    r11 = t273;

    // 0x1423f8686: sub rdi, rcx
    rdi = t274;

    // 0x1423f8689: add rcx, r11
    rcx = v11742;

    // 0x1423f868c: sub rdi, r11
    rdi = v11869;

    // 0x1423f868f: add r11, rax
    r11 = v11738;

    // 0x1423f869a: add rcx, rdi
    rcx = v11877;

    // 0x1423f869d: add r11, rdi
    r11 = v11893;

    // 0x1423f86a0: neg r11
    r11 = t275;

    // 0x1423f86a7: add r11, rcx
    r11 = v11916;

    // 0x1423f86ae: mov r14, qword ptr [rbp - 0xb8]
    r14 = v10449;

    // 0x1423f86b5: mov rax, r14
    rax = v11963;

    // 0x1423f86b8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7526;

    // 0x1423f86c3: add rax, rcx
    rax = v11967;

    // 0x1423f86ec: add rax, r10
    rax = v11981;

    // 0x1423f86ef: sub rdi, r10
    rdi = v12013;

    // 0x1423f86f6: mov r9, r8
    r9 = v11316;

    // 0x1423f86f9: add rdi, rax
    rdi = v12021;

    // 0x1423f8700: mov r8, rbx
    r8 = v11700;

    // 0x1423f8715: mov r13, qword ptr [rbp - 0x10]
    r13 = v11670;

    // 0x1423f8719: or r13, rsi
    r13 = v11638;

    // 0x1423f871c: imul rax, qword ptr [rbp - 0x90]
    rax = t276;

    // 0x1423f8732: add rcx, rax
    rcx = t277;

    // 0x1423f8735: mov rdi, qword ptr [rbp - 0x78]
    rdi = v9502;

    // 0x1423f8739: imul rcx, rdi
    rcx = v12102;

    // 0x1423f8741: or rdi, qword ptr [rbp - 0x68]
    rdi = v12110;

    // 0x1423f8745: or rdi, qword ptr [rbp - 0x18]
    rdi = t278;

    // 0x1423f8749: mov rax, qword ptr [rbp - 0x98]
    rax = v7932;

    // 0x1423f8750: or rax, rdi
    rax = t279;

    // 0x1423f8753: or rax, r13
    rax = v12143;

    // 0x1423f8756: or rax, qword ptr [rbp - 0x120]
    rax = t280;

    // 0x1423f875d: mov r10, qword ptr [rbp - 0x88]
    r10 = v7231;

    // 0x1423f8764: mov rcx, qword ptr [rbp - 0x108]
    rcx = v8824;

    // 0x1423f876b: sub r10, rcx
    r10 = t281;

    // 0x1423f876e: imul rax, r10
    rax = t282;

    // 0x1423f8772: add rax, rcx
    rax = t283;

    // 0x1423f8783: mov rax, qword ptr [rbp - 0x148]
    rax = v7539;

    // 0x1423f878a: imul r10, rax
    r10 = t284;

    // 0x1423f8792: add r10, rax
    r10 = v12201;

    // 0x1423f87a6: mov rbx, qword ptr [rbp - 0x40]
    rbx = v7290;

    // 0x1423f87ad: mov rax, r14
    rax = v11963;

    // 0x1423f87d1: imul r14, r11
    r14 = v12253;

    // 0x1423f87d5: mov r11, r10
    r11 = v12234;

    // 0x1423f87d8: mov rax, qword ptr [rbp - 0x150]
    rax = v7565;

    // 0x1423f87df: sub r11, rax
    r11 = t285;

    // 0x1423f87ec: add r12, r11
    r12 = t286;

    // 0x1423f87ef: add r12, r14
    r12 = t287;

    // 0x1423f8807: mov r14, rax
    r14 = v12292;

    // 0x1423f880a: sub r10, rax
    r10 = t288;

    // 0x1423f880d: sub r10, r12
    r10 = v12340;

    // 0x1423f881a: add r11, r10
    r11 = t289;

    // 0x1423f881d: mov rax, qword ptr [rbp - 0x28]
    rax = v11312;

    // 0x1423f8825: add r11, r12
    r11 = v12334;

    // 0x1423f8828: add r14, r11
    r14 = v12338;

    // 0x1423f8832: add r11, r14
    r11 = v12380;

    // 0x1423f8846: mov r11, qword ptr [rbp - 0x140]
    r11 = v7578;

    // 0x1423f8851: mov r14, qword ptr [rbp - 0x80]
    r14 = v7645;

    // 0x1423f8855: sub r11, r14
    r11 = v12421;

    // 0x1423f885c: mov r12, qword ptr [rbp - 0x138]
    r12 = v8145;

    // 0x1423f8863: sub r12, rdi
    r12 = v12441;

    // 0x1423f8866: add r12, r10
    r12 = v12423;

    // 0x1423f8869: mov r10, r15
    r10 = v11612;

    // 0x1423f886c: sub r10, r14
    r10 = v12459;

    // 0x1423f886f: sub r10, rdi
    r10 = v12461;

    // 0x1423f8876: add rdi, r10
    rdi = v12477;

    // 0x1423f8879: sub r12, r10
    r12 = v12451;

    // 0x1423f887c: sub r11, rdi
    r11 = v12429;

    // 0x1423f887f: add rdi, r14
    rdi = v12427;

    // 0x1423f8886: add rdi, r11
    rdi = v12513;

    // 0x1423f8889: sub r12, r11
    r12 = v12489;

    // 0x1423f8894: add r12, rdi
    r12 = v12517;

    // 0x1423f88a8: mov r10, qword ptr [rbp - 0x158]
    r10 = v7604;

    // 0x1423f88b7: add rdi, r10
    rdi = v12569;

    // 0x1423f88c1: mov rax, r8
    rax = v12062;

    // 0x1423f88c4: sub rcx, qword ptr [rbp - 0x38]
    rcx = t290;

    // 0x1423f88d2: add rdi, rcx
    rdi = t291;

    // 0x1423f88f0: or r10, qword ptr [rbp - 0x170]
    r10 = v7387;

    // 0x1423f88f7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11670;

    // 0x1423f88fb: or r10, rcx
    r10 = v12640;

    // 0x1423f88fe: imul r10, rdi
    r10 = v12610;

    // 0x1423f8902: add r10, r15
    r10 = t292;

    // 0x1423f890c: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v7619;

    // 0x1423f8913: mov r10, r14
    r10 = v12427;

    // 0x1423f8916: sub r10, rdi
    r10 = t293;

    // 0x1423f891d: add r10, rdi
    r10 = v12679;

    // 0x1423f8927: mov rdi, qword ptr [rbp - 0x168]
    rdi = v7591;

    // 0x1423f892e: mov r10, qword ptr [rbp - 0x160]
    r10 = v7632;

    // 0x1423f8935: sub rdi, r10
    rdi = t294;

    // 0x1423f8938: imul rdi, qword ptr [rbp - 0x30]
    rdi = t295;

    // 0x1423f893d: sub r15, r10
    r15 = t296;

    // 0x1423f8940: sub r15, rdi
    r15 = t297;

    // 0x1423f8947: mov rbx, rsi
    rbx = v11638;

    // 0x1423f894a: add r15, rdi
    r15 = v12726;

    // 0x1423f894d: add r10, r15
    r10 = t298;

    // 0x1423f8950: neg r15
    r15 = t299;

    // 0x1423f8957: add r15, r10
    r15 = v12760;

    // 0x1423f896b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7483;

    // 0x1423f8975: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9461;

    // 0x1423f897c: imul rsi, rcx
    rsi = t300;

    // 0x1423f8980: mov r9, rdx
    r9 = v12801;

    // 0x1423f8983: mov r10, rdx
    r10 = v12801;

    // 0x1423f8986: sub r9, rsi
    r9 = t301;

    // 0x1423f8993: add rdx, r9
    rdx = t302;

    // 0x1423f899b: mov rdi, qword ptr [rbp - 0x128]
    rdi = v9689;

    // 0x1423f89a2: add rdi, r9
    rdi = t303;

    // 0x1423f89a5: sub rdi, rdx
    rdi = v12845;

    // 0x1423f89b2: add r11, rdi
    r11 = t304;

    // 0x1423f89bf: imul r13, rcx
    r13 = t305;

    // 0x1423f89d0: mov r14, qword ptr [rbp - 0xa0]
    r14 = v7552;

    // 0x1423f89db: add rsi, rdx
    rsi = v12813;

    // 0x1423f89de: add r13, r14
    r13 = t306;

    // 0x1423f89e1: sub r14, rsi
    r14 = t307;

    // 0x1423f89e4: add r14, r8
    r14 = t308;

    // 0x1423f89e7: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9660;

    // 0x1423f89eb: imul r11, rdi
    r11 = t309;

    // 0x1423f89ef: sub r14, r11
    r14 = t310;

    // 0x1423f89fc: add r8, r14
    r8 = t311;

    // 0x1423f89ff: mov r12, r9
    r12 = v12821;

    // 0x1423f8a02: sub r12, rdx
    r12 = v12947;

    // 0x1423f8a05: sub r12, r11
    r12 = t312;

    // 0x1423f8a0c: sub r12, r8
    r12 = v12957;

    // 0x1423f8a19: add r14, r12
    r14 = t313;

    // 0x1423f8a1c: add r9, qword ptr [rbp - 0x50]
    r9 = t314;

    // 0x1423f8a20: sub r9, rdx
    r9 = v12987;

    // 0x1423f8a23: mov r10, qword ptr [rbp - 0x28]
    r10 = v11312;

    // 0x1423f8a2b: sub r9, r11
    r9 = t315;

    // 0x1423f8a2e: sub r9, r8
    r9 = v13009;

    // 0x1423f8a31: sub r9, r14
    r9 = v13017;

    // 0x1423f8a3e: add rdx, r9
    rdx = t316;

    // 0x1423f8a41: add rsi, r11
    rsi = t317;

    // 0x1423f8a44: add rsi, r8
    rsi = v13043;

    // 0x1423f8a47: add rsi, r14
    rsi = v13051;

    // 0x1423f8a54: add r8, rsi
    r8 = t318;

    // 0x1423f8a57: mov r14, qword ptr [rbp - 0x60]
    r14 = v12041;

    // 0x1423f8a5f: add r8, rdx
    r8 = v13069;

    // 0x1423f8a62: mov r12, rax
    r12 = v12598;

    // 0x1423f8a87: add rsi, rdx
    rsi = v13118;

    // 0x1423f8aa9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12085;

    // 0x1423f8aad: mov r11, qword ptr [rbp - 0x58]
    r11 = v12112;

    // 0x1423f8ab1: sub rcx, r11
    rcx = t319;

    // 0x1423f8abe: add rdx, rcx
    rdx = t320;

    // 0x1423f8ac6: sub rcx, rdx
    rcx = v13167;

    // 0x1423f8ad3: add rsi, rcx
    rsi = t321;

    // 0x1423f8ad6: imul rsi, rdi
    rsi = t322;

    // 0x1423f8ada: sub rcx, rsi
    rcx = t323;

    // 0x1423f8ae7: add rdi, rcx
    rdi = t324;

    // 0x1423f8aee: sub rcx, rdi
    rcx = v13211;

    // 0x1423f8afb: add r8, rcx
    r8 = t325;

    // 0x1423f8b02: sub rcx, r8
    rcx = v13233;

    // 0x1423f8b0f: add r9, rcx
    r9 = t326;

    // 0x1423f8b16: mov rax, r13
    rax = v12899;

    // 0x1423f8b19: add rax, r11
    rax = t327;

    // 0x1423f8b1c: add rax, rdx
    rax = v13279;

    // 0x1423f8b1f: add rax, rsi
    rax = t328;

    // 0x1423f8b22: add rax, rdi
    rax = v13295;

    // 0x1423f8b25: add rax, r8
    rax = v13303;

    // 0x1423f8b28: add rax, r9
    rax = v13311;

    // 0x1423f8b2b: mov rcx, rax
    rcx = v13319;

    // 0x1423f8b38: add rax, rcx
    rax = t329;

    // 0x1423f8b3b: add rax, qword ptr [rbp - 0x48]
    rax = t330;

    // 0x1423f8b46: pop rbp
    rbp = v6318;

    // 0x1403ba673: mov rsp, r12
    rsp = v13091;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11692;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11944;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12043;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12180;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12211;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12400;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12548;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6310;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6494;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v12579;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6318;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6450;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12660;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12695;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12780;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140024c14: mov rsi, r8
    rsi = v13379;

    // 0x140024c17: mov rax, rcx
    rax = v13373;

    // 0x140024c24: mov r9, rsi
    r9 = v13543;

    // 0x140024c27: imul r9, r8
    r9 = t331;

    // 0x140024c2b: mov r13, r9
    r13 = v13551;

    // 0x140024c2e: shr r13, 0x20
    r13 = t332;

    // 0x140024c32: mov rcx, r9
    rcx = v13551;

    // 0x140024c35: shr rcx, 0x3c
    rcx = t333;

    // 0x140024c39: shr r13, cl
    r13 = t334;

    // 0x140024c3c: mov rdi, rdx
    rdi = v13429;

    // 0x140024c3f: xor r13, r9
    r13 = t335;

    // 0x140024c42: imul r13, r8
    r13 = t336;

    // 0x140024c46: xor r13, rsi
    r13 = t337;

    // 0x140024c53: imul rcx, r13
    rcx = t338;

    // 0x140024c61: xor r9, rsi
    r9 = t339;

    // 0x140024c64: xor r9, rcx
    r9 = t340;

    // 0x140024c67: imul r8d, r13d, 0x81e98c1a
    r8 = t341;

    // 0x140024c6e: xor r8d, 0x7100a88
    r8 = t342;

    // 0x140024c7f: imul rcx, r13
    rcx = t343;

    // 0x140024c8a: sub r10, rcx
    r10 = t344;

    // 0x140024c92: lea rcx, [rsp + 0x38]
    rcx = 0x7fff001fef38;

    // 0x140024c97: lea rdx, [rsp + 0x34]
    rdx = 0x7fff001fef34;

    // 0x140024c9c: call r10
    rsp = 0x7fff001feef8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t345;
    *(uint8_t*)0x7fff001fee4e = t346;
    *(uint8_t*)0x7fff001fee4d = t347;
    *(uint8_t*)0x7fff001fee4c = t348;
    *(uint8_t*)0x7fff001fee4b = t349;
    *(uint8_t*)0x7fff001fee4a = t350;
    *(uint8_t*)0x7fff001fee49 = t351;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t352;
    *(uint8_t*)0x7fff001fee76 = t353;
    *(uint8_t*)0x7fff001fee75 = t354;
    *(uint8_t*)0x7fff001fee74 = t355;
    *(uint8_t*)0x7fff001fee73 = t356;
    *(uint8_t*)0x7fff001fee72 = t357;
    *(uint8_t*)0x7fff001fee71 = t358;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t359;
    *(uint8_t*)0x7fff001fee96 = t360;
    *(uint8_t*)0x7fff001fee95 = t361;
    *(uint8_t*)0x7fff001fee94 = t362;
    *(uint8_t*)0x7fff001fee93 = t363;
    *(uint8_t*)0x7fff001fee92 = t364;
    *(uint8_t*)0x7fff001fee91 = t365;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t366;
    *(uint8_t*)0x7fff001feece = t367;
    *(uint8_t*)0x7fff001feecd = t368;
    *(uint8_t*)0x7fff001feecc = t369;
    *(uint8_t*)0x7fff001feecb = t370;
    *(uint8_t*)0x7fff001feeca = t371;
    *(uint8_t*)0x7fff001feec9 = t372;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t373;
    *(uint8_t*)0x7fff001fee26 = t374;
    *(uint8_t*)0x7fff001fee25 = t375;
    *(uint8_t*)0x7fff001fee24 = t376;
    *(uint8_t*)0x7fff001fee23 = t377;
    *(uint8_t*)0x7fff001fee22 = t378;
    *(uint8_t*)0x7fff001fee21 = t379;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t380;
    *(uint8_t*)0x7fff001fef2e = t381;
    *(uint8_t*)0x7fff001fef2d = t382;
    *(uint8_t*)0x7fff001fef2c = t383;
    *(uint8_t*)0x7fff001fef2b = t384;
    *(uint8_t*)0x7fff001fef2a = t385;
    *(uint8_t*)0x7fff001fef29 = t386;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t387;
    *(uint8_t*)0x7fff001fef3e = t388;
    *(uint8_t*)0x7fff001fef3d = t389;
    *(uint8_t*)0x7fff001fef3c = t390;
    *(uint8_t*)0x7fff001fef3b = t391;
    *(uint8_t*)0x7fff001fef3a = t392;
    *(uint8_t*)0x7fff001fef39 = t393;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t394;
    *(uint8_t*)0x7fff001fef46 = t395;
    *(uint8_t*)0x7fff001fef45 = t396;
    *(uint8_t*)0x7fff001fef44 = t397;
    *(uint8_t*)0x7fff001fef43 = t398;
    *(uint8_t*)0x7fff001fef42 = t399;
    *(uint8_t*)0x7fff001fef41 = t400;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t401;
    *(uint8_t*)0x7fff001fef66 = t402;
    *(uint8_t*)0x7fff001fef65 = t403;
    *(uint8_t*)0x7fff001fef64 = t404;
    *(uint8_t*)0x7fff001fef63 = t405;
    *(uint8_t*)0x7fff001fef62 = t406;
    *(uint8_t*)0x7fff001fef61 = t407;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t408;
    *(uint8_t*)0x7fff001fef96 = t409;
    *(uint8_t*)0x7fff001fef95 = t410;
    *(uint8_t*)0x7fff001fef94 = t411;
    *(uint8_t*)0x7fff001fef93 = t412;
    *(uint8_t*)0x7fff001fef92 = t413;
    *(uint8_t*)0x7fff001fef91 = t414;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t415;
    *(uint8_t*)0x7fff001fef9e = t416;
    *(uint8_t*)0x7fff001fef9d = t417;
    *(uint8_t*)0x7fff001fef9c = t418;
    *(uint8_t*)0x7fff001fef9b = t419;
    *(uint8_t*)0x7fff001fef9a = t420;
    *(uint8_t*)0x7fff001fef99 = t421;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t422;
    *(uint8_t*)0x7fff001fefb6 = t423;
    *(uint8_t*)0x7fff001fefb5 = t424;
    *(uint8_t*)0x7fff001fefb4 = t425;
    *(uint8_t*)0x7fff001fefb3 = t426;
    *(uint8_t*)0x7fff001fefb2 = t427;
    *(uint8_t*)0x7fff001fefb1 = t428;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140478176: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b75a93: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b75aa4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1417e3aa9: push rbp
    *(uint8_t*)0x7fff001fee37 = t401;
    *(uint8_t*)0x7fff001fee36 = t402;
    *(uint8_t*)0x7fff001fee35 = t403;
    *(uint8_t*)0x7fff001fee34 = t404;
    *(uint8_t*)0x7fff001fee33 = t405;
    *(uint8_t*)0x7fff001fee32 = t406;
    *(uint8_t*)0x7fff001fee31 = t407;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1417e3ab8: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x1417e3ac1: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t429;
    *(uint8_t*)0x7fff001fed7e = t430;
    *(uint8_t*)0x7fff001fed7d = t431;
    *(uint8_t*)0x7fff001fed7c = t432;
    *(uint8_t*)0x7fff001fed7b = t433;
    *(uint8_t*)0x7fff001fed7a = t434;
    *(uint8_t*)0x7fff001fed79 = t435;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x1417e3acd: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t436;
    *(uint8_t*)0x7fff001fed6e = t437;
    *(uint8_t*)0x7fff001fed6d = t438;
    *(uint8_t*)0x7fff001fed6c = t439;
    *(uint8_t*)0x7fff001fed6b = t440;
    *(uint8_t*)0x7fff001fed6a = t441;
    *(uint8_t*)0x7fff001fed69 = t442;
    *(uint64_t*)0x7fff001fed68 = v2818;

    // 0x1417e3afd: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5fb2ff421e5a1b9e;

    // 0x1417e3b04: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2861;

    // 0x1417e3b14: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe265703179f7ce2e;

    // 0x1417e3b1b: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2891;

    // 0x1417e3b29: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe265703179f7ce2d;

    // 0x1417e3b3c: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2920;

    // 0x1417e3b55: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t443;
    *(uint8_t*)0x7fff001fed76 = t444;
    *(uint8_t*)0x7fff001fed75 = t445;
    *(uint8_t*)0x7fff001fed74 = t446;
    *(uint8_t*)0x7fff001fed73 = t447;
    *(uint8_t*)0x7fff001fed72 = t448;
    *(uint8_t*)0x7fff001fed71 = t449;
    *(uint64_t*)0x7fff001fed70 = v2957;

    // 0x1417e3b6e: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v2983;

    // 0x1417e3b75: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2918;

    // 0x1417e3b84: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t450;
    *(uint8_t*)0x7fff001fed86 = t451;
    *(uint8_t*)0x7fff001fed85 = t452;
    *(uint8_t*)0x7fff001fed84 = t453;
    *(uint8_t*)0x7fff001fed83 = t454;
    *(uint8_t*)0x7fff001fed82 = t455;
    *(uint8_t*)0x7fff001fed81 = t456;
    *(uint64_t*)0x7fff001fed80 = v3023;

    // 0x1417e3b93: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v3036;

    // 0x1417e3b9f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t457;
    *(uint8_t*)0x7fff001fedd6 = t458;
    *(uint8_t*)0x7fff001fedd5 = t459;
    *(uint8_t*)0x7fff001fedd4 = t460;
    *(uint8_t*)0x7fff001fedd3 = t461;
    *(uint8_t*)0x7fff001fedd2 = t462;
    *(uint8_t*)0x7fff001fedd1 = t463;
    *(uint64_t*)0x7fff001fedd0 = v3049;

    // 0x1417e3bab: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t464;
    *(uint8_t*)0x7fff001fed8e = t465;
    *(uint8_t*)0x7fff001fed8d = t466;
    *(uint8_t*)0x7fff001fed8c = t467;
    *(uint8_t*)0x7fff001fed8b = t468;
    *(uint8_t*)0x7fff001fed8a = t469;
    *(uint8_t*)0x7fff001fed89 = t470;
    *(uint64_t*)0x7fff001fed88 = v3062;

    // 0x1417e3bd7: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v2833;

    // 0x1417e3c63: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3077;

    // 0x1417e3c89: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v3176;

    // 0x1417e3cad: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3347;

    // 0x1417e3cc6: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x1417e3d0d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e3d3b: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3485;

    // 0x1417e3f53: cmp r14, rcx
    *(bytes<0>*)<sym> = t471;

    // 0x1417e3f5e: and ecx, r9d
    *(bytes<0>*)<sym> = t472;

    // 0x1417e3f61: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t473;
    *(uint8_t*)0x7fff001fede6 = t474;
    *(uint8_t*)0x7fff001fede5 = t475;
    *(uint8_t*)0x7fff001fede4 = t476;
    *(uint8_t*)0x7fff001fede3 = t477;
    *(uint8_t*)0x7fff001fede2 = t478;
    *(uint8_t*)0x7fff001fede1 = t479;
    *(uint64_t*)0x7fff001fede0 = v4166;

    // 0x1417e3fe2: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4318;

    // 0x1417e400a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x69977665a8a78954;

    // 0x1417e4050: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x77741a70dfbfdaaf;

    // 0x1417e4061: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4460;

    // 0x1417e4098: mov qword ptr [rcx + rdx], rax
    *(uint64_t*)0x7fff001ff008 = v3812;

    // 0x1417e40b2: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4eb7dcc20005584e;

    // 0x1417e40e7: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4612;

    // 0x1417e40fb: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v4346;

    // 0x1417e4116: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v4691;

    // 0x1417e423f: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v5047;

    // 0x1417e4247: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v5060;

    // 0x1417e4291: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x45e8a59e72a5bd4e;

    // 0x1417e430a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t480;
    *(uint8_t*)0x7fff001fee26 = t481;
    *(uint8_t*)0x7fff001fee25 = t482;
    *(uint8_t*)0x7fff001fee24 = t483;
    *(uint8_t*)0x7fff001fee23 = t484;
    *(uint8_t*)0x7fff001fee22 = t485;
    *(uint8_t*)0x7fff001fee21 = t486;
    *(uint64_t*)0x7fff001fee20 = v5317;

    // 0x1417e434c: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5396;

    // 0x1417e439f: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v5466;

    // 0x1417e43be: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v5501;

    // 0x1417e43d6: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v5534;

    // 0x1417e43ee: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5567;

    // 0x1417e43ff: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v5600;

    // 0x1417e443c: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v5668;

    // 0x1417e4444: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v5683;

    // 0x1417e4494: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t487;
    *(uint8_t*)0x7fff001fee1e = t488;
    *(uint8_t*)0x7fff001fee1d = t489;
    *(uint8_t*)0x7fff001fee1c = t490;
    *(uint8_t*)0x7fff001fee1b = t491;
    *(uint8_t*)0x7fff001fee1a = t492;
    *(uint8_t*)0x7fff001fee19 = t493;
    *(uint64_t*)0x7fff001fee18 = v5789;

    // 0x1417e44e1: mov qword ptr [r15], r9
    *(uint8_t*)0x7fff001fee47 = t494;
    *(uint8_t*)0x7fff001fee46 = t495;
    *(uint8_t*)0x7fff001fee45 = t496;
    *(uint8_t*)0x7fff001fee44 = t497;
    *(uint8_t*)0x7fff001fee43 = t498;
    *(uint8_t*)0x7fff001fee42 = t499;
    *(uint8_t*)0x7fff001fee41 = t500;
    *(uint64_t*)0x7fff001fee40 = v5889;

    // 0x1417e44e4: mov qword ptr [r15 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t501;
    *(uint8_t*)0x7fff001fee4e = t502;
    *(uint8_t*)0x7fff001fee4d = t503;
    *(uint8_t*)0x7fff001fee4c = t504;
    *(uint8_t*)0x7fff001fee4b = t505;
    *(uint8_t*)0x7fff001fee4a = t506;
    *(uint8_t*)0x7fff001fee49 = t507;
    *(uint64_t*)0x7fff001fee48 = v5879;

    // 0x1417e4524: mov qword ptr [r15 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t508;
    *(uint8_t*)0x7fff001fee76 = t509;
    *(uint8_t*)0x7fff001fee75 = t510;
    *(uint8_t*)0x7fff001fee74 = t511;
    *(uint8_t*)0x7fff001fee73 = t512;
    *(uint8_t*)0x7fff001fee72 = t513;
    *(uint8_t*)0x7fff001fee71 = t514;
    *(uint64_t*)0x7fff001fee70 = v5963;

    // 0x1417e4540: mov qword ptr [r15 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t515;
    *(uint8_t*)0x7fff001fef2e = t516;
    *(uint8_t*)0x7fff001fef2d = t517;
    *(uint8_t*)0x7fff001fef2c = t518;
    *(uint8_t*)0x7fff001fef2b = t519;
    *(uint8_t*)0x7fff001fef2a = t520;
    *(uint8_t*)0x7fff001fef29 = t521;
    *(uint64_t*)0x7fff001fef28 = v5998;

    // 0x1417e454b: mov qword ptr [r15 + 0x158], rbx
    *(uint8_t*)0x7fff001fef9f = t522;
    *(uint8_t*)0x7fff001fef9e = t523;
    *(uint8_t*)0x7fff001fef9d = t524;
    *(uint8_t*)0x7fff001fef9c = t525;
    *(uint8_t*)0x7fff001fef9b = t526;
    *(uint8_t*)0x7fff001fef9a = t527;
    *(uint8_t*)0x7fff001fef99 = t528;
    *(uint64_t*)0x7fff001fef98 = v6017;

    // 0x1417e4579: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t529;
    *(uint8_t*)0x7fff001fefb6 = t530;
    *(uint8_t*)0x7fff001fefb5 = t531;
    *(uint8_t*)0x7fff001fefb4 = t532;
    *(uint8_t*)0x7fff001fefb3 = t533;
    *(uint8_t*)0x7fff001fefb2 = t534;
    *(uint8_t*)0x7fff001fefb1 = t535;
    *(uint64_t*)0x7fff001fefb0 = v6110;

    // 0x1417e4599: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6155;

    // 0x140067bb2: push r15
    *(uint8_t*)0x7fff001feff7 = t536;
    *(uint8_t*)0x7fff001feff6 = t537;
    *(uint8_t*)0x7fff001feff5 = t538;
    *(uint8_t*)0x7fff001feff4 = t539;
    *(uint8_t*)0x7fff001feff3 = t540;
    *(uint8_t*)0x7fff001feff2 = t541;
    *(uint8_t*)0x7fff001feff1 = t542;
    *(uint64_t*)0x7fff001feff0 = v6312;

    // 0x140067bb4: push r14
    *(uint8_t*)0x7fff001fefef = t543;
    *(uint8_t*)0x7fff001fefee = t544;
    *(uint8_t*)0x7fff001fefed = t545;
    *(uint8_t*)0x7fff001fefec = t546;
    *(uint8_t*)0x7fff001fefeb = t547;
    *(uint8_t*)0x7fff001fefea = t548;
    *(uint8_t*)0x7fff001fefe9 = t549;
    *(uint64_t*)0x7fff001fefe8 = v6288;

    // 0x140067bb6: push rsi
    *(uint8_t*)0x7fff001fefe7 = t550;
    *(uint8_t*)0x7fff001fefe6 = t551;
    *(uint8_t*)0x7fff001fefe5 = t552;
    *(uint8_t*)0x7fff001fefe4 = t553;
    *(uint8_t*)0x7fff001fefe3 = t554;
    *(uint8_t*)0x7fff001fefe2 = t555;
    *(uint8_t*)0x7fff001fefe1 = t556;
    *(uint64_t*)0x7fff001fefe0 = v6296;

    // 0x140067bb7: push rdi
    *(uint8_t*)0x7fff001fefdf = t557;
    *(uint8_t*)0x7fff001fefde = t558;
    *(uint8_t*)0x7fff001fefdd = t559;
    *(uint8_t*)0x7fff001fefdc = t560;
    *(uint8_t*)0x7fff001fefdb = t561;
    *(uint8_t*)0x7fff001fefda = t562;
    *(uint8_t*)0x7fff001fefd9 = t563;
    *(uint64_t*)0x7fff001fefd8 = v6328;

    // 0x140067bb8: push rbx
    *(uint8_t*)0x7fff001fefd7 = t564;
    *(uint8_t*)0x7fff001fefd6 = t565;
    *(uint8_t*)0x7fff001fefd5 = t566;
    *(uint8_t*)0x7fff001fefd4 = t567;
    *(uint8_t*)0x7fff001fefd3 = t568;
    *(uint8_t*)0x7fff001fefd2 = t569;
    *(uint8_t*)0x7fff001fefd1 = t570;
    *(uint64_t*)0x7fff001fefd0 = v6326;

    // 0x140067be4: test r9, r9
    *(bytes<0>*)<sym> = v6306;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t571;
    *(uint8_t*)0x7fff001fee4e = t572;
    *(uint8_t*)0x7fff001fee4d = t573;
    *(uint8_t*)0x7fff001fee4c = t574;
    *(uint8_t*)0x7fff001fee4b = t575;
    *(uint8_t*)0x7fff001fee4a = t576;
    *(uint8_t*)0x7fff001fee49 = t577;
    *(uint64_t*)0x7fff001fee48 = v6443;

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
    *(uint8_t*)0x7fff001fee77 = t578;
    *(uint8_t*)0x7fff001fee76 = t579;
    *(uint8_t*)0x7fff001fee75 = t580;
    *(uint8_t*)0x7fff001fee74 = t581;
    *(uint8_t*)0x7fff001fee73 = t582;
    *(uint8_t*)0x7fff001fee72 = t583;
    *(uint8_t*)0x7fff001fee71 = t584;
    *(uint64_t*)0x7fff001fee70 = v6282;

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
    *(uint64_t*)0x7fff001fee88 = v6286;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t585;
    *(uint8_t*)0x7fff001fee96 = t586;
    *(uint8_t*)0x7fff001fee95 = t587;
    *(uint8_t*)0x7fff001fee94 = t588;
    *(uint8_t*)0x7fff001fee93 = t589;
    *(uint8_t*)0x7fff001fee92 = t590;
    *(uint8_t*)0x7fff001fee91 = t591;
    *(uint64_t*)0x7fff001fee90 = v6491;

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
    *(uint8_t*)0x7fff001feecf = t592;
    *(uint8_t*)0x7fff001feece = t593;
    *(uint8_t*)0x7fff001feecd = t594;
    *(uint8_t*)0x7fff001feecc = t595;
    *(uint8_t*)0x7fff001feecb = t596;
    *(uint8_t*)0x7fff001feeca = t597;
    *(uint8_t*)0x7fff001feec9 = t598;
    *(uint64_t*)0x7fff001feec8 = v6488;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v6472;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v6706;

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
    *(uint64_t*)0x7fff001fee30 = v6720;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6754;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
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
    *(uint64_t*)0x7fff001fee28 = v6767;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t599;
    *(uint8_t*)0x7fff001fee26 = t600;
    *(uint8_t*)0x7fff001fee25 = t601;
    *(uint8_t*)0x7fff001fee24 = t602;
    *(uint8_t*)0x7fff001fee23 = t603;
    *(uint8_t*)0x7fff001fee22 = t604;
    *(uint8_t*)0x7fff001fee21 = t605;
    *(uint64_t*)0x7fff001fee20 = v6482;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v6829;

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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t606;
    *(uint8_t*)0x7fff001fef2e = t607;
    *(uint8_t*)0x7fff001fef2d = t608;
    *(uint8_t*)0x7fff001fef2c = t609;
    *(uint8_t*)0x7fff001fef2b = t610;
    *(uint8_t*)0x7fff001fef2a = t611;
    *(uint8_t*)0x7fff001fef29 = t612;
    *(uint64_t*)0x7fff001fef28 = v6306;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v6845;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t613;
    *(uint8_t*)0x7fff001fef3e = t614;
    *(uint8_t*)0x7fff001fef3d = t615;
    *(uint8_t*)0x7fff001fef3c = t616;
    *(uint8_t*)0x7fff001fef3b = t617;
    *(uint8_t*)0x7fff001fef3a = t618;
    *(uint8_t*)0x7fff001fef39 = t619;
    *(uint64_t*)0x7fff001fef38 = v6310;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t620;
    *(uint8_t*)0x7fff001fef46 = t621;
    *(uint8_t*)0x7fff001fef45 = t622;
    *(uint8_t*)0x7fff001fef44 = t623;
    *(uint8_t*)0x7fff001fef43 = t624;
    *(uint8_t*)0x7fff001fef42 = t625;
    *(uint8_t*)0x7fff001fef41 = t626;
    *(uint64_t*)0x7fff001fef40 = v6494;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = v6314;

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
    *(uint8_t*)0x7fff001fef67 = t627;
    *(uint8_t*)0x7fff001fef66 = t628;
    *(uint8_t*)0x7fff001fef65 = t629;
    *(uint8_t*)0x7fff001fef64 = t630;
    *(uint8_t*)0x7fff001fef63 = t631;
    *(uint8_t*)0x7fff001fef62 = t632;
    *(uint8_t*)0x7fff001fef61 = t633;
    *(uint64_t*)0x7fff001fef60 = v6318;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = t634;
    *(uint8_t*)0x7fff001fef6e = t635;
    *(uint8_t*)0x7fff001fef6d = t636;
    *(uint8_t*)0x7fff001fef6c = t637;
    *(uint8_t*)0x7fff001fef6b = t638;
    *(uint8_t*)0x7fff001fef6a = t639;
    *(uint8_t*)0x7fff001fef69 = t640;
    *(uint64_t*)0x7fff001fef68 = v6450;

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
    *(uint8_t*)0x7fff001fef97 = t641;
    *(uint8_t*)0x7fff001fef96 = t642;
    *(uint8_t*)0x7fff001fef95 = t643;
    *(uint8_t*)0x7fff001fef94 = t644;
    *(uint8_t*)0x7fff001fef93 = t645;
    *(uint8_t*)0x7fff001fef92 = t646;
    *(uint8_t*)0x7fff001fef91 = t647;
    *(uint64_t*)0x7fff001fef90 = v6842;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t648;
    *(uint8_t*)0x7fff001fef9e = t649;
    *(uint8_t*)0x7fff001fef9d = t650;
    *(uint8_t*)0x7fff001fef9c = t651;
    *(uint8_t*)0x7fff001fef9b = t652;
    *(uint8_t*)0x7fff001fef9a = t653;
    *(uint8_t*)0x7fff001fef99 = t654;
    *(uint64_t*)0x7fff001fef98 = v6485;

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
    *(uint8_t*)0x7fff001fefb7 = t655;
    *(uint8_t*)0x7fff001fefb6 = t656;
    *(uint8_t*)0x7fff001fefb5 = t657;
    *(uint8_t*)0x7fff001fefb4 = t658;
    *(uint8_t*)0x7fff001fefb3 = t659;
    *(uint8_t*)0x7fff001fefb2 = t660;
    *(uint8_t*)0x7fff001fefb1 = t661;
    *(uint64_t*)0x7fff001fefb0 = v6332;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140393292: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7116;

    // 0x1428c9c84: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7149;

    // 0x1428c9c95: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7170;

    // 0x1423f782a: push rbp
    *(uint8_t*)0x7fff001fee37 = t627;
    *(uint8_t*)0x7fff001fee36 = t628;
    *(uint8_t*)0x7fff001fee35 = t629;
    *(uint8_t*)0x7fff001fee34 = t630;
    *(uint8_t*)0x7fff001fee33 = t631;
    *(uint8_t*)0x7fff001fee32 = t632;
    *(uint8_t*)0x7fff001fee31 = t633;
    *(uint64_t*)0x7fff001fee30 = v6318;

    // 0x1423f783a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t662;
    *(uint8_t*)0x7fff001fedae = t663;
    *(uint8_t*)0x7fff001fedad = t664;
    *(uint8_t*)0x7fff001fedac = t665;
    *(uint8_t*)0x7fff001fedab = t666;
    *(uint8_t*)0x7fff001fedaa = t667;
    *(uint8_t*)0x7fff001feda9 = t668;
    *(uint64_t*)0x7fff001feda8 = v7231;

    // 0x1423f7864: cmp rdi, rdx
    *(bytes<0>*)<sym> = t669;

    // 0x1423f7867: adc ecx, 0
    *(bytes<0>*)<sym> = t670;

    // 0x1423f7883: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x1b563ae044b72757;

    // 0x1423f7894: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x1b563ae044b72758;

    // 0x1423f7897: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x75;
    *(uint8_t*)0x7fff001fedf6 = 0xe5;
    *(uint8_t*)0x7fff001fedf5 = 0x52;
    *(uint8_t*)0x7fff001fedf4 = 0x30;
    *(uint8_t*)0x7fff001fedf3 = 0xb4;
    *(uint8_t*)0x7fff001fedf2 = 0x9;
    *(uint8_t*)0x7fff001fedf1 = 0x59;
    *(uint64_t*)0x7fff001fedf0 = v7290;

    // 0x1423f78a3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7343;

    // 0x1423f78c2: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xf6ed6ef2c0302f2b;

    // 0x1423f78c9: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v7387;

    // 0x1423f78dc: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xf6ed6ef2c0302f2c;

    // 0x1423f78e2: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7417;

    // 0x1423f7913: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x9d;
    *(uint8_t*)0x7fff001fed86 = 0x34;
    *(uint8_t*)0x7fff001fed85 = 0x98;
    *(uint8_t*)0x7fff001fed84 = 0xfb;
    *(uint8_t*)0x7fff001fed83 = 0x5a;
    *(uint8_t*)0x7fff001fed82 = 0xb1;
    *(uint8_t*)0x7fff001fed81 = 0xe;
    *(uint64_t*)0x7fff001fed80 = v7483;

    // 0x1423f7923: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t671;
    *(uint8_t*)0x7fff001fed06 = t672;
    *(uint8_t*)0x7fff001fed05 = t673;
    *(uint8_t*)0x7fff001fed04 = t674;
    *(uint8_t*)0x7fff001fed03 = t675;
    *(uint8_t*)0x7fff001fed02 = t676;
    *(uint8_t*)0x7fff001fed01 = t677;
    *(uint64_t*)0x7fff001fed00 = v7500;

    // 0x1423f792f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t678;
    *(uint8_t*)0x7fff001fedde = t679;
    *(uint8_t*)0x7fff001feddd = t680;
    *(uint8_t*)0x7fff001feddc = t681;
    *(uint8_t*)0x7fff001feddb = t682;
    *(uint8_t*)0x7fff001fedda = t683;
    *(uint8_t*)0x7fff001fedd9 = t684;
    *(uint64_t*)0x7fff001fedd8 = v7513;

    // 0x1423f7938: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7526;

    // 0x1423f7944: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t685;
    *(uint8_t*)0x7fff001fecee = t686;
    *(uint8_t*)0x7fff001feced = t687;
    *(uint8_t*)0x7fff001fecec = t688;
    *(uint8_t*)0x7fff001feceb = t689;
    *(uint8_t*)0x7fff001fecea = t690;
    *(uint8_t*)0x7fff001fece9 = t691;
    *(uint64_t*)0x7fff001fece8 = v7539;

    // 0x1423f7953: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v7552;

    // 0x1423f7962: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t692;
    *(uint8_t*)0x7fff001fece6 = t693;
    *(uint8_t*)0x7fff001fece5 = t694;
    *(uint8_t*)0x7fff001fece4 = t695;
    *(uint8_t*)0x7fff001fece3 = t696;
    *(uint8_t*)0x7fff001fece2 = t697;
    *(uint8_t*)0x7fff001fece1 = t698;
    *(uint64_t*)0x7fff001fece0 = v7565;

    // 0x1423f7971: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v7578;

    // 0x1423f7980: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t699;
    *(uint8_t*)0x7fff001fecce = t700;
    *(uint8_t*)0x7fff001feccd = t701;
    *(uint8_t*)0x7fff001feccc = t702;
    *(uint8_t*)0x7fff001feccb = t703;
    *(uint8_t*)0x7fff001fecca = t704;
    *(uint8_t*)0x7fff001fecc9 = t705;
    *(uint64_t*)0x7fff001fecc8 = v7591;

    // 0x1423f798f: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v7604;

    // 0x1423f79a6: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t706;
    *(uint8_t*)0x7fff001fed8e = t707;
    *(uint8_t*)0x7fff001fed8d = t708;
    *(uint8_t*)0x7fff001fed8c = t709;
    *(uint8_t*)0x7fff001fed8b = t710;
    *(uint8_t*)0x7fff001fed8a = t711;
    *(uint8_t*)0x7fff001fed89 = t712;
    *(uint64_t*)0x7fff001fed88 = v7619;

    // 0x1423f79b5: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t713;
    *(uint8_t*)0x7fff001fecd6 = t714;
    *(uint8_t*)0x7fff001fecd5 = t715;
    *(uint8_t*)0x7fff001fecd4 = t716;
    *(uint8_t*)0x7fff001fecd3 = t717;
    *(uint8_t*)0x7fff001fecd2 = t718;
    *(uint8_t*)0x7fff001fecd1 = t719;
    *(uint64_t*)0x7fff001fecd0 = v7632;

    // 0x1423f7ab2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f7ac2: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7932;

    // 0x1423f7b02: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8019;

    // 0x1423f7b6d: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8145;

    // 0x1423f7b7d: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7645;

    // 0x1423f7b8f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f7b95: cmp r10, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1423f7c1b: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v8262;

    // 0x1423f7c30: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v7112;

    // 0x1423f7c4b: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v8369;

    // 0x1423f7c9c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xafd8a280c52c9d9d;

    // 0x1423f7caa: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v8575;

    // 0x1423f7d10: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v8705;

    // 0x1423f7d38: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x2;
    *(uint8_t*)0x7fff001fed31 = 0x4c;
    *(uint64_t*)0x7fff001fed30 = v8745;

    // 0x1423f7d42: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8611;

    // 0x1423f7d76: cmp rsi, 1
    *(bytes<0>*)<sym> = t720;

    // 0x1423f7d7a: adc edx, -1
    *(bytes<0>*)<sym> = t721;

    // 0x1423f7d7d: sub edx, r8d
    *(bytes<0>*)<sym> = t722;

    // 0x1423f7d83: cmp rdi, rcx
    *(bytes<0>*)<sym> = v8859;

    // 0x1423f7d86: adc edx, 0
    *(bytes<0>*)<sym> = t723;

    // 0x1423f7e74: cmp r8, rcx
    *(bytes<0>*)<sym> = t724;

    // 0x1423f7ea9: and r10d, eax
    *(bytes<0>*)<sym> = t725;

    // 0x1423f7eac: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t726;
    *(uint8_t*)0x7fff001fed16 = t727;
    *(uint8_t*)0x7fff001fed15 = t728;
    *(uint8_t*)0x7fff001fed14 = t729;
    *(uint8_t*)0x7fff001fed13 = t730;
    *(uint8_t*)0x7fff001fed12 = t731;
    *(uint8_t*)0x7fff001fed11 = t732;
    *(uint64_t*)0x7fff001fed10 = v9218;

    // 0x1423f7f81: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t733;
    *(uint8_t*)0x7fff001feda6 = t734;
    *(uint8_t*)0x7fff001feda5 = t735;
    *(uint8_t*)0x7fff001feda4 = t736;
    *(uint8_t*)0x7fff001feda3 = t737;
    *(uint8_t*)0x7fff001feda2 = t738;
    *(uint8_t*)0x7fff001feda1 = t739;
    *(uint64_t*)0x7fff001feda0 = v9461;

    // 0x1423f7f99: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t740;
    *(uint8_t*)0x7fff001fed3e = t741;
    *(uint8_t*)0x7fff001fed3d = t742;
    *(uint8_t*)0x7fff001fed3c = t743;
    *(uint8_t*)0x7fff001fed3b = t744;
    *(uint8_t*)0x7fff001fed3a = t745;
    *(uint8_t*)0x7fff001fed39 = t746;
    *(uint64_t*)0x7fff001fed38 = v9483;

    // 0x1423f7faa: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9502;

    // 0x1423f7fd7: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t747;
    *(uint8_t*)0x7fff001fed46 = t748;
    *(uint8_t*)0x7fff001fed45 = t749;
    *(uint8_t*)0x7fff001fed44 = t750;
    *(uint8_t*)0x7fff001fed43 = t751;
    *(uint8_t*)0x7fff001fed42 = t752;
    *(uint8_t*)0x7fff001fed41 = t753;
    *(uint64_t*)0x7fff001fed40 = v9540;

    // 0x1423f7ff7: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9582;

    // 0x1423f8033: and edi, r13d
    *(bytes<0>*)<sym> = t754;

    // 0x1423f8036: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t755;
    *(uint8_t*)0x7fff001fee1e = t756;
    *(uint8_t*)0x7fff001fee1d = t757;
    *(uint8_t*)0x7fff001fee1c = t758;
    *(uint8_t*)0x7fff001fee1b = t759;
    *(uint8_t*)0x7fff001fee1a = t760;
    *(uint8_t*)0x7fff001fee19 = t761;
    *(uint64_t*)0x7fff001fee18 = v9660;

    // 0x1423f8044: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t762;
    *(uint8_t*)0x7fff001fed0e = t763;
    *(uint8_t*)0x7fff001fed0d = t764;
    *(uint8_t*)0x7fff001fed0c = t765;
    *(uint8_t*)0x7fff001fed0b = t766;
    *(uint8_t*)0x7fff001fed0a = t767;
    *(uint8_t*)0x7fff001fed09 = t768;
    *(uint64_t*)0x7fff001fed08 = v9689;

    // 0x1423f8052: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9599;

    // 0x1423f806d: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t769;
    *(uint8_t*)0x7fff001fed5e = t770;
    *(uint8_t*)0x7fff001fed5d = t771;
    *(uint8_t*)0x7fff001fed5c = t772;
    *(uint8_t*)0x7fff001fed5b = t773;
    *(uint8_t*)0x7fff001fed5a = t774;
    *(uint8_t*)0x7fff001fed59 = t775;
    *(uint64_t*)0x7fff001fed58 = v9740;

    // 0x1423f8082: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t776;
    *(uint8_t*)0x7fff001fed56 = t777;
    *(uint8_t*)0x7fff001fed55 = t778;
    *(uint8_t*)0x7fff001fed54 = t779;
    *(uint8_t*)0x7fff001fed53 = t780;
    *(uint8_t*)0x7fff001fed52 = t781;
    *(uint8_t*)0x7fff001fed51 = t782;
    *(uint64_t*)0x7fff001fed50 = v9766;

    // 0x1423f809f: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9799;

    // 0x1423f80aa: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9812;

    // 0x1423f80e6: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t783;
    *(uint8_t*)0x7fff001fed76 = t784;
    *(uint8_t*)0x7fff001fed75 = t785;
    *(uint8_t*)0x7fff001fed74 = t786;
    *(uint8_t*)0x7fff001fed73 = t787;
    *(uint8_t*)0x7fff001fed72 = t788;
    *(uint8_t*)0x7fff001fed71 = t789;
    *(uint64_t*)0x7fff001fed70 = v9877;

    // 0x1423f813d: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t790;
    *(uint8_t*)0x7fff001fed2e = t791;
    *(uint8_t*)0x7fff001fed2d = t792;
    *(uint8_t*)0x7fff001fed2c = t793;
    *(uint8_t*)0x7fff001fed2b = t794;
    *(uint8_t*)0x7fff001fed2a = t795;
    *(uint8_t*)0x7fff001fed29 = t796;
    *(uint64_t*)0x7fff001fed28 = v8824;

    // 0x1423f81bb: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1423f81f7: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f81ff: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f8235: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f824b: cmp cx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f8255: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f8286: test r14d, r14d
    *(bytes<0>*)<sym> = 0x400;

    // 0x1423f829b: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xfffffffffffffc00;

    // 0x1423f82a4: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f82ab: mov dword ptr [rbp - 0x6c], ecx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint32_t*)0x7fff001fedc4 = 0x1;

    // 0x1423f8313: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9668792e3fefe56c;

    // 0x1423f831a: mov byte ptr [rbp - 4], r9b
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1423f832b: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v10449;

    // 0x1423f835e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9528b3719bc758dc;

    // 0x1423f8365: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1423f83a8: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x62318f84ad03f3c8;

    // 0x1423f83ae: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1423f83f0: cmp r8w, si
    *(bytes<0>*)<sym> = 0xffc0;

    // 0x1423f842e: cmp dx, r8w
    *(bytes<0>*)<sym> = 0x1d;

    // 0x1423f843b: cmp bx, ax
    *(bytes<0>*)<sym> = 0x101;

    // 0x1423f8463: cmp r15w, r11w
    *(bytes<0>*)<sym> = 0xffe0;

    // 0x1423f8471: test ecx, 0x7e1
    *(bytes<0>*)<sym> = 0x7e0;

    // 0x1423f8481: cmp bx, 0x1f
    *(bytes<0>*)<sym> = 0xffff;

    // 0x1423f848d: test esi, esi
    *(bytes<0>*)<sym> = 0x7ff;

    // 0x1423f8495: cmp r11w, r13w
    *(bytes<0>*)<sym> = 0x20;

    // 0x1423f849d: cmp ax, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423f84b9: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x4c;
    *(uint64_t*)0x7fff001ff008 = v11264;

    // 0x1423f850c: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x7e;
    *(uint8_t*)0x7fff001fede6 = 0x9f;
    *(uint8_t*)0x7fff001fede5 = 0xce;
    *(uint8_t*)0x7fff001fede4 = 0xc6;
    *(uint8_t*)0x7fff001fede3 = 0x23;
    *(uint8_t*)0x7fff001fede2 = 0xcc;
    *(uint8_t*)0x7fff001fede1 = 0x87;
    *(uint64_t*)0x7fff001fede0 = v11374;

    // 0x1423f8585: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t797;
    *(uint8_t*)0x7fff001fedee = t798;
    *(uint8_t*)0x7fff001feded = t799;
    *(uint8_t*)0x7fff001fedec = t800;
    *(uint8_t*)0x7fff001fedeb = t801;
    *(uint8_t*)0x7fff001fedea = t802;
    *(uint8_t*)0x7fff001fede9 = t803;
    *(uint64_t*)0x7fff001fede8 = v11510;

    // 0x1423f85ac: or esi, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t804;

    // 0x1423f85b6: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t805;
    *(uint8_t*)0x7fff001fee06 = t806;
    *(uint8_t*)0x7fff001fee05 = t807;
    *(uint8_t*)0x7fff001fee04 = t808;
    *(uint8_t*)0x7fff001fee03 = t809;
    *(uint8_t*)0x7fff001fee02 = t810;
    *(uint8_t*)0x7fff001fee01 = t811;
    *(uint64_t*)0x7fff001fee00 = v11566;

    // 0x1423f85c8: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x65;
    *(uint8_t*)0x7fff001fedfe = 0xc0;
    *(uint8_t*)0x7fff001fedfd = 0x2e;
    *(uint8_t*)0x7fff001fedfc = 0x99;
    *(uint8_t*)0x7fff001fedfb = 0xd7;
    *(uint8_t*)0x7fff001fedfa = 0xf0;
    *(uint8_t*)0x7fff001fedf9 = 0xd;
    *(uint64_t*)0x7fff001fedf8 = v11592;

    // 0x1423f85fc: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11670;

    // 0x1423f860e: mov qword ptr [rbx], r9
    *(uint8_t*)0x7fff001fee47 = t812;
    *(uint8_t*)0x7fff001fee46 = t813;
    *(uint8_t*)0x7fff001fee45 = t814;
    *(uint8_t*)0x7fff001fee44 = t815;
    *(uint8_t*)0x7fff001fee43 = t816;
    *(uint8_t*)0x7fff001fee42 = t817;
    *(uint8_t*)0x7fff001fee41 = t818;
    *(uint64_t*)0x7fff001fee40 = v11518;

    // 0x1423f8611: mov qword ptr [rbx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t819;
    *(uint8_t*)0x7fff001fee4e = t820;
    *(uint8_t*)0x7fff001fee4d = t821;
    *(uint8_t*)0x7fff001fee4c = t822;
    *(uint8_t*)0x7fff001fee4b = t823;
    *(uint8_t*)0x7fff001fee4a = t824;
    *(uint8_t*)0x7fff001fee49 = t825;
    *(uint64_t*)0x7fff001fee48 = v11692;

    // 0x1423f864f: cmp rdi, r10
    *(bytes<0>*)<sym> = 0xffffffffffff0040;

    // 0x1423f8656: cmp r10, r11
    *(bytes<0>*)<sym> = 0xffe3;

    // 0x1423f8692: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11312;

    // 0x1423f86aa: mov qword ptr [rbx + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t826;
    *(uint8_t*)0x7fff001fee76 = t827;
    *(uint8_t*)0x7fff001fee75 = t828;
    *(uint8_t*)0x7fff001fee74 = t829;
    *(uint8_t*)0x7fff001fee73 = t830;
    *(uint8_t*)0x7fff001fee72 = t831;
    *(uint8_t*)0x7fff001fee71 = t832;
    *(uint64_t*)0x7fff001fee70 = v11944;

    // 0x1423f86fc: mov qword ptr [rbx + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v12043;

    // 0x1423f8724: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t833;
    *(uint8_t*)0x7fff001fee16 = t834;
    *(uint8_t*)0x7fff001fee15 = t835;
    *(uint8_t*)0x7fff001fee14 = t836;
    *(uint8_t*)0x7fff001fee13 = t837;
    *(uint8_t*)0x7fff001fee12 = t838;
    *(uint8_t*)0x7fff001fee11 = t839;
    *(uint64_t*)0x7fff001fee10 = v12085;

    // 0x1423f873d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t840;
    *(uint8_t*)0x7fff001fedde = t841;
    *(uint8_t*)0x7fff001feddd = t842;
    *(uint8_t*)0x7fff001feddc = t843;
    *(uint8_t*)0x7fff001feddb = t844;
    *(uint8_t*)0x7fff001fedda = t845;
    *(uint8_t*)0x7fff001fedd9 = t846;
    *(uint64_t*)0x7fff001fedd8 = v12112;

    // 0x1423f8775: mov qword ptr [rbx + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t847;
    *(uint8_t*)0x7fff001fee96 = t848;
    *(uint8_t*)0x7fff001fee95 = t849;
    *(uint8_t*)0x7fff001fee94 = t850;
    *(uint8_t*)0x7fff001fee93 = t851;
    *(uint8_t*)0x7fff001fee92 = t852;
    *(uint8_t*)0x7fff001fee91 = t853;
    *(uint64_t*)0x7fff001fee90 = v12180;

    // 0x1423f8795: mov qword ptr [rbx + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t854;
    *(uint8_t*)0x7fff001feece = t855;
    *(uint8_t*)0x7fff001feecd = t856;
    *(uint8_t*)0x7fff001feecc = t857;
    *(uint8_t*)0x7fff001feecb = t858;
    *(uint8_t*)0x7fff001feeca = t859;
    *(uint8_t*)0x7fff001feec9 = t860;
    *(uint64_t*)0x7fff001feec8 = v12211;

    // 0x1423f8835: mov qword ptr [r8 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t861;
    *(uint8_t*)0x7fff001fef2e = t862;
    *(uint8_t*)0x7fff001fef2d = t863;
    *(uint8_t*)0x7fff001fef2c = t864;
    *(uint8_t*)0x7fff001fef2b = t865;
    *(uint8_t*)0x7fff001fef2a = t866;
    *(uint8_t*)0x7fff001fef29 = t867;
    *(uint64_t*)0x7fff001fef28 = v12400;

    // 0x1423f888c: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12041;

    // 0x1423f8897: mov qword ptr [r8 + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12548;

    // 0x1423f88ba: mov qword ptr [r8 + 0x108], rdi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v12579;

    // 0x1423f8905: mov qword ptr [rax + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t868;
    *(uint8_t*)0x7fff001fef96 = t869;
    *(uint8_t*)0x7fff001fef95 = t870;
    *(uint8_t*)0x7fff001fef94 = t871;
    *(uint8_t*)0x7fff001fef93 = t872;
    *(uint8_t*)0x7fff001fef92 = t873;
    *(uint8_t*)0x7fff001fef91 = t874;
    *(uint64_t*)0x7fff001fef90 = v12660;

    // 0x1423f8920: mov qword ptr [rax + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t875;
    *(uint8_t*)0x7fff001fef9e = t876;
    *(uint8_t*)0x7fff001fef9d = t877;
    *(uint8_t*)0x7fff001fef9c = t878;
    *(uint8_t*)0x7fff001fef9b = t879;
    *(uint8_t*)0x7fff001fef9a = t880;
    *(uint8_t*)0x7fff001fef99 = t881;
    *(uint64_t*)0x7fff001fef98 = v12695;

    // 0x1423f895a: mov qword ptr [rax + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t882;
    *(uint8_t*)0x7fff001fefb6 = t883;
    *(uint8_t*)0x7fff001fefb5 = t884;
    *(uint8_t*)0x7fff001fefb4 = t885;
    *(uint8_t*)0x7fff001fefb3 = t886;
    *(uint8_t*)0x7fff001fefb2 = t887;
    *(uint8_t*)0x7fff001fefb1 = t888;
    *(uint64_t*)0x7fff001fefb0 = v12780;

    // 0x1423f8a65: mov qword ptr [rax + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t889;
    *(uint8_t*)0x7fff001fefde = t890;
    *(uint8_t*)0x7fff001fefdd = t891;
    *(uint8_t*)0x7fff001fefdc = t892;
    *(uint8_t*)0x7fff001fefdb = t893;
    *(uint8_t*)0x7fff001fefda = t894;
    *(uint8_t*)0x7fff001fefd9 = t895;
    *(uint64_t*)0x7fff001fefd8 = v13083;

    // 0x1423f8a8a: mov qword ptr [rax + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v13120;

    // 0x1423f8a9b: mov qword ptr [rax + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v13139;

    // 0x1423f8aa2: mov qword ptr [rax + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v12879;

    // 0x1403ba676: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xa6;
    *(uint64_t*)0x7fff001fee38 = 0x1403ba67b;

    // 0x1403ba683: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xa6;
    *(uint64_t*)0x7fff001feff8 = 0x1403ba687;

    // 0x140024c02: push r15
    *(uint8_t*)0x7fff001feff7 = t896;
    *(uint8_t*)0x7fff001feff6 = t897;
    *(uint8_t*)0x7fff001feff5 = t898;
    *(uint8_t*)0x7fff001feff4 = t899;
    *(uint8_t*)0x7fff001feff3 = t900;
    *(uint8_t*)0x7fff001feff2 = t901;
    *(uint8_t*)0x7fff001feff1 = t902;
    *(uint64_t*)0x7fff001feff0 = v13409;

    // 0x140024c04: push r14
    *(uint8_t*)0x7fff001fefef = t903;
    *(uint8_t*)0x7fff001fefee = t904;
    *(uint8_t*)0x7fff001fefed = t905;
    *(uint8_t*)0x7fff001fefec = t906;
    *(uint8_t*)0x7fff001fefeb = t907;
    *(uint8_t*)0x7fff001fefea = t908;
    *(uint8_t*)0x7fff001fefe9 = t909;
    *(uint64_t*)0x7fff001fefe8 = v13385;

    // 0x140024c06: push r13
    *(uint8_t*)0x7fff001fefe7 = t910;
    *(uint8_t*)0x7fff001fefe6 = t911;
    *(uint8_t*)0x7fff001fefe5 = t912;
    *(uint8_t*)0x7fff001fefe4 = t913;
    *(uint8_t*)0x7fff001fefe3 = t914;
    *(uint8_t*)0x7fff001fefe2 = t915;
    *(uint8_t*)0x7fff001fefe1 = t916;
    *(uint64_t*)0x7fff001fefe0 = v13407;

    // 0x140024c08: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v13383;

    // 0x140024c0a: push rsi
    *(uint8_t*)0x7fff001fefd7 = t917;
    *(uint8_t*)0x7fff001fefd6 = t918;
    *(uint8_t*)0x7fff001fefd5 = t919;
    *(uint8_t*)0x7fff001fefd4 = t920;
    *(uint8_t*)0x7fff001fefd3 = t921;
    *(uint8_t*)0x7fff001fefd2 = t922;
    *(uint8_t*)0x7fff001fefd1 = t923;
    *(uint64_t*)0x7fff001fefd0 = v13393;

    // 0x140024c0b: push rdi
    *(uint8_t*)0x7fff001fefcf = t924;
    *(uint8_t*)0x7fff001fefce = t925;
    *(uint8_t*)0x7fff001fefcd = t926;
    *(uint8_t*)0x7fff001fefcc = t927;
    *(uint8_t*)0x7fff001fefcb = t928;
    *(uint8_t*)0x7fff001fefca = t929;
    *(uint8_t*)0x7fff001fefc9 = t930;
    *(uint64_t*)0x7fff001fefc8 = v13425;

    // 0x140024c0c: push rbx
    *(uint8_t*)0x7fff001fefc7 = t931;
    *(uint8_t*)0x7fff001fefc6 = t932;
    *(uint8_t*)0x7fff001fefc5 = t933;
    *(uint8_t*)0x7fff001fefc4 = t934;
    *(uint8_t*)0x7fff001fefc3 = t935;
    *(uint8_t*)0x7fff001fefc2 = t936;
    *(uint8_t*)0x7fff001fefc1 = t937;
    *(uint64_t*)0x7fff001fefc0 = v13423;

    // 0x140024c67: imul r8d, r13d, 0x81e98c1a
    *(bytes<0>*)<sym> = t938;

    // 0x140024c6e: xor r8d, 0x7100a88
    *(bytes<0>*)<sym> = t939;

    // 0x140024c8d: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fef27 = t940;
    *(uint8_t*)0x7fff001fef26 = t941;
    *(uint8_t*)0x7fff001fef25 = t942;
    *(uint8_t*)0x7fff001fef24 = t943;
    *(uint8_t*)0x7fff001fef23 = t944;
    *(uint8_t*)0x7fff001fef22 = t945;
    *(uint8_t*)0x7fff001fef21 = t946;
    *(uint64_t*)0x7fff001fef20 = v13545;

    // 0x140024c9c: call r10
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x40;
    *(uint8_t*)0x7fff001feefa = 0x2;
    *(uint8_t*)0x7fff001feef9 = 0x4c;
    *(uint64_t*)0x7fff001feef8 = 0x140024c9f;

    // 0x49fba3c54a80a37a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0x49fba3c54a80a37c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0x49fba3c54a80a37e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0x49fba3c54a80a380: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0x49fba3c54a80a382: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0x49fba3c54a80a384: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0x49fba3c54a80a386: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0x49fba3c54a80a388: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0x49fba3c54a80a38a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0x49fba3c54a80a38c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0x49fba3c54a80a38e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0x49fba3c54a80a390: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0x49fba3c54a80a392: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0x49fba3c54a80a394: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0x49fba3c54a80a396: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0x49fba3c54a80a398: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0x49fba3c54a80a39a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0x49fba3c54a80a39c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0x49fba3c54a80a39e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0x49fba3c54a80a3a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0x49fba3c54a80a3a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0x49fba3c54a80a3a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0x49fba3c54a80a3a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0x49fba3c54a80a3a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0x49fba3c54a80a3aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0x49fba3c54a80a3ac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0x49fba3c54a80a3ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0x49fba3c54a80a3b0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0x49fba3c54a80a3b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0x49fba3c54a80a3b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0x49fba3c54a80a3b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0x49fba3c54a80a3b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0x49fba3c54a80a3ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0x49fba3c54a80a3bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0x49fba3c54a80a3be: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0x49fba3c54a80a3c0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0x49fba3c54a80a3c2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0x49fba3c54a80a3c4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;

    // 0x49fba3c54a80a3c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t985;
    *(uint8_t*)0x0 = t985;

    // 0x49fba3c54a80a3c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;

    // 0x49fba3c54a80a3ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t987;
    *(uint8_t*)0x0 = t987;
```
