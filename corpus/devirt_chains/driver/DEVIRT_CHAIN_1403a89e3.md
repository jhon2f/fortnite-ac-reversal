# Devirtualized pseudocode — chain driver_1403a89e3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a89e3` |
| seed | `0xe3fafd789b92668f` |
| insns_emulated | `3482` |
| expected_insns | `940` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25928` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 932 |
| raw mem_writes | 5981 |
| stmts after lifting | 2111 |
| constant-only writes before fold | 1087 |
| constant-only writes after fold  | 1087 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 576 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2592a
```

## CSE common sub-expressions

```
    t1 = (v3824 ^ v3820)
    t2 = (v3826 * v3820)
    t3 = (v3837 >> 0x3c)
    t4 = (v3846 >> 0x20)
    t5 = (v3848 >> (zext<64>(extract<7:0>(v3839)) & 0x3f))
    t6 = (v3855 ^ v3833)
    t7 = (v3870 * v3820)
    t8 = (v3883 ^ v3881)
    t9 = (v3885 * v3881)
   t10 = (v3896 >> 0x3c)
   t11 = (v3905 >> 0x20)
   t12 = (v3907 >> (zext<64>(extract<7:0>(v3898)) & 0x3f))
   t13 = (v3914 ^ v3892)
   t14 = (v3921 * v3881)
   t15 = (v3928 ^ v3877)
   t16 = (v3939 ^ v3932)
   t17 = (v3950 ^ v3948)
   t18 = (v3952 * v3948)
   t19 = (v3963 >> 0x3c)
   t20 = (v3983 >> 0x20)
   t21 = (v3985 >> (zext<64>(extract<7:0>(v3965)) & 0x3f))
   t22 = (v3992 ^ v3959)
   t23 = (v3999 * v3948)
   t24 = (v4006 ^ v3877)
   t25 = (v4017 ^ v4010)
   t26 = (v4019 | v3941)
   t27 = concat(0x0, ((v4038 == 1) ? 0x1 : 0x0))
   t28 = (v4044 ^ v4042)
   t29 = (v4046 * v4042)
   t30 = (v4057 >> 0x3c)
   t31 = (v4066 >> 0x20)
   t32 = (v4068 >> (zext<64>(extract<7:0>(v4059)) & 0x3f))
   t33 = (v4075 ^ v4053)
   t34 = (v4082 * v4042)
   t35 = (v4089 ^ v3877)
   t36 = concat(0x0, ((v4108 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v4129)
   t38 = (v3822 ^ v4143)
   t39 = (v4145 * v4143)
   t40 = (v4156 >> 0x3c)
   t41 = (v4165 >> 0x20)
   t42 = (v4167 >> (zext<64>(extract<7:0>(v4158)) & 0x3f))
   t43 = (v4174 ^ v4152)
   t44 = (v4181 * v4143)
   t45 = (v4188 ^ v3877)
   t46 = (v4410 * v4412)
   t47 = (v4431 * v4412)
   t48 = (v4439 * v4437)
   t49 = (v4433 + v4441)
   t50 = (v4494 + v4199)
   t51 = (v4496 * v4137)
   t52 = (v4521 - v4504)
   t53 = (v4544 + v4504)
   t54 = (v4748 - v4740)
   t55 = (v4758 + v4750)
   t56 = (v4776 ^ v4772)
   t57 = (v4778 * v4772)
   t58 = (v4789 >> 0x3c)
   t59 = (v4798 >> 0x20)
   t60 = (v4800 >> (zext<64>(extract<7:0>(v4791)) & 0x3f))
   t61 = (v4807 ^ v4785)
   t62 = (v4822 * v4772)
   t63 = (v4835 ^ v4833)
   t64 = (v4837 * v4833)
   t65 = (v4848 >> 0x3c)
   t66 = (v4857 >> 0x20)
   t67 = (v4859 >> (zext<64>(extract<7:0>(v4850)) & 0x3f))
   t68 = (v4866 ^ v4844)
   t69 = (v4873 * v4833)
   t70 = (v4829 ^ v4880)
   t71 = (v4891 ^ v4884)
   t72 = (v4902 ^ v4900)
   t73 = (v4904 * v4900)
   t74 = (v4915 >> 0x3c)
   t75 = (v4924 >> 0x20)
   t76 = (v4926 >> (zext<64>(extract<7:0>(v4917)) & 0x3f))
   t77 = (v4933 ^ v4911)
   t78 = (v4940 * v4900)
   t79 = (v4947 ^ v4880)
   t80 = (v4960 ^ v4958)
   t81 = (v4962 * v4958)
   t82 = (v4973 >> 0x3c)
   t83 = (v4982 >> 0x20)
   t84 = (v4984 >> (zext<64>(extract<7:0>(v4975)) & 0x3f))
   t85 = (v4998 ^ v4951)
   t86 = (v5000 | v4893)
   t87 = (v4991 ^ v4969)
   t88 = (v5014 * v4958)
   t89 = (v5021 ^ v4880)
   t90 = (v5032 ^ v5025)
   t91 = (v5054 - v4814)
   t92 = (v5034 | v5007)
   t93 = concat(0x0, ((v5093 == 1) ? 0x1 : 0x0))
   t94 = (v5101 ^ v5099)
   t95 = (v5103 * v5099)
   t96 = (v5114 >> 0x3c)
   t97 = (v5123 >> 0x20)
   t98 = (v5125 >> (zext<64>(extract<7:0>(v5116)) & 0x3f))
   t99 = zext<?>(v5139)
  t100 = (v5132 ^ v5110)
  t101 = (v5160 * v5099)
  t102 = (v5167 ^ v4880)
  t103 = (v5171 - v4814)
  t104 = (v5178 - v5077)
  t105 = (v5194 + v5186)
  t106 = (v5196 * v5147)
  t107 = (v5077 + v5391)
  t108 = (v5408 + v4814)
  t109 = (v5418 - v5410)
  t110 = (v5607 - v4814)
  t111 = (v5614 - v5077)
  t112 = (v5622 - v5391)
  t113 = (v5646 + v5638)
  t114 = (v5410 + v2792)
  t115 = (v5672 + v5664)
  t116 = (v5705 - v5707)
  t117 = concat(extract<63:8>(v5686), 0x0)
  t118 = concat(extract<63:8>(v5686), 0x6e)
  t119 = (v5787 | v5064)
  t120 = -(v5798)
  t121 = (v5806 * v5789)
  t122 = (v5709 - v5831)
  t123 = (v5875 - v5814)
  t124 = (v5814 + v5798)
  t125 = (v5937 - v5935)
  t126 = (v5939 * v5818)
  t127 = (v5951 - v5935)
  t128 = (v5953 - v5947)
  t129 = (v5935 + v5973)
  t130 = -(v5973)
  t131 = (v6040 - v6033)
  t132 = (v6050 + v6042)
  t133 = (v6089 + v6083)
  t134 = zext<?>(v6122)
  t135 = zext<?>(v6130)
  t136 = zext<?>(v6161)
  t137 = zext<?>(v6164)
  t138 = zext<?>(v6172)
  t139 = (v6189 >> 0x19)
  t140 = zext<?>(v6198)
  t141 = zext<?>(v6201)
  t142 = zext<?>(v6236)
  t143 = zext<?>(v6239)
  t144 = concat(0x0, (((~(v6273) & ~(v6277)) == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v6299)
  t146 = (v6300 << 0x19)
  t147 = zext<?>(v6326)
  t148 = zext<?>(v6334)
  t149 = (v6120 >> 0x32)
  t150 = zext<?>(v6360)
  t151 = concat(0x0, (((~(v6426) & ~(v6430)) == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v6434)
  t153 = zext<?>(v6443)
  t154 = concat(0x0, ((v6464 == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v6468)
  t156 = zext<?>(v6476)
  t157 = zext<?>(v6484)
  t158 = zext<?>(v6493)
  t159 = zext<?>(v6510)
  t160 = (v6511 << 0x32)
  t161 = (v6317 & v6526)
  t162 = (v6528 - v6535)
  t163 = (v6537 + v6519)
  t164 = (v6545 * v6609)
  t165 = -(v6535)
  t166 = (v6824 - v6611)
  t167 = (v6814 + v6846)
  t168 = -(v6846)
  t169 = (v6895 + v4192)
  t170 = (v6897 * v6915)
  t171 = (v6921 * v6915)
  t172 = (v6927 * v6915)
  t173 = (v7007 * v7033)
  t174 = (v7040 + v6999)
  t175 = (v7065 * v7072)
  t176 = (v7078 * v7080)
  t177 = (v7082 + v7074)
  t178 = (v7105 + v4456)
  t179 = (v7072 * v7080)
  t180 = (v7131 - v7125)
  t181 = (v7133 + v7121)
  t182 = (v7086 + v7125)
  t183 = (v7157 - v7125)
  t184 = (v7167 - v6917)
  t185 = (v7177 + v7169)
  t186 = (v7187 + v6929)
  t187 = (v6929 - v7197)
  t188 = (v7215 + v7207)
  t189 = (v7233 * v7015)
  t190 = (v7245 + v7241)
  t191 = (v7269 - v7241)
  t192 = (v6917 + v2792)
  t193 = (v7310 + v7302)
  t194 = (v7347 + v7339)
  t195 = (v7339 - v7357)
  t196 = (v7369 + v7361)
  t197 = (v7371 * v5140)
  t198 = (v7361 - v7379)
  t199 = (v7391 + v7383)
  t200 = (v7413 + v7405)
  t201 = (v6923 + v2954)
  t202 = (v7427 + v7197)
  t203 = (v7443 + v7357)
  t204 = (v7451 + v7379)
  t205 = (v7483 + v7475)
  t206 = (v7485 + v5686)
  t207 = (v7667 * v7665)
  t208 = (v7673 >> 0x20)
  t209 = (v7682 >> 0x3c)
  t210 = (v7675 >> (zext<64>(extract<7:0>(v7684)) & 0x3f))
  t211 = (v7691 ^ v7669)
  t212 = (v7700 * v7665)
  t213 = (v7707 ^ v7661)
  t214 = (v7663 << 0x30)
  t215 = (v7718 | v7557)
  t216 = (v7732 * v7711)
  t217 = -(v7734)
  t218 = (v7750 * v7711)
  t219 = (v7756 ^ v7661)
  t220 = (v7758 ^ v7752)
  t221 = (v7772 * v7711)
  t222 = (v7778 - v7774)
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
  t307 = extract<63:56>(v2805)
  t308 = extract<55:48>(v2805)
  t309 = extract<47:40>(v2805)
  t310 = extract<39:32>(v2805)
  t311 = extract<31:24>(v2805)
  t312 = extract<23:16>(v2805)
  t313 = extract<15:8>(v2805)
  t314 = extract<63:56>(v2818)
  t315 = extract<55:48>(v2818)
  t316 = extract<47:40>(v2818)
  t317 = extract<39:32>(v2818)
  t318 = extract<31:24>(v2818)
  t319 = extract<23:16>(v2818)
  t320 = extract<15:8>(v2818)
  t321 = extract<63:56>(v2831)
  t322 = extract<55:48>(v2831)
  t323 = extract<47:40>(v2831)
  t324 = extract<39:32>(v2831)
  t325 = extract<31:24>(v2831)
  t326 = extract<23:16>(v2831)
  t327 = extract<15:8>(v2831)
  t328 = extract<63:56>(v2937)
  t329 = extract<55:48>(v2937)
  t330 = extract<47:40>(v2937)
  t331 = extract<39:32>(v2937)
  t332 = extract<31:24>(v2937)
  t333 = extract<23:16>(v2937)
  t334 = extract<15:8>(v2937)
  t335 = extract<63:56>(v2967)
  t336 = extract<55:48>(v2967)
  t337 = extract<47:40>(v2967)
  t338 = extract<39:32>(v2967)
  t339 = extract<31:24>(v2967)
  t340 = extract<23:16>(v2967)
  t341 = extract<15:8>(v2967)
  t342 = extract<63:56>(v2982)
  t343 = extract<55:48>(v2982)
  t344 = extract<47:40>(v2982)
  t345 = extract<39:32>(v2982)
  t346 = extract<31:24>(v2982)
  t347 = extract<23:16>(v2982)
  t348 = extract<15:8>(v2982)
  t349 = extract<63:56>(v2995)
  t350 = extract<55:48>(v2995)
  t351 = extract<47:40>(v2995)
  t352 = extract<39:32>(v2995)
  t353 = extract<31:24>(v2995)
  t354 = extract<23:16>(v2995)
  t355 = extract<15:8>(v2995)
  t356 = extract<63:56>(v3008)
  t357 = extract<55:48>(v3008)
  t358 = extract<47:40>(v3008)
  t359 = extract<39:32>(v3008)
  t360 = extract<31:24>(v3008)
  t361 = extract<23:16>(v3008)
  t362 = extract<15:8>(v3008)
  t363 = extract<63:56>(v3021)
  t364 = extract<55:48>(v3021)
  t365 = extract<47:40>(v3021)
  t366 = extract<39:32>(v3021)
  t367 = extract<31:24>(v3021)
  t368 = extract<23:16>(v3021)
  t369 = extract<15:8>(v3021)
  t370 = (v4093 - v4100)
  t371 = (extract<31:0>(v4127) & extract<31:0>(v4040))
  t372 = extract<63:56>(v4192)
  t373 = extract<55:48>(v4192)
  t374 = extract<47:40>(v4192)
  t375 = extract<39:32>(v4192)
  t376 = extract<31:24>(v4192)
  t377 = extract<23:16>(v4192)
  t378 = extract<15:8>(v4192)
  t379 = extract<63:56>(v4137)
  t380 = extract<55:48>(v4137)
  t381 = extract<47:40>(v4137)
  t382 = extract<39:32>(v4137)
  t383 = extract<31:24>(v4129)
  t384 = extract<23:16>(v4129)
  t385 = extract<15:8>(v4129)
  t386 = extract<63:56>(v4414)
  t387 = extract<55:48>(v4414)
  t388 = extract<47:40>(v4414)
  t389 = extract<39:32>(v4414)
  t390 = extract<31:24>(v4414)
  t391 = extract<23:16>(v4414)
  t392 = extract<15:8>(v4414)
  t393 = extract<63:56>(v4441)
  t394 = extract<55:48>(v4441)
  t395 = extract<47:40>(v4441)
  t396 = extract<39:32>(v4441)
  t397 = extract<31:24>(v4441)
  t398 = extract<23:16>(v4441)
  t399 = extract<15:8>(v4441)
  t400 = extract<63:56>(v4456)
  t401 = extract<55:48>(v4456)
  t402 = extract<47:40>(v4456)
  t403 = extract<39:32>(v4456)
  t404 = extract<31:24>(v4456)
  t405 = extract<23:16>(v4456)
  t406 = extract<15:8>(v4456)
  t407 = extract<63:56>(v4475)
  t408 = extract<55:48>(v4475)
  t409 = extract<47:40>(v4475)
  t410 = extract<39:32>(v4475)
  t411 = extract<31:24>(v4475)
  t412 = extract<23:16>(v4475)
  t413 = extract<15:8>(v4475)
  t414 = (extract<31:0>(v5097) & 0x1)
  t415 = extract<63:56>(v5140)
  t416 = extract<55:48>(v5140)
  t417 = extract<47:40>(v5140)
  t418 = extract<39:32>(v5140)
  t419 = extract<31:24>(v5139)
  t420 = extract<23:16>(v5139)
  t421 = extract<15:8>(v5139)
  t422 = extract<63:56>(v5686)
  t423 = extract<55:48>(v5686)
  t424 = extract<47:40>(v5686)
  t425 = extract<39:32>(v5686)
  t426 = extract<31:24>(v5686)
  t427 = extract<23:16>(v5686)
  t428 = extract<15:8>(v5686)
  t429 = extract<63:56>(v5789)
  t430 = extract<55:48>(v5789)
  t431 = extract<47:40>(v5789)
  t432 = extract<39:32>(v5789)
  t433 = extract<31:24>(v5789)
  t434 = extract<23:16>(v5789)
  t435 = extract<15:8>(v5789)
  t436 = extract<63:56>(v6012)
  t437 = extract<55:48>(v6012)
  t438 = extract<47:40>(v6012)
  t439 = extract<39:32>(v6012)
  t440 = extract<31:24>(v6012)
  t441 = extract<23:16>(v6012)
  t442 = extract<15:8>(v6012)
  t443 = extract<63:56>(v6097)
  t444 = extract<55:48>(v6097)
  t445 = extract<47:40>(v6097)
  t446 = extract<39:32>(v6097)
  t447 = extract<31:24>(v6097)
  t448 = extract<23:16>(v6097)
  t449 = extract<15:8>(v6097)
  t450 = extract<31:0>(v6120)
  t451 = (v6161 & 0x1ffffff)
  t452 = (v6130 & 0x1ffffff)
  t453 = extract<31:0>(v6191)
  t454 = (v6198 & 0x1ffffff)
  t455 = -(v6172)
  t456 = -(extract<31:0>(v6279))
  t457 = (v6236 & 0x1ffffff)
  t458 = (v6299 & 0x1ffffff)
  t459 = extract<31:0>(v6342)
  t460 = (v6334 - v6326)
  t461 = (v6239 + extract<31:0>(v6279))
  t462 = -(v6434)
  t463 = (v6443 & 0x1ffffff)
  t464 = (extract<31:0>(v6466) & extract<31:0>(v6279))
  t465 = (v6468 | extract<31:0>(v6432))
  t466 = (v6476 + v6360)
  t467 = (v6493 - v6484)
  t468 = extract<63:56>(v6732)
  t469 = extract<55:48>(v6732)
  t470 = extract<47:40>(v6732)
  t471 = extract<39:32>(v6732)
  t472 = extract<31:24>(v6732)
  t473 = extract<23:16>(v6732)
  t474 = extract<15:8>(v6732)
  t475 = extract<63:56>(v5927)
  t476 = extract<55:48>(v5927)
  t477 = extract<47:40>(v5927)
  t478 = extract<39:32>(v5927)
  t479 = extract<31:24>(v5927)
  t480 = extract<23:16>(v5927)
  t481 = extract<15:8>(v5927)
  t482 = extract<63:56>(v6756)
  t483 = extract<55:48>(v6756)
  t484 = extract<47:40>(v6756)
  t485 = extract<39:32>(v6756)
  t486 = extract<31:24>(v6756)
  t487 = extract<23:16>(v6756)
  t488 = extract<15:8>(v6756)
  t489 = extract<63:56>(v6777)
  t490 = extract<55:48>(v6777)
  t491 = extract<47:40>(v6777)
  t492 = extract<39:32>(v6777)
  t493 = extract<31:24>(v6777)
  t494 = extract<23:16>(v6777)
  t495 = extract<15:8>(v6777)
  t496 = extract<63:56>(v6876)
  t497 = extract<55:48>(v6876)
  t498 = extract<47:40>(v6876)
  t499 = extract<39:32>(v6876)
  t500 = extract<31:24>(v6876)
  t501 = extract<23:16>(v6876)
  t502 = extract<15:8>(v6876)
  t503 = extract<63:56>(v7044)
  t504 = extract<55:48>(v7044)
  t505 = extract<47:40>(v7044)
  t506 = extract<39:32>(v7044)
  t507 = extract<31:24>(v7044)
  t508 = extract<23:16>(v7044)
  t509 = extract<15:8>(v7044)
  t510 = extract<63:56>(v7283)
  t511 = extract<55:48>(v7283)
  t512 = extract<47:40>(v7283)
  t513 = extract<39:32>(v7283)
  t514 = extract<31:24>(v7283)
  t515 = extract<23:16>(v7283)
  t516 = extract<15:8>(v7283)
  t517 = extract<63:56>(v7320)
  t518 = extract<55:48>(v7320)
  t519 = extract<47:40>(v7320)
  t520 = extract<39:32>(v7320)
  t521 = extract<31:24>(v7320)
  t522 = extract<23:16>(v7320)
  t523 = extract<15:8>(v7320)
  t524 = extract<63:56>(v7539)
  t525 = extract<55:48>(v7539)
  t526 = extract<47:40>(v7539)
  t527 = extract<39:32>(v7539)
  t528 = extract<31:24>(v7539)
  t529 = extract<23:16>(v7539)
  t530 = extract<15:8>(v7539)
  t531 = extract<63:56>(v7547)
  t532 = extract<55:48>(v7547)
  t533 = extract<47:40>(v7547)
  t534 = extract<39:32>(v7547)
  t535 = extract<31:24>(v7547)
  t536 = extract<23:16>(v7547)
  t537 = extract<15:8>(v7547)
  t538 = extract<63:56>(v7579)
  t539 = extract<55:48>(v7579)
  t540 = extract<47:40>(v7579)
  t541 = extract<39:32>(v7579)
  t542 = extract<31:24>(v7579)
  t543 = extract<23:16>(v7579)
  t544 = extract<15:8>(v7579)
  t545 = extract<63:56>(v7577)
  t546 = extract<55:48>(v7577)
  t547 = extract<47:40>(v7577)
  t548 = extract<39:32>(v7577)
  t549 = extract<31:24>(v7577)
  t550 = extract<23:16>(v7577)
  t551 = extract<15:8>(v7577)
  t552 = extract<7:0>(v7725)
  t553 = (0x2 * extract<7:0>(v7725))
  t554 = (0x3 * extract<7:0>(v7725))
  t555 = (0x4 * extract<7:0>(v7725))
  t556 = (0x5 * extract<7:0>(v7725))
  t557 = (0x6 * extract<7:0>(v7725))
  t558 = (0x7 * extract<7:0>(v7725))
  t559 = (0x8 * extract<7:0>(v7725))
  t560 = (0x9 * extract<7:0>(v7725))
  t561 = (0xa * extract<7:0>(v7725))
  t562 = (0xb * extract<7:0>(v7725))
  t563 = (0xc * extract<7:0>(v7725))
  t564 = (0xd * extract<7:0>(v7725))
  t565 = (0xe * extract<7:0>(v7725))
  t566 = (0xf * extract<7:0>(v7725))
  t567 = (0x10 * extract<7:0>(v7725))
  t568 = (0x11 * extract<7:0>(v7725))
  t569 = (0x12 * extract<7:0>(v7725))
  t570 = (0x13 * extract<7:0>(v7725))
  t571 = (0x14 * extract<7:0>(v7725))
  t572 = (0x15 * extract<7:0>(v7725))
  t573 = (0x16 * extract<7:0>(v7725))
  t574 = (0x17 * extract<7:0>(v7725))
  t575 = (0x18 * extract<7:0>(v7725))
  t576 = (0x19 * extract<7:0>(v7725))
  t577 = (0x1a * extract<7:0>(v7725))
  t578 = (0x1b * extract<7:0>(v7725))
  t579 = (0x1c * extract<7:0>(v7725))
  t580 = (0x1d * extract<7:0>(v7725))
  t581 = (0x1e * extract<7:0>(v7725))
  t582 = (0x1f * extract<7:0>(v7725))
  t583 = (0x20 * extract<7:0>(v7725))
  t584 = (0x21 * extract<7:0>(v7725))
  t585 = (0x22 * extract<7:0>(v7725))
  t586 = (0x23 * extract<7:0>(v7725))
  t587 = (0x24 * extract<7:0>(v7725))
  t588 = (0x25 * extract<7:0>(v7725))
  t589 = (0x26 * extract<7:0>(v7725))
  t590 = (0x27 * extract<7:0>(v7725))
  t591 = (0x28 * extract<7:0>(v7725))
  t592 = (0x29 * extract<7:0>(v7725))
  t593 = (0x2a * extract<7:0>(v7725))
  t594 = (0x2b * extract<7:0>(v7725))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14294c218: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1406e7cae: mov rbp, rsp
    rbp = v2770;

    // 0x1406e7cb8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1406e7cc0: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1406e7cc9: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1406e7cd5: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1406e7cde: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1406e7ce6: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1406e7d54: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1406e7d64: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1406e7d70: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1406e7d7f: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x1406e7d87: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1406e7d93: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1406e7da2: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1406e7db1: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1406e7dd5: mov rcx, rdi
    rcx = v2954;

    // 0x1406e7df8: imul r11, r15
    r11 = v3093;

    // 0x1406e7e49: imul r10, r15
    r10 = v3159;

    // 0x1406e7e81: mov r9, r14
    r9 = v2846;

    // 0x1406e7e9d: mov rsi, rdx
    rsi = v3296;

    // 0x1406e7ec1: imul rdx, rsi
    rdx = v3330;

    // 0x1406e7efb: imul rsi, r15
    rsi = v3369;

    // 0x1406e7f16: mov rcx, rax
    rcx = v3443;

    // 0x1406e7f19: mov rsi, rbx
    rsi = v2980;

    // 0x1406e7f2a: mov rax, rsi
    rax = v3455;

    // 0x1406e7f30: mov rdi, rax
    rdi = v3466;

    // 0x1406e7f62: mov r8, qword ptr [rbp - 0x10]
    r8 = v2879;

    // 0x1406e7f6e: add rax, rdi
    rax = v3471;

    // 0x1406e7f7d: lea r14, [rax + rcx]
    r14 = v3559;

    // 0x1406e7f8e: add rsi, rsi
    rsi = v3565;

    // 0x1406e7f91: mov rdi, r14
    rdi = v3561;

    // 0x1406e7f94: sub r14, rsi
    r14 = v3561;

    // 0x1406e7f9a: mov rcx, rax
    rcx = v3543;

    // 0x1406e7fad: mov rsi, rax
    rsi = v3543;

    // 0x1406e7fda: mov rdx, rcx
    rdx = v3699;

    // 0x1406e7ffb: mov rax, qword ptr [rbp - 0x70]
    rax = v2954;

    // 0x1406e8002: mov rsi, rdx
    rsi = v3706;

    // 0x1406e801f: imul rcx, r15
    rcx = v3761;

    // 0x1406e8044: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2937;

    // 0x1406e8048: mov r15, rdi
    r15 = v3822;

    // 0x1406e804b: xor r15, r14
    r15 = t1;

    // 0x1406e804e: imul r15, r14
    r15 = t2;

    // 0x1406e8052: mov rcx, r15
    rcx = v3833;

    // 0x1406e8055: shr rcx, 0x3c
    rcx = t3;

    // 0x1406e8059: mov rdx, r15
    rdx = v3833;

    // 0x1406e805c: shr rdx, 0x20
    rdx = t4;

    // 0x1406e8060: shr rdx, cl
    rdx = t5;

    // 0x1406e8063: add rax, rsi
    rax = v3808;

    // 0x1406e8066: xor rdx, r15
    rdx = t6;

    // 0x1406e8069: imul rdx, r14
    rdx = t7;

    // 0x1406e8077: mov r14, rdi
    r14 = v3822;

    // 0x1406e807a: xor r14, rsi
    r14 = t8;

    // 0x1406e807d: imul r14, rsi
    r14 = t9;

    // 0x1406e8081: mov rcx, r14
    rcx = v3892;

    // 0x1406e8084: shr rcx, 0x3c
    rcx = t10;

    // 0x1406e8088: mov r15, r14
    r15 = v3892;

    // 0x1406e808b: shr r15, 0x20
    r15 = t11;

    // 0x1406e808f: shr r15, cl
    r15 = t12;

    // 0x1406e8092: xor r15, r14
    r15 = t13;

    // 0x1406e8095: imul r15, rsi
    r15 = t14;

    // 0x1406e8099: xor r15, rdx
    r15 = t15;

    // 0x1406e80a6: xor r14, r15
    r14 = t16;

    // 0x1406e80b3: mov r15, rdi
    r15 = v3822;

    // 0x1406e80b6: xor r15, rsi
    r15 = t17;

    // 0x1406e80b9: imul r15, rsi
    r15 = t18;

    // 0x1406e80bd: mov rcx, r15
    rcx = v3959;

    // 0x1406e80c0: shr rcx, 0x3c
    rcx = t19;

    // 0x1406e80cb: mov r12, r15
    r12 = v3959;

    // 0x1406e80ce: shr r12, 0x20
    r12 = t20;

    // 0x1406e80d2: shr r12, cl
    r12 = t21;

    // 0x1406e80d5: xor r12, r15
    r12 = t22;

    // 0x1406e80d8: imul r12, rsi
    r12 = t23;

    // 0x1406e80dc: xor r12, rdx
    r12 = t24;

    // 0x1406e80e9: xor rcx, r12
    rcx = t25;

    // 0x1406e80ee: or rcx, r14
    rcx = t26;

    // 0x1406e80f1: sete sil
    rsi = t27;

    // 0x1406e80ff: mov r15, rdi
    r15 = v3822;

    // 0x1406e8102: xor r15, r14
    r15 = t28;

    // 0x1406e8105: imul r15, r14
    r15 = t29;

    // 0x1406e8109: mov rcx, r15
    rcx = v4053;

    // 0x1406e810c: shr rcx, 0x3c
    rcx = t30;

    // 0x1406e8110: mov r12, r15
    r12 = v4053;

    // 0x1406e8113: shr r12, 0x20
    r12 = t31;

    // 0x1406e8117: shr r12, cl
    r12 = t32;

    // 0x1406e811a: xor r12, r15
    r12 = t33;

    // 0x1406e811d: imul r12, r14
    r12 = t34;

    // 0x1406e8121: xor r12, rdx
    r12 = t35;

    // 0x1406e8131: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3225;

    // 0x1406e8142: sete cl
    rcx = t36;

    // 0x1406e8145: and ecx, esi
    rcx = t37;

    // 0x1406e8147: mov r14, rcx
    r14 = v4130;

    // 0x1406e814a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3248;

    // 0x1406e815c: xor rdi, rsi
    rdi = t38;

    // 0x1406e815f: imul rdi, rsi
    rdi = t39;

    // 0x1406e8163: mov rcx, rdi
    rcx = v4152;

    // 0x1406e8166: shr rcx, 0x3c
    rcx = t40;

    // 0x1406e816a: mov r8, rdi
    r8 = v4152;

    // 0x1406e816d: shr r8, 0x20
    r8 = t41;

    // 0x1406e8171: shr r8, cl
    r8 = t42;

    // 0x1406e8174: xor r8, rdi
    r8 = t43;

    // 0x1406e8177: imul r8, rsi
    r8 = t44;

    // 0x1406e817b: xor r8, rdx
    r8 = t45;

    // 0x1406e817e: mov r15, r8
    r15 = v4192;

    // 0x1406e8192: mov rdx, rbx
    rdx = v2980;

    // 0x1406e8195: xor rdx, rdi
    rdx = v4212;

    // 0x1406e819c: mov rcx, rdx
    rcx = v4223;

    // 0x1406e81a3: mov rsi, rdx
    rsi = v4223;

    // 0x1406e81ba: mov r9, rbx
    r9 = v2980;

    // 0x1406e81bd: mov r12, rbx
    r12 = v2980;

    // 0x1406e81c0: xor r9, r8
    r9 = v4259;

    // 0x1406e81c7: mov rcx, r9
    rcx = v4272;

    // 0x1406e81ce: mov rdx, r9
    rdx = v4272;

    // 0x1406e81f0: mov r8, rbx
    r8 = v2980;

    // 0x1406e81f3: xor r8, rdi
    r8 = v4323;

    // 0x1406e81fa: mov rcx, r8
    rcx = v4334;

    // 0x1406e8201: mov r9, r8
    r9 = v4334;

    // 0x1406e8236: mov r9, r14
    r9 = v4137;

    // 0x1406e8239: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3021;

    // 0x1406e823d: imul r9, rbx
    r9 = t46;

    // 0x1406e8256: imul rdi, rbx
    rdi = t47;

    // 0x1406e8264: mov rsi, r9
    rsi = v4414;

    // 0x1406e8267: imul rsi, rbx
    rsi = t48;

    // 0x1406e8272: add rdi, rsi
    rdi = t49;

    // 0x1406e827c: add r10, rdi
    r10 = v4456;

    // 0x1406e8290: add rdi, r15
    rdi = t50;

    // 0x1406e8293: imul rdi, r14
    rdi = t51;

    // 0x1406e8297: mov r11, qword ptr [rbp - 0x40]
    r11 = v3296;

    // 0x1406e829e: mov r15, qword ptr [rbp - 0x60]
    r15 = v3265;

    // 0x1406e82af: sub rsi, rdi
    rsi = t52;

    // 0x1406e82bd: imul rsi, r9
    rsi = v4523;

    // 0x1406e82d2: mov r10, r12
    r10 = v4263;

    // 0x1406e82d5: xor r10, r9
    r10 = v4557;

    // 0x1406e82dc: mov rcx, r10
    rcx = v4568;

    // 0x1406e82e3: mov r14, r10
    r14 = v4568;

    // 0x1406e82ed: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3528;

    // 0x1406e831d: mov r10, rcx
    r10 = v4651;

    // 0x1406e832e: mov r8, r12
    r8 = v4263;

    // 0x1406e8331: xor r8, rax
    r8 = v4671;

    // 0x1406e8338: mov rcx, r8
    rcx = v4682;

    // 0x1406e833f: mov r9, r8
    r9 = v4682;

    // 0x1406e835a: add rsi, rdi
    rsi = t53;

    // 0x1406e835d: mov rax, r9
    rax = v4722;

    // 0x1406e8360: sub rax, rsi
    rax = t54;

    // 0x1406e836d: add rdx, rax
    rdx = t55;

    // 0x1406e837e: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2937;

    // 0x1406e8382: mov r8, rbx
    r8 = v4774;

    // 0x1406e8385: xor r8, rax
    r8 = t56;

    // 0x1406e8388: imul r8, rax
    r8 = t57;

    // 0x1406e838c: mov rcx, r8
    rcx = v4785;

    // 0x1406e838f: shr rcx, 0x3c
    rcx = t58;

    // 0x1406e8393: mov rdi, r8
    rdi = v4785;

    // 0x1406e8396: shr rdi, 0x20
    rdi = t59;

    // 0x1406e839a: shr rdi, cl
    rdi = t60;

    // 0x1406e839d: add rdx, rsi
    rdx = v4740;

    // 0x1406e83a0: xor rdi, r8
    rdi = t61;

    // 0x1406e83a3: imul rdi, rax
    rdi = t62;

    // 0x1406e83b1: mov r8, rbx
    r8 = v4774;

    // 0x1406e83b4: xor r8, rsi
    r8 = t63;

    // 0x1406e83b7: imul r8, rsi
    r8 = t64;

    // 0x1406e83bb: mov rcx, r8
    rcx = v4844;

    // 0x1406e83be: shr rcx, 0x3c
    rcx = t65;

    // 0x1406e83c2: mov rax, r8
    rax = v4844;

    // 0x1406e83c5: shr rax, 0x20
    rax = t66;

    // 0x1406e83c9: shr rax, cl
    rax = t67;

    // 0x1406e83cc: xor rax, r8
    rax = t68;

    // 0x1406e83cf: imul rax, rsi
    rax = t69;

    // 0x1406e83d3: xor rdi, rax
    rdi = t70;

    // 0x1406e83e0: xor rsi, rdi
    rsi = t71;

    // 0x1406e83ed: mov r9, rbx
    r9 = v4774;

    // 0x1406e83f0: xor r9, r8
    r9 = t72;

    // 0x1406e83f3: imul r9, r8
    r9 = t73;

    // 0x1406e83f7: mov rcx, r9
    rcx = v4911;

    // 0x1406e83fa: shr rcx, 0x3c
    rcx = t74;

    // 0x1406e83fe: mov rdi, r9
    rdi = v4911;

    // 0x1406e8401: shr rdi, 0x20
    rdi = t75;

    // 0x1406e8405: shr rdi, cl
    rdi = t76;

    // 0x1406e8408: xor rdi, r9
    rdi = t77;

    // 0x1406e840b: imul rdi, r8
    rdi = t78;

    // 0x1406e840f: xor rdi, rax
    rdi = t79;

    // 0x1406e841c: mov r9, rbx
    r9 = v4774;

    // 0x1406e841f: xor r9, r8
    r9 = t80;

    // 0x1406e8422: imul r9, r8
    r9 = t81;

    // 0x1406e8426: mov rcx, r9
    rcx = v4969;

    // 0x1406e8429: shr rcx, 0x3c
    rcx = t82;

    // 0x1406e842d: mov r10, r9
    r10 = v4969;

    // 0x1406e8430: shr r10, 0x20
    r10 = t83;

    // 0x1406e8434: shr r10, cl
    r10 = t84;

    // 0x1406e8441: xor rcx, rdi
    rcx = t85;

    // 0x1406e8444: or rcx, rsi
    rcx = t86;

    // 0x1406e8447: xor r10, r9
    r10 = t87;

    // 0x1406e844a: imul r10, r8
    r10 = t88;

    // 0x1406e844e: xor r10, rax
    r10 = t89;

    // 0x1406e845b: xor rsi, r10
    rsi = t90;

    // 0x1406e845e: mov r11, qword ptr [rbp - 0x18]
    r11 = v3062;

    // 0x1406e8468: mov r13, r15
    r13 = v4512;

    // 0x1406e8475: sub rdi, rdx
    rdi = t91;

    // 0x1406e8480: imul rdi, r8
    rdi = v5056;

    // 0x1406e8487: or rsi, rcx
    rsi = t92;

    // 0x1406e848a: sete r8b
    r8 = t93;

    // 0x1406e848e: mov r9, r8
    r9 = v5095;

    // 0x1406e849b: mov r8, rbx
    r8 = v4774;

    // 0x1406e849e: xor r8, rsi
    r8 = t94;

    // 0x1406e84a1: imul r8, rsi
    r8 = t95;

    // 0x1406e84a5: mov rcx, r8
    rcx = v5110;

    // 0x1406e84a8: shr rcx, 0x3c
    rcx = t96;

    // 0x1406e84ac: mov r10, r8
    r10 = v5110;

    // 0x1406e84af: shr r10, 0x20
    r10 = t97;

    // 0x1406e84b3: shr r10, cl
    r10 = t98;

    // 0x1406e84b6: and r9d, r11d
    r9 = t99;

    // 0x1406e84b9: mov r15, r9
    r15 = v5140;

    // 0x1406e84c0: xor r10, r8
    r10 = t100;

    // 0x1406e84c3: imul r10, rsi
    r10 = t101;

    // 0x1406e84c7: xor r10, rax
    r10 = t102;

    // 0x1406e84ca: sub r10, rdx
    r10 = t103;

    // 0x1406e84cd: sub r10, rdi
    r10 = t104;

    // 0x1406e84da: add r9, r10
    r9 = t105;

    // 0x1406e84e7: mov rbx, r12
    rbx = v4263;

    // 0x1406e84ea: mov r10, r12
    r10 = v4263;

    // 0x1406e84ed: xor r10, r8
    r10 = v5204;

    // 0x1406e84f4: mov rcx, r10
    rcx = v5217;

    // 0x1406e84fb: mov rsi, r10
    rsi = v5217;

    // 0x1406e850f: mov r14, r12
    r14 = v4263;

    // 0x1406e8512: xor r14, r11
    r14 = v5246;

    // 0x1406e8519: mov rcx, r14
    rcx = v5257;

    // 0x1406e8520: mov rax, r14
    rax = v5257;

    // 0x1406e8527: shr rax, cl
    rax = v5272;

    // 0x1406e8552: mov r8, r12
    r8 = v4263;

    // 0x1406e8555: xor r8, rsi
    r8 = v5324;

    // 0x1406e855c: mov rcx, r8
    rcx = v5335;

    // 0x1406e8563: mov r11, r8
    r11 = v5335;

    // 0x1406e8584: imul r9, r15
    r9 = t106;

    // 0x1406e8588: mov r14, qword ptr [rbp - 0x10]
    r14 = v2879;

    // 0x1406e858f: mov r12, r13
    r12 = v5052;

    // 0x1406e8595: lea rsi, [rdi + r9]
    rsi = t107;

    // 0x1406e8599: add rsi, rdx
    rsi = t108;

    // 0x1406e85a6: sub r8, rsi
    r8 = t109;

    // 0x1406e85c9: mov r14, rbx
    r14 = v5206;

    // 0x1406e85d3: xor r14, r11
    r14 = v5461;

    // 0x1406e85da: mov rcx, r14
    rcx = v5483;

    // 0x1406e85e1: mov r15, r14
    r15 = v5483;

    // 0x1406e8613: xor rbx, r11
    rbx = v5549;

    // 0x1406e861a: mov rcx, rbx
    rcx = v5558;

    // 0x1406e8621: mov r15, rbx
    r15 = v5558;

    // 0x1406e863c: sub r15, rdx
    r15 = t110;

    // 0x1406e863f: sub r15, rdi
    r15 = t111;

    // 0x1406e8642: sub r15, r9
    r15 = t112;

    // 0x1406e8645: sub r15, r8
    r15 = v5630;

    // 0x1406e8652: add rax, r15
    rax = t113;

    // 0x1406e8655: add rsi, qword ptr [rbp - 0x78]
    rsi = t114;

    // 0x1406e8659: add rsi, r8
    rsi = v5656;

    // 0x1406e8666: add rcx, rsi
    rcx = t115;

    // 0x1406e866d: add rcx, rax
    rcx = v5674;

    // 0x1406e8674: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2805;

    // 0x1406e8678: mov r10, qword ptr [rbp - 0x20]
    r10 = v2937;

    // 0x1406e867c: sub rdi, r10
    rdi = t116;

    // 0x1406e867f: mov rsi, r12
    rsi = v5399;

    // 0x1406e8686: mov cl, byte ptr [rbp - 1]
    rcx = t117;

    // 0x1406e8689: or cl, al
    rcx = t118;

    // 0x1406e8691: or rdx, qword ptr [rbp - 0x40]
    rdx = v4651;

    // 0x1406e869b: mov r9, r12
    r9 = v5399;

    // 0x1406e86a4: mov r8, qword ptr [rbp - 0x30]
    r8 = v4112;

    // 0x1406e86a8: mov r12, r8
    r12 = v5776;

    // 0x1406e86ae: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5140;

    // 0x1406e86b2: or rcx, qword ptr [rbp - 0x38]
    rcx = t119;

    // 0x1406e86b6: mov rsi, r10
    rsi = v5707;

    // 0x1406e86b9: add rsi, rdx
    rsi = v5796;

    // 0x1406e86bc: sub r12, rsi
    r12 = t120;

    // 0x1406e86bf: imul r12, rcx
    r12 = t121;

    // 0x1406e86c3: mov r10, rcx
    r10 = v5789;

    // 0x1406e86ca: add rdx, r12
    rdx = v5814;

    // 0x1406e86cd: sub rdi, rdx
    rdi = t122;

    // 0x1406e86d3: mov r11, r9
    r11 = v5759;

    // 0x1406e86dc: mov rdx, r8
    rdx = v5776;

    // 0x1406e86e2: sub rdx, rsi
    rdx = t120;

    // 0x1406e86e5: sub rdx, r12
    rdx = t123;

    // 0x1406e86e8: add r12, rsi
    r12 = t124;

    // 0x1406e86eb: mov r9, qword ptr [rbp - 0x18]
    r9 = v5428;

    // 0x1406e86f3: mov rcx, rdi
    rcx = v5839;

    // 0x1406e86f6: sub rcx, rdx
    rcx = v5905;

    // 0x1406e86f9: add r12, rdx
    r12 = v5891;

    // 0x1406e8700: add r12, rcx
    r12 = v5915;

    // 0x1406e8703: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2818;

    // 0x1406e870a: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2995;

    // 0x1406e8711: sub rsi, rdx
    rsi = t125;

    // 0x1406e8714: imul rsi, r10
    rsi = t126;

    // 0x1406e8718: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2982;

    // 0x1406e871c: sub rcx, rdx
    rcx = t127;

    // 0x1406e871f: sub rcx, rsi
    rcx = t128;

    // 0x1406e8726: add rcx, rsi
    rcx = v5947;

    // 0x1406e8729: add rdx, rcx
    rdx = t129;

    // 0x1406e872c: neg rcx
    rcx = t130;

    // 0x1406e8737: add rcx, rdx
    rcx = v5981;

    // 0x1406e874b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2831;

    // 0x1406e874f: sub rsi, rcx
    rsi = t131;

    // 0x1406e875c: add rdx, rsi
    rdx = t132;

    // 0x1406e8768: or rax, r13
    rax = v6069;

    // 0x1406e876b: imul rax, rdx
    rax = v6052;

    // 0x1406e877c: add rdx, rax
    rdx = t133;

    // 0x1406e8783: mov rsi, r8
    rsi = v5776;

    // 0x1406e8788: mov r13, qword ptr [rbp - 0xe8]
    r13 = v3008;

    // 0x1406e878f: or ecx, r13d
    rcx = t134;

    // 0x1406e8792: lea r9d, [r8 + r13]
    r9 = t135;

    // 0x1406e8796: mov eax, r9d
    rax = t135;

    // 0x1406e87a8: mov esi, r13d
    rsi = t136;

    // 0x1406e87ab: and esi, ecx
    rsi = t137;

    // 0x1406e87ad: and eax, ecx
    rax = t138;

    // 0x1406e87b7: mov rcx, r13
    rcx = v6120;

    // 0x1406e87ba: shr rcx, 0x19
    rcx = t139;

    // 0x1406e87be: mov r11d, ecx
    r11 = t140;

    // 0x1406e87c1: and r11d, edi
    r11 = t141;

    // 0x1406e87c4: mov r15, r8
    r15 = v5776;

    // 0x1406e87c7: mov rbx, r8
    rbx = v5776;

    // 0x1406e87d6: lea r10d, [r15 + rcx]
    r10 = t142;

    // 0x1406e87da: or ecx, r15d
    rcx = t143;

    // 0x1406e87eb: seta r8b
    r8 = t144;

    // 0x1406e87ef: add r10d, edi
    r10 = t142;

    // 0x1406e87f2: mov esi, r10d
    rsi = t142;

    // 0x1406e87f8: sub r10d, r8d
    r10 = t145;

    // 0x1406e87fb: mov r14d, r10d
    r14 = t145;

    // 0x1406e87fe: shl r10, 0x19
    r10 = t146;

    // 0x1406e8802: or r9, r10
    r9 = v6310;

    // 0x1406e880a: and esi, eax
    rsi = t147;

    // 0x1406e880c: and r14d, eax
    r14 = t148;

    // 0x1406e880f: shr r13, 0x32
    r13 = t149;

    // 0x1406e8813: mov rax, rbx
    rax = v6211;

    // 0x1406e881d: or r10d, r13d
    r10 = t150;

    // 0x1406e8844: seta dl
    rdx = t151;

    // 0x1406e8847: add ecx, r8d
    rcx = t152;

    // 0x1406e884a: neg ecx
    rcx = t153;

    // 0x1406e8854: sete sil
    rsi = t154;

    // 0x1406e8858: and esi, r8d
    rsi = t155;

    // 0x1406e885b: or esi, edx
    rsi = t156;

    // 0x1406e885d: add esi, r10d
    rsi = t157;

    // 0x1406e8860: add eax, r13d
    rax = t158;

    // 0x1406e8863: add eax, r11d
    rax = t158;

    // 0x1406e8866: sub eax, esi
    rax = t159;

    // 0x1406e8868: shl rax, 0x32
    rax = t160;

    // 0x1406e8876: and r9, r11
    r9 = t161;

    // 0x1406e8879: mov r10, qword ptr [rbp - 0xf8]
    r10 = v2967;

    // 0x1406e8880: sub r9, r10
    r9 = t162;

    // 0x1406e8883: add r9, rax
    r9 = t163;

    // 0x1406e889b: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4112;

    // 0x1406e88a6: or rax, rdx
    rax = v6582;

    // 0x1406e88ac: mov r13, qword ptr [rbp - 0x48]
    r13 = v5789;

    // 0x1406e88b0: imul r9, r13
    r9 = t164;

    // 0x1406e88f7: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2673;

    // 0x1406e88fe: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5686;

    // 0x1406e8909: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6012;

    // 0x1406e8915: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6097;

    // 0x1406e891d: mov r12, rcx
    r12 = v6730;

    // 0x1406e8929: mov rcx, r10
    rcx = v6535;

    // 0x1406e892c: sub rax, r10
    rax = t165;

    // 0x1406e892f: add rax, rdx
    rax = v6816;

    // 0x1406e8932: sub rax, r9
    rax = t166;

    // 0x1406e8935: mov r14, qword ptr [rbp - 0x18]
    r14 = v5428;

    // 0x1406e893d: add rax, r9
    rax = v6611;

    // 0x1406e8940: add rcx, rax
    rcx = t167;

    // 0x1406e8943: neg rax
    rax = t168;

    // 0x1406e8946: mov r15, qword ptr [rbp - 0x80]
    r15 = v5589;

    // 0x1406e894e: add rax, rcx
    rax = v6854;

    // 0x1406e8963: add rdx, qword ptr [rbp - 0x98]
    rdx = t169;

    // 0x1406e8978: mov r11, qword ptr [rbp - 0x88]
    r11 = v5206;

    // 0x1406e8983: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4137;

    // 0x1406e898a: imul rdx, r8
    rdx = t170;

    // 0x1406e8998: imul rax, r8
    rax = t171;

    // 0x1406e89a6: imul rcx, r8
    rcx = t172;

    // 0x1406e89b8: mov r10, r8
    r10 = v6933;

    // 0x1406e89bf: add r10, rdi
    r10 = v6911;

    // 0x1406e89ce: add rsi, qword ptr [rbp - 0xf0]
    rsi = v3706;

    // 0x1406e89d9: add rsi, r8
    rsi = v6963;

    // 0x1406e89dc: add r11, r8
    r11 = v6953;

    // 0x1406e89df: mov rdi, r11
    rdi = v6983;

    // 0x1406e89e2: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4531;

    // 0x1406e89e9: imul rsi, rbx
    rsi = v6975;

    // 0x1406e89ed: add r10, rsi
    r10 = v6995;

    // 0x1406e89f3: or r13, r14
    r13 = v6609;

    // 0x1406e89f6: mov r14, qword ptr [rbp - 0x40]
    r14 = v4651;

    // 0x1406e89fa: mov rsi, r14
    rsi = v7022;

    // 0x1406e89fd: or rsi, r15
    rsi = v6870;

    // 0x1406e8a00: or rsi, r13
    rsi = v7015;

    // 0x1406e8a03: imul rdi, rsi
    rdi = t173;

    // 0x1406e8a07: add rdi, r10
    rdi = t174;

    // 0x1406e8a1f: mov r8, qword ptr [rbp - 0x68]
    r8 = v3021;

    // 0x1406e8a23: imul rsi, r8
    rsi = t175;

    // 0x1406e8a27: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4414;

    // 0x1406e8a38: imul r11, r9
    r11 = t176;

    // 0x1406e8a3c: add r11, rsi
    r11 = t177;

    // 0x1406e8a5a: add rdi, qword ptr [rbp - 0xc0]
    rdi = t178;

    // 0x1406e8a61: imul r8, r9
    r8 = t179;

    // 0x1406e8a65: imul rdi, rbx
    rdi = v7113;

    // 0x1406e8a69: mov r9, rbx
    r9 = v6993;

    // 0x1406e8a6c: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4441;

    // 0x1406e8a73: sub rbx, rdi
    rbx = t180;

    // 0x1406e8a76: add rbx, r8
    rbx = t181;

    // 0x1406e8a79: add r11, rdi
    r11 = t182;

    // 0x1406e8a7c: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4475;

    // 0x1406e8a83: sub r10, rdi
    r10 = t183;

    // 0x1406e8a86: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4722;

    // 0x1406e8a8d: sub rsi, rdx
    rsi = t184;

    // 0x1406e8a9a: add r8, rsi
    r8 = t185;

    // 0x1406e8aa7: add rsi, rcx
    rsi = t186;

    // 0x1406e8aaa: imul rsi, r9
    rsi = v7189;

    // 0x1406e8aae: mov r9, r14
    r9 = v7022;

    // 0x1406e8ab5: sub rcx, rsi
    rcx = t187;

    // 0x1406e8ac2: add rdi, rcx
    rdi = t188;

    // 0x1406e8acd: sub r10, r9
    r10 = v7159;

    // 0x1406e8ad0: imul r10, r13
    r10 = t189;

    // 0x1406e8ad4: add r11, r9
    r11 = v7149;

    // 0x1406e8ad7: sub rbx, r9
    rbx = v7141;

    // 0x1406e8ada: add r11, r10
    r11 = t190;

    // 0x1406e8add: mov r9, rbx
    r9 = v7253;

    // 0x1406e8ae0: sub r9, r10
    r9 = t191;

    // 0x1406e8ae7: add r9, r11
    r9 = v7261;

    // 0x1406e8af2: add rdx, qword ptr [rbp - 0x78]
    rdx = t192;

    // 0x1406e8b00: add r9, rdx
    r9 = t193;

    // 0x1406e8b03: add r9, r8
    r9 = v7312;

    // 0x1406e8b0e: sub rcx, rdi
    rcx = v7207;

    // 0x1406e8b1b: add rdx, rcx
    rdx = t194;

    // 0x1406e8b1e: imul rdx, qword ptr [rbp - 0x38]
    rdx = v7349;

    // 0x1406e8b23: sub rcx, rdx
    rcx = t195;

    // 0x1406e8b30: add r8, rcx
    r8 = t196;

    // 0x1406e8b33: imul r8, qword ptr [rbp - 0x28]
    r8 = t197;

    // 0x1406e8b38: sub rcx, r8
    rcx = t198;

    // 0x1406e8b45: add r9, rcx
    r9 = t199;

    // 0x1406e8b4d: sub rcx, r9
    rcx = v7383;

    // 0x1406e8b5a: add r10, rcx
    r10 = t200;

    // 0x1406e8b61: add rax, qword ptr [rbp - 0x70]
    rax = t201;

    // 0x1406e8b65: add rax, rsi
    rax = t202;

    // 0x1406e8b68: add rax, rdi
    rax = v7435;

    // 0x1406e8b6b: add rax, rdx
    rax = t203;

    // 0x1406e8b6e: add rax, r8
    rax = t204;

    // 0x1406e8b71: add rax, r9
    rax = v7459;

    // 0x1406e8b74: add rax, r10
    rax = v7467;

    // 0x1406e8b81: add rcx, rax
    rcx = t205;

    // 0x1406e8b84: add rcx, qword ptr [rbp - 0x10]
    rcx = t206;

    // 0x1406e8b8f: pop rbp
    rbp = v2057;

    // 0x140405fb9: mov rsp, r12
    rsp = v6790;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5927;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6756;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6777;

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
    r9 = v6876;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7044;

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
    rdx = v7283;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7533;

    // 0x14014ff7b: mov rax, rcx
    rax = v7527;

    // 0x14014ff88: mov r10, rsi
    r10 = v7661;

    // 0x14014ff8b: imul r10, r8
    r10 = t207;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7669;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t208;

    // 0x14014ff96: mov rcx, r10
    rcx = v7669;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t209;

    // 0x14014ff9d: shr rbx, cl
    rbx = t210;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7583;

    // 0x14014ffa3: xor rbx, r10
    rbx = t211;

    // 0x14014ffa6: imul rbx, r8
    rbx = t212;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t213;

    // 0x14014ffad: shl rax, 0x30
    rax = t214;

    // 0x14014ffb1: or rax, r9
    rax = t215;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t216;

    // 0x14014ffc9: neg rcx
    rcx = t217;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t218;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t219;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t220;

    // 0x14014fff8: imul rdx, rbx
    rdx = t221;

    // 0x140150003: sub r9, rdx
    r9 = t222;

    // 0x140150006: mov rdx, rax
    rdx = v7725;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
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

    // 0x1403a89fa: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14294c229: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14294c23a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1406e7cad: push rbp
    *(uint8_t*)0x7fff001fee37 = t279;
    *(uint8_t*)0x7fff001fee36 = t280;
    *(uint8_t*)0x7fff001fee35 = t281;
    *(uint8_t*)0x7fff001fee34 = t282;
    *(uint8_t*)0x7fff001fee33 = t283;
    *(uint8_t*)0x7fff001fee32 = t284;
    *(uint8_t*)0x7fff001fee31 = t285;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1406e7cbc: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x9a;
    *(uint8_t*)0x7fff001fedbe = 0x20;
    *(uint8_t*)0x7fff001fedbd = 0x11;
    *(uint8_t*)0x7fff001fedbc = 0x5e;
    *(uint8_t*)0x7fff001fedbb = 0x90;
    *(uint8_t*)0x7fff001fedba = 0x80;
    *(uint8_t*)0x7fff001fedb9 = 0x38;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x1406e7cc5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t307;
    *(uint8_t*)0x7fff001fedee = t308;
    *(uint8_t*)0x7fff001feded = t309;
    *(uint8_t*)0x7fff001fedec = t310;
    *(uint8_t*)0x7fff001fedeb = t311;
    *(uint8_t*)0x7fff001fedea = t312;
    *(uint8_t*)0x7fff001fede9 = t313;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x1406e7cce: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t314;
    *(uint8_t*)0x7fff001fed56 = t315;
    *(uint8_t*)0x7fff001fed55 = t316;
    *(uint8_t*)0x7fff001fed54 = t317;
    *(uint8_t*)0x7fff001fed53 = t318;
    *(uint8_t*)0x7fff001fed52 = t319;
    *(uint8_t*)0x7fff001fed51 = t320;
    *(uint64_t*)0x7fff001fed50 = v2818;

    // 0x1406e7cda: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t321;
    *(uint8_t*)0x7fff001fede6 = t322;
    *(uint8_t*)0x7fff001fede5 = t323;
    *(uint8_t*)0x7fff001fede4 = t324;
    *(uint8_t*)0x7fff001fede3 = t325;
    *(uint8_t*)0x7fff001fede2 = t326;
    *(uint8_t*)0x7fff001fede1 = t327;
    *(uint64_t*)0x7fff001fede0 = v2831;

    // 0x1406e7cf8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf6c7c989a68cfc47;

    // 0x1406e7d0c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf6c7c989a68cfc48;

    // 0x1406e7d5c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t328;
    *(uint8_t*)0x7fff001fee16 = t329;
    *(uint8_t*)0x7fff001fee15 = t330;
    *(uint8_t*)0x7fff001fee14 = t331;
    *(uint8_t*)0x7fff001fee13 = t332;
    *(uint8_t*)0x7fff001fee12 = t333;
    *(uint8_t*)0x7fff001fee11 = t334;
    *(uint64_t*)0x7fff001fee10 = v2937;

    // 0x1406e7d6c: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v2954;

    // 0x1406e7d78: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t335;
    *(uint8_t*)0x7fff001fed3e = t336;
    *(uint8_t*)0x7fff001fed3d = t337;
    *(uint8_t*)0x7fff001fed3c = t338;
    *(uint8_t*)0x7fff001fed3b = t339;
    *(uint8_t*)0x7fff001fed3a = t340;
    *(uint8_t*)0x7fff001fed39 = t341;
    *(uint64_t*)0x7fff001fed38 = v2967;

    // 0x1406e7d8f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t342;
    *(uint8_t*)0x7fff001fedde = t343;
    *(uint8_t*)0x7fff001feddd = t344;
    *(uint8_t*)0x7fff001feddc = t345;
    *(uint8_t*)0x7fff001feddb = t346;
    *(uint8_t*)0x7fff001fedda = t347;
    *(uint8_t*)0x7fff001fedd9 = t348;
    *(uint64_t*)0x7fff001fedd8 = v2982;

    // 0x1406e7d9b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t349;
    *(uint8_t*)0x7fff001fed5e = t350;
    *(uint8_t*)0x7fff001fed5d = t351;
    *(uint8_t*)0x7fff001fed5c = t352;
    *(uint8_t*)0x7fff001fed5b = t353;
    *(uint8_t*)0x7fff001fed5a = t354;
    *(uint8_t*)0x7fff001fed59 = t355;
    *(uint64_t*)0x7fff001fed58 = v2995;

    // 0x1406e7daa: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t356;
    *(uint8_t*)0x7fff001fed4e = t357;
    *(uint8_t*)0x7fff001fed4d = t358;
    *(uint8_t*)0x7fff001fed4c = t359;
    *(uint8_t*)0x7fff001fed4b = t360;
    *(uint8_t*)0x7fff001fed4a = t361;
    *(uint8_t*)0x7fff001fed49 = t362;
    *(uint64_t*)0x7fff001fed48 = v3008;

    // 0x1406e7db9: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t363;
    *(uint8_t*)0x7fff001fedce = t364;
    *(uint8_t*)0x7fff001fedcd = t365;
    *(uint8_t*)0x7fff001fedcc = t366;
    *(uint8_t*)0x7fff001fedcb = t367;
    *(uint8_t*)0x7fff001fedca = t368;
    *(uint8_t*)0x7fff001fedc9 = t369;
    *(uint64_t*)0x7fff001fedc8 = v3021;

    // 0x1406e7dbd: mov qword ptr [rdx + r13], rsi
    *(uint8_t*)0x7fff001fed37 = 0x8;
    *(uint8_t*)0x7fff001fed36 = 0x7d;
    *(uint8_t*)0x7fff001fed35 = 0x68;
    *(uint8_t*)0x7fff001fed34 = 0xee;
    *(uint8_t*)0x7fff001fed33 = 0xbe;
    *(uint8_t*)0x7fff001fed32 = 0xb2;
    *(uint8_t*)0x7fff001fed31 = 0x87;
    *(uint64_t*)0x7fff001fed30 = v2929;

    // 0x1406e7dce: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb77a0258665d332;

    // 0x1406e7e60: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2879;

    // 0x1406e7e68: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3225;

    // 0x1406e7e73: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3248;

    // 0x1406e7e84: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2cc30e4700039fa3;

    // 0x1406e7e87: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1406e7e97: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2cc30e4700039fa4;

    // 0x1406e7ea0: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3296;

    // 0x1406e7eff: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3062;

    // 0x1406e7f6a: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3528;

    // 0x1406e7fbf: cmp rdi, rsi
    *(bytes<0>*)<sym> = v3624;

    // 0x1406e7fc8: cmp rdi, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e7fe7: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0xa0;
    *(uint8_t*)0x7fff001fedd6 = 0x4e;
    *(uint8_t*)0x7fff001fedd5 = 0xf7;
    *(uint8_t*)0x7fff001fedd4 = 0x2b;
    *(uint8_t*)0x7fff001fedd3 = 0x1f;
    *(uint8_t*)0x7fff001fedd2 = 0xe2;
    *(uint8_t*)0x7fff001fedd1 = 0xff;
    *(uint64_t*)0x7fff001fedd0 = v3265;

    // 0x1406e8005: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xeb;
    *(uint8_t*)0x7fff001fed46 = 0x88;
    *(uint8_t*)0x7fff001fed45 = 0x4b;
    *(uint8_t*)0x7fff001fed44 = 0x3e;
    *(uint8_t*)0x7fff001fed43 = 0xae;
    *(uint8_t*)0x7fff001fed42 = 0x53;
    *(uint8_t*)0x7fff001fed41 = 0x54;
    *(uint64_t*)0x7fff001fed40 = v3706;

    // 0x1406e80c4: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1406e812e: cmp r12, rcx
    *(bytes<0>*)<sym> = t370;

    // 0x1406e8139: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4112;

    // 0x1406e8145: and ecx, esi
    *(bytes<0>*)<sym> = t371;

    // 0x1406e8181: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t372;
    *(uint8_t*)0x7fff001fed9e = t373;
    *(uint8_t*)0x7fff001fed9d = t374;
    *(uint8_t*)0x7fff001fed9c = t375;
    *(uint8_t*)0x7fff001fed9b = t376;
    *(uint8_t*)0x7fff001fed9a = t377;
    *(uint8_t*)0x7fff001fed99 = t378;
    *(uint64_t*)0x7fff001fed98 = v4192;

    // 0x1406e822f: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t379;
    *(uint8_t*)0x7fff001fed96 = t380;
    *(uint8_t*)0x7fff001fed95 = t381;
    *(uint8_t*)0x7fff001fed94 = t382;
    *(uint8_t*)0x7fff001fed93 = t383;
    *(uint8_t*)0x7fff001fed92 = t384;
    *(uint8_t*)0x7fff001fed91 = t385;
    *(uint64_t*)0x7fff001fed90 = v4137;

    // 0x1406e8241: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t386;
    *(uint8_t*)0x7fff001fed7e = t387;
    *(uint8_t*)0x7fff001fed7d = t388;
    *(uint8_t*)0x7fff001fed7c = t389;
    *(uint8_t*)0x7fff001fed7b = t390;
    *(uint8_t*)0x7fff001fed7a = t391;
    *(uint8_t*)0x7fff001fed79 = t392;
    *(uint64_t*)0x7fff001fed78 = v4414;

    // 0x1406e826b: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t393;
    *(uint8_t*)0x7fff001fed6e = t394;
    *(uint8_t*)0x7fff001fed6d = t395;
    *(uint8_t*)0x7fff001fed6c = t396;
    *(uint8_t*)0x7fff001fed6b = t397;
    *(uint8_t*)0x7fff001fed6a = t398;
    *(uint8_t*)0x7fff001fed69 = t399;
    *(uint64_t*)0x7fff001fed68 = v4441;

    // 0x1406e8275: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t400;
    *(uint8_t*)0x7fff001fed76 = t401;
    *(uint8_t*)0x7fff001fed75 = t402;
    *(uint8_t*)0x7fff001fed74 = t403;
    *(uint8_t*)0x7fff001fed73 = t404;
    *(uint8_t*)0x7fff001fed72 = t405;
    *(uint8_t*)0x7fff001fed71 = t406;
    *(uint64_t*)0x7fff001fed70 = v4456;

    // 0x1406e827f: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t407;
    *(uint8_t*)0x7fff001fed66 = t408;
    *(uint8_t*)0x7fff001fed65 = t409;
    *(uint8_t*)0x7fff001fed64 = t410;
    *(uint8_t*)0x7fff001fed63 = t411;
    *(uint8_t*)0x7fff001fed62 = t412;
    *(uint8_t*)0x7fff001fed61 = t413;
    *(uint64_t*)0x7fff001fed60 = v4475;

    // 0x1406e82b6: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4531;

    // 0x1406e82f1: mov qword ptr [rcx + r13], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v3862;

    // 0x1406e830c: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3552efa7ebb11c4a;

    // 0x1406e8320: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4651;

    // 0x1406e8353: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x92;
    *(uint8_t*)0x7fff001feda6 = 0xb9;
    *(uint8_t*)0x7fff001feda5 = 0xd1;
    *(uint8_t*)0x7fff001feda4 = 0x63;
    *(uint8_t*)0x7fff001feda3 = 0xa1;
    *(uint8_t*)0x7fff001feda2 = 0x30;
    *(uint8_t*)0x7fff001feda1 = 0xc2;
    *(uint64_t*)0x7fff001feda0 = v4722;

    // 0x1406e847c: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5064;

    // 0x1406e84b6: and r9d, r11d
    *(bytes<0>*)<sym> = t414;

    // 0x1406e84bc: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t415;
    *(uint8_t*)0x7fff001fee0e = t416;
    *(uint8_t*)0x7fff001fee0d = t417;
    *(uint8_t*)0x7fff001fee0c = t418;
    *(uint8_t*)0x7fff001fee0b = t419;
    *(uint8_t*)0x7fff001fee0a = t420;
    *(uint8_t*)0x7fff001fee09 = t421;
    *(uint64_t*)0x7fff001fee08 = v5140;

    // 0x1406e85ad: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5428;

    // 0x1406e85cc: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5206;

    // 0x1406e8602: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5d621cc9a9ba260b;

    // 0x1406e8670: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t422;
    *(uint8_t*)0x7fff001fee26 = t423;
    *(uint8_t*)0x7fff001fee25 = t424;
    *(uint8_t*)0x7fff001fee24 = t425;
    *(uint8_t*)0x7fff001fee23 = t426;
    *(uint8_t*)0x7fff001fee22 = t427;
    *(uint8_t*)0x7fff001fee21 = t428;
    *(uint64_t*)0x7fff001fee20 = v5686;

    // 0x1406e86c6: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t429;
    *(uint8_t*)0x7fff001fedee = t430;
    *(uint8_t*)0x7fff001feded = t431;
    *(uint8_t*)0x7fff001fedec = t432;
    *(uint8_t*)0x7fff001fedeb = t433;
    *(uint8_t*)0x7fff001fedea = t434;
    *(uint8_t*)0x7fff001fede9 = t435;
    *(uint64_t*)0x7fff001fede8 = v5789;

    // 0x1406e872f: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5589;

    // 0x1406e873a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t436;
    *(uint8_t*)0x7fff001fedde = t437;
    *(uint8_t*)0x7fff001feddd = t438;
    *(uint8_t*)0x7fff001feddc = t439;
    *(uint8_t*)0x7fff001feddb = t440;
    *(uint8_t*)0x7fff001fedda = t441;
    *(uint8_t*)0x7fff001fedd9 = t442;
    *(uint64_t*)0x7fff001fedd8 = v6012;

    // 0x1406e877f: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t443;
    *(uint8_t*)0x7fff001fee16 = t444;
    *(uint8_t*)0x7fff001fee15 = t445;
    *(uint8_t*)0x7fff001fee14 = t446;
    *(uint8_t*)0x7fff001fee13 = t447;
    *(uint8_t*)0x7fff001fee12 = t448;
    *(uint8_t*)0x7fff001fee11 = t449;
    *(uint64_t*)0x7fff001fee10 = v6097;

    // 0x1406e878f: or ecx, r13d
    *(bytes<0>*)<sym> = t450;

    // 0x1406e8792: lea r9d, [r8 + r13]
    *(bytes<0>*)<sym> = t450;

    // 0x1406e87a5: mov dword ptr [rbp - 8], edi
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1406e87a8: mov esi, r13d
    *(bytes<0>*)<sym> = t450;

    // 0x1406e87ab: and esi, ecx
    *(bytes<0>*)<sym> = t451;

    // 0x1406e87ad: and eax, ecx
    *(bytes<0>*)<sym> = t452;

    // 0x1406e87be: mov r11d, ecx
    *(bytes<0>*)<sym> = t453;

    // 0x1406e87c1: and r11d, edi
    *(bytes<0>*)<sym> = t454;

    // 0x1406e87d3: mov dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1406e87d6: lea r10d, [r15 + rcx]
    *(bytes<0>*)<sym> = t453;

    // 0x1406e87da: or ecx, r15d
    *(bytes<0>*)<sym> = t453;

    // 0x1406e87df: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e87e8: cmp r9d, eax
    *(bytes<0>*)<sym> = t455;

    // 0x1406e87f8: sub r10d, r8d
    *(bytes<0>*)<sym> = t456;

    // 0x1406e880a: and esi, eax
    *(bytes<0>*)<sym> = t457;

    // 0x1406e880c: and r14d, eax
    *(bytes<0>*)<sym> = t458;

    // 0x1406e881d: or r10d, r13d
    *(bytes<0>*)<sym> = t459;

    // 0x1406e8822: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e882f: test ebx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e8841: cmp r14d, esi
    *(bytes<0>*)<sym> = t460;

    // 0x1406e8847: add ecx, r8d
    *(bytes<0>*)<sym> = t461;

    // 0x1406e884a: neg ecx
    *(bytes<0>*)<sym> = t462;

    // 0x1406e884e: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t463;

    // 0x1406e8858: and esi, r8d
    *(bytes<0>*)<sym> = t464;

    // 0x1406e885b: or esi, edx
    *(bytes<0>*)<sym> = t465;

    // 0x1406e885d: add esi, r10d
    *(bytes<0>*)<sym> = t466;

    // 0x1406e8860: add eax, r13d
    *(bytes<0>*)<sym> = t459;

    // 0x1406e8866: sub eax, esi
    *(bytes<0>*)<sym> = t467;

    // 0x1406e88c5: cmp dword ptr [rbp - 8], edx
    *(bytes<0>*)<sym> = 0xfe000001;

    // 0x1406e88dc: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x1406e88e6: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x7fffff;

    // 0x1406e88f4: cmp ebx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x7fffff;

    // 0x1406e8902: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee47 = t468;
    *(uint8_t*)0x7fff001fee46 = t469;
    *(uint8_t*)0x7fff001fee45 = t470;
    *(uint8_t*)0x7fff001fee44 = t471;
    *(uint8_t*)0x7fff001fee43 = t472;
    *(uint8_t*)0x7fff001fee42 = t473;
    *(uint8_t*)0x7fff001fee41 = t474;
    *(uint64_t*)0x7fff001fee40 = v6732;

    // 0x1406e8905: mov qword ptr [rcx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t475;
    *(uint8_t*)0x7fff001fee4e = t476;
    *(uint8_t*)0x7fff001fee4d = t477;
    *(uint8_t*)0x7fff001fee4c = t478;
    *(uint8_t*)0x7fff001fee4b = t479;
    *(uint8_t*)0x7fff001fee4a = t480;
    *(uint8_t*)0x7fff001fee49 = t481;
    *(uint64_t*)0x7fff001fee48 = v5927;

    // 0x1406e890d: mov qword ptr [rcx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t482;
    *(uint8_t*)0x7fff001fee76 = t483;
    *(uint8_t*)0x7fff001fee75 = t484;
    *(uint8_t*)0x7fff001fee74 = t485;
    *(uint8_t*)0x7fff001fee73 = t486;
    *(uint8_t*)0x7fff001fee72 = t487;
    *(uint8_t*)0x7fff001fee71 = t488;
    *(uint64_t*)0x7fff001fee70 = v6756;

    // 0x1406e8919: mov qword ptr [rcx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t489;
    *(uint8_t*)0x7fff001fee96 = t490;
    *(uint8_t*)0x7fff001fee95 = t491;
    *(uint8_t*)0x7fff001fee94 = t492;
    *(uint8_t*)0x7fff001fee93 = t493;
    *(uint8_t*)0x7fff001fee92 = t494;
    *(uint8_t*)0x7fff001fee91 = t495;
    *(uint64_t*)0x7fff001fee90 = v6777;

    // 0x1406e8951: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t496;
    *(uint8_t*)0x7fff001fef2e = t497;
    *(uint8_t*)0x7fff001fef2d = t498;
    *(uint8_t*)0x7fff001fef2c = t499;
    *(uint8_t*)0x7fff001fef2b = t500;
    *(uint8_t*)0x7fff001fef2a = t501;
    *(uint8_t*)0x7fff001fef29 = t502;
    *(uint64_t*)0x7fff001fef28 = v6876;

    // 0x1406e8a0a: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t503;
    *(uint8_t*)0x7fff001fef36 = t504;
    *(uint8_t*)0x7fff001fef35 = t505;
    *(uint8_t*)0x7fff001fef34 = t506;
    *(uint8_t*)0x7fff001fef33 = t507;
    *(uint8_t*)0x7fff001fef32 = t508;
    *(uint8_t*)0x7fff001fef31 = t509;
    *(uint64_t*)0x7fff001fef30 = v7044;

    // 0x1406e8aea: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t510;
    *(uint8_t*)0x7fff001fefb6 = t511;
    *(uint8_t*)0x7fff001fefb5 = t512;
    *(uint8_t*)0x7fff001fefb4 = t513;
    *(uint8_t*)0x7fff001fefb3 = t514;
    *(uint8_t*)0x7fff001fefb2 = t515;
    *(uint8_t*)0x7fff001fefb1 = t516;
    *(uint64_t*)0x7fff001fefb0 = v7283;

    // 0x1406e8b06: mov qword ptr [r12 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t517;
    *(uint8_t*)0x7fff001fefde = t518;
    *(uint8_t*)0x7fff001fefdd = t519;
    *(uint8_t*)0x7fff001fefdc = t520;
    *(uint8_t*)0x7fff001fefdb = t521;
    *(uint8_t*)0x7fff001fefda = t522;
    *(uint8_t*)0x7fff001fefd9 = t523;
    *(uint64_t*)0x7fff001fefd8 = v7320;

    // 0x140405fbc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x5f;
    *(uint64_t*)0x7fff001fee38 = 0x140405fc1;

    // 0x140405fc9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x5f;
    *(uint64_t*)0x7fff001feff8 = 0x140405fcd;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t524;
    *(uint8_t*)0x7fff001feff6 = t525;
    *(uint8_t*)0x7fff001feff5 = t526;
    *(uint8_t*)0x7fff001feff4 = t527;
    *(uint8_t*)0x7fff001feff3 = t528;
    *(uint8_t*)0x7fff001feff2 = t529;
    *(uint8_t*)0x7fff001feff1 = t530;
    *(uint64_t*)0x7fff001feff0 = v7539;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t531;
    *(uint8_t*)0x7fff001fefee = t532;
    *(uint8_t*)0x7fff001fefed = t533;
    *(uint8_t*)0x7fff001fefec = t534;
    *(uint8_t*)0x7fff001fefeb = t535;
    *(uint8_t*)0x7fff001fefea = t536;
    *(uint8_t*)0x7fff001fefe9 = t537;
    *(uint64_t*)0x7fff001fefe8 = v7547;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t538;
    *(uint8_t*)0x7fff001fefe6 = t539;
    *(uint8_t*)0x7fff001fefe5 = t540;
    *(uint8_t*)0x7fff001fefe4 = t541;
    *(uint8_t*)0x7fff001fefe3 = t542;
    *(uint8_t*)0x7fff001fefe2 = t543;
    *(uint8_t*)0x7fff001fefe1 = t544;
    *(uint64_t*)0x7fff001fefe0 = v7579;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t545;
    *(uint8_t*)0x7fff001fefde = t546;
    *(uint8_t*)0x7fff001fefdd = t547;
    *(uint8_t*)0x7fff001fefdc = t548;
    *(uint8_t*)0x7fff001fefdb = t549;
    *(uint8_t*)0x7fff001fefda = t550;
    *(uint8_t*)0x7fff001fefd9 = t551;
    *(uint64_t*)0x7fff001fefd8 = v7577;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;
```
