# Devirtualized pseudocode — chain driver_14042d719

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042d719` |
| seed | `0x9123fd62ec1c47b3` |
| insns_emulated | `3682` |
| expected_insns | `988` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a58` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 976 |
| raw mem_writes | 6314 |
| stmts after lifting | 2184 |
| constant-only writes before fold | 1170 |
| constant-only writes after fold  | 1170 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 613 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a5a
```

## CSE common sub-expressions

```
    t1 = (v2862 & v2860)
    t2 = (0x598 + v2792)
    t3 = (v2871 & v2860)
    t4 = (v2880 >> 0x28)
    t5 = zext<?>(v2897)
    t6 = (v2898 << 0x28)
    t7 = (v2873 - v2913)
    t8 = (v2915 + v2906)
    t9 = (v2933 + v2057)
   t10 = (v3635 - v3157)
   t11 = (v3637 - v3628)
   t12 = (v3653 + v3645)
   t13 = (v4583 ^ v4579)
   t14 = (v4585 * v4579)
   t15 = (v4596 >> 0x3c)
   t16 = (v4605 >> 0x20)
   t17 = (v4607 >> (zext<64>(extract<7:0>(v4598)) & 0x3f))
   t18 = (v4623 ^ v4621)
   t19 = (v4625 * v4621)
   t20 = (v4636 >> 0x3c)
   t21 = (v4645 >> 0x20)
   t22 = (v4647 >> (zext<64>(extract<7:0>(v4638)) & 0x3f))
   t23 = (v4614 ^ v4592)
   t24 = (v4661 * v4579)
   t25 = (v4654 ^ v4632)
   t26 = (v4672 * v4621)
   t27 = (v4685 ^ v4683)
   t28 = (v4687 * v4683)
   t29 = (v4698 >> 0x3c)
   t30 = (v4707 >> 0x20)
   t31 = (v4709 >> (zext<64>(extract<7:0>(v4700)) & 0x3f))
   t32 = (v4716 ^ v4694)
   t33 = (v4723 * v4683)
   t34 = (v4730 ^ v4679)
   t35 = (v4743 ^ v4741)
   t36 = (v4745 * v4741)
   t37 = (v4756 >> 0x3c)
   t38 = (v4765 >> 0x20)
   t39 = (v4767 >> (zext<64>(extract<7:0>(v4758)) & 0x3f))
   t40 = (v4781 ^ v4734)
   t41 = (v4774 ^ v4752)
   t42 = (v4790 * v4741)
   t43 = (v4797 ^ v4679)
   t44 = (v4808 ^ v4801)
   t45 = (v4668 ^ v4679)
   t46 = (v4835 + v4817)
   t47 = (v4810 | v4783)
   t48 = concat(0x0, ((v4857 == 1) ? 0x1 : 0x0))
   t49 = (v4863 ^ v4861)
   t50 = (v4865 * v4861)
   t51 = (v4876 >> 0x3c)
   t52 = (v4885 >> 0x20)
   t53 = (v4887 >> (zext<64>(extract<7:0>(v4878)) & 0x3f))
   t54 = (v4894 ^ v4872)
   t55 = (v4901 * v4861)
   t56 = (v4908 ^ v4679)
   t57 = concat(0x0, ((v4927 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v4933)
   t59 = (v4958 ^ v4954)
   t60 = (v4960 * v4954)
   t61 = (v4971 >> 0x3c)
   t62 = (v4980 >> 0x20)
   t63 = (v4982 >> (zext<64>(extract<7:0>(v4973)) & 0x3f))
   t64 = (v4989 ^ v4967)
   t65 = (v5005 ^ v5003)
   t66 = (v5007 * v5003)
   t67 = (v5018 >> 0x3c)
   t68 = (v5027 >> 0x20)
   t69 = (v5029 >> (zext<64>(extract<7:0>(v5020)) & 0x3f))
   t70 = (v4996 * v4954)
   t71 = (v5036 ^ v5014)
   t72 = (v5047 * v5003)
   t73 = (v5043 ^ v5054)
   t74 = (v5067 ^ v5065)
   t75 = (v5069 * v5065)
   t76 = (v5080 >> 0x3c)
   t77 = (v5089 >> 0x20)
   t78 = (v5091 >> (zext<64>(extract<7:0>(v5082)) & 0x3f))
   t79 = (v5105 ^ v5058)
   t80 = (v5098 ^ v5076)
   t81 = (v5114 * v5065)
   t82 = (v5121 ^ v5054)
   t83 = (v5132 ^ v5125)
   t84 = (v5134 | v5107)
   t85 = (v5150 ^ v5148)
   t86 = (v5154 * v5148)
   t87 = (v5165 >> 0x3c)
   t88 = (v5174 >> 0x20)
   t89 = (v5176 >> (zext<64>(extract<7:0>(v5167)) & 0x3f))
   t90 = (v5183 ^ v5161)
   t91 = (v5190 * v5148)
   t92 = (v5197 ^ v5054)
   t93 = (v5208 ^ v5201)
   t94 = (v4837 * v4941)
   t95 = (v5234 - v5217)
   t96 = (v5210 | v5141)
   t97 = concat(0x0, ((v5266 == 1) ? 0x1 : 0x0))
   t98 = (v5294 ^ v5292)
   t99 = (v5296 * v5292)
  t100 = (v5307 >> 0x3c)
  t101 = (v5316 >> 0x20)
  t102 = (v5318 >> (zext<64>(extract<7:0>(v5309)) & 0x3f))
  t103 = (v5325 ^ v5303)
  t104 = (v5332 * v5292)
  t105 = (v5339 ^ v5054)
  t106 = (v5369 - v5361)
  t107 = (v5379 + v5371)
  t108 = (v5393 ^ v5389)
  t109 = (v5395 * v5389)
  t110 = (v5406 >> 0x3c)
  t111 = (v5415 >> 0x20)
  t112 = (v5417 >> (zext<64>(extract<7:0>(v5408)) & 0x3f))
  t113 = (v5424 ^ v5402)
  t114 = (v5443 * v5389)
  t115 = (v5456 ^ v5454)
  t116 = (v5460 * v5454)
  t117 = (v5471 >> 0x3c)
  t118 = (v5480 >> 0x20)
  t119 = (v5482 >> (zext<64>(extract<7:0>(v5473)) & 0x3f))
  t120 = (v5489 ^ v5467)
  t121 = (v5496 * v5454)
  t122 = (v5503 ^ v5450)
  t123 = (v5516 ^ v5514)
  t124 = (v5518 * v5514)
  t125 = (v5529 >> 0x3c)
  t126 = (v5538 >> 0x20)
  t127 = (v5540 >> (zext<64>(extract<7:0>(v5531)) & 0x3f))
  t128 = (v5554 ^ v5507)
  t129 = (v5547 ^ v5525)
  t130 = (v5563 * v5514)
  t131 = (v5570 ^ v5450)
  t132 = (v5581 ^ v5574)
  t133 = (v5601 - v5435)
  t134 = (v5583 | v5556)
  t135 = concat(extract<63:8>(v5630), ((v5635 == 1) ? 0x1 : 0x0))
  t136 = concat(extract<63:8>(v5630), 0x0)
  t137 = (v5650 ^ v5646)
  t138 = (v5652 * v5646)
  t139 = (v5663 >> 0x3c)
  t140 = (v5672 >> 0x20)
  t141 = (v5674 >> (zext<64>(extract<7:0>(v5665)) & 0x3f))
  t142 = (v5681 ^ v5659)
  t143 = (v5688 * v5646)
  t144 = (v5695 ^ v5450)
  t145 = concat(0x0, ((v5714 == 1) ? 0x1 : 0x0))
  t146 = (v5744 ^ v5742)
  t147 = (v5746 * v5742)
  t148 = (v5757 >> 0x3c)
  t149 = (v5766 >> 0x20)
  t150 = (v5768 >> (zext<64>(extract<7:0>(v5759)) & 0x3f))
  t151 = (v5775 ^ v5753)
  t152 = (v5782 * v5742)
  t153 = (v5789 ^ v5450)
  t154 = (v5811 - v5435)
  t155 = (v5842 + v5821)
  t156 = (v6066 - v6058)
  t157 = (v6263 - v5435)
  t158 = (v6302 + v6294)
  t159 = (v6058 + v3092)
  t160 = (v6328 + v6320)
  t161 = (v6414 * v6395)
  t162 = (v6433 - v6425)
  t163 = (v6395 - v6475)
  t164 = -(v6425)
  t165 = (v6611 - v6609)
  t166 = (v6629 - v6609)
  t167 = (v6652 + v6644)
  t168 = (v6871 & v6881)
  t169 = (v6860 >> 0x28)
  t170 = zext<?>(v6913)
  t171 = zext<?>(v6929)
  t172 = zext<?>(v6953)
  t173 = (v6954 << 0x28)
  t174 = (v6976 - v6969)
  t175 = (v6996 - v6986)
  t176 = (v7019 + v7011)
  t177 = (v7205 + v7207)
  t178 = (v7211 - v7209)
  t179 = (v7221 + v7213)
  t180 = (v7388 - v7207)
  t181 = (v7408 + v7406)
  t182 = (v7426 + v7418)
  t183 = (v7459 + v5343)
  t184 = (v7516 * v7518)
  t185 = (v7524 * v7518)
  t186 = (v7530 + v7526)
  t187 = (v7552 + v7544)
  t188 = (v7574 + v7566)
  t189 = (v7596 + v7588)
  t190 = (v7618 + v7610)
  t191 = (v7640 + v7632)
  t192 = (v7520 + v7469)
  t193 = (v7710 + v7702)
  t194 = (v7712 + v6374)
  t195 = (v7896 * v7894)
  t196 = (v7902 >> 0x20)
  t197 = (v7911 >> 0x3c)
  t198 = (v7904 >> (zext<64>(extract<7:0>(v7913)) & 0x3f))
  t199 = (v7920 ^ v7898)
  t200 = (v7929 * v7894)
  t201 = (v7936 ^ v7890)
  t202 = (v7892 << 0x30)
  t203 = (v7947 | v7786)
  t204 = (v7961 * v7940)
  t205 = -(v7963)
  t206 = (v7979 * v7940)
  t207 = (v7985 ^ v7890)
  t208 = (v7987 ^ v7981)
  t209 = (v8001 * v7940)
  t210 = (v8007 - v8003)
  t211 = extract<63:56>(v2048)
  t212 = extract<55:48>(v2048)
  t213 = extract<47:40>(v2048)
  t214 = extract<39:32>(v2048)
  t215 = extract<31:24>(v2048)
  t216 = extract<23:16>(v2048)
  t217 = extract<15:8>(v2048)
  t218 = extract<63:56>(v2050)
  t219 = extract<55:48>(v2050)
  t220 = extract<47:40>(v2050)
  t221 = extract<39:32>(v2050)
  t222 = extract<31:24>(v2050)
  t223 = extract<23:16>(v2050)
  t224 = extract<15:8>(v2050)
  t225 = extract<63:56>(v2054)
  t226 = extract<55:48>(v2054)
  t227 = extract<47:40>(v2054)
  t228 = extract<39:32>(v2054)
  t229 = extract<31:24>(v2054)
  t230 = extract<23:16>(v2054)
  t231 = extract<15:8>(v2054)
  t232 = extract<63:56>(v2058)
  t233 = extract<55:48>(v2058)
  t234 = extract<47:40>(v2058)
  t235 = extract<39:32>(v2058)
  t236 = extract<31:24>(v2058)
  t237 = extract<23:16>(v2058)
  t238 = extract<15:8>(v2058)
  t239 = extract<63:56>(v2056)
  t240 = extract<55:48>(v2056)
  t241 = extract<47:40>(v2056)
  t242 = extract<39:32>(v2056)
  t243 = extract<31:24>(v2056)
  t244 = extract<23:16>(v2056)
  t245 = extract<15:8>(v2056)
  t246 = extract<63:56>(v2051)
  t247 = extract<55:48>(v2051)
  t248 = extract<47:40>(v2051)
  t249 = extract<39:32>(v2051)
  t250 = extract<31:24>(v2051)
  t251 = extract<23:16>(v2051)
  t252 = extract<15:8>(v2051)
  t253 = extract<63:56>(v2053)
  t254 = extract<55:48>(v2053)
  t255 = extract<47:40>(v2053)
  t256 = extract<39:32>(v2053)
  t257 = extract<31:24>(v2053)
  t258 = extract<23:16>(v2053)
  t259 = extract<15:8>(v2053)
  t260 = extract<63:56>(v2055)
  t261 = extract<55:48>(v2055)
  t262 = extract<47:40>(v2055)
  t263 = extract<39:32>(v2055)
  t264 = extract<31:24>(v2055)
  t265 = extract<23:16>(v2055)
  t266 = extract<15:8>(v2055)
  t267 = extract<63:56>(v2057)
  t268 = extract<55:48>(v2057)
  t269 = extract<47:40>(v2057)
  t270 = extract<39:32>(v2057)
  t271 = extract<31:24>(v2057)
  t272 = extract<23:16>(v2057)
  t273 = extract<15:8>(v2057)
  t274 = extract<63:56>(v2403)
  t275 = extract<55:48>(v2403)
  t276 = extract<47:40>(v2403)
  t277 = extract<39:32>(v2403)
  t278 = extract<31:24>(v2403)
  t279 = extract<23:16>(v2403)
  t280 = extract<15:8>(v2403)
  t281 = extract<63:56>(v2059)
  t282 = extract<55:48>(v2059)
  t283 = extract<47:40>(v2059)
  t284 = extract<39:32>(v2059)
  t285 = extract<31:24>(v2059)
  t286 = extract<23:16>(v2059)
  t287 = extract<15:8>(v2059)
  t288 = extract<63:56>(v2049)
  t289 = extract<55:48>(v2049)
  t290 = extract<47:40>(v2049)
  t291 = extract<39:32>(v2049)
  t292 = extract<31:24>(v2049)
  t293 = extract<23:16>(v2049)
  t294 = extract<15:8>(v2049)
  t295 = extract<63:56>(v2792)
  t296 = extract<55:48>(v2792)
  t297 = extract<47:40>(v2792)
  t298 = extract<39:32>(v2792)
  t299 = extract<31:24>(v2792)
  t300 = extract<23:16>(v2792)
  t301 = extract<15:8>(v2792)
  t302 = (v2873 - v2864)
  t303 = (extract<31:0>(v2882) + zext<?>(v2891))
  t304 = extract<63:56>(v2940)
  t305 = extract<55:48>(v2940)
  t306 = extract<47:40>(v2940)
  t307 = extract<39:32>(v2940)
  t308 = extract<31:24>(v2940)
  t309 = extract<23:16>(v2940)
  t310 = extract<15:8>(v2940)
  t311 = extract<63:56>(v3105)
  t312 = extract<55:48>(v3105)
  t313 = extract<47:40>(v3105)
  t314 = extract<39:32>(v3105)
  t315 = extract<31:24>(v3105)
  t316 = extract<23:16>(v3105)
  t317 = extract<15:8>(v3105)
  t318 = extract<63:56>(v3118)
  t319 = extract<55:48>(v3118)
  t320 = extract<47:40>(v3118)
  t321 = extract<39:32>(v3118)
  t322 = extract<31:24>(v3118)
  t323 = extract<23:16>(v3118)
  t324 = extract<15:8>(v3118)
  t325 = extract<63:56>(v3144)
  t326 = extract<55:48>(v3144)
  t327 = extract<47:40>(v3144)
  t328 = extract<39:32>(v3144)
  t329 = extract<31:24>(v3144)
  t330 = extract<23:16>(v3144)
  t331 = extract<15:8>(v3144)
  t332 = extract<63:56>(v3159)
  t333 = extract<55:48>(v3159)
  t334 = extract<47:40>(v3159)
  t335 = extract<39:32>(v3159)
  t336 = extract<31:24>(v3159)
  t337 = extract<23:16>(v3159)
  t338 = extract<15:8>(v3159)
  t339 = extract<63:56>(v3176)
  t340 = extract<55:48>(v3176)
  t341 = extract<47:40>(v3176)
  t342 = extract<39:32>(v3176)
  t343 = extract<31:24>(v3176)
  t344 = extract<23:16>(v3176)
  t345 = extract<15:8>(v3176)
  t346 = extract<63:56>(v3189)
  t347 = extract<55:48>(v3189)
  t348 = extract<47:40>(v3189)
  t349 = extract<39:32>(v3189)
  t350 = extract<31:24>(v3189)
  t351 = extract<23:16>(v3189)
  t352 = extract<15:8>(v3189)
  t353 = extract<63:56>(v3202)
  t354 = extract<55:48>(v3202)
  t355 = extract<47:40>(v3202)
  t356 = extract<39:32>(v3202)
  t357 = extract<31:24>(v3202)
  t358 = extract<23:16>(v3202)
  t359 = extract<15:8>(v3202)
  t360 = extract<63:56>(v3174)
  t361 = extract<55:48>(v3174)
  t362 = extract<47:40>(v3174)
  t363 = extract<39:32>(v3174)
  t364 = extract<31:24>(v3174)
  t365 = extract<23:16>(v3174)
  t366 = extract<15:8>(v3174)
  t367 = extract<63:56>(v4817)
  t368 = extract<55:48>(v4817)
  t369 = extract<47:40>(v4817)
  t370 = extract<39:32>(v4817)
  t371 = extract<31:24>(v4817)
  t372 = extract<23:16>(v4817)
  t373 = extract<15:8>(v4817)
  t374 = (v4912 - v4919)
  t375 = (extract<31:0>(v4931) & extract<31:0>(v4859))
  t376 = extract<63:56>(v4934)
  t377 = extract<55:48>(v4934)
  t378 = extract<47:40>(v4934)
  t379 = extract<39:32>(v4934)
  t380 = extract<31:24>(v4933)
  t381 = extract<23:16>(v4933)
  t382 = extract<15:8>(v4933)
  t383 = extract<63:56>(v5343)
  t384 = extract<55:48>(v5343)
  t385 = extract<47:40>(v5343)
  t386 = extract<39:32>(v5343)
  t387 = extract<31:24>(v5343)
  t388 = extract<23:16>(v5343)
  t389 = extract<15:8>(v5343)
  t390 = (v5699 - v5706)
  t391 = extract<63:56>(v5793)
  t392 = extract<55:48>(v5793)
  t393 = extract<47:40>(v5793)
  t394 = extract<39:32>(v5793)
  t395 = extract<31:24>(v5793)
  t396 = extract<23:16>(v5793)
  t397 = extract<15:8>(v5793)
  t398 = extract<63:56>(v6374)
  t399 = extract<55:48>(v6374)
  t400 = extract<47:40>(v6374)
  t401 = extract<39:32>(v6374)
  t402 = extract<31:24>(v6374)
  t403 = extract<23:16>(v6374)
  t404 = extract<15:8>(v6374)
  t405 = extract<63:56>(v6577)
  t406 = extract<55:48>(v6577)
  t407 = extract<47:40>(v6577)
  t408 = extract<39:32>(v6577)
  t409 = extract<31:24>(v6577)
  t410 = extract<23:16>(v6577)
  t411 = extract<15:8>(v6577)
  t412 = extract<63:56>(v6758)
  t413 = extract<55:48>(v6758)
  t414 = extract<47:40>(v6758)
  t415 = extract<39:32>(v6758)
  t416 = extract<31:24>(v6758)
  t417 = extract<23:16>(v6758)
  t418 = extract<15:8>(v6758)
  t419 = extract<63:56>(v6837)
  t420 = extract<55:48>(v6837)
  t421 = extract<47:40>(v6837)
  t422 = extract<39:32>(v6837)
  t423 = extract<31:24>(v6837)
  t424 = extract<23:16>(v6837)
  t425 = extract<15:8>(v6837)
  t426 = extract<31:0>(v6897)
  t427 = (extract<31:0>(v6897) + zext<?>(v6923))
  t428 = (v6929 - (v6913 + zext<?>(v6947)))
  t429 = extract<63:56>(v7117)
  t430 = extract<55:48>(v7117)
  t431 = extract<47:40>(v7117)
  t432 = extract<39:32>(v7117)
  t433 = extract<31:24>(v7117)
  t434 = extract<23:16>(v7117)
  t435 = extract<15:8>(v7117)
  t436 = extract<63:56>(v7440)
  t437 = extract<55:48>(v7440)
  t438 = extract<47:40>(v7440)
  t439 = extract<39:32>(v7440)
  t440 = extract<31:24>(v7440)
  t441 = extract<23:16>(v7440)
  t442 = extract<15:8>(v7440)
  t443 = extract<63:56>(v7768)
  t444 = extract<55:48>(v7768)
  t445 = extract<47:40>(v7768)
  t446 = extract<39:32>(v7768)
  t447 = extract<31:24>(v7768)
  t448 = extract<23:16>(v7768)
  t449 = extract<15:8>(v7768)
  t450 = extract<63:56>(v7776)
  t451 = extract<55:48>(v7776)
  t452 = extract<47:40>(v7776)
  t453 = extract<39:32>(v7776)
  t454 = extract<31:24>(v7776)
  t455 = extract<23:16>(v7776)
  t456 = extract<15:8>(v7776)
  t457 = extract<63:56>(v7808)
  t458 = extract<55:48>(v7808)
  t459 = extract<47:40>(v7808)
  t460 = extract<39:32>(v7808)
  t461 = extract<31:24>(v7808)
  t462 = extract<23:16>(v7808)
  t463 = extract<15:8>(v7808)
  t464 = extract<63:56>(v7806)
  t465 = extract<55:48>(v7806)
  t466 = extract<47:40>(v7806)
  t467 = extract<39:32>(v7806)
  t468 = extract<31:24>(v7806)
  t469 = extract<23:16>(v7806)
  t470 = extract<15:8>(v7806)
  t471 = extract<7:0>(v7954)
  t472 = (0x2 * extract<7:0>(v7954))
  t473 = (0x3 * extract<7:0>(v7954))
  t474 = (0x4 * extract<7:0>(v7954))
  t475 = (0x5 * extract<7:0>(v7954))
  t476 = (0x6 * extract<7:0>(v7954))
  t477 = (0x7 * extract<7:0>(v7954))
  t478 = (0x8 * extract<7:0>(v7954))
  t479 = (0x9 * extract<7:0>(v7954))
  t480 = (0xa * extract<7:0>(v7954))
  t481 = (0xb * extract<7:0>(v7954))
  t482 = (0xc * extract<7:0>(v7954))
  t483 = (0xd * extract<7:0>(v7954))
  t484 = (0xe * extract<7:0>(v7954))
  t485 = (0xf * extract<7:0>(v7954))
  t486 = (0x10 * extract<7:0>(v7954))
  t487 = (0x11 * extract<7:0>(v7954))
  t488 = (0x12 * extract<7:0>(v7954))
  t489 = (0x13 * extract<7:0>(v7954))
  t490 = (0x14 * extract<7:0>(v7954))
  t491 = (0x15 * extract<7:0>(v7954))
  t492 = (0x16 * extract<7:0>(v7954))
  t493 = (0x17 * extract<7:0>(v7954))
  t494 = (0x18 * extract<7:0>(v7954))
  t495 = (0x19 * extract<7:0>(v7954))
  t496 = (0x1a * extract<7:0>(v7954))
  t497 = (0x1b * extract<7:0>(v7954))
  t498 = (0x1c * extract<7:0>(v7954))
  t499 = (0x1d * extract<7:0>(v7954))
  t500 = (0x1e * extract<7:0>(v7954))
  t501 = (0x1f * extract<7:0>(v7954))
  t502 = (0x20 * extract<7:0>(v7954))
  t503 = (0x21 * extract<7:0>(v7954))
  t504 = (0x22 * extract<7:0>(v7954))
  t505 = (0x23 * extract<7:0>(v7954))
  t506 = (0x24 * extract<7:0>(v7954))
  t507 = (0x25 * extract<7:0>(v7954))
  t508 = (0x26 * extract<7:0>(v7954))
  t509 = (0x27 * extract<7:0>(v7954))
  t510 = (0x28 * extract<7:0>(v7954))
  t511 = (0x29 * extract<7:0>(v7954))
  t512 = (0x2a * extract<7:0>(v7954))
  t513 = (0x2b * extract<7:0>(v7954))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14218353e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b84427: mov rbp, rsp
    rbp = v2770;

    // 0x142b84431: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x142b8443d: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x142b84445: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x142b84478: mov rdi, rcx
    rdi = v2856;

    // 0x142b84485: mov rcx, rsi
    rcx = v2792;

    // 0x142b84488: and rcx, rdx
    rcx = t1;

    // 0x142b8448b: lea rax, [rsi + 0x598]
    rax = t2;

    // 0x142b84492: and rax, rdx
    rax = t3;

    // 0x142b84495: mov rdx, rsi
    rdx = v2792;

    // 0x142b84498: shr rdx, 0x28
    rdx = t4;

    // 0x142b8449f: adc edx, 0
    rdx = t5;

    // 0x142b844a2: shl rdx, 0x28
    rdx = t6;

    // 0x142b844ad: sub rax, rsi
    rax = t7;

    // 0x142b844b0: add rax, rdx
    rax = t8;

    // 0x142b844c0: add rcx, qword ptr [r12 + 0x120]
    rcx = t9;

    // 0x142b844d3: mov r14, rdi
    r14 = v2858;

    // 0x142b844f5: mov rdi, rsi
    rdi = v2913;

    // 0x142b844fb: mov rcx, rdi
    rcx = v2995;

    // 0x142b84522: sub rcx, r8
    rcx = v3036;

    // 0x142b84535: add rdx, r8
    rdx = v3062;

    // 0x142b8453c: mov r15, r14
    r15 = v2963;

    // 0x142b8453f: add rdx, r9
    rdx = v3070;

    // 0x142b84542: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142b8454d: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x142b84559: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142b8456e: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x142b84577: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x142b8457f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142b8458e: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x142b84596: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142b8459e: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x142b845ad: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x142b845bc: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x142b8461c: sub rdi, rdx
    rdi = v3283;

    // 0x142b84636: add rax, rdx
    rax = v3309;

    // 0x142b8463d: add rax, r9
    rax = v3328;

    // 0x142b84661: mov r13, r9
    r13 = v3374;

    // 0x142b84690: mov r9, rdi
    r9 = v3421;

    // 0x142b8469d: mov rax, rsi
    rax = v3436;

    // 0x142b846b0: mov rax, r9
    rax = v3423;

    // 0x142b846b3: or rax, r15
    rax = v3464;

    // 0x142b846b6: mov r9, r15
    r9 = v3082;

    // 0x142b846bd: imul rdi, rax
    rdi = v3456;

    // 0x142b846e2: mov rcx, rsi
    rcx = v3436;

    // 0x142b846f5: imul rdx, rax
    rdx = v3540;

    // 0x142b8471c: imul rcx, rax
    rcx = v3587;

    // 0x142b84737: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2940;

    // 0x142b8473e: sub rcx, r8
    rcx = t10;

    // 0x142b84741: sub rcx, rax
    rcx = t11;

    // 0x142b8474e: add rsi, rcx
    rsi = t12;

    // 0x142b84759: add rsi, rax
    rsi = v3628;

    // 0x142b8478d: sub rax, rcx
    rax = v3726;

    // 0x142b847a0: add rsi, rcx
    rsi = v3752;

    // 0x142b847a7: add rsi, rdx
    rsi = v3760;

    // 0x142b847b3: mov rcx, r14
    rcx = v3172;

    // 0x142b847b9: mov rdx, r14
    rdx = v3172;

    // 0x142b847bc: mov rdi, r14
    rdi = v3172;

    // 0x142b847d1: mov rsi, r8
    rsi = v3831;

    // 0x142b847df: mov rax, r9
    rax = v3844;

    // 0x142b847f1: add rax, r14
    rax = v3857;

    // 0x142b847fb: mov r12, rax
    r12 = v3872;

    // 0x142b847fe: add rax, rsi
    rax = v3837;

    // 0x142b84839: lea r14, [r10 + rdi]
    r14 = v3974;

    // 0x142b84899: mov r12, qword ptr [rbp - 0x20]
    r12 = v3131;

    // 0x142b848a7: mov r13, qword ptr [rbp - 0x80]
    r13 = v3172;

    // 0x142b848ab: mov r15, r13
    r15 = v4126;

    // 0x142b848d3: mov rcx, rdi
    rcx = v4008;

    // 0x142b848dc: mov r8, qword ptr [rbp - 0x38]
    r8 = v3990;

    // 0x142b84952: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3607;

    // 0x142b84986: mov r12, qword ptr [rbp - 0x70]
    r12 = v2807;

    // 0x142b8498d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3935;

    // 0x142b84991: add rdx, r14
    rdx = v4472;

    // 0x142b84997: sub r10, r14
    r10 = v3974;

    // 0x142b8499d: mov r15, qword ptr [rbp - 8]
    r15 = v3374;

    // 0x142b849a5: sub rax, r10
    rax = v4482;

    // 0x142b849b5: add r14, qword ptr [rbp - 0x60]
    r14 = v3953;

    // 0x142b849b9: add r14, r10
    r14 = v4530;

    // 0x142b849ce: add rax, rcx
    rax = v4548;

    // 0x142b849df: mov r10, qword ptr [rbp - 0x28]
    r10 = v2792;

    // 0x142b849e3: mov rsi, r10
    rsi = v4581;

    // 0x142b849e6: xor rsi, rdx
    rsi = t13;

    // 0x142b849e9: imul rsi, rdx
    rsi = t14;

    // 0x142b849ed: mov rcx, rsi
    rcx = v4592;

    // 0x142b849f0: shr rcx, 0x3c
    rcx = t15;

    // 0x142b849f4: mov r9, rsi
    r9 = v4592;

    // 0x142b849f7: shr r9, 0x20
    r9 = t16;

    // 0x142b849fb: shr r9, cl
    r9 = t17;

    // 0x142b84a08: mov r8, r10
    r8 = v4581;

    // 0x142b84a0b: xor r8, rdi
    r8 = t18;

    // 0x142b84a0e: imul r8, rdi
    r8 = t19;

    // 0x142b84a12: mov rcx, r8
    rcx = v4632;

    // 0x142b84a15: shr rcx, 0x3c
    rcx = t20;

    // 0x142b84a19: mov rax, r8
    rax = v4632;

    // 0x142b84a1c: shr rax, 0x20
    rax = t21;

    // 0x142b84a20: shr rax, cl
    rax = t22;

    // 0x142b84a23: xor r9, rsi
    r9 = t23;

    // 0x142b84a26: imul r9, rdx
    r9 = t24;

    // 0x142b84a2a: xor rax, r8
    rax = t25;

    // 0x142b84a2d: imul rax, rdi
    rax = t26;

    // 0x142b84a3b: mov rdi, r10
    rdi = v4581;

    // 0x142b84a3e: xor rdi, rsi
    rdi = t27;

    // 0x142b84a41: imul rdi, rsi
    rdi = t28;

    // 0x142b84a45: mov rcx, rdi
    rcx = v4694;

    // 0x142b84a48: shr rcx, 0x3c
    rcx = t29;

    // 0x142b84a4c: mov rdx, rdi
    rdx = v4694;

    // 0x142b84a4f: shr rdx, 0x20
    rdx = t30;

    // 0x142b84a53: shr rdx, cl
    rdx = t31;

    // 0x142b84a56: xor rdx, rdi
    rdx = t32;

    // 0x142b84a59: imul rdx, rsi
    rdx = t33;

    // 0x142b84a5d: xor rdx, rax
    rdx = t34;

    // 0x142b84a6a: mov rdi, r10
    rdi = v4581;

    // 0x142b84a6d: xor rdi, rsi
    rdi = t35;

    // 0x142b84a70: imul rdi, rsi
    rdi = t36;

    // 0x142b84a74: mov rcx, rdi
    rcx = v4752;

    // 0x142b84a77: shr rcx, 0x3c
    rcx = t37;

    // 0x142b84a7b: mov r8, rdi
    r8 = v4752;

    // 0x142b84a7e: shr r8, 0x20
    r8 = t38;

    // 0x142b84a82: shr r8, cl
    r8 = t39;

    // 0x142b84a8f: xor rcx, rdx
    rcx = t40;

    // 0x142b84a92: xor r8, rdi
    r8 = t41;

    // 0x142b84a95: imul r8, rsi
    r8 = t42;

    // 0x142b84a99: xor r8, rax
    r8 = t43;

    // 0x142b84aa6: xor rdi, r8
    rdi = t44;

    // 0x142b84aa9: xor r9, rax
    r9 = t45;

    // 0x142b84aba: add rdx, r9
    rdx = t46;

    // 0x142b84abf: or rdi, rcx
    rdi = t47;

    // 0x142b84ac2: sete sil
    rsi = t48;

    // 0x142b84ad0: mov r9, r10
    r9 = v4581;

    // 0x142b84ad3: xor r9, rdi
    r9 = t49;

    // 0x142b84ad6: imul r9, rdi
    r9 = t50;

    // 0x142b84ada: mov rcx, r9
    rcx = v4872;

    // 0x142b84add: shr rcx, 0x3c
    rcx = t51;

    // 0x142b84ae1: mov r8, r9
    r8 = v4872;

    // 0x142b84ae4: shr r8, 0x20
    r8 = t52;

    // 0x142b84ae8: shr r8, cl
    r8 = t53;

    // 0x142b84aeb: xor r8, r9
    r8 = t54;

    // 0x142b84aee: imul r8, rdi
    r8 = t55;

    // 0x142b84af2: xor r8, rax
    r8 = t56;

    // 0x142b84b07: sete al
    rax = t57;

    // 0x142b84b0a: and eax, esi
    rax = t58;

    // 0x142b84b0c: mov r11, rax
    r11 = v4934;

    // 0x142b84b1d: mov r10, qword ptr [rbp - 0x78]
    r10 = v3144;

    // 0x142b84b21: mov rax, r10
    rax = v4956;

    // 0x142b84b24: xor rax, rdi
    rax = t59;

    // 0x142b84b27: imul rax, rdi
    rax = t60;

    // 0x142b84b2b: mov rcx, rax
    rcx = v4967;

    // 0x142b84b2e: shr rcx, 0x3c
    rcx = t61;

    // 0x142b84b32: mov rsi, rax
    rsi = v4967;

    // 0x142b84b35: shr rsi, 0x20
    rsi = t62;

    // 0x142b84b39: shr rsi, cl
    rsi = t63;

    // 0x142b84b3c: xor rsi, rax
    rsi = t64;

    // 0x142b84b49: mov r9, r10
    r9 = v4956;

    // 0x142b84b4c: xor r9, r8
    r9 = t65;

    // 0x142b84b4f: imul r9, r8
    r9 = t66;

    // 0x142b84b53: mov rcx, r9
    rcx = v5014;

    // 0x142b84b56: shr rcx, 0x3c
    rcx = t67;

    // 0x142b84b5a: mov rax, r9
    rax = v5014;

    // 0x142b84b5d: shr rax, 0x20
    rax = t68;

    // 0x142b84b61: shr rax, cl
    rax = t69;

    // 0x142b84b64: imul rsi, rdi
    rsi = t70;

    // 0x142b84b68: xor rax, r9
    rax = t71;

    // 0x142b84b6b: imul rax, r8
    rax = t72;

    // 0x142b84b6f: xor rsi, rax
    rsi = t73;

    // 0x142b84b7c: mov r8, r10
    r8 = v4956;

    // 0x142b84b7f: xor r8, rdi
    r8 = t74;

    // 0x142b84b82: imul r8, rdi
    r8 = t75;

    // 0x142b84b86: mov rcx, r8
    rcx = v5076;

    // 0x142b84b89: shr rcx, 0x3c
    rcx = t76;

    // 0x142b84b8d: mov r9, r8
    r9 = v5076;

    // 0x142b84b90: shr r9, 0x20
    r9 = t77;

    // 0x142b84b94: shr r9, cl
    r9 = t78;

    // 0x142b84ba1: xor rcx, rsi
    rcx = t79;

    // 0x142b84ba4: xor r9, r8
    r9 = t80;

    // 0x142b84ba7: imul r9, rdi
    r9 = t81;

    // 0x142b84bab: xor r9, rax
    r9 = t82;

    // 0x142b84bb8: xor rdi, r9
    rdi = t83;

    // 0x142b84bbb: or rdi, rcx
    rdi = t84;

    // 0x142b84bc8: mov r8, r10
    r8 = v4956;

    // 0x142b84bcb: mov r14, r10
    r14 = v4956;

    // 0x142b84bce: xor r8, rsi
    r8 = t85;

    // 0x142b84bd1: imul r8, rsi
    r8 = t86;

    // 0x142b84bd5: mov rcx, r8
    rcx = v5161;

    // 0x142b84bd8: shr rcx, 0x3c
    rcx = t87;

    // 0x142b84bdc: mov r9, r8
    r9 = v5161;

    // 0x142b84bdf: shr r9, 0x20
    r9 = t88;

    // 0x142b84be3: shr r9, cl
    r9 = t89;

    // 0x142b84be6: xor r9, r8
    r9 = t90;

    // 0x142b84be9: imul r9, rsi
    r9 = t91;

    // 0x142b84bed: xor r9, rax
    r9 = t92;

    // 0x142b84bfa: xor rcx, r9
    rcx = t93;

    // 0x142b84bfd: imul rdx, r11
    rdx = t94;

    // 0x142b84c01: mov r10, qword ptr [rbp - 0x18]
    r10 = v2991;

    // 0x142b84c08: mov r9, r12
    r9 = v4463;

    // 0x142b84c18: sub rsi, rdx
    rsi = t95;

    // 0x142b84c27: or rcx, rdi
    rcx = t96;

    // 0x142b84c2f: sete cl
    rcx = t97;

    // 0x142b84c35: mov r11, rcx
    r11 = v5272;

    // 0x142b84c46: mov r8, r14
    r8 = v5152;

    // 0x142b84c49: xor r8, rdi
    r8 = t98;

    // 0x142b84c4c: imul r8, rdi
    r8 = t99;

    // 0x142b84c50: mov rcx, r8
    rcx = v5303;

    // 0x142b84c53: shr rcx, 0x3c
    rcx = t100;

    // 0x142b84c57: mov r10, r8
    r10 = v5303;

    // 0x142b84c5a: shr r10, 0x20
    r10 = t101;

    // 0x142b84c5e: shr r10, cl
    r10 = t102;

    // 0x142b84c61: xor r10, r8
    r10 = t103;

    // 0x142b84c64: imul r10, rdi
    r10 = t104;

    // 0x142b84c68: xor r10, rax
    r10 = t105;

    // 0x142b84c6f: add rsi, rdx
    rsi = v5217;

    // 0x142b84c72: mov rax, r10
    rax = v5343;

    // 0x142b84c75: sub rax, rsi
    rax = t106;

    // 0x142b84c82: add rbx, rax
    rbx = t107;

    // 0x142b84c8f: mov r8, qword ptr [rbp - 0x88]
    r8 = v3189;

    // 0x142b84c96: mov rdi, r8
    rdi = v5391;

    // 0x142b84c99: xor rdi, rdx
    rdi = t108;

    // 0x142b84c9c: imul rdi, rdx
    rdi = t109;

    // 0x142b84ca0: mov rcx, rdi
    rcx = v5402;

    // 0x142b84ca3: shr rcx, 0x3c
    rcx = t110;

    // 0x142b84ca7: mov rax, rdi
    rax = v5402;

    // 0x142b84caa: shr rax, 0x20
    rax = t111;

    // 0x142b84cae: shr rax, cl
    rax = t112;

    // 0x142b84cb5: add rbx, rsi
    rbx = v5361;

    // 0x142b84cb8: xor rax, rdi
    rax = t113;

    // 0x142b84cbb: imul rax, rdx
    rax = t114;

    // 0x142b84cc9: mov rdi, r8
    rdi = v5391;

    // 0x142b84ccc: mov r11, r8
    r11 = v5391;

    // 0x142b84ccf: xor rdi, rsi
    rdi = t115;

    // 0x142b84cd2: imul rdi, rsi
    rdi = t116;

    // 0x142b84cd6: mov rcx, rdi
    rcx = v5467;

    // 0x142b84cd9: shr rcx, 0x3c
    rcx = t117;

    // 0x142b84cdd: mov rdx, rdi
    rdx = v5467;

    // 0x142b84ce0: shr rdx, 0x20
    rdx = t118;

    // 0x142b84ce4: shr rdx, cl
    rdx = t119;

    // 0x142b84ce7: xor rdx, rdi
    rdx = t120;

    // 0x142b84cea: imul rdx, rsi
    rdx = t121;

    // 0x142b84cee: xor rdx, rax
    rdx = t122;

    // 0x142b84cfb: mov rdi, r8
    rdi = v5391;

    // 0x142b84cfe: xor rdi, rsi
    rdi = t123;

    // 0x142b84d01: imul rdi, rsi
    rdi = t124;

    // 0x142b84d05: mov rcx, rdi
    rcx = v5525;

    // 0x142b84d08: shr rcx, 0x3c
    rcx = t125;

    // 0x142b84d0c: mov r8, rdi
    r8 = v5525;

    // 0x142b84d0f: shr r8, 0x20
    r8 = t126;

    // 0x142b84d13: shr r8, cl
    r8 = t127;

    // 0x142b84d20: xor rcx, rdx
    rcx = t128;

    // 0x142b84d23: xor r8, rdi
    r8 = t129;

    // 0x142b84d26: imul r8, rsi
    r8 = t130;

    // 0x142b84d2a: xor r8, rax
    r8 = t131;

    // 0x142b84d37: xor rdx, r8
    rdx = t132;

    // 0x142b84d3d: mov rdi, r15
    rdi = v4506;

    // 0x142b84d4d: sub r8, rbx
    r8 = t133;

    // 0x142b84d5c: mov r10, r8
    r10 = v5624;

    // 0x142b84d5f: or rdx, rcx
    rdx = t134;

    // 0x142b84d62: sete dl
    rdx = t135;

    // 0x142b84d65: and dl, dil
    rdx = t136;

    // 0x142b84d72: mov r8, r11
    r8 = v5458;

    // 0x142b84d75: mov rdi, r11
    rdi = v5458;

    // 0x142b84d78: xor rdi, rsi
    rdi = t137;

    // 0x142b84d7b: imul rdi, rsi
    rdi = t138;

    // 0x142b84d7f: mov rcx, rdi
    rcx = v5659;

    // 0x142b84d82: shr rcx, 0x3c
    rcx = t139;

    // 0x142b84d86: mov r11, rdi
    r11 = v5659;

    // 0x142b84d89: shr r11, 0x20
    r11 = t140;

    // 0x142b84d8d: shr r11, cl
    r11 = t141;

    // 0x142b84d90: xor r11, rdi
    r11 = t142;

    // 0x142b84d93: imul r11, rsi
    r11 = t143;

    // 0x142b84d97: xor r11, rax
    r11 = t144;

    // 0x142b84dac: sete sil
    rsi = t145;

    // 0x142b84db5: mov r9, rsi
    r9 = v5722;

    // 0x142b84dc6: mov rdi, r8
    rdi = v5648;

    // 0x142b84dc9: xor rdi, rdx
    rdi = t146;

    // 0x142b84dcc: imul rdi, rdx
    rdi = t147;

    // 0x142b84dd0: mov rcx, rdi
    rcx = v5753;

    // 0x142b84dd3: shr rcx, 0x3c
    rcx = t148;

    // 0x142b84dd7: mov rsi, rdi
    rsi = v5753;

    // 0x142b84dda: shr rsi, 0x20
    rsi = t149;

    // 0x142b84dde: shr rsi, cl
    rsi = t150;

    // 0x142b84de1: xor rsi, rdi
    rsi = t151;

    // 0x142b84de4: imul rsi, rdx
    rsi = t152;

    // 0x142b84de8: xor rsi, rax
    rsi = t153;

    // 0x142b84def: mov rax, rsi
    rax = v5793;

    // 0x142b84df2: sub rax, rbx
    rax = t154;

    // 0x142b84df5: sub rax, r10
    rax = v5813;

    // 0x142b84df8: mov rdx, r10
    rdx = v5628;

    // 0x142b84e0c: add r10, rax
    r10 = t155;

    // 0x142b84e19: mov r8, r13
    r8 = v4126;

    // 0x142b84e1c: mov r11, r13
    r11 = v4126;

    // 0x142b84e1f: xor r11, rdi
    r11 = v5852;

    // 0x142b84e26: mov rcx, r11
    rcx = v5865;

    // 0x142b84e2d: mov rsi, r11
    rsi = v5865;

    // 0x142b84e41: mov r12, r13
    r12 = v4126;

    // 0x142b84e44: xor r12, r15
    r12 = v5894;

    // 0x142b84e4b: mov rcx, r12
    rcx = v5905;

    // 0x142b84e52: mov r13, r12
    r13 = v5905;

    // 0x142b84e84: mov r11, r8
    r11 = v5854;

    // 0x142b84e87: xor r11, rdi
    r11 = v5972;

    // 0x142b84e8e: mov rcx, r11
    rcx = v5983;

    // 0x142b84e95: mov r15, r11
    r15 = v5983;

    // 0x142b84eba: mov rax, qword ptr [rbp - 0x70]
    rax = v2807;

    // 0x142b84ec1: mov r9, qword ptr [rbp - 0x30]
    r9 = v3082;

    // 0x142b84ecc: add rdi, rbx
    rdi = v5435;

    // 0x142b84ed9: sub r15, rdi
    r15 = t156;

    // 0x142b84ef9: mov rdx, r8
    rdx = v5854;

    // 0x142b84efc: xor rdx, r12
    rdx = v6102;

    // 0x142b84f03: mov rcx, rdx
    rcx = v6113;

    // 0x142b84f0a: mov rax, rdx
    rax = v6113;

    // 0x142b84f1e: mov r11, qword ptr [rbp - 0x58]
    r11 = v3772;

    // 0x142b84f22: mov r14, qword ptr [rbp - 0x48]
    r14 = v4560;

    // 0x142b84f4f: mov r9, rdx
    r9 = v6205;

    // 0x142b84f5c: xor r8, rax
    r8 = v6214;

    // 0x142b84f63: mov rcx, r8
    rcx = v6223;

    // 0x142b84f6a: mov r13, r8
    r13 = v6223;

    // 0x142b84f7e: sub r13, rbx
    r13 = t157;

    // 0x142b84f81: sub r13, qword ptr [rbp - 0xa0]
    r13 = v6270;

    // 0x142b84f88: sub r13, r10
    r13 = v6278;

    // 0x142b84f8b: sub r13, r15
    r13 = v6286;

    // 0x142b84f98: add rdx, r13
    rdx = t158;

    // 0x142b84f9b: add rdi, qword ptr [rbp - 0x98]
    rdi = t159;

    // 0x142b84fa2: add rdi, r15
    rdi = v6312;

    // 0x142b84faf: add r14, rdi
    r14 = t160;

    // 0x142b84fb2: mov r10, qword ptr [rbp - 0x70]
    r10 = v2807;

    // 0x142b84fbf: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3230;

    // 0x142b84fc6: mov rax, r8
    rax = v6357;

    // 0x142b84fcc: mov r13, r9
    r13 = v6212;

    // 0x142b84fd3: add r14, rdx
    r14 = v6330;

    // 0x142b84fda: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3105;

    // 0x142b84fe1: sub r9, rax
    r9 = v6393;

    // 0x142b84fe4: mov r12, qword ptr [rbp - 0x18]
    r12 = v5272;

    // 0x142b84fe8: or r12, qword ptr [rbp - 0x20]
    r12 = v5244;

    // 0x142b84fec: mov rdx, r12
    rdx = v6405;

    // 0x142b84fef: or rdx, qword ptr [rbp - 0x28]
    rdx = v4934;

    // 0x142b84ff3: imul rdx, r9
    rdx = t161;

    // 0x142b84ff7: add rax, rdx
    rax = v6421;

    // 0x142b84ffa: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3144;

    // 0x142b84ffe: sub rsi, rax
    rsi = t162;

    // 0x142b85001: mov r11, qword ptr [rbp - 0x10]
    r11 = v5611;

    // 0x142b85012: mov rdi, r8
    rdi = v6357;

    // 0x142b85018: add rdx, rsi
    rdx = v6421;

    // 0x142b8501b: sub r9, rdx
    r9 = t163;

    // 0x142b8501e: sub rdi, rax
    rdi = t164;

    // 0x142b85021: add rax, rsi
    rax = v6425;

    // 0x142b85024: sub rdi, rsi
    rdi = v6491;

    // 0x142b85027: mov rcx, r9
    rcx = v6483;

    // 0x142b8502a: mov r15, qword ptr [rbp - 0x38]
    r15 = v5722;

    // 0x142b85032: add rax, rcx
    rax = v6499;

    // 0x142b85035: sub rdi, rcx
    rdi = v6507;

    // 0x142b85038: sub r9, rcx
    r9 = v6483;

    // 0x142b8503b: mov rbx, qword ptr [rbp - 8]
    rbx = v6076;

    // 0x142b85043: add rax, rdi
    rax = v6523;

    // 0x142b85046: mov rcx, r9
    rcx = v6539;

    // 0x142b85049: sub rcx, rdi
    rcx = v6561;

    // 0x142b85050: mov r9, r13
    r9 = v6368;

    // 0x142b85053: add rcx, rax
    rcx = v6553;

    // 0x142b85056: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2673;

    // 0x142b85065: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3176;

    // 0x142b8506c: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3118;

    // 0x142b85073: sub rdi, rsi
    rdi = t165;

    // 0x142b85076: mov rax, r12
    rax = v6405;

    // 0x142b8508a: sub rcx, rsi
    rcx = t166;

    // 0x142b8508d: sub rcx, rax
    rcx = v6636;

    // 0x142b8509a: add rdx, rcx
    rdx = t167;

    // 0x142b850a1: mov r14, r11
    r14 = v6443;

    // 0x142b850a4: add rdx, rax
    rdx = v6623;

    // 0x142b850a7: mov rcx, rdi
    rcx = v6613;

    // 0x142b850aa: sub rcx, rdx
    rcx = v6676;

    // 0x142b850ad: mov rax, rcx
    rax = v6678;

    // 0x142b850b4: mov r11, r15
    r11 = v6517;

    // 0x142b850b7: add rdx, rax
    rdx = v6688;

    // 0x142b850ba: sub rcx, rax
    rcx = v6678;

    // 0x142b850bd: mov rax, rsi
    rax = v6609;

    // 0x142b850c0: add rax, rdx
    rax = v6710;

    // 0x142b850ca: add rax, rdx
    rax = v6712;

    // 0x142b850cd: mov rsi, rax
    rsi = v6732;

    // 0x142b850d0: mov rax, rcx
    rax = v6702;

    // 0x142b850d3: sub rax, rdx
    rax = v6742;

    // 0x142b850d6: mov rcx, r9
    rcx = v6575;

    // 0x142b850dd: add rax, rsi
    rax = v6740;

    // 0x142b850e7: mov rbx, r10
    rbx = v6338;

    // 0x142b850ec: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3215;

    // 0x142b850f3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3144;

    // 0x142b850f7: sub rsi, rdx
    rsi = v6785;

    // 0x142b85102: or r9, rcx
    r9 = v6752;

    // 0x142b85105: mov r10, rcx
    r10 = v6752;

    // 0x142b8510c: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2826;

    // 0x142b85113: or rcx, r9
    rcx = v6824;

    // 0x142b85116: imul rcx, rsi
    rcx = v6787;

    // 0x142b8511a: add rcx, rdx
    rcx = v6833;

    // 0x142b85121: mov rcx, r8
    rcx = v6357;

    // 0x142b85124: mov rdi, r8
    rdi = v6357;

    // 0x142b85127: mov rax, qword ptr [rbp - 0x88]
    rax = v3189;

    // 0x142b8512e: or rdi, rax
    rdi = v6860;

    // 0x142b85131: lea rdx, [r8 + rax]
    rdx = v6860;

    // 0x142b85135: mov rsi, rdx
    rsi = v6869;

    // 0x142b85148: and rsi, r15
    rsi = t168;

    // 0x142b8514b: shr rax, 0x28
    rax = t169;

    // 0x142b85155: or edi, eax
    rdi = t170;

    // 0x142b8515a: adc ecx, eax
    rcx = t171;

    // 0x142b85162: sbb ecx, edi
    rcx = t172;

    // 0x142b85164: shl rcx, 0x28
    rcx = t173;

    // 0x142b85168: or rcx, rdx
    rcx = v6962;

    // 0x142b8516b: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3159;

    // 0x142b85172: sub rdi, rcx
    rdi = t174;

    // 0x142b85175: mov r15, rcx
    r15 = v6969;

    // 0x142b85178: mov rcx, rdi
    rcx = v6978;

    // 0x142b8518c: sub rdx, r15
    rdx = t175;

    // 0x142b8518f: sub rdx, rcx
    rdx = v7003;

    // 0x142b8519c: add rsi, rdx
    rsi = t176;

    // 0x142b851a3: add rsi, rcx
    rsi = v6990;

    // 0x142b851a6: sub rdi, rsi
    rdi = v6978;

    // 0x142b851a9: mov rcx, rdi
    rcx = v7041;

    // 0x142b851ac: mov r14, r11
    r14 = v6692;

    // 0x142b851b3: add rsi, rcx
    rsi = v7053;

    // 0x142b851b6: sub rdi, rcx
    rdi = v7041;

    // 0x142b851b9: add r15, rsi
    r15 = v6986;

    // 0x142b851bf: mov r11, qword ptr [rbp - 8]
    r11 = v6076;

    // 0x142b851c7: add r15, rsi
    r15 = v7073;

    // 0x142b851ca: mov rcx, rdi
    rcx = v7065;

    // 0x142b851cd: sub rcx, rsi
    rcx = v7103;

    // 0x142b851d4: add rcx, r15
    rcx = v7095;

    // 0x142b851de: mov rax, qword ptr [rbp - 0xe0]
    rax = v3421;

    // 0x142b851e5: or rax, r11
    rax = v7136;

    // 0x142b851e8: or rax, r14
    rax = v7138;

    // 0x142b851eb: or rax, r9
    rax = v7145;

    // 0x142b851ee: mov rcx, rax
    rcx = v7152;

    // 0x142b851f1: mov rax, qword ptr [rbp - 0x80]
    rax = v3172;

    // 0x142b851f5: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4443;

    // 0x142b851fc: imul rax, rcx
    rax = v7165;

    // 0x142b85217: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3092;

    // 0x142b8521e: mov r9, qword ptr [rbp - 0x60]
    r9 = v4817;

    // 0x142b85222: lea rcx, [rdi + r9]
    rcx = t177;

    // 0x142b85226: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2940;

    // 0x142b8522d: sub rsi, rcx
    rsi = t178;

    // 0x142b8523a: add rdx, rsi
    rdx = t179;

    // 0x142b8523d: mov r8, qword ptr [rbp - 0x100]
    r8 = v3202;

    // 0x142b85244: mov r15, qword ptr [rbp - 0xf8]
    r15 = v3391;

    // 0x142b8524b: sub r8, r15
    r8 = v7231;

    // 0x142b85252: mov rbx, r12
    rbx = v6405;

    // 0x142b85259: sub rax, r15
    rax = v7198;

    // 0x142b8525c: sub rax, rbx
    rax = v7253;

    // 0x142b8526c: mov r12, qword ptr [rbp - 0x10]
    r12 = v5611;

    // 0x142b85274: add rsi, rbx
    rsi = v7249;

    // 0x142b85277: sub r8, rsi
    r8 = v7235;

    // 0x142b8527a: mov rax, r8
    rax = v7293;

    // 0x142b8527d: mov r10, r14
    r10 = v7051;

    // 0x142b85284: add rsi, rax
    rsi = v7305;

    // 0x142b85287: sub r8, rax
    r8 = v7293;

    // 0x142b8528a: mov rax, r15
    rax = v7233;

    // 0x142b8528d: add rax, rsi
    rax = v7309;

    // 0x142b85297: add rax, rsi
    rax = v7343;

    // 0x142b8529a: sub r8, rsi
    r8 = v7317;

    // 0x142b8529d: mov r14, qword ptr [rbp - 0x58]
    r14 = v6752;

    // 0x142b852a5: add r8, rax
    r8 = v7347;

    // 0x142b852af: mov rax, qword ptr [rbp - 0x40]
    rax = v5793;

    // 0x142b852b3: sub rax, r9
    rax = t180;

    // 0x142b852b6: sub rax, rdx
    rax = v7390;

    // 0x142b852b9: mov rsi, rax
    rsi = v7398;

    // 0x142b852c6: add rax, rsi
    rax = t181;

    // 0x142b852c9: add rdx, rcx
    rdx = v7209;

    // 0x142b852d6: add rcx, rdx
    rcx = t182;

    // 0x142b852dd: add rcx, rax
    rcx = v7428;

    // 0x142b852f1: add rax, qword ptr [rbp - 0x50]
    rax = t183;

    // 0x142b852f5: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v2805;

    // 0x142b852fc: mov rdx, rdi
    rdx = v7205;

    // 0x142b8530f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5272;

    // 0x142b85317: add rcx, rax
    rcx = v7483;

    // 0x142b8532b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4934;

    // 0x142b8532f: imul rax, rcx
    rax = t184;

    // 0x142b8533d: imul rdx, rcx
    rdx = t185;

    // 0x142b8534b: add rcx, rdx
    rcx = t186;

    // 0x142b85353: sub rdx, rcx
    rdx = v7526;

    // 0x142b85360: add rsi, rdx
    rsi = t187;

    // 0x142b85367: sub rdx, rsi
    rdx = v7544;

    // 0x142b85374: add rdi, rdx
    rdi = t188;

    // 0x142b8537b: sub rdx, rdi
    rdx = v7566;

    // 0x142b85388: add r8, rdx
    r8 = t189;

    // 0x142b8538f: sub rdx, r8
    rdx = v7588;

    // 0x142b8539c: add r9, rdx
    r9 = t190;

    // 0x142b853a3: sub rdx, r9
    rdx = v7610;

    // 0x142b853b0: add r11, rdx
    r11 = t191;

    // 0x142b853b7: add rax, rbx
    rax = t192;

    // 0x142b853ba: add rax, rcx
    rax = v7654;

    // 0x142b853bd: add rax, rsi
    rax = v7662;

    // 0x142b853c0: add rax, rdi
    rax = v7670;

    // 0x142b853c3: add rax, r8
    rax = v7678;

    // 0x142b853c6: add rax, r9
    rax = v7686;

    // 0x142b853c9: add rax, r11
    rax = v7694;

    // 0x142b853d6: add rcx, rax
    rcx = t193;

    // 0x142b853d9: add rcx, qword ptr [rbp - 0x30]
    rcx = t194;

    // 0x142b853dd: mov r12, r13
    r12 = v6585;

    // 0x142b853e7: pop rbp
    rbp = v2057;

    // 0x140417081: mov rsp, r12
    rsp = v7728;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6577;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6758;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6837;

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
    r9 = v7117;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7177;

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
    rdx = v7369;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7762;

    // 0x14014ff7b: mov rax, rcx
    rax = v7756;

    // 0x14014ff88: mov r10, rsi
    r10 = v7890;

    // 0x14014ff8b: imul r10, r8
    r10 = t195;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7898;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t196;

    // 0x14014ff96: mov rcx, r10
    rcx = v7898;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t197;

    // 0x14014ff9d: shr rbx, cl
    rbx = t198;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7812;

    // 0x14014ffa3: xor rbx, r10
    rbx = t199;

    // 0x14014ffa6: imul rbx, r8
    rbx = t200;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t201;

    // 0x14014ffad: shl rax, 0x30
    rax = t202;

    // 0x14014ffb1: or rax, r9
    rax = t203;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t204;

    // 0x14014ffc9: neg rcx
    rcx = t205;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t206;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t207;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t208;

    // 0x14014fff8: imul rdx, rbx
    rdx = t209;

    // 0x140150003: sub r9, rdx
    r9 = t210;

    // 0x140150006: mov rdx, rax
    rdx = v7954;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t211;
    *(uint8_t*)0x7fff001fee4e = t212;
    *(uint8_t*)0x7fff001fee4d = t213;
    *(uint8_t*)0x7fff001fee4c = t214;
    *(uint8_t*)0x7fff001fee4b = t215;
    *(uint8_t*)0x7fff001fee4a = t216;
    *(uint8_t*)0x7fff001fee49 = t217;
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
    *(uint8_t*)0x7fff001fee77 = t218;
    *(uint8_t*)0x7fff001fee76 = t219;
    *(uint8_t*)0x7fff001fee75 = t220;
    *(uint8_t*)0x7fff001fee74 = t221;
    *(uint8_t*)0x7fff001fee73 = t222;
    *(uint8_t*)0x7fff001fee72 = t223;
    *(uint8_t*)0x7fff001fee71 = t224;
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
    *(uint8_t*)0x7fff001fee97 = t225;
    *(uint8_t*)0x7fff001fee96 = t226;
    *(uint8_t*)0x7fff001fee95 = t227;
    *(uint8_t*)0x7fff001fee94 = t228;
    *(uint8_t*)0x7fff001fee93 = t229;
    *(uint8_t*)0x7fff001fee92 = t230;
    *(uint8_t*)0x7fff001fee91 = t231;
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
    *(uint8_t*)0x7fff001feecf = t232;
    *(uint8_t*)0x7fff001feece = t233;
    *(uint8_t*)0x7fff001feecd = t234;
    *(uint8_t*)0x7fff001feecc = t235;
    *(uint8_t*)0x7fff001feecb = t236;
    *(uint8_t*)0x7fff001feeca = t237;
    *(uint8_t*)0x7fff001feec9 = t238;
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
    *(uint8_t*)0x7fff001fee27 = t239;
    *(uint8_t*)0x7fff001fee26 = t240;
    *(uint8_t*)0x7fff001fee25 = t241;
    *(uint8_t*)0x7fff001fee24 = t242;
    *(uint8_t*)0x7fff001fee23 = t243;
    *(uint8_t*)0x7fff001fee22 = t244;
    *(uint8_t*)0x7fff001fee21 = t245;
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
    *(uint8_t*)0x7fff001fef2f = t246;
    *(uint8_t*)0x7fff001fef2e = t247;
    *(uint8_t*)0x7fff001fef2d = t248;
    *(uint8_t*)0x7fff001fef2c = t249;
    *(uint8_t*)0x7fff001fef2b = t250;
    *(uint8_t*)0x7fff001fef2a = t251;
    *(uint8_t*)0x7fff001fef29 = t252;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t253;
    *(uint8_t*)0x7fff001fef3e = t254;
    *(uint8_t*)0x7fff001fef3d = t255;
    *(uint8_t*)0x7fff001fef3c = t256;
    *(uint8_t*)0x7fff001fef3b = t257;
    *(uint8_t*)0x7fff001fef3a = t258;
    *(uint8_t*)0x7fff001fef39 = t259;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t260;
    *(uint8_t*)0x7fff001fef46 = t261;
    *(uint8_t*)0x7fff001fef45 = t262;
    *(uint8_t*)0x7fff001fef44 = t263;
    *(uint8_t*)0x7fff001fef43 = t264;
    *(uint8_t*)0x7fff001fef42 = t265;
    *(uint8_t*)0x7fff001fef41 = t266;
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
    *(uint8_t*)0x7fff001fef67 = t267;
    *(uint8_t*)0x7fff001fef66 = t268;
    *(uint8_t*)0x7fff001fef65 = t269;
    *(uint8_t*)0x7fff001fef64 = t270;
    *(uint8_t*)0x7fff001fef63 = t271;
    *(uint8_t*)0x7fff001fef62 = t272;
    *(uint8_t*)0x7fff001fef61 = t273;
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
    *(uint8_t*)0x7fff001fef97 = t274;
    *(uint8_t*)0x7fff001fef96 = t275;
    *(uint8_t*)0x7fff001fef95 = t276;
    *(uint8_t*)0x7fff001fef94 = t277;
    *(uint8_t*)0x7fff001fef93 = t278;
    *(uint8_t*)0x7fff001fef92 = t279;
    *(uint8_t*)0x7fff001fef91 = t280;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t281;
    *(uint8_t*)0x7fff001fef9e = t282;
    *(uint8_t*)0x7fff001fef9d = t283;
    *(uint8_t*)0x7fff001fef9c = t284;
    *(uint8_t*)0x7fff001fef9b = t285;
    *(uint8_t*)0x7fff001fef9a = t286;
    *(uint8_t*)0x7fff001fef99 = t287;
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
    *(uint8_t*)0x7fff001fefb7 = t288;
    *(uint8_t*)0x7fff001fefb6 = t289;
    *(uint8_t*)0x7fff001fefb5 = t290;
    *(uint8_t*)0x7fff001fefb4 = t291;
    *(uint8_t*)0x7fff001fefb3 = t292;
    *(uint8_t*)0x7fff001fefb2 = t293;
    *(uint8_t*)0x7fff001fefb1 = t294;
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

    // 0x14042d730: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14218354f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142183560: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142b84426: push rbp
    *(uint8_t*)0x7fff001fee37 = t267;
    *(uint8_t*)0x7fff001fee36 = t268;
    *(uint8_t*)0x7fff001fee35 = t269;
    *(uint8_t*)0x7fff001fee34 = t270;
    *(uint8_t*)0x7fff001fee33 = t271;
    *(uint8_t*)0x7fff001fee32 = t272;
    *(uint8_t*)0x7fff001fee31 = t273;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b84439: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t295;
    *(uint8_t*)0x7fff001fee0e = t296;
    *(uint8_t*)0x7fff001fee0d = t297;
    *(uint8_t*)0x7fff001fee0c = t298;
    *(uint8_t*)0x7fff001fee0b = t299;
    *(uint8_t*)0x7fff001fee0a = t300;
    *(uint8_t*)0x7fff001fee09 = t301;
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x142b84459: cmp r11, rax
    *(bytes<0>*)<sym> = 0x34300401e8a558d7;

    // 0x142b8445f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2826;

    // 0x142b84472: cmp r11, rax
    *(bytes<0>*)<sym> = 0x34300401e8a558d8;

    // 0x142b8449c: cmp rax, rcx
    *(bytes<0>*)<sym> = t302;

    // 0x142b8449f: adc edx, 0
    *(bytes<0>*)<sym> = t303;

    // 0x142b844c8: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t304;
    *(uint8_t*)0x7fff001feda6 = t305;
    *(uint8_t*)0x7fff001feda5 = t306;
    *(uint8_t*)0x7fff001feda4 = t307;
    *(uint8_t*)0x7fff001feda3 = t308;
    *(uint8_t*)0x7fff001feda2 = t309;
    *(uint8_t*)0x7fff001feda1 = t310;
    *(uint64_t*)0x7fff001feda0 = v2940;

    // 0x142b844ef: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfdc939acceda1e0a;

    // 0x142b84546: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x6d;
    *(uint8_t*)0x7fff001fed9e = 0xc7;
    *(uint8_t*)0x7fff001fed9d = 0x56;
    *(uint8_t*)0x7fff001fed9c = 0xe1;
    *(uint8_t*)0x7fff001fed9b = 0x67;
    *(uint8_t*)0x7fff001fed9a = 0xeb;
    *(uint8_t*)0x7fff001fed99 = 0x88;
    *(uint64_t*)0x7fff001fed98 = v3092;

    // 0x142b84552: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t311;
    *(uint8_t*)0x7fff001fed7e = t312;
    *(uint8_t*)0x7fff001fed7d = t313;
    *(uint8_t*)0x7fff001fed7c = t314;
    *(uint8_t*)0x7fff001fed7b = t315;
    *(uint8_t*)0x7fff001fed7a = t316;
    *(uint8_t*)0x7fff001fed79 = t317;
    *(uint64_t*)0x7fff001fed78 = v3105;

    // 0x142b8455e: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t318;
    *(uint8_t*)0x7fff001fed6e = t319;
    *(uint8_t*)0x7fff001fed6d = t320;
    *(uint8_t*)0x7fff001fed6c = t321;
    *(uint8_t*)0x7fff001fed6b = t322;
    *(uint8_t*)0x7fff001fed6a = t323;
    *(uint8_t*)0x7fff001fed69 = t324;
    *(uint64_t*)0x7fff001fed68 = v3118;

    // 0x142b8456a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3131;

    // 0x142b84573: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t325;
    *(uint8_t*)0x7fff001fedbe = t326;
    *(uint8_t*)0x7fff001fedbd = t327;
    *(uint8_t*)0x7fff001fedbc = t328;
    *(uint8_t*)0x7fff001fedbb = t329;
    *(uint8_t*)0x7fff001fedba = t330;
    *(uint8_t*)0x7fff001fedb9 = t331;
    *(uint64_t*)0x7fff001fedb8 = v3144;

    // 0x142b84587: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t332;
    *(uint8_t*)0x7fff001fed4e = t333;
    *(uint8_t*)0x7fff001fed4d = t334;
    *(uint8_t*)0x7fff001fed4c = t335;
    *(uint8_t*)0x7fff001fed4b = t336;
    *(uint8_t*)0x7fff001fed4a = t337;
    *(uint8_t*)0x7fff001fed49 = t338;
    *(uint64_t*)0x7fff001fed48 = v3159;

    // 0x142b845a6: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t339;
    *(uint8_t*)0x7fff001fed76 = t340;
    *(uint8_t*)0x7fff001fed75 = t341;
    *(uint8_t*)0x7fff001fed74 = t342;
    *(uint8_t*)0x7fff001fed73 = t343;
    *(uint8_t*)0x7fff001fed72 = t344;
    *(uint8_t*)0x7fff001fed71 = t345;
    *(uint64_t*)0x7fff001fed70 = v3176;

    // 0x142b845b5: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t346;
    *(uint8_t*)0x7fff001fedae = t347;
    *(uint8_t*)0x7fff001fedad = t348;
    *(uint8_t*)0x7fff001fedac = t349;
    *(uint8_t*)0x7fff001fedab = t350;
    *(uint8_t*)0x7fff001fedaa = t351;
    *(uint8_t*)0x7fff001feda9 = t352;
    *(uint64_t*)0x7fff001feda8 = v3189;

    // 0x142b845c4: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t353;
    *(uint8_t*)0x7fff001fed36 = t354;
    *(uint8_t*)0x7fff001fed35 = t355;
    *(uint8_t*)0x7fff001fed34 = t356;
    *(uint8_t*)0x7fff001fed33 = t357;
    *(uint8_t*)0x7fff001fed32 = t358;
    *(uint8_t*)0x7fff001fed31 = t359;
    *(uint64_t*)0x7fff001fed30 = v3202;

    // 0x142b845cf: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3215;

    // 0x142b845e4: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3230;

    // 0x142b8462f: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v2805;

    // 0x142b8465a: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xb5b5f3f7eab83c5c;

    // 0x142b84664: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v3374;

    // 0x142b84676: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3391;

    // 0x142b84689: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb5b5f3f7eab83c5b;

    // 0x142b84693: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3421;

    // 0x142b846b9: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3082;

    // 0x142b846d1: mov qword ptr [rdi + rdx], rcx
    *(uint8_t*)0x7fff001fed2f = t360;
    *(uint8_t*)0x7fff001fed2e = t361;
    *(uint8_t*)0x7fff001fed2d = t362;
    *(uint8_t*)0x7fff001fed2c = t363;
    *(uint8_t*)0x7fff001fed2b = t364;
    *(uint8_t*)0x7fff001fed2a = t365;
    *(uint8_t*)0x7fff001fed29 = t366;
    *(uint64_t*)0x7fff001fed28 = v3174;

    // 0x142b84726: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3607;

    // 0x142b84755: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2991;

    // 0x142b847aa: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3772;

    // 0x142b847bf: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3172;

    // 0x142b847ed: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3857;

    // 0x142b847f4: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x142b84801: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0xc;
    *(uint8_t*)0x7fff001fedc6 = 0xb3;
    *(uint8_t*)0x7fff001fedc5 = 0x61;
    *(uint8_t*)0x7fff001fedc4 = 0x2f;
    *(uint8_t*)0x7fff001fedc3 = 0xfd;
    *(uint8_t*)0x7fff001fedc2 = 0x26;
    *(uint8_t*)0x7fff001fedc1 = 0xfc;
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x142b84821: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3935;

    // 0x142b84828: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3953;

    // 0x142b8484e: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v3990;

    // 0x142b84860: mov dword ptr [rbp - 0x40], esi
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x142b84888: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b8489d: mov qword ptr [r13 + r15], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v4103;

    // 0x142b848e0: cmp qword ptr [rbp - 0x48], r8
    *(bytes<0>*)<sym> = v3857;

    // 0x142b848e7: cmp rdi, r8
    *(bytes<0>*)<sym> = v4008;

    // 0x142b84908: cmp ebx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x4471b131;

    // 0x142b8493b: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b84943: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x3ba081;

    // 0x142b84978: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x80;
    *(uint8_t*)0x7fff001fedce = 0x1d;
    *(uint8_t*)0x7fff001fedcd = 0xd0;
    *(uint8_t*)0x7fff001fedcc = 0x40;
    *(uint8_t*)0x7fff001fedcb = 0xc4;
    *(uint8_t*)0x7fff001fedca = 0x71;
    *(uint8_t*)0x7fff001fedc9 = 0xb1;
    *(uint64_t*)0x7fff001fedc8 = v4443;

    // 0x142b849d1: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x14;
    *(uint8_t*)0x7fff001fede9 = 0xff;
    *(uint64_t*)0x7fff001fede8 = v4560;

    // 0x142b84aac: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t367;
    *(uint8_t*)0x7fff001fedd6 = t368;
    *(uint8_t*)0x7fff001fedd5 = t369;
    *(uint8_t*)0x7fff001fedd4 = t370;
    *(uint8_t*)0x7fff001fedd3 = t371;
    *(uint8_t*)0x7fff001fedd2 = t372;
    *(uint8_t*)0x7fff001fedd1 = t373;
    *(uint64_t*)0x7fff001fedd0 = v4817;

    // 0x142b84aff: cmp r8, rax
    *(bytes<0>*)<sym> = t374;

    // 0x142b84b0a: and eax, esi
    *(bytes<0>*)<sym> = t375;

    // 0x142b84b0f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t376;
    *(uint8_t*)0x7fff001fee0e = t377;
    *(uint8_t*)0x7fff001fee0d = t378;
    *(uint8_t*)0x7fff001fee0c = t379;
    *(uint8_t*)0x7fff001fee0b = t380;
    *(uint8_t*)0x7fff001fee0a = t381;
    *(uint8_t*)0x7fff001fee09 = t382;
    *(uint64_t*)0x7fff001fee08 = v4934;

    // 0x142b84c1f: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5244;

    // 0x142b84c38: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5272;

    // 0x142b84c6b: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t383;
    *(uint8_t*)0x7fff001fede6 = t384;
    *(uint8_t*)0x7fff001fede5 = t385;
    *(uint8_t*)0x7fff001fede4 = t386;
    *(uint8_t*)0x7fff001fede3 = t387;
    *(uint8_t*)0x7fff001fede2 = t388;
    *(uint8_t*)0x7fff001fede1 = t389;
    *(uint64_t*)0x7fff001fede0 = v5343;

    // 0x142b84d54: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5611;

    // 0x142b84da4: cmp r11, rcx
    *(bytes<0>*)<sym> = t390;

    // 0x142b84db8: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5722;

    // 0x142b84deb: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t391;
    *(uint8_t*)0x7fff001fedf6 = t392;
    *(uint8_t*)0x7fff001fedf5 = t393;
    *(uint8_t*)0x7fff001fedf4 = t394;
    *(uint8_t*)0x7fff001fedf3 = t395;
    *(uint8_t*)0x7fff001fedf2 = t396;
    *(uint8_t*)0x7fff001fedf1 = t397;
    *(uint64_t*)0x7fff001fedf0 = v5793;

    // 0x142b84dfb: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5628;

    // 0x142b84ee0: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6076;

    // 0x142b84f26: mov qword ptr [rcx + r11], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6146;

    // 0x142b84f43: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x8f5a3a71c6b71d29;

    // 0x142b84fd6: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t398;
    *(uint8_t*)0x7fff001fee06 = t399;
    *(uint8_t*)0x7fff001fee05 = t400;
    *(uint8_t*)0x7fff001fee04 = t401;
    *(uint8_t*)0x7fff001fee03 = t402;
    *(uint8_t*)0x7fff001fee02 = t403;
    *(uint8_t*)0x7fff001fee01 = t404;
    *(uint64_t*)0x7fff001fee00 = v6374;

    // 0x142b8505d: mov qword ptr [r13], r14
    *(uint8_t*)0x7fff001fee47 = t398;
    *(uint8_t*)0x7fff001fee46 = t399;
    *(uint8_t*)0x7fff001fee45 = t400;
    *(uint8_t*)0x7fff001fee44 = t401;
    *(uint8_t*)0x7fff001fee43 = t402;
    *(uint8_t*)0x7fff001fee42 = t403;
    *(uint8_t*)0x7fff001fee41 = t404;
    *(uint64_t*)0x7fff001fee40 = v6374;

    // 0x142b85061: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t405;
    *(uint8_t*)0x7fff001fee4e = t406;
    *(uint8_t*)0x7fff001fee4d = t407;
    *(uint8_t*)0x7fff001fee4c = t408;
    *(uint8_t*)0x7fff001fee4b = t409;
    *(uint8_t*)0x7fff001fee4a = t410;
    *(uint8_t*)0x7fff001fee49 = t411;
    *(uint64_t*)0x7fff001fee48 = v6577;

    // 0x142b850e0: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t412;
    *(uint8_t*)0x7fff001fee76 = t413;
    *(uint8_t*)0x7fff001fee75 = t414;
    *(uint8_t*)0x7fff001fee74 = t415;
    *(uint8_t*)0x7fff001fee73 = t416;
    *(uint8_t*)0x7fff001fee72 = t417;
    *(uint8_t*)0x7fff001fee71 = t418;
    *(uint64_t*)0x7fff001fee70 = v6758;

    // 0x142b85108: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6752;

    // 0x142b8511d: mov qword ptr [r13 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t419;
    *(uint8_t*)0x7fff001fee96 = t420;
    *(uint8_t*)0x7fff001fee95 = t421;
    *(uint8_t*)0x7fff001fee94 = t422;
    *(uint8_t*)0x7fff001fee93 = t423;
    *(uint8_t*)0x7fff001fee92 = t424;
    *(uint8_t*)0x7fff001fee91 = t425;
    *(uint64_t*)0x7fff001fee90 = v6837;

    // 0x142b85155: or edi, eax
    *(bytes<0>*)<sym> = t426;

    // 0x142b85157: cmp rsi, r8
    *(bytes<0>*)<sym> = v6890;

    // 0x142b8515a: adc ecx, eax
    *(bytes<0>*)<sym> = t427;

    // 0x142b8515f: cmp rsi, rdx
    *(bytes<0>*)<sym> = v6890;

    // 0x142b85162: sbb ecx, edi
    *(bytes<0>*)<sym> = t428;

    // 0x142b851d7: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t429;
    *(uint8_t*)0x7fff001fef2e = t430;
    *(uint8_t*)0x7fff001fef2d = t431;
    *(uint8_t*)0x7fff001fef2c = t432;
    *(uint8_t*)0x7fff001fef2b = t433;
    *(uint8_t*)0x7fff001fef2a = t434;
    *(uint8_t*)0x7fff001fef29 = t435;
    *(uint64_t*)0x7fff001fef28 = v7117;

    // 0x142b85203: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7177;

    // 0x142b852a8: mov qword ptr [r13 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7369;

    // 0x142b852e0: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t436;
    *(uint8_t*)0x7fff001fefde = t437;
    *(uint8_t*)0x7fff001fefdd = t438;
    *(uint8_t*)0x7fff001fefdc = t439;
    *(uint8_t*)0x7fff001fefdb = t440;
    *(uint8_t*)0x7fff001fefda = t441;
    *(uint8_t*)0x7fff001fefd9 = t442;
    *(uint64_t*)0x7fff001fefd8 = v7440;

    // 0x142b8531a: mov qword ptr [r13 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7497;

    // 0x140417084: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x70;
    *(uint64_t*)0x7fff001fee38 = 0x140417089;

    // 0x140417091: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x70;
    *(uint64_t*)0x7fff001feff8 = 0x140417095;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t443;
    *(uint8_t*)0x7fff001feff6 = t444;
    *(uint8_t*)0x7fff001feff5 = t445;
    *(uint8_t*)0x7fff001feff4 = t446;
    *(uint8_t*)0x7fff001feff3 = t447;
    *(uint8_t*)0x7fff001feff2 = t448;
    *(uint8_t*)0x7fff001feff1 = t449;
    *(uint64_t*)0x7fff001feff0 = v7768;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t450;
    *(uint8_t*)0x7fff001fefee = t451;
    *(uint8_t*)0x7fff001fefed = t452;
    *(uint8_t*)0x7fff001fefec = t453;
    *(uint8_t*)0x7fff001fefeb = t454;
    *(uint8_t*)0x7fff001fefea = t455;
    *(uint8_t*)0x7fff001fefe9 = t456;
    *(uint64_t*)0x7fff001fefe8 = v7776;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t457;
    *(uint8_t*)0x7fff001fefe6 = t458;
    *(uint8_t*)0x7fff001fefe5 = t459;
    *(uint8_t*)0x7fff001fefe4 = t460;
    *(uint8_t*)0x7fff001fefe3 = t461;
    *(uint8_t*)0x7fff001fefe2 = t462;
    *(uint8_t*)0x7fff001fefe1 = t463;
    *(uint64_t*)0x7fff001fefe0 = v7808;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t464;
    *(uint8_t*)0x7fff001fefde = t465;
    *(uint8_t*)0x7fff001fefdd = t466;
    *(uint8_t*)0x7fff001fefdc = t467;
    *(uint8_t*)0x7fff001fefdb = t468;
    *(uint8_t*)0x7fff001fefda = t469;
    *(uint8_t*)0x7fff001fefd9 = t470;
    *(uint64_t*)0x7fff001fefd8 = v7806;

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
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;
```
